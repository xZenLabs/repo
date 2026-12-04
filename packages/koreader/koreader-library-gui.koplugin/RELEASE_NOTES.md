# v1.0.5 · 2026-12-04

- **Browse by Folders (`librarycore.lua`, `libraryview.lua`).** Added a **Folders** switch alongside **Collections** and **Genres** on the **Collections** tab (`Collections | Genres | Folders`). Each subfolder under your Library root appears as its own visual shelf with stacked covers, book counts, search filtering, A–Z strip navigation, and per-folder sort/view memory — ideal if you organize your books into one folder per genre or category. Books sitting directly in the root folder are grouped under **Root** at the end.
- **Refined button & chip design (`libraryview.lua`, `librarytile.lua`).** Footer icon buttons (`☰`, cover size, layout toggle, and active page arrows) and the header `Log` button now sit on soft, cohesive rounded pills with hairline borders that follow your active Colorsoft palette (or clean neutral grayscale in Monochrome / Library-only mode), paired with softer unselected filter and shelf chips for stronger active/inactive hierarchy. Thanks to u/Few_Hotel7407 (Reddit).

**Kindle zip:** `library.koplugin-v1.0.5.zip`.

SHA256: `03a3889f60a70b7b846ffcedbe657c3eb81168ff5d88addd2f4cd229f23d3cc4`

Unzip into `koreader/plugins/`, replacing the old `library.koplugin`, or use ☰ → **Updates** in the Library.

# v1.0.4 · 2026-12-03

- **Keep SimpleUI's bottom navigation bar visible in Library GUI (`librarysimpleui.lua`, `libraryview.lua`).** When **Use as SimpleUI library page** is on and SimpleUI's bottom bar is enabled, Library GUI now docks SimpleUI's own native bottom bar right below the Library footer (highlighting **Library GUI** as the active tab, and reserving its height so nothing overlaps). Tapping **Home**, **History**, **Favorites**, or any other SimpleUI tab closes the Library and switches directly to that tab in one tap — no more `☰ → Close Library` detour. When SimpleUI's navpager arrows are enabled, they turn Library pages too. Zero impact when SimpleUI is absent or the setting is off. Thanks to u/Few_Hotel7407 (Reddit).

**Kindle zip:** `library.koplugin-v1.0.4.zip`.

SHA256: `34815083f58f4948414209c258cdea7f0907db95be7e0feb2ba6ca26c2d06498`

Unzip into `koreader/plugins/`, replacing the old `library.koplugin`, or use ☰ → **Updates** in the Library.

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
