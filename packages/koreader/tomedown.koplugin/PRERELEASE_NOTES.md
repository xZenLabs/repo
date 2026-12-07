# v3.3.0-beta.3 · 2026-12-07

### What's new in `v3.3.0-beta.3` (since `beta.2`)
- **Book summary & jump accuracy**: PDF/EPUB area snapshots (`[Area snapshot]`) and native area highlights (`[Area highlight]`) now appear in *Current book → Book summary → Highlights / Notes / Special*, and tapping any entry jumps accurately to the exact region across single-page mode, continuous scroll mode, and cropped PDFs.
- **Crisper text & math snapshots**: automatically trims excess vertical whitespace and MuPDF edge-bleed slivers on text/math highlights while keeping manual Zotero-style area captures pixel-exact.
- **Documentation & site**: updated area snapshot guides and device illustrations, added *Options reference* and *Style compatibility* docs, and refreshed website visuals.

### All `v3.3.0` Beta Features
- **Zotero-style `Capture area snapshot` tool**: draw, move, and resize a selection rectangle directly on the page (`Capture` or `Capture + Note`) for **PDF, DjVu, CBZ** (up to 4× DPI PNG) and **EPUB/reflowable** books.
- **Per-highlight `Snapshot` toggle**: mark or unmark any highlight on paged documents directly from the selection menu or quick edit popup.
- **3-mode `Area snapshots` selector**: `Manual only` (default), `Auto (areas & equations)`, and `All PDF highlights` (global & per-book).
- **Gesture action**: `Tomedown: Capture area snapshot` under *Gesture manager → Reader*.

**SHA256** (`tomedown.koplugin-v3.3.0-beta.3.zip`):
`3099928e563b4b3b018e39148f81c4a8e3cc9a2d0a70fc2cadca9613943e3069`

# v3.3.0-beta.2 · 2026-12-06

- **Zotero-style `Capture area snapshot` tool** (draw, move, and resize a selection rectangle; `Capture` & `Capture + Note`) for both **PDF/DjVu/CBZ** and **EPUB**
- **Per-highlight `Snapshot` toggle** in the highlight selection menu and quick edit popup for paged documents
- **Simplified `Area snapshots` modes**: `Manual only` (default), `Auto (areas & equations)`, and `All PDF highlights`
- **Gesture action**: `Tomedown: Capture area snapshot` under *Gesture manager → Reader*

**SHA256** (`tomedown.koplugin-v3.3.0-beta.2.zip`):
`2a1091531cf01cebb9ca011beda6518d1b4a072b53e15fb4f5e86165d65720f0`

# v3.3.0-beta.1 · 2026-12-06

### Beta Preview: PDF, DjVu, and CBZ Area & Equation Snapshots

- **PDF area snapshots**: Export high-DPI PNG crops of PDF/DjVu/CBZ area highlights and math equations into `snapshots/*.png` (`Off` by default, `Auto (areas & equations)`, or `All highlights`), available both globally (`Settings -> Notes & highlights`) and per book (`Current book -> Format & layout`).
- **Customizable Snapshots folder**: Configure a custom folder (including nested paths) with automatic file migration.
- **Non-destructive Obsidian merge**: User notes below highlights are preserved across mode switches (`off <-> auto <-> all`) and folder renames.
- **Safe e-reader rendering**: Direct `Blitbuffer` allocation with `pcall` cleanup, atomic `.tmp` writes, locked-PDF protection, and automatic retry on failed renders.

Please test with **Beta Releases** enabled in `Settings -> App & updates` and share feedback in PR #67.

# v3.2.0-beta.1 · 2026-12-01

> **Note:** Supersedes `v3.1.2-beta.1` — bumped to **v3.2.0** with the addition of Local Wi-Fi QR Cloud Pairing (PR #58).

### What's new
- **Local Wi-Fi QR Cloud Pairing** (*Settings → Cloud upload → Setup cloud via phone (QR)…*): starts a temporary local HTTP server with a one-time token and displays a QR code on the e-reader so you can configure **Koofr**, **Nextcloud**, **WebDAV**, **Dropbox**, or **FTP** directly from your phone without typing URLs or app passwords on an e-ink keyboard.
- **List-item highlights for Obsidian Dataview** (Discussion #56, off by default): exports each highlight as a blockquote list item (`> - …`) with colour/tag outside italics on an indented continuation line (`>   #tag — *p. …* ^hl-…`) and nested `Context:` / `Note:` sub-items, available globally and per-book.
- **3-way merge (Keep my notes)**: preserves personal comments under list-item highlights and across classic/list-item format switches.

# v3.1.2-beta.1 · 2026-12-01

Test build for **List-item highlights** (Discussion #56, PR #58).

### What's new
- Added optional **List-item highlights** setting (off by default), available both globally (*Settings -> Notes & highlights*) and per-book (*Current book -> Format & layout -> Notes & highlights*).
- Exports each highlight as a blockquote list item (`> - ...`) with indented continuation lines, color/tag outside italics on a continuation line (`>   #tag — *p. ...* ^hl-...`), and nested `Context:` / `Note:` sub-items for plain Obsidian Dataview queries (`FLATTEN file.lists AS L`).
- Updated 3-way merge (**Keep my notes**) to preserve personal comments under list-item highlights and across format switches.
