# v1.7.0 · 2027-01-01

Faster books and library, and no more frozen screens. The first time you open the library after a start takes less than half as long, and fast taps are safe.

| | 1.6.2 | 1.7.0 | |
|---|---|---|---|
| Library, first time after a start | 47 ms | 18 ms | **2.6x faster** |
| Opening a book, with the opening card | 66 ms | 54 ms | **17% faster** |
| Start and open the library | 236 ms | 206 ms | **13% faster** |

Medians on a computer with a library of 2,692 books. An e-reader is slower in both columns.

### Changed

- **The library opens much faster the first time after a start.** Folder counts and the first covers are remembered between starts.
- **Books open faster with the opening card on.** KOReader's "Opening file" message no longer covers the card for books in folders.
- **Home appears sooner when you leave a book.** Your progress is saved right after home is shown.
- **Lighter library pages**, a quicker "recent" order in big libraries and less memory used after a start.

### Fixed

- **The screen could freeze until the device was restarted.** A book opened, or the device put to sleep, while a notice was showing (the payout after reading, for example) could end up under a hidden CyberUI window that took every touch.
- **Quick taps no longer open a book twice**, or press something on a screen that was not drawn yet.
- **A damaged book cover cache no longer stops KOReader from starting**, and damaged files of CyberUI's own are made again.
- **After midnight, "today" stayed yesterday** on home until KOReader was restarted.
- **Older grey screens in night mode:** pressing something as wide as the screen could crash KOReader.

# v1.6.2 · 2026-12-30

Clearer icons in the Ink Away menu.

### Fixed

- **Icons in the Ink Away menu were hard to tell apart.** Annotations, the screenshot and the notebooks have icons that say what they open, and an option CyberUI doesn't know shows Ink Away's own icon in place of the pen.

# v1.6.1 · 2026-12-25

KOReader's text editor works again, search windows take taps with the keyboard open, and search results are clean.

### Fixed

- **The keyboard did nothing in KOReader's text editor**, HIDE included: the editor lay over it and took every tap.
- **Save and Reset stayed grey in the text editor** after an edit, and the line number button was blank.
- **Windows with check boxes ignored taps while the keyboard was open**, such as the search in a book or the editor's Find.
- **Search results showed boxes** at the start of each line and around the found word. The found word is bold now.

# v1.6.0 · 2026-12-15

Fairer gigs for short pages, Rakuyomi's covers, and fixes from your reports.

### Changed

- **Short pages count by their own words.** A page of dialogue or the end of a chapter used to need as long as an average page of the book to count toward eddies. Now it needs only the time its own words take, and full pages count as before. The check runs after the page has turned, so page turns stay as fast.

### Fixed

- **KOReader crashed on a tap in the top left corner** while another window was over home: the touch reached the file browser hidden underneath.
- **KOReader crashed when going home** just as a picture opened over the book.
- **Rakuyomi's library and search show their covers**, as rows or as a grid, following the view chosen in Rakuyomi.
- **Rakuyomi's download bar moves** with the chapters downloaded.
- **A long press in a text field** opens KOReader's clipboard window again, to paste, copy or select.

# v1.5.0 · 2026-11-23

Speed everywhere: starts, book opens and closes, library pages and sorting, with the jack-in card up the moment you tap. Also the eddies on every book's dossier, and the fixes that were waiting as 1.4.1.

### Added

- **Switching to SolarUI asks first**, so a stray tap never swaps the whole look.
- **Every book's dossier shows its eddies**: a bar of its ten payouts and the finish, what it has paid out of its price, the next payout, what is still to earn, and how its pages are counting (tap it to see the rule), compact enough to leave the synopsis its room. The Gigs page's Active tab now lists every book that is paying, not only gigs, each with the same bar.
- **Long press on the < and > of a list** goes to its first or last page.

### Changed

- **Faster everywhere.** Closing a book back to home no longer rebuilds KOReader's file browser hidden under it (nor lets CoverBrowser extract covers for it): the browser lists its folder only when it is actually shown. Opening a book draws only the jack-in card, which now goes up the moment you tap, before KOReader even looks the book up, and stays until the book appears. Turning library pages no longer sorts the whole folder again, and KOReader starts to home sooner: fewer modules load at start, CyberUI's own are kept compiled (together in one file) after their first load, icons are drawn from saved copies, and the home screen shows the last counts until the library has been looked through. Changing the sort order is about a third quicker, page turns redraw less, a book reopened shows its cover on the jack-in card without drawing it again, and opening a book from home no longer sets off a needless full memory clean-up a moment later. Going Home while home is already shown no longer redraws it (and flashes the screen) unless something on it changed. Less memory too.
- **Pages count by how much is on them, not by a fixed 15 seconds.** A book is measured once when it opens, and a page counts once its words could have been read, even very fast: in a large font or at a quick pace, pages count in a couple of seconds, while flipping through still pays nothing. Comics and scans count by your own pace in that book. Page turns do no extra work.

### Fixed

- **KOReader opened to the plain file browser instead of CyberUI** after a KOReader update or on a fresh install (CoverBrowser's "database updated" notice at start left the file browser on top of home), and the top menu did not open until a book was closed.
- **KOReader crashed** when going home from a book while the top menu waited for a plugin's window (Reading style, for one), and the top menu could stop opening in books after changing such a plugin's settings.
- **The page turn keys did nothing in styled lists**, such as Rakuyomi's chapters, history or the table of contents.
- **A swipe down closes a styled list** again, as it does in KOReader.
- **KOReader crashed when opening System, About** on newer KOReader versions, whose QR codes are made differently now.
- **Progress under covers in the library** now fills to the exact share; it showed only empty or full.
