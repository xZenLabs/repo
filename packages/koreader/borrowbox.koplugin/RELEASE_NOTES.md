# 1.0.3 · 2026-12-20

## Fixed

- **Renew and Return failed with "HTTP 500 (err.unknown)".** BorrowBox changed how its website renews and returns loans in December 2026, and the old method now gives a server error. The plugin now renews and returns loans the same way the BorrowBox website does. A failed attempt didn't change anything, so try again after updating.

## Updating

If you installed with Storefront, it will offer the update. If you installed manually, replace the `borrowbox.koplugin` folder in `koreader/plugins/` with the one from the zip below, then restart KOReader. Your settings and saved sign-in are kept.

# 1.0.2 · 2026-12-20

## Fixed

- **Refreshing loans failed with "Could not find any active loans in the My Loans page".** BorrowBox changed how its My Loans page sends loan details in December 2026, so the plugin couldn't find your loans even though you were signed in. The plugin now reads the new format, and still understands the old one in case BorrowBox switches back.

Downloads weren't affected.

## Updating

If you installed with Storefront, it will offer the update. If you installed manually, replace the `borrowbox.koplugin` folder in `koreader/plugins/` with the one from the zip below, then restart KOReader. Your settings and saved sign-in are kept.

After updating, tap **Refresh** on the loans page to load your current loans.

# 1.0.1 · 2026-12-14

## Fixed

- **Downloads failed when acsm.koplugin was also installed** ([#1](https://github.com/8bither0/borrowbox.koplugin/issues/1)). Your loans would list, but downloading a book failed with an error like `cannot convert 'struct borrowbox_z_stream_s [1]'`. This happened when the ACSM plugin loaded before BorrowBox, because both plugins used the same internal names for some of their code. BorrowBox now uses names of its own, so both plugins can be installed together.

## Changed

- BorrowBox now tags its Adobe download log lines `[BorrowBox]` instead of `[ACSM]`, so they're easier to tell apart in `crash.log`.

## Updating

If you installed with Storefront, it will offer the update. If you installed manually, replace the `borrowbox.koplugin` folder in `koreader/plugins/` with the one from the zip below, then restart KOReader. Your settings and saved sign-in are kept.

# 1.0.0 · 2026-12-06

First release of BorrowBox for KOReader, a plugin for reading your BorrowBox library loans on an e-reader.

### Features
- Sign in with your library's BorrowBox address, card number and PIN
- Browse your loans with covers and details; the list works offline
- Download Adobe-protected eBooks (EPUB/PDF) directly on the device, with no computer or Adobe Digital Editions
- Optional **Manage loan periods**: due dates, renew, return, and removal of books when a loan ends or is returned
- Adobe activation backup and restore
- Troubleshooting tool for bug reports

### Installation
Install with [Storefront](https://github.com/ultimatejimmy/storefront.koplugin) (recommended), or download `borrowbox.koplugin.zip` below, unzip it, and copy the `borrowbox.koplugin` folder into KOReader's `plugins` folder. See the README for details.

### Requirements
KOReader 2026.07 or later. Tested on a Kindle Voyage (also with ZenOS) and the KOReader Linux desktop build.
