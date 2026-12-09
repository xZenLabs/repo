# v1.3.0-beta.1 · 2026-12-09

## What's Changed

- 动作池：增加月读插件、inkaway 插件相关内置动作
- 动作池：增加页面浏览（网格 / 简单网格）视图，阅读底部上滑显示缩略图
- 阅读滑块：重组板块为页签样式（左右滑动可循环切换页签），添加图片微调（可自适应块图及行内图）、添加表格微调（可单独设置表格不缩进），添加 PDF 类文档专属排版设置
- 顶部面板：亮度及色温滑块与阅读滑块统一样式
- 更新：确保版本列表排序新优先于旧，正式优先于预发布
- 兜底保护：增加防止 Nerd Font 图标因找不到字体文件而崩溃，及其他防护
- Quick Actions：add built-in actions for the Moon (月读) and Ink Away plugins
- Quick Actions：add Page Preview (Grid / Simple Grid); swiping up from the bottom of a book now shows page thumbnails
- Reader Sliders：reorganized into tabs (left / right swipe cycles through them); added Image tweaks (auto-fit block and inline images), Table tweaks (optionally remove table indentation), and dedicated layout settings for PDF-class documents
- Top Panel：brightness and warmth sliders now share the same look as the reader sliders
- Update：the version list is now sorted newest first, with stable releases before pre-releases
- Stability：prevent a crash when a Nerd Font icon cannot find its font file, plus other safeguards

# v1.2.8-beta.1 · 2026-12-04

## 更新说明

- 动作池：增加页面预览 (简单视图/3页视图)
- 更新：纠正排序问题
- 图标：预防Nerdfonts图标因找不到字体文件而崩溃

## What's Changed

- Quick Actions：add Page Preview (Grid,Simple Grid)
- Update：rollback list sorted from newest to oldest
- Icons：prevent crash on nil font face, add fallback chain for Nerdfonts icons
