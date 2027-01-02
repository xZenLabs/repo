# Tindle OS

Tindle OS is a home for a jailbroken Kindle: your month, your books, your habits and a few small things to do, all in 16 greys. It runs as a KOReader plugin, and you can add your own private website that syncs with it.

![The homepage: a landscape in flat colours, and a Kindle you can tap](docs/tindle.png)

## Try it

Open [the homepage](https://tindle.tgoyal.me) and use the whole system in your browser. It runs the Kindle's own code, translated for the web.

## What it does

- **Today:** the month in a look you choose, with your to-dos and habits. One tap away, the whole month with everything in it. Home can open either, or the library.
- **Library:** your books drawn as a bookcase, with tags. Manga stand as boxes, covers or numbered spines, and open as a list, covers or numbers.
- **Artifacts:** a web page you made, with or without Claude, becomes pages for the Kindle. Your website runs it once, presses every button, and links the pages the way the buttons did, so tabs, steps and quizzes still work when you tap them. A long one, like a course with a page for every lesson, becomes a book with chapters.
- **In a book:** the time in the corner, a line with the title, page and battery if you like, and a reading bar with single pages, chapters and the light. Text, bookmarks and the rest are under More. Only one chapter stays in memory.
- **Manga:** hold a page to look closer, with a small map of the page in the corner you choose. The next chapter is there without a loading note. Pages made for the screen are shown dot for dot, and thin letters can be made crisp or bold.
- **Habits:** two weeks of boxes to tick, or a year of small squares. Some habits, like reading, tick themselves.
- **Words:** 126 everyday words with how to say them, and 23 sound lessons.
- **Puzzles:** Sudoku, Campsite, Day and night, Five letters and Pairs. Made on the Kindle, with hints that explain themselves, and a new one each day.
- **Focus, Music, Claude:** a focus timer, buttons for Spotify playing somewhere else, and how much of your Claude plan is used. Any extra page can be moved or switched off.
- **System:** the right time even where time zones changed, a battery estimate that says what it is made of, memory, and what takes up storage. KOReader's extras that Tindle OS doesn't need stay switched off, and one switch brings them back.
- **Looks:** two on the Kindle and eleven more on the website: a tear-off pad, a stamp album, a vending machine, a line of sheet music and others. Also sleep screens that never show your to-dos, wallpapers full of doodles with somebody hiding in them, pages of pen drawings to copy from, and a desk clock.
- **Updates over Wi-Fi:** if a new version can't start, the last one that worked comes back.

## What you need

- A jailbroken Kindle with [KOReader](https://github.com/koreader/koreader) installed.
- Tindle OS was made and tested for a Paperwhite with a 1272 x 1696 screen. Other screens should scale, but they are untested.

## Install

Never done anything like this? Give this to ChatGPT, Claude or whichever AI you use:

> Help me put Tindle OS on my Kindle. First read https://tindle.tgoyal.me/setup.txt, it has every step. Ask me which Kindle I have, whether it's jailbroken and what computer I use. Then give me one step at a time and wait until I say it worked. Never ask me for a password.

Or do it yourself:

1. Download `tindle-os-<version>.zip` from this repository's Releases page and unzip it.
2. Connect the Kindle to your computer by USB.
3. Copy the `tindle.koplugin` folder into `koreader/plugins/` on the Kindle.
4. Eject the Kindle.
5. Start KOReader. Tindle OS opens by itself.

If KOReader will not start, delete `koreader/plugins/tindle.koplugin` over USB and look at `koreader/crash.log`.

## Your own website (optional)

Tindle OS works without a website. With one, you have a box that takes to-dos, links and books and shows what is on the way to the Kindle, every setting next to a live copy of its screen, manga fitted to the screen, and new versions over Wi-Fi. It runs on a free Cloudflare account and it is yours alone.

[![Deploy to Cloudflare](https://deploy.workers.cloudflare.com/button)](https://deploy.workers.cloudflare.com/?url=https://github.com/tejalgoyal2/tindle-os)

The button copies this project to your GitHub account, asks for a password and puts the site online. [SETUP.md](SETUP.md) has the rest, and the way without the button.

## Make your own from it

This is one person's Kindle, shared as it is. Take the parts you like and build the rest your way. These work well as a start:

| You want | Look at |
|---|---|
| A home screen that opens instead of KOReader's file list | `main.lua` and `app/app.lua`, in `tindle.koplugin/` like all `app/` files here |
| Your own way to draw a month | a folder in `looks/`, `week` is the easiest to read |
| Puzzles that are made on the Kindle and explain their hints | `app/puzzle.lua`, `app/camp.lua`, `app/twins.lua`, `app/sudoku.lua` |
| Books and settings over Wi-Fi, with the certificate checked | `app/link.lua`, `app/sync.lua` and `website/src/` |
| The next manga chapter without waiting | `app/room.lua` |
| Web pages with buttons, turned into a PDF with links | `website/src/press.js` and `website/src/page.js` |
| Real KOReader on your computer, to break things there first | `dev/kindle.sh` |

The licence asks one thing of you: if you share your version, share its code too.

## How it's built

| Folder | What is in it |
|---|---|
| `tindle.koplugin/` | The Kindle app, in Lua. `main.lua` starts it and everything else is in `app/`. |
| `website/src/` | The server: one Cloudflare Worker and one Durable Object with SQLite. |
| `website/public/` | The web pages. |
| `website/lua.mjs`, `website/kindle.mjs` | The translator that turns the Kindle's Lua into JavaScript for the browser. |
| `website/pack.mjs` | Packs the Kindle app into the Worker and gives it a version number. |
| `looks/` | Extra calendar looks. One travels to the Kindle only when you choose it. |
| `extras/` | A small program for a Mac that sends your Claude Code usage to your own site. |
| `dev/` | Tools for running and testing without a Kindle. `dev/doodles.mjs` turns icons into doodles, `dev/pen.py` collects the pen drawings. |
| `wrangler.jsonc`, `package.json` | Only for the button above. |

Nothing here uses outside libraries. Wrangler, Cloudflare's command line tool, is its only development dependency. An artifact may bring its own: a React one loads React, Babel and Tailwind from public servers while Cloudflare's browser runs it.

## Developing

Website (Node 22 or newer):

```sh
cd website
npm install
node pack.mjs
npm run check
```

`npm test` also checks the server, on a local copy of the site. For that, first put a line `PASSWORD=` followed by 12 characters or more in `website/.dev.vars`.

After changing the Kindle app, run `npm run tested`. It runs the Kindle's code in Node with a robot tapping around, and lets `pack.mjs` give it the next number.

There are also tools for real KOReader inside Docker, if you want them:

```sh
docker build -t tindle-ko dev
KO_DIR=/path/to/unpacked/koreader KO_OUT=/path/to/work/folder dev/ko.sh up
KO_OUT=/path/to/work/folder dev/ko.sh test
```

`KO_DIR` is an unpacked KOReader for Linux. The top of `dev/ko.sh` lists the other commands. `dev/monkey.sh` lets robots tap at random to shake out crashes.

## Safety

- Jailbreaking a Kindle is your own responsibility.
- Never update the Kindle's firmware.
- Never tap **Restore** under Rename OTA Binaries in KUAL.

Either of the last two can lock you out of the jailbreak. Updating KOReader is fine.

## Licence and credits

Tindle OS is licensed under [AGPL-3.0](LICENSE), because it is a plugin for KOReader, which is AGPL-3.0.

The fonts are Kaisei Tokumin and Zen Kaku Gothic New, both under the SIL Open Font License. Their licences are in `tindle.koplugin/app/fonts/`. The small drawings in the doodles, the stamps and the snacks are made from [Matita](https://github.com/matita-dev/icons) (MIT, see `website/public/doodle-set.js` and `looks/MATITA.txt`). The pen drawings are [Open Doodles](https://www.opendoodles.com) and [Open Peeps](https://www.openpeeps.com) by Pablo Stanley (CC0), and sketches from [How Do Humans Sketch Objects?](https://archive.cg.tu-berlin.de/?p=42) by Mathias Eitz, James Hays and Marc Alexa, SIGGRAPH 2012 ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)), picked, smoothed and inked again. The books shown in the demo are out of copyright.

Kindle is a trademark of Amazon. This project has nothing to do with Amazon or the KOReader team.
