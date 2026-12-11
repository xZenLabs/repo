# v0.3.0 · 2026-12-11

The magnifier now also works in KOReader's image viewer and panel views.

## New

- **Magnify pictures.** Long-press an image (in an EPUB, for example) to open it in the image viewer, then long-press it again to activate the magnifier. Panel views, such as Meguru's, work the same way.
- **Magnifier button in the image viewer.** Tap the image to show the viewer controls. A round magnifier button appears above them. Tap it to toggle the magnifier, or long-press it to adjust the zoom level.

## Fixed

- **Long-press handling in viewers.** The magnifier no longer intercepts long-press gestures in viewers that use them for other actions. For example, OCR text selection in the Panels+ viewer now works again.

# v0.2.0 · 2026-12-09

Zoom levels are now editable, the button is smoother, and two-page Meguru spreads are fixed at the edges.

## New

- **Editable zoom levels.** Long-press a zoom chip to set your own value, from 1× to 8× (for example 1.5×). The chips default to 2×, 3× and 4×.

## Fixed

- **Smoother button.** The on/off disc and the zoom chips are anti-aliased, so they no longer look pixelated.
- **Faster bubbles on PDF and CBZ.** The crop is rendered at the bubble's size instead of the screen's, which uses less memory. Meguru already worked this way.
- Turning the page while the bubble is open now closes it instead of leaving it on the new page.
- In Meguru's two-page view, the magnified image keeps its proportions at the right edge of the spread.

# v0.1.1 · 2026-12-07

**Full Changelog**: https://github.com/Craftwork2720/magnifier.koplugin/compare/v0.1.0...v0.1.1

# v0.1.0 · 2026-12-07

**Full Changelog**: https://github.com/Craftwork2720/magnifier.koplugin/commits/v0.1.0
