# v1.5.18 · 2026-12-16

# Aleph 1.5.18

Everything that changed since 1.5.0. Install by replacing the `aleph.koplugin` folder (see [Updating](https://github.com/lara-2-ko/aleph.koplugin/wiki/Updating)); your settings and layouts are kept.

## New

### Comics and manga
- **Comics have a list of their own.** CBZ, CBR, CB7 and CBT files, and any book in a folder named **Comics**, **Comic** or **Manga** (so manga kept as EPUB or PDF can go there too), leave the Library list, so a hundred chapters of one series no longer crowd your books. Open them from **Menu → Comics**, or in **Sort and filter → Library → Books / Comics**; Aleph remembers which one you used last. Home, its widgets, Authors, Series, the reading goal and the statistics still count comics as before. To turn it off: **Settings → Library → Comics → Keep comics apart**.
- **One entry per series.** In Comics, a series shows once, with the cover of its first issue, how many there are and how far you've read; a tap opens the series page. Comics without a series of their own get one from their title or file name ("Naruto - Vol. 1, Ch. 2" is Naruto, number 2). This is only kept in Aleph's library; your files are never changed.
- Comics are sorted with their numbers in order (Ch. 2 before Ch. 10). A gesture can open Comics too (**Comics** in Aleph's gesture actions).

### Library
- **Series pages can be sorted**: tap **Reading order** above the books to sort them by title, date added or date published, either way. Aleph remembers your choice for every series page.

### Home
- **Highlight of the day** has two new buttons: **Open in book** jumps to the quote in its book, and **Next quote** shows another highlight right away (it stays on Home for the rest of the day).

### Updates
- **Check for updates can install the new version.** In **Settings → About → Check for updates**, when a newer release is out Aleph asks **Install it now?**. It downloads it, checks it is complete and genuine, and swaps it in; then **Restart now**. Your settings, library and sync data are not touched, and if anything goes wrong nothing is changed. (This works from 1.5.1 on, so this update still has to be installed by hand.)

### BookOrbit sync
- **Only sync when Wi-Fi is on** (Settings → Library → BookOrbit sync), on by default: with Wi-Fi off, waking the e-reader or opening a book no longer opens the Wi-Fi prompt. **Sync now** still asks for Wi-Fi.

## Changes
- **The Booksheet widget** shows The Booksheet's headlines as before, but Book Marks reviews are now part of The Booksheet plugin itself (set them up there). Aleph's own copy of them is removed, and the files it kept are cleaned up.
- **Monthly challenge "Clear the Backlog"** now counts only a book you had set aside for 6 months or more and finished this month, as its name says.

## Fixes
- **Series missing for books never opened** ([#21](https://github.com/lara-2-ko/aleph.koplugin/issues/21)): books added with Calibre whose series is stored the newer EPUB 3 way now show in Series with their number, opened or not. They come back by themselves on the next library scan, and the scan no longer reads every changed book again each time.
- **"Read 3 h ago" right after closing a book** ([#19](https://github.com/lara-2-ko/aleph.koplugin/issues/19)): times were hours off on e-readers set to a time zone other than UTC.
- **Colour swatches in night mode** on colour screens ([#20](https://github.com/lara-2-ko/aleph.koplugin/issues/20)): highlight colours, the colour wheel and Bookmarks now show their real colours instead of the opposite ones (yellow no longer looks blue).
- **Transparent PNGs** in the Picture widget let Home show through, instead of a black background.
- **No more freeze after changing a book's style or font**: while KOReader re-renders the book (the loading icon), Aleph waits, says "Wait a moment: the book is still updating", and holds its background work until the book is back.
- **Goodreads**: changes go through even when one Goodreads page asks for a robot check, instead of a sign-in error right after updating the cookie.
- Panels that get smaller (for example "Receive Goodreads cookie" once the cookie arrives) no longer leave bits of their old edges on screen.

## Goodreads cookie extension
Unchanged (1.1.0). If you don't have it yet, download it from the files below this release:
- **Chrome, Edge, Brave, Vivaldi:** download `aleph-goodreads-cookie-1.1.0-chrome.zip` and unzip it somewhere it can stay. Open `chrome://extensions`, turn on **Developer mode**, click **Load unpacked** and choose the unzipped folder.
- **Firefox (140 or newer):** download `aleph-goodreads-cookie-1.1.0.xpi` (signed by Mozilla) and drag it onto a Firefox window, then click **Add**.

More in [Goodreads cookie extension](https://github.com/lara-2-ko/aleph.koplugin/wiki/Goodreads-Cookie-Extension).

## Notes
- Install by replacing the `aleph.koplugin` folder (see [Updating](https://github.com/lara-2-ko/aleph.koplugin/wiki/Updating)); your settings and layouts are kept. From now on, **Check for updates** can do it for you.
- Tested on Kindle Paperwhite and Colorsoft with KOReader 2026.07.1. **Not compatible with zenOS or Simple UI**.
- Aleph is free. If you want to say thanks: [buy me a coffee](https://buymeacoffee.com/lara.2.ko).

## Thanks
- @N9TailedFOX for the missing series ([#21](https://github.com/lara-2-ko/aleph.koplugin/issues/21)).
- @Milor123 for the night-mode colours, and the patch that showed the way ([#20](https://github.com/lara-2-ko/aleph.koplugin/issues/20)).
- @mdmvnts for the "3 h ago" times ([#19](https://github.com/lara-2-ko/aleph.koplugin/issues/19)).
- The readers on Reddit who asked for a separate Comics list and for Highlight of the day to open the book, and the readers who asked for Wi-Fi-only BookOrbit sync and transparent pictures.

# v1.5.0 · 2026-12-13

# Aleph 1.5.0

Everything that changed since 1.4.2. Install by replacing the `aleph.koplugin` folder (see [Updating](https://github.com/lara-2-ko/aleph.koplugin/wiki/Updating)); your settings and layouts are kept.

## New

### Sync and libraries
- **Sync over WebDAV.** Aleph's own sync (statistics, goals, highlights, places) now works with a WebDAV server as well as Dropbox: Koofr, Nextcloud, a NAS and others. **Tools → Aleph sync (Dropbox, WebDAV) → Connect WebDAV**: the address, your user name and password, and a folder. Aleph asks before it ever sends a password over an unencrypted connection. See [WebDAV sync and library](https://github.com/lara-2-ko/aleph.koplugin/wiki/WebDAV).
- **A WebDAV folder as a library.** **Settings → Library → WebDAV library** shows the books in a WebDAV folder (and its subfolders, including a Calibre library uploaded as it is) next to This device and Calibre-Web in **Sort and filter**. Covers come from the folder or from inside the books. Tap a book to download and open it.
- **Connect Dropbox from your phone.** No more Dropbox apps, commands or codes typed into files: **Tools → Aleph sync → Connect Dropbox** shows a QR code; scan it with your phone, allow Aleph in Dropbox, and paste the code it gives you. Aleph uses its own folder in Dropbox (Apps → Aleph for KOReader), and **Disconnect Dropbox** signs it out. See [Connect Dropbox](https://github.com/lara-2-ko/aleph.koplugin/wiki/Connect-Dropbox).
- **Your Kindle's own books in the Library** (with kindle.koplugin installed): the books bought on Amazon show as a library source called Kindle. Hold one to select it, then add it to a collection or **Remove from this Kindle**. Opening a Kindle book shows its cover, title and author while it is prepared.
- **BookOrbit sync.** If you use a BookOrbit server, **Settings → Library → BookOrbit sync** sends your place, reading status and stars to it, as BookOrbit's own plugin does. It checks the server's certificate; for a home server with its own certificate, Aleph asks first.
- **Calibre's content server** works with its default sign-in, and its covers are sharp.
- **Covers from KOReader's Cover browser**: when it is on, Home uses the covers it already made.

### Home
- **Move widgets freely.** Turn on **Settings → Home → Move widgets freely**: in **Customize Home**, a widget's bar then has one **Move** button, whose arrows move it to any spot on the page, and **Page** to any page. Your layout from before is kept, so **Pages → Undo free placement** always takes you back, and **Let all widgets flow** puts them back in order. With the setting off, **Earlier** and **Later** move widgets as in BookOrbit.
- **Width and height for each widget**: − and + steppers when editing Home, instead of S/M/L (**Settings → Home → Standard widget sizes** brings S/M/L back).
- **Up to eight Home pages**: Customize Home → Pages → **Add a page**, and **Page** on a widget lists every page.
- **New widgets:**
  - **Picture**: any PNG or JPG from your e-reader, filling the tile or shown whole.
  - **Battery**: time left, use since the last charge, a log with sleep, Wi-Fi, Bluetooth and games, and a details page. See [Battery widget](https://github.com/lara-2-ko/aleph.koplugin/wiki/Battery-Widget).
  - **The Booksheet**: the headlines of The Booksheet's paper of book news (with the booksheet plugin), and optionally the reviews of Book Marks. Asked for in [#12](https://github.com/lara-2-ko/aleph.koplugin/issues/12).
- **Highlight of the day colours** (Settings → Home): choose which colours of highlights it picks from.

### Library and books
- **Hide a book**: on a book's page, **… → Hide from library and Home**. It leaves the library, searches, shelves and widgets, but still counts for your goal and statistics. **Menu → Hidden books** lists them, to show one again.
- **Reading goal page**: tap the yearly goal to see every book it counts this year, add one by hand, leave one out, or leave whole folders out. Books finished on your other e-reader show too.
- **Year in books**: from the Reading goal page, your year on a few pages: books and pages read, shortest and longest book, ratings, highlights, time spent reading, busiest month, first and latest book, most read author (with their portrait when Author portraits is on), books read again. With covers.
- A book's page: change the day you finished it, see its rereads, and **Reread** right after **Finished**. The stars answer the first tap.
- Series sorted without "The", "A" and their equivalents in other languages; **Back** keeps your place in Authors and Series.
- **Find duplicate books** finds copies that share a Calibre or Goodreads id.

### Reading
- **Colour names in Bookmarks** (Settings → Reader → Highlight menu → Colours): the names show under the colour circles, on by default on black-and-white screens, so you can tell which grey is which colour.
- Book margins show KOReader's stable page numbers; footnote pop-ups use KOReader's footnote font size.
- The page browser: slide along the slider.
- Aleph's menu items have their proper places in KOReader's menus: Aleph sync under Tools, clean-up tools under More tools.

## Fixes
- **Covers showing only a title** ([#17](https://github.com/lara-2-ko/aleph.koplugin/issues/17)): a book whose cover could not be made once is now looked at again, up to three times on different days, and a failed batch is made again one book at a time.
- **Sync** is much steadier: books with the same Calibre or Goodreads id but different files are no longer mixed up, a book's details are checked against its file before they are used, and books held back are read again first. With KOReader 2026.07, no book's details could be read; that is fixed. **Fix wrongly updated books** also finds the files sync finds.
- **Reading goal**: a book no longer counts twice, or shows "Not on this device" while it is there.
- No freeze after closing a Kindle library book, nor with the Cover browser on; Goodreads' "Mark it Currently reading?" no longer closes on a stray tap; Goodreads finished days are sent again (Goodreads changed its review page).
- Calibre-Web: a dropped connection says so, instead of "answered with an error"; the catalogue retries are spaced out.
- X-Ray: a name's page never runs past the sheet. Continue reading keeps its cover with long labels.

## Speed, memory and battery
- Home's covers in Discover show a few seconds after Home, not a minute.
- Nothing ticks while the e-reader sleeps; Home stops checking memory while a book covers it; background jobs are looked at less often, and only a few run at once.
- Memory is tidied before background work starts and while reading, so there are no long freezes on low-memory devices (one three-minute freeze is gone).
- Big Calibre-Web libraries (thousands of books) open quickly, with less memory.

## Security
- The Goodreads cookie extension now encrypts the cookie on your network with the four-digit code. **Aleph refuses the old extension 1.0.x**: update it to 1.1.0 (below).
- Connect Dropbox asks you to confirm the account, and BookOrbit sync checks the server's certificate.

## Goodreads cookie extension 1.1.0
Needed to sign in to Goodreads from Aleph. Download it from the files below this release.
- **Chrome, Edge, Brave, Vivaldi:** download `aleph-goodreads-cookie-1.1.0-chrome.zip` and unzip it somewhere it can stay. Open `chrome://extensions`, turn on **Developer mode**, click **Load unpacked** and choose the unzipped folder. If you had 1.0.x, remove it first.
- **Firefox (140 or newer):** download `aleph-goodreads-cookie-1.1.0.xpi` (signed by Mozilla) and drag it onto a Firefox window, then click **Add**.

More in [Goodreads cookie extension](https://github.com/lara-2-ko/aleph.koplugin/wiki/Goodreads-Cookie-Extension).

## Notes

- Install by replacing the `aleph.koplugin` folder (see [Updating](https://github.com/lara-2-ko/aleph.koplugin/wiki/Updating)); your settings and layouts are kept.
- Tested on Kindle Paperwhite and Colorsoft with KOReader 2026.07.1. **Not compatible with zenOS or Simple UI**.
- Aleph is free. If you want to say thanks: [buy me a coffee](https://buymeacoffee.com/lara.2.ko).

## Thanks
- **@mdgalati** for the Battery widget and its code ([#14](https://github.com/lara-2-ko/aleph.koplugin/issues/14)), the idea of free widget placement and sizes ([#15](https://github.com/lara-2-ko/aleph.koplugin/issues/15)) and the Reading goal page ([#16](https://github.com/lara-2-ko/aleph.koplugin/issues/16)). Thank you!
- @alexdolina for asking for The Booksheet widget ([#12](https://github.com/lara-2-ko/aleph.koplugin/issues/12)).
- @ahndks for reporting the covers in [#17](https://github.com/lara-2-ko/aleph.koplugin/issues/17), and the readers on GitHub and Reddit who asked for WebDAV, the Kindle library and the Picture widget.

# v1.4.2 · 2026-12-07

# Aleph 1.4.2

## New

- **Highlights:** selecting text now opens a menu like the one you get when you tap a highlight. On colour screens, your highlight colours are at the top: tap one to highlight in that colour, and the new highlight's menu opens so you can change its style. Below them: **Highlight**, **Style** (every style and colour), the buttons you chose in **Settings › Reader › Highlight menu**, and **More** for KOReader's full list. Thanks to [ali](https://www.reddit.com/user/arscyj33/) over on Reddit who asked how to pick colours.
- **Library (since 1.4.1):** with **Author A–Z** (and **Last name**), the books of a series stay together under their author, in volume order. The idea came from @kuntirkuntiretto in [#7](https://github.com/lara-2-ko/aleph.koplugin/issues/7#issuecomment-7390660948). Thank you!

## Downloads

- **aleph.koplugin.zip**: the plugin. Unzip it into KOReader's `plugins` folder (it contains the `aleph.koplugin` folder).
- **aleph-goodreads-cookie-1.0.4-chrome.zip**: a small browser extension for Chrome, Edge, Brave and Vivaldi. It sends your goodreads.com sign-in from your computer to Aleph on your e-reader, to sign in to Goodreads. See [Goodreads cookie extension](https://github.com/lara-2-ko/aleph.koplugin/wiki/Goodreads-Cookie-Extension).
- **Firefox version of the extension** (zip or `.xpi`): the same, for Firefox 140 or newer.
- **aleph-wallpapers.zip**: seven seasonal wallpapers made for Aleph at the Kindle Colorsoft's size. Copy them to an `images` folder on your e-reader. See [Wallpaper](https://github.com/lara-2-ko/aleph.koplugin/wiki/Wallpaper).

## Notes

- Install by replacing the `aleph.koplugin` folder (see [Updating](https://github.com/lara-2-ko/aleph.koplugin/wiki/Updating)); your settings and layouts are kept.
- Tested on Kindle Paperwhite and Colorsoft with KOReader 2026.07.1. **Not compatible with zenOS or Simple UI**.
- Aleph is free. If you want to say thanks: [buy me a coffee](https://buymeacoffee.com/lara.2.ko).

# v1.4.0 · 2026-12-06

# Aleph 1.4.0

The first release since 1.3.0. Aleph now reaches beyond the e-reader: your Calibre-Web library, a Dropbox sync of its own, and a lot more on the book pages.

## New

- **Calibre-Web in the Library.** Set your server in Settings → Library → Calibre-Web and the Library gets a **This device / Calibre-Web** switch. Browse with covers, sort (title, author, series, added, read, progress), filter (status, genre, format, language, pages, release year), search, see which books you already have, and open a book's page with description, genres, similar books and more by the author. **Download** one book, or hold and tap to **download up to 50 at once**. When Calibre changed a book you have, **Update** (or **Update all**) replaces it and keeps your place, highlights and notes. A Calibre-Web widget for Home.
- **BookOrbit as the library (experimental).** The same screen can browse and download from a BookOrbit server. It has not been tried against a real BookOrbit server yet; please report what you find.
- **Aleph sync through Dropbox** now also brings your **reading statistics, goals, highlights and notes**, with a **Sync status** screen (and widget) that says what last synced, what worked and what is waiting. Two copies of the same book are recognised by their Calibre or Goodreads ID, and positions sync wherever the text is the same.
- **Book pages:** **Book N** and **Next: Book N** for a series, the time left and the day you would finish, and two new statuses, **Rereading** and **Skimmed**.
- **Widget colours:** a colour picked in Customize Home now shows with Home's colours on Accents too: on the widget's bars, dots and icon, and Continue reading, the clocks and the moon take its dark shade instead of turning black (#6). Tinted still washes the whole tile.
- **Home:** a **Pages** panel in Customize Home (go to, reorder, rename, reset), and new widgets.
- **Library:** **Show series in the library** (a book of a series shows its number and series name, like "3. Series name"; asked for in #7), **Titles under covers** for the grid, and choosing several books to act on.
- **X-Ray:** the previous book's names when you read a series.
- **Reader:** a configurable highlight menu (colours and buttons), a configurable Controls tab, a "New button" picker.
- **Check for updates** in Settings → About, and a **Check secure connections** test.
- **Russian** translation (#10, thanks to alimanew777 for asking).

## Downloads

- **aleph.koplugin.zip**: the plugin. Unzip it into KOReader's `plugins` folder (it contains the `aleph.koplugin` folder).
- **aleph-goodreads-cookie-1.0.4-chrome.zip**: a small browser extension for Chrome, Edge, Brave and Vivaldi. It sends your goodreads.com sign-in from your computer to Aleph on your e-reader, to sign in to Goodreads. See [Goodreads cookie extension](https://github.com/lara-2-ko/aleph.koplugin/wiki/Goodreads-Cookie-Extension).
- **Firefox version of the extension** (zip or `.xpi`): the same, for Firefox 140 or newer.
- **aleph-wallpapers.zip**: seven seasonal wallpapers made for Aleph at the Kindle Colorsoft's size. Copy them to an `images` folder on your e-reader. See [Wallpaper](https://github.com/lara-2-ko/aleph.koplugin/wiki/Wallpaper).

## Notes

- Install by replacing the `aleph.koplugin` folder (see [Updating](https://github.com/lara-2-ko/aleph.koplugin/wiki/Updating)); your settings and layouts are kept.
- Tested on Kindle Paperwhite and Colorsoft with KOReader 2026.07.1.
- Aleph is free. If you want to say thanks: [buy me a coffee](https://buymeacoffee.com/lara.2.ko).

# v1.3.0 · 2026-11-20

## Aleph 1.3.0

**Goodreads is built in, fourteen new widgets, a richer X-Ray, Collections from Calibre, French and Italian, and a lighter Aleph on low-memory devices.**

Download **aleph.koplugin.zip** below and follow the [Updating guide](https://github.com/lara-2-ko/aleph.koplugin/wiki/Updating): delete the old `aleph.koplugin` folder, copy the new one in its place, restart KOReader. Your settings, Home layouts, pins and library are kept.

### Goodreads, built in
- Aleph keeps Goodreads up to date itself: **Currently reading** when you start a book, your **progress**, **Read** with the day you finished and your stars, and status changes from a book's page, Home or KOReader. All in the background, so reading never waits.
- **A book is never marked Read twice.** Aleph asks Goodreads first every time.
- **Offline?** Changes wait and are sent later. **Waiting to send** shows them.
- **You no longer need the Goodreads plugin by advokatb.** If it is still on, Aleph offers to turn it off. Your sign-in, settings and book links carry over.
- The sign-in row now says **Signed in** or **Not signed in**.

### New widgets
- **Goals** (with rings on a large tile), **Daily goal**, **Weekly goal**, **Monthly goal**
- **Reading DNA**, **Monthly challenge**, **Reading rhythm**, **Year projection**, **Diversity score** (after BookOrbit's)
- **Reading bingo**: a card of 12 or 24 reading challenges, filled as you finish books
- **Weather**, from Open-Meteo, only when Wi-Fi is already on
- **Hours read**: all your hours read, since when, this year and how many books
- **Time read**: this year's hours month by month, and **Books and pages**: books finished and pages read each month (after the Reading Log plugin's charts)
- Every widget in its own colour on colour screens, and **you can choose any widget's colour**: Customize Home → select it → **Colour** (eleven colours, or its own)

### X-Ray
- A name's card shows **where it comes up** (chapter by chapter, first seen, most mentions, latest) and **who it is often with**.
- **Detailed descriptions** (optional, with AI): main characters in three or four sentences.

### Library
- **Collections from Calibre:** a `#collections` column in Calibre puts your books in KOReader collections.
- **Rename and delete collections:** hold one in the collection list.
- **Sort Reading by progress**, most or least read first.
- **Tap an author** on a book's page to see their books.

### Home and reading
- **Font for Home** and its own **font and size for the top menu**.
- **Home's text stays readable over any wallpaper:** Auto, Dark or Light, with an Outline option. The picture picker opens in your e-reader's `images` folder.
- **A way back after any jump:** after the contents, Go to page, a link, a bookmark or a pin, "Go to most recent page" takes you back.
- **Finish forecast** uses a new book's real pace.
- **Hold Wi-Fi** in the top menu for the networks in range; the **Bluetooth switch** works with the Kobo plugin.
- Aleph's pages follow the screen when it turns.
- **Goal pace** says both what is left and how far you are from pace ("10 to go · 8 behind pace"). **Rename a Home page** from Customize Home → Pages, and empty pages are skipped. Customize Home's bar fits at large interface sizes. (#5, thanks @N9TailedFOX)

### Languages
- **French** and **Italian**. Portuguese and Spanish checked and corrected.

### Lighter and steadier
- Background work (weather, collections, Goodreads, covers) waits when memory is low, and Home frees memory when it runs low.
- A timer that piled up while reading is fixed.
- A tap on a text field always brings the keyboard up.
- `crash.log` now records memory use and background jobs, to help with any report.

Full list of changes: [MODIFICATIONS.md](https://github.com/lara-2-ko/aleph.koplugin/blob/main/MODIFICATIONS.md). Screenshots: [wiki](https://github.com/lara-2-ko/aleph.koplugin/wiki/Screenshots).

**Also attached:** `aleph-wallpapers.zip` (seven seasonal wallpapers, now at the Kindle Colorsoft's size, with Three Kings and St Patrick's Day new) and the optional Goodreads cookie browser extension, unchanged (1.0.4): `aleph-goodreads-cookie-1.0.4-chrome.zip` for Chrome, Edge and Brave, and for Firefox the signed `.xpi` (drag it onto a Firefox window to install) or `aleph-goodreads-cookie-1.0.4-firefox.zip`. See [Goodreads Cookie Extension](https://github.com/lara-2-ko/aleph.koplugin/wiki/Goodreads-Cookie-Extension).

Tested with KOReader 2026.07.1 on Kindle Paperwhite and Kindle Colorsoft. Not compatible with Zen UI (ZenOS) or Simple UI.
