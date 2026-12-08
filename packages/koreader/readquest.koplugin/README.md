<p align="center">
<a href="README.md"><strong>🇬🇧 ENGLISH</strong></a> &nbsp;|&nbsp; <a href="README.vi.md">🇻🇳 TIẾNG VIỆT</a> &nbsp;|&nbsp; <a href="README.zh-CN.md">🇨🇳 简体中文</a> &nbsp;|&nbsp; <a href="README.ko.md">🇰🇷 한국어</a> &nbsp;|&nbsp; <a href="README.ja.md">🇯🇵 日本語</a>
</p>

# ReadQuest UX — Library, Reading Tracker, and Reader Passport for KOReader

ReadQuest 3.5.xx is a major redesign of the classic ReadQuest experience. It moves away from the original RPG-style loop and puts your real library and reading history at the center: browse and organize books, track reading sessions, build a To Be Read (TBR) queue, create reading plans, take part in weekly reading challenges, and review long-term progress.

<p align="center">
  <img width="1200" height="896" alt="ReadQuest UX" src="https://github.com/user-attachments/assets/7e63a154-6b7c-43a7-a5bb-5c3f45202525" />
</p>

[![Support via PayPal](https://img.shields.io/badge/Donate-PayPal-00457C?style=for-the-badge&logo=paypal&logoColor=white)](https://www.paypal.com/paypalme/sinhsoi)
[![Latest Release](https://img.shields.io/github/v/release/mrHizen/readquest.koplugin?display_name=tag)](https://github.com/mrHizen/readquest.koplugin/releases)

> **Platform:** KOReader  
> **Interface:** ReadQuest UX, with configurable KOReader integration  
> **License:** GNU GPL v3.0 — see [`LICENSE`](LICENSE)

**Repository:** https://github.com/mrHizen/readquest.koplugin

---

## Contents

- [ReadQuest 3.5.xx overview](#highlights)
- [Screenshot guide — v3.5.66](#screenshots-and-user-guide--v3566)
- [Getting started](#getting-started)
- [Book Collection](#book-collection--library-management)
- [Reading and notifications](#reading-and-notifications)
- [Reader profile and progress](#reader--profile-and-progress)
- [Goals and challenges](#goals-and-challenges)
- [Settings and backups](#settings-and-backups)
- [Features](#features)
- [Installation](#installation)
- [Updating from an earlier version](#updating-from-an-earlier-version)
- [Data storage and privacy](#data-storage-and-privacy)
- [Troubleshooting](#troubleshooting)
- [Archived v3.4.0 RPG documentation](#archived-edition-readquest-v340--rpg-game-rank)

---
## What's New in v3.6.5 (Compared to v3.5.73)

ReadQuest **v3.6.5** refines the ReadQuest UX experience with a new Coverflow library layout, deeper customization for Quick Controls, Home & Navigation shortcuts, and tracked file formats, an upgraded Reader Profile with a 30-day reading enthusiasm gauge, and a unified Weekly Reading Goal dashboard.

| Area | v3.5.73 | v3.6.5 |
|---|---|---|
| **Library View Modes** | Grid and List views | Adds **Coverflow / Carousel view** with a bottom thumbnail strip and quick open button |
| **Top Status Header** | Basic title bar | Displays live clock, date, battery level, a **Quick Controls** shortcut, and a clickable **Rank Badge** |
| **Library Sidebar** | Tags, Authors, Series, Status, Collections | Adds **Home folder...** shortcut for direct root-folder browsing |
| **Reader Profile** | Rank, Top 5 books, Quick Stats | Adds a **30-Day Reading Enthusiasm gauge** (0–100 scale from *Low motivation* to *Passionate*) |
| **Book Details** | Book info and basic actions | Adds explicit **KOReader reading status** toggles (*Currently Reading*, *On hold*, *Finished*, *Reset*) alongside *Like*, *TBR*, *Read again*, *Collections*, *Hide*, and *Delete file* |
| **Weekly Reading Goal** | Simple weekly page counter | Expanded with 4 structured weekly reading objective cards (*Pages of Perseverance*, *Steady Scholar*, *Library Explorer*, *Daily Discipline*) |
| **Statistics Data Sources** | Fixed/automatic format filtering | Granular toggle across **55 KOReader-supported file formats** (*E-books*; *PDF, fixed-layout & comics*, etc.) |
| **Quick Controls & Navigation** | Fixed system toggles & basic shortcuts | Add **+ Plugin** actions in Quick Controls, add **+ Add KOReader plugin shortcut** in Home & Navigation, rename/re-icon shortcuts, and toggle labels |

---

## Screenshots and user guide — v3.6.5

> **Screenshot guide:** The interface images below were captured with ReadQuest **v3.6.5** on KOReader. Layouts and menu labels may change in later versions.

### Book Collection, Reader Profile & Book Details

<table>
<tr>
<td width="50%" valign="top">
  <p align="center"><img width="1072" height="1448" alt="ReadQuest_2026-12-02_143005" src="https://github.com/user-attachments/assets/5d9a5ab9-3c4e-42a1-a304-d330b9794f54" /></p>
  <p><strong>01 — Coverflow View with Sidebar & Selected Book Panel</strong></p>
  <p>Alongside Grid and List layouts, <strong>Book Collection</strong> introduces a <strong>Coverflow / Carousel</strong> view. The top header shows the live clock, date, battery level, a <strong>Quick Controls</strong> button, and your clickable <strong>Rank Badge</strong> (<code>LV 2 · Apprentice reader</code>). The left sidebar includes a <strong>Home folder</strong> shortcut, while the lower-left panel displays the selected book and its actions (<strong>Open, Like, TBR, Edit, Hide</strong>).</p>
</td>
<td width="50%" valign="top">
  <p align="center"><img width="1072" height="1448" alt="ReadQuest_2026-12-02_143011" src="https://github.com/user-attachments/assets/18d5d33b-6e3b-4578-8505-3735def0d4ea" /></p>
  <p><strong>02 — Expanded Coverflow View</strong></p>
  <p>Collapse the sidebar to expand the Coverflow showcase across the screen. Browse large covers with the side arrows or the bottom thumbnail strip, check progress badges and position counters (<code>1/111</code>), and launch books directly with the <strong>OPEN</strong> button.</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <p align="center"><img width="1072" height="1448" alt="ReadQuest_2026-12-02_143020" src="https://github.com/user-attachments/assets/4c4507ff-a1a2-43fb-98bf-4da2d0d16eee" /></p>
  <p><strong>03 — Reader Profile & Reading Enthusiasm Gauge</strong></p>
  <p>Open <strong>Reader Profile</strong> to review your current rank and progress toward the next rank (<code>Rank 2 · Apprentice reader</code>, <code>9 / 15 books</code>), levels passed, books completed, reading hours, <strong>My Top 5 Read Books</strong>, and <strong>Quick Stats</strong>. Version 3.6.5 adds a <strong>Reading Enthusiasm (Last 30 Days)</strong> gauge (<code>0–100</code>, from <em>Low motivation</em> to <em>Passionate</em>) and a <strong>Share Reader Profile</strong> button.</p>
</td>
<td width="50%" valign="top">
  <p align="center"><img width="1072" height="1448" alt="ReadQuest_2026-12-02_143044" src="https://github.com/user-attachments/assets/d9e1b948-2c7d-4c56-9df4-b4d28c70be7d" /></p>
  <p><strong>04 — Home Folder Filter in Coverflow View</strong></p>
  <p>Select <strong>Home folder...</strong> in the left sidebar to scope the library view to your configured home folder while keeping search, sorting, layout switches, and the <strong>Selected book</strong> action bar readily accessible.</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <p align="center"><img width="1072" height="1448" alt="ReadQuest_2026-12-02_143049" src="https://github.com/user-attachments/assets/05bc9eec-32b0-4132-879f-66770ffb16dd" /></p>
  <p><strong>05 — Book Details & KOReader Reading Status</strong></p>
  <p>The <strong>Book Details</strong> screen shows cover art, title, author, reading information (pages, percentage read, time, started/finished/last-read dates, file size), and description. Action buttons let you set <strong>KOReader reading status</strong> (<em>Currently Reading, On hold, Finished, Reset</em>) or manage <strong>Like, TBR, Read again, Collections, Hide</strong>, and <strong>Delete file</strong>.</p>
</td>
<td width="50%" valign="top">
  <p align="center"><img width="1072" height="1448" alt="ReadQuest_2026-12-02_143100" src="https://github.com/user-attachments/assets/1a9978bc-d537-4151-ab08-f4e304beee4c" /></p>
  <p><strong>06 — Quick Controls Customization</strong></p>
  <p>Configure buttons for the reader panel, add top-level actions from active KOReader plugins via <strong>+ Plugin</strong>, toggle <strong>Show quick control labels</strong> for larger icons, enable/disable the <strong>Brightness slider</strong> or <strong>Warm light slider</strong>, and reorder, edit, or remove shortcuts.</p>
</td>
</tr>
</table>

### Navigation, Weekly Reading Goals, Statistics Data Sources & Reader Drawer

<table>
<tr>
<td width="50%" valign="top">
  <p align="center"><img width="1072" height="1448" alt="ReadQuest_2026-12-02_143107" src="https://github.com/user-attachments/assets/7bc649f8-9f90-4ca7-a315-5730776656be" /></p>
  <p><strong>07 — Home & Navigation Shortcuts</strong></p>
  <p>Toggle <strong>Open ReadQuest at startup</strong> and <strong>Show navigation labels</strong>, and use <strong>+ Add KOReader plugin shortcut</strong> to pin external plugins (such as <em>News</em> or <em>Z-library</em>) to the bottom navigation bar, complete with icon, label, and removal controls.</p>
</td>
<td width="50%" valign="top">
  <p align="center"><img width="1072" height="1448" alt="ReadQuest_2026-12-02_143122" src="https://github.com/user-attachments/assets/12ab5fac-91fe-456c-b5b7-3e2c4ec69c6c" /></p>
  <p><strong>08 — Weekly Reading Goal & Objectives</strong></p>
  <p>Navigate across weekly ranges to inspect <strong>Pages this week</strong>, <strong>Reading days</strong>, and <strong>Time recorded</strong>, alongside four <strong>Weekly Reading Objectives</strong> cards: <strong>Pages of Perseverance</strong>, <strong>Steady Scholar</strong>, <strong>Library Explorer</strong>, and <strong>Daily Discipline</strong>.</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <p align="center"><img width="1072" height="1448" alt="ReadQuest_2026-12-02_143131" src="https://github.com/user-attachments/assets/4d4c674a-6c6d-4d0e-aa23-8ecad4c2c723" /></p>
  <p><strong>09 — Statistics Data Sources: E-books</strong></p>
  <p>Choose which file types count toward Reader level, awards, and reading timeline—or toggle <strong>All KOReader-supported formats</strong> (<code>36 of 55 formats selected</code> shown). Page 1 of 7 lists e-book formats including <code>.AZW</code>, <code>.EPUB</code>, <code>.EPUB3</code>, <code>.FB2</code>, <code>.MOBI</code>, <code>.PDB</code>, and <code>.PRC</code>.</p>
</td>
<td width="50%" valign="top">
  <p align="center"><img width="1072" height="1448" alt="ReadQuest_2026-12-02_143133" src="https://github.com/user-attachments/assets/10738620-bd8e-4237-bb60-2686674f1bda" /></p>
  <p><strong>10 — Statistics Data Sources: PDF, Fixed-Layout & Comics</strong></p>
  <p>Page 2 of 7 covers <strong>PDF, fixed-layout & comics</strong> formats such as <code>.CBR</code>, <code>.CBT</code>, <code>.CBZ</code>, <code>.DJV</code>, <code>.DJVU</code>, <code>.PDF</code>, and <code>.XPS</code>, allowing you to include or exclude manga, comics, and fixed-layout files from your reading statistics.</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <p align="center"><img width="1072" height="1448" alt="ReadQuest_Reader_Drawer_Binh pháp Tôn Tử và hơn 200 trận đánh nổi tiếng trong lịch sử Trung Quốc - Ngô Như Tung EPUB_p276_2026-12-02_143216" src="https://github.com/user-attachments/assets/babca7ef-ab82-445d-80da-c9b9811a1568" /></p>
  <p><strong>11 — ReadQuest Reader Drawer</strong></p>
  <p>Open the control panel while reading in KOReader to view book cover, title, author, current page/total pages, and progress bar, jump to a specific page, or trigger reader shortcuts and quick controls.</p>
</td>
<td width="50%" valign="top">
  <p align="center"><img width="1072" height="1448" alt="ReadQuest_2026-12-02_143233" src="https://github.com/user-attachments/assets/b9be1ccd-bd14-4c20-b343-50ea5a1b2521" /></p>
  <p><strong>12 — Reader & Quick Controls View (v3.6.5)</strong></p>
  <p>Companion view from the reader session (<code>143233</code>) showing in-reader controls and quick actions while reading on KOReader.</p>
</td>
</tr>
</table>

## Screenshots and user guide — v3.5.73

ReadQuest adds a library-management and reading-tracking workspace directly to KOReader. Alongside browsing, organizing, and building a reading list, the plugin provides a reader profile, book-based ranks, achievements, an activity calendar, reading reports, goals, and weekly challenges.

> **Screenshot guide:** the interface images below were captured with ReadQuest **v3.5.66** on KOReader. Layouts and menu labels may change in later versions.

## Getting started

1. Install the plugin in `koreader/plugins/`, then restart KOReader.
2. Open **Tools → ReadQuest**. Depending on your KOReader layout, this entry may be in the Tools menu of the file browser or reader.
3. ReadQuest opens in **Book Collection**. Use the bottom navigation bar to select **Reader** and review your reading progress, or **Settings** to configure the plugin.
4. Select a book to open it, review its details, mark it as Like/TBR/Again, or add it to a Collection.

## Book Collection — Library management

Book Collection is where you browse and organize the books available in your library. You can search, sort, switch between Grid and List layouts, and filter by reading status, author, series, tags/genres, and collections.

<table>
<tr>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/546d1985-b95e-4263-ab09-4d9f25e1a5a2" alt="Book Collection with sidebar and book-cover grid" width="340" /></p>
  <p><strong>01 — Book Collection: Main library</strong></p>
  <p>The main library browsing screen. Quick filters at the top include <strong>All, Like, TBR, Again, and Series</strong>. The toolbar provides search, sorting, and view controls. The left sidebar groups books by genre/tag, author, series, reading status, and collection. When you select a book, the <strong>Selected book</strong> panel shows its cover, author, reading percentage, page count, reading time, and the Open, Like, TBR, Edit, and Hide actions.</p>
  
</td>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/b7149a3e-85bb-4821-8641-43086ff467ab" alt="Expanded Book Collection grid view" width="340" /></p>
  <p><strong>02 — Expanded Grid view</strong></p>
  <p>Collapse the sidebar to give book covers more space. More covers fit on each row, and the percentage label on each cover provides a quick view of reading progress. Use the view switch on the toolbar to display the library as a grid.</p>
  
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/108a960d-e844-49f4-8556-2195ba8596b3" alt="Book Collection list view" width="340" /></p>
  <p><strong>03 — List view: Progress by row</strong></p>
  <p>Switch to List view to prioritize book titles, authors, and progress bars instead of large covers. Each row has an <strong>Open</strong> button, with the reading percentage shown beside the progress bar, making it easier to review many books at once.</p>
  
</td>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/a2c55b92-c040-4ce6-b0c4-580a0f0c61d0" alt="Book Collection with sidebar and list view" width="340" /></p>
  <p><strong>04 — List view with sidebar filters</strong></p>
  <p>Combine the compact list with the category sidebar. Select a book row to display its details in the lower-left panel. From there, you can open the book, mark it Like/TBR, edit it, or hide it.</p>
  
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/546a281a-d7a4-4254-a6c4-c716469838fd" alt="Again tab showing books marked for rereading" width="340" /></p>
  <p><strong>05 — Quick filter: Again (reread)</strong></p>
  <p>The <strong>Again</strong> tab groups books marked for rereading. The screenshot shows books at 100% progress. Select a book to review its statistics, then use <strong>Open</strong> when you want to read it again.</p>
  
</td>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/a24ba21b-4d3d-47a2-9384-f34f6cdf106e" alt="Reading Status filter popup" width="340" /></p>
  <p><strong>06 — Reading Status filter</strong></p>
  <p>The status popup filters the library by <strong>All statuses, Currently Reading, Planned, Finished, Unread, To Be Read, Reading Again</strong>, or <strong>Hidden</strong>. Select a status to narrow the library by reading state instead of searching manually.</p>
  
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/37042c33-97ff-4277-b2fa-9792f067648d" alt="Tags and genres popup with pin limit of four" width="340" /></p>
  <p><strong>07 — Tags & genres: Pin up to four items</strong></p>
  <p>The tags/genres list is paginated. Use the bookmark icon beside an item to pin or unpin it. The popup indicates that you can pin up to <strong>four</strong> frequently used tags for quick access.</p>
  
</td>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/eb371e45-85ab-427c-812f-4c67aeef06e1" alt="Empty collection screen" width="340" /></p>
  <p><strong>08 — My Collections: Empty collection page</strong></p>
  <p><strong>My Collections</strong> displays collections created by the user. The screenshot shows an empty collection. ReadQuest displays an empty-state message and a <strong>+ Add books</strong> button so you can start adding books.</p>
  
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/17aeeea5-937d-4adc-97c5-59c4119cda4d" alt="Add books to collection popup" width="340" /></p>
  <p><strong>09 — Add multiple books to a Collection</strong></p>
  <p>This screen lets you choose books for a specific collection. Tap rows or checkboxes to select or deselect multiple books. Pagination is available, and <strong>Done (n)</strong> shows how many books are selected before you confirm.</p>
  
</td>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/cc3eed33-c31a-4995-b352-a183dea75608" alt="Book Details page" width="340" /></p>
  <p><strong>10 — Book Details: Book information</strong></p>
  <p>The details page shows the cover, title/author, total pages, reading percentage, reading time, start date, completion date, last-read date, file size, and description. Actions at the bottom include <strong>Open / Resume, Like, TBR, Read again, Collections, Hide</strong>, and <strong>Delete file</strong>. Note the difference between <strong>Hide</strong> and <strong>Delete file</strong>: deleting the file can remove the book from your device storage.</p>
  
</td>
</tr>
</table>


### Common tasks

- **Find a book:** enter its title in `Search books...`; use the sort button to change the order.
- **Change the layout:** select Grid to browse covers, or List to see titles, authors, and progress bars.
- **Filter by status:** open `Reading Status` and choose the state you want to view.
- **Pin tags/genres:** open `Tags & genres` and tap the bookmark icon beside the items you want to pin. Up to four items can be pinned.
- **Create a Collection:** open `My Collections`, create or select a collection, tap `Add books`, select books, then tap `Done`.
- **Review book information:** select a book and open `Book Details`. `Hide` and `Delete file` are different actions. Use `Delete file` only when you really intend to remove the book file from the device.

## Reading and notifications

When you open a book in KOReader, ReadQuest can display an in-reader control panel, record reading activity, show page-turn notifications, and provide a session summary. Achievement popups can be captured using the Screenshot button.

<table>
<tr>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/ed57817d-c8eb-4694-b59d-52949590a9ba" alt="ReadQuest drawer in the reader" width="340" /></p>
  <p><strong>11 — ReadQuest Reader Drawer</strong></p>
  <p>This control panel appears while you are reading. The top section shows the cover, title, author, current page/total pages, and reading progress bar. <strong>Jump to page</strong> lets you move to a chosen location. The icon row provides reader shortcuts, while Quick Controls and the brightness slider appear below.</p>
  
</td>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/8877b7da-993a-40d7-8538-983d83391963" alt="Device Quick Controls panel" width="340" /></p>
  <p><strong>12 — KOReader/device Quick Controls</strong></p>
  <p>This is the device/KOReader Quick Controls panel, not a dedicated ReadQuest screen. It shows system shortcuts such as Wi-Fi, frontlight, night mode, screen rotation, LocalSend, sleep, and the brightness slider. It is shown in the Reader Drawer context from the previous screenshot.</p>
  
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/948cd79d-ec1f-4bca-8883-b32d0dcd9023" alt="Session Summary popup" width="340" /></p>
  <p><strong>13 — Session Summary: Reading session recap</strong></p>
  <p>At the end of a reading session, this popup summarizes the book title, reading time, pages read, credited pages, and progress toward the next milestone. Use <strong>Screenshot</strong> to capture the recap card, then tap again to close the popup.</p>
  
</td>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/4859bb28-e4ab-47d4-98f3-685f7ff02503" alt="Daily reading goal completed popup" width="340" /></p>
  <p><strong>14 — Daily reading goal completed</strong></p>
  <p>When you reach your daily reading goal, ReadQuest displays a congratulatory message with the page goal and credited reading time. Use <strong>Screenshot</strong> to save the achievement, or tap the screen to continue.</p>
  
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/e6481e96-613f-4180-8ed4-b6d721cd9450" alt="Reader milestone unlocked popup" width="340" /></p>
  <p><strong>15 — Reader Milestone unlocked notification</strong></p>
  <p>This popup announces a newly unlocked reading milestone. The milestone name follows the selected interface language (the localized title means “First ten pages”). The popup also states how many milestones were unlocked and provides a button to capture the achievement.</p>
  
</td>
<td width="50%"></td>
</tr>
</table>


## Reader — Profile and progress

The **Reader** area focuses on your long-term reading journey. From the Reader page, you can access your profile, achievements, rank progression, reading reports, calendar, weekly goal, and reading plans.

<table>
<tr>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/d256aec3-26bb-4698-8d89-08050a83ce78" alt="Reader Profile modal" width="340" /></p>
  <p><strong>16 — Reader Profile</strong></p>
  <p>The profile summarizes your current rank, progress toward the next milestone, ranks completed, books finished, and total reading hours. <strong>My Top 5 Read Books</strong> highlights notable books, while <strong>Quick Stats</strong> summarizes pages, active days, longest reading streak, achievements, authors, and tags. Use <strong>Share Reader Profile</strong> to share your profile.</p>
  
</td>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/94589412-857d-447a-8dba-1b263e416eda" alt="Reader menu dashboard" width="340" /></p>
  <p><strong>17 — Reader: Navigation and progress dashboard</strong></p>
  <p>This is the main navigation page for the Reader area. The top section shows your Rank and progress toward the next milestone, followed by today’s reading goal, completed books, credited pages, and best reading streak. The sections below open <strong>Achievements & timeline, Milestone path, Reading summary, Reading calendar, Weekly reading goal, Reading plan</strong>, and <strong>Advanced</strong>.</p>
  
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/e7acb688-fb2e-4981-bab9-7ad21f29517a" alt="Reading achievements overview" width="340" /></p>
  <p><strong>18 — Achievements: Overview</strong></p>
  <p>The <strong>Overview</strong> tab brings together your reader rank, completed books, tracked pages, authors, and tags. <strong>Reading Highlights</strong> shows records such as most pages read in one day, longest streak, total reading time, longest book, and most prominent tag. The actions at the bottom are <strong>Share achievement card</strong> and <strong>Sync KOReader history</strong>. The top tab bar also contains <strong>Achievements</strong> and <strong>Timeline</strong>; this screenshot shows Overview.</p>
  
</td>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/93699268-c6b7-43cd-a7ad-2bf3ac24377a" alt="Reading achievement book milestones" width="340" /></p>
  <p><strong>19 — Achievements: Book-count milestones</strong></p>
  <p>The <strong>Achievements</strong> tab lists completed-book milestones (for example, 1, 5, 10, 25, 50, 100, 250, and 500 books). Progress bars and counters show your current progress; check marks indicate milestones you have reached. The list is paginated and shows the total number of unlocked achievements.</p>
  
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/021db863-3d3a-476a-97e2-edddd6893cfc" alt="Reading streak achievement milestones" width="340" /></p>
  <p><strong>20 — Achievements: Reading streak milestones</strong></p>
  <p>This achievement page focuses on <strong>Reading streak</strong> milestones: 7, 14, 30, 60, 100, 180, 365, and 500 consecutive days. The progress bar and current streak count help you track your long-term reading habit.</p>
  
</td>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/4aeadbb9-8710-49a4-93b8-c72761e4e502" alt="Reader milestone path" width="340" /></p>
  <p><strong>21 — Reader Milestone Path: Rank progression</strong></p>
  <p>The path shows your total completed books, current rank, and next milestone. Each upcoming rank is tied to a required number of completed books. The progress bar shows how many more books you need to reach the next title. The list spans multiple pages so you can explore the full progression path.</p>
  
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/61316e51-7ac6-42e5-a7b6-ba25af86ba25" alt="Monthly reading summary" width="340" /></p>
  <p><strong>22 — Reading Summary: Monthly statistics</strong></p>
  <p>Select the <strong>Month</strong> tab to review pages read, reading time, active days, and books completed during the month. The list below is broken down by book and includes recorded dates, pages, duration, and reading time window. It includes pagination, an achievement-card export button, and a shortcut to Reading Calendar. The tab bar also has a <strong>Week</strong> view, but the supplied screenshots do not show that tab’s content.</p>
  
</td>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/f82f1865-5d40-4964-b6b4-aec918431dbf" alt="Yearly reading summary" width="340" /></p>
  <p><strong>23 — Reading Summary: Yearly statistics</strong></p>
  <p>The <strong>Year</strong> tab summarizes the entire year: total pages, reading time, active days, and completed books. The yearly book list is presented similarly to the monthly report. Use the arrow buttons to change the reporting period and paginate through the list.</p>
  
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/1ab146e0-beae-4390-933d-58678035e972" alt="Reading Calendar heatmap" width="340" /></p>
  <p><strong>24 — Reading Calendar: Reading activity calendar</strong></p>
  <p>The heatmap calendar uses different shades to represent low, medium, and high reading activity, as well as days when the goal was completed. Select a day to see pages read, reading time, goal status, and the books read that day.</p>
  
</td>
<td width="50%" valign="top">
    <p align="center"><img src="https://github.com/user-attachments/assets/77721ccd-9e45-45e4-ab07-669e7e1f4d85" alt="Reading Plans and TBR list" width="340"/></p>
  <p><strong>25 — Reading Plans: Plans and TBR list</strong></p>
  <p>This screen has two tabs: <strong>Plans</strong> and <strong>To Be Read (TBR)</strong>. The three counters at the top show active plans, overdue plans, and books remaining on your reading list. You can add the currently open book to TBR or choose a book already tracked by ReadQuest to create a reading plan.</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/bb38b2b8-c0e4-4b57-b138-f09a8148412b" alt="Weekly reading goal" width="340" /></p>
  <p><strong>26 — Weekly Reading Goal</strong></p>
  <p>This screen tracks total pages against your weekly target, active reading days, completed books, and credited reading time. The weekly target is calculated from your daily page goal. This is a <strong>personal progress tracker</strong>, not the Weekly Challenge and not a reward-bearing quest.</p>
  
</td>
<td width="50%"></td>
</tr>
</table>


## Goals and challenges

ReadQuest has two weekly features with different purposes:

- **Weekly reading goal** tracks a weekly target calculated from your daily page goal. It is a personal tracking tool, not a reward-bearing challenge.
- **Weekly Challenge** is a separate challenge. Its popup presents a set of weekly requirements and lets you choose **Accept** or **Skip**. In the screenshot, the requirements are 150 credited pages, reading on 5 different days, at least 3 books, and meeting the daily goal on at least 2 days. The popup also clarifies that Reader mode tracks reading progress only; it does not include EXP, Bosses, or RPG items.

### Using Weekly Challenge with KOReader or another UI plugin

ReadQuest can display Weekly Challenge invitations over different interfaces. To keep using another plugin’s interface instead of the custom ReadQuest UX, open **Reader → Advanced** and turn off the **ReadQuest UX** switch. This disables the ReadQuest UX interface and leaves ReadQuest in a mode that **keeps only the Weekly Challenge feature**. Challenge popups continue to work, so you can use **BookShelf, ZenOS, SimpleUI**, or another interface/plugin as your main UI.

<table>
<tr>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/43344d31-c42b-408e-af89-855dd07a7c74" alt="Weekly challenge popup in ReadQuest library" width="340" /></p>
  <p><strong>27 — Weekly Challenge: Invitation in Book Collection</strong></p>
  <p>This popup introduces the new weekly challenge, shows its active period, and lists four requirements in the screenshot: read 150 credited pages, read on 5 different days, read at least 3 books, and meet the daily page goal on at least 2 days. Select <strong>Accept challenge</strong> to join or <strong>Skip this week</strong> to skip it.</p>
</td>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/83886d2d-61fe-4fe2-a433-5acb864d00e6" alt="Weekly challenge popup over KOReader file browser" width="340" /></p>
  <p><strong>28 — Weekly Challenge in the KOReader file browser</strong></p>
  <p>The same weekly challenge popup appears while you are using KOReader’s default file browser. You can accept or skip the challenge here without returning to Book Collection.</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/a5ad59e3-34f1-476d-a6e8-980e4e7898ad" alt="Weekly Challenge displayed with BookShelf plugin" width="340" /></p>
  <p><strong>29 — Weekly Challenge on the BookShelf interface</strong></p>
  <p>This screenshot shows Weekly Challenge while the <strong>BookShelf</strong> interface plugin is in use. When ReadQuest UX is disabled, ReadQuest does not need to replace BookShelf; the challenge popup can still appear over the current interface so you can Accept or Skip.</p>
</td>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/ff392064-07f4-437a-882c-4ec9f2a0419d" alt="Weekly Challenge displayed with ZenOS" width="340" /></p>
  <p><strong>30 — Weekly Challenge on the ZenOS interface</strong></p>
  <p>This example shows integration with <strong>ZenOS</strong>. Weekly Challenge appears on the ZenOS home screen without switching to ReadQuest UX. You can still accept or skip the challenge directly from the popup.</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/1b2f56b1-0cc6-4af3-b7a1-6419798fca91" alt="Weekly Challenge displayed in SimpleUI Currently Reading" width="340" /></p>
  <p><strong>31 — Weekly Challenge in SimpleUI’s Currently Reading section</strong></p>
  <p>This screenshot shows Weekly Challenge in <strong>SimpleUI’s Currently Reading</strong> area. It is the same challenge with the same requirements; ReadQuest simply displays the invitation on the interface you are already using.</p>
</td>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/beab8721-3f85-4f85-8163-5df08a066b3b" alt="Advanced settings with ReadQuest UX disabled" width="340" /></p>
  <p><strong>32 — Advanced Settings: Disable ReadQuest UX to use another interface</strong></p>
  <p>Turn off the <strong>ReadQuest UX</strong> switch to disable ReadQuest’s custom interface. ReadQuest then <strong>keeps only the Weekly Challenge feature</strong>. Challenge popups continue to appear over <strong>BookShelf, ZenOS, SimpleUI</strong>, or another interface plugin of your choice. When UX is disabled, the two ReadQuest-specific interface settings, <strong>Quick controls</strong> and <strong>Home & Navigation</strong>, are no longer shown.</p>
</td>
</tr>
</table>

## Settings and backups

Open **Reader → Advanced** or the Settings button to access the configuration page. The options visible in version 3.5.66 include:

- **Language:** choose the interface language.
- **ReadQuest UX:** enable or disable ReadQuest’s custom interface. When disabled, the ReadQuest UX is turned off and ReadQuest keeps only **Weekly Challenge**, allowing you to use BookShelf, ZenOS, SimpleUI, or another interface plugin. When enabled, the `Quick controls` and `Home & Navigation` settings appear for configuring the ReadQuest interface.
- **Show reading progress on status bar:** display reading progress in the status bar.
- **Notify when turning a page:** enable or disable page-turn notifications.
- **End-of-session summary:** enable or disable the end-of-session summary popup.
- **Hide book titles and authors:** hide book titles and authors in supported areas.
- **Notification display duration:** adjust how long notifications remain visible.
- **Minimum time per page:** set the minimum time required for a page to be credited.
- **Daily reading goal:** set the target number of pages to read each day.
- **Backup:** open the backup screen. **Data from KOReader** and **Reset** are separate actions; review them carefully before use.

<table>
<tr>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/3ebf1545-ddf4-4628-952c-ee72868d00d9" alt="Advanced settings with ReadQuest UX enabled" width="340" /></p>
  <p><strong>33 — Advanced Settings: ReadQuest UX enabled</strong></p>
  <p>The Advanced Settings page shows the language selector and the <strong>ReadQuest UX</strong> switch. When UX is enabled, two additional settings appear: <strong>Quick controls</strong> and <strong>Home & Navigation</strong>. Other options include status-bar progress, page-turn notifications, end-of-session summary, hiding book titles/authors, notification duration, minimum time per page, and the daily reading goal. Buttons at the bottom include Update, Backup, Data from KOReader, and Reset. The screenshot shows version <strong>3.5.66</strong>.</p>
</td>
<td width="50%" valign="top">
  <p align="center"><img src="https://github.com/user-attachments/assets/4ec40bf0-38a7-47ab-b77c-9ff51493e743" alt="Backup and Restore screen" width="340" /></p>
  <p><strong>34 — Backup & Restore: Offline backups</strong></p>
  <p>Create a local backup of progress, settings, reading calendar, and session history using <strong>Create Backup Now</strong>. The screenshot shows the backup directory as <code>./settings/readquest_backups</code>. You can copy `.rqbackup` files to another computer/device and place them back in the same directory to restore them. ReadQuest retains the 20 most recent backups.</p>
</td>
</tr>
</table>


### Backing up and restoring

1. Open **Advanced → Backup**.
2. Select **Create Backup Now** to create a backup.
3. Copy the `.rqbackup` file from `./settings/readquest_backups` to a computer or another device for safekeeping.
4. To restore, place the backup file back in that directory and use the restore function on the Backup & Restore screen.

ReadQuest keeps up to 20 of the newest backups in this directory. Back up your data before updating the plugin, moving to another device, or using Reset.

## Notes

- Statistics depend on the ReadQuest/KOReader history stored on the device. Older versions or data sources may not contain every statistics field.
- To use only Weekly Challenge with BookShelf, ZenOS, SimpleUI, or another interface plugin, turn off `ReadQuest UX` in Advanced Settings.
- The Quick Controls screenshot shows the KOReader/device system panel, not a standalone ReadQuest management screen.
- When reporting a problem, include your KOReader version, ReadQuest version, device model, and relevant logs in [GitHub Issues](https://github.com/mrHizen/readquest.koplugin/issues).

---

**ReadQuest for KOReader** · [GitHub Repository](https://github.com/mrHizen/readquest.koplugin) · Interface version shown in the screenshots: **3.5.66**

---

## Highlights

- **Book Collection home:** browse the KOReader library with book covers, grid or list layout, search, sorting, filters, and book details.
- **Reader Passport:** reader ranks, reading milestones, awards, completed-book timeline, and a shareable profile card.
- **Reading history and analytics:** page and time totals, session history, active days, reading calendar, reading pace, and weekly/monthly/yearly summaries.
- **Reading plans and TBR:** keep a want-to-read queue, set a deadline for a book, and follow the progress needed to reach it.
- **Weekly reading challenges:** reader-focused goals based on pages, active reading days, books, and daily goals.
- **KOReader Statistics import:** use existing reading history from KOReader's Statistics database without writing to that database.
- **Customizable controls:** Quick Controls, navigation shortcuts, status-bar progress, notifications, and reading preferences.
- **Local backups and updater:** create or restore ReadQuest backups and check for releases from the project's GitHub repository.

## What changed from the classic v3.4.0 release?

The classic v3.4.0 release described ReadQuest as an RPG reading game. Its main loop used EXP, levels, daily-goal bonuses and streak multipliers, book Boss battles, loot drops, inventory/trophies, and RPG achievements.

ReadQuest 3.5.xx takes a different direction:

| Area | Classic v3.4.0 experience | ReadQuest 3.5.xx |
|---|---|---|
| Main focus | RPG progression layered over reading | Real reading history and library management |
| Home screen | RPG dashboard and game-oriented screens | Book Collection |
| Progression | EXP, levels, streak multipliers, Boss rewards | Reader ranks based on completed books, plus page-reading milestones |
| Book interaction | Treat a book as a Boss encounter | Browse, search, filter, edit metadata, organize, and track books |
| Rewards | Boss victories, random loot, inventory, trophies | Reader awards, milestones, weekly reading challenges, and recaps |
| Reading organization | Primarily game progress and achievements | TBR queue, custom collections, tags, series, and reading plans |
| Statistics | RPG-oriented recap and session EXP | Reading pages, time, sessions, active days, pace, and period trends |
| KOReader data | ReadQuest's own reading/game state | Can read existing KOReader Statistics history for the Reader Passport |

This is a **Reader-only release**. EXP, Boss battles, loot, inventory, and the old Gamer/RPG progression are no longer part of the active Reader Passport experience. The new reader rank is based on completed books rather than accumulated EXP. Weekly challenges are reading goals, not RPG reward loops.

### Important upgrade note

When upgrading an older Gamer/RPG installation to 3.5.xx, ReadQuest migrates compatible reading data and removes legacy Gamer/RPG progression fields from **ReadQuest's own storage**. Reading totals and history, sessions, reading plans, TBR data, and Book Collection metadata are retained where they are compatible with the Reader data model.

**Legacy EXP, Boss, loot, inventory, and RPG achievement progress is not carried forward as Reader Passport progress.** Back up your ReadQuest data before upgrading if you want to keep a copy of the old installation's state.

The migration does not modify KOReader's Statistics database, per-book DocSettings, or the original book files.

---

## Features

### 1. Book Collection

Book Collection is the ReadQuest home screen and provides a library view built around the books available to KOReader.

- Browse book covers in **grid** or **list** layout.
- Search by book information and sort the library using available book fields.
- Filter by reading state, favorites, TBR, reading-again status, author, genre/tags, series, and custom collections.
- Open a book's details to review its available metadata and reading progress.
- Edit ReadQuest metadata such as title, author, tags, genre, and series without renaming the original book file.
- Mark books as favorites, add them to TBR, mark them for rereading, hide them from normal views, or add them to one or more custom collections.
- Create, rename, and delete custom collections. A collection is an organizational label; it does not move or delete the books it contains.
- Detect library changes and refresh the Book Collection index.

**Deleting a collection does not delete books.** It removes the collection and its membership links from ReadQuest. Deleting an actual book file is a separate, explicit action in the book-management interface.

ReadQuest also excludes its legacy generated sleep-card images from Book Collection views. Those old image files are left untouched; user files are not deleted by this cleanup.

### 2. Reader Passport

Reader Passport turns reading activity into a personal reading record rather than an RPG character sheet.

- Reader ranks progress with completed books.
- Page milestones recognize cumulative reading milestones.
- Reading awards record selected achievements and milestones.
- A completed-book timeline shows the books and completion dates recorded by ReadQuest. Covers are shown when a matching local book can be resolved.
- The passport overview brings together completed books, pages, time, active days, and other reading metrics.
- Export a Reader Passport card as an image when you want to share your reading profile.

The exported profile card is a manual sharing feature. **ReadQuest 3.5.xx does not provide a custom sleep-screen feature or generate profile images when the device sleeps.**

In 3.5.xx, the abandoned custom sleep-screen integration is not active. If an older ReadQuest version changed KOReader's sleep-screen settings, the upgrade migration attempts to restore the previous KOReader settings without overwriting a different value you have chosen since then.

### 3. Reading history and analytics

ReadQuest records reading sessions and aggregates reading activity over time.

Depending on the available history, the analytics can include:

- Pages read and reading time.
- Session history and per-session details.
- Active reading days, daily-goal completion, and reading streaks.
- Average reading pace and reading consistency.
- A reading calendar based on daily activity.
- Weekly, monthly, and yearly summaries.
- Per-book statistics such as pages and time read, plus the most frequent reading time window when the underlying session data is sufficient.
- Period-over-period comparisons and page-activity trends.

Trend charts describe recorded reading activity (for example, pages read over time). They do not claim to measure a reader's subjective interest or enjoyment.

### 4. KOReader Statistics history

ReadQuest can use existing information from KOReader's local `statistics.sqlite3` database to build Reader Passport history. This is useful when you have already read books before installing or upgrading ReadQuest.

- The import reads the existing Statistics database; it does not write to or modify that database.
- Available history is reconciled with ReadQuest's local book information where possible.
- Unsupported or excluded formats may not contribute to Reader Passport book-completion counts.
- If a book cannot be matched confidently, ReadQuest avoids inventing a match.

The amount of history available depends on what KOReader has recorded and whether the relevant book can be identified.

### 5. Reading plans and TBR

- Add books to a **To Be Read (TBR)** queue.
- Create a reading plan for a book and set a target completion date.
- Track the current page and plan progress.
- Estimate the pages-per-day pace needed to meet a deadline when enough information is available.
- Complete or cancel a plan when your reading priorities change.

TBR and reading-plan entries are ReadQuest metadata. They do not move, rename, or copy the actual book files.

### 6. Weekly reading challenges

Reader-focused weekly challenges use reading activity already recorded by ReadQuest. Core objectives include:

- Read a target number of pages during the week.
- Read on a target number of days.
- Read multiple books during the week.
- Meet the daily reading goal on multiple days.

Weekly progress and recap screens help you review the week. The Reader-only challenge system does not use Boss battles, loot, or EXP rewards.

### 7. ReadQuest UX and customization

- A custom, monochrome interface designed for e-ink readability.
- Configurable ReadQuest UX integration with KOReader.
- Quick Controls for supported KOReader/device actions.
- Customizable navigation shortcuts to available KOReader tools and plugins.
- Optional reading progress in the KOReader status area.
- Configurable page-turn notifications and end-of-session summaries.
- Reading preferences such as the daily page goal and page-credit timing thresholds.
- Interface language selection or automatic language detection.

Included interface languages: **English, Vietnamese, French, Japanese, Chinese, and Korean**.

The availability of hardware-related Quick Controls (for example, frontlight or warm light) depends on the device and the KOReader build.

### 8. Backups and updates

- Create local ReadQuest backups and restore a previous backup from the plugin.
- Backup restore validates the backup before applying it and creates a safety backup of the current state first.
- Use the built-in updater to check for releases from the project's GitHub repository, or install a release manually.

The updater requires network access when checking or downloading a release. Normal reading records and plugin state are stored locally in KOReader's data/settings area.

---

## Installation

1. Download the `ReadQuest-3.5.xx.zip` release package.
2. Extract the archive.
3. Copy the complete `readquest.koplugin` folder into KOReader's `plugins` directory. The resulting structure should look like this:

   ```text
   koreader/
   └── plugins/
       └── readquest.koplugin/
           ├── _meta.lua
           ├── main.lua
           ├── readquest_core.lua
           ├── readquest_i18n.lua
           ├── readquest_icons.lua
           ├── readquest_ui.lua
           ├── readquest_updater.lua
           └── icon_pack_LICENSES.txt
   ```

4. Restart KOReader.
5. Open ReadQuest from KOReader's plugin/tools menu. You can also configure ReadQuest to open at startup.

The location of the `plugins` directory depends on the KOReader installation and device. Do not place the plugin folder inside another nested `readquest.koplugin` folder.

## Updating from an earlier version

1. Back up your ReadQuest data from the plugin's backup tools, or make a copy of KOReader's settings/data directory.
2. Close KOReader.
3. Replace the old `readquest.koplugin` directory with the one from the new release. Do not delete the KOReader settings/data directory.
4. Start KOReader and allow the migration to complete.

For upgrades from the old Gamer/RPG experience, read the **Important upgrade note** above: legacy RPG progression is intentionally removed from ReadQuest storage, while compatible reading records and library metadata are retained.

## Data storage and privacy

- ReadQuest stores its own configuration, reading records, plans, TBR entries, Book Collection metadata, and backups locally in KOReader's data/settings area.
- Book Collection indexes local library files and reads book metadata/covers as needed. It does not move or copy your books just to organize them.
- KOReader Statistics history is read from the local `statistics.sqlite3` database; ReadQuest does not write to that database.
- Deleting a custom collection removes only the collection and its membership records. It does not delete the underlying books.
- The built-in updater contacts GitHub when you check for or download an update.
- ReadQuest does not require a ReadQuest account or a ReadQuest-hosted cloud service for its reading features.

## Troubleshooting

- **ReadQuest does not appear in KOReader:** check that the folder is named `readquest.koplugin`, is directly inside KOReader's `plugins` directory, and contains `_meta.lua` and the Lua source files. Restart KOReader after installation.
- **A book is missing from Book Collection:** confirm that KOReader can open the file and that the file is in a location indexed by the current KOReader library. Then use the Book Collection refresh action.
- **Historical statistics are incomplete:** confirm that KOReader has recorded the reading sessions in its Statistics database. ReadQuest cannot reconstruct history that KOReader did not store or reliably match.
- **A cover or metadata field is missing:** some formats or files do not expose complete metadata. You can edit ReadQuest's own book metadata where the interface provides that option.
- **An update fails:** install the release manually and check that the plugin folder was fully replaced rather than nested inside the previous folder.

When reporting a problem, include the KOReader version, device/firmware, ReadQuest version, steps to reproduce, and relevant KOReader log messages. Remove personal book titles or file paths from logs before sharing them publicly if you do not want to disclose them.

## Project files

- [`LICENSE`](LICENSE) — project license.
- [`icon_pack_LICENSES.txt`](icon_pack_LICENSES.txt) — notices for bundled icon assets.

## Credits

ReadQuest is built for [KOReader](https://koreader.rocks/). Thanks to the KOReader project and the open-source contributors whose work makes this plugin possible.

---

**ReadQuest 3.5.xx — a reading companion focused on your library, your reading history, and your next book.**

---

<details>
<summary><strong>Archived documentation — ReadQuest v3.4.0 (classic RPG edition)</strong></summary>

The following section documents the older RPG-based ReadQuest v3.4.0 release. Its EXP, Boss, loot, inventory, and RPG progression are not part of the active ReadQuest 3.5.xx Reader experience.

## Archived edition: ReadQuest v3.4.0 — RPG Game Rank
[Archived release v3.4.0](https://github.com/mrHizen/readquest.koplugin/releases#release-v3.4.0)
<p align="center">
<img width="1264" height="848" alt="Gemini_Generated_Image_66qko966qko966qk" src="https://github.com/user-attachments/assets/a8e73474-c5a1-44ae-88cd-6ed590041ca3" />

</p>
---

## Screenshots

<table>
  <tr>
    <td align="center"><img src="https://github.com/user-attachments/assets/278b3b9c-8552-40d6-8425-4ca452757428" alt="ReadQuest Popup" width="240" /></td>
    <td align="center"><img src="https://github.com/user-attachments/assets/21ec5261-2816-465e-ada1-85fc00c08876" alt="ReadQuest Popup" width="240" /></td>
    <td align="center"><img src="https://github.com/user-attachments/assets/6c55cff7-9d59-425f-b1c3-8f1d698a48cf" alt="KOReader Reader" width="240" /></td>
    <td align="center"><img src="https://github.com/user-attachments/assets/55909bd5-564d-4c3a-8a62-7408e14f07ba" alt="ReadQuest Popup" width="240" /></td>
  </tr>
  <tr>
    <td align="center"><img src="https://github.com/user-attachments/assets/fd924c55-dce0-491f-934e-e223bac59b28" alt="ReadQuest Dashboard" width="240" /></td>
    <td align="center"><img src="https://github.com/user-attachments/assets/458c48b2-8646-4184-9ae0-195d7c68b930" alt="ReadQuest Screen" width="240" /></td>
    <td align="center"><img src="https://github.com/user-attachments/assets/d5b61f4e-9e0d-48c6-af99-1b3af93bf4fd" alt="ReadQuest Screen" width="240" /></td>
  </tr>
  <tr>
    <td align="center"><img src="https://github.com/user-attachments/assets/364f6066-612f-43b9-be39-9b397c3b4167" alt="ReadQuest Screen" width="240" /></td>
    <td align="center"><img src="https://github.com/user-attachments/assets/23f865a6-214a-43e1-9ac1-573e6be3b368" alt="ReadQuest Screen" width="240" /></td>
    <td align="center"><img src="https://github.com/user-attachments/assets/ba0c8176-fddb-4b5c-8da5-c342dcfdf9d2" alt="ReadQuest Screen" width="240" /></td>
  </tr>
  <tr>
    <td align="center"><img src="https://github.com/user-attachments/assets/7b453bf3-cde9-460e-84db-6fd933960f70" alt="ReadQuest Screen" width="240" /></td>
    <td align="center"><img src="https://github.com/user-attachments/assets/7e072533-5db0-4f72-8ff2-92a450acef3f" alt="ReadQuest Screen" width="240" /></td>
    <td align="center"><img src="https://github.com/user-attachments/assets/73e61075-9424-4b23-92ac-3b66646841eb" alt="ReadQuest Screen" width="240" /></td>
    <td align="center"><img src="https://github.com/user-attachments/assets/fd4d7845-eef4-4033-9794-318c15b1fe06" alt="ReadQuest Screen" width="240" /></td>
    <td></td>
  </tr>
</table>
## Features

### EXP, Levels & Culturally Localized Ranks

- Earn **10 base EXP for each credited page** you read.
- ReadQuest uses page-turn timing checks to discourage skimming and accidental EXP farming. A page is credited only after the configured minimum reading time and a small forward page movement; rapid turns, large page jumps and long idle intervals are not credited.
- Build EXP to level up. The EXP requirement increases with each level.
- Unlock eight ranks at levels **1, 5, 10, 15, 25, 35, 45 and 55**.
- Rank names are localized to the selected language and cultural context. For example, English uses *Novice → Apprentice → Scholar → Scribe → Master → Sage → Archmage → Grandmaster*, while Vietnamese uses titles inspired by the traditional Confucian examination system.

### Daily Quests, Goals & Reading Streaks

- Set a daily reading goal. The default is **20 credited pages per day**; the setting can be adjusted from 5 to 300 pages.
- Complete the goal to receive bonus EXP and extend your consecutive-day streak.
- Earn a **+5% page-EXP bonus per streak day**, up to a maximum of **+50%**.
- Track today's progress, pages remaining and your current streak from the main character dashboard.

### Book Bosses & Reading Progress

- Every book becomes its own Boss, with its remaining pages represented as the Boss's remaining HP.
- The Boss screen shows the current book, remaining HP, credited pages and the minimum number of valid pages required for victory.
- Defeat a Boss by reaching at least **97%** of the book or marking the book as finished, provided that you have credited the minimum required pages. Skipping directly to the end is not enough.
- A victory grants **200 EXP plus 5 EXP for every credited page** in that book, along with a random loot drop.
- Each Boss has its own battle state, so you can leave a book and return to its encounter later.

### Loot, Inventory & Trophies

- Collect randomly generated items in four rarity tiers: **Common, Rare, Epic and Legendary**.
- Reading more of a book before defeating its Boss improves the chance of receiving higher-rarity loot.
- Browse your collection in three sections:
  - **Loot:** collected items, rarity and the book each item came from.
  - **Defeated:** books whose Bosses you have defeated, including victory dates and credited pages.
  - **In Progress:** books with active Boss encounters.
- Item names and rarity labels are localized.

### 15 Achievements

Unlock achievements for reading milestones and RPG progress, including:

- Your first credited page, and lifetime milestones at **100, 1,000 and 5,000 pages**.
- Defeating **1, 5 and 20** Book Bosses.
- Maintaining **3-, 7- and 30-day** reading-goal streaks.
- Reaching **Level 10** and **Level 25**.
- Reading 30 credited pages during the **00:00–05:00** night window or the **05:00–07:00** early-morning window.
- Finding a **Legendary** loot item.

Achievement progress and unlock dates are shown in the Achievements screen. New levels, achievements, daily quests and Boss victories can trigger in-app celebration popups.

### Monthly & Yearly Reading Recaps

Review your reading activity using separate **This Month** and **This Year** views.

Each recap includes:

- Total credited pages, total reading time and EXP earned during the selected period.
- Your most active reading hour, displayed as a one-hour time window.
- The number of Bosses defeated and achievements unlocked during that period.
- A multi-book list, ordered by credited pages, with each book's title, pages read, reading time, EXP earned, most active reading hour and Boss status.
- Pagination for the book list, so the recap remains usable on smaller e-ink screens.

Use **Capture Recap Card** to take a screenshot of the recap. Older save data that does not contain per-book period statistics is handled without inventing missing reading-time or time-of-day information.

### Session Summaries & Reading Notifications

- Show a **session summary** when you close a book after credited reading. It reports reading time, credited pages, EXP gained and your current level progress.
- A session summary can also appear when KOReader resumes after a long sleep interval, if the previous session contains credited reading.
- Optional compact **+EXP** notifications appear near the bottom-right corner after credited page turns.
- Toast duration is configurable from **1 to 5 seconds** to help reduce e-ink ghosting.
- Achievement, Daily Quest, level-up and Boss-victory popups include a screenshot button.

### KOReader Status Bar & Gestures

- Optionally append your ReadQuest level, current rank and EXP progress to the KOReader ReaderFooter/status bar where the installed interface supports the integration.
- ReadQuest also broadcasts rank/latest-achievement icon data and exposes status helper functions for compatible front ends; actual icon rendering depends on the front end.
- ReadQuest registers dispatcher actions for opening the character dashboard and the current Book Boss. You can assign these actions to KOReader gestures through **Settings → Gestures**.
- Within ReadQuest screens, two-finger swipe, two-finger pan, two-finger tap and multi-swipe gestures are routed to KOReader's screenshot handler. Gesture availability can depend on the device and KOReader input configuration.

### E-Ink Friendly Interface & Customization

- Compact, monochrome interface and custom-drawn icons designed to remain readable on e-ink displays.
- Main dashboard with character level, rank, EXP progress, daily quest, streak, lifetime reading statistics and navigation to the plugin screens.
- Adjustable language, daily goal, minimum reading time per page, status-bar display, EXP toast notifications and session summaries.
- A reset option is available in Settings. It resets character progress while keeping your configuration preferences.

### Built-in GitHub Release Updater

- Check for a newer ReadQuest release directly from **Settings → Check for Updates**.
- The updater checks the latest published GitHub Release and compares its version with the installed plugin.
- Supports version tags such as `v2.5.3` and can resolve older non-versioned tags from the plugin source metadata.
- Downloads the release ZIP, checks that the required plugin files are present, validates Lua syntax and verifies that the packaged version is actually newer before installation.
- Stages the update before replacing the installed plugin and keeps a backup for rollback if the directory replacement fails.
- Prompts you to restart KOReader after a successful update.

For reliable future updates, publish each new version as a GitHub Release with a version tag (`vX.Y.Z`) and attach a ready-to-install ZIP named like `readquest.koplugin-vX.Y.Z.zip`. See [Releasing a new version](#releasing-a-new-version) below.

---

## Installation

### Manual installation

1. Download the latest ready-to-install ZIP from [GitHub Releases](https://github.com/mrHizen/readquest.koplugin/releases).
2. Extract the archive. It should contain a folder named `readquest.koplugin`.
3. Copy that folder into your KOReader `plugins/` directory:

   ```text
   koreader/
   └── plugins/
       └── readquest.koplugin/
           ├── _meta.lua
           ├── main.lua
           ├── readquest_core.lua
           ├── readquest_i18n.lua
           ├── readquest_icons.lua
           ├── readquest_ui.lua
           └── readquest_updater.lua
   ```

4. Restart KOReader.
5. Open **Tools → ReadQuest** from the main menu. Depending on your KOReader layout, the plugin may appear in the Tools section of the reader or file browser menu.

If you are upgrading manually, replace the entire old `readquest.koplugin` folder with the new one. Your ReadQuest progress is stored separately in KOReader's settings directory, but backing up your KOReader settings before upgrading is still recommended.

### Opening ReadQuest with a gesture

ReadQuest registers these KOReader actions:

- **ReadQuest: Open Character Sheet** — opens the main dashboard.
- **ReadQuest: Current Book Boss** — opens the current book's Boss screen.

Assign either action to a gesture in **KOReader Settings → Gestures**.

---

## How to Play

1. Open a book and read normally. Stay on a page for at least the configured minimum time before turning it.
2. ReadQuest credits valid forward page turns and awards EXP. Rapid flipping, large page jumps and long idle intervals do not count.
3. Complete your daily page goal to earn bonus EXP and maintain your streak.
4. Open the **Boss** screen to track the current book's remaining HP and battle progress.
5. Reach the end of the book after reading enough valid pages to defeat its Boss and receive EXP plus loot.
6. Check **Achievements**, **Inventory & Trophies**, **Ranks** and **Monthly & Yearly Recap** to follow your progress.

### Reading and Boss rules

- Default minimum time per page: **10 seconds**.
- The minimum can be adjusted from **3 to 60 seconds** in Settings.
- The internal inactivity limit is **10 minutes**; time beyond that limit is not credited as reading time.
- A valid forward turn must move 1–2 pages; ReadQuest credits one page for that event.
- A Boss normally becomes eligible for defeat at **97% book progress**. You must also meet the minimum credited-page requirement, which is based on book length (between 3 and 15 pages).
- Marking a book as finished can trigger the Boss victory check, but the minimum credited-page requirement still applies.

---

## Settings

| Setting | Default | Available options |
|---|---:|---|
| Language | Auto | Auto, Vietnamese, English, French, Japanese, Chinese or Korean |
| Show on Status Bar | On | On / Off |
| +EXP Toast | On | On / Off |
| Session Summary | On | On / Off |
| Toast Duration | 2 seconds | 1–5 seconds |
| Minimum Seconds per Page | 10 seconds | 3–60 seconds |
| Daily Page Goal | 20 pages | 5–300 pages, in increments of 5 |

The reset option erases ReadQuest character progress, including EXP, levels, achievements, Boss records and inventory. It does not reset the settings listed above.

---

## Languages

ReadQuest includes localized interface text, rank names, achievement descriptions, Boss names, loot names and rarity labels for:

- Vietnamese
- English
- French
- Japanese
- Chinese
- Korean

Language can be set to **Auto** to follow the language configured in KOReader, or selected manually in ReadQuest Settings.

---

## Releasing a New Version

To keep the in-app updater compatible, use the following release process whenever you publish an update:

1. Update the version in both `readquest_core.lua` and `_meta.lua`. The two values must match.

   ```lua
   -- readquest_core.lua
   Core.VERSION = "2.5.3"
   ```

   ```lua
   -- _meta.lua
   version = "2.5.3",
   ```

2. Create a GitHub Release with a matching version tag, for example `v2.5.3`.
3. Use a release title such as `ReadQuest v2.5.3`.
4. Attach a ready-to-install ZIP named `readquest.koplugin-v2.5.3.zip`. The ZIP must contain the `readquest.koplugin/` folder at its root and all seven required plugin files.
5. Publish it as a normal stable release (not a draft or pre-release).

Use semantic versioning consistently:

- `v2.5.3` — patch release / bug fixes.
- `v2.6.0` — minor release / new features.
- `v3.0.0` — major release / significant changes.

Do not reuse or overwrite an already published version tag. Publish a new version whenever the code changes so devices can detect the update correctly.

---

## Data & Compatibility Notes

- ReadQuest stores progress locally in KOReader's settings directory. It does not require a ReadQuest account or cloud service.
- The updater requires network access to GitHub and a published stable Release. If the device is offline, connect to Wi-Fi and check again.
- The updater validates the package before installation, but it is still good practice to back up your KOReader settings before a major update.
- Historical monthly/yearly per-book time-slot details are available only for activity recorded by versions that store those details. Older saves remain readable, but ReadQuest does not fabricate missing historical data.
- Status-bar integration and gesture behavior may vary with KOReader version, device firmware and custom UI/front-end modifications.

---

## Support & Issues

- **Bug reports / feature requests:** [GitHub Issues](https://github.com/mrHizen/readquest.koplugin/issues)
- **Releases:** [GitHub Releases](https://github.com/mrHizen/readquest.koplugin/releases)
- **Support the project:** [PayPal](https://www.paypal.com/paypalme/sinhsoi)

ReadQuest is a community plugin for KOReader. Please include your KOReader version, device model and relevant error log when reporting a problem.

</details>
