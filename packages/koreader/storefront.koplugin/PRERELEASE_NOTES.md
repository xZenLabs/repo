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

# 26.12.14-beta2 · 2026-12-14

A quick beta that fixes the Featured tab in Screensavers.

## Featured screensavers
- **Newly featured screensavers now show first.** They were sometimes buried far down the list even though they showed first on the website.
- **Featured now alternates between catalogs**, like *Most Downloaded* does after the featured screensavers.

## Featured collections
- **Collections can now be featured.** A featured collection appears as a card at the front of the *Featured* tab, with its cover and number of wallpapers. Tap it to open the collection.
- Collection cards only show in the plain *Featured* view, not while you're searching, filtering or inside a collection.
- The *Collections* button still lists every collection.

## Heads up
- **ReaderBackdrop images are paused for now.** They've changed how apps can access their catalog, and I've asked them about restoring it. Until then, only Storefront's own screensavers are in the list.

**Full Changelog**: https://github.com/ultimatejimmy/storefront.koplugin/compare/26.12.14-beta...26.12.14-beta2

**Full Changelog**: https://github.com/ultimatejimmy/storefront.koplugin/compare/26.12.14-beta...26.12.14-beta2

# 26.12.14-beta · 2026-12-14

A small beta ahead of the next stable release.

## Memory Conductor is now optional
- *Memory Conductor* helps stop KOReader from running out of memory by making plugins take turns with heavy background work. It's still **experimental**, so it's now **off unless you turn it on** in *Settings*.
- **If you've been using an earlier beta, you'll need to turn it back on.**
- If KOReader closes unexpectedly, Storefront may offer to turn it on for you.

## Fixes
- The catalog signature no longer shows *Invalid* now and then when nothing is wrong.
- The Back button now closes Storefront's confirmation messages on devices with physical buttons.

**Full Changelog**: https://github.com/ultimatejimmy/storefront.koplugin/compare/26.12.10-beta...26.12.14-beta
