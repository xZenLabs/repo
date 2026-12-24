# v2.3.0 · 2026-12-21

### Improvements
- Update checks automatically resume after AO3 rate limiting, respecting the server's requested cooldown.
- The scheduled resume time is displayed in Update Review, with an option to cancel automatic resumption.
- Update summaries now show chapter and word count differences directly in the list.
- Work update details consistently display full chapter counts, including unknown and planned totals.
### Bug fixes
- Fixed rendered downloaded works opening an unnecessary intermediate list.
- Fixed Back navigation returning to the list instead of the previous menu.
- Fixed rate-limited works being skipped during update checks.

**Full Changelog**: https://github.com/GallowsDove/AO3Lib.koplugin/compare/v2.2.0...v2.3.0

# v2.2.0 · 2026-12-21

### New features
- Configurable tap and long-press actions for works, authors, series, tags, saved filters, users and subscriptions.
- Custom saved filter icons, with support for Bookshelf’s icon picker and custom SVG/PNG icons.
- Redesigned search menu for easier navigation between saved filters.
### Improvements
- More consistent filtering across downloaded works and update review.
- Standardized deletion confirmations to prevent accidental deletions.
- Reduced memory usage and duplicate caching in Bookshelf integration.
- Fewer unnecessary screen redraws and storage writes, especially during update checks.
### Bug fixes
- Fixed tag browsing repeating the last page indefinitely.
### Other
- Added MIT license.

**Full Changelog**: https://github.com/GallowsDove/AO3Lib.koplugin/compare/v2.1.1...v2.2.0

# v2.1.1 · 2026-12-11

- Tiny release to fix some more inconsistent wording across the UI

**Full Changelog**: https://github.com/GallowsDove/AO3Lib.koplugin/compare/v2.1.0...v2.1.1

# v2.1.0 · 2026-12-11

- Add option to completly hide muted author's works in search
- Remove unnecessary AO3 request

**Full Changelog**: https://github.com/GallowsDove/AO3Lib.koplugin/compare/v2.0.3...v2.1.0

# v2.0.3 · 2026-11-27

- Fix a bug where, while being logged in, and setting timezone in AO3 settings to something different than UTC, updates could be triggered for unchanged works 

**Full Changelog**: https://github.com/GallowsDove/AO3Lib.koplugin/compare/v2.0.2...v2.0.3
