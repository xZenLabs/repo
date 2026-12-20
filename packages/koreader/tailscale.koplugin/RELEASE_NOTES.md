# v1.5.0 · 2026-11-25

## v1.5.0
The plugin no longer touches KOReader's HTTP proxy. In userspace mode, you can configure the proxy however you'd like; kernel TUN does not require it (& HTTPS doesn't go through that proxy anyway — [koreader#14693](https://github.com/koreader/koreader/issues/14693))

New: Enable Tailscale SSH, off by default. Turn it on and the device answers SSH on port 22 over your tailnet — userspace mode included. Simple enough & some improvement over the included ssh plugin lowkey encouraging long-running password login shells.

Fixed:
* Start-up no longer runs a connectivity check that could hang PocketBook on filtered networks (#60)
* Toggle Tailscale works from the dispatcher again
* USB mass-storage resume can't start the daemon twice
* Logs moved out of the USB-visible folder — they can contain your login URL
* Under the hood: Tailscale pinned to 1.104.7, Lua unit tests alongside the shell suite, and the docs are now one README plus a reference.

First contributions from @AgentConDier (#58) and @jeffhammett (#60) — thank you!

Full changelog: https://github.com/victoria-riley-barnett/koreader-tailscale/compare/v1.4.0...v1.5.0

# v1.4.0 · 2026-11-04

## What's Changed
* fix: improve exec success handling and UI popups by @itsalexcoman in https://github.com/victoria-riley-barnett/koreader-tailscale/pull/47
  * lots of ux for very few loc, ty
* Harden binary install, shell argument handling, and secret storage by @trentw0826 & claude in https://github.com/victoria-riley-barnett/koreader-tailscale/pull/54
  * Fixes multiple security issues that I was unaware of, related to the plugins use of underlying kindle services (Busybox), as well as some naiveties in the scripting - thank you!
  * Adds pinning release versions & hashing, such that our fallback to this ancient service is np.
  * I am aware of some *juice* in recent kindle hacking that might help with service binaries, but as we're a KOReader plugin, I am a bit hesitant to overly target specific platforms. 
* Merge #50 and #43, fix #48/#51/#52, add CI and release automation by @victoria-riley-barnett in https://github.com/victoria-riley-barnett/koreader-tailscale/pull/55

## New Contributors!
* @itsalexcoman made their first contribution in https://github.com/victoria-riley-barnett/koreader-tailscale/pull/47 
* @trentw0826 made their first contribution in https://github.com/victoria-riley-barnett/koreader-tailscale/pull/54 

**Full Changelog**: https://github.com/victoria-riley-barnett/koreader-tailscale/compare/v1.3.0...v1.4.0

# v1.3.0 · 2026-09-16

## What's Changed
* Make Tailscale toggle bindable via Dispatcher action by @spin-drift in https://github.com/victoria-riley-barnett/koreader-tailscale/pull/24
* fix certificate signed by unknown authority by @Crocmagnon in https://github.com/victoria-riley-barnett/koreader-tailscale/pull/29
* fix: parse stable Tailscale version metadata by @jfmyers9 in https://github.com/victoria-riley-barnett/koreader-tailscale/pull/40
* fix: reliably select kernel TUN networking (fixes PW6 with new jailbreak) by @zackify in https://github.com/victoria-riley-barnett/koreader-tailscale/pull/37

## New Contributors
* @spin-drift made their first contribution in https://github.com/victoria-riley-barnett/koreader-tailscale/pull/24
* @Crocmagnon made their first contribution in https://github.com/victoria-riley-barnett/koreader-tailscale/pull/29
* @jfmyers9 made their first contribution in https://github.com/victoria-riley-barnett/koreader-tailscale/pull/40
* @zackify made their first contribution in https://github.com/victoria-riley-barnett/koreader-tailscale/pull/37

**Full Changelog**: https://github.com/victoria-riley-barnett/koreader-tailscale/compare/v1.1.2...v1.3.0

# v1.1.2 · 2026-03-20

**Full Changelog**: https://github.com/victoria-riley-barnett/koreader-tailscale/compare/v1.1.1...v1.1.2

# v1.1.1 · 2026-03-20

### Fixes

- **Fix tailscaled failing to start on Kobo and other devices** (#14): Loopback interface detection and bring-up is now universal across all KOReader platforms, not just PocketBook.
- **Split SOCKS5 and HTTP proxy to separate ports**: SOCKS5 on `:1055`, HTTP CONNECT on `:1056` (thanks @Schizoid-man, #15).
- **Add `--netfilter-mode=off`**: Prevents iptables errors on e-reader kernels that lack netfilter (thanks @Schizoid-man, #15).
- **Drop `nohup`**: Not available in all busybox builds; redundant with output redirection.
