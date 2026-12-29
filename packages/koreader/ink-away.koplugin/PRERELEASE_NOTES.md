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

# v4.4.3 · 2026-11-09

**This is a prerelease.** To get it from inside Ink Away, turn on Settings, Updates, "Tell me about prereleases", then install it from there. Or download `ink-away.koplugin-v4.4.3.zip` below and put the `ink-away.koplugin` folder in KOReader's plugins folder. You can go back to the latest release from Settings, Updates at any time.

Everything in 4.4.2, plus:

**New**
- **Two pages side by side** for a PDF, CBZ or other fixed-page book, also when all its pages are single ones. In the book's Ink Away menu: always or only in landscape, with the first page on its own if it has a cover, and optionally for every PDF. Ink stays on the page you drew it on.
- **Annotate on a viewer plugin's page**, such as Panels+ (comics panel by panel), with the ink kept as on the book's own pages. An experimental integration API designed by Kristan Laimon (#80); see `docs/INTEGRATION.md`. Drawing there needs a Panels+ build with Ink Away support; the current stable Panels+ doesn't have it yet.
- **Labels for highlight colours**: say what each colour means to you. Use Labels in the highlight colour sheet (#81).
- **Notebooks reopen on the page you left**, imported PDFs included.

**Changed**
- Make room: the box snaps to the nearest place a room can start as you draw or move it. In books given their first room from this version on, an inline element such as italics is one more place it can start.

**Boox**
- Ink Away finds the firmware's pen layer on more firmware (it lives on `ViewUpdateHelper` on the Note X3 Pro), and pages no longer freeze after writing. By lisontowind (#82). The Boox then draws the pen's ink itself while you write. This needs a KOReader nightly and Palm rejection on.
- Fast refresh while drawing asks the panel about six times a second instead of up to 25, which piled up and left the ink behind the pen.
- After the pen rests, only what changed is redrawn, not the whole page.
- Test pen and touch now says whether the pen layer was found, why not, and which pen calls the firmware has. A photo of it helps a lot if you report a problem.

**Fixed**
- Ink on the right-hand page of a two-page view (the MuPDFtwoPages plugin) no longer disappears when you leave the pages.
- Connecting Google Drive on an Android phone or tablet no longer fails with "No connection" (IA-S101) after you allow it in the phone's browser.
- With a colour theme, the active tool and icons on coloured buttons no longer show as a pale square on some KOReader versions.
- Colour swatches and pen tiles no longer cover the corners of their black ring.
- Make room no longer says it "could not make room there" when only page numbers changed.
- The sticker sheet turns its pages with the page turn buttons (#79).
- With the Paper Dots plugin set to show only on the page, its texture stays while annotating.
- A comic book is no longer offered the editable PDF export.
- On a reader with a D-pad, tapping a text field in a sheet no longer fails.

Tested in the desktop emulator; on-device testing is still going on. If something misbehaves on your reader, please open an issue.
