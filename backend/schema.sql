-- The photo library: one row per photo, for every photo the site uses or has been sent.
-- origin 'visitor': sent in through the upload form. Files live in R2 under originals/<id> and
--   display/<id>.jpg. It joins the published library when it reaches bucket 'approved'.
-- origin 'curated': an openly licensed photo found online (mostly Wikimedia Commons), imported
--   from the page content by scripts/photos_seed.py. Always 'approved'; the image is hotlinked
--   from image_url, so it has no R2 files.
-- scripts/photos_restore.py reads the column list below to add any missing columns, so keep one
-- column per line. Indexes on the newer columns (photos_origin) are created by that script and by
-- migrations/0003_photo_library.sql, not here, so this file also runs on an older table.
CREATE TABLE IF NOT EXISTS photos (
  id              TEXT PRIMARY KEY,
  origin          TEXT NOT NULL DEFAULT 'visitor' CHECK (origin IN ('visitor', 'curated')),
  kind            TEXT NOT NULL CHECK (kind IN ('building', 'artwork')),
  subject         TEXT NOT NULL,          -- building number or artwork id
  bucket          TEXT NOT NULL DEFAULT 'queue'
                  CHECK (bucket IN ('queue', 'geolocate_fail', 'claude_pass', 'claude_fail', 'approved', 'rejected')),
  created_at      TEXT NOT NULL,
  content_type    TEXT,
  bytes           INTEGER,
  width           INTEGER,
  height          INTEGER,
  credit          TEXT,
  licence         TEXT,
  taken_at        TEXT,                   -- EXIF DateTimeOriginal
  exif_lat        REAL,
  exif_lon        REAL,
  device_lat      REAL,                   -- browser location, used only when the file has no GPS
  device_lon      REAL,
  device_acc      REAL,
  loc_source      TEXT,                   -- exif | device | none
  distance_m      REAL,
  radius_m        REAL,
  claude_verdict  TEXT,
  claude_confidence REAL,
  claude_reason   TEXT,
  claude_people   INTEGER,
  claude_model    TEXT,
  checked_at      TEXT,
  view            TEXT CHECK (view IN ('interior', 'exterior')),  -- from Claude
  quality         INTEGER,                -- 1 (unusable) to 5 (excellent), from Claude; 4+ counts as high quality
  quality_note    TEXT,
  classified_at   TEXT,
  decided_at      TEXT,
  ip_hash         TEXT,
  title           TEXT,                   -- curated: the photo's own title
  alt             TEXT,                   -- alt text
  caption         TEXT,                   -- curated: the credit line as shown on the page (Markdown)
  image_url       TEXT,                   -- curated: where the image is hotlinked from
  source_url      TEXT,                   -- curated: the photo's page (Commons file page, Flickr page)
  licence_url     TEXT,                   -- curated: the licence deed
  match           TEXT,                   -- curated artworks: confirmed | probable | possible
  note            TEXT,                   -- curated: research note, never shown
  position        INTEGER,                -- curated: order on the page, 0 = hero
  stored_bytes    INTEGER,                -- visitor: R2 bytes for original + display copy (free-tier cap)
  purged_at       TEXT                    -- visitor: files deleted from R2 (admin Delete or the retention cron)
);
CREATE INDEX IF NOT EXISTS photos_bucket ON photos (bucket, created_at);
CREATE INDEX IF NOT EXISTS photos_subject ON photos (kind, subject, bucket);
CREATE INDEX IF NOT EXISTS photos_ip ON photos (ip_hash, created_at);
