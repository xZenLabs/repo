# v4.0.1 · 2026-12-14

# Physical Page Sync Pro v4.0.1

- **Much faster font & screen rotation updates:** Reuses the cached character-per-page map instead of rescanning the book, cutting recalculation time from ~25s down to a couple of seconds on slower devices and large EPUBs.
- **Fixed color theme swatches on color e-readers:** Color picker dots, iOS toggles, progress bars, and vector badges now render in true RGB pastel colors instead of grayscale.
- **Zero data loss on sleep, battery drain, or exiting KOReader:** In-progress partial physical page time is now saved per book (only on sleep or mid-page book exit, never on every turn) and seamlessly restored when reopening.
- **Continuous timer pause in all sub-modals:** Reading timer now stays paused while browsing Advanced Settings, Status Summary, Chapter Lengths, Live Preview, Reading Profiles, Book Map, and Bookmarks.
- **Font lock & performance polish:** Applying a Reading Profile with Lock enabled now updates the locked font size properly; cached theme palette and removed ~180 lines of unused code for snappier menus.

# v4.0 · 2026-12-13

hysical Page Sync Pro v4.0 is here — the full KOReader plugin evolution of the 2-physical-page-sync.lua user patch.

Highlights
Full KOReader Plugin (physicalpagesyncpro.koplugin): Dedicated bottom menu tab, modern card-based UI, and hardware-aware Soft Color Accents (with 6 pastel themes on color e-ink screens).
Online Page Count Lookup & Library Setup: Fetch printed page counts from Open Library / Google Books or enter them manually — either on book open or directly from the Library via long-press.
Live Page Preview & Chapter Lengths: Centered live preview (Page View, Chapters, Bookmarks, Notes) and a clean Chapter Lengths window with physical page counts and estimated reading times.
Live-Preview Reading Profiles: Save font face, size, line/word spacing, and margins on the Aa tab and preview them live before applying (works even with Layout Lock on).
Pause Statistics & Session Summary: Pause stat recording with a 1-minute resume prompt, plus an End-of-Session Summary card with a manual Close button.
Automatic Legacy Patch Migration: If you're upgrading from an older 2-physical-page-sync.lua patch, Pro automatically deactivates it (.lua.disabled) on first launch and offers a one-tap restart.
9 Languages (.po): EN, TR, DE, ES, FR, IT, NL, PL, PT.
Install

Copy the physicalpagesyncpro.koplugin folder into koreader/plugins/ and restart KOReader.

Prefer the lightweight stock-UI version? The Lite user patch (v3.10) is still included in this repository.

# v3.10 · 2026-12-11

<h2>v3.10 — Universal Layout Sync, New Tools &amp; Stability Fixes</h2>

<h3>What's New</h3>
<ul>
  <li><strong>Full Layout Auto-Sync &amp; Optional Full Layout Lock:</strong> Changing line spacing, page margins, font face, or columns now automatically updates the physical page ratio. An optional <strong>Full Layout Lock</strong> protects these settings alongside font size.</li>
  <li><strong>Status Summary &amp; Go to Physical Page:</strong> Added one-tap <strong>Status Summary</strong> (ratio, real reading speed in pages/hour, remaining time) and <strong>Go to Physical Page</strong> jump to both the bottom menu tab and the Statistics menu.</li>
  <li><strong>Chapter Lengths (Physical Pages):</strong> View each chapter's physical page count, page range, estimated reading time, and completion status, with tap-to-jump support.</li>
  <li><strong>Publisher Page-List &amp; Metadata Detection:</strong> Automatically detects and suggests publisher-embedded real page maps (<code>page-list</code>) or Calibre/EPUB metadata page counts during setup.</li>
  <li><strong>Shared Book Page Memory:</strong> Stores configured physical page counts in a portable catalog so re-imported books or books moved to another device are recognized automatically.</li>
  <li><strong>Universal Display / Cross-Device Adaptation:</strong> Automatically refreshes the screen ratio whenever a book is opened on a different screen size, resolution, or orientation.</li>
  <li><strong>Legacy Statistics Converter:</strong> Optional proportional conversion of previously recorded screen-based statistics to physical pages with zero reading time loss.</li>
  <li><strong>Optional Advanced Settings</strong> (<em>Statistics &rarr; Physical Page Sync &rarr; Advanced Settings</em>):
    <ul>
      <li><strong>Calibration / Page Offset</strong> <em>(off by default &mdash; align with print book front matter)</em></li>
      <li><strong>Daily Physical Page Goal</strong> <em>(off by default)</em></li>
      <li><strong>Page Edge Marker Toggle</strong> <em>(respects user preference)</em></li>
      <li><strong>Smart Setup Wizard</strong> <em>(global on/off + skip short books threshold)</em></li>
    </ul>
  </li>
  <li><strong>Gesture / QuickMenu Actions:</strong> Registered 4 Dispatcher actions (<em>Enter Page Count</em>, <em>Toggle Font Lock</em>, <em>Go to Physical Page</em>, <em>Status Summary</em>).</li>
  <li><strong>Complete 8-Language Pack:</strong> Updated <code>1-physical-page-sync-lang.lua</code> to 113/113 strings across <code>tr</code>, <code>es</code>, <code>fr</code>, <code>de</code>, <code>pt</code>, <code>it</code>, <code>pl</code>, and <code>nl</code>.</li>
</ul>

<h3>Bug Fixes</h3>
<ul>
  <li><strong>Page Browser Ribbon Alignment:</strong> Read-page bars on the bottom ribbon of the Page Browser now accurately map to screen pages and line up 1:1 with the Book Map.</li>
  <li><strong>Fixed-Layout Protection:</strong> Properly excludes all fixed-layout formats (<code>PDF</code>, <code>CBZ</code>, <code>CBR</code>, <code>DJVU</code>, <code>XPS</code>, images), not just PDF.</li>
  <li><strong>Scoped Language Pack:</strong> Isolated translations so the language pack no longer overrides KOReader's built-in UI strings.</li>
  <li><strong>SQLite Safety &amp; Instant Persistence:</strong> Immediately saves physical page counts to <code>statistics.sqlite3</code>, adds transaction <code>ROLLBACK</code> &amp; safe connection cleanup, and prevents <code>total_read_pages</code> overflow.</li>
  <li><strong>Multi-Screen Duration &amp; Sleep Accuracy:</strong> Consistent per-physical-page duration cap across multi-screen pages and fixed short-read sleep/close edge cases.</li>
  <li><strong>Wizard &amp; Book Map Fixes:</strong> Fixed onboarding popup race condition when closing a book quickly, fixed Book Map navigation on EPUBs with Roman numeral front matter, and aligned locked font drift across devices.</li>
</ul>

# v3.0 · 2026-12-07

Changelog v3.0

• Quick settings tab in the bottom menu: Gathered 4 core settings (Active, Lock Font Size, Enter Page Count, Reset Settings) in one place under an open book icon.
• First-launch setup wizard: Prompts a step-by-step setup when opening a new book; optionally lets you choose the font size first before moving to the page count screen.
• Automatic ratio recalculation (font size & orientation): Automatically recalculates the new ratio when the font size is changed or the device is rotated (landscape ↔ portrait); rotating the screen preserves the font size lock.
• Non-dismissible waiting dialog: The dialog cannot be closed and page turning is blocked until the process finishes to ensure the calculation runs smoothly.
• New 8-language pack (1-physical-page-sync-lang.lua): Added full translation support for 8 languages,  
• Statistics & sync fixes: Resolved issues with statistics not counting after font size changes, loss of reading time during ratio recalculation, discrepancies in remaining chapter pages/estimated time, Kindle compatibility, and PDF protection.

# v2.0 · 2026-10-31

MAJOR ARCHITECTURAL CHANGE: Starting with this release, the project has been completely decoupled from modifying KOReader's builtin statistics plugin files. It is now a standalone, update-proof KOReader User Patch that dynamically hooks into memory without touching any core files.

What's New?
Plugin to User Patch Migration: No longer overwrites statistics.koplugin files. Installs cleanly into patches/ and injects via runtime hooks (userpatch, PluginLoader, ReaderUI), surviving all KOReader updates.
Instant 0-Second Startup (Smart CPP Cache): Replaced repetitive binary search calculations on book open with smart CPP caching, eliminating the 5–10 second startup freeze.
Font Size Lock & Protection Engine: Prevents accidental font size alterations while physical page sync is active by hooking ReaderFont and configuration dialogs.
Book Map Widget Synchronization: Fully maps Book Map tick marks 1:1 to physical pages; chapters (TOC), bookmarks, and reading pointers scale accurately, with seamless tap-to-screen navigation.
Completed Books & Sleep Timer Fixes: Fixed stats freezing on books previously marked complete and resolved ghost time increments after device sleep/resume cycles.
