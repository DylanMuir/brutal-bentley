# Scripts

All scripts find their files relative to the repo, so they can be run from any folder. Outputs are written to the repo root (or `pages/`, `artwork-pages/`).

Setup (only `osm_footprints.py`, `tourmap_georef.py` and `artworks_build.py` need these):

```bash
python3 -m pip install -r requirements.txt
```

## Run order

| Step | Command | Reads | Writes |
|---|---|---|---|
| 1 | `python scripts/osm_footprints.py [campus.osm] [out.geojson]` | `buildings.json`, OSM data (downloaded from the OSM API if no file is given) | `footprints-osm.geojson` |
| 2 | `python scripts/tourmap_georef.py bbox.html` | `footprints-osm.geojson`, word positions from the tour map PDF (`pdftotext -bbox map.pdf bbox.html`, poppler) | `scripts/tourmap_affine.json` |
| 3 | `python scripts/artworks_data.py` | (data in the script) | `scripts/artworks_src.json` (not committed) |
| 4 | `python scripts/artworks_build.py` | steps 1-3, `scripts/artworks_extra.json` | `artworks.json`, `artworks.csv` |
| 5 | `python scripts/artworks_content_build.py` | `artworks.json`, `scripts/artworks_content_data.py` | `artworks-content.json`, `artworks-content.md` |
| 6 | `python scripts/artwork_pages_build.py` | `artworks.json`, `scripts/artworks_content_data.py` | below the marker line in `artwork-pages/*.md`, `artwork-pages/README.md` |
| 7 | `python scripts/pages_build.py` | `buildings.json`, `scripts/pages_data.py` | `building-pages.json`, `building-pages.md` |
| 8 | `python scripts/pages_write.py` | `buildings.json`, `building-pages.json`, `scripts/pages_data.py`, `scripts/prose_*.py` | `pages/*.md`, `pages/README.md` |

Steps 1 and 2 need network access or downloaded inputs. Rerunning step 1 picks up any OSM edits made since 1 Dec 2026, and the API's node limit means it downloads the area in tiles. The committed `tourmap_affine.json` was fitted to the 2026 tour map PDF (URL in `artworks_data.py`).

`buildings.json` / `buildings.csv` (the building list itself) have no build script in this repo.

## Photo library

After step 6 or 8, run `python scripts/photos_seed.py` to bring the curated photos into the photo library snapshot `photos/library.json` (add `--push --remote` to update the live library). `photos_backup.py` and `photos_restore.py` back the library up to a folder and restore it; `photolib.py` holds their shared code. Details in "Photo library" in the top-level README.
