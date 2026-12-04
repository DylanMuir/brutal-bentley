/**
 * Bentley Built photo backend (Cloudflare Worker).
 *
 * Public:
 *   POST /upload                       multipart form from the tour pages
 *   GET  /photos?kind=&subject=        approved photos for one page
 *   GET  /photos.json                  every approved photo (for export into the repo)
 *   GET  /img/:id                      display JPEG of an approved photo
 * Private (behind Cloudflare Access, verified again here):
 *   GET  /admin                        the review page
 *   GET  /admin/api/photos?bucket=     list a bucket
 *   GET  /admin/api/counts             photos per bucket
 *   POST /admin/api/photos/:id/approve | reject | requeue | check
 *   GET  /admin/img/:id[?original=1]   any photo
 */
import exifr from "exifr/dist/lite.esm.mjs";
import adminHtml from "./admin.html";
import { verifyAccess } from "./access";
import { checkWithClaude } from "./claude";
import { metres, getSubject } from "./subjects";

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
  ANTHROPIC_API_KEY?: string;
  IP_SALT?: string;
  DEV_ADMIN?: string; // "1" only in local `wrangler dev`, never in production
}

export type Bucket = "queue" | "geolocate_fail" | "claude_pass" | "claude_fail" | "approved" | "rejected";
const BUCKETS: Bucket[] = ["queue", "geolocate_fail", "claude_pass", "claude_fail", "approved", "rejected"];

export default {
  async fetch(req: Request, env: Env, ctx: ExecutionContext): Promise<Response> {
    const url = new URL(req.url);
    const p = url.pathname.replace(/\/+$/, "") || "/";
    try {
      if (p.startsWith("/admin")) {
        const who = await verifyAccess(req, env);
        if (!who) return text("Not authorised", 403);
        return await admin(req, env, url, p);
      }
      if (req.method === "OPTIONS") return cors(env, new Response(null, { status: 204 }));
      if (p === "/upload" && req.method === "POST") return cors(env, await upload(req, env));
      if (p === "/photos" && req.method === "GET") return cors(env, await approvedFor(env, url));
      if (p === "/photos.json" && req.method === "GET") return cors(env, await approvedAll(env));
      const img = p.match(/^\/img\/([\w-]+)$/);
      if (img && req.method === "GET") return await publicImage(env, img[1]);
      return text("Not found", 404);
    } catch (err) {
      console.error(err);
      return cors(env, text("Server error", 500));
    }
  },
};

// ------------------------------------------------------------------ upload

async function upload(req: Request, env: Env): Promise<Response> {
  const ip = req.headers.get("CF-Connecting-IP") || "";
  const ipHash = await sha256(ip + (env.IP_SALT || ""));
  const limit = parseInt(env.UPLOADS_PER_HOUR || "30", 10);
  const recent = await env.DB.prepare(
    "SELECT COUNT(*) AS n FROM photos WHERE ip_hash = ? AND created_at > ?",
  ).bind(ipHash, new Date(Date.now() - 3600_000).toISOString()).first<{ n: number }>();
  if ((recent?.n || 0) >= limit) return text("Too many uploads from this connection. Please try again later.", 429);

  const form = await req.formData();
  const file = form.get("photo");
  const kind = String(form.get("kind") || "");
  const subjectId = String(form.get("subject") || "");
  if (!(file instanceof File)) return text("No photo attached", 400);
  if (kind !== "building" && kind !== "artwork") return text("Unknown page type", 400);
  if (form.get("licence") !== "CC-BY-4.0") return text("Licence not accepted", 400);
  const maxBytes = parseFloat(env.MAX_UPLOAD_MB || "20") * 1024 * 1024;
  if (file.size > maxBytes) return text("That file is too large", 413);

  const subject = await getSubject(env, kind, subjectId);
  if (!subject) return text("Unknown building or artwork", 400);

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
  const display = await env.IMAGES.input(new Blob([buf]).stream())
    .transform({ width: 1600, height: 1600, fit: "scale-down" })
    .output({ format: "image/jpeg", quality: 85 });
  const displayBytes = await display.response().arrayBuffer();
  const info = await env.IMAGES.info(new Blob([displayBytes]).stream()).catch(() => null);

  await env.PHOTOS.put(`originals/${id}`, buf, { httpMetadata: { contentType: type } });
  await env.PHOTOS.put(`display/${id}.jpg`, displayBytes, { httpMetadata: { contentType: "image/jpeg" } });

  const credit = String(form.get("credit") || "").trim().slice(0, 80);
  await env.DB.prepare(
    `INSERT INTO photos (id, kind, subject, bucket, created_at, content_type, bytes, width, height, credit, licence,
       taken_at, exif_lat, exif_lon, device_lat, device_lon, device_acc, loc_source, distance_m, radius_m, ip_hash)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    id, kind, subjectId, bucket, new Date().toISOString(), type, buf.byteLength,
    info && "width" in info ? info.width : null, info && "height" in info ? info.height : null,
    credit || null, "CC-BY-4.0", takenAt, exifLat, exifLon, devLat, devLon, devAcc, locSource,
    distance, subject.radius_m, ipHash,
  ).run();

  return json({ ok: true, id, received: true });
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

async function approvedFor(env: Env, url: URL): Promise<Response> {
  const kind = url.searchParams.get("kind") || "";
  const subject = url.searchParams.get("subject") || "";
  const rows = await env.DB.prepare(
    "SELECT id, credit, taken_at, width, height FROM photos WHERE kind = ? AND subject = ? AND bucket = 'approved' ORDER BY decided_at DESC LIMIT 60",
  ).bind(kind, subject).all();
  return json({ photos: rows.results.map(publicRow(url)) }, { "Cache-Control": "public, max-age=60" });
}

async function approvedAll(env: Env): Promise<Response> {
  const rows = await env.DB.prepare(
    "SELECT id, kind, subject, credit, taken_at, width, height, decided_at FROM photos WHERE bucket = 'approved' ORDER BY kind, subject, decided_at",
  ).all();
  return json({ licence: "CC BY 4.0", photos: rows.results }, { "Cache-Control": "public, max-age=300" });
}

const publicRow = (url: URL) => (r: Record<string, unknown>) => ({
  ...r, url: `${url.origin}/img/${r.id}`, licence: "CC BY 4.0",
});

async function publicImage(env: Env, id: string): Promise<Response> {
  const row = await env.DB.prepare("SELECT bucket FROM photos WHERE id = ?").bind(id).first<{ bucket: string }>();
  if (!row || row.bucket !== "approved") return text("Not found", 404);
  const obj = await env.PHOTOS.get(`display/${id}.jpg`);
  if (!obj) return text("Not found", 404);
  return new Response(obj.body, {
    headers: { "Content-Type": "image/jpeg", "Cache-Control": "public, max-age=86400", "Access-Control-Allow-Origin": "*" },
  });
}

// ------------------------------------------------------------------ admin

async function admin(req: Request, env: Env, url: URL, p: string): Promise<Response> {
  if (p === "/admin" && req.method === "GET") {
    return new Response(adminHtml.replace("__SITE_URL__", env.SITE_URL), {
      headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store" },
    });
  }
  if (p === "/admin/api/counts") {
    const rows = await env.DB.prepare("SELECT bucket, COUNT(*) AS n FROM photos GROUP BY bucket").all<{ bucket: string; n: number }>();
    return json(Object.fromEntries(rows.results.map((r) => [r.bucket, r.n])));
  }
  if (p === "/admin/api/photos") {
    const bucket = url.searchParams.get("bucket") as Bucket;
    if (!BUCKETS.includes(bucket)) return text("Unknown bucket", 400);
    const rows = await env.DB.prepare("SELECT * FROM photos WHERE bucket = ? ORDER BY created_at DESC LIMIT 200").bind(bucket).all();
    return json({ photos: rows.results.map(({ ip_hash, ...r }) => r) });
  }
  const img = p.match(/^\/admin\/img\/([\w-]+)$/);
  if (img) {
    const key = url.searchParams.get("original") ? `originals/${img[1]}` : `display/${img[1]}.jpg`;
    const obj = await env.PHOTOS.get(key);
    if (!obj) return text("Not found", 404);
    return new Response(obj.body, { headers: { "Content-Type": obj.httpMetadata?.contentType || "image/jpeg", "Cache-Control": "private, max-age=3600" } });
  }
  const act = p.match(/^\/admin\/api\/photos\/([\w-]+)\/(approve|reject|requeue|check)$/);
  if (act && req.method === "POST") {
    // Access cookies are SameSite=Lax; also require a same-origin request header for writes.
    if (req.headers.get("X-Requested-With") !== "bentley-admin") return text("Bad request", 400);
    const [, id, action] = act;
    const row = await env.DB.prepare("SELECT * FROM photos WHERE id = ?").bind(id).first<Record<string, any>>();
    if (!row) return text("Not found", 404);
    const now = new Date().toISOString();
    if (action === "approve" || action === "reject" || action === "requeue") {
      const bucket: Bucket = action === "approve" ? "approved" : action === "reject" ? "rejected" : "queue";
      await env.DB.prepare("UPDATE photos SET bucket = ?, decided_at = ? WHERE id = ?").bind(bucket, now, id).run();
      return json({ ok: true, bucket });
    }
    // check: compare with the page's existing photos
    const result = await checkWithClaude(env, row);
    const bucket: Bucket = result.verdict === "pass" ? "claude_pass" : "claude_fail";
    await env.DB.prepare(
      `UPDATE photos SET bucket = ?, claude_verdict = ?, claude_confidence = ?, claude_reason = ?, claude_people = ?,
         claude_model = ?, checked_at = ? WHERE id = ?`,
    ).bind(bucket, result.verdict, result.confidence, result.reason, result.shows_people ? 1 : 0, result.model, now, id).run();
    return json({ ok: true, bucket, ...result });
  }
  return text("Not found", 404);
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
async function sha256(s: string): Promise<string> {
  const d = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s));
  return [...new Uint8Array(d)].map((x) => x.toString(16).padStart(2, "0")).join("");
}
