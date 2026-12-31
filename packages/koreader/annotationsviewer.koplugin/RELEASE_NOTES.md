# v0.6 · 2026-12-31

# v0.6

Bookmarks are here. Page bookmarks show in their own tab, with their notes, next to your highlights and notes. There is also a new export page, there are more filters, and a lot of bugs are fixed.

This is everything since v0.5.1.

## New
- Bookmarks tab, after All, Highlights and Notes. It only shows when a book has bookmarks, and a book with only bookmarks opens on it
- Tap a bookmark to add or edit its note, go to the exact page, step to the previous or next bookmark, or delete it
- Bookmarks have their own sort order and their own settings page with a preview
- Export page with a preview of the file: Markdown or plain text, what to include, one file or one per book, file name and folder. Copy puts it on the clipboard. Bookmarks can be exported too
- Filter by KOReader collection, author, series and language
- Sort by last edited. The dates then show when you edited an annotation
- After Go to highlight the list opens where you were, with the same filter, tab and page (until KOReader restarts)
- Annotations button in a book's long-press menu, it opens that book's list. It only shows for books with annotations or bookmarks
- One "Annotations" gesture for both places: in a book it opens that book, in the file browser all books. "Annotations: Bookmarks" does the same on the Bookmarks tab. Gestures you already set keep working
- Optional: KOReader's own Bookmarks can open the Bookmarks tab here. Off by default
- Dates page in Settings: short or long month names, 12 or 24 hour clock like KOReader, and when to show the year and the time
- Translations: the plugin follows KOReader's language. Chinese (Simplified and Traditional) included (thanks GOSENGWONG, pull request #10), some newer texts are still in English. More languages can be added as a .po file in the `locale` folder

## Changed
- Underline and strikeout lines have the color of the highlight, like in the book. On a black and white screen they stay black
- Highlight colors use the names and colors set in KOReader, on KOReader versions where you can change them
- Filter & sort: the Notes row is gone (the tabs do that), Reset all keeps the tab, and sort has its own page
- Books, Chapters and Tags pickers have no Select all, and count what the open tab shows
- A saved filter also keeps the sort order of your bookmarks, and leaves you on the tab you are on
- Swipes in the list only follow the plugin's own setting
- With the scrollbar style, a list that fits on one page uses the full width
- New note icon

## Fixed
- Two different books with the same title were seen as one book
- Reload annotations keeps your filter, tab and page
- When a note, color, style or delete can't be saved you get a message, and the note you typed is not lost
- Books in KOReader's old format show their notes. You can edit them after opening the book once, before that an edit could get lost
- Search ignores capitals in all languages, not only in English
- Gestures passed on to KOReader no longer turn the page of the book behind the list or open a second list
- Chapter heading on each page can be turned off
- Rotating with a menu or annotation open no longer leaves the old one on screen
- Cancel puts back the filter and the sort order you had
- Invert highlights show when you filter on a color and a style together
- Long words, long links and Chinese and Japanese text wrap better
- With a line spacing below 0, short notes were a bit higher than planned, so a page could end up too full
- The highlight and note counts in KOReader's statistics also stay right on the newest KOReader versions (nightly) when you add or remove a note

## Faster
- Opening the list again is a lot faster with many annotations, and so are page turns
- The library scan checks far fewer files, you notice this most with many books

The first time you open the list after updating is slower, because all books are read again once.

Install: unzip into a folder named `annotationsviewer.koplugin` in KOReader's `plugins` folder and restart.

# v0.5.1 · 2026-11-09

## New
- Sort in up to three steps (sort by, then by, then by), for example author, then book, then place in the book. Last opened book is a new sort key
- All annotations and a single book keep their own sort. A single book starts in reading order
- In a single book you can sort by date, position or chapter, for example chapter, then newest first
- Date can be followed by book and position, for example newest day first, then book, then position

## Changed
- The sort order dropdown has chips and a direction bar, on smaller screens this is more simplified
- Sorting by author keeps each book together and ignores capitals
- The line under the book title in a single book is larger

Install: unzip into a folder named `annotationsviewer.koplugin` in KOReader's `plugins` folder and restart.

<img width="342" height="636" alt="image" src="https://github.com/user-attachments/assets/58a4fbc8-1967-4002-84d5-120d9c7f99f3" />

# v0.5 · 2026-11-08

This is a big update, it changes the overall look of the plugin.

## New
- Chapter headings in the list, they look like the book title
- Saved filters, one tap to bring a filter back
- Search matches are underlined in highlights and notes
- Landscape width setting
- Page number in the annotation sheet
- Chinese, Japanese and Korean text wraps correctly (thanks gytwo, pull request #8)
- Lines per note setting, long notes end with "..." and tap shows all of it
- Menus, dropdowns and dialogs pass gestures you don't use on to KOReader
- Line spacing setting, also negative to bring lines closer together
- Own font and size for notes, plus space above the note and an extra indent for it
- Own font and size for the author name, and capitals or as written for book and chapter titles, the chapter · date line and the author
- Scrollbar marks follow the sort order: books, authors, months or chapters (also in one book)

## Changed
- Sort order is a dropdown now
- Books, Chapters and Tags pickers all work the same, with an Only these / Hide these switch
- Settings are split into Text and Spacing, with a preview on top. Spacing is grouped by where the space is: page, between annotations, book heading, highlight text and your note
- Menus use Prev / Next buttons like the list instead of a scrollbar. Swipes and page keys work too
- Default content text size is 16
- Night mode keeps the real highlight colors
- Text keeps clear of the scrollbar when the horizontal margin is small

Install: copy the `annotationsviewer.koplugin` folder from the zip to KOReader's `plugins` folder and restart.

# v0.4 · 2026-05-05

## New Features
* **Annotations viewable from within book** – A new menu entry for current-book annotations makes it easier to access and manage your notes from within a book.
* **Enhanced Filtering** – Extensive filtering options help you find the notes you need quicker and more easily. Following options have been added:
   * Filter by Chapter (only if annotations from a single book are visible)
   * Exclude Color/Style.
   * Filter and exclude by highlight text.
   * Filter and exclude by note text.
   * Show/Hide annotations with notes.
* **Hide repeat headers** – New settings allow you to enable or disable title and info header for subsequent annotations with customisable matching based on specific fields for a cleaner experience.
* **Pagination Style Options** – Enjoy a more customized experience with new pagination styles. Currently, these consist of:
   * Default style (matching KOReader pagination)
   * Left/right aligned (matching Project Title pagination)
   * Vertical scrollbar (with and without previous/next page buttons).

## Improvements
* **Clear/Apply Filters Button** – A new button lets you quickly apply filters. This can be disabled from the settings for a cleaner look.
* **Gesture Support** – Improved gesture handling so that gestures set up in the file manager or reader still work when plugin is open. Settings for swipe gestures has been added as well.
* **Annotation Caching** – Annotations are now cached, which helps with loading speed of large amount of annotations.
* **Annotation Gathering** – Now also uses KOReader's cached book information DB for gathering annotation which should cover most use cases.
* **Menu** – Adjusted menus so they are a bit more organised.

# v0.3 · 2026-02-03

## What's Changed
* Author name now shows up in annotation info and details
* Sorting options have been added
* Added support to go through pages with vertical swipes
* Now shows all active filters in subtitle
* Added support for custom metadata
* Now gets highlight colors dynamically, so you can use this now in combination with patches that modify these colors :)
* General fixes with tap behaviour in footer and content height generation
* feature: fire `AnnotationsModified` events when annotations are modified by @SethMilliken in https://github.com/xblain/annotationsviewer.koplugin/pull/1

## New Contributors
* @SethMilliken made their first contribution in https://github.com/xblain/annotationsviewer.koplugin/pull/1

**Full Changelog**: https://github.com/xblain/annotationsviewer.koplugin/compare/v0.2...v0.3
