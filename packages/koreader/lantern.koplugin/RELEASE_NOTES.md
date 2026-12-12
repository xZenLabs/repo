# v1.0.10 · 2026-12-12

Lantern now supports optional Anna's Archive membership keys for fast downloads.

1. Open Settings > Anna's Archive and enter your membership API key. Never enter your account password.
2. Tap Download on a supported book edition. Choose Regular download or Fast download. Fast uses your membership allowance and may cost a credit even if the transfer fails.
3. Use Settings > Forget Anna's Archive key to remove it.

Regular downloads still work without a key. Kids mode, queued retries and automatic sequels never use donor credits. Fast download appears only for eligible manual book downloads with an MD5 identifier.

The key is stored as plain text in KOReader's settings/lantern-aa.key on this device. Anyone with access to that file can read it. Lantern sends it only to annas-archive.gl when you select Fast download.

Testing included a real API rejection with a dummy key and a local HTTPS file transfer. A paid download and physical Paperwhite are unverified. A partner with an unsupported certificate chain may fail after a credit is used. Choose Regular download if that happens.

Update from Lantern or extract lantern.koplugin.zip into KOReader's plugins folder and restart KOReader.

# v1.0.9 · 2026-12-12

Give each reader their own Lantern bookshelf.

- Open Settings > Family profiles > Add a reader. Choose children's books, young adult, both shelves or Approved only. Start kids mode with a parent PIN.
- Approve individual books or a series, review requests and optionally turn on Always one ahead. After reading starts, reopen Lantern online to queue the next approved volume when a matching edition is available.
- Kids can pick up where they left off, search their shelves or tap Surprise me. Save books for later and retry queued downloads after going offline.

**For parents** Shelf labels can be inaccurate. Choose Approved only to pick each title. The PIN covers Lantern's storefront. Files and other KOReader and device features remain accessible.

Update from Lantern or extract lantern.koplugin.zip into KOReader's plugins folder and restart KOReader. Back up your settings first. Physical Paperwhite testing is still pending.

# v1.0.8 · 2026-12-11

X-Ray for the book you're reading, plus optional extras.

New
- X-Ray: open a book, then Menu > X-Ray. See the characters, places and terms in the book, with the passages they appear in. Tap one to jump there. It only shows what you've read so far, so no spoilers.
- Reading companion (optional): ask questions about the book you're reading. It stays hidden until you add your own AI key.
- Read later (optional): open your saved links from Raindrop. It stays hidden until you add your own Raindrop token.
- Everything else works with no keys and no accounts.

Good to know
- Optional extras: put your key in a text file named ai.key or raindrop.key inside extensions/lantern/ (Kindle) or .adds/lantern/ (Kobo), then restart KOReader.
- X-Ray reads the book's text on the device. Very long books take a moment the first time, then it's saved.
- Keys are never shown in error messages.

Heads-up
1.0.8 passed its automated tests and a full run on an Android emulator, but hasn't been tried on a real Kindle or Kobo yet. A real AI answer and a live Raindrop fetch weren't tested. If something misbehaves, report it.

Fair use
The search server is the developer's personal server, shared for free. Please don't scrape it or hammer it with scripts. Anyone who abuses it loses access.

Install on Kindle
Unzip lantern.koplugin.zip into extensions/koreader/plugins/ and restart KOReader.

Install on Kobo
Unzip lantern.koplugin.zip into .adds/koreader/plugins/ and restart KOReader.

Update
Settings > tap "Lantern 1.0.7" > Install, then restart KOReader.

# v1.0.7 · 2026-12-10

Choose the language of your books.

New
- Book language: Settings > Book language. Pick English, Español, Français, Deutsch, Italiano, Português or Nederlands. Book search results and the Home shelves then show books in that language.

Good to know
- Manga and comics searches aren't filtered by language.
- Outside English, some searches find fewer books, because the sources have fewer copies in that language.
- An author's page can still mix languages.

Heads-up
1.0.7 passed its automated tests and real downloads in Spanish, German and French, but hasn't been tried on a real Kindle or Kobo yet. If something misbehaves, report it and set Book language back to English.

Fair use
The search server is the developer's personal server, shared for free. Please don't scrape it or hammer it with scripts. Anyone who abuses it loses access.

Install on Kindle
Unzip lantern.koplugin.zip into extensions/koreader/plugins/ and restart KOReader.

Install on Kobo
Unzip lantern.koplugin.zip into .adds/koreader/plugins/ and restart KOReader.

Update
Settings > tap "Lantern 1.0.6" > Install, then restart KOReader.

# v1.0.6 · 2026-12-09

Direct downloads without TorBox, a dictionary, offline web articles, and better reading-progress sync.

New
- Look up a word: Settings > Look up a word. Uses KOReader's own dictionaries (get one under Search > Dictionary settings > Download).
- Read a web page: Settings > Read a web page. Paste a link, and Lantern saves the article's text and pictures to Lantern/Articles so you can read it offline.
- Progress sync: when KOReader's Progress sync pulls a place saved by another reading app, Lantern jumps to the right percentage instead of ignoring it.

Fixed
- If the address in server.txt doesn't work (another app's link, a dead server), Lantern searches the built-in server instead. No more "Error 405".
- You don't need a server.txt at all. Search works out of the box.
- Direct downloads (Anna's Archive, LibGen) no longer fail with "Server said 404". If the search server can't get a book, your Kindle downloads it from LibGen itself.
- If one copy of a book is dead, Lantern tries up to three other editions before giving up.
- PDFs and comics that sources mislabel as EPUB are saved under the right file type, so KOReader opens them.
- Clearer download errors that say what to do next.

Heads-up
1.0.6 passed its automated tests but hasn't been tried on a real Kindle or Kobo yet. If something misbehaves, report it and stay on 1.0.4 until it's fixed.

Fair use
The search server is the developer's personal server, shared for free. Please don't scrape it or hammer it with scripts. Anyone who abuses it loses access.

Install on Kindle
Unzip lantern.koplugin.zip into extensions/koreader/plugins/ and restart KOReader.

Install on Kobo
Unzip lantern.koplugin.zip into .adds/koreader/plugins/ and restart KOReader.

Update
Settings > tap "Lantern 1.0.4" > Install, then restart KOReader.
