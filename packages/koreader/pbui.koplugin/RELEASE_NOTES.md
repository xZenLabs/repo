# 0.11.0-beta · 2026-12-11

# pbui 0.11.0-beta

A smaller release with an important fix for 0.10.0-beta, the page you were reading back as soon as you switch on, and some polish to the dialogs.

## Important: a fix for 0.10.0-beta

In 0.10.0-beta, turning **Keep the page on screen as KOReader starts** on or off could make KOReader lose all of its settings the next time it started. If you're on 0.10.0-beta, update before touching that setting.

If it has already happened to you, you may be able to get your settings back, as long as KOReader hasn't saved its settings again since:

1. Close KOReader.
2. In `applications/koreader/`, open `settings.reader.lua.old` and delete the one line that starts with `[function:`.
3. Copy that file over `settings.reader.lua`, then start KOReader.

## New

### On a PocketBook device

- **Read from the moment you switch on, properly this time.** The page you were reading now shows as soon as the device powers on, and stays up while KOReader starts and opens the book. pbui saves the page each time the device sleeps, as the stock reader does, for the device's **Settings → Personalize → Logos → Boot Logo** set to **Current Page**.
  - Turning the setting on offers to set the Boot Logo for you; turning it off puts back the one you had.
  - It works alongside the [PocketBook Sync](https://github.com/ckilb/pocketbooksync.koplugin) plugin. You don't need that plugin's `2-skip-first-repaint.lua` patch.
  - The last release said this relied on KOReader's *Cover image*. It doesn't, so that setting plays no part.

## Improved

- **Questions** are laid out to the stock reader's own dialog sizes.
- **Pressed buttons in dialogs** no longer draw over the dialog's border.
- **Editing a saved translation** shows CANCEL | SAVE, as the stock reader does, and CANCEL leaves the translation as it was.
- **The menu's page numbers** match the page counter when the book's own page numbers are on.

## Fixed

- **Long-pressing just beside a highlighted word** (past the end of its line, say) opens that highlight's popup, as KOReader picks that word, instead of starting a new selection on it.
- **The settings bug above.**

Under the hood, the code has had a big tidy-up. Nothing should look or work differently because of it.

As before, I use it every day with **KOReader v2026.07.2**. If something breaks, please [open an issue](https://github.com/cooperaj/pbui.koplugin/issues).

To install or update, download **`pbui.koplugin.zip`** below and replace the `pbui.koplugin` folder in `applications/koreader/plugins/`.

# 0.10.0-beta · 2026-12-04

# pbui 0.10.0-beta

A big one, mostly about notes: screenshot notes, margin icons, the eraser and the Notes tab, plus the firmware's own dialogs and, on a PocketBook, KOReader making the best use of your device's Wi-Fi.

## New

### Notes, much closer to the stock reader

Most of this release is about Note mode and your notes: making, finding and managing them now works the way it does in PocketBook's own reader.

- **Screenshot notes.** In Note mode, the camera icon lets you drag out an area of the page and save it as a note. Tap its camera icon at the page's edge to preview it; long-press it to comment, edit or delete. Screenshot notes show up in the Notes tab too.
- **Note icons in the margin**, with their menus, stacked like the firmware's when they'd overlap.
- **Note mode's eraser**, as the firmware's: tap or drag across highlights to remove them, and it asks before removing notes.
- **Highlights**: a highlight's popup opens the dictionary, and taps on highlights behave as they do in the stock reader.
- **Notes and Bookmarks tabs**: each row's menu has the firmware's items. Bookmarks can be opened, renamed and deleted. Empty lists look like the firmware's.

### Everywhere

- **The firmware's messages and dialogs**: questions, confirmations, info messages and notices now look and time like the stock reader's, including for search, the dictionary and copying text.
- **Streamline interactions** (on by default): skips the stock confirmations and notices you can do without. Turn it off to get them all back.
- **Settings in one place**: all of pbui's settings are under *Settings → Tools → PocketBook UI*, each with a short help text. Tap a setting to flip it.

### On a PocketBook device, these are also available

- **Wi-Fi stays under your device's control, and KOReader makes the most of it.** The system panel's Wi-Fi switch is yours: pbui never turns it on or off. While it's on, KOReader uses the connection only when it needs it and lets Wi-Fi go idle again afterwards, just as the firmware's own apps do:
  - **Sync on wake**: when the device wakes or a book opens, KOReader connects briefly so sync plugins (progress sync, BookOrbit) can catch up.
  - **No waiting to connect**: KOReader's Wi-Fi toggle connects in the background, without the system's network dialog or a frozen screen.
- **Status bar**: the Wi-Fi icon shows when Wi-Fi is idle, and the icons update by themselves as things change.
- **Read from the moment you switch on**: with KOReader's *Cover image* set to save the page you're on as the power-off screen, that page stays up while KOReader starts and opens the book.

## Improved

- **Colour highlights** look the way the firmware draws them, in day and night mode.
- **Going to a note or chapter** no longer leaves KOReader's line marker on the page.
- **Fewer flashes**: no extra flashes when a book opens on a colour PocketBook, menus close both panels in one refresh, and popups do one high-quality refresh, when they close.

## Fixed

- **No more slowdowns after a while on colour devices.** On the Era Color, redraws could slow to 15–40 seconds until KOReader restarted. pbui now spots the cause and fixes it quietly as you read. Highlight fills and screen restores are faster too.
- **New comments keep their text.** On KOReader v2026.07.2, a comment added from the selection popup or Note mode was saved as a plain highlight, and its text was lost.

As before, I use it every day with **KOReader v2026.07.2**. If something breaks, please [open an issue](https://github.com/cooperaj/pbui.koplugin/issues).

To install or update, download **`pbui.koplugin.zip`** below and replace the `pbui.koplugin` folder in `applications/koreader/plugins/`.

# 0.9.1-beta · 2026-11-30

# pbui 0.9.1-beta

A small fix-up release.

## Fixed

- **No more crash on the first page with KOReader's system fonts off.** pbui uses your PocketBook's own fonts, but KOReader only loads them with its *Enable system fonts* setting on, and it's off by default. pbui now falls back to KOReader's Noto Sans until it's on, and asks you (once each start) whether to turn it on and restart, as KOReader's own menu item does. Thanks to gillesit on the MobileRead forums for reporting it.

## Improved

- **Rotate sheet:** the tiles' icons now turn with the screen, and the tiles are spaced as the firmware spaces them, including next to the *Auto* switch.
- **Status bar:** the frontlight icon shows the firmware's *A* when brightness is on *Auto* by the time of day.

As before, I use it every day with **KOReader v2026.07.2**. If something breaks, please [open an issue](https://github.com/cooperaj/pbui.koplugin/issues).

To install or update, download **`pbui.koplugin.zip`** below and replace the `pbui.koplugin` folder in `applications/koreader/plugins/`.

# 0.9.0-beta · 2026-11-29

# pbui 0.9.0-beta: the first one!

This is the first public release of **pbui**, a plugin that makes KOReader look and work like PocketBook's own reader. You get the stock reading experience (Note and Dictionary modes, the book menu, the system menu, the keyboard and all) with everything KOReader has underneath it.

It's a beta because it's new and you'll find things I haven't. I use it every day with **KOReader v2026.07.2**, so that's the version I know it works with. If something breaks, please [open an issue](https://github.com/cooperaj/pbui.koplugin/issues).

To install it, download **`pbui.koplugin.zip`** below and drop the `pbui.koplugin` folder into `applications/koreader/plugins/`.

Everything else (features, screenshots, the full install guide) is in the [README](https://github.com/cooperaj/pbui.koplugin#readme).

Happy reading!
