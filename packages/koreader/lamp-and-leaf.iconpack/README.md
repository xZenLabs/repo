# Lamp & Leaf

A free monochrome icon pack for **ZenOS on KOReader**. Find your current book, tell an empty bookmark from a saved one and check the battery at a glance. The shapes use black strokes on transparent backgrounds, ready for inversion in night mode.

[**Download the icon ZIP**](https://github.com/sabre-coder/lamp-and-leaf/releases/download/v1.0.0/zen-lamp-and-leaf.zip) · [Installation](#install) · [Matching sleep screens](#bookplate) · [Release and checksums](https://github.com/sabre-coder/lamp-and-leaf/releases/tag/v1.0.0)

![Sampler of library, navigation, annotation, Wi-Fi and power icons in light and dark settings](preview.png)

## Install

1. Copy `zen-lamp-and-leaf.zip` into `/koreader/icons/zen/` on your reader. Use the release asset above. GitHub's source archive contains the builder.
2. In **Zen Settings → Interface → Custom icons**, enable custom icons. Select **Lamp & Leaf** under **Custom icon pack**.
3. Restart KOReader. Leave **Invert with dark mode** enabled for white lines at night.

To go back, select a different pack or switch off custom icons. See the [ZenOS instructions](https://github.com/xZenLabs/zen-os/blob/main/docs/icon-packs.md) for recovery and folder details.

## What's in the ZIP

**131 distinct drawings, 261 SVG files** and one small JSON manifest. Similar controls share artwork. The ZIP has no scripts, fonts, payment requests or links to external assets.

- All 26 navigation, 22 reader and 23 device filenames in the [template list](https://github.com/xZenLabs/icon-pack-template/blob/main/ICON-LIST.md) checked on 17 December 2026.
- 188 other supported names across menus, settings, the launcher, lookup, KOReader, ZenPM and quick controls.
- Two extra choices for the icon picker, `reading_lamp` and `leaf`. This is a partial pack. Other controls keep their usual icons.

The preview is a render of the artwork. Tests cover the ZIP, SVG structure and browser rendering at 18, 24, 32 and 48 pixels. Physical reader installation remains untested. Independent, AI-assisted project with original geometry. No affiliation with ZenOS or KOReader.

## Bookplate

![Sleep screens with a reading lamp, a book sprouting leaves and a personalised night view of a mountain lake](prints.png)

[**Download Bookplate.html**](https://github.com/sabre-coder/lamp-and-leaf/releases/download/v1.0.0/Bookplate.html) and open the file locally on your computer. Select a preset or a custom portrait size. Choose dark or light ink and export a PNG. Copy only that PNG to a reader which supports custom sleep images. No account, server, wallet connection or name upload. The editor works independently of the icons.

**All three designs are free for personal use without custom text.** Check the fit on your device first. Preview your name, initials or inscription for free. To keep a personalised print, buy one [personal licence](BOOKPLATE.md) for all designs and all your own devices. One payment of **3,000 sats or 0.001 ETH** covers version 1.0. There is no subscription or key. Keep your receipt and select the paid checkbox in the editor when saving.

## Licence payment requests

These apply only to personalised Bookplate exports. Pick **one** currency. Use your own wallet and verify the network, address, amount and fees before sending. Payments are public and may be irreversible. The editor relies on your confirmation and cannot verify payment. An existing licence holder can skip payment.

**Bitcoin mainnet** · 3,000 satoshis · `0.00003000 BTC`

`bc1qgrl4xqvdu03hwacv02jtky4cp6yls0fq05mywx`

<img src="payment/bitcoin.png" width="170" alt="On-chain Bitcoin request for 3,000 satoshis to the address above">

**Ethereum mainnet** · chain 1 · `0.001 ETH` in native Ether

`0xb67072a78A7a59B9cD2d50605595d1Da4332b65F`

<img src="payment/ethereum.png" width="170" alt="Ethereum mainnet request for 0.001 ETH to the address above">

## Build the free icons

Use Python 3.9 or newer with the standard library.

```sh
python3 icons.py
python3 -m unittest
```

The builder writes `dist/zen-lamp-and-leaf.zip`. For a variation, edit the geometry in [icons.py](icons.py) and give your pack its own ID and display name. The [MIT licence](LICENSE) covers the icons, their generator and the tests. The separate Bookplate editor, its artwork and the prints in the preview are under the [Bookplate terms](BOOKPLATE.md).

[Report a problem](https://github.com/sabre-coder/lamp-and-leaf/issues) with the app version, screen size and steps to reproduce. Leave personal text and payment details out of public issues.
