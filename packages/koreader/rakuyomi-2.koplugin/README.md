# rakuyomi

**rakuyomi** is a manga reader plugin for [KOReader](https://github.com/koreader/koreader).

> [!IMPORTANT]
>
> This is a maintained fork of rakuyomi, the continuation of [@hanatsumi](https://github.com/hanatsumi)'s original project that Tachibana Shin took over when she stopped using e-readers. Credit for both belongs to them.
>
> Upstream is [yuuki-kagura/rakuyomi](https://github.com/yuuki-kagura/rakuyomi), which carries the project forward. [@hanatsumi](https://github.com/hanatsumi)'s original repository is archived. This fork hosts its own releases, update channel and this guide.
>
> `rakuyomi` currently supports all [Aidoku](https://github.com/Aidoku) sources including sources written with legacy SDK or next SDK ([Aidoku Community Sources](https://github.com/Aidoku-Community/sources)...)
>
> It also supports extensions from **LNReader**, **Mangayomi** (JavaScript and Dart), and **Tachiyomi/Mihon (Keiyoushi)**, and plugin image DRM.

## Supported platforms

Requires **KOReader 2026.03 or newer**.

Releases are built for Kindle, Kobo, PocketBook, reMarkable, desktop Linux and Android.

### Android

This fork does not maintain the Android bridge app. Android support comes from upstream [yuuki-kagura/rakuyomi](https://github.com/yuuki-kagura/rakuyomi) and the **Rakuyomi Bridge** companion app ([yuuki-kagura/rakuyomi_bridge](https://github.com/yuuki-kagura/rakuyomi_bridge/)), which loads the Rust server via JNI and runs it as a foreground service. While [tachibana-shin](https://github.com/tachibana-shin)'s account is unavailable, use the [yuuki-kagura Rakuyomi Bridge releases](https://github.com/yuuki-kagura/rakuyomi_bridge/releases) page for bridge APKs; fork releases also attach `rakuyomi-android.zip` and the current bridge APKs.

| Variant | Android Support |
|---|---|
| Rakuyomi Bridge (Compose) | Android 5.0+ (API 21+) |
| Rakuyomi Bridge (Headless) | Android 4.3+ (API 18+) |

### macOS: not supported

macOS builds are disabled because GitHub's macOS runners crash/fail frequently; CI does not build the target.

> [!TIP]
> If you want to run Rakuyomi as soon as you open Koreader, use this plugin: https://github.com/mgrimace/startrakuyomi.koplugin

Features:
- Added last read time for manga, chapter
- Improved UI now you can see exactly which source manga belongs to
- Added cancel download methods to avoid freezing
- Fixed back button not working properly
- Added processing menu in chapter list
- Added "continue read"
- Correct write processing to save RAM to avoid freezing KoReader
- Added cleaner to free up memory
- Improved SQLite query performance for library access, search, chapter list
- Details manga
- Aidoku source new SDK (0.7) support

<table>
  <tr>
    <td><img width="464" height="702" alt="image" src="https://github.com/user-attachments/assets/93edb17e-d690-40e5-843f-64dacc2d5deb" /></td>
    <td><img width="464" height="702" alt="image" src="https://github.com/user-attachments/assets/98436b56-f703-40b1-b662-69a13106c185" /></td>
    <td><img width="464" height="702" alt="image" src="https://github.com/user-attachments/assets/db0ad47b-6e19-4ce5-ba1a-f7a147777687" /></td>
  </tr>
  <tr>
    <td><img width="200" alt="image" src="https://github.com/user-attachments/assets/cccf4076-79d3-4eb2-af80-62266b0e7ede" /></td>
    <td><img src="https://github.com/user-attachments/assets/4edec936-8034-4467-bdce-5b060d799967" width="200" /></td>
    <td><img src="https://github.com/user-attachments/assets/1c5d29fe-5a2f-4bf9-8437-bd1afe1b4e8b" width="200" /></td>
  </tr>
<tr>
  <td><img src="https://github.com/user-attachments/assets/89397e28-65ae-46dc-b36f-dfc1d5e5b78c" width="200" /></td>
  <td><img src="https://github.com/user-attachments/assets/e71a161f-ffa0-4109-b602-3c36d3fddc2f" width="200" /></td>
  <td><img src="https://github.com/user-attachments/assets/36957374-89fb-490c-bea9-f52f750ca1d9" width="200" /></td>
</tr>
</table>
<em>Open source for Every One</em>

<p align="center">
    <img src="https://raw.githubusercontent.com/BaconDroid/rakuyomi/main/docs/src/images/demo.gif" width="60%" />
    <br/>
    <em><small><a href="https://seotch.wordpress.com/ubunchu/">"Ubunchu!"</a> by Hiroshi Seo is licensed under <a href="https://creativecommons.org/licenses/by-nc/3.0/">CC BY-NC 3.0</a>.</small></em>
</p>

## Installation & Usage

For detailed installation and usage instructions, please check out the [Installation](https://bacondroid.github.io/rakuyomi/user-guide/installation/index.html) and [Quickstart](https://bacondroid.github.io/rakuyomi/user-guide/quickstart.html) sections on our user guide!

Builds are published on this repository's [releases](https://github.com/BaconDroid/rakuyomi/releases), and the plugin's update check reads them: installing a build from here is what moves an existing install onto this fork.

## Source lists

Rakuyomi comes **without any source lists**: after installing, it has no sources yet. Add the lists you want yourself:

1. In the Rakuyomi library, open the menu and choose **Source lists**.
2. Add the URL of a source list and pick its kind (Aidoku, LNReader, MangaYomi or Keiyoushi for Tachiyomi/Mihon).
3. Under **Manage sources**, tap **+** and install the sources you want.

When several lists publish the same source, pick the available-source entry from the repository you want to use.

Supported kinds of source lists:

| Kind | What the URL points to |
|---|---|
| Aidoku | an `index.json` or `index.min.json` of an Aidoku source repository |
| Keiyoushi (Tachiyomi/Mihon) | an `index.min.json` or `index.pb` of an extension repository |
| MangaYomi | an `index.json` (manga) or `novel_index.json` (novels) of a Mangayomi extension repository |
| LNReader | a plugins repository on GitHub (`https://github.com/<owner>/<repo>`) |

Source lists are stored in your settings on your device and are kept across updates. Existing settings and their source lists are untouched by an update.

## Cookie Sync Bot

Rakuyomi works with a Telegram bot for syncing Cloudflare cookies from your Android browser to your e-reader. The plugin ships the Cookie Sync UI; the bot itself is a separate service.

### Setup

1. Open Telegram and start the bot: [t.me/rakuyomi_bot](https://t.me/rakuyomi_bot) (or your self-hosted instance)
2. In KOReader, go to **Rakuyomi > Library > Cookie Sync**
3. Tap **Pair Device** → enter the bot URL → send `/link CODE NAME` to the bot
4. Install [Get cookies.txt LOCALLY](https://chromewebstore.google.com/detail/get-cookiestxt-locally/cclelndahbckbenkjhflpdbgdldlbecc) in Kiwi Browser
5. When a source returns 403, export cookies via the extension and paste the JSON array into the bot chat

The Rust backend automatically syncs cookies on 403 and retries. If the retry also fails, the bot sends a notification so you know to refresh cookies.

### Self-hosting

The bot server is maintained in its own repository, separate from the plugin.

## Contributing

For information on how to contribute to rakuyomi, please check out the [Setting up the Environment](https://bacondroid.github.io/rakuyomi/contributing/setting-up-the-environment.html) section on our guide!

