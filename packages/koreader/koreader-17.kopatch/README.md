# KOReader.patches

A collection of KOReader user patches that I’ve picked up and customized for my own use.

Support is limited compared to the main KOReader project. Feel free to open an issue if something isn’t working, but I may not be able to fix it unless it affects how I personally use the patch.

These patches were not originally created by me—I’ve simply edited or adapted them to suit my preferences. You’re welcome to modify and expand them however you like. If you come up with something cool, I’d love to see it!

Each patch has a short description below, and more detailed instructions or notes can usually be found at the top of the individual patch file.

### ▶ [Reader Header Enhanced (KOReader)](https://github.com/dxvgs/KOReader.patches/blob/main/2-reader-header-enhanced.lua)

<img width="517" height="178" alt="Captura de tela de 2025-12-13 11-38-05" src="https://github.com/user-attachments/assets/bfeecaf4-e0eb-4aff-8ec7-bcc39146b028" />

---------------

<img width="517" height="178" alt="Captura de tela de 2025-12-13 11-38-17" src="https://github.com/user-attachments/assets/42c2cd91-0f25-4e39-b2eb-e4b7ab54a0c7" />

This script adds a custom header to KOReader for EPUB and EPUB-like documents, displaying useful reading information in a clean and book-aware layout.

#### ✨ Features

The header displays:

📖 Book title and author, alternating automatically on each page:

Odd pages → book title

Even pages → author

📊 Reading progress percentage (e.g. 32.5%)

🕒 Current time, respecting KOReader’s 12h or 24h clock setting

📐 Smart alignment, respecting the book margins:

Left: title or author

Center: current time

Right: reading progress

The header is rendered only for EPUB-like formats, and does not affect PDFs.

#### 🧠 How It Works

The script overrides ReaderView.paintTo, preserving the original rendering behavior and adding an extra rendering layer for the header.

Key technical points:

Uses native KOReader widgets (TextWidget)

Respects document-defined page margins

Reads font settings directly from KOReader preferences

Does not interfere with the footer or other UI elements

#### 📁 Installation

Copy the file:

2-reader-header-enhanced.lua


/koreader/patches/



Restart KOReader.

#### ⚙️ Customization

You can easily tweak the script to adjust:

Font size

Font family

Top padding

Displayed content

Example:

local header_font_size = header_settings.text_font_size or 14
local header_top_padding = 5

📌 Notes

Compatible only with EPUB-like render modes

No noticeable performance impact

Ideal for readers who prefer a Kobo-style reading experience

#### 🛠️ Requirements

Updated KOReader version

Compatible device (Kindle, Kobo, Android, etc.)

#### 📜 License

Free to use, modify, and redistribute.
Credits are appreciated 🙂
