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

# v4.4.4 · 2026-11-13

Test build. Fixes finger taps going dead or turning into undo on the Kindle Scribe after writing with the pen. Also adds the long-press bookmark on the page number, the panning map on colour readers, hidden-folder picture picking, and remembering the last notebook page. Full list in CHANGELOG.md.
