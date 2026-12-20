# v2.8.1 · 2026-12-20

A fix release for crashes and missing covers on some Kindles.

• **Works on KOReader 2024.07 and later:** Kinda 2.8.0 used parts of KOReader that only newer versions have. On older versions, choosing Collections under FILTER or turning on **Show collections in ALL** could crash KOReader. Kinda now checks what your KOReader has and uses the older way where needed: opening books, collections, marking books finished, the store, shortcuts, updates and more.

• **Collections can't crash the Library:** if Kinda can't build the collection tiles, it shows your books and one short notice instead. On KOReader older than 2024.07, the collection tiles are hidden.

• **Covers and titles on Home:** books you'd never seen in the Library showed only their file name and a blank cover on Home. Home now reads those books in the background and fills in their covers and real titles a few seconds later.

• **Needs KOReader 2024.07 or newer.** You can see your version under Help → Version in KOReader's main menu.

Tested on a Kindle with KOReader 2026.07, and in the KOReader desktop emulator with a 2,494-book library.

Install: unzip into KOReader's plugins folder, or use Kinda → Check for updates.

# v2.8.0 · 2026-12-19

• **Collections in the Library:** FILTER → **Collections** shows your KOReader collections as Kindle-style tiles. Tap a tile to see its books, hold it for its menu, and ✕ goes back. Inside a collection, SORT has a **Collection order** choice. Turn on **Show collections in ALL** (Settings → Home and Library) to put the tiles above your books too.

• **More than one books folder:** Settings → Home and Library → **Library folders** → + adds folders outside your home folder, such as an SD card or a Calibre folder. Their books show in ALL, on Home, in search and in Goodreads matching. Removing a folder deletes nothing.

• **Kindle-style search, FILTER, SORT and folder picker:** search has recent searches and shows results as a list with covers. FILTER and SORT open as popups. Choosing a folder shows a simple list with how many books and folders each one holds.

• **Settings, reorganised:** Wi-Fi and Sync · Home and Library · Reading · Screen and Light · Store and Goodreads · Device · Tools · About Kinda · All settings. Each page groups its switches under headings, with rarely used ones under **More…**. Inside a book, Reading comes first. If you change several switches that need a restart, Settings asks once, when you close it.

• **Brightness fix:** swiping down to open the control centre no longer changes the brightness. A slow drag on the slider now works too.

• **Faster:** Kinda remembers your book list and rescans only when a folder changes. Search keeps an index, so searches after the first are near-instant.

Tested on a Boox (Android 11) with KOReader, and in the KOReader desktop emulator.

Install: unzip into KOReader's plugins folder, or use Kinda → Check for updates.

# v2.7.1 · 2026-12-12

• **Margins you can tell apart:** **Aa → Layout**'s Narrow, Normal and Wide now leave about 2.5%, 5% and 8% of the page width on each side, on any screen. Before, they were only about 0.8%, 1.7% and 2.5%, too close to see a difference. If you already use Kinda, your books keep their current margin until you pick one. Then tap **Use for all books** to apply it everywhere.

Tested on a jailbroken Kindle Paperwhite 2 (firmware 5.12.2.2) with KOReader 2026.07.1.

Install: unzip into KOReader's plugins folder, or use Kinda → Check for updates.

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
