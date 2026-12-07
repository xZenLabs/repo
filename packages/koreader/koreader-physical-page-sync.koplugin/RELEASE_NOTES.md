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

# v1.30 · 2026-07-09

**API and Limits: Switched to Open Library due to Google Books API restrictions, and HTTP errors when fetching page counts have been fixed.

**Book Map Layout: Fixed the issue where the Book Map would get cropped at the end when the physical page count (e.g., 384) differed from the native document page count (e.g., 564). The map now opens smoothly in its original dimensions without breaking the layout. Please note that due to current restrictions, page ticks may occasionally appear blank. This issue will be addressed in future updates.

**Progress Arrow: The progress arrow (▲) now points to your current page with pinpoint accuracy.

**Database Stability: The core infrastructure that accurately saves reading time and pages to the KOReader statistics database was preserved and fully secured while making these improvements.

**Fixed the page count glitch on the book status screen upon finishing a book

# v1.20 · 2026-07-07

Added / Improved
Enhanced Ratio Accuracy (1.00+ and <1.00): Significantly improved the mathematical accuracy of statistical calculations and ratios. Data points and rates falling both below and above the 1.00 threshold are now calculated and displayed with precise accuracy.

# koreader-plugin · 2026-07-02

Changelog: Physical Page Sync v1.11
🐛 Bug Fixes
Removed Fractional Ratio Floor: Fixed an issue where the calculated ratio would get stuck at 1.00 in edge cases where the number of rendered screens is lower than the actual publisher page count (e.g., in very short books or when using very small fonts).
📝 Example (Problem & Solution)
NOTE

Imagine reading a book that is rendered on 355 screens on your device, while the official publisher edition has 412 physical pages.

Before: The system would calculate the ratio as 355 / 412 = 0.86, but due to a safety restriction, it would artificially force the UI to display "Ratio: 1.00".
After: The restriction has been completely removed. The system now accurately calculates and displays the exact mathematical ratio as "Ratio: 0.86 taps per page".
