# v3.4.0 · 2026-12-15

# Tomedown v3.4.0

### Added

- **Ink Away Board export in Markdown (`tomedown_handwritten.lua`, `tomedown_render.lua`, `tomedown_export.lua`)**:
  - Exports a book's Ink Away board into a dedicated `# 📌 Board` section at the end of the book note by default (**Board section**), or inline alongside your highlights (**Inline with highlights**).
  - Supports passage cards (linking back to highlights and handwritten notes via `[[#^hl-...]]` block IDs when block IDs are enabled in Obsidian Markdown), bold titles, sticky notes, red-string connections with deterministic tie ownership, image cards (labeled by file name), card handwriting SVGs, and loose board ink labeled as `Sketch`.
  - Works independently of the **Handwritten notes** toggle (turning stylus ink off keeps the board text and image cards) and supports **Plain text (.txt)** export as well as **Keep my notes** preservation across re-exports.
- **Optional native Obsidian JSON Canvas (`.canvas`) export (`tomedown_handwritten.lua`, `tomedown_export.lua`, `tomedown_upload.lua`)**:
  - Enable **Export Obsidian .canvas** to generate a deterministic JSON Canvas 1.0 file (`Author - Book Title.canvas`) alongside each book's Markdown note, or choose **Off (Canvas only)** (shown only while canvas export is on) to keep the board exclusively on the canvas.
  - Preserves Ink Away board layout (normalized by `board.u` with configurable **Canvas scale** from `0.5×` to `2×`, default `1×`), RGB colors (`#ffec80` notes, `#c82630` default strings), **Canvas connections** (**Facing sides** or **Top pins**), card handwriting SVGs (embedded in text nodes or tracked as companion `td-cardink` nodes that follow passage card drags), and vault-relative subfolder links via **Folder inside the vault** (auto-detected from `.obsidian` when empty, or set globally and per book).
  - **3-way canvas merge & safety backups**: with **Keep my notes** enabled, manual card drags, resizes, color changes, text edits, custom nodes/edges, and deletions made in Obsidian survive future re-exports. Parked `.canvas.bak` and `.canvas.bak.1` safety copies protect against overwrites and invalid JSON, removed quote embeds with dead `^hl-` IDs convert safely into fallback text cards, drawings referenced by preserved cards are protected from pruning, and `.canvas` files sync over WebDAV/cloud upload (including offline queue reconciliation).
- **Unified Board & Canvas menu (`tomedown_menu.lua`, `tomedown_shared.lua`)**:
  - Consolidates all board and canvas controls into a single **Board in note** submenu under **Notes & highlights** in both global settings and **Current book → Format & layout** (with **Follow global setting** and `Global` / `Custom` status indicators).
  - Automatically shows **Board in note** only while `ink-away.koplugin` is loaded in KOReader, keeping menus clean for EPUB and PDF readers who do not use Ink Away.
- **Portable multi-device Ink Away paths (`tomedown_handwritten.lua`)**:
  - Resolves Ink Away notebooks, boards, and `.attachments` across different devices and sync paths, with deterministic multi-book ownership for free items.

### Changed

- **Localization (`languages/*.po`)**:
  - Added and updated translations for all board, canvas, and `Sketch` strings across German (`de`), Spanish (`es`), French (`fr`), Italian (`it`), and Brazilian Portuguese (`pt_BR`).
- **Documentation & static analysis (`.luacheckrc`, `docs/`, `README.md`, `OBSIDIAN.md`, `site/`)**:
  - Added `.luacheckrc` and cleaned up static-analysis warnings across all Lua modules and tests (`luacheck .`: 0 warnings, 0 errors across 79 files).
  - Documented Ink Away board and Obsidian `.canvas` export across the README, Obsidian guide, Options reference, Menu & Settings, Current book, File format, Style compatibility, FAQ, and online docs.

### Fixed

- **Corrupt `custom_props` recovery in metadata writes (`tomedown_metadata.lua`)**:
  - Saved the recovered `custom_props` table back to settings in `writeKeywords` when an existing stored entry is not a table, preventing keyword writes from being lost on corrupted metadata entries (covered by regression tests in `tests/test_metadata.lua`).
- **KOReader LuaJSON compatibility (`tomedown_handwritten.lua`, `tomedown_export.lua`)**:
  - Handled KOReader's LuaJSON 1.3.5 callable-table `json.decode`, UTF-8 BOM, and `json.util.null` sentinel safely during canvas decoding and pending upload reconciliation.

---

**Full Changelog**: https://github.com/imanubdesigner/tomedown.koplugin/compare/v3.3.0...v3.4.0

# v3.3.0 · 2026-12-09

## What's New in v3.3.0

### Area & Equation Snapshots

- Added Zotero-style **Capture area snapshot** (`tomedown_areaselect.lua`): draw, move, and resize a selection rectangle directly on **PDF, DjVu, CBZ** (rendered at up to 4x DPI) and **EPUB** (clean screen capture), with **Capture** and **Capture + Note** actions. Can also be bound to a gesture under *Gesture manager -> Reader -> Tomedown: Capture area snapshot* (works on both paged books and EPUBs).
- Added 3 snapshot modes (`tomedown_snapshot.lua`) under *Settings -> Notes & highlights -> Area snapshots* (and per book under *Current book -> Format & layout -> Notes & highlights* on paged documents):
  - **Manual only** (default and recommended): keeps normal highlights as clean text and exports PNGs only for manual area captures and *Snapshot*-marked highlights.
  - **Auto (areas & equations)**: also crops empty PDF/DjVu/CBZ area selections and math formulas (Unicode math symbols, missing glyphs, TeX/subscript notation, or short equations).
  - **All PDF highlights**: exports a PNG crop for every highlight in a paged book.
- Kept EPUBs focused and clean by hiding the paged-only per-book mode selector on reflowable books, leaving **Capture area snapshot** (and its gesture) available whenever you want to save an illustration, formula, or table.
- Added a per-highlight **Snapshot** toggle directly in the highlight menu on paged documents.
- Added full Markdown profile support (`Obsidian`, `Standard`, and `CommonMark`) with a configurable *Snapshots folder* (`snapshots` by default).
- Added vertical whitespace trimming and edge cleanup on text/math snapshots (while keeping manual area captures exact) and improved the *Auto* math heuristic to avoid false positives on regular prose and code blocks.

### Book Summary & Navigation

- Included area snapshots and native PDF area highlights in the in-reader *Book summary* annotation browser, with accurate jump-to-page and region support (including scroll mode).

### WebDAV & Cloud Sync Reliability

- Fixed recurring upload errors and slow syncs by supporting KOReader's `UIManager._task_queue`, guarding against offline or stale upload tasks, handling HTTP `423 Locked` and `429` responses with a 30s retry window, and fixing `fetchRemote` timeout detection.
- Added `MKCOL` folder check caching and asset upload deduplication so unchanged snapshots, covers, and handwritten pages are not re-uploaded on every sync.

### Docs, Website & README

- Redesigned the website homepage and download page, added *Options reference* and *Style compatibility* guides, and updated *Universal highlights*, *Current book*, and FAQ documentation with area snapshot examples and device screenshots.
- Added live total downloads badge and Star History chart to the README.
- Updated translations across German, Spanish, French, Italian, and Brazilian Portuguese, plus unit tests (2,695 assertions green).

---

**Full Changelog**: https://github.com/imanubdesigner/tomedown.koplugin/compare/v3.2.1...v3.3.0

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
