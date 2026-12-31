# v1.8.1 · 2026-12-31

## What's Changed

- Fix: installs and updates failing on Android because the ZenPM companion crashed
- Remove leftover temporary folders that failed installs left in the plugins folder
- Fix: queuing a disabled plugin for uninstall loaded it, e.g. Aire

# v1.8.0 · 2026-12-23

## What's Changed

- Updates for ZenOS v5
- Installs run in the background with a progress banner showing download progress
- Actions started while the queue runs join the queue
- Cancel the current action or the rest of the queue
- Faster uninstalls
- Fix: slow changelogs
- Say why a README or release notes could not load
- Keep ZenPM responsive during repository refreshes and show which sources could not load
- ZenPM updates and reinstalls download in the background and show progress in the banner
- Start update downloads without a separate probe and retry timeouts
- Limit memory used by bug report logs and show where to report submission errors
- Fix: plugins failing to install when the zip name doesn't match the plugin folder, e.g. Paperdots

# v1.7.5 · 2026-12-12

## What's Changed

- Update wallpapers/screensavers api

# v1.7.4 · 2026-12-04

## What's Changed

- Fix blank update count badge for 10+ updates on high-res screens
- ReaderBackdrop is no longer added by default, and is removed from existing installs that got it automatically
- Wallpapers and Screensavers are temporarily unavailable
- Replace Nerd Font glyphs with Material Design icons that ZenOS icon packs can theme
- Bug fixes

# v1.7.3 · 2026-11-07

## What's Changed

- Better DNS error handling
- Show updates on folders (icons/wallpapers)
