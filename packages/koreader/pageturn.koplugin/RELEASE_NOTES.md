# v0.6.0 · 2027-01-02

**New: the menu speaks your language.** It follows the language KOReader is set to. Besides English there are ten: Chinese (simplified), Dutch, French, German, Italian, Polish, Portuguese (Brazil), Russian, Spanish and Turkish.

**New: a tip about folding.** After you turn five pages by hand, a short message tells you once that you can fold a corner to bookmark the page. Tap or swipe to close it. It doesn't come if you switched folding off.

Turning pages works just as it did in 0.5.1.

**Not checked yet:** the translations were made with AI, and no native speaker has read them. This version has only been run in KOReader on a PC so far.

**Please tell me** if something sounds wrong in your language, or if you'd like another one. Each language is one file in [`l10n`](https://github.com/athrvk/pageturn.koplugin/tree/main/l10n), which [Poedit](https://poedit.net) can open. You can write in the [issues](https://github.com/athrvk/pageturn.koplugin/issues) or on Reddit.

**Install:** in Storefront, search for "pageturn". Or download `pageturn.koplugin.zip`, unzip it, and replace the folder `pageturn.koplugin` in `koreader/plugins/`. Then restart KOReader.

# v0.5.1 · 2027-01-02

**New: it works on PocketBooks.** Until now the plugin couldn't tell there when the screen was done, so it switched itself off. A reader tried it on a PocketBook Era: the page follows the finger, and the page-turn buttons work too.

On other e-readers nothing changes, so you can stay on 0.5.0 if you like.

**Not tried much yet:** the Era is the only PocketBook it has been tried on. If old letters stay visible after a turn, open a book, then **Taps and gestures**, **Page turns**, **Page turn like paper**, **Old letters still visible?**, and choose **Blink**.

**Please tell me** how it goes on your PocketBook, and which one you have. You can write in the [issues](https://github.com/athrvk/pageturn.koplugin/issues) or on Reddit.

Thanks to CodytheHero on Reddit for asking for the Era and testing it.

**Install:** in Storefront, search for "pageturn". Or download `pageturn.koplugin.zip`, unzip it, and replace the folder `pageturn.koplugin` in `koreader/plugins/`. Then restart KOReader.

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
