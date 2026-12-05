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

# 26.12.4-beta7 · 2026-12-04

This beta is for anyone who uses **Sink** or KOReader's own **progress sync** alongside Nimbus.

## Fixed

- **Web reader progress now comes through with sync plugins on.** Before, KOReader never moved to where you were in the web app if Sink or progress sync was syncing automatically.
- **Your sync plugin stays up to date.** After moving to your web position, Nimbus passes it on to Sink or progress sync, so your other e-readers get it too.
- **Newer Sink setups are found.** Nimbus now picks up your account from where current versions of Sink save it.

## Good to know

- Nimbus only steps in when the web reader has the most recent position. Everything else is still handled by your sync plugin.
- If your sync plugin is set to ask before jumping, you may still see it ask about an older position. The web position is the newer one.
- If you use Sink with its automatic sync *off*, and Nimbus had no KOSync account saved, Nimbus may now pick up your Sink account and sync positions to it.

This is a beta, so please let me know if a book opens somewhere you didn't expect.


**Full Changelog**: https://github.com/ultimatejimmy/nimbus/compare/calibre-26.12.5...26.12.4-beta7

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
