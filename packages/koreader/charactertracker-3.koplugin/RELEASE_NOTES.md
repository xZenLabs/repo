# v1.2.1 · 2026-11-27

Fix: a character export file edited on a PC is no longer overwritten when it cannot be read. A line break typed inside a note is now accepted; a file that still can't be read is kept and the device shows a warning.

# v1.2.0 · 2026-11-27

New: **Family tree.** Tools → Character Tracker → Family tree, or the button on a character's card. Parents, children, siblings and spouses are drawn as a tree; swipe to move, tap a name to open its card.

# v1.1.2 · 2026-11-27

**Fix**
- Names are matched the same way as KOReader's own full-text search. Names such as "Mr. Darcy" or "Mrs. Bennet" did not match in books that put the title in its own tag or use a no-break space after it (e.g. Standard Ebooks editions). In Pride and Prejudice, "Mr. Darcy" now has 273 hits, the same as KOReader's search.
- Books are re-indexed once after updating.

**Install:** unzip into `koreader/plugins/` (replace the old `charactertracker.koplugin` folder) and restart KOReader.

# v1.1.1 · 2026-11-27

**Fixes**
- Overlapping names: a short name inside a longer one ("Yang" in "Yang Dong") no longer opens the wrong character. The longer name wins; if two characters share the same name or alias, a tap asks which one is meant.
- Incoming relationships now read "Father of Ye Wenjie" instead of "Ye Wenjie (Father)".
- The "aka" line in the character list is translated.

**Install:** unzip into `koreader/plugins/` (replace the old `charactertracker.koplugin` folder) and restart KOReader.

# v1.1.0 · 2026-11-26

First release of this fork of [Shac0x/charactertracker.koplugin](https://github.com/Shac0x/charactertracker.koplugin).

**Install:** unzip into `koreader/plugins/` (replace the old `charactertracker.koplugin` folder if you have one) and restart KOReader. Existing character files are kept and moved to the book's sidecar folder on the next save.

**New**
- Characters stored in the book's sidecar (`.sdr`) folder
- Export / import as JSON for a synced folder or notes vault, merged with PC edits
- Character button in the dictionary popup, and "Add as alias of..."
- Whole-word name matching (no more "Tom" in "Tomorrow")
- Cached name index: books open without re-indexing
- Underline styles: thick, thin gray, or first mention per page only
- Translations through PO files; Turkish included
