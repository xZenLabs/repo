<div align="center">

# Lantern

**A full-screen book, manga and comics store for KOReader on a jailbroken Kindle or a Kobo.**

<sub><a href="#features">Features</a> &nbsp;·&nbsp; <a href="#screenshots">Screenshots</a> &nbsp;·&nbsp; <a href="#install">Install</a> &nbsp;·&nbsp; <a href="#setup">Setup</a> &nbsp;·&nbsp; <a href="#faq">Questions</a></sub>

<br /><br />

<a href="https://github.com/drewk312/Lantern/releases/latest"><b>Download lantern.koplugin.zip</b></a>

<br /><br />

<img src="./screenshots/home.png" width="270" alt="Lantern home screen: Continue Reading and chart rails" />

<p><i>I wanted to find, read and download books on my e-reader without picking up a phone or a laptop. So I made Lantern.</i></p>

</div>

<a name="features"></a>
## Features

- **Charts and genres.** Top charts for fiction, nonfiction, manga, comics and graphic novels, plus genre shelves.
- **Series in order.** Series show in reading order, and box sets and companions stay out of the list.
- **Authors, newest first.** Search an author and see every book, with the newest at the top.
- **Search and download.** Find a book, pick a file and it lands in your library, ready to open.
- **Manga and comics.** Browse chapters and issues and download them like books.
- **TorBox.** Add your own TorBox key to use your TorBox account for downloads.
- **Your library.** See what you have, carry on where you left off, and go back with the Back button.
- **Next in series.** When you finish a book, the next one in the series shows on Home with a NEW tag.
- **Your own book server (optional).** Connect Calibre or any OPDS catalog to browse, search and download your own books.
- **One-tap updates.** Lantern checks for new releases and installs them for you. Every file is checked first, and a failed update changes nothing.

<a name="screenshots"></a>
## Screenshots

<p align="center">
<img src="./screenshots/home.png" width="19%" alt="Home" />
<img src="./screenshots/browse.png" width="19%" alt="Browse by genre" />
<img src="./screenshots/search.png" width="19%" alt="Search" />
<img src="./screenshots/results.png" width="19%" alt="Search results" />
<img src="./screenshots/library.png" width="19%" alt="Library" />
</p>

<a name="install"></a>
## Install

You need [KOReader](https://github.com/koreader/koreader) on a jailbroken Kindle or a Kobo.

1. Download `lantern.koplugin.zip` from the [latest release](https://github.com/drewk312/Lantern/releases/latest).
2. Unzip it. You get a folder called `lantern.koplugin`.
3. Plug in your e-reader and copy that folder into KOReader's plugins folder:
   - Kindle: `koreader/plugins/`
   - Kobo: `.adds/koreader/plugins/` (`.adds` is a hidden folder, so turn on hidden files to see it)
4. Restart KOReader.
5. Open the top menu and tap **Lantern**.

To update, open Lantern's settings and tap **Lantern** (the version row). If there's a newer release, tap **Install**, then restart KOReader. Your settings stay. You can also replace the `lantern.koplugin` folder by hand.

<a name="setup"></a>
## Setup

### Search server (built in)

Search works out of the box: Lantern 1.0.4 and later come with a search server built in. Nothing to set up.

This is the developer's personal server, shared for free. Please don't scrape it or hammer it with scripts. Anyone who abuses it loses access.

Running your own Lantern-compatible server? Put its address on one line in `server.txt` (Kindle: `extensions/lantern/`, Kobo: `.adds/lantern/`) and restart KOReader. Most people don't need this. Other apps' addresses, like Aidoku source lists, won't work there.

### Your book server (optional)

If you run Calibre's content server or another OPDS catalog, open Lantern's settings, tap **Your book server** and enter its address (for example `http://192.168.1.10:8080/opds`), plus a user name and password if it needs one. Its books then show in search and Browse. Your password is only sent to that server.

### TorBox (optional)

To download through your TorBox account, put your TorBox API key in a file called `torbox.key` in `extensions/lantern/` on Kindle or `.adds/lantern/` on Kobo, or add it in Lantern's settings. Keep this key private.

<a name="faq"></a>
## Questions

<details>
<summary><b>Is it free?</b></summary>
<br />
Yes. No ads, no tracking, nothing to unlock.
</details>

<details>
<summary><b>Does it work on other e-readers?</b></summary>
<br />
Lantern runs on KOReader on a jailbroken Kindle or a Kobo. It is tested most on Kindle; Kobo reports are welcome. Other KOReader devices should work but are untested.
</details>

<details>
<summary><b>Search says "no search server set" or "Error 405".</b></summary>
<br />
Update Lantern (Settings, tap the Lantern version row, Install), then restart KOReader. If you made a <code>server.txt</code>, delete it: it replaces the built-in server.
</details>

<details>
<summary><b>Where do I report a bug?</b></summary>
<br />
In <a href="https://github.com/drewk312/Lantern/issues">GitHub Issues</a>. Say which e-reader and KOReader version you use, what you did and what happened. Never paste your TorBox key or server address.
</details>

<details>
<summary><b>Is the source code available?</b></summary>
<br />
This repo is for releases. Only the plugin release is published here.
</details>

<br />

<div align="center">
<sub><a href="https://github.com/drewk312/Lantern/issues">Report a bug</a> &nbsp;·&nbsp; <a href="SECURITY.md">Check your download</a> &nbsp;·&nbsp; <a href="#lantern">Back to top</a></sub>
</div>

<br />

<sub>Lantern is an independent, non-commercial project. It isn't affiliated with or endorsed by Amazon, KOReader, TorBox, or any publisher or store; their names are only used to describe compatibility. Lantern doesn't host, store or sell books. You're responsible for how you use it and for following the laws and terms that apply to you. If you love an author, buy their books.<br /><br />
Lantern is provided as is, with no warranty. Copyright © drewk312. Official releases are only published on this repository's [Releases page](https://github.com/drewk312/Lantern/releases). Kindle is a trademark of Amazon.com, Inc. or its affiliates. Cover art in the screenshots belongs to its owners.</sub>
