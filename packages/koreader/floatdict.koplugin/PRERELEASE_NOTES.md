# v6.6.0-beta.11 · 2027-01-02

Beta release for FloatDict v6.6.0 fixing beta update detection and bypassing stale cache on manual update checks.

### Fixed
- **Beta version stamping:** `tools/release-zip.sh` now writes the exact release tag version (for example `6.6.0-beta.11`) into the packaged `_meta.lua`, so **Check for beta updates** detects newer betas and the final `6.6.0` release correctly.
- **Fresh manual update checks:** Manual **Check for updates** and **Check for beta updates** now bypass the 1-hour cache so newly published releases appear right away. Silent checks continue to use the cache.

### Package
- Asset: `FloatDict.koplugin.zip` (109 files)
- SHA-256: `b315d8776587493302d97e40ce9f340bc06cc6d14d94467e03a8e4a2ce45c464`

### Updating from `v6.6.0-beta.01` to `v6.6.0-beta.10`
Older beta zips reported `6.6.0` inside `_meta.lua`, so the in-app updater treated them as newer than `6.6.0-beta.11`. To unblock future beta updates (your settings stay intact):
1. Open **About & Updates > Developer updates > Reset to latest stable release** (`v6.5.0`).
2. Restart KOReader.
3. Open **About & Updates > Check for beta updates** and install `v6.6.0-beta.11`.

Alternatively, extract `FloatDict.koplugin.zip` manually into `koreader/plugins/FloatDict.koplugin/`. Future beta updates and the final `6.6.0` release will then appear automatically.

# v6.6.0-beta.10 · 2027-01-02

Beta release for FloatDict v6.6.0 with cleaner Wikipedia breadcrumbs, configurable text selection behavior, smarter auto-fit positioning, and a tidier Wikipedia menu.

### Added
- **Wikipedia text selection mode:** Choose between **KOReader default** (1 word opens Dictionary, 2+ words open Wikipedia, hold 3s to swap) and **Wikipedia first** (short hold opens Wikipedia, hold 3s opens Dictionary) in the Wikipedia menu. Applies to both summary cards and full-screen articles.
- **Full-screen settings submenu:** Grouped **Full-screen style**, **Full-screen corners**, **Full-screen bar buttons**, and **Full-screen breadcrumbs** into a single **Full-screen settings** submenu. It hides automatically when **Full-screen articles** is turned off and updates live when toggled.

### Fixed
- **Cleaner Wikipedia breadcrumbs:** Expanding a summary card to a full-screen article in the same language now replaces the trailing summary step instead of repeating the same entry twice. Cross-language switches and the initial dictionary step stay intact.
- **Consistent near-word positioning:** Normalized selection boxes across Wikipedia and Translate, forwarded Small Menu boxes, cleared stale bridge context after cancellations or native fallbacks, and kept **Near word** active for auto-fit non-Kindle cards at any max height ceiling. Short summaries now hug the selected word and fall back to the screen edge only when the rendered height does not fit.
- **Instant empty-summary handling:** Entries returning KOReader's empty "No introduction." placeholder now show the translated "No summary available. Open the full article to read it." message immediately without an extra blocking request.

### Localization
- Updated all 5 translation catalogs (`en`, `es`, `it`, `pt`, `pt-BR`) for the new settings strings.

### Package
- Asset: `FloatDict.koplugin.zip` (109 files)
- SHA-256: `10ebdcb2abea29e81086deb72fb0118d23a3e2910af223a8bcda2100555ec237`

# v6.6.0-beta.09 · 2027-01-02

Fixed full-screen Wikipedia articles to use the globe icon (Language.svg / Language (Duotone).svg) for the top-left language switcher across all 4 layouts (Kobo, Classic, Kobo Compact, Kindle), keeping Translate Text distinct in the action bar. Added unit test coverage in tests/test_wiki_fullpage.lua.

# v6.6.0-beta.08 · 2027-01-02

## Full-screen Wikipedia articles

- Added a standalone full-screen Wikipedia article viewer with scrollable text and images, controlled by the new `Full-screen articles` toggle (default ON) in the Wikipedia submenu. Turning it off keeps the classic summary card and native full article view.
- Added independent `Full-screen style` (default Kobo) and `Full-screen corners` (Square or Rounded; Kindle is always Square) settings.
- Implemented all four layouts: Kobo (multi-row footer wrap), Classic (bold title, italic source, full-width footer with dividers), Kobo Compact (unified single-row header that wraps on overflow), and Kindle (always-square top tab bar with multi-row wrap).
- Added a dedicated `Full-screen bar buttons` editor (9th Wikipedia submenu item) with 2-level inheritance (`Inherit from Wikipedia`, default ON), snapshot copy when overriding, and clean zero-button layouts.
- Added the `Save as EPUB` action (`ACTION_WIKI_EPUB`) with bundled `EPUB.svg` and `EPUB (Duotone).svg` icons, wired `Translate Text.svg` and `Translate Text (Duotone).svg` for full-screen Translate, and removed Search-in-book and Search-in-dict from the full-screen bar.
- Added long-press text selection with word-count and hold-duration routing: single word short hold opens Dictionary, long hold (3 s or more) opens Wikipedia; multi-word phrase short hold opens Wikipedia, long hold opens Dictionary. Aligned the same routing on Wikipedia summary cards.
- Added adaptive breadcrumbs and lightweight cascade history (max depth 12, text cache limit 3, max 2 live full-screen articles) across summary cards (always on a top row in Kobo Compact) and all four full-screen layouts.
- Added an independent `Full-screen breadcrumbs` toggle (10th Wikipedia submenu item, inherits the global breadcrumbs setting).
- Preserved parent summary cards until a replacement lookup succeeds, reopened cached parents when child cards close, dismissed the lookup progress dialog before showing an article, and added a translated fallback when an article summary is empty.

## Copy selected text and Small Menu fix

- Added the `Copy selected text` (`Copy`) action (`ACTION_COPY`, hidden by default) with bundled `Copy.svg`. Available on dictionary cards, Small Menu, Wikipedia summary cards, and full-screen Wikipedia articles, and disabled when clipboard support is unavailable.
- Unified clipboard copying through a shared helper using `util.cleanupSelectedText`, also used by Floating Translate.
- Fixed Small Menu phrase handling by suppressing KOReader's "No results found" fuzzy-search dialog on multi-word phrase selections when Small Menu is enabled.

## Release notes and quality

- Bumped plugin version in `_meta.lua` from `6.5.0` to `6.6.0` (66 bundled SVG icons total).
- Updated all 5 translation catalogs (`en`, `es`, `it`, `pt`, `pt-BR`) for all new strings.
- Fixed `tests/test_edit_word.lua` to mutate the cached `Device.screen` table in place instead of replacing `package.loaded["device"]`.
- Verified with all 34 test suites passing (`LUA=luajit ./tests/run.sh`), `luac5.1`, and `luacheck` (0 warnings, 0 errors).

## Install

Download `FloatDict.koplugin.zip` below, extract it into your KOReader `plugins/` directory, and restart KOReader.

# v6.6.0-beta.07 · 2026-12-31

## What's New in v6.6.0-beta.7

- **Immediate Highlight Cleanup on Save**: Saving a word now clears the on-page selection right away, while keeping the selection snapshot available for Highlight, Add Note, external plugins, and cascade lookups (including cross-reference links and direct Translate/Wikipedia cards).
- **Close Button Position Preserved**: When you add the `Close popup` button to your bar, it now stays in its configured position at any card height (including 85% and above) without adding a duplicate automatic X at the top right. The automatic top-right X still appears when `Close popup` is off and the card is 85% or taller.

Includes everything from `v6.6.0-beta.6`.

## Verification
- `LUA=luajit ./tests/run.sh`: 32/32 suites green (`test_kindle_customization`: 47, `test_popup_layout`: 651, `test_user_reports_650`: 126, `test_l10n`: 6787)
- `luac5.1 -p`, `luajit -bl`, `luacheck`: 0 warnings / 0 errors in 35 files

**SHA-256 (`FloatDict.koplugin.zip`):** `cd31a7c2cc0d232d239da2be306e8b493347900d598b855bfd563fd158bd7fd2`
