# v3.8.11 · 2026-12-13

### 1. Home and Title Bar
* **Shared layout (6 Home modes):** Removed the leading book icon, shifted the ReadQuest/layout label left; placed the LV/rank card at the far right with **Settings** and **Theme** right beside it.
* **Clock, date & battery:** Enlarged clock to 24pt, moved date below time, added a vertical divider after ReadQuest, and moved the group closer to the identity without overlap. Kept battery icon/percentage slots (showing `--%` if unavailable).
* **Immersive & Classic:** Added white-outlined Settings/Theme pills in immersive Home mode; removed the duplicate Theme button from the Classic toolbar.
* **Swipe hint & navigation:** Enlarged the down-chevron/notch hint below the title bar for Quick Controls (swipe gesture unchanged). Moved Settings to the title bar and filtered out legacy Settings/gear shortcuts from Home navigation (including saved entries).

### 2. Gallery, Book Covers & Tree Home
* **Gallery:** When titles/authors are hidden, reduced outer margins and inter-cover gaps to ~1dp so covers fill most of each cell while keeping aspect ratio and spine styling. Kept the 4×3 grid (12 covers/page) and reserved space when metadata is visible.
* **Icon buttons:** Removed backgrounds and borders on icon-only Home/toolbar/navigation buttons while preserving hit targets and disabled states.
* **Tree Home:** Enlarged small shelf covers by ~30%, then ~10% more over that adjusted size, with shelf-width and vertical-clearance caps to prevent overflow or overlap.

### 3. Book Collection, Pinned Tags & Selected Book Panel
* **Pinned Tags & Genres:** Raised the pin limit from 4 to 5 across selection, normalization, save/load, and sidebar rendering. Compacted filter rows and adjusted the Selected Book panel when all 5 show in the portrait sidebar.
* **Action dock & covers:** Reworked the 5-button dock (*Open, Like, TBR, Edit, Hide*) so it never overlaps cover, progress, or metadata. When titles/authors are hidden, removed the fixed cover-width cap and sized covers to the available cell without overflow into adjacent cells.
* **Info panel:** Removed the redundant bottom horizontal rule in the Selected Book panel.

### 4. Shortcuts & Quick Controls
* **Home shortcuts:** Increased visible Home navigation shortcuts from 3 to 4, then up to 5; extra items remain accessible via the expanded shortcut-management entry.
* **Built-in Sleep shortcut:** Added **Sleep** under *Home & Navigation* using KOReader's `UIManager:suspend()`, preventing duplicates and keeping Home on the stack to resume after wake.
* **Quick Controls:** Swipe-down gesture is unchanged; the arrow is purely a visual hint.

### 5. Weekly Challenge Recap & Popups
* **Weekly recap:** Replaced multi-page weekly challenge reports with a single card/page keeping pages read, reading time, active days, book count, up to 5 objective progress bars, and rewards; removed Previous/Next buttons and kept close.
* **Popup height:** Capped max height at 70% of the screen **only** for the weekly recap popup; all other popups keep their existing sizing and layout.

# v3.8.2 · 2026-12-09

- Home repaint fix after popup dismissal, while keeping toast and cover feedback regional.
- Automatic offline update checks no longer trigger KOReader's Wi-Fi enable prompt; manual checks remain user-initiated.
- Startup optimization using the saved library cache, deferred post-paint directory fingerprint and timing diagnostics.
- Top 5 genres in weekly/monthly/yearly Reading Summary and Reading Calendar.
- Annual Highlights Recap for January 1 through December 25 inclusive.
- Refined Reading Summary/Calendar layout, with up to four completed-book cards per page.

# v3.8.1 · 2026-12-08

ReadQuest 3.8.1 — Focus Reading layout refinement
This update continues the existing 3.8.1 build, preserving its previous changes while refining Focus Reading sizing, proportions and book information.
Layout and sizing
Hide the legacy floating status strip at the very top of Focus Reading, preventing a duplicate time/battery/Palette row from overlapping the new header.
Keep one dedicated status row below the clock, as in the design: FOCUS READING label, battery percentage and Palette control.
Reduce the large clock and fit its font to the available width so both hours and minutes remain visible.
Reduce the solar date, lunar date and Can Chi year labels so the full text fits.
Reduce the FOCUS READING status label size.
Split the body into a 70/30 layout: 70% of the width for the book cover and 30% for the progress/statistics column.
Reduce the progress ring, statistics heading, labels and values to fit the narrower right column.
Add the book title and author below the cover. The title is limited to two lines and long titles end with an ellipsis.
Next-book selection
When the current title is completed, Focus Reading advances to the unfinished title read most recently.
If no unfinished title remains, it selects the newest-added unread title.
Below the current book's progress ring, it previews the next title and its progress percentage.
Selection uses the complete library within the configured Home folder, independent of transient tabs or filters.

# v3.8.0 · 2026-12-08

This update continues the 3.8.0 branch built from the user-supplied 3.7.5 package. The version remains 3.8.0.
1. LV rank card
Retains the round medal on the left.
Places the star count inside the medal (for example, 1★) instead of beside the rank title.
Removes the star count from the title line.
Enlarges the title and uses a bold face, with width-aware font sizing to prioritize showing the complete localized rank name.
Uses the shared card across Home layouts that display the LV badge.
2. Home navigation
Removes the dedicated Home shortcut to “Achievements & reading history”.
Shows up to three plugin shortcuts directly (previously two); “More” appears only when additional shortcuts remain.
The rank/achievement screen remains accessible from the LV card.
3. User-created Reading Calendar reminders
Users can add and delete named events.
Supports Gregorian dates and the Vietnamese lunar calendar.
Each event can notify once or repeat annually.
Annual lunar dates are recalculated for each lunar year; append * to the entered date to select a leap month.
User-created events are marked in the calendar and their names appear when the date is selected.
ReadQuest displays a popup one day before the event. If that reminder was missed while KOReader was unavailable, it falls back to showing the popup on the event day when KOReader is running again.
Events are stored separately in ReadQuest data, with a limit of 100. Lunar conversion is offline and reuses the existing Vietnamese calendar module.
4. Compatibility and data safety
readquest_updater.lua is byte-for-byte unchanged from the preceding 3.8.0 package.
Reading-page/time accounting, EXP, levels, achievements, Reader Passport, reading history, book-opening paths and KOReader data handling are not intentionally changed.
_meta.lua and Core.VERSION remain 3.8.0.
Runtime limitation
Reminder popups are checked while KOReader is running and when it resumes from suspend. The plugin cannot wake a fully terminated KOReader process to deliver a native operating-system notification.

# v3.7.5 · 2026-12-07

## 🇬🇧 ENGLISH ### ReadQuest v3.7.5 Please download the replacement folder.
> ⚠️ **Important:** This version is **not compatible with v3.6.39**. If you are updating, go to **Settings > Advanced > Backup** (`Cài đặt > Nâng cao > Sao lưu`). Then delete the entire old `readquest.koplugin` folder, download **v3.7.5** from GitHub, extract the `readquest.koplugin` plugin folder, place the entire folder into your KOReader plugins directory (`koreader/plugins/readquest.koplugin`), and return to **Backup** (`Sao lưu`) to restore your data from **v3.6.39 or earlier**.

#### ✨ What's New (v3.7.0 – v3.7.5)
* **Lunar Calendar:** Added built-in lunar calendar support.
* **Non-Book Junk File Filtering:** Filters out non-book / junk files.
* **Faster Book Opening:** Improved loading speed when opening books.
* **2 New Themes:** Added two new themes.
* **Font Selection Tab:** Added a tab to select and customize fonts.
* **Bottom Menu Page Browsing:** Added page browsing directly in the bottom menu.
* **Left-Edge Book Adjustment Bar Refresh:** Refreshes the left-edge book adjustment bar on swipe.

#### 🔄 Update Steps
1. Open ReadQuest and go to **Settings > Advanced > Backup** (`Cài đặt > Nâng cao > Sao lưu`).
2. Close KOReader and delete the entire existing `readquest.koplugin` folder.
3. Download **v3.7.5** from [mrHizen/readquest.koplugin](https://github.com/mrHizen/readquest.koplugin) and extract the `readquest.koplugin` folder.
4. Move the entire `readquest.koplugin` folder into your KOReader plugins folder (`koreader/plugins/readquest.koplugin`).
5. Restart KOReader, open ReadQuest, and go back to **Backup** (`Sao lưu`) to restore your data from **v3.6.39 or earlier**.

---

## 🇻🇳 TIẾNG VIỆT ### ReadQuest v3.7.5
> ⚠️ **Lưu ý quan trọng:** Phiên bản này **không tương thích với v3.6.39**. Nếu bạn cập nhật, hãy vào **Cài đặt > Nâng cao > Sao lưu**. Sau đó xóa toàn bộ thư mục `readquest.koplugin` cũ, tải lại bản **3.7.5** trên GitHub, giải nén lấy thư mục plugin `readquest.koplugin`, đưa toàn bộ thư mục vào thư mục cài plugin KOReader (`koreader/plugins/readquest.koplugin`), rồi vào lại **Sao lưu** để khôi phục dữ liệu từ bản **3.6.39 trở về trước** của bạn.

#### ✨ Tính năng tổng hợp (v3.7.0 – v3.7.5)
* **Lịch âm:** Thêm hỗ trợ xem lịch âm.
* **Lọc file rác không phải sách:** Lọc bỏ các file rác không phải sách.
* **Tăng tốc độ mở sách:** Cải thiện tốc độ mở sách nhanh hơn.
* **Thêm 2 giao diện:** Bổ sung 2 giao diện mới.
* **Tab chọn font:** Thêm tab chọn và tùy chỉnh font chữ.
* **Duyệt trang tại bottom menu:** Hỗ trợ duyệt trang ngay ở bottom menu.
* **Làm mới thanh chỉnh sách ở cạnh trái khi vuốt:** Làm mới thanh chỉnh sách ở cạnh trái khi thao tác vuốt.

#### 🔄 Các bước cập nhật
1. Vào **Cài đặt > Nâng cao > Sao lưu** trong ReadQuest.
2. Thoát KOReader và xóa toàn bộ thư mục `readquest.koplugin` cũ.
3. Tải bản **3.7.5** tại [mrHizen/readquest.koplugin](https://github.com/mrHizen/readquest.koplugin) và giải nén lấy thư mục `readquest.koplugin`.
4. Đưa toàn bộ thư mục `readquest.koplugin` vào thư mục plugin KOReader (`koreader/plugins/readquest.koplugin`).
5. Mở lại KOReader, vào ReadQuest và chọn **Sao lưu** để khôi phục dữ liệu từ bản **3.6.39 trở về trước**.
