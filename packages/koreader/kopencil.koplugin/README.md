<div align="center">
  <img src="assets/kopencil-logo.svg" width="76" height="76" alt="KOPencil Logo">
  <h1>KOPencil</h1>
  <p><em>Ink that follows your EPUB text — fast, minimal stylus annotation &amp; drawing for KOReader.</em></p>
  <p>
    <a href="https://github.com/yanllsama/kopencil.koplugin/releases/latest">
      <img src="https://flat.badgen.net/github/release/yanllsama/kopencil.koplugin?label=Release&color=0EA5E9&labelColor=18191B&icon=github" alt="Release">
    </a>
    <a href="https://github.com/yanllsama/kopencil.koplugin/releases">
      <img src="https://flat.badgen.net/github/assets-dl/yanllsama/kopencil.koplugin?label=Downloads&color=0EA5E9&labelColor=18191B" alt="Downloads">
    </a>
    <a href="https://github.com/yanllsama/kopencil.koplugin/commits/main">
      <img src="https://flat.badgen.net/github/last-commit/yanllsama/kopencil.koplugin?label=Updated&color=0EA5E9&labelColor=18191B" alt="Updated">
    </a>
    <a href="LICENSE">
      <img src="https://flat.badgen.net/github/license/yanllsama/kopencil.koplugin?label=License&color=0EA5E9&labelColor=18191B" alt="AGPLv3 License">
    </a>
  </p>
  <p>
    <a href="https://github.com/yanllsama/kopencil.koplugin/releases/latest"><strong>Download Latest</strong></a>
    &nbsp;&middot;&nbsp;
    <a href="#install">Install</a>
    &nbsp;&middot;&nbsp;
    <a href="#start--usage">Usage</a>
    &nbsp;&middot;&nbsp;
    <a href="#screenshots">Screenshots</a>
    &nbsp;&middot;&nbsp;
    <a href="#features">Features</a>
  </p>
</div>

<p align="center">
  <img src="assets/showcase.png" width="100%" alt="KOPencil — Ink that follows your EPUB text">
</p>

| Version | Author | Compatibility | Languages | License |
| :---: | :---: | :---: | :---: | :---: |
| **`v1.03`** | [`yanllsama`](https://github.com/yanllsama) | KOReader (`2026.07+` native · older via runtime bridge) | 10 (`en` `tr` `de` `fr` `es` `it` `pt` `ru` `ar` `ja`) | AGPLv3 |

**KOPencil** is a fast, minimal stylus annotation, drawing, and highlighting plugin for **KOReader** on e-readers (Kobo, Kindle, Android, and more).

KOPencil's **most exciting feature** is **smart EPUB text tracking:** when you increase or decrease the font size, your handwritten notes, underlines, circles, and drawings stay anchored to their words — moving and scaling proportionally right along with the text.

* **Ink that follows your EPUB text (standout feature):** Change the font size, font family, or line spacing — your handwriting and drawings follow their words, with stroke thickness scaling proportionally too. On PDFs, zoom, crop, continuous scroll, and screen rotation keep everything aligned with pixel precision.
* **Draw right on any book:** 6 distinct pen engines, straight-line mode with smart curved capsules, a clean live-masked highlighter, hold-to-straighten shape recognition (including triangles), and a live eraser ring.
* **Take your notes with you:** Export annotated pages as **Single Page**, **Page Range**, or **Whole Book** in PDF or PNG format.
* **Built for e-ink:** Minimal screen flashing, a smart corner quick-access icon (tap to open toolbar, hold to toggle straight-line mode), full active-color themed UI, and a clean installation that never touches KOReader's system files.
* **Updates & diagnostics built in:** Optional GitHub update check (without losing your notes) plus opt-in **Stylus signal report** and **EPUB tracking report** toggles to help improve support for new devices, pens, and fonts.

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

> **Upgrading from `pencil.koplugin`:** Remove the old `pencil.koplugin` folder from `plugins/` before installing. Your existing strokes and settings are automatically detected and preserved.

## Start & Usage

1. **Open the plugin:** While reading a book, go to the top menu → **Tools → KOPencil**.
2. **Open the toolbar:** **Press and hold** the stylus still on the page, tap **Open Toolbar** in the menu, or use the **smart corner quick-access icon** (enabled by default; hold ~0.85s to toggle straight-line mode directly).
3. **Choose a tool and pen:**
   - Switch between **Pencil**, **Marker**, **Highlighter**, and **Eraser** with a single tap.
   - Pick a **Pen Type (`✎▾`)**: `Fineliner`, `Ballpoint`, `Fountain`, `Calligraphy`, or `Graphite`.
   - Adjust stroke thickness smoothly with the **Pen Size** slider.
   - Toggle **Straight line** for the pen (closed loops turn into smooth curved capsules) or **Auto-straighten** for the highlighter right below the slider.
4. **Colors & Pen Case:**
   - Choose from 10 locked preset color swatches; the active color is clearly highlighted with a subtle inner border and padding.
   - Tap **Color Spectrum ›** (or long-press a color swatch on the edge strip) to pick any custom color. Saved custom colors appear in their own **My Custom Colors** row (up to 5 colors; long-press to remove).
   - Save favorite tool + color + size presets to the **`★` Pen Case** for instant one-tap switching.
5. **Shape Recognition & Native Text Highlighting:**
   - Draw a line, rectangle, circle/ellipse, or triangle and pause briefly at the end to snap it into a clean shape.
   - Hold the stylus side button (or use highlight mode) to create native KOReader text highlights directly.
6. **Advanced Settings:** Open **KOPencil Settings** to customize toolbar position, toolbar size (`35%–120%`), **Modern design** (left-rail layout) vs. the classic 2-tab layout, corner shortcut icon, night mode colors, eraser ring, diagnostic reports, export options, and GitHub updates under **About**.

## Screenshots

<table>
  <tr>
    <td width="33%" valign="top"><a href="screenshots/7.png"><img src="screenshots/7.png" alt="Small font size annotations"></a><br><sub>Handwritten notes, underlines, and circles at a small font size.</sub></td>
    <td width="33%" valign="top"><a href="screenshots/8.png"><img src="screenshots/8.png" alt="Large font size — text tracking"></a><br><sub>When font size increases, every note and drawing follows its words.</sub></td>
    <td width="33%" valign="top"><a href="screenshots/9.png"><img src="screenshots/9.png" alt="Flow to next page"></a><br><sub>Lower notes and circled words flow seamlessly onto the next page.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="screenshots/1.png"><img src="screenshots/1.png" alt="Modern toolbar — Pencil"></a><br><sub>Side-tabbed modern toolbar with pen type selector and clear active swatch.</sub></td>
    <td width="33%" valign="top"><a href="screenshots/2.png"><img src="screenshots/2.png" alt="Modern toolbar — Marker"></a><br><sub>Marker / highlighter panel with hold-to-straighten and clean wash toggles.</sub></td>
    <td width="33%" valign="top"><a href="screenshots/6.png"><img src="screenshots/6.png" alt="Quick access corner icon"></a><br><sub>Persistent corner pen icon to open the toolbar in one tap.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="screenshots/3.png"><img src="screenshots/3.png" alt="Settings — General"></a><br><sub>Dynamic settings dialog automatically themed to your active pen color.</sub></td>
    <td width="33%" valign="top"><a href="screenshots/4.png"><img src="screenshots/4.png" alt="Settings — Drawing"></a><br><sub>Smart EPUB tracking, hold-to-straighten, clean wash, and night mode colors.</sub></td>
    <td width="33%" valign="top"><a href="screenshots/5.png"><img src="screenshots/5.png" alt="Settings — Highlight"></a><br><sub>Post-highlight behavior, eraser ring cursor, and stylus side button controls.</sub></td>
  </tr>
</table>

## Features

* **6 Pen Engines:** `Fineliner`, `Ballpoint`, `Fountain`, `Calligraphy`, `Graphite`, and a clean live-masked `Marker` / `Wash` highlighter that prevents overlapping strokes from darkening.
* **Smart EPUB & PDF Tracking (no clutter badges):**
  * **EPUB:** When font size, font family, or layout changes, strokes re-anchor to their words, scale proportionally (including stroke thickness), handle hyphenated line breaks and multi-line wrapped circles, align consecutive underlines/highlights smoothly, and never bleed onto neighboring pages.
  * **PDF:** True PDF page-unit anchoring keeps ink and eraser hitboxes aligned across zoom, auto/manual crop, continuous scrolling, and screen rotation.
* **Straight Line Mode & Smart Shapes:** Toggle **Straight line** for the pen (open strokes snap straight; closed loops become smooth curved capsules) and **Auto-straighten** for the highlighter — plus hold-to-straighten recognition for lines, rectangles, circles/ellipses, and triangles.
* **Live Eraser Ring (`EraserRing`):** Displays a clear ring cursor under the stylus tip while erasing (including hardware eraser ends and eraser side buttons).
* **Dual UI Layouts:** Switch between the classic 2-tab panel and the left-rail **Modern design** under *Settings → General*.
* **Rich Edge & Top Strip:** Built-in page turn buttons (`<` / `>`), quick color palette (long-press for Color Spectrum), **Pen Type (`✎▾`)** selector, smart tool shortcuts (`━`, `✦`, `○`), one-tap expand (`⤢`) to the full popup, and a parallel **`★` Quick Pen Case**.
* **Smart Corner Quick-Access Icon:** Enabled by default, sits flush in any of the 4 corners, shows the active tool icon, color border, and mode badge (`T` / `━` / `/`). Tap to open the toolbar, or hold (~0.85s) to toggle straight-line mode instantly.
* **Minimal Flash (e-ink friendly):** Popups refresh only on initial open within their own bounds; tab, tool, and color switches plus closing run without extra full-screen flashing.
* **Full Active-Color Theme:** Popups, settings, Edit Pen, Pen Name, modern Export cards, active buttons, and toggle switches automatically adapt to your active pen color with contrast protection.
* **Built-in GitHub Update Check:** Check for new releases right from *Advanced Settings → About* (with optional daily Wi-Fi check) and update cleanly without losing your drawings or settings.
* **Flexible Sizing:** Scale the toolbar freely between `35%` and `120%`.
* **Bookmarks & Night Mode:** Integrates annotated pages with KOReader bookmarks and supports natural colors in night mode.
* **PDF & PNG Export:** Export **Single Page**, **Page Range**, or **Whole Book**.
* **10 Languages (standard `.po` system):** Automatically follows KOReader's active language with zero compilation required (`l10n/`): English (`en`), Turkish (`tr`), German (`de`), French (`fr`), Spanish (`es`), Italian (`it`), Portuguese (`pt`), Russian (`ru`), Arabic (`ar`), and Japanese (`ja`).

## Help Improve Device, Stylus & EPUB Tracking Support

> **Work in Progress:** KOPencil is under active development and may still have rough edges or missing features. I develop and test it on a **Kobo Libra Colour** with a **Kobo Stylus 2**. Because different e-readers, Android tablets, styluses, and fonts behave differently, **your feedback is genuinely valuable** and directly helps me fix issues and add broader device support.

If your stylus is not detected at all or your EPUB notes drift when changing fonts, please open a [GitHub Issue](https://github.com/yanllsama/kopencil.koplugin/issues) using the steps below.

### 1. If your stylus is not detected at all (Stylus Signal Report)
1. Open **Tools → KOPencil → Advanced Settings → Drawing**.
2. Turn ON **Stylus signal report**. A short message will show the exact file path (`kopencil_input_report.txt`).
3. Close the settings and go back to a book page.
4. Perform these simple actions once (in order):
   - Tap the page once with your **finger**.
   - Try drawing a short line with your **stylus tip**.
   - Press/hold your **stylus side button** (if it has one) and try drawing again.
5. Connect your device to a computer (or open a file manager on Android) and locate `kopencil_input_report.txt` inside your **KOReader data folder**:
   - **Kobo:** `.adds/koreader/kopencil_input_report.txt`
   - **Kindle:** `koreader/kopencil_input_report.txt`
   - **Android:** `koreader/kopencil_input_report.txt` (in app storage)
6. Open a new [GitHub Issue](https://github.com/yanllsama/kopencil.koplugin/issues), mention your **device model, stylus model, and KOReader version**, and attach **`kopencil_input_report.txt`** *(a screenshot is not needed unless an error message appeared)*.
7. You can turn **Stylus signal report** back OFF once you have copied the file.

### 2. If drawings drift after changing EPUB font size or font family (EPUB Tracking Report)
1. Open **Tools → KOPencil → Advanced Settings → Drawing**.
2. Turn ON **EPUB tracking report**. A short message will confirm the file path (`kopencil_reflow_report.txt`).
3. Return to your EPUB page and **draw** the underline, circle, or note that shows the issue.
4. Take a **screenshot BEFORE** changing the font size or font family.
5. Change the **font size or font family** so the drift happens.
6. Take a **screenshot AFTER** the change.
7. Locate `kopencil_reflow_report.txt` inside your **KOReader data folder**:
   - **Kobo:** `.adds/koreader/kopencil_reflow_report.txt`
   - **Kindle:** `koreader/kopencil_reflow_report.txt`
   - **Android:** `koreader/kopencil_reflow_report.txt` (in app storage)
8. Open a new [GitHub Issue](https://github.com/yanllsama/kopencil.koplugin/issues) mentioning your **device model, font name(s) (before → after), and font size(s)**, and attach **`kopencil_reflow_report.txt`** together with both **before & after screenshots**.
9. You can turn **EPUB tracking report** back OFF once you have copied the file.

## Notes

- **Other pen plugins:** Use one pen plugin at a time, as stylus plugins share KOReader's pen input hook.
- **Zero data loss:** Drawings and settings from older `pencil.koplugin` versions are automatically read and preserved.
- **Menu options:** The top menu includes `Enabled`, `Clear Current Page`, `Clear All Pages`, `Export`, `Preview Cache`, `Open Toolbar`, and `Advanced Settings`.

## Acknowledgements

Special thanks to:

- [**mysticknits**](https://github.com/mysticknits), creator of [**pencil.koplugin**](https://github.com/mysticknits/pencil.koplugin), which served as the foundation and starting reference for the first version of KOPencil.
- [**EmirErtorer**](https://github.com/EmirErtorer), creator of [**ink-away.koplugin**](https://github.com/EmirErtorer/ink-away.koplugin), for the inspiration behind the UI approach, clean highlighter wash, and minimal-flash e-ink experience.

## Contributing

KOPencil is under active development, and because I only test directly on a **Kobo Libra Colour + Kobo Stylus 2**, feedback from other devices and styluses is especially valuable. Bug reports, feature suggestions, translations, and pull requests are always welcome via [GitHub Issues](https://github.com/yanllsama/kopencil.koplugin/issues) and Pull Requests.

## License

GNU AGPLv3 (see [`LICENSE`](LICENSE)) — the same license as KOReader. Developed by [`yanllsama`](https://github.com/yanllsama).
