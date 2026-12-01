# v1.0.5 · 2026-11-08

v1.0.5：日历时长与配色调整
- 格子里时长改用 2h30m / 45m 缩写
- 颜色按 1/2/3/4 小时分档，图例同步
- 小屏格子字号不再被压小
更新记录见 [CHANGELOG](https://github.com/seaneasysaid/readingstats.koplugin/blob/main/CHANGELOG.md)
仅动 1 个 lua，布局与交互不变。

# v1.0.4 · 2026-10-29

v1.0.4：修 bug + 内部重构
整体界面不变。
更新记录见 [CHANGELOG](https://github.com/seaneasysaid/readingstats.koplugin/blob/main/CHANGELOG.md)

# v1.0.3 · 2026-10-29

**v1.0.3：日历阅读统计重做 + 字体跟随 UI**
**更新记录见 [CHANGELOG](https://github.com/seaneasysaid/readingstats.koplugin/blob/main/CHANGELOG.md)**

<img src="https://raw.githubusercontent.com/seaneasysaid/readingstats.koplugin/main/docs/screenshots/02-calendar.png" width="360" alt="日历阅读统计">

# v1.0.2 · 2026-09-23

**更新记录见 [CHANGELOG](https://github.com/seaneasysaid/readingstats.koplugin/blob/main/CHANGELOG.md)**

# v1.0.1 · 2026-09-22

v1.0.1 轻量版阅读统计 · 阅读足迹

新增「阅读报告」全屏视图（仿微信读书阅读统计风格，纯本地 statistics.sqlite3 数据驱动，不依赖任何云端账号）：

- 周 / 月 / 年 / 总 四周期一键切换，卡片式滚动布局
- 概览卡片：累计时长、阅读天数、日均、较上期变化、读过 / 读完 / 笔记统计
- 阅读时长趋势柱状图：周按 7 天、月仅显示已读日、年按 12 月、总按近 10 年（空周期留白）
- 读书排行 Top10（不含作者），比例条带浅灰轨道底衬
- 阅读偏好：4 个时段分布
- 头部居中标题「本月·2026年09月」，底部「上一周期 / 下一周期」

安装：下载 readingstats.koplugin.zip，解压得到 readingstats.koplugin 文件夹，放入 KOReader 的 plugins 目录后重启即可。
