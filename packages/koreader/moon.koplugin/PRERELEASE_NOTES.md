# v0.8.11-native.2 · 2026-12-06

## 月读 v0.8.11-native.2

KOReader 插件包：`book.koplugin-v0.8.11-native.2.zip`

输入法词库（整库，手动 sideload）：`dictionary.sqlite3 dictionary-wubi.sqlite3 dictionary-cangjie.sqlite3 dictionary-zhuyin.sqlite3`

安装：解压后将 `book.koplugin` 复制到 `koreader/plugins/`，然后重启。

词库 sideload：下载对应布局的词库，直接放入 `koreader/.moon/`
（与 `book.sqlite3` 同级）。附件已使用最终文件名，无需重命名。

### 更新内容

相对上一版本 `v0.8.11-native.1`：

#### 变更

- :construction_worker: (native): 动态库不入库，Release CI 分平台编译打包 (c283f8f0)

### 完整对比

https://github.com/AnkioTomas/moon/compare/v0.8.11-native.1...v0.8.11-native.2

# v0.8.11-native.1 · 2026-12-06

## 月读 v0.8.11-native.1

KOReader 插件包：`book.koplugin-v0.8.11-native.1.zip`

输入法词库（整库，手动 sideload）：`dictionary.sqlite3 dictionary-wubi.sqlite3 dictionary-cangjie.sqlite3 dictionary-zhuyin.sqlite3`

安装：解压后将 `book.koplugin` 复制到 `koreader/plugins/`，然后重启。

词库 sideload：下载对应布局的词库，直接放入 `koreader/.moon/`
（与 `book.sqlite3` 同级）。附件已使用最终文件名，无需重命名。

### 更新内容

相对上一版本 `v0.8.10`：

#### 修复

- :bug: (fonts): 下载字体使用在线名称并兼容旧文件 (2dbb32a1)

#### 性能

- :zap: (glyph): 乱序字体匹配可选原生加速 (#195) (ee6d424d)

#### 变更

- :green_heart: (native): freestanding 交叉编译，CI Linux 不再碰宿主头文件 (6b5bfdb1)

### 完整对比

https://github.com/AnkioTomas/moon/compare/v0.8.10...v0.8.11-native.1

# test-126-refresh-diag-20261114 · 2026-11-14

# #126 刷新诊断测试包

基于正式 v0.5.17，仅叠加翻页耗时日志与可选刷新触发源诊断。包内版本：`0.5.17-refresh-diag.20261114`。

**这是短期定位用的测试包，不是闪烁修复版，也不通过正式自动更新分发。** 不改变刷新周期、壁纸渲染、刷新参数或驱动波形。

完全退出 KOReader，解压附件，将 `book.koplugin` 覆盖到 `koreader/plugins/`，然后重启。无需删除其他插件或 `.moon`，不清理配置和阅读数据。

在「设置 → 维护 → 其它 → 刷新诊断」开启追踪，关闭并重新打开书后生效。同一本书、其余设置不变，分别关闭/开启阅读壁纸，重启后连续翻 5–10 页，再通过远程管理网页「下载日志」导出两份日志。

记录刷新触发代码位置与调用链、请求和合并后的类型、周期全刷晋升、驱动提交参数及 ioctl 错误。新增刷新诊断行不记录书名、正文或账号；驱动 `UPDATE_MODE_FULL` 不等于软件请求 flashing 全刷。

本包包含尚未提交的诊断改动；预发布标签只标记 v0.5.17 底包。**请下载 Assets 中的插件 ZIP，不要使用自动生成的 Source code ZIP/TAR。**

测试完成后可覆盖回正式 v0.5.17；若继续保留测试包，请关闭「刷新诊断」并重新打开书，避免长期详细追踪。

# test-issue67 · 2026-10-28

仅用于定位 issue #67 顶栏不显示：zip 是单独构建的诊断版（在 0.3.4 基础上，开书时在 .moon/book.log 多记一行 bars top diag 顶栏状态），与标签指向的源码快照无关。正式版发布后请换回正式版。
