# v3.1.0 · 2026-12-25

# What's new

## Settings
- **Custom layouts:** choose rows and columns for Grid and List, or leave them automatic. A live preview shows the result before you confirm. Landscape stays automatic.

- **New option (double tap to open a book)– tap to select:** when enabled, one tap selects a book and a second tap opens it.

- **New search:** tap the magnifier next to the **X**, at the top of any Settings page, to find KiKome or KOReader settings. Each result shows where it is, and tapping it takes you there.
- **Search filters:** tap **Filter** on the results screen to show only KiKome, KOReader or one KOReader tab. **New search** is at the top right of that menu.

- **+ button:** at the top right of pages with an "add" row, such as collections or actions, so you don't have to scroll down.

- **KOReader Settings first:** it's the first row when you open Settings from the Action center.

- **Cleaner look:** a thin line separates sections, and rows turn black when pressed.

## Action center
- **Hide menu** now removes all KOReader tabs. **Show** brings them back, and your choice is remembered.
- **With the menu hidden:**
  - Battery and your custom clock at the top left.
  - Page selector at the top right.
  - A wider close chevron at the bottom center.
- **Better spacing and alignment**, with the menu shown or hidden.

## Library
- **Better covers:** Grid and List layouts fit the screen better.
- **Cleaner buttons:** the folder back button and **Add collection** no longer have a gray background.

## Menus
- Rows in the **More** and gesture menus turn gray when pressed, so you can see your tap registered.

## Installation
1. Download `KiKomeScrubber.koplugin.zip` from the **Assets** section below (not "Source code").
2. Unzip it and copy the `KiKomeScrubber.koplugin` folder into `koreader/plugins/`.
3. Restart KOReader.

To update, use **Check for updates** in KiKome's Settings, or replace the folder. To uninstall, delete it.

# v3.0.0 · 2026-12-13

# KiKome 3.0: What's New.

Added a full **statistics panel** and a rebuilt **Action center**. Statistics show how you read: weekly, monthly, yearly and all-time views, plus your reading goals. The Action center now has a page for quick settings, your current book and your recent books, and the Action manager lets you chain several actions or pick one from a menu. This release also brings new  Daily goal view, and more options for books in Library.

## Statistics

KiKome now has a full statistics panel. Open it by tapping the **time in the status bar** or from the **More** button.

The panel is split into tabs:

- **Weekly**: your reading for the current week.
- **Month**: a summary of the month.
- **Year**: an overview of the year.
- **All time**: the total of everything you have read.
- **Goals**: your reading goals and your progress toward them.

## Action center overhaul

The Action center is built around pages. Swipe left or right, or tap the lines at the bottom, to switch between them.

- **Quick Settings**: the default buttons (Wi-Fi, dark mode and the brightness bar) are at the top. Below them are your own quick actions, which you choose in the Action manager.
- **Current book**: the book you are reading right now.
- **Recent books**: the books you opened most recently.

The Action center now has its own entry in **Settings**. There you can enable or disable each page separately and reorder them however you like.

## Action manager

- You can now choose **more than two actions** in a single entry.
- You decide whether the actions run **one after another** or whether a **menu** opens with all the actions so you can pick which one to run.
- **Your actions** has a new setting: **Run the action** or **Show a menu**.

## Gestures

KiKome now adds its own actions to KOReader's **Taps and gestures** (and to profiles), so you can assign them to any gesture you like:

- **KiKome: Home**
- **KiKome: Library**
- **KiKome: Book Details** (inside a book, opens the details of the open book)
- **KiKome: Settings**
- **KiKome: Statistics**

## Home

- Redesigned top of home: several layouts were simplified and improved.
- New top of home: **Daily goal**.

## Library and books

- New buttons when you **long-press a book**:
  - **Annotations**
  - **Collection**: add or remove the book from one or more collections.
- Library has a new line below the tabs showing the **number of books** and the **active filter**.
- Book statistics now include a new data point: **time left to finish the book**.

## Installation
1. Download `KiKomeScrubber.koplugin.zip` from the **Assets** section below (not "Source code").
2. Unzip it and copy the `KiKomeScrubber.koplugin` folder into `koreader/plugins/`.
3. Restart KOReader.

To update, use **Check for updates** in KiKome's Settings, or replace the folder. To uninstall, delete it.

# v2.7.0 · 2026-12-04

# What's New:

## Summary

This update brings scroll-style paging with a redesigned scrollbar to Home and Library, a Kindle-style Library list a redesign recent books's top of home, a new Top of Home pager, a reworked Actions Manager with a new KOReader menu action type, KOReader's own settings inside KiKome, and several fixes.

---

## Home

- Recent books redesigned in Kindle style, with a **Your Books ›** header that opens Library. The cover row runs edge to edge and shows part of the previous book when scrolled.
- **Top of Home – pager:** now inside Top of Home (top right), shown only when more than one mode is active, with `‹ ›` chevrons. Tap the left half for the previous mode and the right half for the next. 


## Library

- **List view (Kindle-style Layout):** rows show series (`Series · 3`), bold title, author, reading state, and a right column with the `…` menu, file type and size. Light grey dividers between rows.
- **Filters:** a round X button clears all filters at once, and a new **Clear all** button in the Sort & Filter sheet clears every sort and filter, in Library and Home.
- **Files:** now supports Status, Type, Language, Sort and A-Z / Z-A. 
- **Collections, series, authors and genres:** the adjust sheet now includes Sort and A-Z / Z-A. Collections default to title A-Z, like Home.
- **Group header:** inside a group, the tabs are replaced by a back button and the group name.
- **Hold menu:** folders and collections show the list-view folder card, and folders show their first book's cover.

## Scrollbar and paging

- Home and the Library grid now use the same scrollbar as the Library list, always visible like on Kindle. The grid is a bit narrower to make room, with the same number of covers per row.
- Swipe up for the next page and down for the previous one, in grids too. Swiping left or right no longer changes page.

## Actions

- "Your actions" is now **Actions Manager**, with **Your Actions** and **Show in** (Home chip, Action center).
- KOReader actions are picked by category using KOReader's own names. You can pick several at once and run them as a menu or in sequence.
- **New action type, KOReader menu:** browse KOReader's menus and pick a single setting or a whole menu. Settings run directly (switches toggle, radio options get selected), and menus open natively.

## Settings

- **KOReader Settings:** all of KOReader's menus inside KiKome's own pages, split into Library and Book when a book is open. Long-press a row to set it as default or see its help, and Menu search works.
- **Reordering:** rows now have a grip on the left. Hold and drag to reorder instead of using arrows.

## Fixes

- The "Closing" pill no longer appears when rotating the screen in an EPUB opened from KiKome, and it closes on its own if it gets stuck after a reload.
- The white backing behind the navbar mini cover now follows its rounded corners.

## Translations

- Added Spanish and Portuguese (BR) strings.

## Installation
1. Download `KiKomeScrubber.koplugin.zip` from the **Assets** section below (not "Source code").
2. Unzip it and copy the `KiKomeScrubber.koplugin` folder into `koreader/plugins/`.
3. Restart KOReader.

To update, use **Check for updates** in KiKome's Settings, or replace the folder. To uninstall, delete it.

# v2.6.0 · 2026-11-29

## v2.6 — What's New

### Added

- **New press-and-hold / More menu** — Holding a book, a folder, or a collection, or tapping More, now opens a bottom sheet with a darkened background behind it, echoing how Google Play Books does it. A handle sits on top, and a header shows exactly what you're opening — a book's cover, title and author; a folder's or collection's cover and item count — right above the list of actions. Dismiss it with a swipe down, a tap outside, or Back.
- That same darkened background now also sits behind Book details and every other sheet in the app, tying the whole look together.
- **Library folders and collections, redesigned**:
  - **Files** and **Collections** get a Kindle-style card — name on top, the first book's cover below, and a pill showing the folder/collection icon with its item count.
  - **Authors**, **Series**, and **Genres** trade their single icon for a 3-cover mosaic — one big cover beside two stacked ones.
- **Home's folders** now show their stack of covers bigger and bolder: the second one peeks out behind the first, and in list view they're cut off right at the row's edge for a punchier look.
- **Landscape mode, reworked across the app** — Book details makes better use of the width (more room for its body, a two-column Details tab, a side-by-side Statistics tab), and both Home's and Library's book lists now show two columns instead of stacking everything in one.

### Improved

- The "To be read" collection is now recognized — and created automatically when needed — in more languages, instead of only working if it already existed.
- Faster Statistics loading for books KOReader already has totals for.

## Installation
1. Download `KiKomeScrubber.koplugin.zip` from the **Assets** section below (not "Source code").
2. Unzip it and copy the `KiKomeScrubber.koplugin` folder into `koreader/plugins/`.
3. Restart KOReader.

To update, use **Check for updates** in KiKome's Settings, or replace the folder. To uninstall, delete it.

# v2.5.0 · 2026-11-26

## Summary

Active filters show as pills in Library, there is a new Type filter (books, documents or graphic novels), more file formats appear (Markdown and zip comics), covers without a picture look better, corners are smoother and now work in night mode, and there are a few small visual improvements.

## Filters

- Library: Active filters (type, status and language, in that order) show as black pills between the tabs and the books. Tapping a pill removes that filter. While pills are showing, the buttons that used to sit there (like Add collection) move into the More menu.

- New Type filter, available in Library, Home and the collection book picker. It groups files by format:
  + Books: epub, kepub, mobi, azw, azw3, fb2, prc, pdb,  chm
  + Graphic novels: cbz, cbr, zip
  + Documents: pdf, djvu, xps, oxps, md, txt, rtf, doc, docx, htm, html, xhtml

## Formats

- The library scan now also picks up Markdown and other formats KOReader can open: md, doc, docx, xhtml, chm, pdb, prc, xps, oxps and kepub. Zip files that KOReader can open, like manga and manhwa made of images, now show up in Library as Graphic novels. A .fb2.zip takes its type from the format inside. Zips KOReader can't open are still hidden.

## Covers

- Books without a cover get a redesigned placeholder: a white plate with a black spine, a small format tag, the real title in bold (sized to fit), a short rule, and the author at the bottom. Small thumbnails get a simpler version. If drawing the placeholder fails, it falls back to a plain plate instead of crashing the plugin.
- Rounded corners are smoother, which is most noticeable on a Kindle. They also work in night mode, and covers are slightly less round when they are small.
- While a book opens, the "Opening" message on its cover is now a black bar along the bottom edge. It is as wide as the cover and its bottom corners match the cover's.

## Home and Action center

- Home in list mode now always fits at least three books. On a short screen the covers shrink and each title takes a single line.
- Action center: the Library icon is bigger and the row of actions takes less vertical space. The page indicator in the footer is now made of horizontal lines instead of dots. 
- Small visual improvements, such as the dots at the top of Home.

## Translations

- Spanish and Brazilian Portuguese translations are included for the new strings.
