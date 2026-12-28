<div align="center">

<img src="docs/readme/hero.webp" width="900" alt="KOnnotation Suite: an active reading suite for KOReader. Two e-readers show a page with highlights and the panel">

English · [Português](README.pt-BR.md)

[What it does](#what-it-does) · [Walkthrough](#walkthrough) · [ZenOS and Annotations Viewer](#works-with-zenos-and-annotations-viewer) · [Presets](#presets) · [Preset and sticker makers](#make-presets-and-stickers-in-your-browser) · [Install](#install) · [Wiki](https://dd-bug.github.io/wiki/) · [What was tested](#what-was-tested) · [Thanks](#thanks)

</div>

**KOnnotation Suite** is an **active reading suite** for [KOReader](https://github.com/koreader/koreader): you read in conversation with the book, and what you felt and thought stays on the page.

- **Highlights that mean something.** Each one gets a **category** (what you felt, a line, the plot) and a **label** ("lol", "favorite", "twist").
- **Notes that are easy to see.** Tap a highlight and its note opens right there, next to the text.
- **Emojis and stickers.** Add emojis to your notes, and place stickers on the page, each one linked to its note.

It works in plain KOReader and with [ZenOS](https://github.com/xZenLabs/zen-os). Most screens look the same in both; where they differ, you'll see the two side by side. The plugin speaks English, Portuguese, Spanish, French and Italian.

This page is the tour. For step-by-step instructions, there is a [wiki](https://dd-bug.github.io/wiki/), in the same five languages.

<img src="docs/readme/idea.webp" width="900" alt="The same page without the plugin and with it">

## What it does

| You can… | How |
|---|---|
| **Mark** | Category and label in one small panel, next to the text |
| **Annotate** | Notes with emoji, kaomoji and classic emoticons |
| **Keep words** | Save a word from the dictionary with its meaning, one tap away |
| **Paste stickers** | Anywhere on the page. They follow the text when the font changes |
| **Shrink to fit** | *Auto* shrinks a sticker so it fits in the margin and doesn't cover the text |
| **Make room** | The book's margins can also grow to fit your stickers |
| **Recognize at a glance** | 21 masks, 24 margin symbols, tags and your own icons |
| **Change the colors** | Nine color themes, named after books |
| **Read without relying on color** | A symbol for each color, if some look alike to you or your screen has no color |
| **Choose a preset** | Four included, five examples to copy, or your own. One per book, if you like |
| **Get more stickers** | A [library with 14 free packs](https://dd-bug.github.io/#/biblioteca), ready to download |
| **Create in the browser** | A [preset maker and a sticker maker](https://dd-bug.github.io/), with nothing to install |
| **Find it again** | Search and filter by category or label |
| **Export** | Highlights leave KOReader with their category and label |
| **Work with others** | Fits into ZenOS and Annotations Viewer, if you use them |
| **Sync with BookOrbit** | Highlights and notes go through its sync, and your stickers come back with them |
| **Leave whenever you want** | They are KOReader's own highlights. Remove the plugin and they stay in the book |

> **Status: getting ready for 1.0.** I use it on my Kindle, and each version is tested in the KOReader emulator.

## Walkthrough

### First time

The first time you open a book after installing, a short setup appears. You choose the language, a preset (KS special is already picked as a suggestion), the categories and masks you want, and what happens when you select text. At the end you can practice, without touching the book. On a screen without color, one more step offers a symbol for each color.

No time now? *Use the default* gets everything working with Vanilla+. Nothing here is final: you can change it all later, in the plugin menu.

<img src="docs/readme/setup.webp" width="900" alt="The quick setup">

### Mark, read, annotate

Everything starts with the gesture you already know: hold a word, drag, and tap Highlight. Instead of only a color, a small panel opens next to the text.

<img src="docs/readme/walk-mark.webp" width="900" alt="Five steps: select the text, the panel opens, pick category and label, come back to it, write a note">

1. **Select the text** and tap Highlight, in the menu you already use.
2. **The panel opens** with the last combination you used, without covering the passage. Want fewer taps? In *When you highlight* › *When you select text*, the panel can open right away, or *Smart Highlight* can mark at once with your last choice. When the panel opens by itself, the passage only becomes a highlight when you tap a label, so you can still adjust it, translate it or change your mind. If you go straight to the note or the sticker, it is marked with your last choice, and you can change it later.
3. **Pick a category and a label.** The category answers "why did I mark this?" and the label, "what did I think?". The passage changes as you tap.
4. **Come back whenever you want.** Tap the highlight and its card opens, with the note. *Change* opens the labels again, and the trash can deletes it, with an undo. If there is no note yet, the labels are already open.
5. **Write a note** if you feel like it: tap the pencil. The Emoji button has emoji, kaomoji and classic emoticons, and remembers the ones you use most. Picked the wrong one? The erase button in the corner takes it out, and the window stays open.

### Words and meanings

Looked up a word? Keep it, with the meaning, right where you found it.

<img src="docs/readme/words.webp" width="900" alt="Two steps: the dictionary with the Save with meaning button, and the saved word with its meaning on the card">

In the dictionary, tap **Save with meaning** (with ZenOS, it is below the icons). The word gets an outline of its own, different from your highlights, and the meaning goes into its note. Tap the word any time to read it again. To turn this off: plugin menu › *Dictionary and plugins* › *Save words with their meaning*. The words you already saved stay in the book.

### Stickers

Some passages don't need words. A sticker says it with an expression, right on the page, like in a paper book.

<img src="docs/readme/walk-sticker.webp" width="900" alt="Eight steps to place and adjust a sticker">

1. **Tap the sticker button**, in the panel or on the card.
2. **Choose one.** Each tab is a pack, and the star keeps your recent and most used ones. It shows up on the page right away, next to the passage.
3. **Put it where you want:** in the margin, between lines or over the text. Tap the spot, drag it, or use the arrows to get it just right. While you drag, the card gets out of the way.
4. **Adjust it on the same card.** S, M and L are one, two and three lines of text. The − and + buttons fine-tune the size, the curved arrows rotate it, and the triangles flip it sideways or upside down. *Transparency* lets the text show through: hold the lock to use it.
5. **Tap Done.** Nothing is saved before that, and Cancel undoes everything. The sticker holds on to the nearest word, so it stays in the right place when you change the font.
6. **Doesn't fit in the margin?** The plugin asks once per book what to do on each side. You can also answer for all your books.
7. **It is part of the note:** open the highlight and it's there.
8. **It goes to your lists too**, such as the one in Annotations Viewer.

### Stickers and margins

Every book has a different margin, and a sticker that looks great in one could cover the words in another. There are two ways to solve it, and they work together: the sticker adjusts to the margin, or the margin adjusts to the sticker.

#### The sticker shrinks to fit

<img src="docs/readme/auto.webp" width="900" alt="The same sticker in a narrow, a medium and a wide margin. Auto shrinks it in the first two">

The sticker above is always set to **L**. In the narrow margin it shrinks so it doesn't cover the text, and **Auto** lights up. As the margin grows, so does the sticker, until it fits at full size and Auto turns off. However narrow the margin is, it keeps shrinking until it fits.

**When Auto lights up:** all three have to be true.

1. The sticker is in the margin, not over the text.
2. The option for that side is *Make the sticker smaller*.
3. The size you chose doesn't fit there.

Auto is a sign, not a switch: tap it to see what it means. It never changes the book's margins. To pick another option for either side: plugin menu › *Book margin* › *For stickers*.

#### The margin grows to fit the stickers

<img src="docs/readme/room.webp" width="900" alt="Three steps: a page with narrow margins, the question Make room for stickers, and the page with wider margins and a sticker beside the text">

1. **You place a sticker that doesn't fit in the margin.** After you tap Done, the plugin asks what to do. It asks once per book, for both sides together, and a small page shows how each choice looks.
2. **You choose for each side:** *Make room in the margin*, *Make the sticker smaller* or *Leave it as it is*. Tick *Use this answer for all books* and it won't ask again.
3. **The margin opens just enough** for that sticker, and only on the side where you placed it. The text rearranges itself and your highlight stays in place.

**If you delete all the stickers on a side**, its margin stays open, so your page doesn't change by surprise. Prefer it back as it was? Choose *Put it back* in the same question, or turn it on later in the menu. The margin then goes back the next time you open the book, so the text never moves while you read. A notice reminds you, and lets you keep the margin open instead. Can't wait? Use *Restore the original margin*.

To change your answer: plugin menu › *Book margin* › *For stickers*, for this book or for all of them.

**More stickers:** the [sticker library](https://dd-bug.github.io/#/biblioteca) has 14 free packs. Pick one, download the `.zip` and copy it to `koreader/konnotation/figurinhas/`.

**Your own packs:** a folder with images is a pack. Put the folder, or a `.zip`, in `koreader/konnotation/figurinhas/` and open the sticker window. The [sticker maker](https://dd-bug.github.io/#/figurinhas) prepares the images and the `.zip` for you. PNG with a transparent background and a white border works best, also in night mode.

### Find it again

This is where the labels pay off. Months later, the list doesn't show only what you marked: it shows why.

<img src="docs/readme/find.webp" width="900" alt="The list of highlights in Annotations Viewer and in ZenOS">

Looking for the funny parts? Search for "lol". Want only the lines you saved? Filter by category.

## Works with ZenOS and Annotations Viewer

KOnnotation Suite works on its own, in plain KOReader. If you also use one of these two plugins, it recognizes them and joins in, with nothing to set up.

<img src="docs/readme/works.webp" width="900" alt="KOnnotation Suite in the selection bar, menu and list of ZenOS, and in the cards, details and filters of Annotations Viewer">

| | [ZenOS](https://github.com/xZenLabs/zen-os) | [Annotations Viewer](https://github.com/xblain/annotationsviewer.koplugin) |
|---|---|---|
| **Marking** | The marker icon in Zen's selection bar opens the panel | — |
| **Menu** | The plugin gets a tab next to Zen's icons | — |
| **List** | Category › label, mask and sticker on every highlight | The same, on every card |
| **Search** | Finds categories and labels | Finds categories and labels |
| **Filters** | Styles appear with your category names | Styles appear with your category names |
| **Details** | — | Styles and colors appear with the names from your preset |

Each book uses its own preset, also in the lists. Prefer them as they were? In the plugin menu, open *Dictionary and plugins* and turn off *Labels in Annotations Viewer*; it applies to both.

## Works with BookOrbit

[BookOrbit](https://github.com/bookorbit/bookorbit) is a library you host yourself, and its KOReader plugin syncs highlights and notes. KOnnotation Suite uses KOReader's own highlights, so they sync like any other. Emoji are part of the note's text, so they go too.

BookOrbit doesn't store the sticker images, and it doesn't need to. A sticker is a short line at the end of the note, like `[sticker: reactions/enchanted]`. That line travels with the note, and wherever KOnnotation Suite is installed, it becomes the sticker again.

| What happened | What you see when KOnnotation Suite is back |
|---|---|
| You removed the plugin, kept reading and marking, and installed it again | Every sticker in its exact place. New highlights get their category and label |
| You deleted the book and BookOrbit brought it back | Every sticker in its exact place, every highlight in its own color, and the preset you chose for that book |
| You opened the book on another device | The stickers appear in the margin, next to the passage. Move them wherever you like |

Good to know:

- While the plugin is away, the sticker line shows as plain text in the note. Leave it there: if you erase it, the sticker goes with it.
- The exact places are kept on your device, in `koreader/konnotation/`. Keep that folder when you remove the plugin.
- Stickers from your own packs need the pack on the device. Without it, you see the sticker's name.
- Colors sync normally, with one exception: brown. The plugin adds that color to KOReader, so BookOrbit doesn't know it and returns it as yellow. If you marked something in brown, the plugin makes it brown again. If you ever want to turn a brown highlight yellow, do it on the device, not on the BookOrbit site.

## Make it yours

The plugin has its own tab in the reader menu. That's where you choose the preset of each book and change names, labels, masks and symbols.

<img src="docs/readme/yours.webp" width="900" alt="The plugin menu, the presets, the categories and labels, and the settings of a category">

A **mask** is how a category looks in the text: an underline, a wavy line, a frame, stripes. The **symbol** in the margin helps you find the passage while flipping pages, and tapping it opens the highlight. Together they tell categories apart even on a black-and-white screen.

<img src="docs/readme/masks.webp" width="900" alt="The list of masks and the symbols for the margin">

### Colors and accessibility

<img src="docs/readme/colors.webp" width="900" alt="Color themes, the preview of a theme, a symbol for each color, and the same page with symbols, in black and white and at night">

**Color themes** change the ten colors at once: Wonderland, Emma, Dorian Gray, Oz, Wuthering Heights, Don Quixote, Moby Dick, Walden and Secret Garden. The preview uses your own categories and says where each theme works best and what to watch out for. Only the colors change: categories, labels and notes stay as they are.

**Color symbols** give each color a symbol, the same in every category and preset, in the margin and in the panel. Choose between *Pictures*, *Simple shapes* and [ColorSym](https://colorsym.com). They help if some colors look alike to you, or if your screen has no color. While they are on, the category symbols are hidden and the plugin's own colors are used. Turn them off and everything goes back to how it was.

### Every setting, and where to find it

| In the plugin menu | What you can change |
|---|---|
| **Preset for this book** | The preset of the open book, or *Follow the default*. Also here: the default for new books, *Use a file of mine…*, *Save as my preset* and *Back to the original* |
| **Categories and labels** | The preset's name, the categories, the labels and the short text that explains each one |
| **Masks and symbols** | For each category: its mask, and what goes in the margin (one of the 24 symbols, your own icon, a tag of up to 3 characters, or nothing), in black or in the label's color. You can also turn off a category you don't use. *Height of band masks*, for the ones that cover the text (highlight, invert, stripes and patterns): *Thick* (the whole line), *Medium* (you can see the space between the lines) or *Slim*. *Show symbols in the margin* turns them all on or off |
| **Book margin** | *For symbols*: *Keep the margin* (the symbols shrink to fit) or *Widen the margin* (they get bigger). *For stickers*: what to do when one doesn't fit, on each side, in this book or in all. *Restore the original margin* brings the book's own margin back. These are the same margins you see in KOReader's own menu, so want an exact value? Set it there, and everything adjusts to it |
| **Reorganize highlights** | Changed your preset, or your mind? Switch the category and label of this book's highlights, in groups or one by one. There is an undo |
| **Colors and accessibility** | *Color themes*, *Color symbols*, and *Adjust colors for readability* (on by default: colors you picked in ZenOS or with a patch only change where they would make reading harder) |
| **When you highlight** | *When you select text* (show the menu, open the panel, or *Smart Highlight*, which marks at once) · *“More” always open* (in the panel, on the card or both) · *Buttons in “More”* (their order, and which ones stay out of Others) · *Undo notice when deleting* |
| **Dictionary and plugins** | *Save words with their meaning* · *Export with category and label* · *Labels in Annotations Viewer* · *Show the tab in Zen mode*, if you use ZenOS · the FloatDict options, if you use it |
| **Stickers** | How to add a pack, and which packs show up. Hold a pack's name to see or edit its credit |
| **Font and notes** | The plugin's font · the notes on the card (font, size, alignment and how many lines show) · the emoji font |
| **Setup and help** | *Quick setup* (the first screens again) · *What’s new* (a short guide) · the language · *Check for update* · *Check Annotations Viewer and Zen* (if labels don't show in the lists) · *Start over* |

Not sure what something does? Hold any menu item and it explains itself. In the panel, hold a category or a label to read its text.

The panel and the card also let you adjust where the passage starts and ends. Tap the arrows next to *Start* and *End* to move one word at a time, with its punctuation: the card shows the passage as it changes, *Done* keeps it and *Cancel* takes it back. For a long passage, open *More › Extend passage* and hold the word it should reach, even on another page. If you delete a highlight, a small notice lets you undo it; you can turn that off in *When you highlight*. With ZenOS, you can pin the page too.

Prefer a gesture? In KOReader's gesture manager, *KOnnotation Suite: categories and labels* opens your preset at a glance, and *KOnnotation Suite: color symbols* turns the symbols on and off.

## Presets

A preset is a way of reading: categories, labels, masks and symbols that go together. Four come with the plugin: **KS special**, for reading fiction with your heart; **Notice and Note inspired**, for paying attention to the story; **How to Mark a Book inspired**, for studying; and **Vanilla+**, the simplest one. In Vanilla+, each category has the name of a KOReader style and each label has the name of a color. It's also where *Start from scratch* begins, and the one you get if you skip the setup.

In KS special, each color keeps one meaning in every category. Blue is always something sad: *ouch* is what you felt, *aching* is how a line sounds, *loss* is what happened in the plot. The soft colors in every preset come from ImSoRight's *customize highlight colors* patch, the one that inspired this plugin. In KS special, the names that patch gives the colors (annoying, funny, cute, sad…) inspired the labels too.

<img src="docs/readme/presets.webp" width="900" alt="The four presets that come with the plugin">

Those are only a start. A category can be anything: a character, a genre, a question for your book club. Here are five examples to try or to change:

<img src="docs/readme/preset-ideas.webp" width="900" alt="Five example presets: Who is who, Genre shelf, Book club, Language learner and Writer’s eye">

| Example | The idea |
|---|---|
| **Who's who** | Each category is a character, and each color means the same for everyone |
| **Genre shelf** | Each category is a genre, with its typical moments |
| **Book club** | What to talk about, what to read aloud and what earned a star |
| **Language learner** | Words, expressions, grammar and culture |
| **Writer's eye** | How the author did it, and not only what happened |

The preset changes how you see the same page. This is the first chapter of *Pride and Prejudice* with three of them:

<img src="docs/readme/preset-pages.webp" width="900" alt="The same page with the presets Who is who, Genre shelf and Book club">

**To use an example:** download the file from [`docs/presets-de-exemplo`](docs/presets-de-exemplo), copy it to `koreader/konnotation/presets/` and choose it in the plugin menu.

**To make your own:** change one in the plugin, or use the [preset maker](#preset-maker), right below. Made one you like? Share it!

## Make presets and stickers in your browser

Typing on a Kindle takes patience. On **[dd-bug.github.io](https://dd-bug.github.io/)** you do it on your computer or phone, and take the finished file to the device. There is nothing to install, and the site speaks the same five languages as the plugin.

There is also a [library](#sticker-library) of ready-made stickers and the [wiki](https://dd-bug.github.io/wiki/), all in the same place.

### Preset maker

<img src="docs/readme/maker-presets.webp" width="900" alt="Four steps in the preset maker: pick a starting point, set up the categories, name the colors, see the panel before saving">

Start from a blank preset, from one of the presets that come with the plugin, or from a file someone shared. The panel on the side changes as you write, and the page tells you if something is missing. If you want to share it with more people, you can add translations.

**When it's done:** save the `.json` file, copy it to `koreader/konnotation/presets/` and choose it in the plugin menu.

### Sticker maker

<img src="docs/readme/maker-stickers.webp" width="900" alt="Four steps in the sticker maker: drop your images, give them names, see them in a book, download the pack">

Drop your images and the page does the boring part: it crops the empty space, adjusts the size and, if you want, removes the white background and adds a white border. You choose the names, the cover and the order.

**When it's done:** copy the `.zip` to `koreader/konnotation/figurinhas/` and open the sticker window. KOReader unpacks it by itself, without a restart.

### Sticker library

<img src="docs/readme/library.webp" width="900" alt="The sticker library: six packs, each with its stickers, theme, author, license and download button">

Don't feel like making your own? There are 14 free packs, from emoji faces and speech balloons to dragons, cats and cups of tea. Filter by theme, open a pack to see every sticker, and download the ones you like. They install like any other pack, and each one shows who made the art and its license.

**Do you draw?** I'd love to have your stickers there, with full credit to you. Please [open an issue](https://github.com/dd-bug/konnotation.koplugin/issues) and tell me about them.

### Your files stay with you

In the makers, everything happens in your browser: nothing you write and no image is sent anywhere. When you share, sign with a nickname, and use only images that are yours or that you may use. Sticker packs made there carry the CC BY 4.0 license: anyone may use and change them, giving credit.

## How it works

KOReader already saves a style and a color with each highlight. KOnnotation Suite doesn't create another kind of highlight: it reads those two things and shows them with the names and the look of your preset. That's why nothing is lost if you remove it.

<img src="docs/readme/how.webp" width="900" alt="Three diagrams: the first time, every day, and what the book stores and what you see">

<details>
<summary><b>More details</b></summary>

| KOReader stores | You see (KS special) |
|---|---|
| highlight + purple | line › favorite |
| underline + yellow | felt › lol |
| invert + turquoise | plot › key moment |

- There are up to 4 categories because KOReader has 4 highlight styles.
- A sticker is a short line at the end of the note, such as `[sticker: reactions/enchanted]`, so other apps see text. Its position is saved with the highlight.
- Brown is a color added by the plugin.
- Books that already had highlights open as **Legacy**: they stay as KOReader shows them until you choose a preset. A notice, once per book, takes you to the list. To go back, choose **Legacy** again in **Preset for this book**.

</details>

## Install

1. Go to the [latest release](../../releases/latest) and download `konnotation.koplugin.zip`.
2. Unzip it and copy the whole `konnotation.koplugin` folder to `koreader/plugins/`.
   **Watch out for a folder inside a folder:** some unzip programs create an extra one. If you open `konnotation.koplugin` and find another `konnotation.koplugin` inside, copy only the inner one, or KOReader won't find the plugin.
3. Restart KOReader. The quick setup appears once, right after it opens.

| To… | Do this |
|---|---|
| **Update** | Plugin menu › *Setup and help* › *Check for update* |
| **Start over** | Same menu › *Start over*. It deletes your presets, icons and stickers, and keeps highlights and notes |
| **Remove** | Delete the folder. Highlights and notes stay in the book; masks, labels and sticker images stop showing |

## What was tested

These are the versions tested together with KOnnotation Suite. With FloatDict, tap its Highlight button to mark at once, or hold it to open the panel. Its Save button can also mark the word in the book, with the meaning.

<img src="docs/readme/tested.webp" width="900" alt="The FloatDict window with its buttons, and a word saved from it, with the meaning on the card">

| With | Version | Result |
|---|---|---|
| [KOReader](https://github.com/koreader/koreader) | 2026.07 | Everything in this page |
| [ZenOS](https://github.com/xZenLabs/zen-os) | 4.4.2 | Uses Zen's icons, selection bar and annotation list |
| [Annotations Viewer](https://github.com/xblain/annotationsviewer.koplugin) | 0.6 | Category › label, masks, stickers and search |
| [FloatDict](https://github.com/imanubdesigner/FloatDict.koplugin) | 6.4.1 | Its Highlight and Save buttons work with the panel and the saved words |
| [Bookends](https://github.com/AndyHazz/bookends.koplugin) | 6.0.1 | Side by side, no conflict |
| [Book Nook Charms](https://github.com/KitanaCode/booknookcharms.koplugin) | 1.1.0 | Side by side, no conflict |
| [BookOrbit](https://github.com/bookorbit/bookorbit) | December 2026 | Stickers come back in the three cases above. Tested with its plugin's own code, not yet with a real server |
| [Pencil](https://github.com/mysticknits/pencil.koplugin) | December 14, 2026 | A passage highlighted with the pen gets the right category and label. The eraser deletes the highlight along with its sticker |
| [Ink Away](https://github.com/EmirErtorer/ink-away.koplugin) | 4.8.0 | A passage highlighted with the pen gets the right category and label. The handwritten note is on the card, in *More › Handwritten note* |
| [Tomedown](https://github.com/imanubdesigner/tomedown.koplugin) | 3.5.0-beta.3 | The exported file includes category, label, note and sticker. For the name to be included, keep Tomedown’s color option on |
| [Aleph](https://github.com/lara-2-ko/aleph.koplugin) | 1.5.18 | Its Highlight button opens the panel, and its color dots highlight right away |
| [Appearance](https://github.com/Euphoriyy/appearance.koplugin) | 1.10.0 | Colors match in both, even when you change them in one |
| [Seekquel](https://github.com/sabristratos/seekquel-koreader-plugin) | December 25, 2026 | The label’s name goes along. The category doesn’t yet, and the sticker shows as text. Tested without a connected account |

**No conflict found** with 14 more plugins: [AirPlaneMode](https://github.com/kodermike/airplanemode.koplugin) 2.0.1 · [Bookshelf](https://github.com/AndyHazz/bookshelf.koplugin) 7.0.2 · [Incognito](https://github.com/Craftwork2720/incognito.koplugin) 1.3 · [KOPencil](https://github.com/yanllsama/kopencil.koplugin) 1.03 · [Ligature](https://github.com/Pixxel123/ligature.koplugin) 1.0.3 · [Meguru](https://github.com/Craftwork2720/meguru) 1.10.1 · [Murdoku](https://github.com/ratherDashing/murdoku.koplugin) 1.3.0 · [OrbitShelf](https://github.com/BrownTigerz/orbitshelf.koplugin) 2.2.17 · [Reading Log](https://github.com/stevenzamora1/reading-log) 1.5.3 · [Reading style](https://github.com/omer-faruq/readingstyle.koplugin) 1.2.0 · [SimpleUI](https://github.com/doctorhetfield-cmd/simpleui.koplugin) 3.2.1 · [Vocábulo](https://github.com/beater-studios/vocabulo_game.koplugin) 1.3.0 · [ZenFM](https://github.com/xZenLabs/zen-fm) 1.2.2 · [ZenPM](https://github.com/xZenLabs/zen-pm) 1.8.0.

Tested with version 0.11.0, in the KOReader emulator. Pencil and Ink Away were tested without a real pen. The plugins without conflict were tested one at a time, and then together, in groups. The test marks a passage, picks a category and a label, types a note, places a sticker, changes the font size, goes to the library and opens the book again. It covers what KOnnotation Suite does, not every feature of the other plugins.

The screens come from the KOReader emulator, at the size of a Kindle Paperwhite and in color. On a black-and-white device the colors become grays: masks and symbols are what tell categories apart. If a new version of Annotations Viewer or ZenOS changes too much, the extras turn themselves off and the rest keeps working.

Developers: `busted` in the root folder runs the automated tests.

## Thanks

KOnnotation Suite exists because other people shared their work.

Built with [Claude Code](https://claude.com/claude-code). Made in Brazilian Portuguese first. 🇧🇷

**Ideas and code**

- [KOReader](https://github.com/koreader/koreader) and its community: the reader everything here stands on.
- [ImSoRight](https://github.com/ImSoRight/KOReader.patches), author of the *customize highlight colors* patch: where the idea of giving each color a meaning came from. The soft colors in every preset come from there too, and the names it gives them inspired the labels of KS special (AGPL-3.0).
- [ZenOS](https://github.com/xZenLabs/zen-os), by xZenLabs, and [Annotations Viewer](https://github.com/xblain/annotationsviewer.koplugin), by xblain: the plugins this one extends.
- [FloatDict](https://github.com/imanubdesigner/FloatDict.koplugin), by imanubdesigner and contributors, from DisastrousPatience83's Floating Dictionary: ten of the masks are adapted from its styles (MIT).
- [pagenotes](https://github.com/toastiez/pagenotes.koplugin), by toastiez: the idea of stickers on the page, tied to a word (MIT).
- [KOPencil](https://github.com/yanllsama/kopencil.koplugin), by yanllsama: the idea of stickers that follow the font size (MIT).

**Reading methods**

- Mortimer J. Adler, "How to Mark a Book" (1941), and *How to Read a Book* (with Charles Van Doren, 1972).
- Kylene Beers and Robert E. Probst, *Notice and Note* (2012).

The presets are dd-bug's take on these methods. They are not official or endorsed by the authors.

**Icons, font and art**

- [Lucide](https://lucide.dev) (ISC) and [Phosphor Icons](https://phosphoricons.com) (MIT).
- [ColorSym](https://colorsym.com): one of the three sets of color symbols (CC BY-SA 4.0).
- [Noto Emoji](https://github.com/googlefonts/noto-emoji), by Google: the emoji font (OFL 1.1).
- "Reactions" stickers: see the note below.

**About the "Reactions" stickers**

I found these 36 drawings on Pinterest and don't know who made them. I only prepared them to work as stickers. All rights belong to the artist, and the plugin's license does not cover them. **Did you draw them, or do you know who did?** Please open an issue in this repository: I'd love to credit you, and I'll remove them if you prefer.

The complete list, with licenses, is in [CREDITS.md](CREDITS.md).

## License

AGPL-3.0. See [LICENSE](LICENSE). Icons, fonts and images keep their own licenses.
