# v1.6.0-beta.5 · 2026-12-05

## Reading statistics across devices

Choose **Statistics source → BookOrbit** in the Reading dashboard settings for **Reading streak**, **This week**, or **Reading today**. Each card defaults to KOReader and can be switched independently.

Open the BookOrbit dashboard to sync. OrbitUI can then show today's saved account statistics offline, including after a restart. If today's data is unavailable or you sign out, the card shows the device's figures and adds “KOReader” to its heading. **Pages today** uses the device’s page count because BookOrbit supplies daily reading time only. [Issue #7](https://github.com/komadorirobin/orbitui.koplugin/issues/7)

## Add shelves from other plugins

**Add shelf** now lists sources registered by installed Bookshelf plugins. With OrbitShelf installed and BookOrbit signed in, choose **Add shelf → BookOrbit** to open OrbitShelf’s list picker. You can keep separate shelves for Series and Queue, give each its own name, and change either list later in its shelf settings. [Issue #8](https://github.com/komadorirobin/orbitui.koplugin/issues/8)

To install the beta, enable **Include preview releases** in OrbitUI’s update settings or download the attached ZIP.

# v1.6.0-beta.4 · 2026-12-05

## Hardcover follows your KOReader language

The Hardcover settings menu and its API key and refresh dialogs now use English when KOReader is set to English. Swedish readers get the Swedish labels from the translation catalogue.

Both the full goal card and the compact row also use the selected language for book and page counts, dates, and progress messages. The Reading dashboard translates the default annual goal title and preserves any name you chose in Hardcover.

Thanks to @alxhslm for tracking this down in [issue #6](https://github.com/komadorirobin/orbitui.koplugin/issues/6). The settings and both layouts were tested in English and Swedish on a Tolino Vision Color emulator.

To install, enable **Include preview releases** in OrbitUI’s update settings or download the attached ZIP.

# v1.6.0-beta.3 · 2026-12-05

## Bookshelf crash fix

Bookshelf could crash while opening or paging through a shelf when a book in the **Kanzenban / large format** binding faced forward and its cover dimensions were missing. OrbitUI now uses the shelf’s default cover proportions until it knows the dimensions. Your existing binding choices are preserved.

Thanks to @gabor-ghoul for the crash log in [issue #5](https://github.com/komadorirobin/orbitui.koplugin/issues/5). It helped reproduce the failure on the same Android KOReader nightly. The separately reported Android “isn’t responding” prompt is still under investigation.

## Shelves and reading stats

- **Bookshelf 6.7.0** adds optional MangaDex shelves and CBZ chapter downloads, right-to-left manga covers, and per-series box styles and colours. Explicit shelf and series binding choices take priority.
- Books copied over USB now appear in Bookshelf without manual reindexing. A new e-ink refresh option helps clear lingering images.
- SimpleUI’s statistics views now use a shared reading ledger. Long-press the frontlight controls in Quick Settings to jump to minimum or maximum brightness.

To install, enable **Include preview releases** in OrbitUI’s update settings or download the attached ZIP. The stable channel offers 1.5.0.

# v1.6.0-beta.2 · 2026-12-03

## Reading dashboard

The cover fan brings the book title and italic author closer to the covers. A little more space separates them from reading progress and the **Read on** button. Longer titles can use two lines while keeping the button and Silverfish footer in view.

## Library navigation

**Go to Library** and **Toggle Homescreen / Library** now leave the built-in library in front when invoked by a gesture or custom quick action. Returning Home reuses the parked Home screen. Thanks to the [SimpleUI contributors](https://github.com/doctorhetfield-cmd/simpleui.koplugin/pull/693) for the navigation fixes.

To install this preview, select the beta update channel in OrbitUI or download the attached ZIP. The stable channel offers 1.5.0.

# v1.6.0-beta.1 · 2026-12-02

## Home wallpaper text

Choose **Light text**, **Dark text**, or **Automatic** in Home's wallpaper settings. The choice now applies to labels such as Quick Actions and Cover Deck captions, and takes effect while Home is open. Automatic checks the wallpaper behind each label, so the two sides of a light-and-dark picture can use different text colors. Thanks for [reporting this](https://github.com/komadorirobin/orbitui.koplugin/issues/3)!

## Home and Bookshelf

- Home can refresh individual modules and reuse reading statistics when returning from a book. Library views also reuse more folder and metadata work.
- Bookshelf 6.6.2 restores the shelf when opened from a quick action, improves series-box reopening, and handles long shelf headings and manga volume titles more gracefully.
- Bookshelf reading-time and page totals follow KOReader's statistics, including books whose page counts have changed.

This is a preview release. Select the beta update channel in OrbitUI or download the attached ZIP. The stable channel continues to offer 1.5.0.
