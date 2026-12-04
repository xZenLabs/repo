# v0.2.3 · 2026-12-04

### Performance
- **Eliminated wasted full-book scans**: Pre-filters visible page text in Lua before calling CREngine's `findText`, gating `quotation_dash` and straight-quote `multiparagraph_english` on actual line-leading delimiters and triggering `curly_single` on opening `‘` (U+2018) rather than apostrophe `’` (U+2019).
- **3-page lookahead span caching**: Caches XPointer spans returned across CREngine's 3-page forward search window so roughly 2 out of every 3 sequential forward page turns skip regex scanning altogether while preserving cross-page quotes, 2-page mode, and random jumps.
- **Faster per-page detection & paint**: Skips redundant overlap sorting on single non-overlapping quote passes, caps `MAX_HITS` at `256`, and computes `dim_narration` content/highlight rects only when `Dim narration` is active.
- **Faster e-ink `Dim narration` & color RGB rendering**: Adds alignment-safe 4-byte `uint32_t` background skipping for `dim_narration` on `TYPE_BB8` e-ink screens and direct LuaJIT FFI fast paths for `TYPE_BBRGB24`/`TYPE_BBRGB32` across `Text tint`, `Text tint + embolden`, `Dim narration`, and `Dim dialogue` (preserving night-mode colors across normal, Android, and software-invert RGB devices).

### Fixed
- Cleared CREngine's internal selection immediately after visible-text pre-checks, guarded against regex-complexity errors poisoning EOF caching, and preserved mid-paragraph continuations for `quotation_dash` and `multiparagraph_english` on scroll rescans and random page jumps.

# v0.2.2 · 2026-12-01

### Added
- **Dim dialogue (`dim_dialogue`)**: Inverse of `Dim narration` — softens spoken dialogue toward the background while keeping narration, margins, footer, and saved highlights at full contrast. Works across light, sepia, and dark modes on both grayscale e-ink (fast `TYPE_BB8` path, all 4 rotations) and color RGB screens, and is included in the Style menu and `Cycle dialogue highlight style` Dispatcher action.

# v0.2.1 · 2026-11-30

### Fixed
- Fixed multi-paragraph English dialogue detection when an unclosed curly quote starts mid-paragraph (for example, after a dialogue tag or narration like `“First clause,” she says. “Long speech continuing across paragraphs.`).

# v0.2.0 · 2026-11-30

### Added
- **RGB text tinting & colored shading**: Added `Text tint` and `Text tint + embolden` styles plus colored `Background shade` and `Underline` on color screens, with six light/dark presets (`Navy`, `Warm brown`, `Forest green`, `Burgundy`, `Slate`, `Amber`) and automatic grayscale fallback on e-ink.
- **Dim narration**: Added `Dim narration` style to soften non-dialogue text while keeping spoken dialogue, saved highlights, margins, header, and footer at full contrast.
- **Per-book overrides**: Override enabled/disabled state (`Use global`, `Force on`, `Force off`) and quote styles per book in KOReader `doc_settings`, with a one-tap reset option.
- **More dialogue formats**: Added toggleable quotation-dash (`—` / `―`) and multi-paragraph English (`“…`) dialogue detection.
- **Custom strength**: Added `Custom…` strength setting for configurable contrast gain (`1.00–2.00`) and horizontal stroke shift (`0.00–1.00`).
- **Gesture action**: Added `Cycle dialogue highlight style` Dispatcher action alongside `Toggle dialogue highlight`.

### Fixed
- Fixed night-mode RGB color inversion on Android and software-invert color devices.
- Fixed `Dim narration` content area in scroll view mode so top and bottom bands are not left undimmed.
- Fixed menu update behavior on custom strength and per-book override items, and ignored hidden saved highlights.

# v0.1.0 · 2026-11-29

### Added
- Initial release of `dialoguehighlight.koplugin` for reflowable CREngine ebooks (EPUB, FB2, MOBI, TXT, etc.).
- Three highlight styles (`Embolden (e-ink)`, `Background shade`, `Underline`) at `Subtle`, `Medium`, and `Strong` strengths, adapting to light, sepia, and dark modes across all 4 screen rotations.
- Configurable quote styles (`“…”`, `"…"`, `«…»`, `「…」` / `『…』`, and optional `‘…’`) with cross-page dialogue carryover and saved-highlight protection.
- `Toggle dialogue highlight` Dispatcher action for gesture binding.
