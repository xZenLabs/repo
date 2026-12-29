# v2.8.1 · 2026-12-28

**New**
- **Several places on a page**: the map's **Page** view now opens on the first place the page names, with a card at the bottom ("1 of 3 on this page"). Tap its arrows or swipe across it for the next place, and tap the name for its details.
- **Fewer messages while you read**: a scan runs in the background without opening a progress screen or saying that it is trying again. One message comes up at the end: that it has finished, or why it could not be completed. To see how a scan is going, tap **Scan Book for Places** while it runs.

**Fixed**
- A place could be missing in one chapter although Gemini had placed it, when nothing in that chapter's text, such as "in" or "to" before the name, showed that it was a place. If another chapter shows it, it now counts in both. Books you have already scanned are put right when you open their map, with no new scan.
- With Spoiler Guard on, a place named on your page could be left out when the sentence the scan saved for it came later. It is now shown, without that sentence.

**Please know**
- These changes were tested in KOReader on a computer, with stand-in Gemini answers. They have not been tried on an e-reader or with real Gemini answers yet.
- There is no new map to download.
- To update, replace the whole `whereabouts.koplugin` folder. Your map, API key and scanned books are kept.

# v2.8.0 · 2026-12-26

**New**
- **Guided first setup**: if you have no API key yet, Whereabouts takes you through the world map, the key and a first scan, one step after the other. **Not Now** leaves it.
- **Place cards** show the whole sentence a place comes from, read from your own book, and a short chapter name such as "Chapter X". Books you have already scanned get this too, with no new scan. With Spoiler Guard on, a sentence that runs past your page stays short.

**Fixed: scanning**
- A new scan of a finished book that failed at once showed it as 0% done.
- A scan stopped when the device went to sleep. It now carries on after it wakes and has Wi-Fi.
- An Auto Scan that failed once was never tried again. It now gets up to 3 tries.
- With no API key, you were only told where to add one. There is now an **Enter Key** button.

**Fixed: saving and syncing**
- A damaged book file left nothing able to be saved. The last good copy is now used.
- Choosing a place for a name could be lost if another device's map arrived meanwhile.
- A connection dropping just after a map was sent could wrongly ask which map to keep.
- A half-scanned long chapter sent its quotes, encrypted, when syncing. Quotes stay on the device.
- A map too large to sync said to check Wi-Fi. It now says what is wrong.

**Fixed: map and sleep screen**
- On a KOReader too old to unpack the world map, it was downloaded and then deleted as damaged. You are now told to update KOReader first.
- A slow drag of the map was ignored.
- The map sleep screen showed finished or on-hold books that KOReader is set to hide.
- With **Show My Atlas** as the sleep screen, deleting the last book gave the ordinary sleep screen.

**Menus**
- The two offline scans are now one, **Scan Offline**.
- The My Atlas sleep screen settings show only while My Atlas is the sleep screen.

**Please know**
- These changes were tested in KOReader on a computer, with stand-in Gemini answers, a pretend map download and a pretend sleep. They have not been tried on an e-reader or with real Gemini answers yet.
- There is no new map to download.
- To update, replace the whole `whereabouts.koplugin` folder. Your map, API key and scanned books are kept.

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
