# Architecture

How Brutal Bentley is put together: where the content comes from, how the static site is built and hosted, and how the photo backend fits in. Written 7 December 2026 from the code in this repository.

## In one paragraph

Brutal Bentley is a static website. Python scripts turn research data on the Bentley campus (building list, artworks, OpenStreetMap outlines, prose) into Markdown pages and JSON files committed to this repo. `site/build.py` turns those into plain HTML, CSS and JavaScript in `_site/`, which GitHub Actions publishes to GitHub Pages. The only server-side part is an optional Cloudflare Worker (`backend/`) that takes visitor photos, runs review (location check, Claude check, manual approval) and holds the photo library that the build reads.

## Diagram

```mermaid
%%{init: {"themeVariables": {"fontSize": "22px"}, "flowchart": {"nodeSpacing": 40, "rankSpacing": 60}}}%%
flowchart LR
  subgraph sources["Sources (research, offline)"]
    S1["Curtin campus map PDF,<br>Curtin Properties, Archives, inHerit"]
    S2["Curtin audio tour map,<br>SoundCloud, artist sources"]
    S3["OpenStreetMap API"]
    S4["Wikimedia Commons, Flickr"]
  end

  subgraph repo["Git repo: data and content"]
    B["buildings.json / .csv"]
    A["artworks.json / .csv"]
    F["footprints-osm.geojson"]
    P["pages/*.md<br>(generated)"]
    AP["artwork-pages/*.md<br>(prose by hand, rest generated)"]
    L["photos/library.json<br>(snapshot)"]
  end

  subgraph scripts["scripts/ (Python)"]
    SC1["osm_footprints.py<br>tourmap_georef.py"]
    SC2["artworks_*.py<br>artwork_pages_build.py"]
    SC3["pages_build.py<br>pages_write.py + prose_*.py"]
    SC4["photos_seed.py<br>photos_backup.py / restore.py"]
  end

  S1 --> B
  S3 --> SC1 --> F
  S2 --> SC2 --> A
  SC2 --> AP
  B --> SC3 --> P
  S4 -. "credits, URLs" .-> P
  S4 -. "credits, URLs" .-> AP
  P --> SC4
  AP --> SC4
  SC4 --> L

  subgraph build["site/build.py"]
    BU["Markdown to HTML,<br>templates, map data,<br>subjects.json"]
  end

  B --> BU
  A --> BU
  F --> BU
  P --> BU
  AP --> BU
  L -. "fallback" .-> BU

  subgraph gh["GitHub"]
    GA["Actions: pages.yml<br>on push, manual, daily 3 am Perth"]
    GP["GitHub Pages<br>_site/"]
  end

  BU --> GA --> GP

  subgraph cf["Cloudflare (backend/)"]
    W["Worker<br>src/index.ts"]
    D1[("D1: photos table<br>= photo library")]
    R2[("R2: originals,<br>display JPEGs")]
    IM["Images binding<br>(HEIC, resize)"]
    AC["Access<br>(guards /admin)"]
  end

  CL["Anthropic API<br>Claude photo check"]

  W --- D1
  W --- R2
  W --- IM
  AC --> W
  W --> CL
  SC4 <-. "wrangler CLI" .-> D1
  D1 -- "/library.json" --> BU
  GP -- "assets/subjects.json" --> W

  V["Visitor browser"]
  V --> GP
  V -- "POST /upload,<br>GET /photos, /img" --> W
  V -- "map tiles" --> OSM["tile.openstreetmap.org"]
  V -- "Leaflet, exifr" --> CDN["unpkg, jsDelivr"]
```

## Layers

### 1. Research data

| File | Made by | Contents |
|---|---|---|
| `buildings.json`, `.csv` | Compiled by hand (no build script) | 99 buildings: number, name, use, dates, architects, grid ref, sources tagged primary or secondary |
| `footprints-osm.geojson` | `scripts/osm_footprints.py` (OSM API, shapely) | 333 building outlines, matched to 96 buildings |
| `scripts/tourmap_affine.json` | `scripts/tourmap_georef.py` (numpy) | Transform from the audio tour map PDF to latitude and longitude |
| `artworks.json`, `.csv` | `scripts/artworks_data.py`, `artworks_build.py` | 30 artworks and gardens with coordinates, audio links, sources |
| `artworks-content.json`, `.md` | `scripts/artworks_content_build.py` | Short artwork content and artist timelines |
| `building-pages.json`, `.md` | `scripts/pages_build.py` | Short building content and the Commons photo set |

### 2. Page content (Markdown)

- **Buildings:** `scripts/pages_write.py` assembles one page per building in `pages/` from `buildings.json`, `building-pages.json` and the prose modules (`prose_a.py`, `prose_b.py`, `prose_c.py` by number range, `prose_context.py` for shared period essays, `prose_tour.py` for "On site" notes). It refuses banned phrasing. `{bg}` tags in the prose are kept for tracking and never rendered.
- **Artworks:** `artwork-pages/*.md` are hand-written above a marker line; `scripts/artwork_pages_build.py` regenerates photos, audio and notes below it.
- Run order and inputs are in `scripts/README.md`.

### 3. Photo library

One list of every photo the site shows: the `photos` table in Cloudflare D1 (`backend/schema.sql`).

- **Curated** rows (Commons, Flickr) are imported from the page Markdown by `scripts/photos_seed.py`, with stable ids. Images stay hotlinked from their source.
- **Visitor** rows arrive through the upload form, with files in R2, and are published when approved.
- `GET /library.json` on the Worker returns approved rows with public columns only. `photos/library.json` in the repo is a snapshot of the same format, used when no backend is reachable.
- `scripts/photos_backup.py` and `photos_restore.py` (shared code in `photolib.py`) copy the library to and from a folder through the `wrangler` CLI.

### 4. Static site build (`site/build.py`)

A single Python script (needs only the `markdown` package). It:

1. Copies `site/static/` to `_site/assets/`, with a content hash on asset URLs for cache busting.
2. Loads the photo library: `PHOTO_LIBRARY` env, else `<upload_endpoint>/library.json`, else `photos/library.json`.
3. Parses each building and artwork Markdown page (sections, glance table, citations, figures) and renders it into a shared HTML template, with citation colours for primary, secondary and further reading, tinted photos, a small map, nearby art, a "Collect stamp" block and the "Add a photo" form.
4. Writes the home page, `/map/`, building and artwork lists, `/tour/` and `/about/`.
5. Writes `assets/map-data.json` (markers and outlines) and `assets/subjects.json` (each subject's position, accepted photo radius, description and reference photos, which the Worker reads).
6. Scores each page (specific prose words, photos, named architect) so the home page can pick "Selected buildings" and "Selected artworks" from the richest pages.

`site/config.json` holds the site name and `upload_endpoint` (null until the Worker is deployed; `UPLOAD_ENDPOINT` env overrides it for a local build). All links are relative, so the site works under a GitHub Pages project path.

### 5. Front end

No framework or bundler: hand-written HTML, one stylesheet and small plain JavaScript files.

| File | Job |
|---|---|
| `style.css` | All styling: large bold Helvetica headings, white space, duotone tints per period |
| `map.js` | Leaflet maps (home, `/map/` with "Near me", the small map on each page) on OpenStreetMap tiles |
| `home.js` | Random "Selected" picks on each visit |
| `photos.js` | Places approved visitor photos (hero, inline, gallery) from the built-in list, plus any approved since the build via `GET /photos` |
| `upload.js` | "Add a photo": camera or library, EXIF GPS via exifr, distance check, terms, `POST /upload` |
| `tour.js` | Stamp tour. State is one cookie, `bb_tour`, with no backend and no location check |
| `bentley-sign-*.woff2` | Quicksand subset, renamed "Bentley Sign" (OFL), for building numbers |

Third-party at run time: Leaflet 1.9.4 (unpkg, with SRI hashes), exifr 7.1.3 (jsDelivr), map tiles from tile.openstreetmap.org, and hotlinked images from Commons and Flickr.

### 6. Photo backend (`backend/`, optional)

A Cloudflare Worker in TypeScript, deployed with Wrangler. Nothing runs until it is deployed and its URL is put in `site/config.json`.

| Piece | Technology | Job |
|---|---|---|
| `src/index.ts` | Workers | Routes: `POST /upload`, `GET /photos`, `/photos.json`, `/library.json`, `/img/<id>`, `/admin` and its API |
| Photo files | R2 | `originals/<id>` (as sent, private), `display/<id>.jpg` (1600 px, GPS removed) |
| Database | D1 (SQLite) | `photos` table: library, review buckets, Claude results |
| Image conversion | Cloudflare Images binding | HEIC and large photos to JPEG |
| `src/access.ts` | Cloudflare Access | Only Dylan's login reaches `/admin`; the JWT is verified again in code |
| `src/claude.ts` | Anthropic SDK, Claude Opus 5.5 | Compares a photo with the page's reference photos: pass or fail with a reason, people flag, interior or exterior, quality 1 to 5 |
| `src/subjects.ts` | fetch | Reads `assets/subjects.json` from the live site (cached 10 minutes) |
| `src/admin.html` | Bundled HTML | Review page |

**Review flow.** Upload, then the Worker checks type, size, rate limit (30 an hour per salted IP hash) and terms, reads EXIF GPS (or the browser's location) and files the photo in **queue** or **geolocate fail**. In `/admin` a photo can be included directly, rejected, or sent to Claude, which moves it to **claude pass** or **claude fail**. Approved photos show at once via `photos.js` and are baked into pages on the next build. Only quality 4 or 5 is shown; exteriors can be the hero. Mural pages take no uploads.

### 7. Hosting and deployment

| What | Where | How |
|---|---|---|
| Static site | GitHub Pages | `.github/workflows/pages.yml`: checkout, Python 3.12, `pip install markdown`, `python site/build.py _site`, upload and deploy |
| Triggers | GitHub Actions | Push to `main`, manual run, and daily at 19:00 UTC (3 am Perth) so newly approved photos are built in without a push |
| Photo backend | Cloudflare | `npm run deploy` (Wrangler); secrets `ANTHROPIC_API_KEY`, `IP_SALT` |

The research scripts are run by hand and their outputs committed; CI runs only `site/build.py`.

## Technologies

| Area | Used |
|---|---|
| Content and data | Markdown, JSON, CSV, GeoJSON |
| Build and data scripts | Python 3 (`markdown`; `numpy`, `shapely` for geodata), poppler `pdftotext` for the tour map |
| Front end | HTML, CSS, vanilla JavaScript, Leaflet, exifr, OpenStreetMap tiles, Quicksand (OFL) |
| Hosting | GitHub Pages, GitHub Actions |
| Backend | Cloudflare Workers (TypeScript), D1, R2, Images, Access; Wrangler; Node.js 22.12+ |
| AI | Anthropic API (Claude Opus 5.5) for photo checks |
| Open data and media | OpenStreetMap (ODbL), Wikimedia Commons and Flickr (Creative Commons) |

## Things to know

- **Circular link between site and Worker.** The build reads the library from the Worker, and the Worker reads `subjects.json` from the built site. Each falls back sensibly (snapshot file; cached copy), so neither blocks the other.
- **Generated files are committed.** Edit prose in `scripts/prose_*.py` or above the marker in `artwork-pages/*.md`, never in `pages/*.md`, then rerun the scripts and the build.
- **Editorial rules** for public pages are in the top-level README.
