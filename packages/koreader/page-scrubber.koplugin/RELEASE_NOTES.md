# v9.2.3 · 2026-12-24

**Take Your Pick** brings two new pickers: filter dictionaries or jump between matching words straight from the dictionary popup, and choose your highlight style and color right inside the notes menu. It also fixes the Highlight prompt crash and unresponsive buttons like Copy and Translate.

## Dictionary

### Pick your dictionary.
- **Dictionary menu:** tap the dictionary name pill to filter results by dictionary, or open a paginated list of all matching words and jump to any of them.

### Changed
- **Simpler text size setting:** *Dictionary text size* now has two options:
  - **Follow screen DPI** (default for new users)
  - **Follow book text size**
- The setting now affects only the definition and the looked-up word. Buttons, icons and the pill keep a consistent size.
- If you used *Very small*, *Small*, *Large* or *Very large*, you'll be moved to **Follow screen DPI** (they were removed since they used a code that made the menu too big).

### Improved
- Definitions are now justified and use more of the available width.
- Lighter gray background behind definitions.

## Notes menu: 

### Style and color pickers
- Added two pills at the top right to choose the highlight **style** and **color**.
- Moved the **Paste** button to the bottom, next to **Confirm**.
- Taller text area that uses more of the screen.

## Table of contents
- New Kindle-style dithered background (also in Review).
- Thin white border below the top panel.

## Fixes
- Fixed a crash when using KOReader's **Highlight prompt** option (*Settings → Taps and gestures → Long-press on text*): tapping the note button showed an unexpected color picker, and choosing a color could crash. Notes now open correctly with the prompt options enabled.
- Fixed some buttons in the selection menu that didn't work, such as **Copy** and **Translate**.

## Installation
1. Download the zip named `page_scrubber.koplugin-<version>.zip` from the **Assets** section below (not "Source code").
2. Unzip it and copy the `page_scrubber.koplugin` folder into `koreader/plugins/`.
3. Restart KOReader.

To update, replace the folder. To uninstall, delete it (and `koreader/patches/2--page-scrubber-font.lua` if you used the system font).

# v9.2.2 · 2026-12-17

## 9.2.2 Update 

### Summary

This release brings a visual redesign to the dictionary. It adds screen position and size options for the **Quick Menu** and **Pin Browser**, **Pin Browser** filtering, and an **Open in** setting (Viewer or Gallery). It also includes improvements in reading pop-ups and several fixes.


## What's new

### Dictionary redesign
- The definition text now sits in a light gray box, and the main buttons are grouped in a pill at the top right.
- The ⋮ button, which lets you look up any word in the dictionary, now opens a panel that follows the plugin's visual style (with the plugin's own keyboard), so it matches the rest of the menus.
- Gray scrollbar redesigned and shared across the dictionary, note editor, note menu, detail panel and study cards.

### Quick Menu
- **Position (gesture only):** new "Position" row in Quick Menu settings. Choose Top right (default), Top left, Bottom right or Bottom left. It only applies when the menu is opened by gesture. When opened from the scrubber button, the menu stays anchored to that button as before.
- **Size:** 
  - **Medium (default):** exactly the previous size, 5 rows per page.
  - **Large:** 7 rows per page in the fonts, actions and "more" lists, and a wider card. The Aa tab, the Quick tab (day/night buttons, brightness block and a larger toggle), the pickers and the lists all use slightly larger text and controls.
- **− / + buttons in Aa options (EPUB):** Zoom (dpi), Word spacing, Word expansion, Contrast and Font weight now have − and + buttons and apply changes instantly, like text size. Tapping the name or value still opens the full picker.

### Book title style
- New :**Panel** style.

### Pin Browser
- **Gallery counters (top left):** the bookmark and pin counters are now buttons that filter inside the gallery. The unselected one shows an outline icon and a gray number. Tap the active one again to go back to all entries.

### Pin Browser settings (Reading Pop-Ups)
New "Pin Browser menu" submenu, below "Reading Menus":
- **Position of pin browser menu:** Top right, Top left, Bottom right (default, where it was before) or Bottom left.
- **Size:** Small, Medium (default) or Large. Medium is exactly the previous size. Small reduces the window height to 86% and Large increases it to 112%, always limited by the screen. 
- **Open in:** Viewer (default) or Gallery (the window opens directly in the gallery, on the page of the pin closest to where you are reading).
- **Filter buttons:** In the viewer a bookmark and pin appear to filter in a pill (with gallery on the far right). Off by default, so the pill only has the gallery button. 

### Reading highlights
- Buttons now show a pressed effect when tapped in every reading highlight menu: the dictionary, tap on highlight, and the selection menu.
- Holding an image now depends on the Selection menu setting (no separate entry in settings):
  - **Selection menu on:** the popup with the two buttons (bookmark and expand) appears, as before.
  - **Selection menu off:** KOReader's native image viewer opens directly.


### Fixes and improvements
- **Flash fix in quick menu:** removed the full-screen refresh (`setDirty(nil, "full")`) on Kindle when opening the menu by gesture. The menu now repaints only its own area with `"ui"`, so the screen no longer flashes.
- Fixed the **Note** button of the Selection menu doing nothing on the selection menu.
- Fixed the note editor keyboard on e-ink: it now appears as soon as the editor opens and no longer stays on screen after closing.
- Small visual improvements across the plugin: the detail panel, the Quick Menu pickers and settings.
- Fixed Kindle page-turn animations staying disabled after opening the index by gesture. #12 
- New strings translated to Spanish and Portuguese (pt, pt_BR).

### Thanks
Special thanks to u/Kimthay on Reddit for the feedback that led to the Quick Menu updates in this release (the gesture flash fix, **Position**, and **Large** size).

# v9.2.0 · 2026-12-06

## New: Pin Browser

A new gesture opens the **Pin Browser**: one small floating window that gathers everything you've pinned in the book, bookmarked pages and favorite images, in a single place. Assign **Page Scrubber: Pin Browser** to any gesture from KOReader's gesture manager.

- **Viewer mode** (opens by default): bookmarks and your pin images are mixed together and sorted by page, starting at the entry closest to the page you're reading. Swipe or use the arrows to move between pins, and tap **Go to page** to jump to it.
- **Zoom:** pinch to zoom images, drag to pan and double-tap to zoom in on a point. Images go up to 6x.
- **Gallery mode:** a paginated grid of every pinned page and image, each card showing its type, page number and chapter. Tap a card to open it in the viewer.
- **Remove a pin:** hold the image, page or card and tap **Remove pin** / **Remove bookmark**.
- **Split menu shortcut:** from the gallery you can open the split menu on the visible entries, with your original page left untouched.
- Images are only available in EPUB books. In night mode they're drawn correctly, not inverted.

## New: pin images straight from the book

Holding an image in the book now shows a small popup next to your finger with two buttons:

- **Pin:** adds the image to your pins (the button turns into **Unpin** if it's already pinned). Pinned images show up in the Pin Browser and in the split menu's Images tab.
- **Expand:** opens the image in KOReader's viewer to zoom in, like before.

## Smaller changes and fixes

- **Settings reorganized:** the notes submenus that used to live on their own are now inside **Reading Pop-Ups → Reading Menus**, and the search toggle moved there too.
- **Change dogear (Quick Menu → Aa):** fixed the bookmark svg on Kindles in night mode, where the icon showed up with inverted colors.
- **Search menu:** the **Go back to original page** button moved. It now sits apart from the filter buttons, underlined, so it no longer looks like another filter.
- **Stars are now pins:** every svg that used to be a star, mostly in the split menu and also in a few places in Settings, is now a pin, to match the new Pin Browser.


## Installation
1. Download the zip named `page_scrubber.koplugin-<version>.zip` from the **Assets** section below (not "Source code").
2. Unzip it and copy the `page_scrubber.koplugin` folder into `koreader/plugins/`.
3. Restart KOReader.

To update, replace the folder. To uninstall, delete it (and `koreader/patches/2--page-scrubber-font.lua` if you used the system font).

# v9.1.1 · 2026-12-04

## Hot fix

### Fixed
- **X-Ray in the Selection Menu:** tapping the X-Ray button used to leave the selection menu open underneath, so it reappeared after leaving X-Ray. The menu now closes before the plugin runs, matching the dictionary popup behavior. The temporary text selection is also cleared from the page.

### (New) Search menu now works in dictionary and selection menu 
- **Search button (dictionary popup and Selection Menu):** when the custom search is enabled (the same one used by the Quick Menu), the button now opens its input box with the selected text prefilled. When it is disabled, it falls back to KOReader's native search as before. This covers the dictionary popup, the Selection Menu "More" row, and `invokeRow1Action`.



## Installation
1. Download the zip named `page_scrubber.koplugin-<version>.zip` from the **Assets** section below (not "Source code").
2. Unzip it and copy the `page_scrubber.koplugin` folder into `koreader/plugins/`.
3. Restart KOReader.

To update, replace the folder. To uninstall, delete it (and `koreader/patches/2--page-scrubber-font.lua` if you used the system font).

# v9.1.0 · 2026-12-01

# PageScrubber: What's New? 

## Summary
**Search**, for finding words inside the open book, is redesigned with a new prompt, filters and results list. The Quick menu gets a **dogear picker** to change your bookmark's look. **Scrubber Actions** are now added by KOReader category, and ordering rows in Settings use a grip and drag-and-drop instead of arrows.

## Search (redesigned)
- **New prompt:** a KiKome-style panel on top of the KiKome keyboard, with Cancel, a title, an **All** pill, a text pill and previous/next arrows.
- **Options on demand:** a filter-style button opens KOReader's options: **Case sensitive**, **Ignore diacritics and accents** and **Regular expression**.
- **New results list:** full screen, with the chapter, the page number and the matched word in bold, plus a **Filter** pill (all results, current chapter, current page, original page). Landscape no longer shows one giant row.
- **Search always starts from the origin page**, even after bookmarking another page in the grid.
- **New toggle:** Settings > Reading Pop-Ups > **Search** (on by default). Turn it off, or if anything fails, you get KOReader's own search.
- Notices ("Searching…", "No results…") now use the plugin's toast.

## Quick menu
- **Dogear picker:** choose a design (Solid, Folded, Bookmark, Ribbon, Award, Pin, Clip, Star) or your own SVG, plus size and margins, with a reset.
- **Brightness toggle redesigned,** and the More list toggles share the new look.

## Scrubber Actions
- **+ Add action** shows KOReader's categories first (General, Device, Screen and lights, Reader, Reflowable documents, Fixed layout documents), each with its count.
- **File browser** is hidden, since its actions do nothing inside a book or PDF. Uncategorized actions go to **Other**.
- Saved actions and the blacklist are unchanged.

## Settings: ordering rows
- Rows have a **grip** on the left and the **switch** on the right (a trash icon for actions and fonts). Hold and drag to reorder; physical keys still work.
- Applies to Scrubber Actions, Favorite Fonts and the Quick Menu buttons.
- **Favorite Fonts** is now paged (8 per page), and holding a dragged row at the first or last row turns the page.

## Index
- The origin chapter row has a soft gray background, and page numbers are dark gray.
- **Fixed:** titles no longer break mid-word with "…"; very long words wrap instead.

## Other improvements
- **Export notes** uses the same panel as Search, with the cursor before `.md`.
- The selection cursor lost its white outline.
- Menu text sizes are now consistent, and long titles shrink to fit.

## Removed
- **"KiKome keyboard" option:** dialogs always use it. Turn off **Notes menu** for KOReader's note editor.
- **Appearance > Text size:** text is always automatic. Use **UI Scale (%)**, which now also applies to the plugin's menus.

## Translations
- Portuguese (pt, pt_BR)  and Spanish updated. 

## Installation
1. Download the zip named `page_scrubber.koplugin-<version>.zip` from the **Assets** section below (not "Source code").
2. Unzip it and copy the `page_scrubber.koplugin` folder into `koreader/plugins/`.
3. Restart KOReader.

To update, replace the folder. To uninstall, delete it (and `koreader/patches/2--page-scrubber-font.lua` if you used the system font).
