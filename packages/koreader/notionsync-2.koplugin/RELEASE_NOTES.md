# v1.3.0 · 2026-12-27

Syncing is more reliable, your reader stays usable while it runs, and the settings finally show what is configured.

## Fixed
- **Duplicate rows** when Notion answered slowly, when a sync was started twice or interrupted, or after reopening a book.
- **Rows removed by mistake:** two books with the same title deleted each other's highlights. Moved or renamed books now keep their rows.
- **Wi-Fi:** the plugin gave up before the device had connected.
- **Lost connection:** a sync could block the reader for minutes. It now stops and continues next time.
- **Missed edits** after a clock or time zone change. Notes deleted in KOReader are now also deleted in Notion.
- Books with several authors, a renamed title column, or deleted columns in the annotations table no longer break the sync.

## New
- Tap the progress popup to stop a sync. The next one continues from there.
- The settings screen shows the current values and the installed version.
- Error messages stay on screen and say what went wrong, including Notion's block limit for free workspaces.
- Secure connections are verified if your KOReader version supports it.

## Updating
- **From 1.1.0 or later:** open **Tools > NotionSync > Check for Updates**, choose **Update**, and restart KOReader.
- **Otherwise:** download the zip below, extract it, and copy the `notionsync.koplugin` folder over the existing one (Kobo: `/.adds/koreader/plugins`, Kindle: `/koreader/plugins`, Android: `koreader/plugins`).

Your token, database and sync state are kept.

**Old duplicates in Notion?** Use **Reset Sync State** and sync the book again. Exact copies are moved to Notion's trash.

See the [changelog](https://github.com/Erik262/notionsync.koplugin/blob/v1.3.0/CHANGELOG.md) for details.

# v1.2.0 · 2026-09-23

A reliability and performance release. Highlights look the same in Notion, but syncing on a flaky connection is now safe, **Sync All** is much faster, and several crashes are fixed.

## Fixed
- **No more duplicates on unstable Wi-Fi.** If a response gets lost, NotionSync checks Notion before creating anything again. If it can't tell whether something already exists, it stops instead of guessing. Before, a single failed lookup could re-create every highlight of a book or add a second Annotations table.
- **No more lost edits.** A highlight update that failed was never retried. It now is, on the next sync.
- **Highlights deleted in Notion** (moved to the trash) are recreated when they change, instead of failing on every sync.
- **Long and non-English highlights are stored in full.** Text used to be cut at 2000 bytes, dropping the rest of long highlights and sometimes breaking umlauts, CJK characters or emoji so badly that Notion rejected them.
- **No more frozen reader on a bad connection.** Request timeouts weren't applied, so a stalled connection could block KOReader for a minute or more.
- **Crashes:** Sync All on devices where `HOME` isn't set; books without metadata; a damaged `config.json` preventing the plugin from loading; one broken book stopping Sync All.
- **Highlights made in the same second** were merged into one; all of them now sync.
- **Books last opened before KOReader's 2024 annotation update** produced empty rows. Their highlights and notes are now converted correctly.
- **Sync All progress** now uses your saved reading position.
- **"Success!" despite failures:** failed highlights are now reported, and retried on the next sync.
- **Update prompt:** tapping outside the dialog used to skip that version for good. There are now separate **Later** and **Skip this version** buttons.
- The database picker lists all your databases (not just the first 100) with their full titles.

## Changed
- **Sync All is much faster:** it reads book metadata from KOReader's saved book settings instead of opening every book, and skips books that haven't changed without contacting Notion.
- **Safer updates (from this version on):** every downloaded file is checked against GitHub's checksum and must compile before anything is replaced, and files are swapped in together.
- Settings and credentials are saved in a way that survives a power loss mid-write.
- Clearer error messages, including hints for an invalid token or a database that isn't shared with your integration.
- Less flash wear: full request bodies are only logged when KOReader's debug logging is on.

## Updating
- **From v1.1.0 or later:** open **Tools > NotionSync > Check for Updates** and choose **Update**, then restart KOReader.
- **From an older version, or if NotionSync doesn't appear in KOReader:** download `notionsync.koplugin-v1.2.0.zip`, extract it, and copy the `notionsync.koplugin` folder over your existing one:
  - Kobo: `/.adds/koreader/plugins`
  - Kindle: `/koreader/plugins`
  - Android: `koreader/plugins` at the root of onboard storage

Your Notion token, database and sync state are not affected by updating.

See the [CHANGELOG](https://github.com/Erik262/notionsync.koplugin/blob/v1.2.0/CHANGELOG.md) for details.

# v1.1.1 · 2026-08-23

## Fixes plugin installation on KOReader

**If KOReader reported a missing `_meta.lua` when installing NotionSync, this release fixes it.** Please update.

Every release up to and including v1.1.0 was missing `_meta.lua`, the plugin manifest KOReader requires in each `.koplugin` folder. It had been removed from the repository by mistake.

**Symptom:** KOReader logs `Error when loading .../notionsync.koplugin/_meta.lua` and NotionSync does not appear in **Plugin management**, so it cannot be enabled. This happens whenever the plugin is disabled, or when the **"disable external plugins"** setting is on — some builds (including KOReader from the Kindle App Store) take that path by default. `_meta.lua` also provides the plugin name and description shown in Plugin management.

Thanks to the user who reported this.

## Updating

- **From v1.1.0, if the plugin still loads:** open **Tools > NotionSync > Check for Updates** and accept the prompt.
- **If the plugin does not load or is not listed** (the case this release fixes), install manually: download `notionsync.koplugin-v1.1.1.zip`, extract it, and copy the `notionsync.koplugin` folder over your existing one.
  - Kobo: `/.adds/koreader/plugins`
  - Kindle: `/koreader/plugins`
  - Android: `koreader/plugins` at the root of onboard storage

  Then restart KOReader. Your Notion token, database ID, and sync state are stored outside the plugin folder and are not affected.

See the [CHANGELOG](https://github.com/Erik262/notionsync.koplugin/blob/v1.1.1/CHANGELOG.md) for details.

# v1.1.0 · 2026-06-02

## In-app auto-update over Wi-Fi

NotionSync can now update itself on-device — no computer needed.

- **Tools > NotionSync > Check for Updates** (also in Settings) checks GitHub and, when a newer release exists, prompts **Update** or **Skip**. Choosing Update downloads and installs the new version in place; restart KOReader to finish.
- A quiet check runs on startup at most once per day, and only when Wi-Fi is already on — it never turns Wi-Fi on by itself. Toggle under **Settings > Check for Updates on Startup**.
- Downloads are verified fully in memory before any file is overwritten, so a failed download can't corrupt the install.
- Your credentials and sync state are never touched (credentials live outside the plugin folder since 1.0.0).

## Updating to this version

- **On an existing 1.1.0-beta install:** open **Check for Updates** and accept the prompt.
- **From 1.0.0 (manual, one time):** download `notionsync.koplugin-v1.1.0.zip`, extract, and copy the `notionsync.koplugin` folder over your existing one (Kobo: `/.adds/koreader/plugins`). After this, future releases update from the device.

See the [CHANGELOG](https://github.com/Erik262/notionsync.koplugin/blob/v1.1.0/CHANGELOG.md) for details.

# v1.0.0 · 2026-05-31

First public release of NotionSync for KOReader.

Sync your book highlights and notes to a Notion database — each book gets its own page with an inline annotations table.

## Highlights
- Per-book annotations table (Text, Chapter, Created, Note, Page).
- Efficient incremental sync — only new/changed highlights are sent.
- HighlightID tracking with recovery from Notion (no duplicates), orphan cleanup, and self-healing of deleted rows/pages.
- Rich metadata sync (Authors, ISBN, Progress, Language, Pages, Start Reading).
- Live progress display, managed Wi-Fi, gesture support, and bulk sync of all books.

## Credentials are now update-safe
Credentials are stored **outside** the plugin folder (in KOReader's settings directory). Updating or reinstalling the plugin no longer overwrites your Notion token and database ID. Existing in-plugin credentials are migrated automatically on first launch.

## Install
1. Download `notionsync.koplugin-v1.0.0.zip` below and extract it.
2. Copy the `notionsync.koplugin` folder into `koreader/plugins/`.
3. Restart KOReader, then open **Tools > NotionSync > Settings** to add your token and database.

See the [CHANGELOG](https://github.com/Erik262/notionsync.koplugin/blob/v1.0.0/CHANGELOG.md) for full details.
