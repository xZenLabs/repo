# v1.7.0 · 2026-12-24

KOReader-first Nook **1.7.0**: Nook Wi-Fi helper and plugin **1.7.0**, with the optional KOReader Home launcher **0.1.6** (unchanged). For the Nook GlowLight 4 Plus and GlowLight 4 (Android 8.1), no root needed.

## New since 1.6.0

**The power-off timer now works on battery** (#3). The Nook's software lets only Barnes & Noble's own apps wake a sleeping Nook, so its "power off after sleeping" countdown waited until the next time you woke the Nook. At that point it could get stuck on the "powered off" screen until you power-cycled it. When the Nook falls asleep in KOReader, Nook Wi-Fi now asks the Nook's own software to wake it just after the time you chose, so it powers off on schedule.
- It may power off a little later than the time you chose, usually within an hour.
- It works only if the Nook fell asleep while KOReader was open. Otherwise it powers off the next time you wake it.
- After an automatic power-off, **the screen keeps showing the sleep picture**, so the Nook looks asleep. To start it, hold the power button for about 4 seconds.

**GlowLight 4 and 4e: the warm light no longer changes by itself** (#4). The Nook's own warm-light setting in **Auto** ("color shift throughout the day") changed the warmth at its own times and on every wake-up, behind KOReader's back. It could turn the warm light off in the middle of a page while KOReader still showed its own warmth. The frontlight patch now sets the Nook's warm light to **Manual** each time KOReader starts and keeps it at KOReader's warmth. For warmth that follows the time of day, use KOReader's own **Settings → Screen → Auto warmth and night mode**. The GlowLight 4 Plus is not affected.

The user guide covers both changes.

Tested on a GlowLight 4 (overnight on battery: it powered off about 6½ hours after falling asleep with the 6-hour timer) and a GlowLight 4 Plus. Not tested on a GlowLight 4e. Thanks to the Reddit users who reported both problems.

## Install

Download all the files into one folder. Connect the Nook by USB with USB debugging turned on (the README shows how), then run `sh install.sh` on a Mac or Linux, or double-click `install.cmd` on Windows. Answer the questions, check the summary, and answer **Go ahead?** Then exit KOReader and open it again (or press Home, if you made KOReader Home the default).

Frontlight brightness and warmth need the KOReader nightly build (included). The variable fonts need KOReader v2026.07.1 or later; the included build qualifies.

**Windows:** `install.cmd` and `uninstall.cmd` have been tested only under PowerShell on a Mac, not yet on a Windows PC. Windows may also need a USB driver before it can see the Nook.

## Update from 1.6.0

Run the installer again. Answer yes to the page-button and frontlight setup, so the frontlight patch is updated, and to the user guide. It updates the helper and the plugin, keeps the helper's permissions, and leaves your KOReader, key map and other settings alone. Then exit KOReader and open it again (or use **Restart KOReader**).

## Files

| File | What it is |
|---|---|
| `install.sh`, `install.cmd` + `install.ps1` | installer for macOS/Linux and Windows |
| `uninstall.sh`, `uninstall.cmd` + `uninstall.ps1` | uninstaller for macOS/Linux and Windows |
| `nookwifi-helper-1.7.0.apk` | Nook Wi-Fi Helper (signed) |
| `nookwifi.koplugin-1.7.0.zip` | the KOReader plugin |
| `koreader-home-0.1.6.apk` | optional KOReader Home launcher (signed) |
| `2-koreader-home.lua` | KOReader patch for the launcher (Exit → Restart KOReader) |
| `event_map.lua`, `2-nook-frontlight-widget.lua` | page buttons and frontlight setup |
| `fonts.zip` | the four reading fonts, each with its license |
| `KOReader-first-Nook-Guide.epub` | the user guide, to read on the Nook |
| `koreader-android-arm-v2026.07.2-217-gb44e9b7.apk` | KOReader, unchanged ([source: commit b44e9b7](https://github.com/koreader/koreader/tree/b44e9b7)) |
| `SHA256SUMS` | checksums for all of the above |

## Licenses

Nook Wi-Fi, KOReader Home, the scripts and the user guide are under the GNU AGPL v3.0 or later, as is KOReader. The fonts are under the SIL Open Font License 1.1; see each font's `OFL.txt` and `SOURCE.txt` in `fonts.zip`. App Store (GPL-3.0), ZenFM (AGPL-3.0) and the reader.dict dictionary (Wiktionary data, CC BY-SA 4.0) are not included; the installer downloads them from their own projects if you ask for them. "reader.dict" is its maker's trademark.

# v1.6.0 · 2026-12-01

KOReader-first Nook **1.6.0**: Nook Wi-Fi helper and plugin **1.6.0**, with the optional KOReader Home launcher **0.1.6** (unchanged). For the Nook GlowLight 4 Plus and GlowLight 4 (Android 8.1), no root needed.

## New since 1.5.0

**Frontlight fixes in KOReader** (in `2-nook-frontlight-widget.lua`, the page-button and frontlight setup):

- **GlowLight 4 and 4e:** KOReader treats these Nooks like a Tolino reader and used the wrong brightness range. The top 60% of the brightness slider did nothing, and if brightness was set above about 40%, **the light stayed off when the Nook woke from sleep**. The slider now covers the whole range, and the light comes back after sleep. Dragging the slider is also much faster: KOReader no longer runs a Tolino-only routine on every step.
- **All three models (GlowLight 4, 4e and 4 Plus):** if you turned the light off by holding Home, raising the brightness in KOReader now turns it back on. Holding Home again brings the light back at KOReader's level, not an older one.
- **All three models:** dragging the brightness slider responds faster, and the light ends where you lift your finger.

Tested on a GlowLight 4 and a GlowLight 4 Plus. Not tested on a GlowLight 4e. Thanks to the GlowLight 4 owner who reported the problem.

## Install

Download all the files into one folder. Connect the Nook by USB with USB debugging turned on (the README shows how), then run `sh install.sh` on a Mac or Linux, or double-click `install.cmd` on Windows. Answer the questions, check the summary, and answer **Go ahead?** Then exit KOReader and open it again (or press Home, if you made KOReader Home the default).

Frontlight brightness and warmth need the KOReader nightly build (included). The variable fonts need KOReader v2026.07.1 or later; the included build qualifies.

**Windows:** `install.cmd` and `uninstall.cmd` have been tested only under PowerShell on a Mac, not yet on a Windows PC. Windows may also need a USB driver before it can see the Nook.

## Update from 1.5.0

Run the installer again and answer yes to the page-button and frontlight setup: it updates the frontlight patch, the helper and the plugin, keeps the helper's permissions, and leaves your KOReader, key map and other settings alone. Then exit KOReader and open it again (or use **Restart KOReader**).

If you added other frontlight patches for the GlowLight 4 (for example `1-nook-gl4-frontlight.lua`), remove them from `koreader/patches/` first: this release fixes the same problems, and the two would conflict.

## Files

| File | What it is |
|---|---|
| `install.sh`, `install.cmd` + `install.ps1` | installer for macOS/Linux and Windows |
| `uninstall.sh`, `uninstall.cmd` + `uninstall.ps1` | uninstaller for macOS/Linux and Windows |
| `nookwifi-helper-1.6.0.apk` | Nook Wi-Fi Helper (signed) |
| `nookwifi.koplugin-1.6.0.zip` | the KOReader plugin |
| `koreader-home-0.1.6.apk` | optional KOReader Home launcher (signed) |
| `2-koreader-home.lua` | KOReader patch for the launcher (Exit → Restart KOReader) |
| `event_map.lua`, `2-nook-frontlight-widget.lua` | page buttons and frontlight setup |
| `fonts.zip` | the four reading fonts, each with its license |
| `KOReader-first-Nook-Guide.epub` | the user guide, to read on the Nook |
| `koreader-android-arm-v2026.07.2-217-gb44e9b7.apk` | KOReader, unchanged ([source: commit b44e9b7](https://github.com/koreader/koreader/tree/b44e9b7)) |
| `SHA256SUMS` | checksums for all of the above |

## Licenses

Nook Wi-Fi, KOReader Home, the scripts and the user guide are under the GNU AGPL v3.0 or later, as is KOReader. The fonts are under the SIL Open Font License 1.1; see each font's `OFL.txt` and `SOURCE.txt` in `fonts.zip`. App Store (GPL-3.0), ZenFM (AGPL-3.0) and the reader.dict dictionary (Wiktionary data, CC BY-SA 4.0) are not included; the installer downloads them from their own projects if you ask for them. "reader.dict" is its maker's trademark.

# v1.5.0 · 2026-11-13

KOReader-first Nook **1.5.0**: Nook Wi-Fi helper and plugin **1.5.0**, with the optional KOReader Home launcher **0.1.6** (unchanged). For the Nook GlowLight 4 Plus and GlowLight 4 (Android 8.1), no root needed.

## New since 1.4.0

- **English dictionary (optional).** The installers can now install [reader.dict](https://www.reader-dict.com) English, a dictionary made from Wiktionary with word histories (etymologies), for looking up words in KOReader. It is downloaded from reader.dict's website when you install (about 62 MB) and is not included in this release. If you already have it, the installer offers to update it to the newest edition instead, so KOReader never lists it twice. The question defaults to no. Offered with the permission of reader.dict's maker; thank you!

## Install

Download all the files into one folder. Connect the Nook by USB with USB debugging turned on (the README shows how), then run `sh install.sh` on a Mac or Linux, or double-click `install.cmd` on Windows. Answer the questions, check the summary, and answer **Go ahead?** Then exit KOReader and open it again (or press Home, if you made KOReader Home the default).

Frontlight brightness and warmth need the KOReader nightly build (included). The variable fonts need KOReader v2026.07.1 or later; the included build qualifies.

**Windows:** `install.cmd` and `uninstall.cmd` have been tested only under PowerShell on a Mac, not yet on a Windows PC. Windows may also need a USB driver before it can see the Nook.

## Update from 1.4.0

Run the installer again: it updates the helper and plugin and keeps the helper's permissions, offers the dictionary, and leaves your KOReader, key map and other settings alone. Then exit KOReader and open it again.

## Files

| File | What it is |
|---|---|
| `install.sh`, `install.cmd` + `install.ps1` | installer for macOS/Linux and Windows |
| `uninstall.sh`, `uninstall.cmd` + `uninstall.ps1` | uninstaller for macOS/Linux and Windows |
| `nookwifi-helper-1.5.0.apk` | Nook Wi-Fi Helper (signed) |
| `nookwifi.koplugin-1.5.0.zip` | the KOReader plugin |
| `koreader-home-0.1.6.apk` | optional KOReader Home launcher (signed) |
| `2-koreader-home.lua` | KOReader patch for the launcher (Exit → Restart KOReader) |
| `event_map.lua`, `2-nook-frontlight-widget.lua` | page buttons and frontlight setup |
| `fonts.zip` | the four reading fonts, each with its license |
| `KOReader-first-Nook-Guide.epub` | the user guide, to read on the Nook |
| `koreader-android-arm-v2026.07.2-217-gb44e9b7.apk` | KOReader, unchanged ([source: commit b44e9b7](https://github.com/koreader/koreader/tree/b44e9b7)) |
| `SHA256SUMS` | checksums for all of the above |

## Licenses

Nook Wi-Fi, KOReader Home, the scripts and the user guide are under the GNU AGPL v3.0 or later, as is KOReader. The fonts are under the SIL Open Font License 1.1; see each font's `OFL.txt` and `SOURCE.txt` in `fonts.zip`. App Store (GPL-3.0), ZenFM (AGPL-3.0) and the reader.dict dictionary (Wiktionary data, CC BY-SA 4.0) are not included; the installer downloads them from their own projects if you ask for them. "reader.dict" is its maker's trademark.

# v1.4.0 · 2026-11-13

KOReader-first Nook **1.4.0**: Nook Wi-Fi helper and plugin **1.4.0**, with the optional KOReader Home launcher **0.1.6** (unchanged). For the Nook GlowLight 4 Plus and GlowLight 4 (Android 8.1), no root needed.

## New since 1.3.0

- **GlowLight 4 support.** Everything has now been tested on the GlowLight 4 (firmware 8.1.6.103) as well as the GlowLight 4 Plus (firmware 8.1.7.120), and the installers no longer warn on it. They also say which Nook they found. Other models, such as the GlowLight 4e, still get a warning first.
- **Variable reading fonts.** Atkinson Hyperlegible Next, Bitter and Literata are now the official variable fonts from their projects, unchanged. Each family is two files (upright and italic) instead of 14–18, so any weight a book asks for is available, and `fonts.zip` shrinks from 5.5 MB to 2.4 MB. Real italics, bold and **Font Weight** all work as before. Lexend is unchanged. Bitter's own name in KOReader's font menu looks thin (KOReader draws it in the font's lightest weight), but text in books is normal.

## Install

Download all the files into one folder. Connect the Nook by USB with USB debugging turned on (the README shows how), then run `sh install.sh` on a Mac or Linux, or double-click `install.cmd` on Windows. Answer the questions, check the summary, and answer **Go ahead?** Then exit KOReader and open it again (or press Home, if you made KOReader Home the default).

Frontlight brightness and warmth need the KOReader nightly build (included). The variable fonts need KOReader v2026.07.1 or later; the included build qualifies.

**Windows:** `install.cmd` and `uninstall.cmd` have been tested only under PowerShell on a Mac, not yet on a Windows PC. Windows may also need a USB driver before it can see the Nook.

## Update from 1.3.0

Run the installer again: it updates the helper and plugin and keeps the helper's permissions, replaces the reading fonts it installed with the new versions, and leaves your KOReader, key map and other settings alone. Then exit KOReader and open it again. Books that used one of these fonts keep using it.

## Files

| File | What it is |
|---|---|
| `install.sh`, `install.cmd` + `install.ps1` | installer for macOS/Linux and Windows |
| `uninstall.sh`, `uninstall.cmd` + `uninstall.ps1` | uninstaller for macOS/Linux and Windows |
| `nookwifi-helper-1.4.0.apk` | Nook Wi-Fi Helper (signed) |
| `nookwifi.koplugin-1.4.0.zip` | the KOReader plugin |
| `koreader-home-0.1.6.apk` | optional KOReader Home launcher (signed) |
| `2-koreader-home.lua` | KOReader patch for the launcher (Exit → Restart KOReader) |
| `event_map.lua`, `2-nook-frontlight-widget.lua` | page buttons and frontlight setup |
| `fonts.zip` | the four reading fonts, each with its license |
| `KOReader-first-Nook-Guide.epub` | the user guide, to read on the Nook |
| `koreader-android-arm-v2026.07.2-217-gb44e9b7.apk` | KOReader, unchanged ([source: commit b44e9b7](https://github.com/koreader/koreader/tree/b44e9b7)) |
| `SHA256SUMS` | checksums for all of the above |

## Licenses

Nook Wi-Fi, KOReader Home, the scripts and the user guide are under the GNU AGPL v3.0 or later, as is KOReader. The fonts are under the SIL Open Font License 1.1; see each font's `OFL.txt` and `SOURCE.txt` in `fonts.zip`. App Store (GPL-3.0) and ZenFM (AGPL-3.0) are not included; the installer downloads them from their own projects if you ask for them.

# v1.3.0 · 2026-11-01

KOReader-first Nook **1.3.0**: Nook Wi-Fi helper and plugin **1.3.0**, with the optional KOReader Home launcher **0.1.6** (unchanged). For the Nook GlowLight 4 Plus (Android 8.1), no root needed.

## New since 1.2.0

- **Turn Wi-Fi off when unused.** KOReader turns Wi-Fi on to sync or open a catalogue, but on Android it never turns it off again. The new setting, **Settings → Network → Nook Wi-Fi → Turn Wi-Fi off when unused** (never, or after 5, 10, 20, 30 or 60 minutes), turns Wi-Fi off once the Nook has sent almost nothing over it for that long. Android's own background traffic does not keep it on. With **Action when Wi-Fi is off → turn on**, KOReader turns Wi-Fi back on when something needs it. The default is **never**.
- **User guide.** An illustrated guide to everything this project adds, as an e-book (`KOReader-first-Nook-Guide.epub`) to read on the Nook, and [on GitHub](https://github.com/apastuszak/nook-koreader-first/blob/main/docs/user-guide.md). The installers offer to copy it to the Nook's `NOOK` folder.

## Install

Download all the files into one folder. Connect the Nook by USB with USB debugging turned on (the README shows how), then run `sh install.sh` on a Mac or Linux, or double-click `install.cmd` on Windows. Answer the questions, check the summary, and answer **Go ahead?** Then exit KOReader and open it again (or press Home, if you made KOReader Home the default).

Frontlight brightness and warmth need the KOReader nightly build (included).

**Windows:** `install.cmd` and `uninstall.cmd` have been tested only under PowerShell on a Mac, not yet on a Windows PC. Windows may also need a USB driver before it can see the Nook.

## Update from 1.2.0

Run the installer again: it updates the helper and plugin and keeps the helper's permissions, and leaves your KOReader, key map and other settings alone. Then exit KOReader and open it again.

## Files

| File | What it is |
|---|---|
| `install.sh`, `install.cmd` + `install.ps1` | installer for macOS/Linux and Windows |
| `uninstall.sh`, `uninstall.cmd` + `uninstall.ps1` | uninstaller for macOS/Linux and Windows |
| `nookwifi-helper-1.3.0.apk` | Nook Wi-Fi Helper (signed) |
| `nookwifi.koplugin-1.3.0.zip` | the KOReader plugin |
| `koreader-home-0.1.6.apk` | optional KOReader Home launcher (signed) |
| `2-koreader-home.lua` | KOReader patch for the launcher (Exit → Restart KOReader) |
| `event_map.lua`, `2-nook-frontlight-widget.lua` | page buttons and frontlight setup |
| `fonts.zip` | the four reading fonts, each with its license |
| `KOReader-first-Nook-Guide.epub` | the user guide, to read on the Nook |
| `koreader-android-arm-v2026.07.2-217-gb44e9b7.apk` | KOReader, unchanged ([source: commit b44e9b7](https://github.com/koreader/koreader/tree/b44e9b7)) |
| `SHA256SUMS` | checksums for all of the above |

## Licenses

Nook Wi-Fi, KOReader Home, the scripts and the user guide are under the GNU AGPL v3.0 or later, as is KOReader. The fonts are under the SIL Open Font License 1.1; see each font's `OFL.txt` and `SOURCE.txt` in `fonts.zip`. App Store (GPL-3.0) and ZenFM (AGPL-3.0) are not included; the installer downloads them from their own projects if you ask for them.
