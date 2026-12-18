# 26.12.18 · 2026-12-18

## 26.12.18

### Fixes
- **KOReader OTA update check on Kobo.** With Storefront enabled, checking for a KOReader update failed with "Unable to contact OTA server". The check worked again once Storefront was disabled. The cause was Storefront's process hook, which dropped part of the value KOReader's updater needs to talk to its download process. This happened even with Memory Conductor turned off. The hook now passes everything through unchanged.

### Notes
- Kindle and Android were not affected, because they update through a different path.
- I couldn't test this on a Kobo. If you were hit by it, please confirm the OTA check now works.

Thanks to everyone who reported and confirmed the problem on the issue tracker.

**Full Changelog**: https://github.com/ultimatejimmy/storefront.koplugin/compare/26.12.17.1...26.12.18

# 26.12.17.1 · 2026-12-17

Screensavers get faster downloads, a way to submit your own, new collection covers, and ReaderBackdrop is back.

## ReaderBackdrop is back
- **Over 3,000 ReaderBackdrop wallpapers are back in Screensavers**, mixed in with Storefront's own as before. Thanks to ReaderBackdrop for approving it.
- Each one is credited to its creator and ReaderBackdrop. On its page, tap the ReaderBackdrop link to open it in your browser on Android and desktop. On Kindle and Kobo it shows a QR code to scan with your phone.
- Thumbnails come straight from ReaderBackdrop. The few without one show a placeholder.

## Faster, more reliable downloads
Screensaver images and catalogs now come from the new Storefront CDN. If the CDN can't be reached, Storefront switches to GitHub automatically, so browsing and downloading keep working either way. No settings to change.

## Submit your own screensavers
- Screensaver Settings has a new **Submit your own** button. It shows a QR code: scan it with your phone to open the submit page.
- **New submission process:** No GitHub account needed. Just your email (we send one link to confirm it's you, only the first time on that browser).
- Every submission is reviewed before it appears, to keep the catalog safe for all ages.
- You'll get an email when yours is approved.

## Fixes
- **Screensaver tiles are no longer stretched on phones.** On tall, narrow screens, tiles were taller than their pictures and showed blank space above and below. They now match the picture's shape. Kindles and tablets are unchanged.

**Full Changelog**: https://github.com/ultimatejimmy/storefront.koplugin/compare/26.12.17...26.12.17.1

# 26.12.15 · 2026-12-15

This release is mostly about making Storefront safer and steadier, especially on older devices and flaky connections.

## Safer installs
- **Storefront now checks that its plugin and font lists really come from us** and haven't been tampered with along the way. You can see the result under *Settings > Catalog & Search*.
- **Downloads are checked** to make sure they match what was published.
- Storefront **refuses plugin files that try to write outside their own folder**.

## Steadier on low-memory devices
- **New: Memory Conductor** *(experimental)*. It helps stop KOReader from running out of memory by making plugins take turns with heavy background work. It's off by default; turn it on in *Settings*. If KOReader closes unexpectedly, Storefront may offer to turn it on for you.
- Storefront no longer loads two copies of the catalog at once while refreshing.
- A full disk no longer damages the catalog cache.

## Offline fixes
- Fixed freezes and stalls when your device has no connection, or Wi-Fi without internet (thanks @thaiphucc!)
- Your cached catalog is kept when a refresh fails.

## Other improvements
- **Featured screensavers** are now sorted properly
- Patches only list files KOReader can actually run, so test and build files no longer appear.
- The Back button now closes Storefront's confirmation messages on devices with physical buttons.

## Heads up
- **Direct GitHub API mode is being retired.** The Storefront catalog updates every hour, so you shouldn't need it. If you do, please [let me know why](https://github.com/ultimatejimmy/storefront.koplugin/discussions).
- Adding a GitHub token no longer switches you to Direct API mode.
- Update checks for private repositories no longer work.

## New Contributors
* @thaiphucc made their first contribution in https://github.com/ultimatejimmy/storefront.koplugin/pull/5097

**Full Changelog**: https://github.com/ultimatejimmy/storefront.koplugin/compare/26.11.20...26.12.15

# 26.11.20 · 2026-11-20

## What's New

### Font Catalog Overhaul & Live Previews
- **Leaner, dedicated font catalog:** Redesigned the font catalog architecture so font metadata and live preview typefaces are fetched from a dedicated fonts catalog and cached on demand rather than bundled in the plugin archive. View the new web catalog here and submit new fonts for consideration: https://ultimatejimmy.github.io/storefront-fonts/
- **New Display category:** Added a **Display** filter to both the plugin and the web catalog so decorative, handwritten, and thematic fonts are easier to find.
- **Download counts & sorting:** Replaced star counts on the Fonts tab and Details dialog with **download counts**, and made **Most Downloaded** the default font sort (alongside *Most Liked* and *Name*).
- **Font preview cache management:** Added **Font preview typefaces** to the Clear Cache dialog so cached preview fonts can be inspected and cleared independently.

### 35 New Open-License Fonts (56 Total)
Expanded the font catalog with 35 new open-license fonts across classic book serifs, handwritten styles, fantasy/storybook lettering, and nautical themes:
- **Classic & Book Serifs:** *EB Garamond*, *Crimson Pro*, *Vollkorn*, *Alegreya*, *Spectral*, *Gelasio*, *Ibarra Real Nova*, *Junicode*
- **Handwritten & Casual:** *Shantell Sans*, *Caveat*, *Patrick Hand*, *Comic Neue*, *Fredoka*
- **Fantasy, Storybook & Medieval:** *Fraunces*, *IM Fell English*, *Cormorant Garamond*, *Cinzel*, *Fondamento*, *MedievalSharp*, *UnifrakturMaguntia*, *Uncial Antiqua*, *Metamorphous*, *Almendra*, *Almendra Display*, *Eagle Lake*, *Macondo Swash Caps*, *Berkshire Swash*, *Basteleur*, *Avara*
- **Pirate & Nautical:** *Pirata One*, *Trade Winds*, *Grenze Gotisch*, *Jolly Lodger*, *Seaweed Script*, *The Nautigal*

### Installed Tab & UI Improvements
- **Plugin versions on Installed tab:** Installed plugins now display their version number (e.g., `v26.11.17`) on the **Installed** tab when available.
- **Faster font browsing:** Optimized font list height measurement, user font directory caching, and cache invalidation to make scrolling and installing fonts more responsive.

### Bug Fixes
- **Fixed likes not always updating:** Retired the stale local ratings cache file and reconciled session votes against catalog generation timestamps so community likes and counts stay up to date.
- **De-duplicated likes across same-named repos:** Scoped plugin and patch rating keys strictly to repository ID or `owner/repo` instead of bare repository or directory names, preventing like/download collisions between different repositories with the same name.
- **Installed plugin metadata & update fixes:** Improved catalog metadata lookup on the **Installed** tab (owner, stars, description, and likes) and preserved the active install directory when updating plugins from the Details or About dialog.



**Full Changelog**: https://github.com/ultimatejimmy/storefront.koplugin/compare/26.11.9...26.11.20

# 26.11.9 · 2026-11-09

- Update delete logic 
- Load readme in the background without UI blocking
- Update version check logic to be more robust

**Full Changelog**: https://github.com/ultimatejimmy/storefront.koplugin/compare/26.11.1...26.11.9
