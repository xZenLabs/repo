# 26.12.14-beta · 2026-12-14

## 26.12.14-beta

Two fixes this time, both from detailed reports by **Lactorn**. Thank you!

### Find Mentions

- **Jumps now land on the right page.** Mention pages used to be worked out by guesswork, and in the books I tested, up to half were a page off. Pages now come from the book itself, so a jump takes you to the page where the name actually is. Last chapters are handled properly too.
- **Pages stay right when you change the font or margins.** Saved mentions are re-scanned after a layout change instead of pointing at the wrong pages.
- **The on-page highlight is much faster, and shows up later in the book.** Before, highlighting could stall for a few seconds on an e-reader. It also never highlighted names past the first few hundred appearances in a book.
- **KOReader's own Back button works after a jump.** Closing the return bar with the X no longer loses your place. This covers jumps from Images & Maps too.
- **No more freezing while it scans.** Mentions are now scanned in the background, the same way entity underlines are, so you can keep reading.
- *Anthologies:* mentions on a story's first page are no longer skipped.

### Entity underlines

- **Underlines no longer rescan the whole book every time you open it.** The saved underlines were being thrown away on every open, which meant roughly 30 seconds of work on an e-reader each time. They're now kept, and existing saved underlines carry over.
- **The progress bar for underline and unit scans now actually moves** while a manual scan runs. It used to sit still until the scan finished.

**Full Changelog**: https://github.com/ultimatejimmy/xray.koplugin/compare/26.12.10-beta2...26.12.14-beta

# 26.12.10-beta2 · 2026-12-11

## What's new

- **Timeline summaries.** Tap the new book icon in the Timeline for a *Short* or *Detailed* recap of the story so far. It only uses what's already in your timeline, up to the page you're on, so no spoilers.
- **Timeline Reminder.** Been away from a book for a while? X-Ray can offer to open the Timeline so you can catch up. It's off by default; turn it on in Settings.

## Improvements

- Asking for a summary or rewriting a timeline event no longer says X-Ray is busy just because something is running in the background.
- Updated the AI model options. If you were using an older Gemini or DeepSeek model, you'll be moved to a current one.

Thanks to @Pepe-PL for the idea behind the summaries.

**Full Changelog**: https://github.com/ultimatejimmy/xray.koplugin/compare/26.12.10-beta...26.12.10-beta2

# 26.12.10-beta · 2026-12-10

## More ways to fix your X-Ray

- **Change names and aliases.** Choose whether it's a *correction* for the whole book or something *revealed* from the page you're on.
- **Your corrections carry forward.** After an edit, X-Ray rewrites the later history for that entry using your fix.
- **Timeline events** can now be edited, deleted or regenerated.

## Fixes

- Updates no longer drop the edits you've made.
- *Read More* now opens on top of the list.
- Darker text in the editor, so it's easier to read on e-ink.
- A cleaner alias editor and matching edit/delete icons.
- *Rebuild X-Ray Data* now keeps your edits.

## Good to know (beta)

- Rewriting an entry's history uses your AI provider, so it may take a few requests.
- The AI may reword your edit as the story develops.

**Full Changelog**: https://github.com/ultimatejimmy/xray.koplugin/compare/26.12.5-beta...26.12.10-beta

# 26.12.5-beta · 2026-12-05

## Edit and delete X-Ray entries

You can now fix the AI when it gets something wrong.

- **Edit** descriptions, roles, status, occupation and gender. Your change applies from the page you're on, so earlier pages stay as they were.
- **Delete** entries you don't want. Updates won't add them back, and you can restore them from *Maintenance > Deleted Entries*.
- **Undo** your edits any time with the restore button on the edit screen.
- A new full-page editor, with *Page up* and *Page down* for long descriptions.

## Fixes

- Long popups no longer run off the screen.
- Enter and the D-pad centre button now work in popups and cards.
- Touch devices no longer show a highlight until you use the arrow keys.

## Good to know (beta)

- If X-Ray had already read ahead, later pages show your edited text until it learns something new.
- Names, aliases and timeline events can't be edited yet.
- *Rebuild X-Ray Data* removes your edits. Deletions are kept.

**Full Changelog**: https://github.com/ultimatejimmy/xray.koplugin/compare/26.12.4-beta...26.12.5-beta

# 26.12.4-beta · 2026-12-04

## 26.12.4-beta

### Fixed
- **No more long freezes after an X-Ray update.** On older e-ink devices, KOReader could stop responding for 10 to 30 seconds while new results were being added, especially in long books. Button presses made during that time would then all fire at once. ([#180](https://github.com/ultimatejimmy/xray.koplugin/issues/180))

### What's changed behind the scenes
- Figuring out where each *new* character, place or term first appears now happens **in the background**, so you can keep reading while it works.
- Entries you already have keep their existing spoiler position, with no need to search the book again.

### Good to know
- For a short while after an update, a brand new name might show up a little before its first actual mention. This corrects itself once the background step finishes.
- If your device is low on memory or you close the book early, the correction waits until your next X-Ray update.

**This is a beta.** If you still see freezes, or names showing up too early, please [open an issue](https://github.com/ultimatejimmy/xray.koplugin/issues) and include your device and a log.

Thanks to **@tramch** for the detailed report and timings.

**Full Changelog**: https://github.com/ultimatejimmy/xray.koplugin/compare/26.12.1-beta...26.12.4-beta
