# Aleph for KOReader

Your books, reading, highlights and shelves in one place: a customizable home screen, local library and reader tools for KOReader.

[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20me%20a%20coffee-FFDD00?logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/lara.2.ko)

Aleph works with books and reading data on your device. No Aleph account or BookOrbit server is required. Optional author portraits use the internet; optional integrations can launch other plugins and their network features.

**This is a modified version of BookOrbit and is not an official BookOrbit release. Modified 13 December 2026.**

## Screenshots

<table>
  <tr>
    <td><img src="screenshots/home.png" alt="Home dashboard" width="260"></td>
    <td><img src="screenshots/book-details.png" alt="Book details" width="260"></td>
    <td><img src="screenshots/series.png" alt="Series reading order" width="260"></td>
  </tr>
  <tr>
    <td align="center">Home</td>
    <td align="center">Book details</td>
    <td align="center">Series</td>
  </tr>
  <tr>
    <td><img src="screenshots/authors.png" alt="Authors list with portraits" width="260"></td>
    <td><img src="screenshots/library-sort-filter.png" alt="Library sort and filter" width="260"></td>
    <td><img src="screenshots/top-menu-controls.png" alt="Top menu Controls tab" width="260"></td>
  </tr>
  <tr>
    <td align="center">Authors</td>
    <td align="center">Sort and filter</td>
    <td align="center">Top menu controls</td>
  </tr>
  <tr>
    <td><img src="screenshots/reader-menu.png" alt="Reader menu, This book" width="260"></td>
    <td><img src="screenshots/reader-menu-also-reading.png" alt="Reader menu, Also reading" width="260"></td>
    <td><img src="screenshots/bookmarks.png" alt="Bookmarks with filters" width="260"></td>
  </tr>
  <tr>
    <td align="center">Reader menu</td>
    <td align="center">Also reading</td>
    <td align="center">Bookmarks</td>
  </tr>
  <tr>
    <td><img src="screenshots/highlight-actions.png" alt="Highlight actions" width="260"></td>
    <td><img src="screenshots/highlight-style.png" alt="Highlight style and colour" width="260"></td>
    <td><img src="screenshots/highlight-colour-wheel.png" alt="Highlight colour wheel" width="260"></td>
  </tr>
  <tr>
    <td align="center">Highlight actions</td>
    <td align="center">Highlight style and colour</td>
    <td align="center">Custom colours</td>
  </tr>
  <tr>
    <td><img src="screenshots/pinned-picture.png" alt="Pinned picture drawer" width="260"></td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td align="center">Pinned pictures</td>
    <td></td>
    <td></td>
  </tr>
  <tr>
    <td><img src="screenshots/calibre-web-library.png" alt="Calibre-Web library" width="260"></td>
    <td><img src="screenshots/calibre-web-book-page.png" alt="Calibre-Web book page" width="260"></td>
    <td><img src="screenshots/calibre-web-sort-filter.png" alt="Library sort and filter" width="260"></td>
  </tr>
  <tr>
    <td align="center">Calibre-Web library</td>
    <td align="center">Calibre-Web book page</td>
    <td align="center">Library sort and filter</td>
  </tr>
  <tr>
    <td><img src="screenshots/multi-select-actions.png" alt="Download several books" width="260"></td>
    <td><img src="screenshots/aleph-sync-menu.png" alt="Aleph sync" width="260"></td>
    <td><img src="screenshots/edit-home-pages.png" alt="Home pages" width="260"></td>
  </tr>
  <tr>
    <td align="center">Download several books</td>
    <td align="center">Aleph sync</td>
    <td align="center">Home pages</td>
  </tr>
  <tr>
    <td><img src="screenshots/book-page-next-in-series.png" alt="Next in the series" width="260"></td>
    <td><img src="screenshots/reading-status.png" alt="Rereading and Skimmed" width="260"></td>
    <td><img src="screenshots/controls-tab.png" alt="Top menu Controls tab buttons" width="260"></td>
  </tr>
  <tr>
    <td align="center">Next in the series</td>
    <td align="center">Rereading and Skimmed</td>
    <td align="center">Controls tab buttons</td>
  </tr>
</table>

## Installation

1. Download **aleph.koplugin.zip** from this repository's Releases page.
2. Extract it. Copy the entire **aleph.koplugin** folder into KOReader's `plugins` folder.
3. Check that `plugins/aleph.koplugin/main.lua` and `plugins/aleph.koplugin/_meta.lua` exist. Avoid an extra nested `aleph.koplugin` folder.
4. Restart KOReader. Open **Tools → Aleph**. If it is disabled, enable it in KOReader's Plugin management and restart.
5. In Aleph, open **Menu → Settings → Library → Add folder** and select your books folder. Subfolders are included. KOReader's Home folder is used initially when configured, and existing files in reading history are also indexed.
6. Let the first scan finish. A long one shows the books it has found as it goes (after 15 seconds, then every minute) and keeps them if you close the library, so the next scan carries on. Covers load as needed. Use **Menu → Refresh local library** after adding or transferring books.

The supplied project's documentation reports use with **KOReader 2026.07.1 on Kindle Paperwhite and Kindle Colorsoft**. Other versions and devices are not verified. Some controls require a touchscreen, frontlight, adjustable warmth or a color screen. No separate BookOrbit installation is required.

### Other plugins

- **Not compatible: ZenOS (Zen UI) and Simple UI.** Both put their own home screen over KOReader's file browser, as Aleph does (ZenOS also replaces the reader menus, page browser, dictionary and status bars). With either one enabled alongside Aleph, KOReader can slow down, freeze or crash, most often when a book is closed. Turn it off in Plugin management before using Aleph. Aleph shows a warning at startup when it finds one running.
- **Bookshelf** works alongside Aleph: the top bar's book details fall back to Bookshelf's page for books outside Aleph's library. Use one of them as the screen that opens at startup and after a book, not both, or they open one after the other. When you ask for Aleph (Aleph Home in the reader menu, the "Aleph: open" gesture, its menu item or tab) after reading a book opened from Bookshelf, Aleph stays on top: Bookshelf's screen, which puts itself back when that book closes, is closed as its own "Bookshelf: open or close" does.
- **Project: Title** and KOReader's Cover browser restyle the file browser that sits under Aleph's board; they work with Aleph. On devices with little memory, their list view uses less memory than the cover grid. When the Cover browser is on, Aleph takes the covers it has already made, so they show on Aleph's Home and Library at once, even on an e-reader short of memory (Aleph otherwise makes each cover in a background process, which waits until enough memory is free).
- **Menu restyling plugins** (Modern Menu, QuickUI, Reader Menu Redesign, Appearance and similar) restyle the same KOReader menus as Aleph. If you use one, turn off **Settings → Home → Aleph dialogs** so the two do not fight over the same menus.
- The separate **Bookends** plugin: Aleph's book margins stay hidden while it is on.

## Home and dashboard

Four pages organize your reading: **Home, Insights, Library and Decor**. Swipe sideways or use the page controls to change pages.

Hold a dashboard widget, or choose **Settings → Home → Customize Home**. Select a widget and use **Earlier, Later, Width, Height, Page, Colour, Remove** to arrange it. **Earlier** and **Later** move it before or after its neighbour, as in BookOrbit: the page's widgets flow in order (from 1.4.95 a page whose widgets were given places flows in order again when you use them). With **Settings → Home → Move widgets freely** (from 1.4.79, after mdgalati's design, GitHub issue 15), the edit bar has one **Move** button instead of Earlier and Later: it opens a move bar, **← ↑ ↓ →** | **Page** | **Auto** | **✓**. An arrow moves the widget one cell, jumping over cells already taken ("It can't go further that way." at the edge); the first move on a page pins every widget where it is, so the others and any blank space stay; Page asks which page to send it to (with how many widgets each has) and puts it in that page's first free spot; Auto lets it flow again; ✓ or Back closes the bar. A placed widget shows a pin while you edit. The first time you place a widget on a screen layout, Aleph keeps Home as it was: **Pages → Undo free placement** puts it all back (changes made since go too), and **Pages → Let all widgets flow** keeps your widgets and sizes and only takes their places away. **Width** and **Height** (from 1.4.16, after mdgalati's idea, GitHub issue 15) make it one column or one row wider, narrower, taller or shorter at a tap: any number of columns up to the page's, and 1 to 4 rows, but never smaller than the smallest size the widget was made for (its smallest S, M or L); a change the page has no room for is undone, with a message. The sizes listed in Add widget are the size a widget starts at. (Colour, on a colour screen: the widget's own colour, one of eleven others, or any colour from the colour wheel (the last circle; Aleph makes its pale and dark shades so text stays readable), for that widget only; with Home's colours on Accents the colour goes to the widget's bars, dots and icon and the tile stays white, on Tinted the whole tile is washed in it; Continue reading, the clocks and the moon take its dark shade in both); **Add widget** opens the available choices. **Pages** lists Home's pages with how many widgets each has: tap one to go to it, use its arrows to change the order of the pages, and rename or reset the page on screen (or reset all of them). **Add a page** (from 1.4.20) puts an empty page after the last, up to 8 pages; fill it with Add widget, and a page you added can be removed again (**Remove**, asked first when it has widgets). Home's own four pages are not removed: empty one and it is skipped outside Customize Home. **Page** on a selected widget lists the other pages, with how many widgets each has, to move it to. Finish editing to save. Layouts are stored separately for screen column count and orientation.

Available widgets:

| Group | Choices |
|---|---|
| Reading | Continue reading, Also reading, Finish forecast, A year ago, Highlight of the day, Word of the day, The Booksheet |
| Statistics | Streak, This week, Today, Reading calendar, Year in reading, Goal pace, Goals, Daily goal, Weekly goal, Monthly goal, Reading DNA, Monthly challenge, Reading rhythm, Year projection, Hours read, Time read, Books and pages, Diversity score, Book bingo, Reading records, When you read, Finished this year |
| Library | Continue reading shelf, Shelf from your library (one collection, genre, series or author), Pick back up, Want to read, Up next in series, Discover, Recently added; Library, Series, Authors, Collections, History and Search links |
| Device | Sync status, Light, Quick settings, Games, On device, Clock, Weather |
| Decor | Silverfish integration; reading companions; Picture; Chapter line, Gathering dust, Tree rings, Pages turned, Glyph of the day, Analog clock, Literary clock, Moon phase |

The 15 bundled reading companions are cat, dog, rabbit, owl, penguin, robot, vampire, dragon, ghost, mimic, mummy, witch, skeleton, candle and alien. They do not require Silverfish. The separate Silverfish widget does.

**Discover** shuffles your unread books when Home opens and when you tap Shuffle (not on every refresh, so the covers stay put), and offers only the next book to read in each series. **Want to read** uses unread books; **Pick back up** uses books in progress. These are local views, not separate online lists. **Recently added** reflects when Aleph first indexed the book. The annual goal counts indexed books marked Finished with a completion date in the current year. The **Goals** widget shows four goals together: minutes read today, days read this week, books finished this month and this year, each as done / goal with a bar and a check once it is met; tap it to set them. **Daily goal**, **Weekly goal** and **Monthly goal** show one each, larger, with what is left ("18 min to go", "2 days to go", "1 book to go · 12 days left"); the weekly one also has the week's days as dots, filled on the days you read. The yearly goal has Goal pace. Tap Goal pace for the **Reading goal** page (from 1.4.18, after mdgalati's idea, GitHub issue 16): every book this year's goal counts, with the day it was finished and where it is (not on this device, added by hand, from Goodreads, on the other e-reader), then the books **Not counted**. Tap a book to **change the day it was finished** (a book finished in late December but marked in January; on the device the day is written into the book's own settings, so it stays and Aleph sync takes it to the other e-reader), **Don't count it** / **Count it again** (it stays a finished book; only the goal leaves it out: re-reads, short stories, books given up but marked finished), or, for a book no longer on the device, **Remove from the record**. **Add a book** offers **A book on this device, read again** (from 1.4.21: choose it in the library and the day you finished it this time; it counts for this year as "Read again" and still counts for the year you first finished it) and **A book read elsewhere** (title, author, day: paper books and library audiobooks). **Folders not counted** lists folders whose books never count (articles saved as EPUBs, KOReader's Wallabag and News downloader folders); books already counted from a folder added there are taken off. **Year in books** (from 1.4.94, after Goodreads' page) sums up the year from the books the goal counts: books and pages read, the shortest and longest book, the average length, your average rating and highest rated book, the highlights and notes you made that year, the time spent reading and the busiest month (this e-reader's statistics), the most read author, the first and latest book of the year, then the year's covers. Pages are counted for books whose length is known. **A year ago** shows what was read on this device around this day last year (a week either side), from KOReader's statistics. **Sync status** says when Aleph sync last worked and has Sync now. **Battery** (Device tab, after mdgalati's idea and code, GitHub issue 14) shows the battery percent, the time left at this week's pace (or Charging, or "Learning your usage…" for the first days) and what drains it most; the tall size adds where the battery went since the last charge (reading, Home and menus, games, asleep), what costs extra (Wi-Fi, Bluetooth, the front light, the light above 50%) and the pace. Bluetooth is known on a Kobo with the kobo.koplugin plugin (Aleph asks it whether Bluetooth is on); elsewhere it counts as off. Tap it for the full breakdown (also a gesture: **Aleph: battery details**). KOReader cannot say what uses power, so Aleph compares how fast the battery drops in each state: while the widget is on Home, and only then, it writes one short line every 5 minutes and when the device sleeps, wakes, charges or changes Wi-Fi, to `settings/aleph_battery_log.txt` (30 days kept). **The Booksheet** shows the latest headlines of The Booksheet plugin (booksheet.koplugin, by ironicsans), as many as fit, and when that edition was made; tap it to open The Booksheet, which updates itself when due. With Goodreads signed in (Settings → Library → Goodreads sign-in), tapping **Want to read** on a book in The Booksheet still saves it to The Booksheet's list, and Aleph then asks whether to add it to Goodreads' Want to read too: it searches Goodreads by title and author and lets you pick the right book. A book Goodreads already has on a shelf (Read, say) is left where it is; without Wi-Fi only The Booksheet's list is changed; Remove from list never changes Goodreads. The Booksheet's files are not changed. From 1.4.60 the widget also shows reviews from **Book Marks** (bookmarks.reviews), one in turn with The Booksheet's headlines: Aleph reads Book Marks' own feed in the background every few hours when online, keeps the reviews, and a tap on one opens it to read without the internet. Settings → Home → **Book Marks in The Booksheet** turns it off. **Reading DNA** (after BookOrbit's widget) names the kind of reader you are ("Rapid Explorer", "Deep Specialist"…) from five traits shown as bars: Length (how long your finished books are), Variety (genres per book), Rhythm (how many of the last 182 days you read), Time (the hour you read most) and Speed (pages an hour); it appears once five books are finished. Four more after BookOrbit's: **Monthly challenge** picks one challenge a month that suits how you read (Quick Read, Genre Explorer, Clear the Backlog, Streak Builder, New Voice, Page Turner) and shows how far along you are; **Reading rhythm** shows the last 14 days as bars, with the days you read, your consistency and your average a day; **Year projection** says where the last 30 days' pace takes you by the end of the year, in books, pages and hours, trending up or down; **Diversity score** rates how widely you read from genres, authors, eras (with the extra filters on) and languages, once three books are finished. **Hours read** shows all the hours read on this device, since when, this year's and the books they went to. Two charts after the Reading Log plugin's, as wide as Year in reading: **Time read**, this year's hours month by month as bars, and **Books and pages**, the books finished and pages read each month as two lines. Chapter maps become available after opening and closing a book with Aleph installed.

**Weather.** A Device widget (Customize → + Add widget → Device) with the temperature now, the sky in words and an icon, and today's high and low; a wide tile adds the next two days. Tap it to choose your town, switch °C/°F or update now. It never turns Wi-Fi on: it updates only when Home is shown with Wi-Fi already connected, at most once an hour, in the background, and otherwise shows the last forecast. Forecasts come from [Open-Meteo](https://open-meteo.com) (free, no account); only the town's position is sent.

**Literary clock.** A Decor widget (Customize → + Add widget → Decor) that tells the time with a line from a book that mentions it: the quote for the current minute, the time in bold, the book's title and author under it, at the largest size that fills the tile. When a minute has several quotes the choice changes from day to day. Quotes the collection marks as not safe for work are left out; the few minutes with no quote show a line written like one, with the time in words. It changes each minute while Home is on screen. The quotes come from the Literature Clock collection (The Guardian's readers, JohannesNE, Carlos Bonadeo), as converted by readinpixels' Literary Clock plugin, and are shared under CC BY-NC-SA 2.5 (see THIRD_PARTY_NOTICES.md).

**Picture.** A Decor widget (Customize → + Add widget → Decor → Picture) that shows a picture of your own: choose a JPG, PNG, WebP, GIF, BMP or SVG from your device (the chooser opens where the wallpaper's does) and it is copied into Aleph's settings, so it stays if the file is moved. Add as many as you like, each with its own picture, at any size, and place them freely. Tap one to change its picture, or to switch between filling the tile and showing the whole picture.

**Wallpaper.** Customize Home → **+ Add wallpaper** puts a picture from your device behind every page of Home (the picker opens in an `images` folder at the root of the device, such as `/mnt/us/images` on a Kindle, then in the folder you last chose from), with its fit, how faded it is and how see-through the widgets are. **Text over the wallpaper** sets the colour of Home's own text (the greeting, date, status and buttons at the top, the page dots and name at the foot): Auto picks dark or light from how light the picture is behind each of them, or choose Dark or Light; **Outline** adds an edge in the other colour, for a busy picture. Seven seasonal wallpapers made for Aleph, at the Kindle Colorsoft's size (Three Kings, Valentine, St Patrick's Day, Easter, Summer, Autumn, Christmas), are in the [wallpapers folder](wallpapers/), or all together as **aleph-wallpapers.zip** on the Releases page.

**Owner information.** Menu → Owner information: your name, email and phone number, shown large under "If you find this e-reader, please contact:", so whoever finds a lost device can reach you. Kept on the device only.

## Settings reference

Open **Aleph → Menu → Settings**.

| Setting | What it changes | Initial behavior |
|---|---|---|
| Profile → Your name | Home greeting | Not set |
| Profile → Annual reading goal | Books to finish each year: − and + or tap the number to type one (1–100,000) | 12 |
| Profile → Goals widget | Daily goal (minutes), Weekly goal (days read, the week starting on KOReader's calendar's first day), Monthly goal (books finished); 0 turns one off and the Goals widget leaves it out | 30 min; 5 days; 2 books |
| Opening Aleph → When KOReader starts | Show file browser, or open Aleph when the file browser starts, including after closing a book | File browser |
| Opening Aleph → Shortcut | Pick an opening gesture; shows and confirms an existing binding before replacement | No Aleph shortcut assigned automatically |
| Home → Aleph dialogs | Restyle opening cards, prompts, dictionary, highlights and many KOReader windows | On |
| Reader → Reader menu at the bottom | Aleph's reader menu instead of the stock bottom menu | On |
| Reader → Page browser on swipe up | Open Aleph's page browser from a bottom-edge swipe | On |
| Reader → Pinned pages | Position the badge and choose the drawer side | Bottom-right badge; right drawer |
| Reader → Choose a colour when bookmarking | Show the list of bookmark colours when a page is bookmarked; bookmarks appear as a ribbon in their colour | On; Blue first, then the colour used last |
| Reader → Search like a Kindle | Every search result on a page of its own, a bar to go through them, and a way back to the page you were reading | On |
| Reader → Way back after a jump | After the contents, Go to page, a link, a bookmark or a pin: "Go to most recent page" at the foot of the page | On |
| Library → Calibre-Web | Server address, username, password and download folder for Calibre-Web in the Library (Sort and filter → Library) | Not set (hidden) |
| Home → Games | Which games the Games widget shows, and their icons | Games found |
| Reader → Highlight menu | The colours (4 to 9) and buttons (4 to 7, always with More) shown when you select text and when you tap a highlight | Every colour; Style, Dictionary, Search, Note, Pin, Delete, More |
| Reader → Arrows in the highlight menu | Start and End arrows, by word or letter, to move a highlight's ends | Off |
| Top menu | Enable Controls and Apps tabs | On, unless standalone Quick Top Bar takes precedence |
| Top menu → Controls tab → Buttons | The Controls tab's buttons, up to eight: its own controls (Wi-Fi, Night, Rotate, Light, Sleep, Restart, Exit) or any of Aleph's, KOReader's or a plugin's actions, each with its icon and name | Wi-Fi, Night, Rotate, Light, Restart, Exit |
| Top menu → Apps | Show/hide apps, change icons and arrange their order | Apps shown by default |
| Top menu appearance | Outline around icons, Controls/Apps tab icons, the Wi-Fi tile's icon (holding that tile lists the Wi-Fi networks in range, as in KOReader); brightness/warmth sliders: Knob, Bar, Notched or Dots | Outline on; Knob sliders |
| Top menu → Font, Text size | The top menu's own font (or the same as Home), and its size, 80% to 150%: the whole menu with its icons and tabs | Same as Home; 100% |
| Home → Starting layout | Reader, Stats or Library starting order; replaces customized pages after confirmation | Reader |
| Home → Tile style | Outline, Soft or Ink | Outline |
| Home → Colour | Accents, Tinted or Off; available on color-enabled screens | Accents; grayscale on monochrome screens |
| Home → Interface size | 1× to 1.5× (1, 1.05, 1.1, 1.15, 1.2, 1.25, 1.3, 1.4, 1.5), with − and + | 1.05× |
| Home → Font | The font of Home, its widgets, the library and Aleph's windows: any of KOReader's fonts, each name shown in its own font (quotes keep Noto Serif) | Noto Sans |
| Customize Home → Add wallpaper | A picture behind the widgets, with fit, wallpaper opacity, widget opacity, and the colour of Home's text over it (Auto, Dark, Light; Outline) | No wallpaper |
| Home → Night profile | Night light (brightness, warmth) and bolder book text while night mode is on; your day light back after | Off |
| Home → Night profile → By the clock | Night mode on and off by itself between two times | Off; 21:00–07:00 |
| Home → Reset Home | Restore the selected starting layout and outline tiles | Confirmation required |
| Library | Add/remove folders, refresh or cancel a scan, cover shape, extra filters, Import from Goodreads, Goodreads sign-in, Keep Goodreads up to date (Track every book, Send the percentage, Send the stars, Waiting to send) | Home folder if configured, plus reading history |
| Book margins | Enable header/footer statistics and customize their content | Enabled; both lines on |
| Author portraits | Enable online lookup, download all, stop downloading or remove downloaded portraits | Off |
| Library → Collections from Calibre | Puts books in the KOReader collections named in Calibre's #collections column (see below) | On |
| Library → Goodreads sign-in | Says Signed in or Not signed in; tapped, listens on the local network for a few minutes so the Aleph Goodreads cookie browser extension can send goodreads.com cookies (see below) | Not listening |
| Menu → Owner information | Your name, email and phone, shown to whoever finds a lost device | Not set |
| Help → About → Legal notices | Version, attribution and licensing information | Always available |

Turning **Aleph dialogs** off does not turn off the separate reader-menu, swipe-browser, top-menu or book-margin features. Change their own switches to restore those parts of KOReader. To disable all Aleph hooks, disable the plugin and restart KOReader.

## Library, authors and series

Use **List/Grid** to change the library view. Search matches title, author or series. The sort/filter sheet offers **Title, Author (by first or last name), Series, Added, Read, Year** (published, newest or oldest first; the first time, Aleph asks before opening every book to read the dates) (and **Progress** when showing Reading: most or least read first), reverse order, reading status, collection, genre and format. **Settings → Library → Grid view → Titles under covers**, switched off, shows covers only in the grid, with more room for them (the Calibre-Web grid then has no on-device mark either). Choose **Done**, or tap outside the sheet, to apply. The main library remembers these choices; scoped author, series, genre and search views use their own current filters.

Title/author ordering has an A–Z index. Tap the pager for a letter jump or page selection. Authors and Series have their own List/Grid views, Name A–Z/Name Z–A/Most books sorting and reading/completion filters. Their preferences are remembered. Back from an author or a series returns to the page of the list you were on (from 1.4.19). Series sort without their article (from 1.4.19): "The Expanse" under E, "La Passe-miroir" under P, "L'Assassin royal" under A (English, French, Spanish, Italian and Portuguese articles; the books' Series order too); **Settings → Library → Series → Sort series without articles** turns it off.

Genres come from book metadata, with adjacent Calibre `metadata.opf` subjects as a fallback. Calibre itself is not required.

Comic archives (CBZ, CBR, CB7, CBT) get their title, series and issue number, writers, genres and summary from the `ComicInfo.xml` inside them, which KOReader itself does not read. Metadata you set by hand in KOReader (**Book information → Set custom**) is used for every book.

Hold a book **in the library list or a series page** to select multiple books. Tap more books, then use **…** to change status, add to a collection, create a collection or select the whole displayed result set. Back exits the menu, then selection mode.

## Book details and highlights

Book details show the cover, title, author, series, rating, status, progress, description, genres and similar local books. Use Read/Resume to open it, swipe or tap neighboring titles to browse the current list, and tap series or genre links to explore related books.

- Tap a star to rate: the left half of a star gives a half star, the right half a whole one. Tap the same rating again to clear it. KOReader's own screens show the whole stars (4 for 4.5).
- Tap status for **Unread, Reading, Finished, On hold, Rereading or Skimmed**. The first four are KOReader's new, reading, complete and abandoned. To KOReader a book being reread is Reading and a skimmed one is Finished; Aleph keeps the finer name, and the day a reread book was first finished.
- Under the progress bar: the time left and the day you would finish, from your reading of that book. For a series, **Next: Book N** opens the next one.
- Use **… → Add to collection** to manage membership in KOReader's own collections.
- **…** also offers Book information, Highlights, More by this author, and **Delete book**, with two ways to do it: **Delete book, keep its data** (only the file; highlights, progress and status stay in its sidecar) or **Delete book and its data** (the file and its sidecar). Each asks first; reading statistics are kept either way.
- **Read all** opens the full description; **+N** opens all genre tags.
- The Highlight of the day widget opens the full passage with chapter, date, note and a book-details link. **Settings → Home → Highlight of the day colours** (from 1.4.80) chooses which highlight colours it picks from: tap the colour circles; with none chosen it picks from every colour.

Aleph restyles highlight actions, selected-text actions, notes/details and the style/color picker. Hold a color name to rename it; hold a swatch to choose a replacement color. These names and colors affect KOReader globally. Drag the posts at a highlight's ends to stretch or shrink it. Tap a highlight for Style, Dictionary, Search, Note, Pin, Delete and More; on a colour screen a row of your highlight colours (without names, in KOReader's order, the current one checked) recolours it in one tap. **Settings → Reader → Highlight menu** chooses what it shows: 4 to 9 colours and 4 to 7 buttons (Style, Dictionary, Search, Note, Pin, Details, Copy, Wikipedia, Translate, X-Ray, Delete; More is always there), and the menu is as wide as they need, never wider than the screen. **Names of the colours** (in its Colours tab, off by default) puts each colour's name under its circle, smaller when long and left out when it does not fit. More has everything else (Details, Wikipedia, Translate, plugins' buttons…) and a Back button. **Settings → Reader → Arrows in the highlight menu** brings back the Start and End arrows (by word or letter), useful in PDFs. Selecting text opens the same kind of menu: your colours (on a colour screen; a tap highlights in that colour and opens the new highlight's menu, to change its style), then Highlight, Style (every style and colour for the new highlight), the buttons you chose and More (KOReader's full list, with Back). In the dictionary pop-up, Highlight highlights the word and closes the pop-up.

## Reader tools

Tap the bottom menu region for **This book** and **Also reading**. This book links to Style, Search, Bookmarks, Pages (tap the Chapter line for the table of contents), the current-page bookmark switch, Book details and Aleph Home. With **BT Manager - HID Passthrough** installed, a small Bluetooth switch starts or stops its daemon; on a Kobo with the **Kobo plugin** (kobo.koplugin) and a model it supports Bluetooth on (Libra 2, MTK models), the switch turns the Kobo's Bluetooth on and off through that plugin instead; with **Syncery** installed, **Sync now** and **Progress** (its progress browser) sit beside it. Tap the Silverfish widget when its speech is cut short to read all of it. Also reading switches to another book in progress. X-Ray options appear when the optional X-Ray plugin is available.

Swipe up from the bottom edge for the page browser. It has Pages, Reading settings, Bookmarks, Highlights, Contents and Pinned pages tabs, a page carousel, grid, search and a slider. Tap the middle page to read there; tap side pages or swipe to browse. Tap the slider to jump, or slide your finger along it and the page follows (from 1.4.68). Hold a step arrow to skip a chapter. Close or Back returns without committing a page jump.

Bookmarks have All/Highlights/Bookmarks/Notes filters plus highlight style and color filters. The table-of-contents overlay also provides access to KOReader's native contents menu. Image viewing retains zoom and pan with Aleph's styled controls.

For reflowable documents, **Reading settings → Background** offers White, Paper, Sepia, Gray and Custom. The selected option is stored with the book; the custom color value is shared in Aleph's settings. A document's own painted background can override the appearance.

**Search like a Kindle.** Search a book (the page browser's search button, KOReader's search gesture, or Search on selected text) and every match shows on a page of its own, with an Annotations tab for highlights and notes that hold the words, and a Text tab with two lines around each match, its chapter and page. Tap one to read it there: the word is highlighted and a bar at the foot of the page shows the page and ‹ Result 3 of 46 ›; tap "Result 3 of 46" for the list again, × to finish. When you finish away from the page you were reading, **Go to most recent page** takes you back, and **Return to page …** returns. Hold the search button on the results page for KOReader's own search box (case, whole words, regular expressions). **Settings → Reader → Search like a Kindle** turns it off.

## X-Ray

Aleph's own X-Ray lists the people, places and other names of the book you are reading, and where each was mentioned **up to the page you are on**. It is off until you turn it on in **Settings → X-Ray**; while off, none of it is loaded. It works with books KOReader lays out itself (EPUB and the like), not with PDFs or comics.

- **First use in a book:** open the reader menu → **This book → X-Ray → Find names in this book**. The book is read once in the background (a minute or two; you can keep reading) and a note says when it is done. Nothing is sent anywhere: names are found from capital letters in the text.
- **Opening it:** the X-Ray row in **This book**; the **X-Ray** button after selecting a word; the gesture **Aleph: X-Ray**; or a tap on an underlined name.
- **A name's card:** its other spellings, how many times it was mentioned so far, **where it comes up** (a bar for each chapter read, with the chapter it was first seen in, the one with most mentions and the latest), the names **often with** it (tap one to open it), and each mention with its page, chapter and the words around it. All of this is worked out on the device, with no AI. Tap a mention to go there; KOReader's back gesture returns. **Not a name** hides a wrong entry.
- **Underline names** (off by default): a thin line under each name on the page. This is the only part that does any work as pages turn; turn it off if page turns feel slower.
- **Show the whole book** (off by default): also lists names and mentions from pages you have not read.
- **Descriptions with AI** (optional): add your own key for Claude, OpenAI, Gemini or another OpenAI-style service in **Settings → X-Ray**, then tap **Describe with AI** in a book's X-Ray. One request sends the book's title and author, how far you are, and two short excerpts per name from the pages already read. The answer adds what each name is and the People / Places / Other filters. Ask again later in the book to update. **Detailed descriptions** (Settings → X-Ray, off by default, for an AI account with a larger allowance) gives the 15 most mentioned names 3–4 sentences each (who they are, their role, relationships and what they have done so far), written from eight longer passages each, the names often near them, and the Story's chapter summaries when there are any. That question is several times longer, so it uses several times more of your allowance; still nothing after the page you are on is sent. The model name can be changed in Settings; the defaults may need updating as providers rename theirs. The key is stored as typed in KOReader's settings file.

- **Story** (optional, needs the same key): the **Story** tab of a book's X-Ray. **Update the story** sends the text of the chapters you have read, and nothing after the page you are on, to the provider; it comes back as a short summary of each chapter and "the story so far". It runs in the background and you can keep reading. Later updates only send what you have read since. Tap a chapter to read its summary whole or go to it; the ‹ › buttons beside The story and Go to chapter (or a sideways swipe) move to the summaries around it.
- **The book before:** for a book that is part of a series (not its first), the Story tab has **The book before**. If that book is in your library and has a Story of its own on this device, the recap is written from those chapter summaries. Otherwise the model is asked what it knows of the book from its title alone, and the answer is marked as such, since it can be wrong.
- **After a break:** when you open a book you have not read for a while (2 weeks unless changed in **Settings → X-Ray → Offer a recap after a break**: 1 week, 2 weeks, 1 month or Never), or one whose status was On hold, Aleph asks once whether you want the story so far. Nothing is sent unless you say yes.

The name finder is simple: it will miss some names and list a few words that are not names. X-Ray's files (`aleph_xray*.lua`) sit in the book's settings folder next to its highlights.

## Pinned pages and images

Hold selected text and choose **Pin**, or hold an image and choose **Pin image**. The badge opens a side drawer; hold it for the pin list. Drawer controls navigate, jump to the source page, turn the picture, remove pins, resize, zoom and open full screen. The turn arrow (from 1.4.77) turns a sideways picture or page a quarter at each tap; the turn is remembered for that pin, in the drawer and in full screen. Pinch to zoom and drag to pan where supported. The newest pin also updates KOReader's own pinned-page location.

Use **Tools → Pin badge position** while reading, or **Settings → Reader → Pinned pages**, to choose one of eight positions, nudge the badge and select the drawer side.

## Book margins

Open **Settings → Book margins**, or **Tools → Book margins (top and bottom stats)** while reading. Enable/disable the feature, header and footer; select Small/Medium/Large text; choose no line, progress line or chapter-marked line; optionally hide KOReader's status bar. Choose the text colour (Light gray, Gray, Black, or any colour on a colour screen) and weight (Regular or Bold), and move the top and bottom lines nearer to or further from the edge of the screen. Tap each left/middle/right slot and select up to three items in order.

Items: progress, page, page of pages, pages left in chapter, time left in chapter/book, chapter, book title, author, clock, date, battery, Wi-Fi, frontlight and time read this sitting.

Defaults are progress/clock/battery on top and chapter time/session time/book time below, with a progress line and Small text. KOReader's status bar is not hidden by default. Aleph suppresses its margins when the separate Bookends plugin is active.

**Page turner battery.** With the BT Manager / HID Passthrough plugin and a Bluetooth page turner, the bottom line of a book's page ends with a dot, the Bluetooth mark and the page turner's battery (" · 80%"), after whatever its right-hand side shows. It appears only while a page turner reports its battery, and shows up with the first page it turns. Settings → Book margins → Page turner battery turns it off. The daemon is asked in the background, so a slow answer never holds up a page; without HID Passthrough installed nothing is asked at all. The lines are redrawn each minute only when something on them changed (a clock, the battery dropping a point), so lines without a clock cost no refresh while you read.

## Gestures and device controls

KOReader's gesture settings expose **Aleph: open**, **Aleph: this book**, **Aleph: page browser** and **Aleph: pinned pages**. The latter three are reader actions. The shortcut picker requires the Gestures plugin and offers top-left hold, bottom-right tap, two-finger top-right tap when supported, and top-right tap; the corner hold/top-right tap choices apply in books.

On Aleph pages, vertical swipes beginning in the left fifth adjust brightness; those in the right fifth adjust warmth where supported. A diagonal swipe performs a full e-ink refresh. Swipe down from the top edge for KOReader's top menu. Some gestures are suppressed while editing the dashboard.

Quick Top Bar adds Controls and Apps to the top menu. Controls has Wi-Fi, night mode, rotation, light, restart and exit by default; **Settings → Top menu → Controls tab → Buttons** changes them (Sleep, or any of Aleph's, KOReader's or a plugin's actions, with an icon and name of your choice). These are separate from the Quick settings widget's buttons on Home (Settings → Widget actions). Apps launches available plugins; hold an app to hide it or change its icon. The current-book cover opens its details.

**Night profile.** Settings → Home → Night profile. When night mode turns on, the front light changes to your night brightness and warmth, and book text gets a little bolder so light letters on black stay crisp; when night mode turns off, your day light comes back. Choose the night brightness and warmth (or take the light as it is now), whether changes made at night are remembered, and how much bolder the text gets. Under By the clock, night mode can turn on and off by itself between two times (21:00 to 07:00 by default); switch it by hand and it stays that way until the next change. If you use the 2-night-profile.lua patch, delete it from koreader/patches first: Aleph's profile stays off while the patch is there.

**Finished books are remembered.** Aleph keeps a record of every book you finish, so deleting a book after reading it does not take it off your yearly count or the Finished this year shelf. Tap a deleted book there to see when you finished it, or to remove it from the record.

**Page-turn buttons** (Kobo Libra, Kindle Oasis, a keyboard) turn the Home pages and the library's pages. **Direction keys** (a Kindle 4, a keyboard Kindle): Up, Down, Left and Right move a mark between everything that can be tapped on Home, in the library, on a book's page and in Aleph's panels and menus, and Press taps it; past the left or right edge Home turns its page. This is on by itself on devices with those keys, and **Settings → About → Button navigation** turns it on elsewhere (reopen Home after). It is new in 1.1.46 and has not been tried on a button-only device yet. **Settings → Library → Covers** draws every cover at its own shape (Whole), or all the same size, trimmed (Fill) or stretched (Stretch).

**Calibre-Web.** Your own Calibre-Web (or Calibre's content server), in the Library, through its OPDS catalogue. Set it up in **Settings → Library → Calibre-Web**: the server's address (`http://192.168.1.10:8083`; `/opds` is added), your username and password, and the download folder (your first library folder unless chosen). Then the Library's **Sort and filter** has a **Library** switch, **This device** or **Calibre-Web** (also **Go to → Calibre-Web** in Aleph's menu, or the **Calibre-Web** widget, Add widget → Library). Calibre-Web's books show as yours do: covers in the grid or rows in the list, sorted by title, author, series, added, read or progress, and filtered by reading status, genre (Calibre's tags), format, and with the extra filters language and release year; the search looks through them too. **On this device** (in the sheet, with Calibre-Web chosen) shows only the books you have, only the ones you don't, or only those with an update. When Calibre changed books you have, **Update all** in the same sheet updates every one of them, one after another (the header says how far it is), keeping your places, highlights and notes. The first time, the whole catalogue is read in the background (a moment for a large library); it is kept on the device, so after that the books show at once. While you use it, Aleph looks at Calibre-Web's newest books every ten minutes at most and fetches only the new ones, adding them to the list it has (seconds, not minutes). The whole catalogue is read again when you tap **Check Calibre-Web now** in the sheet, and once a week; books you edited or deleted on the server are brought up to date then. (It is also read whole when there is no complete list yet, when there are too many new books to add one by one, or when many have gone.) Why each read started is written in KOReader's log. To spare the e-reader's memory, descriptions are kept apart and read when a book's page opens, and if memory runs low the read stops: the books read so far show, marked "Not all read", and the next check reads again. Covers come from Calibre-Web as each page is shown (the next page's too) and are kept; a book that is on the device shows the device mark, its own cover, and its reading status and progress, so **Reading** and **Finished** work on Calibre-Web's list too. A book's page is laid out as Aleph's own: cover, series, title, authors, Calibre's rating, the facts, the description (without the RATING, TAGS and SERIES lines Calibre puts before it), the genres, and the shelves **Similar books** and **More by** the author from Calibre-Web (two tabs when there are both; **All** on the author's tab lists all their books). On any book's page the first fact is the year it was published, or the date it was added when no year is found. **Download** saves it (EPUB first, or another format) and the library picks it up. A book you already have opens from there (**Read** or **Resume**), with its reading status and rating to set; when Calibre changed it after it was put on the device (by Calibre's own record of the book, or else the file's date), the page says so, and **Update** replaces the file, keeping your reading position, highlights and notes. Nothing is asked of the server until you open Calibre-Web, and only while Wi-Fi is on; offline, the books read last time still show, those not on the device greyed. Until a server is set, the switch, the menu entry and the widget's browser do not appear. The password is kept as typed in KOReader's settings. Calibre's own content server works with either of its sign-in methods (Digest, its default, or Basic), so you do not need to change Calibre's settings, and its covers are asked for at 300×400 so they look sharp. **Several at once:** hold a book, tap more, then **… → Download**; or choose **Choose books to download** in Sort and filter. Up to 50 are downloaded one after another, and a tap on "Downloading…" stops.

**BookOrbit as the library.** The same screen can use a BookOrbit server instead: set **Server** to **BookOrbit** and enter an OPDS username and password made in BookOrbit (the address alone gets `/api/v1/opds`). You can browse, search, see covers and download. There is no **Update** for its books, and audiobooks are not listed. Not yet tried against a real BookOrbit server.

**BookOrbit sync** (from 1.4.6, with BookOrbit as the server, or once signed in): **Settings → Library → BookOrbit sync** signs in with the KOReader account made in BookOrbit under **Settings → KOReader** (not the OPDS account) and turns **Sync with BookOrbit** on. Your place in a book, its status and its stars then go both ways with BookOrbit, for the books BookOrbit has (the same file, recognised as BookOrbit's own plugin recognises it): the place goes up as you read, when you close the book and before the e-reader sleeps, and on opening a book Aleph asks whether to go to BookOrbit's place when it is further ahead. **Sync** (Home's Quick settings, the Sync status widget, the reader menu) syncs the open book, or every book from Home. This is BookOrbit's own sync code (its plugin's files, renamed `aleph_bo_*`), so it behaves as BookOrbit's plugin does. Highlights, notes, bookmarks and reading time come in later updates. While it is on, Aleph's Dropbox sync leaves books alone (reading goals and statistics still go through Dropbox). Not yet tried against a real BookOrbit server.

**Sync status.** **Tools → Aleph sync (Dropbox, WebDAV) → Sync status** shows when books, sending, statistics and goals last synced and whether they worked, and what is still waiting.

**Aleph sync (Dropbox, WebDAV).** Two e-readers can share their reading position, highlights and notes, page bookmarks, and each book's status and stars through a Dropbox folder, without Syncery. In KOReader's **Tools** (the wrench icon) **→ Aleph sync (Dropbox, WebDAV)** (at the end of the Tools list), tap **Connect Dropbox** on each e-reader (from 1.4.7): it shows a QR code; open it on a phone or computer on the same Wi-Fi, tap **Connect to Dropbox**, **Allow**, and paste the code Dropbox shows into that page. Aleph then uses its own folder in your Dropbox (`Apps/Aleph`) and sees nothing else there. (Or, as before, choose a folder from KOReader's Cloud storage, set up by hand: see the wiki.) Then **Send every book's state now** on each, once. After that a book's state goes up when it is closed, or when the e-reader goes to sleep with it open; what could not go up is sent when Wi-Fi comes on. **Sync** (Home's Quick settings, or **Sync now** in the reader menu or in Tools) sends what is waiting, including the book you are reading with your place in it, and brings in the other e-reader's changes, and opening a book offers the other e-reader's place and its new highlights and notes (the book closes and opens again for a moment to take them in; **Highlights only** keeps your place). Highlights the other e-reader sent while a book was open are taken in right after you close it. Books are recognised by their Calibre ID and Goodreads ID, so two copies of a book need not be the same file (one polished in Calibre after it was sent, for instance). Places and highlights are taken only for chapters whose text is the same in both copies; otherwise the offered place is marked approximate. PDFs, DjVu and comics are not synced.

**WebDAV instead of Dropbox (from 1.4.84).** Aleph sync can also use a folder on a WebDAV server: Nextcloud, ownCloud, Koofr, a NAS (Synology, QNAP…), or Apache/nginx with WebDAV. In **Tools → Aleph sync (Dropbox, WebDAV) → Connect WebDAV**, type the server's address (for Nextcloud: `https://your-cloud/remote.php/dav/files/your-user-name`), your user name, your password (an app password, if the server offers them) and a folder (`/Aleph sync` unless you choose another). Aleph checks the server before saving anything and makes the folder if it is not there. Do the same on your other e-reader with the same folder. Or choose a WebDAV folder you already set up in KOReader's **Cloud storage**, with **Sync folder**. Everything Aleph syncs through Dropbox (books, reading goals and the reading statistics) goes through the WebDAV folder instead. Use an `https://` address: with `http://` your password and reading travel unencrypted. A home server with its own certificate is used only after you confirm it. **Disconnect WebDAV** makes Aleph forget the server on this e-reader; nothing on the server is deleted. FTP is not offered: it sends passwords and files unencrypted, and almost every server that has FTP also has WebDAV.

**WebDAV library (from 1.4.85).** The books in a folder of your WebDAV server, and in its subfolders, can be a source of the Library, beside this device's, Calibre-Web's and the Kindle's. In **Settings → WebDAV library**, give the server's address, user name and password (filled in from Aleph sync's WebDAV server, if you have one) and the folder with your books. Then, in the Library, tap the source at the top and choose **WebDAV**. EPUB, PDF, MOBI, AZW3, FB2, CBZ, DjVu and other books show; a folder that is a Calibre library (Author/Title (id)/…) gives each book its title, authors and cover, and elsewhere the title comes from the file's name and the cover from a picture with the same name. The folder's list is kept on the e-reader, so the Library opens at once next time, and read again after half an hour (or with **Read the folder again**). A tap on a book downloads it to Calibre-Web's download folder (checked as Calibre-Web's downloads are) and opens it; a book already downloaded just opens. Hold a book to select several, then **Download**.

**Both e-readers in Continue reading.** With Aleph sync on, Home's Continue reading shows what you read last on either e-reader: a book you read later on the other one comes first, with its place, and a book you started there joins the list (read lately, within two months). A book is recognised the same way as for Aleph sync, so it shows once.

**Reading goals on both e-readers.** With Aleph sync on, the four goals (the annual one in Settings → Profile; daily, weekly and monthly in Settings → Home → Goals widget) are kept in one small file in the same Dropbox folder, `Aleph/profile-goals.json`, and follow Sync (and a goal changed on one e-reader is sent about 20 seconds later when Wi-Fi is on). The newest change wins, goal by goal. The first time, the e-reader that syncs first makes the file from its goals and the other takes them; change a goal on the one you want to lead.

**Reading statistics on both e-readers.** When Dropbox was connected with **Connect Dropbox** (the statistics then go to Aleph's folder, with nothing to set in KOReader), or KOReader's **Reading statistics → Settings → Cloud sync** has a Dropbox folder, Aleph syncs the statistics on its own (Reading statistics must be on): a few seconds after you close a book and when Wi-Fi comes on (at most every 15 minutes, never while a book is open), and with **Sync**. A copy of the statistics from before is kept once a day as `statistics.sqlite3.aleph-backup` in KOReader's settings folder. KOReader's own **Sync now** keeps working alongside.

**Games.** The Games widget (Customize Home → Add widget → Device; S, M, W or L) shows your installed game plugins (Sudoku, Minesweeper, Murdoku, Chess, Solitaire…) as circles with their names; a tap opens the game, a tap beside them opens its settings. A small tile shows four as icons only. **Settings → Home → Games** lists every installed plugin, games first: the switch puts one on the widget or takes it off (any plugin can be added), the pencil changes its icon from Aleph's icons. A game opens as its menu entry does, through the top menu's Apps tab when it is on.

**Widget actions:** **Settings → Widget actions** sets the Quick settings widget's buttons (up to five: what each does, its icon and its name) and what a tap on each widget opens. Actions come from Aleph itself and from KOReader and every installed plugin that offers gesture actions, as Neo QuickSettings does. A widget can also be set to open nothing.

**Refresh distinction:** Menu/Settings → Refresh local library rescans local files. Opening Home rescans by itself only the first time in a session, an hour after the last scan, or when a library folder itself changed; in between, the book you close is read again on its own, so its progress is right at once. Refresh after transferring books if they do not show yet. The dashboard Quick settings **Sync** action instead syncs: with Aleph sync on, through Dropbox (see Aleph sync); otherwise it starts or requests a quick sync from **KOSyncthing+** when available. Without either it is called **Refresh** and rescans the library.

## Languages

Aleph follows KOReader's language (KOReader's **Settings → Language**; restart KOReader after changing it). Besides English it is translated into **Brazilian Portuguese**, **Spanish**, **French**, **Italian** and **Russian** (a first version, not yet checked by a Russian speaker); Portuguese from Portugal uses the Brazilian translation, and every kind of Spanish, French, Italian or Russian uses that language's one. Where KOReader has its own translation of a word, Aleph uses KOReader's, so the two read alike. Not translated: the legal notices, and the Literary clock's quotes, which are in English.

To add a language, copy `l10n/aleph.pot` to `l10n/<code>/aleph.po`, where `<code>` is the language's folder name in KOReader's own `l10n` folder (for example `fr` or `de`), and fill in each `msgstr` line. Poedit and similar programs open these files.

## Optional integrations

| Component | Purpose |
|---|---|
| KOReader Reading statistics | Collect reading time and provide the local statistics database; Aleph reads it without writing it |
| KOReader Vocabulary builder | Supplies saved lookup data for Word of the day |
| KOReader Gestures | Configure gesture shortcuts |
| Reading insights | Opens matching insight views from statistics widgets; native statistics views are the fallback |
| Silverfish 1.1.0 or newer | Supplies the optional Silverfish companion widget |
| X-Ray | Adds its available character, timeline, historical-figure, location, glossary, image/map and author tools |
| KOSyncthing+ | Optional start/quick-sync control; synchronization is performed by that plugin |
| Bookshelf | Optional book-details fallback for the current-book top-bar action |
| BT Manager - HID Passthrough | A Bluetooth switch in the reader menu |
| Kobo (OGKevin's kobo.koplugin) | On the Kobos it supports Bluetooth on, the reader menu's Bluetooth switch uses it |
| Syncery | Sync now in the reader menu; with KOSyncthing+ too, Sync runs the whole chain (Syncthing, Syncery, waiting for the other e-reader); the other e-reader's progress in the library and on book pages |
| Goodreads (advokatb, 0.5.0) | Not needed since 1.2.32: Aleph does its work itself with its code (MIT) and its files. While it is on, Aleph warns at each start and offers to turn it off, and sends nothing on its own |

The standalone **Quick Top Bar** takes precedence over Aleph's built-in top bar. Choose which implementation to use. Other plugins or patches that replace the same reader menus, highlight panels or top menu can conflict; their combinations have not all been tested.

## Network use and stored data

**X-Ray.** Finding names and mentions uses no network. Only **Describe with AI**, when you tap it, contacts the provider you chose (api.anthropic.com, api.openai.com, generativelanguage.googleapis.com, or the address you typed) with your key, the book's title and author, your progress, and short excerpts from pages already read. **Update the story** sends much more: the full text of the chapters read since the last update (up to the page you are on), in requests of about 110,000 characters. **The book before** sends that book's title and series, and its chapter summaries when it has them. The question after a break sends nothing by itself.

**Kindle books** (from 1.4.64, on a Kindle). With the Kindle Virtual Library plugin installed (kindle.koplugin, by kaikozlov: github.com/kaikozlov/kindle.koplugin), the Library's **Sort and filter** switch gets a third choice, **Kindle**: the books the Kindle itself lists (bought from Amazon or sent to the Kindle: KFX, AZW, MOBI), with the Kindle's own covers, how far you are in each and when you last read it, sorted, filtered and searched like your other books. Aleph only reads the Kindle's list of books (`/var/local/cc.db`, never changed) and its covers; tapping a book hands it to KOReader, where kindle.koplugin prepares it (a moment the first time) and opens it. Aleph itself converts nothing and does not deal with DRM. Books only in your Kindle account, and formats KOReader cannot open, are greyed; a tap says why. KOReader's log lines start "Aleph: Kindle library". Hold a Kindle book to select it (tap more), then **…**: **Add to collection** (KOReader's collections, which the Library's Collection filter also shows for the Kindle list) or **Remove from this Kindle**: the download only (kindle.koplugin's converted copy stays, with its place and highlights) or the download and the converted copy (highlights and notes copied to aleph-backup first). Books bought from Amazon can be downloaded again on the Kindle.

**What can leave the device.** Only what you set up or tap: the Calibre-Web or BookOrbit catalogue (your username and password, requests for lists and covers, downloads); BookOrbit sync (each book's file fingerprint, title, place, status and stars, with your KOReader username and the password's MD5, sent to your BookOrbit server); Aleph sync (reading places, highlights and notes, bookmarks, status, stars and reading goals, kept in your own Dropbox folder); reading statistics (the statistics database, synced through the Dropbox folder set in KOReader); Goodreads (status, percentage, stars and the finished date); and the features below. With a server address that starts with `http://`, the username and password are not encrypted on the way.

Ordinary library/dashboard browsing requires no server. Author portraits are off initially. When enabled, Aleph searches Open Library, then English Wikipedia, and downloads matching images from the returned image URLs. Requests include author search text and normal connection metadata. Images are cached locally; failed lookups are retried after 30 days. Bulk lookup can be stopped. Lookup requests can temporarily delay the interface on a slow connection.

**Book bingo.** A Stats widget (sizes L, XL, M) with a card of reading challenges: **24 books** (5 × 5 with a free space in the middle) or **12 books** (4 × 3), half genre challenges, a quarter places and cultures, a quarter literary experiments, drawn from about 80 ideas and mixed so no row is all one kind. A full row or column (or, on the 5 × 5 card, a diagonal) is a bingo. Tap the widget for the full card: tap a square to choose the finished book that fills it, draw another challenge of the same kind, write your own, or empty it; **New card** starts again. When you finish a book (it closes finished, or you mark it Finished), Aleph fills its square by itself: first the square Calibre names, from a **`#bingo`** column (like tags, or text separated by commas) written into the book's file or tags like **`bingo: set in Africa`** (the square's text or part of it; these tags are not shown as genres); then a square whose challenge the book meets by its tags or genres, its format (comics), its length or its release year. When nothing fits, it asks which open square the book fills, if any (books marked Finished several at once are only placed, never asked about). A book fills one square.

**Collections from Calibre.** In Calibre, add a column with the lookup name `collections` (Preferences → Add your own columns, type "Comma separated text, like tags") and fill in each book's collections. When the books reach the device with their metadata written into the files (Polish books with "Update metadata in the book files", or sending them, which writes it), Aleph puts each book in the KOReader collections of those names, making any that are missing, and these are Aleph's collections too. Send a book again with a collection removed and it leaves that collection. Only what Aleph put there is undone: books you add to a collection on the device, and collections you make there, are left alone. It reads `metadata.opf` next to the book or the OPF inside an EPUB, so **polish your books in Calibre (Update metadata in the book files) before sending them**: a book whose own file lacks the column gets no collections. Calibre's USB device file (`metadata.calibre`) is a last resort that is read only when it is small and there is memory to spare (not above 4 MB on a small device such as a Kindle Paperwhite); KOReader's wireless connection keeps no custom columns in its own copy, so with it only EPUBs carry the column. Each book is read once, and again only when its file changes, in the background, after a library scan and when Home opens (at most once a minute). **Settings → Library → Collections from Calibre** turns it off.

**Import from Goodreads.** On goodreads.com, My Books → Import and export → Export Library gives `goodreads_library_export.csv`. Copy it to the device (next to your books, in the Kindle's documents folder or in Downloads) and open **Settings → Library → Import from Goodreads**. Aleph shows what it would change before changing anything. For books on the device it only fills in what is empty: the status of books still unread here (Read, Currently reading, or a did-not-finish shelf), the finished date from Date Read, and a rating where there is none. When a book is Finished both here and on Goodreads but on different days, this device's day is kept unless you tap **Choose finished dates** on the summary: it lists those books with both days, and for each (or all at once) you keep this device's day or take Goodreads'. Books read on Goodreads that are not on the device go on Aleph's record of finished books, in the year they were read, so they count toward that year's goal. Read books without a Date Read are left out. Importing again does not add anything twice. Nothing is sent anywhere.

**Send to Goodreads.** A book page's **⋯** menu has **Send to Goodreads**. It sends the book's status (Finished, Reading, Unread as Want to read, On hold as Did not finish if your account has that shelf) and, for a finished book, its rating and the day it was finished. The book does not need to be open. The first time, Aleph finds it on Goodreads by the ID or ISBN in the EPUB, or offers search results to choose from, and remembers the match. A confirmation shows the Goodreads book and what will be sent before anything is sent.

**Goodreads, kept up to date.** Aleph keeps Goodreads up to date as you read, with the Goodreads code of advokatb's plugin taken into Aleph (MIT licence) and the plugin's own settings file and book links, so nothing has to be set up again. When a book opens it is linked by the Goodreads ID written in it (Calibre) or its ISBN; Goodreads then gets Currently reading, the percentage at most once a minute and when the book closes, and every status change made on the book page, on Home or in KOReader: Finished as Read with the day and your stars, On hold as Did not finish (if your account has that shelf), Unread as Want to read (only for a book Goodreads does not have). If Goodreads will not shelve a book under the Goodreads ID written in it, Aleph searches Goodreads for the same title and author and uses that book instead (crash.log says which, and what Goodreads answered). Goodreads is always asked first: a book it already has as Read only gets its stars, so it is never counted as read twice, and nothing moves a book off Read on its own. Everything is asked in a background process, so the reader never waits. Without internet, changes wait and go when Goodreads can be reached (Wi-Fi is not turned on for this); **Settings → Library → Waiting to send** shows them. **Keep Goodreads up to date**, **Track every book** (otherwise only books you track one by one from the reader menu's Goodreads button), **Send the percentage** and **Send the stars** are in Settings → Library. **If advokatb's Goodreads plugin is still installed and on**, a warning appears each time KOReader starts: Goodreads is part of Aleph now, so turn the plugin off. **Turn off** does it (as Tools → Plugin management would) and offers to restart KOReader. Until it is off, Aleph sends nothing to Goodreads on its own, so nothing is sent twice; Settings → Library offers the same button.

**Goodreads cookie.** **Settings → Library → Goodreads sign-in** (under Import from Goodreads) renews the Goodreads sign-in without pasting cookies by hand. Install the **Aleph Goodreads cookie** extension (the `aleph-goodreads-cookie` zip released next to Aleph) in Chrome, Edge or Firefox on a computer signed in to goodreads.com. Open the screen on the e-reader; it shows an address and a 12-character code (like ABCD-EFGH-JKMN). Click the extension, enter both and press Send. Aleph saves the cookies in the Goodreads settings and stops listening. The screen listens only while it is open, for at most 10 minutes, and stops after a cookie arrives or after five wrong codes. On a Kindle it opens the firewall for its port (8769) and closes it again. The extension (1.1.0 or newer) encrypts the cookies with that code, and the code itself never crosses the network, so someone watching the Wi-Fi sees neither. Older versions of the extension are turned away with a note to update.

Attribution links open only when selected. Dictionary/Wikipedia/translation and third-party plugin actions retain their own network behavior. **Settings → About → Check for updates** asks GitHub (api.github.com) for the number of Aleph's latest release, only when tapped. Aleph does not install it; Storefront can manage plugin updates.

Aleph stores:

- `settings/aleph_index.lua`: rebuildable library metadata, device paths and highlight excerpts.
- KOReader's `aleph` settings table: preferences, layouts, margins, pin presentation and custom highlight palette. Aleph applies that palette to KOReader's shared highlight tables while active.
- KOReader's `aleph_topbar` settings table: launcher icons, order, visibility and appearance (copied once from the Quick Top Bar plugin's `quicktopbar` table, which that plugin keeps).
- `cache/aleph/`: covers, generated art/icons, chapter maps, portraits and saved pinned images.
- KOReader book settings: user-requested rating/status changes, pins and background options. Collection and annotation actions use KOReader's own data mechanisms. Global highlight names/colors and gesture choices also modify their respective KOReader settings.

The library index is device-specific; build it separately on each device. Use Syncthing independently and refresh the local library after transfers finish. Removing an indexed folder does not delete books; history entries can still include existing books from that location. Cancelling a scan or encountering an unreadable root preserves the previous index; individual unreadable books retain a previous entry when available.

**Do not indiscriminately delete `cache/aleph/`: pinned image files live there.** A copy of every book's pins is kept in `settings/aleph_pins_backup.lua`, so a book whose settings KOReader resets offers to bring its pins back. Back up book sidecars, KOReader settings and pinned image files before reset/migration. Update by replacing the plugin folder with the new release and restarting. Disabling/removing the plugin does not automatically erase its saved preferences, gesture bindings or book-data changes.

## Troubleshooting and reports

For missing books, check folder selection and filters, then refresh. For empty time statistics, enable KOReader's Reading statistics and collect reading data. For visual conflicts, switch off the affected Aleph feature and restart if needed. Freezes when closing a book usually mean another home screen plugin, such as ZenOS or Simple UI, is running too: turn it off first. For a problem when opening a book, turn on **Settings → About → Troubleshooting log**, open the book again, and the last `Aleph: debug: reader step` line in `crash.log` names the step that did not finish; turn it off again afterwards. For freezes or KOReader closing by itself, the `Aleph: memory …` lines in `crash.log` (written when a book opens and closes, every 10 minutes while reading, and as the device sleeps and wakes) show how much memory the device had left and how much KOReader used, and when it changed. An `Aleph: redraw asked N times a second` line names code (Aleph's, KOReader's or another plugin's) that keeps KOReader redrawing nonstop. Include your device model, KOReader version, Aleph version, reproduction steps and relevant `crash.log` lines in an issue. Review logs for private file paths before sharing.

## Credits and license

[Powered by BookOrbit](https://github.com/bookorbit/bookorbit).

Copyright (C) 2025–2026 neon. Additional copyright is held by the respective BookOrbit contributors.

Licensed under the GNU Affero General Public License, version 3 only, with additional terms. This software is provided without warranty. You may redistribute and modify it under those terms.

Preserve `LICENSE`, `ADDITIONAL_TERMS.md`, `NOTICE`, `MODIFICATIONS.md`, `THIRD_PARTY_NOTICES.md`, `ZENOS_NOTICE.md` and `LICENSE-GPL-3.0.md` with the plugin. The package includes attribution for BookOrbit, ZenOS, Lucide/Feather, Bookends-related design and the Literary Clock (its code, MIT; its quotes, CC BY-NC-SA 2.5, see THIRD_PARTY_NOTICES.md). Complete Lua runtime source is included in the plugin folder; release tags identify the published version.
