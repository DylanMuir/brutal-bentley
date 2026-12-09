# Scripts

All scripts find their files relative to the repo, so they can be run from any folder. The site's content needs no scripts: `site/build.py` reads the Markdown and CSV sources directly (see "Content sources" in the top-level README).

| Script | What it does |
|---|---|
| `osm_footprints.py [campus.osm] [out.geojson]` | Matches OpenStreetMap building outlines to `buildings.csv` and writes `footprints-osm.geojson`. Downloads the area from the OSM API (in tiles, because of its node limit) if no file is given, so a rerun picks up OSM edits made since 1 Dec 2026. Needs `numpy` and `shapely` (`python3 -m pip install -r requirements.txt`) |
| `photos_seed.py` | Imports `photos/curated.csv` into the photo library snapshot `photos/library.json` (`--push --remote` for the live library) |
| `photos_backup.py`, `photos_restore.py` | Back the photo library up to a folder and restore it; `photolib.py` holds their shared code. Details in "Photo library" in the top-level README |
| `dev_phone.sh` | Runs the site and photo backend behind HTTPS tunnels to test on a phone |

Artwork coordinates in `artworks.csv` were read from Curtin's 2026 tour map PDF, georeferenced against the OSM footprints with an affine fit. That one-off script (`tourmap_georef.py`) and the earlier Python data modules that generated the CSV, JSON and Markdown files were retired on 8 Dec 2026; they are in the git history.
