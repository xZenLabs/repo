# Kindle Dashboard

A full-screen e-ink dashboard for a jailbroken Kindle: a clock, the weather, and a stock list, running as a [KOReader](https://github.com/koreader/koreader) plugin.

![Kindle Dashboard on an original Kindle Paperwhite, showing 9:26 AM, Minneapolis weather from the National Weather Service, and stock quotes](docs/images/kindle-dashboard.jpg)

*The dashboard on an original Kindle Paperwhite.*

**[Download kindledashboard.koplugin.zip](https://github.com/JohnBumstead/kindle-dashboard/releases/latest/download/kindledashboard.koplugin.zip)** · [Install guide](docs/INSTALL.md) · [Releases](https://github.com/JohnBumstead/kindle-dashboard/releases)

## Start here

Kindle Dashboard is a clock, weather, and optional stocks screen for a jailbroken Kindle running KOReader.

- Original Paperwhite (2012), not set up yet: [quick start](docs/QUICK-START.md). Use the [detailed guide](docs/BEGINNER-GUIDE.md) if a step needs more detail.
- Already jailbroken with KOReader: [Install](#install) or the [install guide](docs/INSTALL.md).
- Any other Kindle: use the [Kindle Modding wizard](https://kindlemodding.org/jailbreak-wizard.html). Do not copy the Paperwhite 1 firmware steps.

## Features

- A large clock and date that update every minute. While the dashboard is open, idle sleep is held off so the minute timer can keep running. If the Kindle does go into standby, the clock catches up to the real time as soon as the device wakes.
- Current conditions and an hourly forecast from the [US National Weather Service](https://www.weather.gov/) for a place you choose. If that service cannot be reached, or the place is outside its coverage, the same coordinates are read from [Open-Meteo](https://open-meteo.com/) and labeled as such.
- A stock and ETF list you can edit. Stocks show their share price. The index rows show the day's percent change of a fund that tracks the index. The data comes from a free [Finnhub](https://finnhub.io/) key you supply. [Alpaca](https://alpaca.markets/) is an optional second feed. Until a key is saved, every row says **No data**. Cached quotes show as soon as the dashboard opens and survive restarts, and the stocks heading shows **Closed** when the market is not in session, including weekends and NYSE holidays.
- A battery meter in the footer, next to **Close**, with the percentage beside it. It fills in 8 steps, shows a lightning bolt while charging, and warns **Charge** below 15%. It's read on the same once-a-minute update as the clock, so it adds no drain.
- Settings live behind a tap on the clock: city search, coordinates, timezone, Fahrenheit or Celsius, 12-hour or 24-hour time, weather refresh, frontlight, the API key, and whether the dashboard opens when KOReader starts.

## Requirements

- A jailbroken Kindle running KOReader. Which jailbreak to use depends on the model and firmware. Places to start, and what one original Paperwhite needed, are in [Before you start](docs/INSTALL.md#before-you-start-jailbreak-your-kindle-and-install-koreader). Overview: [Kindle Modding](https://kindlemodding.org/jailbreaking/). KOReader itself: [Installation on Kindle devices](https://github.com/koreader/koreader/wiki/Installation-on-Kindle-devices).
- Wi-Fi, when you want a live forecast or live quotes. The clock works without it.
- A free Finnhub API key, if you want stock prices. Weather does not need an account.

Tested on one device: an original Kindle Paperwhite, firmware 5.6.1.1, KOReader v2026.07.1. Other models have not been tried.

## Install

1. Download [kindledashboard.koplugin.zip](https://github.com/JohnBumstead/kindle-dashboard/releases/latest/download/kindledashboard.koplugin.zip) from the [latest release](https://github.com/JohnBumstead/kindle-dashboard/releases/latest).
2. Unzip it. You should see one folder named `kindledashboard.koplugin`. Leave that name as it is.
3. Quit KOReader so the Kindle is back on its home screen. Connect the Kindle to the computer with the USB cable.
4. Copy `kindledashboard.koplugin` into `koreader/plugins/` on the Kindle.
5. Confirm this file exists: `koreader/plugins/kindledashboard.koplugin/main.lua`.
6. Eject the Kindle, unplug it, and start KOReader the way you usually do.
7. Tap the top of the screen, then the wrench, then **More tools**, then **Kindle Dashboard**.

The longer version, with backups, settings, and what to do when something looks wrong, is [docs/INSTALL.md](docs/INSTALL.md).

## A free Finnhub key

1. Create a free account at <https://finnhub.io/register>.
2. Copy the API key from your Finnhub dashboard.
3. On the Kindle, open Kindle Dashboard, tap the clock, tap **Settings**, tap **Stocks**, tap **Feed: Finnhub**, then tap **API key** and paste the key.
4. After it saves, the button reads **API key: saved**. The key is not shown again.

The key stays in `koreader/settings/kindledashboard.lua` on the Kindle. It is not part of this project, and the plugin does not write it into its log. During the session, quotes are requested on weekdays from 8:30 a.m. to 3:00 p.m. Central Time (9:30 a.m. to 4:00 p.m. Eastern), about every 15 minutes. The plugin knows the NYSE full-day holidays (such as Thanksgiving and Christmas) and treats them as closed. On early-close days, which are July 3, the day after Thanksgiving, and December 24, the session ends at 12:00 p.m. Central. When the market is closed, the dashboard fetches once for the last closing prices and does not keep polling. Last quotes are cached in the same settings file so they reappear the next time the dashboard opens.

## Settings

Tap the clock at the top of the dashboard.

- **Set date and time** asks for the date and time in the timezone you picked, shows that instant back to you, and changes the Kindle clock only after you tap **Set clock**.
- **Settings** is the place name, a city search, coordinates, timezone, units, the stock feed and key, weather refresh (10, 15, 30, or 60 minutes), 12-hour or 24-hour time, frontlight, and **Open when KOReader starts**.
- **Clock details**, **Diagnostics**, and **Test connection** are there when a forecast fails and you want the exact reason.

The starting place is downtown Minneapolis (44.9778, -93.2650), timezone `America/Chicago`, Fahrenheit, and a 12-hour clock. That's just a starting point so the first screen isn't blank. Change it to your own location.

You can also press and hold **Kindle Dashboard** in the wrench menu to open Settings.

Tap **Close** at the bottom left, or swipe down, to leave the dashboard and return to your book. The clock timer and any weather request stop.

### After a recharge

The dashboard does not come back on its own after the battery dies. The Kindle boots to its home screen, not KOReader.

1. Open **KUAL** (it appears as a book in the Kindle library), then pick **KOReader**.
2. If **Open when KOReader starts** is on (in **Settings**, behind a tap on the clock), the dashboard opens by itself. Otherwise, or if KOReader opens to a book, go to the file browser, tap the top of the screen, then the wrench, then **More tools**, then **Kindle Dashboard**.

Turning that setting on makes a restart just **KUAL**, then **KOReader**. The longer version, including what to do if the Kindle will not boot or the clock is wrong, is in [After the battery runs out](docs/INSTALL.md#after-the-battery-runs-out-restarting-the-dashboard).

## Troubleshooting

- The menu item is missing. The folder has to be exactly `koreader/plugins/kindledashboard.koplugin`, with `main.lua` inside it. In KOReader's last menu icon, under Help, **Disable external plugins and user-patches** has to be off. Restart KOReader after changing that.
- The screen still shows the Kindle bookstore. KOReader is not open yet. Start KOReader first, then open Kindle Dashboard from its menu.
- The dashboard didn't come back after charging. See [After a recharge](#after-a-recharge).
- Weather says **Wi-Fi not connected**. Turn Wi-Fi on, come back to the dashboard, and tap the weather title row. The plugin does not turn Wi-Fi on for you.
- Weather says **DNS failed**, **Timed out**, **TLS/certificate error**, or **HTTP** and a number. Tap the clock, then **Diagnostics**, and use **Test connection**. A Kindle clock that is years off can fail a certificate check. Set the date and time from the clock menu, then tap the weather title again.
- Stocks stay on **No data**. Choose **Feed: Finnhub** or **Feed: Alpaca** and save a key. During the session, prices are requested about every 15 minutes. When the market is closed (weekends and NYSE holidays too), the dashboard fetches once for the last closing prices, and the heading shows **Closed**.

More cases are in the [install guide](docs/INSTALL.md).

## Tested on

| Device | Firmware | KOReader |
| --- | --- | --- |
| Kindle Paperwhite (original, 2012) | 5.6.1.1 | v2026.07.1 |

## Credits

Made by John Bumstead.

KOReader is a separate project: <https://github.com/koreader/koreader>. Forecasts come from the US National Weather Service, with [Open-Meteo](https://open-meteo.com/) as the fallback. Open-Meteo's free API is offered for non-commercial use; see their [terms](https://open-meteo.com/en/terms) and [licence](https://open-meteo.com/en/licence). City search uses Open-Meteo geocoding (CC BY 4.0). Stock quotes use an API key you create at Finnhub or Alpaca.

## License

[MIT](LICENSE). Copyright 2026 John Bumstead.
