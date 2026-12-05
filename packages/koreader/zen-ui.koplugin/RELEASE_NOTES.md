# v4.4.1 · 2026-12-05

## What's Changed

- Kindle: choose between Kindle HID Passthrough and Zen Bluetooth on startup when the passthrough is installed
- Brightness and warmth gestures show a slider at the top that you can tap or drag

# v4.4.0 · 2026-12-05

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
| generated | 2026-12-05T08:23:03Z |
| zenos_commit | 010e8b7 |
| koreader | v2026.07 |
| host | linux x86_64 |
| corpus_version | 2 |

## Startup (hierarchical_2000, 3 restarts)

| Metric | First run (cold) | Restart median | Restart min–max |
|---|---:|---:|---:|
| Spawn → first screen (UI ready) | 685.6 ms | 489.1 ms | 485.9–510.7 ms |
| Spawn → library ready (restart + navigation) | 778.5 ms | 569.0 ms | 563.9–592.4 ms |
| Live Lua heap after library render | 14.0 MiB | 13.4 MiB | 13.0–13.5 MiB |

## ZenOS vs stock KOReader (median; ZenOS / stock, Δ = ZenOS − stock, + is slower/larger)

| Startup | ZenOS | Stock | Δ |
|---|---:|---:|---:|
| Restart → first screen | 489.1 ms | 326.3 ms | +162.8 ms |
| Restart → library | 569.0 ms | 388.9 ms | +180.1 ms |
| Heap after library render | 13.4 MiB | 8.1 MiB | +5.3 MiB |

| Scenario | flat_50 | flat_2000 | hierarchical_50 | hierarchical_2000 |
|---|---:|---:|---:|---:|
| start_to_home | 17.5 ms / — (—) | 16.5 ms / — (—) | 16.0 ms / — (—) | 16.0 ms / — (—) |
| home_to_library | 16.0 ms / 26.0 ms (-10.0 ms) | 15.0 ms / 86.5 ms (-71.4 ms) | 16.0 ms / 17.1 ms (-1.1 ms) | 16.1 ms / 17.2 ms (-1.2 ms) |
| library_first_render | 30.0 ms / 25.3 ms (+4.6 ms) | 32.4 ms / 68.4 ms (-36.0 ms) | 26.3 ms / 17.5 ms (+8.9 ms) | 22.9 ms / 16.5 ms (+6.4 ms) |
| library_sequential_paging | 17.5 ms / 55.4 ms (-38.0 ms) | 15.9 ms / 63.2 ms (-47.3 ms) | 17.2 ms / — (—) | 16.4 ms / 59.8 ms (-43.4 ms) |
| library_cached_paging | 17.3 ms / 42.8 ms (-25.5 ms) | 15.8 ms / 48.7 ms (-32.9 ms) | 15.4 ms / — (—) | 15.4 ms / 62.9 ms (-47.5 ms) |
| library_folder_enter | 20.5 ms / 32.0 ms (-11.4 ms) | 19.2 ms / 40.0 ms (-20.7 ms) | 17.5 ms / 32.0 ms (-14.4 ms) | 21.1 ms / 34.7 ms (-13.5 ms) |
| library_folder_back | 20.5 ms / 54.5 ms (-33.9 ms) | 23.1 ms / 66.0 ms (-42.9 ms) | 16.0 ms / 41.0 ms (-24.9 ms) | 17.3 ms / 44.5 ms (-27.2 ms) |
| change_sort_mode | 31.9 ms / 90.5 ms (-58.6 ms) | 119.9 ms / 137.2 ms (-17.3 ms) | 22.8 ms / 15.4 ms (+7.4 ms) | 18.3 ms / 16.8 ms (+1.5 ms) |
| open_book_minimal | 133.8 ms / 123.6 ms (+10.2 ms) | 139.1 ms / 125.9 ms (+13.3 ms) | 138.1 ms / 115.1 ms (+22.9 ms) | 128.7 ms / 117.2 ms (+11.5 ms) |
| open_book | 133.6 ms / 116.1 ms (+17.6 ms) | 135.0 ms / 106.9 ms (+28.0 ms) | 135.4 ms / 103.0 ms (+32.3 ms) | 136.7 ms / 117.3 ms (+19.4 ms) |
| reader_page_turn | 16.0 ms / 16.0 ms (-0.0 ms) | 16.0 ms / 16.0 ms (-0.0 ms) | 16.0 ms / 15.7 ms (+0.3 ms) | 16.0 ms / 16.7 ms (-0.7 ms) |
| close_book | 61.5 ms / 70.5 ms (-9.0 ms) | 92.3 ms / 110.8 ms (-18.5 ms) | 59.0 ms / 47.5 ms (+11.4 ms) | 85.4 ms / 54.8 ms (+30.7 ms) |
| open_quick_settings | 18.5 ms / 15.0 ms (+3.4 ms) | 18.5 ms / 17.0 ms (+1.5 ms) | 16.0 ms / 16.0 ms (+0.0 ms) | 15.5 ms / 16.0 ms (-0.5 ms) |
| close_quick_settings | 15.5 ms / 18.5 ms (-2.9 ms) | 16.0 ms / 16.0 ms (-0.0 ms) | 15.0 ms / 15.9 ms (-0.9 ms) | 15.0 ms / 16.0 ms (-1.0 ms) |
| repeated_nav | 291.5 ms / 277.1 ms (+14.4 ms) | 274.0 ms / 286.8 ms (-12.8 ms) | 214.8 ms / — (—) | 254.6 ms / 325.1 ms (-70.4 ms) |

| Heap post_stress_idle | flat_50 | flat_2000 | hierarchical_50 | hierarchical_2000 |
|---|---:|---:|---:|---:|
| ZenOS / stock | 17.2 MiB / 12.0 MiB (+5.2 MiB) | 20.6 MiB / 15.7 MiB (+4.9 MiB) | 16.9 MiB / 11.7 MiB (+5.3 MiB) | 19.8 MiB / 11.9 MiB (+7.9 MiB) |

## Scenario wall time (median, p10–p90)

| Scenario | flat_50 | flat_2000 | hierarchical_50 | hierarchical_2000 |
|---|---:|---:|---:|---:|
| start_to_home | 17.5 ms (15.0–45.0 ms) | 16.5 ms (15.0–24.0 ms) | 16.0 ms (14.0–16.1 ms) | 16.0 ms (15.9–17.0 ms) |
| home_to_library | 16.0 ms (14.0–17.2 ms) | 15.0 ms (14.0–16.1 ms) | 16.0 ms (15.0–16.2 ms) | 16.1 ms (15.0–16.1 ms) |
| library_first_render | 30.0 ms (26.7–55.4 ms) | 32.4 ms (30.9–79.4 ms) | 26.3 ms (20.9–36.3 ms) | 22.9 ms (20.4–28.6 ms) |
| library_sequential_paging | 17.5 ms (16.1–20.4 ms) | 15.9 ms (14.5–47.0 ms) | 17.2 ms (17.2–17.2 ms) | 16.4 ms (14.8–44.6 ms) |
| library_cached_paging | 17.3 ms (14.7–43.7 ms) | 15.8 ms (14.2–48.0 ms) | 15.4 ms (14.4–42.6 ms) | 15.4 ms (14.4–43.7 ms) |
| library_folder_enter | 20.5 ms (17.0–47.8 ms) | 19.2 ms (17.8–24.5 ms) | 17.5 ms (16.0–46.2 ms) | 21.1 ms (18.0–33.4 ms) |
| library_folder_back | 20.5 ms (19.1–51.4 ms) | 23.1 ms (21.1–58.3 ms) | 16.0 ms (15.0–40.7 ms) | 17.3 ms (16.0–51.0 ms) |
| change_sort_mode | 31.9 ms (20.5–53.1 ms) | 119.9 ms (109.3–174.7 ms) | 22.8 ms (16.4–45.1 ms) | 18.3 ms (16.3–52.1 ms) |
| open_book_minimal | 133.8 ms (102.6–149.1 ms) | 139.1 ms (105.5–178.8 ms) | 138.1 ms (101.8–148.5 ms) | 128.7 ms (101.8–157.1 ms) |
| open_book | 133.6 ms (102.6–151.3 ms) | 135.0 ms (103.6–167.8 ms) | 135.4 ms (99.9–141.6 ms) | 136.7 ms (103.6–165.9 ms) |
| reader_page_turn | 16.0 ms (15.0–16.1 ms) | 16.0 ms (15.0–16.5 ms) | 16.0 ms (15.0–18.9 ms) | 16.0 ms (16.0–17.0 ms) |
| close_book | 61.5 ms (51.7–110.6 ms) | 92.3 ms (52.2–115.5 ms) | 59.0 ms (51.0–109.5 ms) | 85.4 ms (55.8–109.0 ms) |
| open_quick_settings | 18.5 ms (15.0–19.1 ms) | 18.5 ms (15.0–23.4 ms) | 16.0 ms (15.0–19.0 ms) | 15.5 ms (14.0–16.0 ms) |
| close_quick_settings | 15.5 ms (15.0–16.0 ms) | 16.0 ms (15.0–16.0 ms) | 15.0 ms (14.0–16.0 ms) | 15.0 ms (15.0–17.0 ms) |
| repeated_nav | 291.5 ms (276.4–306.6 ms) | 274.0 ms (201.4–346.6 ms) | 214.8 ms (213.8–215.7 ms) | 254.6 ms (234.5–274.8 ms) |

## Memory checkpoints (forced-GC live Lua heap / RSS peak)

| Corpus | post_init_idle | post_library_render_idle | post_stress_idle |
|---|---:|---:|---:|
| flat_50 | 13.1 MiB / 195 MiB | 13.3 MiB / 210 MiB | 17.2 MiB / 245 MiB |
| flat_2000 | 14.6 MiB / 187 MiB | 16.9 MiB / 229 MiB | 20.6 MiB / 247 MiB |
| hierarchical_50 | 13.0 MiB / 184 MiB | 12.6 MiB / 202 MiB | 16.9 MiB / 239 MiB |
| hierarchical_2000 | 14.8 MiB / 189 MiB | 14.4 MiB / 208 MiB | 19.8 MiB / 247 MiB |

## flat_50

Run PASS; screen 1236×1648; 2 warm-ups + 10 measured; spawn → UI ready 2.00 s

| Scenario | Status | n | Wall median | min | p90 | First paint | Action CPU | Refreshes | Unique dirty | Screen eq. | Actual unique | Heap Δ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| start_to_home | PASS | 10/10 | 17.5 ms | 15.0 ms | 45.0 ms | — | 0.3 ms | 2 | 100.0% | 2.00× | 100.0% | 602 KiB |
| home_to_library | PASS | 10/10 | 16.0 ms | 14.0 ms | 17.2 ms | 14.7 ms | 0.7 ms | 2 | 100.0% | 2.00× | 100.0% | 471 KiB |
| library_first_render | PASS | 10/10 | 30.0 ms | 26.7 ms | 55.4 ms | 27.8 ms | 9.6 ms | 1 | 100.0% | 1.00× | 90.4% | 509 KiB |
| library_sequential_paging | PASS | 7/7 | 17.5 ms | 16.1 ms | 20.4 ms | 16.4 ms | 2.8 ms | 1 | 100.0% | 1.00× | 85.9% | 551 KiB |
| library_cached_paging | PASS | 30/30 | 17.3 ms | 14.4 ms | 43.7 ms | 15.7 ms | 2.1 ms | 1 | 100.0% | 1.00× | 85.9% | 361 KiB |
| library_folder_enter | PASS | 10/10 | 20.5 ms | 17.0 ms | 47.8 ms | 18.3 ms | 3.6 ms | 2 | 100.0% | 1.04× | 90.4% | 516 KiB |
| library_folder_back | PASS | 10/10 | 20.5 ms | 19.1 ms | 51.4 ms | 19.4 ms | 3.8 ms | 2 | 100.0% | 1.04× | 90.4% | 428 KiB |
| change_sort_mode | PASS | 10/10 | 31.9 ms | 20.5 ms | 53.1 ms | 26.6 ms | 10.6 ms | 2 | 100.0% | 2.00× | 90.4% | 1126 KiB |
| open_book_minimal | PASS | 10/10 | 133.8 ms | 102.6 ms | 149.1 ms | — | 35.8 ms | 0 | 0.0% | 0.00× | 0.0% | -1824 KiB |
| open_book | PASS | 10/10 | 133.6 ms | 102.6 ms | 151.3 ms | — | 36.4 ms | 7 | 100.0% | 6.04× | 100.0% | -2544 KiB |
| reader_page_turn | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.1 ms | — | 0.7 ms | 1 | 100.0% | 1.00× | 100.0% | 325 KiB |
| close_book | PASS | 10/10 | 61.5 ms | 51.7 ms | 110.6 ms | — | 33.1 ms | 7 | 100.0% | 7.00× | 100.0% | 2304 KiB |
| open_quick_settings | PASS | 10/10 | 18.5 ms | 15.0 ms | 19.1 ms | — | 2.7 ms | 3 | 100.0% | 3.00× | 100.0% | 584 KiB |
| close_quick_settings | PASS | 10/10 | 15.5 ms | 15.0 ms | 16.0 ms | 15.0 ms | 0.5 ms | 2 | 100.0% | 2.00× | 100.0% | 168 KiB |
| repeated_nav | PASS | 2/2 | 291.5 ms | 276.4 ms | 306.6 ms | 32.7 ms | 514.3 ms | 10 | 100.0% | 10.00× | 85.9% | -298 KiB |

## flat_2000

Run PASS; screen 1236×1648; 2 warm-ups + 10 measured; spawn → UI ready 695 ms

| Scenario | Status | n | Wall median | min | p90 | First paint | Action CPU | Refreshes | Unique dirty | Screen eq. | Actual unique | Heap Δ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| start_to_home | PASS | 10/10 | 16.5 ms | 15.0 ms | 24.0 ms | — | 0.4 ms | 2 | 100.0% | 2.00× | 100.0% | 143 KiB |
| home_to_library | PASS | 10/10 | 15.0 ms | 14.0 ms | 16.1 ms | 14.9 ms | 0.7 ms | 2 | 100.0% | 2.00× | 100.0% | 453 KiB |
| library_first_render | PASS | 10/10 | 32.4 ms | 30.9 ms | 79.4 ms | 31.2 ms | 12.5 ms | 1 | 100.0% | 1.00× | 90.4% | 890 KiB |
| library_sequential_paging | PASS | 30/30 | 15.9 ms | 14.4 ms | 47.0 ms | 15.1 ms | 2.0 ms | 1 | 100.0% | 1.00× | 85.9% | 535 KiB |
| library_cached_paging | PASS | 30/30 | 15.8 ms | 14.0 ms | 48.0 ms | 14.9 ms | 1.9 ms | 1 | 100.0% | 1.00× | 85.9% | 314 KiB |
| library_folder_enter | PASS | 10/10 | 19.2 ms | 17.8 ms | 24.5 ms | 18.5 ms | 4.6 ms | 2 | 100.0% | 1.04× | 90.4% | 516 KiB |
| library_folder_back | PASS | 10/10 | 23.1 ms | 21.1 ms | 58.3 ms | 21.8 ms | 7.6 ms | 2 | 100.0% | 1.04× | 90.4% | 644 KiB |
| change_sort_mode | PASS | 10/10 | 119.9 ms | 109.3 ms | 174.7 ms | 117.8 ms | 102.3 ms | 2 | 100.0% | 2.00× | 90.4% | 1614 KiB |
| open_book_minimal | PASS | 10/10 | 139.1 ms | 105.5 ms | 178.8 ms | — | 35.7 ms | 0 | 0.0% | 0.00× | 0.0% | -1235 KiB |
| open_book | PASS | 10/10 | 135.0 ms | 103.6 ms | 167.8 ms | — | 36.0 ms | 7 | 100.0% | 6.04× | 100.0% | -758 KiB |
| reader_page_turn | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.5 ms | — | 0.6 ms | 1 | 100.0% | 1.00× | 100.0% | 416 KiB |
| close_book | PASS | 10/10 | 92.3 ms | 52.2 ms | 115.5 ms | — | 32.8 ms | 7 | 100.0% | 7.00× | 100.0% | 1343 KiB |
| open_quick_settings | PASS | 10/10 | 18.5 ms | 15.0 ms | 23.4 ms | — | 2.3 ms | 3 | 100.0% | 3.00× | 100.0% | 438 KiB |
| close_quick_settings | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.0 ms | 15.2 ms | 0.4 ms | 2 | 100.0% | 2.00× | 100.0% | 220 KiB |
| repeated_nav | PASS | 2/2 | 274.0 ms | 201.4 ms | 346.6 ms | 31.8 ms | 490.3 ms | 10 | 100.0% | 10.00× | 85.9% | 537 KiB |

## hierarchical_50

Run PASS; screen 1236×1648; 2 warm-ups + 10 measured; spawn → UI ready 612 ms; paging root `Fantasy`

| Scenario | Status | n | Wall median | min | p90 | First paint | Action CPU | Refreshes | Unique dirty | Screen eq. | Actual unique | Heap Δ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| start_to_home | PASS | 10/10 | 16.0 ms | 14.0 ms | 16.1 ms | — | 0.3 ms | 2 | 100.0% | 2.00× | 100.0% | 476 KiB |
| home_to_library | PASS | 10/10 | 16.0 ms | 15.0 ms | 16.2 ms | 15.0 ms | 0.8 ms | 2 | 100.0% | 2.00× | 100.0% | 464 KiB |
| library_first_render | PASS | 10/10 | 26.3 ms | 20.9 ms | 36.3 ms | 24.4 ms | 6.3 ms | 1 | 100.0% | 1.00× | 90.4% | 586 KiB |
| library_sequential_paging | PASS | 1/1 | 17.2 ms | 17.2 ms | 17.2 ms | 16.2 ms | 2.6 ms | 1 | 100.0% | 1.00× | 85.9% | 578 KiB |
| library_cached_paging | PASS | 30/30 | 15.4 ms | 14.3 ms | 42.6 ms | 14.8 ms | 1.8 ms | 1 | 100.0% | 1.00× | 85.9% | 499 KiB |
| library_folder_enter | PASS | 10/10 | 17.5 ms | 16.0 ms | 46.2 ms | 16.2 ms | 3.4 ms | 2 | 100.0% | 1.04× | 90.4% | 496 KiB |
| library_folder_back | PASS | 10/10 | 16.0 ms | 15.0 ms | 40.7 ms | 15.2 ms | 1.9 ms | 2 | 100.0% | 1.04× | 90.4% | 373 KiB |
| change_sort_mode | PASS | 10/10 | 22.8 ms | 16.4 ms | 45.1 ms | 18.8 ms | 4.4 ms | 2 | 100.0% | 2.00× | 90.4% | 475 KiB |
| open_book_minimal | PASS | 10/10 | 138.1 ms | 101.8 ms | 148.5 ms | — | 36.8 ms | 0 | 0.0% | 0.00× | 0.0% | -2196 KiB |
| open_book | PASS | 10/10 | 135.4 ms | 99.9 ms | 141.6 ms | — | 35.7 ms | 7 | 100.0% | 6.04× | 100.0% | -2753 KiB |
| reader_page_turn | PASS | 10/10 | 16.0 ms | 15.0 ms | 18.9 ms | — | 0.6 ms | 1 | 100.0% | 1.00× | 100.0% | 397 KiB |
| close_book | PASS | 10/10 | 59.0 ms | 51.0 ms | 109.5 ms | — | 31.9 ms | 7 | 100.0% | 7.00× | 100.0% | 2305 KiB |
| open_quick_settings | PASS | 10/10 | 16.0 ms | 15.0 ms | 19.0 ms | — | 2.4 ms | 3 | 100.0% | 3.00× | 100.0% | 598 KiB |
| close_quick_settings | PASS | 10/10 | 15.0 ms | 14.0 ms | 16.0 ms | 14.8 ms | 0.3 ms | 2 | 100.0% | 2.00× | 100.0% | 117 KiB |
| repeated_nav | PASS | 2/2 | 214.8 ms | 213.8 ms | 215.7 ms | 45.1 ms | 428.9 ms | 10 | 100.0% | 10.00× | 85.9% | 135 KiB |

## hierarchical_2000

Run PASS; screen 1236×1648; 2 warm-ups + 10 measured; spawn → UI ready 663 ms; paging root `Fantasy`

| Scenario | Status | n | Wall median | min | p90 | First paint | Action CPU | Refreshes | Unique dirty | Screen eq. | Actual unique | Heap Δ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| start_to_home | PASS | 10/10 | 16.0 ms | 15.9 ms | 17.0 ms | — | 0.3 ms | 2 | 100.0% | 2.00× | 100.0% | 632 KiB |
| home_to_library | PASS | 10/10 | 16.1 ms | 15.0 ms | 16.1 ms | 15.2 ms | 1.0 ms | 2 | 100.0% | 2.00× | 100.0% | 82 KiB |
| library_first_render | PASS | 10/10 | 22.9 ms | 20.4 ms | 28.6 ms | 22.3 ms | 6.3 ms | 1 | 100.0% | 1.00× | 90.4% | 657 KiB |
| library_sequential_paging | PASS | 30/30 | 16.4 ms | 14.4 ms | 44.6 ms | 15.4 ms | 2.0 ms | 1 | 100.0% | 1.00× | 85.9% | 398 KiB |
| library_cached_paging | PASS | 30/30 | 15.4 ms | 14.4 ms | 43.7 ms | 14.5 ms | 1.6 ms | 1 | 100.0% | 1.00× | 85.9% | 431 KiB |
| library_folder_enter | PASS | 10/10 | 21.1 ms | 18.0 ms | 33.4 ms | 20.6 ms | 6.9 ms | 2 | 100.0% | 1.04× | 90.4% | 1496 KiB |
| library_folder_back | PASS | 10/10 | 17.3 ms | 16.0 ms | 51.0 ms | 16.8 ms | 2.9 ms | 2 | 100.0% | 1.04× | 90.4% | 340 KiB |
| change_sort_mode | PASS | 10/10 | 18.3 ms | 16.3 ms | 52.1 ms | 17.3 ms | 3.7 ms | 2 | 100.0% | 2.00× | 90.4% | 385 KiB |
| open_book_minimal | PASS | 10/10 | 128.7 ms | 101.8 ms | 157.1 ms | — | 35.7 ms | 0 | 0.0% | 0.00× | 0.0% | -896 KiB |
| open_book | PASS | 10/10 | 136.7 ms | 103.6 ms | 165.9 ms | — | 36.5 ms | 7 | 100.0% | 6.04× | 100.0% | -924 KiB |
| reader_page_turn | PASS | 10/10 | 16.0 ms | 16.0 ms | 17.0 ms | — | 0.5 ms | 1 | 100.0% | 1.00× | 100.0% | 473 KiB |
| close_book | PASS | 10/10 | 85.4 ms | 55.8 ms | 109.0 ms | — | 33.4 ms | 7 | 100.0% | 7.00× | 100.0% | 1245 KiB |
| open_quick_settings | PASS | 10/10 | 15.5 ms | 14.0 ms | 16.0 ms | — | 2.0 ms | 3 | 100.0% | 3.00× | 100.0% | 591 KiB |
| close_quick_settings | PASS | 10/10 | 15.0 ms | 15.0 ms | 17.0 ms | 14.6 ms | 0.5 ms | 2 | 100.0% | 2.00× | 100.0% | 279 KiB |
| repeated_nav | PASS | 2/2 | 254.6 ms | 234.5 ms | 274.8 ms | 31.3 ms | 473.9 ms | 10 | 100.0% | 10.00× | 85.9% | -499 KiB |

</details>

# v4.3.2 · 2026-11-12

## What's Changed

- Add reflow option to PDF layout settings in reader controls
- Set left and right margins independently (Sync in the Left/Right margin menu)
- Tap a theme preview in reader controls to select it
- Add note button to new selection highlight menu
- Choose what single and double tap do on a book, e.g. tap to open and double tap for the context menu
- Table of contents folds subchapters under their chapter like KOReader's; the chapter being read starts unfolded
- Option to show chapter page counts in the table of contents (Reader > Table of contents)
- Fix: swiping in page browser chapters and bookmarks skipped every other page
- Fix: accent color inverted on round buttons and corners in night mode on Android
- Fix: highlight menu More button did nothing with plugins that wrap the highlight menu, e.g. X-Ray
- Fix: entire page/chapter being highlighted when navigating with internal book links
- Fix: blurred menu background left a blank strip at the bottom

# v4.3.1 · 2026-11-09

## What's Changed

- Allow inverting highlight color
- Fix edge case crash in pagebrowser tap
- Use all reader font settings in footnote
- Add option for other items in highlight menu

# v4.3.0 · 2026-11-07

## What's Changed

- Add pinned pages (Hold text or image to pin)
- Add footnote quick view
- Pan and zoom pinned images, including illustrations embedded in EPUBs
- Keep the reader status bar visible behind reference popups
- Better Rakuyomi settings (Extras > Rakuyomi)
- Add customizable reader controls (bottom tab menu in a book) (Reader > Reader controls)
- Update page browser (Reader > Page browser > Tabs)
- Show pinned pages in the annotation viewer, with an optional page browser tab
- Table of contents marks read and unread chapters and outlines the current one with page progress and time left
- Update highlight function
- Update highlight submenu (Reader > Lookup / Highlight)
- Background OPDS downloads with queueing and Read now
- Library and OPDS context menu icons follow custom icon packs
- Fix startup crash loop on books whose cover extraction keeps crashing
- End of book page forward key opens the next book in the series, or the library if none
- Bug fixes & performance improvements
