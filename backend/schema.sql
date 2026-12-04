-- One row per submitted photo. Files live in R2 under originals/<id> and display/<id>.jpg.
CREATE TABLE IF NOT EXISTS photos (
  id              TEXT PRIMARY KEY,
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
  ip_hash         TEXT
);
CREATE INDEX IF NOT EXISTS photos_bucket ON photos (bucket, created_at);
CREATE INDEX IF NOT EXISTS photos_subject ON photos (kind, subject, bucket);
CREATE INDEX IF NOT EXISTS photos_ip ON photos (ip_hash, created_at);
