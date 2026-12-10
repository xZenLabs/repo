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

# v1.8.9 · 2026-11-18

## Added

- Edge swipe gestures in panel views (off by default). Enable in Meguru → Settings → Edge swipe gestures in panel views. by @Charliechin in #15
- "Meguru: toggle panel view" action, bindable to a gesture, quick menu or remote button. by @Charliechin in #17

## Fixed

- Panel Cut and Pan & Zoom now follow the Reading direction. by @Charliechin in #14
- Bluetooth remote page buttons now work in Panel Cut and Pan & Zoom. by @Charliechin in #16

## New contributors

- @Charliechin made their first contribution in #14

**Full Changelog**: https://github.com/Craftwork2720/meguru/compare/v1.8.7...v1.8.9
