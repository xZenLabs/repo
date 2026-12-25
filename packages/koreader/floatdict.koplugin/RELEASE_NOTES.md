# v6.4.1 · 2026-12-25

## What's New in v6.4.1

v6.4.1 builds on the momentum of our holiday release with a focused round of stability, polish, and everyday convenience. Thank you to everyone who keeps testing on real e-readers, sharing ideas, and helping make FloatDict smoother for every reader.

### Added
- **Five new original icon pairs (44 built-in icons total):** **X-Ray**, **AI Assistant**, **Anki**, **History**, and **Add Note** in both **Editorial Line** and **Bold Duotone** (10 new 40x40 monochrome SVGs, under 1 KB each, NanoSVG-ready).
- **Three new optional button actions (hidden by default):** **Search dictionary** (opens an empty lookup box ready to type), **Lookup history** (one-tap history view), and **Vocabulary Builder** (one-tap launch when available) (`u/andy10019andy`).
- **About & Updates submenu:** groups **About**, stable **Check for updates**, **Check for beta updates**, and a separate **Developer updates** submenu (`Development branch`, `Install branch`, `Reset to latest stable release`, and installed source status) in both reader and file-browser menus.
- **Lean branch & zipball installs:** GitHub zipball and branch installs are filtered through the same 76-file runtime allowlist as release archives, keeping docs, tests, and CI files off e-ink flash storage.

### Fixed & Improved
- **Background FastDict cache builds for large dictionaries:** cold lookups on dictionaries over 4 MiB (`.idx` + `.syn`) now answer immediately via `sdcv` without freezing and build their `.fdx` cache in a low-priority forked subprocess using a flat-memory streaming scanner (verified on a 32 MiB Wiktionary index on physical Kindle) (`Jonas Fraiteur, PR #22`).
- **Small selection menu polish:** disabled on tall cards where it got in the way.
- **Updater UX improvements:** **Check for updates** always stays on releases, updating to a release resets any active dev branch, and Android devices with `canRestart() == false` now show a clean close-and-reopen prompt instead of triggering a restart crash.

### Reliability, Safety & Maintenance
- **UTF-8 and memory safety:** UTF-8 safe truncation across popup text, Word Review context, and release notes so multi-byte characters are never split; discarded dynamic-height HTML widgets are freed; `Dict:close()` releases cached index blobs; malformed engine results fall back safely to `sdcv` (`Jonas Fraiteur, PR #22`).
- **OTA updater hardening:** wrapped both `Trapper:dismissableRunInSubprocess` calls inside `Trapper:wrap` (removing the erroneous callback 3rd argument so checks and installs run off the UI thread), fixed pre-release beta semver ordering (`6.4.1` is no longer treated as older than `6.4.1-beta.1`), switched connection gating to `isConnected` / `runWhenConnected`, rejected non-file/non-directory archive entries (such as symlinks), and added atomic `.tmp` downloads with `socketutil.file_sink` (300 s timeout) plus a shell-quoted `curl` fallback.
- **CI and tests:** added GitHub Actions workflow with `luacheck` (0 warnings / 0 errors across 25 files), plus new test suites for updater, UTF-8 truncation, and large-dictionary streaming builds.

### Updating
- Open **Floating Dictionary > About & Updates > Check for updates** inside KOReader.
- Update via [Storefront](https://github.com/ultimatejimmy/storefront.koplugin) if you have it installed.
- Or download `FloatDict.koplugin.zip` below and extract it into your KOReader `plugins/` directory.

# v6.4.0 · 2026-12-24

## What's New in v6.4.0

With Christmas here, v6.4.0 is a small holiday gift to DisastrousPatience83 (creator of the original Floating Dictionary) and to everyone in the community who shared feedback, screenshots, ideas, and bug reports. Every release carries that same hope: to keep the light on and help readers meet new words and keep reading.

### Added
- **Original icon families (34 SVGs total):** Editorial Line and Bold Duotone (17 pairs, 40x40 monochrome, NanoSVG-safe, 26px base size).
- **Custom icon packs & visual picker upgrades:** browse external and hidden (`/.***`) folders or pick a single SVG/PNG file directly via `PathChooser`, multi-token **Search**, **Go to page**, fast 6,000+ icon pack scanning, and automatic crisp black `currentColor` SVG rendering (`u/Ramo_Rami`).
- **Kindle style customization:** top tab icons, customizable Dictionary tab and Previous/Next word icons, and adjustable top/bottom bar heights (`u/de4dgrl`).
- **Full-screen card height (up to 100%):** resize popups up to 100% for long learner dictionaries while short entries stay compact; automatic top-right **Close** button at >=85% (customizable via **Appearance > Close button icon**), top status bar clearance, and vertical swipe dismiss (`u/andy10019andy`).
- **Quick dictionary navigation & page-turn buttons:** hold Prev/Next for first/last dictionary, tap counter (e.g. `1/3`) or dictionary name for direct picker (`u/uanitasuanitatum`), and physical/Bluetooth page-turn buttons flowing across dictionaries at definition boundaries (`ericexisting`, PR #19).
- **Edit word upgrades:** **Find in definition** and **Search with preset** inside **Edit word** (`u/uanitasuanitatum`).
- **Word Review auto-save:** opt-in toggle (off by default) that saves looked-up words to Word Review without duplicating into Vocabulary Builder (`u/Longjumping_Ad_1177`).

### Fixed & Improved
- Unified 1.0x icon sizing, integer-rounded button dimensions, symmetric inner padding and card border margins across all four styles, damped icon scaling across font sizes, and enlarged Kobo Compact header icons without truncating headwords (`u/Ramo_Rami`).
- **Kindle top bar polish:** optical alignment of icon tabs with text tabs (FreeType baseline/x-height), Close button X aligned to exact tab vertical axis, active tab underline tightly anchored to label at constant scaled gap regardless of Top bar height, and full Top bar height clickable on every tab (text, icons, X).
- Relative plugin `self.path` handling on Kindle/Kobo via `realpath` when saving/resolving custom icons.
- Nearby-word stepping preserves all other dictionaries; dynamic height no longer shrinks short entries into cramped scroll boxes (`u/uanitasuanitatum`).
- Small selection menu avoids overlapping both dictionary card and selected word.
- External plugin compatibility (Anki, WordReference, etc.): `fake_popup` parity (`handleEvent`, `onCloseWidget`, `is_wiki_fullpage`, table link URIs, top-level dirtying on search, highlight preservation across replaced loading popups, `DELAY_CLEAR_HIGHLIGHT_S`) (`u/uanitasuanitatum`).
- Kindle-only options shown only when Kindle style is active; compact bottom bar heights honored cleanly.

### Reliability, Safety & Maintenance
- **Full-disk write safety:** checked write and close before atomic rename in `wordreview.lua` (`saveHistory`, `saveHistoryToPath`) and `stardict.lua` (`_build_cache`), removing temp files on failure.
- **File descriptor and memory safety:** closed dictionary handles on `ensure_index()` errors and before quarantine in `engine.lua`; decoupled `rawSdcv` closure from per-document `FloatingDictionary` instance (prevents `ReaderUI` retention); guarded `rd.data_dir` and `words` before FastDict lookups; wrapped `buildFastDictCaches()` in `pcall`.
- **Corrupt file and archive hardening:** bounds checks on dictzip RA subfield/chunk table, rejected `chlen==0`, checked truncated chunk reads and `f:seek()`, idempotent `DictZip:close()`, validated non-negative `wordcount`/`synwordcount`/`expected_count`, guarded `.idx`/`.syn` NUL/length, cleaned empty `.fdx` probe files, guarded non-table entries in `collectSavedWordRows`, rejected absolute archive paths in `updater.lua`.
- **Lifecycle and performance:** restored `addToDictButtons`, `highlight.onHoldRelease`, and `highlight._resetHoldTimer` in `destroy()`; nil guard on `UIManager._repaint` upvalues in `animation.lua`; cached `masteredCount()` in Flashcards.
- **Cleanup and tests:** removed deprecated `name` in `_meta.lua`, unused `outer_w` in `button_widgets.lua`, duplicate branch in `l10n.lua`; wrapped `test_nearby_results` in `T.case` and added regression tests for dictzip, engine, Kindle tab alignment/underline, and Close button.

### Updating
- Open **Floating Dictionary > Check for updates** inside KOReader.
- Update via [Storefront](https://github.com/ultimatejimmy/storefront.koplugin) if you have it installed.
- Or download `FloatDict.koplugin.zip` below and extract it into your KOReader `plugins/` directory.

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
