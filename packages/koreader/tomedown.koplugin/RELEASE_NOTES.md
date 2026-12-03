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

# v3.0.0 · 2026-11-26

# Tomedown v3.0.0

### Added

- **Dedicated 3-profile Markdown style selector (`tomedown_shared.lua`, `tomedown_render.lua`, `tomedown_cover.lua`)**:
  - `Markdown style`: available both globally (`Settings → Export → Markdown style`) and per book (`Current book → Format & layout → Markdown style`), independent of `Export format` (`.md`, `.txt`, or `Both`), with three profiles: `Obsidian`, `Standard (GitHub / HTML)`, and `CommonMark (no HTML)`.
  - **Standard (GitHub / HTML)**: renders book notes, `00 - Index.md`, and `00 - Reading Digest.md` with clean headings, lists, `<details>` synopses, sized `<img>` covers, and `[Title](file.md)` links, omitting Obsidian-only callouts (`[!book]`, `[!abstract]-`, `[!summary]`, `[!highlight]`), wikilinks, and `^hl-` block IDs.
  - **CommonMark (no HTML)**: omits all inline HTML tags (`<details>`, `<img>`, `<br>`) and `&nbsp;` entities for Zettlr, Pandoc, Logseq, and iA Writer, rendering `###` + `>` synopses, nested Markdown index lists, underscore emphasis, and compact `260×390 px` covers via pure `![Title](covers/...)` syntax (automatically re-extracting `800×1200 px` covers when switched back to `Obsidian` or `Standard`).
- **Nested vault asset folders (`tomedown_shared.lua`, `tomedown_cover.lua`, `tomedown_handwritten.lua`, `tomedown_upload.lua`)**:
  - `Covers folder` and `Drawings folder` under `Settings → Export → File names & folders` now accept nested vault-relative paths up to 3 levels (such as `assets/covers` and `assets/drawings` for Logseq, Obsidian, and Zettlr), automatically migrating existing files, pruning empty old directories, creating multi-level WebDAV folders (`MKCOL`), and resolving relative links across subfolder layouts.
- **Harmonized visual styles (`tomedown_render.lua`)**:
  - Unified 4 visual themes across book header modules, `00 - Index.md`, and `00 - Reading Digest.md`: `Minimal symbols (● / ◐)`, `Emoji (🟢 / 🟡)`, `Code badges (READING)`, and `Editorial (Reading)`.
  - **Independent catalog styling**: dedicated `Index style` and `Digest style` selectors with a `Follow book style` toggle enabled by default so one choice themes the entire vault, or configurable independently.
- **Full per-book configuration parity (`tomedown_menu.lua`)**:
  - **Unified per-book layout**: `Current book → Format & layout` mirrors all global visual and structural options onto a single 6-inch e-reader screen (`Export format`, `Markdown style`, `Notes & highlights`, `Book page`, `YAML frontmatter`, `Frontmatter fields`, and `Reset to global style settings`).
  - **Granular per-book overrides**: every option defaults to `Follow global setting` (`Global` / `Custom` status indicator), including `Book cover`, `Personal notes format`, `Special highlight style` (all 6 markers), `Link IDs on highlights`, `Every highlight is special`, and individual `Book page` modules.
- **In-reader dashboard cards and annotation browser (`tomedown_menu.lua`, `tomedown_upload.lua`)**:
  - **Book summary card**: `Current book → Book summary` opens a rounded e-ink card showing title, author, 3 interactive KPI counters (**Highlights**, **Special**, **Notes**), effective format and style, sync status, tags, and a direct `Export this book` button.
  - **Paginated annotation browser**: tapping any KPI counter opens a paginated card adapted to 6-inch Kindle and Kobo displays; short tap jumps directly to the passage (`GotoXPointer` / `GotoPage`), while long press toggles `Special` status or edits the note in place.
  - **Last export dashboard**: redesigned `Tomedown → Last export` into a 3-column KPI card (`Exported`, `Skipped`, `Errors` / `Backups`) with literary timestamp, active configuration, recent book titles, cloud status, and quick sync actions.
- **Personal note formats and highlight context (`tomedown_render.lua`, `tomedown_export.lua`)**:
  - **Callout note style**: added `Callout ([!note])` alongside `Inline` and `Footnotes` under `Personal notes format`, rendering reader commentary inside a dedicated `> [!note]` block below the citation while keeping `^hl-xxxxxxxx` block IDs anchored to the quote.
  - **Surrounding sentence context**: optional context extraction on reflowable documents (`Highlight context`) placing the surrounding passage directly beneath the highlight.

### Changed

- **Contextual e-ink menus (`tomedown_menu.lua`)**:
  - Dependent rows (such as `Digest style` under `Reading digest` and `Synopsis display` under `Book synopsis`) appear only while their parent toggle is active, Obsidian-only options disable in `Standard` / `CommonMark` / `.txt` modes, and foldable synopsis options adapt automatically in `CommonMark` mode.
- **Two-way vault merge and YAML serialization (`tomedown_merge.lua`, `tomedown_shared.lua`)**:
  - Improved quote canonicalization and note block preservation in `Keep my notes` so personal commentary and manual edits survive re-exports without duplication.
  - Native ISO date output (`YYYY-MM-DD`) and safe YAML quoting for colons, wikilinks, and commas inside custom frontmatter values for direct compatibility with Obsidian Bases and Dataview.
- **Localization**:
  - Updated and shortened single-line `TouchMenu` labels across Italian (`it`), French (`fr`), German (`de`), Spanish (`es`), and Brazilian Portuguese (`pt_BR`) to prevent truncation on 6-inch screens.
- **Website and online documentation**:
  - Redesigned homepage, About, Download, 404, and Documentation hub with an interactive live note specimen, `Obsidian` vs. `Standard` comparison slider, updated vault screenshots, `Current book` reference guide, and calm `100%` lightbox image inspection.

### Fixed

- **Cloud upload serialization on book close (`main.lua`, `tomedown_upload.lua`, `tomedown_export.lua`)**: coordinated pending-upload flushes across `ReaderUI` and `FileManager` plugin instances, serialized overlapping `uploadPaths` batches so transient covers and drawings are never deleted while still queued, and prevented pointless backoff retries when a local file is missing.
- **Strict per-book override isolation (`tomedown_shared.lua`, `tomedown_export.lua`, `tomedown_menu.lua`)**: preserved empty-set `fm_hidden` overrides when re-enabling globally hidden frontmatter fields on a single book, respected per-book `Book cover` disabling in `00 - Index.md`, and synchronized `digest_dirty` on per-book style changes without invalidating other books.
- **Per-book section style availability**: unlocked `Book style` under `Harmonize book styles` in `Current book → Format & layout → Book page → Section styles` even when optional header modules are disabled.
- **Custom e-ink card repainting**: added `onShow` and `onCloseWidget` dirty refresh regions (`movable.dimen`), `show_parent` button wiring, and `DocSettings` offline fallback across all rounded cards.
- **Kindle Lua 5.1 compatibility**: kept module upvalue counts below the 60-upvalue ceiling enforced by LuaJIT / Lua 5.1 on e-reader firmware.
- **Website showcase and navigation**: locked showcase stage geometry to eliminate height jumps, restored smooth automatic slide rotation, and resolved broken internal documentation anchors.

---

**Full Changelog**: https://github.com/imanubdesigner/tomedown.koplugin/compare/v2.1.0...v3.0.0
