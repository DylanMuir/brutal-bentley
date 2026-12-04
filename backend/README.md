# Photo backend

A Cloudflare Worker that takes photos sent from the tour pages, sorts them into review buckets, runs the Claude check, and serves approved photos back to the site. Nothing is deployed until you run the steps below.

## How it works

| Piece | Cloudflare product | Job |
|---|---|---|
| `src/index.ts` | Workers | Upload, public photo lists, admin API |
| Photo files | R2 bucket `bentley-photos` | `originals/<id>` (as sent, private) and `display/<id>.jpg` (1600 px JPEG, GPS removed) |
| Review queue | D1 database `bentley-photos` | One row per photo, `schema.sql` |
| HEIC and resizing | Images binding | Makes the display JPEG |
| `/admin` | Access (Zero Trust) | Only your login reaches it; `src/access.ts` checks the token again |
| `src/claude.ts` | Anthropic API | Compares a photo with the page's existing photos |

**Murals.** Mural pages have no upload form and the Worker refuses uploads for them (`uploads: false` in `subjects.json`): a photo of a mural reproduces the artist's work, which a visitor cannot license.

**Buckets.** A new photo goes to **queue**, or to **geolocate fail** if its location is further from the building than the limit in the site's `assets/subjects.json` (the farthest corner of the building's outline plus 120 m, at least 150 m; 120 m for artworks). The location comes from the photo's own GPS. If the file has none, the browser's location is used (phones often strip GPS from camera shots taken in a browser), allowing for its stated accuracy. Photos with no location at all stay in the queue. From the admin page you can **Include** a photo (it appears on the site at once), **Reject** it, or **Check with Claude**, which moves it to **claude pass** or **claude fail** with Claude's reason. "Not sure" counts as fail, so you see it.

**The Claude check** sends Claude (Opus 5.5, medium effort) up to five reference photos (the page's Wikimedia Commons and Flickr photos, then earlier approved uploads), the page's description, and the submitted photo, and asks for pass, fail or unsure with a reason. It also flags identifiable people, sorts the photo as an **interior** or **exterior** view, and rates its **quality** from 1 to 5 (4 and 5 count as high quality). A photo you include without a check is sorted and rated in the background as soon as you include it (low effort, no reference photos). You can correct either value by hand on the admin page. Server-side refusal fallback is switched on (`fallbacks: "default"`), so if Opus 5.5 declines a request, Anthropic retries it on another model inside the same call. If every model declines, the photo goes to claude fail. Expect a few cents per check.

**Public endpoints** (CORS limited to `SITE_URL`): `POST /upload`, `GET /photos?kind=building&subject=105`, `GET /photos.json` (everything approved, for exporting into the repo), `GET /img/<id>` (approved photos only).

**Safeguards.** File type is checked from the bytes, not the name. Uploads are capped at 20 MB and 30 an hour per connection (IP addresses are stored only as salted hashes). Visitors must tick that they own the photo and agree to the photo terms (a free, irrevocable, sublicensable licence to Bentley Built for any use, plus CC BY-NC 4.0 for everyone else; wording in `site/build.py`, `UPLOAD_TERMS`). Each photo records the terms version it was sent under (`LICENCE` in `src/index.ts`, which must match `UPLOAD_LICENCE` in `site/build.py`). Admin writes need a custom header, so another site can't trigger them through your Access cookie.

## Setting it up

You need a free Cloudflare account, an Anthropic API key, and Node.js 22 or later (Wrangler needs it).

```bash
cd backend
npm install
npx wrangler login
npx wrangler r2 bucket create bentley-photos
npx wrangler d1 create bentley-photos
```

Copy the `database_id` that the last command prints into `wrangler.toml`. Set `SITE_URL` there to the published site's address (with the trailing slash). Then:

```bash
npm run db:init
npx wrangler secret put ANTHROPIC_API_KEY
npx wrangler secret put IP_SALT
npm run deploy
```

For `IP_SALT`, paste any long random string. Deploy prints the Worker's address, such as `https://bentley-built-photos.<you>.workers.dev`.

**Lock the admin page.** In the Cloudflare dashboard, go to Zero Trust > Access > Applications > Add an application > Self-hosted. Use the Worker's hostname with path `admin`, and a policy that allows only your email address. Copy the application's AUD tag and your team domain (`https://<team>.cloudflareaccess.com`) into `ACCESS_AUD` and `ACCESS_TEAM_DOMAIN` in `wrangler.toml`, then `npm run deploy` again. Until both are set, `/admin` refuses everyone.

**Switch on uploads on the site.** Put the Worker's address in `site/config.json` as `upload_endpoint`, then rebuild and push the site. Tour pages then show the send button and any approved visitor photos.

Then open `https://<worker address>/admin`.

## Local development

`npx wrangler dev` runs the Worker locally with local R2 and D1 (`npm run db:init:local` first). To open `/admin` locally without Access, add `DEV_ADMIN = "1"` under `[vars]` in a local-only copy of the config; it only works on `localhost`.

## How approved photos appear on the pages

The tour pages ask the Worker for their approved photos (`GET /photos`) and place them in the browser, so a photo appears as soon as it is included, without rebuilding the site. Only high-quality photos (4 or 5) are used:

- The hero is picked at random, on each visit, from the exterior photos with the top rating on that page (all the 5s, or all the 4s if there are no 5s). The photo it replaces moves to the gallery.
- The others fill text sections that have no photo, alternating interior and exterior views where both exist.
- Every high-quality photo also appears in the page's **Gallery**.

The code is `site/static/photos.js`.

## Upgrading a database created before 4 December 2026

```bash
npx wrangler d1 execute bentley-photos --remote --file=migrations/0002_view_quality.sql
```
