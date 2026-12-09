-- 9 Dec 2026: R2 bytes each visitor photo occupies (original + display JPEG), for the free-tier
-- storage cap (STORAGE_CAP_GB). Older rows fall back to `bytes` (the original only).
ALTER TABLE photos ADD COLUMN stored_bytes INTEGER;
