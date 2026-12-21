# v1.10.1 · 2026-12-21

## Fixes

- **ZenOS panel view crash:** opening panel view with ZenOS 4.4.2 could fail with a `switchToImageNum` nil error. The viewer is now created directly, so ZenOS's popup can't replace it.
- **Two-finger tap:** the gesture zone is installed as soon as the book opens, instead of waiting for the reader-ready event.
- **Panels+:** the *Panel view* setting (a Meguru view or `panels+`) now applies regardless of which plugin loads first.
- **FloatDict conflict:** the zip reader isolates its zlib symbols, fixing the `inflateInit2_` error when both plugins are enabled.

## Changes

- **Meguru's own bottom menu:** the bottom gesture opens Meguru's menu (four tabs and info) instead of KOReader's config dialog. Under ZenOS, *Reader controls* no longer lists MuPDF-only options that Meguru can't use.

Thanks to @joaoa-casagrande for the detailed report (#21).

# v1.10.0 · 2026-12-20

## Maki support

Meguru now streams from [Maki](https://github.com/OrbitMPGH/Maki) over OPDS alongside Kavita, Suwayomi and Komga.

- Books opened from a series feed keep their series: folder, cover and **Open next/previous in series** work.
- `On deck` / `Recent` entries resolve their series when Maki's Komga-compatible API is enabled; otherwise they open standalone.
- With **Track reading progress from OPDS** on, Maki records progress from the OPDS page fetches, so reading in Meguru shows up in Maki.

Thanks to @264-bit for the request and details (#20).

# v1.9.1 · 2026-12-18

# v1.9.1

Panel view is smoother, and panel detection is more reliable on difficult manga layouts.

## Improved

- **Panel detection:** pages with skewed panels, solid black gutters or speech bubbles crossing a gutter now split correctly. Dark splash pages stay whole.
- **Reading order:** panels in slanted layouts are read in the right order.

## Fixed

- **No full screen refresh between pages in panel view:** moving to the next page no longer flashes the screen.
- Speech bubbles and framed captions are no longer lost or merged with neighbouring panels.
- Large framed panels are no longer cut by thick dark bars, screentone or artwork lines.
- 
## Note

Tested mostly on high-quality scans without watermarks. Results can differ between manga, but both detection accuracy and detection rate are high on my collection.

**Full Changelog**: https://github.com/Craftwork2720/meguru/compare/v1.9.0...v1.9.1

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
