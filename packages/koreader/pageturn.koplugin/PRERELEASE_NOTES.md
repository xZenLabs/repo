# v0.4.1-beta.1 · 2026-12-30

**This is a test version,** for screens where old letters stay visible after a page turn, such as the Kobo Libra Colour. If your pages look clean, stay on 0.4.0: nothing else is new here.

**New: Page turn clean-up.** Open a book, then **Taps and gestures**, **Page turns**, **Page turn clean-up**:

| | |
|---|---|
| **Normal** | the same as 0.4.0 |
| **Firm** | the page moves in slower, stronger steps |
| **Soft wipe** | the page turns light grey for a moment, then white |
| **Strong wipe** | the same, with a darker grey |
| **Blink** | a full refresh after every turn with the finger |

Taps are not changed by any of these. In night mode the two wipes do nothing.

These have only been tried in the PC simulator, which can't show old letters. So nobody knows yet which one helps.

**How to test**
1. Set KOReader's **Full refresh rate** to **Never**, so that it doesn't clean the page in between. Remember what it was.
2. Pick a clean-up, and turn about 5 pages with quick swipes. Stop on a page with a lot of white, such as the end of a chapter.
3. Can you still see old letters? Does the way it cleans up bother you?
4. Do the same with the others, then set the refresh rate back.

Please tell me in the [issues](https://github.com/athrvk/pageturn.koplugin/issues) or on Reddit which e-reader you have and which one looked best.

**Install:** in Storefront, search for "pageturn" and open its versions. Switch on **Allow pre-release updates**, then choose 0.4.1-beta.1. Or download `pageturn.koplugin.zip`, unzip it, and replace the folder `pageturn.koplugin` in `koreader/plugins/`. Then restart KOReader. To go back, install 0.4.0 the same way.

# v0.4.0-beta.1 · 2026-12-30

**This is a test version.** It has only been tried in the PC simulator so far, not on a real e-reader. If you'd rather wait, stay on 0.3.0.

**New: two columns turn like an open book.** The right page lifts, folds over the middle and lands on the left. Going back, the left page lifts and lands on the right. The next text is already on the back of the page while it turns, and a soft crease shows in the middle until the page has landed.

![Two columns, forward and back: the page folds over the middle, with the next text on its back](https://raw.githubusercontent.com/athrvk/pageturn.koplugin/open-book/docs/screenshots/columns.png)

- One page at a time looks and moves the same as before.
- **Page turn detail** works here too. At **Medium**, **Low** and **Zero** the back of the page stays blank until it lands, and at **Low** and **Zero** there is no crease.
- **Fixed:** after changing between one and two columns with a book open, the turning page could show the wrong text, or not move like paper at all.

**Please tell me:** which e-reader you have, whether you read sideways or upright, whether the page keeps up with your finger, and whether it leaves grey traces. You can write in the [issues](https://github.com/athrvk/pageturn.koplugin/issues) or on Reddit.

Thanks to Irrationalhead on Reddit for asking for this.

**Install:** in Storefront, search for "pageturn" and open its versions. Switch on **Allow pre-release updates**, then choose 0.4.0-beta.1. Or download `pageturn.koplugin.zip`, unzip it, and replace the folder `pageturn.koplugin` in `koreader/plugins/`. Then restart KOReader. To go back, install 0.3.0 the same way.
