# v1.5.0-beta.9 · 2026-11-29

### Choose your text selection menu

FingerTips 0.2.0 lets you keep the line of text above your finger while dragging and open KOReader’s full highlight menu as soon as you release. Actions from plugins such as KOAssistant are available there. Turn off **Use FingerTips menu** under **OrbitUI settings → Integrations → Reader panel & X-Ray** to try it. The compact menu with your six shortcuts is still the default.

### Home and series

- Long-press a Reading dashboard card to try a replacement in its actual slot. Choose **Keep** or **Undo** after seeing how it fits.
- Long-press a cover in the ongoing books fan and choose **Where was I?** to see saved details such as your chapter and most recent highlight. **Continue reading** reopens that book at your saved position.
- Open a numbered series box to see which volumes you have finished and open the next one. If a volume is missing, you can view details for the next available volume before deciding whether to skip ahead.
- Home now respects gestures assigned in KOReader’s file manager. The SimpleUI library banner can show a reading icon or the default percentage.

### Silverfish

The module library offers Silverfish 2.0.1 for new installations. Home supports companions from 2.0.0 and 2.0.1. Dock shortcuts for plugins that register their actions late are retained across restarts.

To update, open **OrbitUI → System & maintenance → Updates**, enable **Include preview releases**, check for updates and restart KOReader after installing.

# v1.5.0-beta.8 · 2026-11-28

### Continue a series from the last page or Home

Reaching the end of a book now marks it finished by default. The end dialog shows the cover and title of the next volume on your reader. If a volume is missing, the dialog tells you which one before offering the next available book.

On Home, the finished book leaves **Ongoing books**. **Next in series** shows the next local cover with a label such as **Read volume 5**. The book stays unread until you open it. The local annual reading goal counts the finished book once, including after a restart.

### Library and Manga

OrbitUI can reuse the saved order of an unchanged folder shelf after restarting KOReader. On a HiBreak with 2,556 Manga files and a previously populated cache, the median first visit after restart fell from 2.06 seconds to 0.85 seconds across three paired runs. Opening a book from a series found through search now preserves the selected volume and the original search when you go back.

### Hardcover and display settings

- Open **Settings → Integrations → Hardcover → Hardcover activity** to follow or stop a library-wide ratings update or edition-link scan and reopen the last report. You can keep using the reader while the job runs.
- Series names appear under series boxes by default. You can choose their position, and captions display colons from series metadata.
- Translator credits use **(övers.)** when KOReader is set to Swedish.
- After an OrbitUI update, the restart notice identifies the active OrbitUI version.

Beta 8 was tested across two KOReader launches on the Swedish Tolino Vision Color emulator. The HiBreak shelf timings are from the preceding private build.

# v1.5.0-beta.7 · 2026-11-27

### Faster Hardcover linking

If your books already contain a Hardcover edition ID, OrbitUI can now link up to 25 editions in one request. The same request retrieves the book details, including page counts, publication year and ratings.

In **Settings → Integrations → Hardcover**, choose **Auto-link all books → Auto-link editions** to link books that are still unlinked. To check the entire library, choose **Re-scan all books with edition IDs → Auto-link editions**. This also corrects links pointing to a different edition. Matching links are checked locally. If Hardcover leaves an edition out of a batch, OrbitUI retries it individually.

On a Tolino Vision Color emulator with simulated Hardcover replies, linking 25 EPUBs went from **50 requests and 66 seconds in beta 6** to **one request and 11 seconds with this release ZIP**. A repeat scan made zero requests. A separate 1,000-book test of the batch lookup took about 18 minutes and 40 requests. Checking those 1,000 links again took 37 seconds with zero requests. Times on a physical reader and the live service will vary.

# v1.5.0-beta.6 · 2026-11-27

### Check Hardcover links across your library

Open **OrbitUI settings → Integrations → Hardcover book information → Re-scan all books with edition IDs → Auto-link editions**. OrbitUI compares each book’s embedded Hardcover edition ID with its saved link, creates missing links and corrects links that point to the wrong edition. The report also counts books that already match and books without an edition ID. Previously this menu only checked unlinked books.

The regular auto-link action still starts with unlinked books. Its confirmation now explains that a first pass on a large library can take hours. An edition ID avoids a title search, but new links still need Hardcover lookups and book details.

### Bookshelf 6.6.1 and SimpleUI 3.1.1

- Page counting moves on if rendering one book stalls for five minutes. KOReader menu search also handles accented and other multibyte characters when a book preview is shortened.
- The finished-books list shows the author ahead of the dates and offers a button for book actions. Tabs have larger default labels and more vertical spacing. French, Polish and Simplified Chinese translations have been updated.

To install, enable **Include preview releases** in **OrbitUI → System & maintenance → Updates**, check for updates and restart KOReader after installation. For manual installation, download **orbitui.koplugin.zip**.

# v1.5.0-beta.5 · 2026-11-25

### Pick how your current books look on Home

Hold the ongoing-books card and choose **Ongoing book display**. **Cover fan** places your selected book in front. Swipe through the fan or tap a smaller cover to bring it forward. **Book in focus** pairs a large cover with the author, reading progress and time remaining. **Straight cover row** keeps several books side by side. If you use Silverfish, the footer can also show your pet’s reading days, books and generation.

Fresh installations start with Cover fan. If you already have OrbitUI and your Reading dashboard is off, a one-time invitation shows a screenshot before you choose whether to add it. Existing dashboard users keep their chosen layout.

### Dock, shelves and dashboard fixes

- Hold a dock shortcut to make its destination your startup view.
- Large Library and Manga shelves reuse sort orders and book details across visits and background index refreshes.
- Fixed a redraw error that could leave part of Home visible again beneath the dock after replacing a dashboard card. BookOrbit achievement medals now blend into the card in day and night modes.

The book displays and Silverfish footer were tested on a physical HiBreak. The invitation was tested in Swedish and English in KOReader on an emulated Tolino Vision Color, including a 600 × 800 screen.

To install, enable **Include preview releases** under **OrbitUI → System & maintenance → Updates**, check for updates and restart KOReader after installation. For manual installation, download **orbitui.koplugin.zip**.
