# v4.1.115 · 2026-12-29

- **A book you change in CWNG is brought up to date on your KOReader device too.** Change a title, series, tags or cover, and the next library sync puts the new file over the copy on the device. Your place, highlights and notes stay where they were, even if the battery runs out halfway. Automatic syncs update up to three books at a time, none larger than 10 MB, and only while no book is open; **Sync now** updates them all.
  - These stay as they are: a copy you changed on the device yourself, and a book you've started when the new file has other text or chapters.
  - On KOReader 2025.04 and older, and when KOReader keeps its book settings in the hash folder, only books you haven't opened are updated. ([#2571](https://github.com/new-usemame/Calibre-Web-NextGen/issues/2571))

- **The classic KOReader page is short and in your language.** It now gives the same setup steps as the new interface. The introductions of the classic EPUB Fixer and Convert Library pages are shorter too. ([#3386](https://github.com/new-usemame/Calibre-Web-NextGen/issues/3386))

- **The rest of the classic interface's help text can be translated.** The KOReader sync page, the introductions of the EPUB Fixer and Convert Library pages, and the book labels on the duplicates page were always shown in English. Reported by iroQuai, fixed by drdixit. ([#3386](https://github.com/new-usemame/Calibre-Web-NextGen/issues/3386))

- **OPDS and KOReader sync no longer accept a reverse proxy's sign-in header by itself.** Many proxies let these addresses through unchecked, because e-readers can't use a sign-in page. Anyone who could reach them could then send the header and be let in as any user. They now ask for the account's password or an app password. This only concerns servers with "Allow Reverse Proxy Authentication" on. If your proxy does check who is calling there, switch on "Accept the header for OPDS and KOReader too" in the classic Basic Configuration. With Cloudflare Access set up there, nothing changes.

- **Highlights from KOReader, Kindle files and other apps show in the web reader after the book's file was replaced.** They are found again by their words, as Kobo highlights already were. Different line breaks and spacing no longer get in the way.

- **An update of the KOReader plugin always carries its new version number.** The first plugin file of v4.1.109 still called itself 4.1.106, so KOReader went on offering the update. That file has been replaced.

From [Calibre-Web NextGen v4.1.115](https://github.com/new-usemame/Calibre-Web-NextGen/releases/tag/v4.1.115).

# v4.1.109 · 2026-12-28

- **Series labels in the KOReader plugin's library all sit at the foot of the cover.** On a book that wasn't downloaded yet the label was higher than on the others. Reported by iroQuai. (cwngsync.koplugin#4)

From [Calibre-Web NextGen v4.1.109](https://github.com/new-usemame/Calibre-Web-NextGen/releases/tag/v4.1.109).

# v4.1.106 · 2026-12-27

- **The KOReader plugin speaks Dutch, French, German, Italian and Spanish.** Most of it was in English there. Reported by iroQuai. (cwngsync.koplugin#4)

- **With ZenOS, series labels sit on their own covers.** In the KOReader plugin's library they were all drawn at the left edge of the screen. Reported by iroQuai. (cwngsync.koplugin#4)

- **The KOReader plugin's own releases say what changed.** Each one lists the entries about KOReader since the plugin's release before it, so you can read them in a plugin store before you update. Thanks iroQuai. (cwngsync.koplugin#8)

From [Calibre-Web NextGen v4.1.106](https://github.com/new-usemame/Calibre-Web-NextGen/releases/tag/v4.1.106).

# v4.1.101 · 2026-12-27

- **See the series and volume when you pick a book in KOReader.** In the plugin's library, covers carry a small label such as "Dune #2"; inside a series it is only the number. The plain list and a book's menu show it too. Asked for by uschi1. ([#3261](https://github.com/new-usemame/Calibre-Web-NextGen/issues/3261))

From [Calibre-Web NextGen v4.1.101](https://github.com/new-usemame/Calibre-Web-NextGen/releases/tag/v4.1.101).

# v4.1.98 · 2026-12-26

- **Import your highlights and notes from a Kindle.** On your account page, choose "Import highlights and notes" and then the file My Clippings.txt from the Kindle. Each highlight goes to its book and its place in the text, with the note you wrote to it, in any language the Kindle was set to. If a book isn't recognised, you can choose it yourself. The same file from KOReader or an Xteink reader works too. ([#883](https://github.com/new-usemame/Calibre-Web-NextGen/issues/883), asked for by iroQuai)

- **The library in KOReader has an X to close it.** It sits at the top right, beside the search, and takes you back to the screen you came from. (cwngsync.koplugin#6, asked for by iroQuai)

- **The KOReader plugin downloads straight from the Devices page.** "Set up by hand" used to send you to the old interface for it. ([#584](https://github.com/new-usemame/Calibre-Web-NextGen/issues/584))

- **KOReader no longer interrupts you while your library syncs by itself.** The notices that count the books of a large sync now show only after Sync now and while a device is first set up. To see them every time, turn on Advanced ▸ Show progress of automatic library syncs. ([#2708](https://github.com/new-usemame/Calibre-Web-NextGen/issues/2708), asked for by magdalar)

- **KOReader says when its sign-in is no longer accepted.** After replacing the old cwasync plugin, or changing or removing a password, every sync failed without a word. The plugin now says so and offers to connect again, with a code or a password. It never asks over an open book ([#2693](https://github.com/new-usemame/Calibre-Web-NextGen/issues/2693)).

- **KOReader: a sync that ends while you open a book finishes properly.** The plugin tried to refresh the file browser you had just left, and that error stopped the sync before its last step. A book sent from the website could then stay in the queue although it had arrived.

- **"Share my place" shows for a KOReader device as soon as it has synced.** Until a reading place had been sent, the Devices page said the device always shares its place ([#2693](https://github.com/new-usemame/Calibre-Web-NextGen/issues/2693), [#2722](https://github.com/new-usemame/Calibre-Web-NextGen/issues/2722)).

- **A jump from the table of contents in KOReader now reaches the Kobo and the web reader.** KOReader then names the whole chapter as its place, which CWNG couldn't look up, so the Kobo stayed on its old page until you turned a page in KOReader. ([#324](https://github.com/new-usemame/Calibre-Web-NextGen/issues/324), thanks xVolta)

- **The debug log says why a Kobo keeps its own page.** When CWNG doesn't recognise the copy of a book in KOReader, it now says so and names the file, instead of only "never converted". ([#324](https://github.com/new-usemame/Calibre-Web-NextGen/issues/324), thanks xVolta)

- **The CWNG library fills on KOReader 2025.04.** Every cover was thrown away there, so the library stayed empty and **Sync now** ended with "Your library is updated, except" all your books. On a KOReader older than that, where the plugin can't run, the menu now says to update KOReader instead of showing nothing ([#3362](https://github.com/new-usemame/Calibre-Web-NextGen/issues/3362)).

- **Lists by series in KOReader show your whole library.** KOReader only learned a book's series and authors once its cover had been on screen, so its own series view, or that of plugins such as Bookshelf, missed most books until you had paged through the library. They are now read in the background after a sync. (cwngsync.koplugin#4, reported by cpp-10)

From [Calibre-Web NextGen v4.1.98](https://github.com/new-usemame/Calibre-Web-NextGen/releases/tag/v4.1.98).
