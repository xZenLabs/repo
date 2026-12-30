# 3.1 · 2026-12-30

**Frotz 3.1** brings support for [TADS games](https://ifdb.org/search?searchfor=tag:TADS), adding around 500 new games to this plugin!

## New

- **TADS games**: the plugin now plays TADS 2 (`.gam`) and TADS 3 (`.t3`) games.
  You can also find and download them from *Find games on IFDB…*, which has a new
  TADS filter.
- **Notepad**: tap the pencil in the title bar to write notes over the story: maps,
  puzzles, things to try. Each game has its own notes, kept with its saves.
- **Command history**: press Up/Down to bring back commands you typed earlier in the
  session. This works with an external keyboard, or with the arrow keys on the
  on-screen keyboard's symbols page.

## Better Twine support

- **7 more games from the compatibility list are playable**: *16 Ways to Kill a
  Vampire at McDonalds*, *Cactus Blue Motel*, *Erstwhile*, *A Long Way to the Nearest
  Star*, *Grimnoir*, *Errand Run* and *4x4 Galaxy*. That makes 52 of the 59 games
  tested.
- *Tavern Crawler*, *Winter-Over*, *Fabricationist DeWit Remakes the World* and others
  run with fewer errors or none.
- Sidebars (stats, inventory, menus) and pop-up dialogs now appear below the story text.
- Games that have their own saves or achievements now keep them between sessions.
- Pictures that work as links can be tapped, and "click anywhere to continue" text
  shows a `[more]` link.

Twine support is still experimental. See the
[compatibility list](twinegames.md) for details.

## Installing

Copy the contents of the release to `koreader/plugins`, then restart KOReader.

There is a new interpreter file, `tadsr`. If TADS games don't start, make it
executable:

    cd koreader/plugins/frotz.koplugin/binaries/<arch>
    chmod +x tadsr

If a game still doesn't start, run **Interactive Fiction → Diagnose interpreter…** and
attach `frotz_diag.log` to your report.

# 3.0.1 · 2026-09-30

Fixes a small bug on the twine engine of previous release.

-----

## Original release notes for Version 3.0 below

This release adds support for **Twine** games. This is the most popular category of interactive fiction for the last 10 years: as these are more choice-based games, they are easier to create and to play. Basically they don't need any typing.

This adds over **1000 new games** to the supported game list!

### Adding Twine support

This was a huge project, as Koreader misses a modern web browser, so a custom engine based on *QuickJS* javascript library needed to be created. As some Twine games use custom javascript stuff, some games won't work. Check out the [**games compatibility list**](https://github.com/kbarni/frotz.koplugin/blob/main/twinegames.md) before playing a game.

Normally *twine* games are stylized (as they are HTML files), but this plugin keeps the text-only mode. This also helps the games to adapt to the small e-ink screens.

Most twine games can be downloaded from [IFDB](https://ifdb.org/search?searchfor=tag:twine) as zip files, but others are only available on itch.io (or similar platforms). As this plugin only needs the base HTML file, so you can open the game in a browser, then save the HTML file and transfer it to your reader device.

### Support for SimpleUI and ZenUI

Frots integrates now with these custom launchers: you can add *Frotz* as a homescreen widget (with the list of the last played games) or as a quick action.

Also check out the new [**Beginner's tutorial for IF games**](https://github.com/kbarni/frotz.koplugin/blob/main/TUTORIAL.md)

# 3.0 · 2026-09-28

This release adds support for **Twine** games. This is the most popular category of interactive fiction for the last 10 years: as these are more choice-based games, they are easier to create and to play. Basically they don't need any typing.

This adds over **1000 new games** to the supported game list!

### Adding Twine support

This was a huge project, as Koreader misses a modern web browser, so a custom engine based on *QuickJS* javascript library needed to be created. As some Twine games use custom javascript stuff, some games won't work. Check out the [**games compatibility list**](https://github.com/kbarni/frotz.koplugin/blob/main/twinegames.md) before playing a game.

Normally *twine* games are stylized (as they are HTML files), but this plugin keeps the text-only mode. This also helps the games to adapt to the small e-ink screens.

Most twine games can be downloaded from [IFDB](https://ifdb.org/search?searchfor=tag:twine) as zip files, but others are only available on itch.io (or similar platforms). As this plugin only needs the base HTML file, so you can open the game in a browser, then save the HTML file and transfer it to your reader device.

### Support for SimpleUI and ZenUI

Frots integrates now with these custom launchers: you can add *Frotz* as a homescreen widget (with the list of the last played games) or as a quick action.

Also check out the new [**Beginner's tutorial for IF games**](https://github.com/kbarni/frotz.koplugin/blob/main/TUTORIAL.md)

# 2.3 · 2026-09-15

Frotz 2.3 adds a game browser and downloader using IFDB database.

- *Lists:* Top rated, Most rated, Newest releases, Short games, Surprise me — limited to Z-machine and/or Glulx games (tap Formats to choose)
- *Search…* by title or author, or with IFDB filters such as tag:horror, author:"Emily Short", rating:4-, playtime:-1h
- *Tap a game* for its description, rating, play time and tags, its cover, and Download. Zip files are unpacked automatically; the game is saved to the download folder (default koreader/ifgames/<game title>/) and can be started right away

# 2.2 · 2026-09-02

**Frotz now has basic image support.**

Images will appear as link texts like `[Illustration 1]` in the transcription. Click the link to display the image.

It only supports story related images, not decorative images (like text separators or border decorations).

You can test it with Everybody dies (several images) or Violet or Lost pig (cover image)
