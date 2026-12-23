# 26.12.23-beta · 2026-12-23

**Nimbus update: faster syncing in KOReader (beta), and Calibre now checks before replacing your edits**

Hey all, I have two Nimbus updates today: a beta for the KOReader plugin and a regular release for the Calibre plugin. Both work with something new in the web app: you can now edit book details and pick covers there.

## KOReader plugin 26.12.23-beta

- **Faster syncing.** Syncing always felt slow to me, so I went looking for why. Nimbus was making a lot of small trips to your cloud, and now it makes far fewer, especially when you close a book. Google Drive and OneDrive improve the most.
- **Quicker to sleep.** When your device goes to sleep, Nimbus only sends your latest reading position and changes to the book. Reading stats follow at a later sync, such as when you close the book.
- **Web app edits show up in KOReader.** Titles, authors, series and covers you change in the web app now appear in your Nimbus library.
- **Fixed: edited books mistaken for duplicates.** Nimbus could remove a book from your cloud if its edited title or ISBN matched another one. *If you edit books in the web app, please update all your KOReader devices.*
- **Fixed: old covers sticking around.** A cover you changed on another device now replaces the old one.

If you skipped the last beta, this one also includes **X-Ray in the web reader**. If you use the X-Ray plugin, you can look up characters, places and terms in the web app, without spoilers past the page you're on.

This is a beta, so I'd love to hear how syncing feels on your device, especially on Kobo, Kindle and Android.


**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/26.12.21-beta...26.12.23-beta

# 26.12.21-beta · 2026-12-22

This beta brings your **X-Ray** data to the Nimbus web reader.

### New

- **X-Ray in the web reader.** If you use the X-Ray plugin, Nimbus now syncs what it knows about your books. Open the contents panel in the web app to browse characters, places and terms, or select a name and tap look up.
- **No spoilers.** The web reader only shows what X-Ray has unlocked up to the page you're on.

### Good to know

- You need the X-Ray plugin, and X-Ray data already created for the book in KOReader. The web reader shows that data but can't create new entries.
- Your X-Ray data goes to your own cloud storage the next time the book syncs. This is part of the ratings and book details sync, so it's off if you turned that off.
- Nimbus only reads X-Ray's files and never changes them.

### Also new in the web app

The web reader got a big update too, and *you don't need this beta for it*: more fonts and themes, search, footnote popups, a dictionary, read aloud, and bookmarks that sync with KOReader.

If something looks off, please [open an issue](https://github.com/ultimatejimmy/nimbus/issues).

**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/26.12.16...26.12.21-beta

# 26.12.14-beta · 2026-12-14

A small follow-up to the multiple accounts beta.

## Changed

- **A proper back button inside folders.** The arrow and folder name were small and squeezed in after the account name. They're now a larger button at the start of the row, with a bigger area to tap. The account name waits at the top level, where you switch accounts.

## Also new

- **Web app:** you can set a book's reading status yourself, and a book marked unread now saves at 0%.

Thanks for the feedback on the last beta. If anything about accounts feels off, let me know.


**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/calibre-26.12.11...26.12.14-beta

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
