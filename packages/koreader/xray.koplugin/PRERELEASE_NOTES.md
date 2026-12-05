# 26.12.5-beta · 2026-12-05

## Edit and delete X-Ray entries

You can now fix the AI when it gets something wrong.

- **Edit** descriptions, roles, status, occupation and gender. Your change applies from the page you're on, so earlier pages stay as they were.
- **Delete** entries you don't want. Updates won't add them back, and you can restore them from *Maintenance > Deleted Entries*.
- **Undo** your edits any time with the restore button on the edit screen.
- A new full-page editor, with *Page up* and *Page down* for long descriptions.

## Fixes

- Long popups no longer run off the screen.
- Enter and the D-pad centre button now work in popups and cards.
- Touch devices no longer show a highlight until you use the arrow keys.

## Good to know (beta)

- If X-Ray had already read ahead, later pages show your edited text until it learns something new.
- Names, aliases and timeline events can't be edited yet.
- *Rebuild X-Ray Data* removes your edits. Deletions are kept.

**Full Changelog**: https://github.com/ultimatejimmy/xray.koplugin/compare/26.12.4-beta...26.12.5-beta

# 26.12.4-beta · 2026-12-04

## 26.12.4-beta

### Fixed
- **No more long freezes after an X-Ray update.** On older e-ink devices, KOReader could stop responding for 10 to 30 seconds while new results were being added, especially in long books. Button presses made during that time would then all fire at once. ([#180](https://github.com/ultimatejimmy/xray.koplugin/issues/180))

### What's changed behind the scenes
- Figuring out where each *new* character, place or term first appears now happens **in the background**, so you can keep reading while it works.
- Entries you already have keep their existing spoiler position, with no need to search the book again.

### Good to know
- For a short while after an update, a brand new name might show up a little before its first actual mention. This corrects itself once the background step finishes.
- If your device is low on memory or you close the book early, the correction waits until your next X-Ray update.

**This is a beta.** If you still see freezes, or names showing up too early, please [open an issue](https://github.com/ultimatejimmy/xray.koplugin/issues) and include your device and a log.

Thanks to **@tramch** for the detailed report and timings.

**Full Changelog**: https://github.com/ultimatejimmy/xray.koplugin/compare/26.12.1-beta...26.12.4-beta

# 26.12.1-beta · 2026-12-02

- Fix bug with updater #177 
- Fix series cache bug #176 

**Full Changelog**: https://github.com/ultimatejimmy/xray.koplugin/compare/26.11.30...26.12.1-beta

# 26.11.24-beta2 · 2026-11-25

Fix #172 for Kobo readers

**Full Changelog**: https://github.com/ultimatejimmy/xray.koplugin/compare/26.11.24-beta...26.11.24-beta2

# 26.11.24-beta · 2026-11-24

## What's Changed

### New Features
- **Custom HTTP headers for Custom APIs**: Added `custom1_headers` and `custom2_headers` options to `xray_config.lua` so you can pass extra headers (one `Header-Name: value` per line) with your requests. Handy if your self-hosted endpoint or proxy sits behind something like Cloudflare Access.

### Improvements
- **Better memory management and background task coordination**: Added optional integration with Storefront's Memory Conductor. When Storefront is installed, X-Ray coordinates its background scans, catch-up fetches, and update checks to avoid memory spikes on low-RAM e-readers, clears caches when memory gets tight, and cleanly cancels background work when your device goes to sleep.
- **Translation updates**: Updated UI translations and localized AI prompts across all supported languages.

### Fixes
* Translate Polish UI strings and fix README duplication by @Pepe-PL in https://github.com/ultimatejimmy/xray.koplugin/pull/171

## New Contributors
* @Pepe-PL made their first contribution in https://github.com/ultimatejimmy/xray.koplugin/pull/171

**Full Changelog**: https://github.com/ultimatejimmy/xray.koplugin/compare/26.11.20...26.11.24-beta
