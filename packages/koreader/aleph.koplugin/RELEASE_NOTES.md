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

# v1.2.7 · 2026-11-15

# Aleph 1.2.7

Kindle-style search, Aleph in Brazilian Portuguese and Spanish, Settings that fit at any interface size, ready-made wallpapers, and fixes for the issues you reported. Thank you, everyone who opened an issue!

📖 **How to use everything: [the Aleph wiki](https://github.com/lara-2-ko/aleph.koplugin/wiki)**

## Install or update

1. Download **aleph.koplugin.zip** below and extract it.
2. Copy the **aleph.koplugin** folder into KOReader's `plugins` folder, replacing the old one.
3. Restart KOReader.

Your settings, Home layouts, pins and library are kept. → [Installation guide](https://github.com/lara-2-ko/aleph.koplugin/wiki/Installation-Guide) · [Updating](https://github.com/lara-2-ko/aleph.koplugin/wiki/Updating)

> ⚠️ **Not compatible with ZenOS (Zen UI) or Simple UI.** Turn them off in Plugin management before using Aleph.

---

## 🐛 Fixed issues

- **Book margins could not be turned back on after turning them off** — [#3](https://github.com/lara-2-ko/aleph.koplugin/issues/3). Thanks to @tomdolhs, who also found the exact line. The same mistake was fixed in two other places:
  - **Ratings:** tapping a book's current star rating now clears it.
  - **Customize Home:** tapping the selected widget again now unselects it.
- **Settings could not be left at an interface size of 1.2× or more** — [#4](https://github.com/lara-2-ko/aleph.koplugin/issues/4). Thanks to @N9TailedFOX. The page was taller than the screen and its top, with the back arrow, went off screen. Now:
  - **Settings comes in pages:** every Settings page, the main list included, splits into pages when it doesn't fit, with arrows at the bottom.
  - **The back arrow stays visible:** on all of Aleph's full-screen pages, the header stays at the top whatever the size.
  - **Book margins** comes in pages too.

---

## ✨ New

### 🔍 Search like a Kindle
Every match in the book on one page, then a bar to go through them, and a way back to your page. → [Search](https://github.com/lara-2-ko/aleph.koplugin/wiki/Search)

- **The results page:** "46 results", with an **Annotations** tab (your highlights and notes with the words) and a **Text** tab (every match with the lines around it, the word in bold, its chapter and page).
- **The bar:** tap a result to open the book there with the word highlighted. A bar at the foot of the page shows **Page 34 · ‹ Result 1 of 46 › · ×**. Pages still turn as usual, and "Result 1 of 46" brings the list back.
- **Getting back:** when you finish away from where you were reading, **Go to most recent page** takes you back, and **Return to page 53** goes to the result again.
- **KOReader's own search box:** hold the search button on the results page for its options (capitals, whole words, patterns).
- **Turning it off:** Settings → Reader → **Search like a Kindle**.

### 🌎 Português (Brasil) and Español
Aleph follows KOReader's language (Settings → Language). Every screen is now translated into **Brazilian Portuguese** and **Spanish**, and dates use the right month and day names. Portuguese from Portugal and every kind of Spanish use these too. Anyone can add another language. → [Languages](https://github.com/lara-2-ko/aleph.koplugin/wiki/Languages)

### 🖼️ Wallpapers
Five seasonal wallpapers made for Aleph's Home: **Romantic Valentine, Summer Beach, Autumn Enchanted, Christmas Wonderland and Easter Garden**. Download **aleph-wallpapers.zip** below, or pick one from the [wallpapers folder](https://github.com/lara-2-ko/aleph.koplugin/tree/main/wallpapers). Then use Customize Home → **+ Add wallpaper**. → [Wallpaper](https://github.com/lara-2-ko/aleph.koplugin/wiki/Wallpaper#ready-made-wallpapers)

### 📖 Reader menu
- **Search** replaces the Contents button.
- **Table of contents:** tap the **Chapter** line (the chapter and its pages left) to open it.

### ✨ X-Ray Story
A chapter's summary now has one row of buttons, **‹ · The story · Go to chapter · ›**, to move to the summaries before and after it. A sideways swipe does the same. → [X-Ray](https://github.com/lara-2-ko/aleph.koplugin/wiki/X-Ray)

---

## Assets

| File | What it is |
|---|---|
| `aleph.koplugin.zip` | The plugin: extract it and copy the `aleph.koplugin` folder into KOReader's `plugins` |
| `aleph-wallpapers.zip` | The five wallpapers |
| `aleph-goodreads-cookie-1.0.4-chrome.zip` | Optional browser extension for the Goodreads plugin (Chrome, Edge, Brave) |
| `aleph-goodreads-cookie-1.0.4-firefox.zip` / `.xpi` | The same for Firefox (the .xpi is the signed one) |

Full change list: `MODIFICATIONS.md`.
