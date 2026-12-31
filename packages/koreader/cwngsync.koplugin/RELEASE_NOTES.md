# v4.1.126 · 2026-12-31

- **KOReader: every cover at the same size.** The library screen in KOReader can show all covers in the shape of a book, so the rows line up. Turn it on under Advanced, "Show every cover at the same size". Only the picture on screen changes, not your files ([#3464](https://github.com/new-usemame/Calibre-Web-NextGen/issues/3464)).

- **KOReader: bookmarks in a PDF are shown as bookmarks.** They looked like a highlight with the text "in Chapter 6". The ones you already have change at the book's next sync ([#3438](https://github.com/new-usemame/Calibre-Web-NextGen/issues/3438)).

- **Page bookmarks from KOReader are shown as bookmarks too.** They looked like a highlight with the text "in Chapter 6". On the Highlights page and a book's own highlights page they now have the bookmark icon, with the chapter under it, and the Markdown download says Bookmark. This includes the ones you already have. In a PDF they still look like a highlight. Reported by iroQuai ([#3438](https://github.com/new-usemame/Calibre-Web-NextGen/issues/3438)).

From [Calibre-Web NextGen v4.1.126](https://github.com/new-usemame/Calibre-Web-NextGen/releases/tag/v4.1.126).

# v4.1.119 · 2026-12-30

- **The library on KOReader works with buttons.** On e-readers without a touch screen, such as the Kindle Keyboard, the directional pad now reaches the tabs, the menu, search and close, the Menu key opens the menu, and Home goes back to the first tab. ([#3453](https://github.com/new-usemame/Calibre-Web-NextGen/issues/3453))

- **The classic KOReader page also explains syncing without the plugin**, for KOReader's own progress sync and e-readers such as CrossPoint. It names Storefront as a way to keep the plugin up to date, and says when your library appears. Suggested by iroQuai. ([#3437](https://github.com/new-usemame/Calibre-Web-NextGen/issues/3437))

From [Calibre-Web NextGen v4.1.119](https://github.com/new-usemame/Calibre-Web-NextGen/releases/tag/v4.1.119).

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
