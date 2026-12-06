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

# v9.0.1 · 2026-11-26

## Translations & dates

This update is all about language support. Thanks to @danieldcastro  for the Portuguese translations (#11 ) and the detailed i18n review that led to most of the fixes below!

### Added
- **Portuguese (pt / pt_BR) is now complete.** Every string in the plugin is translated.
- **Dates follow each language's own order.** The date format is now translatable, so Spanish shows "26 de mayo de 2026" and Portuguese shows "26 de maio de 2026". Other languages are unchanged.
- **"May" is translated correctly.** The full and abbreviated month now have separate translations ("mayo" / "may", "maio" / "mai").

### Improved
- **One shared translation loader.** Every module now reads the same files, so region files like `pt_BR.po` and `zh_CN.po` are used across the whole UI, not just in the main menu.
- **Grid and table of contents landscape views are now translated** (they were always shown in English before).
- **Quick menu, updater and dictionary use the plugin's own translations**, and fall back to KOReader's when a string is missing.
- **Spanish:** about 80 missing strings added, including the render option descriptions in the quick menu and all the update messages. Duplicate entries removed and a few wordings corrected ("Añadido el", "Menú de selección del Scrubber").
- **Portuguese:** 16 extra strings added (highlight colors, "Delete note", "Paste", "Searching…") on top of the contributed translations.

### Fixed
- A table of contents fallback title was written in Spanish in the code, so it showed "Capítulo" in every language. It's now translated properly.
- The back button that appears when you zoom into an image had a very thick outline on Kindle. It now has a thinner outline in both the normal and expanded panel.

## Installation
1. Download the zip named `page_scrubber.koplugin-<version>.zip` from the **Assets** section below (not "Source code").
2. Unzip it and copy the `page_scrubber.koplugin` folder into `koreader/plugins/`.
3. Restart KOReader.

To update, replace the folder. To uninstall, delete it (and `koreader/patches/2--page-scrubber-font.lua` if you used the system font).

# v9.0.0 · 2026-11-25

## Page Scrubber — Patch notes

## Summary

Version 9.0 adds a new notes editor with the KiKome keyboard, a compact menu when you tap a highlight, and draggable cursors to adjust selections and highlights. The split menu gets a filter button (order, bookmarks, highlights or notes, style and color). There is also a new Automatic text size; Small, Medium and Large will be removed in a future release. You can now also add your own buttons to the selection menu: any button other plugins put in the highlight dialog can become its own button, with the icon you pick.

## What's new

### Notes menu (new) — Reading Pop-Ups → Notes menu
- **Menu notes**: a new editor for writing notes, with a gray rounded field, **Cancel** / **Save** in the bottom corners and **Paste** for the selected text. Tap outside to cancel. Falls back to KOReader's dialog if it fails to load.
- **Menu on highlight tap** (a compact pill next to the highlight: Delete, Style, Note, Copy, More) moved here from *Selection menu*.
- Both are **off by default**, but turn on by themselves if the Scrubber Selection Menu is already enabled.
- **KiKome keyboard** (on by default): used in the note editor and the *Export as…* prompt. It has ñ and accents, slide on the space bar to move the caret, and hold delete to clear. Turn it off to go back to KOReader's keyboard.

### Selection menu and cursors
- Cursors at each end of a selection (and of a highlight): drag them to adjust it.
- **Auto (follows selection)** menu position: above the selection, or below if there is no room.
- **Add button**: turn any button other plugins add to the highlight dialog (under *More*) into its own button, and pick an SVG icon for it.
- Dictionary and Selection Menu visual resign.

### Split menu
- New **filter button**: order, show (All / Bookmarks / Highlights / Notes), highlight style and color. It turns black while a filter is on.

### Look and feel
- KiKome-style dialogs (list picker, bottom sheets, toasts, SVG picker) replace KOReader's pop-ups, and fall back to them if they fail to load.
- *Reading Pop-Ups* is now split into submenus: **Dictionary**, **Selection menu** and **Notes menu**.
- New **Automatic** text size, matched to KiKome.

> [!IMPORTANT]
> **Small / Medium / Large text sizes will be removed in a future release.** Try **Automatic** (Settings → Text size) and tell me if you don't like it before they go.

### Other
- Spanish strings for everything new.


## Installation
1. Download the zip named `page_scrubber.koplugin-<version>.zip` from the **Assets** section below (not "Source code").
2. Unzip it and copy the `page_scrubber.koplugin` folder into `koreader/plugins/`.
3. Restart KOReader.

To update, replace the folder. To uninstall, delete it (and `koreader/patches/2--page-scrubber-font.lua` if you used the system font).
