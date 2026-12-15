# BorrowBox for KOReader

A KOReader plugin for reading your BorrowBox library loans on an e-reader.
It lists your current loans, downloads them, and converts Adobe-protected
(ACSM) eBooks into books KOReader can open, all on the device. Adobe
Digital Editions and a computer are not needed.

The plugin is a companion to BorrowBox, not a replacement. Use the BorrowBox
website or mobile apps to browse your library's catalogue and borrow books,
then use the plugin to view and manage your active loans and get them onto
your e-reader.

This is an unofficial plugin. It is not affiliated with or endorsed by
BorrowBox or Bolinda Digital.

## Screenshots

Taken on a Kindle Voyage running KOReader with ZenOS. On stock KOReader the
menus use KOReader's usual style.

<table>
  <tr>
    <td align="center"><img src="screenshots/01-zenos-launcher.png" width="250" alt="BorrowBox in the ZenOS launcher"><br>BorrowBox in the ZenOS launcher</td>
    <td align="center"><img src="screenshots/02-menu.png" width="250" alt="The BorrowBox menu"><br>The BorrowBox menu</td>
    <td align="center"><img src="screenshots/03-loans.png" width="250" alt="My loans, with due dates"><br>My loans, with due dates</td>
  </tr>
  <tr>
    <td align="center"><img src="screenshots/04-loan-details.png" width="250" alt="Loan details: download, renew or return"><br>Loan details: download, renew or return</td>
    <td align="center"><img src="screenshots/05-downloaded.png" width="250" alt="Downloaded and ready to open"><br>Downloaded and ready to open</td>
    <td align="center"><img src="screenshots/06-reading.png" width="250" alt="Reading the book in KOReader"><br>Reading the book in KOReader</td>
  </tr>
</table>

## Features

- **Sign in once.** Your library address, card number and PIN are saved on
  the device, and the session is renewed automatically when it expires.
- **My loans.** Your current loans with covers, author, series, summary
  and other details. The list opens instantly from the last refresh and
  works offline; tap **Refresh** to update it.
- **Download.** Fetches the loan's ACSM file and converts it into an EPUB
  or PDF in your chosen folder (KOReader's Home folder by default). **Download again** replaces the existing copy
  and keeps your reading progress.
- **Adobe activation.** Created automatically on the first download. No
  Adobe account is needed. It can be backed up and restored under Advanced.
- **Manage loan periods** (off by default). Shows due dates and renewals
  left, adds **Renew** and **Return** to each loan, and deletes downloaded
  books when their loan ends or you return them.
- **Delete ACSM file after download** (on by default).
- **Troubleshooting.** Checks the installation, connection and sign-in and
  writes the results to KOReader's log for bug reports.

## Requirements

- KOReader 2026.07 or later. Tested on a Kindle Voyage (KOReader
  v2026.07.2, also with ZenOS) and the KOReader Linux desktop build
  (v2026.07.1). Other devices are expected to work but have not been tested.
- A library that uses BorrowBox, and your library card number and PIN.
- Your library's BorrowBox address, for example `yourlibrary.borrowbox.com`.
  It's the address you use to sign in to BorrowBox in a web browser.

## Installation

### With Storefront (recommended)

[Storefront](https://github.com/ultimatejimmy/storefront.koplugin) is a
KOReader plugin for finding, installing and updating other plugins on the
device.

1. If you don't have Storefront yet, install it by following its
   [installation guide](https://github.com/ultimatejimmy/storefront.koplugin/wiki/1.-Installation).
2. Open **Tools → Storefront** and go to the **Plugins** tab.
3. Find **BorrowBox**, tap it, then tap **Install**.
4. Restart KOReader when asked.

To update later, open Storefront's **Updates** tab.

### Manual installation

1. Download the latest release from this repository's
   [Releases page](../../releases) and unzip it.
2. Copy the `borrowbox.koplugin` folder into KOReader's `plugins` folder
   (on Kindle and Kobo: `koreader/plugins/`).
3. Restart KOReader.

To update, replace the `borrowbox.koplugin` folder with the new release.
Your settings, sign-in and activation are stored elsewhere and are kept.

### First use

Open **Tools → More tools → BorrowBox → My loans → Load my loans**. You'll
be asked to sign in with your library's BorrowBox address (for example
`yourlibrary.borrowbox.com`), card number and PIN, and your loans then load.

If you use ZenOS, it is recommended to add BorrowBox to the ZenOS launcher
for quick access to its menu.

## Menu

| Item | What it does |
|---|---|
| My loans | Your loans. Tap one for details, **Download** or **Open**, and (with Manage loan periods) **Renew** or **Return**. |
| Account | Sign-in details, sign in with a different account, sign out. |
| Download options | Where books and ACSM files are saved (default: KOReader's Home folder); auto open book after download; delete ACSM file after download; manage loan periods. |
| Advanced | Adobe activation status, backup and restore; Troubleshooting. |

## Good to know

- **eBooks only.** Only Adobe-protected eBooks (EPUB/PDF) can be
  downloaded. Audiobooks, eMagazines and other formats are listed but cannot
  be downloaded.
- **Adobe activation.** Adobe ties each loan to the activation that first
  downloaded it. Re-downloading a current loan after the activation is lost
  (for example after deleting the plugin's settings) will be refused, so
  consider **Advanced → Back up activation**. Books already downloaded are
  not affected.
- **Loan periods.** Loans end on their due date on the library's side. The
  downloaded book stays on the device unless **Manage loan periods** is
  turned on. Please follow your library's lending terms.
- **Renew and return.** Your library decides whether a loan can be renewed
  (renewals left, loan credits) or returned early; if it refuses, the
  plugin says why.
- **Network.** If Wi-Fi is off, KOReader turns it on or asks first.

## Reporting a problem

Open **Advanced → Troubleshooting** and tap **How to get help**. In short:
enable verbose logging, restart KOReader, repeat the problem, then
[open an issue](../../issues) with a short description and attach
`koreader/crash.log`.
