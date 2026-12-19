# v1.0.9 · 2026-12-19

**本次重点：把阅读报告、阅读热力图、日历阅读统计、阅读分析四个页面注册成 KOReader 系统动作，可在手势管理器或 bookshelf 快捷卡片里一步直达，不新增功能。不需要手势或快捷方式的可以不用更新。**

详细更新记录见 [CHANGELOG](https://github.com/seaneasysaid/readingstats.koplugin/blob/main/CHANGELOG.md)

下载文件说明：
- readingstats.koplugin.zip —— 纯插件包，解压后把 readingstats.koplugin/ 整个目录放进 KOReader 的 plugins/ 目录，重启即可。

**使用说明：**
- 系统手势：菜单 → 设置 → 手势管理器 → 点要改的手势 → 在「常规」分组里选「阅读足迹: xxx」。阅读中 / 书架两套手势分开存，各绑各的。
- bookshelf 快捷卡片：bookshelf 主页添加一个「操作」模块 → 「系统操作…」→ 「常规」分组选「阅读足迹: xxx」→ 挑图标保存，点卡片直达。

# v1.0.8 · 2026-12-08

自用插件记录 --本次重点：本次是 v1.0.8，修掉热力图「连续阅读」断更不归零的问题（v1.0.2 同类的回归），并修最右侧月份刻度贴边、清掉一段死代码；同时把 v1.0.7 之后原地更新的柱图铺满、菜单排序、四大数字等增量固化成可识别的版本号。
### 12-06 装过 v1.0.7 的用户请升到本版。

详细更新记录见 [CHANGELOG](https://github.com/seaneasysaid/readingstats.koplugin/blob/main/CHANGELOG.md)

下载文件说明：

>  readingstats.koplugin.zip —— 纯插件包，解压后把 readingstats.koplugin/ 整个目录放进 KOReader 的 plugins/ 目录，重启即可。

新版阅读热力图：
<img src="https://raw.githubusercontent.com/seaneasysaid/readingstats.koplugin/main/docs/screenshots/03-heatmap-26w-thumb.png" width="400" alt="阅读热力图">

# v1.0.7 · 2026-12-06

自用插件记录 --本次重点：本次是阅读热力图的整页重做 + 一批审计修复。热力图改为整页自绘（四大数据 / 区间导航 / 26 周灰阶网格 / 双线折线 / 书目小结 / 每日一句），四大数字更新为总时长 / 活跃率 / 连续阅读 / 单日最长，并修掉每日一句只有一半能抽到、对照线取到未来、换书次数恒为 0 等问题。

详细更新记录见 [CHANGELOG](https://github.com/seaneasysaid/readingstats.koplugin/blob/main/CHANGELOG.md)

下载文件说明：
- readingstats.koplugin.zip —— 纯插件包，解压后把 readingstats.koplugin/ 整个目录放进 KOReader 的 plugins/ 目录，重启即可。

新版阅读热力图：
<img src="https://raw.githubusercontent.com/seaneasysaid/readingstats.koplugin/main/docs/screenshots/03-heatmap-26w-thumb.png" width="400" alt="阅读热力图">

# v1.0.6 · 2026-12-01

修复 9 处稳定性与显示问题：无数据时打开阅读分析会卡住、反复开关后书单列宽跑偏、日历翻月弹窗跑到下层、只有表头没有图的年份整块消失、读旧统计库时整屏 0；顺带修好柱图基线与总柱高度、热力图小屏底部被裁。
更新记录见 [CHANGELOG](https://github.com/seaneasysaid/readingstats.koplugin/blob/main/CHANGELOG.md)

# v1.0.5 · 2026-11-08

v1.0.5：日历时长与配色调整
- 格子里时长改用 2h30m / 45m 缩写
- 颜色按 1/2/3/4 小时分档，图例同步
- 小屏格子字号不再被压小
更新记录见 [CHANGELOG](https://github.com/seaneasysaid/readingstats.koplugin/blob/main/CHANGELOG.md)
仅动 1 个 lua，布局与交互不变。
