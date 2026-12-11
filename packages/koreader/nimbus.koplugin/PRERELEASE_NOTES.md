# 26.12.11-beta · 2026-12-11

This beta lets you use more than one cloud account, for people whose library is spread across providers.

## New

- **Multiple accounts.** Sign in to as many clouds as you like, including two from the same provider, and give each a nickname. Add them under **Settings → Accounts**.
- **Easy switching.** With two or more accounts, the Cloud tab shows the current one next to "All Books". Tap it to switch. With one account, nothing looks different.
- **Books on your device aren't tied to one cloud.** If a book is in more than one of your clouds, its reading progress, highlights, ratings and reading time sync to each of them.
- **Nicknames follow you.** The nickname is also saved in the cloud folder, so another device suggests it when you add that account there.
- **The web app has it too.** Your accounts appear beside the Cloud Library heading, under **Settings → Accounts**.

## Changed

- **Covers on the Device tab come from the book file itself,** so a book looks the same whichever account you're in. Cloud covers, including Calibre's, still show on the Cloud tab.
- **Switching accounts and syncing are quicker,** especially if your books are on a network or Windows drive.
- **Importing an older Nimbus library** no longer creates a Books folder with a folder for every title. The import bar also moves as each book is copied.

## Good to know

- Your current setup becomes your first account when you update. Nothing moves.
- To add a second account from the same provider, switch accounts on the provider's sign-in page or use a private window. Otherwise it may sign you in to the first one again.
- Moving books into your cloud folders only happens for books that are in a single account.

This is a beta. Please let me know how adding and switching accounts goes, especially with two accounts from the same provider.


**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/calibre-26.12.10...26.12.11-beta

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
