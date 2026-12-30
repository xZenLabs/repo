# v2.5.2 · 2026-12-30

changelog:
•Frame Refresh feature improvements with latest Bookends release.
•Status Bar Clearance margins improvements.


##If you enjoy my work, please consider supporting the project by donating, sharing it with others, or giving it a star on GitHub. Every bit of support is greatly appreciated!

# v2.5.1 · 2026-12-29

If you enjoy my work, please consider supporting the project by donating, sharing it with others, or giving it a star on GitHub. Every bit of support is greatly appreciated! 

**Changelog:**

##New:

• Keep frame still on page turns: only the page area refreshes, not the frame itself. It's on by default, under Frame Customization > Frame Refresh, with a Refresh frames for PDFs option.
• ▦ Browse Frames button in the frame dialog. Cancel still returns you to where you started.
• Fast Browse toggle: previewing changes only the frame, and the text is laid out on Apply.
• Left and right together option when adjusting status bar margins.
• ‹ Back button inside frame folders.
•Night mode for chapter art

##Changed:

• Favorites moved from the main menu into the Choose frame list.
• "Choose a frame" is now Choose frame.
• The status bar now stays between the frame's side strips, unless you set margins that reach over them.
• Space for the status bar stays reserved while it's hidden, so showing or hiding it doesn't move the page.

##Removed:

• The Overlap status bar option, along with the plugin turning that setting on by itself.

##Fixed:

• The thumbnail grid's Back button now returns to the folder list it came from.
• The favorite star in the preview dialog updates when you star a frame from Browse Frames.
• Rotating frames now update status bar placement even with clearance turned off.
• Night mode in some frames

# v2.4.1 · 2026-12-29

## Titanic Book Frames v2.4.1

### New
- **Overlap status bar** option, on by default. Showing or hiding the status bar no longer re-lays out the book, which fixes some delays with other plugins.
- Support for plugins that draw pages before they're opened, such as `pageturn.koplugin`, so the frame can appear on those pages too.

### Fixes
- Tapping a status bar drawn inside the frame now reaches the status bar, instead of possibly turning the page.
- Opening a book reuses the last measured Bookends space, so margins shouldn't shift on open.
- With overlap on, the status bar's space stays reserved while it's hidden, so margins don't change when you toggle it.

Special thanks to @athrvk the maker of [Pageturn](https://github.com/athrvk/pageturn.koplugin) for adding some codes related that shows the frame with his plugin on coming page

# v2.4 · 2026-12-28

Changelog:

• Tapping a rotation folder now offers All frames or Specific frames, with a live preview in a centred box.
• Folders show how many frames you picked, and presets remember both the picks and the margin type
• Rotation can use several folders at once, including Favorites.
• A new frame can appear on every page, not just on opening a book or at each chapter.

# v2.3 · 2026-12-28

Change log:
• Preset crash: fixed. 
•Long-press now asks whether to delete the preset. 
A similar crash when long-pressing a folder with only sub-folders is fixed too.
• Multiple folders: tick any mix of folders and Favorites under Random or rotating frame.
• New frame on each page: added to the same menu.
• Status bar margins: each frame now remembers its own, and presets restore them. Frames you haven't adjusted start from your old setting.
