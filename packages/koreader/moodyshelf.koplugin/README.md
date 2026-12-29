MoodyShelf is free! If you love it and want to say thanks, you can [buy me a coffee](https://buymeacoffee.com/WarmedbySabrina) ☕

# MoodyShelf

[![version](https://img.shields.io/github/v/release/brinal1/MoodyShelf?label=version&color=D85F80)](https://github.com/brinal1/MoodyShelf/releases/latest)
[![downloads](https://img.shields.io/github/downloads/brinal1/MoodyShelf/total?label=downloads&color=A32A52)](https://github.com/brinal1/MoodyShelf/releases)
![platform](https://img.shields.io/badge/platform-KOReader-6B8E5A)
![license](https://img.shields.io/badge/license-AGPL--3.0-C79A45)
[![buy me a coffee](https://img.shields.io/badge/buy_me_a_coffee-☕-F6C64C)](https://buymeacoffee.com/WarmedbySabrina)

A cozy, customizable reading dashboard for [KOReader](https://github.com/koreader/koreader). It works on its own or with the Simple UI plugin.

![All eleven themes](screenshots/themes.png)

## What it does
- **Home:** a picture drawn from your own reading: your current book, today's minutes and daily goal, and a next read picked from the unread books on your device.
- **Today:** a weekly tracker, rewards, badges and streaks.
- **Month:** a calendar filled with the covers you read, plus books finished, pages and time.
- **Your year in books:** open it from the Month tab. Books, pages, hours, your best month, longest streak, top genres and authors, and every cover from the year on one page to screenshot and share. Each theme tells it its own way, and you can look back at past years.
- **About you:** a reader profile that changes with your taste, goals, genres, authors and favorites. Tap Most-read genres to see the books behind each one.
- **Bookshelf:** spines, covers or a mix, with TBR, favorites, did not finish and star ratings.
- **Eleven themes:** Medieval Dragon, Coquette, Night Owl, Academic, Cottagecore, Dark Romance, Antique Rose, Plain Paper, The Receipt, Case File and The Brigand's Map. The last four are black and white, made with grayscale screens in mind. Each is its own world on all five tabs, with its own artwork, page layout, fonts, day marks, badges and shelves.

### What the pictures tell you
- **Medieval Dragon:** the dragon's fire reaches the castle when you meet today's goal.
- **Coquette:** the bow slides along its ribbon as you read; pearls are today's goal.
- **Night Owl:** the moon fills with your book, and your week is a constellation.
- **Academic:** the pencil on the ruler is your page, with a date stamp for each reading day.
- **Cottagecore:** a snail walks the garden path as you read; the flower bed is today's goal.
- **Dark Romance:** the wine is what's left of your book, and the candles are today's goal.
- **Antique Rose:** a rose opens for every twentieth of the book; three teacups are today's goal.
- **Plain Paper:** the front page of The Moody Shelf.
- **The Receipt:** a barcode prints as you read, and today's goal punches a loyalty card.
- **Case File:** a blacked-out witness statement is uncovered as you read, and today's goal is counted in tally marks.
- **The Brigand's Map:** a masked brigand rides from his hideout to the king's vault as you read, your book is on a WANTED poster, and today's goal is a pile of stolen coins.

![The four black and white themes](screenshots/paper.png)

![Today and Month in four themes](screenshots/tabs-1.png)
![About you and Bookshelf in four themes](screenshots/tabs-2.png)

![Your year in books](screenshots/year.png)

## Make it yours
Choose and arrange the widgets on each tab, swap fonts and wallpaper, and change the color of nearly everything. You can save your look as a theme and share it. Prefer plain cards on every page? Choose Theme > Pages look like > Simple cards.

![Genres, settings, colors and the color picker](screenshots/customize.png)

## Install on a Kobo
1. Choose **Code > Download ZIP** at the top of this page and unzip it. The `moodyshelf.koplugin` folder is inside.
2. Back up `.adds/koreader/settings/statistics.sqlite3` (your reading stats) to your computer.
3. Copy the `moodyshelf.koplugin` folder into `.adds/koreader/plugins/`. The `.adds` folder is hidden; on a Mac press Cmd+Shift+. to see it.
4. Restart KOReader, open the Tools menu and tap MoodyShelf.
5. Say yes to the library scan. It reads genres, blurbs and covers with KOReader's Cover Browser plugin, which must be on.

KOReader's Reading statistics plugin must also be on for time, pages and streaks. You can assign "MoodyShelf dashboard" to a gesture in KOReader's gesture settings.

**To update,** replace the `moodyshelf.koplugin` folder and restart. Your settings are kept in `.adds/koreader/moodyshelf/`.

MoodyShelf was made for the Kobo Libra Colour. A reader says it also works very well on a Kindle Paperwhite. Other KOReader devices are untested.

## Using it
- Tabs: Home, Today, Month, About you, Bookshelf.
- Month: tap a day to see what you read. The arrows go back to earlier months. A gold badge marks the day you finished a book.
- The arrow at the top opens KOReader's own menu. Everything you can customize is there, under Tools > MoodyShelf.
- Tap a book to open it. Long-press for stars, TBR, did not finish, favorite, genres, moods, spine or cover, and removal.
- Tap Today's goal to change the daily goal (30 minutes to start with).
- To leave: tap Close, or swipe down in the middle of the screen. It asks first.
- Long-press the dashboard anywhere that isn't a book to open Settings: every option from the menu, on one page. Long-press a book for that book's options.
- In menus, swipe up or down along the right edge to refresh the screen. An edge you gave to brightness or warmth in KOReader's gesture settings keeps doing that. To turn this off: Tools > MoodyShelf > Library.
- On About you, tap Most-read genres to see which books are in each genre.
- Each tab fits its widgets on one screen: smaller covers, small widgets side by side, shorter lists. If that is still too much, arrows at the bottom turn the page. To keep every widget full size, turn off "Fit each tab on one screen" under Tools > MoodyShelf, next to "Shelves per page".

## Rewards
- Read for at least a minute and the day earns your theme's symbol. Reach the daily goal and it changes color.
- Read on 5 days in a week (you can change this) to win the weekly prize.
- Changing a goal never changes rewards you already earned.

## Your history
- Tools > MoodyShelf > Reading history has "Opened by accident?", undo, and imports. Book files are never deleted.
- If you use KOReader's statistics sync, a sync can bring removed stats back.

## Sharing a theme
Tools > MoodyShelf > Theme > Choose a theme > "Save my current look as a theme to share". Share the folder it makes in `.adds/koreader/moodyshelf/themes/`.
Only include fonts and pictures you are allowed to share.

## With Simple UI
- MoodyShelf becomes your Simple UI home screen, with all five tabs. The pages you had before are hidden, not deleted. To get them back: Tools > MoodyShelf > Theme > "MoodyShelf is Simple UI's home screen".
- "Open MoodyShelf" opens the dashboard full screen on its own, without Simple UI's bars. Close brings you back.
- On Simple UI's Home, long-press between the widgets for the same options, above Simple UI's own.
- KOReader's pull-down menu, with Simple UI's panel in it, takes the theme's colors on color screens. So do Simple UI's settings windows, with a light theme. To turn that off: Tools > MoodyShelf > Theme > "Color KOReader's menu to match".
- Simple UI wears your MoodyShelf theme: its wallpaper, colors, bars, widgets and font follow whichever theme you pick. Restart KOReader once after a font change to see it everywhere.
- Your earlier Simple UI look is saved. To get it back, turn off Tools > MoodyShelf > Theme > "Dress Simple UI in my theme". Turn off both settings before removing MoodyShelf.

![MoodyShelf as Simple UI's home screen](screenshots/simple-ui.png)

## If something goes wrong
Delete the `moodyshelf.koplugin` folder and restart. To report a problem, open an [issue](https://github.com/brinal1/MoodyShelf/issues) and describe what you tapped. The error details are in `.adds/koreader/crash.log`.

## License
[AGPL-3.0](LICENSE). The wallpapers and symbols are original artwork made for MoodyShelf. The bundled fonts are under the SIL Open Font License, except Special Elite, which is under the Apache License 2.0; their licenses are in [`moodyshelf.koplugin/fonts`](moodyshelf.koplugin/fonts).

The books and covers in the screenshots are made up.
