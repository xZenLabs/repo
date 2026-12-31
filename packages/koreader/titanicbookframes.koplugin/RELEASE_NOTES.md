# v3.0 · 2026-12-31

### Titanic Book Frames - Changelog
v2.5.4 -> v3.0

##If you enjoy my work, please consider supporting the project by donating, sharing it with others, or giving it a star on GitHub. Every bit of support is greatly appreciated!

## NEW
- Language menu: Follow KOReader, English, Spanish, Italian, French, German, Portuguese, Romanian and Arabic (AI translations due to lack of contributors and testers).
- Movable dialogs: hold the bar at the top middle and drag.
- "Text Margin (Text Customization)" menu: Left, Right, Top, Bottom and All Text, in mm with 0.1 / 0.5 / 1 / 5 mm steps (reflowable books).
- Default frames for every book in a folder or in a series, including books added later, with an option to clear them.
- About screen (version, developer, contact, support link).
- License files: code under AGPL-3.0, artwork all rights reserved.

## MENU AND INTERFACE
- "Choose frame" is now "Browse Frames". It opens the preview dialog if the book has a frame, or the folder list if not.
- "Browse frames in current folder" was merged into "Browse Frames".
- "Adjust" now asks first: Text Adjust or Frame Adjust.
- "See all frames" replaces "Browse Frames" inside the preview dialog. The favorite button moved down one row.
- "Default frame for new books" and "Apply to other books" were combined into "Default frames".
- "Hide in PDFs and comics" moved into "Frame Customization".
- "Stretch sides" was removed from the menu. It is still inside Frame Adjust.
- "Back" buttons added to menus and dialogs, several replacing "Cancel" or "Close".
- Several "Done" and "Back" buttons are now "Apply", which saves and closes.
- Icons added to menu entries and buttons.

## ADJUSTMENTS
- Text margin buttons were removed from Frame Adjust (now in their own menu).
- Swiping no longer drags the frame in Frame Adjust. Use the arrows. Swipe still changes frames while browsing.
- Text margin range widened.
- Reset in Frame Adjust now keeps your text margins.

## FIXES
- Screen refresh now covers text that overlaps the frame because of text margins.

# v2.5.4 · 2026-12-30

##If you enjoy my work, please consider supporting the project by donating, sharing it with others, or giving it a star on GitHub. Every bit of support is greatly appreciated!

Changelog:

##New: separate top and bottom text margins!
Fit your text to your frame: move it down from a tall header, or up from a detailed footer, without narrowing the page. 

Where to find it:
Open a book → top menu → typeset (document) tab → Titanic Book Frames → Choose frame → long-press a folder to preview → Adjust → Top text −/+ or Bottom text −/+

# v2.5.3 · 2026-12-30

changelog:
Various compatibility issues with Book Nook Plugin

##If you enjoy my work, please consider supporting the project by donating, sharing it with others, or giving it a star on GitHub. Every bit of support is greatly appreciated!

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
