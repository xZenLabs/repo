# JustDraw

JustDraw is an **experimental** plugin for
[KOReader](https://github.com/koreader/koreader). It lets you write and draw on
an e-ink reader that has a stylus.

Please treat "experimental" literally. The KOReader stylus features it builds on
are still under development, and the plugin has only been tried on a couple of
real devices. Pen handling, palm rejection and screen refresh differ a lot from
one e-ink reader to another, so your results may not match what is described
here.

**Feedback is very welcome.** If something behaves oddly on your device, a short
description of what happened plus a log is the most useful thing you can send.
See [Reporting a problem](#reporting-a-problem).

## What it does

JustDraw gives you three places to write, and one place to find them all again.

- **Notebooks** — standalone drawing books that belong to no document.
- **Page notes** — a transparent layer over one page of a fixed-layout document
  (PDF, DjVu, comics). The ink is stored in the page's own coordinates, so it
  stays where you put it under zoom and pan.
- **Drawing sheets** — a panel over a reflowable book (EPUB). A sheet is
  anchored to a passage rather than to a page number, so it stays with the text
  when the font or margins change. A PDF page can hold sheets too, for when you
  want separate paper or the view cannot take page notes.
  A sheet can grow into a note of several sheets.
- **Document notes** — one list of everything in the book you are reading: your
  sheets and page notes, plus KOReader's own highlights, bookmarks and typed
  notes. From here you can read, filter, export and jump back to any of them.

You do not have to choose between page notes and sheets: the plugin picks one
from the document you have open, and offers a sheet on a PDF page only when
page notes cannot be drawn there.

## Requirements

- An e-ink reader whose stylus KOReader can see.
- A current KOReader **development** build. Stable releases are not supported.

Stylus drawing, page notes and drawing sheets need KOReader v2026.07 or newer.
On older development builds only the plugin's original mode works: drawing
directly on the screen with a finger, saved alongside the book's settings. That
older ink is still shown and exported on newer builds, but nothing is added to
it any more; **JustDraw → Legacy ink → Clear all legacy ink** removes it (the
entry appears only while there is some).

## Install

Copy the `justdraw.koplugin` folder into KOReader's `plugins` directory and
restart KOReader. The final path should be:

```text
koreader/plugins/justdraw.koplugin/main.lua
```

Keep one installed copy. If you use KOReader's `extra_plugin_paths`, check
that a second directory does not contain another version of JustDraw.
When both copies include the duplicate check, the first one loaded takes
precedence. Mixing versions can still cause conflicts.

Back up KOReader's settings before using or upgrading. There is no sync:
notebooks and notes stay on the device that made them.

## Finding the plugin

- **While reading:** the **Tools** tab → **JustDraw**.
- **In the file browser:** the **Tools** tab → **Notebooks**.

Everything below hangs off those two entries. If you would rather not go through
the menu, KOReader's Gesture Manager lists the plugin's actions under
*JustDraw: toggle drawing*, *toggle eraser*, *undo stroke*, *redo*, *toggle
toolbar*, *open notebooks*, *open last notebook*, *browse document notes* and
*open/close drawing sheet*. Undo, redo and the eraser reach an open notebook
from the file browser as well as from a book; inside the notebook only a
gesture the page does not swallow (two fingers, a multiswipe, a key) can
fire them.

## Drawing over a document

Open a book and choose **Tools → JustDraw → Start drawing**, or select a
passage. KOReader decides whether to show the selection menu. A single word
can open the dictionary, and an automatic highlight can skip the menu.
When the menu appears, JustDraw adds one action. Opening a book leaves the
drawing tools hidden.

- **Draw on a sheet** in an EPUB opens a sheet ready for writing. Use **Stop**
  to pause drawing or ✕ to close the sheet.
- **Show drawing toolbar** in a PDF opens the side toolbar. Tap **Draw** to
  write, **Stop** to read, and ✕ to hide the toolbar. The other buttons are
  **Pen · Eraser · Undo · More**. Hold an icon for its name or the pen for
  its current style and width.

Use the text above the sheet or beside the toolbar as usual. A selection that
starts there still ends in KOReader if you lift your finger over the tools.
Opening JustDraw leaves your existing highlights intact.

**In a PDF or other fixed-layout document,** your ink goes on the current page
and stays with it: turn the page and you get that page's own layer. Manage them
under **JustDraw → Page notes**, which offers *Delete this page note* and
*Delete all page notes*. Page notes work with dewatermark and the white
threshold turned on. Some views cannot hold them: continuous scrolling, reflow,
Auto Straighten, or a zoom too large. In those views **Draw** tells you why and
offers a **drawing sheet** on the page instead. Accept once and that book opens
the sheet without asking; **Settings → Open drawing sheets without asking** turns
this off again. **JustDraw → Drawing sheet** also works in a PDF, with sheets
hung on the page you are on.

**In an EPUB,** a new sheet opened from a selection follows the start of
that passage when you change the font. Select the same start to return to
the note. For another passage on the same page, choose **New sheet at
selection** or pick an existing note. A new sheet stays a draft until you
save ink or explicitly keep it. Closing an untouched draft leaves no note.
**Start drawing** and **Open sheet here** still use your reading position.

In an EPUB, a bar in the margin marks a drawing sheet. A split bar means
several markers overlap, possibly across facing pages. Open **Tools →
JustDraw → Document notes** to choose the one you want.

If KOReader is recalculating pages, choose **Return to reading** and let
the book reload. Use **Tools → JustDraw → Retry selection** or select the
passage again. Close an open sheet or the notes browser to allow the reload.

If saving the first edit fails, use **Retry saving** on the sheet. When the
book has to close with an unsaved draft, JustDraw keeps a temporary recovery
file beside its database. Reopen the book and choose **Tools → JustDraw →
Recover drawing** to restore it as a separate sheet. If storage itself is
unavailable, recover the drawing before quitting KOReader.

The controls sit across the top of the paper. The first row contains
**Draw** and a ✕ that puts the sheet away, with the current pen between them,
then icons for **Pen · Eraser · Edit · Undo · Redo · More**. **More** starts
with *Document notes* and *Sheet height* (**40 % · 70 % · 100 %**); tap or drag
the strip above the icons to resize it directly. **Edit** offers the same
lasso, shapes and paste as a notebook (see [Editing ink](#editing-ink)).

A sheet can become a note of several sheets: **More → Add sheet** adds a blank
one after the last and turns to it. The top row then reads **‹ · 2 / 3 · ›**: the
arrows turn, and tapping the count lists the sheets. The note reopens
on the sheet you last turned to. Deleting a sheet turns to its neighbour.

Because a sheet belongs to a passage and not to a page, you can keep reading
with one open. When the page behind it changes, the sheet's top edge says which
page it belongs to and it stops accepting ink. **JustDraw → Drawing sheet** then
offers both ways out: **Go to this sheet's page**, or **Open a sheet here
instead**.

The settings live one level down, in **JustDraw → Settings**: **Pen style**,
**Pen width**, **Toolbar side** (left or right, for the reader's toolbar; a
sheet keeps its controls on top), **Add JustDraw to the selection menu**,
**Input mode** (*Automatic*, *Stylus* or *Finger*), **Drawing refresh**, **Fast
refresh while drawing** and **Stylus diagnostics**. **Automatic** uses a
supported pen digitizer when available and otherwise takes finger input.
In **Stylus** mode only the pen draws. You can still use your finger to
read in the space above the sheet. To change input mode from the drawing
toolbar, press **Stop** first. The notebook editor has its own input menu.

## Notebooks

1. **Tools → Notebooks** from the file browser, or **JustDraw → Notebooks**
   while reading.
2. The library is a grid of cards: folders first, then notebooks, each with a
   picture of its current page, its title and its number of pages. **New
   notebook** asks for a name and a paper style (*Blank*, *Ruled*, *Narrow
   ruled*, *Squared*, *Dotted*, *Checklist*); the style you chose last time
   is preselected. The page takes the shape of the
   paper under the editor's controls on the screen it is created on, so it
   reaches both edges; on a Kindle Scribe in portrait that is 158 × 179 mm, and
   an export keeps that size. Every page added later has the same shape.
3. The editor fills the screen. A line across the top shows the notebook's
   title, **Page N of M** and the current pen; under it one row of nine icons
   holds **Exit notebook · Pen · Eraser · Edit · Undo · Redo · Previous page ·
   Next page · More**. On the last writable page, a plus lets you add a page.
   If JustDraw cannot tell which page comes next, tap **Retry page lookup**.
   The first tap checks the list. Tap again to turn the page or use the plus.
   Hold an icon to see its name. Physical page keys only turn pages.
4. **More** offers *Go to page…*, *Add page at end*, *Add page after this
   one*, *Paper style* (for this page), *Paper style for all pages*, *Export…*, *Send…* (with LocalSend, see below), *Rename*, *Fast
   refresh while drawing* (the same switch as in the reader menu), *Delete
   page*, *Delete notebook* and the shared pen and refresh settings. The
   checkmark in *Paper style* shows the open page's setting. Choosing a style
   in *Paper style for all pages* applies it to the whole notebook.

If a page fails to load, you can retry, go back to the page you came from
or leave the notebook when your work is safe. A failed load cancels any
pending page deletion. Deleting the page then requires a fresh confirmation.
If a page was created but failed to open, **Retry loading** opens that same
page. When saving fails, retry before leaving the notebook.

### The library

- **Folders** are one level deep. **New folder** makes one; tap a folder to open
  it, and the first card inside is **Back**. Deleting a folder puts its
  notebooks back in the library — it never deletes them.
- **Search** looks for titles across all folders. To return to the previous
  folder, press Back or tap **Clear search** on an empty result. If you create
  a notebook during a search, the form shows where it will go. When you
  return, you can keep the filter or clear it to see that folder.
- **Sort** orders notebooks by *Recently changed*, *Oldest first*, *Title A–Z*
  or *Title Z–A*, and remembers your choice.
- **Hold a card** for its actions: *Rename*, *Move…*, *Duplicate*, *Export…*,
  *Delete* (and *Retry preview* if its picture could not be made).
- **Select** turns taps into choices. Then **Move**, **Duplicate**, **Export**,
  **Delete** (and **Send**) act on everything chosen; actions that do not fit
  the screen are under **More**. Before deletion, check the full titles,
  folders, page counts and identifiers. The identifiers also appear in the
  actions menu so you can distinguish notebooks with the same name.
- A **duplicate** is copied in the background, in small steps, and appears when
  it is complete. Closing its progress box cancels it.
- Pictures are made one at a time, only for the cards on screen, and kept as
  files under KOReader's cache. Returning to the library updates the picture
  to the last saved page. Turning a page leaves the sort order unchanged.

## Editing ink

In a notebook or on a drawing sheet, go to **Edit → Shapes…**. Choose a
line, arrow, square, rectangle, circle, ellipse or triangle. Small, Medium
and Large measure 15, 30 and 60 mm on screen along the shaft or the longest
side. Choose a direction for a line or arrow. **Cancel** leaves your previous
tool and settings alone.

- **Place** opens a single adjustment. Tap for the chosen size or drag
  between two corners or endpoints to draw. A sheet that is too short for
  the preset expands for this session. If you shrink it again, enlarge it
  before placing a shape that would be clipped.
- **Repeat** places a copy each time you lift the pen. Drag to position
  the stamp. Each copy has its own undo step. **Edit → Adjust last shape**
  switches to Lasso with the latest stamp ready to adjust.
- **Lasso** lets you change existing drawings. Tap the outline of a new
  shape to pick it out of handwriting, or draw a loop around ink. Strokes
  with at least half their length inside the loop are selected. When
  several outlines meet, tap **1/2** (or the displayed count) to cycle
  through them. Drag to
  move, choose **Copy**, **Cut** or **Delete**, release with ✕, or tap
  **⤢** to transform the selection.
- **Paste** follows the pen and places one copy when you lift it, then
  returns to the previous tool. You can paste across notebooks and sheets.

### Adjusting a shape or selection

Drag the body to move, a corner to resize or the round handle to rotate.
Drag either end of a line or arrow to change its length and direction.
Tap the measurements to enter a length, width, height, angle, scaling
percentage or stroke width. Use ±90° or ±10% for quick changes. Proportions
start locked. Unlock them to stretch a circle into an ellipse or a square
into a rectangle. **Reset** restores the starting geometry.

Tap **✓** to apply the adjustment in one undo step or **✕** to discard it.
Finish the adjustment before switching tools or pages. Suspension, screen
rotation and switching to the stylus eraser cancel a pending preview.
The eraser end also clears the selection.

Shapes saved with this version retain their handles when reopened.
Older drawings and freehand ink can be transformed using a lasso loop.
Stretching a group unequally along its axes converts its shapes to ordinary
ink. A partial erasure also leaves ordinary ink fragments. Undo restores
the original shapes.

## Document notes

1. **JustDraw → Document notes**, or the toolbar's **More → Document notes**.
2. The list gathers everything in this book — drawing sheets, page notes, older
   ink, and KOReader's own notes, highlights and bookmarks. Each row names its
   page and its kind.
3. **Filter** narrows by type, chapter, page range or annotation text, and sorts
   by document order or last change. **Select** marks rows. While selecting,
   **Delete…** deletes the selected drawings and page notes, all of them or
   none. KOReader's own notes and older ink are kept. **Export…** writes all
   notes, the filtered results or just your selection.
4. Tap a row to open it. You can zoom and pan, and step through the list with
   **Previous note** / **Next note**.
5. From a drawing, **View on page** puts that sheet back over its place in the
   book with drawing off and the panel at 40% height, so you can read around it.
   Press **Draw** to add to it. **Read from here** goes to the same place with
   no panel at all.
6. After **View on page**, a small bar stays with the note: **Show note** (or
   **Go to note**, if you have since read on), **Notes** to return to the list,
   and **Dismiss** to put the bar away. The note is still reachable from
   **JustDraw → Drawing sheet** for the rest of the session.

A drawing note can hold several sheets. From its detail view, **Actions… → Add
sheet at end** extends it and **Organize sheets…** reorders them.

## Pens and erasing

Six styles, each in **Thin**, **Medium** or **Thick**: **Round ink** (the
default until you choose another; where only the original direct ink exists it
draws as the ink pen), **Ink pen**, **Graphite**, **Marker**, **Highlighter** and **Textured
graphite**. The highlighter is black at 20% opacity and leaves the text under it
readable. Your choice is shared between notebooks and documents, and so is
the **Eraser** size on the same panel: **Small**, **Medium** or **Large**.

Open **More → Pen settings** to change style and width together, or tap the
**Pen** button when it is already selected. Tapping **Pen** while the eraser is
active switches back to the pen. On narrow sheets the toolbar shortens the
style name to keep the width legible. Hold **Pen** to see the full label.

The tool, width and eraser size stay fixed until you lift the pen. If you
select another tool while drawing, the new choice applies to your next
stroke. Dragging onto the sheet header ends the stroke. Lift before drawing
again. A hardware eraser works temporarily and preserves the selected tool.

The eraser removes ink where you drag it. Crossing the middle of a stroke cuts
it in two, and the surviving pieces stay exactly where they were. In notebooks
and on drawing sheets **Undo** and **Redo** step back and forth through strokes,
erasing and edits; on page notes over a PDF, **Undo** removes your last stroke.

On a very dense page the eraser may reach the limit of the save queue.
JustDraw keeps the completed cuts and tells you when some ink remains.
Wait for saving to finish, then erase the remaining strokes.

## Recovering unsaved edits

If saving fails, retry before closing. For a previously saved sheet, PDF
page ink or a notebook page, JustDraw also tries to keep the pending edits
beside the database in a folder ending in `.sqlite3.pending`. This includes
cuts and complete erasures. Reopen the book or enter **Notebooks** from
the reader or file manager and choose **Recover drawing**. **Later** keeps
the affected page or sheet read-only until the next opening. The first edit
of a new selection draft has its own recovery command described above.

Recovery checks the original drawing and its revision. If the drawing has
changed or verification fails, JustDraw keeps the copy. Keep that folder
with the matching database when making backups. If the device also refuses
the recovery file, free space and retry before quitting KOReader. A copy
held only in memory cannot survive process termination.

Before exporting or duplicating, recover the pending edits for the pages
you want to include. If JustDraw cannot read the recovery folder, check
permissions and free space before trying again. A damaged selection draft
can be **kept separately**. This moves the original file to a name ending
in `.draft.damaged-N` beside the database and lets you start a new sheet.
Older drafts need explicit confirmation because they have no checksum.

The document database upgrades to schema 7 and notebooks to schema 5.
JustDraw verifies a backup of the previous database before migrating.
Allow space for a full temporary copy. Newly written stroke chunks have
checksums. Existing chunks keep their original bytes and are checked
against the stroke bounds. Keep each database and its recovery files
together. Older versions that check the schema open the upgraded
database read-only.

### Backing up and moving your drawings

1. Save your work, resolve any recovery prompts you can, and quit KOReader
   completely before copying files. Keep the original installation intact.
2. In KOReader's data directory, copy the JustDraw files in `settings/`.
   Keep `justdraw.sqlite3` (book notes) and `justdraw-notebooks.sqlite3`
   (notebooks), including any files or directories starting with those
   names, such as `.pending`, drafts and SQLite journals. Older installations
   may use `fingerink.sqlite3` and `fingerink-notebooks.sqlite3`. Preserve
   the names in use. Copy the original books and their KOReader metadata
   too, including any `.sdr` directories. Legacy ink lives in those settings.
3. With KOReader closed on the destination, restore the files to the matching
   locations in a fresh profile. Avoid merging databases or replacing another
   collection of drawings. Use a compatible plugin version.
4. Reopen a book and its notes, check the order of several notebook pages
   and confirm that an edit survives reopening. Keep the original backup
   until you have verified the restored copy.

## Export

Anything you draw can be written out as PDF, PNG or JPEG, into a folder you
choose. The entry is always **Export…** — in the JustDraw menu while reading, in
a notebook's **More** menu, in the library (hold a card, or select several),
and in the document notes list.

**Notebooks can also be exported as Xournal++ (`.xopp`)**, which keeps every
stroke as an editable vector. Before exporting you are told what Xournal++
approximates: the highlighter is darker there (50 % instead of 20 %), textured
strokes lose their grain, the legacy marker becomes a light-gray pen, strokes
get round ends, narrow ruled and checklist paper become ruled, and paper
spacing is Xournal++'s own. For a faithful picture, use PDF.

Depending on where you start it, you can export the page you are on, one sheet,
one notebook or one page of it, or every note in the book. For PDFs the notes
list also offers **Annotated pages as images…** and **Complete document as
images…**; for EPUB, **Complete EPUB with notes appendix…**.

In a PDF, the export dialog also offers **Include the book's pages**. Each page
that has notes is then exported once, clean, before its notes. The choice
applies to that export only.

Output is a picture of your ink, not editable vectors. If the folder looks too
full you are asked before anything is written, and leftovers from an interrupted
export are offered for deletion.

## Sending with LocalSend

If the [LocalSend plugin](https://github.com/kaikozlov/localsend.koplugin) is
installed and working, **Send…** appears in a notebook's **More** menu and as
**Send** in the library's selection mode. Choose *PDF* or *Xournal++*; JustDraw
exports first, then opens LocalSend's own device picker with the file (or,
for several notebooks, a folder holding them). From there LocalSend shows the
transfer and its result — JustDraw only says that LocalSend is open. If one
export fails, nothing is sent until you retry or cancel. Without LocalSend,
there is no Send button.

Files prepared for sending are kept under KOReader's cache in
`justdraw-send`, and removed only after a day, by a later session, and only the
ones JustDraw itself wrote. If that folder fills up, JustDraw asks before
deleting the sends of earlier sessions to make room — never one from the
current session.

## Language

JustDraw's own texts follow KOReader's language. Spanish is included; any other
language shows KOReader's translation where it has one, and English otherwise.

## Troubleshooting

**Ink trails behind the pen.** Open **More → Drawing refresh** and pick a
shorter interval — 20, 33, 50, 75, 100, 150 or 200 milliseconds between
grayscale screen updates. 100 ms is the default. Try 75 or 50 first, and go back
up if strokes start to look erratic.

**Palm marks, or a pen that erases on its own.** Some devices report a rejected
touch with the same code KOReader uses for the stylus eraser, so a resting hand
can reach the same path as a pen. JustDraw trusts only the digitizer's own input
slot; a stylus-shaped touch anywhere else is treated as a palm and does nothing.

**A button flashes but does nothing.** Actions are refused while a contact is
still on the glass. Lift the pen *and* your hand, then try again.

**Strokes with corners you did not draw.** When the device cannot keep up with
the pen, the kernel throws input away. JustDraw ends the stroke there rather
than joining it to what comes next, so you lose the rest of one stroke instead
of getting a line across the page.

**"Turn off continuous scrolling / reflow / page optimisation to draw page
notes".** Page notes work only in single-page mode on an unmodified page. With
those settings on, what is on screen is no longer the page the notes were drawn
on, so they are hidden rather than shown in the wrong place. Nothing is lost —
turn the setting off and they come back.

### Reporting a problem

**JustDraw → Settings → Stylus diagnostics** records a short trace of the plugin's pen
decisions into KOReader's log, then stops on its own. If you also switch
KOReader's own debug logging on, switch it off again once you have reproduced
the problem: it records all raw input and grows very quickly.

Traces contain coordinates only — never the name or the contents of a document
or a notebook. Stylus behaviour is device behaviour, so if something here does
not match what your reader does, the log is the useful thing to attach.

## Development

Run the test suite from the repository root:

```sh
luajit test.lua
```

Some checks need a real KOReader build instead, because they exercise the actual
widgets, SQLite and PDF code. They live in `justdraw.koplugin/tests/`. Any
Linux build of KOReader v2026.07 or newer works; the release tarball needs no
compiling:

```sh
curl -LO https://github.com/koreader/koreader/releases/download/v2026.07.1/koreader-linux-x86_64-v2026.07.1.tar.xz
tar xf koreader-linux-x86_64-v2026.07.1.tar.xz
cd lib/koreader
```

From there, `tests/buttons_native.lua` presses every button and menu entry of
the side toolbar, a drawing sheet, the notebook library and the notebook
editor, and checks what each one did and that nothing it opened stays open. It
needs `sample.pdf` and `juliet.epub` from
[koreader/test-data](https://github.com/koreader/test-data):

```sh
SDL_VIDEODRIVER=dummy JUSTDRAW_PDF=/path/to/sample.pdf JUSTDRAW_EPUB=/path/to/juliet.epub \
  ./luajit /path/to/justdraw.koplugin/tests/buttons_native.lua
```

`JUSTDRAW_SHOTS=1` also saves a picture of every dialog it opens. The same
check runs in CI. What each button is expected to do is listed in
`justdraw.koplugin/tests/buttons_plan.md`.

To try the plugin by hand in the emulator, link it into a data directory of
its own and start the reader there:

```sh
mkdir -p /tmp/ko-home/plugins
ln -s /path/to/justdraw.koplugin /tmp/ko-home/plugins/
KO_HOME=/tmp/ko-home ./reader.lua /path/to/sample.pdf
```

The mouse is a finger. The **Automatic** input mode draws with it; pick
**Stylus** only with a graphics tablet.

## Origin and license

JustDraw began as a fork of
[Finger Ink](https://github.com/SMUsamaShah/fingerink.koplugin) and is
distributed under the same terms: **AGPL-3.0**, version 3 only, not "or later".
The `LICENSE` file is the upstream one, byte for byte. That is also KOReader's
own license.

The copyleft applies: if you distribute JustDraw, or a modified version of it,
you have to offer the corresponding source under the AGPL as well.
