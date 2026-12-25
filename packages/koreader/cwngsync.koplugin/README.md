# CWNGSync for KOReader

Your [Calibre-Web NextGen](https://github.com/new-usemame/Calibre-Web-NextGen) library on a Kindle, Kobo, PocketBook or any other e-reader that runs KOReader.

- The e-reader shows the covers of your books. Tap one and it downloads and opens.
- Your place, what you've finished and your highlights go back to your server by themselves, so you can carry on in the web reader or on another device.
- Pick books on your computer or phone, choose **Send to**, and they are on the e-reader at the next sync.

You need KOReader 2025.04 or newer, and a Calibre-Web NextGen server with KOReader sync switched on.

## Install

The easy way, with nothing to type on the e-reader:

1. In Calibre-Web NextGen, open **E-readers**, then **Pair a Kobo or KOReader**, and download the ready-made plugin. It already knows your server and your account.
2. Unzip it and copy the folder `cwngsync.koplugin` to `koreader/plugins` on the e-reader. On a Kobo that is `.adds/koreader/plugins`.
3. Restart KOReader with Wi-Fi on.

Or take `cwngsync.koplugin.zip` from the [latest release](https://github.com/new-usemame/cwngsync.koplugin/releases/latest), copy it the same way, and connect with a code: **Tools ▸ CWNG library ▸ Connect this device**.

[The full guide](https://github.com/new-usemame/Calibre-Web-NextGen/blob/main/docs/koreader-kindle.md) has every step and what to do when something doesn't work.

## Updates

[Updates Manager](https://github.com/advokatb/updatesmanager.koplugin) and [appstore.koplugin](https://github.com/omer-faruq/appstore.koplugin) can update it from this repository. [How to set them up](https://github.com/new-usemame/Calibre-Web-NextGen#koreader-sync). There is only a new version when the plugin itself changed, so its number can be lower than your server's.

## Questions, bugs and ideas

[Open an issue here](https://github.com/new-usemame/cwngsync.koplugin/issues), or in the [main repository](https://github.com/new-usemame/Calibre-Web-NextGen/issues) if it's about the server. The code is written there too, in `koreader/plugins/cwngsync.koplugin`, and copied here with each release. Please send pull requests to the main repository.

## Support

If CWNGSync keeps your e-reader and your library in step, you can [help keep it going](https://calibrewebnextgen.com/support?from=readme).
