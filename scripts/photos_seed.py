#!/usr/bin/env python3
"""Import the curated photos (openly licensed photos found online) from the page content into the
photo library.

Curated photos are written into the page Markdown by the content scripts: on building pages the
figure under the title and the "Further photographs" section of pages/*.md, on artwork pages the
"Photographs" list of artwork-pages/*.md. This script turns them into library rows
(origin 'curated', bucket 'approved'), keeping title, credit, licence, licence link, source page
and image link, and gives each a stable id so a rerun updates rather than duplicates.

    python3 scripts/photos_seed.py                  # update the snapshot photos/library.json
    python3 scripts/photos_seed.py --push --local   # ...and the local database (npm run dev)
    python3 scripts/photos_seed.py --push --remote  # ...and the live database

Curated rows that are no longer in the page content are removed (from the snapshot, and with
--push from the database). Visitor photos are never touched.
"""
from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from photolib import (LICENCE_URLS, ROOT, SNAPSHOT, Wrangler, die, now_iso, read_library, sort_key,  # noqa: E402
                      sql_value, upsert_sql, which_npx, write_library, public_row, schema_columns)

IMG_CAPTION = re.compile(r"!\[(?P<alt>[^\]]*)\]\((?P<url>[^)]+)\)\s*\n\s*\n\*(?P<cap>.+?)\*\s*(?:\n|$)", re.S)
BUILDING_CREDIT = re.compile(
    r"^(?P<title>.*?)\.\s*Photo: (?P<by>.+?), (?P<lic>[^,]+), via \[(?P<site>[^\]]+)\]\((?P<page>[^)]+)\)\.?\s*$", re.S)
PHOTO_LINE = re.compile(
    r"^- \*\*(?P<name>.+?)\*\*\.\s*Photograph by (?P<by>.+?)\.\s*Licence: \[(?P<lic>[^\]]+)\]\((?P<licurl>[^)]+)\)\.\s*"
    r"Source: \[photo page\]\((?P<page>[^)]+)\); \[image file\]\((?P<img>[^)]+)\)\.\s*Match: \*(?P<match>\w+)\*\.?\s*(?P<note>.*)$",
    re.M,
)


def split_sections(text: str):
    parts = re.split(r"^## (.+)$", text, flags=re.M)
    return parts[0], {parts[i].strip(): parts[i + 1] for i in range(1, len(parts), 2)}


def base_url(url: str) -> str:
    return re.sub(r"\?width=\d+$", "", url)


def photo_id(kind: str, subject: str, url: str) -> str:
    return "c-" + hashlib.sha1(f"{kind}:{subject}:{base_url(url)}".encode()).hexdigest()[:12]


def building_rows() -> list[dict]:
    rows = []
    for path in sorted((ROOT / "pages").glob("*.md")):
        if path.name == "README.md":
            continue
        text = path.read_text()
        num = path.stem.split("-", 1)[0]
        h1 = re.search(r"^# (.+)$", text, re.M)
        pre, sec = split_sections(text[h1.end():] if h1 else text)
        figs = [m.groupdict() for m in IMG_CAPTION.finditer(pre)]
        figs += [m.groupdict() for m in IMG_CAPTION.finditer(sec.get("Further photographs", ""))]
        for pos, f in enumerate(figs):
            cap = f["cap"].strip()
            m = BUILDING_CREDIT.match(cap)
            if not m:
                print(f"warning: {path.name}: credit line not understood, kept as caption only: {cap[:80]}", file=sys.stderr)
            g = m.groupdict() if m else {}
            lic = g.get("lic")
            rows.append({
                "id": photo_id("building", num, f["url"]), "origin": "curated", "bucket": "approved",
                "kind": "building", "subject": num, "position": pos,
                "title": g.get("title"), "alt": f["alt"], "caption": cap, "credit": g.get("by"),
                "licence": lic, "licence_url": LICENCE_URLS.get(lic or ""),
                "image_url": base_url(f["url"]), "source_url": g.get("page"),
            })
    return rows


def artwork_rows() -> list[dict]:
    rows = []
    for path in sorted((ROOT / "artwork-pages").glob("*.md")):
        if path.name == "README.md":
            continue
        text = re.sub(r"<!--.*?-->", "", path.read_text(), flags=re.S)
        _, sec = split_sections(text)
        for pos, m in enumerate(PHOTO_LINE.finditer(sec.get("Photographs", ""))):
            g = m.groupdict()
            rows.append({
                "id": photo_id("artwork", path.stem, g["img"]), "origin": "curated", "bucket": "approved",
                "kind": "artwork", "subject": path.stem, "position": pos,
                "title": g["name"], "alt": None, "caption": None, "credit": g["by"],
                "licence": g["lic"], "licence_url": g["licurl"], "image_url": g["img"], "source_url": g["page"],
                "match": g["match"], "note": g["note"].strip() or None,
            })
    return rows


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--push", action="store_true", help="also write the curated photos into the database")
    where = ap.add_mutually_exclusive_group()
    where.add_argument("--local", action="store_true", help="with --push: the local database (default)")
    where.add_argument("--remote", action="store_true", help="with --push: the live database")
    ap.add_argument("--dry-run", action="store_true", help="report what would change, write nothing")
    args = ap.parse_args()

    stamp = now_iso()
    curated = building_rows() + artwork_rows()
    ids = [r["id"] for r in curated]
    if not curated:
        die("no curated photos found in pages/ or artwork-pages/; stopping rather than removing them all")
    if len(ids) != len(set(ids)):
        die("two curated photos got the same id")
    for r in curated:
        r.setdefault("created_at", stamp)
        r.setdefault("decided_at", stamp)

    # Snapshot: replace the curated rows, keep visitor rows as they are.
    old = read_library(SNAPSHOT)[0]["photos"] if SNAPSHOT.exists() else []
    old_curated = {r["id"]: r for r in old if r.get("origin") == "curated"}
    visitors = [r for r in old if r.get("origin") != "curated"]
    new_rows = []
    for r in curated:
        pub = public_row(r)
        # Keep the first-seen dates so a rerun does not churn the snapshot.
        if r["id"] in old_curated:
            for k in ("created_at", "decided_at"):
                pub[k] = old_curated[r["id"]].get(k, pub.get(k))
        new_rows.append(pub)
    added = len(set(ids) - set(old_curated))
    removed = len(set(old_curated) - set(ids))
    print(f"{len(curated)} curated photos ({sum(r['kind'] == 'building' for r in curated)} building, "
          f"{sum(r['kind'] == 'artwork' for r in curated)} artwork): {added} new, {removed} removed")
    if args.dry_run:
        return
    write_library(SNAPSHOT, sorted(visitors + new_rows, key=sort_key), source="snapshot")
    print(f"wrote {SNAPSHOT.relative_to(ROOT)}")

    if args.push:
        which_npx()
        w = Wrangler(remote=args.remote)
        from photos_restore import ensure_schema  # noqa: E402
        cols = ensure_schema(w)
        rows = [{k: v for k, v in r.items()} for r in curated]
        for r in rows:  # first-seen dates from the snapshot, as above
            if r["id"] in old_curated:
                r["created_at"] = old_curated[r["id"]].get("created_at", r["created_at"])
                r["decided_at"] = old_curated[r["id"]].get("decided_at", r["decided_at"])
        sql = upsert_sql(rows, [c for c in cols if c in schema_columns()])
        sql += ("DELETE FROM photos WHERE origin = 'curated' AND id NOT IN ("
                + ", ".join(sql_value(i) for i in ids) + ");\n")
        w.execute_file(sql)
        print(f"wrote {len(rows)} curated photos to the {'live' if args.remote else 'local'} database")


if __name__ == "__main__":
    main()
