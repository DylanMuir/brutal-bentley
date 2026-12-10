# Brutal Bentley: the architecture of Curtin's Bentley campus

A static website, and the research data behind it, describing every building and the public artworks and gardens on Curtin University's Bentley campus (including the Curtin buildings in Technology Park). Each building and artwork page is written as a self-guided architectural tour.

How the site is built, hosted and fed with data, and the technologies used: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

Last updated 8 December 2026.

## Contents

1. [The website](#the-website)
2. [Building and running it](#building-and-running-it)
3. [Content sources](#content-sources)
4. [Photo library](#photo-library)
5. [Repository layout](#repository-layout)
6. [Data and content](#data-and-content)
7. [Editorial rules for public pages](#editorial-rules-for-public-pages)
8. [Research gaps and open questions](#research-gaps-and-open-questions)

## The website

| Page | What it does |
|---|---|
| Home | Campus map with buildings and artworks marked, plus four random "Selected buildings" and "Selected artworks", drawn on each visit from the richest pages only (see "Selected pages" in `site/README.md`) |
| Map (`/map/`) | Full-screen campus map; "Near me" (tab bar) centres it on your location |
| Buildings, Artworks | Full lists of all 100 buildings and 31 artworks and gardens |
| Building pages | Lead, at a glance, architect, building, "On site: what to look for", architectural and historical context essays, photographs, a small map, nearby art, photo upload, numbered sources |
| Artwork pages | Lead, at a glance, the work, the artist (gardens: the garden, designers and custodians), Curtin's audio description, map, photo upload (not for murals), numbered sources |
| Tour (`/tour/`) | Stamp-collecting tour (below) |
| About | How sources are marked, photo credits, fonts, visitor photo terms, the tour cookie |

Design: large bold Helvetica headings bleeding off the page, lots of white space, tinted (duotone) photographs as backgrounds and inline images. Building numbers are set in Quicksand, subset and renamed "Bentley Sign" as its OFL licence requires.

### Stamp tour

Visitors start a tour, then press "Collect stamp" on each building or artwork page. There are 131 stamps: 100 buildings and all 31 artworks. Each artwork has a site number (`num`): audio tour stops keep 1-25, Spiritual Garden is 26, the small WAIT logo by the Koi Pond 27, the large WAIT logo sculpture 28 and the three 2016 murals left off Curtin's 2026 tour 29-31 (Dylan, 9 Dec 2026: they are full tour stops on this site). Stamps show only a ring and the number: buildings a double ring in Bentley Sign, artworks a dotted ring in Helvetica, inked in the page's period colour.

State is one cookie, `bb_tour` (`1|<start yyyymmdd>|<name>|<key>.<day base36>~...`, keys `b<number>` or `a<artwork id>`), set only when a tour starts. There is no backend and no location check (honour system). Code: `site/static/tour.js` and `collect_block`, `INKS` and `write_tour` in `site/build.py`.

### Visitor photos

"Add a photo" on building and artwork pages (`site/static/upload.js`):

- **Take a photo**: phones and tablets use the native camera (`capture="environment"`); desktop browsers get an in-page camera dialog (`getUserMedia`, switch camera, file fallback) and use the device's location, since those shots have no EXIF.
- **Choose from library**: `accept="image/*"`, so iOS and Android show their photo picker. iOS strips GPS from picked photos unless Location is turned on under Options in the picker; the form says so.
- The form reads EXIF GPS, checks the distance from the building (limits in `assets/subjects.json`), and asks the visitor to accept the photo terms (wording in `UPLOAD_TERMS` in `site/build.py`).
- While `site/config.json` has `"upload_endpoint": null` (as now), the form says submissions are not open yet.

Photos go to the Cloudflare Worker in `backend/`, which sorts them into review buckets: **queue**, or **geolocate fail** if the photo's location is outside the limit. The private `/admin` page (behind Cloudflare Access) lets you **Include** a photo directly, **Reject** it, or **Check with Claude**, which compares it with the page's existing photos and moves it to **claude pass** or **claude fail** with a reason. Claude also sorts photos as interior or exterior and rates quality 1-5. An approved photo joins the [photo library](#photo-library) and is built into the page on the next site build; until then the page fetches it from the backend. Only high-quality photos are shown: the best exterior views take turns as the page hero, others go beside the text and in the gallery (`site/static/photos.js`).

**Debug Claude.** Every photo in the queue and Claude buckets has a Debug Claude button showing the exact request the check sends. `backend/scripts/claude-debug.mjs <photo-id> [--api | --claude-code]` replays it locally. Details in `backend/README.md`.

Murals take no visitor photos: a photo of a mural reproduces the artist's work, and Australian freedom of panorama (Copyright Act s65) covers sculptures, not murals.

## Building and running it

Requirements: Python 3.10+ (`python3 -m pip install -r requirements.txt`); Node.js 22.12+ for the backend only.

**Site only:**

```bash
python3 site/build.py              # writes _site/ (or pass an output folder)
python3 -m http.server -d _site 8000
```

**After editing content** (see [Content sources](#content-sources)), just build again. After editing `photos/curated.csv`, run `python3 scripts/photos_seed.py` first. Refreshing the OpenStreetMap footprints is covered in `scripts/README.md`.

**With the photo backend locally:** start the Worker (`cd backend && npm install && npm run db:init:local && npx wrangler dev`), then build with `UPLOAD_ENDPOINT=http://localhost:8787 python3 site/build.py` and serve as above. `backend/README.md` covers local testing, deployment to Cloudflare, Access, secrets and switching uploads on.

**On your phone:** `scripts/dev_phone.sh` does all of the above in one go and prints a link to open on your phone. It puts the site and the backend behind two free Cloudflare quick tunnels (`https://<random>.trycloudflare.com`, needs `brew install cloudflared` but no Cloudflare account), because phones allow the in-page camera and location only on HTTPS pages. It loads the curated photos into the local database, starts the Worker with `SITE_URL` set to the site's tunnel, builds into `_site_dev/` and serves it. The phone needn't be on the same Wi-Fi. Review uploads on the computer at http://localhost:8787/admin. Ctrl-C stops everything; the links change on every run.

**Deploy.** Both halves are deployed by Cloudflare Workers Builds from the private GitHub repo on every push to `main`: the static site as the Worker `brutal-bentley`, and the photo backend as the Worker `brutal-bentley-photos`. All links are relative. Setup is in [Deploying with Workers Builds](#deploying-with-workers-builds) below.

### Deploying with Workers Builds

Cloudflare no longer offers separate Pages projects in the dashboard, so the site is a Worker that serves only static assets. One repo feeds two Workers Builds projects, each with its own root directory, commands and watch paths ([Cloudflare: advanced setups](https://developers.cloudflare.com/workers/ci-cd/builds/advanced-setups/)). Each push to `main` runs that project's build command, then its deploy command ([Cloudflare: Builds configuration](https://developers.cloudflare.com/workers/ci-cd/builds/configuration/)).

| | Site | Photo backend |
|---|---|---|
| Worker | `brutal-bentley` | `brutal-bentley-photos` |
| Config | `wrangler.toml` (repo root) | `backend/wrangler.toml` |
| Root directory | (blank, the repo root) | `backend` |
| Build command | `pip install "markdown==3.11.4" && python site/build.py _site` | (blank) |
| Deploy command | `npx wrangler deploy` | `npx wrangler d1 migrations apply bentley-photos --remote && npx wrangler deploy` |
| Build watch paths | include `*`, exclude `backend/*` | include `backend/*` |
| Preview builds | off | off |
| Address | `https://bentley.dylan-muir.com/` (custom domain only; `workers.dev` off) | `https://brutal-bentley-photos.dylan-personal-b09.workers.dev/` |

**One-time setup** (Cloudflare dashboard, **Workers & Pages**):

1. Site: the `brutal-bentley` Worker is already connected to the repo. Under **Settings > Build**, check the commands above, add the watch path exclude `backend/*` ([Cloudflare: build watch paths](https://developers.cloudflare.com/workers/ci-cd/builds/build-watch-paths/)), and untick **Enable Preview Builds** under **Branch control** ([Cloudflare: build branches](https://developers.cloudflare.com/workers/ci-cd/builds/build-branches/)).
2. Site build variables (**Settings > Build > Variables and secrets**): `SKIP_DEPENDENCY_INSTALL=1`, so the automatic install does not pull `numpy` and `shapely` from `requirements.txt` (only `scripts/osm_footprints.py` needs them). Optionally `PYTHON_VERSION=3.12`; the build image defaults to 3.14 ([Cloudflare: build image](https://developers.cloudflare.com/workers/ci-cd/builds/build-image/)). Leave `PHOTO_LIBRARY` unset: the build reads `<upload_endpoint>/library.json` from the live Worker.
3. Backend, once only, from your machine: `cd backend && npm run db:baseline`. Migrations `0002` to `0005` were first applied with `wrangler d1 execute`, which does not record them in D1's `d1_migrations` table, so `migrations apply` would run them again and fail. The script records every migration whose columns are already there and leaves the rest for the deploy step. Safe to re-run; `npx wrangler d1 migrations list bentley-photos --remote` shows what is still pending.
4. Backend: open the existing `brutal-bentley-photos` Worker, **Settings > Build > Connect** this repo, with root directory `backend`, the deploy command and watch path above, and preview builds off. Cloudflare installs `backend/package.json` (Wrangler 4.171.0) before the deploy command. Secrets set with `wrangler secret put` stay in place across deploys. If the migrations step fails on permissions, give the build's API token D1 edit access (**Settings > Build > API token**).

From then on a new migration is just a new numbered file in `backend/migrations/`: the next push applies it before the new code goes live. In CI Wrangler skips the confirmation and still takes a backup; a failed migration is rolled back ([Cloudflare: D1 commands](https://developers.cloudflare.com/workers/wrangler/commands/d1/), [D1 migrations](https://developers.cloudflare.com/d1/reference/migrations/)). `npm run deploy` in `backend/` still works by hand.

**Security headers.** The build writes `_site/_headers` (`write_headers()` in `site/build.py`). The site Worker has no script, so every response is a static asset and gets these headers: a Content-Security-Policy (scripts only from the site itself, Leaflet's pinned copy on unpkg and Cloudflare Turnstile; no inline JavaScript), `X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy` and `Permissions-Policy` ([Cloudflare: static assets headers](https://developers.cloudflare.com/workers/static-assets/headers/)). Headers do not apply to responses a Worker script builds, so if the site Worker ever gains a script, set them there. If you add a script, image host or API, add it to the CSP. Page data reaches the scripts as `<script type="application/json">` blocks read by `site/static/site.js`. The security review is `docs/SECURITY-REVIEW.md`.

**Logs.** Both configs turn on Workers Logs (`[observability]`, every request, invocation logs on), viewable in each Worker's **Observability** tab and kept 7 days ([Cloudflare: Workers Logs](https://developers.cloudflare.com/workers/observability/logs/workers-logs/)). The site Worker has no script, and the docs don't say whether pure static-asset requests are logged, so expect little there.

**Previews.** Both Workers set `preview_urls = false` and have preview builds turned off, so no branch or version gets a public address. If previews are ever turned on, they are public unless protected with Cloudflare Access, and uploads would not work from them, since the backend accepts uploads only from `SITE_URL` ([Cloudflare: previews](https://developers.cloudflare.com/workers/previews/)).

**Daily rebuild.** In the site Worker, **Settings > Builds > Deploy Hooks**, create a hook (name `daily`, branch `main`). POSTing to its URL starts a build; it needs no other authentication, so treat it as a secret ([Cloudflare: deploy hooks](https://developers.cloudflare.com/workers/ci-cd/builds/deploy-hooks/)). Save it in GitHub as the repository secret `CF_DEPLOY_HOOK`; `.github/workflows/daily-rebuild.yml` POSTs to it every day at 3 am Perth time, and on demand from the Actions tab. To rebuild by hand: `curl -X POST "<hook URL>"`.

**Custom domain.** The site's address is `bentley.dylan-muir.com`, a custom domain on the `brutal-bentley` Worker. Uploads work only from there: the backend's `SITE_URL` names it, and the backend refuses uploads from any other origin. The site's `workers.dev` address is off (`workers_dev = false` in `wrangler.toml`), so the custom domain must stay attached to the Worker (**Settings > Domains & Routes**): attach it before the first deploy with this setting, or the site has no address. If the address ever changes, change `SITE_URL` in `backend/wrangler.toml` in the same push, so the backend accepts uploads from the new address and reads `assets/subjects.json` from it.

**Notes.**
- Removing the GitHub App's access stops new builds; the last deployment stays online.
- Rebuilding right after each photo approval would need the backend to POST the deploy hook (a secret such as `DEPLOY_HOOK_URL`); not built, since `photos.js` already shows approved photos between builds. The backend's existing daily cron could also POST it, replacing the GitHub workflow.

## Content sources

All prose is Markdown and all tables are CSV. `site/build.py` assembles every page from these files at build time; nothing in between is generated or committed, so each fact lives in one place.

| Path | What it holds |
|---|---|
| `buildings-pages/<number>-<slug>/description.md` | The building's prose: lead paragraph, then `## Architect`, `## Building` and `## Context` (each optional). The folder name is the page's web address |
| `buildings-pages/<number>-<slug>/on-site.md` | "On site: what to look for" walking notes (optional) |
| `buildings-pages/shared/<name>.md` | Passages used on several building pages (Vin Davies, Brand Deykin and Hay, the Design and Art Precinct, Kurrajong Village, Technology Park and others), pulled in with `{{include: <name>}}` |
| `essays/<key>.md` | Context essays: `# Title`, then the text. Each building lists its essays in the `essays` column of `buildings.csv`; the first sets the page's colour |
| `artwork-pages/<id>.md` | The artwork's prose: a lead line, then sections such as `## The work` and `## The artist`. The title comes from `artworks.csv` |
| `buildings.csv` | One row per building: number, name, other names, use, zone, map grid, lift, year built and architect (research values), `date_display` and `architect_display` (short public values for "At a glance", used instead when set), essays, notable features, heritage, notes |
| `artworks.csv` | One row per artwork or garden: id, status, tour numbers (2026 and 2021 maps), type, title, artist, year, medium, programme, location, coordinates and how they were found, audio link, notes |
| `sources.csv` | Every source cited on the site: id, kind (`primary`, `secondary` or `further` reading), title, URL |
| `research-sources.csv` | Sources and images found while compiling `buildings.csv` and `artworks.csv`, tagged primary or not (not shown on the site) |
| `photos/curated.csv` | Curated photos (Commons, Flickr); see [Photo library](#photo-library) |

**Citations.** All prose (buildings, shared passages, essays and artworks) cites with Markdown footnote references, `[^source-id]`, placed where the citation belongs (several in a row, as in `[^a][^b]`, make one citation). The build looks each id up in `sources.csv`, numbers sources by first use on the page, draws them as `[1, 2]` markers and lists them under Sources, grouped by kind. Do not write footnote definitions: the build makes the Sources list. `[^bg]` marks background knowledge or inference: kept for tracking, never shown.

**Checks.** The build stops on an unknown source id, include, essay, building or artwork, and warns about em or en dashes and banned phrasing.

**Adding a page.** A building: a row in `buildings.csv`, a folder `buildings-pages/<number>-<slug>/` with `description.md`, and any new sources in `sources.csv`. An artwork: a row in `artworks.csv` and `artwork-pages/<id>.md`.

## Photo library

Every photo the site shows is in one photo library: the `photos` table of the photo backend's database (Cloudflare D1, schema in `backend/schema.sql`), with visitor photo files in its R2 bucket. Each row keeps the photo's credit, licence and licence link, source page, image link, EXIF date and location, and for visitor photos the review history.

- **Curated photos** (Wikimedia Commons and Flickr) are listed in `photos/curated.csv`: kind, subject (building number or artwork id), position on the page (0 is the hero), title, alt text, caption, credit, licence and licence link, image link, source page, match (artworks: confirmed, probable or possible) and a research note. `scripts/photos_seed.py` imports them as `curated` rows with stable ids. They stay hotlinked from their source.
- **Visitor photos** arrive through "Add a photo". They are in the library from the start, in a review bucket, and are published when approved in `/admin` (bucket `approved`).
- **The site build** (`site/build.py`) reads the published library from `<upload_endpoint>/library.json` on the live backend. If no backend is set up or it cannot be reached, it uses `photos/library.json`, a snapshot of the library kept in the repo. `PHOTO_LIBRARY=<url, .json file or backup folder>` overrides both. The build never reads `photos/curated.csv` directly.
- **Daily rebuild.** `.github/workflows/daily-rebuild.yml` asks Workers Builds to rebuild the site every day at 3 am Perth time, so newly approved photos are built in without a push (see [Deploying with Workers Builds](#deploying-with-workers-builds)). GitHub may run it late at busy times, and pauses schedules on repos with no activity for 60 days (re-enable on the Actions tab).

| Task | Command |
|---|---|
| Import curated photos after editing `photos/curated.csv` | `python3 scripts/photos_seed.py` (snapshot only); add `--push --remote` for the live library or `--push --local` for the local one |
| Back up | `python3 scripts/photos_backup.py <folder> --remote` |
| Restore | `python3 scripts/photos_restore.py <folder> --remote` |
| Refresh the repo snapshot | `python3 scripts/photos_backup.py <folder> --remote --snapshot` |

Use `--local` instead of `--remote` for the database `npm run dev` uses. The scripts run `wrangler` in `backend/`, so run `npm install` there first, and `npx wrangler login` for `--remote`.

**Backup folder.** `index.json` (every row, all columns and review buckets, with SHA-256 checksums of the files), `index.csv` (the same for a spreadsheet), `photos/<id>.jpg` (one image per photo: a visitor photo's display JPEG, or a curated photo downloaded from its source at 2048 px), and `originals/<id>.<ext>` (what each visitor actually sent, EXIF included). Running a backup into the same folder again only fetches new photos. The backup holds uploaders' IP hashes and device locations, so keep it private. Options: `--approved-only`, `--no-curated-files`, `--no-originals`.

**Restore.** Adds or updates every row in the backup (matching on id), puts visitor files back into the bucket after checking their checksums, and creates the table or adds missing columns first. `--replace` also deletes photos that are not in the backup (it asks first), `--no-files` restores rows only, `--dry-run` changes nothing. Curated photos' downloaded copies stay in the backup, since the site hotlinks them.

## Repository layout

| Path | What it is |
|---|---|
| `docs/ARCHITECTURE.md` | Architecture overview: data flow, build, hosting, backend, technologies, with a diagram |
| `site/` | Static site generator (`build.py`), `config.json`, CSS, JS, fonts. See `site/README.md` |
| `backend/` | Cloudflare Worker for photo uploads, review, the Claude check and the photo library. See `backend/README.md` |
| `buildings-pages/`, `essays/`, `artwork-pages/` | Prose sources (Markdown). See [Content sources](#content-sources) |
| `buildings.csv`, `artworks.csv`, `sources.csv`, `research-sources.csv` | Tabular data (CSV) |
| `photos/curated.csv` | Curated photos, imported into the photo library by `scripts/photos_seed.py` |
| `photos/library.json` | Snapshot of the published photo library, used by the build when the backend is not reachable |
| `scripts/` | OSM footprints, photo library scripts, phone test script. See `scripts/README.md` |
| `footprints-osm.geojson` | Building outlines from OpenStreetMap |
| `sources/` | Notes on individual sources (e.g. Curtin's history timeline) |

## Data and content

**Buildings (`buildings.csv`).** 100 entries: 71 indexed Bentley campus buildings (4 in the Exchange precinct), the Yarning Circle (S51, added 10 Dec 2026 at Dylan's request), 7 student residences, 6 unnamed map labels (117, 125A, 127, 153, 154, 155), B316 (under construction, due 2027) and 14 Curtin buildings in Technology Park. Numbers, names, uses and grid references are from the Curtin Perth Campus Map v26 (19 Jan 2026). Every research source (`research-sources.csv`) is tagged primary (Curtin, Curtin Archives, Curtin Properties, inHerit, plaques) or secondary (architects, builders, AIA, ArchitectureAU, Business News, Wikipedia). Sources searched: all Curtin Archives and 50 Years posts; every Curtin Properties project and news page; Curtin news; Curtin's history timeline (`sources/curtin-history-timeline.md`); inHerit (places 14873 whole campus, 27333 Perth Hockey Stadium, 03523, 02021 Technology Park; nothing on the State Register).

**Building pages (`buildings-pages/`).** About 1,000 words each in an academic register, cited `[n]` to a list split into primary, secondary and further reading. Opening dates from plaques photographed on Commons: 004 (1997), 108 (2011), 201 (26 Mar 1971), 204 (Nov 1974), 205 (6 May 1977), 211 (4 Aug 1994), 304 (7 Dec 2016), 311 (26 Jul 1980), 312 (15 Jun 1990), 401 (17 Nov 1972), 408 (10 Jun 2005). The "On site" notes were compiled from Commons photographs, plaques and OpenStreetMap, not a site visit.

**Photographs.** Building photos are from Wikimedia Commons (about 690 files under Category:Curtin University, nearly all by Orderinchaos, CC BY-SA 4.0 or CC BY 4.0). Artwork photos are from Commons and Flickr (some Flickr ones are non-commercial). All are hotlinked and credited, and held in the [photo library](#photo-library); CC BY-SA derivatives (the tinted versions count) must stay CC BY-SA, and No Derivatives images are never tinted. Commons, Flickr and Openverse are not reachable from Claude's cloud container; use the desktop app's built-in browser.

**Artworks (`artworks.csv`, `artwork-pages/`).** The 25 stops on Curtin's 2026 audio tour map, the Spiritual Garden, the two WAIT logos (a small one by the Koi Pond and the large sculpture by Jack Finney Lake) and 3 murals from the 2021 map that are gone from the 2026 one (`status: removed_from_tour`; the site no longer treats them differently, the status only orders their numbers last). 16 murals and (H)EARTH come from FORM's PUBLIC Campus 2016 festival. Coordinates come from the tour map georeferenced against OSM (median error about 15 m). Howard Taylor dates are from John Curtin Gallery pages. The goo.gl links printed on the tour maps are dead; audio links point to Curtin's SoundCloud playlist.

**Footprints (`footprints-osm.geojson`).** 333 OSM polygons (ODbL 1.0: credit "© OpenStreetMap contributors" with a link to openstreetmap.org/copyright; share modified data under ODbL). Matches 97 of the 100 buildings: 84 by OSM tags (including S51, way 952509578 "S51 - Yarning Circle"), 13 by georeferencing the campus map PDF (`list_match: campus-map-v26`, with `match_confidence`: high for 217, 601, 603, 605, 610, 611, 614, 616, 619, 620; medium for 602 and 125A; low for 604). MazeMap (campus 296) has better outlines, but its terms prohibit extraction without a written agreement.

## Editorial rules for public pages

Everything rendered on the website is client-facing. Research notes belong in this README, not on the site.

- No researcher-facing text on any page: no source conflicts, coverage gaps, "not confirmed" or "unverified" notes, suggestions to contact Curtin Archives or the John Curtin Gallery, or remarks about what was or was not found. Where a fact is unknown, leave it out (empty table rows and empty architect sections are dropped). Where sources conflict, use the best primary source and log the conflict below.
- Ordinary hedges that a visitor can read ("probably designed by the PWD", "a visitor's guide describes...") are fine.
- `[^bg]` in the prose sources marks background knowledge or inference. It is kept in the Markdown for tracking and is not rendered.
- Keep citations, footnotes and photo credits.
- No em-dashes; no "is not X. It is Y" or "Not because" phrasing (the build warns about these). Say "Bentley campus", never "Main campus".

## Research gaps and open questions

Moved here from the public pages on 7 December 2026. The best single lead for building history is the Curtin Archives' architectural plans and photograph collections, which are not online. For artworks it is the John Curtin Gallery's collection records (no public online catalogue) and Curtin's audio descriptions, which have not been transcribed.

### Architects and dates

- **WAIT-era attributions are inferred.** Curtin credits Vin Davies (PWD) with WAIT's first buildings but names only the TL Robertson Library (105) directly. Davies or PWD authorship is inferred from date, materials and position for 101/102 (original building), 103, 202/203/212 (originals), 301, 302, 303, 305 and the pages built on the `PWD_PROBABLE` text. 201 is attributed to Davies by ArchitectureAU (secondary) only. inHerit names "Physics buildings", an "Architecture Building" and a "Social Science Building" without numbers; the match of the Physics buildings to 301 is unconfirmed.
- **No architect or date found:** 003, 004, 104, 107, 109, 110, 112, 114, 115, 116, 118, 119, 125A, 127, 128, 129A, 129C, 135, 136, 153 (present enclosure), 154, 155, 200B, 211 (architect), 500, 510, Curtin Stadium (111), and Technology Park 601-609, 611, 612, 614, 616, 619, 620 (no public source pairs most of these numbers with street addresses). 109 and 209 are undated; 209's brick and precast trim suggest the 1980s or 1990s.
- **100:** the JCPML history describes the Chancellery as the northern building of the John Curtin Centre; that it is Building 100 is inferred.
- **106 Guild precinct:** inHerit attributes a "Guild Bldg" to Gus Ferguson and lists "Gus Furguson" (sic) from 1965 without saying which building. Sub-buildings 106A-G are undated.
- **314:** the Philip Cox Etherington Coulter and Jones attribution and the 1993 date come only from a Midland Brick case study.
- **402:** inHerit lists Cameron, Chisholm and Nicol for a "School of Business and Administration"; the match to 402 is inferred.
- **431, 433:** individual architects not confirmed; Exchange Stage 01 architects were Wardle, nettletontribe and six degrees, with Christou Design Group as precinct architect.
- **613 ARRC:** the campus map's "AARC" is assumed to be the ARRC. Christou Casella and Jee is suggested by Peter Christou's evidence to the 1999 Public Works Committee, not confirmed in its verbatim text.
- **200B:** relationship to the John Curtin Centre unknown.

### Names, uses and features

- Unexplained names: Rotary House (114), Guild House (116), Japan House (128), George James House (136; who George James was), the Davis Building and Phillips Theatre (302), Watson Lecture Theatres (307).
- Purpose unconfirmed: 125A (possibly linked to the grounds nursery), 129A Green Electric Energy Park and 129C NGL Bore Facility (no published description), 126 Field Trial Area (history and projects).
- 201: the sandstone-coloured arch of carved figures on the north forecourt, in front of Cyclops, is unidentified.
- 410: the cylindrical glass and steel tower with orange blades near Building 108 is unidentified (artwork, stair or services).
- 117: the 2022 facade screen is said to echo the Robertson Library; no photo confirms how it was built.
- 502A-C: date and construction (possibly modular) unknown.
- Visitor access and opening hours not checked: 102, 105 upper floors, 200A gallery and JCPML exhibitions, 202 exhibitions, 215, 410 atrium.

### Photographs and on-site notes

- No openly licensed photograph found for 003, 004 (exterior; only the plaque), 107, 110, 125A, 127, 154, 155, 203, 405, 510 and most Technology Park buildings. Their appearance is not described.
- Building 216 name: shown as "Engineering Pavilion" at Dylan's direction (10 Dec 2026). Curtin's campus map and access map v26.1 (Feb 2026) list 216 as "Lyn Beazley Academy" and 215 as "Engineering Pavilion"; TRCB calls 216 "Engineering Building 216"; OpenStreetMap labels 216 "Engineering Pavilion". 215 and 216 now share a name on the site; 215's name is unconfirmed.
- Photos too low-resolution to describe materials: 210, 211, 212, 213, 216. The single photo of 206 does not show which parts are 206.
- Kurrajong Village photos (114, 118, 128, 136) do not identify individual houses.
- Photo licences for 420 and 433 are inferred from the Commons category (photographer's usual CC BY-SA 4.0); check before relying on them.
- No public domain 1960s-70s photographs found; Curtin Archives photos are not openly licensed.
- 316 is still a construction site in OSM; 609 and 612 are not drawn in OSM.
- The "On site" notes describe buildings directly but were compiled from Commons photographs (often 2005 or 2022-24), not a site visit. Details may have changed; a walk-through would confirm them.
- Some artwork photos are shown with only a "probable" or "possible" identification (from location and appearance); the label is no longer displayed, so check these.

### Source conflicts (site uses the value shown first)

- 311 opening date: plaque says 26 July 1980; the Commons caption says June.
- 316 floor area: Curtin Properties about 20,000 m2; other sources more than 22,000 m2.
- Curtin Stadium date and ARRC opening year: see each entry's notes in `buildings.csv`.
- Spiritual Garden location: 2026 tour map north of Building 310 near 404 (used); 2022 Curtin article between 307 and 308; 2023 article courtyard of 401. It may have moved, or the sources may describe different spaces.
- Howard Taylor's honorary doctorate from Curtin: sources disagree on the year; also "WA Citizen of the Year" vs "State Living Treasure" at the end of the 1990s.
- Kalamaras: a visitor's guide spells the name "Kalamaris" and calls him a Curtin graduate; Curtin uses "Kalamaras". The graduate claim is unconfirmed.

### Artworks and artists

- **Three Figures (Kalamaras):** no date, material or provenance; the artist has died but no date found. Leads: John Curtin Gallery records, Perth's Greek community.
- **Loco Form (Lou Lambert):** no date, material or acquisition details. The locomotive and Pilbara reading is interpretive.
- **Mardarburdar Alignment II:** the artist "David Jones" is only possibly David John Jones (b. 1943, Prints and Printmaking Australia), who may have run WAIT's sculpture course (from a summary of Lambert's oral history). Only the opening of the Artlink article was read. Mardarburdar Hill, the spring and their meaning rest on one blog. Whether the work relates to the Kujal Kela and Djiridji song lines is unknown. Ask the John Curtin Gallery.
- **Way Through (Taylor):** materials and dimensions not recorded online. The fallen-tree inspiration and Brett Taylor's re-fabrication are from secondary sources.
- **Campus Current (Liam Dee):** no artist's statement, website or CV; the largest artist gap. Ask the artist or FORM. The reading on the page rests on the title and the artist's later work.
- **Joussour (Jabbari):** the claim that the text quotes Randolph Stow comes from one blog. Jabbari's website showed only a holding page (Dec 2026).
- **Thin or secondary-only biographies:** Jabbari, Tellas (website unreachable; a 2016 "Albany" work on Wikipedia may be in WA), Rustam QBic (website unreachable; 2023-24 Norway murals unverified), Jessee Lee Johns (no current website).
- **Amok Island and Kyle Hughes-Odgers:** the Curtin murals are not listed on the artists' own sites; attribution rests on FORM's map and Curtin's records.
- **Descriptions from one visitor's guide blog (secondary):** Borondo's Limits (hidden message), Criddle, Tellas (Pinnacles), Welsh (community script), Way Through, Mardarburdar.
- **Removed murals:** whether MILLO's From Her To Eternity, Chris Nixon's Outside In (in place in a Nov 2018 photo) and QBic's Sailor Story survive is unconfirmed.
- **WAIT logo:** two objects, two pages. The small logo on the wall of Building 102 beside the Koi Pond (`wait-logo`) is located from Dylan's site visit; a photo is to come. The large sculpture (`wait-logo-sculpture`) is positioned from Dylan's Apple Maps mark (8 Dec 2026), georeferenced to about 20-30 m; no Curtin source gives its location. Maker, fabrication date and material of both unknown; the Archives article dates the large sculpture only by a c.1979 photo. David Walker's birth date and jewellery practice not found.
- **Gardens:** no designer or establishment date for the Edible, Japanese, Malaysian, Mediterranean, Native, Shade or Spiritual gardens. The Japanese Garden's 1972 date comes from the Hidden Treasures map without a source. The Malaysian Garden's naming reading is general knowledge. James Giddy (Spiritual Garden murals) not researched. The Japanese-to-Spiritual Garden "sound walk" link on the map is dead and has no audio track.
- **Not yet in the dataset:** other Curtin public art, e.g. Robert Juniper's Seedlings, Anne Neil's Murmur, Janet Laurence's CLIFF, Walter Jack's Other Views, the Exchange works, Tree Forms, Transitions.

### Yarning Circle (S51) and the Whadjuk Nyungar Boodja essay

- **Number:** S51, as OpenStreetMap labels it ("S51 - Yarning Circle"); confirmed by Dylan, 10 Dec 2026. The Curtin campus map v26 was not checked for it. No map grid reference recorded.
- **Sources:** facts come from Curtin Properties, Curtin media releases (2018, 2020), Curtin's history timeline and the Greater Curtin Master Plan Part B (2014). Designer, dates 2019-2021, collaborators, awards (AILA 2022, Good Design 2023) and the plant count come from UDLA's own project page and its Landezine entry (secondary). The 10 m size is from the OSM outline.
- **No photographs** of S51 in the photo library; the on-site notes are from Curtin's description, not photos or a visit.
- **Essay `essays/country.md`:** Noongar sources used are Kaartdijin Noongar (SWALSC) and the WA Government settlement pages. The song line account is limited to what Curtin has published (John Curtin Gallery public art page; master plan record of Dr Noel Nannup and Violet Newman, 9 Aug 2012). Not consulted: the Living Knowledge Stream Guidelines themselves (not public), the Whadjuk Aboriginal Corporation, and Whadjuk Elders directly. Before relying on the essay publicly, ask Curtin's Centre for Aboriginal Studies or a Whadjuk Elder to review it. The master plan gives the Djeran season as "Djugeron"; the essay says "autumn" instead.
- **Spellings vary** (Whadjuk/Wadjuk/Whadjug; Nyungar/Noongar/Nyoongar; Djiridji/Djridi/Djiridi). The essay title uses "Whadjuk Nyungar" (Dylan's wording); quoted names keep each source's spelling.

### Background statements

Statements tagged `[^bg]` in `buildings-pages/` and `essays/` (170) come from general knowledge or inference, mostly in the period essays and a few biographical details. Five "further reading" titles were cited but not consulted: Apperly, Irving and Reynolds (1989), Banham (1966), Frampton (1983), Venturi (1966), Jencks (1977).

### Not searched

Trove and the State Library of WA catalogue (not reachable from Claude's environment).
