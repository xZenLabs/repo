# v2.7.2 · 2026-12-26

# Whereabouts v2.7.2

**Scanning**
- Fixed: Hell, Heaven and other names of the afterlife were pinned to real towns, such as Hell in Michigan. Now they are left off the map, unless the book clearly means a town ("Hell, Michigan"). **Scan Book Offline** never pins them; to add such a town yourself, select its name and choose **Show on Map**.
- Fixed: a book whose last pages list the publisher's addresses could get stuck at 90%, because the final check's answer was turned down. New scans also skip pages called "About the Publisher".
- Fixed: when the final check found a pin in the wrong spot, the passages went off the map with it. Now they move to the right pin, if the book clearly has one.

**Please know**
- Maps you already have stay as they are. To take a wrong afterlife pin off an older map, scan its chapter again, or hide the place from the map.
- A book stuck at 90% needs one more request: open it and choose **Scan Book for Places**.
- The fixes were tested in KOReader's code on a computer, with real books and stand-in Gemini answers. They have not been tried on an e-reader or with real Gemini answers yet.
- There is no new map to download.
- To update, replace the whole `whereabouts.koplugin` folder. Your map, API key and scanned books are kept.

# v2.7.1 · 2026-12-24

# Whereabouts v2.7.1

**Coordinates**
- Fixed: if a book's scan was deleted on one device, and something was then added to its map there before it had synced, the new map could replace the book's full map on your other devices without asking. Now you are asked which map to keep.

**Please know**
- If you use Coordinates, please update on every device. Nothing changes if you don't use it.
- The fix was tested in KOReader's code on a computer with a stand-in sync server. It has not been tried on an e-reader yet.
- There is no new map to download.
- To update, replace the whole `whereabouts.koplugin` folder. Your map, API key and scanned books are kept.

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
