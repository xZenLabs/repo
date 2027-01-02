# Turn your Kindle into a Readwise device

**Your articles, your books and your highlights from Readwise, all on your Kindle. Read without the distractions of a phone. Everything you do there goes back to Readwise.**

| Home | Articles | Books |
| --- | --- | --- |
| ![Home page: the book you are reading with a Resume button and the time left, two articles to read next, and a highlight of the day](docs/img/home-page.png) | ![Articles from Readwise Reader, in tabs: Continue, Shortlist, Later and Feed](docs/img/articles.png) | ![Covers of the books on the Reading shelf, with progress bars](docs/img/books.png) |

## What comes to your Kindle

| From | You get |
| --- | --- |
| **Readwise Reader** | The articles and newsletters you saved: what you started, your shortlist, Later and your feed |
| **Readwise Books** | The EPUBs you uploaded, on the same shelves as in Readwise |
| **Your Readwise highlights** | What you marked in those books and articles on any device, in its place on the page. One old highlight comes back each day |

And it goes both ways. What you highlight, how far you got, how long you read a book, and what you finish or archive goes back to Readwise. You keep managing everything there; the Kindle is where you read.

## Why I made this

I wanted to read what I keep in Readwise without the distractions of a phone. I had a Kindle, and I wasn't using it at all.

Now it is always in my hand. It is my go-to device.

## What it does

- **A calm home page.** The book or article you are in the middle of is one tap away, with the time it still takes. Below it are two articles to read next and one of your old highlights, a new one each day. No notifications, no counts to clear.
- **Articles to read offline.** Your shortlist, the ones you started and the newest in Later are already on the Kindle. At the end, archive and go straight to the next one.
- **One place to add books.** Upload an EPUB to Readwise. On the Kindle, tap *Get new books* and it is there.
- **Every highlight, both ways.** Mark a passage on the Kindle and it is in Readwise, ready for your daily review. Mark one on your phone and it is in the book on your Kindle. Delete it on one side and it goes on the other.
- **Your page follows you.** Read on the phone, open the Kindle, and it offers to go to the same place. Flicking ahead to look something up doesn't move it.
- **Reading time that counts.** Each session with a book goes into your Readwise stats, with how long you read and how far you got.
- **Your shelves, as covers.** Reading, Want to read and Finished, the same as in Readwise. Hold a book to move it.
- **A familiar look.** Books open in Bookerly with Kindle-like spacing, and the sleep screen shows the cover of what you are reading. You can switch this off.

It works without Wi-Fi too. What you do offline waits on the Kindle and goes out later.

| Worth remembering | Move a book | Settings |
| --- | --- | --- |
| ![One highlight in large type, with buttons to open the book at that page or see another one](docs/img/highlight.png) | ![A menu to move a book to another Readwise shelf](docs/img/move-book.png) | ![Sync now, Get new books, My highlights, Search, Readwise access token](docs/img/settings.png) |

<sub>Screens drawn on a Kindle Paperwhite, with sample books and articles.</sub>

## How it works

```mermaid
flowchart TB
    A["📰 Articles and newsletters<br/>you save"] --> R
    B["📄 EPUBs you upload"] --> R
    R(["<b>Readwise</b><br/>articles, books, highlights,<br/>shelves, reading stats"])
    R -->|"articles, books,<br/>highlights, page"| K["📖 <b>Your Kindle</b><br/>KOReader + this project"]
    K -->|"highlights, page, reading time,<br/>shelf, archived articles"| R
    R <-->|"highlights,<br/>page, shelf"| P["📱 Your phone<br/>and computer"]
```

Nothing sits in between. The Kindle talks to Readwise directly, so no computer has to stay on. Only articles from Readwise Reader and books you get through *Get new books* are synced; anything else on the Kindle is left alone.

More detail: [how the sync works](docs/how-it-works.md).

## Set it up with an AI assistant

You don't need to know how any of this works. Open [Claude Code](https://claude.com/claude-code), or another AI assistant that can run commands on your computer, and paste:

> Turn my Kindle into a Readwise device with the repo https://github.com/suhasranganath/kindle-readwise. Read AGENTS.md first and follow it. Ask me when you need something from me.

It works out which jailbreak fits your Kindle, installs the rest and checks it. You do the parts only you can do:

1. Read out your Kindle's model and firmware version.
2. Do the jailbreak steps on the Kindle.
3. Type your Readwise token on the Kindle or in your own terminal. The assistant never sees it.

## Set it up yourself

You need a jailbroken Kindle and a Readwise account.

1. **Jailbreak the Kindle.** Find the method for your model and firmware at [kindlemodding.org](https://kindlemodding.org/jailbreaking/). Keep the Kindle in Airplane Mode until you start, so it can't update itself first.
2. **Install KOReader.** In the Kindle's search bar type `;kpm update`, then `;kpm install koreader`. ([Guide](https://kindlemodding.org/jailbreaking/whats-next/getting-koreader/))
3. **Install this project.** Close KOReader and connect the Kindle by USB. [Download the ZIP](https://github.com/suhasranganath/kindle-readwise/archive/refs/heads/main.zip), unpack it, and copy the two folders in `plugins` (`home.koplugin` and `readwisesync.koplugin`) into `koreader/plugins` on the Kindle.

   Or, with Python 3, let the installer do it and check the result:
   ```bash
   git clone https://github.com/suhasranganath/kindle-readwise
   ```
   ```bash
   cd kindle-readwise && python3 scripts/install.py install --usb
   ```
4. **Eject the Kindle and open KOReader.** The home page comes up and asks for your Readwise token. Get it at [readwise.io/access_token](https://readwise.io/access_token) and type it in. It is checked right away. ([Ways to avoid typing it](docs/setup.md#the-readwise-token))
5. **Start reading.** Open *Articles*; the first time it takes a few minutes to fetch them. For your books, tap *Settings*, then *Get new books*.

   <img src="docs/img/connect.png" width="280" alt="The home page of a new install: Connect Readwise, three steps and a button to add your token">

No cable? The same commands work over Wi-Fi. See [setup](docs/setup.md), which also covers updating and uninstalling.

## Before you start

- **Jailbreaking is at your own risk.** It isn't supported by Amazon, can go wrong, and may affect your warranty. Not every firmware has a jailbreak.
- **Tested on one setup:** Kindle Paperwhite (11th generation), firmware 5.19.2, KOReader 2026.07, and a full Readwise subscription. Other Kindles that run KOReader should work, but nobody has confirmed it yet. Please [open an issue](../../issues) either way.
- **Articles are text and pictures.** PDFs and videos saved in Readwise Reader are left out.
- **DRM-free EPUBs only.** Books bought from Amazon or in the Readwise shop come without a file this can download.
- **Audiobooks stay in their own app.** Readwise can list your Audible books next to the others, but the Kindle doesn't play them here.
- **Readwise calls its Books API experimental.** Shelves and reading sessions use it, so a change there can break them until this is updated.
- **Your token stays on your Kindle.** It is only ever sent to readwise.io.

## Your Kindle can do more: a dashboard

When you aren't reading, the same Kindle can be a quiet screen for your day.

| Todos | Goals | A highlight a day | Weather |
| --- | --- | --- | --- |
| ![Today's tasks with tick boxes](docs/img/dashboard-todos.png) | ![Days left in the quarter and a list of goals](docs/img/dashboard-goals.png) | ![One highlight from your books](docs/img/dashboard-highlights.png) | ![Weather for five days](docs/img/dashboard-weather.png) |

This part comes from a separate project, **[kindle-trmnl](https://github.com/kairothq/kindle-trmnl)**, which is where this one started. Install it and a *Dashboard* tab appears at the bottom of the home page. The screens above are a customised version: upright, with tasks from Todoist and highlights from Readwise. An AI assistant can make that kind of change for you. [How to use the two together](docs/dashboard.md).

## Contributing

Reports from other Kindles are the most useful thing right now: model, firmware, KOReader version, and what worked. Fixes are welcome too; [AGENTS.md](AGENTS.md) explains the code for people and AI assistants alike.

## Thanks

To [KOReader](https://github.com/koreader/koreader), the reader underneath all of this; [kindlemodding.org](https://kindlemodding.org) for the jailbreaks and guides; [kindle-trmnl](https://github.com/kairothq/kindle-trmnl) by Divy Kairoth, the starting point; and [Readwise](https://readwise.io) for an open API.

This is an independent project. It isn't made or endorsed by Readwise, Amazon or KOReader. Code under the [MIT licence](LICENSE); the IBM Plex fonts under the SIL Open Font License ([details](NOTICE.md)).
