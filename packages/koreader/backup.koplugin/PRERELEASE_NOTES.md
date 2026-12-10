# 26.12.10-beta2 · 2026-12-10

New plugins, patches, fonts and dictionaries are now included in backups automatically. Items you've turned off stay off. If you installed something new and then opened the manual backup screen, it may have been saved as off by mistake, so check your selections once.

**Full Changelog**: https://github.com/ultimatejimmy/backup.koplugin/compare/26.12.10-beta...26.12.10-beta2

# 26.12.10-beta · 2026-12-10

## What's fixed

- **Selected Subfolders now backs up your books.** Backups made with this option were leaving every book out. Your saved folder selection will work as is.
- **New warning for empty selections.** If your selected folders don't contain any books, you'll be asked before the backup is created.
- **Backup reminders stick around** if a backup gets interrupted by another background task.

**Full Changelog**: https://github.com/ultimatejimmy/backup.koplugin/compare/26.12.8-beta...26.12.10-beta

# 26.12.8-beta · 2026-12-08

## 26.12.8-beta

### Fixed
- **Restoring settings could bring back old values.** Some backups held two copies of your KOReader settings file, and restoring could pick the older one. Things like menu favorites, row height and screenshot settings could revert. Backups now keep only your current settings, and restoring one of your existing backups picks the right copy. *Thanks to Dirk71 for the detailed report.*
- **Restores no longer leave a stray settings file behind.** That leftover file is what caused the duplicate copy in later backups. Restoring now cleans it up automatically.

**Full Changelog**: https://github.com/ultimatejimmy/backup.koplugin/compare/26.12.7-beta2...26.12.8-beta

# 26.12.7-beta2 · 2026-12-07

## 26.12.7-beta2

This beta is mostly about making restores safer, especially for reading history and stats.

### Fixes

- **Restoring reading history & stats no longer crashes KOReader.** Your statistics are now put in place the next time KOReader starts, so nothing gets swapped out while KOReader is still using it. *(#22)*
- **Restores no longer get stuck on "Applying changes".** If something goes wrong partway through, you'll see an error message instead of a frozen progress bar.
- **Fixed a hidden glitch in the book folder list** that could break restores of history backups. Affected settings repair themselves automatically, and older backups restore normally.
- **Damaged statistics in a backup are caught before they're restored.** The backup also saves a cleaner copy of your stats in the first place.
- **Undo after restore now covers reading history and stats**, not just settings and patches.
- **Restored files now get the right permissions.** Some systems used to get odd, read-only files after a restore.

### Improvements

- **Works better alongside Storefront.** Backup now cooperates with Storefront's memory management, so large backups, restores and cloud transfers don't compete with other plugins for memory on low-RAM devices.
- **Cleaner cloud sign-in for OneDrive and Google Drive.**
- **Updated translations** for all 19 languages.

*This is a beta. If you run into anything, please open an issue on GitHub.*

**Full Changelog**: https://github.com/ultimatejimmy/backup.koplugin/compare/26.11.6...26.12.7-beta2

# 26.11.2-beta · 2026-11-02

- Show hidden folders in the file picker
- add snooze feature
- add option to backup books


**Full Changelog**: https://github.com/ultimatejimmy/backup.koplugin/compare/26.10.29-beta...26.11.2-beta
