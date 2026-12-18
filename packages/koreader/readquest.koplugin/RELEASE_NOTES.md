# v3.9.7 · 2026-12-18

1. [ ] Home (long-press cover): Menu for Details, Mark finished (sync ReadQuest), Reset data (pick progress/bookmarks/highlights/notes/cover/metadata), Delete file (separate confirm, block invalid paths & open books), Cancel.
2. [ ] Quick Controls: Page bookmark markers (excluding highlights/notes) on scrubber; tap to jump to exact XPointer.
3. [ ] Weekly challenges: No in-reading toasts; recap queued on Home after completion; new week adds prior pass/progress line.
4. [ ] Left-edge brightness: Swipe in 0–100% steps (10% increments).

# v3.9.5 · 2026-12-17

1. Fixes swiping down ppw6, Oasis.
2. New Custom Sleep

# v3.9.3 · 2026-12-16

Add sleep screen options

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
