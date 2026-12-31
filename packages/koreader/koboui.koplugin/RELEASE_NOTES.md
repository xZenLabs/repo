# v1.1.32 · 2026-10-14

## KoboUI v1.1.32

A Kobo-style interface for KOReader: Kobo's status bar with drop-down panels, Kobo's "My Books"
library with tabs, Filter, Sort and Kobo's list view, a navigation bar with your current book, Home
screen modules and Kobo-style settings pages. Built on KindleUI.

This release brings together the fixes and polish since v1.1.0.

### What's new
- **Sort by Status** (My Books → Sort → *Status*): Reading first, then Unread, then Finished. Within
  each group the most recently opened book comes first (so the book you're reading now is at the
  top), then by title.
- **Work and school Wi-Fi (username + password):** networks that need a login, not just a password
  (WPA2/WPA3-Enterprise, 802.1X, e.g. eduroam or an office network), now open a box with
  **Username** and **Password**. KoboUI tries the usual sign-in types (PEAP, then TTLS) and remembers
  the one that works, and the login is saved, so the network is joined on its own next time, also when
  KOReader reconnects by itself. Long-press the network to change the login.
- **Wi-Fi set up inside the drop-down:** turning Wi-Fi on from the status bar no longer brings up
  KOReader's pop-ups or its full-screen network list. The Wi-Fi panel shows each step itself —
  *Turning on Wi-Fi…*, *Looking for networks…*, *Connecting to Maison…* — and joins a saved network
  on its own. If none is saved, the networks around you are listed right there: tap one to join it
  (a password box opens for a locked network; open networks join straight away). If it fails
  ("Couldn't connect to Maison. Wrong password."), tap it again to retype the password, or
  long-press any locked network to change its password.
- **Reading Calendar in colour:** on a colour screen each book gets its own colour (red, blue, yellow,
  green, orange, purple, teal, pink) instead of a shade of grey, also right in dark mode. *Colours* in
  the module's settings switches back to greys.
- **Label font:** time left, pages, book counts, module subtitles, the clock, the navigation bar and the
  Library tabs use KOReader's own sans-serif (Noto Sans); everything else keeps the UI font. Another
  font can be chosen under Settings → Style → *Label Font*.
- **Progress under covers:** in Cover view, "19% Read", "Unread" or "Finished" under each book, left-aligned
  with the cover in the UI font, like Kobo (Settings → Library → Cover Settings → Badges → Progress →
  Type → *Progress text under the cover*). Its size is adjustable: *Text size under the cover*.
- **Multiple-choice Filter:** tick any of Unread, Reading and Finished — e.g. Unread + Reading for
  every book you haven't finished. "Filter: Unread, Reading" shows what's ticked; All clears it.
- **Add books to Year in Books by hand:** for books you read on paper or on another e-reader. Tap a
  month → **+ Add a book read this month…**, choose the book from your library (with search) and the
  day you finished it. It's marked Finished and counted in that month. Also in the module's settings
  (long-press → *Add a book read elsewhere…*).
- **"My Books"** is the navigation bar's name for the Library, like on Kobo.
- **Kobo-style reading stats on the Home screen:** Currently Reading and Cover Deck now write their
  stats in capitals with whole units, like Kobo: `1 DAY OF READING · 12 MINS READ · 5 HOURS TO GO`,
  `PAGE 3 OF 10`, `6% READ`. "Time left" now reads "… TO GO", the same as in the Library list view.
- **Brightness and natural light steps:** tapping the small sun / big sun / moon at the ends of a
  slider now moves it by 1 (11% → 10%) instead of jumping to the end and switching the light off.

### Progress text under covers, everywhere the same
- **Home modules:** in Featured Collection, Recent Books, TBR, New Books and the other cover rows,
  "19% Read" under a cover (with or without the bar) is now left-aligned with the cover and no longer
  bold, like in My Books.
- **A little more space under the covers:** the gap between a cover and "19% Read" / "Unread" /
  "Finished" is larger, the same in every My Books view (Books, inside a series, an author, a
  collection) and in the Home cover rows.
- **Inside a series, an author, a collection:** "19% Read" / "Unread" / "Finished" now sits right under
  the cover, as close as in the Books view. Those views have taller rows, so the cover didn't fill
  its space and the text ended up further down; it's now placed from where the cover really ends,
  left-aligned with it.

### Removed
- **Series bookshelf view:** the "Series View Style → Bookshelf" option (books as spines on wooden
  shelves) is gone, with its settings, its "Bookshelf view" entry in the Series tab's … menu and its
  sideways scrollbar. The Series tab is always the normal folder (or list) view. For a bookshelf look,
  use AndyHazz's Bookshelf plugin.

### Fixed
- **Accent colour in dark mode:** the chosen accent (e.g. blue) now stays the same colour in dark mode
  instead of turning red/orange (dark mode shows the screen inverted, so KoboUI now paints the accent
  inverted there). The "Swap red and blue" option is gone.
- The status bar clock is bigger.
- Cover view with *Group series* and *Progress bar under the cover*: series folders now line up at
  the top with the book covers next to them (same cover size, empty space underneath).
- The "…" under books in the Library list view is gone (long-press a book for its menu).
- Library list view: the time left ("13 MINS TO GO") now shows for every started book (it uses the
  reading statistics, like Currently Reading); the page count uses the book's stable page numbers
  when it has them; pages and author are in the label font.
- Page numbers of paged Home modules (e.g. Featured Collection's "1/2") use the label font.
- Currently Reading: the series name and number are a little bigger.
- Currently Reading's stats line drops a whole stat that doesn't fit instead of cutting one off
  with "…".
- **Navigation bar:** the accent line under the current tab is now drawn on top of the bar's black
  line instead of just below it.
- **Library list view:** the lines between rows no longer run under the scrollbar, and rows no longer
  slide under it either. Book rows have a proper left margin.
- **Library list view:** books with a series (title, pages, series, author) no longer spill onto the
  line below; the text is centred in the row.
- **Status bar:** icons are slightly smaller with thinner outlines (battery included), and the bar
  sits lower, further from the edge of the screen, like Kobo's.

### Install
1. Download **KoboUI-v1.1.32.zip** below.
2. Unzip it and copy the **`KoboUI.koplugin`** folder into KOReader's `plugins/` folder
   (on a Kobo: `.adds/koreader/plugins/`). Replace the old folder if you're updating.
3. Restart KOReader.

Your settings are kept when you update. Don't keep KindleUI, SimpleUI or vertical_library_scroll
installed next to it: KoboUI switches them off and asks for a restart.

### Known limitations
- Wi-Fi with a sign-in **web page** (hotels, cafés, some guest networks) can't be completed in
  KOReader: it has no web browser. Work networks that need a certificate file aren't supported either.
- KOReader can't control Bluetooth on Kobo, so the Bluetooth icon is hidden by default.
- The status bar and Library are KoboUI's; inside a book KOReader's own menus are unchanged.

Tested with KOReader v2026.07.

# v1.1.31 · 2026-10-14

## KoboUI v1.1.31

A Kobo-style interface for KOReader: Kobo's status bar with drop-down panels, Kobo's "My Books"
library with tabs, Filter, Sort and Kobo's list view, a navigation bar with your current book, Home
screen modules and Kobo-style settings pages. Built on KindleUI.

This release brings together the fixes and polish since v1.1.0.

### What's new
- **Sort by Status** (My Books → Sort → *Status*): Reading first, then Unread, then Finished. Within
  each group the most recently opened book comes first (so the book you're reading now is at the
  top), then by title.
- **Work and school Wi-Fi (username + password):** networks that need a login, not just a password
  (WPA2/WPA3-Enterprise, 802.1X, e.g. eduroam or an office network), now open a box with
  **Username** and **Password**. KoboUI tries the usual sign-in types (PEAP, then TTLS) and remembers
  the one that works, and the login is saved, so the network is joined on its own next time, also when
  KOReader reconnects by itself. Long-press the network to change the login.
- **Wi-Fi set up inside the drop-down:** turning Wi-Fi on from the status bar no longer brings up
  KOReader's pop-ups or its full-screen network list. The Wi-Fi panel shows each step itself —
  *Turning on Wi-Fi…*, *Looking for networks…*, *Connecting to Maison…* — and joins a saved network
  on its own. If none is saved, the networks around you are listed right there: tap one to join it
  (a password box opens for a locked network; open networks join straight away). If it fails
  ("Couldn't connect to Maison. Wrong password."), tap it again to retype the password, or
  long-press any locked network to change its password.
- **Reading Calendar in colour:** on a colour screen each book gets its own colour (red, blue, yellow,
  green, orange, purple, teal, pink) instead of a shade of grey, also right in dark mode. *Colours* in
  the module's settings switches back to greys.
- **Label font:** time left, pages, book counts, module subtitles, the clock, the navigation bar and the
  Library tabs use KOReader's own sans-serif (Noto Sans); everything else keeps the UI font. Another
  font can be chosen under Settings → Style → *Label Font*.
- **Progress under covers:** in Cover view, "19% Read", "Unread" or "Finished" under each book, left-aligned
  with the cover in the UI font, like Kobo (Settings → Library → Cover Settings → Badges → Progress →
  Type → *Progress text under the cover*). Its size is adjustable: *Text size under the cover*.
- **Multiple-choice Filter:** tick any of Unread, Reading and Finished — e.g. Unread + Reading for
  every book you haven't finished. "Filter: Unread, Reading" shows what's ticked; All clears it.
- **Add books to Year in Books by hand:** for books you read on paper or on another e-reader. Tap a
  month → **+ Add a book read this month…**, choose the book from your library (with search) and the
  day you finished it. It's marked Finished and counted in that month. Also in the module's settings
  (long-press → *Add a book read elsewhere…*).
- **"My Books"** is the navigation bar's name for the Library, like on Kobo.
- **Kobo-style reading stats on the Home screen:** Currently Reading and Cover Deck now write their
  stats in capitals with whole units, like Kobo: `1 DAY OF READING · 12 MINS READ · 5 HOURS TO GO`,
  `PAGE 3 OF 10`, `6% READ`. "Time left" now reads "… TO GO", the same as in the Library list view.
- **Brightness and natural light steps:** tapping the small sun / big sun / moon at the ends of a
  slider now moves it by 1 (11% → 10%) instead of jumping to the end and switching the light off.

### Progress text under covers, everywhere the same
- **Home modules:** in Featured Collection, Recent Books, TBR, New Books and the other cover rows,
  "19% Read" under a cover (with or without the bar) is now left-aligned with the cover and no longer
  bold, like in My Books.
- **Inside a series, an author, a collection:** "19% Read" / "Unread" / "Finished" now sits right under
  the cover, as close as in the Books view. Those views have taller rows, so the cover didn't fill
  its space and the text ended up further down; it's now placed from where the cover really ends,
  left-aligned with it.

### Removed
- **Series bookshelf view:** the "Series View Style → Bookshelf" option (books as spines on wooden
  shelves) is gone, with its settings, its "Bookshelf view" entry in the Series tab's … menu and its
  sideways scrollbar. The Series tab is always the normal folder (or list) view. For a bookshelf look,
  use AndyHazz's Bookshelf plugin.

### Fixed
- **Accent colour in dark mode:** the chosen accent (e.g. blue) now stays the same colour in dark mode
  instead of turning red/orange (dark mode shows the screen inverted, so KoboUI now paints the accent
  inverted there). The "Swap red and blue" option is gone.
- The status bar clock is bigger.
- Cover view with *Group series* and *Progress bar under the cover*: series folders now line up at
  the top with the book covers next to them (same cover size, empty space underneath).
- The "…" under books in the Library list view is gone (long-press a book for its menu).
- Library list view: the time left ("13 MINS TO GO") now shows for every started book (it uses the
  reading statistics, like Currently Reading); the page count uses the book's stable page numbers
  when it has them; pages and author are in the label font.
- Page numbers of paged Home modules (e.g. Featured Collection's "1/2") use the label font.
- Currently Reading: the series name and number are a little bigger.
- Currently Reading's stats line drops a whole stat that doesn't fit instead of cutting one off
  with "…".
- **Navigation bar:** the accent line under the current tab is now drawn on top of the bar's black
  line instead of just below it.
- **Library list view:** the lines between rows no longer run under the scrollbar, and rows no longer
  slide under it either. Book rows have a proper left margin.
- **Library list view:** books with a series (title, pages, series, author) no longer spill onto the
  line below; the text is centred in the row.
- **Status bar:** icons are slightly smaller with thinner outlines (battery included), and the bar
  sits lower, further from the edge of the screen, like Kobo's.

### Install
1. Download **KoboUI-v1.1.31.zip** below.
2. Unzip it and copy the **`KoboUI.koplugin`** folder into KOReader's `plugins/` folder
   (on a Kobo: `.adds/koreader/plugins/`). Replace the old folder if you're updating.
3. Restart KOReader.

Your settings are kept when you update. Don't keep KindleUI, SimpleUI or vertical_library_scroll
installed next to it: KoboUI switches them off and asks for a restart.

### Known limitations
- Wi-Fi with a sign-in **web page** (hotels, cafés, some guest networks) can't be completed in
  KOReader: it has no web browser. Work networks that need a certificate file aren't supported either.
- KOReader can't control Bluetooth on Kobo, so the Bluetooth icon is hidden by default.
- The status bar and Library are KoboUI's; inside a book KOReader's own menus are unchanged.

Tested with KOReader v2026.07.

# v1.1.28 · 2026-10-13

## KoboUI v1.1.28

A Kobo-style interface for KOReader: Kobo's status bar with drop-down panels, Kobo's "My Books"
library with tabs, Filter, Sort and Kobo's list view, a navigation bar with your current book, Home
screen modules and Kobo-style settings pages. Built on KindleUI.

This release brings together the fixes and polish since v1.1.0.

### What's new
- **Work and school Wi-Fi (username + password):** networks that need a login, not just a password
  (WPA2/WPA3-Enterprise, 802.1X, e.g. eduroam or an office network), now open a box with
  **Username** and **Password**. KoboUI tries the usual sign-in types (PEAP, then TTLS) and remembers
  the one that works, and the login is saved, so the network is joined on its own next time, also when
  KOReader reconnects by itself. Long-press the network to change the login.
- **Wi-Fi set up inside the drop-down:** turning Wi-Fi on from the status bar no longer brings up
  KOReader's pop-ups or its full-screen network list. The Wi-Fi panel shows each step itself —
  *Turning on Wi-Fi…*, *Looking for networks…*, *Connecting to Maison…* — and joins a saved network
  on its own. If none is saved, the networks around you are listed right there: tap one to join it
  (a password box opens for a locked network; open networks join straight away). If it fails
  ("Couldn't connect to Maison. Wrong password."), tap it again to retype the password, or
  long-press any locked network to change its password.
- **Reading Calendar in colour:** on a colour screen each book gets its own colour (red, blue, yellow,
  green, orange, purple, teal, pink) instead of a shade of grey, also right in dark mode. *Colours* in
  the module's settings switches back to greys.
- **Label font:** time left, pages, book counts, module subtitles, the clock, the navigation bar and the
  Library tabs use KOReader's own sans-serif (Noto Sans); everything else keeps the UI font. Another
  font can be chosen under Settings → Style → *Label Font*.
- **Progress under covers:** in Cover view, "19% Read", "Unread" or "Finished" under each book, left-aligned
  with the cover in the UI font, like Kobo (Settings → Library → Cover Settings → Badges → Progress →
  Type → *Progress text under the cover*). Its size is adjustable: *Text size under the cover*.
- **Multiple-choice Filter:** tick any of Unread, Reading and Finished — e.g. Unread + Reading for
  every book you haven't finished. "Filter: Unread, Reading" shows what's ticked; All clears it.
- **Add books to Year in Books by hand:** for books you read on paper or on another e-reader. Tap a
  month → **+ Add a book read this month…**, choose the book from your library (with search) and the
  day you finished it. It's marked Finished and counted in that month. Also in the module's settings
  (long-press → *Add a book read elsewhere…*).
- **"My Books"** is the navigation bar's name for the Library, like on Kobo.
- **Kobo-style reading stats on the Home screen:** Currently Reading and Cover Deck now write their
  stats in capitals with whole units, like Kobo: `1 DAY OF READING · 12 MINS READ · 5 HOURS TO GO`,
  `PAGE 3 OF 10`, `6% READ`. "Time left" now reads "… TO GO", the same as in the Library list view.
- **Brightness and natural light steps:** tapping the small sun / big sun / moon at the ends of a
  slider now moves it by 1 (11% → 10%) instead of jumping to the end and switching the light off.

### Fixed
- **Accent colour in dark mode:** the chosen accent (e.g. blue) now stays the same colour in dark mode
  instead of turning red/orange (dark mode shows the screen inverted, so KoboUI now paints the accent
  inverted there). The "Swap red and blue" option is gone.
- The status bar clock is bigger.
- Cover view with *Group series* and *Progress bar under the cover*: series folders now line up at
  the top with the book covers next to them (same cover size, empty space underneath).
- The "…" under books in the Library list view is gone (long-press a book for its menu).
- Library list view: the time left ("13 MINS TO GO") now shows for every started book (it uses the
  reading statistics, like Currently Reading); the page count uses the book's stable page numbers
  when it has them; pages and author are in the label font.
- Page numbers of paged Home modules (e.g. Featured Collection's "1/2") use the label font.
- Currently Reading: the series name and number are a little bigger.
- Currently Reading's stats line drops a whole stat that doesn't fit instead of cutting one off
  with "…".
- **Navigation bar:** the accent line under the current tab is now drawn on top of the bar's black
  line instead of just below it.
- **Library list view:** the lines between rows no longer run under the scrollbar, and rows no longer
  slide under it either. Book rows have a proper left margin.
- **Library list view:** books with a series (title, pages, series, author) no longer spill onto the
  line below; the text is centred in the row.
- **Status bar:** icons are slightly smaller with thinner outlines (battery included), and the bar
  sits lower, further from the edge of the screen, like Kobo's.

### Install
1. Download **KoboUI-v1.1.28.zip** below.
2. Unzip it and copy the **`KoboUI.koplugin`** folder into KOReader's `plugins/` folder
   (on a Kobo: `.adds/koreader/plugins/`). Replace the old folder if you're updating.
3. Restart KOReader.

Your settings are kept when you update. Don't keep KindleUI, SimpleUI or vertical_library_scroll
installed next to it: KoboUI switches them off and asks for a restart.

### Known limitations
- Wi-Fi with a sign-in **web page** (hotels, cafés, some guest networks) can't be completed in
  KOReader: it has no web browser. Work networks that need a certificate file aren't supported either.
- KOReader can't control Bluetooth on Kobo, so the Bluetooth icon is hidden by default.
- The status bar and Library are KoboUI's; inside a book KOReader's own menus are unchanged.

Tested with KOReader v2026.07.

# v1.1.26 · 2026-10-12

## KoboUI v1.1.26

### What's new
- **Reading Calendar in colour:** on a colour screen, each book in the Reading Calendar now gets its
  own colour instead of a shade of grey: red, blue, yellow, green, orange, purple, teal and pink
  (repeating after eight books). Titles are white on the darker colours and black on yellow and
  orange, so they stay readable.
- **Works in dark mode:** the colours and text contrast stay the same when dark mode is on.
- **Can be switched off:** long-press the calendar and untick **Colours** to go back to greys. On a
  black-and-white screen the calendar keeps using greys.

### Install
Replace the `KoboUI.koplugin` folder in KOReader's `plugins/` folder with the one from
**KoboUI-v1.1.26.zip** and restart KOReader. Your settings are kept.

# v1.1.25 · 2026-10-12

## KoboUI v1.1.25

A Kobo-style interface for KOReader: Kobo's status bar with drop-down panels, Kobo's "My Books"
library with tabs, Filter, Sort and Kobo's list view, a navigation bar with your current book, Home
screen modules and Kobo-style settings pages. Built on KindleUI.

This release brings together the fixes and polish since v1.1.0.

### What's new
- **Label font:** time left, pages, book counts, module subtitles, the clock, the navigation bar and the
  Library tabs use KOReader's own sans-serif (Noto Sans); everything else keeps the UI font. Another
  font can be chosen under Settings → Style → *Label Font*.
- **Progress under covers:** in Cover view, "19% Read", "Unread" or "Finished" under each book, left-aligned
  with the cover in the UI font, like Kobo (Settings → Library → Cover Settings → Badges → Progress →
  Type → *Progress text under the cover*). Its size is adjustable: *Text size under the cover*.
- **Multiple-choice Filter:** tick any of Unread, Reading and Finished — e.g. Unread + Reading for
  every book you haven't finished. "Filter: Unread, Reading" shows what's ticked; All clears it.
- **Add books to Year in Books by hand:** for books you read on paper or on another e-reader. Tap a
  month → **+ Add a book read this month…**, choose the book from your library (with search) and the
  day you finished it. It's marked Finished and counted in that month. Also in the module's settings
  (long-press → *Add a book read elsewhere…*).
- **"My Books"** is the navigation bar's name for the Library, like on Kobo.
- **Kobo-style reading stats on the Home screen:** Currently Reading and Cover Deck now write their
  stats in capitals with whole units, like Kobo: `1 DAY OF READING · 12 MINS READ · 5 HOURS TO GO`,
  `PAGE 3 OF 10`, `6% READ`. "Time left" now reads "… TO GO", the same as in the Library list view.
- **Brightness and natural light steps:** tapping the small sun / big sun / moon at the ends of a
  slider now moves it by 1 (11% → 10%) instead of jumping to the end and switching the light off.

### Fixed
- **Accent colour in dark mode:** the chosen accent (e.g. blue) now stays the same colour in dark mode
  instead of turning red/orange (dark mode shows the screen inverted, so KoboUI now paints the accent
  inverted there). The "Swap red and blue" option is gone.
- The status bar clock is bigger.
- Cover view with *Group series* and *Progress bar under the cover*: series folders now line up at
  the top with the book covers next to them (same cover size, empty space underneath).
- The "…" under books in the Library list view is gone (long-press a book for its menu).
- Library list view: the time left ("13 MINS TO GO") now shows for every started book (it uses the
  reading statistics, like Currently Reading); the page count uses the book's stable page numbers
  when it has them; pages and author are in the label font.
- Page numbers of paged Home modules (e.g. Featured Collection's "1/2") use the label font.
- Currently Reading: the series name and number are a little bigger.
- Currently Reading's stats line drops a whole stat that doesn't fit instead of cutting one off
  with "…".
- **Navigation bar:** the accent line under the current tab is now drawn on top of the bar's black
  line instead of just below it.
- **Library list view:** the lines between rows no longer run under the scrollbar, and rows no longer
  slide under it either. Book rows have a proper left margin.
- **Library list view:** books with a series (title, pages, series, author) no longer spill onto the
  line below; the text is centred in the row.
- **Status bar:** icons are slightly smaller with thinner outlines (battery included), and the bar
  sits lower, further from the edge of the screen, like Kobo's.

### Install
1. Download **KoboUI-v1.1.25.zip** below.
2. Unzip it and copy the **`KoboUI.koplugin`** folder into KOReader's `plugins/` folder
   (on a Kobo: `.adds/koreader/plugins/`). Replace the old folder if you're updating.
3. Restart KOReader.

Your settings are kept when you update. Don't keep KindleUI, SimpleUI or vertical_library_scroll
installed next to it: KoboUI switches them off and asks for a restart.

### Known limitations
- KOReader can't control Bluetooth on Kobo, so the Bluetooth icon is hidden by default.
- The status bar and Library are KoboUI's; inside a book KOReader's own menus are unchanged.

Tested with KOReader v2026.07.

**Full changelog:** v1.1.0...v1.1.25
