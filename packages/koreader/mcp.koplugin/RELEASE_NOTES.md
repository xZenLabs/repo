# v0.10.1 · 2026-11-29

## What's Changed

* Point the MCP registry entry at the website; bump to 0.10.1 by @laughedelic in https://github.com/laughedelic/mcp.koplugin/pull/29

The registry entry now links to the website (https://laughedelic.github.io/mcp.koplugin/) and has a shorter description. The plugin itself is unchanged from 0.10.0.

**Full Changelog**: https://github.com/laughedelic/mcp.koplugin/compare/v0.10.0...v0.10.1

# v0.10.0 · 2026-11-29

## What's Changed

* Add end-to-end tests in a real KOReader, and fix two bugs they found by @laughedelic in https://github.com/laughedelic/mcp.koplugin/pull/26
* Finish relay HTTP responses at Content-Length; make e2e run in cloud sessions by @laughedelic in https://github.com/laughedelic/mcp.koplugin/pull/28
* Simpler setup: pairing codes, connected apps, directory listing prep by @laughedelic in https://github.com/laughedelic/mcp.koplugin/pull/23
* Add a landing page and docs site on GitHub Pages by @laughedelic in https://github.com/laughedelic/mcp.koplugin/pull/24

### Easier setup
- **Connect an AI app** shows a one-time 6-digit code (like `482 913`) on the reader. Enter it when your AI app asks you to sign in. There is no permanent passcode to keep track of any more. Needs the public relay, which supports this already; older relays keep the device ID and passcode screens.
- When the AI app finishes signing in, the code screen closes and the reader tells you which app connected.
- **Connected apps** lists the apps connected to your reader. Tap one to disconnect it.
- The first-run screen shows a pairing code, and the setup instructions are rewritten to match.
- The sign-in page on the relay splits the code into 3+3 digits and shows that it is connecting when you press Enter.

### Directory listings
- The server is described for the official MCP Registry (`io.github.laughedelic/koreader`), published automatically with each release.
- New privacy policy (`PRIVACY.md`), app icon, and a title on every tool. `annotate` is marked as able to overwrite an existing note.
- New website with setup guides: https://laughedelic.github.io/mcp.koplugin/

### Fixes
- In PDF and DjVu books, `get_reading_context`, `get_book_metadata` and `search_book` no longer fail.
- The local server can be restarted right away without "address already in use".
- Relay requests no longer wait for the connection to close once the full response has arrived.

**Full Changelog**: https://github.com/laughedelic/mcp.koplugin/compare/v0.9.0...v0.10.0

# v0.9.0 · 2026-11-28

## What's Changed

* Save highlights through KOReader's highlighter, add note_format by @laughedelic in https://github.com/laughedelic/mcp.koplugin/pull/22

### Improvements
- Highlights made by the AI are saved the same way as your own. They use your default style and color, and get the chapter title. In PDFs they're written into the file when "Write highlights into PDF" is on.
- Highlighting a passage by its text now works in PDF and DjVu books, not only in EPUB and other reflowable books.
- Notes can be markdown or HTML (new `note_format` option). KOReader 2026.07 and later show them formatted.
- The bookmarks resource now includes each highlight's color, style and note format.

### Fixes
- A highlight at a position that isn't in the book is now refused, where before it could save a broken, empty highlight.
- Removed the deprecated `name` field from `_meta.lua`, so KOReader 2026.03+ no longer logs a warning about it.

**Full Changelog**: https://github.com/laughedelic/mcp.koplugin/compare/v0.8.1...v0.9.0

# v0.8.1 · 2026-11-27

## What's Changed

* Report the real plugin version by @laughedelic in https://github.com/laughedelic/mcp.koplugin/pull/18

### Fixes
- The plugin now reports its real version to the relay and to MCP clients. Until now, every release said 0.3.0. The version is read from `_meta.lua`.

**Full Changelog**: https://github.com/laughedelic/mcp.koplugin/compare/v0.8.0...v0.8.1

# v0.8.0 · 2026-11-27

## What's Changed

* Authenticate relay polling, validate Origin, fix protocol handling by @laughedelic in https://github.com/laughedelic/mcp.koplugin/pull/14
* Support stateless MCP 2026-07-28 and ask before overwriting notes by @laughedelic in https://github.com/laughedelic/mcp.koplugin/pull/15
* Set the plugin version to 0.8.0 by @laughedelic in https://github.com/laughedelic/mcp.koplugin/pull/16
* Add CI checks and a release workflow by @laughedelic in https://github.com/laughedelic/mcp.koplugin/pull/17

### Security
- The plugin now verifies the relay's TLS certificate and host name before sending anything. If verification fails, check the device's date and time. For a self-signed development relay, set `mcp_relay_tls_verify = false`.
- The device generates a secret that authenticates its connection to the relay, so knowing the device ID is no longer enough to receive requests. This needs the updated relay; the default relay is updated.
- Credentials come only from `/dev/urandom`. The plugin refuses to register rather than use weak randomness.
- The local server checks `Origin` to block DNS-rebinding attacks from web pages.

### MCP
- Supports MCP 2026-07-28 (stateless) as well as 2025-03-26, 2025-06-18 and 2025-11-25.
- `annotate` no longer silently overwrites an existing note. Clients with forms ask the user directly. Other clients get a question to relay and pass `if_note_exists` (`replace`, `append` or `keep`).
- Removed sampling, logging and resource subscriptions, which no current client used.

### Fixes
- `search_book`, and `annotate` by text, work for non-Latin scripts. Previously, a Cyrillic query matched almost anything.
- The passcode is shown after a first registration that had to retry.

### For developers
- `scripts/push-to-device.sh <reader-ip>` installs a checkout over KOReader's SSH server.
- CI compiles every Lua file with LuaJIT; releases are published by the Release workflow.

**Full Changelog**: https://github.com/laughedelic/mcp.koplugin/compare/v0.7.0...v0.8.0
