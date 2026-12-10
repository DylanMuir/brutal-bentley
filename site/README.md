# Website

`site/build.py` turns the content in this repo into a static website in `_site/`. It reads the prose in `buildings-pages/`, `essays/` and `artwork-pages/`, the tables `buildings.csv`, `artworks.csv` and `sources.csv` (see "Content sources" in the top-level README), `footprints-osm.geojson` and the photo library (live from the backend, else `photos/library.json`; see "Photo library" in the top-level README) and never writes to them.

```bash
python3 -m pip install -r requirements.txt
python3 site/build.py
python3 -m http.server -d _site 8000
```

Then open http://localhost:8000.

To try photo uploads against a local photo backend, build with `UPLOAD_ENDPOINT=http://localhost:8787 python3 site/build.py` (see `backend/README.md`, "Test it on your own computer").

## Layout

| Path | What it is |
|---|---|
| `build.py` | The generator: assembles each page from its sources (includes, essays, numbered citations), page templates, citation flags, the "richest pages" score |
| `config.json` | Site name, the photo upload endpoint (`null` until the backend exists) and the Cloudflare Turnstile site key for the upload form (`turnstile_sitekey`, `null` for none; see `backend/README.md`, "Turnstile") |
| `static/style.css` | All styling |
| `static/map.js` | Campus map (home and `/map/`) and the small map on each tour page |
| `static/home.js` | Picks the random "Selected buildings" and "Selected artworks" on each visit |
| `static/photos.js` | Places approved visitor photos (built into the page, plus any approved since): hero, beside the text, and the Gallery |
| `static/upload.js` | "Add a photo" on tour pages: reads EXIF GPS, checks distance, posts to the endpoint |
| `static/site.js` | Loaded first on every page: reads the page's settings from its `site-config` JSON block into `window.SITE`. Pages have no inline JavaScript, so the Content-Security-Policy in `_headers` (written by `write_headers()` in `build.py`) can forbid it |
| `static/exifr-lite.umd.js` | exifr 7.1.3 (MIT, `exifr-LICENSE.txt`), served from the site rather than a CDN; `upload.js` uses it to read a photo's GPS |
| `static/tour.js` | Stamp tour: "Collect stamp" on tour pages, the start-a-tour dialog with its cookie notice, and the stamp card at `/tour/`. State is one cookie, `bb_tour` |

## Notes

- **Deploy.** Cloudflare Workers Builds builds and deploys on every push to `main` (build command `pip install "markdown==3.11.4" && python site/build.py _site`, deploy `npx wrangler deploy`, which serves `_site` as set in the root `wrangler.jsonc`); setup is in "Deploying with Workers Builds" in the top-level README. All links are relative, so it works at any address or path.
- **Selected pages.** Each page gets a score: words of building-specific prose (shared context essays excluded), plus 120 per photo (up to 4) and 200 if the architect is named. The home page draws 4 at random from the top quarter of buildings with photos and the top half of artworks.
- **Citations.** Numbered references are drawn as black (primary), outlined red (secondary) or grey (further reading). Artwork pages use the same scheme. `[^bg]` markers and other research notes are never shown; see "Editorial rules for public pages" in the top-level README.
- **Images.** Photographs come from the photo library. Curated ones are hotlinked from Wikimedia Commons and Flickr; visitor photos are served by the backend. Images under a No Derivatives licence are never tinted; tinted ones say "Shown tinted" in the credit.
- **Map.** Base tiles from tile.openstreetmap.org (fine for light use under the OSM tile policy; switch to a paid tile host if traffic grows). Building outlines from `footprints-osm.geojson`, ODbL.
- **Photo location check.** `assets/subjects.json` gives each building's centre and an accepted radius (farthest footprint corner plus 120 m, at least 150 m); artworks use 120 m. The backend uses the same file.
