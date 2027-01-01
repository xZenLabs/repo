# v1.2.0 · 2027-01-01

The speed release. SolarUI starts 2.5 times faster, goes home from a book 5 times faster and uses far less memory. The freezes and crashes you reported are fixed too.

| | 1.1.2 | 1.2.0 | |
|---|---|---|---|
| Start | 431 ms | 171 ms | **2.5x faster** |
| Leaving a book | 115 ms | 23 ms | **4.9x faster** |
| Next library page | 45 ms | 12 ms | **3.7x faster** |
| Search, first letters | 255 ms | 62 ms | **4.1x faster** |
| Search, each letter after | 97 ms | 12 ms | **8.5x faster** |
| Memory at home | 43 MB | 20 MB | **less than half** |
| Memory in a book | 83 MB | 51 MB | **39% less** |

Medians of five runs on a computer with a library of 2,692 books. An e-reader is slower in both columns.

### Changed

- **Starts much faster.** Artwork is kept ready between starts, and statistics are not added up from the beginning every time.
- **Home appears sooner when you leave a book**, and your progress is saved right after.
- **The library stays quick with thousands of books.** Search, sorting and groups answer faster, and the next page is ready before you turn to it.
- **Covers of new books appear as they are read**, the page you are looking at first. They used to wait until all of them were done.
- **Only what changed is drawn again** for a tap, a notice, a slider or the clock, so less of the screen flashes.
- **Uses much less memory**, which leaves more for your book.

### Fixed

- **The screen could freeze until the device was restarted.** A book opened, or the device put to sleep, while a notice was showing could end up under a hidden SolarUI window that took every touch.
- **Quick taps no longer open a book twice**, press something on a screen that was not drawn yet, or crash KOReader's picture viewer.
- **Deleted books count in the reading goal** when KOReader kept their details, also those deleted before 1.1.1.
- **The companion's quotes from your highlights** never appeared. They do.
- **After midnight, "today" stayed yesterday** on home and in the garden until KOReader was restarted.
- **Covers changed in KOReader or in another plugin** show their new picture.
- **A damaged cache file** is made again by itself, and a damaged book cover cache no longer slows every screen down.
- **Older grey screens in night mode:** pressing something as wide as the screen could crash KOReader.

# v1.1.2 · 2026-12-30

A clear icon for every option in the Ink Away menu.

### Fixed

- **Split screen, Board, Annotations and Flashcards in the Ink Away menu all showed the pen.** Every option has an icon of its own that says what it opens, and one SolarUI doesn't know shows Ink Away's own icon.

# v1.1.1 · 2026-12-25

Quick to open with a big library, a reading goal that keeps deleted books, Cyrillic and Greek keyboards, and KOReader's text editor working again.

### Added

- **Russian, Ukrainian, Bulgarian, Serbian and Greek keyboards** in SolarUI's own text fields. It opens with the one KOReader uses, and a key switches between them.

### Fixed

- **SolarUI could be very slow to open, or look frozen, with many books:** home read the whole library before showing anything. It shows first and looks through the library afterwards, a little at a time.
- **Finished books you delete still count** in the year's goal and the garden. Tap one on the Goal shelf to stop counting it.
- **A damaged book cover cache** no longer stops SolarUI from opening, and if home cannot open, KOReader still starts.
- **Searching the library** finds titles in any alphabet whatever their capitals.
- **The keyboard did nothing in KOReader's text editor**, Hide included: the editor lay over it and took every tap.
- **Save and Reset stayed grey in the text editor** after an edit, and the line number button was blank.
- **Windows with check boxes ignored taps while the keyboard was open**, such as the search in a book or the editor's Find.
- **Search results showed boxes** at the start of each line and around the found word. The found word is bold now.

# v1.1.0 · 2026-12-15

Arched covers for series and folders, Rakuyomi's covers, and fixes from your reports.

### Fixed

- **Folders and series in the library have arched covers** like the books; the front cover's square corners showed over the sheets behind it.
- **The top menu in a book could stop opening** after changing some plugins' settings (Reading style, for one), and KOReader could crash when going home from there.
- **The page turn keys did nothing in styled lists**, such as history or the table of contents, and a swipe down closes a styled list again, as it does in KOReader.
- **KOReader opened to the plain file browser instead of SolarUI** after a KOReader update or on a fresh install.
- **KOReader crashed on a tap in the top left corner** while another window was over home: the touch reached the file browser hidden underneath.
- **KOReader crashed when going home** just as a picture opened over the book.
- **Rakuyomi's library and search show their covers**, as rows or as a grid, following the view chosen in Rakuyomi.
- **Rakuyomi's download bar moves** with the chapters downloaded.
- **A long press in a text field** opens KOReader's clipboard window again, to paste, copy or select.

# v1.0.3 · 2026-11-23


A black and white mode for screens without colour, fixes from your reports, and a white page for the Custom scheme.

### Added

- **Black and white:** everything in ink and page only, the drawings as clean ink outlines, for screens without colour (Settings, Look). The garden keeps its colours unless you turn it black and white too. Yüzsüz keeps her own fur either way.
- **Custom scheme paper:** cream, white or mist in light mode, and a forest, black or slate page in dark mode (Settings, Look, with Custom chosen).
- **Switching to CyberUI asks first**, so a stray tap never swaps the whole look.

### Fixed

- **Translations were missing from the release download**, so SolarUI showed in English whatever KOReader's language. All ten languages now ship: Deutsch, Ελληνικά, Español, Français, Italiano, Polski, Português (Brasil), Português (Portugal), Русский and Türkçe.
- **Home's books this year** now counts the books you finished this year, the same number as the reading log's Goal tab.
- **KOReader crashed when opening Settings, About** on newer KOReader versions, whose QR codes are made differently now.
- **White boxes round the clock, the top bar and the garden's animals** on e-ink screens: those parts now refresh without losing the page's colours.
