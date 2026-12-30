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

# v0.4.1 · 2026-12-28

One small addition: **About Portolan** in the Portolan menu. It shows which version you have, the address of this project and the address of the [web page](https://wesleysmyth.github.io/portolan.koplugin/) that draws the chart in a browser. Tap **Show a QR code** and scan it, and your phone opens Portolan's page on GitHub without any typing.

That should help when something goes wrong, or when you'd like to show how the chart looks on your screen. [Reports and photos from real e-readers](https://github.com/wesleysmyth/portolan.koplugin/issues/new?template=device.yml) are very welcome.

Nothing else has changed since 0.4.0.

**Install or update:** with the App Store or Storefront plugin in KOReader (look for *portolan*), or unpack `portolan.koplugin.zip` into `koreader/plugins/`. Then restart KOReader.

# v0.4.0 · 2026-12-28

Two new things for your chart. Both are switches in the Portolan menu and off at first, so your chart stays as it is until you want them.

**A symbol for each book's genre.** A reader asked for it. Twenty small ink drawings can stand near the names: a stiletto for crime, a planet for science fiction, a balloon for travel, a bat for horror and so on. Tap an island to read what its symbol means.

![The twenty symbols with their genres, from crime and science fiction to philosophy and politics](https://raw.githubusercontent.com/wesleysmyth/portolan.koplugin/v0.4.0/docs/genres.png)

The genre comes from the keywords in the book's file, in English, German, French, Spanish or Italian. I tried the English words on the library entries of about 78,000 real books. A book gets no symbol if no keyword fits, if there is no room near its name, or if it is no longer on the device or in KOReader's history.

If a symbol is wrong or missing, hold the book in the file browser, choose *Book information*, hold the line *Keywords* and tap *Set custom*. Replace the text with the genre, for example *Fantasy*, and tap *Save*.

**The route from book to book.** That was a reader's idea, too. A dotted line leads over the sea from each book to the next, in the order in which you read them. It sails around islands, names and sea serpents. The route takes extra time to draw: on my test machine a chart takes one and a half to three and a half times as long with it, and a full one with 32 books takes the longest.

Both are on the [web page](https://wesleysmyth.github.io/portolan.koplugin/), too. There the genre comes from your shelves on Goodreads, your tags on StoryGraph, the subjects at LibraryThing or a column *Genre* in a table of your own. For any other book you choose it in the list.

I still haven't been able to try Portolan on a real e-reader myself. If you use it on one, please [tell me how it runs](https://github.com/wesleysmyth/portolan.koplugin/issues/new?template=device.yml).

**Install or update:** with the App Store or Storefront plugin in KOReader (look for *portolan*), or unpack `portolan.koplugin.zip` into `koreader/plugins/`. Then restart KOReader.

# v0.3.1 · 2026-12-28

Closing a book should be smoother when the chart is your sleep screen.

After you close a book, Portolan draws the sleep screen again in the background. The drawing always left room to turn a page, but saving the picture didn't: KOReader's own way of writing a PNG packs the whole screen in one go. At the size of a 7 inch screen that was by far the longest time KOReader didn't respond: 250 to 800 ms on my test machine, and probably more on an e-reader. Portolan now packs the picture itself, a few rows at a time. In the same test the longest such pause is now 80 to 125 ms.

The pictures are the same, point for point. The files are a little larger, 7% in my test.

The automatic tests now run at the screen sizes of 6 and 7 inch readers. If you use Portolan on a real one, please [tell me](https://github.com/wesleysmyth/portolan.koplugin/issues) how long the drawing takes and how it looks.

**Install or update:** from App Store or Storefront inside KOReader (look for *portolan*), or unpack `portolan.koplugin.zip` into `koreader/plugins/` and restart KOReader.
