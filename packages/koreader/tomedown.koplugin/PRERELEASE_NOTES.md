# v3.5.0-beta.4 · 2026-12-28

## Tomedown v3.5.0-beta.4 (pre-release)

Beta release focused on KOnnotation live sticker transforms (flip and rotation via FFI/RGBA PNG export), menu visibility gating, and export hardening.

### Added

- **KOnnotation sticker transforms (live + disk)**: reads `flip` and `rot` metadata live from `KOnnotation._memory` in RAM on `ReaderUI`/`ui` (so changes export immediately while the book stays open), with sandboxed fallback to `<DataDir>/konnotation/memoria.lua` validated by `mtime` and `size`.
  - Matches highlights primarily by normalized XPointer endpoints (`sticker.pos0`/`pos1`, collapsing optional `[1]` indices), using `dt` only as tie-breaker or fallback.
  - Writes unique derived RGBA `.png` files (`name-fh.png`, `name-r90.png`, `name-fh-r180.png`, etc.) via `ffi/png` `Png.encodeToFile(..., 4)` with `bb:writePNG` / `bb:writeToFile` fallback and soft-rotation normalization, leaving untransformed stickers untouched.
  - Includes flip and rotation transforms in `a.sticker_hash` so orienting an already-exported sticker invalidates `book.hash` and updates the Markdown link.
- **Documentation**: added KOnnotation setup, preset label resolution, sticker modes (`Image`, `Hide`, `Raw text`), and `Stickers folder` documentation across `README.md`, `OBSIDIAN.md`, `TUTORIAL.md`, and `docs/`.

### Changed

- **Conditional KOnnotation menus**: `Konnotation.isAvailable()` now verifies that `konnotation.koplugin` (`_meta.lua` or `main.lua`) is installed and not listed in `plugins_disabled`, hiding `KOnnotation stickers` and `Stickers folder` when absent or disabled. Cached per session and cleared on `setExportSession(false)`.
- **URL and path encoding**: `encodeRelPath` now percent-encodes spaces, reserved CommonMark/HTML characters (`%`, `#`, `?`, `(`, `)`, `&`, `"`), and non-ASCII UTF-8 bytes without double-encoding `%XX`.

### Fixed

- Deferred `a.sticker_hash` calculation until after Ink Away note merging so sticker tokens from merged notes invalidate export cache.
- Read live `open.doc_settings` (when it exposes `readSetting`) in `buildBook` so KOnnotation preset changes on an open book apply immediately on export.
- Added fallback mapping in `Konnotation.resolveLabel` for raw preset color keys (`brown` to `kn_brown`, `grey` to `gray`, `lilac` to `purple`, `turquoise` to `cyan`, without conflating native `pink`).
- Normalized ISO-8601 `konnotation_installed_at` timestamps before comparing against KOReader space-separated `item.datetime`.
- Wrapped `runExport` and `exportDigest` in `xpcall` cleanup so `Handwritten.setExportSession(false)` and `Konnotation.setExportSession(false)` always run (and any open progress dialog closes) on error.
- Rejected 0-byte derived sticker PNGs during freshness checks and post-encode validation.
- Fixed the broken `#install` anchor link in `TUTORIAL.md` to target `README.md#installation`.

### Verification & Checksum

- Verified in plain Lua 5.5.1 and LuaJIT 2.1 (all 13 suites green, `luac5.1 -p` OK, `luacheck` 0 warnings / 0 errors in 82 files).
- **Asset**: `tomedown.koplugin-v3.5.0-beta.4.zip` (26 files)
- **SHA-256**: `7a7000e5150e2470e901a76dedbcb0993f7a248dfbdb5d74faa10a84d4016c36`
- **Full changelog since v3.5.0-beta.3**: https://github.com/imanubdesigner/tomedown.koplugin/compare/v3.5.0-beta.3...v3.5.0-beta.4

# v3.5.0-beta.3 · 2026-12-26

## Changed
- **KOnnotation sticker placement (follow-up to #73):** stickers are now rendered separately from the note text so exported highlights follow a consistent order: **highlighted text, sticker, context, note**.
  - **Default layout:** the sticker sits on its own clean line right below the highlight (no bullet dot and no empty `Note:` label on sticker-only highlights).
  - **List-item highlights:** the sticker sits inside the quote block right before `Context:` and `Note:` (keeping the Obsidian block ID attached to the highlight).
  - **Editorial layout:** the sticker sits right after the attribution line and before `Context:` and `Note:`.
  - **Footnote and Callout note styles:** the sticker stays visible right below the highlight, above `Context:`, while the text note moves to the footnote or callout.
  - Plain text (`.txt`) and Reading Digest exports continue to strip sticker tokens cleanly.
- Bumped export hash format to `fmt:12` so existing books with highlights re-export automatically with the new layout.

## Checksum (SHA-256)
`5458f3dffe1390911e5c3640dcb3eb2583f6e623bf6c83b27eb0137f7612e0ba  tomedown.koplugin-v3.5.0-beta.3.zip`

# v3.5.0-beta.2 · 2026-12-25

## Added
- **KOnnotation sticker export support (follow-up to #73):** Tomedown now reads KOnnotation sticker packs straight from disk (`figurinhas/`, including bundled packs, user overrides, and loose user images under `minhas`), with no `require("konnotation/*")` dependency and no emoji mapping.
- **New `KOnnotation stickers` setting (global and per book):** visible in the menus only when KOnnotation is installed on the device. Choose one of 3 modes:
  - **Image (default):** copies only the stickers actually referenced in exported notes into `stickers/<pack>/<file>` (configurable in `Settings -> Export -> File names & folders`). Renders compactly as `<img src="<rel_path>" width="48" alt="<name>">` in Obsidian and Standard Markdown, and as `![<name>](<rel_path>)` in CommonMark. Mixed notes keep your text alongside the sticker; sticker-only notes skip empty text blocks. Missing sticker files fall back to Hide.
  - **Hide:** removes `[sticker: ...]` and `[figurinha: ...]` tokens cleanly using KOnnotation's line-removal rules. If no note text remains, the note block is omitted.
  - **Raw text:** keeps `[sticker: ...]` and `[figurinha: ...]` tags untouched.
- **Plain text and Reading Digest:** `.txt` exports and the Reading Digest always strip sticker tokens cleanly so raw tags do not leak into plain text views.
- **Cloud upload and folder migration:** exported stickers are queued for cloud upload (and included in "Upload all files again"). Renaming the stickers folder migrates existing `<pack>/<file>` subfolders and updates pending upload paths.
- **Translations:** added the new menu strings across all 5 language catalogs (`de`, `es`, `fr`, `it`, `pt_BR`).

## Changed
- Bumped export hash format to `fmt:11` so changing sticker mode, folder, or available sticker files triggers automatic re-export.

## Checksum (SHA-256)
`a62b4c1b7f90672268b134d286b94f5a2943107de0c70251732fc2f82ad402f1  tomedown.koplugin-v3.5.0-beta.2.zip`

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
