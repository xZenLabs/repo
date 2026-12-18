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
