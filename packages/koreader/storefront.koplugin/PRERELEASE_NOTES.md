# 26.12.23-beta · 2026-12-23

Lighter background catalog refreshes, and an optional mirror for slow GitHub downloads.

## Background catalog refresh
One user reported KOReader closing while Storefront refreshed its catalog on a device with little memory (#5102). This beta makes those refreshes lighter and keeps them out of your way.

- **Opening Storefront is gentler on memory.** The refresh it starts now waits until there is enough free memory, and can be stopped if memory runs low.
- **Automatic refreshes fail silently.** If one can't finish, you keep browsing the catalog you already have.
- **No repeat crashes.** If KOReader closes unexpectedly during an automatic refresh, Storefront waits 24 hours before trying another. You can still refresh manually, and any successful refresh ends the wait.
- **Less to download.** ReaderBackdrop's list is no longer downloaded twice, and automatic refreshes leave font previews until you open the Fonts tab.
- **Finished work is kept.** If a refresh stops partway, the catalogs it already finished are saved instead of downloaded again.

## GitHub download mirror (optional)
If downloads from GitHub are slow or blocked where you live, you can now set a mirror in **Settings → Catalog & Search → GitHub download mirror**. Thanks to @kadaliao for contributing this.

- **Off by default.** Nothing changes unless you enter a mirror address, which must start with `https://`.
- Storefront tries GitHub first and uses the mirror only if that fails. Turn on **Always use mirror** to try the mirror first.
- The mirror is a third-party service, so Storefront checks each mirrored file against its published checksum and rejects it if they don't match. Downloads without a published checksum always come directly from GitHub.

## Notes
- I couldn't reproduce the crash in #5102, so I can't promise it's fixed. If KOReader still closes during a refresh, please attach your log to that issue. It now records memory use at each step.

## New Contributors
* @kadaliao made their first contribution in https://github.com/ultimatejimmy/storefront.koplugin/pull/5094

**Full Changelog**: https://github.com/ultimatejimmy/storefront.koplugin/compare/26.12.19-beta...26.12.23-beta

# 26.12.19-beta · 2026-12-18

New font filters and a Traditional Chinese translation.

## Fonts: filter by language and style
- **New Language filter.** Find fonts that support Cyrillic, Greek, Vietnamese, Latin Extended or Devanagari. Tick as many as you need: a font must support all of them to show up.
- **Font style is now a checkbox list.** Tick any of Serif, Sans-serif, Display, Slab serif, Dyslexia and Speed-reading, and fonts matching any of them are shown. Dyslexia and Speed-reading now also find families like OpenDyslexic and Fast.
- Both filters show as chips in the toolbar and in the filter summary, and Reset clears them with the rest.
- A font style filter you saved before this update carries over.

## Traditional Chinese (Taiwan)
Storefront is now available in Traditional Chinese (Taiwan). It's picked automatically when KOReader is set to Traditional Chinese. Thanks to @aminztw for the translation.

## Notes
- All 20 languages have the new filter labels.


**Full Changelog**: https://github.com/ultimatejimmy/storefront.koplugin/compare/26.12.18...26.12.19-beta

# 26.12.16-beta3 · 2026-12-16

## Screensavers

**Faster, more reliable downloads**
Screensaver images and catalogs now come from the new Storefront CDN. If the CDN can't be reached, Storefront switches to GitHub automatically, so browsing and downloading keep working either way. No settings to change.

**Submit your own screensavers**
Screensaver Settings has a new **Submit your own** button. It shows a QR code: scan it with your phone to open the submit page.
- No GitHub account needed. Just your email (we send one link to confirm it's you, only the first time on that browser).
- Every submission is reviewed before it appears, to keep the catalog safe for all ages.
- You'll get an email when yours is approved.

**New collection covers**
Collections have new cover art: a 2×2 grid of the collection's most popular screensavers, at their full shape, so nothing gets cropped. Covers now also update on your device whenever a collection changes.

## Other
- Translations for the new button in all 18 languages.

**Full Changelog**: https://github.com/ultimatejimmy/storefront.koplugin/compare/26.12.16-beta2...26.12.16-beta3

# 26.12.16-beta2 · 2026-12-16

ReaderBackdrop wallpapers are back.

## ReaderBackdrop is back
- **Over 3,000 ReaderBackdrop wallpapers are back in Screensavers**, mixed in with Storefront's own as before. Thanks to ReaderBackdrop for approving it.
- Each one is credited to its creator and ReaderBackdrop. On its page, tap the ReaderBackdrop link to open it in your browser on Android, or show a QR code to scan with your phone on other ereaders
- Thumbnails now come straight from ReaderBackdrop. The few without one show a placeholder.

**Full Changelog**: https://github.com/ultimatejimmy/storefront.koplugin/compare/26.12.16-beta...26.12.16-beta2

# 26.12.16-beta · 2026-12-15

A small beta with one fix for phones.

## Fixes
- **Screensaver tiles are no longer stretched on phones.** On tall, narrow screens, tiles were taller than their pictures and showed blank space above and below. They now match the picture's shape. Kindles and tablets are unchanged.

**Full Changelog**: https://github.com/ultimatejimmy/storefront.koplugin/compare/26.12.15...26.12.16-beta
