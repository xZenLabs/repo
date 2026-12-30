# Substack Native for KOReader

Read your Substack inbox as books in KOReader. Tap a post and use your usual fonts, margins, dictionary, highlights and page turns. Close it and the temporary EPUB goes away. **Posts stay out of KOReader’s reading statistics by default.**

**[Download the plugin ZIP](https://github.com/amanattar/koreader-substack/releases/download/v1.1.0-beta.3/substack.koplugin-v1.1.0-beta.3.zip)** · [Beta release and checksums](https://github.com/amanattar/koreader-substack/releases/tag/v1.1.0-beta.3) · [MIT license](LICENSE.txt)

Designed for the standard KOReader interface. No ZenOS or companion app required.

![Illustration of the Inbox beside a sample article in KOReader](docs/preview.svg)

*Illustration with fictional posts. Your reading page follows your KOReader settings.*

**Already using KOReader?** Copy the extracted `substack.koplugin` folder into `koreader/plugins/`, restart KOReader and open **Tools → Substack Reader**. Choose **Open sample article** to try it without an account.

[Open KOReader on Kindle](#1-open-koreader-on-kindle) · [Install](#2-install-the-plugin) · [Connect Substack](#4-connect-substack) · [Statistics](#reading-statistics) · [Storage](#storage-and-offline-reading) · [Troubleshooting](#troubleshooting) · [Credits](CREDITS.md)

## 1. Open KOReader on Kindle

KOReader is a separate reading app. On a Kindle, it requires a compatible jailbreak and launcher. The plugin runs inside KOReader. It does not appear as a book on the Kindle home screen.

**If KOReader is already installed**, eject the Kindle from USB and open **Library**. Use the route that matches your launcher.

| What you see | How to start KOReader |
| --- | --- |
| A **KOReader** or **KOReader Launcher** book | Tap the book. |
| **KUALA** or **KUAL** | Open the launcher, choose **KOReader**, then **Start KOReader**. |
| You installed KOReader with **Kindle Package Manager** and its book is missing | Enter `;kpm launch koreader` in the Kindle search bar. This command requires KPM. |

When KOReader opens, you should see its file browser, a guide or your last book. **Tap the top edge** to bring down the menu. You can open the plugin from either the file browser or a book. To return to the normal Kindle interface, use the top **☰ → Exit** option and confirm if asked.

**If KOReader is missing**, start with the [official Kindle installation guide](https://github.com/koreader/koreader/wiki/Installation-on-Kindle-devices). Pick the instructions for your firmware and launcher. On a Paperwhite 11th generation, check the firmware in Kindle **Settings → Device Options → Device Info** before choosing a build.

- For a manual installation, use the matching [KOReader release](https://github.com/koreader/koreader/releases/latest). The official guide currently recommends `kindlehf` for firmware 5.16.3 and newer. Follow its launcher steps too.
- For KPM, use the installation steps in the same guide. It manages the KOReader files and launcher.
- Start KOReader once to create its settings directory. Then **Exit** before copying files over USB.

On another supported touchscreen device, launch KOReader normally and use its own data directory in the steps below. The [KOReader user guide](https://koreader.rocks/user_guide/) covers the menus and reading controls.

## 2. Install the plugin

1. Download [`substack.koplugin-v1.1.0-beta.3.zip`](https://github.com/amanattar/koreader-substack/releases/download/v1.1.0-beta.3/substack.koplugin-v1.1.0-beta.3.zip). Extract it on your computer. If you have the source archive, open the extracted project and find the inner `substack.koplugin` folder.
2. Exit KOReader and connect the Kindle by USB. Open the **Kindle** drive, then **koreader → plugins**.
3. **Upgrading from anserina’s plugin or a previous build?** Move the old `substack.koplugin` folder to a private backup on your computer. Both use the same plugin name. Keep only one copy in `plugins`. Leave `koreader/settings` in place to reuse your existing session and downloads.
4. Copy the entire new **`substack.koplugin`** folder into **`plugins`**. Check the path below. No extra folder, ZIP or installer is needed.
5. Safely eject, unplug and start KOReader again.

```text
Kindle/
└── koreader/
    ├── plugins/
    │   └── substack.koplugin/
    │       ├── _meta.lua
    │       ├── main.lua
    │       └── substack_*.lua
    └── settings/
        └── substack_cookie.txt     ← only needed for your account
```

The important check is **`koreader/plugins/substack.koplugin/main.lua`**. If you see the plugin folder name twice, move the inner folder up one level. The Kindle’s `documents` and `extensions` folders serve other purposes.

## 3. Try one article first

1. Tap the top edge of the KOReader screen, then the **Tools** icon. Choose **Substack Reader**. On a crowded menu, check the next page.
2. Tap **Open sample article** on the welcome screen or in the feed’s upper-right **☰** menu. This works without Wi-Fi or a Substack account.
3. Try holding a word, highlighting a sentence or tapping the bottom edge to adjust the text. You are now using KOReader’s EPUB reader.
4. To close the article, tap the top edge and choose the **File browser** button. Return through **Tools → Substack Reader**. The feed remembers the last tab and page during this KOReader session.

## 4. Connect Substack

This unofficial plugin uses the same `substack_cookie.txt` format as the original. **Skip this section if your existing sign-in works.** Only posts available to your account can be read.

> **Keep your session private.** The cookie can grant access to your account. The file is plain text on the reader. Only use a device you control. Never send it to anyone, enter it on a helper site or include it in a support request, screenshot, repository or shared backup.

1. On your own computer, sign in at [substack.com](https://substack.com/) using your normal browser.
2. On that tab, open the browser’s developer tools. In [Chrome](https://developer.chrome.com/docs/devtools/application/cookies), go to **Application → Storage → Cookies → https://substack.com**. In [Firefox](https://firefox-source-docs.mozilla.org/devtools-user/storage_inspector/cookies/), go to **Storage → Cookies → https://substack.com**.
3. Find **`substack.sid`** and copy only its **Value**. Use the value as displayed. Leave all other cookies alone.
4. Exit KOReader and connect the device by USB. In a plain-text editor, save the single value on one line in **`koreader/settings/substack_cookie.txt`**. On macOS, use **Format → Make Plain Text** in TextEdit. Check for a hidden second `.txt` extension. Keep passwords, quotes and other headers out of this file.
5. Eject and unplug. Use a Wi-Fi connection appropriate for your Kindle setup. Open **KOReader → Tools → Substack Reader → Inbox**, then tap **↻**. Tap a title to read.

If the session expires, replace that file with a fresh value from your own signed-in browser. Close and reopen the feed. The plugin reads the file each time the feed opens. It has no password form, account server or analytics.

## Find your reading

| Control | What it does |
| --- | --- |
| **Inbox** | Lists recent posts. Tap a title to open it. |
| **Saved** | Shows posts bookmarked on Substack. A bookmark alone does not download the post. |
| **Following** | Browse publications. Tap a star or hold a publication to pin it locally. Tap its name to see recent posts. |
| **↻** | Refresh the current list. Cached lists are normally reused for up to 30 minutes. |
| **Swipe or use the arrows** | Move through pages. Change **☰ → Post limit** for 1–100 posts per list, default 20. |
| **☰ → Downloads** | Find previously downloaded posts even after they leave the inbox. |
| **× or back arrow** | Close the feed or go back from a publication or Downloads. |

**Optional shortcut** — Open KOReader’s **Settings → Taps and gestures → Gesture manager**, choose an unused gesture, then select **General → Substack Reader**. The same action can be used in a QuickMenu. Menu names may vary with your KOReader language and build.

## Reading statistics

**Will a post count as a book?** By default, no. Starting with v1.1.0-beta.2, Substack posts, offline copies and the sample article are excluded from KOReader’s built-in book count, pages read, reading time and calendar. Your other books follow KOReader’s normal settings. Highlights and reading positions still work.

To include posts, open **Tools → Substack Reader → ☰ → Exclude from statistics** and switch it **Off**. KOReader’s own **Tools → Reading statistics → Enabled** setting must also be on. Changes apply the next time you open a post.

This switch leaves previous statistics intact, including posts counted by earlier versions. It applies only to EPUBs opened by this plugin. Other reading trackers may behave differently.

## Storage and offline reading

**What happens when I close a post?** The plugin removes its temporary EPUB and its entry in KOReader history after a normal close. Reloading the book keeps it available. After an interrupted session, opening the feed again cleans up abandoned plugin EPUBs. Sleep leaves the current book open.

- **Prepare for a trip.** With **Keep downloads** on (default), open the posts you want while online. Check for **Offline** next to the date. Turn on **☰ → Offline mode** and reopen one from **Downloads** before disconnecting. This switch blocks network requests from the plugin only.
- **Save space.** Turn off **Keep downloads** to skip saving new article bodies and pictures. This keeps existing downloads, feed lists and your KOReader reading data. Turn off **Download images** for faster text-only downloads. Both switches affect future downloads.
- **Remove one post.** Hold an offline post and confirm **Remove**. SQLite can reuse that space. To refresh a cached article or change its image setting, remove it locally and open it again from a feed while online.
- **Reclaim storage.** Choose **☰ → Clear offline cache → Clear**. This removes the plugin’s downloaded lists, bodies and images and compacts its database. It leaves your session file, preferences and KOReader annotations in place.
- **Protect annotations.** The plugin leaves KOReader sidecar files alone. Back up annotations privately before removing any settings folders. Changes to an article or to KOReader’s metadata location can affect restoring the exact position.

## Troubleshooting

| Problem | First thing to check |
| --- | --- |
| No KOReader icon on Kindle | Use the launcher table above. Installing this plugin alone cannot launch KOReader. |
| No Substack Reader in Tools | Check the `main.lua` path, then **Tools → More tools → Plugin management**. Enable **Substack Reader** and restart KOReader fully. |
| The ☰ menu only appears after closing Substack | Upgrade to v1.1.0-beta.3 or newer and fully restart KOReader. The options and Post limit dialogs should open over the feed. |
| No session | Check the file name, plain-text format and single value. Reopen the feed. The sample works without a session. |
| No posts or stale results | Check Wi-Fi, **Offline mode**, the device clock and your session. Refresh. If needed, lower **Post limit** and try a current KOReader build with its bundled certificates. |
| An article is missing or partial | Check your access in the browser. Substack can return previews, restrict content or change its unofficial endpoints. Audio, video and interactive embeds are omitted. |
| An image is missing | Check **Download images**. The reader skips unsupported hosts, formats and oversized images. Remove the local copy and reopen after changing the setting. |
| It still looks like the old viewer | Exit fully, move the old plugin folder outside `plugins`, copy a fresh folder and restart. |

## Update, sign out or uninstall

- **Update** by following step 2 with the new release. To roll back, replace the new folder with your private backup. Avoid merging plugin directories.
- **Sign out locally** by exiting KOReader and removing `koreader/settings/substack_cookie.txt`. This removes the local sign-in only. Clear downloads separately, especially before switching accounts.
- **Uninstall** by clearing the cache if desired, closing the article, exiting KOReader and removing `koreader/plugins/substack.koplugin`. Remove the session file separately. See [local files and privacy](docs/PRIVACY.md) before deleting leftover reading data.

## Compatibility and contributing

This beta targets **touchscreen KOReader**. The reference build is **KOReader v2026.07.2 for Kindle**, with Paperwhite 11th-generation dimensions included in simulated tests. Tests use fictional posts, simulated device and network APIs, real SQLite and ZIP files. A signed-in session on physical hardware has not been verified for this release.

See [testing and building](CONTRIBUTING.md) and the [release notes](CHANGELOG.md). [Report an issue](https://github.com/amanattar/koreader-substack/issues/new) with your device, KOReader version, steps and an anonymized error. Please omit personal feeds, cookies and raw logs.

## Credits and license

Forked from **[anserina’s Substack Reader v1.0.3](https://codeberg.org/anserina/substack.koplugin)**. Thank you to anserina for the original reader and to the [KOReader project](https://github.com/koreader/koreader) for the reading engine and plugin framework. See [credits and provenance](CREDITS.md) and the [MIT license](LICENSE.txt).

Independent community project. No affiliation with Substack or endorsement by KOReader or the upstream author is implied.
