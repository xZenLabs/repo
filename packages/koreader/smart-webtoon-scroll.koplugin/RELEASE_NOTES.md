# v0.3.2 · 2026-12-24

## Smart Webtoon Scroll v0.3.2

### New
- **Crop empty sides of single panels** (on by default): when one whole panel is on screen, it is enlarged by up to 18%.
- Visual debug shows the crop box and zoom, or why no crop was applied.
- New setting menu 
- Added preset menu 

### Notes
- Works on white or black backgrounds. No crop when Fit-to-Height is in use or another panel is visible.

### Install
Extract the zip into KOReader's `plugins` folder, replace the old `smartwebtoonscroll.koplugin`, then restart KOReader.

# v0.3.1 · 2026-12-24

Smart Webtoon Scroll v0.3.1
Fixed
Panels no longer lose a thin strip at the top (balloon tips, hair and other fine details were treated as blank space).
Improved
Previous returns to the exact screen you came from, including Fit-to-Height.
New
Visual debug (off by default): shows the separators found, where the next jump lands and whether Fit was applied.
Top margin (px) setting, default 3.
Notes
Blank-area analysis now checks every column, so it may be slightly slower.
Pages with noisy or speckled backgrounds may yield fewer separators.
Install

Extract the zip into KOReader's plugins folder, replace the old smartwebtoonscroll.koplugin, then restart KOReader.

# v0.3 · 2026-12-23

Improved the search for interruptions and added a jump-to option.
Enhanced the "back" page functionality by remembering previous positions.

# v0.2.7.24 · 2026-09-30

Smart Webtoon Scroll v0.2.7.24
This release improves the reading experience on different screen aspect ratios and makes the interface cleaner and easier to use.
✨ What's New
- Full Viewport Adaptive Background
  - Smart Webtoon Scroll now analyzes the visible content and automatically chooses a black or white background.
  - The selected color is applied to the entire screen, not just the side margins.
  - Fixes mismatched white/black areas when using Fit-to-Height or Sidebar.
  - Produces a much more seamless result with dark webtoon scenes.
- Symmetric Sidebar Mode
  - Optional sidebar for wide and 3:2 displays.
  - Adjustable from 1–20%.
  - Space is distributed equally between the left and right sides, keeping the webtoon centered.
- Compact Settings
  - Shorter and cleaner setting labels.
  - Easier to use on smaller displays.
  - Settings remain vertically scrollable when they don't fit on screen.
- Configurable Render Preload
  - Choose how many upcoming pages are pre-rendered for smoother navigation.
📖 Improved Chapter Navigation
- Reaching the final Smart Screen can transition directly to the next CBZ/chapter.
- Pressing Previous from the first Smart Screen opens the previous chapter.
- When returning to the previous chapter, Smart Webtoon Scroll automatically restores its last Smart Screen, instead of starting from the top.
⚡ Performance
The adaptive full-screen background uses the existing lightweight edge analysis and a single viewport fill before rendering, so it adds negligible overhead during normal reading.
🔄 Upgrade
v0.2.7.24 is the new recommended stable build.
It includes all improvements introduced since v0.2.7.10 while keeping Smart Webtoon Scroll focused on lightweight, continuous webtoon reading.

# v0.2.7.21 · 2026-09-30

Smart Webtoon Scroll v0.2.7.21
This release focuses on smoother chapter navigation, better support for wider displays, and a more seamless webtoon reading experience.
What's new
- Seamless next-chapter navigation
  Reaching the end of the webtoon strip now transitions correctly to the next CBZ/chapter.
- Previous chapter navigation
  Pressing Previous from the very beginning of a chapter now opens the previous CBZ automatically.
- Return to the correct position
  When moving back to the previous chapter, Smart Webtoon Scroll automatically positions you at its last Smart Screen, instead of opening it from the beginning.
- Symmetric Sidebar mode
  Added an optional sidebar for wider displays, especially useful on 3:2 screens where full-width webtoons can feel too large.
  Sidebar width is configurable from 1–20% and is distributed equally on both sides, keeping the webtoon centered.
- Configurable Render Preload
  Choose how many upcoming pages should be preloaded for smoother navigation.
Improvements
- Cleaner chapter-boundary handling.
- Better continuity between CBZ files.
- Sidebar-aware rendering and layout.
- Maintains automatic black/white side-background handling.
- No additional heavy image processing during normal scrolling.
Reading flow
Previous chapter ← Smart Webtoon Scroll → Next chapter
Chapter navigation now behaves much more like one continuous webtoon, even when the content is split across multiple CBZ files.
Recommended upgrade from v0.2.7.10.
