# calibre-26.12.7 · 2026-12-05

Nimbus can now tell you when there's a new version of the Calibre plugin.

## New

- **Update notifications.** When Calibre starts, Nimbus checks for a new plugin release and asks if you want to install it. It asks once per version, and after that you can install it from the Nimbus menu whenever you like.
- **You can turn it off.** Untick *Check for plugin updates when Calibre starts* in the Nimbus settings.

## Fixed

- **Update checks keep finding Calibre releases.** A run of KOReader releases could push them out of view, making Nimbus say you were up to date when you weren't.


**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/calibre-26.12.6...calibre-26.12.7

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
