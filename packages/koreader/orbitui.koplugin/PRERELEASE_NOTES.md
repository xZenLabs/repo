# v1.6.0-beta.9 · 2026-12-12

Three new tools for readers who follow a series. All three are optional and work offline.

- **Series check** helps you spot gaps, duplicate volume numbers and inconsistent series names. Open **Libraries & shelves → your library → Series check**, or assign it to a quick action. If you use BookOrbit, you can also see which files have no local match.
- **New since last visit** shows new unread volumes in series you’ve started. Long-press a Reading dashboard card and choose **Replace module… → Home modules (SimpleUI) → New since last visit**. The first visit records your existing volumes. Later, tap a cover to open the series or tap the heading to see the full list.
- **Smart manga shelf** groups series by reading status. Go to **Libraries & shelves → your library → Add shelf → Smart manga shelf**. Long-press the shelf tab to switch between **Still to read**, **In progress**, **Next volume available**, **Paused series**, **Caught up** and **Not started**.

Reading one edition counts for that volume in both new views. You can still open every edition in the series box. Existing layouts and reading records stay as they are.

To update in KOReader, enable preview releases in OrbitUI’s update settings and check for updates. For a manual installation, download the attached `orbitui.koplugin.zip`.

# v1.6.0-beta.8 · 2026-12-12

- **Open a large Manga shelf sooner.** OrbitUI prioritizes the page you can see, reuses saved layouts after a restart and updates affected series when metadata changes. While Home is idle, it can prepare your last shelf in small batches when battery and memory allow.
- **Open BookOrbit from the dock.** When KOReader loads the BookOrbit plugin, OrbitUI offers to add its catalog as a shortcut. You can also add it later under **Dock & interface → Edit dock → Add shortcut**. Enable **Show dock in BookOrbit** if you want to keep the dock visible inside the catalog.
- **Give each shelf its own look.** Turn on **Untidy shelf** for leaning books and angled stacks. Library and Manga remember your choices separately. If you use MangaDex, you can now search it from any shelf.
- **Customize Home.** Add a Cover Stack, adjust the wallpaper overlay for better contrast and choose which highlight styles appear in the quote module.

This beta includes Bookshelf 6.9.0 and SimpleUI 3.2.0 with subsequent fixes. It also improves navigation after rotation, reduces flashing during background downloads and fixes Back navigation when a layout change moves a book to another page.

To update in KOReader, enable preview releases in OrbitUI’s update settings and check for updates. For a manual installation, download the attached `orbitui.koplugin.zip`.

# v1.6.0-beta.7 · 2026-12-10

- **Finish a book in BookOrbit and see it marked as finished in KOReader.** Under **Integrations → BookOrbit → Import reading status from BookOrbit…**, turn on **Automatic reading-status import** and **Include books without local reading status**. This includes linked books you have never opened in KOReader. Choose **Update reading status now** to bring earlier reads into your library. The import uses BookOrbit’s finish date when available and skips books marked Unread or Want to Read. It requires the BookOrbit server extension for reading status.
- **Give each Cover Deck its own shelf.** Add separate Cover Decks to Home or a custom screen, each with its own book source and settings.
- **More control over your library.** Exclude whole folders from reading history, hide shell scripts in the file browser, and see tags and filenames in the detailed list. On supported devices, the status bar can show frontlight warmth, and Quick Actions show whether Wi-Fi or SSH is on.

To update in KOReader, enable preview releases in OrbitUI’s update settings and check for updates. For a manual installation, download the attached `orbitui.koplugin.zip`.

# v1.6.0-beta.6 · 2026-12-06

- **Two new Reading dashboard cards.** Long-press a card and choose **Replace module** to add **Sync activity** or **A year ago**. Sync activity shows Hardcover background jobs and BookOrbit sync status. A year ago uses your local reading history to bring back a book you spent time with around this date last year.
- **Your BookOrbit annual goal.** Select BookOrbit as the source for the existing reading goal card. It remembers your last synced target and completed count offline, including after a restart. It uses local figures if there is no valid goal for the current account, server and year.
- **Pick up a series where you left off.** Open **Previously in this series** in the reader panel to revisit pins and highlights from the preceding volume. If you finished that volume and saved a KOAssistant summary, you can open it there too. You can also give highlight colors your own names in the text selection menu settings.
- **Find your BookOrbit files.** Open **Files on this device** in a book's BookOrbit details to open a local copy or download the selected file. Tap a BookOrbit shelf heading to browse that shelf in the catalog.
- **Bookshelf 6.8 and SimpleUI quick actions.** Series boxes now work at the top level of paged sources. The update also brings faded completed boxes, individual shelf poses, and the shared SimpleUI quick-action handling. Android's gallery now skips artwork in legacy Bookshelf cache folders.

To update in KOReader, enable preview releases in OrbitUI's update settings and check for updates. For a manual installation, download the attached `orbitui.koplugin.zip`.

# v1.6.0-beta.5 · 2026-12-05

## Reading statistics across devices

Choose **Statistics source → BookOrbit** in the Reading dashboard settings for **Reading streak**, **This week**, or **Reading today**. Each card defaults to KOReader and can be switched independently.

Open the BookOrbit dashboard to sync. OrbitUI can then show today's saved account statistics offline, including after a restart. If today's data is unavailable or you sign out, the card shows the device's figures and adds “KOReader” to its heading. **Pages today** uses the device’s page count because BookOrbit supplies daily reading time only. [Issue #7](https://github.com/komadorirobin/orbitui.koplugin/issues/7)

## Add shelves from other plugins

**Add shelf** now lists sources registered by installed Bookshelf plugins. With OrbitShelf installed and BookOrbit signed in, choose **Add shelf → BookOrbit** to open OrbitShelf’s list picker. You can keep separate shelves for Series and Queue, give each its own name, and change either list later in its shelf settings. [Issue #8](https://github.com/komadorirobin/orbitui.koplugin/issues/8)

To install the beta, enable **Include preview releases** in OrbitUI’s update settings or download the attached ZIP.
