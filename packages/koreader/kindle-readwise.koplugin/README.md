# Turn your Kindle into a Readwise reader

**Add an EPUB to Readwise once. Read it on your Kindle. Your highlights, page and reading time go back to Readwise by themselves.**

| Home | Your shelves | Move a book |
| --- | --- | --- |
| ![Home page: the time, the book you are reading with its progress, and rows for Library and Readwise](docs/img/home.png) | ![Library: covers of the books on the Reading shelf, with progress bars](docs/img/library-reading.png) | ![A menu to move a book to another Readwise shelf](docs/img/move-shelf.png) |

[Readwise Books](https://readwise.io/books) keeps your reading in one place: your own EPUBs, your paper books, and your Kindle and Audible libraries. But there is no Readwise Books app for the Kindle, and a phone is small for a whole book.

The Kindle has the right screen, but it is built around Amazon's store. Books you bought elsewhere are second-class there, and getting their highlights out is a chore.

This project puts the two together. Your Kindle is the page, and Readwise is the memory.

## What you get

- **One place to add books.** Upload an EPUB to Readwise. On the Kindle, tap *Get new books* and it is there, ready to read.
- **Every highlight, both ways.** Mark a passage on the Kindle and it is in Readwise, ready for your daily review. Mark one on your phone and it is in the book on your Kindle. Delete it on one side and it goes on the other.
- **Your page follows you.** Read on the phone, open the Kindle, and it offers to go to the same place. Flicking ahead to look something up doesn't move it.
- **Reading time that counts.** Each Kindle session goes into your Readwise stats, with how long you read and how far you got.
- **Your shelves, as covers.** Reading, Want to read and Finished, the same as in Readwise. Hold a book to move it.
- **A calm home page.** The book you are in the middle of is one tap away. When the Kindle sleeps, it shows that book's cover.
- **A familiar look.** Books open in Bookerly with Kindle-like spacing. You can switch this off.

It works without Wi-Fi too. What you do offline waits on the Kindle and goes out later.

| Finished | Want to read | Readwise page |
| --- | --- | --- |
| ![Finished books with the month they were finished](docs/img/library-finished.png) | ![Books on the Want to read shelf](docs/img/library-want.png) | ![Two rows: Get new books, Sync highlights](docs/img/readwise.png) |

<sub>Screens drawn on a Kindle Paperwhite, with sample books.</sub>

## How it works

```mermaid
flowchart TB
    A["📄 Your EPUBs"] -->|upload once| R
    U["🎧 Audible, paper and<br/>Kindle books"] -->|tracked in| R
    R(["<b>Readwise</b><br/>books, highlights, shelves, reading stats"])
    R -->|"Get new books:<br/>one tap"| K["📖 <b>Your Kindle</b><br/>KOReader + this project"]
    K -->|"highlights, page,<br/>reading time, shelf"| R
    R <-->|"highlights,<br/>page, shelf"| P["📱 Your phone"]
```

Nothing sits in between. The Kindle talks to Readwise directly, so no computer has to stay on. Only books you get through *Get new books* are synced; anything else on the Kindle is left alone.

More detail: [how the sync works](docs/how-it-works.md).

## Set it up with an AI assistant

You don't need to know how any of this works. Open [Claude Code](https://claude.com/claude-code), or another AI assistant that can run commands on your computer, and paste:

> Set up my Kindle as a Readwise reader with the repo https://github.com/suhasranganath/kindle-readwise. Read AGENTS.md first and follow it. Ask me when you need something from me.

It works out which jailbreak fits your Kindle, installs the rest and checks it. You do the parts only you can do:

1. Read out your Kindle's model and firmware version.
2. Do the jailbreak steps on the Kindle.
3. Type your Readwise token. The assistant never sees it.

## Set it up yourself

You need a jailbroken Kindle, Python 3 on your computer and a Readwise account.

1. **Jailbreak the Kindle.** Find the method for your model and firmware at [kindlemodding.org](https://kindlemodding.org/jailbreaking/). Keep the Kindle in Airplane Mode until you start, so it can't update itself first.
2. **Install KOReader.** In the Kindle's search bar type `;kpm update`, then `;kpm install koreader`. ([Guide](https://kindlemodding.org/jailbreaking/whats-next/getting-koreader/))
3. **Install this project.** Close KOReader, connect the Kindle by USB, and run:
   ```bash
   git clone https://github.com/suhasranganath/kindle-readwise
   ```
   ```bash
   cd kindle-readwise && python3 scripts/install.py install --usb
   ```
4. **Add your Readwise token**, from [readwise.io/access_token](https://readwise.io/access_token):
   ```bash
   python3 scripts/install.py token --usb
   ```
5. **Eject the Kindle and open KOReader.** The home page comes up. Tap *Readwise*, then *Get new books*.

No cable? The same commands work over Wi-Fi. See [setup](docs/setup.md), which also covers updating and uninstalling.

## Before you start

- **Jailbreaking is at your own risk.** It isn't supported by Amazon, can go wrong, and may affect your warranty. Not every firmware has a jailbreak.
- **Tested on one setup:** Kindle Paperwhite (11th generation), firmware 5.19.2, KOReader 2026.07, and a full Readwise subscription. Other Kindles that run KOReader should work, but nobody has confirmed it yet. Please [open an issue](../../issues) either way.
- **DRM-free EPUBs only.** Books bought from Amazon or in the Readwise shop come without a file this can download.
- **Audiobooks stay in their own app.** Readwise can list your Audible books next to the others, but the Kindle doesn't play them here.
- **Readwise calls its Books API experimental.** Shelves and reading sessions use it, so a change there can break them until this is updated.
- **Your token stays on your Kindle.** It is only ever sent to readwise.io.

## Your Kindle can do more: a dashboard

When you aren't reading, the same Kindle can be a quiet screen for your day.

| Todos | Goals | A highlight a day | Weather |
| --- | --- | --- | --- |
| ![Today's tasks with tick boxes](docs/img/dashboard-todos.png) | ![Days left in the quarter and a list of goals](docs/img/dashboard-goals.png) | ![One highlight from your books](docs/img/dashboard-highlights.png) | ![Weather for five days](docs/img/dashboard-weather.png) |

This part comes from a separate project, **[kindle-trmnl](https://github.com/kairothq/kindle-trmnl)**, which is where this one started. Install it and a *Dashboard* row appears on the home page. The screens above are a customised version: upright, with tasks from Todoist and highlights from Readwise. An AI assistant can make that kind of change for you. [How to use the two together](docs/dashboard.md).

## Contributing

Reports from other Kindles are the most useful thing right now: model, firmware, KOReader version, and what worked. Fixes are welcome too; [AGENTS.md](AGENTS.md) explains the code for people and AI assistants alike.

## Thanks

To [KOReader](https://github.com/koreader/koreader), the reader underneath all of this; [kindlemodding.org](https://kindlemodding.org) for the jailbreaks and guides; [kindle-trmnl](https://github.com/kairothq/kindle-trmnl) by Divy Kairoth, the starting point; and [Readwise](https://readwise.io) for an open API.

This is an independent project. It isn't made or endorsed by Readwise, Amazon or KOReader. Code under the [MIT licence](LICENSE); the IBM Plex fonts under the SIL Open Font License ([details](NOTICE.md)).
