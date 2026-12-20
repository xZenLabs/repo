# v0.0.20 · 2026-02-19

## 0.0.20

### Download & images

- **Full entry content for downloads**: When downloading an entry, the plugin now fetches the full entry by ID from the Miniflux API (`GET /v1/entries/:id`) so saved content matches what the web app shows (same HTML and image markup).
- **Image download (Referer and User-Agent)**: Image downloads now send a Referer and a browser User-Agent so referrer-sensitive hosts accept the request. General feature for all feeds.
- **Image download (URL decoding)**: Image URLs are decoded before requesting (e.g. `&amp;` → `&`) so query strings are valid. General fix for all feeds.
- **HTML viewer**: The HTML viewer was updated to include images in the in-app (print) preview: image requests now send a Referer so images load correctly.
- **Bug fix**: Entry URL (used as Referer) is now passed correctly into the image-download step instead of being nil when downloading from the single-entry workflow.

### Fixes (GitHub issues)

- **#5 Autodelete on Return to Miniflux**: In the download flow, pressing "⌂ Return to Miniflux" at the end-of-entry dialog now applies the same auto-delete behavior as Close / Next / Previous when "Auto-delete read on close" is enabled (read, not starred). The local entry and KOReader history are cleaned up when returning to the listing.
- **#3 Local items bulk remove**: After bulk deleting local entries (Remove selected or batch delete), the Local list is refreshed so the listing updates immediately (`refreshCurrentView` in addition to `refreshCurrentViewData`).
- **#4 Single delete in Local list**: Removed the duplicate "Delete Selected" option from the Local list selection menu. Use **Remove** (server + local) only; it already deletes local copies.
- **#6 Updater**: Update check now uses the version from `_meta.lua` when the plugin loader does not set it, so "Check for updates" can correctly detect a newer release. Plugin version is bumped in `_meta.lua` in sync with releases.
- **#7 Check images handling**: Updated the URL decoding, added referrer and made sure we have a relative path for the images.

### Version

- Bumped to **0.0.20** in `release-build.ps1` and `src/_meta.lua`.


## Older releases

See [GitHub releases](https://github.com/zanderp/miniflux.koplugin/releases).

# V0.0.19 · 2026-02-18

# Release Notes

## 0.0.19

### Listing & navigation

- **Read tab**: New **Read** entry in the main menu shows all read entries (same order/limit as settings). Open from main list next to Unread and Starred.
- **Main menu placement**: Plugin now appears directly under **Tools** (when supported by KOReader) instead of **Tools → More tools**, so it’s easier to find.

### Bulk actions

- **Mark all as read (up to 1000)**  
  - From **main screen**: Long-press **Unread** → confirm → marks up to 1000 unread as read.  
  - From **Unread list**: First row **“Mark all as read (up to 1000)”** does the same.  
  - Loading message stays until the server responds; list and main counts refresh after success.
- **Remove all from read (up to 1000)**  
  - From **main screen**: Long-press **Read** → confirm → marks up to 1000 read entries as removed.  
  - From **Read list**: First row **“Remove all from read (up to 1000)”** does the same.  
  - Batch size is 1000; UI explains “one batch” and “may take a while”.

### Selection actions

- **Selection mode**: Long-press an entry (or use the check icon) to enter selection mode. **Select all** / **Deselect all** available.
- **Mark as Read** / **Mark as Unread**: Apply to selected entries; UI and counts refresh after server response.
- **Remove**: Mark selected entries as **removed** on the server (and remove local copies if downloaded). Available in Unread, Read, Starred, feed, category, and search views.
- **Download Selected** / **Delete Selected**: Shown when selection includes remote or local entries. Delete removes local files and cleans KOReader history.
- **Read view**: Selection menu does not show “Mark as Read” (entries are already read); **Mark as Unread** and **Remove** remain.

### UI & reliability

- **Cache**: After any bulk or selection update (mark read/unread, remove, mark all as read, remove all from read), caches are cleared and the current view is refreshed so **counts and lists always match the server**.
- **Dialogs**: Long-press **Unread** (Mark all as read) and **Read** (Remove all from read) use **ConfirmBox** so the dialog dismisses correctly and **Cancel** works.
- **Loading**: “Mark all as read” and “Remove all from read” show a loading message until the server responds; no refresh before the response.

### Updates

- **Update check**: Plugin checks **zanderp/miniflux.koplugin** GitHub releases for updates (Settings → Check for updates).

### Fixes

- **Remove crash**: Fixed “attempt to call local '_' (a table value)” when using Remove on selected entries (gettext `_` was shadowed by loop variable).
- **Main menu counts**: Unread/read counts on the main screen update correctly after bulk or selection actions, including when returning from a list.

---

## Older releases

For earlier changes, see the [GitHub releases](https://github.com/zanderp/miniflux.koplugin/releases) page.

# V0.0.18 · 2026-02-18

# Release notes – Miniflux plugin 0.0.18

## Return to Miniflux in normal (downloaded) mode

- When you open a downloaded entry **from the plugin** (Unread, Starred, Feed, Category, Search, or Local), the end-of-entry dialog now shows **⌂ Return to Miniflux** alongside **Close** and **Cancel**.
- **⌂ Return to Miniflux** closes the document reader and returns you to the same list you were on (feed, category, unread, etc.), without leaving the plugin. The listing is refreshed so updated state (e.g. read, starred) is visible. Same behaviour as in the HTML reader.
- **Close** still opens the KOReader home folder (and respects auto-delete read on close when the entry is read).
- If you opened the entry from the file manager or history (no plugin context), the dialog only shows **Close** and **Cancel** as before.

## Bookmarked entries and auto-delete

- **Auto-delete never applies to bookmarked (starred) entries.** When “Auto-delete read on close” is on, only read *and* unstarred entries are removed when you use **Close**, **⌂ Return to Miniflux** (then X at the listing), or **← Previous** / **Next →**. Starred entries are always kept. If you tap **★ Toggle bookmark** in the dialog, that entry is not auto-deleted when you leave (Return to Miniflux, Close, or navigate to previous/next).
- **← Previous** and **Next →** use the same rule: the entry you are leaving is deleted (and removed from history) only if the setting is on, the entry is read, and it is not bookmarked. Deletion happens after navigation so the next/previous article opens correctly.

## Fixes

- **Return to Miniflux button in normal flow**: The **⌂ Return to Miniflux** button now appears correctly when reading a downloaded entry opened from the plugin. Previously it could be hidden because the reader uses a separate plugin instance; the dialog now shows the button whenever browser context is stored, and return-to-browser uses the main plugin instance.
- **Close button in HTML viewer**: **Close** now works correctly when reading an entry in the in-app HTML viewer: the viewer is closed first, then the KOReader home folder is opened (with optional auto-delete when the setting is on).
- **Bookmarked entries no longer auto-deleted**: An internal flag is set when you tap **★ Toggle bookmark**; when you then use **Close**, **⌂ Return to Miniflux**, or **← Previous** / **Next →**, the entry is not auto-deleted. Same logic applies when the entry was already starred (read from metadata).

## Other

- **Menu placement**: In the file manager, Miniflux now appears under **Tools → More tools** (like other plugins) instead of the main listing tab.

# V0.0.18-Alpha · 2026-02-18

# Release notes – Miniflux plugin 0.0.18

## Return to Miniflux in normal (downloaded) mode

- When you open a downloaded entry **from the plugin** (Unread, Starred, Feed, Category, Search, or Local), the end-of-entry dialog now shows **⌂ Return to Miniflux** alongside **Close** and **Cancel**.
- **⌂ Return to Miniflux** closes the document reader and returns you to the same list you were on (feed, category, unread, etc.), without leaving the plugin. The listing is refreshed so updated state (e.g. read, starred) is visible. Same behaviour as in the HTML reader.
- **Close** still opens the KOReader home folder (and respects auto-delete read on close when the entry is read).
- If you opened the entry from the file manager or history (no plugin context), the dialog only shows **Close** and **Cancel** as before.

## Bookmarked entries and auto-delete

- **Auto-delete never applies to bookmarked (starred) entries.** When “Auto-delete read on close” is on, only read *and* unstarred entries are removed when you use **Close**, **⌂ Return to Miniflux** (then X at the listing), or **← Previous** / **Next →**. Starred entries are always kept. If you tap **★ Toggle bookmark** in the dialog, that entry is not auto-deleted when you leave (Return to Miniflux, Close, or navigate to previous/next).
- **← Previous** and **Next →** use the same rule: the entry you are leaving is deleted (and removed from history) only if the setting is on, the entry is read, and it is not bookmarked. Deletion happens after navigation so the next/previous article opens correctly.

## Fixes

- **Return to Miniflux button in normal flow**: The **⌂ Return to Miniflux** button now appears correctly when reading a downloaded entry opened from the plugin. Previously it could be hidden because the reader uses a separate plugin instance; the dialog now shows the button whenever browser context is stored, and return-to-browser uses the main plugin instance.
- **Close button in HTML viewer**: **Close** now works correctly when reading an entry in the in-app HTML viewer: the viewer is closed first, then the KOReader home folder is opened (with optional auto-delete when the setting is on).
- **Bookmarked entries no longer auto-deleted**: An internal flag is set when you tap **★ Toggle bookmark**; when you then use **Close**, **⌂ Return to Miniflux**, or **← Previous** / **Next →**, the entry is not auto-deleted. Same logic applies when the entry was already starred (read from metadata).

## Other

- **Menu placement**: In the file manager, Miniflux now appears under **Tools → More tools** (like other plugins) instead of the main listing tab.

# V0.0.17 · 2026-02-18

# Release notes – Miniflux plugin 0.0.17

## Reader & navigation

- **HTML reader**: End-of-entry dialog shows **⌂ Return to Miniflux**; normal (downloaded) flow shows **Close** (opens KOReader home) and Cancel.
- **Close** in normal mode now opens the **KOReader home folder** (not the Miniflux folder) when leaving a downloaded entry.
- **Mark as read on open** now runs correctly when opening a downloaded entry (no longer relies on DocSettingsLoad).

## Settings

- **Use HTML reader** and **Auto-delete read on close** choices are now **persisted** correctly when toggled from the menu.
- New setting: **Remove from history when deleting** (default: ON). When enabled, manually deleting a local entry also removes it from KOReader’s read history so you don’t see “entry.html (deleted)” in history. Bulk delete and auto-delete on close **always** clean history regardless of this setting.

## Auto-delete & history

- **Auto-delete read on close** is respected in normal mode: when you tap **Close** at end-of-entry and the entry is read, the local copy is deleted and KOReader home is opened.
- **History cleanup**: When an entry is deleted (single, bulk, or auto-delete on close), the plugin removes it from KOReader’s read history so deleted entries don’t stay as dimmed items. Bulk delete and auto-delete on close always perform this cleanup; single “Delete local entry” uses the **Remove from history when deleting** setting.

## Other

- Internal cleanup and fixes for cache invalidation and folder opening behavior.
