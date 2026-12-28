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

# v0.3.0 · 2026-12-27

Suggested by a reader on r/koreader: books by the same author can now lie together on the chart.

Switch on **Keep an author's books together** in the Portolan menu. Then an author's islands are neighbours, with the books of a series side by side. The book you read last still comes last, so the ship stays at the end of the voyage. The sleep screen follows the switch.

It is off by default. As long as it is off, your chart looks exactly as before, and either way every island keeps its shape.

**Install or update:** from App Store or Storefront inside KOReader (look for *portolan*), or unpack `portolan.koplugin.zip` into `koreader/plugins/` and restart KOReader.

Tested in the official KOReader v2026.07.1 for Linux, not yet on a real e-reader. If you try it on yours, please [tell me](https://github.com/wesleysmyth/portolan.koplugin/issues) how long the drawing takes and how it looks.

# v0.2.0 · 2026-12-27

Pictures you save now say where they come from: one small line with the address of the [web page](https://wesleysmyth.github.io/portolan.koplugin/) in the lower frame, like the printer's name on an old map.

- It is only on saved pictures, never on the chart in KOReader or on the sleep screen
- The picture keeps the size of your screen, so it still fits as a sleep picture on PocketBook and Android
- Don't want it? Switch off **Web address on saved pictures** in the Portolan menu

Nothing else has changed. Your islands look the same as before.

**Install or update:** from App Store or Storefront inside KOReader (look for *portolan*), or unpack `portolan.koplugin.zip` into `koreader/plugins/` and restart KOReader.

Tested in the official KOReader v2026.07.1 for Linux, not yet on a real e-reader. If you try it on yours, please [tell me](https://github.com/wesleysmyth/portolan.koplugin/issues) how long the drawing takes and how it looks.

# v0.1.0 · 2026-12-26

The first version. It draws the books you have read as an old sea chart, from KOReader's own reading statistics.

- One chart for each year, with a second sheet when a year has many books
- Each book is an island that keeps its shape: size = pages, dotted line = your way through it, small tents = days of reading, cross = finished, wreck = on hold
- Can be the sleep screen on Kobo, Kindle (without advertisements), reMarkable, Cervantes and Sony PRS-T
- Saves charts as pictures

**Install:** from App Store or Storefront inside KOReader (look for *portolan*), or unpack `portolan.koplugin.zip` into `koreader/plugins/` and restart KOReader.

Tested in the official KOReader v2026.07.1 for Linux, not yet on a real e-reader. If you try it on yours, please [tell me](https://github.com/wesleysmyth/portolan.koplugin/issues) how long the drawing takes and how it looks.
