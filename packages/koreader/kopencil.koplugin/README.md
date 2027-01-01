<div align="center">
  <img src="assets/kopencil-logo.svg" width="76" height="76" alt="KOPencil Logo">
  <h1>KOPencil</h1>
  <p><em>Write on EPUBs. Resize without fear. — fast, minimal stylus annotation &amp; drawing for KOReader.</em></p>
  <p>
    <a href="https://github.com/yanllsama/kopencil.koplugin/releases/latest">
      <img src="https://img.shields.io/github/v/release/yanllsama/kopencil.koplugin?style=flat&label=Release&color=0EA5E9&labelColor=0F172A&logo=github&logoColor=white" alt="Release">
    </a>
    <a href="https://github.com/yanllsama/kopencil.koplugin/releases">
      <img src="https://img.shields.io/github/downloads/yanllsama/kopencil.koplugin/total?style=flat&label=Downloads&color=0EA5E9&labelColor=0F172A" alt="Downloads">
    </a>
    <a href="https://github.com/yanllsama/kopencil.koplugin/commits/main">
      <img src="https://img.shields.io/github/last-commit/yanllsama/kopencil.koplugin?style=flat&label=Updated&color=0EA5E9&labelColor=0F172A" alt="Updated">
    </a>
    <a href="LICENSE">
      <img src="https://img.shields.io/github/license/yanllsama/kopencil.koplugin?style=flat&label=License&color=0EA5E9&labelColor=0F172A" alt="AGPLv3 License">
    </a>
  </p>
  <p>
    <a href="https://github.com/yanllsama/kopencil.koplugin/releases/latest"><strong>Download Latest</strong></a>
    &nbsp;&middot;&nbsp;
    <a href="#install">Install</a>
    &nbsp;&middot;&nbsp;
    <a href="#start--usage">Usage</a>
    &nbsp;&middot;&nbsp;
    <a href="#features">Features</a>
    &nbsp;&middot;&nbsp;
    <a href="#help-improve-device-stylus--epub-tracking-support">Troubleshooting &amp; Reports</a>
  </p>
</div>

<p align="center">
  <img src="assets/01_hero.png" width="100%" alt="KOPencil v1.10 — Write on EPUBs. Resize without fear.">
</p>

| Version | Author | Compatibility | Platforms | Languages | License |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **`v1.10`** | [`yanllsama`](https://github.com/yanllsama) | KOReader (`2026.07+` native · older via runtime bridge) | Kobo · Kindle · Android | 10 (`en` `tr` `de` `fr` `es` `it` `pt` `ru` `ar` `ja`) | AGPLv3 |

**KOPencil** is a fast, minimal stylus annotation, drawing, and highlighting plugin for **KOReader** on e-readers and stylus tablets (Kobo, Kindle, Android, and more).

KOPencil's **standout feature** is **Smart EPUB Text Tracking:** change your font size, font family, or line spacing at any time — your underlines, highlights, circles, and handwritten notes stay anchored to their words, moving and scaling proportionally right along with the text.

---

## Smart EPUB Reflow Tracking

<p align="center">
  <img src="assets/02_epub_tracking.png" width="100%" alt="Smart EPUB Reflow Tracking — Smaller vs Larger Font">
</p>

- **Underlines & highlights** split cleanly across wrapped lines with zero jagged steps.
- **Multi-word circles & boxes** automatically open into smooth curved capsules when a phrase wraps across lines.
- **Freehand notes** stay anchored to their chapter or word as text reflows, with fast blank-space protection so drawing at the end of a chapter never stalls.
- **PDF & fixed-layout books** stay pixel-locked across zoom, crop, continuous scroll, and screen rotation.

---

## Modern Workspace & Annotated Pages

<p align="center">
  <img src="assets/03_workspace.png" width="100%" alt="Modern Floating Toolbar & Annotated Pages Browser">
</p>

- **One clean Modern Toolbar** with a compact top-right action strip: **Undo (`↩`)**, **Redo (`↪`)**, **One-Tap Hide/Show (`◉`)**, **Annotated Pages Browser (`≡`)**, **Settings (`⚙`)**, and **Close (`×`)**.
- **6 distinct pen engines**, **Straight-line mode**, custom **Pen Case (`★`)**, and a full **Color Spectrum** picker.
- **Export Annotated Pages Only (PDF)** alongside Single Page, Page Range, and Whole Book PDF/PNG export.
- **Safe Delete Prompts (10 languages):** Clearing a page asks for Yes/No confirmation; clearing all drawings in a book requires typing `DELETE` (localized in your language) to prevent accidental loss.

---

## True-Color Night Mode & Fast E-Ink Writing

<p align="center">
  <img src="assets/04_night_mode.png" width="100%" alt="Day & Night — Same True Ink Colors">
</p>

- **True-hue Night Mode:** Preserves real ink hues in dark mode, protects KOReader's own text highlights from inverting into neon colors, and uses custom night-tuned pen icons.
- **Fast 16ms e-ink writing:** Responsive live strokes on color e-ink (Kaleido 3) with clean single-pass word color refresh — no mid-stroke two-tone flicker.
- **Zero system file edits:** Drops cleanly inside `koreader/plugins/` without modifying KOReader's core files.

---

## Install

> **[Download the latest release from GitHub Releases ›](https://github.com/yanllsama/kopencil.koplugin/releases/latest)**

Choose the ZIP file for your device:

- **`kopencil.koplugin.zip`** — **Kobo / Kindle (Stable)** *(also used by the built-in updater)*
- **`kopencil-android.koplugin.zip`** — **Android Tablets (Beta / Experimental)**  
  *Includes direct Android S-Pen, side-button, and palm rejection support tested on Galaxy Tab S10 Ultra. EPUB font-change tracking on Android is still being actively improved — your feedback and reports are very welcome!*

Unzip the download, copy the **`kopencil.koplugin`** folder inside it into KOReader's `plugins` directory, and restart KOReader:

- **Kindle:** `koreader/plugins/`
- **Kobo:** `.adds/koreader/plugins/`
- **Android:** `koreader/plugins/` in app storage

> **Upgrading from older versions (`pencil.koplugin` or earlier KOPencil releases):** Remove any old `pencil.koplugin` folder from `plugins/` before installing. Your existing drawings and settings are automatically detected and preserved.

---

## Start & Usage

1. **Open the plugin:** While reading a book, go to the top menu → **Tools (🔧) → KOPencil**.
2. **Open the toolbar:** **Press and hold** the stylus still on the page, tap **Open Toolbar** in the menu, or tap the **smart corner quick-access icon** (enabled by default; hold ~0.85s to toggle straight-line mode directly).
3. **Top-right quick strip (`↩ ↪ ◉ ≡ ⚙ ×`):**
   - **Undo (`↩`) / Redo (`↪`)** your latest strokes.
   - **Hide/Show (`◉`)** all drawings temporarily for distraction-free reading.
   - **Annotated Pages (`≡`)** to jump straight to any page that contains drawings.
4. **Choose a tool and pen:**
   - Switch between **Pencil**, **Marker**, **Highlighter**, and **Eraser** with a single tap.
   - Pick a **Pen Type**: `Fineliner`, `Ballpoint`, `Fountain`, `Calligraphy`, or `Graphite`.
   - Adjust stroke thickness smoothly with the **Pen Size** slider.
   - Toggle **Straight line** for the pen (closed loops turn into smooth curved capsules) or **Auto-straighten** for the highlighter right below the slider.
5. **Colors & Pen Case:**
   - Choose from 10 locked preset color swatches; the active color is clearly highlighted.
   - Tap **Color Spectrum ›** (or long-press a color swatch on the edge strip) to pick any custom color. Saved custom colors appear in **My Custom Colors** (up to 5 colors; long-press to remove).
   - Save favorite tool + color + size presets to the **`★` Pen Case** for instant one-tap switching.
6. **Shape Recognition & Native Text Highlighting:**
   - Draw a line, rectangle, circle/ellipse, or triangle and pause briefly at the end to snap it into a clean shape.
   - Hold the stylus side button (or use highlight mode) to create native KOReader text highlights directly.
7. **Export & Safe Clearing:**
   - Export **Current Page**, **All Annotated Pages (PNG)**, **Annotated Pages Only (PDF)**, or **Whole Book (PDF)** from **Tools → KOPencil → Export** or **Settings → Export**.
   - Clearing a page prompts **Yes / No**; clearing the entire book requires typing your language's confirmation word (`DELETE`, `SİL`, `LÖSCHEN`, etc.).
8. **Updates & Settings:** Open **KOPencil Settings** to customize toolbar position, toolbar size (`35%–120%`), corner shortcut icon, night mode colors, eraser ring, and export options. Check for updates anytime from **Tools → KOPencil → Updates & About**.

---

## Features

* **6 Pen Engines:** `Fineliner`, `Ballpoint`, `Fountain`, `Calligraphy`, `Graphite`, and a clean single-pass `Marker` / `Wash` highlighter that prevents overlapping strokes from darkening.
* **Smart EPUB & PDF Tracking (zero clutter badges):**
  * **EPUB:** Re-anchors strokes to their words across font size, font family, and line-spacing changes; scales stroke thickness proportionally; splits wrapped underlines and multi-word circles into smooth capsules; fast blank-space capture prevents stalls at chapter ends.
  * **PDF:** True PDF page-unit anchoring keeps ink and eraser hitboxes aligned across zoom, auto/manual crop, continuous scrolling, and screen rotation.
* **Modern Toolbar & Edge/Top Strip:** Clean left-rail Modern layout with top-right quick actions (`↩ ↪ ◉ ≡ ⚙ ×`), or dockable side/top strip with page turn buttons (`<` / `>`), quick color palette, and parallel **`★` Quick Pen Case**.
* **Annotated Pages Browser & Summary PDF:** Browse every page with drawings (`≡`) and export **only annotated pages** into one clean PDF (with corner icon hidden automatically).
* **True-Color Night Mode:** Keeps real ink hues on dark pages, prevents KOReader's own text highlights from inverting, and displays custom night-tuned pen icons.
* **Fast Color E-Ink Engine:** 16ms live stroke response on Kaleido 3 devices with clean single-pass word color refresh and minimal screen flashing.
* **Smart Corner Quick-Access Icon:** Flush in any of the 4 corners, showing active tool, color border, and mode badge. Tap to open the toolbar; hold (~0.85s) to toggle straight-line mode.
* **Safe Delete Prompts:** Yes/No confirmation for single-page clear, and localized typed confirmation (`DELETE`) for whole-book clear.
* **Built-in GitHub Updater:** Update cleanly from **Tools → KOPencil → Updates & About** without losing drawings or settings.
* **10 Languages (standard `.po` system):** Automatically follows KOReader's active language (`l10n/`): English (`en`), Turkish (`tr`), German (`de`), French (`fr`), Spanish (`es`), Italian (`it`), Portuguese (`pt`), Russian (`ru`), Arabic (`ar`), and Japanese (`ja`).

---

## Help Improve Device, Stylus & EPUB Tracking Support

> **Work in Progress:** KOPencil is under active development and may still have rough edges or missing features. I develop and test it primarily on a **Kobo Libra Colour** with a **Kobo Stylus 2**. Because different e-readers, Android tablets, styluses, and fonts behave differently, **your feedback is genuinely valuable** and directly helps fix issues and expand device support.

If your stylus is not detected, behaves unexpectedly, or your EPUB notes drift when changing fonts, please open a [GitHub Issue](https://github.com/yanllsama/kopencil.koplugin/issues) using the built-in diagnostic reports below.

### 1. If your stylus is not detected at all (Stylus Signal Report)
1. Open **Tools (🔧) → KOPencil** and turn ON **Stylus signal report**. A short message will show the exact file path (`kopencil_input_report.txt`).
2. Close the menu and go back to a book page.
3. Perform these simple actions once (in order):
   - Tap the page once with your **finger**.
   - Try drawing a short line with your **stylus tip**.
   - Press/hold your **stylus side button** (if it has one) and try drawing again.
4. Connect your device to a computer (or open a file manager on Android) and locate `kopencil_input_report.txt` inside your **KOReader data folder**:
   - **Kobo:** `.adds/koreader/kopencil_input_report.txt`
   - **Kindle:** `koreader/kopencil_input_report.txt`
   - **Android:** `koreader/kopencil_input_report.txt` (in app storage)
5. Open a new [GitHub Issue](https://github.com/yanllsama/kopencil.koplugin/issues), mention your **device model, stylus model, and KOReader version**, and attach **`kopencil_input_report.txt`** *(a screenshot is not needed unless an error message appeared)*.
6. Turn **Stylus signal report** back OFF once you have copied the file.

### 2. If drawings drift after changing EPUB font size or font family (EPUB Tracking Report)
1. Open **Tools (🔧) → KOPencil** and turn ON **EPUB tracking report**. A short message will confirm the file path (`kopencil_reflow_report.txt`).
2. Return to your EPUB page and **draw** the underline, circle, or note that shows the issue.
3. Take a **screenshot BEFORE** changing the font size or font family.
4. Change the **font size or font family** so the drift happens.
5. Take a **screenshot AFTER** the change.
6. Locate `kopencil_reflow_report.txt` inside your **KOReader data folder**:
   - **Kobo:** `.adds/koreader/kopencil_reflow_report.txt`
   - **Kindle:** `koreader/kopencil_reflow_report.txt`
   - **Android:** `koreader/kopencil_reflow_report.txt` (in app storage)
7. Open a new [GitHub Issue](https://github.com/yanllsama/kopencil.koplugin/issues) mentioning your **device model, font name(s) (before → after), and font size(s)**, and attach **`kopencil_reflow_report.txt`** together with both **before & after screenshots**.
8. Turn **EPUB tracking report** back OFF once you have copied the file.

---

## Notes

- **Other pen plugins:** Use one pen plugin at a time, as stylus plugins share KOReader's pen input hook.
- **Zero data loss:** Drawings and settings from older versions are automatically preserved across updates.
- **Menu options:** **Tools → KOPencil** provides `Enabled`, `Hide drawings temporarily`, `Annotated Pages`, `Clear drawings on this page`, `Clear all drawings in book`, `Export`, `Clear preview cache`, `Open Toolbar`, `Advanced Settings`, `EPUB tracking report`, `Stylus signal report`, and `Updates & About`.

## Acknowledgements

Special thanks to:

- [**mysticknits**](https://github.com/mysticknits), creator of [**pencil.koplugin**](https://github.com/mysticknits/pencil.koplugin), which served as the foundation and starting reference for the first version of KOPencil.
- [**EmirErtorer**](https://github.com/EmirErtorer), creator of [**ink-away.koplugin**](https://github.com/EmirErtorer/ink-away.koplugin), for the inspiration behind the UI approach, clean highlighter wash, and minimal-flash e-ink experience.
- The **KOReader** community for testing, feedback, and continuous inspiration.

## Contributing

KOPencil is under active development, and because I primarily test on a **Kobo Libra Colour + Kobo Stylus 2**, feedback from other devices and styluses is especially valuable. Bug reports, feature suggestions, translations, and pull requests are always welcome via [GitHub Issues](https://github.com/yanllsama/kopencil.koplugin/issues) and Pull Requests.

## License

GNU AGPLv3 (see [`LICENSE`](LICENSE)) — the same license as KOReader. Developed by [`yanllsama`](https://github.com/yanllsama).
