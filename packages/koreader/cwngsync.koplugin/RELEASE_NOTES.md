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

# v4.1.95 · 2026-12-24

- **You can share highlights between your own devices.** Tick "Share my highlights" under Account → Devices on each KOReader device and Kobo you want to include, and on the web reader. Those devices then show each other's highlights and notes, and changing or deleting one changes it on all of them. It's off for every device until you tick it. Update the NextGen Sync plugin on each KOReader device first. A Kobo shows the others' highlights when you open a book or sync, once you've made a highlight on that Kobo. Asked for by nioc in [#3310](https://github.com/new-usemame/Calibre-Web-NextGen/issues/3310).

- **A Kobo opens at the right chapter when KOReader stops at a chapter's title image.** At a chapter that starts with an image, a line or a hidden anchor, the Kobo got the new percentage but opened at the old page. It now opens at that chapter's first words, and a Kobo's title image reaches KOReader the same way. ([#324](https://github.com/new-usemame/Calibre-Web-NextGen/issues/324))

From [Calibre-Web NextGen v4.1.95](https://github.com/new-usemame/Calibre-Web-NextGen/releases/tag/v4.1.95).

# v4.1.93 · 2026-12-23

- **Books downloaded in KOReader show their description outside the CWNG library too.** When a book's file has no description, the plugin now keeps your library's description beside it, so **Book description** works in KOReader's file browser, inside the book and offline. The book file isn't changed, a description you wrote in KOReader is kept, and books already on the device get theirs the next time you open their description in the CWNG library. ([#3232](https://github.com/new-usemame/Calibre-Web-NextGen/issues/3232))

From [Calibre-Web NextGen v4.1.93](https://github.com/new-usemame/Calibre-Web-NextGen/releases/tag/v4.1.93).

# v4.1.90 · 2026-12-21

- **KOReader shows your library’s book descriptions before and after download.** Long-press a book in the CWNG library and choose Book description or Book information. Offline, KOReader uses the description in the file when available. ([#3232](https://github.com/new-usemame/Calibre-Web-NextGen/issues/3232))

- **KOReader, Kobo and the web reader can now share your exact page after a title or cover change.** This also works when an OPDS or web download adds book details to the EPUB. Copies you downloaded that way before this update need downloading again. ([#324](https://github.com/new-usemame/Calibre-Web-NextGen/issues/324))

- **KOReader can now share the exact page with Kobo and the web reader when you match books by filename.** With the updated plugin, you can pick up where you left off if your EPUB matches the library copy. ([#324](https://github.com/new-usemame/Calibre-Web-NextGen/issues/324))

From [Calibre-Web NextGen v4.1.90](https://github.com/new-usemame/Calibre-Web-NextGen/releases/tag/v4.1.90).

# v4.1.89 · 2026-12-21

- **Download a whole shelf, series or author to KOReader in one tap.** In the
  CWNG library on your reader, open a list (Recent, a shelf, an author, a series
  or a search), tap the menu at the top left and choose **Download N books from
  this list**. Every book in it that isn't on the reader yet downloads, one
  after another, and if one fails the rest still come. To pick books yourself,
  use **Browse files**, select them with **+** > **Select files**, then tap
  **+** again and choose **Download N books** (KOReader 2025.10 or later).
  Requested by magdalar. ([#2530](https://github.com/new-usemame/Calibre-Web-NextGen/issues/2530))

From [Calibre-Web NextGen v4.1.89](https://github.com/new-usemame/Calibre-Web-NextGen/releases/tag/v4.1.89).
