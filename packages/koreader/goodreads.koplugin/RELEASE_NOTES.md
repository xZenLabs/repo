# v0.5.2 · 2026-12-22


### Fixed
- **`/review/edit/`:** parse shelf, rating, and reading sessions from the RSC stream (`goodreads_review_page.lua`.
  **Date finished** uses the page’s `Next-Action` submit when the old Rails form is gone; no more “session count unknown” / skipped dates on Read.
- CSRF fetch tries **`/review/list`** before other pages; WAF on one URL does not abort until all candidates are tried.
- Cache CSRF from **`/review/edit/{id}`** when refreshing remote shelf state.

# v0.5.1 · 2026-12-20

## Version 0.5.1

See [CHANGELOG.md](CHANGELOG.md) for details.

# v0.5.0 · 2026-11-01


### Added
- **Waiting to sync** in Settings: list queued progress/status updates, **Sync now**, **Retry failed**, **Clear failed**. Failed items stay after a few attempts instead of vanishing.
- Progress POST that still returns **404** after a CSRF refresh adds the book to
  **Currently reading** and retries once (unshelved book).
- Warning when auto-track opens a book whose exclusive shelf on the site is not
  Currently reading, with a one-tap fix.

### Changed
- Queue flush sends a few POSTs per pass so a long burst cannot freeze the reader;
  the rest drain on a timer. Sync and flush do not run at the same time.
- Background work after a Wi-Fi wait ignores the document if that book was closed
  or replaced.

### Fixed
- **Status removed** is no longer radio-selected when a linked book simply has no
  exclusive shelf yet (empty ≠ destroy).
- Finished / status toasts no longer fire twice after Book Status + returning to
  the file manager (Reader and FileManager both received the same event).

# v0.4.0 · 2026-09-24


### Added
- **Test connection** in Settings: `GET /review/list` checks that cookies still
  work and names WAF / expired session instead of a generic network error.
- Offline queue for progress and status. Automatic sync never turns Wi‑Fi on;
  queued writes flush when the device is online again (reconnect or Test
  connection). Closing a book while offline keeps the last percent.

### Changed
- CSRF is fetched from **`GET /review/list`** first (classic Rails, less WAF
  than the homepage). `GET /` is only a fallback.
- Progress POSTs send `authenticity_token` in the form body as well as
  `X-CSRF-Token`.
- Menu actions follow KOReader Network → Wi‑Fi enable action. Background
  auto-track / autolink do not toggle the radio.
- No Goodreads requests until session cookies are saved (no error spam on
  first open).

# v0.3.1 · 2026-09-14


### Fixed
- AWS WAF **HTTP 202** (`x-amzn-waf-action: challenge`) is no longer shown as
  “Network error: 202”. The plugin asks to refresh cookies, including
  `aws-waf-token`, the same way as an expired session.
