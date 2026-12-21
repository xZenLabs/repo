# v1.5.0 · 2026-12-21

Suwayomi Client v1.5.0 lets you filter which server categories Library loads and improves Extensions navigation, speed, and batch updates.

## Library category filtering

Choose which server categories Library loads under **Settings > Library > Categories to load** or from the Library title menu ([#83](https://github.com/LK4D4/suwayomi.koplugin/issues/83)).

- Select one or more categories, or pick **All categories** to load your whole library. Deselecting every category reverts to **All categories**.
- Filtered loads query only the selected categories (supporting Default and non-default categories together) instead of fetching the full library, and display a filtered status subtitle in Library.
- When one category is selected and the category picker preference is automatic, Library opens that category directly.
- If selected categories no longer exist on the server, Library returns an empty result instead of falling back to an unfiltered load.

## Extensions improvements

- **Faster loads and cancelable fetches:** Opening Extensions and refreshing after install, update, batch update, or uninstall now reads stored extensions from the server (`queryExtensions`) instead of triggering a remote repository fetch every time, falling back automatically when the list is empty or on older servers. **Refresh extension list** still pulls updates from remote repositories. Dismissing the loading overlay cancels slow read-only loads without interrupting in-flight mutations ([#87](https://github.com/LK4D4/suwayomi.koplugin/issues/87)).
- **Language filtering, NSFW filtering, and sorting:** **Extension languages** in the title-bar menu filters uninstalled extensions for the current session (defaulting to your active source languages plus **All**) while keeping **Updates**, **Obsolete**, and **Installed** entries visible. **Show NSFW sources** in Browse settings controls whether uninstalled NSFW extensions appear. Lists now split into **Updates**, **Obsolete** (when non-empty), **Installed**, and **Available**, sorted alphabetically, with active search and language filters shown in the subtitle ([#86](https://github.com/LK4D4/suwayomi.koplugin/issues/86)).
- **Batch Update all:** When two or more extensions have updates available, **Update all (N)** appears under **Updates** and in the title-bar menu behind a confirmation prompt. Updates run sequentially so one failing APK does not abort the rest, followed by a summary of updated and failed extensions ([#85](https://github.com/LK4D4/suwayomi.koplugin/issues/85)).
- **Search fixes, uninstall confirmation, and details:** Pressing **Cancel** or dismissing the search prompt keeps an active query intact, and leaving or reopening Extensions clears stale queries (while the first Back press during search still clears it). Selecting **Uninstall** now asks for confirmation. Every extension's action menu adds **Details** to view version, language, status, NSFW flag, package name, APK, and repository ([#88](https://github.com/LK4D4/suwayomi.koplugin/issues/88)).

## Updating

### KOReader App Store

With the [KOReader App Store plugin](https://github.com/omer-faruq/appstore.koplugin), open **Tools > App Store**, select **Check plugin updates**, then **Check all updates**. Update `suwayomi.koplugin` and restart KOReader.

### Manual update

1. Download **`suwayomi.koplugin-v1.5.0.zip`** from the release assets, not GitHub's source archives.
2. Quit KOReader normally. Replace the existing `koreader/plugins/suwayomi.koplugin` folder, then relaunch. Keep your KOReader settings and downloaded chapters.

Existing settings, downloaded chapters, and reading progress are preserved.

**Full changelog:** [v1.4.3...v1.5.0](https://github.com/LK4D4/suwayomi.koplugin/compare/v1.4.3...v1.5.0)

# v1.4.3 · 2026-12-13

Suwayomi Client v1.4.3 fixes Library loading for large Suwayomi libraries and ensures Library refresh errors are displayed in full instead of being truncated in a single-line toast. Updating from v1.4.2 is recommended.

## Fixed

- Raise the Library and subprocess JSON result cap from 4 MB to 32 MB with 64 KB chunked reads so large libraries (such as 1,700+ entries with full metadata and descriptions) load without hitting `too_large` ([#79](https://github.com/LK4D4/suwayomi.koplugin/issues/79)).
- Increase the Library refresh request timeout from 60 seconds to 120 seconds for large multi-page libraries.
- Show Library refresh failure notices in a full multi-line message dialog instead of KOReader's single-line `Notification` toast, so the specific failure reason is no longer truncated with `...`.
- Include redacted `response_bytes`, `manga_count`, and cache-save failure stage (`stage=save_cache`) diagnostics in KOReader's debug log (`crash.log` when Debug Log is enabled).

## Updating

### KOReader App Store

With the [KOReader App Store plugin](https://github.com/omer-faruq/appstore.koplugin), open **Tools > App Store**, select **Check plugin updates**, then **Check all updates**. Update `suwayomi.koplugin` and restart KOReader.

### Manual update

1. Download **`suwayomi.koplugin-v1.4.3.zip`** from the release assets, not GitHub's source archives.
2. Quit KOReader normally. Replace the existing `koreader/plugins/suwayomi.koplugin` folder, then relaunch. Keep your KOReader settings and downloaded chapters.

Existing settings, downloaded chapters, and reading progress are preserved.

**Full changelog:** [v1.4.2...v1.4.3](https://github.com/LK4D4/suwayomi.koplugin/compare/v1.4.2...v1.4.3)

# v1.4.2 · 2026-12-12

Suwayomi Client v1.4.2 fixes Simple Login compatibility with Suwayomi v2.4.2372+ and improves Library refresh reliability and failure diagnostics. Updating from v1.4.1 is recommended.

## Fixed

- Support session-bound CSRF tokens on `/login.html` for Simple Login against Suwayomi Server v2.4.2372 and later ([#79](https://github.com/LK4D4/suwayomi.koplugin/issues/79)), while preserving compatibility with older servers.
- Tolerate duplicate category entries on individual manga in Library responses and explicit `"errors": null` fields in GraphQL responses.
- Increase the Library refresh request timeout to 60 seconds.
- Surface the specific safe failure reason in the Library refresh error notice instead of hiding it behind a generic message, and write redacted Library/API failure diagnostics to KOReader's debug log (`crash.log` when Debug Log is enabled).

## Updating

### KOReader App Store

With the [KOReader App Store plugin](https://github.com/omer-faruq/appstore.koplugin), open **Tools > App Store**, select **Check plugin updates**, then **Check all updates**. Update `suwayomi.koplugin` and restart KOReader.

### Manual update

1. Download **`suwayomi.koplugin-v1.4.2.zip`** from the release assets, not GitHub's source archives.
2. Quit KOReader normally. Replace the existing `koreader/plugins/suwayomi.koplugin` folder, then relaunch. Keep your KOReader settings and downloaded chapters.

Existing settings, downloaded chapters, and reading progress are preserved.

**Full changelog:** [v1.4.1...v1.4.2](https://github.com/LK4D4/suwayomi.koplugin/compare/v1.4.1...v1.4.2)

# v1.4.1 · 2026-11-28

Suwayomi Client v1.4.1 fixes out-of-memory crashes on memory-constrained e-readers (such as Kindle and Kobo devices) when downloading server-predownloaded chapter archives. Updating from v1.4.0 is recommended.

## Fixed

- Fix out-of-memory crashes when streaming pre-downloaded CBZ archives from the Suwayomi server ([#76](https://github.com/LK4D4/suwayomi.koplugin/issues/76), [#77](https://github.com/LK4D4/suwayomi.koplugin/pull/77)). Previously, the download sink rebuilt a 64 KB tail string on every incoming chunk, causing rapid memory churn that could OOM-kill the download worker or KOReader partway through larger chapters.
- Buffer recent chunks and compact them only occasionally, keeping streaming allocations bounded while preserving archive output and integrity validation.
- Add regression tests verifying exact archive tail capture across chunk boundaries and compaction, and bounded memory allocation during large archive streams.

## Updating

### KOReader App Store

With the [KOReader App Store plugin](https://github.com/omer-faruq/appstore.koplugin), open **Tools > App Store**, select **Check plugin updates**, then **Check all updates**. Update `suwayomi.koplugin` and restart KOReader.

### Manual update

1. Download **`suwayomi.koplugin-v1.4.1.zip`** from the release assets, not GitHub's source archives.
2. Quit KOReader normally. Replace the existing `koreader/plugins/suwayomi.koplugin` folder, then relaunch. Keep your KOReader settings and downloaded chapters.

Existing settings, downloaded chapters, and reading progress are preserved.

**Full changelog:** [v1.4.0...v1.4.1](https://github.com/LK4D4/suwayomi.koplugin/compare/v1.4.0...v1.4.1)

# v1.4.0 · 2026-10-07

Suwayomi Client v1.4.0 makes Library updates follow your saved scanlator filters and remembers your preferred Library order.

## Library updates for your scanlators

**Server unread**, **Latest found**, and **Latest arrivals** now use each manga's saved scanlator filter. Manga without a restriction retain the All scanlators view.

- Releases from an excluded group no longer increase the filtered unread count or move a manga upward. Matching discoveries affect the arrival date even when already read.
- A confirmed empty matching set shows zero unread and an unknown arrival date. Missing or unsupported filtered information stays unknown; failed or malformed responses can retain previously confirmed information for the same endpoint, manga, and filter.
- Confirmed filtered counts and dates remain available offline and after restart. Changing or removing a filter does not reuse information from a different restriction.
- Counts remain server observations. **Sync pending** identifies local read choices awaiting synchronization without subtracting them from the displayed count. Refresh reads known server information; it does not discover source chapters or start downloads.

## Clearer Library controls

- Compact status moves into the native title subtitle, leaving the list for categories and manga. **About Library** explains counts, discovery dates, retained information, and refresh behavior.
- Manga lists offer **Sort by latest arrivals** and **Sort by title**, with one checkmark showing the displayed order. Every explicit sort selection returns to the first page; ordinary Refresh keeps the current page when possible.
- Your chosen order survives Library reopening, reader return, and KOReader restart, including offline. Failed or unconfirmed saves report that persistence could not be confirmed while keeping the current order usable.
- Older servers without discovery metadata temporarily use Title without overwriting your saved preference. A supported refresh restores the requested arrivals order.
- **Latest found** clarifies that dates describe server discovery, including imported older chapters. Row layout keeps dates, unread counts, and pending status visible in narrow rows, including four-digit counts and long titles.

## Updating

### KOReader App Store

With the [KOReader App Store plugin](https://github.com/omer-faruq/appstore.koplugin), open **Tools > App Store**, select **Check plugin updates**, then **Check all updates**. Update `suwayomi.koplugin` and restart KOReader.

### Manual update

1. Download **`suwayomi.koplugin-v1.4.0.zip`** from the release assets, not GitHub's source archives.
2. Quit KOReader normally. Replace the existing `koreader/plugins/suwayomi.koplugin` folder, then relaunch. Keep your KOReader settings and downloaded chapters.

After updating, open **Search > Suwayomi** and Refresh Library while connected to load filtered counts and dates. Choose your preferred order from the Library title menu. Existing downloads and reading progress are preserved.

**Full changelog:** [v1.3.0...v1.4.0](https://github.com/LK4D4/suwayomi.koplugin/compare/v1.3.0...v1.4.0)
