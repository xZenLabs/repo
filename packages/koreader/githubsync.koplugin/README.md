# GitHub Sync for KOReader

[![CI](https://github.com/nhoelterhoff/githubsync.koplugin/actions/workflows/ci.yml/badge.svg)](https://github.com/nhoelterhoff/githubsync.koplugin/actions/workflows/ci.yml)
[![Latest Release](https://img.shields.io/github/v/release/nhoelterhoff/githubsync.koplugin)](https://github.com/nhoelterhoff/githubsync.koplugin/releases/latest)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**GitHub-based sync for KOReader and AI agents: your repo is the library. EPUBs go to your e-reader; highlights, notes, progress and stats come back.**

**Read on your phone too:** [Pagefold](https://nhoelterhoff.github.io/pagefold/), a free web app for iPhone and Android, opens the same library and picks up where your e-reader stopped. [See how they work together](#works-with-pagefold).

![Daily Edition in KOReader: broadsheet cover, clickable Front Page, and an article with a TL;DR box](docs/images/hero.png)

**Example output:** [download a sample Daily Edition EPUB](docs/samples/daily-edition-sample.epub) built with the bundled `to_epub.py` script: five short original stories with a cover, Front Page, TL;DR boxes and two diagrams.

## How it works

```text
EPUBs · articles · feeds  →  your AI agent + skill  →  GitHub repo  ⇄  KOReader
```

1. **GitHub is the sync layer.** Books travel from the repo to the device, and reading data travels back. EPUBs pushed to `epubs/` in your private repo sync to your e-reader through the `githubsync.koplugin` plugin. Highlights and notes come back to `notes/` as Markdown about 5 seconds after you save them.
2. **A skill handles setup and EPUB building.** [`install-githubsync`](skills/install-githubsync/SKILL.md) sets up KOReader and includes [`to_epub.py`](skills/install-githubsync/scripts/to_epub.py) to turn articles, X posts, newsletters and RSS into e-ink EPUBs — including Daily and Sunday Editions.
3. **Your favorite agent runs it.** Grok Bot, Claude Code, Codex, Cursor or Langdock pushes EPUBs to your repo and can act on instructions you write in your notes while reading.

## Works with Pagefold

[Pagefold](https://github.com/nhoelterhoff/pagefold) is this plugin's companion for your phone: an open source reader that looks and behaves like KOReader. Both use your own GitHub repository, with no other service for your books and notes.

- **Same books:** an EPUB in `epubs/` arrives on both. You can also add one from the phone.
- **Same place:** stop on the e-reader and continue on the phone, or the other way around. On the e-reader, the plugin asks before it jumps.
- **Highlights and notes:** Pagefold shows the ones from your e-reader. The ones you make on the phone are saved in `notes/` too, as `<book>.iphone.md`, but do not appear on the e-reader.

**To start:** open **[nhoelterhoff.github.io/pagefold](https://nhoelterhoff.github.io/pagefold/)** on your phone, tap **Connect my library** and sign in with GitHub. Keep the plugin's default folder names and your repository's default branch, and use plugin v0.5.0 or later to share your place.

## Quickstart with your AI agent

You need [KOReader](https://koreader.rocks/) on a Kindle, Kobo, PocketBook or Android device, and a GitHub account. Paste this into your agent:

```text
Install and configure https://github.com/nhoelterhoff/githubsync.koplugin
on my e-reader following skills/install-githubsync/SKILL.md.
```

Or install the skill first:

```sh
npx skills add nhoelterhoff/githubsync.koplugin --skill install-githubsync
```

**Make it daily:** the [sources and routine guide](skills/install-githubsync/references/sources-and-routine.md) connects newsletters, X bookmarks and RSS, then schedules the edition in your agent or GitHub Actions.

## Features

- **Two-way sync:** downloads new or changed EPUBs, and pushes notes as Markdown, even after being offline.
- **Safe archiving:** finished books move to `archive/` only after their notes and metadata are backed up. An API error never deletes a book.
- **Setup on the device:** sign in with a QR code, then create a private library with guides in it or connect your own repository. A personal access token also works.
- **Quiet background sync:** runs on Wi-Fi connect, resume and book close, or from a gesture.
- **Backups and self-updates:** saves highlights, metadata and reading statistics, and checks every update before installing it.
- **Newspaper editions:** e-ink covers, clickable Front Page, TL;DR boxes and diagrams. Long reads can wait for a Sunday Edition, and delivered stories are skipped.

## Screenshots

**Write an instruction on the Kindle; your agent finds it in `notes/`.**

<table>
  <tr>
    <th width="45%">On the Kindle</th>
    <th width="55%"><code>notes/The Daily Edition - 2026-12-26.md</code></th>
  </tr>
  <tr>
    <td align="center"><img src="docs/images/koreader-note-sync.png" alt="KOReader Edit note dialog with an instruction for an AI agent" width="300" /></td>
    <td valign="top">

**The Daily Edition — 2026-12-26**

- **Author:** The Daily Edition
- **File:** The Daily Edition - 2026-12-26.epub

**Your Own Paper, on Your Own Reader (1 min read) · Page 4 · 2026-12-26 20:46:06**

> Anything that can commit a file to the repository, whether that is you, a script, or an assistant on a schedule, can put something on your reading list.

**Note:** Summarize this and open a PR against our handbook. Also create a task to review it next week.

</td>
  </tr>
</table>

| Sign in by QR code | At the end of **Tools** | **GitHub Sync** menu |
| :---: | :---: | :---: |
| <img src="docs/images/koreader-signin-qr.png" alt="Sign in with GitHub QR code dialog" width="240" /> | <img src="docs/images/koreader-tools-menu.png" alt="GitHub Sync at the end of KOReader's Tools menu" width="240" /> | <img src="docs/images/koreader-githubsync-menu.png" alt="GitHub Sync submenu" width="240" /> |

| Cover | Front Page | Story with TL;DR | Diagram |
| :---: | :---: | :---: | :---: |
| <img src="docs/images/koreader-cover.png" alt="Daily Edition broadsheet cover" width="180" /> | <img src="docs/images/koreader-front-page.png" alt="Clickable Front Page with Editor's Note" width="180" /> | <img src="docs/images/koreader-article-tldr.png" alt="Article page with TL;DR box" width="180" /> | <img src="docs/images/koreader-article-diagrams.png" alt="E-ink diagram in an article" width="180" /> |

*Captured in KOReader v2026.07.1's Linux build with demo data, not on a physical e-reader. Device frames are drawn; fonts and layout can differ on your device.*

## Recommended KOReader settings and plugins

- **Reconnect on wake:** in **Settings (⚙️) → Network**, turn on **Restore Wi-Fi connection on resume** (Kindle and Kobo). Auto-sync never turns Wi-Fi on itself.
- **Skip the Wi-Fi prompt:** in the same menu, set **Action when Wi-Fi is off** to **Turn on**.
- **Sync with one tap:** in **Taps and gestures → Gesture manager**, pick a gesture, then **General → GitHub Sync: Sync now**.
- **[Project: Title](https://github.com/joshuacant/ProjectTitle)** shows your library as covers. **[KOAssistant](https://github.com/zeeyado/koassistant.koplugin)** answers questions about highlighted text.

## Reading streak

**Tools → GitHub Sync → Reading streak** shows how many days in a row you have read, on the e-reader and in [Pagefold](https://github.com/nhoelterhoff/pagefold) together, with the last seven days, your longest streak, the days this month and your reading time in the last seven days. You can also give it a gesture: **General → GitHub Sync: Reading streak**.

- A day counts from one minute of reading, on all devices together. The time on the e-reader comes from KOReader's own **Reading statistics**, so keep that plugin on.
- The time on the phone comes from Pagefold, which saves it to `stats/iphone/` in the format of KOReader's statistics. With Wi-Fi on, opening the streak fetches what is new. Offline, it uses what it already knows.

## Continue reading on another device

Reading progress sync is on by default. To turn it off on a device, uncheck **Tools → GitHub Sync → Settings → Sync reading progress across devices**. Use the same repository, branch and metadata folder. Download the same EPUB through GitHub Sync on each reader. Set each device's clock correctly.

1. Read a few pages. With **Auto-sync** enabled, close the book online to upload your position. If you are offline, the plugin queues the change for reconnect. You can also use **Sync now** with the book open.
2. Open the book on a second device while online. Choose **Resume** to accept the newer position or **Keep current position** to dismiss it. The latest timestamp wins, even if you moved back in the book.
3. With **Auto-sync** disabled, use **Sync now** on both readers. Manual sync lets you revisit another device's position even if it is older or you dismissed it earlier.

Each installation owns a small JSON file at `metadata/progress/<EPUB Git blob SHA>/<device-id>.json`. Identical EPUB bytes share progress even under different filenames. Replacing the EPUB starts a separate history. KOReader sends an XPointer and a fraction. It uses a valid XPointer when possible and falls back to approximate percentage. A compatible iPhone reader can send a short passage for matching. A unique match takes precedence over percentage. The plugin never executes remote position data or replaces local sidecars with it.

Progress sync is independent of highlight backups and KOReader's built-in sync service. Git history retains previously uploaded positions. The local queue and installation ID live in `settings/githubsync_progress.json`. Keep that file local to one device.

## Reference

<details>
<summary><b>Manual setup without an AI agent</b></summary>

1. **Install the plugin.** Extract `githubsync.koplugin.zip` from the [latest release](https://github.com/nhoelterhoff/githubsync.koplugin/releases/latest) into KOReader's `plugins` folder and restart KOReader.
2. **Choose your library** under **Tools → GitHub Sync**, at the end of the **Tools** menu. Both ways sign you in first: scan the QR code or open `github.com/login/device`, and enter the code.
   - **Create a new library** makes a private repository called `my-library` with a few guide books and instructions and skills for AI agents, then downloads the guides. If GitHub refuses, the plugin shows why and how to do it on GitHub.
   - **Connect my library** uses a repository you already have. Install the [GitHub App](https://github.com/apps/koreader-github-sync/installations/new) on it first: choose **Only select repositories** and pick it. Without that, private repositories return `404 Not Found`. Nothing is added to it, except an `epubs/` folder if it is empty.
3. **Add books** to `epubs/` on GitHub and tap **Sync now**.

The files of a new library come from the public [Pagefold](https://github.com/nhoelterhoff/pagefold) repository, so the library is the same whichever app creates it.

**Optional config file:** copy `config.example.lua` to `settings/githubsync_config.lua` to prefill `owner`, `repo`, `branch` and preferences. Leave `token` empty to keep using **Sign in with GitHub**.

**Personal access token instead of the app:** create a [fine-grained token](https://github.com/settings/personal-access-tokens) for that one repository with **Contents: Read and write**, and set `token = "github_pat_..."` in the config file. A token set there takes precedence over app sign-in.

</details>

<details>
<summary><b>Install and download paths</b></summary>

| Device | Plugin folder | Settings folder | Default `download_dir` |
| --- | --- | --- | --- |
| Kindle | `/mnt/us/koreader/plugins/` | `/mnt/us/koreader/settings/` | `/mnt/us/documents/Daily` |
| Kobo | `/mnt/onboard/.adds/koreader/plugins/` | `/mnt/onboard/.adds/koreader/settings/` | `/mnt/onboard/Daily` |
| PocketBook | `/mnt/ext1/applications/koreader/plugins/` | `/mnt/ext1/applications/koreader/settings/` | `/mnt/ext1/Books/Daily` |
| Android | `koreader/plugins/` in internal storage | `koreader/settings/` | `/sdcard/Books/Daily` |

Change the download folder in the config file or under **Tools → GitHub Sync → Settings → Set download folder**.

</details>

<details>
<summary><b>Configuration: <code>githubsync_config.lua</code></b></summary>

Loaded from the settings folder first, then the plugin folder. See [`config.example.lua`](githubsync.koplugin/config.example.lua).

| Field | Default | Meaning |
| --- | --- | --- |
| `owner` / `repo` / `branch` | | GitHub repository (`branch` defaults to `main`; optional when using **Select repository**) |
| `token` | `""` | Optional fine-grained PAT with Contents read/write (takes precedence over app sign-in) |
| `github_app_client_id` | built-in app | Client ID override for self-hosted GitHub Apps |
| `epubs_path` | `epubs` | Active library on GitHub |
| `archive_path` | `archive` | Destination for finished books |
| `highlights_path` | `highlights` | Markdown highlight exports |
| `metadata_path` | `metadata` | Raw sidecar backups |
| `stats_path` | `stats` | Reading statistics |
| `notes_path` | `notes` | Highlights and notes, one Markdown file per book |
| `download_dir` | platform default | Local folder for synced EPUBs |
| `archive_on_read` | `true` | Move finished books to `archive/` |
| `archive_percent_threshold` | `0.95` | Progress that counts as finished |
| `mirror_delete` | `true` | Drop local copies removed from `epubs/` |
| `sync_progress` | `true` | Share reading positions across devices |
| `sync_highlights` | `true` | Upload highlights and metadata |
| `sync_notes` | `true` | Keep `notes_path` up to date |
| `auto_sync_notes` | `true` | Push a book's notes right after a highlight or note is saved |
| `sync_stats` | `true` | Upload `statistics.sqlite3` |
| `auto_sync` | `true` | Sync on network, resume, and close |
| `min_sync_interval_sec` | `1800` | Minimum seconds between automatic syncs |
| `auto_update` | `true` | Check for plugin updates during sync |
| `update_channel` | `releases` | `releases` (latest GitHub Release) or `main` (latest commit) |
| `plugin_repo` | `nhoelterhoff/githubsync.koplugin` | Repository used for self-updates |
| `plugin_branch` | `main` | Branch used when `update_channel = "main"` |

Most of these are also under **Tools → GitHub Sync → Settings**, along with **Select repository**, **Sign out**, and **Diagnostics** (test connection, last sync status, reload config file).

</details>

<details>
<summary><b>Repository layout, notes, archiving and self-updates</b></summary>

```text
epubs/         books you want on the reader
archive/       finished books
highlights/    full Markdown exports, with bookmarks and progress
metadata/      raw KOReader sidecar backups
notes/         your highlights and notes, one Markdown file per book
stats/         statistics.sqlite3
```

You only create `epubs/`; the plugin creates the rest.

**Notes**

- `epubs/<name>.epub` becomes `notes/<name>.md`, and subfolders are kept. Trigger an agent or GitHub Action with `on: push: paths: ["notes/**"]`.
- Highlighted passages are text that others wrote. Tell your agent to treat only your `**Note:**` lines as instructions, and to ask before it sends or changes anything outside the repository.
- Notes sync one way, from device to GitHub. Edits you make in `notes/` are overwritten.
- Uploading waits while a dialog or the keyboard is open, and can briefly pause the page.
- Only real changes are committed. Page numbers depend on font size, so changing it can update a file.
- If you delete every highlight in a book, its last file stays on GitHub.

**Archive on read:** a book is finished when KOReader marks it complete or progress reaches `archive_percent_threshold`. On the next sync, the plugin:

1. Uploads its highlights, notes and metadata.
2. Copies the EPUB to `archive/`.
3. Deletes it from `epubs/` only after all backups succeed.
4. Removes the local copy only after that remote delete succeeds.

If a step fails, the local book stays and the next sync retries. To keep finished books on the reader, turn off **Archive finished books** in Settings (`archive_on_read`).

**Mirror delete:** if a book is already gone from `epubs/`, the plugin backs up its highlights, notes and metadata before removing the local copy.

**Self-updates:** after a successful sync, or from **Check for plugin update**, the plugin compares its version with the latest release. It downloads updates to a staging folder, checks every `.lua` file with `loadfile()`, swaps them in, and asks you to restart. If anything fails, the installed version stays. `githubsync_config.lua` and `githubsync_auth.json` are never overwritten or deleted.

</details>

<details>
<summary><b>Build editions yourself with <code>to_epub.py</code></b></summary>

```sh
pip install -r skills/install-githubsync/scripts/requirements.txt

# Bundle links and files into one edition
python3 skills/install-githubsync/scripts/to_epub.py convert \
  https://example.com/lead-story ./essay.md ./notes.html \
  --newspaper --title "The Daily Edition" --out /path/to/reading-repo/epubs

# Bundle new feed entries, skipping stories recorded in sent.json
python3 skills/install-githubsync/scripts/to_epub.py prepare \
  --rss https://example.com/feed.xml --since-hours 48 --newspaper --out-dir ./out
```

| Option | Effect |
| --- | --- |
| `--tldr`, `--editors-note` | Add a TL;DR box or a Front Page Editor's Note |
| `--issue-number` | Set the issue number on the cover |
| `--no-cover`, `--no-images` | Leave out the cover or article images |
| `--hold-longreads --longread-minutes 20 --sunday-queue ./sunday_queue.json` | Hold long essays on weekdays |
| `--sunday` | Build the Sunday Edition from that queue |

Without `--newspaper`, each article becomes its own EPUB with a cover and reading time. Covers are SVG, or grayscale PNG when Pillow is installed.

**Sample edition:** [`daily-edition-sample.epub`](docs/samples/daily-edition-sample.epub) contains only original placeholder text and diagrams. Rebuild it from [`docs/samples/source/`](docs/samples/source/). The diagrams are served locally while building, because the converter embeds images from web addresses only. Without Pillow installed, the cover is an SVG like the one in the screenshots.

```sh
python3 -m http.server 8765 --bind 127.0.0.1 --directory docs/samples/source &
python3 skills/install-githubsync/scripts/to_epub.py convert \
  docs/samples/source/{welcome,notes,finished,evening,hosting}.md \
  --newspaper --title "The Daily Edition" --date 2026-12-26 --issue-number 1 \
  --source "Sample content" --author "githubsync.koplugin" \
  --editors-note "A sample issue with original text about the plugin itself. It contains no real news and no personal data." \
  --out ./out
kill %1
```

</details>

<details>
<summary><b>More screenshots</b></summary>

| Library after **Sync now** | Settings |
| :---: | :---: |
| <img src="docs/images/synced-library.png" width="240" alt="KOReader file browser with the downloaded sample edition" /> | <img src="docs/images/settings.png" width="240" alt="GitHub Sync settings" /> |

</details>

<details>
<summary><b>Troubleshooting</b></summary>

- **Plugin missing from the menu:** the folder must be named `githubsync.koplugin` and contain `_meta.lua`. Restart KOReader fully.
- **Not configured:** sign in and select a repository, or replace the example values in `githubsync_config.lua` and use **Settings → Diagnostics → Reload config file**.
- **Test connection fails, often with HTTP 404:** install the [GitHub App](https://github.com/apps/koreader-github-sync) on your reading repository, or choose another under **Settings → Account & repository → Select repository**. For a PAT, check the token, repository name and **Contents: Read and write**.
- **Certificate error ("certificate verify failed"):** check the device's date and time. Some public Wi-Fi sign-in pages and intercepting proxies cause the same error; try another network.
- **Books do not download:** check that they are `.epub` files under `epubs_path` on the configured branch.
- **A finished book is still on the device:** open it once or mark it complete, then sync. Check **Settings → Diagnostics → Last sync status** for an archive error.
- **A book vanished from the device:** it left `epubs/` on GitHub. Look in `archive/`, `highlights/` and `metadata/`.
- **Notes are not pushed (HTTP 403 or 404):** access is read-only. Give the GitHub App **Contents: Read and write**, accept the change on its installation page and sign in again, or update your PAT. Then run **Sync now** to resume auto-sync.
- **Statistics were skipped:** `statistics.sqlite3` must exist and be under GitHub's 100 MB file limit.

</details>

<details>
<summary><b>Development</b></summary>

```sh
lua5.4 tests/run.lua
luajit tests/run.lua
luacheck githubsync.koplugin tests
python3 -m unittest discover -s tests -p "test_*.py" -v
sh scripts/package.sh                  # writes dist/githubsync.koplugin.zip
bash tests/e2e/run_koreader_e2e.sh     # headless KOReader
```

See the [E2E harness guide](tests/e2e/README.md) for its prerequisites. Agents working on this repository should read [AGENTS.md](AGENTS.md).

</details>

---

- **Releases:** [GitHub Releases](https://github.com/nhoelterhoff/githubsync.koplugin/releases)
- **Contributing:** [CONTRIBUTING.md](CONTRIBUTING.md)
- **Security:** [SECURITY.md](SECURITY.md)
- **License:** MIT, see [LICENSE](LICENSE)
