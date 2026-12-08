# v3.3.0-beta.5 · 2026-12-08

### What's new in `v3.3.0-beta.5` (since `beta.4`)

- **Hardened `Auto (areas & equations)` math detection (`isSuspectMath`)**:
  - **Fewer false positives**: stops triggering on `snake_case` identifiers (`max_width`, `G_reader_settings`), Windows paths (`E:\koreader\...`), Greek prose (`λόγος`), menu/step/year arrows (`Settings → Cloud upload`), `1920 × 1080` / `10×` / `±5%` in prose, footnotes and area units (`Smith²`, `500 km²`, `85 m²`), bracket citations (`[1], [2]`), slash dates, hyphenated words, ISBN/phone numbers, `C++`, HTML tags, and CLI flags (`--mode=auto`).
  - **Better compiled-PDF detection**: fixes the missing `U+E000..U+EFFF` PUA range and detects unmapped TeX control bytes, multi-piece matrix/integral brackets, flattened algebra (`x2 + y2`, `2x + 3y`), stacked fractions/derivatives (`dy\ndx`), math functions (`sin(x)`, `log2(n)`, `O(n log n)`), and multi-step `=` derivations.

### All `v3.3.0` Beta Features

- **Zotero-style `Capture area snapshot` tool**: draw, move, and resize a selection rectangle directly on the page (`Capture` or `Capture + Note`) for PDF, DjVu, CBZ (up to 4× DPI PNG) and EPUB/reflowable books.
- **Per-highlight `Snapshot` toggle**: mark or unmark any highlight on paged documents directly from the selection menu or quick edit popup.
- **3-mode `Area snapshots` selector**: `Manual only` (default), `Auto (areas & equations)`, and `All PDF highlights` (global & per-book).
- **Book summary & jump accuracy**: PDF/EPUB area snapshots (`[Area snapshot]`) and native area highlights (`[Area highlight]`) appear in Current book → Book summary and jump accurately across page mode, scroll mode, and cropped PDFs.
- **Gesture action**: `Tomedown: Capture area snapshot` under Gesture manager → Reader.
- **WebDAV upload retry on HTTP 423 Locked**: treats HTTP `423` as a transient error so uploads retry with backoff.

SHA256 (`tomedown.koplugin-v3.3.0-beta.5.zip`):
`ce8d4b40fa0d28354b38354f6473f4ba0e44b346249d9d44fbcf128dc3249102`

# v3.3.0-beta.4 · 2026-12-07

### What's new in `v3.3.0-beta.4` (since `beta.3`)

- **WebDAV upload retry on HTTP 423 Locked**: treats HTTP `423` (temporary file lock, e.g. right after a timed-out PUT) as a transient error in `isTransient()`, so uploads retry with backoff instead of aborting on the next attempt.

### All `v3.3.0` Beta Features

- **Zotero-style `Capture area snapshot` tool**: draw, move, and resize a selection rectangle directly on the page (`Capture` or `Capture + Note`) for PDF, DjVu, CBZ (up to 4× DPI PNG) and EPUB/reflowable books.
- **Per-highlight `Snapshot` toggle**: mark or unmark any highlight on paged documents directly from the selection menu or quick edit popup.
- **3-mode `Area snapshots` selector**: `Manual only` (default), `Auto (areas & equations)`, and `All PDF highlights` (global & per-book).
- **Book summary & jump accuracy**: PDF/EPUB area snapshots (`[Area snapshot]`) and native area highlights (`[Area highlight]`) appear in Current book → Book summary and jump accurately across page mode, scroll mode, and cropped PDFs.
- **Gesture action**: `Tomedown: Capture area snapshot` under Gesture manager → Reader.

SHA256 (`tomedown.koplugin-v3.3.0-beta.4.zip`):
`88c934c67a1e76732ac4f61d580b7b76a49af751f6bb9ebdc126d29ce7d082d8`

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
