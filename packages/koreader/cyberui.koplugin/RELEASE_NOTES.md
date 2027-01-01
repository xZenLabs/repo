# v1.7.1 · 2027-01-01

Updating from inside CyberUI no longer closes KOReader.

### Fixed

- **Updating from System could close KOReader** right after the new version was installed. The update itself was fine and nothing was lost: opening KOReader again was enough. Updating to this version from 1.3.0 or later is safe. From an older one, choose to restart right away.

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
