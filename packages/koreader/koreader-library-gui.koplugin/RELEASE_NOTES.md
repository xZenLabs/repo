# v1.0.3 · 2026-12-02

- **In-plugin updater now checks GitHub Releases (`libraryupdate.lua`).** Switched **☰ → Updates** from the old GitLab endpoint (which stopped at v0.8.1) to `voantony/koreader-library-gui` on GitHub Releases, reading `library.koplugin-v<version>.zip` and its SHA256 directly from the published release notes so future updates install directly on-device.
- **Gestures menu shortcut fix (`librarygestures.lua`).** Restored `Gestures.menuPath` so opening KOReader's gesture manager from the Library's Gestures menu works reliably, and registered `spec/librarygestures_spec.lua` in the test suite (`1076 passed, 0 failed`).

**Kindle zip:** `library.koplugin-v1.0.3.zip`.

SHA256: `1cfcabb760685359b5edce8db02c60bd2bd626d6446234cc48b4af8bd4f3693d`

Unzip into `koreader/plugins/`, replacing the old `library.koplugin`, or use ☰ → **Updates** in the Library.

# v1.0.2 · 2026-12-02

- **Library view only mode.** One master toggle (in the Library's ☰ menu and under ☰ → Library / Tools → More tools → Library) for users who want only the clean, metadata-based Library view without any broader KOReader UI skinning or reader overrides. Turning it on keeps the **Library book icon** in KOReader's stock top menu bar, moves all plugin menu items out of stock **☰** into **Tools → More tools → Library** (so **Exit** stays on page 1), switches the Library view to stock monochrome grayscale without Cover Vivid Boost, hides the header `Log` button and Reading Log home redirect, and leaves KOReader's stock top tap, reader status bar, Controls panel, Book Finished modal, and sleep screen completely untouched — all non-destructively so toggling it off restores your saved choices.
- **Put Library menu in Tools → More tools.** Independent toggle (auto-enabled in Library view only mode) that moves the Library submenu and reader shortcuts out of KOReader's stock **☰** menu into **Tools → More tools**, keeping **Exit** on page 1 even when using all v1.0 features. Thanks to r/koreader community feedback.

**Kindle zip:** `library.koplugin-v1.0.2.zip`.

SHA256: `8cf537af0c0b6e70abd04a8754d335bcac75742b7fa8ecf575a6fa22b50631ae`

Unzip into `koreader/plugins/`, replacing the old `library.koplugin`, or use ☰ → **Updates** in the Library.

# v1.0.1 · 2026-12-02

- **A–Z strip letter style (Bold / Regular / Small).** In the Library's ☰ → **A–Z** dialog and under ☰ → Library → **A–Z letters**. **Bold** (the default) keeps the original look; **Regular** drops the bold weight; **Small** uses a smaller, non-bold face while keeping the exact same wide touch target for tapping and dragging. Existing settings stay on Bold until you switch. Thanks to r/koreader community feedback.

**Kindle zip:** `library.koplugin-v1.0.1.zip`.

SHA256: `8537b8bb7425488edee31117b4ab32284dd385c26825f4bd5e8a9bc6280016d5`

Unzip into `koreader/plugins/`, replacing the old `library.koplugin`, or use ☰ → **Updates** in the Library.

# v1.0.0 · 2026-12-02

Colorsoft / Kaleido 3 Reading OS release — seven major pillars built on top of KOReader while keeping monochrome e-ink screens and v0.8.1 settings fully intact.

- **Colorsoft / Kaleido 3 theme engine & Cover Vivid Boost (`librarytheme.lua`, `librarycovers.lua`).** Auto-enabled subtle jewel-tone colour accents (`theme_mode = "auto"`, palettes **Colorsoft** teal/amber/rose, **Forest**, **Terracotta**, **Ocean**, and **Monochrome**) on colour screens; B&W screens and night mode stay pure grayscale. Progress bars, Read/New badges, active tabs/chips, Controls sliders/toggles, Reading Log rings, A–Z scrubber highlight, and active reader-bar tiles all follow the active theme. **Cover vivid boost** (**Auto** / **Off** / **Subtle** / **Vivid**) gently lifts colour cover saturation without tinting B&W covers, stored under profile-scoped cache keys. Configurable in the Library's ☰ → **Theme** and under ☰ → Library → **Theme**.
- **Editorial Book Details card & 1–5 star ratings (`librarydetails.lua`, `librarycore.lua`, `libraryindex.lua`).** Rounded two-column editorial card with a cover-sampled adaptive accent CTA pill (`Continue` / `Open`), interactive 1–5 star ratings saved back to KOReader's `summary.rating` (preserving status and notes, cached in `CACHE_VERSION = 4`), compact metadata pills (`EPUB · 312 pages · 420 KB`) plus relative Last read time, clickable author/series/genre/collection links, full-width paged synopsis, and rounded bottom action pills.
- **Book Finished celebration & Next-Up modal (`libraryfinished.lua`).** Shown when you finish a book (toggleable via ☰ → Library → **Book finished celebration**): displays reading time, pages and pace, an interactive 1–5 star rating row, a one-tap **Read next** card for the next book in the series (or a smart unread pick), and **Back to Library**.
- **Sleep Screen Studio & Smart Discovery widgets (`librarysleep.lua`, `librarywidgets.lua`).** Four sleep screen modes under ☰ → Library → **Sleep screen**: **Off**, **Book cover**, **Cover + progress** (live progress & time-left banner refreshed on suspend), and **Reading stats card** (streak, weekly hours, current book cover & progress). Adds three new smart home widgets: **Next in series**, **Finish tonight** (short books or books near completion), and **Forgotten gems** (dusty unread books).
- **Multi-Profile Reading Presets (`libraryreadability.lua`, `libraryreaderpanel.lua`).** One tap on **Readability** in the top reader bar stays the instant Readability / Undo toggle; holding **Readability** (or opening ☰ → Library → **Reading presets**, or Dispatcher action `library_reading_presets`) opens the preset picker with **Daylight Crisp**, **Bedtime Warm**, **Comic / Manga** (every-page full refresh + bright cool light, works on PDFs/comics too), **Save current as Custom**, and **Restore original settings** (preserving manual edits made afterward).
- **QR Wi-Fi "Send to Reader" (`librarytransfer.lua`).** Local on-device HTTP upload server under ☰ → **Receive books over Wi-Fi** (and ☰ → Library) showing a scannable QR code and LAN URL with a one-time `/dev/urandom` token, drag-and-drop mobile/desktop web drop page, atomic `.part` file writes with cleanup, auto-rescan on arrival, and automatic 10-minute idle shutdown.
- **Color Highlights & Notes Hub (`libraryhighlights.lua`).** Full-screen hub accessible from the Library's ☰ menu, ☰ → Library → **Highlights**, and Dispatcher (`library_highlights`). Aggregates highlights and notes across your library with colour-coded accent bars (yellow, green, blue, pink, orange, gray), filter chips, live search, book jump-to-page, and Markdown export.

**Kindle zip:** `library.koplugin-v1.0.0.zip`.

SHA256: `49bed365631c25e8535afe83d67a650c2115d0928935ba73a55e328531021fb5`

Unzip into `koreader/plugins/`, replacing the old `library.koplugin`, or use ☰ → **Updates** in the Library.

# v0.8.1 · 2026-11-28

An optional SimpleUI library action. Nothing changes until you turn it on: SimpleUI keeps its own Library tab until you replace it with Library GUI.

- **Use as SimpleUI library page.** Opt-in, off by default (including for a Library saved before this setting). The switch is under ☰ → Library, and in the Library's ☰ menu. When SimpleUI is installed, Library GUI adds a navigation action named **Library GUI**. Nothing is registered when SimpleUI is not installed.
- **Swap the tab.** SimpleUI's own Library tab cannot be removed by another plugin, so take it off the bar yourself: SimpleUI's settings (the gear, or hold the bar) → **Bars** → **Navigation Bar** → **Tabs**, remove **Library**, and add **Library GUI**. Leave **Home** where it is. A Reading Log module on that home page stays.
- **No SimpleUI code is included.** The switch only registers an action with SimpleUI's public hook. Library GUI stays MIT. Thanks to u/Aladris666 (Reddit), who asked for this.

**Kindle zip:** `library.koplugin-v0.8.1.zip`.

SHA256: `f477177fc10875bfc94d73f0d9883f3c43cd15b501c6f24ae3cf1718782325a2`

Unzip into `koreader/plugins/`, replacing the old `library.koplugin`, or use ☰ → **Updates** in the Library.
