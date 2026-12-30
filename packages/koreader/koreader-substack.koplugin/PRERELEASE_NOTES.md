# v1.1.0-beta.3 · 2026-12-19

**The ☰ menu now opens over the Substack feed.** Earlier versions could hide the menu until you left Substack. This update also fixes the Post limit dialog.

[Download the plugin ZIP](https://github.com/amanattar/koreader-substack/releases/download/v1.1.0-beta.3/substack.koplugin-v1.1.0-beta.3.zip)

1. Exit KOReader and extract the ZIP.
2. Replace `koreader/plugins/substack.koplugin` with the extracted folder. Leave `koreader/settings` in place.
3. Relaunch KOReader. Open **Substack Reader → ☰** to see the menu right away.

**Exclude from statistics** stays on by default. Existing preferences, downloads and reading data are preserved.

Tested with KOReader v2026.07.2’s window manager and simulated taps. [Setup and troubleshooting](https://github.com/amanattar/koreader-substack/blob/v1.1.0-beta.3/README.md) · [Credits](https://github.com/amanattar/koreader-substack/blob/v1.1.0-beta.3/CREDITS.md)

# v1.1.0-beta.2 · 2026-12-19

**Substack posts no longer count as books by default.** The new setting also keeps pages, time and calendar activity out of KOReader’s built-in reading statistics for articles, downloads and the sample.

To count posts again, open **Tools → Substack Reader → ☰ → Exclude from statistics** and switch it **Off**. KOReader’s own statistics must be enabled. The change takes effect on the next article open. Existing statistics, regular books, highlights and reading positions are unaffected.

### Install or update

1. [Download the plugin ZIP](https://github.com/amanattar/koreader-substack/releases/download/v1.1.0-beta.2/substack.koplugin-v1.1.0-beta.2.zip) and extract it.
2. Exit KOReader. Back up and replace `koreader/plugins/substack.koplugin`. Leave `koreader/settings` in place.
3. Restart KOReader and open **Tools → Substack Reader**.

[Full setup guide](https://github.com/amanattar/koreader-substack/blob/v1.1.0-beta.2/README.md#1-open-koreader-on-kindle) · [Reading statistics](https://github.com/amanattar/koreader-substack/blob/v1.1.0-beta.2/README.md#reading-statistics) · [Upstream credits](https://github.com/amanattar/koreader-substack/blob/v1.1.0-beta.2/CREDITS.md)

The statistics change passed simulated sessions with KOReader v2026.07.2’s stock statistics plugin and an isolated SQLite database. Physical Kindle verification is pending. Please keep session files and private reading data out of [issue reports](https://github.com/amanattar/koreader-substack/issues).

# v1.1.0-beta.1 · 2026-12-19

Read your Substack inbox in KOReader’s normal EPUB reader. Browse Inbox, Saved and Following, save posts for offline reading, and keep your usual fonts, highlights and dictionary.

### Install

1. **[Download the plugin ZIP](https://github.com/amanattar/koreader-substack/releases/download/v1.1.0-beta.1/substack.koplugin-v1.1.0-beta.1.zip)** and extract it on your computer.
2. Exit KOReader. Copy the `substack.koplugin` folder into `koreader/plugins/`. If upgrading, back up and replace the old plugin folder. Keep your existing settings private.
3. Restart KOReader and open **Tools → Substack Reader → Open sample article**. The sample works offline, without an account.

[Kindle launcher and installation guide](https://github.com/amanattar/koreader-substack/blob/v1.1.0-beta.1/README.md#1-open-koreader-on-kindle) · [Connect your account](https://github.com/amanattar/koreader-substack/blob/v1.1.0-beta.1/README.md#4-connect-substack) · [Storage and privacy](https://github.com/amanattar/koreader-substack/blob/v1.1.0-beta.1/docs/PRIVACY.md)

### Beta status

The automated tests use fictional posts and simulated device and network APIs. Signed-in use on physical hardware still needs verification. This plugin uses unofficial Substack endpoints. Please keep session files, raw logs and private posts out of [issue reports](https://github.com/amanattar/koreader-substack/issues).

Based on [anserina’s Substack Reader v1.0.3](https://codeberg.org/anserina/substack.koplugin/commit/3263b4133b4bc6aa6d86bd4f17d1b3f104b965de). [Credits and license](https://github.com/amanattar/koreader-substack/blob/v1.1.0-beta.1/CREDITS.md).
