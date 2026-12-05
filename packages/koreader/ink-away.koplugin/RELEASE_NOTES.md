# v4.7.0 · 2026-12-05


Handwritten flashcards with spaced repetition, the Board (a pinboard beside your book), stickers on the board, sharp ink when zoomed in, notes on the left in split screen, the Gel pen, a trash you can turn off, a new Guide, and fixes for Android flashing, see-through highlighter lines and highlight colours.

### Added

- Flashcards: handwritten cards to learn by heart, each asked again just before
  you would forget it (the FSRS schedule Anki uses). Make a card by lassoing
  writing and choosing Make card (then lasso its answer, or write it later), by
  lassoing a diagram and choosing Cover-up card to hide its labels one at a
  time, by writing straight into a deck on flashcard paper, from a book's
  selection menu (Flashcard: the passage as the question, as the answer, or
  with words hidden), or from a card on the Board. A card made with one side
  can get the other from anything selected later: the next card menu offers
  Answer to (or Question for) that card, and Add to a card lists every card
  still missing a side. The Flashcards folder holds decks only, and starts with
  a Review and study tile. Cards opens from the library (its Cards button), an
  open deck's page bar, the quick menu, a book's Ink Away menu or a gesture: today's
  reviews, a streak, decks as stacks in their own colour or the theme colour,
  grouped by folder, and each deck's cards, numbers and week ahead. Review
  shows each card as a ticket with its answer face down, with Write first to
  answer by hand before looking, undo, and Study ahead. Decks are notebooks, so
  they sync, move and go to the trash like any other, and a card leads back to
  the page, passage or board it came from.
- The Board: a pinboard for a book, beside it in split screen or over the whole
  screen. Pin a passage from the book's selection menu (Add to board), add
  sticky notes, typed notes, titles and pictures, write anywhere, and tie cards
  together with string, with a word on it if you like. Pinned passages show a
  pin in the book's margin; a tap peeks at the card, and a card leads back to
  its page. Export a board as PDF pages, one large page or a picture. Boards
  live in the library next to notebooks, and a board can be made without a book.
- Stickers on the Board: Add (on the Board's toolbar) has Stickers, with the
  whole sticker sheet, your own stickers (Mine) included. A built-in sticker
  goes on as ink, to move, size and recolour; one of yours lies on the board as
  it is, with no frame, and takes a pin when a string is tied to it. New cards
  and stickers are put clear of the stickers already there.
- Sharp ink when zoomed in (#44), in Settings, Screen, off by default. Zoomed
  in, the ink is drawn again at that size once the page stops moving, so lines,
  shapes and text stay smooth instead of showing their pixels. Nothing saved
  changes, so older notes get sharper too. Pens keep their look: Pencil and the
  textured brushes keep their own grain. The paper, its ruling, PDF pages,
  pictures and paint bucket fills are still scaled as before, and a page with a
  smudge, or a see-through pen drawn with symmetry, stays scaled. It works the
  processor harder, so it is left off for older readers to choose.
- The trash can be turned off (#104): "Keep deleted things in the trash" in the
  trash (Library, its menu, Trash). When it is off, what you delete is gone at
  once, and the question before deleting says it can't be brought back. It is on
  by default, as before.
- Notes on the left of the book in split screen, for left-handed writers, whose
  arm otherwise lies over the book while writing. In the split screen settings,
  Side by side now has "Notes side": Left or Right. With the notes on the left
  the book is laid out in the right part; its taps, page turns, word selection
  and footer work there as they do on the left. The Board beside a book has the
  same choice, "Board side". Reported on Reddit.
- Gel pen (Pens, Write): a fine pen with smooth, anti-aliased edges, for small
  handwriting that looks stepped with the other pens. It draws live as a solid
  pen does, as fast, and its edges are smoothed as the pen lifts; exports, the
  lasso, layers and the eraser treat it as any pen. Not among the starting pens:
  in the pen settings (tap the pen button again), add a pen or change a pen's
  kind, and Gel pen is under Write, next to Fineliner. Asked for on Reddit.

### Changed

- The Guide (Settings, Guide) covers what came since it was written: new topics
  for Flashcards, the Board and Beside the book (split screen, notes on the
  left, Make room, pins, two pages), and cards for stickers, the Gel pen, sharp
  zoom, covers, folder colours, the trash switch, handwritten notes on
  highlights, highlight labels, screen clips, book export, sending to a phone
  and cloud sync.

### Fixed

- A highlighter or marker line held still to straighten stays see-through
  (#105). It became a shape when it snapped straight, and shapes are drawn
  solid, so it covered the text under it. A see-through pen's line, box or
  ellipse now stays ink of the same pen, with the straightened points.
- The screen flashing on Android phones and tablets, seen on the colour wheel
  (#103). "Lighter screen updates" (Pens and input) now starts off on screens
  that are not e-ink, where the whole window is drawn anyway; Boox and other
  e-ink readers keep it on. With it on, a window of another format or size was
  sent once undrawn, showing an old frame, before the right one; it is now
  drawn first.
- Book notes written on another reader (a tablet, say) fit the notes window on
  this one. The window used this screen's page size, so the page was cut off on
  the right and a black band showed under it. It now shows the page whole, in
  its own shape, as the app and the split screen already did.
- Words picked out and looked up in the book while writing beside it in split
  screen (Scribe). Palm rejection only kept the hand off the notes: a touch on
  the book went straight to the reader. Now, while the pen is down, hovering
  or just lifted, a finger touch on the book is kept from it for its whole
  length, as on the notes. The pen tapping the book and a finger with the pen
  away still work it. Reported on Reddit.
- Highlights made with the highlighter coming out yellow whatever the pen's
  colour. KOReader before 2025.08 saves a new highlight in its default colour
  and ignores the one it is given; Ink Away now gives it the pen's colour
  afterwards (writing a PDF's annotation again). Separately, a PDF exported
  from a book drew grey highlights and ones in your own colours in yellow;
  they keep their colour now. Reported on Reddit.
- Scrolling the book in split screen does less work: the notes are painted
  again with every step of the book, and filled their whole part with white
  before drawing over it. They now fill only around the page: about a third
  less per step (4 to 6 ms down to 3 to 4 ms on a desktop), the same pixels.
  Lag on a Boox was reported on Reddit; the crash reported with it has not
  been reproduced.
- A stray line of ink a pixel off the end of a Ballpoint or Fountain stroke
  (and the eraser's path) on a page shown smaller or bigger than its own size.
  The part of the page drawn again as the pen lifted could stop a pixel short
  of its edge, leaving the stroke's last row or column as it was drawn live.

# v4.6.0 · 2026-12-01

Ink Away 4.6.0 brings split screen, with a notebook beside the book you are reading, and highlights that go on over a page turn. It also adds covers and frames in Ink Away's own library, layer opacity, choosing several pages at once, merging notebooks and folders for your own stickers. Fixed: laggy drawing on layers, the lasso bringing back erased ink, notebook pages that slid under the hand, and night mode.

Thanks to ideal-substance, rewdingway, breckstenson, AdroitArtificer, AlaneraStudio, MatiKast, THEbROCKoli, drewheddleston and Pemdas1991. Most of this release came straight from your issues.

Highlights:
- **Split screen (#98).** Choose Split screen under Book notes in Ink Away's menu or quick menu, or give it a gesture. A notebook opens in part of the screen and the book is laid out in the rest.
  - **Which notebook:** the book's notes, or any notebook of your library. Each book remembers which.
  - **The book:** turns its pages and opens its menus in its part as usual, and the page turn buttons turn the book.
  - **Layout:** stacked or side by side, with the notes' toolbar across their top or down any side. A wide strip of notes gets a landscape page.
  - **More room:** hold the line between the book and the notes and drag it.
  - **Settings:** a gear in the notes' toolbar holds these choices. Works with reflowing books and PDFs.
- **Highlights go on over a page turn (#60).** With the highlighter (the tool, or picked as a pen) or the pen's highlight button, a stroke that reaches the page's bottom right corner turns the page, as a finger's selection does in KOReader.
  - **Same touch:** keep going on the new page. The text from the top to your finger is underlined, and the highlight ends where you lift.
  - **Two touches:** lift in the corner, and your next highlighter stroke near the new page's top finishes the highlight.
  - **Books and PDFs:** one highlight over both pages of a reflowing book, a highlight on each page of a PDF.
- **Covers and frames in Ink Away's library**, no Bookshelf needed. Each notebook shows in its cover and each drawing in its frame; hold one for Cover… or Frame…. SolarUI's eight Art Nouveau boards join the six covers (the notebook's name on each board's plate), and its eight frames join the twelve.
- **Layer opacity (#96).** A slider in a layer's menu makes it see-through, from 5% to 100%, to trace over a picture or a sketch. It is part of undo, and exports show it.
- **Choose several pages (#93).** In Browse, tap Select, then tap pages. You can move them together to a page number, move or copy them to another notebook, make a new notebook of them, or delete them.
- **Merge notebooks (#93).** Hold a notebook's tab for Merge into. It adds all the notebook's pages to another one and first asks which originals to keep: both, either one, or none.
- **Type a value (#93).** Tap the number beside a slider and type any value in its range. A pen's size is typed in mm.
- **See and change a highlight (#95).** While you draw with the highlighter, a line under the words shows what it will highlight. Tap a highlight to move its start and end a word at a time.
- **Dog-ear while annotating (#95).** Tap the page's top right corner to add or remove its bookmark, without closing the toolbar.
- **Sticker folders (#91).** Mine shows folders, + Folder makes one, and holding a sticker moves it into one. Folders made over USB show up too, and each folder can have a colour and an icon.
- **Settings tabs** look like tabs now: Screen, Colour, Page and Files, the open one underlined.

Fixes:
- **Laggy drawing on layers (#97).** On a layer with others above it, every lift redrew the stroke's whole box from all the ink under it, so dense hatching got slower and slower. Now a lift on a lower layer costs what it does on the top layer.
- **The lasso and erased ink (#102).** In a notebook or a drawing without layers, copying, cutting, moving, duplicating or bringing to front ink you had partly erased brought the erased part back. The lasso now takes only what shows.
- **Notebook pages shown whole (#64).** With the toolbar and page bar on screen, a page ran past the bar and slid up and down under the hand. It now fits on every reader, in both orientations, with the toolbar on any side or hidden. Zoom still works; Settings, Page, Whole page on screen turns this off. Drawings are unchanged.
- **Night mode (#89).** These now keep their colours, with Keep colours in night mode on (the default):
  - pictures and your own stickers (they showed as negatives);
  - paper colours;
  - the Pan button;
  - ink on a book while reading;
  - pen and sticker previews.
- **Convert to text (#94)** no longer says "The selection changed" when you tap Convert.
- **Pen tiles on grey screens:** the saved pens and the kinds of pen showed empty frames on Kindles and black and white Kobos.
- **Highlighter:**
  - the underline preview no longer flashes whole lines of text on a Kindle while you draw;
  - it no longer lands on the toolbar.
- **Page turns:** a page turned mid-stroke no longer shows a square of the new page over the old one.
- **Erasing on a scaled page** no longer leaves a line of ruling a pixel off until the next redraw.
- **Split screen** opens straight beside the book, without showing the notes window first.
- **Dark controls:** no light specks round rounded buttons, sheet corners and the slider's knob, and your own stickers' previews no longer sit on light squares.

To update from inside Ink Away: Settings, Updates, Install, then restart KOReader. Or download `ink-away.koplugin-v4.6.0.zip` below, unzip it, and copy the `ink-away.koplugin` folder into KOReader's `plugins` folder, replacing the old one. Guide: https://ink-away-docs.vercel.app

**Full changelog:** https://github.com/EmirErtorer/ink-away.koplugin/compare/v4.5.4...v4.6.0

# v4.5.4 · 2026-11-26

A fix that brings back the ink of books that showed up empty. **If a book you wrote a lot in opened with no ink, update and open it again: the ink comes back.** After updating from inside Ink Away, restart KOReader before opening the book.

### Fixed

- **Ink on a book that showed up empty is back.** A book with a great deal of ink, such as a PDF used as a daily journal, could open with none of it, though its files were still in the book's folder. Up to 4.5.2, Ink Away could not read a book's ink past a size limit of the Lua engine KOReader uses (the same limit as in #92), so it put the file aside as `inkaway.lua.unreadable` and showed the book empty. 4.5.3 reads ink of any size, but did not look at files already put aside. Now that ink is brought back when the book is opened, before any ink drawn since and with nothing twice, and the files put aside are kept as `inkaway.lua.recovered`. Nothing is deleted.

**Install:** download `ink-away.koplugin-v4.5.4.zip` below, unzip it, and copy the `ink-away.koplugin` folder into KOReader's `plugins` folder, replacing the old one. Or update from inside Ink Away (Settings, Updates), then restart KOReader. Guide: https://ink-away-docs.vercel.app

**Full changelog:** https://github.com/EmirErtorer/ink-away.koplugin/compare/v4.5.3...v4.5.4

# v4.5.3 · 2026-11-25

A fix for big notebooks that would no longer open, plus night mode, Kobo and Simplified Chinese. If a notebook of yours showed "main function has more than 65536 constants", update and it opens again, with nothing lost.

### Added

- **Ink Away in Simplified Chinese**, by gytwo (#88).

### Changed

- **Ink Away's controls follow KOReader's night mode** by default (Appearance: System), so they go dark with the rest of KOReader. Light and Dark still keep the look you chose (#89).

### Fixed

- **Big notebooks open again, and there is no size limit anymore** (#92). A notebook of some 70 pages of handwriting could stop opening with "main function has more than 65536 constants": Ink Away keeps a notebook as one file of Lua tables, and LuaJIT only reads a file with fewer than 65,536 tables and texts in one piece. Such a notebook now opens as it is, with every page and stroke, and big notebooks, drawings and book ink are saved in parts that any Ink Away version reads, so pages and strokes have no limit. Small files are written exactly as before.
- **On a Kobo, pictures put on a book no longer show up as books** in Kobo's own library. Your own stickers, inserted pictures and screen clips are kept in the book's KOReader folder, which Kobo looks through. They are now kept under a name Kobo doesn't read as a picture. Pictures from earlier versions are renamed the next time their book is opened, and Kobo drops them from its library the next time it looks (at a USB connection). The annotations stay exactly as they were.
- **In night mode, colours in Ink Away's menus show as themselves.** A yellow sticker in the sticker sheet looked blue, and rounded buttons such as Done had square corners. Sticker and picture previews, swatches, pen samples and the theme colour now look right in every look (#89).

**Install:** download `ink-away.koplugin-v4.5.3.zip` below, unzip it, and copy the `ink-away.koplugin` folder into KOReader's `plugins` folder, replacing the old one. Or update from inside Ink Away: Settings, Updates. Guide: https://ink-away-docs.vercel.app

**Full changelog:** https://github.com/EmirErtorer/ink-away.koplugin/compare/v4.5.2...v4.5.3

# v4.5.2 · 2026-11-16


### Added

- **Your notebooks and drawings on SolarUI's shelf.** Ink Away now keeps the pictures of your notebooks and drawings for any home screen that asks for them, not only Bookshelf, so SolarUI's notebook shelf shows them in its own covers and opens each one on the page you left. Bookshelf keeps working as before.
