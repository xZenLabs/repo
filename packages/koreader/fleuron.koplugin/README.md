<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.png">
    <img src="assets/logo.png" width="340" alt="Fleuron">
  </picture>
</p>

A KOReader plugin that adds printer's ornaments to books: a headpiece at the start of each chapter and a tailpiece at its end. The book file is never changed. Works with EPUB and FB2.

<h3 align="center">169 vintage ornaments · 5 ready-made presets · your own profiles</h3>

<p>
  <img src="assets/book_1.png" width="24%" alt="Ornaments in a book">
  <img src="assets/book_2.png" width="24%" alt="Ornaments in a book">
  <img src="assets/book_3.png" width="24%" alt="Ornaments in a book">
  <img src="assets/book_4.png" width="24%" alt="Ornaments in a book">
</p>

| Presets | Gallery | Layout |
|---|---|---|
| ![Presets tab](assets/presets.png) | ![Gallery tab](assets/gallery.png) | ![Layout tab](assets/layout.png) |

## Installation

Download `fleuron.koplugin.zip` from the [latest release](https://github.com/NijatTagizada/fleuron.koplugin/releases/latest) and extract it into KOReader's plugins folder:

| Device | Path |
|---|---|
| Kobo | `/mnt/onboard/.adds/koreader/plugins/fleuron.koplugin/` |
| Kindle | `/mnt/us/koreader/plugins/fleuron.koplugin/` |
| Android | `<koreader-dir>/plugins/fleuron.koplugin/` |

Restart KOReader after installing.

## Quick start

1. Open a book.
2. Tap the top of the screen, then the **typeset/document menu** (the page icon, second tab) → **Fleuron** → **Presets**.
3. Pick a preset (Classic, Antique, Modern, Poetry, Fantasy). *Applies to* chooses all books or only this one.
4. Tap **Apply**. Nothing reaches the book before that; the preview shows every change.

The other tabs: **Gallery** picks the headpiece and the tailpiece, **Layout** sets their size, the space above and below, and where the headpiece sits.

### Your own profile

- **From scratch:** start on Off, pick ornaments in Gallery, then Apply. Fleuron asks for a name and saves a new profile.
- **From a preset:** start on a preset (e.g. Classic), change it in Gallery or Layout, then Apply. The preset stays as it is; your version is saved as a new profile under the name you give.
- **Changing your profile:** changes are saved into it on Apply.
- **Rename or delete:** tap ☰ in the window's title bar, or hold a profile's card.

## Night mode

In night mode KOReader inverts images by default, so the ornaments appear inside a white box. To show them like the text, turn image inversion off while night mode is on: tap the bottom of the screen and go to `Bottom menu → ⚙ (gear tab) → Invert Images → off`.

The option only appears in night mode. It also shows the book's own pictures inverted.

## Known limits

Fleuron finds chapters through the book's table of contents. Some books do not mark their chapters there, so they get no ornaments. A way to report such books will come in our next version, so we can find a solution for the books you report.

## Credits

The ornaments come from public-domain and CC0 sources; see [CREDITS.md](CREDITS.md).

## License

GPL-3.0, see [LICENSE](LICENSE).

