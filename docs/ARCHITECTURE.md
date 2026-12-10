# Architecture

How Brutal Bentley is put together: where the content comes from, how the static site is built and hosted, and how the photo backend fits in. Written 7 December 2026 from the code in this repository; updated 8 December 2026 for the Markdown and CSV content sources.

## In one paragraph

Brutal Bentley is a static website. Its content is kept in this repo as Markdown (one folder per building, one file per artwork, shared context essays) and CSV tables (buildings, artworks, sources, curated photos), plus OpenStreetMap outlines. `site/build.py` assembles every page from those sources into plain HTML, CSS and JavaScript in `_site/`, which Cloudflare Workers Builds builds from the private GitHub repo and serves as the static-assets Worker `brutal-bentley`. The only server-side part is an optional Cloudflare Worker (`backend/`) that takes visitor photos, runs review (location check, Claude check, manual approval) and holds the photo library that the build reads.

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

  subgraph repo["Git repo: content sources (edited by hand)"]
    P["buildings-pages/number/<br>description.md, on-site.md<br>+ shared/"]
    E["essays/*.md"]
    AP["artwork-pages/*.md"]
    B["buildings.csv<br>artworks.csv"]
    SR["sources.csv"]
    PC["photos/curated.csv"]
    F["footprints-osm.geojson"]
    L["photos/library.json<br>(snapshot)"]
  end

  subgraph scripts["scripts/ (Python)"]
    SC1["osm_footprints.py"]
    SC4["photos_seed.py<br>photos_backup.py / restore.py"]
  end

  S1 --> B
  S1 --> SR
  S2 --> AP
  S2 --> B
  S3 --> SC1 --> F
  S4 -. "credits, URLs" .-> PC
  PC --> SC4 --> L

  subgraph build["site/build.py"]
    BU["assemble pages, citations,<br>Markdown to HTML, templates,<br>map data, subjects.json"]
  end

  B --> BU
  SR --> BU
  E --> BU
  F --> BU
  P --> BU
  AP --> BU
  L -. "fallback" .-> BU

  subgraph gh["GitHub (private repo)"]
    GR["push to main"]
    GA["Actions: daily-rebuild.yml<br>daily 3 am Perth, manual"]
  end

  subgraph cfp["Workers Builds: site Worker"]
    PB["build: python site/build.py _site<br>deploy: wrangler deploy"]
    GP["bentley.dylan-muir.com<br>static assets _site/"]
  end

  GR --> PB
  GA -- "deploy hook" --> PB
  BU --> PB --> GP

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
  V -- "Leaflet" --> CDN["unpkg"]
```

## Layers

### 1. Tabular data (CSV)

| File | Contents |
|---|---|
| `buildings.csv` | 100 buildings: number, name, use, zone, dates, architects, short "At a glance" values, which context essays to show, heritage, notes |
| `artworks.csv` | 31 artworks and gardens: tour numbers, type, artist, year, medium, location, coordinates, audio link, notes |
| `sources.csv` | Every source cited on the site, by id, with kind (primary, secondary, further reading), title and URL |
| `research-sources.csv` | Sources and images found while compiling the two tables above (not shown on the site) |
| `photos/curated.csv` | Openly licensed photos from Commons and Flickr, imported into the photo library |
| `footprints-osm.geojson` | 333 OpenStreetMap outlines matched to 97 buildings, made by `scripts/osm_footprints.py` (OSM API, shapely) |

### 2. Prose (Markdown)

- **Buildings:** `buildings-pages/<number>-<slug>/description.md` (lead, Architect, Building, Context) and `on-site.md` (walking notes). Passages shared by several buildings are in `buildings-pages/shared/` and pulled in with `{{include: name}}`.
- **Essays:** `essays/<key>.md`, the shared period and type essays; `buildings.csv` says which appear on each building.
- **Artworks:** `artwork-pages/<id>.md`.
- All prose cites with Markdown footnote references, `[^source-id]`, looked up in `sources.csv`; the build numbers them by first use and lists the sources by kind, the same way on building and artwork pages. `[^bg]` marks background knowledge and is never rendered. Formats are in "Content sources" in the top-level README.

### 3. Photo library

One list of every photo the site shows: the `photos` table in Cloudflare D1 (`backend/schema.sql`).

- **Curated** rows (Commons, Flickr) are imported from `photos/curated.csv` by `scripts/photos_seed.py`, with stable ids. Images stay hotlinked from their source.
- **Visitor** rows arrive through the upload form, with files in R2, and are published when approved.
- `GET /library.json` on the Worker returns approved rows with public columns only. `photos/library.json` in the repo is a snapshot of the same format, used when no backend is reachable.
- `scripts/photos_backup.py` and `photos_restore.py` (shared code in `photolib.py`) copy the library to and from a folder through the `wrangler` CLI.

### 4. Static site build (`site/build.py`)

A single Python script (needs only the `markdown` package). It:

1. Copies `site/static/` to `_site/assets/`, with a content hash on asset URLs for cache busting.
2. Loads the photo library: `PHOTO_LIBRARY` env, else `<upload_endpoint>/library.json`, else `photos/library.json`.
3. Assembles each building page from its folder, shared passages, essays and CSV row, numbering citations from `sources.csv`, and each artwork page from its Markdown file and CSV row; checks for unknown ids and banned phrasing; then renders it into a shared HTML template, with citation colours for primary, secondary and further reading, tinted photos, a small map, nearby art, a "Collect stamp" block and the "Add a photo" form.
4. Writes the home page, `/map/`, building and artwork lists, `/tour/` and `/about/`.
5. Writes `assets/map-data.json` (markers and outlines) and `assets/subjects.json` (each subject's position, accepted photo radius, description and reference photos, which the Worker reads).
6. Scores each page (specific prose words, photos, named architect) so the home page can pick "Selected buildings" and "Selected artworks" from the richest pages.

`site/config.json` holds the site name and `upload_endpoint` (null until the Worker is deployed; `UPLOAD_ENDPOINT` env overrides it for a local build). All links are relative, so the site works at any address or path.

### 5. Front end

No framework or bundler: hand-written HTML, one stylesheet and small plain JavaScript files.

| File | Job |
|---|---|
| `style.css` | All styling: large bold Helvetica headings, white space, duotone tints per period |
| `map.js` | Leaflet maps (home, `/map/` with "Near me", the small map on each page) on OpenStreetMap tiles |
| `home.js` | Random "Selected" picks on each visit |
| `photos.js` | Places approved visitor photos (hero, inline, gallery) from the built-in list, plus any approved since the build via `GET /photos` |
| `upload.js` | "Add a photo": camera or library, EXIF GPS via exifr (served from the site, `exifr-lite.umd.js`, MIT), distance check, terms, Turnstile, `POST /upload` |
| `site.js` | Reads the page's settings from its `site-config` JSON block into `window.SITE` (no inline scripts, for the CSP) |
| `tour.js` | Stamp tour. State is one cookie, `bb_tour`, with no backend and no location check |
| `bentley-sign-*.woff2` | Quicksand subset, renamed "Bentley Sign" (OFL), for building numbers |

Third-party at run time: Leaflet 1.9.4 (unpkg, with SRI hashes), Cloudflare Turnstile on the upload form when configured, map tiles from tile.openstreetmap.org, and hotlinked images from Commons and Flickr.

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

**Review flow.** Upload, then the Worker checks type, size, rate limit (30 an hour per keyed IP hash, IPv6 per /64; 300 a day in all), the free-tier caps (`STORAGE_CAP_GB`, default 9 GB of R2 files, and `UPLOADS_PER_MONTH`, default 4,000, both counted in D1; see `backend/README.md`) and terms, reads EXIF GPS (or the browser's location) and files the photo in **queue** or **geolocate fail**. In `/admin` a photo can be included directly, rejected, or sent to Claude, which moves it to **claude pass** or **claude fail**. Approved photos show at once via `photos.js` and are baked into pages on the next build. Only quality 4 or 5 is shown; exteriors can be the hero. Mural pages take no uploads.

### 7. Hosting and deployment

| What | Where | How |
|---|---|---|
| Static site | Worker `brutal-bentley` (static assets only), Workers Builds from the private repo | Config `wrangler.toml` (assets `_site`; `workers.dev` and preview URLs off, so the custom domain `bentley.dylan-muir.com` is the only address). Build command `pip install "markdown==3.11.4" && python site/build.py _site`, deploy `npx wrangler deploy`, build variable `SKIP_DEPENDENCY_INSTALL=1`, watch paths exclude `backend/*`. Workers Logs on. Setup in "Deploying with Workers Builds" in the top-level README |
| Triggers | Workers Builds, GitHub Actions | Each push to `main` builds and deploys whichever Worker's watch paths it touches; preview builds are off. `.github/workflows/daily-rebuild.yml` POSTs the site Worker's deploy hook (secret `CF_DEPLOY_HOOK`) daily at 19:00 UTC (3 am Perth) so newly approved photos are built in without a push |
| Photo backend | Worker `brutal-bentley-photos`, Workers Builds (root directory `backend`) | Deploy `npx wrangler d1 migrations apply bentley-photos --remote && npx wrangler deploy`, watch paths `backend/*`; Workers Logs on; `npm run deploy` by hand still works. Secrets `ANTHROPIC_API_KEY`, `IP_SALT` |

The research scripts are run by hand and their outputs committed; the site build runs only `site/build.py`.

## Technologies

| Area | Used |
|---|---|
| Content and data | Markdown, CSV, GeoJSON, JSON (photo library) |
| Build and data scripts | Python 3 (`markdown`; `numpy`, `shapely` for OSM footprints) |
| Front end | HTML, CSS, vanilla JavaScript, Leaflet, exifr, OpenStreetMap tiles, Quicksand (OFL) |
| Hosting | Cloudflare Workers static assets and Workers Builds (built from GitHub), GitHub Actions (daily rebuild trigger) |
| Backend | Cloudflare Workers (TypeScript), D1, R2, Images, Access; Wrangler; Node.js 22.12+ |
| AI | Anthropic API (Claude Opus 5.5) for photo checks |
| Open data and media | OpenStreetMap (ODbL), Wikimedia Commons and Flickr (Creative Commons) |

## Things to know

- **Circular link between site and Worker.** The build reads the library from the Worker, and the Worker reads `subjects.json` from the built site. Each falls back sensibly (snapshot file; cached copy), so neither blocks the other.
- **No generated content is committed.** Every page is assembled at build time from the Markdown and CSV sources, so each fact is edited in one place.
- **Editorial rules** for public pages are in the top-level README.
