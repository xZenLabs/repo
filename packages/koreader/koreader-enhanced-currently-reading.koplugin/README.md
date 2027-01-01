<div align="center">
  <img src="assets/simpleui-plus-logo.svg" width="76" height="76" alt="SimpleUI Plus Logo">
  <h1>SimpleUI Plus</h1>
  <p><em>A richer homescreen for KOReader — Cover Deck, 39 reading metrics, 45 progress visuals &amp; profiles.</em></p>
  <p>
    <a href="https://github.com/yanllsama/koreader-enhanced-currently-reading/releases/latest">
      <img src="https://img.shields.io/github/v/release/yanllsama/koreader-enhanced-currently-reading?style=flat&label=Release&color=0EA5E9&labelColor=18191B&logo=github&logoColor=white" alt="Release">
    </a>
    <a href="https://github.com/yanllsama/koreader-enhanced-currently-reading/releases">
      <img src="https://img.shields.io/github/downloads/yanllsama/koreader-enhanced-currently-reading/total?style=flat&label=Downloads&color=0EA5E9&labelColor=18191B" alt="Downloads">
    </a>
    <a href="https://github.com/yanllsama/koreader-enhanced-currently-reading/commits/main">
      <img src="https://img.shields.io/github/last-commit/yanllsama/koreader-enhanced-currently-reading?style=flat&label=Updated&color=0EA5E9&labelColor=18191B" alt="Updated">
    </a>
    <a href="LICENSE">
      <img src="https://img.shields.io/github/license/yanllsama/koreader-enhanced-currently-reading?style=flat&label=License&color=0EA5E9&labelColor=18191B" alt="AGPLv3 License">
    </a>
  </p>
  <p>
    <a href="https://github.com/yanllsama/koreader-enhanced-currently-reading/releases/latest"><strong>Download Latest</strong></a>
    &nbsp;&middot;&nbsp;
    <a href="#install">Install</a>
    &nbsp;&middot;&nbsp;
    <a href="#start--usage">Usage</a>
    &nbsp;&middot;&nbsp;
    <a href="#screenshots">Screenshots</a>
    &nbsp;&middot;&nbsp;
    <a href="#features">Features</a>
    &nbsp;&middot;&nbsp;
    <a href="#change-log">Changelog</a>
  </p>
</div>

<p align="center">
  <img src="assets/showcase.png" width="100%" alt="SimpleUI Plus — A richer homescreen for KOReader">
</p>

| Version | Author | Compatibility | Languages | License |
| :---: | :---: | :---: | :---: | :---: |
| **`v3.02`** | [`yanllsama`](https://github.com/yanllsama) | KOReader + SimpleUI (`simpleui.koplugin`) | 9 (`en` `tr` `de` `es` `fr` `it` `nl` `pl` `pt`) | AGPLv3 |

**SimpleUI Plus** (`simpleui_plus.koplugin`) is the next-generation evolution of Enhanced Currently Reading — transformed from a standalone `module_currently_yanllsama.lua` file into a full, independent KOReader plugin for **SimpleUI**.

It integrates cleanly with SimpleUI at runtime via in-memory hooks without modifying any `simpleui.koplugin` files on disk, delivering a multi-book Cover Deck, 39 reading metrics, 45 progress visual variants, color screen (RGB32) theming, 2D live positioning, and a built-in profile manager.

* **Zero core edits & guided setup:** Runs cleanly alongside `simpleui.koplugin` with a built-in first-run setup wizard (`wizard.lua`).
* **Multi-book Cover Deck:** Switch between 1, 3, 5, or 7 recent or TBR books with a vertical swipe or tap.
* **39 metrics & 45 visuals:** Combine 7 statistic groups with 15 Ring, 15 Vertical Bar, and 15 Horizontal Bar styles backed by daily, weekly, monthly, and yearly goals.
* **Color theming & live positioning:** Customize RGB32 colors, `0–30 px` rounded borders, header styles, and exact X/Y placement with partial e-ink repaints.

## Install

> **[Download the latest release from GitHub Releases ›](https://github.com/yanllsama/koreader-enhanced-currently-reading/releases/latest)**

1. **Remove the old module (if installed):** If you previously placed `module_currently_yanllsama.lua` manually inside `simpleui.koplugin` (or `simpleui_ext.koplugin`), delete it to avoid conflicts.
2. **Copy the plugin folder:** Unzip **`simpleui_plus.koplugin.zip`** and copy the **`simpleui_plus.koplugin`** folder into KOReader's `plugins` directory:
   - **Kindle:** `koreader/plugins/`
   - **Kobo:** `.adds/koreader/plugins/`
   - **Android:** `koreader/plugins/` in app storage
3. **Restart KOReader:** Requires **SimpleUI** (`simpleui.koplugin`) to be installed and enabled.

## Start & Usage

1. On first launch after installation, the **SimpleUI Plus Setup Wizard** will guide you through enabling the module automatically.
2. You can also enable or customize it anytime from **SimpleUI → Homescreen Settings → Modules**.
3. Swipe vertically or tap stacked covers on the **Cover Deck** to switch between your recent or TBR books.
4. Use the compact **Stat Picker** (`stats_editor.lua`) and **2D Live Position Editor** (`position_editor.lua`) to fine-tune layout, colors, and progress visuals live.
5. Save your favorite setups as profiles or switch quickly using **Quick Profile Switch** (`default_profiles.lua` includes 12 built-in presets).

## Screenshots

<table>
  <tr>
    <td width="33%" valign="top"><a href="_screenshots/1.png"><img src="_screenshots/1.png" alt="Cover Deck and reading stats"></a><br><sub>Cover Deck paired with chapter stats, reading pace, and progress rings.</sub></td>
    <td width="33%" valign="top"><a href="_screenshots/2.png"><img src="_screenshots/2.png" alt="Progress bars and reading time"></a><br><sub>Horizontal progress bars with remaining time and daily goal tracking.</sub></td>
    <td width="33%" valign="top"><a href="_screenshots/3.png"><img src="_screenshots/3.png" alt="Weekly goals and vertical bars"></a><br><sub>Weekly &amp; daily goals paired with crisp vertical progress bars.</sub></td>
  </tr>
  <tr>
    <td width="33%" valign="top"><a href="_screenshots/4.png"><img src="_screenshots/4.png" alt="Custom color theme and ring"></a><br><sub>Color-screen (RGB32) theming with rounded borders and progress ring.</sub></td>
    <td width="33%" valign="top"><a href="_screenshots/5.png"><img src="_screenshots/5.png" alt="Minimal dashboard layout"></a><br><sub>Flexible grid rows, columns, and category header styles.</sub></td>
    <td width="33%" valign="top"><a href="_screenshots/6.png"><img src="_screenshots/6.png" alt="Detailed customization layout"></a><br><sub>Clean e-ink layout designed for quick glances on the homescreen.</sub></td>
  </tr>
</table>

## Features

* **Standalone Plugin & Setup Wizard:** Works alongside `simpleui.koplugin` with zero core file edits and includes a first-run setup wizard (`wizard.lua`).
* **Cover Deck (1 / 3 / 5 / 7 Books):** Stacked multi-book cover deck with vertical swipe and tap-to-switch between recent or TBR books.
* **39 Statistics Metrics (7 Groups):** Chapter pages/time left, highlights & notes counts, today/week/month/year/all-time stats, reading streak, estimated finish date, and a compact live Stat Picker (`stats_editor.lua`).
* **45 Progress Visual Variants:** 15 Ring styles (`15%–150%`), 15 Vertical Bar styles, and 15 Horizontal Bar styles backed by daily, weekly, monthly, and yearly goals, plus a detailed **Book Stats** popup (`module_currently_books_stat.lua`).
* **Color Screen (RGB32), Borders & Headers:** Custom colors for text, backgrounds, borders, and visuals, `0–30 px` corner radius, `1–4` columns × `1–7` rows, and 10 category header styles.
* **2D Live Position Editor & Fluid Previews:** Single-window X/Y slider with `-`/`+` fine-tuning, selectable window sizes/positions, partial e-ink repaints, and landscape orientation support.
* **Profile System:** 12 built-in presets (`default_profiles.lua`), save/lock/export, bulk-purge unlocked presets, and Quick Profile Switch.
* **9 Languages (standard `.po` system):** English (`en`), Turkish (`tr`), German (`de`), Spanish (`es`), French (`fr`), Italian (`it`), Dutch (`nl`), Polish (`pl`), and Portuguese (`pt`).

## Change Log

**v3.02 / v3.0.x**
* **Architecture & Setup:** Transformed from a single drop-in module (`module_currently_yanllsama.lua`) into a full KOReader plugin (`simpleui_plus.koplugin`) that integrates via in-memory hooks without modifying `simpleui.koplugin` files on disk; added a first-run Setup Wizard (`wizard.lua`).
* **Cover Deck & Layout:** Replaced the single cover with a 1 / 3 / 5 / 7 book Cover Deck; added cover spacing, cover size, Stats/Visuals width ratio (`40%–85%`), and side padding controls.
* **Statistics & Grid:** Expanded from 10 to 39 metrics across 7 groups; added a live docked Stat Picker, `1–4` columns × `1–7` rows, and 10 header styles.
* **Progress Visuals & Goals:** Expanded from 6 bars to 45 visual variants (15 Rings, 15 Vertical Bars, 15 Horizontal Bars) with daily/weekly/monthly/yearly goals and a detailed Book Stats popup.
* **Appearance, Positioning & Profiles:** Added RGB32 color theming, `0–30 px` rounded borders, a 2D X/Y Live Position Editor, landscape orientation support, and a full profile manager with 12 built-in presets.

**v2.0.0**
* Added full CoverDeck integration with swipe up/down gesture support.
* Added vertical data bars tracking daily page goals and total book progress.
* Complete UI overhaul with rounded frames, boxed statistics layout, and a dedicated "Text and Font Settings" menu.
* Restructured Settings Menu into logical sub-menus and renamed the module to `module_currently_yanllsama.lua` for `simpleui_ext.koplugin`.

**v1.0.0 (Original Release)**
* Initial release with dynamic grid system, basic statistic visibility/sorting controls, and Smart Info Screen for book summaries.

## Contributing

Bug reports, feature suggestions, translations, and pull requests are always welcome via [GitHub Issues](https://github.com/yanllsama/koreader-enhanced-currently-reading/issues) and Pull Requests.

## License

GNU AGPLv3 (see [`LICENSE`](LICENSE)) — the same license as KOReader. Developed by [`yanllsama`](https://github.com/yanllsama) for the KOReader and SimpleUI community.
