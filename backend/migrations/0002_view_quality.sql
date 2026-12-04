-- For a database created from an earlier schema.sql (before 4 Dec 2026).
ALTER TABLE photos ADD COLUMN view TEXT CHECK (view IN ('interior', 'exterior'));
ALTER TABLE photos ADD COLUMN quality INTEGER;
ALTER TABLE photos ADD COLUMN quality_note TEXT;
ALTER TABLE photos ADD COLUMN classified_at TEXT;
