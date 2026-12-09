#!/usr/bin/env python3
"""Import the curated photos (openly licensed photos found online) into the photo library.

Curated photos are listed in photos/curated.csv, one row per photo: kind (building or artwork),
subject (building number or artwork id), position on the page (0 = hero), title, alt text,
caption (the credit line shown on building pages), credit, licence, licence link, image link,
source page, match (artworks: confirmed, probable or possible) and a research note (never shown).
This script turns them into library rows (origin 'curated', bucket 'approved') and gives each a
stable id from kind, subject and image link, so a rerun updates rather than duplicates.

    python3 scripts/photos_seed.py                  # update the snapshot photos/library.json
    python3 scripts/photos_seed.py --push --local   # ...and the local database (npm run dev)
    python3 scripts/photos_seed.py --push --remote  # ...and the live database

Curated rows that are no longer in the page content are removed (from the snapshot, and with
--push from the database). Visitor photos are never touched.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from photolib import (LICENCE_URLS, ROOT, SNAPSHOT, Wrangler, die, now_iso, read_library, sort_key,  # noqa: E402
                      sql_value, upsert_sql, which_npx, write_library, public_row, schema_columns)

CURATED = ROOT / "photos" / "curated.csv"
COLUMNS = ["kind", "subject", "position", "title", "alt", "caption", "credit", "licence", "licence_url", "image_url",
           "source_url", "match", "note"]


def base_url(url: str) -> str:
    return re.sub(r"\?width=\d+$", "", url)


def photo_id(kind: str, subject: str, url: str) -> str:
    return "c-" + hashlib.sha1(f"{kind}:{subject}:{base_url(url)}".encode()).hexdigest()[:12]


def curated_rows() -> list[dict]:
    """Read photos/curated.csv: one row per curated photo, ordered by position within each page (0 = hero)."""
    rows = []
    with open(CURATED, newline="") as f:
        for line, r in enumerate(csv.DictReader(f), start=2):
            r = {k: (v if v != "" else None) for k, v in r.items()}
            missing = [k for k in ("kind", "subject", "image_url") if not r.get(k)]
            if missing or r["kind"] not in ("building", "artwork"):
                die(f"photos/curated.csv line {line}: needs kind (building or artwork), subject and image_url")
            r["position"] = int(r["position"]) if r.get("position") else 0
            if r["kind"] == "building" and not r.get("licence_url"):
                r["licence_url"] = LICENCE_URLS.get(r.get("licence") or "")
            r.update({"id": photo_id(r["kind"], r["subject"], r["image_url"]), "origin": "curated", "bucket": "approved"})
            rows.append(r)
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
    curated = curated_rows()
    ids = [r["id"] for r in curated]
    if not curated:
        die("no curated photos found in photos/curated.csv; stopping rather than removing them all")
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
