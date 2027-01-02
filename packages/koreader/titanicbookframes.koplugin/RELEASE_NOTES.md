# v3.1 · 2027-01-02

### Titanic Book Frames v3.1

Enjoying the plugin? Support it on [Ko-fi](https://ko-fi.com/titaniiiic), share it, or star it on GitHub. Every bit of support is greatly appreciated!

## New

- Update menu in the main menu: shows the new version's changelog and installs it only after you confirm. Your own frames are kept.
- Notify me about new versions (on by default): checks once a day when a book opens, if Wi-Fi is connected.
- Aggressive Mode (Experimental), under Frame Refresh: keeps the frame and bookmark corner still while reading, even through KOReader's full refreshes.
- Dotted guide lines show the text margins while you adjust them.
- Dialogs can be swiped as well as dragged, including with ZenOS. Hold the top bar without moving to reset the position.

## Frame refresh changes

- The page refresh is now limited to the text margins plus 0.1 mm. The status bar and Bookends lines refresh separately.
- In (Keep frame still on page turns) mode, the whole frame follows KOReader's full refresh rate. Beside adding or removing a bookmark refreshes only its corner. 

## Fixes

- Text margins now account for the ZenOS top status bar.
- Unequal top and bottom margins are no longer overwritten by Sync T/B Margins.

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
