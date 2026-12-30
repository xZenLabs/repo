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
