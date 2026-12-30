# v4.8.3 · 2026-12-30

Test build on top of 4.8.2: a cyberpunk theme for all of Ink Away, and a fix for the pen lag in books.

**Themes**
- Settings, Colour and Appearance has a Theme choice: Classic, or Cyber, in the style of the [CyberUI](https://github.com/EmirErtorer/CyberUI.koplugin) plugin.
- Cyber covers everything: toolbars, menus, the library, notebooks, annotations, flashcards, the Board, the keyboard, and the pages your phone or computer opens.
- It has seven colour schemes (Neon by default) or two colours of your own, dark or light. Your pages and exports never change.

**Pen lag in books**
- Writing in a book is as quick as in 4.7.0 again. Since 4.7.1 the pen could lag and freeze on a page with a lot of ink.
- Kindle Scribe and reMarkable: Ink Away gives the pen back to KOReader completely when it closes.
- Kobo: a pen that kept highlighting or erasing, even after opening Ink Away again, goes back to writing.

**Annotations browser**
- Sort by book order, newest first or oldest first, with the days as headings.
- A long press on More or Prev goes to the last or the first page.

**Also**
- The book's settings fit the screen without scrolling.
- Handwritten note opens at once when KOReader is set to ask for the style of every highlight.
- The eraser's settings fit the screen in languages with long names.

Good to know: once you write a small note in a book, 4.8.0 and older open that book's ink as read-only, so stay on 4.8.1 or newer for that book.

Feedback is very welcome, on the theme and on how the pen feels in books, before this goes into the next stable release.

# v4.8.2 · 2026-12-29

Test build on top of 4.8.1, with your feedback in it:

**Handwritten notes on highlights (#135)**
- The small note window can be resized. Hold the grip along its edge for a moment, then drag. Hold a corner to change the width too. Every note then opens in that size.
- A note opened as a full page has a "Small window" button, which takes it back to the small window.

**Annotations browser (#136)**
- Tapping a card shows a preview first: the words around the highlight, your whole note and buttons to go there, open the note, copy it or delete the ink. Closing it leaves you in the browser. Tapping the page number still goes straight to the page.
- The View button has three text sizes and a list layout that works for everything, not only highlights.
- Ink, highlights and book covers keep their colours in dark mode and in KOReader's night mode.

**While annotating a book**
- Hold a finger on a word to look it up, or drag over more words for the reader's own menu (highlight, translate, Wikipedia...). The pen keeps writing. If your finger draws, it works with the lasso. "Long press looks up words" in the book's settings turns it off.

**Fixes**
- Erasing in a notebook keeps up with the pen better on large screens like the Kindle Scribe's.
- PocketBook InkPad One: pen pressure uses the pen's own range (#134). It needs a KOReader that passes the pen's pressure on.
- The colour behind highlighted typed text keeps its hue in night mode.

Good to know: once you write a small note in a book, 4.8.0 and older open that book's ink as read-only, so stay on 4.8.1 or newer for that book.

Feedback is very welcome before this goes into the next stable release.

# v4.8.1 · 2026-12-29

Test build on top of 4.8.0:

- Handwritten notes on highlights open in a small window right beside the words, with the page still in sight. Tap outside to close it and tap the highlight to open it again. "Write a note after highlighting" (off by default) opens it under every new highlight (#135).
- The annotations browser shows handwritten notes in their own ink under the passage, with a "With a note" filter (#136).
- Erasing in a notebook could fall behind the pen on a large screen like the Kindle Scribe's. The page is no longer scaled again at every lift of the eraser.
- With SimpleUI or ZenOS showing a wallpaper, the active tool's button was a blank white square. It shows its icon.

Good to know: once you write a small note in a book, 4.8.0 and older open that book's ink as read-only, so stay on 4.8.1 or newer for that book.

Feedback is very welcome before this goes into the next stable release.

# v4.7.2 · 2026-12-13

Fixes on top of 4.7.1:

- The eraser on a Kindle Scribe (and other readers with a pen and a grey screen, like the reMarkable) fell far behind the pen in notebooks and flashcards and often took several passes to erase. It now keeps up, and the lines show again as the pen lifts.
- The annotations browser could freeze KOReader for a minute or more the first time it opened on a book with a lot of older ink, so taps (Close too) waited. It now stays responsive while it finds the annotations.

Full list of changes in the next stable release.

# v4.7.1 · 2026-12-13

Test build. Adds an annotations browser for everything written on a book (with a Highlights tab), a document or your notes beside the book in split screen with writing on the book still possible, WebDAV and git sync, notebook pages up to 3x the screen, dashed outlines, and a reworked highlighter. Fixes a freeze on some Kobos when opening Ink Away from the top menu, and slow highlighter strokes breaking apart. Full list in CHANGELOG.md.

Thanks to @douglascrc-git, @gytwo and @jeremieb for their contributions.
