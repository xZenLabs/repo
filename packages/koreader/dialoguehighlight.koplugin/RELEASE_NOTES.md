# v0.3.1 · 2026-12-14

### Fixed
- **Old-KOReader search warning**: when KOReader is both missing an internal and too old to search across inline tags, the message now mentions both instead of only the missing internal. A `findText` that cannot be identified as KOReader's search wrapper no longer risks a false "too old" warning.

# v0.3.0 · 2026-12-14

### Added
- **More quotation conventions**: `Low-high` („…“ / „…”) for German, Czech, Polish, Hungarian and Romanian; `Reversed guillemets` (»…«) for German and Danish; and `Same-sided` (”…”) for Swedish and Finnish. All are off by default and work alongside the existing styles without highlighting the narration between quotes.
- **Quote-style detection**: **This book → Detect quote styles for this book** samples about 20 pages spread across the book, works out which quote marks its dialogue uses (including »…« vs «…» orientation, British single quotes, quotation dashes and unclosed multi-paragraph quotes), and saves them as the book's quote-style override. An opt-in **Auto-detect quote styles for new books** setting runs this once, in the background, the first time a book is opened.
- **Ignore short quotes without punctuation** (optional, off by default): skips scare quotes and titles such as “so-called” or “The Raven” (up to a configurable 1–8 words, default 3), while short replies that carry their own punctuation, like “No.” or “Wait—”, are still highlighted.
- **KOReader compatibility check**: on opening a book the plugin checks the KOReader internals it relies on. If a required one is missing, highlighting is turned off for that book instead of misbehaving; if an optional one is missing, the affected feature is named. Either way the details are logged and a message is shown once per KOReader version.

### Changed
- **Color-only styles on e-ink**: `Text tint` and `Text tint + embolden` are greyed out and labelled "color screens only" when color rendering is off, the Style summary notes when a color style is being shown as Embolden, and **Cycle dialogue highlight style** skips them on grayscale screens.
- **Renderer cleanup**: `dialogue_renderer.lua` is about 450 lines shorter. Light and dark page handling share one loop, the RGB24 and RGB32 fast paths share per-pixel functions, and Dim narration and Dim dialogue share their row and span code. The refactor alone produces byte-for-byte identical output to 0.2.4 across every buffer type, rotation, night mode, style and strength; the only rendering change in this release is the tint fix below.

### Fixed
- **Tint palette in night mode**: `Text tint` and `Text tint + embolden` picked the dark-page palette (pale ink) when a dark-background book was shown inverted (Android night mode, hardware-inverted e-ink night mode, or software-inverted RGB night mode), so dialogue appeared as pale color on a light page. They now use the palette for the background actually on screen.
- README version header and the style list in "How It Works".

# v0.2.4 · 2026-12-04

### Fixed
- **Cross-page straight-quote parity**: Merges carryover and backward inline spans into the forward scan before overlap filtering so mid-block page breaks inside straight double quotes (`"..."`) never drop spoken dialogue or highlight inter-quote narration.
- **HW-inverted color e-ink night mode & Kaleido waveforms**: Detects hardware-inverted night mode (`Screen.night_mode` with `bb:getInverse() == 0`) for RGB tint, shade, and underline presets, and sets `dithered` on Kaleido color e-ink devices so colored dialogue uses color refresh waveforms.
- **Overlays, Dictionary, and Find All**: Checks the per-page box cache before overlay/search guards so menus, toasts, Find All, and Dictionary popups do not hide cached highlights or clear active selections.
- **Multi-page quote jumps, scroll clamping, and nested single quotes**: Relaxes the mid-paragraph backward-scan trigger for full-page quote interiors, clamps the scroll-mode lookahead window when a pass is pre-filtered or truncated, and closes `curly_single` cleanly before `”`, `"`, `»`, and `}`.
- **Per-book Enable toggle & menu summaries**: Top-level `Enable` checkbox now reflects and toggles the active per-book override when set; `Style`, `Color preset`, and `Strength` show current values in the menu, and `Color preset` is gated to color-capable screens and styles.

### Performance
- **Fast RGB embolden (`emboldenRGBFast`)**: Adds direct FFI `int32_t*` and byte fast paths with left-neighbor carry for `embolden` on `TYPE_BBRGB32` and `TYPE_BBRGB24` displays.
- **Faster 32-bit ARM e-ink rendering**: Uses signed `int32_t*` background skipping and in-register byte extraction in `dimBB8ContiguousSpan`, reuses it in `dimDialogueBB8`, adds left-pixel carry and background early-skip in `emboldenBB8`, and hoists inner row-span helpers out of `dimNarrationBB8` and `dimNarrationRGBFast`.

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
