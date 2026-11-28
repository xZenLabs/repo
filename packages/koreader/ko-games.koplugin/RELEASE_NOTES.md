# v0.6.0 · 2026-11-28

## 变更

- 顶部菜单「游戏」页签可在月读设置里开关（默认开）
- 修复顶部菜单注入盖住 simple UI / quicksettings 的问题：改为类级链式 patch（#1）
- 实时游戏文字按字号复用，避免长时间游玩堆 TextWidget
- 首页/顶部菜单卡片按需加载游戏，空闲时不再常驻全表
- 关闭游戏界面时释放 SVG 图标缓存

## 安装

下载附件 `games.koplugin-0.6.0.zip`，解压后把 `games.koplugin/` 放进 KOReader `plugins/`，重启。装了月读可在设置里检查更新。

**Full Changelog**: https://github.com/AnkioTomas/ko-games/compare/v0.5.1...v0.6.0

# v0.5.1 · 2026-10-30

**Full Changelog**: https://github.com/AnkioTomas/ko-games/compare/v0.5.0...v0.5.1

# v0.5.0 · 2026-10-20

**Full Changelog**: https://github.com/AnkioTomas/ko-games/compare/v0.4.1...v0.5.0

# v0.4.1 · 2026-10-19

**Full Changelog**: https://github.com/AnkioTomas/ko-games/compare/v0.4.0...v0.4.1

# v0.4.0 · 2026-10-19

**Full Changelog**: https://github.com/AnkioTomas/ko-games/compare/v0.2.1...v0.4.0
