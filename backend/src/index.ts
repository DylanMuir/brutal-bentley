/**
 * Brutal Bentley photo backend (Cloudflare Worker).
 *
 * Public:
 *   POST /upload                       multipart form from the tour pages
 *   GET  /library.json                 the published photo library: every approved photo, curated
 *                                      and visitor, with its credit, licence and source (site/build.py)
 *   GET  /photos?kind=&subject=        approved visitor photos for one page (photos.js, between builds)
 *   GET  /photos.json                  every approved visitor photo
 *   GET  /img/:id                      display JPEG of an approved visitor photo; a curated photo redirects
 *                                      to where it is hosted
 * Private (behind Cloudflare Access, verified again here):
 *   GET  /admin                        the review page
 *   GET  /admin/api/photos?bucket=     list a bucket
 *   GET  /admin/api/counts             photos per bucket
 *   GET  /admin/api/usage              R2 storage and this month's uploads against the free-tier caps
 *   GET  /admin/api/subjects           the site's buildings and artworks
 *   POST /admin/api/photos/:id/approve | reject | requeue | check | classify | delete
 *   POST /admin/api/photos/:id/set     {view, quality}: correct Claude's classification
 *   GET  /admin/api/photos/:id/debug   the Claude check's exact request, for scripts/claude-debug.mjs
 *   GET  /admin/img/:id[?original=1]   any photo
 * Scheduled (daily cron, wrangler.toml [triggers]):
 *   purge()                            deletes the files of rejected and long-unreviewed visitor photos
 *
 * Deleted photos keep a row with purged_at set and no files (a "tombstone"), so the hourly, daily and
 * monthly upload counts stay right; the cron removes tombstones once they are older than any window.
 *
 * The photos table is the site's single photo library (see schema.sql). Visitor photos join it
 * when approved here; curated photos are imported by scripts/photos_seed.py. The review page and
 * its counts show visitor photos only.
 */
import exifr from "exifr/dist/lite.esm.mjs";
import adminHtml from "./admin.html";
import { verifyAccess } from "./access";
import { checkWithClaude, classifyPhoto, debugBundle, HIGH_QUALITY } from "./claude";
import { metres, getSubject, loadSubjects } from "./subjects";

export interface Env {
  PHOTOS: R2Bucket;
  DB: D1Database;
  IMAGES: ImagesBinding;
  SITE_URL: string;
  ACCESS_TEAM_DOMAIN: string;
  ACCESS_AUD: string;
  CLAUDE_MODEL: string;
  MAX_UPLOAD_MB: string;
  UPLOADS_PER_HOUR: string;
  STORAGE_CAP_GB: string;
  UPLOADS_PER_MONTH: string;
  UPLOADS_PER_DAY: string;
  REJECTED_RETENTION_DAYS: string;
  UNREVIEWED_RETENTION_DAYS: string;
  ANTHROPIC_API_KEY?: string;
  IP_SALT?: string;
  TURNSTILE_SECRET?: string; // set to require a Cloudflare Turnstile token on uploads
  DEV_ADMIN?: string; // "1" only in local `wrangler dev`, never in production
}

export type Bucket = "queue" | "geolocate_fail" | "claude_pass" | "claude_fail" | "approved" | "rejected";
const BUCKETS: Bucket[] = ["queue", "geolocate_fail", "claude_pass", "claude_fail", "approved", "rejected"];

/** Version of the contributor licence shown on the upload form (site/build.py, UPLOAD_TERMS). */
const LICENCE = "brutal-bentley-contributor-2"; // + CC BY-NC 4.0 for the public

export default {
  async fetch(req: Request, env: Env, ctx: ExecutionContext): Promise<Response> {
    return secure(await route(req, env, ctx));
  },
  async scheduled(_event: ScheduledController, env: Env, ctx: ExecutionContext): Promise<void> {
    ctx.waitUntil(purge(env).then((r) => console.log("purge", JSON.stringify(r))));
  },
};

async function route(req: Request, env: Env, ctx: ExecutionContext): Promise<Response> {
  const url = new URL(req.url);
  const p = url.pathname.replace(/\/+$/, "") || "/";
  try {
    if (p.startsWith("/admin")) {
      const who = await verifyAccess(req, env);
      if (!who) return text("Not authorised", 403);
      return await admin(req, env, url, p, ctx);
    }
    if (req.method === "OPTIONS") return cors(env, new Response(null, { status: 204 }));
    if (p === "/upload" && req.method === "POST") return cors(env, await upload(req, env));
    if (p === "/photos" && req.method === "GET") return cors(env, await approvedFor(env, url, ctx));
    if (p === "/photos.json" && req.method === "GET") return cors(env, await approvedAll(env, url, ctx));
    if (p === "/library.json" && req.method === "GET") return cors(env, await library(env, url, ctx));
    const img = p.match(/^\/img\/([\w-]+)$/);
    if (img && req.method === "GET") return await publicImage(env, url, img[1], ctx);
    return text("Not found", 404);
  } catch (err) {
    console.error(err);
    return cors(env, text("Server error", 500));
  }
}

// ------------------------------------------------------------------ security headers

/** Headers on every response. The admin page adds its own Content-Security-Policy. */
function secure(res: Response): Response {
  const h = new Headers(res.headers);
  h.set("X-Content-Type-Options", "nosniff");
  h.set("X-Frame-Options", "DENY");
  h.set("Referrer-Policy", "strict-origin-when-cross-origin");
  if (!h.has("Content-Security-Policy")) h.set("Content-Security-Policy", "default-src 'none'; frame-ancestors 'none'");
  return new Response(res.body, { status: res.status, statusText: res.statusText, headers: h });
}

/** The admin page is one HTML file with its script and styles inline; nothing else may run or frame it. */
const ADMIN_CSP = [
  "default-src 'self'",
  "script-src 'self' 'unsafe-inline'",
  "style-src 'self' 'unsafe-inline'",
  "img-src 'self' data: blob: https:", // reference photos are hotlinked from Commons and Flickr
  "connect-src 'self'",
  "object-src 'none'",
  "base-uri 'none'",
  "form-action 'self'",
  "frame-ancestors 'none'",
].join("; ");

// ------------------------------------------------------------------ upload

async function upload(req: Request, env: Env): Promise<Response> {
  // Uploader IPs are stored only as keyed hashes; without the key they could be reversed, so refuse.
  if (!env.IP_SALT) {
    console.error("IP_SALT is not set: uploads are closed until it is (npx wrangler secret put IP_SALT)");
    return text("Sorry, photo uploads are not available just now.", 503);
  }
  // Only the site's own pages send photos. Browsers always send Origin on a cross-site POST; tools
  // such as curl send none and are let through (the checks below still apply to them).
  const origin = req.headers.get("Origin");
  if (origin && origin !== new URL(env.SITE_URL).origin) return text("Uploads are only accepted from the site", 403);

  const maxBytes = parseFloat(env.MAX_UPLOAD_MB || "12") * 1024 * 1024;
  // Refuse an oversized request before reading it. 1 MB covers the other form fields and multipart framing.
  const declared = Number(req.headers.get("Content-Length") || 0);
  if (declared > maxBytes + 1024 * 1024) return text("That file is too large", 413);

  const ipHash = await ipKeyHash(req.headers.get("CF-Connecting-IP") || "", env.IP_SALT);
  const limit = parseInt(env.UPLOADS_PER_HOUR || "30", 10);
  const recent = await env.DB.prepare(
    "SELECT COUNT(*) AS n FROM photos WHERE ip_hash = ? AND created_at > ?",
  ).bind(ipHash, new Date(Date.now() - 3600_000).toISOString()).first<{ n: number }>();
  if ((recent?.n || 0) >= limit) return text("Too many uploads from this connection. Please try again later.", 429);

  const form = await req.formData();
  if (env.TURNSTILE_SECRET) {
    const ok = await turnstile(env, String(form.get("cf-turnstile-response") || ""), req.headers.get("CF-Connecting-IP"));
    if (!ok) return text("Please complete the check that you are not a robot, then send again.", 403);
  }
  const file = form.get("photo");
  const kind = String(form.get("kind") || "");
  const subjectId = String(form.get("subject") || "");
  if (!(file instanceof File)) return text("No photo attached", 400);
  if (kind !== "building" && kind !== "artwork") return text("Unknown page type", 400);
  if (form.get("licence") !== LICENCE) return text("Please accept the photo terms", 400);
  if (file.size > maxBytes) return text("That file is too large", 413);

  // Free-tier guard, checked before any paid work. The display copy is usually far smaller than
  // the original; it is checked exactly again below, before anything is written to R2.
  const use = await usage(env);
  if (use.month_uploads >= use.month_cap) return text(FULL_MONTH, 429);
  if (use.day_uploads >= use.day_cap) return text(FULL_DAY, 429);
  if (use.stored_bytes + file.size * 1.25 > use.cap_bytes) return text(FULL_STORAGE, 507);

  const subject = await getSubject(env, kind, subjectId);
  if (!subject) return text("Unknown building or artwork", 400);
  if (subject.uploads === false) return text("This page does not take photos", 403);

  const buf = await file.arrayBuffer();
  const type = sniff(new Uint8Array(buf.slice(0, 32)));
  if (!type) return text("That does not look like a photo (JPEG, HEIC, PNG or WebP)", 415);

  // Location: the file's own GPS first; the browser's position only if the file has none.
  let exifLat: number | null = null, exifLon: number | null = null, takenAt: string | null = null;
  try {
    const gps = await exifr.gps(buf);
    if (gps && Number.isFinite(gps.latitude)) { exifLat = gps.latitude; exifLon = gps.longitude; }
    const meta = await exifr.parse(buf, { pick: ["DateTimeOriginal"] });
    if (meta?.DateTimeOriginal instanceof Date) takenAt = meta.DateTimeOriginal.toISOString();
  } catch { /* no readable EXIF */ }
  const num = (k: string) => { const v = parseFloat(String(form.get(k) ?? "")); return Number.isFinite(v) ? v : null; };
  const devLat = num("device_lat"), devLon = num("device_lon"), devAcc = num("device_acc");

  let locSource = "none", distance: number | null = null;
  const at = exifLat !== null ? [exifLat, exifLon!] : devLat !== null && devLon !== null ? [devLat, devLon] : null;
  if (at) locSource = exifLat !== null ? "exif" : "device";
  if (at && subject.lat !== null && subject.lon !== null) distance = metres(at[0], at[1], subject.lat, subject.lon);
  // Device positions can be off by their stated accuracy, so allow for it.
  const slack = locSource === "device" ? Math.min(devAcc || 0, 200) : 0;
  const bucket: Bucket = distance !== null && distance > subject.radius_m + slack ? "geolocate_fail" : "queue";

  // Display copy: 1600px JPEG, re-encoded, which also drops the GPS tags from the public file.
  const id = crypto.randomUUID();
  // On the Images Free plan, new transformations fail once the month's allowance is used.
  let displayBytes: ArrayBuffer;
  try {
    const display = await env.IMAGES.input(new Blob([buf]).stream())
      .transform({ width: 1600, height: 1600, fit: "scale-down" })
      .output({ format: "image/jpeg", quality: 85 });
    displayBytes = await display.response().arrayBuffer();
  } catch (err) {
    console.error("Images transform failed", err);
    return text("Sorry, we couldn't process that photo just now. Please try again later.", 503);
  }
  const info = await env.IMAGES.info(new Blob([displayBytes]).stream()).catch(() => null);
  const storedBytes = buf.byteLength + displayBytes.byteLength;
  if (use.stored_bytes + storedBytes > use.cap_bytes) return text(FULL_STORAGE, 507);

  await env.PHOTOS.put(`originals/${id}`, buf, { httpMetadata: { contentType: type } });
  await env.PHOTOS.put(`display/${id}.jpg`, displayBytes, { httpMetadata: { contentType: "image/jpeg" } });

  const credit = String(form.get("credit") || "").trim().slice(0, 80);
  await env.DB.prepare(
    `INSERT INTO photos (id, kind, subject, bucket, created_at, content_type, bytes, width, height, credit, licence,
       taken_at, exif_lat, exif_lon, device_lat, device_lon, device_acc, loc_source, distance_m, radius_m, ip_hash, stored_bytes)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    id, kind, subjectId, bucket, new Date().toISOString(), type, buf.byteLength,
    info && "width" in info ? info.width : null, info && "height" in info ? info.height : null,
    credit || null, LICENCE, takenAt, exifLat, exifLon, devLat, devLon, devAcc, locSource,
    distance, subject.radius_m, ipHash, storedBytes,
  ).run();

  return json({ ok: true, id, received: true });
}

// ------------------------------------------------------------------ free-tier guard
//
// R2 bills past its free allowance (10 GB-month of storage, 1 million Class A writes a month);
// Workers and D1 free plans stop instead of billing. Each upload writes two R2 objects (two Class A
// operations) and makes one Cloudflare Images transformation (5,000 free a month). Sizes come from
// D1, so nothing lists the bucket. Every visitor photo's files stay in R2 whatever its bucket, so
// all visitor rows count; curated photos are hotlinked and have no R2 files.

const FULL_STORAGE = "Sorry, the photo library is full for now, so we can't take new photos. Thank you for offering one.";
const FULL_MONTH = "Sorry, we've had as many photos as we can take this month. Please try again next month.";
const FULL_DAY = "Sorry, we've had as many photos as we can take today. Please try again tomorrow.";

// Deleted photos (purged_at set) keep their row with stored_bytes 0 until the cron removes it, so they
// still count towards this month's and today's uploads (the Images transformation was used) but not storage.
async function usage(env: Env) {
  const monthStart = new Date();
  monthStart.setUTCDate(1); monthStart.setUTCHours(0, 0, 0, 0);
  const dayStart = new Date();
  dayStart.setUTCHours(0, 0, 0, 0);
  const r = await env.DB.prepare(
    `SELECT COALESCE(SUM(COALESCE(stored_bytes, bytes, 0)), 0) AS stored, COALESCE(SUM(created_at >= ?), 0) AS month,
       COALESCE(SUM(created_at >= ?), 0) AS day
     FROM photos WHERE origin = 'visitor'`,
  ).bind(monthStart.toISOString(), dayStart.toISOString()).first<{ stored: number; month: number; day: number }>();
  const gb = parseFloat(env.STORAGE_CAP_GB || "9");
  const perMonth = parseInt(env.UPLOADS_PER_MONTH || "4000", 10);
  const perDay = parseInt(env.UPLOADS_PER_DAY || "300", 10);
  return {
    stored_bytes: r?.stored || 0,
    cap_bytes: (Number.isFinite(gb) ? gb : 9) * 1e9, // decimal GB, the smaller reading of "GB", so the cap errs low
    month_uploads: r?.month || 0,
    month_cap: Number.isFinite(perMonth) ? perMonth : 4000,
    month_start: monthStart.toISOString(),
    day_uploads: r?.day || 0,
    day_cap: Number.isFinite(perDay) ? perDay : 300,
  };
}

// ------------------------------------------------------------------ abuse controls

/**
 * Rate-limit key for an address: IPv4 as it is, IPv6 by its /64 network (one household or phone
 * usually holds a whole /64 and can change address within it at will). Hashed with HMAC-SHA-256
 * keyed by IP_SALT, so the stored value cannot be reversed without the secret.
 */
export async function ipKeyHash(ip: string, salt: string): Promise<string> {
  const key = await crypto.subtle.importKey("raw", new TextEncoder().encode(salt), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const sig = await crypto.subtle.sign("HMAC", key, new TextEncoder().encode(ipNetwork(ip)));
  return [...new Uint8Array(sig)].map((x) => x.toString(16).padStart(2, "0")).join("");
}

export function ipNetwork(ip: string): string {
  if (!ip.includes(":")) return ip;
  const [head, tail = ""] = ip.toLowerCase().split("::");
  const h = head ? head.split(":") : [];
  const t = ip.includes("::") ? (tail ? tail.split(":") : []) : [];
  const groups = ip.includes("::") ? [...h, ...Array(Math.max(0, 8 - h.length - t.length)).fill("0"), ...t] : h;
  return groups.slice(0, 4).map((g) => (parseInt(g, 16) || 0).toString(16)).join(":") + "::/64";
}

/** Cloudflare Turnstile server-side check (developers.cloudflare.com/turnstile/get-started/server-side-validation/). */
async function turnstile(env: Env, token: string, ip: string | null): Promise<boolean> {
  if (!token || token.length > 2048) return false;
  const body = new FormData();
  body.append("secret", env.TURNSTILE_SECRET!);
  body.append("response", token);
  if (ip) body.append("remoteip", ip);
  try {
    const res = await fetch("https://challenges.cloudflare.com/turnstile/v0/siteverify", { method: "POST", body });
    const out = (await res.json()) as { success?: boolean; hostname?: string; "error-codes"?: string[] };
    if (!out.success) { console.log("turnstile refused", JSON.stringify(out["error-codes"] || [])); return false; }
    // A token solved on another site is no good here. Cloudflare's test keys report "example.com".
    const site = new URL(env.SITE_URL).hostname;
    return !out.hostname || out.hostname === site || env.TURNSTILE_SECRET!.startsWith("1x0000");
  } catch (err) {
    console.error("turnstile check failed", err);
    return false;
  }
}

// ------------------------------------------------------------------ retention

const DAY_MS = 86_400_000;

/** Delete a visitor photo's files from R2 and keep a tombstone row (see the header comment). */
async function purgeOne(env: Env, id: string): Promise<void> {
  await env.PHOTOS.delete([`originals/${id}`, `display/${id}.jpg`]);
  await env.DB.prepare(
    "UPDATE photos SET bucket = 'rejected', stored_bytes = 0, purged_at = ?, decided_at = COALESCE(decided_at, ?) WHERE id = ? AND origin = 'visitor'",
  ).bind(new Date().toISOString(), new Date().toISOString(), id).run();
}

/**
 * Daily: delete the files of photos rejected more than REJECTED_RETENTION_DAYS ago (default 7) and of
 * photos left unreviewed for more than UNREVIEWED_RETENTION_DAYS (default 30), and drop tombstones
 * older than 40 days (past every upload-count window). "0" turns a rule off. Approved photos are never touched.
 */
export async function purge(env: Env): Promise<{ purged: number; tombstones_dropped: number }> {
  const days = (v: string | undefined, d: number) => { const n = parseFloat(v ?? ""); return Number.isFinite(n) ? n : d; };
  const rejectedDays = days(env.REJECTED_RETENTION_DAYS, 7);
  const unreviewedDays = days(env.UNREVIEWED_RETENTION_DAYS, 30);
  const now = Date.now();
  const ids: string[] = [];
  if (rejectedDays > 0) {
    const r = await env.DB.prepare(
      "SELECT id FROM photos WHERE origin = 'visitor' AND purged_at IS NULL AND bucket = 'rejected' AND COALESCE(decided_at, created_at) < ? LIMIT 400",
    ).bind(new Date(now - rejectedDays * DAY_MS).toISOString()).all<{ id: string }>();
    ids.push(...r.results.map((x) => x.id));
  }
  if (unreviewedDays > 0) {
    const r = await env.DB.prepare(
      `SELECT id FROM photos WHERE origin = 'visitor' AND purged_at IS NULL
         AND bucket IN ('queue', 'geolocate_fail', 'claude_pass', 'claude_fail') AND created_at < ? LIMIT 400`,
    ).bind(new Date(now - unreviewedDays * DAY_MS).toISOString()).all<{ id: string }>();
    ids.push(...r.results.map((x) => x.id));
  }
  for (const id of ids) await purgeOne(env, id);
  const dropped = await env.DB.prepare("DELETE FROM photos WHERE origin = 'visitor' AND purged_at IS NOT NULL AND created_at < ?")
    .bind(new Date(now - 40 * DAY_MS).toISOString()).run();
  return { purged: ids.length, tombstones_dropped: dropped.meta?.changes ?? 0 };
}

function sniff(b: Uint8Array): string | null {
  if (b[0] === 0xff && b[1] === 0xd8 && b[2] === 0xff) return "image/jpeg";
  if (b[0] === 0x89 && b[1] === 0x50 && b[2] === 0x4e && b[3] === 0x47) return "image/png";
  const s = (i: number, n: number) => String.fromCharCode(...b.slice(i, i + n));
  if (s(0, 4) === "RIFF" && s(8, 4) === "WEBP") return "image/webp";
  if (s(4, 4) === "ftyp" && /^(heic|heix|hevc|hevx|mif1|msf1|avif)$/.test(s(8, 4))) return s(8, 4) === "avif" ? "image/avif" : "image/heic";
  return null;
}

// ------------------------------------------------------------------ public reads

// The public reads are cached for a minute (in this isolate, and in Cloudflare's cache where the Cache
// API is available), so repeated or scripted requests do not each read D1 against its free daily quota.
// Cache keys ignore any query string the endpoint does not use, so junk parameters cannot bypass it.
const memo = new Map<string, { at: number; body: string; headers: Record<string, string> }>();

async function cachedJson(key: string, ttl: number, ctx: ExecutionContext, make: () => Promise<unknown>): Promise<Response> {
  const hit = memo.get(key);
  if (hit && Date.now() - hit.at < ttl * 1000) return new Response(hit.body, { headers: hit.headers });
  const cacheKey = new Request(key);
  const cached = await caches.default.match(cacheKey).catch(() => undefined);
  if (cached) return cached;
  const body = JSON.stringify(await make());
  const headers = { "Content-Type": "application/json", "Cache-Control": `public, max-age=${ttl}` };
  if (memo.size > 500) memo.clear();
  memo.set(key, { at: Date.now(), body, headers });
  ctx.waitUntil(caches.default.put(cacheKey, new Response(body, { headers })).catch(() => {}));
  return new Response(body, { headers });
}

/** What the public sees of a visitor photo: capture year only, no location, no upload time. */
function publicVisitor(r: Record<string, unknown>): Record<string, unknown> {
  const out: Record<string, unknown> = { ...r };
  if (typeof out.taken_at === "string") out.taken_at = out.taken_at.slice(0, 4);
  delete out.created_at; delete out.exif_lat; delete out.exif_lon;
  return out;
}

async function approvedFor(env: Env, url: URL, ctx: ExecutionContext): Promise<Response> {
  const kind = url.searchParams.get("kind") || "";
  const subject = url.searchParams.get("subject") || "";
  if ((kind !== "building" && kind !== "artwork") || !/^[\w-]{1,64}$/.test(subject)) return text("Unknown page", 400);
  return cachedJson(`${url.origin}/photos?kind=${kind}&subject=${subject}`, 60, ctx, async () => {
    const rows = await env.DB.prepare(
      `SELECT id, credit, taken_at, width, height, view, quality FROM photos
       WHERE kind = ? AND subject = ? AND bucket = 'approved' AND origin = 'visitor'
       ORDER BY COALESCE(quality, 0) DESC, decided_at DESC LIMIT 60`,
    ).bind(kind, subject).all<Record<string, unknown>>();
    return { photos: rows.results.map(publicVisitor).map(publicRow(url)) };
  });
}

async function approvedAll(env: Env, url: URL, ctx: ExecutionContext): Promise<Response> {
  return cachedJson(`${url.origin}/photos.json`, 300, ctx, async () => {
    const rows = await env.DB.prepare(
      "SELECT id, kind, subject, credit, taken_at, width, height, view, quality, licence, decided_at FROM photos WHERE bucket = 'approved' AND origin = 'visitor' ORDER BY kind, subject, decided_at",
    ).all<Record<string, unknown>>();
    return { high_quality_from: HIGH_QUALITY, public_licence: "CC BY-NC 4.0", photos: rows.results.map(publicVisitor) };
  });
}

/**
 * Columns anyone may see. Uploader IP hashes, locations (device and photo GPS) and Claude's notes stay
 * private; for visitor photos publicVisitor() also cuts taken_at to the year and drops created_at.
 * scripts/photolib.py keeps the same list for the committed snapshot.
 */
export const PUBLIC_COLUMNS = [
  "id", "origin", "kind", "subject", "title", "alt", "caption", "credit", "licence", "licence_url",
  "image_url", "source_url", "match", "position", "taken_at", "width", "height",
  "view", "quality", "created_at", "decided_at",
];

async function library(env: Env, url: URL, ctx: ExecutionContext): Promise<Response> {
  return cachedJson(`${url.origin}/library.json`, 60, ctx, async () => {
    const rows = await env.DB.prepare(
      `SELECT ${PUBLIC_COLUMNS.join(", ")} FROM photos WHERE bucket = 'approved'
       ORDER BY kind, subject, origin, COALESCE(position, 999999), decided_at`,
    ).all<Record<string, unknown>>();
    const photos = rows.results.map((r) => r.origin === "visitor" ? {
      ...publicVisitor(r),
      url: `${url.origin}/img/${r.id}`,
      // Visitors agree to the contributor terms (licence holds their version) and license the public under CC BY-NC 4.0.
      terms: r.licence, licence: "CC BY-NC 4.0", licence_url: "https://creativecommons.org/licenses/by-nc/4.0/",
    } : { ...r, url: r.image_url });
    return { format: "brutal-bentley-photo-library", version: 1, exported_at: new Date().toISOString(),
      high_quality_from: HIGH_QUALITY, photos };
  });
}

// high: quality 4 or 5. The pages use only these, and only high-quality exteriors as the hero.
const publicRow = (url: URL) => (r: Record<string, unknown>) => ({
  ...r, url: `${url.origin}/img/${r.id}`, licence: "CC BY-NC 4.0", high: typeof r.quality === "number" && r.quality >= HIGH_QUALITY,
});

async function publicImage(env: Env, url: URL, id: string, ctx: ExecutionContext): Promise<Response> {
  const cacheKey = new Request(`${url.origin}/img/${id}`);
  const cached = await caches.default.match(cacheKey).catch(() => undefined);
  if (cached) return cached;
  const row = await env.DB.prepare("SELECT bucket, origin, image_url FROM photos WHERE id = ?").bind(id)
    .first<{ bucket: string; origin: string; image_url: string | null }>();
  if (!row || row.bucket !== "approved") return text("Not found", 404);
  if (row.origin === "curated") return row.image_url ? Response.redirect(row.image_url, 302) : text("Not found", 404);
  const obj = await env.PHOTOS.get(`display/${id}.jpg`);
  if (!obj) return text("Not found", 404);
  const bytes = await obj.arrayBuffer();
  // An hour at the edge, so a photo taken down in the admin is gone from the cache within the hour.
  const headers = { "Content-Type": "image/jpeg", "Cache-Control": "public, max-age=3600", "Access-Control-Allow-Origin": "*" };
  ctx.waitUntil(caches.default.put(cacheKey, new Response(bytes, { headers })).catch(() => {}));
  return new Response(bytes, { headers });
}

// ------------------------------------------------------------------ admin

async function admin(req: Request, env: Env, url: URL, p: string, ctx: ExecutionContext): Promise<Response> {
  if (p === "/admin" && req.method === "GET") {
    return new Response(adminHtml.replace("__SITE_URL__", env.SITE_URL), {
      headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store", "Content-Security-Policy": ADMIN_CSP },
    });
  }
  // The site's subjects.json, fetched here so the admin page does not depend on the site's CORS headers.
  if (p === "/admin/api/subjects") return json(await loadSubjects(env));
  if (p === "/admin/api/counts") {
    const rows = await env.DB.prepare("SELECT bucket, COUNT(*) AS n FROM photos WHERE origin = 'visitor' AND purged_at IS NULL GROUP BY bucket").all<{ bucket: string; n: number }>();
    return json(Object.fromEntries(rows.results.map((r) => [r.bucket, r.n])));
  }
  if (p === "/admin/api/usage") return json(await usage(env), { "Cache-Control": "no-store" });
  if (p === "/admin/api/photos") {
    const bucket = url.searchParams.get("bucket") as Bucket;
    if (!BUCKETS.includes(bucket)) return text("Unknown bucket", 400);
    const rows = await env.DB.prepare("SELECT * FROM photos WHERE bucket = ? AND origin = 'visitor' AND purged_at IS NULL ORDER BY created_at DESC LIMIT 200").bind(bucket).all();
    return json({ photos: rows.results.map(({ ip_hash, ...r }) => r) });
  }
  const img = p.match(/^\/admin\/img\/([\w-]+)$/);
  if (img) {
    const key = url.searchParams.get("original") ? `originals/${img[1]}` : `display/${img[1]}.jpg`;
    const obj = await env.PHOTOS.get(key);
    if (!obj) return text("Not found", 404);
    return new Response(obj.body, { headers: { "Content-Type": obj.httpMetadata?.contentType || "image/jpeg", "Cache-Control": "private, max-age=3600" } });
  }
  // The Claude check's exact request and inputs, to replay locally (scripts/claude-debug.mjs). Read-only, no API call.
  const dbg = p.match(/^\/admin\/api\/photos\/([\w-]+)\/debug$/);
  if (dbg && req.method === "GET") {
    const row = await env.DB.prepare("SELECT * FROM photos WHERE id = ?").bind(dbg[1]).first<Record<string, any>>();
    if (!row) return text("Not found", 404);
    return json(await debugBundle(env, row), {
      "Cache-Control": "no-store",
      ...(url.searchParams.get("download") ? { "Content-Disposition": `attachment; filename="claude-check-${row.id}.json"` } : {}),
    });
  }
  const act = p.match(/^\/admin\/api\/photos\/([\w-]+)\/(approve|reject|requeue|check|classify|set|delete)$/);
  if (act && req.method === "POST") {
    // Access cookies are SameSite=Lax; also require a same-origin request header for writes.
    if (req.headers.get("X-Requested-With") !== "bentley-admin") return text("Bad request", 400);
    const [, id, action] = act;
    const row = await env.DB.prepare("SELECT * FROM photos WHERE id = ?").bind(id).first<Record<string, any>>();
    // Curated photos are managed from the page content (scripts/photos_seed.py), not here.
    if (!row || row.origin === "curated" || row.purged_at) return text("Not found", 404);
    const now = new Date().toISOString();
    // Delete: the files go now (see purgeOne); a rejected photo's files otherwise go after REJECTED_RETENTION_DAYS.
    if (action === "delete") { await purgeOne(env, id); return json({ ok: true, bucket: "rejected", deleted: true }); }
    if (action === "approve" || action === "reject" || action === "requeue") {
      const bucket: Bucket = action === "approve" ? "approved" : action === "reject" ? "rejected" : "queue";
      await env.DB.prepare("UPDATE photos SET bucket = ?, decided_at = ? WHERE id = ?").bind(bucket, now, id).run();
      // A photo approved without a Claude check still needs sorting before the pages can place it.
      if (action === "approve" && row.quality == null) ctx.waitUntil(classify(env, row));
      return json({ ok: true, bucket });
    }
    if (action === "classify") return json({ ok: true, ...(await classify(env, row)) });
    if (action === "set") {
      const body = await req.json<{ view?: string; quality?: number }>().catch(() => ({} as { view?: string; quality?: number }));
      const view = body.view === "interior" || body.view === "exterior" ? body.view : row.view;
      const q = Number(body.quality);
      const quality = Number.isInteger(q) && q >= 1 && q <= 5 ? q : row.quality;
      await env.DB.prepare("UPDATE photos SET view = ?, quality = ?, quality_note = ?, classified_at = ? WHERE id = ?")
        .bind(view, quality, "Set by hand.", now, id).run();
      return json({ ok: true, view, quality });
    }
    // check: compare with the page's existing photos
    const result = await checkWithClaude(env, row);
    const bucket: Bucket = result.verdict === "pass" ? "claude_pass" : "claude_fail";
    await env.DB.prepare(
      `UPDATE photos SET bucket = ?, claude_verdict = ?, claude_confidence = ?, claude_reason = ?, claude_people = ?,
         claude_model = ?, checked_at = ?, view = COALESCE(?, view), quality = COALESCE(?, quality),
         quality_note = COALESCE(?, quality_note), classified_at = CASE WHEN ? IS NULL THEN classified_at ELSE ? END WHERE id = ?`,
    ).bind(bucket, result.verdict, result.confidence, result.reason, result.shows_people ? 1 : 0, result.model, now,
      result.view, result.quality, result.quality == null ? null : result.quality_note, result.quality, now, id).run();
    return json({ ok: true, bucket, ...result });
  }
  return text("Not found", 404);
}

async function classify(env: Env, row: Record<string, any>) {
  const c = await classifyPhoto(env, row);
  if (!c) return { view: row.view, quality: row.quality, quality_note: "Claude could not classify this photo." };
  await env.DB.prepare("UPDATE photos SET view = ?, quality = ?, quality_note = ?, classified_at = ? WHERE id = ?")
    .bind(c.view, c.quality, c.quality_note, new Date().toISOString(), row.id).run();
  return c;
}

// ------------------------------------------------------------------ helpers

function json(data: unknown, headers: Record<string, string> = {}): Response {
  return new Response(JSON.stringify(data), { headers: { "Content-Type": "application/json", ...headers } });
}
function text(s: string, status = 200): Response {
  return new Response(s, { status, headers: { "Content-Type": "text/plain; charset=utf-8" } });
}
function cors(env: Env, res: Response): Response {
  const origin = new URL(env.SITE_URL).origin;
  const h = new Headers(res.headers);
  h.set("Access-Control-Allow-Origin", origin);
  h.set("Access-Control-Allow-Methods", "GET, POST, OPTIONS");
  h.set("Vary", "Origin");
  return new Response(res.body, { status: res.status, headers: h });
}
