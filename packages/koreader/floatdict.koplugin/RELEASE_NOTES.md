# v6.3.0 · 2026-12-22

## What's New in v6.3.0

Thanks to everyone on r/koreader for the feedback, feature ideas, and bug reports that shaped this release.

### Added
- **Kobo Compact** popup style with header buttons placed beside the headword to save vertical space.
- **Visual SVG icon picker** modal for choosing button icons.
- **Nearby dictionary words** browsing (**Previous word** / **Next word** buttons via FastDict, hidden by default).
- **Edit word** optional action (hidden by default) to remove diacritics or adjust letters and re-run lookups inside the floating card.
- **Cascade lookups** directly from Word Review definitions.
- **Italian translation** (`l10n/it.po`) and complete translations across all existing catalogs (37 previously missing strings added, including Spanish).

### Fixed
- **Dictionary presets and profiles** are now respected by default: FloatDict preserves KOReader's active dictionary order and per-book preferences (with a **Reset to default** option in **Dictionary order**), scopes Word Review and FastDict nearby-word fallbacks to enabled dictionaries only, and schedules on-open Word Review after Profiles auto-exec runs.
- **Word Review** now defaults **Word source** to **Only saved words** (avoiding unsolicited random-word popups and startup lookup delays on books with no saved words; random words remain selectable in **Word Review > Word source**).
- **Built-in Vocabulary Builder** detection now checks `ui.vocabbuilder` (with `ui.vocabulary_builder` as fallback), fixing both the dimmed **Save destination** menu item and word mirroring.
- **Highlight styles** submenu now reliably captures and opens.
- **Small selection menu** no longer overlaps the dictionary card near screen edges.

### Updating
- Open **Floating Dictionary > Check for updates** inside KOReader.
- Update via [Storefront](https://github.com/ultimatejimmy/storefront.koplugin) if you have it installed.
- Or download `FloatDict.koplugin.zip` below and extract it into your KOReader `plugins/` directory.

# v6.2.5 · 2026-12-20

First release of FloatDict.

### Fixed

- Word Review no longer shows the same words again and again. The random number generator is now seeded when the plugin loads.
- Words marked as mastered are no longer chosen for the review card that appears when you open a book.
- Plugin files are now loaded from the plugin folder under their own names. This prevents conflicts with other installed plugins that use common file names such as `updater.lua`.
- Added Portuguese (`pt`) and Brazilian Portuguese (`pt-BR`) to the Language menu in `l10n.lua` and removed the duplicate `l10n/l10n.lua`.
- Added the missing `InfoMessage` import in `main.lua` when building FastDict index caches.

### Changed

- Split `main.lua` into single-responsibility modules under `modules/`.
- The built-in updater now checks FloatDict releases and downloads `FloatDict.koplugin.zip`.
- The README was rewritten in English, with popup screenshots, light/dark logos, and a dedication to the original author.

### Added

- About screen (`about.lua`) with a stacked e-ink FloatDict logo (`floatingdictionary-images/logo.svg`).
- Extra footer SVG icons (`LAPIZ.svg`, `MARCADOR.svg`, `TRADUCIR.svg`).
- Offline LuaJIT test suite under `tests/` (including `tests/test_wordreview.lua` and `tests/test_l10n.lua`), with StarDict fixtures and KOReader stubs.
- `tools/release-zip.sh` to package only runtime files into `FloatDict.koplugin.zip`.
- MIT `LICENSE` file.

### Installation

Download `FloatDict.koplugin.zip`, unzip it, and copy the `FloatDict.koplugin` folder into KOReader's `plugins` folder. Restart KOReader.

### SHA-256

```text
6f530f45bf6e15ba45909987ff015a5ab29dc54470292e286a308f9bfd74d596  FloatDict.koplugin.zip
```
