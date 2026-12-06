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

# v2.0.1 · 2026-11-15

2.0.0 was never released on its own, so this release carries both 2.0.0 and 2.0.1.

## 2.0.1
- A reading status set with Wi-Fi off can be dropped before it's sent: Reading Status… starts with Don't Send <status> while one is waiting, and the covers go back to the status the book had. The hero's button says Status · Queued meanwhile.
- The BookOrbit · Queue shelf shows books waiting to download only.
- Clean-up: an unused return value removed.

## 2.0.0 — OrbitShelf 2.0 ("your library, ready offline")
- Book Page: hold a book, or Book Page in its menu — cover with status, title, author, series, status, progress and last read, pages / year / language / genres; buttons beside the cover (full-width under it on a tall book); Bulk Download, Bulk Remove and Help in the top bar with where the book is and the free space; the description; the series, more by the author, or similar books with status and On device / Queued on each cover. The page opens on the series (or More by); Similar › or a swipe left past it shows Similar books, ‹ or a swipe right goes back. Also in Bookshelf's book menu (and the file browser's) for a BookOrbit book on the device. Opens over Bookshelf, closes on sleep and when a book opens; BookOrbit opened from it comes back to it.
- The Queue: with Wi-Fi off, downloads and reading statuses wait; the queue runs once 15 s after Wi-Fi connects (statuses first, books one at a time, 50 MB kept free) or Download Queue Now. A sent status sticks after a refresh. Clock mark on queued covers; BookOrbit · Queue shelf. No timers, no polling; sleep pauses it.
- Up Next shelf: the next book in every series you've started.
- Covers show BookOrbit's reading status and progress (Bookshelf's own badges) for books not on the device.
- Remove Finished Books (Downloads, Not Opened For) and a Finished Books select in Bulk Remove. Bulk Remove on every Book Page.
- Hero: Status button for a quick Reading Status; Remove Queue on a queued book.
- Settings regrouped: Shelves, Books, Downloads, Look, Offline, Footer, Advanced, Help. Always on: Add To Collection, Reading Status, Bulk Download / Remove (under More… in a book's menu). Single choices for Flash, Hero Buttons, Close X, Home Button, Next Book In Series (Off / Ask / Add To Queue), read from the 1.x settings: nothing you set is changed, and 1.2.x still loads them.
- Help at the bottom of Tools › OrbitShelf (Getting Started … What's New, newest version first), each topic in a window sized to it; What's New pops up once after the update.
- Bigger footer critter.
- Waking to Simple UI's home (its Start With Home Screen) with Bookshelf left open closes Bookshelf under the home, so it no longer pops up by itself when Wi-Fi connects.
- Fix: paging a series strip past the book shown jumped back to the books around it, so a long series' later books never showed.
- Clean-up: the start-up environment lines (versions, patches, plugins) only with Diagnostics on; unused code removed.
