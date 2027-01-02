# v0.12.0 · 2027-01-02

## What's Changed

* Add reading stats tool and resource by @athrvk in https://github.com/laughedelic/mcp.koplugin/pull/33
* Attach the plugin to each release as mcp.koplugin.zip by @athrvk in https://github.com/laughedelic/mcp.koplugin/pull/39

### Reading stats (new)
- Ask your AI app about your reading: "How much did I read this week?", "What's my reading streak?", "When will I finish this book at my current pace?"
- It covers time and pages read today, over the last 7 and 30 days and all time, your streak, a daily breakdown, your most-read books, and habits such as your busiest weekday. For the open book it adds time spent, pace and estimated time left.
- The numbers come from KOReader's built-in Reading statistics plugin, which records by default, and include the session in progress. It works without an open book too.
- For AI apps: a new `get_reading_stats` tool and a `library://stats` resource.

### Installing
- Each release now includes `mcp.koplugin.zip` with just the plugin, ready to unpack into KOReader's `plugins` folder. Plugin stores that install from release files, such as Storefront, now have the plugin to pick instead of only the ChatGPT package.

### Improvements
- Book details now include the reading status and rating you set in KOReader.
- The privacy policy lists reading statistics and library details among what connected AI apps can read.

Thanks to @athrvk for reading stats and the plugin download!

**Full Changelog**: https://github.com/laughedelic/mcp.koplugin/compare/v0.11.2...v0.12.0

# v0.11.2 · 2027-01-02

## What's Changed

* Reduce battery use of the relay client while idle by @athrvk in https://github.com/laughedelic/mcp.koplugin/pull/34
* Keep polling pending relay connections until the connect deadline by @1nwooozip in https://github.com/laughedelic/mcp.koplugin/pull/36

### Fixes
- Connecting to the relay now works on slow networks. The reader used to give up if the connection took longer than about 0.1 seconds; now it waits up to 10 seconds, as intended.

### Battery
- In remote mode the reader wakes up much less while it waits for requests: about 2 times a second instead of about 10, after a minute without a request. The first request after a quiet spell can take up to half a second longer.
- When the relay can't be reached, the reader waits longer between attempts, up to 30 seconds. It tries again right away when KOReader reports that Wi-Fi is back.
- The website's settings guide has a new section on battery use.

Thanks to @athrvk and @1nwooozip for their first contributions!

**Full Changelog**: https://github.com/laughedelic/mcp.koplugin/compare/v0.11.1...v0.11.2

# v0.11.1 · 2026-11-30

## What's Changed

* Tool titles in annotations; document the public demo reader by @laughedelic in https://github.com/laughedelic/mcp.koplugin/pull/31

### Improvements
- AI apps now get a better hint when you say "this page", "this passage" or "what I selected": they check KOReader first. Starting your first message with "in KOReader" still helps.
- Each tool now has a display title in its annotations, so AI apps and connector directories show friendly names.

### Website and docs
- ChatGPT is now tested, with setup steps next to Claude and Gemini.
- Try it before installing: on the relay's sign-in page, **Try it with a sample book** connects your AI app to a demo reader with *Alice's Adventures in Wonderland*. The reader opens in a browser tab, and **Switch to my own reader** there moves the connector over to your reader.
- The privacy policy describes what the demo reader keeps.

**Full Changelog**: https://github.com/laughedelic/mcp.koplugin/compare/v0.11.0...v0.11.1

# v0.11.0 · 2026-11-30

## What's Changed

* Offline memory: keep a saved copy on the relay for when the reader is away by @laughedelic in https://github.com/laughedelic/mcp.koplugin/pull/25

### Offline memory (new, optional, off by default)
- Your AI app can keep answering about your book while the reader is asleep or WiFi is off. Turn it on in **Settings → Network → MCP server → Offline memory** (remote mode with the public relay).
- Choose **Save my place, highlights and notes**, or **Also save the pages around my place** (the current page, 2 before and 10 after). Keep the copy for 1, 7 or 30 days after its last update. The reader asks before it starts sending, and again before it adds page text.
- The relay keeps the copy encrypted, and can open it only while one of your connected AI apps asks with its valid sign-in. It never includes the book's file name, and is updated while you read with WiFi on, also with the MCP server off. It also saves when you open or close a book, turn WiFi off in KOReader, or put the reader to sleep. It never turns WiFi on.
- Turning it off deletes the copy; switching back to place and notes deletes the copy with page text.
- While the reader is offline, AI apps keep their tools and are told the reader is offline and when it was last seen. Page turns and notes are refused with a clear message.

### Fixes
- Large requests to the relay are sent correctly when the connection takes them in pieces.
- A "%" in a highlight or note no longer breaks how it is shown in page text.

The privacy policy (`PRIVACY.md`) and the website describe what offline memory stores.

**Full Changelog**: https://github.com/laughedelic/mcp.koplugin/compare/v0.10.1...v0.11.0

# v0.10.1 · 2026-11-29

## What's Changed

* Point the MCP registry entry at the website; bump to 0.10.1 by @laughedelic in https://github.com/laughedelic/mcp.koplugin/pull/29

The registry entry now links to the website (https://laughedelic.github.io/mcp.koplugin/) and has a shorter description. The plugin itself is unchanged from 0.10.0.

**Full Changelog**: https://github.com/laughedelic/mcp.koplugin/compare/v0.10.0...v0.10.1
