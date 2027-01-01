# v1.7.0-beta.1 · 2027-01-01

A speed test build: books and the library open faster, most of all the first time after a start. Your settings and reading data stay as they are.

### Changed

- **The library opens much faster the first time after a start.** Folder counts and the first covers are remembered between starts.
- **Books open faster with the opening card on.** KOReader's "Opening file" message no longer covers the card for books in folders.
- **Home appears sooner when you leave a book.** Your progress is saved right after home is shown.
- **Lighter library pages**, a quicker "recent" order in big libraries and less memory used after a start.

### Please check

- Opening and leaving a few books, and that your place is kept after a restart.
- Covers and folder counts after adding, moving or deleting books.

To go back, install [1.6.2](https://github.com/EmirErtorer/CyberUI.koplugin/releases/tag/v1.6.2).

# v1.0.5 · 2026-10-27


### Added
- A size setting for the covers in the recent list on home (System > Home >
  Recent covers): S, as before, up to XL.
- All books in the Library menu: every book of every folder in one list.

### Fixed
- Exit left KOReader running behind a frozen screen when CyberUI was open;
  it now quits.
- With Project: Title installed, the menu over home was missing the entries
  of every plugin, CyberUI's own included.
- Toggling the frontlight inside a book opened from CyberUI turned it on and
  straight off again.
- KOReader 2025.10 crashed at start with CyberUI installed (it looked up the
  home folder in a way only newer KOReader has).
