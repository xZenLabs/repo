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

# v0.21.2 · 2026-10-28

## 🐛 Bug Fixes
- fix(http): solve Royal Road's Anubis bot check

# v0.21.1 · 2026-10-12

## 🐛 Bug Fixes
- fix(updater): pick up a changed cover on update, even with no new chapters
