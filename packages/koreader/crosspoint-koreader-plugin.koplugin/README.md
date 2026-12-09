# CrossPoint Sync for KOReader

A KOReader plugin that uploads reading time, page history, highlights, notes and
bookmarks to a [CrossPoint Sync](https://github.com/crosspoint-reader/crosspoint-sync)
server **automatically after each successful KOSync progress upload**. Configure it
once; there is no need to open its menu for everyday syncing.

## Install

**[Download crosspoint-koreader.zip](https://github.com/crosspoint-reader/crosspoint-koreader-plugin/releases/latest/download/crosspoint-koreader.zip)**
(the latest release; older versions are on the
[releases page](https://github.com/crosspoint-reader/crosspoint-koreader-plugin/releases)).

1. Use CrossPoint Sync server v0.2.0 or newer (newer than v0.4.0 to carry over Finished status). Installing the plugin does not update the server.
2. Extract the ZIP into KOReader's `plugins` folder so the resulting path is
   `koreader/plugins/crosspoint.koplugin/main.lua`. Restart KOReader and enable
   **CrossPoint Sync** in plugin management if needed.
3. Configure KOReader's built-in **Progress sync** with your CrossPoint server URL
   and sync credentials. Use binary/content checksum matching so statistics and
   reading positions refer to the same books.
4. Open **CrossPoint Sync → Set up server and account** once. Enter the **same
   HTTPS server URL, sync username and password**, plus your reading time zone.
5. Use normal **Progress sync → Push progress**. After it succeeds, the plugin
   uploads in the background. KOSync's automatic pushes trigger it too.

See the [plugin guide](crosspoint.koplugin/README.md) for annotation sync,
history-import migration, limits, HTTPS and credential storage.

Releases before v0.2.13 were published from the crosspoint-sync repository as
`koreader-vX.Y.Z`; they are mirrored here as `vX.Y.Z` with identical ZIPs.

## Development

Requires Node 22.13+, Lua and LuaJIT. No npm dependencies.

```sh
npm test        # Lua plugin suites and release-script tests
npm run build   # writes dist/crosspoint-koreader.zip (reproducible, byte-for-byte)
```

## Publish a release

Install the [GitHub CLI](https://cli.github.com/) and sign in with `gh auth login`.
Commit and push the intended release commit first; the working tree must be clean.

```sh
npm run release -- v0.2.13
```

Use a new `vMAJOR.MINOR.PATCH` tag each time. The script checks that the commit is
on GitHub and the tag is unused, runs the plugin tests, builds the ZIP, then
**creates the tag and publishes a GitHub release with the ZIP attached**, marked
Latest so the download link above always serves it. Edit the release notes in
`scripts/release.sh` before publishing. This command publishes immediately; use
`npm run build` when you only want a local ZIP.
