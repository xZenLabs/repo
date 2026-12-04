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

# v2.4.0 · 2026-11-21

## What's new

## Action center
A new first tab in KOReader's menu, available on Home and inside books. It is off by default: turn it on in **Settings > Actions > Action center**.

- **The book you're reading**: cover, title, author, progress and pages, with a pill showing the minutes left in the chapter. A round button next to it opens that book's Book details.
- **Your actions as round buttons**: icon-only circles in one row, next to the Library button (at the start on Home). If they don't all fit, a chevron appears and you can swipe the row, like the chips of Home.
- **Recent books**: swipe on the bottom part to get a second page with your recent books (without the one you're reading). Tap one to open it.
- **Hide / Show**: a button next to the book card hides KOReader's other menu tabs and brings them back when you tap it again. It works without restarting KOReader, and turning the Action center off brings the tabs back too.

### Manage your actions from Settings
**Settings > Actions** is now the one place where actions live. Make a new action (a KOReader action or a plugin, plus a name and an icon) and rename it, change its icon, change what it runs or delete it later. Each action can then be used in:
- **Home (Chip)**: the Actions chip of Home.
- **Action center**: the new first tab of KOReader's menu.

You can toggle any action on or off in each of the two places independently. In the Action center you can also choose where each action shows: **Show in Home** and **Show in documents** (inside the reader).

## New "Statistics" tab in Book details
A third tab next to Synopsis and Details, with the reading numbers of that one book:
- **Time read, Pages read and Reading days**, plus an estimated **Time left** when it can be worked out.
- **Last 7 days**: soft bars with today in black. Tap a day to see its minutes, tap again to go back to the week.
- Under the bars: **Daily average** and **Per page** (time per page).
- **First read** and **Last read** on one line, when there is room.
- Books with no statistics yet show a short message instead.

### Multiple "Top of Home" views
In **Settings > Home > Top of Home** you can now turn on more than one view (Recent books, Current book, Literary clock) and put them in the order you want. The first one is the default. On Home, swipe left or right over the top area to move between them. In Recent books, the swipe scrolls the covers first and then moves on to the next view.

## Fixes

### Plugin actions now show their on/off state
- FileBrowser, FileBrowser Plus, ZenFM and Tailscale actions now turn black when they are on, in the Actions chip, the Action center and the menu tab. Before, only Wi-Fi, night mode, the frontlight and the G-sensor did.

### "Minutes left in chapter"
in action center and top of home (current book), should always be correct.

## Performance and memory fixes for low-RAM devices
Fixes KiKome getting slower and slower on devices with little RAM (reported on a basic Kindle). Big books could take 20 to 40 seconds to open after a few books had been opened, and quitting KOReader took longer than usual.

- **Adaptive memory (new `kobold/data/memory.lua`).** KiKome reads the free RAM and sizes its cover cache accordingly, using less when memory is short.
- **When a book is about to open**, the cover cache is cut down and Lua's garbage is collected, so the book finds as much free memory as possible.
- **Shortly after the book is open**, if memory is still short, the KiKome screen parked under the book is released. It is rebuilt when the book is closed.
- **When you leave a book**, the cover cache gets its normal budget back.
- **Instant exit from books** (hot parking) is skipped automatically when memory is critical, so the book is fully closed and the next one starts with free memory.
- **Warm-up of other screens** is skipped when memory is short.
- **Home clock** no longer wakes up every minute while a book is open. It resumes when Home is painted again.


feedbacks are welcomed 


## Installation
1. Download `KiKomeScrubber.koplugin.zip` from the **Assets** section below (not "Source code").
2. Unzip it and copy the `KiKomeScrubber.koplugin` folder into `koreader/plugins/`.
3. Restart KOReader.

To update, use **Check for updates** in KiKome's Settings, or replace the folder. To uninstall, delete it.

# v2.3.0 · 2026-11-15

## What's new

### Actions (new Home chip)
The biggest addition in this release. **Actions** is a new chip in Home that lets you build your own shortcuts. Each shortcut is a tile with a name and an icon of your choice, and one tap runs it. It is off by default: turn it on under Settings > Shelves.

A tile can run either of two things:
- **A KOReader action.** These are the same actions gestures and profiles can run, including the ones other plugins register (toggle night mode, open the file search, and so on).
- **A plugin.** Any entry a plugin puts in KOReader's main menu, so you can open a plugin's screen straight from Home.
**Creating an action:** tap the "+" tile at the end of the chip, then:
1. Choose whether it runs a KOReader action or a plugin, and pick which one from the list.
2. Give it a name (it starts with the name of what it runs).
3. Choose an icon, or skip it to use the default one. You can use KiKome's own icons or any SVG/PNG file from your device.
**Managing actions:** hold a tile to rename it, change its icon, change what it runs, move it earlier or later, or delete it. Deleting a tile only removes the shortcut; what it ran is not touched.
**Hiding the "+" tile:** once your actions are set, you can hide the "+" tile from the More menu of Home. While it is hidden, an "Add an action" row in the same menu replaces it.
Your actions are stored in KOReader's settings, so they survive plugin updates.

### Home
- **Current book view:** Home can now show a single "Current book" card instead of the recent books row. It shows the cover, title, author, reading progress and quick action buttons, which take a pale tint from the book's cover color.
- **Literary clock (only English):** A third option under Settings > Home > Top of Home. It shows a quote from a book mentioning the current time—with the time phrase highlighted—along with the book's title and author on a soft grey card that updates every minute. Below the card sit quick action buttons to open your current book, its annotations, or its edit screen, tinted from the book's cover color. 

- **Hold menu on folders and collections:** Long-pressing a folder or a collection in Home now opens the same options menu you get in Library (open, rename, add, remove and more). Before, this only worked in Library.
- **Selection mode on Home:** Everything about selection mode now works in Home too: Select from the hold menu or from More, the Selection menu (Copy, Move, Select all, Delete), Add to collection, and Move to folder.

### Collections
- **New "Uncollected" collection:** An automatic list of every book that isn't in any collection. A book leaves it by itself as soon as you add it to one, so it works as an inbox of books still to organize. It has options of its own:
  - **Add to collections:** hold a book and add it to one or several collections right away, without going through Select.
  - **Select:** pick several books and add them all to collections in one step, with "Select all" available.
  - **Disable collection:** hold the collection itself to turn it off. A short guide tells you how to bring it back.
- **Optional:** It can be switched on or off at any time under Settings > Shelves > Collections (Home) or Settings > Library options > Tabs > Collections (Library), in "Show in Collections".

### Annotations
- **Colored highlights:** Quotes in the Annotations list now sit on a soft pill in the same hue as the highlight, in a lighter shade.
- **Color names:** The line with the chapter and page now also names the color (e.g. `Chapter 3 · Page 45 · Yellow`). This helps on e-ink screens that can't show color. It applies to highlights, underlines and strikethroughs.

### Settings
- **Font choice:** You can now choose between the primary and the secondary font.

### Fixes
- **More room for shelves on smaller screens:** Tightened the vertical spacing at the top of Home so the shelves below get more room on smaller e-readers.
- **Back gesture:** Back now steps back one level (closing menus, leaving selection mode) instead of dropping you out of the plugin.
- **Exit confirmation:** KiKome now asks for confirmation before you leave it.
- Technical improvements on the stable pages options.

## Installation
1. Download `KiKomeScrubber.koplugin.zip` from the **Assets** section below (not "Source code").
2. Unzip it and copy the `KiKomeScrubber.koplugin` folder into `koreader/plugins/`.
3. Restart KOReader.

To update, use **Check for updates** in KiKome's Settings, or replace the folder. To uninstall, delete it.
