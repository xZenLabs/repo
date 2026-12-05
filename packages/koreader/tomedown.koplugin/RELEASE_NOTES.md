# v3.2.3 · 2026-12-05

## What's Changed in v3.2.3

This release hardens file operations, plugin self-updates, and local QR cloud pairing, and updates documentation and release packaging.

### Fixed
- **Handwritten drawing copy verification:** Verify copied drawing file sizes and `file:close()` results in `copyBinaryFile`, and remove partial files if `ffiUtil.copyFile` or the fallback write fails.
- **QR pairing offline reliability and persistence:** Remove external Google Fonts links from the QR cloud pairing pages so setup works cleanly offline on local networks, and flush `G_reader_settings` immediately after saving pairing credentials.
- **Plugin update curl fallback:** Properly shell-quote the download destination path in the `curl` fallback and configure sensible connection and stall timeouts (`--connect-timeout 10 --speed-limit 1000 --speed-time 20 -m 300`).

### Documentation & Packaging
- **README and Obsidian Sync guide:** Link to the online Obsidian Sync guide, align `rsync` excludes with `.gitattributes`, add contributor test instructions (`LUA=luajit ./tests/run.sh`), and document the Remotely Save ignore regex for nested Tomedown folders.
- **Assets and release archive:** Add system font fallbacks and improve mobile legibility in `assets/banner-hero.svg`, and exclude it from release archives via `.gitattributes`.
- **CI:** Retry Codeberg mirror pushes with backoff instead of failing on temporary outages.

**Full Changelog**: https://github.com/imanubdesigner/tomedown.koplugin/compare/v3.2.2...v3.2.3

# v3.2.2 · 2026-12-04

## What's Changed in v3.2.2

### Reliability and Security
- Settings restore (`restoreSettingsFromFile`): reject Lua bytecode files and sanitize restored tables (maximum depth 8, stripping function, userdata, and thread values) before saving.
- Update fallback (`curl`): add `--connect-timeout 10` and `-m 20` timeouts to both metadata and archive download requests.
- Safe file writes (`replaceFile`): check the return value of `close()` on both temporary and direct writes, and remove leftover `.tmp` files if closing fails.

### Documentation
- Added the step-by-step Obsidian Sync guide (`docs/OBSIDIAN_SYNC.md`) with diagrams, a dedicated chapter in the web docs, and a summary section in `README.md`.
- Added a note in `README.md` that cloud QR pairing uses plain HTTP over local Wi-Fi and should only be used on a trusted network.
- Added a tip on KOReader custom highlight color name patches in the Universal Highlights web docs (Discussion #61).

# v3.2.1 · 2026-12-03

## What's New in v3.2.1

### Fixes & Export Reliability
- **PDF, DjVu, and CBZ area highlights:** Image and region highlights on paged documents without extracted text now export with a localized `*Area highlight*` marker instead of being dropped.
- **Reading-order sorting on paged documents:** Same-page highlights in PDF, DjVu, and CBZ are now ordered top-to-bottom, left-to-right (with `pboxes` fallback), and `sortAnnotationItems` enforces a strict weak order across mixed annotations.
- **Resilient library and digest builds:** Added `pcall` guards around `buildBook` in the Library Index, Reading Digest, and plugin menu so a single malformed sidecar does not interrupt a full export.

### Documentation & Translations
- **Redesigned README:** Updated the repository homepage with clear output profiles (`Obsidian`, `Standard (GitHub / HTML)`, `CommonMark (no HTML)`), opt-in `Keep my notes` documentation, and refreshed banner and hero assets.
- **About & translations:** Updated `_meta.lua` description and synchronized all 5 language catalogs (`it`, `de`, `es`, `fr`, `pt_BR`).

**Full Changelog**: https://github.com/imanubdesigner/tomedown.koplugin/compare/v3.2.0...v3.2.1

# v3.2.0 · 2026-12-02

## What's New in v3.2.0

### List-item Highlights for Obsidian Dataview
- Added an optional **List-item highlights** setting (off by default, configurable globally and per-book) to export highlights as Markdown list items (`> - text [color/tag]`) with indented continuation metadata and nested `Context:` / `Note:` sub-items for Dataview queries.
- Updated 3-way merge (`tomedown_merge.lua`), translations, tests, documentation, and Obsidian visual assets.

### Local Wi-Fi QR Cloud Pairing
- Added **Cloud QR Pairing** (`tomedown_qr_pairing.lua`): a temporary local HTTP micro-server over Wi-Fi with one-time token, `QRWidget`, and a light/dark mobile page with presets for **Koofr, Nextcloud, WebDAV, Dropbox, and FTP**, saving directly to `cloudstorage.lua` (`cs_servers`).
- Added documentation and 20 unit tests (`tests/test_qr_pairing.lua`).

### CI & Docs
- Documented Cloud QR Pairing and added Dataview query examples (`docs/settings.md`, `docs/file-format.md`).
- Retried Codeberg mirror push on concurrent tag lock race (`ci(mirror)`).

---

### Acknowledgements
Special thanks to [@mountainhorizon](https://github.com/mountainhorizon) for proposing both highlight colour labels ([#53](https://github.com/imanubdesigner/tomedown.koplugin/issues/53)) and this **List-item highlights** feature in [Discussion #56](https://github.com/imanubdesigner/tomedown.koplugin/discussions/56)!

**Full Changelog**: https://github.com/imanubdesigner/tomedown.koplugin/compare/v3.1.1...v3.2.0

# v3.1.1 · 2026-11-30

# v3.1.1 ([#57](https://github.com/imanubdesigner/tomedown.koplugin/pull/57))

### Added

- **KOReader renamed highlight colors fallback (`tomedown_shared.lua`, `tomedown_export.lua`)**:
  - Automatically detects highlight color labels renamed in KOReader (for example via user patches overriding `ReaderHighlight.highlight_colors` or `ReaderHighlight:getHighlightColorString`) and uses them as a fallback during export across book notes, `00 - Reading Digest.md`, and `.txt` files.
  - Compares against KOReader's own localized defaults so untouched stock colors keep their normal labels.
  - Preserves strict precedence: explicit aliases set in **Settings -> Notes & highlights -> Color aliases** always take priority over KOReader custom names, and KOReader fallbacks are never written into Tomedown's saved alias map.

---

**Full Changelog**: https://github.com/imanubdesigner/tomedown.koplugin/compare/v3.1.0...v3.1.1
