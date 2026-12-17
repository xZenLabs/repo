# v1.9.0 · 2026-12-17

# v1.9.0

The Info button now shows your reading progress, and panel detection is more reliable on difficult pages.

## Added

- **Progress ring on the Info button:** see how far you are in the book without opening the popup.
- **Go to page from Info:** tap the page line or progress bar to open Go to page.
- **Auto-crop removes the `« READ THIS WAY «` marker** above the panels. Titles and credits stay.

## Improved

- **Panel detection:** panels are now split correctly on pages with skewed gutters, drawn borders and dark backgrounds.

## Fixed

- Captions and text blocks are no longer detected as panels.
- Panels on skewed pages are no longer read in the wrong order.
- Page numbers below wide captions or artwork are now removed correctly.

**Full Changelog**: https://github.com/Craftwork2720/meguru/compare/v1.8.13...v1.9.0

# v1.8.13 · 2026-12-10

[Magnifier](https://github.com/Craftwork2720/magnifier.koplugin), my new plugin, uses the long-press, so Meguru's panel view can now open on a different gesture. You can pick a long-press or a two-finger tap, the same choice [Panels+](https://github.com/KristanLaimon/PanelsPlus) already offers.

## Added

- **Open panels with:** long-press or two-finger tap (Meguru → Settings → Open panels with). With the two-finger tap selected, the long-press is free for another plugin, such as Magnifier.

## Changed

- Panels+ now appears in the Panel view row whenever both plugins open on the same gesture, not only on long-press. If both are set to the two-finger tap, the row's current choice decides which one opens.

**Full Changelog**: https://github.com/Craftwork2720/meguru/compare/v1.8.11...v1.8.13

# v1.8.12 · 2026-12-10

This release's notes are included in [v1.8.13](https://github.com/Craftwork2720/meguru/releases/tag/v1.8.13), together with a follow-up fix.

# v1.8.11 · 2026-12-03

## Fixed

- CBZ books now send the series number from ComicInfo.xml to KOReader, so the library can be sorted by series and volume. Books scanned before this update need "Extract and cache book information" with Refresh.

**Full Changelog**: https://github.com/Craftwork2720/meguru/compare/v1.8.10...v1.8.11

# v1.8.10 · 2026-11-27

## Added

- Setting "Exclude from reading statistics" (Meguru → Settings, off by default). When enabled, everything read in Meguru is left out of KOReader's statistics: no reading time, page turns or sessions are recorded. Books opened outside Meguru are not affected.

## Fixed

- Fixed a crash when long-pressing a page that failed to load.
- Fixed a page being stretched to fill the screen after a retry following a load error ([#18](https://github.com/Craftwork2720/meguru/issues/18)).
- Fixed a two-page spread mixing one-page and two-page layouts after a retry following a load error.

**Full Changelog**: https://github.com/Craftwork2720/meguru/compare/v1.8.9...v1.8.10
