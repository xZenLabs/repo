# v2.7.0 · 2026-12-23

# Whereabouts v2.7.0

**Coordinates**
- **Sync All Books** syncs the maps of every book on the device at once, instead of one book at a time as you open them. With no book open, it is under **Tools → Whereabouts** in KOReader's main menu; in a book, under **Settings → Coordinates**. There is a gesture for it too.
- It runs in the background, so you can keep reading, and open or close books. Choose it again to see how far it is or to stop it. If Wi-Fi goes, it waits and carries on when Wi-Fi is back.
- Books you haven't opened yet get their maps too, and KOReader still shows them as new.
- When a map was changed on two devices, the question which one to keep now says whether each is **Pinned** (Gemini has scanned the book) or **Unpinned**, and counts only the places the map shows.
- Fixed: a map copied onto a device by hand, or the map of a book that was deleted and put back, was not synced.

**My Atlas**
- **My Atlas** also opens without a book, under **Tools → Whereabouts** in KOReader's main menu.

**Please know**
- Sync All Books was tested between two Kindles, and in KOReader on a computer. It has not been tried on a Kobo or an Android device, so reports are very welcome.
- Install this version on each device you want to use Sync All Books on. Coordinates you already have keep working.
- There is no new map to download.
- To update, replace the whole `whereabouts.koplugin` folder. Your map, API key and scanned books are kept.

# v2.6.5 · 2026-12-22

**My Atlas**
- A new **shuffle** button (two crossing arrows) goes to a random place from your books, close up, with a card like the sleep screen's: the place, a quote and the book it is in. A place with no quote comes with its name and book.
- Every place comes up once before any comes again. It picks from the places that Atlas Settings show.
- Tap the card, or the button again, for another place. Drag the map, or tap beside the card, to put it away.

**Please know**
- This version was tested in KOReader on a computer. It has not been tried on a Kobo or an Android device, so reports are very welcome.
- There is no new map to download.
- To update, replace the whole `whereabouts.koplugin` folder. Your map, API key and scanned books are kept.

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
