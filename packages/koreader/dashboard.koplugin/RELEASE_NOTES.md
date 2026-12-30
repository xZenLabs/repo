# v3.23 · 2026-12-02

## 桌面看板 v3.23

本版修复电量剩余时长在 Kindle 上不显示的问题，并加固天气拉取链路。

### 修复
- **电量剩余时长**：设备若没有 `time_to_empty_*` 之类的 sysfs 字段（如 KPW3 的 `max77696-battery`），自动回退到 KOReader 自带 `batterystat` 的统计算法，与前者的剩余时间口径一致；估算值以「约」前缀标注，数据不足时自动隐藏。
- **天气拉取**：请求回调整体加异常保护，写盘失败等异常也会复位更新标志，避免天气此后一直不再刷新。

### 加固
- 和风天气 gzip 解压增加 2 MB 绝对上限，防止异常响应在低内存设备上触发 OOM。
- 注释与中英 README 同步整理，v3.22 起新增的词条与布局说明保持不变。

### 安装
下载下方 `dashboard.koplugin.zip`，解压后将 `dashboard.koplugin` 目录放入设备的 `koreader/plugins/` 下，重启 KOReader 即可。已有版本直接覆盖升级。

> 插件市场（App Store）中的「桌面看板」更新，请确认已安装 `appstore.koplugin`。

# v3.22 · 2026-12-01

## 桌面看板 v3.22

本版为电量网络组件增加实用信息，竖屏 / 横屏布局均已适配。

### 新增
- **电量剩余时长**：电量信息下方显示预计可用时长（如「剩余 5小时 30分」）；充电时显示「充满约 …」。数据取自 sysfs `time_to_empty_now / time_to_full_now`，无系统不支持时自动隐藏。
- **已连接时显示 IP**：网络正常连接时在脚注显示本机局域网 IP；通过 UDP socket 获取，不发包、不依赖第三方库。
- **三种布局全覆盖**：竖屏 C 区、横屏 B / C 区的电量网络组件均已适配，沿用 `ctxNet` 缓存，不增加刷新开销。

### 其他
- 新增对应中英文词条，i18n 缺英文 / 未使用均为 0。
- 补充 App Store 排名与竞品分析、推文配图，以及电量网络 / 横屏 B C 组件效果图（仓库 `docs/`、`preview/`）。

### 安装
下载下方 `dashboard.koplugin.zip`，解压后将 `dashboard.koplugin` 目录放入设备的 `koreader/plugins/` 下，重启 KOReader 即可。已有版本直接覆盖升级。

> 插件市场（App Store）中的「桌面看板」更新，请确认已安装 `appstore.koplugin`。

# v3.21 · 2026-11-30

横屏 B / C 两卡改为等宽（各 681px，1px 差留给右卡与 A 卡对齐）；两区备选组件合并为同一个 11 项合集，任一组件都能放进任一卡。11 个组件 × B/C 共 22 张模拟图与 22 张真机图逐一验证，无裁切、无越界。

Landscape cards B and C are now equal width (681 px each, with the odd pixel on the right to keep the A-card edge aligned). Both zones share one 11-component whitelist, so any component fits in either card. All 11 components were verified in both cards with 22 simulated and 22 on-device screenshots — no clipping or overflow.

安装：在 KOReader 的 App Store 搜索 winrich，安装或检查更新；也可手动解压 dashboard.koplugin.zip 到 koreader/plugins/。
Install: search winrich in KOReader App Store, or unzip dashboard.koplugin.zip into koreader/plugins/.

# v3.20 · 2026-11-29

## v3.20 · 修复 App Store 安装与 README 显示

本版为小修复版，仅两处改动：

- **修复 App Store 安装被拒**：`_meta.lua` 补上 `name = "dashboard"` 与 `version = "3.20"`。此前只有 `fullname`，App Store 的宽松正则会误把中文名「桌面看板」当作插件名，与目录名不匹配而被碰撞保护拒绝覆盖。
- **修复 App Store 内 README 显示不全**：中英 README 的手写 HTML 与 Markdown 混排会产生非法嵌套，已全部改为纯 Markdown。

装法：下载 `dashboard.koplugin.zip`，解压后把整个 `dashboard.koplugin` 目录放进 `koreader/plugins/`，完全退出并重启 KOReader。从旧版升级直接覆盖目录即可，配置与缓存不受影响。

实测：Kindle Paperwhite 3 + KOReader v2026.07.1 · 协议 AGPL-3.0
包：63 个文件 / 247 KB / 不含凭据
SHA256：3d29722a9ca48b1a176c7b067fd421f4335b65ed403d52002bf6558b85aa9d98


## v3.19 · 看板布局调整、自定义城市与空气明细修复

本版本汇总 v3.4 至 v3.18 的全部改动，分三个阶段。

### v3.4–v3.10 界面布局调整与优化
- 取消「今日行动」组件；倒数日改为左右分栏、中缝竖线，左栏字号下调两成
- 竖屏 A/B 等高 258du（C 为 148du），A/B 备选组件统一为 12 项并集
- 月历与一周预报新增紧凑档；中英预览图同步重出

### v3.11–v3.17 天气城市自定义
- 新增 dashboard_geocode.lua（Open-Meteo 地理编码 + 经纬度手动兜底）
- 自定义城市菜单、候选列表，以及查询中的中英双语提示
- 修复 TouchMenu 标签缺 icon/callback 导致的崩溃，以及虚拟键盘 flash/swipes 导致的死机
- 桩件与静态扫描覆盖候选、空结果、失败、越界、非法 align 等分支

### v3.18 空气明细展示修复
- HorizontalGroup 使用非法的 align="left" 会让整行不绘制，统一改为 "top"
- 农历标签行与干支行同口径修复，并加入静态校验

## v3.20 · App Store install and README display fixes

A small maintenance release with two fixes:

- **App Store install no longer refused**: `_meta.lua` now declares `name = "dashboard"` and `version = "3.20"`. With only `fullname`, App Store's loose regex picked up the Chinese name "桌面看板" and the collision guard refused to overwrite the `dashboard` directory.
- **README displays in full inside App Store**: hand-written HTML mixed into Markdown produced illegal nesting; both READMEs are now plain Markdown.

Install: download `dashboard.koplugin.zip`, unzip and copy the whole `dashboard.koplugin` folder into `koreader/plugins/`, then fully quit and reopen KOReader. Upgrading is an overwrite; settings and caches are untouched.

Tested on: Kindle Paperwhite 3 with KOReader v2026.07.1 · License: AGPL-3.0
Package: 63 files / 247 KB / no credential files
SHA256: 3d29722a9ca48b1a176c7b067fd421f4335b65ed403d52002bf6558b85aa9d98


## v3.19 · Dashboard layout, custom cities and air-detail fix

This release collects all changes from v3.4 through v3.18, in three stages.

### v3.4–v3.10 Layout refinements
- Removed the "Today's actions" component; countdown moved to two columns with a centre divider, and the left-column type was reduced by 20%
- Portrait zones A and B now share the same height (258du, C is 148du) and the same pool of 12 components
- Added a compact layout for the calendar and 7-day forecast; Chinese and English previews regenerated

### v3.11–v3.17 Custom weather cities
- Added dashboard_geocode.lua (Open-Meteo geocoding, with manual latitude/longitude fallback)
- Custom-city menu, candidate list, and a bilingual "looking up cities" hint
- Fixed a crash caused by TouchMenu tabs missing icon/callback, and a freeze caused by the virtual keyboard's flash/swipe handling
- Stub tests and static checks cover candidates, empty results, failures, out-of-range values and illegal align values

### v3.18 Air-detail display fix
- An illegal align="left" made HorizontalGroup skip drawing the whole row; changed to "top"
- Same fix applied to the lunar label and sexagenary rows, with a static check added

# v3.4 · 2026-11-25

## v3.4 · 时钟基准修正 + 顶栏恢复靠左

这一轮修的问题：Kindle 上没有有效的系统时区时，大钟、页脚、「更新于」会各自按不同的基准算时间。

### 修了什么

- **v3.1 时钟基准** — `/etc/localtime` 指向的 `tz` 文件不存在时，系统时区退回 UTC，但 RTC 里存的是本地钟面时间。旧逻辑把已是本地时间的 RTC 再当 UTC 加一遍偏移，时钟整块快 8 小时。现在按「RTC 即钟面时间」处理。
- **v3.2 时区入口合并** — 城市只决定天气，不再顺带把时钟搬走（人在北京看纽约天气是正常需求）。菜单里重复的「选择时区」删除，只留「本机时区」。
- **v3.3 页脚与「更新于」统一基准** — 新增 `displayOffset()` / `fmtClock()` 作为唯一判据与渲染入口，大钟、页脚、「更新于」三处共用。修掉「大钟 09:32、页脚 17:32」的错位。
- **v3.4 顶栏恢复靠左** — 真机照片与同一时刻的 `/dev/fb0` 抓帧对照发现：Kindle 原生状态栏只写进帧缓冲、不真的上屏。v3.3 的「居中」建立在错误前提上，已撤销，恢复 v3.2 布局。v3.3 的时钟修复保留。

### 装法

1. 下载本页的 `dashboard.koplugin.zip`；
2. 解压，把整个 `dashboard.koplugin` 目录放进 `koreader/plugins/`（目录名必须以 `.koplugin` 结尾）；
3. 在设备上**完全退出并重新打开** KOReader —— 只覆盖文件不重启不会加载新版。

从旧版升级直接覆盖目录即可，`koreader/settings/` 里的配置与缓存不受影响。

- 实测机型：Kindle Paperwhite 3（KPW3，1072×1448，300 ppi）
- 实测 KOReader：v2026.07.1
- 协议：AGPL-3.0
- `dashboard.koplugin.zip` SHA256：`bfd35c5c1cb26776cf9641be693db751c565c617dd894971320873ba4c5c8fe3`（62 个文件，239 KB，不含任何凭据文件）

---

## v3.4 — clock baseline fixes, header back to left-aligned

All four changes come from bugs that only show up on a real device: when a Kindle has no valid system time zone, the clock, the footer and the "updated at" label each computed time from a different baseline.

- **v3.1** — When `/etc/localtime` points at a missing `tz` file the system falls back to UTC while the RTC already holds wall-clock time; the old code added the offset a second time and the clock ran 8 hours fast.
- **v3.2** — City now only selects weather, it no longer moves the clock. The duplicate time-zone menu entry was removed; only "device time zone" remains.
- **v3.3** — Footer and "updated at" now share one baseline with the big clock (`displayOffset()` / `fmtClock()`), fixing the "clock 09:32 / footer 17:32" mismatch.
- **v3.4** — Header back to left-aligned: a real-device photo compared against a `/dev/fb0` grab showed the Kindle status bar is written to the framebuffer but never pushed to the panel, so the "centred" premise in v3.3 was wrong. Reverted; the v3.3 clock fix stays.

### Install

1. Download `dashboard.koplugin.zip` below;
2. Unzip and copy the whole `dashboard.koplugin` folder into `koreader/plugins/` (name must end in `.koplugin`);
3. **Fully quit and reopen** KOReader on the device — overwriting files without a restart will not load the new version.

Upgrading? Just overwrite the folder; settings and caches in `koreader/settings/` are untouched.

- Tested device: Kindle Paperwhite 3 (KPW3, 1072×1448, 300 ppi)
- Tested KOReader: v2026.07.1
- License: AGPL-3.0
