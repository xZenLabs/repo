# v2.4.0 · 2026-12-18

**Opening the map**
- New setting **Map Opens On**: Default, Page, Chapter or Book. Default works as before: the map opens on the page, or on the chapter or the whole book when there is nothing to show. Page, Chapter or Book always opens on that view.
- On a page or in a chapter that names no places, the map now shows the last place mentioned even when it was in an earlier chapter. Before, it only looked back ten pages and otherwise went to another view.

**Places**
- **Change Symbol**: a place shown with the square Other symbol can be given another one, such as City or Town. Edit the place and choose Change Symbol. Only Other places can be changed, and your choice is kept if you scan again.
- A name that comes straight after a dash or a curly quote, such as "across town—Miller Flats", is no longer missed. Names followed by Flats, Heights, Meadows, Butte, Ridge or Hollow are now taken as places.

**Please know**
- This version was tested in KOReader on a computer, with made-up answers in place of Gemini's. It has not been tried on an e-reader or with a real scan yet.
- A place that was missed before comes back after a new scan of its chapter: open the chapter and choose More Scans → Scan Chapter.
- There is no new map to download.
- To update, replace the whole `whereabouts.koplugin` folder. Your map, API key and scanned books are kept.

# v2.3.0 · 2026-12-17

**Scanning**
- The menu shows how much of a book is done, such as "Scan Book for Places (45%, Not Complete)". It reaches 100% only when every chapter is scanned, the places are checked, and they are pinned on the book's own maps.
- Tap the scan in the menu while it runs to see its progress, the chapters it is working on and what it is waiting for, with Stop Scan, Refresh and Close.
- Places are now pinned on a book's own maps by themselves at the end of a scan, or when you add a map to a scanned book. The estimate before a scan includes these requests, 1 per map.
- If something is missed or Google stops the scan, the message starts with how much is done and has a Scan Again button.
- The first time you open the map for a book, it offers to scan it. A finished scan asks whether to open the map or keep reading.
- When Google is busy, the scan tries again after 15, 30 and 60 seconds, instead of a minute each time.
- Google's own messages are shown as they are.

**Scans without internet**
- Scan Book Offline and Scan Chapter Offline, under More Scans, find names from the map's own place list. They need no internet and no Gemini API key. They miss places and make more mistakes, so their places are marked "Offline match, not checked by Gemini". Where Gemini has scanned a chapter, its places are shown instead.

**Missing and wrong places**
- A place named only in a heading, or in a passage Gemini quoted without the name, is no longer lost.
- A small lake, pass, fort, mission or historic site is no longer matched to one of the same name far away.

**Menu**
- Scan Chapter is now under More Scans. This Book holds Book's Maps and Where It's Set.
- Gemini Models is no longer in Settings: every scan uses the models Whereabouts is made for.
- The world map is in Settings only when there is one to download or update. Its version is in About.

**Please know**
- This version was tested in KOReader on a computer, with made-up answers in place of Gemini's. It has not been tried on an e-reader or with a real scan yet.
- Books you have already scanned keep their places. To look for a missing place again, open its chapter and choose More Scans → Scan Chapter.
- There is no new map to download.
- To update, replace the whole `whereabouts.koplugin` folder. Your map, API key and scanned books are kept.

# v2.2.2 · 2026-12-16

**Missing places**
- Towns that a book calls by a shortened name are easier to find. If the book says "East Glacier", a scan now offers Gemini East Glacier Park Village in Montana. Before, it offered only "Glacier", a town in Washington state.

**Please know**
- Books you have already scanned keep their old results. To look for a missing place again, open its chapter and choose This Book → Scan This Chapter.
- Gemini can still miss a place. You can add one yourself: select its name in the book and choose Show on Map.
- This change was tested in KOReader on a computer, not yet on an e-reader.
- There is no new map to download.
- To update, replace the whole `whereabouts.koplugin` folder. Your map, API key and scanned books are kept.

# v2.2.1 · 2026-12-16

**Missing places**
- Places that Gemini had found could be left off the map without a word. That no longer happens when:
  - the book prints the name in capitals, as in a chapter heading;
  - Gemini gives a longer name than the book does, such as "East Glacier Park" or "Browning, Montana" where the book says "East Glacier" or "Browning".
- With Spoiler Guard on, a place now shows from the page that first names it. Before, it could stay hidden until a later mention.

**Please know**
- Books you have already scanned keep their old results. To bring back a missing place, open its chapter and choose This Book → Scan This Chapter, or scan the whole book again.
- These fixes were tested in KOReader on a computer, not yet on an e-reader.
- There is no new map to download.
- To update, replace the whole `whereabouts.koplugin` folder. Your map, API key and scanned books are kept.

# v2.2.0 · 2026-12-16

**Map screen**
- The symbols under the map, and their words, are bigger and easier to read. The line under the map takes extra height only when the symbols need two rows.
- **A scale**, in kilometres and miles, on the world map. Turn it off under Settings → Scale.
- Places whose spot is approximate have a dashed ring and a smaller symbol, so guesses look like guesses.
- On a page that names no places, a small card says which place was mentioned last, and goes by itself. Turn it off under Settings → Last Place Mentioned.
- **Page**, **Chapter** and **Book** can always be tapped, also when there are no places to show.

**List of Places**
- Opened from the map, it starts on the same view as the map: page, chapter or book.

**Please know**
- Tried on a Kindle Paperwhite 4 and tested in KOReader on a computer. Not tested on Kobo or Android.
- There is no new map to download, and no need to scan your books again.
- To update, replace the whole `whereabouts.koplugin` folder. Your map, API key and scanned books are kept.
