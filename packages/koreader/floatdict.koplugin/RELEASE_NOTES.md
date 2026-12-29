# v6.5.0 · 2026-12-29

## What's New in v6.5.0

In v6.5.0, FloatDict brings floating **Wikipedia** (with optional S/M/L images) and floating **Translate** (Google, DeepL, Gemini) directly onto your reading page, unified under one **3-tab Button Bar Editor** with smart inheritance. It also moves your busiest settings out of nested text menus into visual editors built for e-ink, adds **58 built-in monochrome SVGs**, **Minimal mode**, **Pin Top/Center/Bottom** with fixed card height, native `xray.koplugin` cards, a compact Smart Near-Word note dialog, an in-process 6-language FastDict stemmer, and lower memory and FAT32 overhead on real devices.

### Added
- **Floating Wikipedia with images:** Read clean Wikipedia article intros right inside the floating card without leaving your book, with a dedicated **Wikipedia** submenu right after **Dictionary**, optional lead images (**Small**, **Medium**, **Large** with proportional contain fit and Trapper-safe loading), clean display body (strips trailing `(full article : N kB)` hints), and a one-tap **Full** button to open the complete entry.
- **Floating Translate:** Translate single words and multi-line selections in a compact floating card with a dedicated **Translate** submenu, **Google Translate** (default, no API key), **DeepL** (Pro or `:fx`), and **Gemini** (`gemini-3.5-flash-lite` with `x-goog-api-key` and minimal thinking), target language selector, optional original text header, and **Copy** / **Details** actions (adapted from Darking404's code for FloatDict — thank you!).
- **Unified 3-tab `ButtonBarEditor` & smart inheritance:** One editor shared with the card gear menu featuring a **Dictionary | Translate | Wikipedia** segmented selector, conditional **Inherit from Dictionary** toggle (default ON, snapshot on disable), unified context buttons (**Full**, **Copy**, **Details**), `Icons` / `Text` / `Mixed` and `Line` / `Duotone` / `Custom` segmented controls, a live SVG preview strip, inline **Shown** toggles and `↑`/`↓` controls, dimmed inactive rows, stable active-first pagination (7 visible rows), a row-tap mini-inspector, and **Use icons for Kindle tabs** plus **Dictionary tab icon** moved inside the editor (leaving only bar heights in Appearance).
- **`Pin Close right` & hold `↑`/`↓` reorder:** Unified across `Classic`, `Kobo`, `Kobo Compact`, and `Kindle`. Locks **Close popup** flush right behind visually centered dividers with safe spacing in both the preview strip and card bar (excluded from `1..N` numbering and reorder arrows), automatically deduplicates Close on cards `>= 85%` tall while inheriting any custom Close icon, always renders `×` (`>= 44dp`) even in Text mode, and jumps a button straight to the top or bottom on long-press of `↑` or `↓`.
- **58 built-in button icons, Add Note / Settings / Context actions & Mixed mode:** English filenames across 29 Editorial Line and 29 Bold Duotone SVGs (upgraded from 44 in v6.4.1 with **Got It**, **Forgot**, **Close**, **Settings**, **Full**, **Copy**, and **Details** pairs, plus the **Add Note** bar action). **Mixed** mode lets each button use either its icon or its text label independently.
- **External plugin adapter registry (`ext:*`):** Standardized `EXTERNAL_ADAPTERS` registry with X-Ray-before-AI priority, opt-in highlight-dialog harvest (AI Dictionary), collision-free AI Assistant vs AI Dictionary labels, `Action (Plugin)` formatting across all 5 l10n catalogs, grouped Small menu headings, compact anti-orphan hidden headings in `ButtonBarEditor`, and dormant `ext:*` preservation across Dictionary, Translate, and Wikipedia bars.
- **Visual `HighlightStylePicker`:** 3-column paginated grid with live *"lexicon"* previews, inline **Thickness** and **Darkness** steppers, global default (`★`) via **Set default** or long-press, and draft-safe **Use style** confirmation.
- **Visual `PopupAppearanceEditor`, `Card transition animations` & live font preview:** Fixed-height modal with live wireframes for `Classic`, `Kobo`, `Kobo Compact`, and `Kindle`, 5-way positioning (**Near word**, **Screen edge**, **Top**, **Center**, **Bottom** — with **Center** floating dual top/bottom rules on Kindle), **Minimal mode** and **Fixed card height** toggles, a dynamic **Max card height (auto-fit)** label with a dashed ceiling wireframe when **Fixed card height** is off, a full-width **Card transition animations** checkbox directly underneath, inline `−`/`+` steppers, Kindle bar height controls (disabled on non-Kindle styles), and a **Buttons & Icons…** footer shortcut. The font picker shows a live *"lexicon"* sample.
- **`ReorderListPopup` & Card height `SpinWidget`:** In-place reordering for **Dictionary order** and **Small menu buttons** (*Selected* `↑`/`↓`/`×` + *Available* toggles), and `SpinWidget` for **Card height** without a keyboard dialog.
- **Compact `Edit note` dialog (Smart Near-Word):** Adding or editing a note opens a compact dialog positioned near the word above the virtual keyboard so the selection stays readable. Cards and the small menu close cleanly before opening note/action dialogs, and **Cancel** deletes a newly created highlight immediately.
- **Instant 6-language FastDict morphological stemmer:** Pure-Lua in-process on-miss stemmer for **IT, ES, PT, FR, DE, and EN** that resolves inflected forms and enclitics without spawning `sdcv` or running fuzzy search.
- **Pin Top/Center/Bottom, Fixed card height & Close popup button:** Lock cards to the top, vertical center (**Pin to center (always)**), or bottom edge, keep cards at maximum configured height, and add a customizable **Close popup** button. Center positioning also works with Kindle style (floating with both top and bottom rules) and centers the Smart Near-Word `Edit note` dialog.
- **Native `xray.koplugin` integration:** Display spoiler-safe X-Ray entries (characters, places, and terms) as a popup card before or after dictionaries, with refined menu grouping.
- **Minimal mode:** Strips any dictionary card down to headword and definition (by @Pacatoz in #20).
- **Native Dispatcher action (`Open FloatDict menu`):** Registered as `floatdict_open_menu` (`general = true`) for QuickMenu, gestures, or physical keys in Reader and File Manager, with a standalone `TouchMenu` fallback.
- **New popup font sizes (`14` and `18` pt) & live position labels:** Expanded `POPUP_FONT_SIZES` to 13 values (`12–44 pt`) (requested by @WIZARD012358 in #24), and added live slot numbers on **Move up/down** plus **Move to position…**.
- **Documentation & presentation site:** Added the Astro + Starlight site under `site/` with GitHub Pages deployment, updated v6.5.0 screenshots and docs, and refined mineral-sage typography with cross-platform font smoothing (excluded from release zips and OTA updates).

### Fixed & Improved
- **Near word 8 dp safety gap & 50% / 85% position rules:** Preserves an 8 dp gap above and below the selected word in **Near word** mode (shrinking the HTML viewport to fit the roomier side so the card never overlaps the selection). Adapts position availability cleanly to **Card height** whether **Fixed card height** is on or off (with inline hints in **Customize appearance** and automatic restoration of your saved mode): **Near word** stays active up to **50%**, **Screen edge** / **Top** / **Center** / **Bottom** up to **80%**, and from **>= 85%** the card opens near-fullscreen with quick top-right **Close** and locked positions.
- **Floating Translate & Wikipedia dialog lifecycle & clean e-ink dismissal:** Closed KOReader's `highlight_dialog` cleanly before presenting Floating Translate or Floating Wikipedia; wired the reader `dialog` on Translate/Wikipedia popups and forced an immediate `UIManager:setDirty(..., "ui")` e-ink refresh whenever `ReaderHighlight:clear()` runs with `hold_pos == nil` (including Trapper interrupts/errors, declined Wi-Fi prompts, and native **Details** closure), while preserving out-of-region refreshes during close animations so no temporary underline lingers on screen; guarded boolean `ui_highlight` passed by KOReader `v2026.07.2` on multi-line Translate; cleared cascade state and reader highlights on close; fixed Wikipedia `image_load_bb_func(false)` in-place Blitbuffer handling inside `Trapper:wrap`; fixed shadowed gettext `_` in Translate API key menu labels.
- **`anki.koplugin` bridge fixes:** Populated `fake_popup.window_list` in instantiation order (ending with `fake_popup`, mirroring `DictQuickLookup.window_list`) so `AnkiNote:set_word_trim()` no longer errors silently on nil; restored `selection_snapshot` when `highlight.selected_text` is nil before external callbacks; enabled error notifications (`notify_on_error = true`) for failed external actions.
- **Small Menu guards:** Runtime display now requires the master **Enable Floating Dictionary** toggle to be ON (turning it OFF closes both the small menu and open cards immediately), and `FloatingActionMenu` suppresses itself when an open card covers `>= 80%` of screen height or when no non-overlapping slot exists outside both card and selection.
- **StarDict CSS & HTML rendering:** Scaled absolute CSS units (`px`/`pt`/`rem`/etc.) to popup font size, switched `ScrollHtmlWidget` to `is_xhtml = false`, extracted and scaled inline `<style>` blocks, isolated CSS blocks per dictionary, tightened extraction patterns, and loaded `.css`/`res/` and per-dictionary `.lua` HTML fixers directly with mtime caching for neighbor lookups.
- **Nearby words & icon optical calibration:** Skipped `.syn` bounce-backs and verified distinct nearby lemmas, aligned `word_prev`/`word_next` disabled state, themed the title-bar close icon, balanced Close spacing, and optically recalibrated the `Close`, `Arrow Left`, and `Arrow Right` SVGs (Line and Duotone).
- **Legacy icon migration & FAT32/vfat-safe cleanup:** Existing Spanish icon names saved in `G_reader_settings` migrate automatically on startup, the icon picker hides obsolete duplicates without hiding custom user files, and OTA/developer updates remove stale bundled SVGs safely on FAT32/vfat (preserving case-only entries on case-insensitive filesystems).
- **Kindle Word to review sheet:** Docked full-bleed with a proportional close button, canonical `< >` ordering, and consistent alignment under `×` even when headers wrap to two lines.
- **Touch rows, WordReview contrast & pagination:** Clamped `FloatingActionMenu` row height with a 44 scaled-px floor, fixed WordReview multi-select contrast and DPI scaling, paginated **Buttons** and **Font** tabs for 800 dp screens, and bounded `justify` footer widths.
- **Cascade restore, About monogram & l10n:** Drained `cascade_history` in `closeAllCards()`, fixed `FD` monogram double-scaling, preserved `TouchMenu` parent stack on `ButtonBarEditor` close, and completed catalog parity across `en`, `es`, `it`, `pt`, and `pt-BR`.

### Performance, Reliability & Tests
- **Shared 4-style `CardRenderer`, no double MuPDF parse & lighter animations:** `preview.lua`, `floating_translate.lua`, and `floating_wikipedia.lua` share one card renderer; `resizeHtmlWidget()` re-layouts in place; `animation.lua` copies only the animated region; and visual pickers repaint without full-screen flashes.
- **Memory management & lower FAT32 I/O / RAM peaks:** `DictZip:close()` resets chunk caches (`cache`, `cache_count`); `FloatingDictionaryPopup:free(full)` frees thumbnails, `htmlwidget`/`htmlbox_widget`, and discarded header buttons; `preview.lua`, `floating_translate.lua`, `floating_wikipedia.lua`, and `actions.lua` free popups on close/drop/replace (including suppressed small menus and review cards); `keepActionMenuOnTop()` deduplicates `UIManager._window_stack` entries; `onCloseWidget()` captures `dimen` before freeing; language codes and `.ifo` booknames cache by mtime; the SVG disk cache is LRU-bounded; random WordReview `.idx` sampling runs in `O(1)` RAM; and saves use FAT/vfat backup-and-rollback.
- **Test coverage:** Expanded `tests/run.sh` to **30/30 suites** covering Floating Translate, Floating Wikipedia, external plugin adapters, 3-tab `ButtonBarEditor`, Dispatcher, visual pickers, Minimal mode, default and legacy icons, updater cleanup, X-Ray bridge, CSS scaling, HTML fixers, morphological stemming, and v6.5.0 user-report regressions (`test_user_reports_650.lua`, with Lua 5.2 `os.execute` CI compatibility).

### Updating
- Open **Floating Dictionary > Check for updates** inside KOReader.
- Update via [Storefront](https://github.com/ultimatejimmy/storefront.koplugin) if you have it installed.
- Or download `FloatDict.koplugin.zip` below and extract it into your KOReader `plugins/` directory.

Full Changelog: https://github.com/imanubdesigner/FloatDict.koplugin/compare/v6.4.1...v6.5.0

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
