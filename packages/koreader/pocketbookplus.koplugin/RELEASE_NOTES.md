# v0.1.2 · 2026-11-24

**Install:** unzip into `applications/koreader/plugins/` on the device and restart KOReader.

## Fixed: lock screen in PocketBook dark mode
- The lock screen now always shows normal colours. While PocketBook dark mode is on, the firmware inverts the lock screen, so the image is stored pre-inverted and the two cancel out.
- Applies to the cover, your own images and the reading stats screen. The stats screen now stays light in dark mode.
- Redrawn when *Link night mode with PocketBook dark mode* switches the firmware, and on wake if dark mode was changed in the PocketBook's own settings.

# v0.1.1 · 2026-11-23

**Install:** unzip into `applications/koreader/plugins/` on the device and restart KOReader.

## New: Reader module
- **Cover pages** (Tools → PocketBook Plus → Reader → Cover pages): **Off / Fit / Stretch**. The images in a book's first two sections, usually the cover and the inside cover, are enlarged to the page.
  - **Fit** keeps proportions; **Stretch** fills the page area, ignoring the aspect ratio.
  - Applied as CSS on top of the book's style tweaks, so it switches without a restart. Covers wrapped in a link are handled too.
  - Works inside the page margins and above the status bar, and for reflowable books (such as EPUB) only.

# v0.1.0 · 2026-11-23

First release of PocketBook Plus: one KOReader plugin for PocketBook that brings several community plugins together, each behind its own toggle under **Tools → PocketBook Plus**. Tested on a PocketBook Verse Pro (firmware U634.6.10) with KOReader v2026.07.2.

**Install:** unzip into `applications/koreader/plugins/` on the device and restart KOReader. Don't run it alongside the plugins it replaces, as they write the same files.

## Modules
- **Lock screen:** book cover (optionally with a progress bar), reading stats, or your own images, plus the cover as the power-off image and the last page as the boot screen.
- **Library sync:** reading progress and position shared with the PocketBook library and PBReader.
- **Library:** metadata fixer for the PocketBook library.
- **Device fixes:** Home as Back, page-turn buttons follow rotation, upside-down start, battery statistics title closes it, and night mode linked with PocketBook dark mode.
- **Quick setup:** KOReader icon and firmware extensions.
- **Patches:** installs KOReader user patches.
- **PocketBook-style dialogs:** experimental, off by default.

## Since the first build
### Lock screen
- Cover scaling: Fit, Fill (crop) or Stretch (ignores the aspect ratio).
- In dark mode the firmware inverts the lock screen; images are stored in normal colours.
- Stats lock screen: no duplicate entries, no stall on wake.
- The boot screen shows only the page, not menus or pop-ups open over it.

### Device fixes
- KOReader night mode and PocketBook dark mode are linked. Switching in KOReader switches the firmware live; on start and wake KOReader takes the PocketBook's setting.

### Patches (new)
- Hide the "Opening file" message, keep the screen while the first book loads, hide frontlight pop-ups, hide Wi-Fi and SSH pop-ups. Each takes effect after restarting KOReader (twice after a plugin update changes a patch). They're rewrites of community patches whose authors are unknown; credit will be added once found.

### Breaking
- The "Keep normal colours in night mode" lock-screen option is gone.

See the README for credits and licences.
