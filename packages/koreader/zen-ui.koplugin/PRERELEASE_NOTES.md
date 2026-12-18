# v4.5.0-beta1 · 2026-12-18

## What's Changed

- Edit custom hidden flows by holding a page in the page browser (Reader > Page Browser > Edit hidden flows)
- Change the icon of any Controls button, and Tailscale uses its own logo (Controls > Buttons)
- Hold Rotate in Controls or the Launcher to rotate once by a different amount
- Hide the menu tab bar when only one tab is left
- Settings search finds KOReader settings
- Turn off the Controls panel (Controls > Enable)
- Battery icon fills with charge level; hide the percentage to show only the icon, default in the reader (Status bar > Battery > Hide percentage)
- Add weekday date format, e.g. Wed, 21 (Status bar > Date)
- Add progress bar to list view (Library > List > Show progress bar)
- Add page buttons to bar and dots scroll bars (Library > Scroll bar > Page buttons)
- Choose the format of time left in book (Reader > Bottom status bar > Time until book end)
- Show Launcher row breaks as titled dividers (Launcher > Row break dividers)
- Swipe to close the dictionary popup (Reader > Highlight / Lookup > Lookup > Swipe gesture to close)
- Fix: 100% progress text overlapping the cover badge border
- Fix: night mode schedule overriding a manual toggle after sleep
- Fix: books deleted outside KOReader, e.g. over USB, staying on Home
- Fix: page turns flashing unchanged parts of the status bars

<details><summary>Benchmark</summary>

# ZenOS benchmark report

| | |
|---|---|
| generated | 2026-12-18T06:26:18Z |
| zenos_commit | cc3f6f3 |
| koreader | v2026.07 |
| host | linux x86_64 |
| corpus_version | 2 |

## Startup (hierarchical_2000, 3 restarts)

| Metric | First run (cold) | Restart median | Restart min–max |
|---|---:|---:|---:|
| Spawn → first screen (UI ready) | 490.1 ms | 359.3 ms | 357.3–378.6 ms |
| Spawn → library ready (restart + navigation) | 565.8 ms | 417.1 ms | 409.8–441.7 ms |
| Live Lua heap after library render | 14.7 MiB | 13.3 MiB | 13.1–13.3 MiB |

## ZenOS vs stock KOReader (median; ZenOS / stock, Δ = ZenOS − stock, + is slower/larger)

| Startup | ZenOS | Stock | Δ |
|---|---:|---:|---:|
| Restart → first screen | 359.3 ms | 243.0 ms | +116.3 ms |
| Restart → library | 417.1 ms | 283.6 ms | +133.5 ms |
| Heap after library render | 13.3 MiB | 8.1 MiB | +5.2 MiB |

| Scenario | flat_50 | flat_2000 | hierarchical_50 | hierarchical_2000 |
|---|---:|---:|---:|---:|
| start_to_home | 16.0 ms / — (—) | 15.5 ms / — (—) | 16.0 ms / — (—) | 16.0 ms / — (—) |
| home_to_library | 16.0 ms / 78.7 ms (-62.7 ms) | 16.0 ms / 115.3 ms (-99.3 ms) | 16.1 ms / 13.4 ms (+2.6 ms) | 16.0 ms / 14.6 ms (+1.5 ms) |
| library_first_render | 20.2 ms / 19.9 ms (+0.3 ms) | 30.2 ms / 68.6 ms (-38.4 ms) | 17.6 ms / 12.6 ms (+5.0 ms) | 18.5 ms / 16.0 ms (+2.5 ms) |
| library_sequential_paging | 15.6 ms / 50.8 ms (-35.2 ms) | 15.5 ms / 52.9 ms (-37.4 ms) | 12.9 ms / — (—) | 14.0 ms / 48.8 ms (-34.8 ms) |
| library_cached_paging | 14.3 ms / 34.1 ms (-19.9 ms) | 15.8 ms / 35.2 ms (-19.5 ms) | 14.4 ms / — (—) | 15.5 ms / 49.2 ms (-33.7 ms) |
| library_folder_enter | 15.1 ms / 34.9 ms (-19.8 ms) | 13.6 ms / 34.3 ms (-20.7 ms) | 14.1 ms / 29.7 ms (-15.6 ms) | 17.0 ms / 33.0 ms (-16.0 ms) |
| library_folder_back | 15.4 ms / 32.8 ms (-17.4 ms) | 24.0 ms / 86.6 ms (-62.6 ms) | 12.6 ms / 31.0 ms (-18.5 ms) | 14.6 ms / 30.5 ms (-15.9 ms) |
| change_sort_mode | 20.5 ms / 70.3 ms (-49.8 ms) | 127.0 ms / 162.3 ms (-35.3 ms) | 17.5 ms / 15.5 ms (+2.0 ms) | 14.4 ms / 14.5 ms (-0.1 ms) |
| open_book_minimal | 150.0 ms / 110.2 ms (+39.9 ms) | 170.3 ms / 128.0 ms (+42.4 ms) | 138.9 ms / 69.4 ms (+69.5 ms) | 164.8 ms / 95.7 ms (+69.1 ms) |
| open_book | 141.8 ms / 104.2 ms (+37.6 ms) | 164.4 ms / 132.1 ms (+32.3 ms) | 140.2 ms / 69.5 ms (+70.7 ms) | 158.0 ms / 74.3 ms (+83.7 ms) |
| reader_page_turn | 49.0 ms / 12.4 ms (+36.6 ms) | 49.0 ms / 13.5 ms (+35.5 ms) | 49.0 ms / 12.0 ms (+37.0 ms) | 48.9 ms / 13.0 ms (+35.9 ms) |
| close_book | 43.3 ms / 47.6 ms (-4.3 ms) | 45.1 ms / 112.2 ms (-67.1 ms) | 42.1 ms / 47.0 ms (-4.9 ms) | 58.2 ms / 44.3 ms (+13.8 ms) |
| open_quick_settings | 15.5 ms / 15.5 ms (-0.1 ms) | 16.0 ms / 16.0 ms (+0.0 ms) | 15.9 ms / 16.0 ms (-0.0 ms) | 15.5 ms / 15.5 ms (-0.0 ms) |
| close_quick_settings | 16.0 ms / 15.9 ms (+0.1 ms) | 16.0 ms / 15.9 ms (+0.1 ms) | 16.0 ms / 16.0 ms (+0.0 ms) | 15.5 ms / 16.0 ms (-0.5 ms) |
| repeated_nav | 293.4 ms / 258.4 ms (+35.0 ms) | 373.4 ms / 371.6 ms (+1.8 ms) | 245.6 ms / — (—) | 333.9 ms / 215.1 ms (+118.8 ms) |

| Heap post_stress_idle | flat_50 | flat_2000 | hierarchical_50 | hierarchical_2000 |
|---|---:|---:|---:|---:|
| ZenOS / stock | 17.2 MiB / 12.5 MiB (+4.7 MiB) | 21.5 MiB / 15.2 MiB (+6.3 MiB) | 15.8 MiB / 11.9 MiB (+3.9 MiB) | 19.4 MiB / 12.7 MiB (+6.7 MiB) |

## Scenario wall time (median, p10–p90)

| Scenario | flat_50 | flat_2000 | hierarchical_50 | hierarchical_2000 |
|---|---:|---:|---:|---:|
| start_to_home | 16.0 ms (13.0–22.9 ms) | 15.5 ms (14.1–16.1 ms) | 16.0 ms (15.0–19.0 ms) | 16.0 ms (15.0–16.1 ms) |
| home_to_library | 16.0 ms (12.0–16.1 ms) | 16.0 ms (15.0–16.1 ms) | 16.1 ms (15.0–16.1 ms) | 16.0 ms (15.3–16.1 ms) |
| library_first_render | 20.2 ms (17.8–38.5 ms) | 30.2 ms (24.7–108.9 ms) | 17.6 ms (16.5–21.4 ms) | 18.5 ms (15.5–20.4 ms) |
| library_sequential_paging | 15.6 ms (15.0–53.3 ms) | 15.5 ms (11.5–60.3 ms) | 12.9 ms (12.9–12.9 ms) | 14.0 ms (10.9–67.7 ms) |
| library_cached_paging | 14.3 ms (11.1–60.7 ms) | 15.8 ms (11.3–67.0 ms) | 14.4 ms (10.5–51.1 ms) | 15.5 ms (10.5–62.7 ms) |
| library_folder_enter | 15.1 ms (14.0–61.3 ms) | 13.6 ms (12.0–65.5 ms) | 14.1 ms (13.1–59.1 ms) | 17.0 ms (13.0–74.4 ms) |
| library_folder_back | 15.4 ms (14.0–50.7 ms) | 24.0 ms (17.4–90.4 ms) | 12.6 ms (11.9–16.0 ms) | 14.6 ms (12.0–78.8 ms) |
| change_sort_mode | 20.5 ms (17.4–62.9 ms) | 127.0 ms (109.7–192.9 ms) | 17.5 ms (12.5–58.3 ms) | 14.4 ms (12.5–76.2 ms) |
| open_book_minimal | 150.0 ms (105.2–179.2 ms) | 170.3 ms (127.6–212.8 ms) | 138.9 ms (96.4–171.8 ms) | 164.8 ms (108.8–198.3 ms) |
| open_book | 141.8 ms (99.8–174.8 ms) | 164.4 ms (121.6–211.4 ms) | 140.2 ms (86.8–149.4 ms) | 158.0 ms (113.9–196.5 ms) |
| reader_page_turn | 49.0 ms (16.0–49.0 ms) | 49.0 ms (16.0–49.0 ms) | 49.0 ms (16.0–49.0 ms) | 48.9 ms (16.0–49.0 ms) |
| close_book | 43.3 ms (36.9–102.6 ms) | 45.1 ms (38.0–52.3 ms) | 42.1 ms (37.9–53.7 ms) | 58.2 ms (36.8–115.2 ms) |
| open_quick_settings | 15.5 ms (12.0–29.0 ms) | 16.0 ms (14.0–20.0 ms) | 15.9 ms (15.0–16.0 ms) | 15.5 ms (14.0–16.0 ms) |
| close_quick_settings | 16.0 ms (15.0–16.1 ms) | 16.0 ms (15.0–17.4 ms) | 16.0 ms (15.0–16.0 ms) | 15.5 ms (12.1–16.0 ms) |
| repeated_nav | 293.4 ms (285.6–301.1 ms) | 373.4 ms (334.9–412.0 ms) | 245.6 ms (218.4–272.8 ms) | 333.9 ms (333.9–333.9 ms) |

## Memory checkpoints (forced-GC live Lua heap / RSS peak)

| Corpus | post_init_idle | post_library_render_idle | post_stress_idle |
|---|---:|---:|---:|
| flat_50 | 13.2 MiB / 195 MiB | 13.7 MiB / 210 MiB | 17.2 MiB / 249 MiB |
| flat_2000 | 15.3 MiB / 188 MiB | 18.0 MiB / 233 MiB | 21.5 MiB / 252 MiB |
| hierarchical_50 | 12.9 MiB / 183 MiB | 12.5 MiB / 201 MiB | 15.8 MiB / 237 MiB |
| hierarchical_2000 | 15.2 MiB / 188 MiB | 14.6 MiB / 210 MiB | 19.4 MiB / 250 MiB |

## flat_50

Run PASS; screen 1236×1648; 2 warm-ups + 10 measured; spawn → UI ready 3.36 s

| Scenario | Status | n | Wall median | min | p90 | First paint | Action CPU | Refreshes | Unique dirty | Screen eq. | Actual unique | Heap Δ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| start_to_home | PASS | 10/10 | 16.0 ms | 13.0 ms | 22.9 ms | — | 0.3 ms | 2 | 100.0% | 2.00× | 100.0% | 348 KiB |
| home_to_library | PASS | 10/10 | 16.0 ms | 12.0 ms | 16.1 ms | 15.2 ms | 0.7 ms | 2 | 100.0% | 2.00× | 100.0% | 403 KiB |
| library_first_render | PASS | 10/10 | 20.2 ms | 17.8 ms | 38.5 ms | 18.8 ms | 6.5 ms | 1 | 100.0% | 1.00× | 90.4% | 631 KiB |
| library_sequential_paging | PASS | 7/7 | 15.6 ms | 15.0 ms | 53.3 ms | 15.2 ms | 1.8 ms | 1 | 100.0% | 1.00× | 85.9% | 767 KiB |
| library_cached_paging | PASS | 30/30 | 14.3 ms | 10.4 ms | 60.7 ms | 12.5 ms | 1.6 ms | 1 | 100.0% | 1.00× | 85.9% | 373 KiB |
| library_folder_enter | PASS | 10/10 | 15.1 ms | 14.0 ms | 61.3 ms | 13.9 ms | 3.4 ms | 2 | 100.0% | 1.04× | 90.4% | 761 KiB |
| library_folder_back | PASS | 10/10 | 15.4 ms | 14.0 ms | 50.7 ms | 14.6 ms | 3.0 ms | 2 | 100.0% | 1.04× | 90.4% | 427 KiB |
| change_sort_mode | PASS | 10/10 | 20.5 ms | 17.4 ms | 62.9 ms | 19.1 ms | 8.2 ms | 2 | 100.0% | 2.00× | 90.4% | 1182 KiB |
| open_book_minimal | PASS | 10/10 | 150.0 ms | 105.2 ms | 179.2 ms | — | 29.0 ms | 0 | 0.0% | 0.00× | 0.0% | -728 KiB |
| open_book | PASS | 10/10 | 141.8 ms | 99.8 ms | 174.8 ms | — | 27.7 ms | 8 | 100.0% | 7.04× | 100.0% | -903 KiB |
| reader_page_turn | PASS | 10/10 | 49.0 ms | 16.0 ms | 49.0 ms | — | 0.6 ms | 2 | 100.0% | 2.00× | 100.0% | 810 KiB |
| close_book | PASS | 10/10 | 43.3 ms | 36.9 ms | 102.6 ms | — | 22.3 ms | 7 | 100.0% | 7.00× | 100.0% | 2189 KiB |
| open_quick_settings | PASS | 10/10 | 15.5 ms | 12.0 ms | 29.0 ms | 31.3 ms | 2.3 ms | 3 | 100.0% | 3.00× | 100.0% | 476 KiB |
| close_quick_settings | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.1 ms | 15.1 ms | 0.3 ms | 2 | 100.0% | 2.00× | 100.0% | 142 KiB |
| repeated_nav | PASS | 2/2 | 293.4 ms | 285.6 ms | 301.1 ms | 89.5 ms | 449.2 ms | 10 | 100.0% | 10.00× | 85.9% | -6143 KiB |

## flat_2000

Run PASS; screen 1236×1648; 2 warm-ups + 10 measured; spawn → UI ready 559 ms

| Scenario | Status | n | Wall median | min | p90 | First paint | Action CPU | Refreshes | Unique dirty | Screen eq. | Actual unique | Heap Δ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| start_to_home | PASS | 10/10 | 15.5 ms | 14.1 ms | 16.1 ms | — | 0.4 ms | 2 | 100.0% | 2.00× | 100.0% | 59 KiB |
| home_to_library | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.1 ms | 15.3 ms | 0.7 ms | 2 | 100.0% | 2.00× | 100.0% | 551 KiB |
| library_first_render | PASS | 10/10 | 30.2 ms | 24.7 ms | 108.9 ms | 26.4 ms | 13.4 ms | 1 | 100.0% | 1.00× | 90.4% | 888 KiB |
| library_sequential_paging | PASS | 30/30 | 15.5 ms | 10.5 ms | 60.3 ms | 14.6 ms | 1.5 ms | 1 | 100.0% | 1.00× | 85.9% | 457 KiB |
| library_cached_paging | PASS | 30/30 | 15.8 ms | 11.1 ms | 67.0 ms | 14.6 ms | 2.1 ms | 1 | 100.0% | 1.00× | 85.9% | 349 KiB |
| library_folder_enter | PASS | 10/10 | 13.6 ms | 12.0 ms | 65.5 ms | 12.7 ms | 2.7 ms | 2 | 100.0% | 1.04× | 90.4% | 532 KiB |
| library_folder_back | PASS | 10/10 | 24.0 ms | 17.4 ms | 90.4 ms | 19.2 ms | 8.5 ms | 2 | 100.0% | 1.04× | 90.4% | 634 KiB |
| change_sort_mode | PASS | 10/10 | 127.0 ms | 109.7 ms | 192.9 ms | 126.1 ms | 116.1 ms | 2 | 100.0% | 2.00× | 90.4% | -613 KiB |
| open_book_minimal | PASS | 10/10 | 170.3 ms | 127.6 ms | 212.8 ms | — | 29.0 ms | 0 | 0.0% | 0.00× | 0.0% | -1317 KiB |
| open_book | PASS | 10/10 | 164.4 ms | 121.6 ms | 211.4 ms | — | 27.8 ms | 8 | 100.0% | 7.04× | 100.0% | -739 KiB |
| reader_page_turn | PASS | 10/10 | 49.0 ms | 16.0 ms | 49.0 ms | — | 0.5 ms | 2 | 100.0% | 2.00× | 100.0% | 1491 KiB |
| close_book | PASS | 10/10 | 45.1 ms | 38.0 ms | 52.3 ms | — | 25.3 ms | 7 | 100.0% | 7.00× | 100.0% | 2425 KiB |
| open_quick_settings | PASS | 10/10 | 16.0 ms | 14.0 ms | 20.0 ms | — | 2.1 ms | 3 | 100.0% | 3.00× | 100.0% | 408 KiB |
| close_quick_settings | PASS | 10/10 | 16.0 ms | 15.0 ms | 17.4 ms | 15.3 ms | 0.2 ms | 2 | 100.0% | 2.00× | 100.0% | 146 KiB |
| repeated_nav | PASS | 2/2 | 373.4 ms | 334.9 ms | 412.0 ms | 104.2 ms | 519.4 ms | 10 | 100.0% | 10.00× | 85.9% | -953 KiB |

## hierarchical_50

Run PASS; screen 1236×1648; 2 warm-ups + 10 measured; spawn → UI ready 468 ms; paging root `Fantasy`

| Scenario | Status | n | Wall median | min | p90 | First paint | Action CPU | Refreshes | Unique dirty | Screen eq. | Actual unique | Heap Δ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| start_to_home | PASS | 10/10 | 16.0 ms | 15.0 ms | 19.0 ms | — | 0.3 ms | 2 | 100.0% | 2.00× | 100.0% | 372 KiB |
| home_to_library | PASS | 10/10 | 16.1 ms | 15.0 ms | 16.1 ms | 15.0 ms | 1.0 ms | 2 | 100.0% | 2.00× | 100.0% | 194 KiB |
| library_first_render | PASS | 10/10 | 17.6 ms | 16.5 ms | 21.4 ms | 16.9 ms | 5.3 ms | 1 | 100.0% | 1.00× | 90.4% | 1178 KiB |
| library_sequential_paging | PASS | 1/1 | 12.9 ms | 12.9 ms | 12.9 ms | 12.3 ms | 1.9 ms | 1 | 100.0% | 1.00× | 85.9% | 485 KiB |
| library_cached_paging | PASS | 30/30 | 14.4 ms | 10.3 ms | 51.1 ms | 12.6 ms | 1.3 ms | 1 | 100.0% | 1.00× | 85.9% | 552 KiB |
| library_folder_enter | PASS | 10/10 | 14.1 ms | 13.1 ms | 59.1 ms | 13.0 ms | 3.3 ms | 2 | 100.0% | 1.04× | 90.4% | 633 KiB |
| library_folder_back | PASS | 10/10 | 12.6 ms | 11.9 ms | 16.0 ms | 12.0 ms | 1.8 ms | 2 | 100.0% | 1.04× | 90.4% | 661 KiB |
| change_sort_mode | PASS | 10/10 | 17.5 ms | 12.5 ms | 58.3 ms | 15.2 ms | 4.3 ms | 2 | 100.0% | 2.00× | 90.4% | 472 KiB |
| open_book_minimal | PASS | 10/10 | 138.9 ms | 96.4 ms | 171.8 ms | — | 26.8 ms | 0 | 0.0% | 0.00× | 0.0% | -2465 KiB |
| open_book | PASS | 10/10 | 140.2 ms | 86.8 ms | 149.4 ms | — | 27.1 ms | 8 | 100.0% | 7.04× | 100.0% | -2870 KiB |
| reader_page_turn | PASS | 10/10 | 49.0 ms | 16.0 ms | 49.0 ms | — | 0.5 ms | 2 | 100.0% | 2.00× | 100.0% | 1225 KiB |
| close_book | PASS | 10/10 | 42.1 ms | 37.9 ms | 53.7 ms | — | 21.9 ms | 7 | 100.0% | 7.00× | 100.0% | 2367 KiB |
| open_quick_settings | PASS | 10/10 | 15.9 ms | 15.0 ms | 16.0 ms | — | 2.2 ms | 3 | 100.0% | 3.00× | 100.0% | 409 KiB |
| close_quick_settings | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.0 ms | 15.2 ms | 0.3 ms | 2 | 100.0% | 2.00× | 100.0% | 85 KiB |
| repeated_nav | PASS | 2/2 | 245.6 ms | 218.4 ms | 272.8 ms | 47.0 ms | 383.3 ms | 10 | 100.0% | 10.00× | 85.9% | -670 KiB |

## hierarchical_2000

Run PASS; screen 1236×1648; 2 warm-ups + 10 measured; spawn → UI ready 502 ms; paging root `Fantasy`

| Scenario | Status | n | Wall median | min | p90 | First paint | Action CPU | Refreshes | Unique dirty | Screen eq. | Actual unique | Heap Δ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| start_to_home | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.1 ms | — | 0.3 ms | 2 | 100.0% | 2.00× | 100.0% | 614 KiB |
| home_to_library | PASS | 10/10 | 16.0 ms | 15.3 ms | 16.1 ms | 15.2 ms | 0.7 ms | 2 | 100.0% | 2.00× | 100.0% | 446 KiB |
| library_first_render | PASS | 10/10 | 18.5 ms | 15.5 ms | 20.4 ms | 17.6 ms | 5.9 ms | 1 | 100.0% | 1.00× | 90.4% | 619 KiB |
| library_sequential_paging | PASS | 30/30 | 14.0 ms | 10.2 ms | 67.7 ms | 13.2 ms | 1.5 ms | 1 | 100.0% | 1.00× | 85.9% | 532 KiB |
| library_cached_paging | PASS | 30/30 | 15.5 ms | 9.5 ms | 62.7 ms | 13.6 ms | 1.2 ms | 1 | 100.0% | 1.00× | 85.9% | 610 KiB |
| library_folder_enter | PASS | 10/10 | 17.0 ms | 13.0 ms | 74.4 ms | 16.1 ms | 6.7 ms | 2 | 100.0% | 1.04× | 90.4% | 1189 KiB |
| library_folder_back | PASS | 10/10 | 14.6 ms | 12.0 ms | 78.8 ms | 13.4 ms | 2.9 ms | 2 | 100.0% | 1.04× | 90.4% | 426 KiB |
| change_sort_mode | PASS | 10/10 | 14.4 ms | 12.5 ms | 76.2 ms | 13.8 ms | 2.9 ms | 2 | 100.0% | 2.00× | 90.4% | 736 KiB |
| open_book_minimal | PASS | 10/10 | 164.8 ms | 108.8 ms | 198.3 ms | — | 26.1 ms | 0 | 0.0% | 0.00× | 0.0% | -2228 KiB |
| open_book | PASS | 10/10 | 158.0 ms | 113.9 ms | 196.5 ms | — | 28.1 ms | 8 | 100.0% | 7.04× | 100.0% | -1078 KiB |
| reader_page_turn | PASS | 10/10 | 48.9 ms | 16.0 ms | 49.0 ms | — | 0.6 ms | 2 | 100.0% | 2.00× | 100.0% | 823 KiB |
| close_book | PASS | 10/10 | 58.2 ms | 36.8 ms | 115.2 ms | — | 23.0 ms | 7 | 100.0% | 7.00× | 100.0% | 2101 KiB |
| open_quick_settings | PASS | 10/10 | 15.5 ms | 14.0 ms | 16.0 ms | — | 2.1 ms | 3 | 100.0% | 3.00× | 100.0% | 672 KiB |
| close_quick_settings | PASS | 10/10 | 15.5 ms | 12.1 ms | 16.0 ms | 14.9 ms | 0.3 ms | 2 | 100.0% | 2.00× | 100.0% | 117 KiB |
| repeated_nav | PASS | 2/2 | 333.9 ms | 333.9 ms | 333.9 ms | 94.6 ms | 474.4 ms | 10 | 100.0% | 10.00× | 85.9% | -8768 KiB |

</details>

# v4.4.2-beta1 · 2026-12-13

## What's Changed

- Kobo bluetooth fixes with HID/BTLE device
- Kindle 5.19+ bluetooth fixes
- Add Vivid color mode for color e-ink (General > Color)
- Enable OPDS plugin when ZenOPDS is enabled
- New device default settings adjustments
- Add option to ignore ComicInfo.xml in CBZ files, e.g. when Komga manages the metadata (Library > Books > Metadata)
- Show all previous release notes up to current version when updating
- Sort books by author first or last name in the library, folder, and collection sort menus
- Series groups sort among their author's books when sorting by author
- Navbar can be hidden by turning off every tab (Navbar > Tabs)
- Library font and size apply to sort, display mode, Stats, and OPDS menus
- Add book count and progress sort to library
- RTL in page browser when book/comic is RTL
- Fix: crash in font pickers with symbol fonts
- Fix: Tailscale plugin control button
- Fix: Tailscale control showed as on when it was not connected
- Fix: Reader top status bar not reappearing when hidden with bottom on startup
- Fix: Incognito mode timing out inside a book; it now ends when you return to the library
- Fix: Reader controls button labels stayed in the setup language after changing language
- Update pt_BR translations
- Update Spanish translations
- Polish Traditional Chinese (Taiwan) UI terminology

<details><summary>Benchmark</summary>

# ZenOS benchmark report

| | |
|---|---|
| generated | 2026-12-13T19:21:56Z |
| zenos_commit | ed7a050 |
| koreader | v2026.07 |
| host | linux x86_64 |
| corpus_version | 2 |

## Startup (hierarchical_2000, 3 restarts)

| Metric | First run (cold) | Restart median | Restart min–max |
|---|---:|---:|---:|
| Spawn → first screen (UI ready) | 452.1 ms | 364.1 ms | 352.5–368.5 ms |
| Spawn → library ready (restart + navigation) | 513.9 ms | 419.1 ms | 410.5–424.1 ms |
| Live Lua heap after library render | 14.6 MiB | 13.3 MiB | 13.2–13.3 MiB |

## ZenOS vs stock KOReader (median; ZenOS / stock, Δ = ZenOS − stock, + is slower/larger)

| Startup | ZenOS | Stock | Δ |
|---|---:|---:|---:|
| Restart → first screen | 364.1 ms | 248.0 ms | +116.2 ms |
| Restart → library | 419.1 ms | 289.7 ms | +129.4 ms |
| Heap after library render | 13.3 MiB | 8.1 MiB | +5.2 MiB |

| Scenario | flat_50 | flat_2000 | hierarchical_50 | hierarchical_2000 |
|---|---:|---:|---:|---:|
| start_to_home | 16.0 ms / — (—) | 16.0 ms / — (—) | 16.0 ms / — (—) | 16.0 ms / — (—) |
| home_to_library | 16.0 ms / 36.8 ms (-20.9 ms) | 16.0 ms / 84.4 ms (-68.4 ms) | 16.0 ms / 12.0 ms (+4.1 ms) | 16.1 ms / 12.0 ms (+4.0 ms) |
| library_first_render | 17.0 ms / 65.9 ms (-48.9 ms) | 20.9 ms / 45.4 ms (-24.5 ms) | 16.3 ms / 14.4 ms (+1.9 ms) | 15.4 ms / 14.4 ms (+1.0 ms) |
| library_sequential_paging | 15.3 ms / 27.9 ms (-12.6 ms) | 15.4 ms / 33.7 ms (-18.4 ms) | 12.1 ms / — (—) | 13.2 ms / 30.4 ms (-17.2 ms) |
| library_cached_paging | 11.8 ms / 23.7 ms (-12.0 ms) | 13.9 ms / 25.7 ms (-11.8 ms) | 11.3 ms / — (—) | 14.4 ms / 32.1 ms (-17.7 ms) |
| library_folder_enter | 13.0 ms / 27.5 ms (-14.5 ms) | 12.5 ms / 26.5 ms (-14.0 ms) | 15.0 ms / 21.6 ms (-6.7 ms) | 14.8 ms / 24.6 ms (-9.8 ms) |
| library_folder_back | 12.0 ms / 20.3 ms (-8.3 ms) | 20.2 ms / 44.0 ms (-23.9 ms) | 15.0 ms / 19.0 ms (-4.0 ms) | 13.5 ms / 21.5 ms (-8.0 ms) |
| change_sort_mode | 16.7 ms / 44.5 ms (-27.8 ms) | 78.9 ms / 94.2 ms (-15.4 ms) | 13.8 ms / 15.9 ms (-2.1 ms) | 12.8 ms / 12.4 ms (+0.4 ms) |
| open_book_minimal | 64.8 ms / 59.0 ms (+5.7 ms) | 109.4 ms / 106.3 ms (+3.1 ms) | 72.2 ms / 71.2 ms (+1.0 ms) | 100.8 ms / 62.1 ms (+38.8 ms) |
| open_book | 67.1 ms / 59.3 ms (+7.8 ms) | 113.3 ms / 104.0 ms (+9.3 ms) | 71.1 ms / 65.3 ms (+5.7 ms) | 100.3 ms / 61.3 ms (+39.1 ms) |
| reader_page_turn | 14.0 ms / 12.4 ms (+1.6 ms) | 13.5 ms / 14.1 ms (-0.6 ms) | 13.3 ms / 13.0 ms (+0.3 ms) | 15.0 ms / 12.7 ms (+2.3 ms) |
| close_book | 56.9 ms / 47.2 ms (+9.7 ms) | 33.6 ms / 59.7 ms (-26.1 ms) | 37.8 ms / 29.2 ms (+8.6 ms) | 35.6 ms / 56.7 ms (-21.1 ms) |
| open_quick_settings | 16.0 ms / 16.0 ms (+0.0 ms) | 16.0 ms / 15.5 ms (+0.5 ms) | 15.5 ms / 16.0 ms (-0.5 ms) | 16.0 ms / 16.0 ms (+0.0 ms) |
| close_quick_settings | 16.0 ms / 16.0 ms (+0.0 ms) | 16.0 ms / 16.0 ms (+0.0 ms) | 16.0 ms / 16.0 ms (-0.0 ms) | 16.0 ms / 16.0 ms (+0.0 ms) |
| repeated_nav | 188.5 ms / 206.2 ms (-17.7 ms) | 225.4 ms / 266.2 ms (-40.7 ms) | 174.1 ms / — (—) | 216.8 ms / 214.1 ms (+2.7 ms) |

| Heap post_stress_idle | flat_50 | flat_2000 | hierarchical_50 | hierarchical_2000 |
|---|---:|---:|---:|---:|
| ZenOS / stock | 16.3 MiB / 12.9 MiB (+3.4 MiB) | 20.3 MiB / 16.1 MiB (+4.2 MiB) | 15.9 MiB / 12.1 MiB (+3.8 MiB) | 20.6 MiB / 12.9 MiB (+7.7 MiB) |

## Scenario wall time (median, p10–p90)

| Scenario | flat_50 | flat_2000 | hierarchical_50 | hierarchical_2000 |
|---|---:|---:|---:|---:|
| start_to_home | 16.0 ms (13.0–16.1 ms) | 16.0 ms (13.0–18.7 ms) | 16.0 ms (15.0–16.0 ms) | 16.0 ms (11.8–16.0 ms) |
| home_to_library | 16.0 ms (15.0–16.1 ms) | 16.0 ms (15.0–16.1 ms) | 16.0 ms (15.0–16.1 ms) | 16.1 ms (15.0–16.1 ms) |
| library_first_render | 17.0 ms (15.4–22.4 ms) | 20.9 ms (18.9–26.2 ms) | 16.3 ms (14.5–19.4 ms) | 15.4 ms (13.4–16.4 ms) |
| library_sequential_paging | 15.3 ms (10.3–31.5 ms) | 15.4 ms (10.4–39.0 ms) | 12.1 ms (12.1–12.1 ms) | 13.2 ms (10.4–37.5 ms) |
| library_cached_paging | 11.8 ms (10.1–31.6 ms) | 13.9 ms (10.1–38.1 ms) | 11.3 ms (10.3–36.7 ms) | 14.4 ms (10.1–36.7 ms) |
| library_folder_enter | 13.0 ms (11.0–16.1 ms) | 12.5 ms (11.9–16.1 ms) | 15.0 ms (12.0–37.2 ms) | 14.8 ms (14.0–39.0 ms) |
| library_folder_back | 12.0 ms (11.1–15.1 ms) | 20.2 ms (15.0–41.6 ms) | 15.0 ms (11.1–16.0 ms) | 13.5 ms (11.0–16.0 ms) |
| change_sort_mode | 16.7 ms (14.4–31.3 ms) | 78.9 ms (70.8–111.2 ms) | 13.8 ms (11.9–37.2 ms) | 12.8 ms (11.3–36.4 ms) |
| open_book_minimal | 64.8 ms (63.1–67.9 ms) | 109.4 ms (77.5–114.7 ms) | 72.2 ms (67.4–76.5 ms) | 100.8 ms (70.7–107.3 ms) |
| open_book | 67.1 ms (64.4–68.4 ms) | 113.3 ms (109.0–116.8 ms) | 71.1 ms (66.7–98.6 ms) | 100.3 ms (67.6–115.6 ms) |
| reader_page_turn | 14.0 ms (11.3–38.2 ms) | 13.5 ms (12.0–16.0 ms) | 13.3 ms (12.6–16.0 ms) | 15.0 ms (12.7–16.0 ms) |
| close_book | 56.9 ms (54.5–60.4 ms) | 33.6 ms (33.0–39.4 ms) | 37.8 ms (30.3–68.9 ms) | 35.6 ms (32.9–40.5 ms) |
| open_quick_settings | 16.0 ms (12.0–20.0 ms) | 16.0 ms (12.0–16.0 ms) | 15.5 ms (12.0–16.0 ms) | 16.0 ms (14.0–16.0 ms) |
| close_quick_settings | 16.0 ms (15.0–16.0 ms) | 16.0 ms (14.9–16.0 ms) | 16.0 ms (15.0–16.0 ms) | 16.0 ms (15.0–16.0 ms) |
| repeated_nav | 188.5 ms (178.1–198.8 ms) | 225.4 ms (203.8–247.1 ms) | 174.1 ms (164.0–184.1 ms) | 216.8 ms (200.3–233.3 ms) |

## Memory checkpoints (forced-GC live Lua heap / RSS peak)

| Corpus | post_init_idle | post_library_render_idle | post_stress_idle |
|---|---:|---:|---:|
| flat_50 | 13.1 MiB / 196 MiB | 13.6 MiB / 213 MiB | 16.3 MiB / 255 MiB |
| flat_2000 | 15.1 MiB / 189 MiB | 18.0 MiB / 232 MiB | 20.3 MiB / 255 MiB |
| hierarchical_50 | 13.1 MiB / 184 MiB | 12.9 MiB / 202 MiB | 15.9 MiB / 242 MiB |
| hierarchical_2000 | 15.2 MiB / 189 MiB | 16.2 MiB / 211 MiB | 20.6 MiB / 252 MiB |

## flat_50

Run PASS; screen 1236×1648; 2 warm-ups + 10 measured; spawn → UI ready 790 ms

| Scenario | Status | n | Wall median | min | p90 | First paint | Action CPU | Refreshes | Unique dirty | Screen eq. | Actual unique | Heap Δ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| start_to_home | PASS | 10/10 | 16.0 ms | 13.0 ms | 16.1 ms | — | 0.2 ms | 2 | 100.0% | 2.00× | 100.0% | 348 KiB |
| home_to_library | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.1 ms | 15.1 ms | 0.5 ms | 2 | 100.0% | 2.00× | 100.0% | 846 KiB |
| library_first_render | PASS | 10/10 | 17.0 ms | 15.4 ms | 22.4 ms | 16.4 ms | 5.7 ms | 1 | 100.0% | 1.00× | 90.4% | 655 KiB |
| library_sequential_paging | PASS | 7/7 | 15.3 ms | 10.3 ms | 31.5 ms | 14.8 ms | 1.7 ms | 1 | 100.0% | 1.00× | 85.9% | 873 KiB |
| library_cached_paging | PASS | 30/30 | 11.8 ms | 9.4 ms | 31.6 ms | 11.3 ms | 1.3 ms | 1 | 100.0% | 1.00× | 85.9% | 379 KiB |
| library_folder_enter | PASS | 10/10 | 13.0 ms | 11.0 ms | 16.1 ms | 12.4 ms | 2.6 ms | 2 | 100.0% | 1.04× | 90.4% | 878 KiB |
| library_folder_back | PASS | 10/10 | 12.0 ms | 11.1 ms | 15.1 ms | 11.2 ms | 2.0 ms | 2 | 100.0% | 1.04× | 90.4% | 436 KiB |
| change_sort_mode | PASS | 10/10 | 16.7 ms | 14.4 ms | 31.3 ms | 15.9 ms | 5.6 ms | 2 | 100.0% | 2.00× | 90.4% | 1293 KiB |
| open_book_minimal | PASS | 10/10 | 64.8 ms | 63.1 ms | 67.9 ms | — | 24.0 ms | 0 | 0.0% | 0.00× | 0.0% | 727 KiB |
| open_book | PASS | 10/10 | 67.1 ms | 64.4 ms | 68.4 ms | — | 21.8 ms | 7 | 100.0% | 6.04× | 100.0% | 602 KiB |
| reader_page_turn | PASS | 10/10 | 14.0 ms | 11.3 ms | 38.2 ms | — | 0.4 ms | 1 | 100.0% | 1.00× | 100.0% | 793 KiB |
| close_book | PASS | 10/10 | 56.9 ms | 54.5 ms | 60.4 ms | — | 17.5 ms | 7 | 100.0% | 7.00× | 100.0% | -881 KiB |
| open_quick_settings | PASS | 10/10 | 16.0 ms | 12.0 ms | 20.0 ms | — | 1.9 ms | 3 | 100.0% | 3.00× | 100.0% | 504 KiB |
| close_quick_settings | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.0 ms | 15.2 ms | 0.2 ms | 2 | 100.0% | 2.00× | 100.0% | 137 KiB |
| repeated_nav | PASS | 2/2 | 188.5 ms | 178.1 ms | 198.8 ms | 45.1 ms | 312.7 ms | 10 | 100.0% | 10.00× | 85.9% | -8632 KiB |

## flat_2000

Run PASS; screen 1236×1648; 2 warm-ups + 10 measured; spawn → UI ready 448 ms

| Scenario | Status | n | Wall median | min | p90 | First paint | Action CPU | Refreshes | Unique dirty | Screen eq. | Actual unique | Heap Δ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| start_to_home | PASS | 10/10 | 16.0 ms | 13.0 ms | 18.7 ms | — | 0.3 ms | 2 | 100.0% | 2.00× | 100.0% | 461 KiB |
| home_to_library | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.1 ms | 15.1 ms | 0.6 ms | 2 | 100.0% | 2.00× | 100.0% | 372 KiB |
| library_first_render | PASS | 10/10 | 20.9 ms | 18.9 ms | 26.2 ms | 20.1 ms | 8.0 ms | 1 | 100.0% | 1.00× | 90.4% | 888 KiB |
| library_sequential_paging | PASS | 30/30 | 15.4 ms | 10.4 ms | 39.0 ms | 15.1 ms | 1.3 ms | 1 | 100.0% | 1.00× | 85.9% | 599 KiB |
| library_cached_paging | PASS | 30/30 | 13.9 ms | 9.7 ms | 38.1 ms | 12.2 ms | 1.2 ms | 1 | 100.0% | 1.00× | 85.9% | 384 KiB |
| library_folder_enter | PASS | 10/10 | 12.5 ms | 11.9 ms | 16.1 ms | 12.1 ms | 2.5 ms | 2 | 100.0% | 1.04× | 90.4% | 1117 KiB |
| library_folder_back | PASS | 10/10 | 20.2 ms | 15.0 ms | 41.6 ms | 15.3 ms | 5.1 ms | 2 | 100.0% | 1.04× | 90.4% | 673 KiB |
| change_sort_mode | PASS | 10/10 | 78.9 ms | 70.8 ms | 111.2 ms | 76.6 ms | 66.3 ms | 2 | 100.0% | 2.00× | 90.4% | -582 KiB |
| open_book_minimal | PASS | 10/10 | 109.4 ms | 77.5 ms | 114.7 ms | — | 24.0 ms | 0 | 0.0% | 0.00× | 0.0% | -3110 KiB |
| open_book | PASS | 10/10 | 113.3 ms | 109.0 ms | 116.8 ms | — | 24.4 ms | 7 | 100.0% | 6.04× | 100.0% | -2732 KiB |
| reader_page_turn | PASS | 10/10 | 13.5 ms | 12.0 ms | 16.0 ms | — | 0.5 ms | 1 | 100.0% | 1.00× | 100.0% | 678 KiB |
| close_book | PASS | 10/10 | 33.6 ms | 33.0 ms | 39.4 ms | — | 16.5 ms | 7 | 100.0% | 7.00× | 100.0% | 2262 KiB |
| open_quick_settings | PASS | 10/10 | 16.0 ms | 12.0 ms | 16.0 ms | — | 1.6 ms | 3 | 100.0% | 3.00× | 100.0% | 605 KiB |
| close_quick_settings | PASS | 10/10 | 16.0 ms | 14.9 ms | 16.0 ms | 15.2 ms | 0.1 ms | 2 | 100.0% | 2.00× | 100.0% | 230 KiB |
| repeated_nav | PASS | 2/2 | 225.4 ms | 203.8 ms | 247.1 ms | 57.0 ms | 358.6 ms | 10 | 100.0% | 10.00× | 85.9% | -5370 KiB |

## hierarchical_50

Run PASS; screen 1236×1648; 2 warm-ups + 10 measured; spawn → UI ready 423 ms; paging root `Fantasy`

| Scenario | Status | n | Wall median | min | p90 | First paint | Action CPU | Refreshes | Unique dirty | Screen eq. | Actual unique | Heap Δ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| start_to_home | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.0 ms | — | 0.2 ms | 2 | 100.0% | 2.00× | 100.0% | 506 KiB |
| home_to_library | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.1 ms | 15.1 ms | 0.6 ms | 2 | 100.0% | 2.00× | 100.0% | 453 KiB |
| library_first_render | PASS | 10/10 | 16.3 ms | 14.5 ms | 19.4 ms | 15.7 ms | 4.3 ms | 1 | 100.0% | 1.00× | 90.4% | 630 KiB |
| library_sequential_paging | PASS | 1/1 | 12.1 ms | 12.1 ms | 12.1 ms | 11.7 ms | 1.7 ms | 1 | 100.0% | 1.00× | 85.9% | 514 KiB |
| library_cached_paging | PASS | 30/30 | 11.3 ms | 10.3 ms | 36.7 ms | 10.5 ms | 1.2 ms | 1 | 100.0% | 1.00× | 85.9% | 728 KiB |
| library_folder_enter | PASS | 10/10 | 15.0 ms | 12.0 ms | 37.2 ms | 14.6 ms | 2.6 ms | 2 | 100.0% | 1.04× | 90.4% | 844 KiB |
| library_folder_back | PASS | 10/10 | 15.0 ms | 11.1 ms | 16.0 ms | 14.5 ms | 1.9 ms | 2 | 100.0% | 1.04× | 90.4% | 586 KiB |
| change_sort_mode | PASS | 10/10 | 13.8 ms | 11.9 ms | 37.2 ms | 13.4 ms | 2.4 ms | 2 | 100.0% | 2.00× | 90.4% | 700 KiB |
| open_book_minimal | PASS | 10/10 | 72.2 ms | 67.4 ms | 76.5 ms | — | 25.3 ms | 0 | 0.0% | 0.00× | 0.0% | -185 KiB |
| open_book | PASS | 10/10 | 71.1 ms | 66.7 ms | 98.6 ms | — | 25.4 ms | 7 | 100.0% | 6.04× | 100.0% | -78 KiB |
| reader_page_turn | PASS | 10/10 | 13.3 ms | 12.6 ms | 16.0 ms | — | 0.3 ms | 1 | 100.0% | 1.00× | 100.0% | 1040 KiB |
| close_book | PASS | 10/10 | 37.8 ms | 30.3 ms | 68.9 ms | — | 17.6 ms | 7 | 100.0% | 7.00× | 100.0% | 2278 KiB |
| open_quick_settings | PASS | 10/10 | 15.5 ms | 12.0 ms | 16.0 ms | — | 1.6 ms | 3 | 100.0% | 3.00× | 100.0% | 597 KiB |
| close_quick_settings | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.0 ms | 15.2 ms | 0.1 ms | 2 | 100.0% | 2.00× | 100.0% | 94 KiB |
| repeated_nav | PASS | 2/2 | 174.1 ms | 164.0 ms | 184.1 ms | 28.1 ms | 301.1 ms | 10 | 100.0% | 10.00× | 85.9% | 1464 KiB |

## hierarchical_2000

Run PASS; screen 1236×1648; 2 warm-ups + 10 measured; spawn → UI ready 444 ms; paging root `Fantasy`

| Scenario | Status | n | Wall median | min | p90 | First paint | Action CPU | Refreshes | Unique dirty | Screen eq. | Actual unique | Heap Δ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| start_to_home | PASS | 10/10 | 16.0 ms | 11.8 ms | 16.0 ms | — | 0.2 ms | 2 | 100.0% | 2.00× | 100.0% | 644 KiB |
| home_to_library | PASS | 10/10 | 16.1 ms | 15.0 ms | 16.1 ms | 15.2 ms | 0.5 ms | 2 | 100.0% | 2.00× | 100.0% | 526 KiB |
| library_first_render | PASS | 10/10 | 15.4 ms | 13.4 ms | 16.4 ms | 14.9 ms | 3.1 ms | 1 | 100.0% | 1.00× | 90.4% | 992 KiB |
| library_sequential_paging | PASS | 30/30 | 13.2 ms | 9.4 ms | 37.5 ms | 12.6 ms | 1.2 ms | 1 | 100.0% | 1.00× | 85.9% | 700 KiB |
| library_cached_paging | PASS | 30/30 | 14.4 ms | 10.0 ms | 36.7 ms | 13.9 ms | 1.0 ms | 1 | 100.0% | 1.00× | 85.9% | 716 KiB |
| library_folder_enter | PASS | 10/10 | 14.8 ms | 14.0 ms | 39.0 ms | 14.5 ms | 4.5 ms | 2 | 100.0% | 1.04× | 90.4% | 1375 KiB |
| library_folder_back | PASS | 10/10 | 13.5 ms | 11.0 ms | 16.0 ms | 12.7 ms | 1.6 ms | 2 | 100.0% | 1.04× | 90.4% | 846 KiB |
| change_sort_mode | PASS | 10/10 | 12.8 ms | 11.3 ms | 36.4 ms | 12.4 ms | 2.0 ms | 2 | 100.0% | 2.00× | 90.4% | 952 KiB |
| open_book_minimal | PASS | 10/10 | 100.8 ms | 70.7 ms | 107.3 ms | — | 25.6 ms | 0 | 0.0% | 0.00× | 0.0% | -2476 KiB |
| open_book | PASS | 10/10 | 100.3 ms | 67.6 ms | 115.6 ms | — | 25.3 ms | 7 | 100.0% | 6.04× | 100.0% | -1691 KiB |
| reader_page_turn | PASS | 10/10 | 15.0 ms | 12.7 ms | 16.0 ms | — | 0.6 ms | 1 | 100.0% | 1.00× | 100.0% | 753 KiB |
| close_book | PASS | 10/10 | 35.6 ms | 32.9 ms | 40.5 ms | — | 17.5 ms | 7 | 100.0% | 7.00× | 100.0% | 2437 KiB |
| open_quick_settings | PASS | 10/10 | 16.0 ms | 14.0 ms | 16.0 ms | — | 1.6 ms | 3 | 100.0% | 3.00× | 100.0% | 597 KiB |
| close_quick_settings | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.0 ms | 15.3 ms | 0.2 ms | 2 | 100.0% | 2.00× | 100.0% | 179 KiB |
| repeated_nav | PASS | 2/2 | 216.8 ms | 200.3 ms | 233.3 ms | 49.9 ms | 347.2 ms | 10 | 100.0% | 10.00× | 85.9% | -5569 KiB |

</details>

# v4.4.1-beta1 · 2026-12-05

## What's Changed

- Kindle: choose between Kindle HID Passthrough and Zen Bluetooth on startup when the passthrough is installed

<details><summary>Benchmark</summary>

# ZenOS benchmark report

| | |
|---|---|
| generated | 2026-12-05T19:06:57Z |
| zenos_commit | d5568a0 |
| koreader | v2026.07 |
| host | linux x86_64 |
| corpus_version | 2 |

## Startup (hierarchical_2000, 3 restarts)

| Metric | First run (cold) | Restart median | Restart min–max |
|---|---:|---:|---:|
| Spawn → first screen (UI ready) | 498.1 ms | 363.4 ms | 357.3–396.8 ms |
| Spawn → library ready (restart + navigation) | 571.0 ms | 443.9 ms | 416.4–464.0 ms |
| Live Lua heap after library render | 14.0 MiB | 13.1 MiB | 12.9–13.2 MiB |

## ZenOS vs stock KOReader (median; ZenOS / stock, Δ = ZenOS − stock, + is slower/larger)

| Startup | ZenOS | Stock | Δ |
|---|---:|---:|---:|
| Restart → first screen | 363.4 ms | 252.2 ms | +111.2 ms |
| Restart → library | 443.9 ms | 298.2 ms | +145.7 ms |
| Heap after library render | 13.1 MiB | 8.1 MiB | +5.0 MiB |

| Scenario | flat_50 | flat_2000 | hierarchical_50 | hierarchical_2000 |
|---|---:|---:|---:|---:|
| start_to_home | 16.5 ms / — (—) | 15.0 ms / — (—) | 16.0 ms / — (—) | 15.6 ms / — (—) |
| home_to_library | 16.1 ms / 20.1 ms (-4.0 ms) | 16.1 ms / 79.6 ms (-63.5 ms) | 16.0 ms / 13.6 ms (+2.5 ms) | 16.0 ms / 13.0 ms (+3.0 ms) |
| library_first_render | 18.3 ms / 17.4 ms (+0.9 ms) | 24.3 ms / 69.0 ms (-44.7 ms) | 16.5 ms / 12.6 ms (+3.9 ms) | 16.9 ms / 14.5 ms (+2.4 ms) |
| library_sequential_paging | 11.6 ms / 57.2 ms (-45.6 ms) | 15.4 ms / 50.6 ms (-35.1 ms) | 17.0 ms / — (—) | 15.4 ms / 50.6 ms (-35.2 ms) |
| library_cached_paging | 15.5 ms / 34.0 ms (-18.6 ms) | 13.1 ms / 35.5 ms (-22.3 ms) | 15.4 ms / — (—) | 15.5 ms / 50.2 ms (-34.7 ms) |
| library_folder_enter | 14.1 ms / 27.9 ms (-13.9 ms) | 13.0 ms / 31.4 ms (-18.5 ms) | 14.1 ms / 27.9 ms (-13.9 ms) | 19.6 ms / 32.5 ms (-12.9 ms) |
| library_folder_back | 14.0 ms / 36.9 ms (-22.9 ms) | 17.2 ms / 65.0 ms (-47.8 ms) | 15.0 ms / 30.5 ms (-15.5 ms) | 13.0 ms / 31.5 ms (-18.5 ms) |
| change_sort_mode | 21.4 ms / 69.1 ms (-47.8 ms) | 129.0 ms / 150.4 ms (-21.4 ms) | 14.5 ms / 16.0 ms (-1.5 ms) | 14.5 ms / 16.5 ms (-2.0 ms) |
| open_book_minimal | 151.6 ms / 110.0 ms (+41.6 ms) | 149.3 ms / 116.7 ms (+32.7 ms) | 128.3 ms / 70.5 ms (+57.8 ms) | 149.0 ms / 111.0 ms (+38.0 ms) |
| open_book | 157.3 ms / 102.2 ms (+55.1 ms) | 151.6 ms / 117.5 ms (+34.1 ms) | 150.6 ms / 96.8 ms (+53.9 ms) | 147.3 ms / 103.4 ms (+43.9 ms) |
| reader_page_turn | 13.3 ms / 13.0 ms (+0.3 ms) | 13.1 ms / 14.5 ms (-1.4 ms) | 13.3 ms / 14.0 ms (-0.7 ms) | 15.2 ms / 11.9 ms (+3.3 ms) |
| close_book | 46.0 ms / 49.8 ms (-3.9 ms) | 43.6 ms / 110.4 ms (-66.9 ms) | 42.1 ms / 51.6 ms (-9.5 ms) | 106.4 ms / 47.2 ms (+59.2 ms) |
| open_quick_settings | 16.0 ms / 16.0 ms (+0.1 ms) | 15.0 ms / 16.0 ms (-0.9 ms) | 15.9 ms / 16.0 ms (-0.1 ms) | 16.0 ms / 16.0 ms (+0.0 ms) |
| close_quick_settings | 16.0 ms / 16.0 ms (-0.0 ms) | 16.0 ms / 16.0 ms (-0.0 ms) | 16.0 ms / 16.0 ms (+0.0 ms) | 15.5 ms / 16.0 ms (-0.5 ms) |
| repeated_nav | 307.2 ms / 251.9 ms (+55.3 ms) | 333.7 ms / 262.2 ms (+71.5 ms) | 286.4 ms / — (—) | 340.2 ms / 243.8 ms (+96.3 ms) |

| Heap post_stress_idle | flat_50 | flat_2000 | hierarchical_50 | hierarchical_2000 |
|---|---:|---:|---:|---:|
| ZenOS / stock | 15.8 MiB / 12.6 MiB (+3.3 MiB) | 20.4 MiB / 16.3 MiB (+4.2 MiB) | 16.9 MiB / 11.8 MiB (+5.1 MiB) | 19.9 MiB / 12.7 MiB (+7.2 MiB) |

## Scenario wall time (median, p10–p90)

| Scenario | flat_50 | flat_2000 | hierarchical_50 | hierarchical_2000 |
|---|---:|---:|---:|---:|
| start_to_home | 16.5 ms (13.0–31.9 ms) | 15.0 ms (12.0–16.1 ms) | 16.0 ms (15.0–16.1 ms) | 15.6 ms (13.0–16.0 ms) |
| home_to_library | 16.1 ms (15.0–16.1 ms) | 16.1 ms (15.0–17.1 ms) | 16.0 ms (15.0–16.1 ms) | 16.0 ms (15.0–16.0 ms) |
| library_first_render | 18.3 ms (16.7–22.9 ms) | 24.3 ms (19.6–26.3 ms) | 16.5 ms (14.5–17.5 ms) | 16.9 ms (14.5–19.5 ms) |
| library_sequential_paging | 11.6 ms (11.5–50.3 ms) | 15.4 ms (10.0–58.2 ms) | 17.0 ms (17.0–17.0 ms) | 15.4 ms (11.0–58.6 ms) |
| library_cached_paging | 15.5 ms (10.7–54.4 ms) | 13.1 ms (10.0–56.2 ms) | 15.4 ms (10.9–45.2 ms) | 15.5 ms (10.5–61.7 ms) |
| library_folder_enter | 14.1 ms (13.0–47.5 ms) | 13.0 ms (12.0–51.9 ms) | 14.1 ms (12.0–18.0 ms) | 19.6 ms (13.5–71.2 ms) |
| library_folder_back | 14.0 ms (13.0–16.1 ms) | 17.2 ms (15.5–21.6 ms) | 15.0 ms (10.0–46.9 ms) | 13.0 ms (12.0–69.2 ms) |
| change_sort_mode | 21.4 ms (17.5–61.3 ms) | 129.0 ms (114.2–193.7 ms) | 14.5 ms (12.9–49.9 ms) | 14.5 ms (11.5–66.9 ms) |
| open_book_minimal | 151.6 ms (100.5–161.0 ms) | 149.3 ms (115.4–191.9 ms) | 128.3 ms (78.5–155.5 ms) | 149.0 ms (112.7–189.4 ms) |
| open_book | 157.3 ms (99.6–168.2 ms) | 151.6 ms (114.8–194.1 ms) | 150.6 ms (101.6–159.2 ms) | 147.3 ms (112.0–178.8 ms) |
| reader_page_turn | 13.3 ms (11.6–16.0 ms) | 13.1 ms (12.0–16.0 ms) | 13.3 ms (12.0–16.0 ms) | 15.2 ms (12.0–16.0 ms) |
| close_book | 46.0 ms (36.8–105.3 ms) | 43.6 ms (39.7–104.7 ms) | 42.1 ms (37.2–56.6 ms) | 106.4 ms (35.2–119.8 ms) |
| open_quick_settings | 16.0 ms (13.0–17.1 ms) | 15.0 ms (12.0–19.8 ms) | 15.9 ms (13.0–16.0 ms) | 16.0 ms (15.0–16.1 ms) |
| close_quick_settings | 16.0 ms (14.9–16.0 ms) | 16.0 ms (15.0–16.0 ms) | 16.0 ms (15.0–16.0 ms) | 15.5 ms (12.0–16.0 ms) |
| repeated_nav | 307.2 ms (301.1–313.3 ms) | 333.7 ms (319.2–348.2 ms) | 286.4 ms (284.0–288.9 ms) | 340.2 ms (334.3–346.0 ms) |

## Memory checkpoints (forced-GC live Lua heap / RSS peak)

| Corpus | post_init_idle | post_library_render_idle | post_stress_idle |
|---|---:|---:|---:|
| flat_50 | 13.1 MiB / 196 MiB | 13.6 MiB / 212 MiB | 15.8 MiB / 251 MiB |
| flat_2000 | 14.6 MiB / 189 MiB | 17.6 MiB / 231 MiB | 20.4 MiB / 249 MiB |
| hierarchical_50 | 13.0 MiB / 184 MiB | 12.6 MiB / 201 MiB | 16.9 MiB / 242 MiB |
| hierarchical_2000 | 14.6 MiB / 189 MiB | 14.4 MiB / 208 MiB | 19.9 MiB / 246 MiB |

## flat_50

Run PASS; screen 1236×1648; 2 warm-ups + 10 measured; spawn → UI ready 1.59 s

| Scenario | Status | n | Wall median | min | p90 | First paint | Action CPU | Refreshes | Unique dirty | Screen eq. | Actual unique | Heap Δ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| start_to_home | PASS | 10/10 | 16.5 ms | 13.0 ms | 31.9 ms | — | 0.3 ms | 2 | 100.0% | 2.00× | 100.0% | 313 KiB |
| home_to_library | PASS | 10/10 | 16.1 ms | 15.0 ms | 16.1 ms | 15.1 ms | 0.6 ms | 2 | 100.0% | 2.00× | 100.0% | 635 KiB |
| library_first_render | PASS | 10/10 | 18.3 ms | 16.7 ms | 22.9 ms | 17.3 ms | 5.9 ms | 1 | 100.0% | 1.00× | 90.4% | 614 KiB |
| library_sequential_paging | PASS | 7/7 | 11.6 ms | 11.5 ms | 50.3 ms | 11.3 ms | 2.1 ms | 1 | 100.0% | 1.00× | 85.9% | 358 KiB |
| library_cached_paging | PASS | 30/30 | 15.5 ms | 10.0 ms | 54.4 ms | 15.1 ms | 1.6 ms | 1 | 100.0% | 1.00× | 85.9% | 361 KiB |
| library_folder_enter | PASS | 10/10 | 14.1 ms | 13.0 ms | 47.5 ms | 12.8 ms | 3.1 ms | 2 | 100.0% | 1.04× | 90.4% | 606 KiB |
| library_folder_back | PASS | 10/10 | 14.0 ms | 13.0 ms | 16.1 ms | 13.2 ms | 2.7 ms | 2 | 100.0% | 1.04× | 90.4% | 429 KiB |
| change_sort_mode | PASS | 10/10 | 21.4 ms | 17.5 ms | 61.3 ms | 18.1 ms | 7.5 ms | 2 | 100.0% | 2.00× | 90.4% | 1140 KiB |
| open_book_minimal | PASS | 10/10 | 151.6 ms | 100.5 ms | 161.0 ms | — | 26.4 ms | 0 | 0.0% | 0.00× | 0.0% | -2980 KiB |
| open_book | PASS | 10/10 | 157.3 ms | 99.6 ms | 168.2 ms | — | 26.0 ms | 7 | 100.0% | 6.04× | 100.0% | -2900 KiB |
| reader_page_turn | PASS | 10/10 | 13.3 ms | 11.6 ms | 16.0 ms | — | 0.7 ms | 1 | 100.0% | 1.00× | 100.0% | 904 KiB |
| close_book | PASS | 10/10 | 46.0 ms | 36.8 ms | 105.3 ms | — | 21.4 ms | 7 | 100.0% | 7.00× | 100.0% | 2261 KiB |
| open_quick_settings | PASS | 10/10 | 16.0 ms | 13.0 ms | 17.1 ms | — | 2.6 ms | 3 | 100.0% | 3.00× | 100.0% | 738 KiB |
| close_quick_settings | PASS | 10/10 | 16.0 ms | 14.9 ms | 16.0 ms | 15.0 ms | 0.3 ms | 2 | 100.0% | 2.00× | 100.0% | 121 KiB |
| repeated_nav | PASS | 2/2 | 307.2 ms | 301.1 ms | 313.3 ms | 64.9 ms | 450.1 ms | 10 | 100.0% | 10.00× | 85.9% | -8028 KiB |

## flat_2000

Run PASS; screen 1236×1648; 2 warm-ups + 10 measured; spawn → UI ready 571 ms

| Scenario | Status | n | Wall median | min | p90 | First paint | Action CPU | Refreshes | Unique dirty | Screen eq. | Actual unique | Heap Δ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| start_to_home | PASS | 10/10 | 15.0 ms | 12.0 ms | 16.1 ms | — | 0.4 ms | 2 | 100.0% | 2.00× | 100.0% | 379 KiB |
| home_to_library | PASS | 10/10 | 16.1 ms | 15.0 ms | 17.1 ms | 15.3 ms | 0.6 ms | 2 | 100.0% | 2.00× | 100.0% | 354 KiB |
| library_first_render | PASS | 10/10 | 24.3 ms | 19.6 ms | 26.3 ms | 22.5 ms | 9.3 ms | 1 | 100.0% | 1.00× | 90.4% | 920 KiB |
| library_sequential_paging | PASS | 30/30 | 15.4 ms | 9.7 ms | 58.2 ms | 13.8 ms | 1.3 ms | 1 | 100.0% | 1.00× | 85.9% | 542 KiB |
| library_cached_paging | PASS | 30/30 | 13.1 ms | 9.4 ms | 56.2 ms | 12.2 ms | 1.5 ms | 1 | 100.0% | 1.00× | 85.9% | 305 KiB |
| library_folder_enter | PASS | 10/10 | 13.0 ms | 12.0 ms | 51.9 ms | 12.2 ms | 2.8 ms | 2 | 100.0% | 1.04× | 90.4% | 665 KiB |
| library_folder_back | PASS | 10/10 | 17.2 ms | 15.5 ms | 21.6 ms | 16.4 ms | 6.4 ms | 2 | 100.0% | 1.04× | 90.4% | 634 KiB |
| change_sort_mode | PASS | 10/10 | 129.0 ms | 114.2 ms | 193.7 ms | 126.1 ms | 115.9 ms | 2 | 100.0% | 2.00× | 90.4% | 943 KiB |
| open_book_minimal | PASS | 10/10 | 149.3 ms | 115.4 ms | 191.9 ms | — | 27.0 ms | 0 | 0.0% | 0.00× | 0.0% | -1256 KiB |
| open_book | PASS | 10/10 | 151.6 ms | 114.8 ms | 194.1 ms | — | 27.4 ms | 7 | 100.0% | 6.04× | 100.0% | -1184 KiB |
| reader_page_turn | PASS | 10/10 | 13.1 ms | 12.0 ms | 16.0 ms | — | 0.5 ms | 1 | 100.0% | 1.00× | 100.0% | 979 KiB |
| close_book | PASS | 10/10 | 43.6 ms | 39.7 ms | 104.7 ms | — | 21.5 ms | 7 | 100.0% | 7.00× | 100.0% | 2142 KiB |
| open_quick_settings | PASS | 10/10 | 15.0 ms | 12.0 ms | 19.8 ms | — | 2.2 ms | 3 | 100.0% | 3.00× | 100.0% | 417 KiB |
| close_quick_settings | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.0 ms | 15.2 ms | 0.3 ms | 2 | 100.0% | 2.00× | 100.0% | 175 KiB |
| repeated_nav | PASS | 2/2 | 333.7 ms | 319.2 ms | 348.2 ms | 62.2 ms | 484.6 ms | 10 | 100.0% | 10.00× | 85.9% | -2860 KiB |

## hierarchical_50

Run PASS; screen 1236×1648; 2 warm-ups + 10 measured; spawn → UI ready 444 ms; paging root `Fantasy`

| Scenario | Status | n | Wall median | min | p90 | First paint | Action CPU | Refreshes | Unique dirty | Screen eq. | Actual unique | Heap Δ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| start_to_home | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.1 ms | — | 0.3 ms | 2 | 100.0% | 2.00× | 100.0% | 438 KiB |
| home_to_library | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.1 ms | 15.2 ms | 0.8 ms | 2 | 100.0% | 2.00× | 100.0% | 283 KiB |
| library_first_render | PASS | 10/10 | 16.5 ms | 14.5 ms | 17.5 ms | 15.9 ms | 4.9 ms | 1 | 100.0% | 1.00× | 90.4% | 1126 KiB |
| library_sequential_paging | PASS | 1/1 | 17.0 ms | 17.0 ms | 17.0 ms | 16.2 ms | 2.1 ms | 1 | 100.0% | 1.00× | 85.9% | 1041 KiB |
| library_cached_paging | PASS | 30/30 | 15.4 ms | 9.7 ms | 45.2 ms | 15.2 ms | 1.3 ms | 1 | 100.0% | 1.00× | 85.9% | 464 KiB |
| library_folder_enter | PASS | 10/10 | 14.1 ms | 12.0 ms | 18.0 ms | 13.6 ms | 3.2 ms | 2 | 100.0% | 1.04× | 90.4% | 761 KiB |
| library_folder_back | PASS | 10/10 | 15.0 ms | 10.0 ms | 46.9 ms | 14.8 ms | 1.6 ms | 2 | 100.0% | 1.04× | 90.4% | 325 KiB |
| change_sort_mode | PASS | 10/10 | 14.5 ms | 12.9 ms | 49.9 ms | 13.7 ms | 3.5 ms | 2 | 100.0% | 2.00× | 90.4% | 499 KiB |
| open_book_minimal | PASS | 10/10 | 128.3 ms | 78.5 ms | 155.5 ms | — | 26.1 ms | 0 | 0.0% | 0.00× | 0.0% | -2945 KiB |
| open_book | PASS | 10/10 | 150.6 ms | 101.6 ms | 159.2 ms | — | 26.5 ms | 7 | 100.0% | 6.04× | 100.0% | -2485 KiB |
| reader_page_turn | PASS | 10/10 | 13.3 ms | 12.0 ms | 16.0 ms | — | 0.6 ms | 1 | 100.0% | 1.00× | 100.0% | 1064 KiB |
| close_book | PASS | 10/10 | 42.1 ms | 37.2 ms | 56.6 ms | — | 21.0 ms | 7 | 100.0% | 7.00× | 100.0% | 2368 KiB |
| open_quick_settings | PASS | 10/10 | 15.9 ms | 13.0 ms | 16.0 ms | — | 2.0 ms | 3 | 100.0% | 3.00× | 100.0% | 685 KiB |
| close_quick_settings | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.0 ms | 15.1 ms | 0.3 ms | 2 | 100.0% | 2.00× | 100.0% | 216 KiB |
| repeated_nav | PASS | 2/2 | 286.4 ms | 284.0 ms | 288.9 ms | 81.7 ms | 431.2 ms | 10 | 100.0% | 10.00× | 85.9% | -10900 KiB |

## hierarchical_2000

Run PASS; screen 1236×1648; 2 warm-ups + 10 measured; spawn → UI ready 492 ms; paging root `Fantasy`

| Scenario | Status | n | Wall median | min | p90 | First paint | Action CPU | Refreshes | Unique dirty | Screen eq. | Actual unique | Heap Δ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| start_to_home | PASS | 10/10 | 15.6 ms | 13.0 ms | 16.0 ms | — | 0.3 ms | 2 | 100.0% | 2.00× | 100.0% | 433 KiB |
| home_to_library | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.0 ms | 15.1 ms | 0.7 ms | 2 | 100.0% | 2.00× | 100.0% | 490 KiB |
| library_first_render | PASS | 10/10 | 16.9 ms | 14.5 ms | 19.5 ms | 16.4 ms | 5.1 ms | 1 | 100.0% | 1.00× | 90.4% | 708 KiB |
| library_sequential_paging | PASS | 30/30 | 15.4 ms | 10.5 ms | 58.6 ms | 13.4 ms | 1.5 ms | 1 | 100.0% | 1.00× | 85.9% | 421 KiB |
| library_cached_paging | PASS | 30/30 | 15.5 ms | 10.4 ms | 61.7 ms | 14.5 ms | 1.3 ms | 1 | 100.0% | 1.00× | 85.9% | 463 KiB |
| library_folder_enter | PASS | 10/10 | 19.6 ms | 13.5 ms | 71.2 ms | 16.7 ms | 7.1 ms | 2 | 100.0% | 1.04× | 90.4% | 1297 KiB |
| library_folder_back | PASS | 10/10 | 13.0 ms | 12.0 ms | 69.2 ms | 12.1 ms | 1.9 ms | 2 | 100.0% | 1.04× | 90.4% | 469 KiB |
| change_sort_mode | PASS | 10/10 | 14.5 ms | 11.5 ms | 66.9 ms | 14.2 ms | 3.0 ms | 2 | 100.0% | 2.00× | 90.4% | 500 KiB |
| open_book_minimal | PASS | 10/10 | 149.0 ms | 112.7 ms | 189.4 ms | — | 27.1 ms | 0 | 0.0% | 0.00× | 0.0% | -1373 KiB |
| open_book | PASS | 10/10 | 147.3 ms | 112.0 ms | 178.8 ms | — | 27.5 ms | 7 | 100.0% | 6.04× | 100.0% | -1757 KiB |
| reader_page_turn | PASS | 10/10 | 15.2 ms | 12.0 ms | 16.0 ms | — | 0.7 ms | 1 | 100.0% | 1.00× | 100.0% | 1074 KiB |
| close_book | PASS | 10/10 | 106.4 ms | 35.2 ms | 119.8 ms | — | 20.9 ms | 7 | 100.0% | 7.00× | 100.0% | 284 KiB |
| open_quick_settings | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.1 ms | — | 2.1 ms | 3 | 100.0% | 3.00× | 100.0% | 640 KiB |
| close_quick_settings | PASS | 10/10 | 15.5 ms | 12.0 ms | 16.0 ms | 14.8 ms | 0.5 ms | 2 | 100.0% | 2.00× | 100.0% | 113 KiB |
| repeated_nav | PASS | 2/2 | 340.2 ms | 334.3 ms | 346.0 ms | 125.8 ms | 487.8 ms | 10 | 100.0% | 10.00× | 85.9% | -11312 KiB |

</details>

# v4.4.0-beta2 · 2026-12-05

## What's Changed

- Add Reading Wrapped (Extras > Reading wrapped)
- Add Bluetooth mapping (General > Bluetooth)
- Android: map remote, keyboard, and controller buttons (General > Map buttons)
- Add updated Battery page (General > Battery)
- Add updated Stats page
- Add option to hide wifi/bluetooth connection alerts (General > Advanced)
- Add text size for cover badges and the opening banner (Library > Appearance > Covers > Badges)
- Add back invert image option to Reader Controls
- Improve performance of stats page
- Allow batch deleting annotations
- Make books settings 'set as default' apply globally (previously opened books)
- Library opens faster: the listing is kept when switching tabs
- Plugins can add books to the Authors, Series, Languages, and Tags views
- CBZ books show title, author, series, tags, and description from their ComicInfo.xml
- AI Dictionary plugin actions show in the highlight menu (Reader > Highlight / Lookup > Show AI Dictionary)
- Setup guide: set the interface font size and the reading font for every book, with a live preview (About > Setup Guide) setting as default from inside a book also applies to all books
- Setup guide: automatic scaling resets custom font sizes so ZenOS sizes text for your screen, e.g. on low-DPI devices
- Page browser: tap the page number text above the slider to jump to a page
- Fix: crash on Android when opening a footnote popup
- Fix: long press did nothing on plugin buttons (Launcher, Controls) and in the plugin and KOReader menus they open
- Fix: icon badges not centered if using a different font than default
- Fix: page arrows sat too high in the book strip controls
- Fix: crash on Kindle when a Wi-Fi scan ran right after waking the device

<details><summary>Benchmark</summary>

# ZenOS benchmark report

| | |
|---|---|
| generated | 2026-12-05T01:18:39Z |
| zenos_commit | c44a36d |
| koreader | v2026.07 |
| host | linux x86_64 |
| corpus_version | 2 |

## Startup (hierarchical_2000, 3 restarts)

| Metric | First run (cold) | Restart median | Restart min–max |
|---|---:|---:|---:|
| Spawn → first screen (UI ready) | 425.3 ms | 334.7 ms | 332.5–350.3 ms |
| Spawn → library ready (restart + navigation) | 481.5 ms | 380.5 ms | 379.8–397.9 ms |
| Live Lua heap after library render | 14.1 MiB | 13.1 MiB | 13.0–13.1 MiB |

## ZenOS vs stock KOReader (median; ZenOS / stock, Δ = ZenOS − stock, + is slower/larger)

| Startup | ZenOS | Stock | Δ |
|---|---:|---:|---:|
| Restart → first screen | 334.7 ms | 232.2 ms | +102.5 ms |
| Restart → library | 380.5 ms | 267.9 ms | +112.6 ms |
| Heap after library render | 13.1 MiB | 8.1 MiB | +5.0 MiB |

| Scenario | flat_50 | flat_2000 | hierarchical_50 | hierarchical_2000 |
|---|---:|---:|---:|---:|
| start_to_home | 16.0 ms / — (—) | 15.5 ms / — (—) | 16.0 ms / — (—) | 16.0 ms / — (—) |
| home_to_library | 16.0 ms / 34.2 ms (-18.2 ms) | 16.0 ms / 50.9 ms (-34.9 ms) | 16.0 ms / 14.0 ms (+2.0 ms) | 16.0 ms / 12.7 ms (+3.3 ms) |
| library_first_render | 19.6 ms / 76.4 ms (-56.9 ms) | 20.6 ms / 44.8 ms (-24.2 ms) | 16.3 ms / 15.4 ms (+0.9 ms) | 16.4 ms / 15.9 ms (+0.5 ms) |
| library_sequential_paging | 12.3 ms / 50.0 ms (-37.7 ms) | 12.1 ms / 31.3 ms (-19.3 ms) | 11.5 ms / — (—) | 11.6 ms / 28.4 ms (-16.7 ms) |
| library_cached_paging | 12.0 ms / 23.6 ms (-11.6 ms) | 11.5 ms / 23.3 ms (-11.8 ms) | 11.9 ms / — (—) | 10.5 ms / 32.0 ms (-21.4 ms) |
| library_folder_enter | 12.5 ms / 24.4 ms (-11.9 ms) | 14.0 ms / 23.3 ms (-9.3 ms) | 11.4 ms / 20.8 ms (-9.4 ms) | 16.0 ms / 23.4 ms (-7.4 ms) |
| library_folder_back | 12.3 ms / 17.0 ms (-4.7 ms) | 15.3 ms / 41.0 ms (-25.7 ms) | 11.5 ms / 17.6 ms (-6.0 ms) | 14.5 ms / 18.5 ms (-4.0 ms) |
| change_sort_mode | 16.4 ms / 44.7 ms (-28.3 ms) | 78.9 ms / 85.6 ms (-6.8 ms) | 11.6 ms / 16.4 ms (-4.8 ms) | 14.4 ms / 14.2 ms (+0.2 ms) |
| open_book_minimal | 67.4 ms / 59.0 ms (+8.4 ms) | 75.9 ms / 70.2 ms (+5.7 ms) | 66.7 ms / 68.9 ms (-2.2 ms) | 72.1 ms / 60.3 ms (+11.8 ms) |
| open_book | 64.8 ms / 62.3 ms (+2.5 ms) | 77.1 ms / 66.9 ms (+10.2 ms) | 64.0 ms / 64.7 ms (-0.7 ms) | 70.9 ms / 61.3 ms (+9.7 ms) |
| reader_page_turn | 13.0 ms / 12.0 ms (+1.0 ms) | 12.3 ms / 15.0 ms (-2.7 ms) | 15.0 ms / 13.0 ms (+2.0 ms) | 13.0 ms / 12.0 ms (+1.0 ms) |
| close_book | 56.8 ms / 39.8 ms (+17.0 ms) | 34.8 ms / 55.5 ms (-20.7 ms) | 57.1 ms / 30.9 ms (+26.3 ms) | 57.6 ms / 40.0 ms (+17.6 ms) |
| open_quick_settings | 15.5 ms / 15.5 ms (+0.0 ms) | 16.0 ms / 15.5 ms (+0.5 ms) | 16.0 ms / 15.5 ms (+0.5 ms) | 16.0 ms / 15.5 ms (+0.5 ms) |
| close_quick_settings | 16.0 ms / 16.0 ms (+0.0 ms) | 16.0 ms / 16.0 ms (-0.0 ms) | 16.0 ms / 16.0 ms (+0.0 ms) | 16.0 ms / 16.0 ms (-0.0 ms) |
| repeated_nav | 189.1 ms / 191.7 ms (-2.6 ms) | 218.0 ms / 198.9 ms (+19.0 ms) | 167.7 ms / — (—) | 201.8 ms / 191.1 ms (+10.7 ms) |

| Heap post_stress_idle | flat_50 | flat_2000 | hierarchical_50 | hierarchical_2000 |
|---|---:|---:|---:|---:|
| ZenOS / stock | 16.4 MiB / 12.8 MiB (+3.7 MiB) | 19.7 MiB / 15.9 MiB (+3.8 MiB) | 16.5 MiB / 11.3 MiB (+5.2 MiB) | 18.5 MiB / 12.9 MiB (+5.7 MiB) |

## Scenario wall time (median, p10–p90)

| Scenario | flat_50 | flat_2000 | hierarchical_50 | hierarchical_2000 |
|---|---:|---:|---:|---:|
| start_to_home | 16.0 ms (13.0–16.0 ms) | 15.5 ms (13.0–16.0 ms) | 16.0 ms (15.0–16.0 ms) | 16.0 ms (13.0–16.0 ms) |
| home_to_library | 16.0 ms (15.0–16.0 ms) | 16.0 ms (15.0–16.1 ms) | 16.0 ms (15.0–16.0 ms) | 16.0 ms (15.0–16.0 ms) |
| library_first_render | 19.6 ms (15.4–29.9 ms) | 20.6 ms (17.3–105.5 ms) | 16.3 ms (14.5–18.4 ms) | 16.4 ms (13.4–17.4 ms) |
| library_sequential_paging | 12.3 ms (11.3–32.8 ms) | 12.1 ms (10.4–35.9 ms) | 11.5 ms (11.5–11.5 ms) | 11.6 ms (10.4–34.1 ms) |
| library_cached_paging | 12.0 ms (10.4–32.4 ms) | 11.5 ms (10.1–34.8 ms) | 11.9 ms (9.4–31.9 ms) | 10.5 ms (9.4–33.9 ms) |
| library_folder_enter | 12.5 ms (11.0–30.0 ms) | 14.0 ms (11.0–34.7 ms) | 11.4 ms (11.0–15.1 ms) | 16.0 ms (14.0–35.6 ms) |
| library_folder_back | 12.3 ms (11.2–32.8 ms) | 15.3 ms (14.0–39.2 ms) | 11.5 ms (10.0–29.2 ms) | 14.5 ms (10.6–36.1 ms) |
| change_sort_mode | 16.4 ms (14.1–31.2 ms) | 78.9 ms (74.3–105.8 ms) | 11.6 ms (10.4–32.2 ms) | 14.4 ms (10.4–37.5 ms) |
| open_book_minimal | 67.4 ms (63.8–70.0 ms) | 75.9 ms (69.3–101.7 ms) | 66.7 ms (63.8–69.2 ms) | 72.1 ms (69.7–96.0 ms) |
| open_book | 64.8 ms (62.6–69.1 ms) | 77.1 ms (70.9–99.5 ms) | 64.0 ms (62.9–67.6 ms) | 70.9 ms (66.5–99.0 ms) |
| reader_page_turn | 13.0 ms (11.9–36.4 ms) | 12.3 ms (11.6–15.0 ms) | 15.0 ms (11.5–35.1 ms) | 13.0 ms (12.0–14.0 ms) |
| close_book | 56.8 ms (28.9–62.1 ms) | 34.8 ms (28.8–57.1 ms) | 57.1 ms (53.3–61.0 ms) | 57.6 ms (31.4–64.0 ms) |
| open_quick_settings | 15.5 ms (12.0–30.9 ms) | 16.0 ms (12.0–16.0 ms) | 16.0 ms (13.0–16.0 ms) | 16.0 ms (12.0–16.1 ms) |
| close_quick_settings | 16.0 ms (14.9–17.0 ms) | 16.0 ms (14.9–16.0 ms) | 16.0 ms (15.0–16.0 ms) | 16.0 ms (15.0–16.0 ms) |
| repeated_nav | 189.1 ms (175.8–202.4 ms) | 218.0 ms (201.9–234.0 ms) | 167.7 ms (163.2–172.1 ms) | 201.8 ms (186.1–217.4 ms) |

## Memory checkpoints (forced-GC live Lua heap / RSS peak)

| Corpus | post_init_idle | post_library_render_idle | post_stress_idle |
|---|---:|---:|---:|
| flat_50 | 13.1 MiB / 196 MiB | 13.5 MiB / 212 MiB | 16.4 MiB / 257 MiB |
| flat_2000 | 14.5 MiB / 187 MiB | 17.8 MiB / 224 MiB | 19.7 MiB / 251 MiB |
| hierarchical_50 | 13.0 MiB / 184 MiB | 12.8 MiB / 202 MiB | 16.5 MiB / 244 MiB |
| hierarchical_2000 | 14.6 MiB / 190 MiB | 14.5 MiB / 209 MiB | 18.5 MiB / 252 MiB |

## flat_50

Run PASS; screen 1236×1648; 2 warm-ups + 10 measured; spawn → UI ready 1.37 s

| Scenario | Status | n | Wall median | min | p90 | First paint | Action CPU | Refreshes | Unique dirty | Screen eq. | Actual unique | Heap Δ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| start_to_home | PASS | 10/10 | 16.0 ms | 13.0 ms | 16.0 ms | — | 0.2 ms | 2 | 100.0% | 2.00× | 100.0% | 546 KiB |
| home_to_library | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.0 ms | 15.1 ms | 0.4 ms | 2 | 100.0% | 2.00× | 100.0% | 926 KiB |
| library_first_render | PASS | 10/10 | 19.6 ms | 15.4 ms | 29.9 ms | 16.8 ms | 5.1 ms | 1 | 100.0% | 1.00× | 90.4% | 685 KiB |
| library_sequential_paging | PASS | 7/7 | 12.3 ms | 11.3 ms | 32.8 ms | 12.2 ms | 1.7 ms | 1 | 100.0% | 1.00× | 85.9% | 895 KiB |
| library_cached_paging | PASS | 30/30 | 12.0 ms | 10.2 ms | 32.4 ms | 10.8 ms | 1.4 ms | 1 | 100.0% | 1.00× | 85.9% | 476 KiB |
| library_folder_enter | PASS | 10/10 | 12.5 ms | 11.0 ms | 30.0 ms | 12.3 ms | 2.5 ms | 2 | 100.0% | 1.04× | 90.4% | 454 KiB |
| library_folder_back | PASS | 10/10 | 12.3 ms | 11.2 ms | 32.8 ms | 11.9 ms | 2.0 ms | 2 | 100.0% | 1.04× | 90.4% | 424 KiB |
| change_sort_mode | PASS | 10/10 | 16.4 ms | 14.1 ms | 31.2 ms | 15.2 ms | 5.3 ms | 2 | 100.0% | 2.00× | 90.4% | 1320 KiB |
| open_book_minimal | PASS | 10/10 | 67.4 ms | 63.8 ms | 70.0 ms | — | 23.8 ms | 0 | 0.0% | 0.00× | 0.0% | 616 KiB |
| open_book | PASS | 10/10 | 64.8 ms | 62.6 ms | 69.1 ms | — | 24.3 ms | 7 | 100.0% | 6.04× | 100.0% | 684 KiB |
| reader_page_turn | PASS | 10/10 | 13.0 ms | 11.9 ms | 36.4 ms | — | 0.4 ms | 1 | 100.0% | 1.00× | 100.0% | 1014 KiB |
| close_book | PASS | 10/10 | 56.8 ms | 28.9 ms | 62.1 ms | — | 16.8 ms | 7 | 100.0% | 7.00× | 100.0% | -684 KiB |
| open_quick_settings | PASS | 10/10 | 15.5 ms | 12.0 ms | 30.9 ms | 30.9 ms | 1.5 ms | 3 | 100.0% | 3.00× | 100.0% | 880 KiB |
| close_quick_settings | PASS | 10/10 | 16.0 ms | 14.9 ms | 17.0 ms | 14.4 ms | 0.2 ms | 2 | 100.0% | 2.00× | 100.0% | 1049 KiB |
| repeated_nav | PASS | 2/2 | 189.1 ms | 175.8 ms | 202.4 ms | 46.3 ms | 314.8 ms | 10 | 100.0% | 10.00× | 85.9% | -7318 KiB |

## flat_2000

Run PASS; screen 1236×1648; 2 warm-ups + 10 measured; spawn → UI ready 439 ms

| Scenario | Status | n | Wall median | min | p90 | First paint | Action CPU | Refreshes | Unique dirty | Screen eq. | Actual unique | Heap Δ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| start_to_home | PASS | 10/10 | 15.5 ms | 13.0 ms | 16.0 ms | — | 0.2 ms | 2 | 100.0% | 2.00× | 100.0% | 766 KiB |
| home_to_library | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.1 ms | 15.2 ms | 0.5 ms | 2 | 100.0% | 2.00× | 100.0% | 351 KiB |
| library_first_render | PASS | 10/10 | 20.6 ms | 17.3 ms | 105.5 ms | 19.7 ms | 7.7 ms | 1 | 100.0% | 1.00× | 90.4% | 863 KiB |
| library_sequential_paging | PASS | 30/30 | 12.1 ms | 10.3 ms | 35.9 ms | 11.6 ms | 1.6 ms | 1 | 100.0% | 1.00× | 85.9% | 717 KiB |
| library_cached_paging | PASS | 30/30 | 11.5 ms | 9.5 ms | 34.8 ms | 11.1 ms | 1.3 ms | 1 | 100.0% | 1.00× | 85.9% | 346 KiB |
| library_folder_enter | PASS | 10/10 | 14.0 ms | 11.0 ms | 34.7 ms | 12.6 ms | 2.0 ms | 2 | 100.0% | 1.04× | 90.4% | 590 KiB |
| library_folder_back | PASS | 10/10 | 15.3 ms | 14.0 ms | 39.2 ms | 14.4 ms | 4.4 ms | 2 | 100.0% | 1.04× | 90.4% | 687 KiB |
| change_sort_mode | PASS | 10/10 | 78.9 ms | 74.3 ms | 105.8 ms | 77.2 ms | 67.6 ms | 2 | 100.0% | 2.00× | 90.4% | -1017 KiB |
| open_book_minimal | PASS | 10/10 | 75.9 ms | 69.3 ms | 101.7 ms | — | 23.8 ms | 0 | 0.0% | 0.00× | 0.0% | -1562 KiB |
| open_book | PASS | 10/10 | 77.1 ms | 70.9 ms | 99.5 ms | — | 24.0 ms | 7 | 100.0% | 6.04× | 100.0% | -292 KiB |
| reader_page_turn | PASS | 10/10 | 12.3 ms | 11.6 ms | 15.0 ms | — | 0.3 ms | 1 | 100.0% | 1.00× | 100.0% | 1112 KiB |
| close_book | PASS | 10/10 | 34.8 ms | 28.8 ms | 57.1 ms | — | 15.2 ms | 7 | 100.0% | 7.00× | 100.0% | 2376 KiB |
| open_quick_settings | PASS | 10/10 | 16.0 ms | 12.0 ms | 16.0 ms | — | 1.3 ms | 3 | 100.0% | 3.00× | 100.0% | 630 KiB |
| close_quick_settings | PASS | 10/10 | 16.0 ms | 14.9 ms | 16.0 ms | 15.3 ms | 0.1 ms | 2 | 100.0% | 2.00× | 100.0% | 192 KiB |
| repeated_nav | PASS | 2/2 | 218.0 ms | 201.9 ms | 234.0 ms | 50.3 ms | 341.0 ms | 10 | 100.0% | 10.00× | 85.9% | -7512 KiB |

## hierarchical_50

Run PASS; screen 1236×1648; 2 warm-ups + 10 measured; spawn → UI ready 399 ms; paging root `Fantasy`

| Scenario | Status | n | Wall median | min | p90 | First paint | Action CPU | Refreshes | Unique dirty | Screen eq. | Actual unique | Heap Δ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| start_to_home | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.0 ms | — | 0.2 ms | 2 | 100.0% | 2.00× | 100.0% | 722 KiB |
| home_to_library | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.0 ms | 15.3 ms | 0.5 ms | 2 | 100.0% | 2.00× | 100.0% | 566 KiB |
| library_first_render | PASS | 10/10 | 16.3 ms | 14.5 ms | 18.4 ms | 15.4 ms | 5.1 ms | 1 | 100.0% | 1.00× | 90.4% | 637 KiB |
| library_sequential_paging | PASS | 1/1 | 11.5 ms | 11.5 ms | 11.5 ms | 11.0 ms | 1.7 ms | 1 | 100.0% | 1.00× | 85.9% | 645 KiB |
| library_cached_paging | PASS | 30/30 | 11.9 ms | 9.4 ms | 31.9 ms | 11.5 ms | 1.0 ms | 1 | 100.0% | 1.00× | 85.9% | 423 KiB |
| library_folder_enter | PASS | 10/10 | 11.4 ms | 11.0 ms | 15.1 ms | 11.0 ms | 2.1 ms | 2 | 100.0% | 1.04× | 90.4% | 768 KiB |
| library_folder_back | PASS | 10/10 | 11.5 ms | 10.0 ms | 29.2 ms | 11.3 ms | 1.6 ms | 2 | 100.0% | 1.04× | 90.4% | 539 KiB |
| change_sort_mode | PASS | 10/10 | 11.6 ms | 10.4 ms | 32.2 ms | 11.1 ms | 2.1 ms | 2 | 100.0% | 2.00× | 90.4% | 707 KiB |
| open_book_minimal | PASS | 10/10 | 66.7 ms | 63.8 ms | 69.2 ms | — | 24.0 ms | 0 | 0.0% | 0.00× | 0.0% | 856 KiB |
| open_book | PASS | 10/10 | 64.0 ms | 62.9 ms | 67.6 ms | — | 24.0 ms | 7 | 100.0% | 6.04× | 100.0% | 516 KiB |
| reader_page_turn | PASS | 10/10 | 15.0 ms | 11.5 ms | 35.1 ms | — | 0.4 ms | 1 | 100.0% | 1.00× | 100.0% | 1019 KiB |
| close_book | PASS | 10/10 | 57.1 ms | 53.3 ms | 61.0 ms | — | 16.6 ms | 7 | 100.0% | 7.00× | 100.0% | -966 KiB |
| open_quick_settings | PASS | 10/10 | 16.0 ms | 13.0 ms | 16.0 ms | — | 1.2 ms | 3 | 100.0% | 3.00× | 100.0% | 716 KiB |
| close_quick_settings | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.0 ms | 15.0 ms | 0.3 ms | 2 | 100.0% | 2.00× | 100.0% | 697 KiB |
| repeated_nav | PASS | 2/2 | 167.7 ms | 163.2 ms | 172.1 ms | 23.0 ms | 289.2 ms | 10 | 100.0% | 10.00× | 85.9% | -59 KiB |

## hierarchical_2000

Run PASS; screen 1236×1648; 2 warm-ups + 10 measured; spawn → UI ready 443 ms; paging root `Fantasy`

| Scenario | Status | n | Wall median | min | p90 | First paint | Action CPU | Refreshes | Unique dirty | Screen eq. | Actual unique | Heap Δ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| start_to_home | PASS | 10/10 | 16.0 ms | 13.0 ms | 16.0 ms | — | 0.1 ms | 2 | 100.0% | 2.00× | 100.0% | 898 KiB |
| home_to_library | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.0 ms | 15.1 ms | 0.5 ms | 2 | 100.0% | 2.00× | 100.0% | 783 KiB |
| library_first_render | PASS | 10/10 | 16.4 ms | 13.4 ms | 17.4 ms | 15.9 ms | 5.2 ms | 1 | 100.0% | 1.00× | 90.4% | 593 KiB |
| library_sequential_paging | PASS | 30/30 | 11.6 ms | 9.9 ms | 34.1 ms | 11.1 ms | 1.3 ms | 1 | 100.0% | 1.00× | 85.9% | 607 KiB |
| library_cached_paging | PASS | 30/30 | 10.5 ms | 9.4 ms | 33.9 ms | 10.0 ms | 1.0 ms | 1 | 100.0% | 1.00× | 85.9% | 597 KiB |
| library_folder_enter | PASS | 10/10 | 16.0 ms | 14.0 ms | 35.6 ms | 15.0 ms | 4.6 ms | 2 | 100.0% | 1.04× | 90.4% | 1628 KiB |
| library_folder_back | PASS | 10/10 | 14.5 ms | 10.6 ms | 36.1 ms | 13.9 ms | 1.4 ms | 2 | 100.0% | 1.04× | 90.4% | 911 KiB |
| change_sort_mode | PASS | 10/10 | 14.4 ms | 10.4 ms | 37.5 ms | 13.8 ms | 2.1 ms | 2 | 100.0% | 2.00× | 90.4% | 740 KiB |
| open_book_minimal | PASS | 10/10 | 72.1 ms | 69.7 ms | 96.0 ms | — | 24.4 ms | 0 | 0.0% | 0.00× | 0.0% | -116 KiB |
| open_book | PASS | 10/10 | 70.9 ms | 66.5 ms | 99.0 ms | — | 22.6 ms | 7 | 100.0% | 6.04× | 100.0% | -304 KiB |
| reader_page_turn | PASS | 10/10 | 13.0 ms | 12.0 ms | 14.0 ms | — | 0.5 ms | 1 | 100.0% | 1.00× | 100.0% | 1175 KiB |
| close_book | PASS | 10/10 | 57.6 ms | 31.4 ms | 64.0 ms | — | 17.0 ms | 7 | 100.0% | 7.00× | 100.0% | -212 KiB |
| open_quick_settings | PASS | 10/10 | 16.0 ms | 12.0 ms | 16.1 ms | — | 1.4 ms | 3 | 100.0% | 3.00× | 100.0% | 558 KiB |
| close_quick_settings | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.0 ms | 15.2 ms | 0.1 ms | 2 | 100.0% | 2.00× | 100.0% | 366 KiB |
| repeated_nav | PASS | 2/2 | 201.8 ms | 186.1 ms | 217.4 ms | 44.8 ms | 319.9 ms | 10 | 100.0% | 10.00× | 85.9% | -12423 KiB |

</details>

# v4.4.0-beta1 · 2026-12-03

## What's Changed

- Add Reading Wrapped (Extras > Reading wrapped)
- Add Bluetooth mapping (General > Bluetooth)
- Add updated Battery page (General > Battery)
- Add updated Stats page
- Add option to hide wifi/bluetooth connection alerts (General > Advanced)
- Add text size for cover badges and the opening banner (Library > Appearance > Covers > Badges)
- Add back invert image option to Reader Controls
- Make books settings 'set as default' apply globally (previously opened books)
- Library opens faster: the listing is kept when switching tabs
- Plugins can add books to the Authors, Series, Languages, and Tags views
- CBZ books show title, author, series, tags, and description from their ComicInfo.xml
- AI Dictionary plugin actions show in the highlight menu (Reader > Highlight / Lookup > Show AI Dictionary)
- Setup guide: set the interface font size and the reading font for every book, with a live preview (About > Setup Guide)
- Setup guide: automatic scaling resets custom font sizes so ZenOS sizes text for your screen, e.g. on low-DPI devices
- Page browser: tap the page number text above the slider to jump to a page
- Fix: crash on Android when opening a footnote popup
- Fix: long press did nothing on plugin buttons (Launcher, Controls) and in the plugin and KOReader menus they open
- Fix: icon badges not centered if using a different font than default
- Fix: page arrows sat too high in the book strip controls

<details><summary>Benchmark</summary>

# ZenOS benchmark report

| | |
|---|---|
| generated | 2026-12-03T21:02:56Z |
| zenos_commit | 1ba627c |
| koreader | v2026.07 |
| host | linux x86_64 |
| corpus_version | 2 |

## Startup (hierarchical_2000, 3 restarts)

| Metric | First run (cold) | Restart median | Restart min–max |
|---|---:|---:|---:|
| Spawn → first screen (UI ready) | 612.1 ms | 476.1 ms | 469.1–495.5 ms |
| Spawn → library ready (restart + navigation) | 684.4 ms | 547.8 ms | 540.4–562.7 ms |
| Live Lua heap after library render | 14.9 MiB | 13.2 MiB | 13.0–13.3 MiB |

## ZenOS vs stock KOReader (median; ZenOS / stock, Δ = ZenOS − stock, + is slower/larger)

| Startup | ZenOS | Stock | Δ |
|---|---:|---:|---:|
| Restart → first screen | 476.1 ms | 320.6 ms | +155.5 ms |
| Restart → library | 547.8 ms | 375.4 ms | +172.5 ms |
| Heap after library render | 13.2 MiB | 8.1 MiB | +5.1 MiB |

| Scenario | flat_50 | flat_2000 | hierarchical_50 | hierarchical_2000 |
|---|---:|---:|---:|---:|
| start_to_home | 17.0 ms / — (—) | 16.1 ms / — (—) | 16.0 ms / — (—) | 15.5 ms / — (—) |
| home_to_library | 16.1 ms / 51.4 ms (-35.4 ms) | 16.0 ms / 78.7 ms (-62.6 ms) | 15.2 ms / 16.5 ms (-1.4 ms) | 16.0 ms / 16.0 ms (-0.0 ms) |
| library_first_render | 25.0 ms / 23.8 ms (+1.2 ms) | 30.2 ms / 75.2 ms (-45.1 ms) | 21.3 ms / 15.4 ms (+5.8 ms) | 21.3 ms / 16.3 ms (+5.0 ms) |
| library_sequential_paging | 16.3 ms / 59.9 ms (-43.6 ms) | 15.2 ms / 62.6 ms (-47.4 ms) | 36.8 ms / — (—) | 16.0 ms / 59.7 ms (-43.7 ms) |
| library_cached_paging | 15.5 ms / 41.2 ms (-25.7 ms) | 15.1 ms / 43.3 ms (-28.2 ms) | 15.3 ms / — (—) | 15.3 ms / 64.7 ms (-49.4 ms) |
| library_folder_enter | 19.5 ms / 37.7 ms (-18.1 ms) | 22.7 ms / 27.7 ms (-5.0 ms) | 17.1 ms / 37.1 ms (-20.0 ms) | 21.5 ms / 41.9 ms (-20.3 ms) |
| library_folder_back | 17.7 ms / 21.0 ms (-3.3 ms) | 25.1 ms / 70.6 ms (-45.5 ms) | 15.0 ms / 26.6 ms (-11.5 ms) | 18.0 ms / 44.0 ms (-26.0 ms) |
| change_sort_mode | 28.6 ms / 82.3 ms (-53.7 ms) | 145.8 ms / 149.1 ms (-3.3 ms) | 21.0 ms / 15.4 ms (+5.6 ms) | 16.3 ms / 16.2 ms (+0.1 ms) |
| open_book_minimal | 119.0 ms / 74.4 ms (+44.6 ms) | 131.6 ms / 98.1 ms (+33.5 ms) | 114.4 ms / 75.8 ms (+38.6 ms) | 123.4 ms / 100.0 ms (+23.5 ms) |
| open_book | 121.8 ms / 77.1 ms (+44.6 ms) | 134.7 ms / 94.2 ms (+40.5 ms) | 117.2 ms / 74.2 ms (+43.0 ms) | 126.3 ms / 100.7 ms (+25.6 ms) |
| reader_page_turn | 15.1 ms / 15.4 ms (-0.4 ms) | 15.4 ms / 16.0 ms (-0.6 ms) | 15.1 ms / 15.0 ms (+0.1 ms) | 15.9 ms / 15.0 ms (+0.9 ms) |
| close_book | 48.8 ms / 53.4 ms (-4.6 ms) | 50.7 ms / 120.6 ms (-69.9 ms) | 54.4 ms / 49.0 ms (+5.4 ms) | 52.0 ms / 54.0 ms (-2.0 ms) |
| open_quick_settings | 16.0 ms / 14.5 ms (+1.5 ms) | 16.0 ms / 15.5 ms (+0.5 ms) | 15.5 ms / 15.0 ms (+0.5 ms) | 15.5 ms / 16.0 ms (-0.5 ms) |
| close_quick_settings | 16.0 ms / 17.5 ms (-1.5 ms) | 15.5 ms / 16.0 ms (-0.5 ms) | 16.0 ms / 16.0 ms (+0.0 ms) | 15.0 ms / 16.0 ms (-1.0 ms) |
| repeated_nav | 227.9 ms / 253.7 ms (-25.8 ms) | 283.5 ms / 239.8 ms (+43.7 ms) | 193.4 ms / — (—) | 206.4 ms / 253.5 ms (-47.2 ms) |

| Heap post_stress_idle | flat_50 | flat_2000 | hierarchical_50 | hierarchical_2000 |
|---|---:|---:|---:|---:|
| ZenOS / stock | 16.3 MiB / 12.8 MiB (+3.5 MiB) | 19.9 MiB / 15.7 MiB (+4.2 MiB) | 17.1 MiB / 11.5 MiB (+5.5 MiB) | 19.9 MiB / 12.9 MiB (+7.0 MiB) |

## Scenario wall time (median, p10–p90)

| Scenario | flat_50 | flat_2000 | hierarchical_50 | hierarchical_2000 |
|---|---:|---:|---:|---:|
| start_to_home | 17.0 ms (14.5–24.8 ms) | 16.1 ms (15.0–19.0 ms) | 16.0 ms (15.0–17.0 ms) | 15.5 ms (15.0–18.0 ms) |
| home_to_library | 16.1 ms (15.0–16.1 ms) | 16.0 ms (15.0–16.1 ms) | 15.2 ms (14.1–16.0 ms) | 16.0 ms (15.0–16.1 ms) |
| library_first_render | 25.0 ms (22.6–32.8 ms) | 30.2 ms (27.6–34.2 ms) | 21.3 ms (18.9–26.3 ms) | 21.3 ms (18.2–23.3 ms) |
| library_sequential_paging | 16.3 ms (15.3–37.0 ms) | 15.2 ms (13.3–38.4 ms) | 36.8 ms (36.8–36.8 ms) | 16.0 ms (14.1–37.2 ms) |
| library_cached_paging | 15.5 ms (14.1–34.3 ms) | 15.1 ms (14.0–39.9 ms) | 15.3 ms (14.2–34.9 ms) | 15.3 ms (13.8–38.0 ms) |
| library_folder_enter | 19.5 ms (16.0–37.8 ms) | 22.7 ms (18.9–45.8 ms) | 17.1 ms (15.1–36.4 ms) | 21.5 ms (17.0–34.6 ms) |
| library_folder_back | 17.7 ms (17.0–37.7 ms) | 25.1 ms (21.2–53.3 ms) | 15.0 ms (14.0–36.0 ms) | 18.0 ms (15.0–47.3 ms) |
| change_sort_mode | 28.6 ms (20.1–46.4 ms) | 145.8 ms (132.6–180.8 ms) | 21.0 ms (16.2–38.4 ms) | 16.3 ms (15.2–40.9 ms) |
| open_book_minimal | 119.0 ms (114.1–121.4 ms) | 131.6 ms (123.3–139.8 ms) | 114.4 ms (106.3–119.9 ms) | 123.4 ms (91.7–131.8 ms) |
| open_book | 121.8 ms (114.4–126.3 ms) | 134.7 ms (113.0–139.7 ms) | 117.2 ms (109.3–122.6 ms) | 126.3 ms (120.0–132.7 ms) |
| reader_page_turn | 15.1 ms (14.9–16.0 ms) | 15.4 ms (15.0–16.0 ms) | 15.1 ms (15.0–16.3 ms) | 15.9 ms (15.0–16.3 ms) |
| close_book | 48.8 ms (43.5–58.8 ms) | 50.7 ms (47.5–57.1 ms) | 54.4 ms (47.3–57.4 ms) | 52.0 ms (46.7–59.6 ms) |
| open_quick_settings | 16.0 ms (15.0–18.0 ms) | 16.0 ms (13.0–18.0 ms) | 15.5 ms (14.1–16.1 ms) | 15.5 ms (13.9–16.0 ms) |
| close_quick_settings | 16.0 ms (15.0–16.0 ms) | 15.5 ms (14.0–16.0 ms) | 16.0 ms (15.9–16.0 ms) | 15.0 ms (14.0–16.1 ms) |
| repeated_nav | 227.9 ms (205.4–250.3 ms) | 283.5 ms (283.5–283.5 ms) | 193.4 ms (186.2–200.7 ms) | 206.4 ms (205.7–207.0 ms) |

## Memory checkpoints (forced-GC live Lua heap / RSS peak)

| Corpus | post_init_idle | post_library_render_idle | post_stress_idle |
|---|---:|---:|---:|
| flat_50 | 13.3 MiB / 191 MiB | 13.5 MiB / 205 MiB | 16.3 MiB / 248 MiB |
| flat_2000 | 14.6 MiB / 186 MiB | 17.7 MiB / 225 MiB | 19.9 MiB / 249 MiB |
| hierarchical_50 | 13.1 MiB / 181 MiB | 14.2 MiB / 200 MiB | 17.1 MiB / 237 MiB |
| hierarchical_2000 | 14.4 MiB / 186 MiB | 15.7 MiB / 206 MiB | 19.9 MiB / 249 MiB |

## flat_50

Run PASS; screen 1236×1648; 2 warm-ups + 10 measured; spawn → UI ready 7.37 s

| Scenario | Status | n | Wall median | min | p90 | First paint | Action CPU | Refreshes | Unique dirty | Screen eq. | Actual unique | Heap Δ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| start_to_home | PASS | 10/10 | 17.0 ms | 14.5 ms | 24.8 ms | — | 0.3 ms | 2 | 100.0% | 2.00× | 100.0% | 603 KiB |
| home_to_library | PASS | 10/10 | 16.1 ms | 15.0 ms | 16.1 ms | 15.2 ms | 1.0 ms | 2 | 100.0% | 2.00× | 100.0% | 102 KiB |
| library_first_render | PASS | 10/10 | 25.0 ms | 22.6 ms | 32.8 ms | 23.7 ms | 7.9 ms | 1 | 100.0% | 1.00× | 90.4% | 631 KiB |
| library_sequential_paging | PASS | 7/7 | 16.3 ms | 15.3 ms | 37.0 ms | 15.4 ms | 2.6 ms | 1 | 100.0% | 1.00× | 85.9% | 615 KiB |
| library_cached_paging | PASS | 30/30 | 15.5 ms | 13.9 ms | 34.3 ms | 14.5 ms | 1.9 ms | 1 | 100.0% | 1.00× | 85.9% | 357 KiB |
| library_folder_enter | PASS | 10/10 | 19.5 ms | 16.0 ms | 37.8 ms | 17.1 ms | 4.1 ms | 2 | 100.0% | 1.04× | 90.4% | 396 KiB |
| library_folder_back | PASS | 10/10 | 17.7 ms | 17.0 ms | 37.7 ms | 16.7 ms | 3.3 ms | 2 | 100.0% | 1.04× | 90.4% | 488 KiB |
| change_sort_mode | PASS | 10/10 | 28.6 ms | 20.1 ms | 46.4 ms | 26.0 ms | 10.5 ms | 2 | 100.0% | 2.00× | 90.4% | 1057 KiB |
| open_book_minimal | PASS | 10/10 | 119.0 ms | 114.1 ms | 121.4 ms | — | 32.1 ms | 0 | 0.0% | 0.00× | 0.0% | -2535 KiB |
| open_book | PASS | 10/10 | 121.8 ms | 114.4 ms | 126.3 ms | — | 32.8 ms | 7 | 100.0% | 6.04× | 100.0% | -2344 KiB |
| reader_page_turn | PASS | 10/10 | 15.1 ms | 14.9 ms | 16.0 ms | — | 0.5 ms | 1 | 100.0% | 1.00× | 100.0% | 402 KiB |
| close_book | PASS | 10/10 | 48.8 ms | 43.5 ms | 58.8 ms | — | 25.6 ms | 7 | 100.0% | 7.00× | 100.0% | 2316 KiB |
| open_quick_settings | PASS | 10/10 | 16.0 ms | 15.0 ms | 18.0 ms | — | 2.4 ms | 3 | 100.0% | 3.00× | 100.0% | 519 KiB |
| close_quick_settings | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.0 ms | 15.1 ms | 0.2 ms | 2 | 100.0% | 2.00× | 100.0% | 188 KiB |
| repeated_nav | PASS | 2/2 | 227.9 ms | 205.4 ms | 250.3 ms | 57.3 ms | 425.5 ms | 10 | 100.0% | 10.00× | 85.9% | 214 KiB |

## flat_2000

Run PASS; screen 1236×1648; 2 warm-ups + 10 measured; spawn → UI ready 626 ms

| Scenario | Status | n | Wall median | min | p90 | First paint | Action CPU | Refreshes | Unique dirty | Screen eq. | Actual unique | Heap Δ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| start_to_home | PASS | 10/10 | 16.1 ms | 15.0 ms | 19.0 ms | — | 0.4 ms | 2 | 100.0% | 2.00× | 100.0% | 149 KiB |
| home_to_library | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.1 ms | 15.1 ms | 0.6 ms | 2 | 100.0% | 2.00× | 100.0% | 688 KiB |
| library_first_render | PASS | 10/10 | 30.2 ms | 27.6 ms | 34.2 ms | 28.1 ms | 11.4 ms | 1 | 100.0% | 1.00× | 90.4% | 889 KiB |
| library_sequential_paging | PASS | 30/30 | 15.2 ms | 13.3 ms | 38.4 ms | 14.2 ms | 1.8 ms | 1 | 100.0% | 1.00× | 85.9% | 354 KiB |
| library_cached_paging | PASS | 30/30 | 15.1 ms | 13.5 ms | 39.9 ms | 14.1 ms | 1.7 ms | 1 | 100.0% | 1.00× | 85.9% | 334 KiB |
| library_folder_enter | PASS | 10/10 | 22.7 ms | 18.9 ms | 45.8 ms | 19.5 ms | 4.3 ms | 2 | 100.0% | 1.04× | 90.4% | 652 KiB |
| library_folder_back | PASS | 10/10 | 25.1 ms | 21.2 ms | 53.3 ms | 21.8 ms | 7.0 ms | 2 | 100.0% | 1.04× | 90.4% | 632 KiB |
| change_sort_mode | PASS | 10/10 | 145.8 ms | 132.6 ms | 180.8 ms | 143.3 ms | 129.0 ms | 2 | 100.0% | 2.00× | 90.4% | 898 KiB |
| open_book_minimal | PASS | 10/10 | 131.6 ms | 123.3 ms | 139.8 ms | — | 32.7 ms | 0 | 0.0% | 0.00× | 0.0% | -2886 KiB |
| open_book | PASS | 10/10 | 134.7 ms | 113.0 ms | 139.7 ms | — | 32.3 ms | 7 | 100.0% | 6.04× | 100.0% | -2888 KiB |
| reader_page_turn | PASS | 10/10 | 15.4 ms | 15.0 ms | 16.0 ms | — | 0.4 ms | 1 | 100.0% | 1.00× | 100.0% | 547 KiB |
| close_book | PASS | 10/10 | 50.7 ms | 47.5 ms | 57.1 ms | — | 26.8 ms | 7 | 100.0% | 7.00× | 100.0% | 2374 KiB |
| open_quick_settings | PASS | 10/10 | 16.0 ms | 13.0 ms | 18.0 ms | — | 2.6 ms | 3 | 100.0% | 3.00× | 100.0% | 438 KiB |
| close_quick_settings | PASS | 10/10 | 15.5 ms | 14.0 ms | 16.0 ms | 15.0 ms | 0.2 ms | 2 | 100.0% | 2.00× | 100.0% | 175 KiB |
| repeated_nav | PASS | 2/2 | 283.5 ms | 283.5 ms | 283.5 ms | 91.8 ms | 487.3 ms | 10 | 100.0% | 10.00× | 85.9% | -13938 KiB |

## hierarchical_50

Run PASS; screen 1236×1648; 2 warm-ups + 10 measured; spawn → UI ready 577 ms; paging root `Fantasy`

| Scenario | Status | n | Wall median | min | p90 | First paint | Action CPU | Refreshes | Unique dirty | Screen eq. | Actual unique | Heap Δ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| start_to_home | PASS | 10/10 | 16.0 ms | 15.0 ms | 17.0 ms | — | 0.3 ms | 2 | 100.0% | 2.00× | 100.0% | 545 KiB |
| home_to_library | PASS | 10/10 | 15.2 ms | 14.1 ms | 16.0 ms | 14.9 ms | 0.7 ms | 2 | 100.0% | 2.00× | 100.0% | 362 KiB |
| library_first_render | PASS | 10/10 | 21.3 ms | 18.9 ms | 26.3 ms | 21.0 ms | 7.1 ms | 1 | 100.0% | 1.00× | 90.4% | 497 KiB |
| library_sequential_paging | PASS | 1/1 | 36.8 ms | 36.8 ms | 36.8 ms | 16.7 ms | 3.3 ms | 1 | 100.0% | 1.00× | 85.9% | -3962 KiB |
| library_cached_paging | PASS | 30/30 | 15.3 ms | 13.7 ms | 34.9 ms | 15.0 ms | 1.5 ms | 1 | 100.0% | 1.00× | 85.9% | 494 KiB |
| library_folder_enter | PASS | 10/10 | 17.1 ms | 15.1 ms | 36.4 ms | 16.6 ms | 3.5 ms | 2 | 100.0% | 1.04× | 90.4% | 586 KiB |
| library_folder_back | PASS | 10/10 | 15.0 ms | 14.0 ms | 36.0 ms | 14.2 ms | 1.8 ms | 2 | 100.0% | 1.04× | 90.4% | 303 KiB |
| change_sort_mode | PASS | 10/10 | 21.0 ms | 16.2 ms | 38.4 ms | 18.1 ms | 4.6 ms | 2 | 100.0% | 2.00× | 90.4% | 585 KiB |
| open_book_minimal | PASS | 10/10 | 114.4 ms | 106.3 ms | 119.9 ms | — | 32.9 ms | 0 | 0.0% | 0.00× | 0.0% | -2855 KiB |
| open_book | PASS | 10/10 | 117.2 ms | 109.3 ms | 122.6 ms | — | 33.0 ms | 7 | 100.0% | 6.04× | 100.0% | -2710 KiB |
| reader_page_turn | PASS | 10/10 | 15.1 ms | 15.0 ms | 16.3 ms | — | 0.5 ms | 1 | 100.0% | 1.00× | 100.0% | 501 KiB |
| close_book | PASS | 10/10 | 54.4 ms | 47.3 ms | 57.4 ms | — | 29.0 ms | 7 | 100.0% | 7.00× | 100.0% | 2437 KiB |
| open_quick_settings | PASS | 10/10 | 15.5 ms | 14.1 ms | 16.1 ms | — | 2.1 ms | 3 | 100.0% | 3.00× | 100.0% | 462 KiB |
| close_quick_settings | PASS | 10/10 | 16.0 ms | 15.9 ms | 16.0 ms | 15.3 ms | 0.2 ms | 2 | 100.0% | 2.00× | 100.0% | 282 KiB |
| repeated_nav | PASS | 2/2 | 193.4 ms | 186.2 ms | 200.7 ms | 29.9 ms | 389.5 ms | 10 | 100.0% | 10.00× | 85.9% | 189 KiB |

## hierarchical_2000

Run PASS; screen 1236×1648; 2 warm-ups + 10 measured; spawn → UI ready 618 ms; paging root `Fantasy`

| Scenario | Status | n | Wall median | min | p90 | First paint | Action CPU | Refreshes | Unique dirty | Screen eq. | Actual unique | Heap Δ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| start_to_home | PASS | 10/10 | 15.5 ms | 15.0 ms | 18.0 ms | — | 0.3 ms | 2 | 100.0% | 2.00× | 100.0% | 586 KiB |
| home_to_library | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.1 ms | 15.2 ms | 1.1 ms | 2 | 100.0% | 2.00× | 100.0% | 172 KiB |
| library_first_render | PASS | 10/10 | 21.3 ms | 18.2 ms | 23.3 ms | 20.1 ms | 5.4 ms | 1 | 100.0% | 1.00× | 90.4% | 658 KiB |
| library_sequential_paging | PASS | 30/30 | 16.0 ms | 13.3 ms | 37.2 ms | 15.2 ms | 1.8 ms | 1 | 100.0% | 1.00× | 85.9% | 314 KiB |
| library_cached_paging | PASS | 30/30 | 15.3 ms | 13.6 ms | 38.0 ms | 14.3 ms | 1.5 ms | 1 | 100.0% | 1.00× | 85.9% | 428 KiB |
| library_folder_enter | PASS | 10/10 | 21.5 ms | 17.0 ms | 34.6 ms | 21.2 ms | 8.2 ms | 2 | 100.0% | 1.04× | 90.4% | 1351 KiB |
| library_folder_back | PASS | 10/10 | 18.0 ms | 15.0 ms | 47.3 ms | 17.7 ms | 3.1 ms | 2 | 100.0% | 1.04× | 90.4% | 337 KiB |
| change_sort_mode | PASS | 10/10 | 16.3 ms | 15.2 ms | 40.9 ms | 15.4 ms | 3.3 ms | 2 | 100.0% | 2.00× | 90.4% | 367 KiB |
| open_book_minimal | PASS | 10/10 | 123.4 ms | 91.7 ms | 131.8 ms | — | 32.1 ms | 0 | 0.0% | 0.00× | 0.0% | -3060 KiB |
| open_book | PASS | 10/10 | 126.3 ms | 120.0 ms | 132.7 ms | — | 32.9 ms | 7 | 100.0% | 6.04× | 100.0% | -2762 KiB |
| reader_page_turn | PASS | 10/10 | 15.9 ms | 15.0 ms | 16.3 ms | — | 0.5 ms | 1 | 100.0% | 1.00× | 100.0% | 483 KiB |
| close_book | PASS | 10/10 | 52.0 ms | 46.7 ms | 59.6 ms | — | 26.7 ms | 7 | 100.0% | 7.00× | 100.0% | 2451 KiB |
| open_quick_settings | PASS | 10/10 | 15.5 ms | 13.9 ms | 16.0 ms | — | 2.0 ms | 3 | 100.0% | 3.00× | 100.0% | 468 KiB |
| close_quick_settings | PASS | 10/10 | 15.0 ms | 14.0 ms | 16.1 ms | 14.9 ms | 0.3 ms | 2 | 100.0% | 2.00× | 100.0% | 200 KiB |
| repeated_nav | PASS | 2/2 | 206.4 ms | 205.7 ms | 207.0 ms | 30.4 ms | 413.1 ms | 10 | 100.0% | 10.00× | 85.9% | 244 KiB |

</details>
