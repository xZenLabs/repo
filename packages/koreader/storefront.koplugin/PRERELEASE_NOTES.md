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

# 26.11.24-beta · 2026-11-24

### Memory Conductor v2 — Hardening & API Upgrades

* **Earlier Startup Protection:** Installs Conductor hooks at module load time so plugins alphabetically before Storefront are protected during `:init()`.
* **Long-Running Subprocess Support:** Auto-extends slot leases (up to `600s`) for active child processes, probes `waitpid` (`WNOHANG`) to reap leaked PIDs immediately, and skips locking `double_fork` spawns.
* **NTP-Immune Monotonic Timing:** Uses KOReader's monotonic clock (`ui/time`) so Wi-Fi NTP time jumps cannot break subprocess TTLs or `1.5s` cooldowns.
* **Faster Pre-`fork()` & Reclaim Handling:** Debounces `stabilizeBeforeFork` (`2.0s`) to avoid double GC sweeps, adds post-subprocess cooldowns, directly fans out `onMemoryReclaim(level)` so `return true` cannot block other plugins, and rate-limits repeat reclaims (`5s`/`10s`).
* **Unschedule Fix:** Preserves `UIManager:unschedule`'s boolean return value and cancels multi-scheduled callbacks cleanly.
* **Developer API:** Added `dedupe_key`, `lease_s`, tracked `foreground` slots (with idempotent `done()`), and `Conductor.getStats()`.

**Docs:** [Memory Conductor & Developer API (Wiki)](https://github.com/ultimatejimmy/storefront.koplugin/wiki/9.-Memory-Conductor)



**Full Changelog**: https://github.com/ultimatejimmy/storefront.koplugin/compare/26.11.21-beta...26.11.24-beta

# 26.11.21-beta · 2026-11-21

### What's New: Storefront Memory Conductor

Storefront now includes a built-in **Memory Conductor** (`storefront_conductor`) that coordinates background tasks, `fork()` subprocesses, and cache eviction across **all installed KOReader plugins**—preventing Kindle's memory watchdog and Linux OOM killer from terminating KOReader when multiple plugins run simultaneously.

#### Key Features
* **Automatic Cross-Plugin Protection (Zero Configuration):**
  * **Background Timer Serialization:** Transparently wraps `UIManager:scheduleIn` and `unschedule` to serialize background plugin timers into a single-lane priority queue, preventing startup, wake, and Wi-Fi reconnect stampedes. Foreground UI actions, core KOReader timers, micro-timers (`<= 0.25s`), and active subprocess pollers continue with zero delay.
  * **Pre-`fork()` Copy-On-Write Stabilization:** Wraps `ffiutil.runInSubProcess`, `isSubProcessDone`, and `terminateSubProcess` to reclaim soft caches and flush LuaJIT GC debt before any plugin forks a child process, preventing parent-process CoW RAM duplication while background workers run.
  * **Kindle-Aware `/proc/meminfo` Thresholds:** Accurately accounts for `Shmem` on legacy Kindle kernels (Linux 3.0) and enforces safe RAM floors (`45 MB` soft / `28 MB` critical on `<= 512 MB` devices) before dispatching background work.
* **Developer API & Event Protocol (Zero Hard Dependency):**
  * **Level 1 (`MemoryReclaim` Event):** Plugins can implement `function MyPlugin:onMemoryReclaim(level)` to shed private in-memory caches on demand without importing Storefront.
  * **Level 2 (`storefront_conductor` API):** Plugins can request priority-managed execution slots (`foreground`, `interactive_bg`, `idle_bg`) via `pcall(require, "storefront_conductor")` with `Conductor.requestSlot()`, `Conductor.registerPlugin()`, `Conductor.reclaimMemory()`, and `Conductor.getMemoryStatus()`.

#### Documentation
* Full architecture details, standalone fallback templates, and API reference: **[Memory Conductor & Developer API (Wiki)](https://github.com/ultimatejimmy/storefront.koplugin/wiki/9.-Memory-Conductor)**

**Full Changelog**: https://github.com/ultimatejimmy/storefront.koplugin/compare/26.11.20...26.11.21-beta
