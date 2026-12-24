# KOReader-first Nook

Make a **Barnes & Noble Nook GlowLight 4 or GlowLight 4 Plus** a KOReader-first e-reader: everything you need day to day, from inside KOReader, without going back to the Nook's own software or Android settings. No root is needed.

*A personal project, not affiliated with or endorsed by Barnes & Noble or the KOReader project.*

What you get:

- **Wi-Fi**: turn it on and off, switch between saved networks, join new ones, and have it turn off by itself when unused.
- **Bluetooth page-turner remotes**: Bluetooth on/off, pairing, and keeping Bluetooth on only while you read.
- **Nook power off after sleeping**: let the Nook switch itself off after sleeping for a while.
- **Open Nook home**: jump to the Nook's own home screen when you do need it (the B&N store, the Nook's settings), and press Home to come back.
- **Page buttons and frontlight**: the Nook's four page buttons turn pages in KOReader, and KOReader's own brightness and warmth sliders replace Android's light dialog.
- **Reading fonts**: Atkinson Hyperlegible Next, Lexend, Literata and Bitter, each with real italics, in KOReader's font menu.
- **English dictionary** (optional): [reader.dict](https://www.reader-dict.com), made from Wiktionary, with word histories, for looking up words in KOReader. Downloaded from its website when you install.
- **KOReader as the Home app** (optional): the Home button opens KOReader, and KOReader's Exit becomes **Restart KOReader**.

The parts:

- **Nook Wi-Fi Helper** (`nookwifi-helper-<version>.apk`): a small Android app that holds the Wi-Fi, Bluetooth and system-settings permissions KOReader does not have.
- **Nook Wi-Fi plugin** (`nookwifi.koplugin-<version>.zip`): the KOReader plugin you actually use: the Wi-Fi, Bluetooth, power-off and Open Nook home menus come from it.
- **KOReader Home** (`koreader-home-<version>.apk`, optional) and its KOReader patch (`2-koreader-home.lua`): see [Optional: KOReader Home launcher](#optional-koreader-home-launcher).
- **Nook setup files** (`event_map.lua`, `2-nook-frontlight-widget.lua`): a KOReader key map and patch; see [Page buttons and frontlight](#page-buttons-and-frontlight).
- **Reading fonts** (`fonts.zip`): four free font families for KOReader; see [Reading fonts](#reading-fonts).
- **User guide** (`KOReader-first-Nook-Guide.epub`): an EPUB of [docs/user-guide.md](docs/user-guide.md) to read on the Nook.
- **`install.sh`** (Windows: `install.cmd`): installs everything over USB and sets the permissions in one step (see [Quick install over USB](#quick-install-over-usb)). **`uninstall.sh`** (Windows: `uninstall.cmd`) removes it again (see [Remove](#remove)).

**New to it? Read the [user guide](docs/user-guide.md)**: how to use each feature on the Nook, with screenshots. It is also included as an EPUB (`KOReader-first-Nook-Guide.epub`) to read on the Nook itself.

The helper and plugin keep the names they started with ("Nook Wi-Fi"), because renaming them would break updates of existing installs.

## Requirements

- Nook GlowLight 4 Plus or GlowLight 4 (Android 8.1). Tested on the GlowLight 4 Plus with firmware 8.1.7.120 and on the GlowLight 4 with firmware 8.1.6.103. The GlowLight 4e has not been tested.
- KOReader for Android, installed as `org.koreader.launcher`. It has been tested with the nightly build from 3 October 2026 (`v2026.07.2-217-gb44e9b7`). KOReader no longer offers that nightly for download, so each release includes it (`koreader-android-arm-v2026.07.2-217-gb44e9b7.apk`), and the install script can install it for you.
- **For frontlight brightness and warmth, use a KOReader nightly build** for Android. With the stable release, KOReader's brightness and warmth controls do not work on the Nook. Nightly builds are on [KOReader's nightly download page](https://build.koreader.rocks/download/nightly/).

## Install

### Get adb

Installing over USB uses **adb**, from Google's Android platform-tools. Pick your system:

- **Mac**, with [Homebrew](https://brew.sh):
  ```sh
  brew install --cask android-platform-tools
  ```
- **Windows**: nothing to do in advance. If `install.cmd` does not find adb, it offers to download Google's platform-tools into its own folder. To set it up yourself instead, download **SDK Platform-Tools for Windows** from [Google's platform-tools page](https://developer.android.com/tools/releases/platform-tools) and unzip it next to `install.cmd`, so there is a `platform-tools` folder beside it.
- **Linux**, from your distribution:
  ```sh
  sudo apt install adb              # Debian, Ubuntu
  sudo dnf install android-tools    # Fedora
  sudo pacman -S android-tools      # Arch
  ```
  If `adb devices` later shows the Nook as `no permissions`, your system needs udev rules for Android devices: on Debian and Ubuntu, `sudo apt install android-sdk-platform-tools-common`, then unplug and reconnect the Nook.
- **Any system**: [Google's platform-tools page](https://developer.android.com/tools/releases/platform-tools) has downloads for Mac, Windows and Linux. Unzip it and run `adb` from the `platform-tools` folder, or add that folder to your PATH.

### Turn on USB debugging on the Nook

Barnes & Noble hides Android's developer options behind a password-protected screen. On firmware 8.1.7:

1. Tap the **top-right corner** of the screen, then **See All Settings**.
2. Go to **page 2** (the arrow at the lower right), then **About**.
3. Tap the **NOOK logo** five or more times, quickly.
4. When it asks for a password, enter `NOOK-` followed by the Nook's model number:

   | Nook | Password |
   | --- | --- |
   | GlowLight 4 Plus | **`NOOK-BNRV1300`** |
   | GlowLight 4 | `NOOK-BNRV1100` |
   | GlowLight 4e | `NOOK-BNRV1000` (not tested) |

5. Open **Android Development Settings** and turn on **USB debugging**.
6. Connect the Nook to your computer. When the Nook asks **Allow USB debugging?**, allow it (tick "Always allow from this computer" to skip the question next time).

The GlowLight 4 Plus and GlowLight 4 passwords have been tested on those Nooks; other owners report the same ([MobileRead](https://www.mobileread.com/forums/showthread.php?p=4410111)). Older firmware asks for no password. This project is tested on the GlowLight 4 Plus and the GlowLight 4. On any other Nook, the installer warns and asks before going on.

**Check that adb sees the Nook.** With USB debugging turned on, connect the Nook and run `adb devices` (on Windows, `platform-tools\adb devices` if you unzipped it there). The first time, the Nook asks whether to allow this computer: allow it. The Nook should then be listed as `device`. If it shows `unauthorized`, unlock the Nook and accept the prompt; if it is not listed at all, try another USB cable or port (some cables only charge).

### Quick install over USB

The release's install script does every step below for you, and asks about the optional parts. Put all the release files in one folder and connect the Nook with [USB debugging turned on](#turn-on-usb-debugging-on-the-nook). Then:

- **Mac or Linux** (needs [adb](#get-adb)): `sh install.sh`
- **Windows**: double-click `install.cmd`, or run `install.cmd` in a Command Prompt in that folder. If `adb` is not installed, it offers to download Google's platform-tools for you. Windows may also need a USB driver before it can see the Nook over ADB. The Windows script has not yet been tried on a Windows PC.

It always installs the helper and the plugin, gives them their permissions, and gives KOReader the permissions it needs for the frontlight (brightness and warmth) and for its files. Then it asks, one question at a time (press Enter for the answer in capitals, as in `[Y/n]`):

| Question | Asked when | Default |
|---|---|---|
| Install KOReader? (the [exact build](#requirements) this project is tested with) | KOReader is not installed | Yes |
| Set up the [page buttons and frontlight](#page-buttons-and-frontlight)? | always | Yes |
| Install the reading fonts? ([Atkinson Hyperlegible Next](https://github.com/googlefonts/atkinson-hyperlegible-next), [Lexend](https://github.com/octaviopardo/lexend/tree/Lexend-a), [Literata](https://github.com/googlefonts/literata) and [Bitter](https://github.com/solmatas/BitterPro), all with italics) | KOReader is, or will be, installed | Yes |
| Install the dictionary? ([reader.dict](https://www.reader-dict.com) English, with etymologies; downloads about 62 MB) | KOReader is, or will be, installed, and the dictionary is not | No |
| Update it to the newest edition? | the reader.dict English dictionary is already installed | No |
| Copy the user guide to the Nook? (the [user guide](docs/user-guide.md) as an e-book, in the `NOOK` folder) | always | Yes |
| Install [KOReader Home](#optional-koreader-home-launcher)? | KOReader is, or will be, installed | No |
| Make KOReader Home the default Home app now? | you said yes to KOReader Home | No |
| Install [App Store](https://github.com/omer-faruq/appstore.koplugin)? (browse and install community KOReader plugins and patches) | it is not installed | No |
| Install [ZenFM](https://github.com/xZenLabs/zen-fm)? (manage the Nook's files from your computer's web browser) | it is not installed | No |
| Install the ZenFM companion app? / Install the ZenFM plugin? | only one of ZenFM's two parts is installed (the missing part comes from the same ZenFM release as the installed one) | No |

It then shows a summary and asks **Go ahead?** before changing anything; answer `n` to stop with nothing changed. Run without a terminal (for example from another program), it takes the defaults and never changes the default Home app.

Good to know:

- It never uninstalls anything, and never replaces a KOReader you already have.
- It never overwrites a key map (`koreader/settings/event_map.lua`) you already have, unless it is the same.
- **Reading fonts** go into `koreader/fonts/`, one folder per family; see [Reading fonts](#reading-fonts). Other fonts there are not touched, and a font folder of the same name that this script did not install is kept as it is.
- **The dictionary** is not part of this project's releases: the script always downloads the newest edition from [reader-dict.com](https://www.reader-dict.com/download/en) (the file KOReader's own **Download dictionaries** offers as "reader.dict English") and puts it in `koreader/data/dict/reader.dict English/`. If reader.dict English is already in `koreader/data/dict/` (in any folder), the script offers to update that copy instead, replacing only reader.dict's own files, so KOReader never lists it twice. It checks that the download holds only the dictionary's files; reader.dict publishes no checksums, so the download is trusted because it comes over HTTPS from reader.dict's own site.
- **App Store and ZenFM** are separate projects with their own licenses (GPL-3.0 and AGPL-3.0) and support. The script downloads the newest stable release of each from its own GitHub page (for ZenFM, its KOReader plugin and its small companion app). If one is already installed, the script leaves it alone: both can update themselves. If only one of ZenFM's two parts is on the Nook, the script offers just the missing part, from the same ZenFM release, and never replaces the part that is there. Neither publishes checksums, so the downloads are trusted because they come over HTTPS from the projects' own release pages.
- Afterwards, exit KOReader and open it again.

### Manual install

1. **Install the helper app.** Copy `nookwifi-helper-<version>.apk` to the Nook and open it with a file manager, or install it over USB:
   ```sh
   adb install nookwifi-helper-<version>.apk
   ```
2. **Install the plugin.** Unzip `nookwifi.koplugin-<version>.zip` and copy the `nookwifi.koplugin` folder into `koreader/plugins/` on the Nook's storage. Over USB:
   ```sh
   unzip nookwifi.koplugin-<version>.zip
   adb shell mkdir -p /sdcard/koreader/plugins
   adb push nookwifi.koplugin /sdcard/koreader/plugins/
   ```
3. **Allow location access (once).** Open **Nook Wi-Fi Helper** from your launcher's app list and tap **Allow location access**, then **Allow**. Android only shows Wi-Fi network names, and nearby Bluetooth remotes, to apps with location access; the helper never uses your location. Over USB instead:
   ```sh
   adb shell pm grant dev.nookwifi.helper android.permission.ACCESS_COARSE_LOCATION
   ```
   **Nook power off after sleeping** also needs "Modify system settings"; the plugin asks for it the first time you use it. Over USB instead:
   ```sh
   adb shell appops set dev.nookwifi.helper WRITE_SETTINGS allow
   ```
4. **Frontlight (if KOReader's brightness or warmth controls do nothing).** First make sure you use a KOReader nightly build (see [Requirements](#requirements)). KOReader changes the light through Android's system settings, so it also needs **Modify system settings**: in Android Settings → Apps → KOReader → Advanced → Modify system settings, turn it on. Over USB instead:
   ```sh
   adb shell appops set org.koreader.launcher WRITE_SETTINGS allow
   ```
5. **Page buttons and frontlight (optional, recommended).** Copy `event_map.lua` to `koreader/settings/` (if you already have an `event_map.lua` there, add its four lines to yours instead), and `2-nook-frontlight-widget.lua` to `koreader/patches/`. Over USB:
   ```sh
   adb shell mkdir -p /sdcard/koreader/patches /sdcard/koreader/settings
   adb push 2-nook-frontlight-widget.lua /sdcard/koreader/patches/
   adb push event_map.lua /sdcard/koreader/settings/
   ```
6. **Reading fonts (optional).** Unzip `fonts.zip` and copy its four folders into `koreader/fonts/`. Over USB:
   ```sh
   unzip fonts.zip -d fonts
   adb shell mkdir -p /sdcard/koreader/fonts
   adb push fonts/AtkinsonHyperlegibleNext fonts/Lexend fonts/Literata fonts/Bitter /sdcard/koreader/fonts/
   ```
7. **User guide (optional).** Copy `KOReader-first-Nook-Guide.epub` into the Nook's `NOOK` folder. Over USB:
   ```sh
   adb push KOReader-first-Nook-Guide.epub /sdcard/NOOK/
   ```
8. **Dictionary (optional).** Download `dict-en-en.zip` (English, with etymologies) from [reader-dict.com](https://www.reader-dict.com/download/en), unzip it, and copy its files into a folder in `koreader/data/dict/`. Over USB:
   ```sh
   unzip dict-en-en.zip -d dict
   adb shell mkdir -p "'/sdcard/koreader/data/dict/reader.dict English'"
   adb push dict/* "/sdcard/koreader/data/dict/reader.dict English/"
   ```
   Or download it on the Nook itself, from KOReader's **Download dictionaries** (see [Dictionary](#dictionary)).
9. **Exit KOReader and open it again.** On Android, KOReader has no Restart option, and it only loads plugins, patches and fonts when it starts.

## Use

Everything is under **Settings → Network**.

- **Wi-Fi connection** is KOReader's own toggle. It now turns Wi-Fi on and off directly instead of opening Android settings. Gestures such as **Toggle Wi-Fi** and the **Action when Wi-Fi is off → turn on** setting, which sync, OPDS and news downloads use, also work without leaving KOReader.
- **Nook Wi-Fi** opens the plugin's menu:
  - **Status**: tap it for the network name, signal, IP address and link speed.
  - **Wi-Fi**: on/off. It reports success only once Wi-Fi has actually turned on and connected, or turned off.
  - **Reconnect**: reconnects to the best saved network, turning Wi-Fi on first if needed.
  - **Scan for networks…**: lists nearby networks. Tap one to join it:
    - saved networks connect straight away
    - open networks join with no password
    - WPA/WPA2 networks ask for a password
  - **Saved networks**: switch to another saved network.
  - **Turn Wi-Fi off when unused**: never (the default), or after 5, 10, 20, 30 or 60 minutes. KOReader leaves Wi-Fi on after syncing, OPDS and the like; this turns it off once the Nook has sent almost nothing over it for that long (background traffic alone does not keep it on). With **Action when Wi-Fi is off → turn on**, KOReader turns it back on when something needs it. A connection that stays open without sending anything (for example a file-transfer page left open on a computer) counts as unused too. The Nook also turns Wi-Fi off while it sleeps.
  - **Open Android Wi-Fi settings**: the stock settings screen, for anything the plugin cannot do.
  - **Helper info**: shows the helper and plugin versions.

If a new network's password is wrong, the plugin says so and removes the network again, so you can simply try again.

### Bluetooth page turners

**Nook Bluetooth**, also under **Settings → Network**, is for page-turner remotes (KOReader sees them as a keyboard). Headphones and audio are not supported.

- **Status**: on or off, and which remote is connected. Tap it to refresh.
- **Bluetooth**: on/off.
- **On while reading**: turns Bluetooth on when you open a book, and off when you close it (after 5 seconds, so opening the next book does not switch it off) or when the Nook goes to sleep. When the Nook wakes up with a book open, Bluetooth comes back on.
- **Paired remotes**: lists your paired remotes. Hold one to forget it.
- **Pair a new remote…**: put the remote in pairing mode first, then choose it from the list. Likely remotes are listed first.
- **Open Android Bluetooth settings**: the stock Android screen (not the Nook's own, which cannot pair remotes).
- The **Toggle Bluetooth** action can be assigned to a gesture or a key.

After Bluetooth turns on, a remote usually reconnects only when you **press one of its buttons**; that first press may not turn a page. For a minute after you turn Bluetooth on, the plugin tells you when a remote connects.

### Nook power off after sleeping

**Settings → Device → Nook power off after sleeping** sets how long the Nook may sleep before it powers itself off: never (the Nook's default), 1 hour, 6 hours, 1 day, 3 days or 1 week. Powering off saves battery when the Nook is not used for a while; turning it on again takes a long press of the power button and a full start-up.

When the Nook powers itself off, **its screen keeps showing the sleep picture**, so it looks as if it were still asleep. Hold the power button for about 4 seconds to start it again. The Nook's own timer cannot wake a sleeping Nook, so the plugin asks the Nook's software to wake it when the time is up; this only happens if the Nook went to sleep while KOReader was open, and Android may do it a little late (usually within an hour). If the Nook went to sleep in another app, it powers off the next time you wake it instead.

The first time you choose a value, the plugin asks you to allow **Nook Wi-Fi Helper** to modify system settings and opens Android's screen for it: turn the switch on, go back to KOReader, and choose again.

For the screen timeout (how long until the Nook sleeps), use KOReader's own **Settings → Screen → Screen timeout**.

### Page buttons and frontlight

Two small KOReader files; the install script offers to set them up. KOReader reads them when it starts.

- **`event_map.lua`** (in `koreader/settings/`): KOReader's custom key map. It makes the Nook's four **page buttons** turn pages: the upper buttons on both sides go forward, the lower ones back. Bluetooth page turners need no key map.
- **`2-nook-frontlight-widget.lua`** (a patch in `koreader/patches/`): KOReader's own frontlight sliders (brightness and warmth, as on Kindle and Kobo) instead of Android's light dialog. It needs a KOReader nightly build and the "Modify system settings" permission for KOReader (see [Requirements](#requirements); the install script grants it).

  The patch also fixes how KOReader drives the Nook's light:
  - **All three models (GlowLight 4, 4e and 4 Plus):** raising the brightness in KOReader turns the light back on after holding Home turned it off, and holding Home again then brings it back at KOReader's level. Dragging the brightness slider responds faster, and the light ends where you lift your finger.
  - **GlowLight 4 and 4e** (KOReader treats them like a Tolino reader): the brightness slider now covers the whole range (before, the top 60% did nothing), and the light comes back after the Nook wakes from sleep (before, it stayed off if brightness was set above about 40%). The patch also sets the Nook's own warm light to **Manual** each time KOReader starts and keeps it at KOReader's warmth. In the Nook's **Auto** mode ("color shift throughout the day"), the Nook changed the warmth at its own times, for example in the early morning, and could turn the warm light off in the middle of a page while KOReader still showed its own warmth. KOReader's own automatic warmth (Settings → Screen → Auto warmth and night mode) still works. If you switch the Nook's warm light back to Auto in its own settings, KOReader sets it to Manual again the next time it starts.

To remove them, delete `event_map.lua` from `koreader/settings/` and the patch from `koreader/patches/`, then restart KOReader.

### Reading fonts

Four free font families, installed by the install script (it asks first; the answer defaults to yes). Each comes in several weights with matching italics, so italic text in a book uses a real italic instead of a slanted copy of the upright. Atkinson Hyperlegible Next, Literata and Bitter are *variable* fonts: one file holds every weight in its range, and KOReader uses exactly the weight a book asks for. Variable fonts need KOReader v2026.07.1 or later (the build the install script provides qualifies); older versions show only one weight.

| Font | In KOReader's menu | Style | Weights | Italics |
|---|---|---|---|---|
| [Atkinson Hyperlegible Next](https://github.com/googlefonts/atkinson-hyperlegible-next) | Atkinson Hyperlegible Next | Sans serif from the Braille Institute, with letters designed to be hard to confuse (for example I, l and 1) | ExtraLight to ExtraBold (variable, 200–800) | Yes |
| [Lexend](https://github.com/octaviopardo/lexend/tree/Lexend-a) | **Lexend-aalt** | Sans serif designed to make reading easier; this is its version with a single-storey "a" (written like a handwritten a) | Thin to Black (9) | Yes (added by this project; see below) |
| [Literata](https://github.com/googlefonts/literata) | Literata | Serif made for reading books on screens (the typeface of Google Play Books) | ExtraLight to Black (variable, 200–900) | Yes |
| [Bitter](https://github.com/solmatas/BitterPro) | Bitter | Slab serif designed for reading on screens | Thin to Black (variable, 100–900) | Yes |

**To use one:** open a book, tap the top of the screen to open the menu, choose the second tab (typesetting), then **Font**, and pick the font. To make it the default for new books, hold the font's name and choose to use it as the **default font (★)**. **Font Weight**, in the bottom menu (tap the bottom of the screen, contrast tab), makes text bolder or lighter, using a font's real weights where it has them.

**Where they are:** `koreader/fonts/AtkinsonHyperlegibleNext`, `Lexend`, `Literata` and `Bitter` on the Nook's storage, each folder with its license (`OFL.txt`) and a note on where the files came from (`SOURCE.txt`). KOReader reads fonts only when it starts, so exit KOReader and open it again after adding or removing fonts.

**What this project changed:**

- **Atkinson Hyperlegible Next**, **Literata** and **Bitter**: nothing; the files are the official variable fonts. Literata's also covers its versions tuned for very small or very large text (its "optical size"); KOReader uses the standard one unless a book asks otherwise. Bitter's small-caps family (Bitter SC) is not included.
- **Lexend**: the official Lexend has no italic. This is Octavio Pardo's alternate-"a" version, whose slanted fonts were not marked as italic, so KOReader showed them as extra upright fonts. This project marks them as Lexend's italics (only their names and style settings change; the letter shapes are untouched). KOReader lists the family as **Lexend-aalt**, the name the fork gives it.

**Your own fonts** can go in `koreader/fonts/` too. The install script never touches other fonts there, and it keeps a folder with one of these four names if this project did not install it. The uninstall script asks before removing the reading fonts and removes only the folders this project installed.

### Dictionary

The [reader.dict](https://www.reader-dict.com) English dictionary, made from Wiktionary: about 1.5 million entries, with word histories (etymologies). The install script offers it (the answer defaults to no) and downloads it from reader.dict's website; it is not included in this project's releases.

**To look up a word:** in a book, hold your finger on the word. KOReader shows its definitions in a pop-up. Dictionary settings are in the top menu's search tab (the magnifying glass) → **Settings** → **Dictionary settings**.

**Updates:** reader.dict publishes a new edition about once a month. Run the install script again and answer yes to **Update it to the newest edition?**, or, with Wi-Fi on, use KOReader's own **Dictionary settings** → **Download dictionaries** → English → **reader.dict English**, which gets the same file.

**Where it is:** `koreader/data/dict/reader.dict English/` on the Nook's storage (or the folder an earlier copy was already in). The dictionary's text comes from [Wiktionary](https://www.wiktionary.org) and is under the [Creative Commons Attribution-ShareAlike 4.0](https://creativecommons.org/licenses/by-sa/4.0/) license.

### Open Nook home

**Tools → Open Nook home** opens the stock Nook home screen (your library, the B&N store and the Nook's own settings) without changing your default Home app. Press **Home** to come back: with the optional KOReader Home launcher that returns to KOReader; otherwise it goes to your default launcher. The **Open Nook home** action can also be assigned to a gesture or a key.

## Limitations

- **Supported security:** open networks and WPA/WPA2 Personal. WPA2/WPA3 mixed networks join as WPA2. **Not supported:** WPA3-only, Enterprise (802.1X), WEP, and hidden networks. Use Android Wi-Fi settings for those.
- **Changing a saved password:** the plugin cannot change the password of a network that is already saved, because the Nook's firmware does not allow it. If a saved network's password stops working, the plugin offers to open Android Wi-Fi settings: forget the network there, then join it again from **Scan for networks…**.
- **Removing saved networks:** the plugin cannot remove networks that were saved by the Nook or in Android settings. Use Android Wi-Fi settings.
- **Nook power off after sleeping:** this is a hidden setting of the Nook's firmware. It has been tested on the Nook GlowLight 4 Plus (firmware 8.1.7) and GlowLight 4 (firmware 8.1.6); other firmware may ignore it or refuse the change. On its own the firmware's timer cannot wake a sleeping Nook; the plugin wakes it through the Nook's own software (`com.nook.partner`), which a firmware update could change.
- **Bluetooth:** tested with an 8BitDo Micro, which pairs without a PIN. A remote that needs a PIN shows Android's own pairing dialog. If pairing or forgetting does not work for your remote, use **Open Android Bluetooth settings**.
- **After a KOReader update:** the plugin adjusts KOReader's internal Wi-Fi handling. If **Settings → Network → Wi-Fi connection** opens Android settings again after updating KOReader, the update changed that code. The **Nook Wi-Fi** menu still works; please report the problem.

## Privacy

- **Passwords:** a Wi-Fi password goes from KOReader straight to Android. The helper never logs or stores it, or sends it anywhere. The plugin does not save it in KOReader's settings.
- **Debug logging:** KOReader's on-screen keyboard writes every key press to the system log when debug logging is on. The password dialog switches debug logging off while it is open and restores it afterwards.
- **Who can use the helper:** the helper only accepts requests from KOReader. Anything running inside KOReader can use it, including other plugins and patches you install, so it can control Wi-Fi and Bluetooth, pair Bluetooth devices, open the Nook home screen, set when the Nook powers off (only to one of the menu's choices), and read nearby network and device names (which can reveal roughly where you are). Only install KOReader plugins you trust.

## Update

Install the new helper APK over the old one, and replace the `nookwifi.koplugin` folder with the new one. Then exit KOReader and open it again. Your location permission is kept.

Running the install script again also updates the reading fonts: it replaces the four font folders it installed (and only those). It also offers to update the dictionary to reader.dict's newest edition.

Always update the helper and the plugin together; **Helper info** shows both versions so you can check. If the two cannot work together, the plugin says to update both, or that the helper is out of date.

## Remove

### Uninstall script

The release folder has an uninstall script that works like the installer: connect the Nook by USB (with USB debugging on), then run `sh uninstall.sh` on a Mac or Linux, or double-click `uninstall.cmd` on Windows. It looks at what is on the Nook and asks before removing anything:

| Question | Asked when | Default |
|---|---|---|
| Remove KOReader and its folder? (removes everything below too) | KOReader or its `koreader` folder is there | No |
| Remove Nook Wi-Fi? (the helper app and its KOReader plugin) | either is installed, and KOReader stays | Yes |
| Remove KOReader Home? | the launcher or its patch is installed, and KOReader stays | Yes |
| Which Home app should take its place? (a numbered list; the Nook's own home screen first) | KOReader Home is the default Home app | 1 |
| Remove the page-button and frontlight setup? | it is installed, and KOReader stays | No |
| Remove the reading fonts? | they are installed, and KOReader stays | No |
| Go ahead? (after a summary) | always | No |

It switches the default Home app before removing KOReader Home, so Home never points at a removed app. It removes the key map (`koreader/settings/event_map.lua`) only if it is the one this project installed; your own is kept.

**Removing KOReader** also deletes the `koreader` folder: KOReader's settings, reading statistics, dictionaries, your own key map, and its plugins (including App Store and ZenFM; the ZenFM companion app is uninstalled too). Before that, your own files inside the `koreader` folder (everything except KOReader's own folders, settings and logs: books of any format, and anything else you put there) are moved to the `NOOK` folder, keeping their subfolders, each book with its `.sdr` folder (highlights, notes and reading position); a name that is already taken gets " (2)". If the script cannot list the folder completely, or a move fails, it stops before removing anything. Books outside the `koreader` folder stay where they are. Highlights that KOReader keeps inside its own folder (if you changed **Book metadata location** away from the default) are deleted with it.

If you keep KOReader, exit it and open it again afterwards.

### By hand

1. Delete the `koreader/plugins/nookwifi.koplugin` folder.
2. Uninstall **Nook Wi-Fi Helper** in Android Settings → Apps, or over USB with `adb uninstall dev.nookwifi.helper`.
3. Exit KOReader and open it again. KOReader's Wi-Fi items go back to opening Android settings.

To remove the reading fonts by hand, delete the `AtkinsonHyperlegibleNext`, `Lexend`, `Literata` and `Bitter` folders from `koreader/fonts/`, then exit KOReader and open it again. Books that used them go back to KOReader's default font.

The uninstall script leaves the dictionary alone unless you remove KOReader (its folder holds it). To remove it by hand, delete its folder from `koreader/data/dict/` (`reader.dict English`, or the folder it was in), or use KOReader's **Dictionary settings**.

Networks you joined, and remotes you paired, stay saved in Android. If you set **Nook power off after sleeping**, uninstalling the helper turns it back to never (Android removes the setting, and the Nook treats a missing setting as never).

## Troubleshooting

| You see | What to do |
|---|---|
| No **Nook Wi-Fi** item under Settings → Network | Check the folder is `koreader/plugins/nookwifi.koplugin` (not nested inside another folder). Then exit KOReader and open it again. |
| "Nook Wi-Fi Helper is not installed." | Install the helper APK. |
| Network names show as "(name hidden)", or scanning asks for permission | Do install step 3 (allow location access). |
| "…different versions. Update both." | Install the helper and plugin from the same release. |
| Wi-Fi turns off by itself | **Nook Wi-Fi → Turn Wi-Fi off when unused** is set; choose **Never** to keep it on. The Nook also turns Wi-Fi off while it sleeps. |
| "Wrong password for …" on a saved network | Forget the network in Android Wi-Fi settings, then join it again from **Scan for networks…**. |
| "allow Nook Wi-Fi Helper to modify system settings" | Tap **Open**, turn the switch on, go back to KOReader, and choose again. Or over USB: `adb shell appops set dev.nookwifi.helper WRITE_SETTINGS allow`. |
| "Could not connect to X. Connected to Y instead." | Android could not reach X (out of range or rejected) and went back to another saved network. |
| A reading font is not in KOReader's font menu | Exit KOReader and open it again (it reads fonts only at start-up). Check that the font's folder is directly in `koreader/fonts/` (for example `koreader/fonts/Literata/Literata-Regular.ttf`). Lexend is listed as **Lexend-aalt**. |
| The install script says "Kept your own koreader/fonts/…" | A folder with that font's name was already there and was not installed by this project, so it was left alone. To use this release's copy, delete that folder and run the script again. |

## Optional: KOReader Home launcher

**Requires KOReader** (`org.koreader.launcher`) to be installed. It is meant only for Nooks that use KOReader. If KOReader is ever missing (for example mid-update), Home shows the recovery screen instead of opening it.

**KOReader Home** is a separate app (`dev.nookkoreader.launcher`), independent of
the Wi-Fi helper and plugin. When selected as the default Home app, it opens
KOReader whenever Home is invoked. It requests no permissions and uses no
network access. It has been tested as the default launcher on a GlowLight 4 Plus (and used on a GlowLight 4):
Home, the recovery screen, recovering from a KOReader crash, rebooting, and **Restart
KOReader** with the patch.

Install `koreader-home-<version>.apk` from `dist/`, and copy
`2-koreader-home.lua` from `dist/` to `koreader/patches/` on the Nook (create the
`patches` folder if it does not exist). Or use:

```sh
make install-launcher
```

The patch turns KOReader's **Exit** into **Restart KOReader**: it returns to Home,
so KOReader reopens. Without it, Android shows whatever app happens to be open
behind KOReader (for example a launcher you opened from the recovery screen). It
does nothing unless KOReader Home is the default Home app; then the menu item keeps
its usual name, **Exit**, and works as before. KOReader loads patches at startup, so
exit and reopen KOReader once after copying it.

Installing does not select KOReader Home as your default. Android may clear the
previous Home preference when a new Home app is installed; if prompted, pick the
launcher you were using before. Keep at least one other launcher installed (for
example the Nook's own launcher or Olauncher) as a way back.

Open **KOReader Home** from your other launcher to reach its recovery screen. It offers:

- **Open KOReader and resume Home**: enables automatic opening again and opens KOReader
  through Home.
- **Open another launcher**: opens any other installed launcher (if there are several,
  you pick one) without changing the default Home app.
- **Choose default Home app**: opens Android's default-app settings (on this Nook,
  select **Home app** on that screen). This is where you can switch back to your
  other launcher permanently.
- **Android Settings** and **All apps**.

Once KOReader Home is the default, press **Home 3 times, about 2 seconds apart**,
to open recovery. Touch the button for about a second each time: the Home button is
capacitive, and a very quick tap may not register at all. Quick repeated taps do
not work either: the button only registers again 1–2 seconds after each press, so
fast taps count as one. Any three Home
presses within 30 seconds open recovery, which also protects against a KOReader
that keeps closing: the third return opens recovery instead of KOReader. With the
patch installed, **Restart KOReader** counts as a Home press too, so using it 3 times
within 30 seconds also opens recovery. Recovery
stays active across process restarts and reboots until you choose **Open KOReader
and resume Home**. KOReader missing or unable to open also leads to recovery.
Opening the app icon always goes directly to recovery.

To open recovery over USB:

```sh
adb shell am start -n dev.nookkoreader.launcher/.RecoveryActivity
```

To switch the default back to another launcher over USB, list the Home apps and set
one (for example Olauncher, or the Nook's own launcher), or run the uninstall script, which asks:

```sh
adb shell cmd package query-activities --brief -a android.intent.action.MAIN -c android.intent.category.HOME
adb shell cmd package set-home-activity app.olauncher/.MainActivity
# Use a component exactly as the first command lists it. The Nook's own launcher is
# listed as com.nook.partner/.FacadeLauncherActivity; setting it as the default was
# tested on a GlowLight 4, where Home then opens the Nook's home screen.
adb shell input keyevent KEYCODE_HOME
```

To remove only the launcher, first switch the default to another launcher, then run:

```sh
adb uninstall dev.nookkoreader.launcher
adb shell rm /sdcard/koreader/patches/2-koreader-home.lua
```

The patch is harmless if left behind: it does nothing unless KOReader Home is the default.

Updates use `adb install -r koreader-home-<version>.apk`; the signing key must
match. The launcher's version is independent of the Wi-Fi helper/plugin version.
`make build-launcher` builds a debug APK; `make check-launcher` runs its lint and
unit tests; `make release-launcher` signs it using the existing release key.
`make dist` includes the launcher APK and its checksum alongside the Wi-Fi files.

## Building from source

On macOS with Homebrew you need JDK 21, the Android command-line tools (SDK platforms 27 and 35), LuaJIT, and luacheck. `AGENTS.md` lists the exact setup, the verified device behavior, and the design.

```sh
make check     # Android lint, luacheck, offline plugin tests
make install   # debug build of the helper + plugin, onto a USB-connected Nook
make guide     # the user guide as an EPUB in build/ (needs pandoc)
make dist      # signed release APKs, plugin zip, fonts, guide, scripts, and SHA256SUMS in dist/
```

`make dist` needs `helper/keystore.properties`, which points at the release signing key. Neither the key nor that file is committed to the repository. It packs the fonts in `third_party/fonts/` into `fonts.zip` as they are; rebuilding the Lexend italics from upstream needs [fontTools](https://github.com/fonttools/fonttools) (`pip install fonttools`) and `scripts/make-lexend-italics.py` (its header says how to run it).

## License

Copyright © 2026 Andy Pastuszak.

Not affiliated with or endorsed by Barnes & Noble or the KOReader project. NOOK and GlowLight are trademarks of Barnes & Noble.

Nook Wi-Fi (the helper app and the KOReader plugin) is free software: you can redistribute it and/or modify it under the terms of the GNU Affero General Public License as published by the Free Software Foundation, version 3 or (at your option) any later version. That is the same license KOReader uses. It is distributed WITHOUT ANY WARRANTY; see [LICENSE](LICENSE) for the full text.

**KOReader** (`koreader-android-arm-<version>.apk` in the releases) is a separate program by the KOReader developers, also under the GNU AGPL v3.0, included unchanged so the install script can install a tested build. Its source code for the included build is KOReader commit [`b44e9b7`](https://github.com/koreader/koreader/tree/b44e9b7); see [third_party/koreader/README.md](third_party/koreader/README.md).

The **reader.dict dictionary** is not included in this project or its releases: the install script downloads it from [reader-dict.com](https://www.reader-dict.com) onto your Nook. reader.dict is made from [Wiktionary](https://www.wiktionary.org) data, under the [Creative Commons Attribution-ShareAlike 4.0](https://creativecommons.org/licenses/by-sa/4.0/) license; "reader.dict" is its maker's trademark. This project offers it with its maker's permission, but is not otherwise connected with reader.dict.

The **reading fonts** are included in `fonts.zip` in the releases and in [third_party/fonts/](third_party/fonts/). They are separate works under the [SIL Open Font License 1.1](https://openfontlicense.org), not the AGPL: you may use, share and modify them, but not sell them on their own, and a modified version may not use the font's Reserved Font Name. Each font's folder holds its `OFL.txt` and a `SOURCE.txt` naming the exact upstream commit and any changes.

| Font | Copyright | Reserved Font Name | Source | Changes |
|---|---|---|---|---|
| Atkinson Hyperlegible Next | 2020-2024 The Atkinson Hyperlegible Next Project Authors | none | [googlefonts/atkinson-hyperlegible-next](https://github.com/googlefonts/atkinson-hyperlegible-next) `7925f50` | none |
| Lexend (alternate "a") | 2018 The Lexend Project Authors | "RevReading Lexend" (not used) | [octaviopardo/lexend](https://github.com/octaviopardo/lexend/tree/Lexend-a), branch `Lexend-a`, `26500c8` | Uprights none. Italics: the fork's slanted fonts with italic names and style flags, by [scripts/make-lexend-italics.py](scripts/make-lexend-italics.py); outlines unchanged |
| Literata | 2017 The Literata Project Authors | none | [googlefonts/literata](https://github.com/googlefonts/literata) `0c2761b` | none |
| Bitter | 2011 The Bitter Project Authors | "Bitter Pro" (not used; the fonts are named "Bitter", as upstream's are) | [solmatas/BitterPro](https://github.com/solmatas/BitterPro) `de749c6`, version 3.021 | none (Bitter SC not included) |
