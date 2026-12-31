# v0.5.0 · 2026-12-31

**New: fold the corner.** Pull the top corner of the page inwards and hold still for a moment. The page stays folded, just as you left it, and it's bookmarked.

![A folded page corner with a soft shadow, and the next page behind it](https://raw.githubusercontent.com/athrvk/pageturn.koplugin/v0.5.0/docs/screenshots/fold.png)

- A fold is KOReader's own bookmark, so it's in your bookmark list. Bookmarks you already have show as a small fold.
- Tap the corner to unfold it, or swipe a big fold back towards the corner.
- Turn a folded page, and the fold goes with it.
- If you like, a brighter front light gives the fold a darker shadow. That's off at first.

**New: page-turn buttons turn the page like paper too.** This is on from the start. A calm press takes about half a second longer than before. Press quickly, or hold the button, and pages turn at once. You can switch it off in the menu.

**New: more kinds of books.** Books read from right to left, and PDFs and comics when you set **View mode** to **page** and the page fits the width of the screen.

**All settings are in one place now,** in plainer words: open a book, then **Taps and gestures**, **Page turns**, **Page turn like paper**. What you chose before stays as it was.

**Not tried much yet:** folding has been tried on one e-reader, a Kindle Paperwhite Signature Edition. Buttons, right-to-left books, PDFs and comics have only been tried in KOReader on a PC. If something goes wrong, you can switch off **Fold a corner to bookmark** and **Also with page-turn buttons** in the menu, or go back to 0.4.1.

**Please tell me:** which e-reader you have, whether folding feels natural, whether you ever fold a page by accident, and whether your buttons or Bluetooth page turner work. You can write in the [issues](https://github.com/athrvk/pageturn.koplugin/issues) or on Reddit.

Thanks to watercolornpaper on Reddit for asking about buttons.

**Install:** in Storefront, search for "pageturn". Or download `pageturn.koplugin.zip`, unzip it, and replace the folder `pageturn.koplugin` in `koreader/plugins/`. Then restart KOReader.

# v0.4.1 · 2026-12-31

**Cleaner pages on Kobos with a colour screen.** On a Kobo Libra Colour, old letters stayed visible after turning the page with a finger. On colour Kobos the page now moves in slower, stronger steps, which leave much less behind. In dark mode that isn't enough, so there the screen blinks once after every turn. If you set **Full refresh rate** to **Never**, or switched on **Avoid mandatory black flashes in UI**, it doesn't blink.

You don't have to set anything. On other e-readers nothing changes.

**New setting: Page turn clean-up.** If old letters stay visible on your screen too, open a book, then **Taps and gestures**, **Page turns**, **Page turn clean-up**:

| | |
|---|---|
| **Normal** | how it starts on most e-readers |
| **Firm** | the page moves in slower, stronger steps; how it starts on colour Kobos |
| **Blink** | a full refresh after every turn with the finger |

So far one reader has tried this, on a Libra Colour. If you have another colour Kobo, please tell me how it looks in the [issues](https://github.com/athrvk/pageturn.koplugin/issues) or on Reddit.

Thanks to quarl0w on Reddit, who tried every choice and took photos.

**Install:** in Storefront, search for "pageturn". Or download `pageturn.koplugin.zip`, unzip it, and replace the folder `pageturn.koplugin` in `koreader/plugins/`. Then restart KOReader.

# v0.4.0 · 2026-12-30

**New: two columns turn like an open book.** The right page lifts, folds over the middle and lands on the left. Going back, the left page lifts and lands on the right. The next text is already on the back of the page while it turns, and a soft crease shows in the middle until the page has landed.

![Two columns, forward and back: the page folds over the middle, with the next text on its back](https://raw.githubusercontent.com/athrvk/pageturn.koplugin/main/docs/screenshots/columns.png)

- One page at a time looks and moves the same as before.
- **Page turn detail** works here too. At **Medium**, **Low** and **Zero** the back of the page stays blank until it lands, and at **Low** and **Zero** there is no crease.
- **Fixed:** after changing between one and two columns with a book open, the turning page could show the wrong text, or not move like paper at all.

Two columns have been tried by one reader on a real Kindle so far, and it works well there. If it feels slow or leaves grey marks on yours, please tell me in the [issues](https://github.com/athrvk/pageturn.koplugin/issues) or on Reddit, with the name of your e-reader.

Thanks to Irrationalhead on Reddit for the idea and for testing it.

**Install:** in Storefront, search for "pageturn". Or download `pageturn.koplugin.zip`, unzip it, and replace the folder `pageturn.koplugin` in `koreader/plugins/`. Then restart KOReader.

# v0.3.0 · 2026-12-30

**New: choose how much is drawn on the moving page.** Open a book, then **Taps and gestures**, **Page turns**, **Page turn detail**:

- **High:** shadows, and faint text on the back of the page. This is how it was, and how it starts.
- **Medium:** shadows only.
- **Low:** only the page's edge.
- **Zero:** plain paper, with no edge either.

![The same page turn at High, Medium, Low and Zero](https://raw.githubusercontent.com/athrvk/pageturn.koplugin/main/docs/screenshots/detail.png)

**Which one?** If you like how it looks now, leave it on High. The lower levels are for older screens, where the moving page can leave grey traces.

**On a Kindle Paperwhite (1st gen),** choose **Zero**, and set **Full refresh rate** to **Every 6 pages** in KOReader. A reader who tried it all there says the upright line on the right no longer appears. For all the detail and clean text, use **High** with **Every page**.

![Right edge of the page on a Paperwhite 1: clean with Zero, a grey line down the side with Low](https://raw.githubusercontent.com/athrvk/pageturn.koplugin/main/docs/screenshots/paperwhite1.png)

*Kindle Paperwhite (1st gen) after 10 pages without a full refresh: Zero on the left, Low on the right. Photos by redwilier on Reddit.*

Thanks to redwilier and Academic-Promise-536 on Reddit for the ideas and for testing.

**Install or update:** in Storefront or the App Store plugin, search for "pageturn". Or download `pageturn.koplugin.zip`, unzip it, and replace the folder `pageturn.koplugin` in `koreader/plugins/`. Then restart KOReader.

# v0.2.6 · 2026-12-29

**Kindle Paperwhite (1st gen): a little less grey after a turn.** The plugin's clean-up there left the white parts of the page alone. Each paper turn now ends with a full refresh, so the screen blinks once after a drag or swipe. The same goes for other devices that refresh this way, such as the Kindle Touch. Taps are unchanged.

**Some traces remain on the Paperwhite 1,** mostly a faint upright line where the page first lifts. For the cleanest page there, set **Full refresh rate** to **Every page** in KOReader.

If you'd rather have no blink, set **Full refresh rate** to **Never** in KOReader, or switch on **Avoid mandatory black flashes in UI**. More grey stays then.

On other devices nothing changes, so there is no need to hurry with this update.

Thanks to redwilier on Reddit for the report, and for trying this version on a Paperwhite 1.

**Install or update:** in Storefront or the App Store plugin, search for "pageturn". Or download `pageturn.koplugin.zip`, unzip it, and replace the folder `pageturn.koplugin` in `koreader/plugins/`. Then restart KOReader.
