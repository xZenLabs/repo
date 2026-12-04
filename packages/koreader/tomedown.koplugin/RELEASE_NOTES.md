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

# v3.1.0 · 2026-11-30

# v3.1.0 ([#55](https://github.com/imanubdesigner/tomedown.koplugin/pull/55))

### Added

- **InkAway handwritten notes support (`tomedown_handwritten.lua`, `tomedown_export.lua`)**:
  - Automatic discovery and parsing of `ink-away.koplugin` data (`<sdr>/inkaway.lua`, `.old` fallback, and linked `.inkaway` book/highlight notebooks) inside a zero-global Lua 5.1/5.4 sandbox.
  - Pure Lua vector SVG generation supporting freehand strokes, rectangles, circles, arrows, highlighters, alpha blending, eraser operations, and content-digest hashing.
  - Chapter resolution from book TOC and XPointer positions across both fixed-page PDFs and reflowable EPUBs, with unified multi-word EPUB annotation grouping and `^hl-` block IDs.
- **Highlight colours & semantic aliases (`tomedown_shared.lua`, `tomedown_render.lua`, `tomedown_menu.lua`, [#53](https://github.com/imanubdesigner/tomedown.koplugin/issues/53))**:
  - Optional `Highlight color` toggle (global and per-book) appending the highlight colour name to metadata lines across book notes, `00 - Reading Digest.md`, and `.txt` exports.
  - `Color aliases` submenu to map each KOReader highlight colour (*Yellow*, *Red*, *Orange*, *Green*, *Blue*, *Purple*, *Pink*, *Gray*, *Olive*, *Cyan*) to a custom semantic label or tag, with one-tap reset.
- **Highlight separators & Editorial attribution (`tomedown_render.lua`, `tomedown_menu.lua`, `tomedown_shared.lua`)**:
  - New `Highlight separator` setting (globally under `Settings → Notes & highlights` and per-book under `Current book → Format & layout → Notes & highlights`) with five modes: `None` (default), `Line (---)`, `Dots (· · ·)`, `Editorial + Dots (· · ·)`, and `Editorial + Line (---)`.
  - Automatic chapter heading promotion to `##` when `---` separators are active to preserve document hierarchy, and inline blockquote attribution (`> — *p. ...*`) for *Editorial* modes across Obsidian, Standard, and CommonMark profiles.
- **Static documentation search (`site/build.py`)**:
  - Zero-dependency client-side full-text search across all documentation pages with a build-time `search-index.json` and `Ctrl/Cmd+K` modal.

### Changed

- **Three-way merge structural token handling (`tomedown_merge.lua`)**:
  - Recognized `· · ·` highlight dividers, handwritten image embeds, and editorial blockquote attribution lines (`> — *...*`) as structural export tokens so user commentary in `Keep my notes` is preserved cleanly without duplication.
- **Localization & documentation (`languages/*.po`, `docs/`, `site/`)**:
  - Updated translations across Italian (`it`), French (`fr`), German (`de`), Spanish (`es`), and Brazilian Portuguese (`pt_BR`).
  - Added visual walkthroughs, dual-device KOReader/Obsidian guides, and specimen previews for InkAway drawings, highlight colours/aliases, and highlight separators.

### Fixed

- **InkAway stability & ordering (`tomedown_handwritten.lua`, `tomedown_export.lua`)**:
  - Guarded `CreDocument:getToc()` / `getPageFromXPointer()` lookups against unrendered `libkoreader-cre.so` C++ null dereferences (`SIGSEGV`).
  - Applied InkAway eraser operations to prior strokes and sorted handwritten notes right after their linked text highlights.
- **Per-book overrides (`tomedown_menu.lua`)**:
  - Exposed `Color aliases` and `Highlight separator` in `Current book → Format & layout` with accurate `Global` / `Custom` status indicators and `highlight_separator` override parity.

---

**Full Changelog**: https://github.com/imanubdesigner/tomedown.koplugin/compare/v3.0.0...v3.1.0
