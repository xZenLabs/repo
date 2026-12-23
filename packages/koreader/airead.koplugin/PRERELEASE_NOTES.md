# v1.2.1-beta.3 · 2026-12-15

## 新功能与改进

这是 1.2.1 的第三个预发布版本。已装 1.2.1 预发布版本的可以在插件里直接更新；已装 1.2.0 的，在「我的 → 设置 → 版本更新」把「更新通道」改成 Pre-release 再更新。

- 阅读工具栏「设备控制」里的 Wi-Fi 开关：打开或关闭 Wi-Fi 后，开关会在 Wi-Fi 真正开好或关好时跟着变，不用再点一下。以前在 Kindle 上开关一直不变，再点一次才显示上一次的结果，这时显示的已经是错的状态。顶栏的 Wi-Fi 图标也会马上更新，不用等翻页。

## What's Changed
* Reading toolbar: the Wi-Fi switch and the top bar follow the Wi-Fi by @MadSkittles in https://github.com/MadSkittles/airead.koplugin/pull/61
* aiRead 1.2.1-beta.3 by @MadSkittles in https://github.com/MadSkittles/airead.koplugin/pull/62


**Full Changelog**: https://github.com/MadSkittles/airead.koplugin/compare/v1.2.1-beta.2...v1.2.1-beta.3

# v1.2.1-beta.2 · 2026-12-11

## 新功能与改进

这是 1.2.1 的第二个预发布版本。已装 1.2.1-beta.1 的可以在插件里直接更新；已装 1.2.0 的，在「我的 → 设置 → 版本更新」把「更新通道」改成 Pre-release 再更新。

- 用「清理缓存」清掉一本书后再从 App 打开，不会再找回已经删除的下载文件和旧的阅读记录：书会重新下载，并按云端进度打开到读到的地方。以前这些旧记录会从 App 的书库里补回来。
- 换另一个账号登录后，按章节下载的书仍记得已经下载的章节版文件。

## What's Changed
* Keep only what WeRead says about a book in the library database by @MadSkittles in https://github.com/MadSkittles/airead.koplugin/pull/58
* aiRead 1.2.1-beta.2 by @MadSkittles in https://github.com/MadSkittles/airead.koplugin/pull/59


**Full Changelog**: https://github.com/MadSkittles/airead.koplugin/compare/v1.2.1-beta.1...v1.2.1-beta.2

# v1.2.1-beta.1 · 2026-12-11

## 新功能与改进

这是 1.2.1 的第一个预发布版本，修复 1.2.0 的问题。已装 1.2.0 的，在「我的 → 设置 → 版本更新」把「更新通道」改成 Pre-release，就可以在插件里直接更新。

- 按章节下载的书：下载章节时，如果正在读的章节版文件和它前面的章节版文件合并成了一个，退出再进书会回到原来读到的那一页。以前会跳到合并后文件的第一章，还会把那里当成读到的进度传到云端；这个文件里的划线和书签也会错位。
- 从 App 书架或书籍详情打开下载过的书时，如果书没有停在这台设备上次离开的位置，会先回到那里再同步进度，不会把打开时的那一页当成读到的进度上传。
- 下载的章节要加进正在读的章节版文件时，「下载章节范围」和「章节目录」马上显示这些章节「已缓存」。以前要退出书再进来才显示。

## What's Changed
* Progress panel: no "nan" minutes to finish by @MadSkittles in https://github.com/MadSkittles/airead.koplugin/pull/50
* New installs sync progress again: the start's diagnostics only read the settings by @MadSkittles in https://github.com/MadSkittles/airead.koplugin/pull/51
* aiRead 1.2.0 by @MadSkittles in https://github.com/MadSkittles/airead.koplugin/pull/52
* aiRead 1.2.0 by @MadSkittles in https://github.com/MadSkittles/airead.koplugin/pull/53
* Bring main (aiRead 1.2.0) back into beta by @MadSkittles in https://github.com/MadSkittles/airead.koplugin/pull/54
* Keep the reading position when a download joins 章节版 files before the open one by @MadSkittles in https://github.com/MadSkittles/airead.koplugin/pull/56
* aiRead 1.2.1-beta.1 by @MadSkittles in https://github.com/MadSkittles/airead.koplugin/pull/57


**Full Changelog**: https://github.com/MadSkittles/airead.koplugin/compare/v1.2.0-beta.14...v1.2.1-beta.1

# v1.2.0-beta.14 · 2026-12-08

## 新功能与改进

这是 1.2.0 的第十四个预发布版本。已装 1.2.0 预发布版本的可以在插件里直接更新；从 1.1.0 升级需要手动安装一次。

- 安卓版 KOReader：书架封面能正常下载了。以前在安卓上封面一直加载不出来，只能显示以前缓存过的。打开书和唤醒时的进度检查、下载、章节预载、书友划线和想法的自动下载等工作，也和 Kindle 上一样在后台进行，不再卡住界面；离线时的阅读时长也能补报了。
- 「我的 → 问题反馈 → 导出诊断信息」记录得更详细：界面卡住了多久、当时在做什么，较慢的请求，后台任务的失败，网络的连接和断开，以及运行环境（平台、登录方式、主要设置）和导出时还在等待同步的内容。反馈卡顿等问题时附上它，更容易查清原因。诊断信息仍然不含书名、笔记和账号信息。

## What's Changed
* Run background work in child processes on Android too by @MadSkittles in https://github.com/MadSkittles/airead.koplugin/pull/47
* Diagnostics: record UI stalls, slow requests, background work and the setup by @MadSkittles in https://github.com/MadSkittles/airead.koplugin/pull/48
* aiRead 1.2.0-beta.14 by @MadSkittles in https://github.com/MadSkittles/airead.koplugin/pull/49


**Full Changelog**: https://github.com/MadSkittles/airead.koplugin/compare/v1.2.0-beta.13...v1.2.0-beta.14

# v1.2.0-beta.13 · 2026-12-08

## 新功能与改进

这是 1.2.0 的第十三个预发布版本。已装 1.2.0 预发布版本的可以在插件里直接更新；从 1.1.0 升级需要手动安装一次。

- 读书时点「立即同步进度」，如果手机在你最后一次翻页之后又读过，会跳到手机读到的位置，可以「点此撤回」。以前只要这次打开书后翻过页，就一直停在原来那页，关书时还会把这一页传上去，覆盖手机的进度。

## What's Changed
* Sync progress now follows a newer cloud position after page turns by @MadSkittles in https://github.com/MadSkittles/airead.koplugin/pull/45
* aiRead 1.2.0-beta.13 by @MadSkittles in https://github.com/MadSkittles/airead.koplugin/pull/46


**Full Changelog**: https://github.com/MadSkittles/airead.koplugin/compare/v1.2.0-beta.12...v1.2.0-beta.13
