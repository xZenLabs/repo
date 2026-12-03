# 26.12.2.3 · 2026-12-03

## Fixes

- **OneDrive downloads work again.** Some people were getting a *401* error when syncing, uploading or downloading, even though the connection test passed.
- **Clearer errors when you're offline.** If OneDrive can't be reached, Nimbus now just says so and asks you to check your connection.
- **Fewer failures on shaky Wi-Fi.** When a server's address can't be found for a moment, Nimbus tries again before giving up.
- **Missing reading time is back.** Reading from earlier months wasn't being synced. It's uploaded the next time you sync, and time near the end of a month is no longer dropped.

## Also in the web app

- The reading statistics pages have been rebuilt, with weekly, monthly, yearly and all-time views, a calendar and **reading goals**.

**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/26.12.2.2...26.12.2.3

# 26.12.2.2 · 2026-12-03

fix bug when switching cloud providers

**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/26.12.2.1...26.12.2.2

# 26.12.2.1 · 2026-12-02

Fix bug that sets the start in value.

**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/26.12.2...26.12.2.1

# 26.12.2 · 2026-12-02

Library browsing performance improvements

**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/26.12.1.2...26.12.2

# calibre-26.12.1.2 · 2026-12-01

### Calibre plugin
- Syncing no longer overwrites a folder that was chosen in the web app or on a device.

**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/26.12.1...calibre-26.12.1.2
