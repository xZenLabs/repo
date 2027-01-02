# Whereabouts for KOReader

See where the places in your book are, on an offline world map, or on the maps printed in the book itself. Scan a book once, then glance at the map while you read.

**Version:** 2.8.6  
**Works with:** EPUB books. Looking up a single name also works in PDFs.  
**Needs:** a one-time 62 MB map download, and your own Google Gemini API key to scan books.

| A book set in the real world | A place and its line |
|---|---|
| <img src="images/world-map.png" width="300" alt="World map with the places in Around the World in Eighty Days"> | <img src="images/place-card.png" width="300" alt="Card for Calcutta with the sentence it comes from and the chapter"> |
| **The places in one chapter, with a scale** | **A page without places: the last one mentioned** |
| <img src="images/chapter-map.png" width="300" alt="Map of India with the places in one chapter and a scale in kilometres and miles"> | <img src="images/last-place.png" width="300" alt="Map of India with Bombay pinned and a card saying it is the last place mentioned"> |
| **Places switched off: the map and its countries** | **Fade Map: the book's places stand out** |
| <img src="images/places-off.png" width="300" alt="The world map with its country names in bold capitals and the book's places hidden"> | <img src="images/fade-map.png" width="300" alt="The same map, paler, with the book's places in black"> |
| **My Atlas: the places from all your books** | **Every country, capital, city and town in it** |
| <img src="images/atlas-map.png" width="300" alt="World map with the places collected from two books"> | <img src="images/atlas-list.png" width="300" alt="List of the atlas's places with buttons for All, Countries, Capitals, Cities and Towns"> |
| **Map Sleep Screen: where the story is now** | **Or My Atlas, at another place each time** |
| <img src="images/sleep-book.png" width="300" alt="Sleep screen with a map of the South China Sea, the book's cover, chapter, a quote and a progress bar"> | <img src="images/sleep-atlas.png" width="300" alt="Sleep screen close up on one place of the atlas, with a quote from the book it is in"> |
| **Endpaper Map: when you finish a book** | **Coordinates: the same maps on all your devices** |
| <img src="images/endpaper-map.png" width="300" alt="Picture of a finished book's map with its most mentioned places below"> | <img src="images/coordinates.png" width="300" alt="The Coordinates menu: Show My Coordinates, Sync Coordinates, Sync All Books, Remove Coordinates"> |
| **My Atlas and Sync All Books, with no book open** | **Changed on two devices: which map to keep** |
| <img src="images/main-menu.png" width="300" alt="The Whereabouts page in KOReader's main menu with My Atlas and Sync All Books"> | <img src="images/which-map.png" width="300" alt="Question which map to keep: this device Pinned, the other device Unpinned, each with its number of places"> |
| **Fictional places in the real world: the book's own map** | **Every place, on whichever map shows it** |
| <img src="images/treasure-island-map.png" width="300" alt="The map in Treasure Island with its places pinned on it"> | <img src="images/places-list.png" width="300" alt="List of places in Treasure Island, with Bristol under On Other Maps"> |
| **A fictional world** | **A place on the book's map** |
| <img src="images/pooh-map.png" width="300" alt="The map of the Hundred Acre Wood in Winnie-the-Pooh with its places pinned"> | <img src="images/pooh-card.png" width="300" alt="Card for the Hundred Acre Wood with the line it comes from"> |

*Pictures: Around the World in Eighty Days, by Jules Verne; Treasure Island, by Robert Louis Stevenson; Winnie-the-Pooh, by A. A. Milne, with E. H. Shepard's map.*

## What it does

- **Open Map** shows the places on your page, in the chapter or in the whole book. Tap a pin to see where it is, the sentence of the book it comes from, and the chapter it first comes up in.
- **List of Mentions**, on a place's card, lists every time the place comes up in the book, with chapter, page and the words around it. Tap one to go to that page.
- **List of Places** shows every place from A to Z or by kind, with how often it is mentioned. Filter it to this page, this chapter or this book.
- **Scan Book for Places** finds the places for you, once per book. You can keep reading, stop, and carry on later. Tap it while it runs to see how far it is. The menu shows how much is done, and says **Not Complete** until everything is. If Gemini refuses to read a chapter because of what is in it, the scan goes on without it. That chapter then shows the places known from the rest of the book, and the message at the end names it.
- **More Scans** has **Scan Chapter**, for the chapter you are in, and **Scan Offline**, for the whole book or this chapter, which needs no internet and no API key. The offline scan looks for names from the map's own place list. It is quick, but it misses places and makes more mistakes. **Auto Scan** scans each new book by itself when you first open it. It is off until you turn it on; without Wi-Fi it waits, and if you close the book it goes on the next time.
- **Show on Map** looks up a name you select in the text and opens the map on it, with the book's other places around it. It needs no scan and no internet.
- **Edit** a pin to correct it, or hold your finger on the map to add a place. A place shown as Other can be given another symbol with **Change Symbol**. Your changes are kept if you scan again.
- **Hide from Map**, under Edit, keeps a place off the map, the sleep screen and My Atlas. It stays in the List of Places, marked (Hidden), and **Show on Map Again** brings it back.
- **My Atlas** is a world map of the countries, capitals, cities and towns from the scanned books on this device, as far as you've read them. Only places that Gemini found go in it, not those from **Scan Offline**. It also opens without a book, under **Tools → Whereabouts** in KOReader's main menu. Its list can show just one of those kinds. The **shuffle** button (two crossing arrows) goes to a random place, close up, with a quote from the book it is in. Tap the card, or the button again, for another. Under **Settings → Atlas Settings**, **Places to Show** picks the kinds on the map, **Finished Books Only** leaves out what you are still reading, and **Keep Deleted Books in My Atlas** also shows books you deleted and books that are only on your other devices.
- **Spoiler Guard** hides places that come up after your page. It is on for fiction and off for history. A scan works out which the book is, and you can change either: **This Book → Book Type**, or Spoiler Guard itself, which each book remembers.

After a scan, the map and the list work without internet.

## Reading the map

- The map uses the book's own name for a place, such as Bombay. Tap it to see today's name.
- Countries are in **bold capitals**. Capitals, cities and towns share one lettering, and their symbols tell them apart. A small country may only be named once you zoom in.
- The **Places** switch at the left end of the line under the map hides the places, so the map's own names show. Switch it on again to bring them back.
- The **Fade Map** switch beside it makes the world map paler, so the book's places stand out. Countries with one of the places shown keep their names in black. If you don't use it, turn off **Settings → Fade Map Switch**.
- On a page or in a chapter that names no places, the map shows the last place mentioned before it, even in an earlier chapter, and says so for a moment. If you turn off **Settings → Last Place Mentioned**, it opens on the chapter instead, and **Page** shows the map without places.
- When a page names more than one place, **Page** opens on the first, with a card at the bottom of the map. Tap its arrows or swipe across it to go from one place to the next, and tap the name for its details. If you don't use the card, turn off **Settings → Page View Places**. The map then opens where most of the page's places are, and the target button shows them all.
- **Settings → Map Opens On** chooses the view the map opens on: **Default** (the page, or the chapter or book when there is nothing to show), **Page**, **Chapter** or **Book**.
- **Page**, **Chapter** and **Book** switch what is shown, and the map stays where it is, unless **Page** has several places to go through. **List of Places**, opened from the map, starts on the same view.
- **+** and **−** zoom in small steps. On the world map, pinching with two fingers moves three steps at once. The closest zooms enlarge the most detailed map there is, so they pull places apart but show no more detail, and the map's own lettering gets large.
- A book's own map always opens showing the whole map, edge to edge across the screen.
- **Settings → Bold Place Names** makes all the book's places bold, which can be easier to read on some screens.
- **List of Places** can be A–Z, By Kind, or **In Story Order**: the order places first come up in the book, so reading down the list follows the story.

## Sleep screen and Endpaper Map

Turn on **Settings → Map Sleep Screen → Use the Map as Sleep Screen** to see a map when the device sleeps, with the cover, chapter, a line from the book and how far you are below it. It never shows anything past your page, and sends nothing.

- **Show the Book's Map** moves with the story: it shows the part of the world your chapter is in. Turn off **Zoom In on the Story** for the whole book's map.
- **Show My Atlas** goes to another of your places each time, close up, with a quote from the book it is in. Turn off **Rotate Places in My Atlas** for the whole world, or **Show Quotes in My Atlas** for the names only.
- **Endpaper Map** is like the maps printed inside the covers of a book. When you finish a scanned book, a map of all its places comes up, once for each book, and is saved as a picture in `koreader/whereabouts_maps`. It is on until you turn it off.

A book with no places yet gets a plain map. With no book open, you see the last book's map. On a Kindle with ads, the map takes the place of Amazon's sleep screen while this is on. Android and PocketBook devices draw their own sleep screen too, so there you only get the Endpaper Map.

## Coordinates: the same maps on all your devices

Scan a book on one device, and its map can come to your others by itself. It is off until you set it up, and needs no account.

1. On the first device choose **Settings → Coordinates (Sync Devices) → Get Coordinates**. You get a code of 12 letters and numbers.
2. On the other device choose **Enter Coordinates** and type the code.

After that it syncs whenever Wi-Fi is already on: when you open or close a book, and soon after you change its map. **Sync Coordinates** does it at once. The book must be the same file on both devices. Your settings and API key are not synced.

**Sync All Books** does it for every book on the device. It is under **Settings → Coordinates** in a book, and under **Tools → Whereabouts** in KOReader's main menu when no book is open. There is a gesture for it too. It runs in the background: keep reading, and open or close books. Choose it again to see how far it is or to stop it. If Wi-Fi goes, it waits and carries on when Wi-Fi is back. Books you haven't opened yet get their maps as well, ready for when you do, and KOReader still shows them as new. A map that was changed on two devices is left alone until you open that book.

If the same book's map was changed on two devices, you are asked which one to keep when you open the book. The question shows how many places each map has, and whether it is **Pinned** (Gemini has scanned the book) or **Unpinned** (it hasn't). **Remove Coordinates** stops syncing on that device, and can erase what is online. **Show My Coordinates** shows your code again on any device that has it. Once it is off all of them, it can't be recovered.

## Books with their own map

For a story with a fictional world, or fictional places in the real one, Whereabouts can use the map printed in the book instead of the world map.

1. Choose **Scan Book for Places**. It also works out whether the book is set in the real world, the real world with fictional places, or a fictional world. You can change this under **This Book → Where It's Set**.
2. For a fictional world it offers to choose the map after the scan, and for a real-world book with fictional places when one of its pictures is clearly a map. Any time, use **This Book → Book's Maps → Choose Maps from the Book…**. The book's pictures are shown one at a time, likely maps first; close a picture to choose **Add This Map**, **Next Picture** or **Done**. A book can have up to 6 maps, such as an overview and its close-ups. Hold a map in the **Maps** list to make it the one the book opens on.
3. The scan ends by pinning the places on the book's maps: Gemini finds where each place's name is written on each map. This takes 1 request per map. If you add a map after the scan, the places are pinned on it straight away. A place a map leaves out is pinned beside the place the book puts it by, shown as approximate.

The map opens on whichever map holds most of the places on the page or in the chapter: a close-up when the story is in one area, the world map for places in the real world. The **Maps** button on the map screen switches between the world map and the book's maps. A place on more than one map has **Show on …** on its card, which opens the other map with the place in the middle. In **List of Places**, places shown on another map are listed under **On Other Maps**, and places no map shows under **Not on the Map**.

Each map is named by the title printed on it, such as "The South", which Gemini reads with the names; otherwise by its caption in the book, or by the places it shows. On the **Book's Maps** screen, **Rename a Map…** gives it your own name and **Remove a Map…** takes one map away; **Use World Map Only** removes them all.

## Install

1. Install **Whereabouts** from the Storefront plugin, or do it by hand: download `Whereabouts_v2.8.6_Manual_Install.zip` from [Releases](https://github.com/kar1walsh/whereabouts.koplugin/releases), unzip it, and copy the `whereabouts.koplugin` folder into `koreader/plugins/`.
2. Restart KOReader and open a book.
3. Open **Tools → Whereabouts → Open Map**. The first time, it takes you through three steps: the world map download, your API key (see **Scan a book** below) and a first scan. Tap **Not Now** at any step to leave it for later. You can keep reading while the map downloads, and carry on later if the Wi-Fi drops.

If the download does not work on your device, get the zip from [whereabouts-map](https://github.com/kar1walsh/whereabouts-map/releases) and unzip it into the `koreader` folder, so that `koreader/whereabouts_pack/pack.lua` exists.

To update, replace the whole `whereabouts.koplugin` folder. Your map, API key and scanned books are kept elsewhere.

## Scan a book

1. Create an API key in [Google AI Studio](https://aistudio.google.com/app/apikey).
2. Open an EPUB and enter the key in **Tools → Whereabouts → Settings → Gemini API Key**. The setting is only there while a book is open. A new key can take a minute to start working.
3. Choose **Scan Book for Places**. It tells you roughly how many requests it needs before anything is sent.

*Around the World in Eighty Days* took 8 requests. A very long history book may need 25 to 45. Each of the book's own maps adds 1 request. Google's free tier allows only a limited number of requests a day, and its limits and prices change, so check the [pricing page](https://ai.google.dev/gemini-api/docs/pricing) first. If you reach the limit, Whereabouts shows Google's message; finished chapters and maps are kept, and **Scan Again** carries on.

## What is sent to Google

- **Book text is sent only when you start a scan, or if you turn on Auto Scan.** Otherwise opening a book, turning a page or opening the map sends nothing. The first time you open the map for a book, it offers to scan it; nothing is sent unless you say yes. The offline scan never sends anything.
- **Auto Scan** (under More Scans, off until you turn it on) sends each new book's text the first time you open it, without asking, and uses your requests.
- A scan sends the text of the chapters being scanned, with the book's title and author, to Google's Gemini API, using your own key.
- **A book's own maps are sent only if you have added them** under Book's Maps. Each map picture goes to Gemini with the names of the book's places, 1 request per map, at the end of a scan or when you add a map to a scanned book.
- There is no tracking. The map comes from GitHub, and the only other server is the one for Coordinates, below.
- Your key is kept in KOReader's settings on your device. It is not encrypted, so take care when sharing settings or backups.
- Google may use text sent on its free tier to improve its products. Check its [terms](https://ai.google.dev/gemini-api/terms) before you scan.

## What is sent if you use Coordinates

Nothing, until you choose **Get Coordinates** or **Enter Coordinates**.

- **What is sent:** each scanned book's places, your changes to them, the choice of maps, and My Atlas, with the titles of its books. The book's text, the quotes and your Gemini key are never sent. Each device puts the quotes back from its own copy of the book.
- **It is locked before it leaves your device**, with a key made from your Coordinates. The server is never sent your Coordinates, so whoever runs it can't read your books' titles or places. Anyone who has your Coordinates can see and change your maps, so keep them to yourself.
- **Where it goes:** a small server the maintainer runs on Cloudflare. It keeps the locked data, its size and when it was last used. Like any website, Cloudflare sees your device's internet address.
- **How long:** what hasn't been used for 400 days is deleted. **Remove Coordinates → Remove and Erase What's Online** deletes it at once.
- This is a free service run by one person, with no promise that it will always be there. Your maps stay on your devices either way.

## Good to know

- **Some places will be wrong.** Gemini can mistake a ship or a person for a place, or pick the wrong town of the same name. History books with many small places are the hardest. You can edit or remove any pin.
- **Scale**: the bottom left corner of the world map shows kilometres and miles, for the middle of the screen. It changes as you zoom. Turn it off under **Settings → Map Scale**. A book's own map has none.
- **A dashed ring around a symbol means its spot is approximate**: Gemini's estimate, or a fictional place.
- **Google is sometimes busy.** The scan tries again by itself after 15, 30 and 60 seconds, then stops and shows Google's own message. Finished chapters are kept: choose **Scan Again**, or Scan Book for Places later, to carry on.
- **The map shows today's borders.**
- **Other languages:** tested only with short sample texts so far. In scripts such as Russian, Greek and Japanese, places are shown as approximate.
- **Show on Map missing from the dictionary popup?** Turn it on in Search → Settings → Dictionary settings → Customize buttons.

## Tested on

Kindle Paperwhite 4 with KOReader 2026.07.1. Coordinates, Sync All Books, My Atlas and the sleep screens were tried on two Kindles; the other changes from 2.6.1 on were tested mostly in KOReader on a computer, with made-up answers in place of Gemini's. It has not been tested on Kobo, Android or other devices yet. From 1.1.0, devices without `curl`, such as Kobo and Android, use KOReader's own connection for scans and the map download. Reports from those devices are very welcome.

## Report a problem

[Open an issue](https://github.com/kar1walsh/whereabouts.koplugin/issues) with your device, your KOReader version, what you tapped and the message you saw. Please don't post your API key or long passages from a book.

## How it was made

The idea, the design decisions and the testing on a Kindle are the maintainer's. The code was written with a lot of help from Anthropic's Claude. Corrections and improvements are welcome.

## Credits and licence

- Places: [GeoNames](https://www.geonames.org), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), filtered and modified.
- Map data: [Natural Earth](https://www.naturalearthdata.com), public domain.
- Built for [KOReader](https://github.com/koreader/koreader).

Whereabouts is licensed under the GNU Affero General Public License v3.0. See [LICENSE](LICENSE).
