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

# v6.6.0-beta.2 · 2026-12-30

## What's New in v6.6.0-beta.2

- **Monolingual vs. Bilingual Dictionaries** (suggested by `u/Ramo_Rami`): Mark any installed dictionary as bilingual in **Settings > Dictionaries > Bilingual dictionaries**. Monolingual dictionaries appear first, while bilingual definitions stay one tap away via the inline link, the dictionary results menu, or the optional **Bilingual** toolbar/tab button. Includes an auto-fallback toggle (on by default) when monolingual dictionaries have no match, plus per-frame state isolation during cascade lookups and nearby-word stepping.
- **Per-Book Pinned Dictionaries** (suggested by `u/rem_nant`): Pin and reorder preferred dictionaries per book in the unified 2-tab **Dictionaries & order** modal (**This book** and **Global order**), with exclusive pinned-only mode on by default once at least one dictionary is pinned (the `Pinned (0)` checkbox stays unchecked and disabled until you pin a dictionary).
- **Flashcards Improvements**: Added directional action chips (`→ ★ Pinned` / `→ All` and `→ Bilingual (N)` / `→ Monolingual (N)`) in the definition view, plus cleaner HTML line-break and paragraph formatting.
- **Wikipedia & Cascade Updates**: Added configurable Wikipedia card height, proportional thumbnail scaling, and inline cascade breadcrumbs.

## What to Test

- [ ] **Bilingual dictionaries**: Mark one or more dictionaries as bilingual, look up a word with hits in both monolingual and bilingual dictionaries, and switch between them using the inline link, the results menu, or the optional **Bilingual** button.
- [ ] **Auto-fallback**: Look up a word that only exists in a bilingual dictionary with auto-fallback **ON** (shows the bilingual definition directly) and with auto-fallback **OFF** (shows the compact monolingual placeholder with a tap to reveal bilingual hits).
- [ ] **Per-book pinned dictionaries**: Open a book, check that **Use only pinned dictionaries** is unchecked and disabled when 0 dictionaries are pinned, pin one or more dictionaries, and verify that lookups and **Global order** behave as expected.
- [ ] **Flashcards directional `→` chips**: Open Flashcards, tap **See Definition**, and test switching between `→ ★ Pinned` / `→ All` and `→ Bilingual (N)` / `→ Monolingual (N)` while checking that the active dictionary label and `1/N` counter stay accurate.

# v6.6.0-beta.1 · 2026-12-30

## What's New in v6.6.0-beta.1

### Per-Book Pinned Dictionaries (suggested by u/rem_nant)
- **Quick pin from the card**: Tap the dictionary name on any lookup card (even when there is only 1 result) and tap **☆ Pin for this book** (`★` indicator on e-ink).
- **Exclusive by default**: When a book has one or more pinned dictionaries, FloatDict queries and displays **only** those dictionaries for that book (avoiding definitions from dictionaries in other languages), with an opt-out toggle (**Use only pinned dictionaries**) if you prefer KOReader's native priority behavior.
- **Unified Dictionaries modal**: Combined *Dictionary order* and *Pinned dictionaries (this book)* into a single 2-tab modal (**★ This book** | **Global order**) under **Settings → Dictionary → Dictionaries & order**.
- **Word Review & Flashcards scope**: Word Review still queries all dictionaries by default (with pinned ones ordered first) and adds an in-place toggle (**All** / **★ Pinned**) in Flashcards and the *Word to review* card menu.

### Wikipedia & Cascade Improvements (suggested by u/Ramo_Rami)
- **Wikipedia card height setting**: Customize the height of floating Wikipedia cards to fit your screen and reading preferences.
- **Inline cascade breadcrumbs**: Navigate back through chained word lookups with clean inline breadcrumbs inside the floating card.

### Localization & Quality
- Updated translations across all supported languages (`en`, `it`, `es`, `pt`, `pt-BR`).
- Expanded automated test suite (31/31 test suites passing).
