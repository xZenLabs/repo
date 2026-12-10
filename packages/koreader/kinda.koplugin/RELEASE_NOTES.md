# v2.5.0 · 2026-12-04

• **Reading stats:** Added a Kindle-style Reading stats page in the Library `⋮` menu and Settings showing Today, Last 7 Days, daily streak, 7-day reading bars, and recent books.
• **Kindle Paperwhite 5 stability & RAM fix:** Eliminated leaked native `Blitbuffer` allocations and duplicate cover decodes across Home, Library, Navbar, and Book List while keeping flat library and fill-frame covers enabled.
• **Gallery cover cleanup (`.nomedia`):** Moved Store cover thumbnails to `cache/.kinda-store` with `.nomedia` (migrating/removing old `cache/kinda-store`) and added `screenshots/.nomedia` so covers don't clutter device photo galleries.
• **Lock screen clock toggle:** Added **Settings → Appearance → Lock screen: show clock (time at sleep)** (default on) and documented why e-ink deep sleep shows sleep time rather than live ticks.
• **Automatic Wi-Fi update alerts:** Added **Settings → Appearance → Check for updates automatically on Wi-Fi** (default on) to prompt once per new release while connected on Home/Library.

Install: unzip into KOReader's plugins folder, or use Kinda → Check for updates.

# v2.4.1 · 2026-12-03

• Added brightness slider to Control Centre (on by default when your device has a frontlight; turn off anytime in Settings → Appearance → Control centre: brightness slider). Supports −/+ tap steps, tapping anywhere on the bar, and horizontal dragging.
• Fixed Anna's Archive Browse LibGen stalling on Loading... and UI freezes/ANR on Android:
  • Updated LibGen User-Agent so active mirrors return results instead of nginx placeholder pages.
  • Prioritized faster live LibGen mirrors and switched Browse LibGen away from empty queries that timed out.
  • Runs Anna's Archive scraping/downloads in a cancellable background subprocess via Trapper.

Install: unzip into KOReader's plugins folder, or use Kinda → Check for updates.

# v2.4.0 · 2026-12-03

• Bundled Z-Library (ZlibraryKO/zlibrary.koplugin v1.0.65) and Anna's Archive (fischer-hub/annas.koplugin v0.2.5) directly into Kinda Store — no separate plugins required:
  • Built-in Z-Library account setup UI (Email & Password sign-in, Session Tokens userId/userKey, Mirror URL, Auto-discover Mirror, Sign out), accessible from the Store switcher (Z-Library account…), automatic sign-in prompts, and Settings → Appearance.
  • Automatically imports existing standalone Z-Library credentials once if present, then stores them in KOReader's kinda_zlibrary.lua settings so they survive Kinda updates.
  • Isolated module namespaces and caches (.kinda_zlibrary and cache/annas_domains_cache.txt) to avoid clashing with standalone plugins, with no duplicate top-level KOReader menus.
  • Per-source Settings → Appearance toggles (Store: Z-Library, Store: Anna's Archive).

Install: unzip into KOReader's plugins folder, or use Kinda → Check for updates.

# v2.3.0 · 2026-12-03

- **Goodreads** (Settings → Goodreads). No sign-in, no password:
  - **Import** your Goodreads library export: read books are marked finished, currently reading as reading, Want to Read goes on Up next, ratings and reviews are copied, and your shelves become collections. If the tablet already has a rating or status, the tablet wins.
  - Your rating and the Goodreads average show in the book menu and in About this book.
  - **Export to Goodreads** writes a CSV of only the books you rated, reviewed or finished since the last import/export, ready for Goodreads' Import books.
  - Optional **Want to Read sync** from your public shelf (type your profile number once): on demand, or once a day when Wi-Fi is already on. Sees the 100 most recently added books.
  - **Goodreads: Want to Read** in the Store: books on that shelf you don't have yet; Download lets you pick a catalogue to search.
- **Before you go**: a Kindle-style page at the end of a book to rate it, write a short review, mark it finished and start the next book from Up next. Turn it off under Tools → Kinda.
- Kindle-style **Collections**, **Reading history** and **Folder shortcuts** screens (Library ⋮), a collection picker with ticks, and one menu for **selected books** (Up next, finished/reading, collections, move, copy, delete).

Install: unzip into KOReader's plugins folder, or use Kinda → Check for updates.

# v2.2.3 · 2026-11-30

- **Same-size covers now work**: in 2.2.2 the Library covers kept their different sizes because the cover grid wasn't hooked in time. Every cover now fills the same book-shaped tile.
- KOReader's small "has a description" box beside some covers is hidden (turn same-size covers off under Settings → Appearance to bring it back).

Install: unzip into KOReader's plugins folder, or use Kinda → Check for updates.
