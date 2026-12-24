# v1.2.7 · 2026-12-24

## [v1.2.7] — 2026-12-24

### Fixed
- **Quick Sync no longer fails with "Could not request a folder scan" on large
  folders** (#13). Syncthing answers `POST /rest/db/scan` only after the scan has
  finished, and right after start-up it first waits for its own initial scan.
  When that took longer than the 1.5 s request timeout (a new index or many
  changed files), Quick Sync and Periodic sync counted every scan as failed and
  stopped Syncthing mid-scan. When a scan request fails, the plugin now checks
  the folder state: if Syncthing is busy with the folder, the scan counts as
  started. "Rescan folder" no longer reports such scans as failed either.
- **Android: the menu no longer freezes on folders with thousands of files**
  (#15). The conflict check looked at every file in every folder each time the
  menu was shown: about 1 s for 10,000 files on a phone. A folder with more than
  1,000 files is now checked again only after Syncthing has recorded a change in
  it.
- **Android: "Rescan all folders" no longer blocks for 4 s and then reports a
  failure while Syncthing is scanning** (#15). It now waits about 1 s; if the
  Syncthing app is still responding, the rescan counts as started. Auto-merge
  after a rescan, which was skipped in this case, now runs.



## What's Changed
* Add Pocketbook InkPad 3 Pro to device list by @LenzGr in https://github.com/d0nizam/kosyncthing_plus.koplugin/pull/12
* Fix slow scans reported as failures and Android freezes on large folders by @d0nizam in https://github.com/d0nizam/kosyncthing_plus.koplugin/pull/16
* Release from a button, tests on every pull request by @d0nizam in https://github.com/d0nizam/kosyncthing_plus.koplugin/pull/17

## New Contributors
* @LenzGr made their first contribution in https://github.com/d0nizam/kosyncthing_plus.koplugin/pull/12

**Full Changelog**: https://github.com/d0nizam/kosyncthing_plus.koplugin/compare/v1.2.6...v1.2.7

# v1.2.6 · 2026-11-13

## [v1.2.6] — 2026-11-13

### Fixed
- Fresh installations failed to generate the Syncthing configuration with Syncthing 2.x. The launcher passed --no-default-folder to syncthing generate, but this flag was removed in Syncthing 2.0. Since the launcher only generates the configuration when config.xml is missing, existing installations were unaffected. Removed the obsolete flag; Syncthing 2.x no longer creates a default folder on first startup.

**Full Changelog**: https://github.com/d0nizam/kosyncthing_plus.koplugin/compare/v1.2.5...v1.2.6

# v1.2.5 · 2026-11-12

## [v1.2.5] — 2026-11-12

### Fixed
- **Syncthing failed to start on firmware without a usable `nice`. **
  `start-syncthing` always ran `setsid nice -n 10 syncthing …`, so a firmware
  without a working `nice` (reported on Kobo software 6.0 beta, #11) aborted the
  launch. The launcher no longer wraps Syncthing in `nice`: Syncthing lowers its
  own priority at startup (`setLowPriority`, on by default; its worker process
  was measured at niceness 11, against 10 with the old `nice` wrapper). If
  `setLowPriority` is turned off in Syncthing, it now runs at normal priority.


**Full Changelog**: https://github.com/d0nizam/kosyncthing_plus.koplugin/compare/v1.2.4...v1.2.5

# v1.2.4 · 2026-11-08

## [v1.2.4] — 2026-11-08

### Fixed
- **Android remote mode could not connect while "Use HTTPS for GUI" was
  enabled.** The dialog only said "Could not connect", although the API key and
  port were correct. The TLS handshake succeeds, but on some KOReader/Android
  builds `ssl.https.request` rejects the connection with "hostname does not
  match certificate" even with `verify="none"`: Syncthing's generated GUI
  certificate has the CN `syncthing`, never `127.0.0.1`. The request now builds
  the TLS connection with `ssl.wrap` and lets `socket.http` parse the response,
  skipping only the hostname check. This is safe because the URL is always
  `https://127.0.0.1:<port>`; authentication stays the API key.
- **An http probe no longer "succeeds" through Syncthing's redirect.** On a TLS
  GUI, Syncthing answers plain http with `307` to https; following it could make
  the http probe pass and save the wrong scheme. Redirects are no longer
  followed.
- **A pasted API key with a trailing newline no longer breaks the request.**
  Whitespace is now stripped from the key (Syncthing answered such a request
  with `400`).

### Changed
- **The "Could not connect" dialog now shows why**, per scheme (for example
  `https: HTTP/1.1 403 Forbidden` or `https: request failed: connection
  refused`), and stays on screen longer.

**Full Changelog**: https://github.com/d0nizam/kosyncthing_plus.koplugin/compare/v1.2.3...v1.2.4

# v1.2.3 · 2026-11-01

## What's Changed
* Remove legacy support by @d0nizam in https://github.com/d0nizam/kosyncthing_plus.koplugin/pull/9


**Full Changelog**: https://github.com/d0nizam/kosyncthing_plus.koplugin/compare/v1.2.2...v1.2.3
