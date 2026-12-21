# v2.6.1 · 2026-12-21

# Whereabouts v2.6.1

Mostly fixes to what was new in 2.6.0.

**Sleep screen**
- On a Kindle with ads, **Map Sleep Screen** is offered again, and the map is shown instead of Amazon's sleep screen while it is on.
- With no book open, the sleep screen shows the last book's map, or My Atlas when that book is gone.
- KOReader no longer crashes if the device goes to sleep, or you close the picture, just as the Endpaper Map or a book's own map is coming up.

**Your books**
- A book's scan now goes along when you rename, move or copy the book in KOReader, and is found when you change where KOReader keeps its book data.
- Deleting a book in KOReader deletes its scan too. Deleting a PDF no longer deletes the scan of an EPUB with the same name.
- My Atlas shows the books on this device. The places of a deleted book come back if you put the book back, or turn on the new setting **Keep Deleted Books in My Atlas** to always see them.

**Coordinates**
- Some quotes went missing when a map came from another device. They come back the next time you open the book.
- Syncing a long book no longer freezes the page for a few seconds.
- You are no longer asked to choose between two maps that are the same.
- My Atlas now ends up the same on every device, also for a finished book you change later.

**Spoiler Guard**
- A quote that goes on after your page is not shown until you get there.

**Gestures**
- New under KOReader's gestures: **Whereabouts: Open Menu**, **My Atlas**, **Spoiler Guard On/Off** and **Sync Coordinates**.

**Please know**
- This version was tested in KOReader on a computer, with made-up answers in place of Gemini's. It has not been tried on a Kobo or an Android device, so reports are very welcome.
- There is no new map to download.
- To update, replace the whole `whereabouts.koplugin` folder. Your map, API key and scanned books are kept.

# v2.6.0 · 2026-12-21

**Coordinates: the same maps on all your devices**
- Scan a book on one device and its map comes to your others. Choose Settings → Coordinates (Sync Devices) → Get Coordinates, and type the code on the other device. It is off until you do this, and needs no account.
- What is sent is locked with your code before it leaves the device. The book's text, the quotes and your Gemini key are never sent. The [README](https://github.com/kar1walsh/whereabouts.koplugin#what-is-sent-if-you-use-coordinates) says exactly what is sent, where it goes and how to erase it.

**My Atlas**
- A world map of the countries, capitals, cities and towns from all your scanned books, as far as you've read them, with a list you can filter.

**Sleep screen**
- The map now moves with the story and shows a line from the book. Or it shows My Atlas, at another place each time.
- Endpaper Map: when you finish a scanned book, a map of all its places comes up once and is saved as a picture.

**Places and books**
- Hide from Map keeps a place off the map.
- The map always uses the book's own name for a place; its card shows today's name.
- Places a scan passed over are filled in, also for books you've already scanned.
- Spoiler Guard is now on for fiction and off for history, until you change it for a book. A scan works out which it is.
- Hold a map in the Maps list to make it the one a book opens on.

**Please know**
- Coordinates, My Atlas and the sleep screens were tried on two Kindles. The last fixes were tested in KOReader on a computer only. It has not been tried on a Kobo or an Android device, so reports are very welcome.
- The history or fiction guess is new. If it is wrong, change it under This Book → Book Type.
- Coordinates needs the same book file on each device.
- There is no new map to download.
- To update, replace the whole `whereabouts.koplugin` folder. Your map, API key and scanned books are kept.

# v2.5.0 · 2026-12-18

**Map Sleep Screen**
- New setting under Whereabouts → Settings, off until you turn it on. When the device sleeps, it shows the book's map with its places up to your page, and a strip below with the cover, title, chapter, "Chapter 14 of 40", how far you are and a progress bar.
- It is always the whole book's map, and never shows places further on, even with Spoiler Guard off. A book with no places yet gets a plain map.
- Nothing is sent: it only uses places already found. On power off or restart, for a book you've excluded from sleep screens, or if anything goes wrong, KOReader's own sleep screen is shown.
- On a Kindle with ads, Amazon shows its own sleep screen instead.

**Please know**
- Tested on a Kindle Paperwhite 4 and in KOReader on a computer.
- The chapter count is the entries of the book's own table of contents, so title and contents pages count too.
- There is no new map to download.
- To update, replace the whole `whereabouts.koplugin` folder. Your map, API key and scanned books are kept.

# v2.4.2 · 2026-12-18

**The map**
- Where the whole world is narrower than the screen, a place that shows twice, such as Yokohama at both edges, is named only once, nearest the middle. The other copy is a small dot.

**Also new since 2.4.0** (2.4.1)
- A ship named after a place, a person with a title such as "Lord Albemarle", or an ocean that Gemini puts far inland is no longer put on the map. This works on new scans; a book scanned before keeps its places until you scan it again, or you can remove a wrong place yourself: tap it, then Edit → Remove from This Book.

**Please know**
- This version was tested in KOReader on a computer, with made-up answers in place of Gemini's. It has not been tried on an e-reader or with a real scan yet.
- There is no new map to download.
- To update, replace the whole `whereabouts.koplugin` folder. Your map, API key and scanned books are kept.

# v2.4.1 · 2026-12-18

**Fewer wrong places**
- A ship named after a place, such as the steamer *China* in Around the World in Eighty Days, is no longer put on the map as that place.
- A person with a title, such as "Lord Albemarle", is no longer put on the map. Places like "Lord Howe Island" still are.
- An ocean or sea that Gemini puts far inland is left off the map, and an ocean is never matched to a town or county of the same name, such as Atlantic County.

**Please know**
- These checks work on new scans. A book scanned before keeps its places until you scan it again, or you can remove a wrong place yourself: tap it, then Edit → Remove from This Book.
- This version was tested in KOReader on a computer, with made-up answers in place of Gemini's. It has not been tried on an e-reader or with a real scan yet.
- There is no new map to download.
- To update, replace the whole `whereabouts.koplugin` folder. Your map, API key and scanned books are kept.
