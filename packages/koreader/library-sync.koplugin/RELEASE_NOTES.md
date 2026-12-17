# v0.7.8 · 2026-12-17

Library Sync can now show the cover you picked in Grimmory or BookOrbit in KOReader. This works even when the book has no embedded cover. Your EPUB and CBZ files keep their original hashes for progress sync.

## How to use it

1. Update Library Sync and restart KOReader.
2. Enable **Library Sync → KOReader metadata → Use server covers**.
3. Run **Refresh existing metadata** for books already on your device. Close the book you're currently reading if you want to include it.

Cover sync is **off by default** and works independently of text metadata. With either option enabled, a metadata refresh leaves book files intact. **Sync missing books** also checks matched books and saves covers for new downloads.

## What to expect

- **Grimmory** provides a thumbnail with OPDS alone. Add your regular Grimmory account in Library Sync for full-size covers. The next refresh upgrades existing thumbnails when a full-size image is available.
- **BookOrbit** provides full-size covers through OPDS. Library Sync uses cover versions or conditional requests to avoid downloading unchanged images again.
- **Manual covers take priority.** You can replace a synced cover in KOReader at any time. To resume syncing that book, reset its custom cover and refresh again.
- The sync summary shows how many covers changed. Turning the option off leaves saved covers in place.

Thanks to [@bdurrow](https://github.com/bdurrow) for the Kindle examples, the detailed Grimmory research and the offer to contribute in [#11](https://github.com/komadorirobin/library-sync.koplugin/issues/11).

## Installation

Use **Library Sync → Check for updates**. For a new installation, download `library-sync.koplugin.zip`. The `grimmory-sync.koplugin.zip` asset is for existing installations that use the older directory name. Install only one package.

# v0.7.7 · 2026-12-09

# Library Sync 0.7.7

You can now bring corrections from Grimmory or BookOrbit into KOReader without
changing your EPUB or CBZ files. Their hashes stay the same, so progress sync
can keep matching the same books.

## How to use it

1. Update Library Sync and restart KOReader.
2. Enable **Library Sync → KOReader metadata → Write server metadata to KOReader**.
3. Run **Refresh existing metadata** to update books already on your device.
   The open book is skipped. Close it and run the refresh again to include it.

The option is **off by default**. When enabled, manual and automatic metadata
refreshes update KOReader's custom metadata without downloading book files.
**Sync missing books** also checks existing matches and applies metadata to
successful new downloads.

## What gets synced

- Title, all OPDS authors, series, series number and language. Co-authors now
  appear on separate lines. Filenames and matching still use the first author.
- **Include categories as keywords** optionally imports categories, genres and
  tags. It has its own switch and starts off.
- Manual edits in KOReader take priority. Full book descriptions are preserved.
  Turning the feature off leaves previously saved metadata in place.

Thanks to [@bdurrow](https://github.com/bdurrow) for the detailed proposal,
the multi-author example and the offer to contribute in [#10](https://github.com/komadorirobin/library-sync.koplugin/issues/10).

## Installation

Use **Check for updates** in Library Sync. For a new installation, download
`library-sync.koplugin.zip`. The `grimmory-sync.koplugin.zip` asset is for
existing installations using the older folder name. Install only one package.

# v0.7.6 · 2026-11-08

# Library Sync 0.7.6

Use Library Sync's folder and filename rules when downloading from BookOrbit's
own KOReader catalogue, without editing BookOrbit's installed files.

## What's new

- Optional **Use Library Sync file rules for BookOrbit downloads** under
  **Library Sync → BookOrbit integration**. **Experimental; OFF by default.**
- Existing Library Sync folder and naming profiles apply to single EPUB/CBZ
  downloads, their destination preview and native bulk downloads from the
  matching BookOrbit server.
- BookOrbit retains ownership of transfers, verification, local file linking,
  existing-file handling and its reading-progress sync. Existing books are not
  moved and KOReader's global download folder is not changed.
- Missing required metadata, invalid custom rules, unsafe paths, changed
  settings and detected compatibility conflicts stop managed downloads rather
  than silently choosing a fallback folder. Cancel/Close remains usable.
- Read-along edition changes update the verified destination; delayed callbacks
  do not start a download after their sheet closes.
- English and Swedish controls, help and owned error messages.
- Fix the updater's no-JSON fallback to match hyphenated package names literally
  and never select a checksum sidecar. Both canonical and legacy ZIPs are tested.

The reviewed compatibility targets are **BookOrbit plugin 2.1.0** (server source
tag 3.6.0) and **2.2.0** (server source tag 3.7.0). Unknown plugin versions are
blocked for managed downloads until reviewed. Other servers and non-EPUB/CBZ
formats keep their native routing. No server extension or new account login is
required. Genre/tag-dependent bulk profiles may add one detail request per book;
flat/author profiles do not require these extra metadata calls.

The existing **0.7.5 HTTP-409 BookOrbit download fallback**, error reporting and
Mirror cleanup protections are included unchanged.

## Install or update

Existing installations: **Library Sync → Check for updates**, then restart
KOReader. New installations: download **library-sync.koplugin.zip** and extract
it into `koreader/plugins/`. Legacy `grimmory-sync.koplugin` installations retain
their matching updater asset. Do not install both directories.

After updating, explicitly enable the new setting if desired. Configure
BookOrbit and the same server address in Library Sync first; use Library Sync's
folder/naming settings while the integration is enabled.

## Verification and limitations

The existing provider contracts and 24 routing cases pass locally under Lua 5.5
and LuaJIT. The supplement runs real, SHA-verified official single-download,
bulk, sheet and path-check methods at frozen 3.6.0/3.7.0 revisions; network,
filesystem, widgets and transfer execution are mocked. Syntax and canonical/
legacy package equivalence/checksums are checked. CI also runs Lua 5.1/LuaJIT.

**Physical Bigme download, restart, cancellation and sleep/resume testing remains
outstanding.** Nothing is installed on a device or deployed to a server by this
release. Back up settings and reading data before trying the opt-in feature.

## Svenska

Från **Library Sync → BookOrbit integration → Använd Library Syncs filregler för
BookOrbit-nedladdningar** kan du låta samma mapp- och filnamnsregler styra nya
EPUB/CBZ-filer även när hämtningen startas i BookOrbit-pluginet. Funktionen är
experimentell och **avstängd som standard**. Förhandsvisning och massnedladdning
omfattas också. BookOrbit sköter fortfarande överföringen och kopplingen till
sin lässynk; inga befintliga böcker flyttas och inget servertillägg behövs.

0.7.5:s tidigare nedladdningsfixar ingår. Automattesterna är gröna, men test på
den fysiska Bigmen återstår. Uppdatera via pluginets uppdateringsmeny, starta om
KOReader och aktivera därefter funktionen om du vill prova den.

# v0.7.5 · 2026-10-26

# Library Sync 0.7.5

Reliable BookOrbit downloads when an advertised OPDS EPUB returns HTTP 409.

## What's new

- Retry BookOrbit OPDS downloads through the authenticated file API when the
  advertised EPUB endpoint returns HTTP 409 Conflict.
- Reuse the authenticated BookOrbit token during a sync and retry once after an
  expired token.
- Show downloaded and failed counts, plus the latest error, while syncing.
- Report incomplete missing-book and metadata syncs instead of presenting failed
  downloads as unchanged books.
- Skip Mirror cleanup whenever one or more missing-book downloads fail.
- Validate BookOrbit file IDs before constructing fallback URLs and cover the
  fallback contract in the provider tests.

The fallback requires normal BookOrbit account credentials with permission to
download books. OPDS remains the primary download path and other server behavior
is unchanged.

## Install or update

Existing installations can use **Library Sync > Check for updates**. New manual
installations should download **library-sync.koplugin.zip**. Legacy installations
inside `grimmory-sync.koplugin` remain supported by the matching OTA asset.

## Verification

Provider contract tests pass under Lua 5.1 and LuaJIT. All Lua sources pass
syntax compilation. Both runtime packages and their SHA-256 sidecars are built
with the repository packaging script. The fallback API route was also verified
against a live BookOrbit server using an EPUB whose OPDS route returned HTTP 409;
the fallback returned a valid EPUB archive.

# v0.7.4 · 2026-10-20

# Library Sync 0.7.4

Clearer installation and discovery for ordinary KOReader users.

Library Sync downloads missing EPUB books and CBZ comics from Grimmory or
BookOrbit, organizes local files and refreshes server metadata. It does not
require Bookshelf, OrbitUI or SimpleUI.

## What's new

- Updated English introduction, feature overview and requirements.
- Separate Storefront/AppStore and manual installation instructions, with a clear
  distinction between new installations and the legacy Grimmory directory.
- Explicit explanation of optional UI integrations, opt-in Mirror/automatic
  refresh, and what belongs to BookOrbit's separate progress-sync plugin.
- Reproducible runtime packages, SHA-256 sidecars and automated packaging checks.

This is a documentation and packaging release. Server providers, sync behavior,
saved credentials, local paths, routing profiles and manifests are unchanged from
0.7.3. That version's Grimmory library-source support remains included.

## Install or update

New installation: choose **library-sync.koplugin.zip**, extract it into
`koreader/plugins/`, and restart. Storefront/AppStore users should choose the
**komadorirobin/library-sync.koplugin** entry and this stable release.

Existing installations can use **Library Sync > Check for updates**.
If your installation still uses `grimmory-sync.koplugin`, the built-in updater
selects **grimmory-sync.koplugin.zip**. Do not install both directories.
All settings and reading data are retained.

## Verification

Provider contract tests pass under Lua 5.1 and LuaJIT. Runtime ZIP contents,
canonical/legacy equivalence and checksums are validated. No physical e-reader
installation or live server sync was performed for this documentation release.
