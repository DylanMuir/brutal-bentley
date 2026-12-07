#!/usr/bin/env python3
"""Restore a photo library backup (made by photos_backup.py) into the database.

    python3 scripts/photos_restore.py ~/Backups/bentley-photos-2026-12-07 --local
    python3 scripts/photos_restore.py ~/Backups/bentley-photos-2026-12-07 --remote

Every row in the backup's index.json is written to the photos table (added, or updated where the
id already exists), and each visitor photo's files go back into the bucket: photos/<id>.jpg as
display/<id>.jpg and originals/<id>.* as originals/<id>. Curated photos are hotlinked, so their
downloaded copies stay in the backup. The table is created, or missing columns added, first.

SOURCE can also be a library file such as photos/library.json (rows only, no files).

Options:
    --replace     also delete photos that are not in the backup (asks first unless --yes)
    --no-files    write the rows only, not the image files
    --dry-run     report what would happen, change nothing
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from photolib import (BACKEND, EXT_CONTENT, Wrangler, die, read_library, schema_columns, sha256_file,  # noqa: E402
                      sql_value, upsert_sql, which_npx)

DERIVED = {"files", "url", "terms"}  # keys in a library file that are not table columns


def ensure_schema(w: Wrangler) -> list[str]:
    """Create the photos table if missing and add any columns schema.sql has that the table lacks."""
    cols = w.table_columns()
    if not cols:
        w.execute_file((BACKEND / "schema.sql").read_text())
        cols = w.table_columns()
        print("created the photos table")
    want = schema_columns()
    add = [c for c in want if c not in cols]
    if add:
        w.execute_file("".join(f"ALTER TABLE photos ADD COLUMN {want[c]};\n" for c in add))
        print(f"added columns: {', '.join(add)}")
        cols = w.table_columns()
    w.execute_file("CREATE INDEX IF NOT EXISTS photos_origin ON photos (origin, kind, subject);\n")
    return cols


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source", type=Path, help="backup directory, or a library .json file")
    where = ap.add_mutually_exclusive_group(required=True)
    where.add_argument("--remote", action="store_true", help="the live database and bucket")
    where.add_argument("--local", action="store_true", help="the local database and bucket used by `npm run dev`")
    ap.add_argument("--replace", action="store_true")
    ap.add_argument("--yes", action="store_true")
    ap.add_argument("--no-files", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    data, base = read_library(args.source.expanduser().resolve())
    photos = data["photos"]
    if len({p["id"] for p in photos}) != len(photos):
        die("the backup lists the same id twice")
    known = schema_columns()
    unknown = sorted({k for p in photos for k in p} - set(known) - DERIVED)
    if unknown:
        print(f"note: ignoring fields that are not library columns: {', '.join(unknown)}")

    rows = []
    for p in photos:
        r = {k: v for k, v in p.items() if k in known}
        # A public snapshot has no bucket and holds the public licence for visitor photos; put back the
        # contributor terms version, which is what the table records.
        r.setdefault("bucket", "approved")
        if p.get("origin") == "visitor" and p.get("terms"):
            r["licence"] = p["terms"]
        rows.append(r)

    uploads = []
    if not args.no_files:
        for p in photos:
            files = p.get("files") or {}
            if p.get("origin", "visitor") != "visitor":
                continue
            for kind, key in (("photo", f"display/{p['id']}.jpg"), ("original", f"originals/{p['id']}")):
                rel = files.get(kind)
                if not rel:
                    continue
                f = base / rel
                if not f.exists():
                    die(f"{f} is listed in the index but missing")
                if files.get(kind + "_sha256") and sha256_file(f) != files[kind + "_sha256"]:
                    die(f"{f} does not match the checksum in the index")
                ctype = "image/jpeg" if kind == "photo" else (p.get("content_type") or EXT_CONTENT.get(f.suffix.lower(), "application/octet-stream"))
                uploads.append((key, f, ctype))
        no_file = [p["id"] for p in photos if p.get("origin", "visitor") == "visitor" and not (p.get("files") or {}).get("photo")]
        if no_file:
            print(f"warning: {len(no_file)} visitor photos have no image file in this backup and will not display "
                  f"unless the bucket still holds them: {', '.join(no_file[:5])}{' ...' if len(no_file) > 5 else ''}")

    target = "live" if args.remote else "local"
    print(f"restoring {len(rows)} photos ({sum(r.get('origin') == 'curated' for r in rows)} curated) and "
          f"{len(uploads)} files into the {target} library" + (" (dry run)" if args.dry_run else ""))
    if args.dry_run:
        return

    which_npx()
    w = Wrangler(remote=args.remote)
    cols = ensure_schema(w)

    if args.replace:
        existing = {r["id"] for r in w.query("SELECT id FROM photos")}
        gone = sorted(existing - {r["id"] for r in rows})
        if gone:
            if not args.yes:
                ans = input(f"--replace will delete {len(gone)} photos from the {target} library that are not in the backup. Continue? [y/N] ")
                if ans.strip().lower() not in ("y", "yes"):
                    die("stopped; nothing changed")
            print(f"deleting {len(gone)} photos not in the backup (their files stay in the bucket)")

    # D1 caps the size of one statement batch, so send the rows in chunks.
    sendable = [c for c in cols if c in known]
    for i in range(0, len(rows), 200):
        w.execute_file(upsert_sql(rows[i:i + 200], sendable))
    if args.replace and gone:
        for i in range(0, len(gone), 200):
            w.execute_file("DELETE FROM photos WHERE id IN (" + ", ".join(sql_value(x) for x in gone[i:i + 200]) + ");\n")

    for n, (key, f, ctype) in enumerate(uploads, 1):
        w.put_object(key, f, ctype)
        if n % 10 == 0:
            print(f"  {n}/{len(uploads)} files")
    print(f"restored {len(rows)} photos and {len(uploads)} files into the {target} library")


if __name__ == "__main__":
    main()
