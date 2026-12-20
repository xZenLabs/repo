# v1.1.0-beta.1 · 2026-06-02

**Testing build — not for general use.** This prerelease contains the new in-app updater. It is marked as a prerelease, so it is **not** served to existing installs via "Check for Updates" (the updater only looks at the latest *stable* release).

## What to test
1. Install this build manually (see below), restart KOReader.
2. Confirm syncing still works as before.
3. Open **Tools > NotionSync > Check for Updates**. With Wi-Fi on it should contact GitHub and report **"You're up to date"** (because the latest *stable* release is still v1.0.0, which is older than this beta). This verifies the network/Wi-Fi/parsing path.
4. The full download-and-install path is exercised when the stable **v1.1.0** is published later — your beta device will then detect it and offer to update.

## Install (manual, one time)
1. Download `notionsync.koplugin-v1.1.0-beta.1.zip` and extract it.
2. Copy the `notionsync.koplugin` folder over your existing one in the `plugins/` directory (Kobo: `/.adds/koreader/plugins`). Your credentials are stored outside the plugin folder and are not affected.
3. Eject and restart KOReader.

Reports version `1.1.0-beta.1`.
