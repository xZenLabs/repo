# v1.6.0 · 2027-01-01

### Log reading done away from KOReader (#15)

- **Log a session** for reading on paper, in an audiobook or in another
  app: the day, when you started, time read and pages. It counts everywhere:
  goals, streaks, the cover calendar, the Yearly page and the Year in
  review. KOReader's statistics file is never changed.
- **Add a book** you read elsewhere: cover picture, title, author, pages,
  genre, description, status, start and finish dates, and its sessions.
  Tick **Also put it on my shelves** to have it show up in Bookshelf and the
  file browser as a small EPUB.
- Log from anywhere: **Tools > Reading Log > Your reading**, the new **Log
  reading** module, or by tapping any day on the cover calendar.

### Your reading, better menus

- **Books you've read** is now a full-screen grid of covers you can sort and
  filter (on this device, added by hand, no longer on the device). Each book
  has its own page: dates, genres, collections, time read, every session,
  and Hide from stats / Hide from yearly recap / Delete stats.
- **Past reading sessions** is a full page with covers, grouped by day, with
  **Go to a day**.
- **Change or delete any session**, KOReader's own too (your change can be
  undone). Overlapping sessions of the same book can be combined into one.
- The Tools menu is tidied into **Your reading**, **Streaks and weeks** and
  **Screens and modules**.

### New popups when you tap cards

- **Year goal**: that year's books.
- **Reading trends**: different charts for each trends over the year.
- **TBR year and Book club**: a month's books as cards, and choosing books
  now shows their covers (the TBR year shows each book's month under it).
- **Show all** on these popups shows every book as a grid of covers.

### Cover calendar: the whole year

- A **Year** button turns the card into the year: a row for each month with
  the covers of the books finished in it, and the year's pages, books and
  time. Tap a month for its books.

### Also new

- **Full refresh on page change** (#14): clears the ghosting colour screens
  leave when the Dashboard changes page. Off by default.
- **Each year keeps its own goal.** Changing this year's no longer changes
  past years; set past years in the Year goal card's settings. The Year goal
  and Finish speed cards follow the year shown on the Yearly page.


### Fixed

- Tapping the Longest sitting tile in the Year in review did nothing.
- A cover calendar day's popup didn't free its memory when closed.

# v1.5.3 · 2026-12-12

## New

- **Year in review:** a 12-page recap of your reading year, with its own Dashboard page (Recap) and a card. Each style gives it its own look.
- **TBR year:** a new module to plan the books you want to read, month by month, this year or next.
- **Book club, the whole year:** a Book club card can now show every month's picks at once, including next year's.
- **Bookshelf progress bars in your style:** Reading Log can now draw Bookshelf's progress bars in the style you choose for the modules
- **Duplicate modules:** have up to 4 Book club, Decades and Quote of the day cards, each with its own settings (#10).
- **"Your books" section:** edit a book's dates and status, hide it stats from the modules, delete its stats overall, or add a book you read elsewhere.
- **Streak grace:** skip 1 to 3 days without losing your streak. It only changes the streak Reading Log shows; your reading statistics stay as they are.
- **Status button** on a book's card: Reading, On hold or Finished (#7).
- **Night mode:** White cards now go dark with the screen, and you can pick other colours for the night (#13).
- **Control centre:** SVG icons, and KOReader's icons (like Solar) for its buttons (#12).

## Improved

- Styles and colours is simpler: Style, Colours and In night mode are one row each, like Font.
- Looks you picked card by card are kept as **Your mix** when you change style.
- The Font list shows each font in its own font.
- Card settings are listed A to Z.

## Fixed

- Finished books you deleted still count in your stats (#11).

## Updating

Tools > Reading Log > About and updates > **Check for updates**, then restart KOReader. Or download `readinglog-1.5.3.zip` below and replace the `readinglog.koplugin` folder in `koreader/plugins`.

# v1.5.2 · 2026-11-15

### Faster

**Starts quicker.** Reading Log now keeps its parts compiled in KOReader's cache folder (`koreader/cache/readinglog`, under 1 MB). After the first start, it no longer reads a megabyte of code each time KOReader opens, so it loads about 25 times quicker, roughly a third of a second less on an e-reader. The cache is rebuilt by itself after an update.

### New

**Any font for the cards.** Styles and colours > Font now lists every font on your reader, as well as the style's own font and your UI font. 

### Bug fixes

- A serif style (Dark Academia, Forest, Gothic, Ocean, Space) lost its font when you switched it to White, Dark or Paper. The font now stays with the style, whatever its colours.
- ZenOS: a Dashboard tab could flash and then do nothing. 

### Updating

Tools > Reading Log > About and updates > **Check for updates**, then restart KOReader. Or download `readinglog-1.5.2.zip` below and replace the `readinglog.koplugin` folder in `koreader/plugins`.

# v1.5.1 · 2026-11-14

### New

**Tap a day on the calendar.** The Calendar page open a small card for that day: the book's cover, title, author and status, the time you read, the pages, and how far through the book you got. Read more than one book that day? Use the arrows, or swipe. Tap the book to open it.

**Choose where the quotes come from.** Each quote card now has its own settings:

- **Include**: quote only from the books and collections you tick.
- **Exclude**: never quote from these (Exclude wins over Include).
- **Highlight colours**: untick a colour to leave those highlights out (the red ones you use for names, say).

So Quote of the day can stick to your favourites while another quote card skips them. The cards still never show the same highlight at once.

**A tapped quote opens the book right at that highlight.** You can still choose "The book, where you left off" in the card's settings.

**Black and white.** Styles and colours > Screen: Automatic, Colour, or Black and white. In black and white, the accent pickers offer four shades of grey instead of colours. Automatic uses black and white on greyscale readers.

**Your own font.** Styles set in a serif (Dark Academia, Gothic, Forest, Ocean, Space) can use your UI font instead: Styles and colours > Font.

**Count each book once.** If KOReader's statistics hold a book twice (Calibre rewrote it, you downloaded it again, statistics synced from another reader), it no longer counts twice towards the Year goal and Year in covers. It's on by default; Tools > Reading Log > Your reading turns it off.

### Faster

- **The Dashboard turns pages much faster**, above all on ZenOS. Each page is kept as a finished picture once drawn, so going back to it is instant, and the pages either side are drawn ahead while you look at one.
- A tab flashes the moment you tap it, so you know the tap was taken.
- On ZenOS and full screen, every piece of text was making KOReader search the disk for a Simple UI file that isn't there. Not any more.

### Tidier settings

- Card colour is one button, beside Styles and colours.
- Every card's settings go in the same order: what it shows, how it looks, what a tap does.

### Bug fixes

- ZenOS: a Dashboard tab could do nothing, then switch seconds later or a tap behind. Zen pauses its Home's redraws while its update check runs in the background, which it repeats when the check fails; the Dashboard now puts its page on screen anyway.
- With Simple UI and Bookshelf both installed, the Dashboard's tabs and the Control centre's buttons could seem to do nothing.
- A value cut short in a menu could break a letter in two (Ukrainian, and languages with accents).

### Styles

**Gothic 1.6**: on White or Paper, the Monthly challenge's spiderweb is now spun in the card's accent colour instead of silver, which hardly showed. Pick its colour in Styles and colours. Update it from Get more styles.

### Updating

Tools > Reading Log > About and updates > **Check for updates**, then restart KOReader. Or download `readinglog-1.5.1.zip` below and replace the `readinglog.koplugin` folder in `koreader/plugins`.

# v1.5.0 · 2026-11-11

## Styles to download

Tools > Reading Log > Styles and colours > **Get more styles…** lists the styles in [reading-log-styles](https://github.com/stevenzamora1/reading-log-styles). Tap one to download it, and again later to update or remove it.

Seven so far: **Christmas**, **Gothic**, **Forest**, **Ocean**, **Space**, **Honey** and **Winter**. Each one redraws the rings, the days of the week, the goals, the progress bars, the Monthly challenge, the calendar, the book covers and the Dashboard's tabs, and brings its own colours.

- **Colours**: any style can go on White, Dark or Paper instead of its own colours (Styles and colours > Colours).
- **Behind the Dashboard's cards**: keep the style's page colour, or your home screen's own background.
- **Your styles…** works without Wi-Fi. Hide Cute, Cyber or Dark Academia from the Style list, or delete downloaded styles.

## ZenOS

Every card, the Mini dashboard and the Dashboard are widgets for [ZenOS](https://github.com/xZenLabs/zen-os)'s Home (Zen Settings > Home > Widgets). Long-press one for its settings, text size and height. Swipe the Dashboard to turn its page.

**To have the Dashboard alone on Home:**

1. In Zen Settings > Home > Widgets, turn off every widget except Zen's Reading stats.
2. Turn on Reading Log · Dashboard.
3. Turn off Reading stats.
4. Optionally, long-press the Dashboard > Height on Home > 10/10.

Zen won't let you turn off its last widget, so the Dashboard has to go on before Reading stats goes off.

## The Dashboard full screen

Tools > Reading Log > **Open the dashboard**, or the new **Reading Log dashboard** gesture, shows the Dashboard on a screen of its own, with or without a home screen plugin.

- Swipe left or right to turn the page.
- Swipe down, or tap the X, to close it.
- Long-press a card for its settings.

## New cards

- **Pages goal**: pages read this year, this month or this week against a goal you set, how far ahead or behind you are, and how many pages a day it takes.
- **Finish speed**: a dot for every book you finished, from a day to a year, with how long a typical book takes you, and your fastest and slowest.
- **Decades**: when the books in your library were published, with the typical year, your oldest and your newest. With Bookshelf 6.4 or newer it uses the dates you set there.

## Mini dashboard

- **Up to four cards**, and they can **stack**: the first on the left and the others on top of each other on the right (This week over the Monthly challenge, say).
- "With three cards or more" sets Auto, Side by side or Stacked on the right.
- Continue reading and Reading and today's rings now grow with a taller Mini dashboard ([#9](https://github.com/stevenzamora1/reading-log/issues/9)).

## Your reading

- **The Yearly page goes back through the years** ([#6](https://github.com/stevenzamora1/reading-log/issues/6)). Its arrows step back up to ten years, like the Monthly page's months.
- **What counts as finished is up to you** ([#7](https://github.com/stevenzamora1/reading-log/issues/7)): Marked finished, Read to the end (from the reading statistics), or Either.
- **Change a book's dates**: set when you started or finished a book when the statistics have it wrong. Every card uses them.
- **Goals for one collection**: Year goal and Pages goal can count only one collection's books, so a TBR collection becomes "read all of these this year".
- **Quotes can open at the highlight** instead of where you left off.
- **When tapped can run any KOReader action** on ZenOS, Simple UI and full screen, from the same list as gestures.

## Easier to use

- **Simpler menus.** Tools > Reading Log has five items:
  - Open the dashboard
  - Styles and colours
  - Your reading
  - Reader panel
  - About and updates
- **The long-press menu on the Dashboard has four:**
  - Dashboard pages
  - Styles and colours
  - Card settings
  - Reset to default
- **Lifetime pages** shows a bigger total. Its year, month and week rows can each be hidden.
- **Thicker progress bars** on Continue reading and Book club.

## Bug fixes

- Switching from Dark Academia or Cyber to another style kept the old page, tabs and headings. A style's colours now always go when you leave it.
- "On pace" on the Monthly challenge was white on white on dark cards (Dark, Cyber).
- Bookshelf's log showed "micro-module failed to load … unexpected symbol" for `._alm_*.lua` files a Mac left behind. Reading Log now removes them.
- Continue reading didn't grow on a taller Mini dashboard; only the cover did ([#9](https://github.com/stevenzamora1/reading-log/issues/9)).

## Languages

**Ukrainian**, by [@advokatb](https://github.com/advokatb). Thank you!

## Updating

Tools > Reading Log > About and updates > **Check for updates**, then restart KOReader. Or download `readinglog-1.5.0.zip` below and replace the `readinglog.koplugin` folder in `koreader/plugins`.

The full list is in the [changelog](CHANGELOG.md).
