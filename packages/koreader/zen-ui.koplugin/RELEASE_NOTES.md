# v4.4.0 · 2026-12-05

## What's Changed

- Add Reading Wrapped (Extras > Reading wrapped)
- Add Bluetooth mapping (General > Bluetooth)
- Android: map remote, keyboard, and controller buttons (General > Map buttons)
- Add updated Battery page (General > Battery)
- Add updated Stats page
- Add option to hide wifi/bluetooth connection alerts (General > Advanced)
- Add text size for cover badges and the opening banner (Library > Appearance > Covers > Badges)
- Add back invert image option to Reader Controls
- Improve performance of stats page
- Allow batch deleting annotations
- Make books settings 'set as default' apply globally (previously opened books)
- Library opens faster: the listing is kept when switching tabs
- Plugins can add books to the Authors, Series, Languages, and Tags views
- CBZ books show title, author, series, tags, and description from their ComicInfo.xml
- AI Dictionary plugin actions show in the highlight menu (Reader > Highlight / Lookup > Show AI Dictionary)
- Setup guide: set the interface font size and the reading font for every book, with a live preview (About > Setup Guide) setting as default from inside a book also applies to all books
- Setup guide: automatic scaling resets custom font sizes so ZenOS sizes text for your screen, e.g. on low-DPI devices
- Page browser: tap the page number text above the slider to jump to a page
- Fix: crash on Android when opening a footnote popup
- Fix: long press did nothing on plugin buttons (Launcher, Controls) and in the plugin and KOReader menus they open
- Fix: icon badges not centered if using a different font than default
- Fix: page arrows sat too high in the book strip controls
- Fix: crash on Kindle when a Wi-Fi scan ran right after waking the device

# v4.3.2 · 2026-11-12

## What's Changed

- Add reflow option to PDF layout settings in reader controls
- Set left and right margins independently (Sync in the Left/Right margin menu)
- Tap a theme preview in reader controls to select it
- Add note button to new selection highlight menu
- Choose what single and double tap do on a book, e.g. tap to open and double tap for the context menu
- Table of contents folds subchapters under their chapter like KOReader's; the chapter being read starts unfolded
- Option to show chapter page counts in the table of contents (Reader > Table of contents)
- Fix: swiping in page browser chapters and bookmarks skipped every other page
- Fix: accent color inverted on round buttons and corners in night mode on Android
- Fix: highlight menu More button did nothing with plugins that wrap the highlight menu, e.g. X-Ray
- Fix: entire page/chapter being highlighted when navigating with internal book links
- Fix: blurred menu background left a blank strip at the bottom

# v4.3.1 · 2026-11-09

## What's Changed

- Allow inverting highlight color
- Fix edge case crash in pagebrowser tap
- Use all reader font settings in footnote
- Add option for other items in highlight menu

# v4.3.0 · 2026-11-07

## What's Changed

- Add pinned pages (Hold text or image to pin)
- Add footnote quick view
- Pan and zoom pinned images, including illustrations embedded in EPUBs
- Keep the reader status bar visible behind reference popups
- Better Rakuyomi settings (Extras > Rakuyomi)
- Add customizable reader controls (bottom tab menu in a book) (Reader > Reader controls)
- Update page browser (Reader > Page browser > Tabs)
- Show pinned pages in the annotation viewer, with an optional page browser tab
- Table of contents marks read and unread chapters and outlines the current one with page progress and time left
- Update highlight function
- Update highlight submenu (Reader > Lookup / Highlight)
- Background OPDS downloads with queueing and Read now
- Library and OPDS context menu icons follow custom icon packs
- Fix startup crash loop on books whose cover extraction keeps crashing
- End of book page forward key opens the next book in the series, or the library if none
- Bug fixes & performance improvements

# v4.2.0 · 2026-10-15

## What's Changed

- Add accent color (Interface > Accent color)
- Better support for icon packs
- Scale opening banner and badge font
- Bug fixes
