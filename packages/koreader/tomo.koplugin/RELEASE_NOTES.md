# v2.9.3 · 2026-12-07

Tomo v2.9.3

**Linking now works.** In Settings, tap *Link a phone or Mac*. Your e-reader shows a code; type it into the Tomo app and both are the same reader, with the same rooms, letters and seeds.

**Tomo is on the App Store for iPhone, iPad and Mac.** Search for *Tomo: Reading Companion*, or go to https://apps.apple.com/app/tomo-reading-companion/id6841104433. When the app asks, choose *I already use Tomo on my e-reader* and type the code from your e-reader.

What was wrong: some e-readers had lost their place on the Tomo server and never got it back. Linking then failed every time with "Connect to Wi-Fi", even with Wi-Fi on. Messages could not be sent either, and your current book and profile changes were quietly not saved. Your e-reader now notices and mends this by itself. It does so as a new reader with a new name, which you can change in Profile.

Linking is also sturdier. It turns Wi-Fi on first if it is off, signs in if Tomo opened without Wi-Fi, and tries again if the connection is slow to wake. If a code still cannot be made, it tells you what actually went wrong.

Everything from v2.9.0 to v2.9.2 is included: seeds in the Conservatory, *Plant in Tomo* in KOReader's highlight menu, report and block on the e-reader, and one current book across all your devices.

---

**To install for the first time:** download `tomo.koplugin-v2.9.3.zip` below, unzip it, and copy the `tomo.koplugin` folder into KOReader's `plugins` folder. Full step-by-step instructions are in the README.

**Already have Tomo?** It updates itself over Wi-Fi the next time you open it.

Requires KOReader 2024.07 or later.

---

Tomo is free and made by one person. If it has given you something, you can buy me a coffee at https://buymeacoffee.com/Tokeloshe

# v2.9.2 · 2026-12-01

Tomo v2.9.2

One fix.

**The right author for the book on your e-reader.** When your e-reader told Tomo which book you had open, it sent the title without the author. If you also use the Tomo app, the book then appeared there under the previous book's author, and the seeds you had left seemed to disappear. They were never lost. Your e-reader now sends the author every time.

Everything from v2.9.0 and v2.9.1 is included: seeds in the Conservatory, *Plant in Tomo* in KOReader's highlight menu, report and block on the e-reader, and one current book across all your devices.

---

**To install for the first time:** download `tomo.koplugin-v2.9.2.zip` below, unzip it, and copy the `tomo.koplugin` folder into KOReader's `plugins` folder. Full step-by-step instructions are in the README.

**Already have Tomo?** It updates itself over Wi-Fi the next time you open it.

Requires KOReader 2024.07 or later.

---

Tomo is free and made by one person. If it has given you something, you can buy me a coffee at https://buymeacoffee.com/Tokeloshe

# v2.9.1 · 2026-12-01

Tomo v2.9.1

A small follow-up to the seeds release.

**One current book, wherever you set it.** If you also use the Tomo app on a phone, tablet or computer, the book you chose most recently is now the one Tomo keeps. Until now your e-reader repeated its own book every time it woke, and quietly took the place back. It now speaks only when you open a different book on it, or read further in the same one.

**Your place in the book stays up to date.** Tomo now reads how far you are each time it syncs, so the seeds you are shown keep pace with your reading.

Everything from v2.9.0 is included: seeds in the Conservatory, *Plant in Tomo* in KOReader's highlight menu, and report and block on the e-reader.

---

**To install for the first time:** download `tomo.koplugin-v2.9.1.zip` below, unzip it, and copy the `tomo.koplugin` folder into KOReader's `plugins` folder. Full step-by-step instructions are in the README.

**Already have Tomo?** It updates itself over Wi-Fi the next time you open it.

Requires KOReader 2024.07 or later.

---

Tomo is free and made by one person. If it has given you something, you can buy me a coffee at https://buymeacoffee.com/Tokeloshe

# v2.9.0 · 2026-12-01

Tomo v2.9.0

The Conservatory has seeds.

Until now the Conservatory waited for two readers to be in the same book in the same weeks, and for most books that never happened. So it was quiet. Now there is something to do there alone, and something to find.

**A seed is one thought left in a book.** Open the Conservatory while you are reading something and choose *Plant a seed*. Write a thought, and it stays in that book for whoever reads it next. Their seeds are waiting there for you.

**Nothing is given away.** A seed remembers how far into the book you were when you planted it, and other readers see it only once they have read that far. You can also plant one about the whole book, for every reader of it.

**Plant a line without typing.** While reading in KOReader, select a line you love and choose *Plant in Tomo*. Add a thought if you like, or plant the line as it is.

**Answer a seed, and the room blooms.** If a seed speaks to you, answer it. The book's room opens with the seed as its first line and your answer after it, and the reader who planted it finds the room waiting the next time they open Tomo, even if they planted the seed months ago.

**It works without Wi-Fi.** Most reading happens offline. A seed planted then is kept, and planted the next time Tomo is online.

A seed is words only. It is dated by the season it was planted in, and it fades after a year.

Also in this version:

- When you finish a book, Tomo asks once whether you would like to leave a seed for the next reader.
- You can now report something that should not be here, or block a reader, from the e-reader itself: on a seed's page, or by holding your finger on a message in a room.
- A book room now stays open while anyone has spoken in it within thirty days.

---

**To install for the first time:** download `tomo.koplugin-v2.9.0.zip` below, unzip it, and copy the `tomo.koplugin` folder into KOReader's `plugins` folder. Full step-by-step instructions are in the README.

**Already have Tomo?** It updates itself over Wi-Fi the next time you open it.

Requires KOReader 2024.07 or later.

---

Tomo is free and made by one person. If it has given you something, you can buy me a coffee at https://buymeacoffee.com/Tokeloshe

# v2.8.1 · 2026-11-30

Tomo v2.8.1

A small, honest fix.

**Leave Tomo now truly leaves.** Until now, choosing *Leave Tomo* in Settings cleared Tomo from your e-reader but did not remove your name and profile from the server, and opening Tomo again brought you back. That was a mistake, and it is put right: leaving now deletes your name, profile, shelf, rooms, pen pal bond and sign-in from the server at once. Words you wrote in shared rooms stay for the readers you were talking with, without your name. If Tomo cannot reach the server it now says so plainly, and nothing is forgotten until it can.

If you chose *Leave Tomo* in the past and would like everything removed, open Tomo once more and choose it again, or write to admin@lightwards.com.

Everything from v2.8.0 is included: *Link a phone* in Settings, ready for the Tomo app for iPhone, iPad and Mac that is on its way.

---

**To install for the first time:** download `tomo.koplugin-v2.8.1.zip` below, unzip it, and copy the `tomo.koplugin` folder into KOReader's `plugins` folder. Full step-by-step instructions are in the README.

**Already have Tomo?** It updates itself over Wi-Fi the next time you open it.

Requires KOReader 2024.07 or later.

---

Tomo is free and made by one person. If it has given you something, you can buy me a coffee at https://buymeacoffee.com/Tokeloshe
