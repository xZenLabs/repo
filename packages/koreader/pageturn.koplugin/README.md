# Page turn like paper, for KOReader

[![Downloads](https://img.shields.io/github/downloads/athrvk/pageturn.koplugin/pageturn.koplugin.zip?displayAssetName=false&label=downloads&color=black)](https://github.com/athrvk/pageturn.koplugin/releases)

**Turn the page with your finger, like in a real book.**

![A page of Alice's Adventures in Wonderland being turned: the corner lifts, the page rolls over, and a quick swipe carries it across](https://raw.githubusercontent.com/athrvk/pageturn.koplugin/main/docs/screenshots/hero.png)

- **The page follows your finger** the whole way, on your e-ink screen.
- **How you move is how it turns:** slow, quick, from a corner, or half way and back.
- **Nothing to set up.** Install it, open a book, and swipe.

**Install it right on your e-reader** with [Storefront](https://github.com/ultimatejimmy/storefront.koplugin) or the [App Store plugin](https://github.com/omer-faruq/appstore.koplugin): search for "pageturn". Or [download it](https://github.com/athrvk/pageturn.koplugin/releases/latest), unzip it, and copy the folder to `koreader/plugins/`. Then restart KOReader.

> **This plugin is new,** and so far it has been tried on eight devices: a Kindle Paperwhite Signature Edition (11th generation) and, by readers on Reddit, a Kindle Paperwhite (1st generation), a Kindle Paperwhite 3 (7th generation), a Kindle Paperwhite (12th generation), a Kindle Colorsoft, a Kobo Aura Edition 2, a Kobo Libra Colour and a PocketBook Era. Folding a corner has been tried only on the first of these, page-turn buttons only on the PocketBook Era, and books read from right to left, PDFs and comics only in KOReader on a PC. If you use another one, please [say how it goes](https://github.com/athrvk/pageturn.koplugin/issues).

## See it move

![Three turns: a slow one from the corner, a quick swipe, and a page brought back](https://raw.githubusercontent.com/athrvk/pageturn.koplugin/main/docs/screenshots/turn.gif)

Recorded in KOReader on a PC, and played at about the speed of the Kindle: 6 pictures a second. That is close to what its e-ink screen can do. On the real screen the moving page is pure black and white.

## Your finger decides

| You | The page |
|---|---|
| Drag slowly | rolls up tightly and stays under your finger |
| Swipe quickly | lifts wide and turns by itself |
| Start near a corner, or move up or down | tilts, and the corner lifts first |
| Drag a little, slowly, and let go | falls back |
| Drag to the right | the page before comes back (the other way round in a right-to-left book) |

**Taps stay KOReader's own.** If you want them to move too, KOReader has a simple animation of its own on many Kindles: **Taps and gestures**, **Page turns**, **Page turn animations**. The two go well together.

It counts as a normal page turn, so your statistics, bookmarks and progress work as always.

## Fold the corner

Pull the top corner of the page inwards and hold still for a moment: the page stays folded, just as you left it, and the next page shows behind it.

![A folded page corner with a soft shadow, and the next page behind it](https://raw.githubusercontent.com/athrvk/pageturn.koplugin/main/docs/screenshots/fold.png)

- **A fold is KOReader's own bookmark.** It's in your bookmark list, and bookmarks you already have show as a small fold. Without the plugin you see KOReader's mark again.
- **Keep going instead of holding still,** and the page turns.
- **Unfold it** with a tap on the corner, or by swiping a big fold back towards the corner. Tap again and it folds the way it was.
- **Turn a folded page** and its fold goes with it.
- **You can start** at the corner, along the outer half of the top edge, or on the top third of the outer edge. A quick swipe down from the top still opens the menu.
- **Holding too long, or not long enough?** Open a book, then **Taps and gestures**, **Page turns**, **Page turn like paper**, **Fold a corner to bookmark**: Short, Normal, Long, or Off.
- **On a device with a front light** you can switch on **Darker fold shadow in brighter light**, in the same menu. It's off at first.

Folds need pages: in continuous view, and on zoomed-in pages, you see KOReader's own mark.

## Choose how much is drawn

![The same page turn at four levels: High with shadows and text on the back, Medium with shadows, Low with only the page's edge, Zero with plain paper](https://raw.githubusercontent.com/athrvk/pageturn.koplugin/main/docs/screenshots/detail.png)

The less black there is on the moving page, the less grey it can leave behind on older screens. Open a book, then **Taps and gestures**, **Page turns**, **Page turn like paper**, **Detail on the moving page**:

| Detail | The moving page |
|---|---|
| **High** | has shadows, and faint text on its back; this is how it starts |
| **Medium** | has shadows only |
| **Low** | has only its edge |
| **Zero** | is plain paper, with no edge either |

## Where it works

- **Books with flowing text,** such as EPUB, one page at a time.
- **Two columns, like an open book.** The right page lifts, folds over the middle and lands on the left; going back, the left one lifts. On **High**, the back of the page already shows the text you are turning to.

  ![Two columns, forward and back: the page folds over the middle, with the next text on its back](https://raw.githubusercontent.com/athrvk/pageturn.koplugin/main/docs/screenshots/columns.png)

- **Books read from right to left.** If you switched on **Invert page turn taps and swipes** for the book, or KOReader's own language runs that way, you drag to the right to go on, and the page folds to the right.
- **PDFs and comics, one page at a time.** KOReader opens them in continuous view: in the bottom menu, set **View mode** to **page**. The page must fit the width of the screen. Pictures turn into fine black dots while the page moves, and get their greys or colours back when it lands; its back stays plain, on **High** too. If KOReader hasn't drawn the other page yet, as with big scans or after a jump, it turns that page itself. Reflowed text and zoomed-in pages stay with KOReader too.
- **Page-turn buttons too.** The page then takes about half a second longer to arrive. Press quickly, or hold the button, and pages turn at once as before. To switch it off, open a book, then **Taps and gestures**, **Page turns**, **Page turn like paper**, **Also with page-turn buttons**.
- **E-readers that can tell when their screen is done.** KOReader knows how to ask that on most Kindles and on many Kobo and other e-ink devices. If yours can't, the menu says so. PocketBooks work too: there the plugin gives every picture a fixed moment of its own.

In continuous view pages move the way they did before. The same goes if you switched off swiping in KOReader, or gave swipes another job, such as going back.

If something goes wrong, or your device is too slow for it, the plugin steps aside until you open the book again, and pages turn the normal way.

## Good to know

- **After a long, slow drag the screen blinks once.** That wipes away the faint traces the moving page leaves. Quick swipes don't need it. If you set KOReader to never do a full refresh, it doesn't blink.
- **On many Kobos, the Kindle Paperwhite (1st gen) and some other devices the screen may blink after every turn.** Their normal refresh skips parts of the page, which would stay pale or grey. If you'd rather have no blink, set **Full refresh rate** to **Never** in KOReader, or switch on **Avoid mandatory black flashes in UI**.
- **On the Kindle Paperwhite (1st gen)** the moving page can leave faint traces. What works best there, says a reader who tried it all: **Detail on the moving page** on **Zero**, and **Full refresh rate** on **Every 6 pages**. For all the detail and clean text, use **High** with **Every page**. Quick swipes also leave less than slow drags.

  ![Right edge of the page on a Paperwhite 1: clean with Zero, a grey line down the side with Low](https://raw.githubusercontent.com/athrvk/pageturn.koplugin/main/docs/screenshots/paperwhite1.png)

  *Kindle Paperwhite (1st gen) after 10 pages without a full refresh: Zero on the left, Low on the right. Photos by redwilier on Reddit.*
- **On Kobos with a colour screen** the page moves in slower, stronger steps, because old letters stayed visible after quicker ones. In dark mode that isn't enough, so there the screen also blinks after every turn, unless **Full refresh rate** is on **Never** or **Avoid mandatory black flashes in UI** is on. If you still see old letters then, set **Clean-up** to **Blink**. A reader tried this on a Libra Colour.
- **Old letters still visible after a turn?** In **Page turn like paper**, open **Old letters still visible?** and choose **Firm** for slower, stronger steps, or **Blink** for a full refresh after every turn.
- **Grey traces on an older screen?** Try a lower [page turn detail](#choose-how-much-is-drawn).
- **Languages:** the menu follows KOReader's language: English, Chinese (simplified), Dutch, French, German, Italian, Polish, Portuguese (Brazil), Russian, Spanish and Turkish. The translations were made with AI and no native speaker has checked them yet. If something sounds wrong, tell me or send a fix: each language is one file in [`l10n`](l10n), which [Poedit](https://poedit.net) can open.
- **Battery:** moving pictures cost a little more than a plain page turn. How much has not been measured yet.
- **To switch it off:** open a book, then **Taps and gestures**, **Page turns**, **Page turn like paper**, and untick **Turn pages like paper**. The switch only shows while a book is open.

## Install

On your e-reader: search for "pageturn" in [Storefront](https://github.com/ultimatejimmy/storefront.koplugin) or the [App Store plugin](https://github.com/omer-faruq/appstore.koplugin). By hand:

1. Download `pageturn.koplugin.zip` from the [latest release](https://github.com/athrvk/pageturn.koplugin/releases/latest) and unzip it.
2. Copy the folder `pageturn.koplugin` to `koreader/plugins/` on your device.
3. Restart KOReader, open a book and swipe.

## For developers

**Does your plugin draw on the page?** Then its drawing is missing from the page that comes in, until that page has landed: most plugins only know the current page. If yours can draw for any page, add this next to the `paintTo` of your view module, and it's there during the whole turn:

```lua
function MyPlugin:paintPageTo(bb, x, y, page)
    -- draw what belongs on this page; if it's the same on every page: self:paintTo(bb, x, y)
end
```

**Tests:** `tests/run.sh touch PART=1` runs a test in a PC build of KOReader; set `KOREADER` to its folder. The tests feed in a finger the way a touch screen does, and check every picture that goes to the screen.

## More for KOReader

- [Reading profile](https://github.com/athrvk/readingprofile.koplugin): the time left in the chapter, from your own pace.
- [Desk clock](https://github.com/athrvk/deskclock.koplugin): a calm clock for your desk that knows what's next.

License: [AGPL-3.0](LICENSE). The pictures show *Alice's Adventures in Wonderland* by Lewis Carroll, which is in the public domain.
