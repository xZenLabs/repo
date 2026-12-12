# v2.7.0 · 2026-12-12

• **Only books in the Library:** Home and the Library leave out files that aren't books, such as a Kindle jailbreak's launcher scripts and `JAILBROKEN.txt`, crash reports from the Kindle's own reader software, and Kindle dictionaries. Building covers for big Kindle dictionaries crashed KOReader's cover builder on low-memory Kindles. Turn either filter off under Tools → Kinda.
• **YOUR LIBRARY shows your books:** the row on Home only shows books from your home folder, not KOReader's Quickstart Guide or other files you opened elsewhere.
• **Library crash fix, take two:** the home-folder guard from 2.6.0 now actually runs on KOReader 2026.07.1.
• **Landscape:** Home and the bottom bar now work in landscape. Rotating no longer leaves a garbled screen.
• **Rotation sticks:** a rotation you pick from the Control Centre in the Library stays put, and books you open from the Library open in the same rotation.
• **Kindle book formats:** KOReader can't open `.azw3` or `.kfx`. Convert your own books to EPUB with Calibre. Kindle Store purchases are DRM-protected.

Tested on a jailbroken Kindle Paperwhite 2 (firmware 5.12.2.2) with KOReader 2026.07.1.

Install: unzip into KOReader's plugins folder, or use Kinda → Check for updates.

# v2.6.0 · 2026-12-12

• **Kindle-like reading font:** Kinda now comes with **Literata**, a free font Google designed for reading on screens (SIL Open Font License). If you have Amazon's **Bookerly**, copy its files into KOReader's `fonts` folder and Kinda uses it instead. Both are listed first under **Aa → Font**. Your reading font only changes if you were still on KOReader's default (switch: Tools → Kinda).
• **Kindle-like reading defaults (set once):** normal margins and line spacing, justified text, and hyphenation, publisher fonts and publisher styles off. Change any of it under **Aa**; your later changes are kept.
• **Home folder on first run:** if none is set, Kinda asks where your books are. Change it any time under Tools → Kinda → Home folder.
• **Library crash fix (low-memory devices like Kindle):** "All books in one list" now only looks inside your home folder (up to 6 folders deep, 5,000 books, skipping KOReader's own folder). Elsewhere the Library shows folders, so it can't crawl the whole device anymore.
• **Library as a cover grid:** on first run the Library switches to covers (KOReader's fresh-install default is a detailed list) and the home folder is locked, so there's no "../" row.

Install: unzip into KOReader's plugins folder, or use Kinda → Check for updates.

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
