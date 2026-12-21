# Readwise Books for KOReader

A KOReader plugin that uploads your reading sessions to [Readwise Books](https://readwise.io/books_api), and your highlights too if you want. Read offline; everything goes up the next time you sync.

You need a Readwise account with Readwise Books, and KOReader's **Reading statistics** turned on (it is by default). Tested on a Kindle with KOReader 2025.08. It should work on Kobo, but hasn't been tried there yet.

## Install

1. Download `readwisebooks.koplugin.zip` from the [latest release](https://github.com/maneetpaul/koreader-readwise-books/releases/latest) and unzip it.
2. Quit KOReader and connect your e-reader to your computer by USB.
3. Copy the `readwisebooks.koplugin` folder into KOReader's plugins folder:
   - **Kindle:** `koreader/plugins/`
   - **Kobo:** `.adds/koreader/plugins/` (`.adds` is hidden; on a Mac, press Cmd+Shift+. to show it)
4. Eject the device and start KOReader.

To update, replace the folder. Your settings are kept.

## Set up

1. Open the **Tools** menu (wrench icon), then **Readwise Books**.
2. Tap **Set access token** and enter your token from <https://readwise.io/access_token>.
3. Tap **Sync now** and choose how much past reading to send.

Hold any menu item to see what it does. The options, all off by default:

- **Sync automatically when Wi-Fi connects:** at most once every 30 minutes.
- **Post sessions to my Readwise feed:** makes new sessions public on your Readwise profile.
- **Also sync highlights:** sends highlights and notes from every book in your history. Readwise skips ones it already has. Needs KOReader's Export highlights plugin, which is on by default.

## Good to know

- A session is ready to upload 5 minutes after your last page turn. Sessions under a minute, or with no page turn, are skipped.
- Your token and sync progress are stored in `readwisebooks.lua` and `readwisebooks.lua.old`, in KOReader's `settings` folder. **Never share these files:** the token is plain text. **Don't delete them** unless you're starting over: the plugin would forget what it has sent, and uploading the same history again creates duplicates.
- KOReader doesn't verify HTTPS certificates, for any plugin, so sync on Wi-Fi you trust.
- Each session includes your device's maker and model.
- If something goes wrong, tap **Last sync** to see the result, or search `crash.log` in the KOReader folder for `ReadwiseBooks`.

## License

[AGPL-3.0](LICENSE), the same as [KOReader](https://github.com/koreader/koreader), whose Export highlights plugin some of this code is adapted from. Not made or endorsed by Readwise or KOReader.
