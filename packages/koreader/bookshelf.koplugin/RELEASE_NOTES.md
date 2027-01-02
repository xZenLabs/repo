# v7.0.3 · 2027-01-02

- If you send books from Calibre wirelessly, sending one no longer loses the saved custom columns for your whole library (KOReader 2026.07 and later). If you also use Bookends, update it to 6.2.0 too
- The wallpaper picker shows six pictures at a time instead of one. Tap one to use it
- **First unread in series** under **Face out** now works with **Series boxes** set to **Lay flat**: the next book to read faces out, with the rest of the series stacked either side (#662)
- Series laid flat no longer end with a single book on its own in the last stack - stacks are balanced so no orphan books
- Books sent over Wi-Fi while the shelf is open, with LocalSend for example, show up sooner, with their covers. Books in folders inside folders show up on their own too (#648)
- Going back through a Genres, Authors or Series shelf in spines no longer skips pages
- Authors like "Martin Luther King, Jr." are sorted under K, not J, company names stay as they are, and books with several authors show them all when you choose a name format
- **Recently added** faces out the right books on every shelf, and a book you send again moves to its new place in Latest added
- A new home folder shows its books straight away
- KOReader no longer freezes for up to a minute, with a shelf that loads from a server, when that server cannot be reached
- Linking to Hardcover no longer suggests a different volume of the same series when book titles are the same except a volume number
- `[if:rating>=4]` and similar conditions work in the top panel, and a missing value no longer counts as 0
- The ornament menu fits the screen in languages with longer button names, such as French and German
- Opening a book that faces out always plays the right animation
- The author name choice **Auto** is now called **Unchanged**. It works as before
- Ready for **Abandoned**, the reading status coming in the next KOReader release (already in nightly builds) (#669)

For plugin authors: plugins can add their own filters to shelves (#667, thanks @GallowsDove), and a source's folders can be drawn as groups of their books (#657, thanks @shamirandres).

Performance improvement for opening books one after another, and much less memory used when paging quickly through a large library.

# v7.0.2 · 2026-12-26

- On Android, downloading the Bookshelf guide no longer crashes KOReader, and theme packs install from a phone or computer (#661, reported by @jsartti)

# v7.0.1 · 2026-12-26

- **Nested series** can split names at a colon as well as a dot, so "Discworld: Witches" and "Discworld: Unseen University" gather under one Discworld without renaming them. It's a choice of three in **Settings** > **Library & search**; if you had it on, it stays on dots
- The first start after an install or update is quicker: about 11.5 seconds instead of 13 to 18 on a Paperwhite 5 with a lot of plugins
- Leaving KOReader for USB storage soon after starting it no longer counts as a failed start, which could make later starts slower

# v7.0.0 · 2026-12-26

## New

- **Spine colors**: a Spines shelf's spines can take their colour from the cover as before, or be **Rainbow** along each row, **Ombre** (one colour from light to dark), **Random** (a colour for each book, the same wherever it stands) or **One color**. It's on a new **Book looks** page in the shelf's Spines settings, with Thickness, Book sizes, Untidy shelf and the other options for how books look
- **Series boxes** > **Lay flat** on a Spines shelf lays each series' books in loose stacks under its name, side by side when one stack would be too tall. Each book can be tapped or held on its own, and the name opens the series
- **Arrange** opens with a long-press on a book on any Spines shelf, not just collections. A new **Size** setting (70% to 130%) makes a book stand taller or shorter than the ones around it; tap the value to put it back to 100%. The book menu a long-press used to open there is now **Book details…** in Arrange
- **Online tools** in Bookshelf's menu gathers Hardcover, MangaDex, Find author images online, theme packs and the search sources in one place
- **Install theme packs and sleep screens from your phone or computer**: **Online tools** > **Browse and install theme packs** shows an address and a QR code. Open it on a phone or computer on the same Wi-Fi to browse the shop and send a pack you've downloaded straight to your e-reader
- **Bookshelf guide**: download the user guide and read it on your device with no connection (**Online tools** > **Bookshelf guide**). It's in English
- **Find a description online**: a book's **Description** tab has **Search online**, as the Cover tab does, asking Apple Books, Google Books and Open Library. **Use this** saves the one you pick as the book's description. **Online tools** > **Cover search sources** and **Description search sources** choose where it looks (#623, thanks @frafenaroli)
- **Nested series**: series named the way Calibre nests them ("Realm of the Elderlings.Farseer") gather under the parent series, with a box for each series inside it. Off by default, in **Settings** > **Library & search** (#638)
- Books facing out on a Spines shelf can show their series number: **Show series #** > **Show on books facing out** (#653)
- The count on series boxes ("2/8") can be hidden: **Settings** > **Cover display** > **Show count on series boxes**
- A shelf inside a shelf of shelves can show a picture of its own on its tile: **Tile image** in its editor (#564)
- Inside a shelf of shelves, the search button sits at the end of the breadcrumb (#643)
- **Quote of the day** can leave out highlight styles (Underline, Strikethrough and so on), as it already could colours (#556)
- `%books_unread` shows how many books in your library are unread, for the top panel and anywhere else tokens work (#652, thanks @shamirandres)
- Buttons that act straight away (steppers, nudges, choices) are plain outlines with clearer + and - signs, and flash as you tap them; grey cards are kept for buttons that open something
- Faster on large libraries: Spines shelves with thousands of books no longer lay out every book after an edit (#658), the **Reading streak** module no longer reads through all your statistics each time the start menu opens, and Bookshelf's settings file no longer grows with your library

## Fixes

- On Calibre and Calibre-Web OPDS shelves, authors and categories show as folders instead of mixed in with books (#650)
- New books show without a refresh when your home folder has a lot of loose books in it, such as a Kindle's documents folder (#648)
- A book added to a Spines shelf you'd used in the last 30 seconds now shows straight away
- On Spines shelves, opening a group or switching shelf from partway through a big group no longer starts partway in, and coming back out returns to the page you left
- Series boxes on Kindle library shelves keep KFX, AZW3 and MOBI books under a Format filter after being reopened (#634)
- With a shelf showing a folder outside your library (or a flattened folder), Bookshelf no longer walks your whole library again each time KOReader starts
- On devices short of memory, such as the Kobo Clara Colour, the pages Bookshelf keeps for quick page turns give memory back when it runs low
- Shelf menu rounded corners show correctly on Android in night mode
- In the folder, stack and cover image pickers, a tap picks the image instead of needing a long press
- Tapping a sub-shelf's label on a shelf of shelves opens it again
- On a shelf of shelves, a shelf's covers and count update when its source brings in new books (#659, thanks @GallowsDove)
- A full-height stack of flat books no longer reaches into the shelf above on plank designs with a deep front
- Ornaments are no longer placed right beside each other at the start of a row
- The footer's page buttons no longer take taps meant for the shelf above
- On Kindles with a hardware page-turn sweep (Paperwhite 5 and similar), the page number turns with the page instead of flashing afterwards
- A timed-out update check no longer freezes KOReader on Android (#646, thanks @moopoint-dev)
- Without a touch screen, the keys now reach the font picker's fonts, the options in **Extract page counts** and a book's highlights. The cursor shows on series boxes and is easier to see on grey cards, and holding works on a series tile
- Page-turn buttons pressed in a Bookshelf window turn that window's pages, or the shelf's while arranging, instead of the hidden file browser's
- In right-to-left languages, the Left and Right keys move the way they point
- Full-screen modules no longer draw their close button, pencil and page dots at the top of the screen after a cover loads behind them
- Closing Bookshelf also closes any of its menus and windows left open, instead of leaving them over the file browser (#654, reported by @shuvashish76, thanks @shamirandres for the start menu and full-screen modules part)
- Linking to Hardcover and the online cover search now find a book's ISBN when it's written as `urn:isbn:…`, as many EPUBs have it
- Some plugins added to the start menu did nothing when tapped; they open now
- On devices without reading statistics, Bookshelf no longer creates an empty statistics file

# v6.9.0 · 2026-12-11

## New

- **Untidy shelf**: add a little more character to your bookshelf. Instead of everything being perfectly aligned, it adds a bit of random lean or twist to your spines and stacks. It's off by default, and you can find it in your shelf's **View mode** settings
- Stacks of flat books can now pile up further, to the full height of the row
- **Search MangaDex** from any shelf's search, beside **Search my library**, while MangaDex is enabled
- New **Full screen animation**: switching between full screen shelves and the top panel display (by swiping up or down on the shelf) wipes up and down as a transition
- With Anti-ghosting set to **Ghostbusters**, page turns, full screen shelves and the start menu keep their animation instead of a plain flash
- Page turn animations are smoother on Kobo colour screens and lighter on recent greyscale Kindles (Paperwhite 5 and similar). **Slow** is now labelled **Smooth**
- **Shelf menu** > **Rounded corners** is on by default, and a selected currently reading or modules button keeps its bottom curve

## Fixes

- MangaDex downloads in the background no longer flash the screen on colour devices such as the Kobo Libra Colour
- On colour screens, the strip above the shelf no longer flashes after an animated page turn
- The status line's **Size** previews as you change it on the expanded shelf and in micro modules
- If MangaDex can't create its download folder, the message says which folder and why
- Spines shelf render glitches under a right-to-left UI fixed
- With a book picked from a flat stack, the shadow down the stack's side no longer breaks off under an overhanging book
- The close X in a module's settings stays its normal size when the title wraps
- A page turn's animation stops at the footer
- Performance improvement for page turns on Spines shelves
