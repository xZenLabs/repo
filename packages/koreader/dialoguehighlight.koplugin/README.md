# Dialogue Highlight (`dialoguehighlight.koplugin`)

**Version 0.3.1** — A KOReader plugin that visually distinguishes spoken dialogue in reflowable ebooks without altering the book file or breaking reflow.

## Previews (Simulated Renders)

### Embolden (e-ink)
![Embolden comparison across Light, Sepia, and Dark modes](docs/preview-embolden.png)

### RGB Text Tint Presets (Light & Dark Modes)
![RGB text tint presets in Light mode](docs/preview-tint-light.png)

![RGB text tint presets in Dark mode](docs/preview-tint-dark.png)

### Dim Narration (Dialogue, Saved Highlights & Footer Protected)
![Dim narration comparison across Light, Sepia, and Dark modes](docs/preview-dim-narration.png)

## Features

- **Seven visual styles:**
  - **Embolden (e-ink):** Enhances stroke weight of dialogue text directly on the framebuffer using a fast LuaJIT FFI `TYPE_BB8` lookup table + `+1px` horizontal ink shift with a noise floor (`d < 12`) so e-ink backgrounds remain crisp. Automatically adapts to light, sepia, and dark (night) modes and all 4 screen rotations, with a generic fallback for 4-bit grayscale and RGB buffers.
  - **Text tint (color):** Tints dialogue text on RGB screens using anti-aliasing-preserving color interpolation between the detected background and the chosen color preset (with light/sepia and dark-mode palettes), falling back safely to emboldening on grayscale e-ink screens.
  - **Text tint + embolden:** Combines RGB text color tinting with stroke emboldening on color screens, with a grayscale embolden fallback on e-ink.
  - **Background shade:** Draws a subtle, medium, or strong background tint behind dialogue spans (using the selected color preset on RGB screens, or grayscale shading on e-ink).
  - **Underline:** Draws a clean underline beneath dialogue spans.
  - **Dim narration:** Keeps spoken dialogue and saved highlights at full contrast while softening surrounding narration inside the page content area (respecting page margins, header, and footer).
  - **Dim dialogue:** Inverse of `Dim narration` — softens spoken dialogue toward the background while keeping narration and saved highlights at full contrast.
- **Six color presets:** `Navy`, `Warm brown`, `Forest green`, `Burgundy`, `Slate`, and `Amber` (used by `Text tint`, `Text tint + embolden`, `Background shade`, and `Underline` on color screens).
- **Configurable strength levels:** `Subtle`, `Medium`, `Strong`, and `Custom` (configurable contrast gain `1.00–2.00` and stroke shift `0.00–1.00`).
- **Ten configurable quotation styles:**
  - Curly double quotes (`“…”`) — enabled by default
  - Straight double quotes (`"…"`) — enabled by default
  - Guillemets (`«…»`) — enabled by default
  - CJK corner brackets (`「…」` / `『…』`) — enabled by default
  - Curly single quotes (`‘…’`) — optional (disabled by default to avoid apostrophe/contraction false positives)
  - Quotation dash (`—` / `―`) — optional (matches paragraph-leading quotation-dash dialogue while ignoring inline em-dashes in narration)
  - Multi-paragraph English (`“…`) — optional (matches English dialogue paragraphs that open with `“` or `"` and omit a closing quote until the final paragraph)
  - Low-high (`„…“` / `„…”`) — optional (German, Czech, Polish, Hungarian, Romanian)
  - Reversed guillemets (`»…«`) — optional (German, Danish)
  - Same-sided (`”…”`) — optional (Swedish, Finnish)
- **Quote-style detection:** **This book → Detect quote styles for this book** samples about 20 pages across the book and turns on just the quote styles its dialogue uses, saved as that book's override. Turn on **Auto-detect quote styles for new books** to do this automatically, once, the first time each book is opened.
- **Ignore short quotes (optional):** Skips scare quotes and titles such as “so-called” or “The Raven” (quotes of up to 1–8 words, default 3, with no punctuation inside the quote marks). Short replies like “No.” or “Wait—” keep their punctuation and are still highlighted.
- **Per-book overrides:** Override enabled/disabled state (`Use global`, `Force on`, `Force off`) and quote styles per book via KOReader's `doc_settings`, with a one-tap **Reset book overrides** action.
- **Cross-page dialogue support:** Tracks dialogue spans that cross page breaks so quotes starting on the previous page or continuing onto the next page stay highlighted cleanly.
- **Color-aware menus:** `Text tint` and `Text tint + embolden` are greyed out on grayscale screens and skipped by the cycle-style gesture, since they would look the same as `Embolden` there.
- **KOReader compatibility check:** If a KOReader update removes or renames an internal the plugin relies on, highlighting is turned off for that book (required internals) or the affected feature is named (optional ones), with a one-time message per KOReader version and details in the log. On KOReader versions too old to search across inline tags, it asks you to update, since dialogue that mixes italic or bold with normal text would otherwise be highlighted only partly or not at all.
- **Zero-crash safety & caching:** Caches detected boxes per page/layout, skips scanning during active text selection or search, skips offscreen thumbnails, protects saved highlights, and wraps both detection and rendering in `pcall`.
- **Gesture / Dispatcher actions:**
  - `Toggle dialogue highlight` (`toggle_dialogue_highlight`)
  - `Cycle dialogue highlight style` (`cycle_dialogue_highlight_style`)

## Supported Devices & Formats

- **Devices:** Any device running KOReader (Kindle, Kobo, PocketBook, Boox/Android, Linux, macOS, etc.), including grayscale e-ink and color RGB screens.
- **Formats:** Reflowable CREngine documents (EPUB, FB2, MOBI, AZW3, TXT, HTML, RTF, DOC, CHM, etc.). Fixed-layout documents (PDF, DjVu, CBZ) are automatically ignored.

## Installation

1. Download `dialoguehighlight.koplugin.zip` from the [Releases](../../releases) page (or clone this repository).
2. Extract the `dialoguehighlight.koplugin` folder into your KOReader `plugins/` directory:
   - **Kindle:** `/mnt/us/koreader/plugins/dialoguehighlight.koplugin/`
   - **Kobo:** `.adds/koreader/plugins/dialoguehighlight.koplugin/`
   - **Android:** `/sdcard/koreader/plugins/dialoguehighlight.koplugin/`
   - **Desktop / Linux:** `~/.config/koreader/plugins/dialoguehighlight.koplugin/`
3. Restart KOReader and open any EPUB or other reflowable book.

## Usage & Settings

Open the top menu while reading a book and go to **Tools → Dialogue highlight**:

- **Enable:** Turn dialogue highlighting on or off globally.
- **Style:** Choose `Embolden (e-ink)`, `Text tint (color)`, `Text tint + embolden`, `Background shade`, `Underline`, `Dim narration`, or `Dim dialogue`.
- **Color preset:** Choose `Navy`, `Warm brown`, `Forest green`, `Burgundy`, `Slate`, or `Amber`.
- **Strength:** Choose `Subtle`, `Medium`, `Strong`, or `Custom…` (configure contrast gain `1.00–2.00` and stroke shift `0.00–1.00`).
- **Quote styles:** Enable or disable individual quotation mark sets (edits per-book quote styles when a per-book quote override is active, or global defaults otherwise). Also holds `Ignore short quotes without punctuation`, `Short quote length`, and `Auto-detect quote styles for new books`.
- **This book:** Configure per-book overrides (`Use global enabled setting`, `Force on for this book`, `Force off for this book`, `Detect quote styles for this book`, `Override quote styles for this book`, and `Reset book overrides`).

Global settings are persisted in `<KOReader settings dir>/dialogue_highlight.lua`. Per-book overrides are saved in each book's KOReader sidecar `doc_settings`.

You can assign **Toggle dialogue highlight** or **Cycle dialogue highlight style** to gestures via **Settings → Taps and gestures → Gesture manager**.

## How It Works

1. `main.lua` subclasses `WidgetContainer` (`is_doc_only = true`), registers itself as a `ReaderView` module (`dialogue_highlight`) on CREngine documents, and hooks `onReadSettings` / `onSaveSettings` for per-book overrides.
2. During `ReaderView:paintTo`, `dialogue_finder.lua` queries CREngine's native search API directly (`doc._document:findText` / `doc._document:clearSelection`, bypassing `doc:findText` so KOReader's render buffer is never invalidated), merges same-line bounding boxes, handles cross-page spans, and caches the result for the current page and layout.
3. `dialogue_renderer.lua` applies the selected style (`embolden`, `tint`, `tint_embolden`, `shade`, `underline`, `dim_narration`, or `dim_dialogue`) to the active `Blitbuffer`, respecting page margins, header, footer, and saved highlights.
4. Layout, typography, view mode, and document lifecycle events (`DocumentRerendered`, `DocumentPartiallyRerendered`, `SetDimensions`, `RestoreDimensions`, `SetVisiblePages`, `SetStatusLine`, `ChangeViewMode`, `RenderingModeUpdate`, `ColorRenderingUpdate`, `ToggleHideNonlinear`, `CloseDocument`) automatically invalidate the cache.

## Known Limitations

- A single uninterrupted quote spanning 3 or more pages is carried over cleanly during sequential reading, but jumping directly to an uncached middle page that contains neither the opening nor closing quotation mark will not detect it until the opening page is visited.
- On grayscale e-ink screens (`BB8`/`BB4`), `Text tint` and `Text tint + embolden` fall back to stroke emboldening.
- With the default quote styles, German `„…“` and `»…«` dialogue is not recognised (and `«…»` matching can catch the narration between `»…«` quotes). Run **Detect quote styles for this book**, or turn on auto-detection, for books in those conventions.
- `Ignore short quotes` decides by punctuation inside the quote marks, so short British-style dialogue that puts punctuation outside (‘Come here’, she said) is skipped too. It is off by default.
- Because CREngine's enhanced regex search buffers paragraphs starting at the current page's first visible character, an inline em-dash that happens to wrap onto the exact first character of a new page may occasionally match `Quotation dash` for the remainder of that paragraph.

## Development & Tests

Run the local verification scripts from the plugin root (requires Python 3.10+ and Pillow for the visual test):

```bash
python tests/check_lua.py
python tests/test_quotes.py
python tests/test_perf.py
python tests/test_plugin_lua.py
python tests/visual_embolden_test.py
```

- `tests/check_lua.py` — Runs `luajit`/`luac` when available on `PATH` and performs a Python-based Lua 5.1/LuaJIT syntax, block-balance, `require`, and module-contract check.
- `tests/test_quotes.py` — Tests dialogue quote patterns across curly double, straight double, guillemets, CJK brackets, curly single, quotation dash, multi-paragraph English, contractions/apostrophes, cross-page quotes, and nested/adjacent quotes.
- `tests/test_perf.py` — Verifies v0.2.3 forward page-turn optimizations: static source contracts, CREngine `findText` pre-filter and 3-page lookahead span caching simulations, `TYPE_BB8` 4-byte alignment parity, and `TYPE_BBRGB24`/`TYPE_BBRGB32` FFI night-mode parity (plus a direct LuaJIT check when `luajit` is on `PATH`).
- `tests/test_plugin_lua.py` — Runs the plugin's real Lua code under LuaJIT: quote-style detection, the short-quote filter, style cycling on grayscale vs color screens, the compatibility check, and detection saving per-book settings (KOReader UI modules are stubbed). Needs `luajit` on `PATH` or `pip install lupa`; skipped otherwise.
- `tests/visual_embolden_test.py` — Renders visual verification panels for embolden, RGB text tint (all presets + tint+embolden), and dim narration across Light, Sepia, and Dark themes. Set `FONT_PATH` (or `DIALOGUE_TEST_FONT`) to test a specific `.ttf`/`.otf` font, or let it fall back to system serif fonts.

## License

MIT License — Copyright (c) 2026 lambda3141. See [LICENSE](LICENSE).
