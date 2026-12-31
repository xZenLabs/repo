# v2.8.5 · 2026-12-31

# Whereabouts v2.8.5

**New**
- **Settings → Page View Places** turns the card at the bottom of Page view on or off. It is on at first. When it is off, the map opens where most of the page's places are, and the target button shows them all.

**Changed**
- The on/off settings are in a tidier order.

**Please know**
- These changes were tested in KOReader on a computer. They have not been tried on an e-reader yet.
- There is no new map to download.
- To update, replace the whole `whereabouts.koplugin` folder. Your map, API key and scanned books are kept.

# v2.8.4 · 2026-12-31

# Whereabouts v2.8.4

**Changed**
- When Google refuses an API key, the message now also says so in plain words and what to do about it. Before, it showed only Google's own text about an "OAuth 2 access token". A new key can take a minute to start working.
- When My Atlas is empty, it now says that only places Gemini found come into it, and that places found by **Scan Offline** do not.
- The README says that the API key setting is only there while a book is open.

**Please know**
- These changes were tested in KOReader on a computer, with a stand-in for Google. They have not been tried on an e-reader yet.
- There is no new map to download.
- To update, replace the whole `whereabouts.koplugin` folder. Your map, API key and scanned books are kept.

# v2.8.3 · 2026-12-31

# Whereabouts v2.8.3

**New**
- A book can now be finished when Gemini refuses to read part of it because of what is in it. Before, one refused chapter kept the map at Not Complete for ever.
  - What is refused is asked for again, in smaller pieces, so one chapter does not hold back the others sent with it. Only what Gemini refuses twice by itself is passed over.
  - A chapter that was passed over still gets pins: your device looks in it for places that Gemini found in the other chapters. A place named only in that chapter will be missing.
  - The message at the end says which chapter Gemini would not read. To ask for it again, open it and choose **Scan Chapter**.
  - This can add up to 20 requests to a scan. Past that, it asks you first.
- If Gemini refuses the final check, it is asked once more with only the place names. If it refuses that too, the map is finished without the check, and the message says that a few places may be wrong.
- If Gemini refuses a picture of the book's own map, that picture is left out and the scan goes on.

**Fixed**
- An unreadable answer from Gemini no longer ends the scan while other chapters are still waiting to be sent.
- In Japanese, Chinese and Korean, messages that count something now show the right number instead of always 1.

**Please know**
- These changes were tested in KOReader on a computer, with stand-in Gemini answers. They have not been tried on an e-reader or with real Gemini answers yet.
- There is no new map to download.
- To update, replace the whole `whereabouts.koplugin` folder. Your map, API key and scanned books are kept.

# v2.8.2 · 2026-12-30

# Whereabouts v2.8.2

**Fixed**
- In a long chapter, a place Gemini passed over near the start and placed further on is now known from where the text first names it. Before, Spoiler Guard hid it until the later passage. Books you have already scanned need a new scan for this one.
- A big city named together with a known place of the same country, as in "Leeds and London", now counts as a place without "in" or "to" before it.
- An invented place goes to the county the book itself names right after it, as in "Casterbridge, Dorset", when it was pinned somewhere else. The final check no longer takes such a place off the map for a wrong pin.
- The last two also put right books you have already scanned, when you open their map.

**Changed**
- KOReader's log (`crash.log`) now has a line for every Gemini request of a scan: the model, what it was for and whether it was answered. It helps when Google says that a daily limit is reached. Your key and the book's text are not in these lines.

**Please know**
- These changes were tested in KOReader on a computer, with stand-in Gemini answers. They have not been tried on an e-reader or with real Gemini answers yet.
- There is no new map to download.
- To update, replace the whole `whereabouts.koplugin` folder. Your map, API key and scanned books are kept.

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
