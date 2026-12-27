# Dead Reckoning

> **Status: complete and stable.** Bug reports welcome; feature development is closed.

A [Bookends](https://github.com/AndyHazz/bookends.koplugin) preset for [KOReader](https://github.com/koreader/koreader): a navigation-themed reading cockpit that surfaces session speed, a finish-date projection, and chapter ETA, with chapter waypoints ticked along the progress bar. Text renders in grey ink so the telemetry stays out of the way of the book.

<img width="1264" height="1680" alt="Dead Reckoning preset shown on a KOReader page" src="https://github.com/user-attachments/assets/73f2291d-1fa5-47da-a78e-3a85ba82b157" />

## Layout

| Zone | Shows |
|---|---|
| Top-left | Book title, series name and number |
| Top-center | Weekday and date |
| Top-right | Clock, battery level (with a charging flag and a low-battery warning under 20%) |
| Bottom-left | Session pages read and pages-per-hour pace |
| Bottom-right | Chapter pages left and time-to-finish ETA |
| Bottom-center | Percent of book read, pages left, and projected finish date |
| Progress bar | Pac-man style bar with a tick for every chapter boundary |

## Requirements

- [KOReader](https://github.com/koreader/koreader)
- The [Bookends](https://github.com/AndyHazz/bookends.koplugin) plugin

## Installation

Drop `dead-reckoning.lua` into Bookends' preset folder:

```
<koreader-data-dir>/settings/bookends_presets/
```

Then open **Bookends → Preset library** in KOReader and select **Dead Reckoning** from the list.

**A note on margins:** the margins worth updating after installing are KOReader's own, not the preset's: disable the native status bar and set the document margins so the overlays get a clean page. The `defaults` block inside `dead-reckoning.lua` (top 18, bottom 28, left and right 30) is the preset's internal drawing geometry; there is nothing to copy or change there.

## Compatibility

Verified against Bookends **v6.0.1** (2026-12-27): `schema_version = 5` is still the plugin's current preset schema, every token and conditional this preset uses (`%batt`, `%batt_icon`, `%speed`, `%session_pages`, `%chap_pages_left`, `%chap_time_left_eta`, `%book_pct`, `%pages_left`, `%book_finish_date`, `%title`, `%series_name`, `%series_num`, `%weekday_short`, `%date`, `%time_12h`, `[if:batt<20]`, `[if:charging=yes]`) resolves in the v6.0.1 source, and both the pacman bar style and the `settings/bookends_presets` install path are unchanged. The preset file needs no changes for Bookends 6.

Two upstream fixes ride the 6.x line and touch this preset's lines directly: `%chap_pages_left` now renders in a book's last chapter (v6.0.0; before that it could come up blank there), and weekday and month names follow KOReader's language setting (v5.23.0).

Bookends 6 also stamps each preset with the screen scale it was saved on (`px_scale`) and rescales margins, bars and nudges on screens of other sizes. This file carries no stamp; the next save from the plugin adds one, and presets are never rescaled retroactively, so an existing install keeps its exact current geometry either way.

Bookends 6's other headline features are plugin settings, not preset fields, so they work with this preset untouched: auto preset by file type (for example, hiding the overlay for CBZ), auto-hide after inactivity, page backgrounds, and separate top and bottom background fills.

## In the gallery

Dead Reckoning is also in Bookends' community gallery: open **Bookends → Preset library → Gallery** on any device, tap to preview, Install to save. The gallery copy carries the source screen's scale stamp, so it adapts to screens other than the one it was tuned on.

## Support

If this preset's useful to you and you'd like to chip in:

- liberapay · [liberapay.com/bdkl](https://liberapay.com/bdkl/)
- bitcoin
  ```
  bc1qkge6zr45tzqfwfmvma2ylumt6mg7wlwmhr05yv
  ```

## On the site

The [Dead Reckoning entry](https://virinvictus.github.io/codex/dead-reckoning/) in the Vir Invictus software catalogue.

## License

AGPL-3.0-or-later, matching the other VirInvictus KOReader presets.
