# v2.5.1 · 2026-12-26

### User interface

- Reorganized settings into more intuitive categories.
- Chapter selection in the comment reader.
- Simplified comment toolbar with direct access to chapter selection and refresh.
- Removed redundant comment actions while retaining inline replies.

### Performance

- Reduced unnecessary library redraws when navigating downloaded works.
- Reduced redundant AO3 requests when browsing subscriptions.

### Fixes and improvements

- Fixed the keyboard blocking chapter selection when writing comments.
- Improved preservation of reading position and comment drafts.

**Full Changelog**: https://github.com/GallowsDove/AO3Lib.koplugin/compare/v2.5.0...v2.5.1

# v2.5.0 · 2026-12-26

### User interface
- Contextual Subscribe/Unsubscribe, Mute/Unmute and bookmark actions based on the current account state.
- Active filter summaries in the search overview.
- More consistent menu labels, navigation indicators and confirmation dialogs.
- Failed account actions can now be retried without reopening the dialog.

### Performance
- Significantly reduced redundant AO3 requests when managing subscriptions, bookmarks, muted users, favorite tags, comments, kudos and reading lists.
- Faster HTML parsing for work listings, account forms and bookmark controls.
- Lazy loading of AO3 client components to reduce unnecessary memory usage.

### Fixes and improvements
- Fixed unnecessary login checks when AO3 rotates session cookies.
- Improved handling of unknown account states and irregular AO3 markup.
- Various internal refactoring and reliability improvements.

**Full Changelog**: https://github.com/GallowsDove/AO3Lib.koplugin/compare/v2.4.0...v2.5.0

# v2.4.0 · 2026-12-26

### New Bookshelf widgets

Four new customizable widgets, all working offline with your downloaded library.

- **Random AO3 work** – Discover something to read using configurable filters.
- **AO3 symbol distribution** – Visualize ratings, categories, warnings and completion status.
- **AO3 rankings** – Explore your most common fandoms, relationships, characters, authors, tags and languages.
- **AO3 library overview** – Display customizable library statistics.

### Performance improvements

- Faster startup, AO3 browsing and Bookshelf searches.
- Reduced memory usage and unnecessary library rescans.
- Faster reading history and EPUB metadata loading.
- Session caching to reduce redundant AO3 requests.

### Improved rate limiting

- Visible cooldown duration and expected retry time.
- Automatic request blocking during cooldowns, even across restarts.

### Other improvements

- Optional periodic library scans with configurable intervals.
- Independent AO3 tag search settings for Bookshelf.
- New performance statistics and configurable logging levels.
- Improved EPUB update reliability and reading progress recovery.
- Numerous fixes involving authentication, bookmarks, pagination and metadata parsing.

---

**Full Changelog**: https://github.com/GallowsDove/AO3Lib.koplugin/compare/v2.3.0...v2.4.0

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
