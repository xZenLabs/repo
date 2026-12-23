# Nimbus

[![liberapay](https://img.shields.io/liberapay/patrons/ultimatejimmy.svg?logo=liberapay)](https://liberapay.com/ultimatejimmy)
[!["Buy Me A Coffee"](https://img.shields.io/badge/-buy_me_a%C2%A0coffee-gray?logo=buy-me-a-coffee)](https://www.buymeacoffee.com/ultimatejimmy)
[![ko-fi](https://shields.io/badge/kofi-Support-ff5f5f?logo=ko-fi&style=flat)](https://ko-fi.com/G0J627UAY9)

**Zero-self-hosting, cloud-native ebook library, reading sync, highlights, and reading statistics across KOReader, Calibre, and the Web.**

Nimbus uses your own cloud storage (**Google Drive**, **OneDrive**, **Dropbox**, or **WebDAV**) as the single source of truth — no VPS, no self-hosted database, and no third-party file servers.

## Library Organization

Browse your library in folders, select several items at once and move them, from both the Web App and KOReader. See the [Web App](https://github.com/ultimatejimmy/nimbus/wiki/Web-App) and [KOReader Plugin](https://github.com/ultimatejimmy/nimbus/wiki/KOReader-Plugin) guides.

## Screenshots

### Web App (PWA)

![Nimbus Web App — Home](docs/screenshots/web-home.png)

![Nimbus Web App — Cloud Library](docs/screenshots/web-library-dark.png)

| Built-in EPUB/PDF Reader | Highlights & Obsidian Export |
| :---: | :---: |
| ![Nimbus Web Reader](docs/screenshots/web-reader.png) | ![Nimbus Highlights & Notes](docs/screenshots/web-highlights.png) |

| Reading Statistics Dashboard | Settings & Connected Devices |
| :---: | :---: |
| ![Nimbus Reading Statistics](docs/screenshots/web-stats.png) | ![Nimbus Settings](docs/screenshots/web-settings.png) |

### KOReader Plugin (`nimbus.koplugin`)

| Cloud Library & Home Screen | Book Details & Actions | Nimbus Settings |
| :---: | :---: | :---: |
| <img src="docs/screenshots/koreader-library-grid.png" alt="KOReader Cloud Library" width="260" /> | <img src="docs/screenshots/koreader-book-card.png" alt="KOReader Book Details" width="260" /> | <img src="docs/screenshots/koreader-settings.png" alt="KOReader Settings" width="260" /> |

| Folder Menu | Selection | Cut, Copy & Paste |
| :---: | :---: | :---: |
| <img src="docs/screenshots/koreader-folder-menu.png" alt="KOReader Folder Menu" width="260" /> | <img src="docs/screenshots/koreader-selection.png" alt="KOReader Selection Mode" width="260" /> | <img src="docs/screenshots/koreader-paste.png" alt="KOReader Paste Bar" width="260" /> |

### Calibre Companion Plugin (`NimbusCalibre`)

[Download the latest Calibre plugin](https://github.com/ultimatejimmy/nimbus/releases?q=calibre+prerelease%3Afalse&expanded=true) · [Installation instructions](https://github.com/ultimatejimmy/nimbus/wiki/Calibre-Plugin#installation)

| Multi-Account & Custom Columns | Shared Login & Folder Templates |
| :---: | :---: |
| ![Calibre Nimbus Configuration](docs/screenshots/calibre-config.png) | ![Calibre Edit Account](docs/screenshots/calibre-account.png) |

## Monorepo Structure

- [`spec/`](spec/SCHEMA.md) — Shared Cloud Storage Layout, JSON Schemas (v1), `partial_md5` hashing spec, and cross-language golden merge fixtures.
- `koreader/nimbus.koplugin/` — Standalone KOReader plugin (cross-device reading sync, highlights/notes, `statistics.sqlite3` sync, Cloud Library browser).
- `calibre/` — Calibre Companion Plugin (`NimbusCalibre.zip`) with Direct Cloud API push/pull to custom columns.
- `web/` — Serverless React + TypeScript + Tailwind PWA (`foliate-js` + `pdf.js` + IndexedDB offline cache). Live at **[ultimatejimmy.github.io/nimbus](https://ultimatejimmy.github.io/nimbus/)**.

## Web App

Open the hosted PWA directly in your browser (desktop or mobile, no installation required):
- **[https://ultimatejimmy.github.io/nimbus/](https://ultimatejimmy.github.io/nimbus/)**

## Supported Cloud Providers (100% Parity)

- **Google Drive** (via `drive.file` OAuth scope)
- **Microsoft OneDrive** (via Microsoft Graph)
- **Dropbox** (via Dropbox API v2)
- **WebDAV** (Nextcloud, Synology, Koofr, etc.)

## Privacy & Security

- **No Nimbus Library Server**: Nimbus has no library backend or analytics server. KOReader, Calibre, and the Web App transfer your books and reading data directly with your chosen cloud provider.
- **Sign-In Relay**: Google Drive and Dropbox use a small relay (`backup.ultimatejimmy.workers.dev`) only to sign you in and renew that sign-in. For Google Drive it stores nothing. For Dropbox it holds your tokens for up to five minutes at sign-in until Nimbus collects them, then deletes them. Your books and reading data never pass through it. OneDrive and WebDAV do not use it.
- **Local Credentials**: Your OAuth tokens and WebDAV credentials are saved on your device (KOReader `settings/nimbus/`, Calibre plugin config, or browser `localStorage` in the Web App) and are never written to your cloud sync folder.
- **Minimal Permissions**: Google Drive uses the least-privilege `drive.file` scope, so Nimbus can only access the `/Nimbus` folder and files it creates or opens.

## Documentation

Full user guides and sync architecture docs are available in the **[Nimbus Wiki](https://github.com/ultimatejimmy/nimbus/wiki)**:

- [Quick Start](https://github.com/ultimatejimmy/nimbus/wiki/Quick-Start) & [Cloud Providers](https://github.com/ultimatejimmy/nimbus/wiki/Cloud-Providers)
- Client Guides: [KOReader Plugin](https://github.com/ultimatejimmy/nimbus/wiki/KOReader-Plugin) · [Calibre Plugin](https://github.com/ultimatejimmy/nimbus/wiki/Calibre-Plugin) · [Web App (PWA)](https://github.com/ultimatejimmy/nimbus/wiki/Web-App)
- [How Sync Works](https://github.com/ultimatejimmy/nimbus/wiki/How-Sync-Works) & [FAQ / Troubleshooting](https://github.com/ultimatejimmy/nimbus/wiki/FAQ-and-Troubleshooting)

## Support me

I do this work for free, but if you want, you can support me via [liberapay](https://liberapay.com/ultimatejimmy), [Ko-fi](https://ko-fi.com/G0J627UAY9) or [Buy me a coffee](https://www.buymeacoffee.com/ultimatejimmy).
