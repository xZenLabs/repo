<h1 align="left"><img src="assets/kopencil-logo.svg" width="38" height="38" align="absmiddle" alt="KOPencil Logo">&nbsp; KOPencil</h1>

<p>
  <a href="https://github.com/yanllsama/kopencil.koplugin/releases/latest">
    <img src="https://img.shields.io/github/v/release/yanllsama/kopencil.koplugin?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0iI2ZmZiIgZmlsbC1ydWxlPSJldmVub2RkIj48cGF0aCBkPSJNMyAzaDguNUwyMSAxMi41IDEyLjUgMjEgMyAxMS41ek03LjUgNS41YTIgMiAwIDEgMCAwIDQgMiAyIDAgMCAwIDAtNHoiLz48L3N2Zz4%3D&label=Latest%20Release&labelColor=rgb(159%2C%20214%2C%20101)&color=rgb(255%2C255%2C255)" alt="Latest Release">
  </a>
  <a href="https://github.com/yanllsama/kopencil.koplugin/releases">
    <img src="https://img.shields.io/github/downloads/yanllsama/kopencil.koplugin/total?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0iI2ZmZiI%2BPHBhdGggZD0iTTExIDNoMnY5LjE3bDMuNTktMy41OEwxOCAxMGwtNiA2LTYtNiAxLjQxLTEuNDFMMTEgMTIuMTd6TTQgMTVoMnYzaDEydi0zaDJ2NUg0eiIvPjwvc3ZnPg%3D%3D&label=Total%20Downloads&labelColor=rgb(159%2C%20214%2C%20101)&color=rgb(255%2C255%2C255)" alt="Total Downloads">
  </a>
  <a href="https://github.com/yanllsama/kopencil.koplugin/releases/latest">
    <img src="https://img.shields.io/github/release-date/yanllsama/kopencil.koplugin?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0iI2ZmZiI%2BPHBhdGggZD0iTTEzIDNhOSA5IDAgMCAwLTkgOUgxbDMuODkgMy44OS4wNy4xNEw5IDEySDZjMC0zLjg3IDMuMTMtNyA3LTdzNyAzLjEzIDcgNy0zLjEzIDctNyA3Yy0xLjkzIDAtMy42OC0uNzktNC45NC0yLjA2bC0xLjQyIDEuNDJBOC45NTQgOC45NTQgMCAwIDAgMTMgMjFhOSA5IDAgMCAwIDAtMTh6bS0xIDV2NWw0LjI4IDIuNTQuNzItMS4yMS0zLjUtMi4wOFY4SDEyeiIvPjwvc3ZnPg%3D%3D&label=Release%20Date&labelColor=rgb(159%2C%20214%2C%20101)&color=rgb(255%2C255%2C255)" alt="Release Date">
  </a>
</p>

<p>
  <img src="assets/showcase.png" width="100%" alt="KOPencil — Ink that follows your EPUB text">
</p>

> **Latest Release Info**
> | Info | Value |
> | :--- | :--- |
> | **Current Version** | `v1.01` |
> | **Author** | [`yanllsama`](https://github.com/yanllsama) |
> | **Compatibility** | KOReader (`2026.07+` native stylus hook · automatic bridge on older versions) |
> | **Languages** | 10 languages (`en`, `tr`, `de`, `fr`, `es`, `it`, `pt`, `ru`, `ar`, `ja`) |

**KOPencil** is a fast, minimal stylus annotation, drawing, and highlighting plugin for **KOReader** on e-readers (Kobo, Kindle, and more).

KOPencil's **most exciting feature** is **smart EPUB text tracking:** when you increase or decrease the font size, your handwritten notes, underlines, circles, and drawings stay anchored to their words — moving and scaling proportionally right along with the text.

* **Ink that follows your EPUB text (standout feature):** Change the font size, tweak line spacing, or reflow the page — your handwriting and drawings follow their words, with stroke thickness scaling proportionally too. On PDFs, zoom, crop, continuous scroll, and screen rotation keep everything aligned with pixel precision.
* **Draw right on any book:** 6 distinct pen engines, a clean live-masked highlighter, hold-to-straighten shape recognition, and a live eraser ring.
* **Take your notes with you:** Export annotated pages as **Single Page**, **Page Range**, or **Whole Book** in PDF or PNG format.
* **Built for e-ink:** Minimal screen flashing, a persistent corner quick-access icon, dynamic color-themed settings, and a clean installation that never touches KOReader's system files.

## Install

> **[Download the latest release from GitHub Releases ›](https://github.com/yanllsama/kopencil.koplugin/releases/latest)**

Unzip the download, copy the `kopencil.koplugin` folder into KOReader's `plugins` directory, and restart KOReader:

- **Kindle:** `koreader/plugins/`
- **Kobo:** `.adds/koreader/plugins/`
- **Android:** `koreader/plugins/` in app storage (will be soon)

> **Upgrading from `pencil.koplugin`:** Remove the old `pencil.koplugin` folder from `plugins/` before installing. Your existing strokes and settings are automatically detected and preserved.

## Start & Usage

1. **Open the plugin:** While reading a book, go to the top menu → **Tools → KOPencil**.
2. **Open the toolbar:** **Press and hold** the stylus still on the page, tap **Open Toolbar** in the menu, or use the **quick-access corner pen icon**.
3. **Choose a tool and pen:**
   - Switch between **Pencil**, **Marker**, **Highlighter**, and **Eraser** with a single tap.
   - Pick a **Pen Type (`✎▾`)**: `Fineliner`, `Ballpoint`, `Fountain`, `Calligraphy`, or `Graphite`.
   - Adjust stroke thickness smoothly with the **Pen Size** slider.
4. **Colors & Pen Case:**
   - Choose from 10 locked preset color swatches; the active color is highlighted with a bold black border, white inner ring, and high-contrast
   - Tap **Color Spectrum ›** (or long-press a color swatch on the edge strip) to pick any custom color. Saved custom colors appear in their own **My Custom Colors** row (up to 5 colors; long-press to remove).
   - Save favorite tool + color + size presets to the **`★` Pen Case** for instant one-tap switching.
5. **Shape Recognition & Native Text Highlighting:**
   - Draw a line, rectangle, circle/ellipse, or triangle and pause briefly at the end to snap it into a clean shape.
   - Hold the stylus side button (or use highlight mode) to create native KOReader text highlights directly.
6. **Advanced Settings:** Open **KOPencil Settings** to customize toolbar position, toolbar size (`35%–120%`), **Modern design** (left-rail layout) vs. the classic 2-tab layout, corner shortcut icon, night mode colors, eraser ring, and export options.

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
  * **EPUB:** When font size or layout changes, strokes re-anchor to their words, scale proportionally (including stroke thickness), and never bleed onto neighboring pages.
  * **PDF:** True PDF page-unit anchoring keeps ink and eraser hitboxes aligned across zoom, auto/manual crop, continuous scrolling, and screen rotation.
* **Live Eraser Ring (`EraserRing`):** Displays a clear ring cursor under the stylus tip while erasing (including hardware eraser ends and eraser side buttons).
* **Dual UI Layouts:** Switch between the classic 2-tab panel and the left-rail **Modern design** under *Settings → General*.
* **Rich Edge & Top Strip:** Built-in page turn buttons (`<` / `>`), quick color palette (long-press for Color Spectrum), **Pen Type (`✎▾`)** selector, and a parallel **`★` Quick Pen Case**.
* **Minimal Flash (e-ink friendly):** Popups refresh only on initial open within their own bounds; tab, tool, and color switches plus closing run without extra full-screen flashing.
* **Dynamic Color-Themed Settings:** Borders, active tabs, toggle switches, and picker accents automatically adapt to your active pen color with automatic contrast protection.
* **Flexible Sizing & Quick Access:** Scale the toolbar freely between `35%` and `120%`, and pin a quick-access pen icon to any of the 4 screen corners.
* **Hold-to-Straighten Shapes:** Automatically snaps lines, rectangles, circles/ellipses, and triangles when you pause at the end of a stroke.
* **Bookmarks & Night Mode:** Integrates annotated pages with KOReader bookmarks and supports natural colors in night mode.
* **PDF & PNG Export:** Export **Single Page**, **Page Range**, or **Whole Book**.
* **10 Languages (standard `.po` system):** Automatically follows KOReader's active language with zero compilation required (`l10n/`): English (`en`), Turkish (`tr`), German (`de`), French (`fr`), Spanish (`es`), Italian (`it`), Portuguese (`pt`), Russian (`ru`), Arabic (`ar`), and Japanese (`ja`).

## Notes

- **Other pen plugins:** Use one pen plugin at a time, as stylus plugins share KOReader's pen input hook.
- **Zero data loss:** Drawings and settings from older `pencil.koplugin` versions are automatically read and preserved.
- **Menu options:** The top menu includes `Enabled`, `Clear Current Page`, `Clear All Pages`, `Export`, `Preview Cache`, `Open Toolbar`, and `Advanced Settings`.

## Acknowledgements

Special thanks to:

- [**mysticknits**](https://github.com/mysticknits), creator of [**pencil.koplugin**](https://github.com/mysticknits/pencil.koplugin), which served as the foundation and starting reference for the first version of KOPencil.
- [**EmirErtorer**](https://github.com/EmirErtorer), creator of [**ink-away.koplugin**](https://github.com/EmirErtorer/ink-away.koplugin), for the inspiration behind the UI approach, clean highlighter wash, and minimal-flash e-ink experience.

## Contributing

KOPencil is under active development, so you may encounter occasional bugs. Please don't hesitate to report them — bug reports, feature suggestions, translations, and pull requests are always welcome via [GitHub Issues](https://github.com/yanllsama/kopencil.koplugin/issues) and Pull Requests.

## License

MIT (see [`LICENSE`](LICENSE)). Developed by [`yanllsama`](https://github.com/yanllsama).
