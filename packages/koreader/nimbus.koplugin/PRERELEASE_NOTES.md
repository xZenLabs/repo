# 26.12.4-beta6 · 2026-12-04

This beta fixes reading progress from the web app not showing up in KOReader.

## Fixed

- **Your latest web position is the one that gets saved.** Turning pages quickly, or a shaky connection, could leave an older spot in your cloud. *(web app)*
- **Going back now syncs too.** If you flip back to an earlier page in the web reader, KOReader follows you there.
- **Just peeking no longer counts.** Opening a book in the web app without reading it won't move your place on your e-reader. *(web app)*
- **Books left open catch up.** KOReader now checks for newer progress when your device wakes up or reconnects.

## Good to know

- KOReader lands close to where you were in the web reader, usually within a page, rather than on the exact paragraph.
- The web app updates on its own. Reload it (or close and reopen it) to get the new version.
- If you use KOReader's built-in progress sync or Sink with automatic syncing, those still decide where your book opens.

This is a beta, so please let me know if your place still doesn't carry over.


**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/26.12.4-beta5...26.12.4-beta6

# 26.12.4-beta5 · 2026-12-04

Fix #12 

**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/26.12.4-beta4...26.12.4-beta5

# 26.12.4-beta4 · 2026-12-04

This beta is for anyone whose books were already on their e-reader before adding them to Nimbus, especially from Calibre.

## What's new

- **Books link up on their own.** A copy on your device that isn't identical to the one in your cloud library is now matched by its Calibre ID, ISBN, or title and author.
- **Your folders match.** After you sync your library, books move into the same folders they have in your cloud library, such as series folders. Your reading progress goes with them.

## Fixed

- Uploading a book that was already in your cloud library now shows it as linked right away, without restarting KOReader.

## Good to know

- Folder matching is **on by default**, so your first sync may move a lot of books. If you'd rather keep your own layout, turn off *Match Cloud Folders* in Nimbus Settings **right after updating**. Nimbus can also sync in the background, so do it first thing.
- File names don't change, and nothing gets overwritten.
- If you move a book yourself, it stays put unless its cloud folder changes.
- If more than one cloud book could be a match, Nimbus leaves yours alone.
- A different edition with the same title and author could get linked and share reading progress.

This is a beta, so please let me know if a book ends up linked or moved somewhere it shouldn't.


**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/26.12.4-beta3...26.12.4-beta4

# 26.12.4-beta3 · 2026-12-04

## Web highlights now reach KOReader more reliably

- Highlights made in the web app were being skipped if they crossed *italics*, a drop cap or two paragraphs. **They now show up**
- Short words that appear only once in a book are picked up too
- Any highlights that were skipped before get another try the next time you open the book

**Still not supported:** web app highlights in PDFs.

**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/26.12.4-beta2...26.12.4-beta3

# 26.12.4-beta2 · 2026-12-04

Reading stats now sync **both ways**. Until now Nimbus only sent your KOReader stats up to the cloud. With this beta, reading you did on your other devices also shows up in KOReader's own statistics.

## What's new

- Time read on your other e-readers and in the web app is added to KOReader's reading statistics.
- It's **on by default**. You can turn it off with *Add Reading From Other Devices* under Reading Sync in Nimbus Settings.
- The first time it brings anything over, you'll see a short message saying how much reading was added.
- In the web app, the same reading that reaches two devices is only counted once.

## Good to know

- Update the plugin on **all your e-readers**. Reading from a device on an older version won't come across until it's updated.
- A book has to be opened on a device before its history arrives there, which can take up to a day.
- For reading done in the web app, the time is accurate but the exact pages are an estimate.
- Your first sync after updating sends your past stats again, so it may take longer than usual.
- Closing a book now also checks your other devices for new reading, so it uses a bit more data.

This is a beta, so you may want to keep a copy of `statistics.sqlite3` from KOReader's settings folder before updating.


**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/26.12.4-beta...26.12.4-beta2
