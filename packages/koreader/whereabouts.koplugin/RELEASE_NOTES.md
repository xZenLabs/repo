# v2.2.1 · 2026-12-16

**Missing places**
- Places that Gemini had found could be left off the map without a word. That no longer happens when:
  - the book prints the name in capitals, as in a chapter heading;
  - Gemini gives a longer name than the book does, such as "East Glacier Park" or "Browning, Montana" where the book says "East Glacier" or "Browning".
- With Spoiler Guard on, a place now shows from the page that first names it. Before, it could stay hidden until a later mention.

**Please know**
- Books you have already scanned keep their old results. To bring back a missing place, open its chapter and choose This Book → Scan This Chapter, or scan the whole book again.
- These fixes were tested in KOReader on a computer, not yet on an e-reader.
- There is no new map to download.
- To update, replace the whole `whereabouts.koplugin` folder. Your map, API key and scanned books are kept.

# v2.2.0 · 2026-12-16

**Map screen**
- The symbols under the map, and their words, are bigger and easier to read. The line under the map takes extra height only when the symbols need two rows.
- **A scale**, in kilometres and miles, on the world map. Turn it off under Settings → Scale.
- Places whose spot is approximate have a dashed ring and a smaller symbol, so guesses look like guesses.
- On a page that names no places, a small card says which place was mentioned last, and goes by itself. Turn it off under Settings → Last Place Mentioned.
- **Page**, **Chapter** and **Book** can always be tapped, also when there are no places to show.

**List of Places**
- Opened from the map, it starts on the same view as the map: page, chapter or book.

**Please know**
- Tried on a Kindle Paperwhite 4 and tested in KOReader on a computer. Not tested on Kobo or Android.
- There is no new map to download, and no need to scan your books again.
- To update, replace the whole `whereabouts.koplugin` folder. Your map, API key and scanned books are kept.

# v2.1.0 · 2026-12-16

**World map**
- Every country now has a name on the world map, in bold capitals, so countries and cities are easy to tell apart. When the map is zoomed far out, a small country with no room for its name appears once you zoom in.
- **Fade Map**, a new switch beside Places, makes the map paler so the book's places stand out. Countries with one of the places shown keep their names in black. It is off until you turn it on, and you can remove the switch under Settings → Fade Map Switch. Books' own maps are never faded.

**Map screen**
- The line with the switches and symbols is bigger and easier to tap.
- Capitals, cities and towns have the same lettering; the symbols tell them apart. Bold Place Names in Settings makes all the book's places bold.

**Please know**
- The new map features were used on a Kindle Paperwhite 4. The final 2.1.0 build was tested in KOReader on a computer.
- There is no new map to download, and no need to scan your books again.
- To update, replace the whole `whereabouts.koplugin` folder. Your map, API key and scanned books are kept.

# v2.0.0 · 2026-12-15

**Books with their own maps**
- A book set in a fictional world, or with fictional places in the real world, can now use the maps printed in it instead of the world map, up to 6 maps, such as an overview and its close-ups.
- Scan Book for Places also works out where the book is set: Real World, Real World With Fictional Places, or Fictional World. You can change it under This Book → Where It's Set.
- After the scan, Whereabouts offers to choose the book's maps from its pictures. **Pin Places on the Maps** then sends each map picture to Google, 1 request per map, only after asking, and pins each place where its name is printed. A place the map leaves out sits beside the place the book puts it by, marked approximate.
- The map opens on whichever map most of the page's or chapter's places are on, filling the screen. The Maps button switches maps, and a place card can show the same place on another map.
- Maps printed sideways are turned the right way up, and maps are named by the title printed on them.

**Simpler menu**
- Open Map, List of Places, Scan Book for Places, Spoiler Guard, This Book, Settings, About. Everything about the book you're reading is under This Book.

**Map screen**
- New layout, a Places switch to see the map's own names, Bold Place Names in Settings, and a third order in List of Places: In Story Order.
- Shorter questions and messages throughout.

**Please know**
- Books with their own maps were used on a Kindle Paperwhite 4 during development. The final 2.0.0 build was tested in KOReader on a computer.
- Pinning places sends the map pictures to Google. Google's free tier allows only a limited number of requests a day; long books with several maps can reach it. Finished chapters and maps are kept.
- To update, replace the whole `whereabouts.koplugin` folder. Your map, API key and scanned books are kept.

# v1.1.0 · 2026-12-15

# Whereabouts v1.1.0

**Kobo and Android**
- Scans and Download Map now work on devices without `curl`, such as Kobo and Android. Whereabouts uses KOReader's own connection there, and checks Google's and GitHub's certificates before anything is sent. Kindles keep using `curl`.
- When a map is refused, the message now says which file is wrong and why, for example a file that was not copied whole.

**New**
- **List of Mentions**, on a place's card: every time the place comes up in the book, with chapter, page and the words around it. Tap one to go to that page; Back returns you. With the Spoiler Guard on, it stops at your page.
- **Show on Map** now opens the book map on the place, with Page, Chapter and Book as usual, so you see the book's other places around it.

**Please know**
- Tested in KOReader on a computer, with and without `curl`. Version 1.0.0 was used on a Kindle Paperwhite 4; 1.1.0 has not yet been tried on a real Kindle, Kobo or Android device. Reports are very welcome.
- If your map was refused before, update to this version and open Whereabouts again: the message now says what is wrong. Please include it, and the lines with "Whereabouts" in `koreader/crash.log`, when you report a problem.
