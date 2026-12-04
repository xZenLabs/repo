# v1.4.9-beta.1 · 2026-12-04

## 更新说明

- 合并：标注查看器中的标记词语与问题会一并合并（[gytwo/annotationsviewer.koplugin](https://github.com/gytwo/annotationsviewer.koplugin)）
- 合并：`M.merge_missing` 现在会接管仅存在于云端一侧的键，云端有本地无则合并云端至本地
- 设置已迁至 `settings/cloudlibrary.lua`，以平铺结构存储；现有设置会自动迁移

## What's Changed

- Merge: merge the picked words and the questions in annotationsviewer
- Merge: M.merge_missing takes over a key that only the cloud side has
- Settings moved to settings/cloudlibrary.lua, stored flat; existing settings are migrated automatically

# v1.4.5-beta.1 · 2026-09-02

## 更新说明

- 适应bookshelf插件：在bookshelf书架页面执行手势批量操作可自动进入书架的选择模式并获取选中书籍
- 修复云端书籍对话框中的文件夹导航问题：文件夹名称过长时中文截断乱码
- 完善中文翻译

## What's Changed

- Integrate with Bookshelf: batch operations now auto-enter Bookshelf selection mode and retrieve selected books
- Fix garbled text when truncating Chinese folder paths in cloud book dialog navigation
- Improved Chinese translations
