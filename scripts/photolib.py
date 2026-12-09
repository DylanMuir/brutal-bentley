"""Shared helpers for the photo library scripts (photos_seed.py, photos_backup.py, photos_restore.py).

The photo library is the `photos` table of the photo backend's D1 database (backend/schema.sql),
with visitor photo files in its R2 bucket. These helpers reach both through the wrangler CLI in
backend/, so they work on the live database (--remote, needs `npx wrangler login`) and on the
local copy that `npm run dev` uses (--local).

Library files (a backup's index.json and the repo's photos/library.json snapshot) share one format:

    {"format": "brutal-bentley-photo-library", "version": 1, "exported_at": "...", "photos": [ {...}, ... ]}

Each photo is a row of the photos table, plus for visitor photos a public "url", and in a backup
a "files" object naming the photo's files in the backup directory.
"""
from __future__ import annotations

import csv
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BACKEND = ROOT / "backend"
SNAPSHOT = ROOT / "photos" / "library.json"
FORMAT = "brutal-bentley-photo-library"
LEGACY_FORMATS = {"bentley-built-photo-library"}  # backups written before the site was renamed
VERSION = 1

# Columns that go into the public snapshot and the site build (the same list as PUBLIC_COLUMNS in
# backend/src/index.ts). Uploader IP hashes, locations (device and photo GPS) and Claude's notes stay out
# of it; for visitor photos public_row() also cuts taken_at to the year and drops created_at.
PUBLIC_COLUMNS = [
    "id", "origin", "kind", "subject", "title", "alt", "caption", "credit", "licence", "licence_url",
    "image_url", "source_url", "match", "position", "taken_at", "width", "height",
    "view", "quality", "created_at", "decided_at",
]
VISITOR_LICENCE = ("CC BY-NC 4.0", "https://creativecommons.org/licenses/by-nc/4.0/")

LICENCE_URLS = {
    "CC BY 4.0": "https://creativecommons.org/licenses/by/4.0/",
    "CC BY-SA 4.0": "https://creativecommons.org/licenses/by-sa/4.0/",
    "CC BY-SA 3.0": "https://creativecommons.org/licenses/by-sa/3.0/",
    "CC BY 2.0": "https://creativecommons.org/licenses/by/2.0/",
    "CC BY-SA 2.0": "https://creativecommons.org/licenses/by-sa/2.0/",
    "CC0": "https://creativecommons.org/publicdomain/zero/1.0/",
    "Public domain": "https://creativecommons.org/publicdomain/mark/1.0/",
}

CONTENT_EXT = {"image/jpeg": ".jpg", "image/png": ".png", "image/webp": ".webp", "image/heic": ".heic",
               "image/avif": ".avif", "image/gif": ".gif", "image/tiff": ".tif"}
EXT_CONTENT = {v: k for k, v in CONTENT_EXT.items()}
EXT_CONTENT[".jpeg"] = "image/jpeg"


def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def die(msg: str) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


# ------------------------------------------------------------------ schema

def schema_columns() -> dict[str, str]:
    """Column name -> its definition, read from backend/schema.sql (one column per line)."""
    text = (BACKEND / "schema.sql").read_text()
    body = re.search(r"CREATE TABLE IF NOT EXISTS photos \((.*?)\n\);", text, re.S).group(1)
    cols = {}
    for line in body.splitlines():
        line = re.sub(r"--.*$", "", line).strip().rstrip(",")
        m = re.match(r"([a-z_]+)\s+(.+)$", line)
        if m:
            cols[m.group(1)] = line
    return cols


# ------------------------------------------------------------------ wrangler

def _toml_value(key: str) -> str:
    m = re.search(rf'^\s*{key}\s*=\s*"([^"]+)"', (BACKEND / "wrangler.toml").read_text(), re.M)
    if not m:
        die(f"{key} not found in backend/wrangler.toml")
    return m.group(1)


class Wrangler:
    """Runs wrangler in backend/ against the local or the live (remote) database and bucket."""

    def __init__(self, remote: bool):
        self.remote = remote
        self.flag = "--remote" if remote else "--local"
        self.db = _toml_value("database_name")
        self.bucket = _toml_value("bucket_name")
        if not (BACKEND / "node_modules" / ".bin" / "wrangler").exists():
            die("wrangler is not installed: run `npm install` in backend/ first")
        if remote and "REPLACE-WITH-ID" in (BACKEND / "wrangler.toml").read_text():
            die("backend/wrangler.toml has no database_id yet, so there is no live database (see backend/README.md)")

    def _run(self, args: list[str], capture: bool = True) -> str:
        cmd = ["npx", "--no-install", "wrangler", *args]
        env = {**os.environ, "WRANGLER_SEND_METRICS": "false", "CI": os.environ.get("CI", "1")}
        r = subprocess.run(cmd, cwd=BACKEND, env=env, text=True, capture_output=capture)
        if r.returncode != 0:
            die(f"`wrangler {' '.join(args)}` failed:\n{(r.stderr or '') + (r.stdout or '')}".strip())
        return r.stdout or ""

    def query(self, sql: str) -> list[dict]:
        out = self._run(["d1", "execute", self.db, self.flag, "--json", "--command", sql])
        m = re.search(r"^\[", out, re.M)  # skip any banner lines before the JSON
        if not m:
            die(f"unexpected output from wrangler: {out[:300]}")
        data = json.loads(out[m.start():])
        rows = []
        for part in data:
            rows.extend(part.get("results") or [])
        return rows

    def execute_file(self, sql: str) -> None:
        with tempfile.NamedTemporaryFile("w", suffix=".sql", delete=False) as f:
            f.write(sql)
            path = f.name
        try:
            self._run(["d1", "execute", self.db, self.flag, "--yes", f"--file={path}"])
        finally:
            os.unlink(path)

    def table_columns(self) -> list[str]:
        return [r["name"] for r in self.query("PRAGMA table_info(photos)")]

    def get_object(self, key: str, dest: Path) -> bool:
        dest.parent.mkdir(parents=True, exist_ok=True)
        cmd = ["npx", "--no-install", "wrangler", "r2", "object", "get", f"{self.bucket}/{key}", f"--file={dest}", self.flag]
        r = subprocess.run(cmd, cwd=BACKEND, text=True, capture_output=True,
                           env={**os.environ, "WRANGLER_SEND_METRICS": "false", "CI": "1"})
        if r.returncode != 0 or not dest.exists() or dest.stat().st_size == 0:
            dest.unlink(missing_ok=True)
            return False
        return True

    def put_object(self, key: str, src: Path, content_type: str) -> None:
        self._run(["r2", "object", "put", f"{self.bucket}/{key}", f"--file={src}",
                   f"--content-type={content_type}", self.flag])


def sql_value(v) -> str:
    if v is None:
        return "NULL"
    if isinstance(v, bool):
        return "1" if v else "0"
    if isinstance(v, (int, float)):
        return repr(v)
    return "'" + str(v).replace("'", "''") + "'"


def upsert_sql(rows: list[dict], columns: list[str]) -> str:
    """INSERT ... ON CONFLICT DO UPDATE for the columns each row carries, so a restore from a partial
    file (such as the public snapshot) never blanks columns it does not hold."""
    out = []
    for r in rows:
        cols = [c for c in columns if c in r]
        vals = ", ".join(sql_value(r[c]) for c in cols)
        upd = ", ".join(f"{c} = excluded.{c}" for c in cols if c != "id") or "id = id"
        out.append(f"INSERT INTO photos ({', '.join(cols)}) VALUES ({vals}) ON CONFLICT(id) DO UPDATE SET {upd};")
    return "\n".join(out) + "\n"


# ------------------------------------------------------------------ library files

def read_library(src: Path) -> tuple[dict, Path]:
    """Read a library file, or the index.json of a backup directory. Returns (data, base directory)."""
    path = src / "index.json" if src.is_dir() else src
    if not path.exists():
        die(f"{path} not found")
    data = json.loads(path.read_text())
    if data.get("format") != FORMAT and data.get("format") not in LEGACY_FORMATS:
        die(f"{path} is not a photo library file (format {data.get('format')!r})")
    if data.get("version", 0) > VERSION:
        die(f"{path} was written by a newer version of these scripts (version {data['version']})")
    return data, path.parent


def write_library(path: Path, photos: list[dict], **meta) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    data = {"format": FORMAT, "version": VERSION, "exported_at": now_iso(), **meta, "photos": photos}
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")
    tmp.replace(path)


def public_row(r: dict, endpoint: str | None = None) -> dict:
    """The public view of a library row (what the site build and the snapshot hold)."""
    out = {c: r.get(c) for c in PUBLIC_COLUMNS if r.get(c) is not None}
    if r.get("origin") == "visitor":
        out.pop("created_at", None)
        if isinstance(out.get("taken_at"), str):
            out["taken_at"] = out["taken_at"][:4]
        out["terms"] = r.get("licence")
        out["licence"], out["licence_url"] = VISITOR_LICENCE
        if endpoint:
            out["url"] = endpoint.rstrip("/") + "/img/" + r["id"]
    else:
        out["url"] = r.get("image_url")
    return out


def sort_key(r: dict):
    return (r.get("kind") or "", r.get("subject") or "", r.get("origin") or "",
            r.get("position") if r.get("position") is not None else 999999, r.get("decided_at") or "", r["id"])


def write_csv(path: Path, photos: list[dict]) -> None:
    cols = ["id", "origin", "bucket", "kind", "subject", "file", "title", "credit", "licence", "source_url",
            "taken_at", "exif_lat", "exif_lon", "view", "quality", "decided_at"]
    with path.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for r in photos:
            w.writerow([(r.get("files") or {}).get("photo", "") if c == "file" else ("" if r.get(c) is None else r.get(c))
                        for c in cols])


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def site_endpoint() -> str | None:
    """The photo backend's public URL, from the UPLOAD_ENDPOINT env var or site/config.json."""
    if os.environ.get("UPLOAD_ENDPOINT"):
        return os.environ["UPLOAD_ENDPOINT"]
    return json.loads((ROOT / "site" / "config.json").read_text()).get("upload_endpoint")


def which_npx() -> None:
    if not shutil.which("npx"):
        die("npx (Node.js) is needed to reach the database through wrangler")
