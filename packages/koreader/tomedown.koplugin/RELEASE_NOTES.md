# v3.5.0 · 2026-12-30

## What's New in v3.5.0 | KOnnotation Integration

### Added

- **KOnnotation preset labels**: reads `konnotation.koplugin` preset definitions (`format: 1`, both bundled and `<DataDir>/konnotation/presets/` overrides) in read-only mode. Resolves `category › label` on non-legacy books (and on highlights created at or after `konnotation_installed_at`), falling back to TomeDown color aliases and built-in labels (`kn_brown` mapped to `Brown`).
- **KOnnotation sticker export**: discovers `figurinhas/` sticker packs (`png`, `webp`, `svg`, `jpg`, `jpeg`, up to 2 MB per file and 200 images per pack; loose user images under `minhas`; user packs override bundled packs). Adds **KOnnotation stickers** (`Image`, `Hide`, `Raw text`) both globally and per book, plus **Stickers folder** (default `stickers`, up to 3 nested levels, with automatic migration and cloud upload/cleanup).
- **KOnnotation live sticker transforms**: reads `flip` and `rot` metadata from `KOnnotation._memory` in RAM when a book is open, with sandboxed fallback to `<DataDir>/konnotation/memoria.lua` validated by modification time and file size.
  - Matches highlights by normalized XPointer endpoints (`sticker.pos0` and `pos1`), using timestamp (`dt`) only as a tie-breaker or fallback.
  - Exports unique derived RGBA `.png` files (`name-fh.png`, `name-r90.png`, `name-fh-r180.png`, etc.) while leaving untransformed stickers untouched.
  - Tracks flip and rotation transforms in `a.sticker_hash` so re-orienting an exported sticker invalidates the export cache and updates the Markdown link.
- **Documentation and translations**: added KOnnotation setup, preset labels, sticker modes, and `Stickers folder` documentation across `README.md`, `OBSIDIAN.md`, `TUTORIAL.md`, and `docs/`, and updated `de.po`, `es.po`, `fr.po`, `it.po`, and `pt_BR.po`.

### Changed

- **Conditional KOnnotation menus**: `KOnnotation stickers` and `Stickers folder` are shown only when `konnotation.koplugin` is installed and enabled.
- **Sticker placement in Markdown**: places KOnnotation sticker images between the highlight blockquote and context or notes across default, list-item, and editorial layouts, and strips sticker tokens from `00 - Reading Digest.md` and plain `.txt` exports.
- **URL and path encoding**: `encodeRelPath` percent-encodes spaces, reserved CommonMark/HTML characters (`%`, `#`, `?`, `(`, `)`, `&`, `"`), and non-ASCII UTF-8 bytes without double-encoding existing `%XX` sequences.
- **Cache format version**: bumped `hashBook` format version to `fmt:12`.

### Fixed

- Read live `open.doc_settings` in `buildBook` so KOnnotation preset changes on an open book apply immediately on export.
- Deferred `a.sticker_hash` calculation until after Ink Away note merging so sticker tokens inside merged notes invalidate the export cache.
- Added fallback mapping in `Konnotation.resolveLabel` for raw preset color keys (`brown` to `kn_brown`, `grey` to `gray`, `lilac` to `purple`, `turquoise` to `cyan`, without conflating native `pink`).
- Normalized ISO-8601 `konnotation_installed_at` timestamps before comparing against KOReader space-separated `item.datetime`.
- Wrapped `runExport` and `exportDigest` in `xpcall` cleanup so export sessions are always closed and any open progress dialog is dismissed on error.
- Rejected 0-byte derived sticker PNGs during freshness checks and post-encode validation.
- Fixed the broken `#install` anchor link in `TUTORIAL.md` to point to `README.md#installation`.

---

**SHA-256** (`tomedown.koplugin-v3.5.0.zip`): `24f222dcff655fbec637e79923ad54e15add4868dbe183184878a8421bd206b5`

**Full Changelog**: https://github.com/imanubdesigner/tomedown.koplugin/compare/v3.4.1...v3.5.0

# v3.4.1 · 2026-12-17

## What's New in v3.4.1 | Ink Away Memory Optimization & Stability Fixes

### Fixed

- **Ink Away RAM and I/O efficiency on e-readers** (`tomedown_handwritten.lua`, `tomedown_export.lua`):
  - Added an 8 MB pre-read file-size guard (`MAX_INKAWAY_BYTES`) checked via `lfs.attributes` before loading or compiling serialized Ink Away Lua files (`.sdr/inkaway.lua`, `Book notes/*.inkaway`, `Boards/*.inkaway`), preventing oversized or corrupt files from freezing low-memory Kindle and Kobo devices (with fallback to `inkaway.lua.old` for sidecars).
  - Preserved existing exported board drawings (`keep_stale`) whenever a linked board file is unreadable or exceeds the size guard.
  - Deferred `.inkaway` notebook reading and parsing until after `inkaway_cache` misses (including `nb_size` in the cache key), eliminating redundant disk reads on unchanged books during repeat exports.
  - Bounded `inkaway_cache` to 32 per-book slots (replacing older revisions of the same book in place) to prevent unbounded stroke-array memory growth across long reading sessions and large libraries.
  - Added transient per-export session memoization during `runExport` so each book's `.sdr/inkaway.lua` is read once instead of up to 6 times and `Boards/*.inkaway` is read once instead of twice.
- **Lua 5.1 / Kindle LuaJIT compile headroom** (`tomedown_export.lua`, `tomedown_shared.lua`):
  - Lowered `runExport` upvalues from 59/60 to 32/60 by calling low-frequency `shared.*` helpers directly.
  - Lowered top-level active locals in `tomedown_shared.lua` from ~196/200 to 63/200 by assigning 139 leaf exports directly onto `M` (all 178 exported symbols remain unchanged).

### Changed

- **CI & test coverage** (`.github/workflows/test.yml`, `tests/run.sh`, `tests/test_menu.lua`, `tests/test_handwritten.lua`):
  - Added `luacheck .` to `tests/run.sh` and GitHub Actions CI.
  - Added `tests/test_menu.lua` (53 assertions) walking dynamic menu trees across FileManager, EPUB, and paged PDF + Ink Away contexts and covering 38 previously untested menu methods and dialogs.
  - Added regression tests (`4h.97a` to `4h.97f`) for Ink Away byte-size guards, `.old` fallback, export-session memoization, deferred notebook reads, and bounded cache eviction.

---

**Full Changelog**: https://github.com/imanubdesigner/tomedown.koplugin/compare/v3.4.0...v3.4.1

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
