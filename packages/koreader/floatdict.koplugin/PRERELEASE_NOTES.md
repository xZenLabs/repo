# v6.6.0-beta.7 · 2026-12-31

## What's New in v6.6.0-beta.7

- **Immediate Highlight Cleanup on Save**: Saving a word now clears the on-page selection right away, while keeping the selection snapshot available for Highlight, Add Note, external plugins, and cascade lookups (including cross-reference links and direct Translate/Wikipedia cards).
- **Close Button Position Preserved**: When you add the `Close popup` button to your bar, it now stays in its configured position at any card height (including 85% and above) without adding a duplicate automatic X at the top right. The automatic top-right X still appears when `Close popup` is off and the card is 85% or taller.

Includes everything from `v6.6.0-beta.6`.

## Verification
- `LUA=luajit ./tests/run.sh`: 32/32 suites green (`test_kindle_customization`: 47, `test_popup_layout`: 651, `test_user_reports_650`: 126, `test_l10n`: 6787)
- `luac5.1 -p`, `luajit -bl`, `luacheck`: 0 warnings / 0 errors in 35 files

**SHA-256 (`FloatDict.koplugin.zip`):** `cd31a7c2cc0d232d239da2be306e8b493347900d598b855bfd563fd158bd7fd2`

# v6.6.0-beta.6 · 2026-12-30

## What's New in v6.6.0-beta.6

- **Stuck Highlight After Save Fix** (reported by u/uanitasuanitatum): Added `ACTION_VOCABULARY` to `keep_open` in `modules/preview.lua` so tapping *Save* keeps the dictionary card open across Classic, Kobo, and Kobo Compact styles, allowing card dismissal to clear the page highlight cleanly.
- **Session Highlight Cleanup Parity**: Added highlight cleanup when opening *Vocabulary Builder*, *Settings*, *Search*, or standalone *Lookup History* from the Small Menu, Floating Translate, and Floating Wikipedia, plus standalone *Save* on the Small Menu and Kindle X-Ray disabled parity.

Includes everything from `v6.6.0-beta.5`.

## Verification
- `LUA=luajit ./tests/run.sh`: 32/32 suites green (`test_user_reports_650`: 116, `test_floating_translate`: 149, `test_floating_wikipedia`: 215, `test_l10n`: 6787)
- `luac5.1 -p`, `luajit -bl`, `luacheck`: 0 warnings / 0 errors
- Verified in KOReader headless runtime (`/usr/lib/koreader/luajit`, `SDL_VIDEODRIVER=dummy`): `ReaderHighlight.hold_pos`, `selected_text`, and `clear_id` clear cleanly after *Save* + card close and *Open Vocab*.

**SHA-256 (`FloatDict.koplugin.zip`):** `36a071b17ce4217c62c699ec22e48b1fcb91e04fd80d73bce02d1d559ed6a1b9`

# v6.6.0-beta.5 · 2026-12-30

## What's New in v6.6.0-beta.5

- **Vocabulary Builder Multi-Word Auto-Add Fix** (reported by u/Longjumping_Ad_1177): Fixed `patchVocabBuilder()` to accept KOReader's `HandlerSandbox`-wrapped event handlers (callable tables with `__call`), added a `registerPostInitCallback` fallback, and ensured clean own-vs-inherited restoration on `destroy()`. Multi-word selections are now reliably skipped by KOReader's *Auto add new words* on real devices, while single-word auto-add and explicit manual *Save for review* actions continue to work as expected.

Includes everything from `v6.6.0-beta.4`.

## Verification
- `LUA=luajit ./tests/run.sh`: 32/32 suites green (`test_wordreview`: 77 assertions)
- `luac5.1 -p`, `luajit -bl`, `luacheck`: 0 warnings / 0 errors
- Tested on device: multi-word lookups skipped by auto-add, single-word auto-add and manual *Save for review* preserved.

**SHA-256 (`FloatDict.koplugin.zip`):** `d3945a0ba2f45850618067e89584e68b2b1adeb6263fa5f609c2fe30fe8fd22c`

# v6.6.0-beta.4 · 2026-12-30

## What's New in v6.6.0-beta.4

- **Dedicated Wikipedia Language Switcher & Configuration** (suggested by u/uanitasuanitatum): Added a dedicated Language button (with new Editorial Line and Bold Duotone Globe icons) to Floating Wikipedia cards. Tap it to switch between active Wikipedia languages or open **Configure languages...** to set comma-separated language codes (saved directly to KOReader's `wikipedia_languages`), while keeping the bottom-left `Wikipedia EN` menu focused on article results.
- **KOAssistant Action Discovery & Semantic Icons** (reported by u/Longjumping_Ad_1177): Expanded external plugin discovery to include KOAssistant highlight-dialog actions (`+note`, `AI Wiki`, `Chat (KOA)`, `Deep Analysis`, `Dictionary (KOA)`, `Quick Define`), mapped each action to a distinct semantic icon, and added Spanish, Italian, and Portuguese label matching.
- **Kindle & Small Menu E-Ink Contrast** (reported by u/Longjumping_Ad_1177): Switched inactive Kindle tab text and Small Menu button text to pure black and removed dimming from inactive Kindle tab icons for crisp readability on e-ink displays (disabled tabs remain gray and non-interactive).
- **Vocabulary Builder Multi-Word Filter** (reported by u/Longjumping_Ad_1177): Multi-word selections no longer auto-save into KOReader's Vocabulary Builder while Floating Dictionary is active with Smart Highlight disabled (manual Save continues to work as expected).
- **Wikipedia Height & Prose Typography** (suggested by u/Ramo_Rami): Fixed the Wikipedia custom card height `SpinWidget` so `Set` is enabled immediately at the 75% default, and added `dict_justify` alignment plus paragraph indentation and spacing to Floating Wikipedia summaries.
- **Live Corners on Customize Appearance** (suggested by u/Ramo_Rami): The Customize appearance modal frame now updates its own outer corner radius live as you switch Popup corners or Style.
- **Highlight Lifecycle, Cascade & Small Menu Fixes** (reported by u/uanitasuanitatum): Keeping Save open no longer leaves words stuck highlighted, Vocab/Settings actions clear the page highlight cleanly, cascade lookups handle vararg-wrapped `onLookupWord` hooks (such as X-Ray), and the Small Menu closes automatically on cascade steps or when a rebuilt card overlaps it.

## What to Test

- [ ] **Wikipedia Language button**: Open a Floating Wikipedia card in Kindle and Classic/Kobo/Compact, tap the Globe icon, configure languages (e.g. `en, it, de`), switch languages, and verify the bottom-left `Wikipedia EN` menu lists only article results.
- [ ] **Small Menu & cascade**: Open a dictionary card with the Small Menu visible, then trigger a cascade lookup or swipe dictionaries and verify the Small Menu dismisses cleanly without overlapping the card.
- [ ] **KOAssistant buttons**: Check `Button Bar` and the popup toolbar with KOAssistant enabled to confirm individual actions appear with distinct icons.
- [ ] **Vocabulary Builder filter**: With Smart Highlight off and KOReader `Auto add new words` on, look up a multi-word phrase, close the card without tapping Save, and verify the phrase is not auto-saved.

# v6.6.0-beta.3 · 2026-12-30

## What's New in v6.6.0-beta.3

- **Configurable Popup Corners (suggested by `u/geralddlareg`)**: Added a 3-state **Popup corners** setting (**Style default** / **Rounded** / **Square**) in **Appearance** and **Customize appearance** (with live wireframe preview). Kobo and Kobo Compact can now use rounded corners, Classic can use square corners, and Kindle stays full-bleed square while preserving your saved preference.
- **Small Menu Rounded Border Fix**: Removed the opaque square background on `PreviewButton` so top and bottom rows no longer cut white notches out of rounded outer card borders.
- **Redesigned Bilingual Icons & Modal Toggles**: Redesigned `Bilingual.svg` (Editorial Line) and `Bilingual (Duotone).svg` (Bold Duotone) with clean, symmetric 24x24 geometry for e-ink clarity. Added two independent toggles in **Bilingual dictionaries**: **Show Bilingual button in toolbar** (synced 1:1 with `Buttons & Icons`) and **Show inline link in definition** (also wired `ACTION_BILINGUAL` into the Word Review footer).
- **Monolingual vs. Bilingual Dictionaries (suggested by `u/Ramo_Rami`)**: Mark installed dictionaries as bilingual in **Settings > Dictionaries > Bilingual dictionaries** so monolingual definitions appear first, with auto-fallback and per-frame cascade isolation.
- **Per-Book Pinned Dictionaries (suggested by `u/rem_nant`)**: Pin and reorder preferred dictionaries per book in the unified 2-tab **Dictionaries** modal (**This book** and **Global order**), plus Flashcards directional action chips and cleaner HTML formatting.
- **Wikipedia & Cascade Updates**: Added configurable Wikipedia card height, proportional thumbnail scaling, and inline cascade breadcrumbs.

## What to Test

- [ ] **Popup corners & Small Menu**: Switch **Corners** between **Style**, **Rounded**, and **Square** in **Customize appearance** (e.g. Kobo Compact with Rounded corners) and verify both the dictionary card and the Small Menu render clean rounded borders without corner notches.
- [ ] **Bilingual icon & toggles**: Open **Dictionaries > Bilingual dictionaries**, toggle **Show Bilingual button in toolbar** and **Show inline link in definition**, and check the redesigned Editorial Line / Bold Duotone Bilingual icon in the popup toolbar (including Word Review) and inline link visibility in definitions.
- [ ] **Bilingual separation & Auto-fallback**: Look up words matching both monolingual and bilingual dictionaries (and words matching only bilingual dictionaries with auto-fallback ON and OFF).
- [ ] **Per-book pinned dictionaries & Flashcards**: Pin/unpin dictionaries per book, verify `Pinned (0)` stays unchecked and disabled until a dictionary is pinned, and test Flashcards `→ ★ Pinned` / `→ All` and `→ Bilingual (N)` / `→ Monolingual (N)` chips.
