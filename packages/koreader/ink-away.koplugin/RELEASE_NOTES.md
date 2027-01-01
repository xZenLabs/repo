# v4.9.0 · 2027-01-01

Four new themes for all of Ink Away, a backup copy of every notebook, small handwritten notes right on your highlights and a pen that keeps up in books again. This includes everything from the 4.8.1, 4.8.2 and 4.8.3 prereleases.

![The four new themes: Cyber, Solar, Comic and KOReader](https://raw.githubusercontent.com/EmirErtorer/ink-away.koplugin/v4.9.0/assets/screenshots/themes.png)

## Themes

Choose one in Settings, Theme. It changes the toolbars, menus, library, notebooks, annotations, flashcards and the Board. Your pages and exports never change, and Classic stays as it is.

- **Cyber**: cyberpunk, in the style of the [CyberUI](https://github.com/EmirErtorer/CyberUI.koplugin) plugin, with seven colour schemes.
- **Solar**: an Art Nouveau garden, in the style of the [SolarUI](https://github.com/EmirErtorer/SolarUI.koplugin) plugin, with four colour schemes. A black and white mode, on by itself on grey screens, is clearer and leaves less ghosting.
- **Comic**: a printed comic book, with six colour schemes. Manga, all ink and paper, is the one for grey screens.
- **KOReader**: KOReader's own menus, windows and lists, for slower readers and for anyone who wants everything to look the same. The library is a plain list, with small covers if you turn them on.
- Cyber, Solar and Comic also take two colours of your own, light or dark.

## Your notebooks are safer

- A notebook, drawing or board could be lost when the reader ran out of space or restarted in the middle of a save ("Could not open that file. empty"). A save now replaces the old file only once all of it is on the disk.
- Ink Away keeps an earlier save of each one beside it. If a file is damaged, its last good copy opens by itself. The copies take about as much space as the files. You can turn them off in Settings, Files.
- Cloud sync never sends an empty notebook over a good one, and no longer takes a notebook that is being saved for a deleted one.

## Handwritten notes on highlights (#135)

- A note opens in a small window right beside the words, with the page still in sight. Tap outside to close it and tap the highlight to open it again.
- Hold the grip along its edge, then drag, to resize it. Hold a corner to change the width too. Every note then opens in that size.
- "Open as full page" gives a note a whole page, and "Small window" brings it back.
- "Write a note after highlighting" (off by default) opens it under every new highlight.

## Annotations browser (#136)

- Handwritten notes show in their own ink under the passage, with a "With a note" filter.
- Tapping a card shows a preview first: the words around the highlight, your whole note and buttons to go there, open the note, copy it or delete the ink. Tapping the page number still goes straight to the page.
- Sort by book order, newest first or oldest first. The View button has three text sizes and a list layout.
- Ink, highlights and book covers keep their colours in dark mode and in KOReader's night mode.
- A long press on More or Prev goes to the last or the first page.

## While annotating a book

- Hold a finger on a word to look it up, or drag over more words for the reader's own menu (highlight, translate, Wikipedia...). The pen keeps writing. If your finger draws, it works with the lasso. "Long press looks up words" in the book's settings turns it off.
- The book's settings fit the screen without scrolling.

## Fixes

- Writing in a book is as quick as in 4.7.0 again. Since 4.7.1 the pen could lag and freeze on a page with a lot of ink.
- Erasing in a notebook keeps up with the pen better on large screens like the Kindle Scribe's.
- Kindle Scribe and reMarkable: Ink Away gives the pen back to KOReader completely when it closes.
- Kobo: a pen that kept highlighting or erasing, even after opening Ink Away again, goes back to writing.
- PocketBook InkPad One: pen pressure uses the pen's own range (#134). It needs a KOReader that passes the pen's pressure on.
- With SimpleUI or ZenOS showing a wallpaper, the active tool's button was a blank white square. It shows its icon.
- Handwritten note opens at once when KOReader is set to ask for the style of every highlight.
- The colour behind highlighted typed text keeps its hue in night mode.
- The eraser's settings fit the screen in languages with long names.

Good to know: once you write a small note in a book, 4.8.0 and older open that book's ink as read-only, so don't go back to those versions for that book.

Thank you to everyone who tested the prereleases and reported problems.

# v4.8.0 · 2026-12-25

Every annotation of a book in one place (the annotations browser), your page live on a computer with video and timelapse, writing on the book while its notes are beside it, another document beside the book, Bluetooth page turners, sync to your own WebDAV server or a git repository, larger pages and dashed lines, and fixes for books whose annotations wouldn't load, ink too big on another reader, Dropbox on Android, a freeze on Kobo and the Scribe's eraser.

### Added

- Annotations: everything written, drawn and stuck on a book's pages, as cards
  that show the ink itself, grouped by chapter. Strokes close together are one
  annotation (a circled word and its note, a Post-it with the writing on it).
  Find them by kind (handwriting, highlighter, Post-its, stickers, pictures,
  text), by pen colour, or by searching the book's words they sit on; tap one to
  go there, where it is outlined for a moment, or hold it to delete it. Outside
  a book it opens on Books: every annotated book with its cover, title and
  count, each opening its own annotations; All annotations shows every card on
  the reader. Covers come from KOReader's cover browser when it has them, else
  one small copy is kept, taken while the book is open.
  Open it from "This book's annotations" in the reader's Ink Away menu, a
  gesture, a long press on a book in the file browser, or Book annotations in
  the library's menu. Previews are ink only by default; "Ink over the book"
  shows the page under each one, for a small picture saved with it. The list
  reads a small index kept beside the book's ink, so it opens at once; ink from
  older versions is listed the first time its book is opened. Asked for on
  Reddit.
  A Highlights tab lists KOReader's highlights from every book as their
  passages, in their colours, with Copy for a whole passage; tap one to go
  there. The browser is also in Ink Away's quick menu, in a book and in the
  file browser.
- Live on a computer (#123): show the page you are drawing on a computer on
  the same Wi-Fi, for a video call, a class or a recording. Open it from File
  or Export and scan the code or type the address into the computer's
  browser. Each stroke shows once the pen lifts, so drawing stays as quick as
  ever; turn on "Show strokes as you draw" to see a stroke grow as you draw it.
  The computer follows page turns, larger pages and the screen turning between
  portrait and landscape. Its page can download the page as a PNG, record the
  drawing as a video (with pause) and save a timelapse of the whole session.
  A dot on the File button shows while it is on. It stops when Ink Away
  closes, when the reader sleeps, when Wi-Fi goes off, or after 15 minutes
  with nobody watching. Notebooks and drawings only for now. Asked for by
  THEbROCKoli.
- Write and highlight on the book itself while its notes are beside it in split
  screen. The new pen-on-page button in the notes' toolbar opens annotation mode
  on the book's part only, with the notes still showing. Its toolbar takes the
  notes' toolbar's place while you write, and its notes button brings theirs back. Only one side takes the pen at a time, so palm rejection is the
  same as anywhere else, and a hand on the notes meanwhile does nothing.
  Asked for on Reddit.
- Another document beside the book in split screen, like a second reader: any
  file KOReader opens (EPUB, PDF, DjVu, CBZ, FB2, TXT, HTML and more), or
  another place in the book you are reading. Choose Document or Both under
  "Next to the book" in the split screen settings, or pick "Split screen: a
  document beside the book" in KOReader's Ink Away menu.
  Both shows the document and your notes together, a quarter of the screen
  each. The document turns on its own (tap its right side or swipe, or use the
  arrows on its strip), and its menu goes to a page, fits a page whole or by
  width, changes the letter size, or opens another document. Split screen opens
  again as you left it, at the same place in the document. Asked for on Reddit.
- With a document and notes beside the book, the toolbar can run along the
  divider across the whole screen (Split screen settings, Toolbar position:
  Across the screen).
  Writing on the book then puts the book's toolbar in its place, so there is
  still only one toolbar.
- Page turners (#132): a Bluetooth page turner, a keyboard or a camera remote turns
  Ink Away's pages on any reader, also one connected after Ink Away opens. The page
  keys, arrow keys and volume keys turn pages, and so does KOReader's "Turn pages"
  action, which Bluetooth plugins for Kobo and the Hotkeys plugin use. They do what
  the page turn buttons do in Gestures and pen buttons, where the arrow keys and
  volume keys can be turned off and volume up made the next page. Requested by
  Justine-May.
- Cloud sync to your own WebDAV server: Nextcloud, ownCloud, a NAS or any
  WebDAV server (#113). Connect with the server's address, a user name and a
  password (an app password where the server has them), typed on the reader or
  on your phone through a page the reader shows as a QR code. Notebooks go into
  an "Ink Away" folder there.
- Cloud sync to a git repository on GitHub, Codeberg or another Gitea or
  Forgejo server (#110). Connect with the repository's address and an access
  token. Each notebook sent is a commit, so the repository's history keeps
  every version, and "Earlier versions" brings one back.
- Notebook pages larger than the screen: 1, 1.5, 2 or 3 times as wide and as
  tall, for a drawing that needs more room than one screen. Set it for the
  whole notebook in Settings > Page, or for one page with Size in the page
  menu, as paper is. A larger page is shown whole and zoomed into; thumbnails
  and exported pages take each page's own size. Not for a notebook on an
  imported PDF nor a deck of cards. Drawings can be larger too, in the same
  rows of Settings > Page, layers and all. A page is at most six screens
  (3 × 2 or 2 × 3), so 3 × 3 is not offered once the other side is 3.
- Dashed, dotted and dash-dot outlines for shapes: lines, arrows, curves and
  the outlines of closed shapes. Pick one in the Shapes sheet from samples
  drawn as the shape will have them, or with Outline in the selection's menu
  for shapes already drawn.
- On to the next page from a notebook's last page (a two-finger swipe or a page
  turn button) adds a new page on the same paper, as on a Kindle Scribe. A blank
  last page adds none, so a repeated swipe leaves no trail of empty pages. Add a
  page is also an action in Gestures and pen buttons (#117).
- Highlighting goes forward and back as a Kobo's pen selects (#114): a
  highlight runs from the word the stroke began on to the word the pen is on
  now, so going back over words takes them off again, over a page turn too.
  Highlighting with the pen's button now shows the underline while you draw.
- Moving a highlight's start or end turns its sheet into a narrow bar on the
  other half of the screen, so the words it takes or leaves stay in sight
  (#114).
- The highlighter keeps the last colour picked for a highlight (#114): the
  next highlight is in it, with the pen's button too.
- Underline the words while highlighting, a setting in the annotation mode's
  settings, Ink Away's settings and KOReader's Ink Away menu. Turned off, a
  highlight simply appears when the pen lifts, as before 4.6.
- Make a card straight from a copied part of the screen. The sheet that confirms
  the selection now has "Make card" and "Cover-up card" beside "Copy", so a
  diagram or a passage goes into a deck without copying it, opening a notebook,
  pasting it there and choosing what to make of it.
- Groups of hidden parts on a cover card. Hold a part to put it in a group:
  parts that share a group are hidden and shown together and count as one
  question, so a diagram whose parts belong together is asked as a whole. The
  parts of a group are numbered alike, and "Join into 1 question" puts every
  part in one group in a tap. A part moved to another group follows what that
  group knows. Parts drawn before this keep a question each, and a card made
  then keeps the progress it had.
- Write first on cover-up cards too: the picture moves to the top half and
  the pad takes the bottom, and what you wrote stays under the picture after
  Show answer.
- To back, in the selection's menu beside To front: what is selected goes under
  everything else on its layer, in its own order. It stops above an eraser or
  smudge stroke that crosses it, which would otherwise rub part of it out.
- Edit and Format in the selection's menu for a text box picked alone with the
  lasso: Edit opens it to type in, Format opens it with all of it selected and
  the format menu up. The lasso comes back when the box is closed.
- Stickers in the notes' toolbar beside the book.

### Changed

- Tapping a highlight now opens a small bar away from it instead of a large
  sheet over the page: its colour (tap for all colours, the wheel and labels),
  Handwritten note, Remove highlight, and its start and end a word at a time.
- The split screen settings say plainly what each choice does: what is next
  to the book, where the book is (top, left or right), where the toolbar is,
  and the notes' notebook, page orientation and zoom buttons.
- A book shown two pages side by side (Ink Away's two pages or the MuPDF two
  pages plugin) shows one page while something is beside it in split screen,
  and two again after. Its choice is kept, also if the book is closed while the
  screen is split. Asked for on Reddit.
- Split screen comes back after the screen is turned.
- The Zoom and Pan buttons get smaller in a small area, as they already did
  in split screen's notes.
- Close in the library leaves Ink Away, and Flashcards opened from a book
  closes back to the book.
- A deck of flashcards opens at once and its card pictures fill in after,
  and writing on a card's pad redraws only where the pen moved, so it keeps
  up on larger screens.
- An icon pack can now change Ink Away's icon in KOReader's top menu bar. Ink
  Away wrote its own icon back on every start; a pack's `ink_away.svg` (or
  `ink_away.png`) in KOReader's icons folder is now used instead, and Ink Away's
  own icon stays the fallback.

### Fixed

- A book with a great deal of ink and room made in its text could be saved as a
  file that would not load, and then opened with no annotations (#129). Books
  this happened to get their annotations back when opened: the files set aside
  as `inkaway.lua.unreadable` are repaired and read, and kept as
  `inkaway.lua.recovered`.
- Annotations that cannot be read are no longer dropped quietly: a message says
  where the copy of the file is, and the book's pictures are kept.
- Ink on a book keeps its size against the text on another reader (#133). Ink
  written on a big screen, such as a Kindle Scribe's, came out up to three times
  too big on a smaller one, such as a Kindle 10's, and covered the lines around
  it. Ink now keeps the size of the screen it was written on and is scaled to the
  text of the reader showing it. Ink written before this keeps its old size.
  Reported by treespringace.
- Cloud sync on Android (#131): a sync that had to wait and try again, or that
  renewed its sign-in, could end with IA-S503, "the sync process ended without a
  word". It now waits and saves the sign-in without starting another program,
  which Android does not survive in a background process. If that process still
  ends early, a sync you started is done in KOReader itself, and the sync log
  says how far it had come. Reported by thomas-selig.
- KOReader froze opening Ink Away's quick menu on a Kobo Libra Colour, and on
  any screen where a button's icon was drawn under 16 pixels (#122). A swipe
  down from the top opens KOReader's menu again, in the right edge's corner
  too. Reported by gytwo.
- The eraser on a Kindle Scribe fell far behind the pen in notebooks and
  flashcards, and often took several passes to erase: over the ruling each
  point asked for a grey screen update, and the panel waited on every one.
  It now erases with the fast update, as on the pen Kobos, and the lines show
  again as the pen lifts. A blank drawing was never affected. The same goes
  for every reader with a pen and a grey screen, the reMarkable too.
- A slow highlighter stroke broke into pieces, with gaps between words and the
  same word highlighted twice: a pen moved slowly and lightly can leave the
  glass for a frame or two, and each piece became a highlight of its own. A
  highlighter stroke now goes on when the pen comes back near where it left,
  in the annotation mode and with the pen's button. The highlight at the lift
  also reuses the words the underline already found, so it shows sooner.
- Highlighting over a page turn with the pen's button held (#109): the same
  touch now goes on over the new page and the highlight ends where the pen
  lifts, as it already did in the annotation mode.
- With "Underline the words while highlighting" off, a highlight made with
  the pen's button showed only in pieces until the page was drawn again (#109).
- Ink moved with the lasso onto a place erased earlier came out erased there
  too (#115). Moved ink now keeps what showed and stays whole where it lands.
- A stroke is no longer doubled when two copies of a book's annotations are
  combined (cloud sync, a moved book).
- A loop drawn round something inside a larger shape (a label in a box) picked
  the shape too, and a tap on a text box over a shape picked the shape when it
  was the one below. The loop now takes what it goes round, and a tap the one
  on top.
- A cover-up card's box was lost when a quick pen drag was taken for a swipe.
  The box is now finished where the drag last was.
- "Add to a card" opened an empty sheet with no way on when every card had
  both sides, and a card whose missing side had been filled was still
  offered.
- A crash tapping the back arrow in a library grid right after going back to the
  top folder: the arrow was gone but still answered taps until the next paint.
  Reported by gytwo.
- KOReader could close when a text box being moved or resized was closed by
  another touch before the finger lifted.
- On KOReader 2026.07 and older releases, a tapped highlight's colour sheet had
  no colour wheel, and a colour of your own could not be put on a highlight.
  Your own colours now work there too.
- Opening Updates checked online even with "Check once a day" turned off. With
  it off, Ink Away now goes online only when you tap Check now (#111).
- The annotations browser opened on a book with older ink held KOReader for a
  minute or more while it found the book's annotations, so taps (Close too)
  waited: it grouped every page at once. It now does a page at a time and
  answers taps in between.
- Icons in the notes' toolbar turned to noise after annotation mode was closed
  over them: closing one Ink Away view freed the coloured icons another still
  showed.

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
