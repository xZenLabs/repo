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
