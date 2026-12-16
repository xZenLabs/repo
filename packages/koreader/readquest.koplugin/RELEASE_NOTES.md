# v3.9.2 · 2026-12-16

- Instant Update Check on Wi-Fi: Automatically checks for new releases as soon as you connect to Wi-Fi on the Home screen, without waiting for the 24-hour cycle.
- Clean Update Prompt: Displays a popup with two clear options—Install and Skip this version. Skipped versions won't prompt again, while newer releases will still notify you normally.
- Non-Intrusive While Reading: If Wi-Fi connects while you are reading a book, the update notification waits until you return to Home.
- 8-Step Left-Edge Brightness: Swipe up or down along the left edge to step through 8 fixed brightness levels (5%, 10%, 20%, 35%, 50%, 70%, 85%, 100%) for smoother, lower-latency adjustments on E-Ink screens.
- Respects Your Setup: Preserves any custom left-edge gestures you have already configured, and automatically syncs with the actual brightness level if adjusted via Quick Controls or other buttons.
- Better Battery Efficiency: Pauses background sync tasks when leaving Home/Book Collection and resumes them when you return.

# v3.9.0 · 2026-12-15

ReadQuest 3.9.0 – Release Notes

Updates since 3.8.11

- 4-inch Reading Mode: Narrows the reading content area to simulate a mini e-reader.
- Decorative Backgrounds: Replaced the previous backgrounds with a new collection of 11 designs.
- Automatic Reading Area: The text area is dynamically adjusted to the central white space of each background instead of using a fixed 4-inch width.
- Image Optimization: Background artwork is embedded directly in Lua modules; no separate image files are required.
- Night Mode: Fixed inverted background rendering when Night Mode is enabled.
- Background Selection Fix: Fixed an issue that caused KOReader to exit when selecting a background.
- Quick Controls: Expanded the downward-swipe detection area to open Quick Controls, improving gesture compatibility with Kindle Oasis 3.

Functionality Preservation

Existing reading page calculations, EXP, levels, Reader Passport, and reading statistics mechanisms remain unchanged.

# v3.8.11 · 2026-12-13

### 1. Home and Title Bar
* **Shared layout (6 Home modes):** Removed the leading book icon, shifted the ReadQuest/layout label left; placed the LV/rank card at the far right with **Settings** and **Theme** right beside it.
* **Clock, date & battery:** Enlarged clock to 24pt, moved date below time, added a vertical divider after ReadQuest, and moved the group closer to the identity without overlap. Kept battery icon/percentage slots (showing `--%` if unavailable).
* **Immersive & Classic:** Added white-outlined Settings/Theme pills in immersive Home mode; removed the duplicate Theme button from the Classic toolbar.
* **Swipe hint & navigation:** Enlarged the down-chevron/notch hint below the title bar for Quick Controls (swipe gesture unchanged). Moved Settings to the title bar and filtered out legacy Settings/gear shortcuts from Home navigation (including saved entries).

### 2. Gallery, Book Covers & Tree Home
* **Gallery:** When titles/authors are hidden, reduced outer margins and inter-cover gaps to ~1dp so covers fill most of each cell while keeping aspect ratio and spine styling. Kept the 4×3 grid (12 covers/page) and reserved space when metadata is visible.
* **Icon buttons:** Removed backgrounds and borders on icon-only Home/toolbar/navigation buttons while preserving hit targets and disabled states.
* **Tree Home:** Enlarged small shelf covers by ~30%, then ~10% more over that adjusted size, with shelf-width and vertical-clearance caps to prevent overflow or overlap.

### 3. Book Collection, Pinned Tags & Selected Book Panel
* **Pinned Tags & Genres:** Raised the pin limit from 4 to 5 across selection, normalization, save/load, and sidebar rendering. Compacted filter rows and adjusted the Selected Book panel when all 5 show in the portrait sidebar.
* **Action dock & covers:** Reworked the 5-button dock (*Open, Like, TBR, Edit, Hide*) so it never overlaps cover, progress, or metadata. When titles/authors are hidden, removed the fixed cover-width cap and sized covers to the available cell without overflow into adjacent cells.
* **Info panel:** Removed the redundant bottom horizontal rule in the Selected Book panel.

### 4. Shortcuts & Quick Controls
* **Home shortcuts:** Increased visible Home navigation shortcuts from 3 to 4, then up to 5; extra items remain accessible via the expanded shortcut-management entry.
* **Built-in Sleep shortcut:** Added **Sleep** under *Home & Navigation* using KOReader's `UIManager:suspend()`, preventing duplicates and keeping Home on the stack to resume after wake.
* **Quick Controls:** Swipe-down gesture is unchanged; the arrow is purely a visual hint.

### 5. Weekly Challenge Recap & Popups
* **Weekly recap:** Replaced multi-page weekly challenge reports with a single card/page keeping pages read, reading time, active days, book count, up to 5 objective progress bars, and rewards; removed Previous/Next buttons and kept close.
* **Popup height:** Capped max height at 70% of the screen **only** for the weekly recap popup; all other popups keep their existing sizing and layout.

# v3.8.2 · 2026-12-09

- Home repaint fix after popup dismissal, while keeping toast and cover feedback regional.
- Automatic offline update checks no longer trigger KOReader's Wi-Fi enable prompt; manual checks remain user-initiated.
- Startup optimization using the saved library cache, deferred post-paint directory fingerprint and timing diagnostics.
- Top 5 genres in weekly/monthly/yearly Reading Summary and Reading Calendar.
- Annual Highlights Recap for January 1 through December 25 inclusive.
- Refined Reading Summary/Calendar layout, with up to four completed-book cards per page.

# v3.8.1 · 2026-12-08

ReadQuest 3.8.1 — Focus Reading layout refinement
This update continues the existing 3.8.1 build, preserving its previous changes while refining Focus Reading sizing, proportions and book information.
Layout and sizing
Hide the legacy floating status strip at the very top of Focus Reading, preventing a duplicate time/battery/Palette row from overlapping the new header.
Keep one dedicated status row below the clock, as in the design: FOCUS READING label, battery percentage and Palette control.
Reduce the large clock and fit its font to the available width so both hours and minutes remain visible.
Reduce the solar date, lunar date and Can Chi year labels so the full text fits.
Reduce the FOCUS READING status label size.
Split the body into a 70/30 layout: 70% of the width for the book cover and 30% for the progress/statistics column.
Reduce the progress ring, statistics heading, labels and values to fit the narrower right column.
Add the book title and author below the cover. The title is limited to two lines and long titles end with an ellipsis.
Next-book selection
When the current title is completed, Focus Reading advances to the unfinished title read most recently.
If no unfinished title remains, it selects the newest-added unread title.
Below the current book's progress ring, it previews the next title and its progress percentage.
Selection uses the complete library within the configured Home folder, independent of transient tabs or filters.
