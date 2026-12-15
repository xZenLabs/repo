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

# 26.11.1 · 2026-11-02

- fix bug with branch install feature
- Add cache limit feature/setting
- Update the logic for the "Check for updates" button

**Full Changelog**: https://github.com/ultimatejimmy/storefront.koplugin/compare/26.10.28...26.11.1

# 26.10.28 · 2026-10-28

Mostly back-end performance improvements and bug fixes:
- Fix bug with suspend https://github.com/ultimatejimmy/storefront.koplugin/issues/5079
- Fix https://github.com/ultimatejimmy/storefront.koplugin/issues/5080
- Fix https://github.com/ultimatejimmy/storefront.koplugin/issues/5081
- Update font https://github.com/ultimatejimmy/storefront.koplugin/issues/5082

New feature: 
- Add screensaver collections feature

**Full Changelog**: https://github.com/ultimatejimmy/storefront.koplugin/compare/26.10.20...26.10.28
