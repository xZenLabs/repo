<div align="center">

<h1 align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.webp">
    <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.webp">
    <img src="assets/banner-light.webp" alt="Tomedown" width="440">
  </picture>
</h1>

<p align="center"><strong>Bridge the gap between reading and writing.</strong></p>

<p align="center">Tomedown extracts your KOReader highlights and notes into clean, portable Markdown, with dedicated output for Obsidian, CommonMark, and HTML-ready platforms.</p>

<p>
  <a href="https://github.com/imanubdesigner/tomedown.koplugin/releases/latest"><img src="https://img.shields.io/github/v/release/imanubdesigner/tomedown.koplugin?style=for-the-badge&label=release&color=f0b00a&labelColor=2c2823&logo=github&logoColor=faf6ee" alt="Latest release"></a>
  <a href="https://github.com/imanubdesigner/tomedown.koplugin/releases"><img src="https://img.shields.io/github/downloads/imanubdesigner/tomedown.koplugin/total?style=for-the-badge&label=downloads&color=faf6ee&labelColor=2c2823&logo=github&logoColor=faf6ee" alt="Total downloads"></a>
  <img src="https://img.shields.io/badge/KOReader-plugin-faf6ee?style=for-the-badge&labelColor=2c2823&logo=koreader&logoColor=faf6ee" alt="KOReader plugin">
  <img src="https://img.shields.io/badge/Output-Obsidian%20%C2%B7%20CommonMark%20%C2%B7%20HTML-faf6ee?style=for-the-badge&labelColor=2c2823&logo=markdown&logoColor=faf6ee" alt="Obsidian, CommonMark and HTML output">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/imanubdesigner/tomedown.koplugin?style=for-the-badge&color=faf6ee&labelColor=2c2823" alt="License"></a>
  <a href="https://github.com/imanubdesigner/tomedown.koplugin/stargazers"><img src="https://img.shields.io/github/stars/imanubdesigner/tomedown.koplugin?style=for-the-badge&color=f0b00a&labelColor=2c2823&logo=github&logoColor=faf6ee" alt="GitHub stars"></a>
</p>

<p>
  <a href="#why-tomedown">Why Tomedown</a> &bull;
  <a href="#output-profiles">Output Profiles</a> &bull;
  <a href="#features">Features</a> &bull;
  <a href="#obsidian-sync">Obsidian Sync</a> &bull;
  <a href="#installation">Installation</a> &bull;
  <a href="https://imanubdesigner.github.io/tomedown.koplugin/docs/settings/">Configuration</a>
</p>

<img src="assets/banner-hero.svg" alt="Tomedown turns highlights made on a KOReader e-reader into a clean Markdown note in Obsidian" width="860">

</div>

<a id="why-tomedown"></a>

> **Why Tomedown?**
>
> Reading is a dialogue with an author, while highlighting is the moment an idea becomes yours. Yet too often, those sparks stay trapped inside an e-reader, disconnected from the space where you actually think, write, and connect thoughts over time.
>
> Tomedown was built to honor the lifecycle of an idea without locking you into a single app. Whether you build a second brain in Obsidian, write academic drafts in Zettlr, or archive your knowledge in pure CommonMark on GitHub, Tomedown turns every book into a single, permanent plain-text file. It gives your insights the freedom to grow wherever you work.

<br>

## Output Profiles

Choose how Tomedown formats your notes in **Settings → Export** (or override per book).

| | Obsidian | Standard (GitHub / HTML) | CommonMark (no HTML) |
| :--- | :--- | :--- | :--- |
| **Notes & callouts** | `> [!note]`, `> [!highlight]`, `> [!abstract]`, `> [!IMPORTANT]` callouts, inline, or footnotes (`[^n]`) | Blockquotes (`>`), bold/emphasis markers, or footnotes (`[^n]`) | Pure CommonMark blockquotes (`>`), `**bold**` / `_italic_`, or footnotes (`[^n]`) |
| **Chapters & collapsibles** | Foldable callouts (`> [!abstract]-`, `> [!highlight]-`) & `[[wikilinks]]` | HTML `<details><summary>` collapsibles, `###` headings & standard links | Plain `###` headings & `>` blockquotes (no HTML, no `<details>`) |
| **Links & block IDs** | `^hl-xxxxxxxx` block IDs supported (opt-in, off by default) | Not generated (`^hl-xxxxxxxx` disabled) | Not generated (`^hl-xxxxxxxx` disabled) |
| **Recommended apps** | Obsidian (vaults, Dataview, block embeds) | GitHub, Zettlr, Logseq, HTML-ready platforms | Zettlr, Pandoc, static site generators, plain-text archives |

For full layout details, frontmatter keys, and link IDs, see **[Formats & Output](https://imanubdesigner.github.io/tomedown.koplugin/docs/file-format/)**.

## Features

- **Non-Destructive Smart Merge** — Update books with new highlights without overwriting your personal notes or custom YAML frontmatter, thanks to dedicated markers that separate generated blocks from your edits.
  - Opt-in via **Keep my notes** (disabled by default), with rotating `.bak` / `.bak.1`–`.bak.3` safety copies.
  - [Keep My Notes](https://imanubdesigner.github.io/tomedown.koplugin/docs/keep-my-notes/)
- **Visual & Handwritten Fidelity** — Export book covers, highlight colors (including custom renamed KOReader colors and optional **KOnnotation** preset labels and stickers from `konnotation.koplugin`), Zotero-style **Capture area snapshot** crops (`snapshots/*.png` for PDF/DjVu/CBZ & EPUB, plus per-highlight `Snapshot` toggle and *Area snapshots* modes: `Manual only` / `Auto` / `All`), freehand stylus notes from `ink-away.koplugin` as self-contained vector `.svg` files in `drawings/`, and full **Ink Away boards** exported as a Markdown `# 📌 Board` section (or inline) plus optional native **Obsidian JSON Canvas (`.canvas`)** with 3-way layout preservation.
  - [Highlight Styles & Frontmatter](https://imanubdesigner.github.io/tomedown.koplugin/docs/universal-highlights/)
- **Library & Sync Workflow** — Write locally first (`koreader/clipboard/tomedown/`) with optional cloud upload via WebDAV, Dropbox, or FTP, an automatic library index (`00 - Index.md`), and a chronological reading journal (`00 - Reading Digest.md`).
  - Works with Obsidian Sync (via a two-way bridge).
  - [Reading Digest](https://imanubdesigner.github.io/tomedown.koplugin/docs/reading-digest/) · [Sync Direction](https://imanubdesigner.github.io/tomedown.koplugin/docs/sync-direction/) · [Cloud & Obsidian Tutorial](https://imanubdesigner.github.io/tomedown.koplugin/docs/tutorial/)
  - Cloud QR pairing uses plain HTTP over your local Wi-Fi network, so use it only on a network you trust.

## Obsidian Sync

Obsidian Sync only syncs files that pass through an official Obsidian client, so your e-reader cannot upload to it directly.
Tomedown uploads your notes to a cloud folder (WebDAV, Dropbox, or FTP), and a two-way bridge on your computer keeps that folder identical to your vault so edits merge safely.
See the step-by-step setup in **[Using Tomedown with Obsidian Sync](https://imanubdesigner.github.io/tomedown.koplugin/docs/obsidian-sync/)**.

## Installation

**Requirements:** KOReader (modern highlights and legacy `.sdr` files are both supported). No network or cloud account is required for local exports.

1. **Via AppStore:** Install wirelessly through **Storefront** or **KOReader AppStore**.
2. **Manual install:** Download `tomedown.koplugin-v*.zip` from [Releases](https://github.com/imanubdesigner/tomedown.koplugin/releases) (or the [Download page](https://imanubdesigner.github.io/tomedown.koplugin/download/)) and extract it into your KOReader `plugins/` directory (e.g., `/mnt/us/koreader/plugins/` on Kindle).
3. Restart KOReader (or enable **Tomedown** under `☰` → *Plugin management*).

> [!TIP]
> **In-app updates:** Tomedown checks for updates directly inside KOReader under *Settings → App & updates*. It tracks the **Stable** channel by default, with an optional **Beta Releases** toggle for testing prereleases.

<details>
<summary>Installing from a git clone</summary>

Copy the plugin files to your e-reader's `plugins/` folder, excluding development and documentation directories:

```bash
rsync -a --exclude tests --exclude site --exclude docs --exclude tools \
      --exclude .git --exclude .github --exclude .codegraph --exclude .projectmem \
      --exclude .gitattributes --exclude .gitignore \
      --exclude '*.md' \
      --exclude assets/menu --exclude assets/obsidian \
      --exclude 'assets/banner-*' \
      . /mnt/us/koreader/plugins/tomedown.koplugin/
```

</details>

For your first export and automatic export on book close, see **[Getting Started](https://imanubdesigner.github.io/tomedown.koplugin/docs/quickstart/)**.

## Configuration & Documentation

All settings live in `☰` → **Tomedown → Settings** and are documented in full on the **[Docs Wiki](https://imanubdesigner.github.io/tomedown.koplugin/docs/)**.

<details>
<summary>Local output structure</summary>

```text
koreader/clipboard/tomedown/
├── 00 - Index.md
├── 00 - Reading Digest.md
├── drawings/
├── snapshots/
├── stickers/                    # optional, when KOnnotation stickers use Image mode
├── Author - Book Title.md
└── Author - Book Title.canvas   # optional, when Export Obsidian .canvas is enabled
```

</details>

<details>
<summary>Documentation index</summary>

- **[Getting Started](https://imanubdesigner.github.io/tomedown.koplugin/docs/quickstart/)** — Installation and first local export
- **[Menu & Settings](https://imanubdesigner.github.io/tomedown.koplugin/docs/settings/)** — All global and per-book preferences
- **[Keep My Notes](https://imanubdesigner.github.io/tomedown.koplugin/docs/keep-my-notes/)** — Opt-in merge behavior and `.bak` backups
- **[Formats & Output](https://imanubdesigner.github.io/tomedown.koplugin/docs/file-format/)** — Markdown/TXT layout, frontmatter, covers, and link IDs
- **[Highlight Styles & Frontmatter](https://imanubdesigner.github.io/tomedown.koplugin/docs/universal-highlights/)** — Highlight styles, comments, and custom YAML
- **[Templates, Folders & Index](https://imanubdesigner.github.io/tomedown.koplugin/docs/templates-and-folders/)** — Folder grouping, filename patterns, and top bar icon
- **[Reading Digest](https://imanubdesigner.github.io/tomedown.koplugin/docs/reading-digest/)** — Chronological daily journal across your library
- **[Obsidian Guide](https://imanubdesigner.github.io/tomedown.koplugin/docs/obsidian/)** & **[Sync Direction](https://imanubdesigner.github.io/tomedown.koplugin/docs/sync-direction/)** — Vault setup and two-way sync
- **[Cloud & Obsidian Tutorial](https://imanubdesigner.github.io/tomedown.koplugin/docs/tutorial/)** — Step-by-step WebDAV + Remotely Save walkthrough
- **[FAQ](https://imanubdesigner.github.io/tomedown.koplugin/docs/faq/)** — Common questions on formats, tags, stylus notes, and sync
- **[Changelog & Updates](https://imanubdesigner.github.io/tomedown.koplugin/changelog/)** — Release history and version notes

</details>

<details>
<summary>Running tests (for contributors)</summary>

Run the full test suite with LuaJIT (the runtime KOReader ships) and check Lua 5.1 syntax:

```bash
LUA=luajit ./tests/run.sh
```

</details>

## Support

- **Community:** [GitHub Discussions](https://github.com/imanubdesigner/tomedown.koplugin/discussions) · [Report an Issue](https://github.com/imanubdesigner/tomedown.koplugin/issues)
- **Support the project:** [Buy me a coffee on Ko-fi](https://ko-fi.com/imanubdesigner)

## Star History

<a href="https://www.star-history.com/#imanubdesigner/tomedown.koplugin&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=imanubdesigner/tomedown.koplugin&type=Date&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=imanubdesigner/tomedown.koplugin&type=Date" />
    <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=imanubdesigner/tomedown.koplugin&type=Date" />
  </picture>
</a>

## License

Copyright (C) 2026 Manuel B.  
Licensed under the **GNU Affero General Public License v3.0**. See [LICENSE](LICENSE) for details.
