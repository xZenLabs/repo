# calibre-26.12.23 · 2026-12-23

## Calibre plugin 26.12.23

- **A warning before replacing newer changes.** If you changed a book's details or cover in Nimbus or KOReader, Calibre now asks before sending its own version. You can replace them, skip those books or cancel.
- **The latest update wins.** When you send a book or update its details from Calibre, KOReader now follows, even if you had changed that book there before.
- **Covers you chose in Nimbus stay** if the book has no cover in Calibre.


**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/26.12.21-beta...calibre-26.12.23

# 26.12.16 · 2026-12-17

This release brings multiple cloud accounts out of beta. If your books are spread across more than one cloud, Nimbus can now keep track of all of them.

## New

- **Multiple accounts.** Sign in to as many clouds as you like, including two from the same provider, and give each one a nickname. Add them under **Settings → Accounts**.
- **Easy switching.** With two or more accounts, the Cloud tab shows the current one next to "All Books". Tap it to switch. If you only use one account, nothing looks different.
- **Books on your device aren't tied to one cloud.** If a book is in more than one of your clouds, its reading progress, highlights, ratings and reading time sync to each of them.
- **Nicknames follow you.** The nickname is saved in the cloud folder too, so your other devices suggest it when you add that account there.

## Changed

- **A proper back button inside folders.** It's now a larger button at the start of the row, so it's much easier to tap.
- **Covers on the Device tab come from the book file itself,** so a book looks the same whichever account you're in. Cloud covers, including Calibre's, still show on the Cloud tab.
- **Switching accounts and syncing are quicker,** especially if your books are on a network or Windows drive.
- **Importing an older Nimbus library** no longer creates a Books folder with a folder for every title, and the progress bar now moves as each book is copied.

## Fixed

- **Less strain on low-memory devices.** If KOReader stops a sync to free up memory, Nimbus now waits about a minute before trying again instead of retrying straight away.

## Also in the web app

- Your accounts appear beside the Cloud Library heading and under **Settings → Accounts**.
- You can set a book's reading status yourself, and marking a book unread now resets it to 0%.

## Good to know

- Your current setup becomes your first account when you update. Nothing moves.
- To add a second account from the same provider, switch accounts on the provider's sign-in page or use a private window. Otherwise it may just sign you in to the first one again.
- Moving books into your cloud folders only happens for books that are in a single account.

**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/26.12.7...26.12.16

# calibre-26.12.11 · 2026-12-12

## Calibre plugin 26.12.11

- **Fixed:** mapping a custom column and running Sync progress no longer fails with a `KeyError`. Mappings you already saved are fixed automatically, so there's nothing to edit by hand.
- The column picker now shows your current choice instead of "(None)", and pressing OK no longer clears the mapping.
- If a mapped column was deleted or renamed, sync now skips it and tells you, instead of failing the whole sync.

Thanks to the reporter of #15.

**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/26.12.11-beta...calibre-26.12.11

# calibre-26.12.10 · 2026-12-11

You can now see which books are in Nimbus right from your Calibre library.

## New

- **Nimbus icon on your covers.** In cover view, books that are in Nimbus get a small Nimbus icon.
- **"In Nimbus" column.** It shows which of your accounts each book is in, so you can sort and filter by it, including from the Tag browser.
- **Stays up to date.** Sending a book marks it right away. Running *Sync Progress & Highlights* also picks up books you've deleted from the cloud, and links books Nimbus already has that came from this library.
- **You can turn it off.** Untick *Show a Nimbus icon on the covers of books that are in Nimbus* in the Nimbus settings.

## After updating

1. Restart Calibre **twice**. The first start creates the new column, and Calibre only shows it after another restart.
2. Run *Sync Progress & Highlights* from the Nimbus menu to mark the books you've already sent.


**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/26.12.7...calibre-26.12.10

# 26.12.7 · 2026-12-08

This is a big one. It rolls up everything from the betas since 26.12.3.3: highlights and reading stats that follow you between devices, importing books already in your cloud, and a lot of fixes to reading progress.

## New

- **Highlights, notes and bookmarks sync.** Add, edit or delete one on any e-reader or in the web app and it shows up everywhere else.
- **Reading stats sync both ways.** Time read on your other devices and in the web app now shows up in KOReader's own statistics. Turn it off with *Add Reading From Other Devices* under **Reading Sync**.
- **Ratings, reviews and covers sync.** Your star ratings, reviews, custom covers and edited book details follow you to your other e-readers. Turn it off with *Sync Ratings & Covers* under **Reading Sync**.
- **Import books already in your cloud.** Pick a folder in OneDrive, Dropbox or WebDAV, such as a Calibre library, and Nimbus copies its books into your library. Your original folder is only read, never changed. Find it under **⋯ → Import from Cloud Folder...** in the library.
- **Bookshelf support.** If you use the Bookshelf plugin, Nimbus adds its own tab, a start menu entry, and Upload, Offload and Delete buttons on books.
- **Books link up on their own.** A copy on your device that isn't identical to the one in your cloud library is matched by its Calibre ID, ISBN, or title and author.

## Changed

- **Your folders can match the cloud.** After a sync, Nimbus offers to move books into the same folders they have in your cloud library. It always asks first: choose **Move**, **Not now** or **Always move**.
- **No more automatic downloads.** New cloud books stay in the cloud until you tap them.
- **"Remote Folder" is now "Nimbus Folder".**
- **Clearer uploads.** When you upload a folder, Nimbus tells you which books were already in the cloud instead of counting them as uploaded.

## Fixed

- **Web reader progress reaches KOReader**, including going back a page, and books left open catch up when your device wakes or reconnects.
- **Works alongside Sink and KOReader's progress sync.** Your web reader position now comes through, and gets passed on to your other e-readers.
- **Books no longer vanish after a Google Drive hiccup.** You'll see *Sync failed* instead of an empty library.
- **Uploaded folders keep their subfolders** in the Cloud tab.
- **KOSync works with kosync.eu** again.

## Good to know

- **Update all your e-readers.** Highlights, stats, ratings and covers only sync between devices on this version.
- Your first sync after updating may take longer than usual while your past stats are sent.
- Importing isn't available on Google Drive. On Dropbox, put the books inside Nimbus's own folder (under *Apps*) first. For big libraries, the web app's import is much faster.
- The web app doesn't show ratings, reviews or custom covers yet.


**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/26.12.3.3...26.12.7
