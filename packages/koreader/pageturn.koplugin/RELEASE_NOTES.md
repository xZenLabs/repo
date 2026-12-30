# v0.3.0 · 2026-12-30

**New: choose how much is drawn on the moving page.** Open a book, then **Taps and gestures**, **Page turns**, **Page turn detail**:

- **High:** shadows, and faint text on the back of the page. This is how it was, and how it starts.
- **Medium:** shadows only.
- **Low:** only the page's edge.
- **Zero:** plain paper, with no edge either.

![The same page turn at High, Medium, Low and Zero](https://raw.githubusercontent.com/athrvk/pageturn.koplugin/main/docs/screenshots/detail.png)

**Which one?** If you like how it looks now, leave it on High. The lower levels are for older screens, where the moving page can leave grey traces.

**On a Kindle Paperwhite (1st gen),** choose **Zero**, and set **Full refresh rate** to **Every 6 pages** in KOReader. A reader who tried it all there says the upright line on the right no longer appears. For all the detail and clean text, use **High** with **Every page**.

![Right edge of the page on a Paperwhite 1: clean with Zero, a grey line down the side with Low](https://raw.githubusercontent.com/athrvk/pageturn.koplugin/main/docs/screenshots/paperwhite1.png)

*Kindle Paperwhite (1st gen) after 10 pages without a full refresh: Zero on the left, Low on the right. Photos by redwilier on Reddit.*

Thanks to redwilier and Academic-Promise-536 on Reddit for the ideas and for testing.

**Install or update:** in Storefront or the App Store plugin, search for "pageturn". Or download `pageturn.koplugin.zip`, unzip it, and replace the folder `pageturn.koplugin` in `koreader/plugins/`. Then restart KOReader.

# v0.2.6 · 2026-12-29

**Kindle Paperwhite (1st gen): a little less grey after a turn.** The plugin's clean-up there left the white parts of the page alone. Each paper turn now ends with a full refresh, so the screen blinks once after a drag or swipe. The same goes for other devices that refresh this way, such as the Kindle Touch. Taps are unchanged.

**Some traces remain on the Paperwhite 1,** mostly a faint upright line where the page first lifts. For the cleanest page there, set **Full refresh rate** to **Every page** in KOReader.

If you'd rather have no blink, set **Full refresh rate** to **Never** in KOReader, or switch on **Avoid mandatory black flashes in UI**. More grey stays then.

On other devices nothing changes, so there is no need to hurry with this update.

Thanks to redwilier on Reddit for the report, and for trying this version on a Paperwhite 1.

**Install or update:** in Storefront or the App Store plugin, search for "pageturn". Or download `pageturn.koplugin.zip`, unzip it, and replace the folder `pageturn.koplugin` in `koreader/plugins/`. Then restart KOReader.

# v0.2.5 · 2026-12-29

**Pages now turn like paper right after you change the font, margins or status bar.** Before, turns stayed plain until KOReader had loaded the book again, which takes a few seconds without a touch.

**Switched off in Plugin management, the plugin now leaves the menu too.** Its line used to stay there, greyed out, until KOReader was restarted.

Thanks to [Titaniiiic](https://github.com/Titaniiiic), who makes [TitanicBookFrames](https://github.com/Titaniiiic/TitanicBookFrames.koplugin), for finding both and trying out the first one. This version was otherwise tested in KOReader on a PC, not yet on my own Kindle.

**Install or update:** in Storefront or the App Store plugin, search for "pageturn". Or download `pageturn.koplugin.zip`, unzip it, and replace the folder `pageturn.koplugin` in `koreader/plugins/`. Then restart KOReader.

# v0.2.4 · 2026-12-29

**Switching the plugin off in Plugin management now works right away.** Before, it kept turning pages until KOReader was restarted, even in the next book.

If you switch it back on there, restart KOReader when it asks. The plugin's own switch hasn't changed: **Taps and gestures**, **Page turns**, **Page turn like paper**.

Thanks to the reader who reported it.

**Install or update:** in Storefront or the App Store plugin, search for "pageturn". Or download `pageturn.koplugin.zip`, unzip it, and replace the folder `pageturn.koplugin` in `koreader/plugins/`. Then restart KOReader.

# v0.2.3 · 2026-12-29

**Other plugins' drawings can now stay on the page while it turns.** Until now, a decorative frame, for example, was missing from the page coming in until the page had landed.

- **For readers:** nothing changes until the other plugin supports it.
- **For plugin makers:** give your view module `paintPageTo(bb, x, y, page)`, and it's called for the incoming page too. See [For developers](https://github.com/athrvk/pageturn.koplugin#for-developers).

Thanks to the maker of [Titanic Book Frames](https://github.com/Titaniiiic/TitanicBookFrames.koplugin) for reporting it.

**Install or update:** in Storefront or the App Store plugin, search for "pageturn". Or download `pageturn.koplugin.zip`, unzip it, and replace the folder `pageturn.koplugin` in `koreader/plugins/`. Then restart KOReader.
