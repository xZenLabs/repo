# KOReader Patches

This repository contains **KOReader patches created or modified by me**.

Below you can find a list of the available patches.

---

## Available patches

<details>
<summary><strong>2-footnotewidget-window.lua</strong></summary>
This patch makes the footnote widget a window instead of the original bottom popup. I tried to mimic the footnote popup window of Kobo readers.

---

### How to use
Download the patch and put it in the `patches` folder on your koreader device.

---

### Screenshot

![Footnote Widget Image](res/footnotewidget-window.png)


</details>

---

<details>
<summary><strong>2-cloudflare-auth.lua</strong></summary>

This is a modified version of [crocodilestick cf auth patch](https://github.com/crocodilestick/koreader-cloudflare-auth-patch)
With a lot of inspiration from [sebdelsol ui font patch](https://github.com/sebdelsol/KOReader.patches/blob/main/2--ui-font.lua)
**AI was used to code this, only use at your own risk!**

### What is this patch for?

This patch adds **Cloudflare Access Service Token authentication** support to KOReader.

It is useful if you access resources from KOReader that are protected by **Cloudflare Access**, such as:

* Private OPDS catalogs
* WebDAV servers
* Any HTTP/HTTPS service behind Cloudflare Zero Trust

Normally, such services return `401` or `403` errors because KOReader does not send the required Cloudflare Access headers.
This patch transparently injects those headers into outgoing requests.

---

### What does it do?

* Hooks into KOReader’s HTTP and HTTPS request handling
* Automatically adds the following headers to matching requests:

  ```
  CF-Access-Client-Id
  CF-Access-Client-Secret
  ```
* Supports:

  * **HTTPS-only mode** (enabled by default)
  * **Domain filtering** (optional)

    * Only injects headers for configured domains
    * Subdomains are supported
* Adds a configuration menu to KOReader:

  ```
  Network → Cloudflare Access
  ```

---

### How to use

1. **Create a Cloudflare Access Service Token**

   * In the Cloudflare Zero Trust dashboard
   * Note the *Client ID* and *Client Secret*
  
2. **Edit the patch file**

   * Open the Lua patch file in a text editor

   * Set your Cloudflare Access Service Token values directly in the file:
     ```
     CF_ID = "<CLOUDFLARE ACCESS CLIENT ID>",
     CF_SECRET = "<CLOUDFLARE ACCESS CLIENT SECRET>",
     ```

3. **Install the patch**

   * Copy the patch file into your KOReader `patches/` directory
   * Restart KOReader

4. **Configure the patch**

   * Open:

     ```
     Network → Cloudflare Access
     ```
   * (Optional) Enable domain filtering and add allowed domains

5. **Use KOReader normally**

   * Requests to protected resources will now authenticate automatically

---

### Menu screenshot

![Menu Image](res/cloudflare-access-menu.png)

</details>

---

## License

This repository is licensed under the GNU General Public License v3.0 (GPL-3.0).

You are free to use, modify, and redistribute the patches under the terms of the GPLv3. See the LICENSE file for full details.
