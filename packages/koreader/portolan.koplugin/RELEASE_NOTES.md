# v0.7.2 · 2026-12-31

**A larger chart on the home screen of Simple UI.** Until now it filled half a page at most, even on a page of its own.

- Hold the chart on the home screen and tick *Large, for a page with little else*. It is as high then as fits below the clock and the date, and more books have room on it.
- The line for Simple UI in Portolan's menu tells you about this, too.

<img src="https://raw.githubusercontent.com/wesleysmyth/portolan.koplugin/main/docs/home-simpleui.png" width="49%" alt="The home screen of Simple UI: the time, the date and below them a large chart of 2026 with fifteen islands">

If you don't use [Simple UI](https://github.com/doctorhetfield-cmd/simpleui.koplugin), nothing changes. The chart as a card on the home screens of Bookshelf, Simple UI and ZenOS came with [version 0.7.0](https://github.com/wesleysmyth/portolan.koplugin/releases/tag/v0.7.0).

This is tested automatically in KOReader for Linux with Simple UI 3.2.1, on screens like those of 6 and 7 inch readers, not on a real e-reader. If something looks different on your device, please [tell me](https://github.com/wesleysmyth/portolan.koplugin/issues/new).

**Install or update:** with the App Store or Storefront plugin in KOReader (look for *portolan*), or unpack `portolan.koplugin.zip` into `koreader/plugins/`. Then restart KOReader.

# v0.7.1 · 2026-12-31

**One tap to the card in Bookshelf.** Portolan's menu now has a line for the home screen you use.

- [Bookshelf](https://github.com/AndyHazz/bookshelf.koplugin): tap *Show on the home screen of Bookshelf*, and the chart stands on your first shelf with books, unless that one shows them as a list. Tap the line again to take it off.
- [Simple UI](https://github.com/doctorhetfield-cmd/simpleui.koplugin) and [ZenOS](https://github.com/xZenLabs/zen-os): there the card is switched on in their own settings, and the line tells you the way. In ZenOS you find Portolan's menu under the ring at the top, *KOReader* and *Tools*.

If you use none of the three, the menu stays as it was.

The card itself came with [version 0.7.0](https://github.com/wesleysmyth/portolan.koplugin/releases/tag/v0.7.0): the chart on your home screen, drawn in the background after you have read. A tap opens the whole chart.

<img src="https://raw.githubusercontent.com/wesleysmyth/portolan.koplugin/main/docs/home-bookshelf.png" width="49%" alt="The home screen of Bookshelf: a wide, low chart stands on a wooden shelf like a picture"> <img src="https://raw.githubusercontent.com/wesleysmyth/portolan.koplugin/main/docs/home-zenos.png" width="49%" alt="The home page of ZenOS: the time, the date and below them a chart of 2026">

This is tested automatically in KOReader for Linux with Bookshelf 7.0.2, Simple UI 3.2.1 and ZenOS 4.4.2, not on a real e-reader. If something looks different on your device, please [tell me](https://github.com/wesleysmyth/portolan.koplugin/issues/new).

**Install or update:** with the App Store or Storefront plugin in KOReader (look for *portolan*), or unpack `portolan.koplugin.zip` into `koreader/plugins/`. Then restart KOReader.

# v0.7.0 · 2026-12-31

**The chart on your home screen.** If your KOReader starts with [Bookshelf](https://github.com/AndyHazz/bookshelf.koplugin), [Simple UI](https://github.com/doctorhetfield-cmd/simpleui.koplugin) or [ZenOS](https://github.com/xZenLabs/zen-os), you can put the chart there as a card. It fits itself to its place, and a small one shows only your newest books, a very small one only its name. Tap it to open the whole chart, or move to it with the arrow keys and press Enter.

- Bookshelf: hold the button of the *Home* shelf, tap *Modules*, then *Portolan* and *Chart of the books read*.
- Simple UI: *Settings → Home Screen → Edit Home Screen Layout → Page 1 (Home) → Add Module → Statistics → Portolan: chart of the books read*. There isn't enough room below *Recent Books*, so remove those with the bin, or tap *Add Page* and put the chart on *Page 2*.
- ZenOS: tap the top of the screen, then the ring, then *Home* and *Widgets*. The page is full at first, so switch something off, for example *Book strip*, then switch on *Portolan: chart of the books read*.

The card is drawn in the background after you have read, and kept, so your home screen doesn't wait for it. If you use none of the three, nothing changes for you.

<img src="https://raw.githubusercontent.com/wesleysmyth/portolan.koplugin/main/docs/home-zenos.png" width="49%" alt="The home page of ZenOS: the time, the date and below them a chart of 2026"> <img src="https://raw.githubusercontent.com/wesleysmyth/portolan.koplugin/main/docs/home-bookshelf.png" width="49%" alt="The home screen of Bookshelf: a wide, low chart stands on a wooden shelf like a picture">

This is tested automatically in KOReader for Linux with Bookshelf 7.0.2, Simple UI 3.2.1 and ZenOS 4.4.2, not on a real e-reader. If something looks different on your device, please [tell me](https://github.com/wesleysmyth/portolan.koplugin/issues/new).

**Install or update:** with the App Store or Storefront plugin in KOReader (look for *portolan*), or unpack `portolan.koplugin.zip` into `koreader/plugins/`. Then restart KOReader.

# v0.6.0 · 2026-12-30

**Take a book off the chart.** Exported notes, a manual or a copy of a book under another title can become islands, too. Tap such an island and choose *Take off the chart*. The chart is drawn again without it. If it is your sleep screen, that follows a little later.

- Nothing is deleted. The file and KOReader's reading statistics stay as they are.
- To bring a book back, open *Books taken off the chart* in the Portolan menu and remove its tick.
- Portolan remembers the title and the author, so notes stay off the chart when they are exported again under the same name.
- The other islands keep their shapes, but they may move.

The idea came from the reader who also asked for [the red tents](https://github.com/wesleysmyth/portolan.koplugin/issues/1). Thank you!

![Three screens, one after the other: the dialog of the tapped island with the button "Take off the chart", the question that says nothing is deleted, and the chart drawn again without that island](https://raw.githubusercontent.com/wesleysmyth/portolan.koplugin/main/docs/take-off.png)

I tried this in KOReader for Linux, not on a real e-reader.

**Install or update:** with the App Store or Storefront plugin in KOReader (look for *portolan*), or unpack `portolan.koplugin.zip` into `koreader/plugins/`. Then restart KOReader.

# v0.5.0 · 2026-12-30

Two changes to the signs on the chart. Both were asked for in [the first issue of this project](https://github.com/wesleysmyth/portolan.koplugin/issues/1), by a reader with a Kobo Libra Color. Thank you!

- **You can tell a week from a day at a glance.** The large tent, a week of reading, is filled now: dark on a grey screen, red on a colour screen, also on the sleep screen and on saved pictures. The small tent, a day of reading, stays empty.
- **Put the flag on finished books** is a new switch in the Portolan menu, off at first. With it on, a flag flies over every land you have conquered, and the cross marks the spot you have reached in the others. *How to read the chart* describes the signs you have chosen.

The [web page](https://wesleysmyth.github.io/portolan.koplugin/) can do both, too. Your islands keep their shapes, and nothing on the chart has moved.

I tried this in KOReader for Linux, at the size of a Libra Color and with colours switched on, but not on a real colour e-reader. If you have one, please [tell me](https://github.com/wesleysmyth/portolan.koplugin/issues/new?template=device.yml) how the red looks.

**Install or update:** with the App Store or Storefront plugin in KOReader (look for *portolan*), or unpack `portolan.koplugin.zip` into `koreader/plugins/`. Then restart KOReader.
