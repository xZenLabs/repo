# v0.6.0 · 2026-12-31

<!-- Release notes generated using configuration in .github/release.yml at 984801fe9092ee2dfebe16a315c5cb5647ae05b9 -->

## What's Changed
### Other Changes
* Link Pagefold at the top of the README by @nhoelterhoff in https://github.com/nhoelterhoff/githubsync.koplugin/pull/30
* Create or connect a library in the first setup (v0.6.0) by @nhoelterhoff in https://github.com/nhoelterhoff/githubsync.koplugin/pull/31
* Add the agent skills to new libraries and keep book text quoted by @nhoelterhoff in https://github.com/nhoelterhoff/githubsync.koplugin/pull/32
* Prepare releases as drafts that a maintainer publishes by @nhoelterhoff in https://github.com/nhoelterhoff/githubsync.koplugin/pull/33


**Full Changelog**: https://github.com/nhoelterhoff/githubsync.koplugin/compare/v0.5.0...v0.6.0

# v0.5.0 · 2026-12-29

<!-- Release notes generated using configuration in .github/release.yml at v0.5.0 -->

## What's Changed
### Other Changes
* Align README intro and social preview with repository description by @nhoelterhoff in https://github.com/nhoelterhoff/githubsync.koplugin/pull/26
* Harden daily edition pipeline and release workflow by @nhoelterhoff in https://github.com/nhoelterhoff/githubsync.koplugin/pull/27
* Sync EPUB reading progress across devices by @nhoelterhoff in https://github.com/nhoelterhoff/githubsync.koplugin/pull/28
* Release v0.5.0: sync reading progress across devices by @nhoelterhoff in https://github.com/nhoelterhoff/githubsync.koplugin/pull/29


**Full Changelog**: https://github.com/nhoelterhoff/githubsync.koplugin/compare/v0.4.1...v0.5.0

# v0.4.1 · 2026-12-26

## Security update: please update

Versions up to 0.4.0 did not verify HTTPS certificates. Someone on the same network could read your GitHub token or serve a fake plugin update. 0.4.1 verifies certificates and host names.

- Update on a network you trust, or install the zip below by hand.
- If you synced over public or untrusted Wi-Fi, sign out and revoke the token (GitHub App authorization or PAT), then sign in again.
- If you now see a certificate error, check the device's date and time.

<!-- Release notes generated using configuration in .github/release.yml at v0.4.1 -->

## What's Changed
### Other Changes
* Verify HTTPS certificates by @nhoelterhoff in https://github.com/nhoelterhoff/githubsync.koplugin/pull/24
* Harden release workflow, XML sanitising and agent guidance by @nhoelterhoff in https://github.com/nhoelterhoff/githubsync.koplugin/pull/25


**Full Changelog**: https://github.com/nhoelterhoff/githubsync.koplugin/compare/v0.4.0...v0.4.1

# v0.4.0 · 2026-12-26

## Highlights
- **Kindle email delivery was removed** (#21): the `setup-kindle-email` skill no longer exists. Delivery is now through GitHub sync with KOReader only.
- The sign-in QR code is sized to fit the screen.
- The sample Daily Edition and screenshots now contain only original placeholder material.

<!-- Release notes generated using configuration in .github/release.yml at v0.4.0 -->

## What's Changed
### Other Changes
* docs: release polish (screenshots, sample edition, release notes config) by @nhoelterhoff in https://github.com/nhoelterhoff/githubsync.koplugin/pull/18
* feat: prepare public launch with KOReader screenshots, sample Daily Edition, and docs overhaul by @nhoelterhoff in https://github.com/nhoelterhoff/githubsync.koplugin/pull/17
* feat: Make the README concise and lead with the three-part setup by @nhoelterhoff in https://github.com/nhoelterhoff/githubsync.koplugin/pull/20
* feat: Remove Kindle email delivery by @nhoelterhoff in https://github.com/nhoelterhoff/githubsync.koplugin/pull/21
* docs: recenter social preview and README on two-way GitHub sync by @nhoelterhoff in https://github.com/nhoelterhoff/githubsync.koplugin/pull/22
* docs: correct security notes and test the sign-in QR size by @nhoelterhoff in https://github.com/nhoelterhoff/githubsync.koplugin/pull/19
* docs: replace third-party sample content with original material (v0.4.0) by @nhoelterhoff in https://github.com/nhoelterhoff/githubsync.koplugin/pull/23


**Full Changelog**: https://github.com/nhoelterhoff/githubsync.koplugin/compare/v0.3.3...v0.4.0

# v0.3.3 · 2026-12-25

## What's Changed
* feat: push highlights & notes to notes/, with auto-sync on save by @nhoelterhoff in https://github.com/nhoelterhoff/githubsync.koplugin/pull/15
* feat: finish sync quietly on success and bump version to 0.3.3 by @nhoelterhoff in https://github.com/nhoelterhoff/githubsync.koplugin/pull/16


**Full Changelog**: https://github.com/nhoelterhoff/githubsync.koplugin/compare/v0.3.2...v0.3.3
