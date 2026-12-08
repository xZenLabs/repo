# 26.12.7-beta2 · 2026-12-08

This beta fixes a couple of things with uploading folders from your device.

## Fixed

- **Uploaded folders keep their subfolders.** If the same book was both inside the folder you uploaded and somewhere else on your device, it could end up in the wrong folder in the Cloud tab. Nimbus now uses the copy inside the folder you picked.
- **Nimbus tells you when a book is already in the cloud.** After uploading a folder, you'll see which books were skipped because they were already there, instead of having them counted as uploaded.
- **"Upload Current Book" is honest too.** If the book you're reading is already in the cloud, it now says so instead of saying it was uploaded.

## Good to know

- Books that were already in the cloud stay in their current cloud folder. If one is in the wrong place, move it in the web app.
- A book stored twice on your device still shows up in just one folder in the cloud.

This is a beta, so let me know if anything looks off.


**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/26.12.7-beta...26.12.7-beta2

# 26.12.7-beta · 2026-12-07

This beta lets you bring in books that are already sitting in your cloud storage, like a Calibre library, without uploading them again.

## New

- **Import books from your cloud.** Pick a folder in OneDrive, Dropbox or WebDAV and Nimbus copies its books into your library, with titles, authors, series and covers. You'll find it under **⋯ → Import from Cloud Folder...** in the library, on an empty Cloud tab, and in **Settings → Cloud Storage**.
- **You see the cost first.** Before anything is copied, Nimbus tells you how many books it found and how much extra cloud storage they'll take.
- **Your original folder is never touched.** Nimbus only reads it. Added more books later? Import again and the ones you already have are skipped.
- **Big library? Use the web app.** The import screen has a QR code that opens the same import in the web app, which is much faster for hundreds of books.

## Changed

- **No more automatic downloads.** New cloud books stay in the cloud until you tap them.
- **"Remote Folder" is now "Nimbus Folder".** It's where Nimbus keeps its own books and data. If you point it at a Calibre library, Nimbus offers to import those books instead.

## Good to know

- Not available on Google Drive, which doesn't let Nimbus see books it didn't add itself.
- On Dropbox, put the books inside Nimbus's own folder (under *Apps*) first.
- Books from a Calibre library land at the top of your library rather than in a folder per author. Books in a series still group together.
- The web app has the import too, under **Import from Cloud** in the Library.

This is a beta, so please let me know how the import goes, especially with a big library.


**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/26.12.5-beta...26.12.7-beta

# 26.12.5-beta · 2026-12-05

This beta gives you a say before Nimbus moves any books, and carries your ratings, reviews and covers between devices.

## New

- **Ratings, reviews and covers now sync.** Your star rating, review, custom cover and edited book details follow you to your other e-readers. They show up when you open the book. Turn off *Sync Ratings & Covers* under **Reading Sync** if you'd rather not.

## Changed

- **Nimbus asks before moving books.** After a sync, you'll see how many books would move and where. Choose **Move**, **Not now** or **Always move**.
- **Tidier folders.** Folders left empty by a move are removed.
- **You decide about leftovers.** If a folder only has hidden files or old reading data in it, Nimbus asks whether to keep or remove it.
- **Nothing gets left behind.** Extra files in a book's `.sdr` folder now move with the book.

## Good to know

- Update all your e-readers so ratings and covers can sync between them.
- The web app doesn't show ratings, reviews or custom covers yet.
- Books that an earlier beta already moved stay where they are.

This is a beta, so please let me know if anything moves, or doesn't, in a way you didn't expect.

**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/calibre-26.12.7...26.12.5-beta

# calibre-26.12.6-beta · 2026-12-04

This beta makes the Calibre plugin safer when Google Drive has trouble answering.

## Fixed

- **Your cloud library is protected from connection errors.** A failed Google Drive request could be mistaken for an empty library, which risked saving over your real one.
- **No extra folders from failed requests.** A bad connection can no longer lead Nimbus to create a second copy of its folders.
- **Clearer failures.** If Google Drive has a problem, the sync now stops and tells you, so you can try again.

This is a beta, so it won't show up through the plugin's update check. Download **NimbusCalibre.zip** from this page, load it in Calibre and restart.


**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/26.12.4-beta7...calibre-26.12.6-beta

# 26.12.4-beta8 · 2026-12-04

This beta fixes a bug that could make your cloud library look empty even though your books were still in your cloud storage.

## Fixed

- **Books no longer vanish after a connection hiccup.** If Google Drive didn't answer properly, Nimbus could mistake that for an empty library and keep showing it that way. You'll now see *Sync failed* instead, and your library stays put.
- **Already seeing an empty library?** Update, restart KOReader and tap **Sync Now**. Your books should come back.
- **No extra folders from failed requests.** A bad connection to Google Drive can no longer lead Nimbus to create a second copy of its folders.

This is a beta, so please let me know if any books are still missing.


**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/26.12.4-beta7...26.12.4-beta8
