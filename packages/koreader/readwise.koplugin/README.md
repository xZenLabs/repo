# Readwise Reader for KOReader

A KOReader plugin that puts your [Readwise Reader](https://readwise.io/read) library on a jailbroken Kindle (or any device running KOReader). It does these things:

- **Downloads** documents from Inbox / Later / Shortlist (and Archive, if you turn it on) for offline reading. Articles become clean HTML files with their images, and Readwise's preview image becomes the cover you see in the file browser. PDFs and EPUBs are downloaded as the original files.
- **Archives or moves** documents in Readwise from the Kindle.
- **Syncs reading progress** both ways. The first time you open an article, it resumes where you left off in Reader. After that, if you've read on in Reader or on another device, it asks whether to go to that position, both when you open the article and when the Kindle wakes up with it open. When you close it or the Kindle goes to sleep, your Kindle position is sent back.
- **Adds KOReader collections** for each location ("Readwise · Later") and each Readwise tag ("Readwise · #news"), and one for your PDFs and EPUBs ("Readwise · Books"), kept in the same order as Readwise.
- **Sends highlights and notes** you make in KOReader to Readwise. They're attached to the Reader document when the text matches exactly; otherwise they go in as normal Readwise highlights.
- **Adds links to Reader**: tap a web link in an article or book, then **Add to Reader** (saved to your default location in Reader) or **Add to Reader Shortlist**. A link that's already in Reader isn't added twice, but Reader moves it to that location again.

Anything you do offline is queued and sent the next time you're online.

This repository also has a second, separate plugin, **Books to Readwise** (`bookstoreadwise.koplugin`, called Readwise Books up to version 1.15.0). It sends the reading sessions KOReader records for your *books* to Readwise Books, see [below](#books-to-readwise-plugin). Install either one or both: with both, they share one **Readwise** menu and one **Sync now**.

> This is an unofficial, community plugin. It isn't made by or affiliated with Readwise. It uses Readwise's public API with your own access token.

## Install

1. Download `readwise-koplugin.zip` from the [latest release](../../releases/latest) and unzip it.
2. Connect the Kindle over USB.
3. Copy the `readwise.koplugin` folder to `koreader/plugins/` on the Kindle, so you end up with `/mnt/us/koreader/plugins/readwise.koplugin/main.lua`. For the Books to Readwise plugin, copy `bookstoreadwise.koplugin` the same way. Leave out `readwisebooks.koplugin`: it's a copy of the same plugin that's only there for updating from version 1.15.0 or earlier.
4. Eject the Kindle, then restart KOReader (top menu › ⚙ Tools › Exit › Restart KOReader).

### Updating

From version 1.8.0 on, go to **Tools › Readwise › Check for updates** (**Readwise Reader** if you don't have Books to Readwise) with Wi-Fi on. It shows what's new, and after you confirm, it updates Readwise Reader and Books to Readwise (whichever of the two you have) and offers to restart KOReader. Your settings, token and documents aren't touched.

It only checks when you tap it. The download comes from this repository's latest release and is checked against GitHub's checksum. Both plugins are replaced together: if anything fails, the versions you had are put back. If you only have Books to Readwise, or to update from a version before 1.8.0, copy the plugins over USB as above.

**From version 1.15.0 or earlier:** the second plugin was called Readwise Books then, in the folder `readwisebooks.koplugin`. After the update and a restart, it renames its folder to `bookstoreadwise.koplugin` and asks you to restart KOReader once more (on Android, close KOReader and open it again). Your settings, matches, gestures and the record of what was already sent are kept. If the folder can't be renamed, the plugin goes on working from the old one.

If you copy the new folder over USB and the old one is still there, the old one is renamed to `readwisebooks.koplugin.old`, so that your reading isn't sent twice, and you're asked whether to delete it.

There's another author's plugin that is also called Readwise Books and also uses the folder `readwisebooks.koplugin`. It's never changed or updated from here. It sends the same reading to Readwise and uses a settings file with the same name, so Books to Readwise stays off, with a message, while that one is on.

## Set up

1. Get your access token at <https://readwise.io/access_token>.
2. Give it to the plugin, either way:
   - **Over USB (easiest):** make a plain text file named `readwise_token.txt` that contains only the token, and copy it to the top level of the Kindle drive (next to the `koreader` folder) or into the `koreader` folder. Eject the Kindle and start KOReader. The plugin saves the token, deletes the file, and shows "Readwise access token imported". If the file doesn't contain a valid token, you'll see a warning and the file is left in place so you can fix it.
   - **On the Kindle:** open the top menu › **Tools** (🛠) › **Readwise** › **Settings** › **Access token**, type the token, and tap **Save**. It checks the connection right away.
3. Optional: under **Settings › Articles › Locations to download**, choose which queues to keep on the device. The default is Inbox, Later and Shortlist.

## Use

All of these are under Tools › **Readwise** when you have both plugins. With only this one, the menu is called **Readwise Reader**, and has no items for books.

| Item | What it does |
|---|---|
| **Sync now** | Syncs books, then articles, and shows one summary. If one of them fails, the other still goes on. |
| **Sync articles only** | Sends queued changes, then downloads the newest documents (100 per location by default) from the chosen locations. Documents you archived elsewhere are removed from the Kindle. |
| **Sync books only** | What [Books to Readwise](#books-to-readwise-plugin) does: reading sessions, highlights, uploads and positions. No articles are downloaded, so it's quicker. |
| **Browse › Inbox / Later / Shortlist / Archive** | Lists the documents in that location (progress %, ⬇ = not downloaded yet). Tap to open, downloading it first if needed. Long-press to archive, move or delete the local copy. |
| **Current document** | While reading: Archive, Move to Later/Shortlist/Inbox, or send progress and highlights now. |
| **Open Readwise folder** | Opens the download folder in the file browser. |
| **Match books** | Which of your books are matched to one in Readwise Books, see [below](#books-to-readwise-plugin). |
| **Finished books** | The books on this device that you've finished in Readwise Books, to remove them in one go, see [below](#books-to-readwise-plugin). |
| **Check for updates** | Looks for a newer version of the plugins and installs it over Wi-Fi, after asking. |

## Quicker access

**Put Readwise at the top of the Tools menu.** By default KOReader adds it at the end of Tools (page 2). To move it to the top, copy the two files in [`extras/`](extras) to `koreader/settings/` on the Kindle:

- `extras/reader_menu_order.lua` → `koreader/settings/reader_menu_order.lua` (menu while reading)
- `extras/filemanager_menu_order.lua` → `koreader/settings/filemanager_menu_order.lua` (menu in the file browser)

Then restart KOReader. These files only change the order of the Tools menu. If you already have your own menu order files, add `"readwise",` and `"readwisebooks",` (the menu item's name hasn't changed) at the top of their `tools = { ... }` list instead.

**Use a gesture.** The plugin adds these actions under Settings › Taps and gestures › Gesture manager (pick a gesture, then look under General / Reader):

- Readwise: sync now (books and articles, if you have both plugins)
- Readwise: sync articles only
- Readwise: sync books only (Books to Readwise plugin)
- Readwise: finished books (Books to Readwise plugin)
- Readwise: browse Inbox / Later / Shortlist / Archive
- Readwise: archive current document (while reading)

For example, a two-finger swipe down for **Readwise: browse Later** opens your Later list from anywhere. To put several on one gesture, choose them together and turn on "Show as quick menu".

### Settings

These are under **Settings › Articles** when you have both plugins.

- **Documents per location**: Newest 25 / 50 / 100 (default) / 200 / All. Each sync keeps the newest N documents of each location on the Kindle. Older copies you haven't opened or started are removed; anything you've opened in KOReader or have progress on in Readwise is kept. Older documents still appear in Browse (which lists up to the newest 200) and download when you tap them.
- **Download PDFs and EPUBs**: on by default.
- **Download unfinished EPUBs from any location**: off by default. When it's on, every sync that includes articles also downloads the EPUBs in your Readwise account that you haven't started or are still reading, including those you uploaded in Readwise Books, whichever location they're in and even if you don't sync that location. A book you've started opens at your position in Readwise. Left out are archived ones, ones read to the end, and ones whose book is on your Finished or Did not finish shelf in Readwise Books. The newest ones are downloaded, up to the number set under **Documents per location**. They stay on the device until you archive them, also after you finish them. A few uploads can't be downloaded this way, because Readwise provides no file for them.
- **Archive in Readwise when marked finished**: on by default. When you mark a document "Finished" (at the end of the book, or from the book status screen), it's archived in Readwise.
- **Delete local copy when archived**: on by default. Archived documents are removed from the Kindle on the next sync. The open document is never deleted.
- **Send progress and highlights on close**: on by default. If Wi-Fi is already on, changes are sent when you close a document, and your position when the Kindle goes to sleep; otherwise they wait for the next sync, or until the Kindle wakes up with the document open and Wi-Fi on.
- **Images › Download images**: on by default. Images are saved in a hidden `.images` folder next to the articles. Articles already on the Kindle get their images at the next sync, unless you've opened them in KOReader (rewriting them would move your highlights and position). Adding images to existing articles is limited to 5 minutes per sync; the rest are done at the following sync.
- **Images › Covers from Readwise**: on by default. Each article gets a KOReader cover made from its Readwise preview image, with the site name and title underneath (grayscale on e-ink screens), shown in the file browser and collections when you use a view with covers (top menu › file cabinet › Display mode). Articles without a usable preview image, and emails and newsletters (unless their images are on), get a placeholder instead: a block of gray (color on color screens) with the site's first letter, and the same title underneath. A placeholder is replaced if Readwise gets an image for the article later. A cover you chose yourself is never replaced, and if you remove a cover it isn't added again. PDFs and EPUBs keep their own covers. The picture has the estimated reading time in its corner, the same number Reader shows; covers from a version before 1.16.0 get it at the next sync.
- **Images › Also in emails and newsletters**: off by default. Newsletter images often include trackers that tell the sender when you opened the email, so they're only downloaded (images and covers) if you turn this on.
- **KOReader collections**: a collection for each location, for each tag, and for books (all your downloaded PDFs and EPUBs, in "Readwise · Books"), all on by default. Open them from the top menu › ☰ › **Collections**. They're updated after every sync and every archive or move. Collections you made yourself are never changed, and turning these options off removes the plugin's collections.
- **KOReader collections › Custom collections**: your own collections, for example everything tagged both "tech" and "news" in your Shortlist. See [Custom collections](#custom-collections).
- **Text size of emails**: there's nothing to set. Emails and newsletters often have their text in fixed sizes, which look tiny on an e-reader. They're changed to follow KOReader's font size, with larger headings and smaller small print. Emails downloaded by a version before 1.15.0 are changed at the next sync, and keep your position and highlights.
- **One copy of each EPUB**: an EPUB that's already on the device, such as your own file, isn't downloaded from Readwise again; Browse opens the copy you have. Books are compared by title and author (subtitles count, so volumes of a series are different books) or by the file's content. After a sync, a download you never opened is removed if there's another copy. Copies you opened, and your own files, are never removed without asking: **Readwise › Duplicate EPUBs** lists the books with more than one copy, with how far you read and the highlights in each, and you choose the one to keep. It looks in KOReader's home folder, the device's storage and the download folder.
- **Download folder**: defaults to `<home folder>/Readwise`. It has a folder for each location: `Inbox`, `Later`, `Shortlist` and `Archive` (and `Feed`, for unfinished EPUBs there). When a document moves to another location, its file moves too, with your position, highlights and cover; if it's open, that happens after you close it. Files downloaded by a version before 1.15.0 are sorted into these folders at the next sync. If you choose another download folder, files that are already on the device stay in the old one.
- **Re-download everything on next sync**: makes the next sync check every document again.

### Custom collections

Under **Settings › Articles › KOReader collections › Custom collections** (without the Books plugin, **Settings › KOReader collections**):

- **New: choose tags and location**: tick the tags a document must have (all of them), choose a location if you like, and tap **Create collection**.
- **New: type a query**: for anything else, in the syntax of Readwise's [filtered views](https://docs.readwise.io/reader/guides/filtering/syntax-guide).
- Tap a collection in the list to change or delete it.

Or write them on a computer: make a plain text file named `readwise_collections.txt` with one `name = query` per line, and copy it to the same place as the token file (see [Set up](#set-up)). It's read when KOReader starts or you open or close a document, and then renamed to `readwise_collections.imported.txt`. Collections with the same name are replaced; others stay. If there's a mistake in it, nothing is imported and you're told which line.

```
Tech news = tag:tech AND tag:news AND location:shortlist
AI, no politics = (tag:ai OR tag:"machine learning") AND tag__not:politics
```

- Terms: `tag`, `location` or `in` (`inbox`, `later`, `shortlist`, `archive`), `type` or `category`, `title`, `author`, `domain`, `words`, `progress` (in percent) and `has:tags`.
- Endings: `__not` for every term; `__contains` and `__exact` for text; `__gt`, `__lt`, `__gte` and `__lte` for `words` and `progress`.
- `AND`, `OR` and parentheses. Without parentheses, `AND` goes before `OR`. Capitals in tags don't matter, except with `__exact`.
- Other Readwise terms, such as dates, `feed`, `seen` or `highlights`, are refused with a message.
- The plugin does the matching, because Readwise's API can't run queries or show your saved views. A collection holds only documents that are downloaded to the device, and appears once there's at least one. It's called "Readwise · " and your name, and is updated after every sync and every archive or move.

## Notes and limits

- Images: at most 60 images and 10 MB per article, 3 MB per image, and 4.5 megapixels per image, so the Kindle can open them. Icons and tracking pixels are skipped. Images that can't be downloaded are left out.
- Collections can't mirror Reader's Home screen sections: the Readwise API doesn't expose saved views or the Home screen layout. Tags are the closest thing, so if a Home section is based on a tag, its "#tag" collection holds the same documents.
- Readwise tags are case-sensitive, so "AI" and "ai" become two collections.
- Reader's position is looked up when you open a document (with Wi-Fi off, the position from the last sync is used) and after the Kindle wakes up or reconnects with a document open. The plugin doesn't turn Wi-Fi on itself: after waking, it looks for a connection for about a minute, so the question can appear a little after you start reading. Each new position is offered once, if it's at least about a page further on or more than two pages further back (in short documents, 2%). If Wi-Fi drops while the plugin is looking, it tries again for about a minute.
- When the Kindle goes to sleep with Wi-Fi on, your position is sent only if Reader's hasn't changed in the meantime. If it has, you're asked after waking, before anything is sent.
- Your position is sent if you've turned at least one page since opening the document or waking the Kindle.
- If you close a document while offline, its position is sent at the next sync, unless you've read further elsewhere in the meantime: then Reader's is kept, and you're asked when you open the document here. This is checked for up to 10 documents per sync; positions of others replace Reader's.
- Readwise doesn't accept progress for PDFs, so PDF progress stays on the device.
- Videos, and other items with no text, can't be downloaded.
- Readwise allows about 20 list requests a minute. If you hit that limit, the plugin waits and retries, so a sync with "All" documents per location (or Archive on) can take a long time. A library of about 2,000 documents is roughly 130 MB as HTML, plus images (about 1 MB per article).
- Highlights are sent once. Editing a highlight's note after it has been sent doesn't update it in Readwise.
- Settings, the document index and the offline queue are stored in `koreader/settings/readwise.lua`.

## Books to Readwise plugin

`bookstoreadwise.koplugin` sends your reading in KOReader to [Readwise Books](https://readwise.io/books): each reading session (when you read, for how long, and from what % to what %), so your progress, stats and reading streaks there include what you read on the Kindle. It also moves a book to **Currently reading** when you start it and to **Finished** when you mark it finished in KOReader (book status › Finished).

It works with the books you open in KOReader: EPUB, PDF, MOBI/AZW3 without DRM, and so on. KOReader can't open Kindle Store books (they're DRM-protected), so reading in Amazon's own reader isn't covered here. Readwise Books can import that from Kindle itself. From the Readwise Reader plugin's `Readwise` folder, **EPUBs** count as books: one that isn't in your Readwise Books library yet is added to it (Currently reading, started when you first opened it), and its reading is sent. **PDFs** there are synced only if they're already in your Readwise Books library, since many are papers or reports rather than books. Articles are always left out. Readwise doesn't pass Reader progress on to Readwise Books, so nothing is counted twice.

It also picks up your place from elsewhere: if you've read on in the Readwise Books app or on another device, it asks whether to go to that position when you open the book, and when the Kindle wakes up with it open. This works for books matched to one in your Readwise Books library, with Wi-Fi on. For documents the Readwise Reader plugin downloaded, that plugin asks first; Books to Readwise asks only if Readwise Books has a place further on that Reader doesn't.

**Needs:** KOReader's **Reading statistics** plugin turned on (it is by default), since that's where the reading times come from, and a Readwise account with Readwise Books.

**Set up:** if the Readwise Reader plugin already has your access token, there's nothing to do. Otherwise go to **Tools › Books to Readwise › Settings › Set access token**.

**Use:** with both plugins, these are in the **Tools › Readwise** menu, with the settings under **Settings › Books** (**Sync now** there syncs articles too). With only this plugin, they're in **Tools › Books to Readwise**:

- **Sync now** sends new reading sessions. The first time, it asks whether to send your earlier reading history from KOReader's statistics too, or only sessions from now on.
- **Match books** lists your books in KOReader and whether each is matched to a book in your Readwise Books library. Books are matched automatically by ISBN (from the EPUB's metadata) or by title and author. Volumes of a series are told apart, also when only the subtitle differs; if it isn't clear which book it is, you choose. For a book that isn't matched, tap it to choose the right book from your library, add it to Readwise Books, or not sync it at all. Other than EPUBs from the `Readwise` folder, and the EPUBs you're reading if you turned uploading on, books are never added to your library unless you choose to.
- **Finished books** lists the books on this device that are on your Finished shelf in Readwise Books, to remove them, see below.
- **Settings:** moving books between shelves (on by default), the Finished banner on covers (on by default), uploading the EPUBs you're reading, automatically or only with **Sync now** (off until you say yes, see below), sending highlights (off until you say yes, see below), syncing right after you close a book or the Kindle goes to sleep, when Wi-Fi is on (on by default), and the access token.

**Finished books:** books on this device that are on your **Finished** shelf in Readwise Books get a "Finished" banner across the top right corner of their cover, wherever KOReader shows covers. To clear them out, open **Finished books**: books downloaded from Readwise are already ticked, and you tick your own files yourself, or everything with **Tick all**. Then tap **Remove ticked books from this device**. It shows the titles and asks before deleting anything.

- Only the files on this device are deleted. Nothing changes in Readwise, and KOReader's data for books you opened (position, highlights) stays on the device.
- Your own files are listed too, marked "your own file". Make sure you have a copy elsewhere if you may want them again.
- The Readwise Reader plugin doesn't download removed books again when it syncs, as long as they're on the Finished shelf. You can still download one by tapping it in **Browse**.
- Banners and the list are updated at every sync, so a book you finished elsewhere shows up after **Sync now**. After you close a book, only books you've opened on this device are checked, and at most three covers are changed. A finished book that was downloaded in the same sync gets its banner at the next one. If you move a book off the Finished shelf, its banner goes away.
- Books are found by their match (see **Match books**), or by ISBN or title and author. With the Readwise Reader plugin installed, EPUBs you never opened are found too; without it, only books in KOReader's history. The Did not finish shelf doesn't count.
- The banner is on a copy of the cover, saved as KOReader's custom cover for the book; the book file isn't changed. A cover you chose yourself stays as it is, without a banner. To do without banners, turn off **Finished banner on covers** in the settings; the list still works.

**Highlights:** highlights and notes you make in your EPUBs are sent to Readwise too. The first time there are any, **Sync now** asks; nothing is sent unless you say yes. After that, new ones go with your reading: when you close the book, around sleep, and at **Sync now**.

- If the book's EPUB is in your Readwise account, highlights are added to it, so you see them in the Readwise apps. If a passage isn't found there exactly as in KOReader, and for books without a file, they go in as normal Readwise highlights under the book's title.
- If you change a note later, the new one is sent only for highlights that were added to the book's file. Highlights you delete or change in KOReader aren't deleted or changed in Readwise.
- The automatic syncs add only a few highlights to a book's file at a time (10 after closing, 5 around sleep). The rest follow, or all at once with **Sync now**.
- If KOReader's own **Export highlights and notes** is set to send to Readwise, highlights go in the same way as with that, so Readwise can recognize the ones it already has.
- Left out: books you chose not to sync, and other formats than EPUB. For documents from the `Readwise` folder, the Readwise Reader plugin sends highlights.

**Uploading EPUBs:** the plugin can upload the EPUBs you're reading to your Readwise account, so you can go on reading them in Readwise Reader and Readwise Books. The first time there's something to upload, it asks; nothing is uploaded unless you say yes. If you said yes in version 1.9.3 or earlier, when only **Sync now** uploaded, it asks once more before uploading automatically.

- "Reading" means opened in the last 30 days, read for at least a minute, and not marked finished or on hold. Books you chose not to sync, and EPUBs that came from Readwise, are left out.
- The whole file is sent to Readwise. Copy-protected (DRM) EPUBs and files over 100 MB are never sent.
- A book that already has a file in Readwise Books isn't uploaded again. If the book is in your library without a file, the uploaded one is merged into it.
- Each book is uploaded once. Readwise allows 10 uploads an hour; if there are more, the rest follow at a later sync.
- With automatic uploading on, an EPUB is uploaded in the background while you read it, once you've read for about a minute, or right after you close it. A short message tells you when it's done. This needs Wi-Fi to be on already (the plugin doesn't turn it on), and it starts after your first **Sync now**. If an upload breaks off, it's tried again later.
- The Readwise Reader plugin doesn't download an EPUB while the original is on the same device.

Notes:

- A session is a stretch of reading without a break of 15 minutes or more. Sessions shorter than a minute are left out. A session ends where you picked up next time (or, for the latest one, where the book is open now), so a quick look at the notes or the last page doesn't count as progress.
- Going to a position from Readwise doesn't count as reading progress.
- If you've read further on another device, a page or two left open here doesn't replace that position: the time is sent with your next reading of the book on this device.
- If the book's EPUB is in your Readwise account, its position there is updated too, so the Readwise apps open the book where you are in KOReader. The file is found by its title the first time you use **Sync now**; if two files have the same title, neither is changed. If you've read further in Readwise Reader, its position is left alone. **Sync now** also checks that the position is still there. An app that was already running may keep the old place until you close it completely and reopen it.
- Reading is sent when the Kindle goes to sleep, so a long read with the Kindle asleep in between shows up as several sessions.
- If the connection drops while sessions are being sent, the plugin checks which ones Readwise recorded before sending again, so none are counted twice.
- Before sending, the plugin looks up which of a book's sessions Readwise already has from KOReader. If two devices share the same reading statistics (for example with KOReader's own statistics sync), each session is sent only once.
- If Readwise refuses a session, the others are still sent. **Sync now** says which book it's about and tries the session again, up to three times.
- Reading dated in the future, because the device's clock was wrong, isn't sent until that date, and **Sync now** tells you. Reading after it is sent as usual.
- If Readwise recognizes a book being added as one you already have (say, under another title), it links to that one and keeps its shelf and dates.
- Each session is sent once; the plugin remembers what it sent. If you delete a session in Readwise Books, it isn't sent again.
- Settings, matches and the record of what was sent are stored in `koreader/settings/readwisebooks.lua` (the name from before the plugin was renamed).
- The Readwise Books API is marked experimental by Readwise, so it may change.

## Files

| File | Purpose |
|---|---|
| `main.lua` | Menus, browsing, reader hooks (resume position, progress/highlights on close, sleep and wake) |
| `readwisesync.lua` | Sync engine: download, offline queue, highlight push (no UI code) |
| `readwiseapi.lua` | Readwise Reader v3 / Readwise v2 HTTP client with rate-limit retry |
| `readwiselibrary.lua` | Persistent settings, document index and queue |
| `readwiseepubs.lua` | Finds the EPUBs on the device and which ones are the same book (no UI code) |
| `readwisehtml.lua` | Builds clean HTML files from Reader content |
| `readwiseimages.lua` | Downloads article images and points the HTML at the local copies |
| `readwiseupdate.lua` | Downloads, checks and installs a new release of both plugins (no UI code) |
| `readwisecollections.lua` | Keeps the "Readwise · …" KOReader collections up to date |
| `readwisequery.lua` | Reads the queries of custom collections and matches documents (no UI code) |

Books to Readwise plugin (`bookstoreadwise.koplugin/`):

| File | Purpose |
|---|---|
| `main.lua` | Menus, matching screen, finding books in KOReader's history, position question, sleep and wake |
| `bookssync.lua` | Sync: matching, sending sessions, shelf changes (no UI code) |
| `booksstats.lua` | Reads KOReader's reading statistics and groups them into sessions |
| `booksepub.lua` | Checks whether an EPUB is copy-protected |
| `booksmatch.lua` | ISBN checks and title/author matching |
| `booksfinished.lua` | Finds the finished books on the device and keeps track of their banners (no UI code) |
| `booksbanner.lua` | Draws a cover with the Finished banner |
| `booksapi.lua` | Readwise Books v1 HTTP client with rate-limit retry |
| `booksfolder.lua` | Lets only one copy of the plugin run, and moves it from its old folder (no UI code) |

## Development

The sync engine, API client and storage have no UI code, so they can be tested off-device with plain LuaJIT:

```bash
luajit tests/run.lua readwise.koplugin /tmp/readwise-test-out
```

The tests use a fake Readwise server; they don't need a token or network access.

The Books to Readwise tests read a real SQLite statistics database, so run them with KOReader's own LuaJIT, from its folder (on a Mac, `KOReader.app/Contents/koreader`):

```bash
./luajit /path/to/repo/tests/books_run.lua /path/to/repo/bookstoreadwise.koplugin /tmp/bookstoreadwise-test
```

The updater's tests run the same way, with a new, empty folder for temporary files:

```bash
./luajit /path/to/repo/tests/update_run.lua /path/to/repo /tmp/readwise-update-test
```

For a release, set the same `version` in both plugins' `_meta.lua` and tag it `v<version>`; the updater refuses a package whose versions don't match its tag. Build the zip with:

```bash
tools/package.sh
```

This makes `readwise-koplugin.zip` (the updater needs that name) with both plugins, and a copy of Books to Readwise as `readwisebooks.koplugin`: updaters up to version 1.15.0 refuse a zip without it.

## License

MIT. See [LICENSE](LICENSE).
