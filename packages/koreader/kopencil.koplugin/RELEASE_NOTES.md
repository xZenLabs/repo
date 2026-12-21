# v1.01 · 2026-12-20

v1.01 — Changelog

Precision EPUB Reflow Tracking: Eliminated stroke drift after font size, font family, and layout changes; improved underline detection, multi-line/cross-page wrapping, multi-word circles, margin notes, and EPUB scroll mode.
Fixed "Add Note" Crash: Resolved the crash when tapping Add Note from the highlight menu.
Fixed Swap Eraser & Highlighter: Fixed hardware button swapping and prevented the pen tip from getting stuck in eraser mode.
Performance & Smoothness: Removed double repaints, added regional eraser refresh, instant page-turn caching, and smoother live pen/highlighter rendering.

# v1.00 · 2026-12-20

First public release of KOPencil — a fast, minimal stylus annotation plugin for KOReader.

Highlights
Smart EPUB Text Tracking: Change font size freely — handwritten notes, underlines, circles, and drawings follow their words and scale proportionally (including stroke thickness).
PDF Precision Tracking: Keeps ink and eraser hitboxes aligned across zoom, crop, continuous scroll, and screen rotation.
6 Pen Engines: Fineliner, Ballpoint, Fountain, Calligraphy, Graphite, and clean live-masked Highlighter.
Dual UI Layouts: Switch between the classic 2-tab panel and the new left-rail Modern Design, with a dynamic color theme that matches your active pen.
Rich Edge Toolbar & Pen Case: Quick color palette, color spectrum, custom colors row, pen type selector, and fast page navigation (< / >).
10 Languages: Built-in GNU Gettext .po support (en, tr, de, fr, es, it, pt, ru, ar, ja).
PDF & PNG Export: Single page, page range, or whole book.
Install

Download the zip, extract kopencil.koplugin into your KOReader plugins/ folder, and restart KOReader.
