# v6.4.1-beta.1 · 2026-12-24

## Floating Dictionary v6.4.1 (pre-release)

This is a test version. Please try it and tell me what you find before the final 6.4.1.

### Fixed: crashes with big dictionaries

On some devices, a big dictionary (for example a French one of about 38 MB) could freeze KOReader or crash it on the first lookup. This came from building the FastDict index cache while you waited.

Now:
- If a big dictionary has no cache yet, the lookup is answered by the normal KOReader dictionary right away. Nothing freezes.
- FastDict builds the cache in the background, in a separate process, with low priority.
- When it is ready, the next lookups use FastDict again. You do not need to do anything.
- Building a cache now uses a small and fixed amount of memory, even for very big dictionaries.
- If the background build fails, that dictionary just keeps using the normal KOReader lookup.

Your old caches from 6.4.0 are still valid. No rebuild is needed.

### Fixed: small leaks and text cuts

- Popup widgets that were created and then not used are now freed. This avoids slow memory growth.
- Dictionary files are now closed completely when FastDict releases them.
- Long text in the popup, Word Review and saved context is now cut safely. Chinese, Japanese and other multi-byte characters are no longer split in half.
- A bad answer from FastDict can no longer crash a lookup. KOReader answers it instead.

### New actions

Three new actions, hidden by default. Turn them on in the button settings:
- Search dictionary: opens an empty box, ready to type a new word.
- Lookup history: opens your lookup history in one tap.
- Vocabulary Builder: opens it in one tap, when the plugin is available.

Thanks to u/andy10019andy for the idea.

### Thank you

A big thank you to Jonas Fraiteur (@Jonas-Fraiteur). He found this problem on a real device with a large French dictionary, wrote a detailed report and sent a full pull request (#22) with tests. I wrote a different solution that fits the current code, but his work showed me exactly where the problem was and how to test it. Thank you, Jonas!

### Please test

If you have a big dictionary (30 MB or more), I would love to hear how the first lookup feels and whether the cache is built after it. Please open an issue and say your device model and the dictionary size.
