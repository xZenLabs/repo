# 26.12.16 · 2026-12-17

## What's new in 26.12.16

### Edit and delete X-Ray entries
You can now fix the X-Ray yourself instead of living with what the AI got wrong.

- **Edit entries on a full page.** The description opens in a full-screen editor you can page through.
- **Rename characters and edit aliases.** Choose whether a change applies to the *whole book* or only *from the current page on*, so spoilers stay protected.
- **Delete entries you don't want.** Restore them any time from *Maintenance > Deleted Entries*.
- **Your edits stick.** AI updates, lookups, chapter scans and *Rebuild X-Ray Data* all keep what you changed, and treat your corrections as fact.
- **Later history catches up.** After a correction, that entry's history is quietly rebuilt in the background.

### Timeline
- **Edit, delete or regenerate individual events.** Regenerating never reads past your current page.
- **Summarize button.** Get a *Short* or *Detailed* summary built only from events you've already reached.
- **Optional Timeline Reminder.** After time away from a book, X-Ray can offer to open the Timeline. It's off by default.

### Find Mentions
- **More accurate.** Mentions now land on their real page, including in books with no table of contents.
- **No more freezing.** Scanning happens in the background.
- **Highlights work past the 500th hit.**
- **Jumps from mentions and images are added to KOReader's *Back* history.**

### Fixes
- **Underlines.** Titles and pronouns inside aliases ("His Majesty", "Little one") no longer get underlined everywhere. Bits of longer words, like "one" in "anyone", are skipped too.
- **Repeat scans.** Opening a book no longer re-runs the whole-book underline scan every time.
- **Scan progress bars** now actually move.
- **Series books** no longer lose or hide text from earlier books.
- **UI freeze** during merges is gone.
- **Non-touch devices.** The Enter and D-pad centre keys work everywhere *Return* does, and focus highlighting only shows when it's useful.
- **E-ink.** Editor text is darker and easier to read.

### AI models
- **Updated model lists** for Gemini, ChatGPT, Claude and DeepSeek. Retired models are switched over to a current one automatically.

Thanks to @Pepe-PL for the timeline summary idea and @Lactorn for the Find Mentions reports and fixes.

**Full Changelog**: https://github.com/ultimatejimmy/xray.koplugin/compare/26.11.30...26.12.16

# 26.11.30 · 2026-12-01

## New Features

- Custom HTTP headers for Custom APIs: Added custom1_headers and custom2_headers options to xray_config.lua so you can pass extra headers (one Header-Name: value per line) with your requests. Handy if your self-hosted endpoint or proxy sits behind something like Cloudflare Access.

## Improvements

- Better memory management and background task coordination: Added optional integration with Storefront's Memory Conductor. When Storefront is installed, X-Ray coordinates its background scans, catch-up fetches, and update checks to avoid memory spikes on low-RAM e-readers, clears caches when memory gets tight, and cleanly cancels background work when your device goes to sleep.
- Translation updates: Updated UI translations and localized AI prompts across all supported languages.

## What's Changed
* Translate Polish UI strings and fix README duplication by @Pepe-PL in https://github.com/ultimatejimmy/xray.koplugin/pull/171
* Fix https://github.com/ultimatejimmy/xray.koplugin/issues/172 for Kobo readers

## New Contributors
* @Pepe-PL made their first contribution in https://github.com/ultimatejimmy/xray.koplugin/pull/171

**Full Changelog**: https://github.com/ultimatejimmy/xray.koplugin/compare/26.11.20...26.11.30

# 26.11.20 · 2026-11-20

This release includes a major behind-the-scenes cleanup of the plugin, a fix for underlines not showing up on Kobo devices, and several fixes for spoiler gating, character detection, and unit conversion.

### Underlines & Kobo Fixes
- **Fixed underlines on Kobo:** Entity and unit conversion underlines now use KOReader's native view module system instead of hooking into the page paint loop, which fixes missing underlines on Kobo devices.
- **Wavy underline fallback:** If wavy SVG rendering fails or isn't supported on a device, underlines now fall back cleanly to a solid line instead of disappearing.
- **More reliable unit scanning:** If a background unit scan doesn't produce a usable cache, the plugin now falls back to scanning in-process.
- **Cleaner entity underlines & tooltips:** Overlapping matches on the same phrase are now deduplicated so longer names win cleanly, entity footnote taps respect your toggle state, and tooltip auto-dismissal no longer hits timer cancellation errors.
- **Sidecar cache reliability:** Improved directory creation when saving unit and entity caches.

### Character & Spoiler Fixes
- **Better protagonist & family name handling:** Improved AI prompts and name-matching logic so first-person protagonists are reliably extracted, and relational names (like *"Nick"* and *"Nick's Dad"*) are kept as separate characters instead of being merged or flagged as duplicates.
- **Spoiler-safe incremental updates:** Batch and incremental fetches now preserve each character's earliest introduction and story-arc states properly, so characters stay visible on earlier pages of a fetched window without leaking future descriptions.
- **Spoiler-safe mention highlighting:** Highlighting mentions on a page now respects unlocked aliases instead of revealing spoiler-gated ones.

### Other Improvements
- **Major code refactor:** Split the oversized main plugin and UI files into smaller, focused modules to make future updates easier and safer.
- **Updated default Gemini model:** Switched the default primary model to `gemini-4-hydrogen` with Gemini 4 thinking-level support.
- **Cleaner request cancellation:** Canceling an active AI request now also stops any running sequential background tasks.

### What's Changed
* fix: guard nameless terms during X-Ray merge by @thankarezos in https://github.com/ultimatejimmy/xray.koplugin/pull/166
* Some UI tweaks

### New Contributors
* @thankarezos made their first contribution in https://github.com/ultimatejimmy/xray.koplugin/pull/166

**Full Changelog**: https://github.com/ultimatejimmy/xray.koplugin/compare/26.11.9...26.11.20

# 26.11.9 · 2026-11-09

## Entity Underlining (optional new feature)

You can now have X-Ray underline characters, locations, historical figures, and terms directly on your book pages as you read. Tapping any underlined name brings up an instant description pop-up without losing your place.

A huge thank you to @Dukko for creating the original user patch that inspired and kicked off this native feature!

**This feature is opt-in and fully configurable.**

### What's New

- **In-Book Entity Underlining**: Automatically underlines people, places, and terms found in your X-Ray data. Tapping an underlined item opens its summary right on the page.
- **Customizable Underline Styles**: Choose from solid, wavy, dotted, dashed, or double underlines with adjustable line thickness and contrast to suit your screen.
- **Tooltip & Footnote Displays**: Pick between a compact tooltip bubble pointing to the word or a bottom panel, along with customizable auto-close timers.
- **Frequency & Category Controls**: Highlight every mention or keep things tidy by only underlining the first appearance per chapter. You can also toggle characters, locations, terms, or historical figures independently.
- **Instant Inline Fetch Support**: When you look up and fetch a new entity while reading, it gets underlined across your book immediately.
- **Smart Matching**: Dialogue transcripts, all-caps speaker tags, and chapter headings are cleanly detected without accidental matches on common lowercase words.

### Bug fixes

- Fix #163 
- Fix #164 

*Note for users who previously installed Dukko's `2-xray-entity-footnotes.lua` patch: entity underlining is now built directly into the plugin, so the old patch file in your patches folder can be safely removed.*


**Full Changelog**: https://github.com/ultimatejimmy/xray.koplugin/compare/26.11.5...26.11.9

# 26.11.5 · 2026-11-05

This release introduces instant X-Ray lookups directly from text highlights, dedicated support for anthologies and short story collections, background unit scanning, and several performance optimizations and bug fixes.

### Instant X-Ray Popups on Highlight

You can now jump straight into X-Ray details when selecting a character, location, or term on the page, skipping intermediate dictionary popups or highlight menus.

* **Direct lookups on text selection**: When enabled, long-pressing or highlighting a word or phrase that matches an X-Ray entry immediately opens its profile or footnote popup.
* **Smart fallback**: If you select an entire sentence, an ordinary word, or text without an X-Ray entry, KOReader’s standard dictionary or highlight menu opens as usual.
* **One-tap access to the highlight menu**: When an X-Ray popup opens from a selection, a new **Highlight Menu** button appears in the action bar. Tapping it restores your text selection and opens KOReader's native highlight menu so you can create notes, highlight text, translate, or look up terms in external dictionaries without losing your place.
* **Configurable X-Ray mode setting**: Choose how X-Ray integrates with reading under *Settings* → *X-Ray Mode Settings*:
  * *Button in Menu* (Default): Classic behavior; adds an X-Ray button inside KOReader's dictionary and highlight menus.
  * *Auto-Popup on Highlight*: Displays X-Ray data instantly whenever a match is highlighted.
  * *Disabled*: Hides in-text X-Ray buttons completely.

### Anthology & Short Story Collection Support

If you read short story collections, anthologies, or omnibus editions, X-Ray now recognizes them and organizes content story by story instead of combining every character across the entire volume into one massive list.

* **Current story focus**: While reading inside a collection, characters, locations, and timeline events for *This Story* are prioritized right at the top of the menu.
* **Collapsible story sections**: Other stories in the collection are neatly organized into collapsible sections showing titles and page numbers.
* **Recurring characters across stories**: Characters who return across different stories (such as recurring detectives or companions) are tracked seamlessly across story boundaries without losing story-specific descriptions.
* **Story-aware spoiler protection**: Future story headers and their characters stay hidden until you actually reach that story in the book.

### Improvements & Fixes

* **Background unit conversions**: Unit scanning now runs asynchronously in the background so it never interrupts page turns or reader responsiveness.
* **Unit converter refinements**: Fixed recurring feature prompts and eliminated redundant scans when flipping between chapters ([#159](https://github.com/ultimatejimmy/xray.koplugin/issues/159)).
* **Timeline generation**: Fixed an issue where timeline events were not generating during full-book prefetching ([#160](https://github.com/ultimatejimmy/xray.koplugin/pull/160)).
* **Claude thinking level**: Resolved compatibility issues with newer Claude model versions and thinking level settings ([#127](https://github.com/ultimatejimmy/xray.koplugin/issues/127)).
* **Cache & disk optimizations**: Eliminated redundant cache saves and series file re-reads during background updates, noticeably improving speed on older e-ink devices ([#156](https://github.com/ultimatejimmy/xray.koplugin/issues/156)).
* **Network checks**: Addressed an issue where silent network checks could temporarily stall the UI during slow DNS lookups ([#161](https://github.com/ultimatejimmy/xray.koplugin/issues/161)).
* **List navigation**: Expanding or collapsing folded story sections on later menu pages now maintains your scroll position instead of jumping back to the first page.
* **Spoiler & prefetch reliability**: Improved spoiler protection boundaries and prefetch collision handling to keep summaries safe and downloads reliable.

**Full Changelog**: https://github.com/ultimatejimmy/xray.koplugin/compare/26.10.22...26.11.5
