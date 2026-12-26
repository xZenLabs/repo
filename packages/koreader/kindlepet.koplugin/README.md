<div align="center">

# KindlePet

**A classic e-ink Tamagotchi virtual pet for KOReader (B/W & auto Color) — powered by your daily reading.**

[Español](README.es.md) • **English** • [Français](README.fr.md) • [Italiano](README.it.md) • [Português](README.pt.md)

<img src="docs/screenshots/pet_screen.png" alt="KindlePet main screen" width="320" />

</div>

---

## What is KindlePet?

**KindlePet** turns your Kindle (or any KOReader device) into a cozy e-ink Tamagotchi companion. Read a little bit every day to earn snacks for your pet, keep them clean, play quick minigames, and watch them grow from an egg into an adorable adult animal — without ever interrupting your reading flow.

### Features at a glance

- **Reading rewards food & extra challenges:** Choose your daily reading goal when your egg hatches (default: **30 min/day**, locked for that pet's lifetime until the next egg). When you reach it while reading, a small smiling pet popup appears gently at the bottom-left and grants **1–3 random foods** (plus bonus treats on **3-day streaks**) and unlocks a **daily bonus challenge** (15, 20, or 25 extra minutes) right below the main bar!
- **15-minute egg incubation mission:** Instead of hatching instantly, read for **15 minutes** to incubate your egg! Once the reading mission completes, opening KindlePet lets you name your companion, set its daily reading goal, and watch it hatch.
- **16 adoptable animals:** Discover a **Dog, Cat, Chicken, Frog, Axolotl, Squirrel, Dragon, Owl, Snake, Hamster, Shrimp, Lobster, Pony, Rabbit, Lion, or Reindeer** — each with 3 growth stages (**Baby → Young → Adult**) and gentle e-ink animations.
- **Adoption Tickets:** Earn an **Adoption Ticket** guaranteed on every **7-day reading streak**, by completing a full life with **Perfect Care** (never getting sick), or via a **2% chance** on daily goals — complete with a dedicated popup explaining your reward. When an egg hatches, spend 1 ticket to pick any of the 16 species from a paginated visual selector (`▲`/`▼`) instead of hatching at random.
- **Visual evolution & 2-day Vacation Mode:** Tap the top-left evolution arrow icon to view a silhouette preview of the next stage with progress bars for days and reading minutes. Going away from your e-reader? Tap the **island & umbrella** header icon to enable **48-hour Vacation Mode** and freeze hunger, hygiene, mood, and **natural aging**.
- **Automatic Color & B/W modes:** Looks razor-sharp on monochrome e-ink displays and automatically switches to soft pastel color sprites on color e-readers (Kobo Clara Colour, Kindle Colorsoft, etc.), with manual override in **General settings**.
- **Clean, touch-first e-ink interface:** Big circular meters with **exact percentages** sit below your hatched pet and double as quick actions — tap the **pet** to pet them (with time-of-day & absence greetings), the top-right **status badge** inside the pet box (sparkle, skull, or hungry) to see what it means right below, **fork & knife** to open the **paginated Food Pantry**, **soap** to clean up, and **smiley face** for the visual play menu.
- **Visual Food Pantry (8 items):** Monochrome or color PNG icons for **Apple, Onigiri, Burger, Ramen, Ice Cream, Cake, Green Tea**, and the rare **Golden Candy** (restores a lost reading streak without altering stats), displayed across crisp paginated 2×2 pages with out-of-stock foods dimmed.
- **Pets Album & Action History:** Tap the **book** header icon for a paginated list of every pet you have raised (open any entry to see its full visual **Profile Card** with days lived, reading minutes together, status, and **passport-style stamps** on the right side of each row: **crown** for a full happy life, **skull** for neglect, and **circular arrow** for manual reset), and tap the **clock** header icon to browse your recent actions.
- **Natural lifespan & Farewell rewards:** Each adult pet peacefully completes its natural life between **21 and 24 active days** (paused during **Vacation Mode**), showing a **Farewell popup**, awarding a **Crown stamp** in your Pets Album, a **3-item Pantry Bonus** for the next egg, and a **Perfect Care** reward (**+1 Adoption Ticket** if they never got sick).
- **2 Minigames + Cooldowns:** Tap the **Smiley** circle for a sprite-based menu with **Find Your Pet** (3 cups, 1h cooldown), **Rock, Paper, Scissors** (icon buttons, 1h cooldown), and **Pet** (30-min cooldown). Actions on cooldown turn gray with remaining minutes shown. (Manual living-pet resets also have a 24h cooldown.)
- **5 Languages:** Full **English, Spanish, French, Italian, and Portuguese** localization (auto-detected from KOReader or selectable in icon-based General settings).
- **Bookshelf, SimpleUI & ZenOS integration:** Works natively with [`AndyHazz/bookshelf.koplugin`](https://github.com/AndyHazz/bookshelf.koplugin), [`simpleui.koplugin`](https://github.com/doctorhetfield-cmd/simpleui.koplugin), and the bottom navbar of [`xZenLabs/zen-os`](https://github.com/xZenLabs/zen-os) (live pet sprite & name). All toggles live under **Settings → Widgets**.
- **Safe updates:** Your pet, inventory, tickets, streak, and history live in KOReader's `settings/` folder, completely safe when updating to newer versions.

---

## Screenshots

<div align="center">

| Main Screen & Circular Meters | Visual Food Pantry |
| :---: | :---: |
| <img src="docs/screenshots/pet_screen.png" alt="Main screen" width="280" /> | <img src="docs/screenshots/food_pantry.png" alt="Food pantry" width="280" /> |

| Shell Minigame & Reading Goal Popup |
| :---: |
| <img src="docs/screenshots/minigame_and_popup.png" alt="Minigame and reading popup" width="580" /> |

| Color Mode, Play Menu & Rock-Paper-Scissors |
| :---: |
| <img src="docs/screenshots/color_and_rps.png" alt="Color mode, mood menu and RPS minigame" width="580" /> |

| Adoptable Animals & Bookshelf/SimpleUI Widgets |
| :---: |
| <img src="docs/screenshots/animals_and_bookshelf.png" alt="16 animals and Bookshelf, SimpleUI & ZenOS integration" width="580" /> |

| v1.5 Features: 4 New Species, Passport Stamps, Widgets Menu (ZenOS) & Tappable Badges |
| :---: |
| <img src="docs/screenshots/v15_features.png" alt="v1.5 features: 4 new species, passport stamps, Widgets menu with ZenOS, lifespan and tappable badges" width="580" /> |

</div>

---

## Installation

### Option 1: KOReader App Store (Recommended)

If you use the [`appstore.koplugin`](https://github.com/omer-faruq/appstore.koplugin) plugin on your device:

1. Open **Tools → App Store → Plugins** in KOReader.
2. Search for **KindlePet** *(if you don't see it yet, tap **⚙️ → Force full refresh**)*.
3. Tap **Install** and restart KOReader.

Future updates will show up right inside **App Store → Updates** without losing your pet.

### Option 2: Manual Installation

1. Download the latest `kindlepet.koplugin.zip` from [Releases](https://github.com/Leonin04/KindlePet/releases).
2. Extract it so you have the `kindlepet.koplugin` folder.
3. Copy the entire `kindlepet.koplugin` folder into your KOReader `plugins/` directory:
   - **Kindle:** `/mnt/us/koreader/plugins/kindlepet.koplugin`
   - **Kobo:** `.adds/koreader/plugins/kindlepet.koplugin`
   - **Android:** `/sdcard/koreader/plugins/kindlepet.koplugin`
   - **PocketBook:** `applications/koreader/plugins/kindlepet.koplugin`
   - **Linux / macOS Desktop:** `~/.config/koreader/plugins/kindlepet.koplugin`
4. Restart KOReader.

---

## How to Open & Play

- **Menu:** Top menu → **Tools** (wrench icon) → **KindlePet**.
- **Gesture (recommended):** Go to **Settings → Taps and gestures → Gesture manager** and assign **KindlePet** (*General*) to any corner tap or swipe to check on your pet anytime.
- **In-app guide:** Inside KindlePet, tap the gear icon (⚙️) → **Instructions / How to play** for a full quick reference.

### Controls & Care Pace

| Action | How | Effect |
| :--- | :--- | :--- |
| **Incubate egg** | Read for **15 minutes** | Completes the egg mission so you can name your pet, set its daily reading goal, and hatch 1 of 16 animals (or use an Adoption Ticket to choose) |
| **Pet** | Tap your pet directly | Boosts mood (30-min cooldown) |
| **Feed** | Tap the **Fork & Knife** circle | Opens the paginated pantry; feeds your pet snacks earned by reading |
| **Clean** | Tap the **Soap** circle | Cleans floor messes and restores hygiene |
| **Play & Care** | Tap the **Smiley** circle | Opens sprite menu for *Shell Game* (1h), *Rock, Paper, Scissors* (1h), and *Pet* (30 min) |
| **Evolution** | Tap the **top-left arrow icon** | Shows next-stage silhouette plus days and reading minutes needed |
| **Vacation Mode** | Tap the **island & umbrella** header icon | Freezes hunger, hygiene, mood, and aging for 48 hours |
| **Pets Album & Log** | Tap the **book** or **clock** header icon | Browse your raised pets' profile cards or recent activity log |

- **Daily reader pace:** 1–2 quick check-ins a day keep your companion happy and growing (or use **48-hour Vacation Mode** when taking a break). Neglecting them for **~2–3 days** makes them sick/sad; after **~5–6 days** with zero care, they pass on and remain remembered in your **Pets Album** with a **skull stamp** (or a **circular arrow stamp** if manually reset). Well-cared companions peacefully complete their natural life at **21–24 active days** with a **Farewell popup**, a **Crown stamp**, a **3-item Pantry Bonus**, and **+1 Adoption Ticket** for **Perfect Care** (never getting sick), always keeping your pantry and tickets for a fresh egg.

---

## Bookshelf Integration (`AndyHazz/bookshelf.koplugin`)

If you also use **Bookshelf**, KindlePet includes a native shelf widget:

1. **One-tap setup:** Open **KindlePet → ⚙️ Settings → Widgets → Show on Bookshelf shelf**.
2. **Or add manually:** In Bookshelf's layout editor (`+` or long-press on a shelf), open the **KindlePet** group and add the card to any shelf (works in both **Covers** and **Spines** views!).
3. **Customize:** Long-press the Tamagotchi on your shelf → **Module settings…** to switch between **Tamagotchi** shell or **Pet only**, or toggle the name label.

---

## SimpleUI Integration (`doctorhetfield-cmd/simpleui.koplugin`)

If you use **SimpleUI**, KindlePet adds a compact **1/3-width home screen card** showing your pet's sprite on the left and its name plus live status badge/icon on the right:

1. **One-tap setup:** Open **KindlePet → ⚙️ Settings → Widgets → Show on SimpleUI home**.
2. **Or add manually:** In SimpleUI's Home Screen editor (**Arrange / Add module → Extras → KindlePet**), enable or reorder it on any row.
3. **Quick launch:** Tap the card at any time to open KindlePet; returning to SimpleUI refreshes your pet's status automatically.

---

## ZenOS Integration (`xZenLabs/zen-os`)

If you use **ZenOS**, KindlePet adds a native button to the **bottom navbar** showing your **live pet sprite** and **name** (or *Egg*):

1. **One-tap setup:** Open **KindlePet → ⚙️ Settings → Widgets → Show on ZenOS home**.
2. **Quick launch:** Tap your pet in the ZenOS bottom bar to open KindlePet (sprite and name update automatically as your pet changes; respects ZenOS's 7-button navbar limit).

---

## Contributing

Interested in adding new animals, languages, foods, or widgets? See [CONTRIBUTING.md](CONTRIBUTING.md) for architecture notes, file structure, sprite generation rules, and verification commands.

## Local Testing & Development

<details>
<summary>Run locally on Linux PC without transferring to a Kindle</summary>

- **Real KOReader on Linux desktop** (downloads official KOReader `x86_64` AppImage into `.local-koreader/` and launches at Kindle 11 6" aspect ratio):
  ```bash
  bash tools/install_koreader_linux.sh
  ```
- **Quick Python/Tkinter simulator** (with time-skip and reading test buttons):
  ```bash
  python3 tools/simulator.py
  ```
- **Rebuild sprites / release archive:**
  ```bash
  python3 tools/generate_sprites.py
  bash tools/package_release.sh
  ```

</details>
