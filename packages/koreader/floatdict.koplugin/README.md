<div align="center">

<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/brand/logo-floatdict-dark.svg">
    <img src="docs/brand/logo-floatdict.svg" alt="FloatDict" width="380">
  </picture>
</h1>

**A compact floating dictionary card for KOReader: instant StarDict lookups, floating translations, Wikipedia summaries, cascade navigation and per-book word review.**

[![KOReader Plugin](https://img.shields.io/badge/KOReader-Plugin-2EA44F?style=for-the-badge)](https://koreader.rocks)
[![Version](https://img.shields.io/github/v/release/imanubdesigner/FloatDict.koplugin?label=Version&color=1F6FEB&style=for-the-badge)](https://github.com/imanubdesigner/FloatDict.koplugin/releases/latest)
[![Lua](https://img.shields.io/badge/Lua-LuaJIT-2C2D72?style=for-the-badge&logo=lua&logoColor=white)](https://luajit.org)
[![Platforms](https://img.shields.io/badge/Kobo_·_Kindle_·_Android_·_Linux-555555?style=for-the-badge)](https://koreader.rocks)
[![i18n](https://img.shields.io/badge/i18n-EN_·_ES_·_IT_·_PT_·_PT--BR-0E8A16?style=for-the-badge)](l10n)
[![Carrying the light](https://img.shields.io/badge/Carrying_the_light_of-DisastrousPatience83-8957E5?style=for-the-badge)](#a-light-left-on-the-path)

[Quick Start](#quick-start) · [Architecture](#architecture) · [Usage](#usage-and-examples) · [Contributing](#contributing) · [The Story](#a-light-left-on-the-path)

</div>

> [!NOTE]
> **This is a continuation, not a beginning.** FloatDict carries forward the *Floating Dictionary* left behind by **DisastrousPatience83**, together with his farewell message and his blessing. He asked that anyone continuing it do so "with the same desire to help that it was born with." Surely that is what he would have wanted, and he would be glad to see it keep growing.
>
> **[Read *A Light Left on the Path*](#a-light-left-on-the-path)**

---

## Overview and Preview

KOReader's default dictionary opens a large window that pulls you out of the page. **FloatDict** replaces it with a compact floating card: select a word and the definition, dictionary source, result navigation and action buttons (**Wikipedia**, **Translate**, **Highlight**, **Save for review**) appear right where you are reading.

It also ships with **FastDict**, an in-process StarDict engine that answers exact-word lookups without spawning KOReader's external `sdcv` process, and **Word Review**, a per-book vocabulary review system.

<table align="center">
  <tr>
    <td align="center"><img src="docs/screenshots/floatdict-classic.webp" alt="Classic popup style" width="280"><br><sub>Classic</sub></td>
    <td align="center"><img src="docs/screenshots/floatdict-kindle.webp" alt="Kindle popup style" width="280"><br><sub>Kindle</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="docs/screenshots/floatdict-kobo.webp" alt="Kobo popup style" width="280"><br><sub>Kobo</sub></td>
    <td align="center"><img src="docs/screenshots/floatdict-kobo-compact.webp" alt="Kobo Compact popup style" width="280"><br><sub>Kobo Compact</sub></td>
  </tr>
</table>

| Popup style   | Description                                                                                            |
| ------------- | ------------------------------------------------------------------------------------------------------ |
| **Classic**   | Default. Rounded floating card with a full-width footer row of buttons.                                |
| **Kindle**    | Full-width panel docked to the screen edge; bold headword, italic body, buttons as tabs.               |
| **Kobo**      | Inspired by Kobo's dictionary: word, definition, dictionary name; compact buttons grouped on the left. |
| **Kobo Compact** | Slimmer Kobo layout without a footer bar: compact buttons sit in the header right beside the headword. |

---

## Key Features

- **Floating card** instead of the full-screen dictionary window, in four popup styles, with **Near word**, **Screen edge**, **Pin to top**, **Pin to center**, and **Pin to bottom** positioning plus optional **Fixed card height**.
- **Cascade lookups:** tap any word inside a definition (including Word Review definitions) to open a new card, with a breadcrumb trail back through the chain.
- **Multiple results and nearby words:** browse every matching dictionary with a `1/3` counter (tap it for a direct dictionary picker), previous/next arrows (hold to jump to first/last), or hardware page-turn buttons at definition boundaries; follow KOReader's dictionary presets and profiles by default (or set a custom order); and step to adjacent dictionary headwords (**Previous word** / **Next word**, via FastDict).
- **Floating Translate & Floating Wikipedia:** show multi-line translations (**Google Translate**, **DeepL**, **Gemini `gemini-3.5-flash-lite`**) with **Copy** / **Details** actions and clean dialog dismissal, and read **Wikipedia** article intros with optional **Small / Medium / Large** lead images and a one-tap **Full** button right inside the floating card.
- **FastDict:** pure LuaJIT + FFI StarDict engine (`.idx`, `.syn`, `.dict.dz`) with an in-process 6-language morphological stemmer (**IT, ES, PT, FR, DE, EN**) and automatic fallback to `sdcv`.
- **X-Ray integration:** when `xray.koplugin` is active for the book, show spoiler-safe characters, locations, historical figures, and terms as an **`X-Ray`** card alongside your dictionaries (even without a dictionary hit), placed before or after dictionaries.
- **Configurable 3-tab button bar & visual SVG icon picker:** one unified editor for **Dictionary**, **Translate**, and **Wikipedia** (with **Inherit from Dictionary** ON by default and snapshot on disable), **`Pin Close right`**, hold `↑`/`↓` jump reorder, Kindle tab-icon controls, and `Icons` / `Text` / `Mixed` display modes across all four popup styles. Ships with **58 original 40×40 monochrome SVG icons** (29 **Editorial Line** and 29 **Bold Duotone**), plus external/hidden folder browsing, multi-token search and page jump for large icon packs.
- **Third-party buttons:** surface buttons from other dictionary plugins (X-Ray, AI assistants, AI Dictionary, Anki) via the `ext:*` adapter registry with grouped headings.
- **Small selection menu & compact Smart Note:** up to five configurable actions (including **Add Note** and **Close popup**) when selecting text, placed automatically to avoid overlapping the dictionary card, plus a compact **Edit note** dialog positioned near the word above the virtual keyboard.
- **Smart Highlight:** turn any 2+ word selection into an instant highlight (off by default).
- **Word Review:** save words while reading, review them per book with style-matched popups (full-bleed docked in Kindle, centered card otherwise, always with a title-sized close button) and cascade lookup support, and optionally mirror them to **Vocabulary Builder**.
- **Appearance controls:** font, size, card height (dynamic or fixed), border, position (including top, center, and bottom pin), highlight style, transition animations.
- **Localization:** English, Spanish, Italian, Portuguese and Brazilian Portuguese.
- **Built-in updater** that checks GitHub Releases from inside KOReader.

---

## Architecture

FloatDict hooks into KOReader's dictionary flow. When FastDict is enabled, it patches `ReaderDictionary:rawSdcv`: exact searches are answered in-process, and everything else (fuzzy search, special query syntax, unsupported dictionaries, engine errors) falls through to the original `sdcv` path, so FastDict can only make lookups faster, never break them.

```mermaid
flowchart LR
    SEL["Text selection<br/>in KOReader"] --> MAIN["main.lua<br/>FloatDict plugin"]

    MAIN --> FD{"FastDict<br/>enabled?"}
    FD -- "exact search" --> ENG["engine.lua<br/>scans .ifo dictionaries"]
    ENG --> SD["stardict.lua<br/>binary search on .idx / .syn"]
    SD --> DZ["dictzip.lua<br/>random-access .dz reader"]
    FD -- "fuzzy / unsupported / error" --> SDCV["KOReader sdcv<br/>fallback"]

    DZ --> CARD
    SDCV --> CARD["Floating card<br/>Classic · Kobo · Kobo Compact · Kindle"]
    XR["xray_bridge.lua<br/>optional self.ui.xray"] -.-> CARD

    CARD --> ACT["Footer actions"]
    CARD --> CASC["Cascade lookup<br/>breadcrumb"]
    CASC --> MAIN
    ACT --> WEB["Wikipedia / Translate<br/>network required"]
    ACT --> HL["Highlight / Fulltext"]
    ACT --> WR["wordreview.lua<br/>per-book history"]
    WR -. optional .-> VB["Vocabulary Builder"]

    MAIN --> UPD["updater.lua<br/>GitHub Releases"]
    MAIN --> I18N["l10n.lua + l10n/*.po<br/>en · es · it · pt · pt-BR"]
```

<details>
<summary><b>Module map</b></summary>

| File                | Responsibility                                                                                                                          |
| ------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| `main.lua`          | Thin plugin entry point: lifecycle hooks, main menu registration, and plugin-scoped module loading.                                     |
| `modules/`          | 26 single-responsibility modules: shared 4-style `card_renderer.lua`, `floating_translate.lua`, `floating_wikipedia.lua`, `external_plugins.lua`, popup widgets, styles, visual editors (`ButtonBarEditor`, `HighlightStylePicker`, `PopupAppearanceEditor`, `ReorderListPopup`), button settings & SVG icon picker, overlay widgets, highlight styles, FastDict bridge, optional `xray_bridge.lua`, preview flow, animations, actions, and reader patches. |
| `engine.lua`        | Scans dictionary directories for `.ifo` files, answers batched exact lookups with `sdcv`-compatible filtering/ordering, and queries adjacent entries. |
| `stardict.lua`      | StarDict reader replicating sdcv 0.5.5 exact-search behavior, with sidecar `.fdx` offset caches and neighbor lookups.                   |
| `dictzip.lua`       | Random-access reader for `.dz` files (chunked, independently inflatable).                                                               |
| `wordreview.lua`    | Word Review: per-book history, review card, mastered words, Vocabulary Builder bridge.                                                  |
| `about.lua`         | About dialog with bundled monochrome SVG logo and attribution.                                                                          |
| `updater.lua`       | Checks and installs releases from GitHub.                                                                                               |
| `l10n.lua`, `l10n/` | Self-contained gettext loader and the `.po` translations.                                                                               |
| `floatingdictionary-images/` | 58 built-in English monochrome 40×40 SVGs (29 Editorial Line + 29 Bold Duotone) plus `logo.svg`.                               |
| `tests/`            | LuaJIT test suite: `run.sh`, shared `common.lua`, KOReader stubs in `kostubs/`, StarDict `fixtures/`.                                   |
| `tools/`            | `release-zip.sh` (builds the release package) and `parity_dump.lua`.                                                                    |

</details>

---

## Quick Start

### Prerequisites

- **KOReader** on a supported device (Kobo, Kindle, Android, Linux, and others).
- At least one **StarDict dictionary** installed in KOReader.
- Internet connection, only for **Wikipedia** and **Translate**.
- *(Optional)* KOReader's **Vocabulary Builder**, if you want saved words mirrored there.

> [!IMPORTANT]
> FloatDict does not bundle dictionaries. Without an installed StarDict dictionary there is nothing to look up.

### Installation

1. Download `FloatDict.koplugin.zip` from the latest [**Release**](https://github.com/imanubdesigner/FloatDict.koplugin/releases/latest).
2. Unzip it into KOReader's `plugins` directory. The archive already contains the `FloatDict.koplugin` folder:

```bash
# Replace [KOREADER_DIR] with your KOReader installation path, e.g.
#   Kobo:    /media/$USER/KOBOeReader/.adds/koreader
#   Kindle:  /media/$USER/Kindle/koreader
unzip FloatDict.koplugin.zip -d "[KOREADER_DIR]/plugins/"
```

3. Restart KOReader and open a book.
4. Go to the main menu, then **Settings**, and look for **Floating Dictionary**.

> [!NOTE]
> There is no `.env` or external configuration file. All options live in KOReader's menu and are stored in KOReader's own settings.

### First steps

1. Long-press a word: the floating card appears.
2. Open **Floating Dictionary** in the menu and make sure **Enable Floating Dictionary** is on.
3. Pick a look under **Appearance > Popup style** (Classic, Kobo, Kobo Compact, Kindle).
4. Choose your footer buttons under **Buttons & Icons > Dictionary bar buttons**.

<details>
<summary><b>Run the test suite (developers)</b></summary>

Tests run on plain LuaJIT, outside KOReader:

```bash
tests/run.sh                       # all tests and luac5.1 syntax check
LUA=luajit tests/run.sh            # pick the interpreter explicitly
```

The suite covers the FastDict modules (`dictzip`, `stardict`, `engine`), Word Review and the translations. The StarDict fixtures can be regenerated with `python3 tests/make_fixture.py`.

</details>

---

## Usage and Examples

### Look up and navigate

| Gesture                        | Result                                                                                                  |
| ------------------------------ | ------------------------------------------------------------------------------------------------------- |
| Long-press a word              | Opens the floating card.                                                                                |
| Tap a word inside a definition | Opens a cascade card (also works inside Word Review definitions); use the breadcrumb to go back.        |
| Previous / next arrows         | Move between results from different dictionaries (`1/3`); hold to jump to first/last, or tap the counter/name for a dictionary picker. |
| Page-turn buttons (`PgFwd`/`PgBack`) | Scroll long definitions; at the end/start of an entry, flow directly into the next (top) or previous (bottom) dictionary. |
| Previous / next word buttons   | Step to adjacent headwords in the active dictionary (via FastDict; enable in button settings).          |
| Edit word button               | Edit the looked-up word, **Find in definition**, or **Search with preset** (enable in button settings). |
| Action button                  | Highlight, Wikipedia, Translate, Fulltext search, Save for review, or third-party plugin actions.       |

### Menu paths

```text
Floating Dictionary
|-- Enable Floating Dictionary
|-- Appearance              > Customize appearance, Language, Preview font,
|                             Popup style, Minimal mode, Popup position,
|                             Card height, Fixed card height, Popup font size,
|                             Popup border thickness/darkness, Animations,
|                             [Close button icon], [Kindle layout]
|-- Buttons & Icons         > Button display, Icon set, Dictionary bar buttons
|-- Selection & Small menu  > Enable small menu, Small menu buttons, Smart Highlight
|-- Highlight styles        > Visual 3-column grid + native controls + 15 patterns
|-- Dictionary              > Dictionary order, Fast lookups (FastDict),
|                             X-Ray integration (Show X-Ray entries, X-Ray position)
|-- Translate               > Floating Translate, Engine (Google / DeepL / Gemini),
|                             Target language, API keys, Gemini model, Show original text header
|-- Wikipedia               > Floating Wikipedia, Show Full button, Show images,
|                             Image size (Small / Medium / Large)
|-- Word Review             > Manage saved words, Save destination, Auto-save,
|                             triggers, Word source
`-- About & Updates         > About, Check for updates, Check for beta updates,
                              Developer updates
```

### Word Review

Use **Save for review** from the card or the small selection menu. Saved words are tied to the book they came from, and a review card appears when you open or resume a book (defaults to **Only saved words**, so books with no saved words show no popup, and mastered words are never picked). The destination is configurable:

| Destination          | Behavior                                    |
| -------------------- | ------------------------------------------- |
| Word Review          | Per-book history only.                      |
| Vocabulary Builder   | Sent to KOReader's Vocabulary Builder only. |
| **Both** *(default)* | Saved in both places.                       |

### FastDict

Toggle it under **Floating Dictionary > Dictionary > Fast Lookups (FastDict)**.

> [!TIP]
> If a lookup feels slow or behaves oddly, turn FastDict off to compare. Unsupported cases already fall back to `sdcv` automatically.

### Updating

Use **Floating Dictionary > Check for Updates**, or replace the `FloatDict.koplugin` folder with a newer release and restart KOReader.

> [!WARNING]
> Wikipedia and Translate need a working connection. If Wi-Fi is off, KOReader asks whether to connect; declining keeps the dictionary card open.

<details>
<summary><b>Settings reference</b></summary>

**Appearance**

- **Language:** interface language of the plugin.
- **Preview Font / Popup Font Size:** typography inside the card.
- **Popup Style:** Classic, Kobo, Kobo Compact or Kindle.
- **Popup Position:** *Near word*, *Screen edge*, *Pin to top*, *Pin to center (always)*, or *Pin to bottom*. **Near word** stays active up to **50%** card height (disabled on Kindle style so tall cards do not cover the selected word); **Screen edge**, **Pin to top**, **Pin to center** (floating with both top and bottom rules on Kindle), and **Pin to bottom** remain available up to **80%**. From **85%** upward, the card opens near-fullscreen with an automatic top-right **Close** button and locks position controls. These thresholds apply whether **Fixed card height** is on or off, and lowering card height or leaving Kindle restores your saved choice automatically.
- **Card Height / Fixed Card Height:** maximum height as a percentage of the screen (20–100%), with an optional toggle to keep the card fixed at max height instead of shrinking to fit short entries. Position rules follow card height (Near word `<= 50%`, edge/pin modes `<= 80%`, near-fullscreen with quick **Close** and locked positions `>= 85%`).
- **Popup Border:** thickness and darkness.
- **Highlight Styles / Card Transition Animations:** highlight look and animation toggle.

**Dictionary**

- **Dictionary Order:** respects KOReader's dictionary presets, profiles and per-book order by default. Select a dictionary and use *Move up* / *Move down* to override the order, or *Reset to default* to return to KOReader's order.
- **Fast Lookups (FastDict):** on/off. See [Acknowledgements](#acknowledgements).
- **X-Ray integration:** optional spoiler-safe **`X-Ray`** card powered by `xray.koplugin` (**Show X-Ray entries** on by default; **X-Ray position** before or after dictionaries).

**Buttons & Icons**

- **Buttons Shown in Preview:** show/hide, reorder, rename (empty text restores the default label) and re-icon buttons through the visual SVG icon picker modal. Optional **Edit word** (off by default) opens a pre-filled input dialog to tweak the looked-up word and re-run the lookup without closing the card on cancel. Optional **Previous word** and **Next word** buttons (off by default) step through adjacent FastDict entries. Icons are the `.svg` files in `floatingdictionary-images/` (pencil, translate, bookmark, highlighter, Wikipedia, magnifier, arrows and more); drop your own black 40×40 SVG there and it shows up in the picker without a restart.
- **Enable Small Menu / Small Menu Buttons:** up to five buttons, including *Add Note* and third-party buttons, each with its own text. Requires **Enable Floating Dictionary** ON and card height below 60%; automatically suppressed when an open card covers 80% or more of screen height or leaves no non-overlapping slot.
- **Other Plugins:** master switch plus per-button *Move up/down*, *Hide/Show*, *Button text*, *Button icon*. When activated, the card closes, the other plugin runs, and the original highlight clears when its window closes.
- **Smart Highlight:** 2+ word selections become instant highlights; single words are unaffected. Off by default.

</details>

<details>
<summary><b>Advanced: stored setting keys</b></summary>

Settings are persisted by KOReader. Two keys are useful for debugging or scripting:

| Key                                          | Purpose                 |
| -------------------------------------------- | ----------------------- |
| `floatingdictionary_popup_position_mode`     | `near_word`, `screen_edge`, `top`, `center`, or `bottom`. |
| `floatingdictionary_card_fixed_height`       | Fixed card height on/off (default `false`). |
| `floatingdictionary_fastdict_enabled`        | FastDict on/off.        |
| `floatingdictionary_smart_highlight_enabled` | Smart Highlight on/off. |
| `floatingdictionary_xray_integration_enabled`| X-Ray integration on/off (default `true`). |
| `floatingdictionary_xray_result_position`    | `first` or `last` relative to dictionaries. |

Word Review keeps a per-book history file named `wordreview_history.lua`.

</details>

<details>
<summary><b>Troubleshooting</b></summary>

- **Wikipedia or Translate does nothing:** check your connection. For Translate, also check KOReader's translator settings.
- **Custom button text is cut off:** update to 6.2.0 or later (older versions capped labels at about 80 px).
- **Small selection menu does not appear:** enable **Selection & Small menu > Enable small menu**; on versions older than 6.2.0, update.
- **Display Mode, Select Mode or Extend Last Highlight are missing:** they were removed in 6.2.0.

</details>

---

<details>
<summary><b>Changelog</b></summary>

**6.5.0**

- *Added:* **Floating Translate** (**Google Translate** default, **DeepL**, **Gemini `gemini-3.5-flash-lite`**, target language selector, optional original text header, and **Copy** / **Details** actions; adapted from Darking404's code for FloatDict — thank you!) and **Floating Wikipedia** (article intros with optional **Small / Medium / Large** lead images, proportional contain fit, trailing hint cleanup, and one-tap **Full** button), each with its own top-level submenu right after **Dictionary**.
- *Added:* unified 3-tab **ButtonBarEditor** (**Dictionary | Translate | Wikipedia**) with smart **Inherit from Dictionary** (default ON, snapshot on disable), **`Pin Close right`** unified across all 4 styles (centered dividers, safe spacing, `>= 85%` dedup inheriting custom Close icon), hold `↑`/`↓` jump reorder, Kindle tab-icon toggle moved inside the editor, and `ext:*` external plugin adapters (`xray`, `AI Assistant`, `AI Dictionary`, `Anki`) with grouped headings.
- *Added:* **58 built-in 40×40 monochrome SVGs** (29 Editorial Line + 29 Bold Duotone, adding **Got It**, **Forgot**, **Close**, **Settings**, **Full**, **Copy**, and **Details** pairs plus the **Add Note** bar action), **`Icons` / `Text` / `Mixed`** display modes, FAT32/vfat-safe legacy Spanish icon migration & cleanup, visual **Highlight styles** grid, **PopupAppearanceEditor** (with **Card transition animations**, 5-position selector incl. **Center**, and dynamic **Max card height (auto-fit)** dashed ceiling), **ReorderListPopup**, live **Preview font** sample, **Minimal mode** (PR #20 by @Pacatoz), popup font sizes **14** and **18 pt** (issue #24 by @WIZARD012358), compact **Smart Near-Word `Edit note` dialog**, **Pin to top / center / bottom** (with dual Kindle rules when centered) and **Fixed card height**, native **X-Ray** card (`xray.koplugin`), in-process **6-language FastDict stemmer** (IT, ES, PT, FR, DE, EN), native **Dispatcher** action (`Open FloatDict menu`), and Astro + Starlight docs site (`site/`) with GitHub Pages workflow.
- *Fixed / Improved:* preserved an **8 dp safety gap** above and below the selected word in **Near word** mode (shrinking the HTML viewport to the roomier side so the card never overlaps the selection); refined card-height position thresholds (**Near word** active up to **50%**, **Screen edge** / **Top** / **Center** / **Bottom** up to **80%**, and near-fullscreen with quick **Close** and locked positions from **>= 85%**, independent of **Fixed card height**, with inline editor hints and automatic restoration when height is lowered); closed KOReader's `highlight_dialog` before showing Floating Translate or Floating Wikipedia; guarded boolean `ui_highlight` passed by KOReader `v2026.07.2` on multi-line Translate; fixed `anki.koplugin` bridge (`fake_popup.window_list`, `selection_snapshot` restore, error notifications); required **Enable Floating Dictionary** ON for the Small Menu (closing both menu and cards when turned OFF) and suppressed `FloatingActionMenu` on cards `>= 80%` tall or without a non-overlapping slot; **Word to review** popup style parity (full-bleed Kindle sheet, canonical `< >` order, 2-line `×` alignment); StarDict CSS/HTML scaling; FAT32/vfat backup-and-rollback saves; SVG cache hardening; DPI monogram fix; `FloatingActionMenu` row-height clamping; Word Review multi-select contrast; paginated **Buttons**/**Font** tabs on 800dp screens; `cascade_history` drain on `closeAllCards`; memory leak fixes (`DictZip:close()` cache reset, `FloatingDictionaryPopup:free(full)` / `htmlbox_widget` / discarded header button disposal, `action_menu_popup` stack dedup, `dimen` capture before `free()`); reduced FAT32 I/O, RAM peaks, and animation/MuPDF overhead; **30/30 test suites** (`tests/test_user_reports_650.lua`, Lua 5.2 `os.execute` CI compatibility).

**6.4.1**

- *Added:* 10 new 40×40 monochrome SVG icons (**X-Ray**, **AI Assistant**, **Anki**, **History**, and **Add Note** in both **Editorial Line** and **Bold Duotone**, bringing the set to **44 built-in icons** total, all under 1 KB and NanoSVG-ready); 3 optional button actions hidden by default (**Search dictionary**, **Lookup history**, and **Vocabulary Builder** quick action — suggested by `u/andy10019andy`); new **About & Updates** submenu grouping **About**, stable **Check for updates**, **Check for beta updates**, and a **Developer updates** submenu (`Development branch`, `Install branch`, `Reset to latest stable release`, and installed source status), filtering GitHub zipball and branch installs through the exact 76-file runtime allowlist.
- *Fixed / Improved:* cold FastDict lookups on large dictionaries (`>4 MiB` combined `.idx` + `.syn`) now defer to `sdcv` without freezing and build their `.fdx` cache in a low-priority forked background subprocess using a flat-memory streaming scanner (verified on a 32 MiB Wiktionary index on physical Kindle); UTF-8 safe truncation across popup text, Word Review context, and release notes so multi-byte characters are never split; discarded HTML popup widgets are freed, `Dict:close()` releases cache blobs, and malformed engine results fall back safely to `sdcv` (reported by **Jonas Fraiteur**, PR #22); small selection menu is disabled on tall cards; OTA updater now wraps `Trapper:dismissableRunInSubprocess` properly inside `Trapper:wrap`, fixes pre-release beta semver ordering, gates network checks on `isConnected` / `runWhenConnected`, blocks symlink archive entries, handles `Device:canRestart() == false`, and downloads atomically to `.tmp` with `socketutil.file_sink` (300 s timeout) plus a shell-quoted `curl` fallback.

**6.4.0**

- *Added:* two original 40×40 monochrome SVG icon families (**Editorial Line** and **Bold Duotone**, 34 icons total); external and hidden (`/.***`) custom icon folder and direct file browsing via KOReader's `PathChooser`, with multi-token filename **Search**, **Go to page**, fast scanning for 6,000+ icon packs, and automatic `currentColor` SVG rendering fix; card height up to **100%** with automatic top-right **Close** button (at ≥85%, customizable icon) and bidirectional swipe-to-dismiss when filling the screen; **Kindle style** tab icons, customizable Dictionary tab and Previous/Next word icons, and adjustable top/bottom bar heights; quick dictionary navigation (hold Prev/Next for first/last result, tap the dictionary counter or name for a direct dictionary picker, and physical/Bluetooth **page-turn buttons** flowing across dictionaries at definition boundaries); **Find in definition** and **Search with preset** inside **Edit word**; opt-in **Auto-save looked-up words** toggle in **Word Review** (off by default, never duplicates into Vocabulary Builder).
- *Fixed / Improved:* unified 1.0× icon sizing, integer-rounded button dimensions, symmetric card border margins, damped icon scaling across font sizes, and enlarged Kobo Compact header icons without truncating headwords; top status bar clearance for near-fullscreen popups; optical alignment for Kindle icon tabs and Close button with active tab underline anchored to the label across bar heights; relative plugin `self.path` handling on Kindle and Kobo when saving and resolving custom icons; nearby-word stepping now preserves all other dictionaries; dynamic card height no longer shrinks short entries into scrollable boxes; small selection menu avoids overlapping both the dictionary card and the selected word; Kindle-only options appear only when Kindle style is active; improved external plugin compatibility (Anki, WordReference, and others) with full popup parity, delayed highlight clearing (`DELAY_CLEAR_HIGHLIGHT_S`), and highlight preservation across replacement loading windows; hardened FastDict, `dictzip`, and Word Review I/O/error handling and removed deprecated `name` field from `_meta.lua`.

**6.3.0**

- *Added:* **Kobo Compact** popup style with header buttons beside the headword; visual SVG icon picker modal for button icons; optional **Edit word** action (off by default) to edit the looked-up word and re-run the lookup; nearby dictionary word browsing (**Previous word** / **Next word** buttons via FastDict); cascade lookups from Word Review definitions; Italian translation (`l10n/it.po`) and complete translations across all catalogs.
- *Fixed:* Highlight styles submenu now reliably captures and opens; small selection menu avoids overlapping the dictionary card near screen edges; built-in Vocabulary Builder detection now checks `ui.vocabbuilder` (enabling the **Save destination** menu and word mirroring); dictionary lookups now respect KOReader dictionary presets, profiles and per-book order by default (with **Reset to default** in Dictionary Order); Word Review and FastDict nearby-word lookups stay scoped to active dictionaries; Word Review now defaults its word source to **Only saved words** (preventing unwanted popups or startup scans on books without saved words).

**6.2.5: first FloatDict release**

- *Fixed:* Word Review no longer repeats the same words (PRNG seeded on load); mastered words are excluded from the open-book review card; plugin modules load under their own names, avoiding collisions with other plugins (e.g. `updater.lua`).
- *Changed:* the updater now checks FloatDict releases; README redesigned with a dedication to the original author.
- *Added:* regression test `tests/test_wordreview.lua`.

**6.2.0**

- *Added:* Kindle popup style; Other Plugins submenu; five-button small menu with third-party buttons; connection check before Wikipedia/Translate.
- *Fixed/Improved:* untruncated custom button text; small menu no longer limited to 62% width; cascade lookups keep popup position; cleaner third-party button launch.
- *Removed:* Display Mode (Personal, Minimal, Full, Language learner), Select Mode, Extend Last Highlight.

</details>

## Contributing

Ideas, questions and issues are welcome:

1. Open an [issue](https://github.com/imanubdesigner/FloatDict.koplugin/issues/new) to discuss a bug or feature.
2. Fork the repository and create a branch (`git checkout -b feat/my-change`).
3. Run `tests/run.sh` and keep changes small and focused.
4. Open a pull request describing what changed and why.

Translations are plain gettext files in [`l10n/`](l10n): add or improve a `.po` file to bring FloatDict to your language.

---

## License

FloatDict is released under the **MIT License**.

The original author left the code free to use "with complete freedom," and FloatDict will always keep all of its features available to everyone.

### Acknowledgements

- **DisastrousPatience83**, author of the original [Floating Dictionary](https://github.com/DisastrousPatience83/Floating-Dictionary.koplugin).
- **asxelot** and [fastdict.koplugin](https://github.com/asxelot/fastdict.koplugin), the project behind FastDict.
- The **[KOReader](https://github.com/koreader/koreader)** project and the authors of **StarDict** and **sdcv**, whose formats and behavior FastDict follows.

## Star History

<a href="https://www.star-history.com/#imanubdesigner/floatdict.koplugin&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=imanubdesigner/floatdict.koplugin&type=Date&theme=dark">
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=imanubdesigner/floatdict.koplugin&type=Date">
    <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=imanubdesigner/floatdict.koplugin&type=Date">
  </picture>
</a>

---

<div align="center">

## A Light Left on the Path

### With gratitude to DisastrousPatience83

</div>

> Every good tool begins as someone's idea, and a few of them become something more: a lantern left burning on the road for those who come after.
>
> **Floating Dictionary** was lit by **DisastrousPatience83**. It has helped many readers meet a new word and keep going.
>
> A book is never really finished while someone is still turning its pages. This project carries that same hope: to keep the light on, to leave room for new ideas, and to remember where the path began.
>
> Ideas, questions and issues are welcome here. This is a place for everyone who wants to keep the plugin growing.
>
> **Thank you for the words you gave us.**

<div align="center">

*FloatDict is built with the [original author's blessing](docs/about-me.png). It will always keep all of its features available to everyone.*

[![Where it began](https://img.shields.io/badge/Where_it_began-Original_Repository-8957E5?style=for-the-badge)](https://github.com/DisastrousPatience83/Floating-Dictionary.koplugin)

</div>
