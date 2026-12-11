# Magnifier

<p align="center">
  <a href="https://github.com/Craftwork2720/magnifier.koplugin/releases/latest/download/magnifier.koplugin.zip"><img src="https://img.shields.io/badge/Download-magnifier.koplugin.zip-B45309?style=for-the-badge&logo=github&logoColor=white&labelColor=1f2328" alt="Download magnifier.koplugin.zip"></a>
</p>

A magnifier for KOReader. Long-press a page and a bubble shows that spot enlarged.

Works with PDF, CBZ and other fixed-layout documents, with [Meguru](https://github.com/Craftwork2720/meguru), and in KOReader's image viewer. Works out of the box; the zoom levels can be changed if you want.

## Install

1. Download `magnifier.koplugin.zip` from the latest release and extract it.
2. Copy the `magnifier.koplugin` folder into `koreader/plugins/`.
3. Restart KOReader.

## Usage

![Long-pressing a page shows an enlarged copy of the spot above the finger](images/demo.gif)

The magnifier button appears only when the bottom menu is open.

- **Tap** the button to turn the magnifier on or off.
- **Long-press** the button to open a radial menu and pick the zoom: 2×, 3×, or 4× by default. Long-press a zoom chip to set its own level (1 to 8, for example 1.5).
- **Long-press** the page to open the magnifier. Lift your finger to close it.
- **Long-press** a picture (for example in an EPUB) to open KOReader's image viewer, then **long-press** the image again to magnify it there.

While it is on, the magnifier replaces the long-press panel zoom. Turn it off to get that back.

## Dispatcher actions

Available for gestures, profiles and key bindings.

- **Magnifier: show bubble**: shows the magnifier. Assign it to a gesture, such as a long-press.
- **Magnifier: on/off**: switches the magnifier on or off.
- **Magnifier: zoom**: picks one of the three zoom levels.

## Support

If you find the plugin useful, you can buy me a coffee:

<p align="center">
  <a href="https://ko-fi.com/craftwork2720"><img src="https://img.shields.io/badge/Buy%20me%20a%20coffee-Ko--fi-FF5E5B?style=for-the-badge&logo=kofi&logoColor=white&labelColor=1f2328" alt="Buy me a coffee on Ko-fi"></a>
</p>

## License

AGPL-3.0, the same as KOReader and Meguru. See [LICENSE](LICENSE).

The magnifier icon is `search-sparkles` from [Lucide](https://lucide.dev) (ISC license). See [assets/LICENSE-lucide.txt](assets/LICENSE-lucide.txt).

#### My [User Patches](https://github.com/Craftwork2720/koreader-patches) for KOReader. ❤️
