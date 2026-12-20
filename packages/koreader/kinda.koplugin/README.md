# Kinda

A Kindle-like home screen, library, reading toolbar, settings and control centre for [KOReader](https://koreader.rocks).
Kinda is a plain KOReader plugin: no patches, no other plugins needed.

| Home | Library | Reading toolbar | Aa |
|---|---|---|---|
| ![Home](screenshots/home.png) | ![Library](screenshots/library.png) | ![Toolbar](screenshots/toolbar.png) | ![Aa sheet](screenshots/aa-sheet.png) |

## What it adds

- **Home screen.** It opens when KOReader starts and when you close a book.
  - Clock, battery and a search box.
  - **Your library:** your current book plus your two most recent.
  - **Up next:** your *To Be Read* collection, followed by unread books.
  - **New in your library:** the five newest books.
  - Tap a cover to open the book. Long-press a cover for KOReader's book menu.
- **Bottom bar.** Home | current book cover | Library, on both Home and the Library. The cover sticks out above the bar. Tap it to carry on reading.
- **Library**, which is KOReader's file browser restyled:
  - The same clock row and search box as Home. **Search** opens a Kindle-style search page (recent searches, keyboard ready) and finds books by title, author or file name in every library folder; results show as a list with covers. KOReader's own file search is still in its menus. ⋮ opens a Kindle-style menu: Settings, Collections, Reading history, Select books, New folder, Go to top folder, Folder shortcuts, a random book and More options… (KOReader's folder menu).
  - **ALL | READING | FINISHED** quick filters.
  - **FILTER** by status (Unread, Reading, On hold, Finished), or **Collections**.
  - **Collections in the Library**, like a Kindle. FILTER → **Collections** shows your collections as tiles under a *Showing: Collections ✕* bar. Tap a tile to see its books in the same grid (SORT has a **Collection order** choice there), and ✕ goes back. Hold a tile to rename or delete it. Turn on **Show collections in ALL** (Settings → Home and Library) to have the tiles above your books too. *To Be Read* isn't shown, because Home already has it as Up next.
  - **More than one books folder.** Settings → Home and Library → **Library folders** → + adds a folder outside your home folder (an SD card, a Calibre folder). Its books show in ALL, on Home, in search and in Goodreads matching. The home folder stays the main one, and Store downloads still go there. With folders shown (not every book), an extra folder is a folder tile at the top of the home folder. Removing a folder only stops showing it; nothing is deleted, and a folder that's missing (an SD card that's out) is skipped until it's back.
  - **SORT** by title, author, series, recently read, date added or file name, with a reverse option.
  - A scrollbar and page number replace the arrow buttons. Tap the bar to jump, or swipe to turn pages.
- **Reading toolbar.** Tap the middle or top of a page to open it.
  - **Top:** ‹ Home, **Aa**, Go To, Pages, Search, Bookmark and ⋮ (Settings).
  - **Bottom:** chapter, page and %, time left in the chapter (from KOReader's reading statistics, or pages left), and a page slider with a tick at each chapter.
  - Tap the page or press Back to close it.
- **Aa**, in four tabs:
  - **Themes:** save the current look (font, size, spacing, margins, boldness) under a name and switch between looks.
  - **Font:** every font shown in its own typeface, size A− / A+, boldness.
  - **Layout:** line spacing, margins (Narrow, Normal and Wide leave about 2.5%, 5% and 8% of the page width on each side, on any screen), left or justified text.
  - **More:** hyphenation, publisher fonts, publisher styles.
  - Changes are saved per book.
- **Go To.** A contents list with your current chapter in bold and marked in the margin. **Page…** jumps to a page number.
- **Store.** The cart next to the search box (on Home and in the Library, also in the Library ⋮ menu) opens a Kindle-style store over the free book catalogues KOReader knows (OPDS): Standard Ebooks, Project Gutenberg, Internet Archive and others, plus any you add.
  - Tap the catalogue name (e.g. **Standard Ebooks ▾**) to switch catalogue, add one, or edit one (address, username, password). The list is the same one KOReader's OPDS browser uses.
  - A row of covers, sections to browse, and search where the catalogue allows it.
  - Long lists have **Filter ▾**: find in the list by title or author, sort by title or author, and the catalogue's own filters where it has them. Tap **Page 1 of N** to jump to a page.
  - Covers are saved on the device and catalogue pages are kept for 6 hours, so the Store opens quickly after the first visit (covers in `koreader/cache/.kinda-store` with `.nomedia` so Android Gallery doesn't index them).
  - A book page with cover, description and **Download** (EPUB first; **Other formats** for the rest). Books are saved to a **Store** folder in your Library. Then **Read now** or **Add to Up next**.
  - **Z-Library** is built in (`Most popular`, `Recommended`, `Favorites`, `Downloaded`, `Booklists`, search and download). Sign in directly via the Store switcher (**Z-Library account…**) or **Settings → Store and Goodreads → Z-Library account…** using Email & Password or Session Tokens (`userId`/`userKey`), set or auto-discover a mirror, and toggle it under **Settings → Store and Goodreads → Store: Z-Library**.
  - **Anna's Archive** is built in (Browse LibGen, search and download), and can be toggled under **Settings → Store and Goodreads → Store: Anna's Archive**.
  - Other plugins can add their own sources to the Store; see [Store sources for plugin authors](#store-sources-for-plugin-authors).
- **Kindle-like reading font.** Kinda comes with **Literata**, a free typeface Google designed for reading books on screens, and makes it the reading font (only if you were still on KOReader's default font; a font you chose yourself is kept). Kindle's own font, **Bookerly**, belongs to Amazon and can't be shipped with Kinda, but if you have it, copy its files (e.g. `Bookerly-Regular.ttf`, `-Italic`, `-Bold`, `-BoldItalic`) into KOReader's `fonts` folder and restart: Kinda uses Bookerly instead. Both are listed first under **Aa → Font**. Turn this off under Tools → Kinda.
- **One layout for every book.** Like a Kindle, every book opens with the same font, size, line spacing, margins and boldness. Change a book's layout and that book keeps your changes. **Aa → Layout → Use for all books** makes the current layout the one every book uses, and **Reset** puts a changed book back on it. Publisher page margins are ignored so pages match from book to book. Kinda's starting layout is Kindle-like: normal margins and line spacing, justified text, hyphenation off, and the book's own (publisher) fonts and styles off. It's set once, the first time this version starts, and you can change any of it under **Aa**. Turn it off under Settings → Reading.
- **Book menu.** Hold a book (on Home, in the Library or in Up next) for a Kindle-style menu: Read, Add to / Remove from Up next, Mark as finished, Add to collection, About this book, Delete, and More options… for KOReader's full file menu. If the book came from your Goodreads export, your rating and the Goodreads average show under its title.
- **Collections.** Library ⋮ → Collections lists your collections with how many books each holds. Tap one to see its books, hold it to rename or delete it, and + makes a new one. **Add to collection…** in the book menu shows ticks for the collections a book is in.
- **Reading history.** Library ⋮ → Reading history: every book you've opened, newest first, with covers. Hold a book for the book menu plus **Remove from history**.
- **Folder shortcuts.** Library ⋮ → Folder shortcuts: tap one to go there, hold it to rename or remove it (or paste, move or copy books into it), and + adds the folder you're in or one you choose.
- **Select books.** In select mode, ⋮ or holding a book opens one menu for the selection: Select all, Deselect all, Add to Up next, Mark as finished or reading, Add to collection…, Move to…, Copy to…, Delete… and More options… (KOReader's own).
- **Before you go.** When you reach the end of a book, a Kindle-style page replaces KOReader's pop-up: rate it with stars, write a short review, mark it finished, and start the next book from Up next. It honours KOReader's own "end of document" setting, and you can turn it off under Tools → Kinda. Ratings and reviews are KOReader's own (the same ones as in the book's status page).
- **Goodreads.** Settings → Goodreads. See [Goodreads](#goodreads) below.
- **Same-size covers.** In the Library every cover fills the same book-shaped tile (the overflow is cropped), like a Kindle, instead of wide and narrow covers showing at different sizes.
- **All your books in one list.** The Library's ALL, READING and FINISHED show every book, including books inside folders such as the Store folder, without folder tiles. Turn it off under Settings → Home and Library (Show every book) to get folders back.
- **Only books in the Library.** Home and the Library leave out files that sit among your books but aren't books: the launcher scripts (`.sh`) and `JAILBROKEN.txt` a Kindle jailbreak puts in `documents`, the `cvm_…_crash_….txt` reports the Kindle's own reader software leaves there, and Kindle dictionaries. The YOUR LIBRARY row on Home also only shows books from your home folder, so KOReader's Quickstart Guide and other files you opened elsewhere stay out of it. Building a cover for a big Kindle dictionary (the Oxford Dictionary of English is 49 MB) crashes KOReader's cover builder on low-memory Kindles and stops covers appearing for every book after it, so they're kept out. Nothing is moved or deleted, the Kindle's own home screen still shows them, and both can be turned off under Tools → Kinda.
- **Up next list.** UP NEXT and "+N MORE" on Home open a list of every book up next, with covers.
- **Plugin store.** If the [App Store plugin](https://github.com/omer-faruq/appstore.koplugin) is installed, **Plugin store** appears in Settings and the Library ⋮ menu, for finding and updating plugins. Kinda only opens it; it's a separate plugin.
- **Page browser.** Swipe up from the bottom of a page (or tap Pages in the toolbar) for a 3×3 grid of page thumbnails.
- **Control centre.** Swipe down from the top edge, in a book, on Home or in the Library: Wi-Fi, Dark mode, Rotate, Refresh (clears ghosting), Sync (when Progress sync is set up), Settings and a brightness slider. The slide that opens it never moves the slider; drag the slider with a new touch. On Android the Wi-Fi button opens Android's Wi-Fi settings, because KOReader can't switch Wi-Fi itself there.
- **Settings.** A short list instead of KOReader's tabbed menu: Wi-Fi and Sync, Home and Library, Reading, Screen and Light, Store and Goodreads, Device, Tools, About Kinda, and **All settings** (KOReader's original menu). Inside a book, Reading comes first. Each page groups its switches under small headings, with rarely used ones under **More…**. Inner pages use switches, ✓ and ›. The search button finds any setting by name. Switches that need a restart ask once, when you close Settings.
- **Lock screen** (Kobo, Kindle, PocketBook): time, date and a short quote over KOReader's sleep screen, in black or white depending on the image behind. Because e-ink deep sleep halts the CPU, the clock reflects the time the device went to sleep; you can turn off just the clock (**Lock screen: show clock**) to show the date and quote only. On Android the system draws the sleep screen, so it never appears there. **Preview lock screen** shows what it looks like on any device. *Only the preview has been tested; the real sleep screen has not been tried on a Kobo or Kindle yet.*
- **Page turns.** Tapping just above the status bar turns the page: forward on the right, back on the far left.

Every part can be switched off in **Settings**, on the page it belongs to (KOReader restarts to apply), or all in one list under KOReader's **Tools → Kinda**. **Interface size** (Settings → Screen and Light) (Standard, Large, Extra large) makes the toolbar, Aa sheet, Settings, control centre and menus bigger or smaller.

## Install

Kinda needs **KOReader 2024.07 or newer**. If yours is older, update KOReader first (in KOReader's main menu, **Update**, or download it from [koreader.rocks](https://koreader.rocks)). Your version is shown under **Help → Version** in the same menu.

1. Download `kinda.koplugin` (or the release zip and unzip it).
2. Copy the `kinda.koplugin` folder into KOReader's `plugins` folder:
   - Android: `koreader/plugins/` on internal storage
   - Kobo: `.adds/koreader/plugins/`
   - Kindle: `koreader/plugins/`
   - PocketBook: `applications/koreader/plugins/`
3. Restart KOReader.

Tested on KOReader 2026.07 (Android, F-Droid build) on a 6" black-and-white e-ink tablet, 758×1024, and on a jailbroken Kindle Paperwhite 2 (firmware 5.12.2.2, 256 MB of RAM, KOReader 2026.07.1 `kindlepw2` build).

### Updating

KOReader doesn't update plugins itself, so Kinda has its own check: **Settings → About Kinda → Check for updates**. It also checks quietly once a day when Wi-Fi is connected on Home/Library and prompts once per new release (**Check for updates automatically on Wi-Fi** can be turned off in Settings). It looks at the latest release on GitHub and, if there's a newer one, downloads and installs it after asking you. Then restart KOReader (on Android, close and reopen it).

You can also update by hand: replace the `kinda.koplugin` folder with the new one and restart KOReader. Your Kinda settings and themes are kept either way, because they're stored in KOReader's settings, not in the plugin folder.

*For maintainers:* each GitHub release needs a tag like `v2.1.0` and a `.zip` asset whose top folder is `kinda.koplugin/`.

### Using ZenOS or another UI plugin?

Plugins that replace KOReader's home screen, navbar or reader menus (for example ZenOS or SimpleUI) clash with Kinda. Disable them first under **Tools → More tools → Plugin management**, then restart.

## Goodreads

Goodreads closed its API in 2020, so Kinda never signs in and never asks for your password. It works with the files and public pages Goodreads still offers.

- **Import your shelves.** On goodreads.com go to My Books → Import and export → **Export library**, and put `goodreads_library_export.csv` on your device (the Download folder or your KOReader home folder). Then Settings → Goodreads → **Import**. Kinda matches books by ISBN, then by title and author, shows what it will change, and then:
  - *Read* books are marked finished, *Currently reading* as reading, and *Want to Read* books go on Up next.
  - Your star ratings and reviews are copied onto the matching books.
  - Your other shelves become collections.
  - If you've already rated or finished a book on the tablet, the tablet wins.
  - **Not on this tablet** lists the books it couldn't match.
- **Ratings in Kinda.** Your rating and the Goodreads average show in the book menu, and About this book gets Goodreads rating, Goodreads shelves and Read on Goodreads.
- **Send your ratings back.** Settings → Goodreads → **Export to Goodreads** writes `goodreads_import_from_kinda_<date>.csv` to your home folder with only the books whose rating, review or finished/reading status changed since the last import or export. Upload it on goodreads.com → My Books → Import and export → **Import books**.
- **Want to Read sync (optional).** Type the number from your Goodreads profile link once (goodreads.com/user/show/**12345678**-name). Kinda then reads your Want to Read shelf from Goodreads' public shelf widget: **Sync Want to Read** now, or automatically once a day when Wi-Fi is already on. Books on the shelf that are on your tablet go on Up next; a book you remove from Up next isn't added again.
  - Only works if your Goodreads shelves are public. It sees the 100 most recently added books. The widget is undocumented, so Goodreads may change or remove it.
- **Wishlist in the Store.** The Store's catalogue switcher gets **Goodreads: Want to Read**: the books on that shelf that aren't on your tablet, with covers. **Download** lets you pick one of your catalogues to search for the book. Catalogues that don't support search are left out after the first try.

## Store sources for plugin authors

Any KOReader plugin can appear in Kinda's Store catalogue switcher. Kinda doesn't need to be loaded first: add your source to a global list, and the Store picks it up when it opens.

```lua
KindaStoreSources = KindaStoreSources or {}
table.insert(KindaStoreSources, {
    id = "myplugin",              -- unique
    title = "My Source",          -- shown in the switcher
    browse = function(ref) end,   -- ref is nil for the front page
    search = function(query) end, -- optional
    download = function(book, dir) end,
})
```

`browse(ref)` and `search(query)` return a page, or `nil` and an error message:

```lua
{
    title = "Newest",
    items = {
        { title = "Fiction", ref = "…" },                 -- a folder: browse(ref) opens it
        { title = "Emma", author = "Jane Austen",         -- a book
          summary = "…", cover_url = "https://…",
          book = { … } },                                 -- whatever download() needs
    },
    next = "…",                                           -- optional: ref of the next page
}
```

`download(book, dir)` saves the book into `dir` (a folder in the Library) and returns its path, or `nil` and an error message. Calls run on KOReader's UI thread while the Store shows "Loading…". For covers to load, add `fetch = function(url) return image_bytes end`.

The full description is at the top of `kinda/store/sources.lua`.

## Notes

- **Landscape:** Home and the bottom bar work in both orientations; in landscape the "New in your library" row fits more covers. A rotation you pick from the Control Centre while in the Library stays when KOReader rebuilds the Library (for example after you close a book).
- **Covers:** come from KOReader's CoverBrowser plugin (on by default). Books without a cover show their title instead.
- **Kindle book formats:** KOReader opens `.azw` and `.mobi`, but not `.azw3` or `.kfx`, so those don't appear in the Library. Books from Send to Kindle often arrive as `.azw3`: convert them to EPUB in Calibre and copy them to your home folder. Kindle Store purchases are protected with DRM and only open in the Kindle's own reader.
- **KOReader's main menu:** Settings → All settings.
- **Corners:** taps in the very corners of a page go to KOReader's corner gestures, if you've set any.
- **Inspiration:** the Settings page, control centre, Aa tabs and page browser follow ideas from [kindleui.koplugin](https://github.com/hhoangg/kindleui.koplugin). Kinda contains none of its code.
- **Undo:** to get KOReader's original look back, turn the features off under **Tools → Kinda**, or delete the `kinda.koplugin` folder.

## Licence

Kinda is released under the [PolyForm Noncommercial License 1.0.0](LICENSE). You may use, change and share it for any **non-commercial** purpose. Commercial use is not allowed.

The bundled Literata font (in `fonts/`) is © The Literata Project Authors and licensed separately under the [SIL Open Font License 1.1](fonts/OFL.txt).

KOReader itself is licensed under AGPL-3.0, which is a different licence. If you redistribute Kinda together with KOReader, check that what you are doing fits both licences.

Bundled Store backends under `kinda/vendor/zlibrary/` ([ZlibraryKO/zlibrary.koplugin](https://github.com/ZlibraryKO/zlibrary.koplugin)) and `kinda/vendor/annas/` ([fischer-hub/annas.koplugin](https://github.com/fischer-hub/annas.koplugin)) are licensed under AGPL-3.0 (see their respective `LICENSE` files). Note that PolyForm Noncommercial 1.0.0 and AGPL-3.0 have differing terms if redistributing combined releases publicly.

Kinda is an independent project. It is not affiliated with, endorsed by, or connected to Amazon or Kindle. "Kindle" is a trademark of Amazon.com, Inc. or its affiliates and is used here only to describe the style.
