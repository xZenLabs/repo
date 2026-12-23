# v1.2.1 · 2026-12-23

Download **kindledashboard.koplugin.zip** below. Unzip it and copy the `kindledashboard.koplugin` folder into `koreader/plugins/` on your Kindle, then restart KOReader.

Step-by-step install: https://github.com/JohnBumstead/kindle-dashboard/blob/main/docs/INSTALL.md

You need a jailbroken Kindle that already runs KOReader. This zip does not jailbreak a Kindle. KOReader's install page: https://github.com/koreader/koreader/wiki/Installation-on-Kindle-devices

Stock prices need a free Finnhub API key that you create and type in on the Kindle. The zip does not contain a key.

## 1.2.1 — 2026-12-23

### Fixed

- The plugin's one-line description in KOReader's plugin list no longer says stocks stay blank. It now describes the clock, weather, battery meter, and optional stocks.
- **Clock details** now names the timezone you picked instead of always saying Central. The daylight-saving line matches that zone: US rules for US zones, UK or EU rules for London and Central Europe, and a plain note for zones with no daylight saving.
- Stock quotes now know the NYSE market holidays. On a holiday the stocks heading shows **Closed**, and the plugin fetches once for the last closing prices instead of polling every 15 minutes. On early-close days (July 3, the day after Thanksgiving, and December 24), the session ends at 12:00 p.m. Central. Holiday dates are worked out by rule, so there is no yearly list to update.
- The **Stocks** heading now uses the same font size as the weather heading. On the tested Paperwhite the two were already the same size (28), so nothing changes there. On smaller screens the Stocks heading was smaller, and now it matches.
- **Search for a city** now tries again when nothing is found, so a city typed with a country or region after it, such as "Galway Ireland", still finds the city. If the lookup itself fails, for example with no connection, the message now says the city search failed instead of "No matching city".

### Docs

- Added the market holiday and early-close behavior to the stocks sections.
- The Paperwhite 1 section in the install guide now points to the quick start, and the jailbreak files link to the right MobileRead thread (Snapshots).
- Removed the stale note about the plugin list description, and the notes about an older plugin folder name.
- Wording and date cleanups across the guides.

# v1.2.0 · 2026-11-28

## 1.2.0 — 2026-11-28

### Changed

- Stock quotes are now cached in plugin settings, so they show right away when the dashboard opens and survive restarts. When the market is closed, the dashboard fetches once to show the last closing prices, with no repeated polling off-hours, and the stocks heading shows **Closed**. In-session polling is unchanged.

# v1.1.0 · 2026-11-24

## 1.1.0 — 2026-11-24

### Added

- A phone-style battery meter in the dashboard footer. The footer is now split in a T shape, with **Close** on the left and the battery icon on the right. The icon fills in 8 steps and shows a lightning bolt while charging. The percentage sits beside it in the same font as **Close**, and a **Charge** warning appears below 15% when the Kindle isn't charging.
- The battery level is read on the existing once-a-minute clock update, so the meter adds no extra drain.

![Battery meter at 56%, 100% charging, and 10% with the Charge warning](https://raw.githubusercontent.com/JohnBumstead/kindle-dashboard/v1.1.0/docs/images/battery-meter.png)

# v1.0.1 · 2026-11-18

## 1.0.1 — 2026-11-18

### Fixed

- Fixed a battery drain of about 9% an hour while the dashboard was open. The dashboard kept the Kindle awake in a way KOReader didn't know about, so KOReader's auto-suspend got stuck in a busy loop (see [koreader/koreader#16194](https://github.com/koreader/koreader/issues/16194)). The dashboard now sets KOReader's own keep-alive flag while it's open, the same way the built-in Keep alive plugin does. An overnight test showed about 1.5% an hour.
- The dashboard no longer pokes the Kindle power manager every minute.
- It logs a warning when a clock update runs 5 or more minutes late.

### Docs

- Added community jailbreak resources, and a short account of what one original Paperwhite needed before this plugin. This is not a jailbreak procedure.

# v1.0.0 · 2026-11-10

Download **kindledashboard.koplugin.zip** below. Unzip it and copy the `kindledashboard.koplugin` folder into `koreader/plugins/` on your Kindle, then restart KOReader.

Step-by-step install: https://github.com/JohnBumstead/kindle-dashboard/blob/main/docs/INSTALL.md

You need a jailbroken Kindle that already runs KOReader. This zip does not jailbreak a Kindle. KOReader's install page: https://github.com/koreader/koreader/wiki/Installation-on-Kindle-devices

Stock prices need a free Finnhub API key that you create and type in on the Kindle. The zip does not contain a key.
