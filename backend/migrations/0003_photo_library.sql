-- For a database created from an earlier schema.sql (before 7 Dec 2026): turns the uploads table
-- into the single photo library. scripts/photos_restore.py also adds missing columns by itself.
ALTER TABLE photos ADD COLUMN origin TEXT NOT NULL DEFAULT 'visitor' CHECK (origin IN ('visitor', 'curated'));
ALTER TABLE photos ADD COLUMN title TEXT;
ALTER TABLE photos ADD COLUMN alt TEXT;
ALTER TABLE photos ADD COLUMN caption TEXT;
ALTER TABLE photos ADD COLUMN image_url TEXT;
ALTER TABLE photos ADD COLUMN source_url TEXT;
ALTER TABLE photos ADD COLUMN licence_url TEXT;
ALTER TABLE photos ADD COLUMN match TEXT;
ALTER TABLE photos ADD COLUMN note TEXT;
ALTER TABLE photos ADD COLUMN position INTEGER;
CREATE INDEX IF NOT EXISTS photos_origin ON photos (origin, kind, subject);
