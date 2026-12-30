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
