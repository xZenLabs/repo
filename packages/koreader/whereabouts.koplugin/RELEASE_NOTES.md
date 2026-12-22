# v2.6.4 · 2026-12-22

**World map**
- **+** and **−** zoom in smaller steps: three taps now cover what one did. Pinching with two fingers still moves as far as before.
- You can zoom in 4 times closer, which pulls apart places that are near each other, such as parts of a city. The closest zooms enlarge the most detailed map there is, so they show no more detail, and the map's own lettering gets large.
- The first tap of **+** moves towards the book's places in a small step too, instead of jumping to them.

**Please know**
- This version was tested in KOReader on a computer. It has not been tried on a Kobo or an Android device, so reports are very welcome.
- There is no new map to download.
- To update, replace the whole `whereabouts.koplugin` folder. Your map, API key and scanned books are kept.

# v2.6.3 · 2026-12-22

**Scanning**
- **Auto Scan**, under **More Scans**, scans each new book by itself the first time you open it, in the background while you read. It is off until you turn it on.
- It sends the book's text to Google with your own API key, without asking first, and uses your requests.
- Books you opened before are not scanned by themselves.
- Without Wi-Fi it waits. If you close the book before the end, it goes on the next time you open it. If you stop the scan, or it fails, it does not start again by itself.
- With Coordinates, it first checks whether another of your devices has scanned the book.

**Please know**
- This version was tested in KOReader on a computer. It has not been tried on a Kobo or an Android device, so reports are very welcome.
- There is no new map to download.
- To update, replace the whole `whereabouts.koplugin` folder. Your map, API key and scanned books are kept.

# v2.6.2 · 2026-12-21

# Whereabouts v2.6.2

**My Atlas**
- New page **Settings → Atlas Settings**, under Map Sleep Screen.
- **Places to Show**: choose which of towns, cities, capitals and countries My Atlas shows.
- **Finished Books Only**: leaves out the books you are still reading. A book counts as finished when you reach its last chapter, or mark it as finished in KOReader.
- **Keep Deleted Books in My Atlas** is now on this page too.
- These also apply to My Atlas as a sleep screen. Nothing is deleted: what you leave out comes back when you turn it on again.

**Please know**
- This version was tested in KOReader on a computer. It has not been tried on a Kobo or an Android device, so reports are very welcome.
- There is no new map to download.
- To update, replace the whole `whereabouts.koplugin` folder. Your map, API key and scanned books are kept.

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
