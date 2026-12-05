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

# v1.5.0-beta.10 · 2026-11-30

Library and Manga can now give the dock’s space to the book details panel. Open **OrbitUI settings → Dock & interface → Edit dock** and turn off **Show dock in Bookshelf**. The dock is visible by default.

While it is hidden, open the Bookshelf **☰ Start menu → Show dock temporarily**. Tap a shortcut to use it, or tap anywhere outside the dock to return to the same shelf page. The regular pagination controls and your custom Start menu remain available.

To install this beta, enable **Include preview releases** under **OrbitUI → System & maintenance → Updates**, then check for updates and restart KOReader after installation.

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
