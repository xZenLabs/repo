# v0.2.2 · 2026-11-24

## What's new
- File transfers (send and receive) now stream to/from disk in chunks instead of buffering the whole file in memory, so large files no longer cause memory spikes.
- Partial files are cleaned up automatically if a transfer fails.

what currently works:
- Pairing
- Receiving Notifications
- Syncing Clipboard
- Sending Ping
- Changing device name
- Sending files
- Receiving files
- Presentation remote (page turn)

> [!Important]
> Most devices will use the armv7 version of the plugin.
> if you use android, use the armv7 version as it works on almost any linux-based platform on armv7 and above.

# v0.2.1 · 2026-07-15

* Fixed socket conflicts and firewall by @Kalamart1 in https://github.com/HoseanRC/kdeconnect.koplugin/pull/4
* Fixed certificate signature by @Kalamart1 in https://github.com/HoseanRC/kdeconnect.koplugin/pull/5
* Fixed certificate generation to add CA by @HoseanRC

what currently works:
- Pairing
- Receiving Notifications
- Syncing Clipboard
- Sending Ping
- Changing device name
- Sending files
- Receiving files
- Presentation remote (page turn)

> [!Important]
> Most devices will use armv7 version of the plugin  
> if you use android, use armv7 version of this plugin as it will work with almost any platform based on linux on armv7 and above

**Full Changelog**: https://github.com/HoseanRC/kdeconnect.koplugin/compare/v0.2.0...v0.2.1

# v0.2.0 · 2026-07-14

Added File sharing, Presentation remote and custom device name

what currently works:
	- Pairing
	- Receiving Notifications
	- Syncing Clipboard
	- Sending Ping
	- Changing device name
	- Sending files
	- Receiving files
	- Presentation remote (page turn)



> [!Important]
> Most devices will use armv7 version of the plugin
> if you use android, use armv7 version of this plugin as it will work with almost any platform based on linux on armv7 and above


**Full Changelog**: https://github.com/HoseanRC/kdeconnect.koplugin/compare/v0.1.0...v0.2.0

# v0.1.0 · 2026-07-10

this version is currently allows pair, ping, notification and clipboard sync
file sharing is WIP

> [!NOTE]
> if you use android, use armv7 version of this plugin as it will work with almost any platform based on linux on armv7 and above
