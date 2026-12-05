# calibre-26.12.6 · 2026-12-04

This update protects your cloud library when Google Drive has trouble answering.

## Fixed

- **Your cloud library is protected from connection errors.** A failed Google Drive request could be mistaken for an empty library, which risked saving over your real one.
- **No extra folders from failed requests.** A bad connection can no longer lead Nimbus to create a second copy of its folders.
- **Clearer failures.** If Google Drive has a problem, the sync now stops and tells you, so you can try again.

If you use Google Drive, please update.


**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/26.12.4-beta8...calibre-26.12.6

# calibre-26.12.5 · 2026-12-04

## Fixes

- **Updating from inside Calibre works again.** The updater could stop with an error before asking you to install.

## One-time manual update

If you saw that error, your copy **can't update itself**. Download `NimbusCalibre.zip` below, then in Calibre go to *Preferences → Plugins → Load plugin from file*, choose the zip and restart Calibre.

This release also includes the *OneDrive 401* download fix from the previous one.

**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/calibre-26.12.4...calibre-26.12.5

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
