<p align="center">
  <picture>
    <img src="docs/meguru-logo.png" alt="Meguru" width="320">
  </picture>
</p>

<br>

<p align="center">
  <a href="https://github.com/Craftwork2720/meguru/releases/latest/download/meguru.koplugin.zip"><img src="https://img.shields.io/badge/Download-meguru.koplugin.zip-735DA8?style=for-the-badge&logo=github&logoColor=white&labelColor=1f2328" alt="Download meguru.koplugin.zip"></a>
  <a href="https://ko-fi.com/Y8Y01JS8SV"><img src="https://img.shields.io/badge/Support-Ko--fi-FF5E5B?style=for-the-badge&logo=kofi&logoColor=white&labelColor=1f2328" alt="Support on Ko-fi"></a>
</p>

<br>

Meguru is a manga reader for KOReader. It's faster than the stock mupdf reader on large files and built for manga: auto-crop, manga mode, two-page view, night mode, panel view and a magnifier.

It opens `.cbz` files on your device and can also stream manga from your server (Kavita, Suwayomi, Komga, Maki) through OPDS, with no downloading.

<p align="center">
  <img src="docs/meguru-reader.png" width="62%" alt="Meguru magnifier">
  <img src="docs/meguru-reader-menu.png" width="36.8%" alt="Meguru magnifier zoom levels">
</p>

**Contents:** [Installation](#installation) · [The reader](#the-reader) · [Magnifier](#magnifier) · [Panel view](#panel-view) · [OPDS streaming](#opds-streaming)

## Installation

1. Download `meguru.koplugin.zip` and extract it.
2. Copy the `meguru.koplugin` folder into `koreader/plugins/`.
3. Restart KOReader.

## The reader

Works the same for local `.cbz` files and `.meguru` streams.

| Feature | What it does |
|---|---|
| Auto-crop | Trims empty margins and removes printed page numbers |
| Fit | Full page, fit to width or fit to height |
| Two pages | Shows two pages side by side |
| Manga mode | Turns pages right-to-left |
| Rotate wide pages | Turns double-page spreads sideways |
| Magnifier | Hold to enlarge details |
| Panel view | Reads the page panel by panel |
| Night mode | Natural colours instead of a harsh negative |
| Derainbow[^1] | Removes the rainbow shimmer on colour e-ink screens |
| Hidden status bar | Less clutter while reading |

> [!TIP]
> Tap a setting to apply it to the current book. Long-press it to make it the default for every new book.

## Magnifier

Hold a finger on a page or panel to enlarge that spot. The bubble follows your finger and closes when you lift it.

The round button above Meguru's bottom menu controls it:

| Action | Result |
|---|---|
| Tap the button | Turns the magnifier on or off |
| Long-press the button | Shows the zoom levels (1.3×, 1.6×, 2.2× by default) |
| Long-press a zoom level | Lets you set your own value |

While the magnifier is on, it takes priority over other long-press actions, including panel view and Panels+.

If you also have the [Magnifier](https://github.com/Craftwork2720/magnifier.koplugin) plugin installed, it keeps working in KOReader's PDF reader and image viewer. Both share the same on/off state and zoom levels.

## Panel view

Open it with a **two-finger tap**. To use a long-press instead, go to **Settings → Open panels with** and turn the magnifier off. Devices without multitouch always use a long-press.

> [!NOTE]
> With two-finger tap selected, it replaces KOReader's corner taps while a Meguru book is open.

There are three views:

- **Panel Cut:** shows each panel by itself.
- **Pan & Zoom:** keeps the whole page and moves a window over it, panel by panel.
- **Free View:** lets you pinch and drag the page freely.

Tap the middle of the screen to switch views or change the zoom. With **Auto-rotate** on, a panel is turned to fit its shape, in the direction set by **Rotate wide pages**.

You can also assign **Meguru: toggle panel view** to a gesture, profile or remote button. It starts at the first panel of the page, and the same action closes the view.

**Panels+:** Meguru works with [Panels+](https://github.com/KristanLaimon/PanelsPlus), which adds OCR and text selection. OCR needs an OCR model installed and is available only through Panels+.

## Books and series

### Opening .cbz files

Use **Open with… → Meguru** in the file browser.

If a file has a `ComicInfo.xml` (what Rakuyomi writes), Meguru uses its title, author and summary. You can turn this off in Settings to use file names instead.

> [!IMPORTANT]
> On first run Meguru becomes the default reader for `.cbz` (once, and it leaves any reader you already chose alone). To undo it or turn it back on: ⋮ → Tools → Meguru → Settings → *Set Meguru as default reader for .cbz*. Ticking *Always use this engine for file type* in the "Open with…" dialog overrides it.

### Moving through a series

⋮ → Tools → Meguru opens the next or previous chapter, fetching it if needed. Turn on **Auto-open next in series** (in Settings) to do it automatically when you finish a chapter.

This also works for local `.cbz` folders, in natural order (`2.cbz` before `10.cbz`). The menu rows appear only when there is another book to move to.

<br>

## OPDS streaming

Read straight from your server with all the features above. You need the built-in OPDS plugin (enabled by default), pointed at a Kavita, Suwayomi, Komga or Maki server.

Unlike KOReader's built-in page streamer, a Meguru stream is a real book: it appears in History, keeps your progress and can sync with the server. The `.meguru` file is only a pointer, so it takes up almost no space.

### Usage

1. Open the OPDS catalog in the file browser and browse to a manga or chapter.
2. Tap the entry, then **▶ Meguru this series**.
3. Choose where to start. Meguru saves the stream and opens it.

The **▶ Meguru this series** row at the top of a series listing opens the first chapter you haven't read.

### Where streams are saved

File browser → Tools → Meguru → Settings → **OPDS**:

- **Main folder for .meguru streams:** set once, used for all new streams. Existing streams are not moved.
- **Subfolder per server:** saves to `<folder>/<server>/<series>/`.

### Where to start reading

When the server is further ahead than your local progress, Meguru asks where to continue. Every button names its own stream, and ▶ marks the server's position:

```
Meguru: Now That We Draw
  Start reading — Volume 1
  Continue — Volume 1, page 30
  ▶ Continue — Volume 2, page 2 (Server)
```

The first button always opens the stream you tapped. Tapping outside the dialog cancels.

### Good to know

- A stream needs a reachable server. If a page can't load, the reason is shown on the page, and it fills in when you're back online.
- Creating a stream also saves a `.cover.jpg` in its folder (you can turn this off in Settings → OPDS → Covers for folders).
- **Check for updates** in ⋮ → Tools → Meguru → Settings. It never installs without asking.

<br>

<p align="center">
  Enjoying Meguru? A coffee helps me keep it going ☕
  <br><br>
  <a href="https://ko-fi.com/Y8Y01JS8SV" target="_blank"><img height="36" src="https://storage.ko-fi.com/cdn/kofi6.png?v=6" alt="Buy Me a Coffee at ko-fi.com"></a>
</p>

## License

AGPL-3.0-or-later, same as KOReader. See [LICENSE](LICENSE).

#### My [User Patches](https://github.com/Craftwork2720/koreader-patches) for KOReader. ❤️

[^1]: All credit for Derainbow goes to [Euphoriyy](https://github.com/Euphoriyy) and his [derainbowify.koplugin](https://github.com/Euphoriyy/derainbowify.koplugin).