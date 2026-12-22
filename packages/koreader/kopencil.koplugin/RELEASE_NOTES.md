# v1.02 · 2026-12-22

KOPencil v1.02

> **Note:** KOPencil is under active development and is developed/tested on a **Kobo Libra Colour** with a **Kobo Stylus 2**. Some features may still have rough edges on other e-readers, Android tablets, styluses, or fonts — your feedback, screenshots, and diagnostic reports are genuinely valuable and help me improve the plugin!

### Downloads
Choose the ZIP file for your device and extract `kopencil.koplugin` into your KOReader `plugins/` folder:
- **`kopencil.koplugin.zip`** — **Kobo / Kindle (Stable)** *(also used by the built-in updater)*
- **`kopencil-android.koplugin.zip`** — **Android Tablets (Beta / Experimental)**  
  Includes direct Android S-Pen, side-button, and palm rejection support tested on Galaxy Tab S10 Ultra. EPUB font-change tracking on Android is still being improved.

---

### What's New Since v1.01

- **GitHub Update Check & About Tab:** Check for new releases right from *Advanced Settings → About* (with optional daily Wi-Fi check) and install updates without losing your drawings or settings.
- **Straight Line Mode & Smart Curved Capsules:** Toggle **Straight line** for the pen (open strokes snap straight; closed loops turn into smooth curved capsules) and **Auto-straighten** for the highlighter directly below the thickness slider. Removed duplicate toggles from Settings and from the Accent Highlighter.
- **Smart Corner Quick-Access Icon:** Now enabled by default, sits flush in your chosen corner, shows the active tool icon, color border, and mode badge (`T` / `━` / `/`). Tap to open the toolbar, or hold (~0.85s) to toggle straight-line mode without opening the panel. Properly hides when KOPencil is disabled.
- **Full Active-Color Theme & Modern Export Tab:** Popups, Settings, Edit Pen, Pen Name, Export cards, active buttons, and toggles dynamically adapt to your active pen color with contrast protection.
- **Enriched Edge/Top Strip & Improved Shapes:** Added smart tool shortcuts (`━`, `✦`, `○`) and a one-tap expand (`⤢`) button to jump straight to the full popup. Improved hold-to-straighten recognition including triangles, and fixed stray lines inside closed shapes.
- **Better EPUB Font-Change Tracking:**
  - Long angled underlines stay anchored across multiple words.
  - Added `word_split` hyphenation handling, universal font height calibration (no clipping into Arial/Calibri/Noto text), and zero-step alignment for consecutive underlines and highlights.
  - Multi-line wrapped circles now split cleanly into open-ended continuation arcs instead of separate ellipses.
- **Pen Name Dialog Fixes:** Modern centered modal dialog above the keyboard with fixed `Cancel` / `OK` tap hitboxes.
- **Built-in Diagnostic Reports (10 languages):** Added optional **Stylus signal report** (`kopencil_input_report.txt`) and **EPUB tracking report** (`kopencil_reflow_report.txt`) toggles under *Advanced Settings → Drawing*.

---

### How to Report Stylus or EPUB Tracking Issues

1. **If your stylus is not detected at all:**
   - Go to **Tools → KOPencil → Advanced Settings → Drawing** and turn ON **Stylus signal report**.
   - Return to a book page and do: (1) one finger tap, (2) a short stylus stroke, (3) a stroke while holding the stylus side button (if any).
   - Grab **`kopencil_input_report.txt`** from your KOReader data folder (Kobo: `.adds/koreader/`, Kindle/Android: `koreader/`).
   - Open a [GitHub Issue](https://github.com/yanllsama/kopencil.koplugin/issues) with your **device model, stylus model, KOReader version**, and the `.txt` file *(a screenshot is not needed unless an error message appeared)*.

2. **If drawings drift after changing EPUB font size or font family:**
   - Go to **Tools → KOPencil → Advanced Settings → Drawing** and turn ON **EPUB tracking report**.
   - Draw on your EPUB page and take a **screenshot BEFORE** changing font size/family.
   - Change the font size or font family and take a **screenshot AFTER**.
   - Grab **`kopencil_reflow_report.txt`** from your KOReader data folder and attach it with both screenshots (plus your device model and font names/sizes) to a [GitHub Issue](https://github.com/yanllsama/kopencil.koplugin/issues).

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
