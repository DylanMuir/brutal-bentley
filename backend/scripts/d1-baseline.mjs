// One-off: tell `wrangler d1 migrations apply` which migrations the remote database already has.
//
// Migrations 0002 to 0005 were first applied with `wrangler d1 execute --file=...`, and schema.sql
// creates a database that already has every column. Neither records anything in d1_migrations, the
// table `migrations apply` uses to decide what to run, so it would run them all again and fail on
// "duplicate column". This script checks which columns the photos table has and records each
// migration whose columns are all there. Migrations whose columns are missing are left for
// `migrations apply` to run. Safe to run more than once.
//
//   node scripts/d1-baseline.mjs           # remote database (needs a Cloudflare login)
//   node scripts/d1-baseline.mjs --local   # the local dev database
//
// The table layout below matches what Wrangler 4.171.0 creates (getCreateMigrationsTableQuery).
import { execFileSync } from "node:child_process";

const DB = "bentley-photos";
const where = process.argv.includes("--local") ? "--local" : "--remote";

// Each migration and the columns it adds to photos.
const MIGRATIONS = {
  "0002_view_quality.sql": ["view", "quality", "quality_note", "classified_at"],
  "0003_photo_library.sql": ["origin", "title", "alt", "caption", "image_url", "source_url", "licence_url", "match", "note", "position"],
  "0004_stored_bytes.sql": ["stored_bytes"],
  "0005_purged_at.sql": ["purged_at"],
};

function d1(sql) {
  const out = execFileSync("npx", ["wrangler", "d1", "execute", DB, where, "--json", "--command", sql], {
    encoding: "utf8",
    stdio: ["ignore", "pipe", "inherit"],
  });
  return JSON.parse(out).flatMap((r) => r.results ?? []);
}

const columns = new Set(d1("PRAGMA table_info(photos)").map((c) => c.name));
if (columns.size === 0) {
  console.error(`No photos table in ${DB} (${where}). Create it first: npm run db:init`);
  process.exit(1);
}

const present = Object.entries(MIGRATIONS)
  .filter(([, cols]) => cols.every((c) => columns.has(c)))
  .map(([name]) => name);
const missing = Object.keys(MIGRATIONS).filter((n) => !present.includes(n));

d1(`CREATE TABLE IF NOT EXISTS d1_migrations(
  id         INTEGER PRIMARY KEY AUTOINCREMENT,
  name       TEXT UNIQUE,
  applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP NOT NULL
);`);
if (present.length) {
  d1(`INSERT OR IGNORE INTO d1_migrations (name) VALUES ${present.map((n) => `('${n}')`).join(", ")};`);
}

console.log(`Recorded as applied: ${present.join(", ") || "none"}`);
console.log(`Left for "npm run db:migrate": ${missing.join(", ") || "none"}`);
