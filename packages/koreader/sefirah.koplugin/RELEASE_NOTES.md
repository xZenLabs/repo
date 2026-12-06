# v1.8.1 · 2026-12-06

### Fixes
- **Warmth by swipe**: swiping along the right edge did almost nothing on many e-readers (Kobo, Kindle) while the bubble showed a high percentage. Warmth is now set correctly and the bubble shows the value actually applied. On older e-readers without a light mixer, the light is turned on when needed.

### Info
- **Physical buttons**: confirmed on Kobo Libra 2 and Kindle Voyage. On the Kindle Voyage you also need to install the KOReader patch `2-voyage-pagekeys` (without it, the buttons don't work anywhere in KOReader).

# v1.8 · 2026-12-06

### New
- **Royal Road: chapter comments**: the panel now shows comments (10 per page, "Load more" button). Swipe left/right to change page, swipe down to close.
- **Royal Road: replies (threads)**: replies appear under each comment, indented (3 levels max). New "Comment replies" setting: all, first 3, or none.
- **Download symbol**: downloaded chapters are prefixed with "↓" in the chapter list, so you can see at a glance which ones are available offline. Chapters exported to EPUB keep their "⇩".
- **Check downloaded chapters**: in a manga's actions, detects truncated pages (grey areas) and empty files, then lets you re-download only the damaged chapters. For novels, checks that chapters aren't empty.
- **Brightness and warmth by swipe**: in the readers (novel and manga), swipe up/down along the left edge to adjust brightness, along the right edge for color temperature (otherwise brightness too). The value is shown while you swipe. Can be turned off in Settings.
- **Physical buttons**: page-turn buttons now work in lists and screens, and move on to the next chapter at the end of a chapter. Support to be confirmed on Kobo Libra / Kindle Signature, Voyage, Oasis.
- **Grid size**: Settings › Covers › columns (2-4) and rows (1-4) for Library and Browse.
- **List mode**: Settings › Covers › "List mode", for Library and Browse (separate settings). One row per title with a thumbnail, source, chapter count and download progress, instead of the grid.
- **Page indicator**: "Page N / M" (Library, tap to jump) and "Page N" (Browse). Can be turned off.
- **Search all sources**: matches "Sailormoon" → "Sailor Moon", partial titles and small typos; best matches first. "*" accepted.
- **Search by author**: "Author" button in global and per-source search (dedicated search on Royal Road).
- **Language filter**: "Multilingual" is now a category of its own (last in the list). Multilingual sources no longer show up under every language, only when "Multilingual" is checked.
- **Recent reads**: works read without being in your library appear in a separate history, without being added to the Library. On your profile card you choose to show your recent reads or your favorite books (Settings › Profile books). Other players' profiles also show their recent reads.
- **Ranking**: 10 players per page (swipe to change page), faster to open.
- **Downloads screen**: Novels / Manga tabs, download settings in the ⋮ menu, opens directly on the page of the latest download. It has its own entry in the More tab, separate from "Settings".

### Fixes
- **Royal Road**: chapter comments were always empty (the site now uses the `commentsLegacy` endpoint).
- **Manga download queue**: manga downloads now appear in the queue (progress, pause, reorder, cancel) and no longer trigger a popup for every new chapter (discreet notifications, can be turned off in Downloads › Settings).
- **More reliable downloads**: a page that arrives cut off is retried instead of being saved as complete.
- **Storage full**: clear (translated) message when the device runs out of space; the queue stops instead of retrying in a loop. The "X / Y chapters downloaded, Z failed" message is also translated.
- **"Clear finished"** now also removes blocked or empty tasks from the queue.
- **Less lag while reading**: downloads run at low priority; while a reader is open, fewer parallel images and a pause between chapters (toggle: "Slow down while reading").
- **Wi-Fi**: a deliberate action (manual add, "Retry", "Resume") while offline offers to turn Wi-Fi on. Auto-resume and read-ahead downloads never turn it on by themselves.
- **Exported EPUBs**: when you close an EPUB exported by Sefirah, the chapter you reached is reported back to the plugin again (reading resume).
- **Library after an update**: novels and manga no longer end up mixed on a single page while sources are not reinstalled yet (the type is read from the cached catalogue, then remembered for each title).
- **Profile picture**: the profile screen opens faster.

# v1.7 · 2026-11-22

New

Progress centre: four tabs (Progression, Quests, Ranking, Achievements). Guided tour on first opening, replayable with the "i" button. Unique public username, required to appear in the ranking. Profile picture chosen from your e-reader or online. Podium and recent reads.
Recent reads: your profile shows covers of your latest books under your stats.
Reading settings: new panel for font, size, line spacing, width and margins (Small, Medium, Large). Settings are saved in KOReader.

Fixes

Beast Novels: Premium chapters are no longer listed. "Chapter N" labels are translated.
Freezes when changing chapter: automatic translation no longer runs while reading. It happens during download or in the background. Without background tasks, the original text is shown with a message instead of freezing.
Manga batch download: chapters are saved as page images (CBZ). Before, the progress bar moved without saving anything.
Translations: missing messages added in all languages.

# v1.6.1 · 2026-11-10

### Fixes
- **Library**: manga you've read or downloaded now show up in the Manga tab, no need to add them to favourites. Ones you'd already started are picked up the first time you open the library (the exact title comes back when you open the manga's page).
- **Sleep**: after your e-reader goes to sleep, you no longer have to restart it to reopen the plugin.

### New
- "Manga · Auto-add to library" option in Settings, to turn this off.

# v1.6 · 2026-11-08

### New

- **10 new extensions**: NovelFull, NovelNinja, BeastNovels, Blume-Verse, Azora Manga, Cenele, RewayahFans, SeaNovel, IxDzs8, Linovelib
- **Reading speed (words/min)**: measured while reading in the built-in reader, from pages actually read (not a sleeping device, not a skimmed page). Details in the progress centre, can be turned off in Settings.
- **Leaderboard**: your stats (pages read, chapters, streak, words/min) are shown in the ranking and in a friend's menu.
- **Novel reader**: option to hide the chapter title (the back arrow and the gear stay, the text gets the room). Asked on first opening, changeable in Settings and in the reading settings.
- **Chapter list**: opens on the page of the chapter you are reading (option in Settings).

### Changes

No more sources bundled in the plugin: all of them are downloaded from Sefirah Source Hub (Sources tab › “Refresh the catalogue”, Wi-Fi required). The plugin is much lighter. Sources already on your e-reader keep working. Catalogue icons show up right in the Sources tab, and sources you had installed are restored automatically when the catalogue refreshes (if a plugin update wiped them).
