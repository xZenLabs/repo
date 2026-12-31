# Portolan

**The books you have read, drawn as an old sea chart.** A plugin for [KOReader](https://koreader.rocks).

![A year of classics as a sea chart: fifteen islands with mountains, forests and dotted routes, a wreck, a sea serpent and a compass rose](docs/chart.png)

Every book is an island. The more pages, the more land. You sail in, cross it day by day, and put up a cross when you are done. Look at the chart any time, or let your e-reader show it while it sleeps.

A portolan is a sea chart of the Middle Ages, drawn by hand from what sailors had seen themselves.

<img src="docs/libra-color.jpg" width="420" alt="Photo of an e-reader in a case with drawings of plants and animals. Its screen shows the sea chart of 2026 with ten books: islands with mountains, forests and palm trees, small red tents along the dotted lines, a whale, a sea serpent and a compass rose">

*On a Kobo Libra Color. The photo and the books are from [jesst55](https://github.com/jesst55), with two switches on: the flag on finished books and the route from book to book.*

**No KOReader? [Draw your chart in the browser](https://wesleysmyth.github.io/portolan.koplugin/)** from the export of Goodreads, StoryGraph, Libby, Readest, BookOrbit, Hardcover, BookWyrm, LibraryThing or Openreads, or type your books. A Kobo works as it is, and Amazon sends you the reading history of your Kindle if you ask for it. Then the chart has your real reading days. There are guides for [Goodreads](https://wesleysmyth.github.io/portolan.koplugin/goodreads/), [StoryGraph](https://wesleysmyth.github.io/portolan.koplugin/storygraph/), [Kindle](https://wesleysmyth.github.io/portolan.koplugin/kindle/), [Kobo](https://wesleysmyth.github.io/portolan.koplugin/kobo/), [Libby](https://wesleysmyth.github.io/portolan.koplugin/libby/), [Readest](https://wesleysmyth.github.io/portolan.koplugin/readest/) and [BookOrbit](https://wesleysmyth.github.io/portolan.koplugin/bookorbit/). For an Xteink X4 or X3 with CrossPoint it makes [a sleep screen](https://wesleysmyth.github.io/portolan.koplugin/xteink/). A book gets the same island there and here.

**Want to see your own chart before you install anything?** Open `koreader/settings/statistics.sqlite3` from your e-reader on the same page. It is read in your browser and not sent anywhere.

## How to read it

| On the chart | In your reading |
|---|---|
| Island | A book. Its shape comes from title and author and never changes, so you will know it again next year |
| Dotted line | Your way through the book |
| Small empty tent, large filled tent | A day of reading, a week of reading, as many as fit on the line. On a colour screen the large ones are red |
| Cross | Finished |
| Flag | This is how far you got |
| Dashed coast | Not read yet |
| Ship | The book you are reading now |
| Wreck | A book you put on hold |
| Small symbol near a name | The genre, if you switch that on |
| Mountains, forest, dunes, ... | Books by the same author share a landscape |

There is one chart for each year, and a second sheet when a year has many books. Swipe to change the sheet, tap an island to see its book, tap the sea to save the picture and for everything else. A new year comes to the front with its third book.

**Is there something on the chart that doesn't belong there,** such as your exported notes or a manual? Tap its island and choose **Take off the chart**. Nothing is deleted, and the other islands keep their shapes. To bring a book back, remove its tick in the menu under **Books taken off the chart**.

The islands lie in the order in which you read the books. If you'd rather see them by author, switch on **Keep an author's books together** in the menu: then books by the same author are neighbours, and among them the books of a series. The book you read last still comes last.

**Draw the route from book to book** adds a dotted line over the sea from each book to the next, in the order of reading. Such a chart takes longer to draw.

**Put the flag on finished books** swaps two signs: a flag for every land you have conquered, and the cross marks the spot you have reached in the others.

![Two islands of the sample chart, twice. Left, on a colour screen: the tents of the weeks are red, a flag marks how far Moby-Dick has been read, and a cross that Kidnapped is finished. Right, in grey and with the switch on: the same tents are dark, Moby-Dick has the cross and Kidnapped the flag](docs/signs.png)

**Draw a symbol for each book's genre** puts one of these beside or below the name. Tap an island to read what its symbol means.

![Twenty small ink drawings with their genres: a stiletto for crime, a planet for science fiction, a tower for fantasy, a bat for horror, a heart for romance, an anchor for adventure, an hourglass for history, crossed sabres for war, a balloon for travel, a horseshoe for westerns, a kite for children's books, a jester's cap for humour, a lyre for poetry, a quill for lives, a palette for art, a leaf for nature, a flask for science, a cogwheel for technology, a candle for philosophy and scales for society](docs/genres.png)

The genre comes from the keywords in the book's file, in English, German, French, Spanish or Italian. There is no symbol if no keyword fits, if the book is no longer on the device or in KOReader's history, or if there is no room near its name. If a symbol is wrong or missing, tell KOReader: hold the book in the file browser, choose *Book information*, hold the line *Keywords*, tap *Set custom*, replace the text with the genre, for example *Fantasy*, and tap *Save*.

## Install

**From inside KOReader:** open [App Store](https://github.com/omer-faruq/appstore.koplugin) or [Storefront](https://github.com/ultimatejimmy/storefront.koplugin), look for *portolan*, install it and restart KOReader.

**By hand:** download `portolan.koplugin.zip` from the [latest release](https://github.com/wesleysmyth/portolan.koplugin/releases/latest), unpack it, copy the folder `portolan.koplugin` into `koreader/plugins/` on your device and restart KOReader.

Then open the menu with the tools (the crossed screwdriver and wrench) and choose **Portolan: chart of the books read**. In ZenOS the tools are under the ring at the top, in **KOReader**. You can also put it on a gesture: the action is under *General*.

No books yet? **Show a sample chart** draws the picture above.

## Sleep screen

Switch on **Use as sleep screen** in the same menu. The chart is drawn ahead of time, in the background, after you close a book and once a day. Falling asleep takes no longer than with any other picture. KOReader's sleep screen message would cover the chart, so it is switched off meanwhile. When you switch the chart off, the sleep screen you had before comes back, with its message.

This works where KOReader has a sleep screen of its own: Kobo, Kindle (without advertisements), reMarkable, Cervantes and Sony PRS-T. On PocketBook and Android the device looks after that itself, so the menu doesn't offer it there. You can still look at the chart and save it as a picture.

## On your home screen

If your KOReader starts with [Bookshelf](https://github.com/AndyHazz/bookshelf.koplugin), [Simple UI](https://github.com/doctorhetfield-cmd/simpleui.koplugin) or [ZenOS](https://github.com/xZenLabs/zen-os), the chart can be a card there. It fits itself to the place you give it, and a small one shows only your newest books, a very small one only its name. Tap it to open the whole chart, or move to it with the arrow keys and press Enter.

<img src="docs/home-zenos.png" width="32%" alt="The home page of ZenOS: the time, the date and below them a chart of 2026 with fifteen islands, a whale, a sea serpent and a compass rose"> <img src="docs/home-simpleui.png" width="32%" alt="The home screen of Simple UI: the time, the date and below them a large chart of 2026 with fifteen islands"> <img src="docs/home-bookshelf.png" width="32%" alt="The home screen of Bookshelf: the book being read, and below it a wide, low chart that stands on a wooden shelf like a picture, with five islands">

| Home screen | Where to add the card |
|---|---|
| Bookshelf, 6.1 or newer | In Portolan's menu, tap **Show on the home screen of Bookshelf**. The chart stands on your first shelf with books then, unless that one shows them as a list. To move it or to change its width, hold the button of the shelf and tap **Modules** |
| Simple UI | **Settings → Home Screen → Edit Home Screen Layout → Page 1 (Home) → Add Module → Statistics → Portolan: chart of the books read**. There isn't enough room below **Recent Books**, so remove those with the bin, or tap **Add Page** and put the chart on **Page 2**. On a page with little else it can be larger: hold the chart there and tick **Large** |
| ZenOS | Tap the top of the screen, then the ring, then **Home** and **Widgets**. The page is full at first, so switch something off, for example **Book strip**, then switch on **Portolan: chart of the books read** |

The card is drawn in the background after you have read, and kept, so your home screen doesn't wait for it. It is tested automatically with Bookshelf 7.0.2, Simple UI 3.2.1 and ZenOS 4.4.2. The ways through the menus were tried in KOReader for Linux, with the settings that each of the three starts with. If something looks different on your device, please [tell me](https://github.com/wesleysmyth/portolan.koplugin/issues/new).

## Good to know

- The chart is made from KOReader's own reading statistics, so those have to be switched on. Portolan only reads them, and nothing leaves your device.
- A book gets its island after ten minutes of reading.
- A saved picture has a small line in its lower frame with the address of the web page, so whoever sees it can find out what it is. It is only on saved pictures, never on the chart in KOReader or on the sleep screen. Switch it off with **Web address on saved pictures** in the menu.
- **About Portolan** in the menu shows the version and the address of this page, also as a QR code for your phone.
- A book counts as finished when you mark it as finished in KOReader, or when you have reached its end. If KOReader no longer knows its file, nine tenths of the pages are enough.

## Compatibility

**Reports from real e-readers:** it works great on a Kobo Clara BW, says a reader on [r/koreader](https://www.reddit.com/r/koreader/comments/1yuw9bq/), and on a Kobo Libra Color, says [another](https://github.com/wesleysmyth/portolan.koplugin/issues/1). I haven't tried it on a device myself. It is tested in the official KOReader for Linux, in the versions from v2024.11 to v2026.07.1, at the screen sizes of 6 and 7 inch readers. It is plain Lua and needs no network, so it should run wherever KOReader does. If you use it on a Kobo, Kindle, PocketBook or Android device, please [tell me](https://github.com/wesleysmyth/portolan.koplugin/issues/new?template=device.yml) how long the drawing takes and how it looks. A photo helps most, above all from a Kindle, a PocketBook or an Android reader: I have none of those yet.

## For developers

The drawing is plain LuaJIT without any KOReader code, so it can be tested alone:

```
luajit test/run.lua
```

`test/koreader/run.sh` installs the plugin in a real KOReader on a virtual screen and uses it like a reader would: it reads a book, taps islands, saves pictures, goes to sleep and compares the sleeping screen with the chart, point by point.

The same pen draws GitHub accounts: [Here be repos](https://github.com/wesleysmyth/here-be-repos) turns your repositories into islands, for your profile page.

Licence: [MIT](LICENSE)
