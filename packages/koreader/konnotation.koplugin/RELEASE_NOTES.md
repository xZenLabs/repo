# v0.11.0 · 2026-12-28

**Minor update**

Your highlights, notes, stickers and presets stay just as you left them. This update is smaller, and most of it came from your comments and issues.

- The book margin only changes if you want it to.
- Stickers can flip, sideways or upside down.
- Swipe to turn the pages of stickers and emoji.
- Tap outside a note, and it saves by itself.

Here is everything that changed:

## Book margin

- The plugin no longer widens the margin to fit the symbols. The symbols shrink instead. Like them bigger? You can still widen the margin.
- It works together with KOReader: change the margin there, and the plugin follows. Before, the plugin put its own margin back.
- Everything is in one place: plugin menu › **Book margin**, including a way to restore your original margin.
- If a sticker doesn't fit, the plugin still asks what to do. The choices you already made still count.
- If you asked for the margin to go back when there are no stickers left, it now happens the next time you open the book. That way, the text doesn't move while you read.

## Stickers and emoji

- Two new buttons on the sticker's card flip it sideways or upside down.
- Swipe left or right to change pages in the sticker and emoji windows.
- Dragging a sticker near the edge of the page no longer lags.

## Notes and highlights

- Tapping outside a note saves it. If you tap **Cancel** after changing something, it still asks.
- When you adjust a highlight with the arrows, commas, periods and quotation marks come along with the word.

## Fixed

- The notice about choosing a preset shows up only once per book, and only if you had already highlighted something there.
- The small line near the progress bar is gone.
- The panel leaves fewer marks on the screen when it closes.

## Issues solved in this version

- The page shifted to the right after 0.10.0 (#6)
- Color symbols made the margin wider (#9)
- Flip stickers (#7)
- Clean the screen after the panel closes (#10). It's on by default, and you can turn it off in the plugin menu.
- The arrows include punctuation (#4)
- The small line near the progress bar (#11)

Thank you to everyone who opened them! If something still doesn't look right, tell me in the issue.

## Help

The [wiki](https://dd-bug.github.io/wiki/) is more complete, and the [website](https://dd-bug.github.io/) has a new home page and a search. If you make plugins or tools, there is now a [page for developers](https://github.com/dd-bug/konnotation.koplugin/blob/main/docs/for-developers.md).

Something looks odd, or have an idea? [Open an issue](https://github.com/dd-bug/konnotation.koplugin/issues). Thank you to everyone who wrote!


**Install:** download `konnotation.koplugin.zip` below, unzip it, copy the `konnotation.koplugin` folder to `koreader/plugins/` and restart KOReader.

# v0.10.0 · 2026-12-25

**Minor update**

Your highlights, notes, stickers and presets stay just as you left them. After updating, a short guide shows what changed.

- Fewer taps: open the panel, or mark right away, when you select text.
- Fix or extend a highlight without starting over.
- Nine color themes inspired by books.
- Save a word with its meaning, right on the page.
- A symbol for each color, great for black-and-white screens.
- Drag stickers, or make them see-through.
- Spanish, French and Italian.
- Notes: the error is fixed, and a tap outside no longer loses your text.

And these are only some of the changes:

## Highlighting

- **Choose what happens when you select text:** the usual menu, straight to the panel, or mark at once with your last category and color.
- **One word too many or too few?** Use the arrows, in the panel or on the card.
- **A long piece is missing?** Tap **Extend passage** and hold the last word. You can turn the page on the way.
- The trash is always in sight on the card, and you can choose which buttons show in **More**, and in what order.
- The color band is a little shorter, so there is space between the lines. You can choose thick, medium or slim.

## Colors

- **Color themes:** nine sets of colors inspired by books, such as Emma, Moby Dick and Dorian Gray. See how each one looks before using it. Your categories and labels stay the same.
- **Color symbols:** each color can have its own symbol, in the panel and in the margin. They help on black-and-white screens and if some colors are hard for you to tell apart.
- Dark colors are lightened when they would hide the text. This is only on screen, and you can turn it off.

## Words

- **Save with meaning:** look a word up in the dictionary and keep it marked in the book, with its meaning one tap away.
- It works with FloatDict too.

## Stickers

- Drag a sticker, tap where you want it or use the arrows.
- Make it see-through, to read what is under it.
- When one doesn't fit, choose for each margin: make room, make the sticker smaller or leave it as it is.
- Looking for more? The new [sticker library](https://dd-bug.github.io/#/biblioteca) has 14 packs, ready to download.

## Languages and menu

- The plugin and its four presets now speak **Spanish, French and Italian**, besides English and Portuguese. If something sounds odd, please tell me.
- The menu is organized by what you want to do, and the quick setup is new, with a place to practice.

## Fixed

- Writing a note from the selection menu no longer gives an error.
- Writing a note or placing a sticker no longer closes the newest KOReader builds (nightly).
- Tapping outside a note you are writing no longer throws it away: the plugin asks if you want to save it.

## Help

The new [wiki](https://dd-bug.github.io/wiki/) explains everything step by step, with pictures. Still stuck, or have an idea? [Open an issue](https://github.com/dd-bug/konnotation.koplugin/issues).

Thank you to everyone who sent ideas and kind words. Many of these changes came from you!


**Install:** download `konnotation.koplugin.zip` below, unzip it, copy the `konnotation.koplugin` folder to `koreader/plugins/` and restart KOReader.

# v0.9.59 · 2026-12-23

**Patch update**

The plugin is now under the AGPL-3.0 license, the same one KOReader uses, and the license comes inside the plugin folder. Nothing changes in how you use it.


**Install:** download `konnotation.koplugin.zip` below, unzip it, copy the `konnotation.koplugin` folder to `koreader/plugins/` and restart KOReader.
