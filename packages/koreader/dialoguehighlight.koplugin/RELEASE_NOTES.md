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
