# 26.12.10-beta · 2026-12-10

This beta is mostly about making Storefront safer, plus some fixes for using it offline.

## Safer installs
- **Storefront can now check that its plugin and font lists really come from us** and haven't been tampered with along the way. You can see the result under *Settings > Catalog & Search*. Nothing gets blocked yet.
- **Downloads are checked** to make sure they match what was published.
- Storefront now **refuses plugin files that try to write outside their own folder**.

## Offline fixes
- Fixed freezes and stalls when your device has no connection, or Wi-Fi without internet (thanks @thaiphucc!)
- Your cached catalog is no longer thrown away when a refresh fails.

## Heads up
- **Direct GitHub API mode is being retired.** The Storefront catalog updates every hour, so you shouldn't need it. If you do, please [let me know why](https://github.com/ultimatejimmy/storefront.koplugin/discussions).
- Adding a GitHub token no longer switches you to Direct API mode.
- Update checks for private repositories no longer work.

## New Contributors
* @thaiphucc made their first contribution in https://github.com/ultimatejimmy/storefront.koplugin/pull/5097

**Full Changelog**: https://github.com/ultimatejimmy/storefront.koplugin/compare/26.12.9-beta2...26.12.10-beta

# 26.12.9-beta2 · 2026-12-09

## What's new in 26.12.9-beta2

More refinement to Storefront's memory protection, plus a few improvements for plugin developers.

### Smarter background jobs
- **Better memory estimates.** Storefront learns how much memory each background job needs. It now measures only what the job itself uses, so things you're doing at the same time, like opening a book, no longer make a job look more expensive than it is. Fewer updates get postponed for no good reason.
- **No more getting stuck.** If a job is skipped because there isn't enough memory, Storefront now gradually lowers its estimate, so a job that was once expensive isn't skipped forever.
- **Quicker for things you're waiting on.** Jobs you're actively waiting for, like loading covers, now give up waiting for memory after about 6 seconds instead of 30.
- In testing on a memory-limited setup, KOReader stayed up in every run, with the system closing background work instead of KOReader. *As before, on a struggling device some background updates may be postponed.*

### Fixes
- A background job that starts its own helper process is no longer mistaken for a timer doing heavy work, which could briefly delay unrelated background timers.

### For plugin developers
- The Memory Conductor API is now version 3. `cancel` and `on_cancel_bg` are told why a job was stopped (low memory, lease expired, suspend and so on), so a plugin can carry on with its other work when only one job was stopped. Existing plugins keep working unchanged.
- The wiki now has a complete API reference for the Memory Conductor.

*This is a beta. If you run into anything odd, please open an issue on GitHub.*

**Full Changelog**: https://github.com/ultimatejimmy/storefront.koplugin/compare/26.12.9-beta...26.12.9-beta2

# 26.12.9-beta · 2026-12-09

## Fixes

- ReaderBackdrop catalog now loads reliably on devices without IPv6. Some Kindles and Wi-Fi setups couldn't reach the primary download source and had to fall back to a mirror. The mirror is now tried first, so the catalog updates faster and without the detour.
- Quieter logs. If the first download source fails but a backup works, that's no longer logged as a warning. You'll only see a warning in crash.log when every source fails. This applies to the ReaderBackdrop, screensaver, collections and fonts catalogs.

Thanks to @Gh9518 for the report (#5095).

**Full Changelog**: https://github.com/ultimatejimmy/storefront.koplugin/compare/26.12.8-beta2...26.12.9-beta

# 26.12.8-beta2 · 2026-12-08

## What's new in 26.12.8-beta2
This release is focused on keeping KOReader alive when memory gets really tight.

### Fewer low-memory crashes
- **Background jobs wait for room.** Storefront now learns roughly how much memory each background job needs (like a catalog update) and only starts it when there's enough free. If there isn't, it waits a little and tries again, or skips the job for now.
- **What you're doing comes first.** If memory runs very low while something is working in the background, that background job is stopped so the book or screen you're using keeps running.
- **If something has to go, it's the background job.** When the device truly runs out of memory, background tasks are now the first thing the system closes, not KOReader itself.
- **Smarter cleanup.** Storefront frees memory more carefully while background work is running, which avoids a memory spike at exactly the wrong moment.
- In testing on a memory-limited setup, KOReader stayed up in every run where the previous beta crashed. *The trade-off: on a struggling device, some background updates may be postponed or skipped.*

### New setting
- **Settings → Coordinate other plugins.** On by default. It lets Storefront hold back heavy background work from other plugins while memory is low. If another plugin ever acts strangely, turn this off; Storefront's own memory protection stays on either way.

### Fixes
- Storefront no longer loads its built-in catalog at the same time a catalog update is running, which could briefly double its memory use.
- When browsing patch repositories, only real, runnable patch files are listed now. Developer and test files are skipped.

*This is a beta. If you run into anything odd, please open an issue on GitHub.*

**Full Changelog**: https://github.com/ultimatejimmy/storefront.koplugin/compare/26.12.1-beta...26.12.8-beta2

# 26.12.1-beta · 2026-12-01


## Memory Conductor improvements

This update makes the Memory Conductor, which protects Kindles from running out of memory, safer for the other plugins on your device.

- **KOReader's own plugins are left alone.** Auto-suspend, auto-turn, auto-warmth, KOSync and the rest of the built-in plugins now run on their normal schedule and never wait in line.
- **Other plugins' timers are no longer dropped.** If memory was very low or the device went to sleep, a plugin's background timer could be lost for good. Now it just waits and runs once things settle down.
- **Fewer false alarms.** The Conductor no longer mistakes some of KOReader's own timers, like notification timeouts, for a plugin's background work.
- **Stuck background tasks get stopped** instead of overlapping with the next one.
- **Slightly lighter on the device.** Less time spent checking memory and fewer extra timers.
- **Small fix:** a plugin named something like "sink" is no longer confused with an unrelated window that happens to contain that word.

*If you saw odd delays in auto-sleep or page turning on a recent beta, this should fix it.*


**Full Changelog**: https://github.com/ultimatejimmy/storefront.koplugin/compare/26.11.24-beta...26.12.1-beta
