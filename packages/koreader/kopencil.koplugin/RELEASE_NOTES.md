# v1.10 · 2026-12-29

Changelog — KOPencil v1.10

Single Modern Toolbar: One clean Modern design with a top-right shortcut strip (↩ Undo, ↪ Redo, ◉ Hide/Show, ≡ Annotated Pages, ⚙ Settings, × Close).
Annotated Pages Browser & Summary PDF: Jump directly to any annotated page (≡) and export annotated pages only as a clean PDF.
True-Color Night Mode: Preserves real ink colors in dark mode, protects KOReader's own text highlights from inverting, and adds night-tuned icons.
Smart EPUB Reflow Upgrade: Restored fast blank-space drawing (no chapter-end stalls), improved handwriting + arrow grouping, and removed stray ticks on wrapped circles.
Faster Color E-Ink Writing: Smooth 16ms live writing on Kaleido 3 devices with clean single-pass word color refresh.
Safe Delete Prompts (10 Languages): Yes/No prompt before clearing a page, and typed confirmation (DELETE / SİL / etc.) before clearing a whole book.
Compatibility & Stability: Fixed Issue #2, improved landscape stylus handling, and synced both Kobo/Kindle (kopencil.koplugin.zip) and Android (kopencil-android.koplugin.zip) builds.

# v1.03 · 2026-12-22

KOPencil v1.03

> **Note:** KOPencil is under active development and is developed/tested on a **Kobo Libra Colour** with a **Kobo Stylus 2**. Some features may still have rough edges on other e-readers, Android tablets, styluses, or fonts — your feedback, screenshots, and diagnostic reports are genuinely valuable and help me improve the plugin!

### Downloads
Choose the ZIP file for your device and extract `kopencil.koplugin` into your KOReader `plugins/` folder:
- **`kopencil.koplugin.zip`** — **Kobo / Kindle (Stable)** *(also used by the built-in updater)*
- **`kopencil-android.koplugin.zip`** — **Android Tablets (Beta / Experimental)**  
  Includes direct Android S-Pen, side-button, and palm rejection support tested on Galaxy Tab S10 Ultra. EPUB font-change tracking on Android is still being improved.

---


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
