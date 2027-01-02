# v1.17.0 · 2027-01-02

**Books you've finished in Readwise Books are marked on their cover, and you can clear them off the device in one go.**

- Books on your **Finished** shelf in Readwise Books get a "Finished" ribbon across the top right corner of their cover. It's updated at every sync, and goes away if you move the book off the shelf. The book file isn't changed, and a cover you chose yourself stays as it is. To turn the ribbons off, use **Finished banner on covers** in the settings for books.
- **Finished books**, new in the Readwise menu, lists the finished books on the device so you can remove them together. Books downloaded from Readwise are already ticked. You tick your own files yourself, because they can't be downloaded again. It asks before deleting anything.
- Only the files on that device are deleted. Your positions and highlights stay, and nothing changes in Readwise. Syncs don't download the books again while they're on the Finished shelf; you can still get one back from **Browse**.
- The list can be opened with a gesture: **Readwise: finished books**.

A finished book that's downloaded during a sync gets its ribbon at the next one.

To update: **Tools > Readwise > Check for updates**, then restart KOReader. If you're updating from 1.15.0 or earlier, restart it twice. On Android, close and reopen it instead. To install over USB, copy `readwise.koplugin` and `bookstoreadwise.koplugin` from the zip into `koreader/plugins/`. The zip's `readwisebooks.koplugin` is only there for the updater in older versions.

# v1.16.2 · 2026-12-31

**Switching devices partway through a book now works for short stretches of reading too.**

- Turning one page is enough for your position to be sent to Reader. Before, it took about three pages without a sleep in between.
- After waking, the plugin keeps looking for a newer position for a minute or two if Wi-Fi drops. Before, it gave up after one failed try.
- It asks from about one page further on. If Readwise Books has a newer position than Reader, you're offered that one.
- The newer position is kept until you tap **Go** or **Stay here**, also when an older one was waiting to be sent. Tapping outside the question no longer counts as an answer.
- **Go** aims for the page you were reading, not the one after it. If your devices show different amounts of text per page, it can still be one to three pages off, because Readwise stores only a percentage.
- Each check is written to KOReader's log, without titles, to make problems easier to find.

Install it on every device you read on.

To update: **Tools > Readwise > Check for updates**, then restart KOReader. If you're updating from 1.15.0 or earlier, restart it twice. On Android, close and reopen it instead. To install over USB, copy `readwise.koplugin` and `bookstoreadwise.koplugin` from the zip into `koreader/plugins/`. The zip's `readwisebooks.koplugin` is only there for the updater in older versions.

# v1.16.1 · 2026-12-31

**Fixes your place in a long book going back when you switch devices.**

- The plugins now ask whether to go to a newer position when it's more than about two pages away. Before, they ignored anything under 2% of the book, which can be a whole chapter. Short documents keep the 2% limit.
- Leaving a page or two open on one device no longer replaces a position further on from another device. That reading time is sent with your next reading of the book on that device.
- Books to Readwise recognises books downloaded by Readwise Reader wherever they're stored, and leaves their Reader position to that plugin.

Install it on every device you read on: a device with an older version can still put an old position back.

To update: **Tools > Readwise > Check for updates**, then restart KOReader. If you're updating from 1.15.0 or earlier, restart it twice. On Android, close and reopen it instead. To install over USB, copy `readwise.koplugin` and `bookstoreadwise.koplugin` from the zip into `koreader/plugins/`. The zip's `readwisebooks.koplugin` is only there for the updater in older versions.

# v1.16.0 · 2026-12-31

**Readwise Books is now called Books to Readwise, covers show reading times, and each EPUB is kept once.**

**New name:** the plugin's folder is now `bookstoreadwise.koplugin`, so plugin stores no longer mix it up with another plugin that had the same folder name. Your settings, matches and the record of what was sent are kept. After this update, KOReader asks for **one more restart** to finish the change.

**Reading time:** article covers show a badge like "8 min". Covers you already have get it at the next sync.

**One copy of each EPUB:** a book that's already on the device isn't downloaded again. A sync removes an extra copy only if the plugin downloaded it, you never opened it, and there's another copy. For the rest, **Readwise > Duplicate EPUBs** lets you choose.

**Fixes for books:**
- **Match books** no longer crashes KOReader when a book isn't matched or isn't synced.
- Volumes of a series are told apart. Earlier matches aren't changed, so check your series in **Match books**.
- Two devices that share reading statistics no longer send the same session twice.
- If Readwise refuses a session, the others are still sent.
- Reading dated in the future, because of a wrong clock, waits instead of blocking later reading.

To update: **Tools > Readwise > Check for updates**, then restart KOReader twice. On Android, close and reopen it each time. To install over USB, copy `readwise.koplugin` and `bookstoreadwise.koplugin` from the zip into `koreader/plugins/`. The zip's `readwisebooks.koplugin` is only there for the updater in older versions.

# v1.15.0 · 2026-12-30

**A folder for each location, and emails in a readable size.**

**Folders:** downloads now go into `Inbox`, `Later`, `Shortlist` and `Archive` inside the download folder (and `Feed`, for unfinished EPUBs there). When a document changes location, its file moves too, with your position, highlights, cover, images, history and collections. If it's open, it moves after you close it.

**Emails:** many emails set their text in pixels, which is tiny on an e-reader and ignores KOReader's font size. Their main text now follows your font size, with headings and small print in proportion.

**After updating, run Sync now once:** it sorts the files you already have into the folders and fixes the emails, without downloading them again. Your positions and highlights are kept.

Also fixed: an unread document that moved to another synced location was deleted and downloaded again. Now its file just moves.

To update: **Tools › Readwise › Check for updates**, or copy both `.koplugin` folders from the zip into `koreader/plugins/`. On Android, close and reopen KOReader afterwards.
