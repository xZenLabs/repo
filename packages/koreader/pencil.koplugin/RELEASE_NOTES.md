# 0.6.0 · 2026-12-14

Thanks so much to everyone who tried the betas! This is the stable release of everything from [0.6.0-beta.1](https://github.com/mysticknits/pencil.koplugin/releases/tag/0.6.0-beta.1) and [0.6.0-beta.2](https://github.com/mysticknits/pencil.koplugin/releases/tag/0.6.0-beta.2), plus one more fix. If you're already on beta.2, just update. Nothing else changes for you.

## Before you install

- **Requires KOReader 2026.07 or newer.** Stylus support is now built into KOReader, so you no longer replace `input.lua`. Just unzip `pencil.koplugin.zip` (below) into KOReader's `plugins` folder.
- **Back up your books' `.sdr` folders first.** This version saves ink in a new, much smaller format. Older versions of Pencil (0.5.0 and earlier) can't read it, and **opening a book in an older version after this one can erase its ink**. Once you've updated, please don't go back to 0.5.0 on the same books.

## What's new

**Faster writing**
- No more freezes mid-word in books with lots of ink. Saving now waits until you pause, and the save itself is about 18× faster and the file 8× smaller. (#77)
- Thick lines and highlighter strokes draw with less work. (#77)

**Highlighting**
- A side-button highlight can now cross pages in EPUBs. Drag into the bottom-right corner to carry on onto the next page, or into the top-left corner to go back. When you lift the pen, the highlight is saved and you're back on the page you started on. This uses KOReader's "Auto-scroll when selection reaches a corner" setting, which is on by default. (#105, fixes #104)
- Highlighting with the side button no longer switches the pen to the eraser. (#101, fixes #85, by @hanokyu)

**Fixes**
- The colour picker no longer disappears after a short hold, and the stroke after picking a colour is no longer lost. (#96, fixes #72)
- Renaming a book keeps its ink and its annotation previews. (#86 by @bateast, #100, fixes #84)
- A book with ink no longer fails to open after changing the font size. (#89 by @andrew-lawlor)
- New ink is saved straight away, even in a book you're writing in for the first time. (#102)
- The page corner folds as soon as you write and lifts when you erase the last ink. (#92, #97)
- A stroke started right after picking a colour or switching tools is no longer cut short. Those confirmations now show as a small banner at the top of the screen. (#99)
- Ink is saved before the device goes to sleep. (#77)
- Some Kobo button events no longer cause errors. (#106 by @tomasAlabes)
- The plugin still loads if your file manager flattened its folder when unzipping. (#94, from @richelgomez99)

**Installing**
- Each release now comes with a ready-to-use `pencil.koplugin.zip`. (#98, closes #43)

## Known issues

- On some colour devices, writing in PDFs can get laggy after a full-screen refresh until you tap the eraser on the page. We're looking into it in #107. If you see this too, adding your device and KOReader version there would really help.

## Thank you

Huge thanks to @andrew-lawlor, @bateast, @hanokyu, @richelgomez99 and @tomasAlabes for their fixes, and to everyone who tested the betas and reported bugs. 💛

**Full changelog**: https://github.com/mysticknits/pencil.koplugin/compare/0.5.0...0.6.0

# 0.5.0 · 2026-05-18

## What's Changed
* Debounce saves, defer bookmark sync, page-index eraser to cut lag for by @mysticknits in https://github.com/mysticknits/pencil.koplugin/pull/68
* add annotation preview and orientation change support by @mysticknits in https://github.com/mysticknits/pencil.koplugin/pull/70


**Full Changelog**: https://github.com/mysticknits/pencil.koplugin/compare/0.4.1...0.5.0

# 0.4.1 · 2026-05-12

## What's Changed
* Side button highlight by @mysticknits in https://github.com/mysticknits/pencil.koplugin/pull/65


**Full Changelog**: https://github.com/mysticknits/pencil.koplugin/compare/0.4.0...0.4.1

# 0.4.0 · 2026-05-11

## What's Changed
* Update compatibility name from Ghost to Snowflake by @mysticknits in https://github.com/mysticknits/pencil.koplugin/pull/46
* Feature/pen width experimental by @mysticknits in https://github.com/mysticknits/pencil.koplugin/pull/53
* Detect side button by @CharlieQLe in https://github.com/mysticknits/pencil.koplugin/pull/49
* fix: use getTopmostVisibleWidget so invisible decorations don't gate stylus input by @AndyHazz in https://github.com/mysticknits/pencil.koplugin/pull/58
* docs: README updates for next release by @mysticknits in https://github.com/mysticknits/pencil.koplugin/pull/62

## New Contributors
* @CharlieQLe made their first contribution in https://github.com/mysticknits/pencil.koplugin/pull/49
* @AndyHazz made their first contribution in https://github.com/mysticknits/pencil.koplugin/pull/58

**Full Changelog**: https://github.com/mysticknits/pencil.koplugin/compare/0.3.1...0.4.0

# 0.3.1 · 2026-03-26

For this release, you will need to swap the input.lua as well as the plugin itself! Please check the README for specific info on how to do that.

xoxo

## What's Changed
* Add compatibility note for Koreader - Ghost by @mysticknits in https://github.com/mysticknits/pencil.koplugin/pull/42
* Koreader version support 03.2026 by @mysticknits in https://github.com/mysticknits/pencil.koplugin/pull/45


**Full Changelog**: https://github.com/mysticknits/pencil.koplugin/compare/0.3.0...0.3.1
