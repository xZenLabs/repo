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
