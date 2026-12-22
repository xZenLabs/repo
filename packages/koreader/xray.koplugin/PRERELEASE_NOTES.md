# 26.12.21-beta2 · 2026-12-21

## 26.12.21-beta2

### Fixed
- **Reasoning models on OpenRouter should no longer run out of room before they answer.** Your *AI Model Reasoning Effort* setting wasn't being passed along, so some models (like Muse Ember 1.1) could use up their whole limit thinking and features like the Timeline summary would fail.

To use this, turn on **Is Reasoning Model** for your custom API slot. If you haven't picked a reasoning effort, it now uses *Medium*. If you still run into the limit, try *Low*.


**Full Changelog**: https://github.com/ultimatejimmy/xray.koplugin/compare/26.12.21-beta...26.12.21-beta2

# 26.12.21-beta · 2026-12-21

## 26.12.21-beta

### Fixed
- **Editing entries no longer crashes KOReader.** Tapping the *Edit* or *Delete* icon on a character, location or timeline event could close KOReader completely, mainly when "Flash buttons and menu items" was turned on. Those icons now work normally.

**Full Changelog**: https://github.com/ultimatejimmy/xray.koplugin/compare/26.12.18-beta3...26.12.21-beta

# 26.12.18-beta3 · 2026-12-19

**Timeline and summary fixes (beta)**

**Timeline**
- *Future chapters no longer show up early.* Pre-generated entries keep their correct chapter and page, so the Timeline only shows what you've read
- **Long chapters now show every part.** Pre-generate was only creating the first part of a long chapter and skipping the rest. If you already ran it, run **pre-generate entire book** again and the missing parts will fill in
- Reopening the Timeline no longer shuffles which entries appear

**Summary**
- The summary button now says **Summary**, so it's easier to spot
- Summaries read more like a friend catching you up, and are split into short paragraphs that are easier to read on e-ink

**Full Changelog**: https://github.com/ultimatejimmy/xray.koplugin/compare/26.12.18-beta2...26.12.18-beta3

# 26.12.18-beta2 · 2026-12-18

## Timeline fixes and nicer summaries (beta)

### Timeline
- Pre-generated timeline entries now keep their correct chapter and page, so future chapters no longer show up early
- Long chapters split into several parts now show every part
- Reopening the Timeline no longer shuffles which entries appear

### Summary
- The summary button now says Summary, so it's easier to spot
- Summaries read like a friend catching you up, with events linked by cause and effect and a closing line on where the story stands
- Short and detailed summaries are split into short paragraphs that are easier to read on a small e-ink screen

**Full Changelog**: https://github.com/ultimatejimmy/xray.koplugin/compare/26.12.16...26.12.18-beta2

# 26.12.14-beta3 · 2026-12-14

## 26.12.14-beta3

**Fixes**
- **Wrong words underlined.** If a character was known as "His Majesty" or "Little one", every "His" or "one" in the book got underlined too. The plugin now only underlines the full alias, and ignores titles, pronouns, numbers and lowercase words when it breaks a name into parts. The same goes for the highlighting in *Find Mentions*.
- **Underlines inside longer words.** "one" is no longer underlined in "anyone", and a short name is no longer underlined inside a longer one.
- Your underlines will be rebuilt once the next time you open each book, so the old stray ones clear up on their own. (#184)

**Full Changelog**: https://github.com/ultimatejimmy/xray.koplugin/compare/26.12.14-beta2...26.12.14-beta3
