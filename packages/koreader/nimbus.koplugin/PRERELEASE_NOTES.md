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

# 26.12.4-beta · 2026-12-03

This is a **beta** with two big additions: Nimbus inside Bookshelf, and highlight sync.

## Bookshelf support

If you use the [Bookshelf](https://github.com/AndyHazz/bookshelf.koplugin) plugin, Nimbus now fits right into it.

- A new **Nimbus tab** shows your cloud books and the books on your device together
- Books that are only in the cloud get a **cloud badge** on the cover, and you can download them from the tab
- Use **Show** to switch between *All Books*, *Cloud Only* and *On Device*
- Swipe down to sync your library
- Long-press a book to **upload** it, **offload** it or **delete** it from Nimbus
- A **Nimbus** entry in Bookshelf's start menu opens the full library

You'll need a recent version of Bookshelf. If you don't use it, nothing changes.

## Highlight sync

Highlights weren't actually being uploaded successfully before, even though the setting was there. Sorry about that. Now they are.

- **Highlights, notes and bookmarks** sync between your KOReader devices, including edits, deletions and colors
- **Your existing highlights** upload the next time you sync your library, for books that are on the device
- **Highlights from the web app** now show up in KOReader for EPUBs
- PDF highlights carry over too, including ones that span pages

## Good to know

- A book needs to be in your Nimbus Cloud library for its highlights to sync
- Web app highlights don't show in PDFs yet
- A highlight is skipped if Nimbus can't tell where it belongs, such as a very short phrase that repeats

*Since this is a beta, please let me know if anything looks off on your device, especially with highlights.*

**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/26.12.3.3...26.12.4-beta
