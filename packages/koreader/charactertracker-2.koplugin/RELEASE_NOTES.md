# v2.1.2 · 2026-11-03

[charactertracker.koplugin.zip](https://github.com/user-attachments/files/34299296/charactertracker.koplugin.zip)
Small addition!
- The ability to add selections of text to places and compendium entries

To update the plugin go into your plugins folder (koreader>plugins>charactertracker.koplugin) and replace main.lua and meta.lua or just replace the entire folder. (book data is stored in a separate area)
 Thanks to u/craftytexangirl because I would not have released this without their request

# v2.1.1 · 2026-10-14

[charactertracker.koplugin.zip](https://github.com/user-attachments/files/33411388/charactertracker.koplugin.zip)

Small fix and updates to the family tree for stability and convenience 
- To update the plugin simple go into your plugins folder (koreader>plugins>charactertracker.koplugin) and replace main.lua and meta.lua or just replace the entire folder. (book data is stored in a separate area)

Thanks to u/maeionic for triggering this update and reporting bugs!

# v2.1.0 · 2026-10-10

[charactertracker.koplugin.zip](https://github.com/user-attachments/files/33272280/charactertracker.koplugin.zip)

Hello! First update of this plugin! There are many new features, convenience and bug fixes!
- To update the plugin simple go into your plugins folder (koreader>plugins>charactertracker.koplugin) and replace main.lua and meta.lua or just replace the entire folder. (book data is stored in a separate area)

### New Features
**Family Tree**
The Family Tree allows you to map relationships between a family and even relationships between friends. You can now see a visual representation of these relationships. 
<img width="1236" height="1648" alt="Reader_The Foxglove King -- WHITTEN, HANNAH -- 2023 -- Orbit -- e53de46561a4211b1322fdeb9bf6f5a6 -- Anna’s Archive epub_p244_2026-10-09_175610" src="https://github.com/user-attachments/assets/05b78a1c-537d-4398-97b6-08097929bfe4" />

Relationship Tree allows you to map sentiments, dynamics and relationship types between characters as well. 
<img width="1236" height="1406" alt="FamilyTree_Fri_2026-10-09_20-00-25" src="https://github.com/user-attachments/assets/131b19af-46e5-448a-8e9d-dfa9fba59434" />
 

**Timeline**
Log events that happened in the book through 2 modes, timeline and list view. You also are able to link people, compendium entries and places to timeline events to clearly see what happened and who was involved.
<img width="1236" height="1553" alt="Timeline_Main_2026-10-09_00-04-25" src="https://github.com/user-attachments/assets/2ae0572f-d286-4779-af46-0422339b4a68" />

<img width="1236" height="1648" alt="Reader_The Foxglove King -- WHITTEN, HANNAH -- 2023 -- Orbit -- e53de46561a4211b1322fdeb9bf6f5a6 -- Anna’s Archive epub_p250_2026-10-09_001826" src="https://github.com/user-attachments/assets/00c01130-b1c3-45b1-a4d3-0bfbdfbc4c56" />



**Module customization**
You are now able to customize which modules/sections you see throughout this plugin, for example in the "edit character" section if you are not going to use the "factions" button 
- I also realized when i wanted to read a different book that these settings should be changeable when you're in a different genre of a book, so now you can make templates of your preferred layout and and apply them to different books, like having a fantasy layout for fantasy and a thriller layout for thrillers and so on.
<img width="1236" height="1648" alt="Reader_The Foxglove King -- WHITTEN, HANNAH -- 2023 -- Orbit -- e53de46561a4211b1322fdeb9bf6f5a6 -- Anna’s Archive epub_p244_2026-10-09_020658" src="https://github.com/user-attachments/assets/f4af0700-7bab-40dd-ac08-5a91ef34e379" />
<img width="1236" height="1648" alt="Reader_The Foxglove King -- WHITTEN, HANNAH -- 2023 -- Orbit -- e53de46561a4211b1322fdeb9bf6f5a6 -- Anna’s Archive epub_p244_2026-10-09_213405" src="https://github.com/user-attachments/assets/8199c244-e99c-43d2-965a-2707128ea4a7" />

**Convenience Fixes**
- It should add every word when turning selections into characters.

- Now you can add selections of the text to specific sections like abilities and appearance, etc. and you can also take notes on the highlights as well
To highlight, select text, select "character" and select "add selection as topic highlight.." pick the topic and character to allot this too. 
to take notes of highlights, go to a character, press topics, press the topic the highlight is in and then choose which quote you wanted to take notes on!
<img width="1236" height="1648" alt="Reader_The Foxglove King -- WHITTEN, HANNAH -- 2023 -- Orbit -- e53de46561a4211b1322fdeb9bf6f5a6 -- Anna’s Archive epub_p244_2026-10-09_213447" src="https://github.com/user-attachments/assets/7549ddce-9e98-4f34-9df3-5d61a3035812" />

**Small Visual Overhaul**
I have reduced the section headers from taking up 3 rows to now 1 to make it easier to see more information, and to make it look a bit nicer. I have also now turned the plethora of "hide..." on page 3 into its own dedicated settings with some organization.

**Families, Compendium & Places**
Families was what i especially focused on but the compendium and places module also now have more detail to them, organization and synchrony. 

Bug Fix
Import Character should no longer crash KOreader. 

v2.1.0.
This release builds upon the original project as a fork

Thank you to 
u/falfalfal1997, u/cocoreysa, u/Sad-Bobcat-6313 and u/HatOtherwise1103 for suggestions and/or bug reports

Plugin forked from:
https://github.com/Arararararagi/charactertracker.koplugin

Original plugin
https://github.com/Shac0x/charactertracker.koplugin

# 2.0.0 · 2026-10-06

[charactertracker.koplugin.zip](https://github.com/user-attachments/files/33170504/charactertracker.koplugin.zip)

Character Tracker is an organizational tool for KOreader. Access it from the status bar's tool tab when inside a book or bind gestures to it through the gesture manager.

Place it in your plugins folder at koreader>plugins

### Features
**Character List**
Keep track of the characters in your book and quickly view their information. 

**Edit Character List**
Add, remove, and edit characters directly from the tracker. This makes it easier to keep your character list updated as you progress through a book.


**Places**
Keep track of important locations and places mentioned throughout the story.

**Compendium**
Store important terms, events, concepts, and other information that doesn't fit into the character or location lists.

**Families**
Track family relationships and connections between characters. 

**Gestures**
Easily access it through applying gestures in the gesture manager.

**Underline**
Easily remember who a character is, where a place is or any aspect of a book by simply clicking on the word after logging it. 

v2.0.0
This release builds upon the original project as a fork

Plugin forked from:
https://github.com/Arararararagi/charactertracker.koplugin

Original plugin
https://github.com/Shac0x/charactertracker.koplugin
