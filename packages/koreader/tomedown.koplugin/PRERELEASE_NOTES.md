# v3.5.0-beta.1 · 2026-12-25

### Added
- Read-only integration with `konnotation.koplugin` (#73): exported highlights now show the active preset's `category › label` (using `›`, U+203A, matching KOnnotation's UI) across Markdown book exports (standard, list-item, editorial), Reading Digest, and plain text exports.
- Reads bundled and user KOnnotation JSON presets directly from disk (no `require("konnotation/*")`), supporting per-book presets (`konnotation_preset`), global default (`konnotation_default_preset`, fallback `vanilla-plus`), `legacy`, pre-install timestamp fallback (`konnotation_installed_at`), `konnotation_lang`, and palette mapping including `purple` (`lilac`), `olive` (`pink`), and `kn_brown` (`brown`).
- Added `Brown` fallback label for `kn_brown` highlights in `COLOR_LABELS` and all 5 translation catalogs (`de`, `es`, `fr`, `it`, `pt_BR`).

### Changed
- On non-Legacy books, KOnnotation's resolved `category › label` takes precedence over global TomeDown and ZenOS color aliases. Legacy books and unresolved labels keep the existing fallback chain (`TomeDown aliases -> KOReader/ZenOS -> COLOR_LABELS`).
- Highlight `drawer` and resolved `color_label` are now included in the export hash (`fmt:10`), so switching a book's KOnnotation preset triggers an automatic re-export.
- `[sticker: ...]` and `[figurinha: ...]` tokens remain untouched in exported notes.

### Asset Checksum
`sha256:084f415230469cd6e2365d12b868b7f94139abddc93649234ea5fb216cdccaac`  `tomedown.koplugin-v3.5.0-beta.1.zip`

Full changelog: https://github.com/imanubdesigner/tomedown.koplugin/compare/v3.4.1...v3.5.0-beta.1

# v3.4.0-beta.3 · 2026-12-15

## v3.4.0-beta.3 (Pre-release)

Third beta of **Ink Away Board & Obsidian Canvas** export (changes since `v3.4.0-beta.2`).

### Fixed
- **Vault folder prefix on card handwriting wikilinks:** `card_svg` embeds (`![[...]]`) inside Canvas title, sticky note, and inline quote fallback nodes now include the configured vault folder prefix (matching `type="file"` nodes), avoiding ambiguous shortest-path resolution when a vault has multiple export folders.
- **Markdown escaping on inline quote fallback cards:** quote fallback nodes now escape leading `#` characters in both quoted lines and card text ops (preventing accidental headings while keeping `#tag` tags intact).
- **Missing image card fallback labels:** when a board image file is missing on disk, its fallback text node now displays the file name from `it.path` (with any distinct caption escaped below) instead of a generic `"🖼 image"` label.

### Added
- **Per-book `Folder inside the vault` override:** `Folder inside the vault` under **Current book > Format & layout > Notes & highlights > Board in note** now overrides the folder only for that book (leaving the global setting untouched). Saving an empty field or tapping **Follow global setting** reverts the book to the global folder. Includes updated translations across all 5 languages (`de`, `es`, `fr`, `it`, `pt_BR`) and documentation in `docs/options-reference.md`.

Includes everything from [`v3.4.0-beta.2`](https://github.com/imanubdesigner/tomedown.koplugin/releases/tag/v3.4.0-beta.2).

SHA256 (`tomedown.koplugin-v3.4.0-beta.3.zip`):
`95bb5e12c5c2523755ac17e15dedd14d5dcde7c4ba687d3da9a40ce45886de4c`

# v3.4.0-beta.2 · 2026-12-13

## v3.4.0-beta.2 (Pre-release)

Second beta of **Ink Away Board & Obsidian Canvas** export (changes since `v3.4.0-beta.1`).

### Changed
- **Block ID links for handwritten note connections:** in `# 📌 Board` (Obsidian Markdown with block IDs enabled), connections pointing to handwritten or textless sticky notes now link directly to each rendered note's block ID (`[[#^hl-...|Handwritten note]]`), making it easy to hover or jump to the right note when a board has multiple handwritten notes. Falls back to plain labels when block IDs are off, in Standard Markdown, or when `Handwritten notes` is off and the target note is not rendered.
- **`Sketch` label for loose board ink:** loose ink drawings on the board are now labeled `Sketch` instead of `Handwritten note` in `# 📌 Board` alt text and inline/digest/plain-text modes, with translations updated across all 5 languages (`de`, `es`, `fr`, `it`, `pt_BR`).
- **Board export fingerprint:** includes connection target IDs so rewiring an unlabeled connection between handwritten notes triggers an incremental re-export.

Includes everything from [`v3.4.0-beta.1`](https://github.com/imanubdesigner/tomedown.koplugin/releases/tag/v3.4.0-beta.1).

SHA256 (`tomedown.koplugin-v3.4.0-beta.2.zip`):
`a36bb3c04e3b70479db2d5158b689d27ebfe58d27e2300b5b7d9da576bafcaf7`

# v3.4.0-beta.1 · 2026-12-13

## v3.4.0-beta.1 (Pre-release)

First public beta of **Ink Away Board & Obsidian Canvas** export (since `v3.3.0`).

### Added
- **Ink Away `# 📌 Board` Markdown section (default):** exports board items grouped by passages (with `[[#^hl-...]]` block links when block IDs are enabled), titles, sticky notes, images (labeled by file name), card handwriting SVGs, loose ink sketches, and structured ties with deterministic ownership and deduplication. Also supports `Inline with highlights` mode and plain `.txt` board export.
- **Optional Obsidian JSON Canvas 1.0 (`.canvas`) export:** preserves Ink Away board coordinates (`board.u` normalization, configurable scale from `0.5x` to `2x`), RGB colors (`#ffec80` notes, `#c82630` default strings), facing-side or top-pin edge anchors, and vault-relative file paths (auto-detected from `.obsidian` or configured via `Folder inside the vault`).
- **3-way Canvas preserve and backup protection:** keeps manual Obsidian edits (positions, sizes, colors, sticky/title text, custom nodes/edges, and deletions) across re-exports and WebDAV/cloud sync (`reconcilePending`). Turning `Keep my notes` off parks the preserved `.canvas` in `.canvas.bak` and restores it when turned back on; hand-edited plain copies and invalid JSON are saved in `.canvas.bak.1` without overwriting parked backups.
- **Unified `Board in note` menu (global and per-book):** single submenu under `Notes & highlights` with `Follow global setting`, `Global`/`Custom` status indicator, conditional `Off (Canvas only)` mode while `.canvas` export is enabled, scale, connections, and vault folder settings. Works independently of the `Handwritten notes` toggle.
- **Portable Ink Away path resolution and localization:** resolves moved/cross-device Ink Away library paths and ships updated translations across all 5 languages (`de`, `es`, `fr`, `it`, `pt_BR`).

### Fixed
- **KOReader LuaJSON 1.3.5 compatibility:** `decodeCanvas` and `reconcilePending` accept callable-table `json.decode`, strip UTF-8 BOMs and `json.util.null` sentinels, and preserve empty JSON array metatables.
- **Obsidian live Canvas switching (`file` <-> `text`):** quote and image cards use distinct `-t` node IDs in text mode (with twin-ID matching and edge remapping in `mergeCanvas`), preventing Obsidian from creating corrupt hybrid `file`+`text` nodes when a highlight is removed while keeping the card on the board.
- **Preserved card drawings and dead block IDs:** defers drawing pruning until after `.canvas` write and protects files referenced by `.canvas` and `.canvas.bak` so kept `⚠` cards never lose their SVGs; converts removed passage file nodes whose highlight was deleted into `⚠` text cards instead of broken `#^hl-...` embeds.
- **Unreachable boards, book renames, and emptied notes:** leaves `.canvas` and drawings untouched when a linked board is temporarily unreachable; moves `.canvas` and backup slots on folder/template rename; backs up hand-edited `.md` notes before emptying (including `Board off + Canvas` mode).

### Beta Testing Focus
- Physical e-ink device testing (`TouchMenu` navigation, performance, and I/O).
- Real multi-device WebDAV/cloud sync with `.canvas` edits in Obsidian.
- Complex Ink Away boards (mixed passages, card ink, images, ties, and `Keep my notes` on/off/on cycles).

SHA256 (`tomedown.koplugin-v3.4.0-beta.1.zip`):
`2326fdc0134222569f3ec7cd2275ae11adff88359170c67fc0bac9721e41d5f4`

# v3.3.0-beta.6 · 2026-12-08

### What's new in `v3.3.0-beta.6` (since `beta.5`)

- **Faster incremental cloud exports (zero redundant re-uploads)**:
  - Tracks uploaded binary assets (`covers/*.jpg`, `drawings/*`, `snapshots/*.png`) and created remote subfolders in `cloud_base` (scoped to the active server and folder).
  - Auto-exports on book close/suspend and `Export changed books` no longer re-extract or re-upload unchanged covers, drawings, and snapshots across your library, and skip redundant `MKCOL` calls (with automatic self-healing if a remote subfolder is ever deleted).
  - Manual `Export this book` and `Export all books again` still force full asset regeneration when needed.
- **Hardened WebDAV / cloud reliability**:
  - Recognizes real KOReader `UIManager._task_queue` callbacks in `isScheduledAlive` and guards `provider.run` when offline so `NetworkMgr` never spawns a duplicate parallel upload on reconnect.
  - Fixes `fetchRemote` so LuaSocket/TLS string errors (`timeout`, `wantread`, `Network is unreachable`) are treated as transient failures (holding the file safely in `pending_uploads`) rather than `404` absent files.
  - Extends HTTP `423 Locked` and `429 Too Many Requests` retry backoff to 5 attempts (`2s, 4s, 8s, 16s`, 30s total) to outlast WebDAV server lock windows after timed-out connections.
  - Saves and restores singleton `provider.base` around synchronous cloud calls so concurrent KOReader `Cloud:sync` tasks never conflict.

### All `v3.3.0` Beta Features

- **Zotero-style `Capture area snapshot` tool**: draw, move, and resize a selection rectangle directly on the page (`Capture` or `Capture + Note`) for PDF, DjVu, CBZ (up to 4× DPI PNG) and EPUB/reflowable books.
- **Per-highlight `Snapshot` toggle**: mark or unmark any highlight on paged documents directly from the selection menu or quick edit popup.
- **3-mode `Area snapshots` selector**: `Manual only` (default), `Auto (areas & equations)` (with hardened compiled-PDF math detection), and `All PDF highlights` (global & per-book).
- **Book summary & jump accuracy**: PDF/EPUB area snapshots (`[Area snapshot]`) and native area highlights (`[Area highlight]`) appear in Current book -> Book summary and jump accurately across page mode, scroll mode, and cropped PDFs.
- **Gesture action**: `Tomedown: Capture area snapshot` under Gesture manager -> Reader.

SHA256 (`tomedown.koplugin-v3.3.0-beta.6.zip`):
`1e37df414188db62977dd66aa746646e35ed2ed6d012a93f5af36343be8c2e14`
