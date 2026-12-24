# v0.23.1 · 2026-12-24

## 🐛 Bug Fixes
- fix(repair): keep the cover image when rebuilding an EPUB
- fix: catch async callback errors, read sidecars once, add updater and downloader tests (#17)

## 🧰 Maintenance
- test(download): make the ETA format assertion depend on the setting key
- test(download): assert the ETA uses the duration format setting
- refactor(html): write the HTML export with util.writeToFile
- refactor(ui): format story dates with datetime.secondsToDate
- refactor(download): format the ETA with datetime.secondsToClockDuration
- refactor(sort): drop the last-read cache the caller already provides
- refactor: share the EPUB-exists guard and image type detection
- refactor(ui): build every progress dialog with one widget helper
- refactor: fetch and parse a chapter in one shared helper
- refactor(updater): run every update check through one guarded helper
- refactor(covers): keep list covers in KOReader's Cache
- refactor: use util.trim, util.fileExists and util.writeToFile

# v0.23.0 · 2026-12-23

## 🚀 Features
- feat(updater): start "Update All" automatically after a delay

## 🐛 Bug Fixes
- fix(epub): self-close img tags whose src contains a slash
- fix(epub): point the cover guide reference at the cover page
- fix(settings): stop saving display-only story fields
- fix(delete): remove the sidecar wherever KOReader keeps it
- fix(sidecar): stop rewriting the reading position after a rebuild
- fix(ui): forget the downloads list when it closes
- fix(menu): file the menu entry under Tools
- fix(http): enforce the total request timeout
- fix(resume): compare chapters by identity key when resuming
- fix(updater): keep unfetched chapters queued when an update stops early
- fix(download): stop at a failed chapter instead of saving a placeholder
- fix(updater): download chapters left over from a cancelled download
- fix(covers): stop the downloads list drawing freed cover images

## 🧰 Maintenance
- refactor(menu): remove the unused submenu table

# v0.22.2 · 2026-12-03

## 🐛 Bug Fixes
- fix(ui): add missing refreshtype to the story hold and update dialogs (#16)
- fix(ui): add missing refreshtype to showStoryOptions (#15)

# v0.22.1 · 2026-12-03

## 🚀 Features
- feat(ui): draw Open book 1.5x taller in the story options

## 🐛 Bug Fixes
- fix(settings): flush a pending debounced save on exit
- fix(http): shorten the 429 backoff so it does not freeze the UI
- fix(updater): stop an update at the first chapter that fails
- fix(epub): keep the existing book when a save fails
- fix(ui): close the hamburger menu when Check for updates is tapped

## 🧰 Maintenance
- test: cover the parser, chapter identity and repair planning
- refactor(epub): share the collection lookup between the two collection helpers
- docs(readme): match the Coded with AI badge height to the release badge

# v0.22.0 · 2026-11-27

## 🚀 Features
- feat(updater): optional check for updates on open
- feat(ui): put Check for updates first in the hamburger menu, 1.5x taller

## 🧰 Maintenance
- docs(readme): add Coded with AI badge
