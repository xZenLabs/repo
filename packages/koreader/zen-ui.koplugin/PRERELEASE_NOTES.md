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

# v4.3.0-beta5 · 2026-11-07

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

# v4.3.0-beta4 · 2026-11-07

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
- Bug fixes & performance improvements

# v4.3.0-beta3 · 2026-11-04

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
