# v1.6.0-beta.15 · 2027-01-02

**BookOrbit’s dock icon now uses the current galaxy outline** on a transparent background. The outline is purple on color screens with color enabled and black in grayscale. If BookOrbit is already in your dock, the built-in icon updates automatically. Your shortcut and settings stay in place.

Open **About OrbitUI** for the [BookOrbit project](https://github.com/bookorbit/bookorbit), attribution, additional terms, license and both SVG sources. The documents are available offline, even without the BookOrbit plugin.

Thanks to [alxhslm](https://github.com/alxhslm) for reporting [#14](https://github.com/komadorirobin/orbitui.koplugin/issues/14) and providing both icons.

Enable preview releases in OrbitUI and check for updates, or install the attached `orbitui.koplugin.zip` manually. Back up your KOReader settings first. The stable channel remains on 1.5.0.

# v1.6.0-beta.14 · 2027-01-01

**Bookshelf QuickPanel now works with OrbitUI.** Install the separate QuickPanel plugin to add Bookshelf modules in the file manager and reader. Keep standalone Bookshelf and SimpleUI disabled. Thanks for the request in [#11](https://github.com/komadorirobin/orbitui.koplugin/issues/11).

- **BookOrbit lists** reserve space for the dock. The toolbar, alphabet index, rows and pager fit the available height. The dock can stay enabled. [#12](https://github.com/komadorirobin/orbitui.koplugin/issues/12)
- **BookOrbit statistics** on Home stay with your selected source. Reading today, This week and Reading streak share a background refresh after the cards appear. Offline, previous figures show their date. A dash means there is no usable value for the account. [#13](https://github.com/komadorirobin/orbitui.koplugin/issues/13)
- **Shortcuts and library** gain a launcher for plugins and system actions, a home folder chooser and lock, and persistent collection sorting. You can hide the current book from To Be Read. Bookshelf can now notify other modules of changes to the cached library.

Back up your settings before updating. This preview still needs testing on physical readers, especially e-ink refresh, hardware keys and rotation. BookOrbit tests used simulated account responses.

Enable preview releases in OrbitUI and check for updates, or install the attached `orbitui.koplugin.zip` manually. The stable channel remains on 1.5.0.

# v1.6.0-beta.13 · 2026-12-26

**Group related series on your shelves.** Bookshelf 7.0.2 adds **Nested series**. Turn it on to group names like `Saga.Prequel` and `Saga.Sequels` under `Saga`. Choose **Split at a dot or colon** to include names like `Saga: Side Stories` too. This option is off by default. Open a group to see each series in its own box. Back returns you to the shelf page you left.

- **Shelves** can keep separate spine colors and cover sizes. Library and Manga retain their own settings. The library reuses saved counts and folder scans to reduce work when opening large collections.
- **Home and Bento** gain optional library charts and separate book previews for different screens. Enable recent folders to return to the last two available folders. Turning the option off clears the folder history.
- **D-pad navigation** now reaches dashboard actions. You can move back into the dock even when another widget closes the menu. Closing Quick Settings in the reader also closes the lower menu so it no longer takes the next keypress.
- **Status bar** extensions can add items and refresh them without taking over the existing event handler. New shelf and navigation options include Swedish translations.

This is a preview. Physical e-ink key mapping, refresh behavior and performance on large libraries still need device testing. Back up your KOReader settings before updating.

Enable preview releases in OrbitUI and check for updates, or install the attached `orbitui.koplugin.zip` manually. The stable channel remains on 1.5.0.

# v1.6.0-beta.12 · 2026-12-15

**Set up separate reading goals on Home.** Add Reading Goals more than once to keep your annual goal in a compact row and show pages per day and reading days per week as rings. Both new goals start hidden. Turn them on in the module settings and use **Show pace** to see how you’re doing.

- **Reading Stats** can show your goal progress, library counts and the book you spent the most time reading around this date a year ago. Tap a goal to edit its target. Your Reading dashboard keeps its existing goal source.
- **Silverfish 2.0.2** is now supported alongside 2.0.0 and 2.0.1. The module catalog offers 2.0.2 for new installations. If you already use Silverfish, [update it separately](https://github.com/theusmaoliveiras/silverfish.koplugin/releases/tag/v2.0.2) and restart KOReader. The upstream update moves saves out of the page turn to reduce delays.
- **Swedish** labels are available for the new goals and statistics.

To update in KOReader, enable preview releases in OrbitUI’s update settings and check for updates. For a manual installation, download the attached `orbitui.koplugin.zip`.

# v1.6.0-beta.11 · 2026-12-14

**Silverfish companions stay visible as they grow.** An adult Ash Cat could disappear from the Books in progress footer when the drawing was taller than the row. OrbitUI now scales the whole drawing to fit and keeps the existing tap area.

- **Reading Stats** has four new optional cards. See how many books you’ve finished this year, your projected year-end total based on the last 30 days, your longest streak and how consistently you’ve read over the last two weeks.
- **Landscape mode** makes better use of spare room in two-column layouts. Home keeps space for the footer and dock.
- **Wi-Fi** can now show when the radio is on but disconnected, on devices where KOReader reports both states.

To update in KOReader, enable preview releases in OrbitUI’s update settings and check for updates. For a manual installation, download the attached `orbitui.koplugin.zip`.
