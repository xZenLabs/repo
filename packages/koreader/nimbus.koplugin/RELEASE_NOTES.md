# calibre-26.12.4 · 2026-12-04

## Fixes

- **OneDrive downloads work again.** Calibre could hit a *401* error when reading from OneDrive, even though the connection test passed.

**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/26.12.4-beta5...calibre-26.12.4

# 26.12.3.3 · 2026-12-03

- Fixed books **keeping the wrong title**, or showing up as repeats of another book, after a cloud copy was removed. Your book list is rebuilt once after updating, so the first scan may take a bit longer.

**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/26.12.3.2...26.12.3.3

# 26.12.3.2 · 2026-12-03

- **Fixed:** the library could fail to load on some Android devices with a "Permission denied" error. Folders Nimbus isn't allowed to open are now skipped.
- Nimbus no longer searches your *whole storage* for books when your book folder is somewhere inside it.



**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/26.12.3.1...26.12.3.2

# 26.12.3.1 · 2026-12-03

- Fix bug with transparent book covers (rare)

**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/26.12.3...26.12.3.1

# 26.12.3 · 2026-12-03

This release is all about picking up where you left off.

### Fixed

- **Jumping to your synced page now works for EPUBs.** Before, the page never moved, even if you tapped *Jump*.
- Positions from other devices, such as an XTEink running CrossPoint, are now picked up when you open a book.
- Opening or closing a book no longer overwrites a position another device saved to your sync server.
- Sync now sends your current progress, not the percentage from earlier in the session. PDFs and other paged books send the right page number too.

### Changed

- **No more jump prompts.** Nimbus now takes you to a position that is further along or was read more recently, even if that means going back. To return, use KOReader's *go back to previous location*.
- The **Auto-Jump to Latest Page** setting has been removed.
- If **Sink** or KOReader's **Progress sync** is set to sync automatically, Nimbus lets it do the jumping and still saves your position to Nimbus Cloud.

**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/26.12.2.3...26.12.3
