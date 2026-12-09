-- Visitor photos whose files were deleted from R2 (admin Delete, or the daily retention cron in
-- src/index.ts purge()). The row stays, with stored_bytes 0, until it is older than every upload-count
-- window, so deleting a photo does not reopen this month's upload allowance.
ALTER TABLE photos ADD COLUMN purged_at TEXT;
