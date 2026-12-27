<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.png">
    <img src="assets/logo.png" width="340" alt="Fleuron">
  </picture>
</p>

A KOReader plugin that adds printer's ornaments to books: a headpiece at the start of each chapter, a tailpiece at its end, and a frame or corner ornaments on every page. The book file is never changed. Works with EPUB and FB2.

<h3 align="center">211 ornaments · 44 frames · 245 corners · 5 ready-made presets · your own profiles</h3>

<p>
  <img src="assets/book_1.png" width="24%" alt="Ornaments in a book">
  <img src="assets/book_2.png" width="24%" alt="Ornaments in a book">
  <img src="assets/book_3.png" width="24%" alt="Corner ornaments on a book page">
  <img src="assets/book_4.png" width="24%" alt="A frame around a book page">
</p>

| Profiles | Ornaments | Ornaments: Layout |
|---|---|---|
| ![Profiles window](assets/profiles.png) | ![Ornaments window](assets/gallery.png) | ![Layout tab of the Ornaments window](assets/layout.png) |

| Frame | Corners | Corners: Layout |
|---|---|---|
| ![Frame window](assets/frame.png) | ![Corners window](assets/corners.png) | ![Layout tab of the Corners window](assets/corners_layout.png) |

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
2. Tap the top of the screen, then the **typeset/document menu** (the page icon, second tab) → **Fleuron** → **Profiles**.
3. Pick a preset (Classic, Antique, Modern, Poetry, Fantasy). *All books* or *This book* at the top sets where it applies.
4. Tap **Apply**. Nothing reaches the book before that.

### Headpieces and tailpieces

- **Choose:** open **Fleuron** → **Ornaments**, pick *Headpiece* or *Tailpiece* next to the page preview, tap an ornament in Gallery, then Apply.
- **Layout:** sets whether they are for all books or this book, their size, the space above and below, and where the headpiece sits.
- **Take one off:** tap the chosen ornament again, then Apply.

### A frame around the page

- **Choose:** open **Fleuron** → **Frame**, tap a frame in Gallery, then Apply. It is drawn on every page of the book.
- **Layout:** sets whether it is for all books or this book, the frame's size, and the space on each side.
- **Take it off:** tap the chosen frame again, then Apply.

### Ornaments in the corners

- **Choose:** open **Fleuron** → **Corners**, pick a corner next to the page preview, then tap an ornament in Gallery. Each corner has its own ornament, and you can leave some empty.
- **Layout:** sets whether they are for all books or this book, and for the chosen corner the size, the space to its two edges, and a horizontal or vertical flip.
- **Empty a corner:** tap its ornament again.
- **Frame or corners:** a page has one of them; choosing one takes the other off.

A profile holds the headpiece, the tailpiece and the frame or corners. The Profiles window shows each profile as a small page.

### Your own profile

- **From scratch:** start on Off, pick ornaments, a frame or corners in their windows, then Apply. Fleuron asks for a name and saves a new profile.
- **From a preset:** apply a preset (e.g. Classic), change it in the Ornaments, Frame or Corners window, then Apply. The preset stays as it is; your version is saved as a new profile under the name you give.
- **Changing your profile:** the title of the Ornaments, Frame and Corners windows names the profile you are changing; changes are saved into it on Apply.
- **For one book only:** when all books use your profile and you apply a change to *This book*, Fleuron asks for a name and saves a new profile, so the other books stay as they are.
- **Rename, duplicate or delete:** in the Profiles window, tap ☰ for the chosen profile, or hold a profile's card. A preset can only be duplicated.

### Your own ornaments

- **Where:** put PNG or JPG images in `settings/fleuron/ornaments/` inside KOReader's folder, next to `plugins` (see [Installation](#installation); on Kobo: `/mnt/onboard/.adds/koreader/settings/fleuron/ornaments/`). Fleuron creates this folder the first time you open a book.
- **In Gallery:** your images come first, named after their file, and are picked like any other ornament. New files show up without restarting KOReader.
- **Size:** a few hundred pixels wide is enough. A large image slows down opening a book, even more in night mode.
- **Transparency:** a PNG with a transparent background fits any page; a JPG always has a background. For night mode, draw the lines in pure black: they turn white with the text, while other colors stay as they are.

### Your own corners

- **Where:** put PNG or JPG images in `settings/fleuron/corners/`, next to the `ornaments` folder above (on Kobo: `/mnt/onboard/.adds/koreader/settings/fleuron/corners/`). Fleuron creates this folder too.
- **In Gallery:** in the Corners window your images come first, named after their file; the category **Mine** shows only them. New files show up without restarting KOReader.
- **Direction:** draw the image for the top left corner. For the other corners, turn it with the horizontal and vertical flip in Layout.
- **Size:** a few hundred pixels wide is enough.
- **Transparency:** use a PNG with a transparent background; any other background, as in a JPG, covers the text under it. For night mode, draw the lines in pure black: they turn white with the text. Other colors are inverted too.

### Open it with a gesture

Open a book, then go to **Settings** (the gear icon) → **Taps and gestures** → **Gesture manager**, pick a gesture → **General** → **Fleuron: Ornaments**, **Fleuron: Frame**, **Fleuron: Corners** or **Fleuron: Profiles**. The gesture then opens that window while you read; each window can have its own gesture.

## Night mode

In night mode the ornaments look like the text, light on the dark page.

## Known limits

Ornaments (headpieces and tailpieces) are placed by the book's table of contents. Some books do not mark their chapters there, so they get no ornaments. The frame and corners do not depend on it.

## Credits

The ornaments, frames and corners come from public-domain, CC0 and other free-to-use sources, plus a few sci-fi ornaments drawn for Fleuron under CC BY 4.0; see [CREDITS.md](CREDITS.md).

## License

GPL-3.0, see [LICENSE](LICENSE).

