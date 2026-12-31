# v2.2.18 · 2026-12-31

## 2.2.18 (2026-12-31)

**Library picker** (Settings › Library): All Libraries, or Choose one library — or several with the **Multi Library** switch. The shelves, counts and Offline Library follow the pick, and switching libraries changes the books shown straight away.

**Offline Library, per picked library:**
- **Save In Background** or **Save And Watch**. Watch keeps the Kobo awake with the light on (best plugged in for big libraries) and shows the count, time elapsed and about how long is left. **Pause** stops for now, **Resume** picks up where it stopped, **Hide** lets it carry on in the background and lets the Kobo sleep; the window is restored on wake where the device allows it. A save that stops early says so and how much was kept — starting again carries on from there.
- **Check For New Books**: On Wi-Fi Connect (the default), On Refresh / Sync, Both, or Off (Update only).
- **Delete All Offline** removes every saved library's covers and details, one library after another, and says so if removal is incomplete. Downloaded books and BookOrbit aren't touched.
- Rows grey out when they don't apply — nothing saved, already building, genres already saved with Offline Library — and the row says why.

**What Counts As A Genre** (Settings › Offline): Genres Only, Tags Only or Both (the default) for the genre chips, the Genres shelf and the genre lists. Changing it rewrites the lists behind a progress popup with time elapsed; **Continue In Background** sends it behind you while it finishes, and Cancel puts the old setting back.

**Offline Library In BookOrbit** (off by default): with Wi-Fi off, BookOrbit opens on its saved Home without turning Wi-Fi on, and its book lists, Authors, Series and Search open from the libraries saved offline.

**BookOrbit Catch-Up** (Settings › Books, on by default): a book read with no Wi-Fi — 5 page turns or 2 minutes; marking it Finished always counts — is remembered and sent to BookOrbit later, quietly. No network: it waits, and each book is kept until BookOrbit has it.

**Taps in Bookshelf** (BookOrbit Offline Use, both off by default): **Cover Opens Book Page** — a tap on a BookOrbit book opens its Book Page instead of the book. **Open Book Only From Buttons** — a tap does not open a book by accident; only its buttons do. With both on, a tap still opens the Book Page. If you set these in BookOrbit Tweaks, OrbitShelf picks them up once and keeps the two in step.

**Look and footer:** **Look › Tile Icons** (off by default) puts a small icon beside each stats tile's title. **Footer › Hold Home Menu**: Pills (one row, the default) or List (three bigger rows). Holding the footer critter gains **Go To Page**.

**Downloads and the Book Page:** Manage Downloads gains **Re-download** beside Remove (greyed with Wi-Fi off). The Book Page names where you opened it from (‹ SimpleUI, ‹ Bookshelf, ‹ BookOrbit, or the book you came from) and tapping through Series / More By / Similar trails back one book at a time. Books with no cover or description saved show a clean placeholder instead of a blank. With Use BookOrbit on, reading status matches BookOrbit on the Book Page, the shelf and SimpleUI's Continue Reading, with no polling.

**Very large libraries:** saved lists are kept on disk and read a piece at a time, so a 15,000+ book library browses without holding it all in memory. Saved lists are checked before they replace the old one, so a partial refresh or an interrupted save is meant to leave the saved list in place. Search with Wi-Fi off is meant to stay offline and not turn Wi-Fi on by itself. Expect a first Offline Library save of a huge library to take a while; it can pause, sleep and carry on.

**Translations:** lines added in 2.2.18 aren't translated yet and show in English; `locale/orbitshelf.pot` carries every line for translators.

Nothing you set is changed by the update, except BookOrbit Catch-Up, which is on.

# v2.2.17 · 2026-12-06

New

Everything OrbitShelf saves now lives in its own folder (koreader/settings/orbitshelf/) instead of KOReader's settings file. Big libraries no longer bloat that file or cause hangs when it saves. Each BookOrbit library gets its own folder and follows it if you rename the library.

Book popups show the cover, year, format, size and a short description. There's an optional faded "cover across the top" look in Settings › Look › Book Sheet Cover.

The Book Page shows every genre now. Tap one to open its shelf. (Only if opened inside BookShelf)

Genre pills follow your Popup Style (Standard, Rainbow or Solid).

Popups lost the extra Cancel button. Tap ✕ or anywhere outside to close.

Opening the Book Page or Stats from inside a book flashes cleanly, and the back button shows the book's name.

Español

Side Panel: settings got a makeover and there's a gear at the bottom right to open them. It also has a Refresh Lists Now button, and it no longer freezes while it waits for BookOrbit.

Fixes

Genres come from BookOrbit first, so tag and genre edits you make there show up.

Downloads started with Wi-Fi off now wait for the network instead of failing.

BookOrbit collections no longer vanish from the Side Panel after a failed refresh.

Going back to an older OrbitShelf keeps your settings.

# v2.2.16 · 2026-11-29

**2.2.16:** Translations (Português (Brasil), a Tamil draft) with Language and Translation Diagnostics; gestures for Reading Stats and All Time (this device or BookOrbit); the hero's Manage Downloads and Book Icon Opens; Bulk Download / Remove's new picker (Two columns, Detailed, Covers; From / Sort / View); Edit Cards with presets and a book's own stats rows; Get Setup reworked; Side Panel / Reading Log / Quick Shelf work with Use BookOrbit off; saved BookOrbit stats open at once and refresh in the background; the stats tiles sized to fit, with friendlier device names. Tested as 2.2.1–2.2.16. Nothing you set is changed by the update.

# v2.2.0 · 2026-11-26

## 2.2.0 (2026-11-26)

The big one since 2.0.2, tested on the Kobo as 2.1.7 to 2.1.37 (their notes are below). Nothing you set is changed by the update; new options are off, except Reading Stats on a new install.

- **Reading Stats** (Books › Book Page: Reading Stats; on for new installs). **Book | Stats | All Time** at the top of the Book Page.
  - **Stats:** one book at a glance in tiles: time, days, pace, what's left and when you'll likely finish, this week, Day by Day (a ring of the whole read, a wedge a day), the calendar (tap a day), chapters, pages you came back to, your reads, habits and **Moments**. Highlights, bookmarks, X-Ray and Glimpse chips open their own windows.
  - **This Kobo | BookOrbit:** your KOReader statistics, or BookOrbit's reading sessions with the API key (every device and listening). A book never read on this Kobo opens on BookOrbit.
  - **All Time:** all your reading: total time (tap: the calendar in time), days (tap: in pages), books finished, the months ring, this week, authors, genres, habits, moments; marked-finished books count.
  - **Your Year:** a ring of the year coloured by book, the books finished, and the year's shelf (Bookshelf's spines; tap one for that book).
  - **Moments and rewards:** ReadMastery's achievements, levels and tiers for the book (with the page and chapter from now on), X-Ray (or KOAssistant's X-Ray) and Glimpse's pictures, all spoiler-free (only up to where you are).
  - **Offline:** everything you've opened is saved; **BookOrbit Account › Save All Stats For Offline** saves all your BookOrbit stats at once (Wi-Fi on, only when you tap it).
- **The Book Page, redesigned:** ‹ OrbitShelf · Book | Stats | All Time · More ▾ · ✕; one main button beside the cover, the book's files as chips (tap to pick what Download gets for this book), the description, the series strip and More by / Similar books. **More ▾**: Sync (ShelfSync, BookOrbit), Link, Highlights / Bookmarks / X-Ray, Manage Downloads, Settings.
- **Settings is a window:** groups on the left, their settings on the right, each in its own box; open until ✕ or Back; hold one for what it does. Advanced sits above Help. **Help › Quick Setup** (also shown once after this update): Hold A Book Opens, Reading Stats, Colour, Popup Style, Cover Marks, Hero Buttons, Footer Critter in one popup.
- **Look:** **Colour** (off: everything plain; on: buttons, sections, boxes and Settings in colour), **Colour Theme** (Vibrant, Pastel, Ocean, Sunset, Forest, Kobo Mono, Custom), **Popup Style** (Standard, Rainbow, or Solid in a colour you pick) and **Screen Flashes** for each kind of screen. Popups are sheets in sections with a line between each item.
- **Fixes:** Look's choices (Colour Theme, Popup Style, Screen Flashes) are kept after a restart; the API key saved by BookOrbit Tweaks opens in OrbitShelf (shared keyring); Bookshelf no longer flashes or ghosts the cover when closing with a book open or opening one. Create API Key File: a missing file-system reference fixed.
- **Diagnostics** (Advanced › Diagnostics) also logs the BookOrbit stats look-ups and Your Year shelf taps, and times the Book Page and stats pages.

# v2.0.2 · 2026-11-17

## 2.0.2 (2026-11-17)

- **Add To Collection uses a BookOrbit API key** (needs BookOrbit 3.8.0+ on the server) instead of the website password.
  - Create a key under Settings > You > API keys with **Read and write**.
  - Easiest: OrbitShelf → BookOrbit Sign-In → **Create API Key File** (writes `koreader/orbitshelf_api_key.txt`), paste the key on the marked line over USB, then Add To Collection or Set API Key… — imported, encrypted (AES-256), temp file deleted.
  - Or: Set API Key… on device.
  - Menu shows **BookOrbit Sign-In · API key active** / **API Key Active** when a key is saved.
  - Forget Saved API Key clears it (shared with BookOrbit Tweaks).
  - Shared with BookOrbit Tweaks 2.17.0+: same encrypted key and temp file.
  - About The API Key opens a scrollable window.
- **Downloads › Book Type** — how a read-along EPUB (with narration) downloads:
  - **Text Only** (default) — without narration, as before
  - **With Narration** — the book with its audio (for apps that play EPUB narration). If the book has no narration file: **No narration file for this book.** (nothing is downloaded)
  - **Both** — text-only copy plus "… - With Narration" beside it; remove takes both. The done note lists what arrived and what didn't (text / narration none / narration failed)
  - **Same As BookOrbit** — follow the server's EPUB delivery setting for this device
