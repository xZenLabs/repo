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

# v2.2.0 · 2026-11-09

## What's new

### Metadata
- **Cover.** In *Edit > Metadata*, the Cover row opens a screen with three ways to change a book's cover:
  - **Search online**: Apple Books, Open Library, Amazon and Google Books.
  - **Search with other words**: for example a title in another language, or another author.
  - **Choose from this device**: a JPG or PNG you already have.

  Once a custom cover is set, a fourth option appears: **Use the book's own cover** removes it.
- **More details.** A new page with **Publisher**, **Publication year**, **ISBN** and **Pages**.
- **Search online.** Most fields (title, authors, series, language, keywords, description, publisher, year, ISBN, pages) have a *Search online* row. It lists what online sources say about the book and you pick a value. Nothing changes until you choose.

### Stable pages
Page numbers that stay the same whatever the font size, like in a printed book.

1. **Optional:** set the book's page count in *Edit > Metadata > More details > Pages*.
2. **Choose how books are numbered** in *Settings > General > Books > Stable pages*:
   - **Off**: no stable pages.
   - **KOReader numbering**: KOReader's own count.
   - **Metadata page count**: uses *Pages* when the book has it, and KOReader's numbering when it doesn't.
3. **Change it for one book** in *Edit > Book settings > Stable pages*, with the same three options.

With no choice made, KiKome follows KOReader's own setting. Turning stable pages on for all books asks for confirmation first, because books you are already reading may show a different page number and total. Books update when you open them.

### KiKome in the reader menu
- Inside a book, a single **KiKome** row now sits in the **Tools** tab, with *Open KiKome Home* and *Configurations* inside it.

### Fixes
- **Start with > KiKome** now opens KiKome directly, which avoids glitches at startup.

## Installation
1. Download `KiKomeScrubber.koplugin.zip` from the **Assets** section below (not "Source code").
2. Unzip it and copy the `KiKomeScrubber.koplugin` folder into `koreader/plugins/`.
3. Restart KOReader.

To update, use **Check for updates** in KiKome's Settings, or replace the folder. To uninstall, delete it.
