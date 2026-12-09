#!/usr/bin/env python3
"""Back up the photo library to a directory: one file per photo, plus an index.

    python3 scripts/photos_backup.py ~/Backups/bentley-photos-2026-12-07 --remote
    python3 scripts/photos_backup.py backup-dir --local          # the local database (npm run dev)

The directory gets:

    index.json      every library row (all columns, all review buckets) and the files that go with it
    index.csv       the same, fewer columns, for a spreadsheet
    photos/<id>.jpg one image per photo: a visitor photo's display JPEG, or a curated photo's image
                    downloaded from where it is hosted (Wikimedia Commons, Flickr)
    originals/<id>.<ext>  the file each visitor actually sent, with its EXIF (visitor photos only)

Rerunning into the same directory only fetches photos it does not have yet. Restore with
scripts/photos_restore.py. The backup holds uploaders' IP hashes and device locations, so keep it
private.

Options:
    --approved-only     only photos in the published library (bucket 'approved')
    --no-curated-files  index curated photos but do not download their images
    --no-originals      skip visitor originals
    --snapshot          also refresh photos/library.json, the public snapshot the site build falls
                        back on when it cannot reach the live library
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from photolib import (CONTENT_EXT, ROOT, SNAPSHOT, Wrangler, public_row, sha256_file, site_endpoint,  # noqa: E402
                      sort_key, which_npx, write_csv, write_library)

USER_AGENT = "BrutalBentleyPhotoBackup/1.0 (static architecture guide; photo library backup)"


def commons_full(url: str, width: int) -> str:
    if "Special:FilePath" in url:
        return url.split("?")[0] + f"?width={width}"
    return url


def download(url: str, dest: Path) -> bool:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read()
                ctype = (r.headers.get("Content-Type") or "").split(";")[0].strip()
            if not ctype.startswith("image/"):
                print(f"  not an image ({ctype}): {url}", file=sys.stderr)
                return False
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
            return True
        except Exception as e:  # network errors, 429s: wait and retry
            print(f"  retry {attempt + 1} for {url}: {e}", file=sys.stderr)
            time.sleep(5 * (attempt + 1))
    return False


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dest", type=Path, help="backup directory (created if missing)")
    where = ap.add_mutually_exclusive_group(required=True)
    where.add_argument("--remote", action="store_true", help="the live database and bucket")
    where.add_argument("--local", action="store_true", help="the local database and bucket used by `npm run dev`")
    ap.add_argument("--approved-only", action="store_true")
    ap.add_argument("--no-curated-files", action="store_true")
    ap.add_argument("--no-originals", action="store_true")
    ap.add_argument("--curated-width", type=int, default=2048, help="width to fetch Commons images at (default 2048)")
    ap.add_argument("--snapshot", action="store_true", help="also refresh photos/library.json")
    args = ap.parse_args()

    which_npx()
    w = Wrangler(remote=args.remote)
    dest = args.dest.expanduser().resolve()
    dest.mkdir(parents=True, exist_ok=True)
    # Photos deleted in the admin or by the retention cron (purged_at set) have no files left; skip them.
    conds = ["bucket = 'approved'"] if args.approved_only else []
    if "purged_at" in w.table_columns():
        conds.append("purged_at IS NULL")
    where_sql = (" WHERE " + " AND ".join(conds)) if conds else ""
    rows = w.query(f"SELECT * FROM photos{where_sql}")
    rows.sort(key=sort_key)
    print(f"{len(rows)} photos in the {'live' if args.remote else 'local'} library")

    # Files already in an earlier backup in this directory are kept, not fetched again.
    prev = {}
    if (dest / "index.json").exists():
        prev = {r["id"]: r.get("files") or {} for r in json.loads((dest / "index.json").read_text()).get("photos", [])}

    missing = 0
    for n, r in enumerate(rows, 1):
        files = {}
        pid = r["id"]
        if r.get("origin", "visitor") == "visitor":
            photo = dest / "photos" / f"{pid}.jpg"
            if photo.exists() or w.get_object(f"display/{pid}.jpg", photo):
                files["photo"] = f"photos/{pid}.jpg"
            if not args.no_originals:
                old = (prev.get(pid) or {}).get("original")
                ext = CONTENT_EXT.get(r.get("content_type") or "", ".bin")
                orig = dest / (old or f"originals/{pid}{ext}")
                if orig.exists() or w.get_object(f"originals/{pid}", orig):
                    files["original"] = str(orig.relative_to(dest))
        elif not args.no_curated_files and r.get("image_url"):
            old = (prev.get(pid) or {}).get("photo")
            if old and (dest / old).exists():
                files["photo"] = old
            else:
                url = commons_full(r["image_url"], args.curated_width)
                ext = Path(url.split("?")[0]).suffix.lower() or ".jpg"
                if ext == ".jpeg":
                    ext = ".jpg"
                photo = dest / "photos" / f"{pid}{ext}"
                if download(url, photo):
                    files["photo"] = f"photos/{pid}{ext}"
                time.sleep(0.5)  # be polite to Wikimedia and Flickr
        if r.get("origin", "visitor") == "visitor" or not args.no_curated_files:
            if "photo" not in files:
                missing += 1
                print(f"  no image file for {pid} ({r.get('kind')} {r.get('subject')})", file=sys.stderr)
        for k, rel in list(files.items()):
            files[k + "_sha256"] = sha256_file(dest / rel)
        r["files"] = files
        if n % 25 == 0:
            print(f"  {n}/{len(rows)}")

    meta = {"source": "live" if args.remote else "local", "endpoint": site_endpoint()}
    write_library(dest / "index.json", rows, **meta)
    write_csv(dest / "index.csv", rows)
    print(f"backed up {len(rows)} photos to {dest}" + (f" ({missing} without an image file, listed above)" if missing else ""))

    if args.snapshot:
        endpoint = site_endpoint()
        pub = [public_row(r, endpoint) for r in rows if r.get("bucket") == "approved"]
        write_library(SNAPSHOT, pub, source="snapshot")
        print(f"refreshed {SNAPSHOT.relative_to(ROOT)} ({len(pub)} published photos)")


if __name__ == "__main__":
    main()
