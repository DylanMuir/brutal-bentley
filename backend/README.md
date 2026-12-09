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

**Buckets.** A new photo goes to **queue**, or to **geolocate fail** if its location is further from the building than the limit in the site's `assets/subjects.json` (the farthest corner of the building's outline plus 120 m, at least 150 m; 120 m for artworks). The location comes from the photo's own GPS. If the file has none, the browser's location is used (phones often strip GPS from camera shots taken in a browser), allowing for its stated accuracy. Photos with no location at all stay in the queue. From the admin page you can **Include** a photo (it appears on the site at once), **Reject** it, **Delete** it (its files are removed from R2 at once; this cannot be undone), or **Check with Claude**, which moves it to **claude pass** or **claude fail** with Claude's reason. "Not sure" counts as fail, so you see it.

**Retention.** A daily cron (`[triggers]` in `wrangler.toml`, 2:30 am Perth) deletes the files of photos rejected more than `REJECTED_RETENTION_DAYS` ago (default 7) and of photos still unreviewed (queue, geolocate fail, claude pass, claude fail) more than `UNREVIEWED_RETENTION_DAYS` after upload (default 30). `"0"` turns a rule off. Approved photos are never deleted. A deleted photo keeps a database row with `purged_at` set and no files, so it still counts towards the hourly, daily and monthly upload limits; the cron drops those rows after 40 days.

**The Claude check** sends Claude (Opus 5.5, medium effort) up to five reference photos (the page's Wikimedia Commons and Flickr photos, then earlier approved uploads), the page's description, and the submitted photo, and asks for pass, fail or unsure with a reason. It also flags identifiable people, sorts the photo as an **interior** or **exterior** view, and rates its **quality** from 1 to 5 (4 and 5 count as high quality). A photo you include without a check is sorted and rated in the background as soon as you include it (low effort, no reference photos). You can correct either value by hand on the admin page. Server-side refusal fallback is switched on (`fallbacks: "default"`), so if Opus 5.5 declines a request, Anthropic retries it on another model inside the same call. If every model declines, the photo goes to claude fail. Expect a few cents per check.

**Public endpoints** (CORS limited to `SITE_URL`): `POST /upload`, `GET /photos?kind=building&subject=105`, `GET /photos.json` (everything approved, for exporting into the repo), `GET /library.json`, `GET /img/<id>` (approved photos only). For visitor photos they publish the credit, the year the photo was taken and the rating, never its location or upload time. The JSON endpoints are cached for one to five minutes so repeated requests do not use up D1's free daily reads.

**Safeguards.** File type is checked from the bytes, not the name. Uploads are capped at 12 MB (`MAX_UPLOAD_MB`; an oversized request is refused from its `Content-Length` before it is read), 30 an hour per connection (`UPLOADS_PER_HOUR`; IPv6 counted per /64 network) and 300 a day in all (`UPLOADS_PER_DAY`), are accepted only from the site's own pages (a browser's `Origin` must match `SITE_URL`), can require a Cloudflare Turnstile check (see **Turnstile**), and stop altogether before the account could leave Cloudflare's free tier (see **Staying on the free tier**). IP addresses are stored only as HMAC-SHA-256 hashes keyed by `IP_SALT`, and uploads are refused while `IP_SALT` is unset. Every response carries `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY` and a Content-Security-Policy (a strict one for the admin page). Text inside a photo is treated as part of the picture, never as instructions to Claude (`SYSTEM` in `src/claude.ts`). Visitors must tick that they own the photo and agree to the photo terms (a free, irrevocable, sublicensable licence to Brutal Bentley for any use, plus CC BY-NC 4.0 for everyone else; wording in `site/build.py`, `UPLOAD_TERMS`). Each photo records the terms version it was sent under (`LICENCE` in `src/index.ts`, which must match `UPLOAD_LICENCE` in `site/build.py`). Admin writes need a custom header, so another site can't trigger them through your Access cookie.

## Before you start

You need:

- **Node.js 22.12 or later.** Wrangler, Cloudflare's command-line tool, refuses to run on older versions. Check with `node --version`. On a Mac with Homebrew, `brew install node` gives you the current version. If `node --version` still shows an old one, another copy (for example from conda or nvm) is earlier on your `PATH`.
- **This folder's packages:** `cd backend` then `npm install`. Every `npx wrangler ...` command below runs from `backend/`.
- For the live setup only: a **Cloudflare account** and an **Anthropic API key** (from the Anthropic Console, https://console.anthropic.com). Local testing needs neither, except the key if you want to try the Claude check.

## Test it on your own computer

Locally, Wrangler imitates R2, D1 and Images on your disk (in `backend/.wrangler/`), so nothing touches your Cloudflare account and nothing is charged. You run two things side by side: the Worker on port 8787, and the static site on port 8000, built so that its upload form talks to the local Worker.

### 1. Local settings

```bash
cd backend
cp .dev.vars.example .dev.vars
```

`.dev.vars` is not committed. It overrides `wrangler.toml` while testing:

| Setting | Local value | Why |
|---|---|---|
| `SITE_URL` | `http://localhost:8000/` | The Worker accepts uploads only from this site, and reads the list of buildings and artworks from it (`assets/subjects.json`) |
| `DEV_ADMIN` | `1` | Opens `/admin` without Cloudflare Access. It works only on `localhost`, never on the live Worker |
| `IP_SALT` | any text | Uploader IP addresses are stored only as keyed hashes. Uploads are refused without it |
| `ANTHROPIC_API_KEY` | optional | Needed only for "Check with Claude" and the automatic interior/exterior and quality rating. Each check costs a few cents |

### 2. Create the local database (once)

```bash
npm run db:init:local
```

Then fill it with the curated photos, so the local database holds the whole photo library:

```bash
cd .. && python3 scripts/photos_seed.py --push --local && cd backend
```

The first command creates the `photos` table in the local database; the second adds any columns an older local table is missing (so it also upgrades a database from before 7 December 2026) and loads the curated photos. Running either again is harmless. To start again from empty, delete `backend/.wrangler/` and run both once more.

### 3. Start the Worker

```bash
npx wrangler dev
```

Leave it running. It prints `Ready on http://localhost:8787` and reloads when you edit `src/`. Check it: http://localhost:8787/photos?kind=building&subject=105 should show `{"photos":[]}`.

### 4. Build and serve the site against it

In a second terminal, from the repository root:

```bash
UPLOAD_ENDPOINT=http://localhost:8787 python3 site/build.py
python3 -m http.server -d _site 8000
```

`UPLOAD_ENDPOINT` points this one build at the local Worker without changing `site/config.json`. Build again without it before you commit or push, or just let Cloudflare Pages build the real site.

### 5. Send a photo

Open a building page, for example http://localhost:8000/buildings/105-t-l-robertson-library/index.html, scroll to **Add a photo**, choose a photo, tick the terms and send it. The page says whether the photo's GPS position is near the building. Your browser may ask to share your location: on `localhost` that is your computer's position, so expect "further than expected" and a photo in **Geolocate fail**. That is the location check working.

From the command line instead:

```bash
curl -F "photo=@/path/to/photo.jpg" -F kind=building -F subject=105 -F credit=Test \
  -F licence=brutal-bentley-contributor-2 http://localhost:8787/upload
```

### 6. Review it

Open http://localhost:8787/admin. The tabs are the buckets. On each photo you can:

- **Include** it, which puts it on the site straight away.
- **Check with Claude**, which needs `ANTHROPIC_API_KEY` in `.dev.vars`. Without it, the photo goes to Claude fail with "not set up".
- Set **View** and **Quality** by hand. Without an API key, included photos are not rated automatically, and unrated photos stay off the pages. Set Exterior and Quality 5 to see a photo become the hero.

Reload the building page: the photo is now the hero image and appears in the Gallery.

### Debug the Claude check

Every photo in the queue and Claude buckets has a **Debug Claude** button. It shows the exact inputs the check would send now (prompt, reference photos, submitted photo, model and settings) and three ways to try them on your own computer:

```bash
node scripts/claude-debug.mjs <photo-id> --api          # the same API call the Worker makes (needs ANTHROPIC_API_KEY)
node scripts/claude-debug.mjs <photo-id> --claude-code  # same prompt and images through Claude Code (`claude -p`)
node scripts/claude-debug.mjs <photo-id>                # just unpack prompt.md and the images
```

The script fetches the request from the local Worker (`npx wrangler dev`), unpacks it into `backend/debug/<photo-id>/` (not committed), and prints the new answer beside the one the Worker stored. For the live Worker, use **Download bundle** in the same panel and pass the downloaded file's path instead of the photo ID. For **Claude Desktop**, drag in the images in the order shown and paste the prompt from **Copy prompt**. Desktop and Claude Code add their own instructions and cannot use the medium effort setting, so only `--api` is an exact replay. The request is built by the same code as the real check (`buildCheckRequest` in `src/claude.ts`), so they cannot drift apart.

### What differs from the live setup

- No Cloudflare Access: `DEV_ADMIN` lets you straight in.
- Storage is local and private to your computer.
- Claude checks are real API calls if you add a key, charged to that key.

## Put it on Cloudflare

Run these once, in order. Cloudflare's dashboard is at https://dash.cloudflare.com.

### 1. Account

Sign up at https://dash.cloudflare.com/sign-up and verify your email. You do not need a domain name: the Worker gets a free address on `workers.dev`.

Everything here fits in the free allowances for a site like this, but Cloudflare may ask for a payment card before it switches on **R2** or **Zero Trust**, even on the free plan. In the dashboard, open **R2 Object Storage** once and accept its terms, or the bucket command in step 3 fails.

### 2. Log Wrangler in

```bash
cd backend
npx wrangler login
```

A browser window asks you to allow Wrangler access to your account. `npx wrangler whoami` confirms which account you are in.

### 3. Create the storage

```bash
npx wrangler r2 bucket create bentley-photos
npx wrangler d1 create bentley-photos
```

The second command prints a block containing `database_id = "..."`. Copy that ID into `wrangler.toml`, replacing `REPLACE-WITH-ID-FROM-wrangler-d1-create`.

### 4. Tell it where the site is

In `wrangler.toml`, set `SITE_URL` to the published site's address, with the trailing slash. For the Cloudflare Pages site that is `https://brutal-bentley.pages.dev/` (or its custom domain); see "Deploying to Cloudflare Pages" in the top-level README. The Worker reads `assets/subjects.json` from there, and accepts uploads only from that origin.

### 5. Create the table

```bash
npm run db:init
```

This is the same as the local step, against the real database. Run it once. For a database created before 7 December 2026, see "Upgrading" below.

Then load the curated photos into it, so the live database holds the whole photo library:

```bash
cd .. && python3 scripts/photos_seed.py --push --remote
```

### 6. Secrets

```bash
npx wrangler secret put ANTHROPIC_API_KEY
npx wrangler secret put IP_SALT
```

Each command asks you to paste the value, which is stored encrypted on Cloudflare and never in this repo. `IP_SALT` is required: uploads are refused until it is set. For `IP_SALT`, paste any long random string, for example the output of `openssl rand -hex 32`.

### 7. Deploy

```bash
npm run deploy
```

It prints the Worker's address, such as `https://brutal-bentley-photos.<your-subdomain>.workers.dev`. The first time, Wrangler may ask you to choose a `workers.dev` subdomain. Check it: `<address>/photos?kind=building&subject=105` should return `{"photos":[]}`. `/admin` returns "Not authorised" until the next step.

### 8. Lock the admin page with Cloudflare Access

1. In the dashboard, open **Zero Trust**. The first time, choose a team name (this becomes `https://<team>.cloudflareaccess.com`) and the **Free** plan.
2. Go to **Access > Applications > Add an application > Self-hosted**.
3. Application name: `Brutal Bentley admin`. Domain: the Worker's hostname (`brutal-bentley-photos.<your-subdomain>.workers.dev`), path `admin`. Add a second public hostname entry with path `admin/*` so the admin's API calls are covered too.
4. Add a policy: action **Allow**, include **Emails**, your email address. Save.
5. Open the application's **Overview** (or Basic information) and copy its **Application Audience (AUD) Tag**.
6. In `wrangler.toml`, set `ACCESS_AUD` to that tag and `ACCESS_TEAM_DOMAIN` to `https://<team>.cloudflareaccess.com`, then deploy again:

```bash
npm run deploy
```

Now `<address>/admin` sends you to a Cloudflare login page, which emails you a one-time code. The Worker checks Access's signed token itself as well, so the admin stays closed even if the Access application is later removed or misconfigured.

### 9. Switch uploads on in the site

In `site/config.json`, set `upload_endpoint` to the Worker's address, with no trailing slash, then commit and push. Cloudflare Pages rebuilds the site, and the tour pages show the upload form's send button and any approved photos.

### Day to day

- Review photos at `<address>/admin`.
- `npx wrangler tail` shows the live Worker's log, useful if uploads fail.
- `npx wrangler d1 execute bentley-photos --remote --command "SELECT bucket, COUNT(*) FROM photos GROUP BY bucket"` queries the live database directly.
- After editing anything in `src/`, run `npm run check` (type check), then `npm run deploy`.

## The photo library

The `photos` table is the site's single photo library (see "Photo library" in the top-level README). Rows with `origin = 'curated'` are the Commons and Flickr photos imported by `scripts/photos_seed.py`; they are always approved, hotlinked from `image_url`, and hidden from the admin page. Visitor rows join the published library when approved. `GET /library.json` returns every approved photo with its public columns (no IP hashes, device locations or Claude notes); `site/build.py` reads it. Back up and restore with `scripts/photos_backup.py` and `scripts/photos_restore.py`.

## How approved photos appear on the pages

The site build writes each page's approved visitor photos into the page. Between builds, the tour pages also ask the Worker for their approved photos (`GET /photos`) and add any that are new, so a photo appears as soon as it is included. Only high-quality photos (4 or 5) are used:

- The hero is picked at random, on each visit, from the exterior photos with the top rating on that page (all the 5s, or all the 4s if there are no 5s). The photo it replaces moves to the gallery.
- The others fill text sections that have no photo, alternating interior and exterior views where both exist.
- Every high-quality photo also appears in the page's **Gallery**.

The code is `site/static/photos.js`.

## Turnstile (bot check on uploads)

Optional, and recommended once the site is public. Cloudflare Turnstile is free and asks most visitors nothing ([Turnstile](https://developers.cloudflare.com/turnstile/get-started/)).

1. In the dashboard, **Turnstile > Add widget**: name `Brutal Bentley uploads`, hostname `brutal-bentley.pages.dev` (and any custom domain), mode **Managed**. Copy the **site key** and the **secret key**.
2. Put the site key in `site/config.json` as `"turnstile_sitekey"` and push, so the upload form shows the widget.
3. Once that build is live: `npx wrangler secret put TURNSTILE_SECRET` and paste the secret key. From then on the Worker refuses uploads without a valid token (HTTP 403), and checks that it was solved on the site's hostname.

Do step 3 last: with the secret set and no site key, every upload is refused. To test locally, use Cloudflare's test keys (site key `1x00000000000000000000AA`, secret `1x0000000000000000000000000000000AA`, both always pass; [testing](https://developers.cloudflare.com/turnstile/troubleshooting/testing/)).

## Staying on the free tier

Workers, D1 and Images on the Free plan stop working when a limit is reached rather than charging. R2 does charge past its free allowance: 10 GB-month of storage, 1 million Class A operations (writes) and 10 million Class B operations (reads) a month ([R2 pricing](https://developers.cloudflare.com/r2/pricing/)). Storage is the average of each day's peak, so staying under 10 GB at all times keeps it free. The Worker guards this itself, with two settings in `wrangler.toml`:

| Setting | Default | What happens |
|---|---|---|
| `STORAGE_CAP_GB` | `9` | Once visitor photos' files (original plus display copy) would pass this, uploads are refused with "the photo library is full for now" (HTTP 507) |
| `UPLOADS_PER_MONTH` | `4000` | After this many uploads in a calendar month (UTC), uploads are refused until the 1st (HTTP 429) |
| `UPLOADS_PER_DAY` | `300` | After this many uploads in a day (UTC), uploads are refused until midnight UTC (HTTP 429), so one burst cannot use the whole month |

Sizes are kept in the database (`stored_bytes`), so the check never lists the bucket. Every visitor photo whose files are still in R2 counts, rejected ones too until the retention cron or **Delete** removes them. Each upload is two R2 writes and one Images transformation, so 4,000 a month stays inside both the 1 million Class A writes and the Images Free plan's 5,000 transformations ([Images pricing](https://developers.cloudflare.com/images/pricing/)). If Images does run out, the upload is refused with "please try again later" instead of an error. R2 reads need no guard: the Workers Free plan stops at 100,000 requests a day, about 3 million a month, well under 10 million. The admin page shows storage and this month's uploads at the top, in red above 90%.

To free space at once, use **Delete** (or **Delete selected**) on the admin page; otherwise rejected photos' files go a week after rejection. Deleting from R2 is free.

**Backstop: a budget alert.** In the dashboard, open **Manage Account**, **Billing**, **Billable Usage**, then **Create budget alert**, and set a threshold of $1 with your email ([budget alerts](https://developers.cloudflare.com/billing/manage/budget-alerts/)). It emails you once usage-based spend in the billing period passes the threshold; it does not stop anything. Budget alerts are for pay-as-you-go accounts, which an account becomes once a payment card is added for R2.

## Upgrading a database created before 10 December 2026

Adds `purged_at`, used by Delete and the retention cron. Run it before deploying this version, or the admin lists fail.

```bash
npx wrangler d1 execute bentley-photos --remote --file=migrations/0005_purged_at.sql
```

## Upgrading a database created before 9 December 2026

Adds `stored_bytes`, used by the storage cap. Older rows count their original's size only.

```bash
npx wrangler d1 execute bentley-photos --remote --file=migrations/0004_stored_bytes.sql
```

## Upgrading a database created before 7 December 2026

Turns the table into the photo library (origin, title, caption, source and licence columns). `scripts/photos_restore.py` and `photos_seed.py --push` also add missing columns by themselves.

```bash
npx wrangler d1 execute bentley-photos --remote --file=migrations/0003_photo_library.sql
```

## Upgrading a database created before 4 December 2026

Adds the interior/exterior and quality columns.

```bash
npx wrangler d1 execute bentley-photos --remote --file=migrations/0002_view_quality.sql
```
