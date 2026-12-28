# v2026.12 · 2026-12-28

A big update with many user requests being handled.

We now handle selected gestures (unlock, frontlight, suspend) in accordance with the UI app behind the lock screen. Make sure to set up your unlock gesture for both the file manager and the reader to avoid confusion. The public API now exposes some hooks in form of plugins to customize the lock screen for specific needs.

An example script to automatically unlock when connected to WiFi (as per user request) can be found in the repository.

Lastly, most PINs will now be stored obfuscated. Not hashed (for performance reasons), but just mathematically obscured to hide it from readers of the settings file. No action required. The obfuscation is only performed with PINs that don't cause number overflows (up to 9 digit PINs in tests).

Cheers and get well into 2027 🥂🎇

# v2026.10 · 2026-10-01

This update comes with some temporary lock screen bypass options. A new dispatcher action makes it convenient to just bypass the very next lock screen, in case you're the planning type. It can now be assigned in the Gesture Manager. Secondly, a configurable time-based threshold allows to delay locking the device during sleep to bypass the lock on short sleep durations (disabled by default).

Some UI finishing and more goodies are included as well.

A big thank you to our two new contributors: @ghepting and @tecnolgd. Very much appreciated!

We're also closing in fast on 100 ⭐ on GitHub, and the first commit anniversary is due soon 🎉🎉🎉

Enjoy October! 🍂🌠

# v2026.09-1 · 2026-09-14

**Important** If you're on koreader v2026.07, the updater will crash trying to install this update. This hotfix will fix it for future updates. For now, you'll have to install the newest version by hand.

Sorry!

# v2026.09 · 2026-09-12

New community requested options and features!

The major options include always-visible user notes for more obvious contact info presentation and the option to disable frontlight brightness control on lock screen tap (outside the frame).

In addition, the change PIN dialog has been improved, and there was some color glitch in the lock screen PIN frame as well. The new "About" menu item will now always help you to know which plugin version you're using.

For new users, a setup guide is added to ask for consent on github.com requests of the auto-update checker and improves onboarding in general.

Enjoy! 🍂

# v2026.05 · 2026-05-02

Just minor things…

I resolved a small issue with the Change PIN Dialog and made it keep the menu open for better UX.
Also, an upcoming "delete plugin settings" hook for KOReader (nightly) is now provided. This will allow you to clean any plugin settings remnants upon disabling the plugin. The disabling of the plugin will still always erase the configured PIN.

⛱️☀️
