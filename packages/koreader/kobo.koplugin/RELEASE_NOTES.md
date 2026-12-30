# v0.5.0 · 2026-12-30

## [0.5.0](https://github.com/OGKevin/kobo.koplugin/compare/v0.4.1...v0.5.0) (2026-12-30)


### Features

* **bluetooth:** add Clara 2E support ([#247](https://github.com/OGKevin/kobo.koplugin/issues/247)) ([588faf1](https://github.com/OGKevin/kobo.koplugin/commit/588faf1314d34fcc9853de73be946d6cce5acd3e))
* **bluetooth:** connect paired remotes faster after Bluetooth comes on, keep several remotes apart, enable on startup ([#240](https://github.com/OGKevin/kobo.koplugin/issues/240)) ([607691b](https://github.com/OGKevin/kobo.koplugin/commit/607691b84f93831111980f1537c84d4ca695e643))
* **bluetooth:** support remotes that emulate a touch screen ([#237](https://github.com/OGKevin/kobo.koplugin/issues/237)) ([22b8a45](https://github.com/OGKevin/kobo.koplugin/commit/22b8a4579b53d48ad335b09c40474518af706806))
* **progress sync:** include sideloaded books in reading state sync ([#223](https://github.com/OGKevin/kobo.koplugin/issues/223)) ([f1762d6](https://github.com/OGKevin/kobo.koplugin/commit/f1762d633aa302d625c759c6871222a1ac028907))
* **Virtual Library:** provide metadata to external plugins ([#201](https://github.com/OGKevin/kobo.koplugin/issues/201)) ([0b2b2de](https://github.com/OGKevin/kobo.koplugin/commit/0b2b2decbfd7f65fdf383f48494779117e910630))


### Bug Fixes

* **bluetooth:** detach spawned daemons from onboard storage ([#244](https://github.com/OGKevin/kobo.koplugin/issues/244)) ([cd2f75d](https://github.com/OGKevin/kobo.koplugin/commit/cd2f75d9da57c2a4e4cfa6bbe8ab569e4ba29318))
* **bluetooth:** power the MTK radio for Bluetooth without borrowing a Wi-Fi connection ([#238](https://github.com/OGKevin/kobo.koplugin/issues/238)) ([baa1337](https://github.com/OGKevin/kobo.koplugin/commit/baa133794c8567a68068c7337d68d2fbf05631c7))
* **bluetooth:** prevent DbusMonitor UI thread freeze ([#234](https://github.com/OGKevin/kobo.koplugin/issues/234)) ([43414ac](https://github.com/OGKevin/kobo.koplugin/commit/43414acb834e41d6bd3e8a3cd273dc8c8be4987d))
* **bluetooth:** stop leaking 20Hz input poll tasks ([#229](https://github.com/OGKevin/kobo.koplugin/issues/229)) ([#230](https://github.com/OGKevin/kobo.koplugin/issues/230)) ([a1208a5](https://github.com/OGKevin/kobo.koplugin/commit/a1208a53b71f51764d7b32b93f88aabc3036b004))
* **docsettings:** guard against nil doc_path in resolveKepubRealPath ([#218](https://github.com/OGKevin/kobo.koplugin/issues/218)) ([f72c88f](https://github.com/OGKevin/kobo.koplugin/commit/f72c88fd24b640a5fe09b938b3f54428b592df8d))
* **libra2:** proper cold-start and teardown for Realtek RTL8723D ([#219](https://github.com/OGKevin/kobo.koplugin/issues/219)) ([9ce2eb3](https://github.com/OGKevin/kobo.koplugin/commit/9ce2eb3d78771327aa2428251213a8b94d727209))
* **progress sync:** Set ReadStateSynced when updating read status ([#212](https://github.com/OGKevin/kobo.koplugin/issues/212)) ([c0f1aba](https://github.com/OGKevin/kobo.koplugin/commit/c0f1abae12e2479ef66471fbdb2ca3b104427959)), closes [#211](https://github.com/OGKevin/kobo.koplugin/issues/211)
* **progress sync:** take into consideration timezone offsets ([#225](https://github.com/OGKevin/kobo.koplugin/issues/225)) ([3b14de1](https://github.com/OGKevin/kobo.koplugin/commit/3b14de11f1672b224cc9319411cbd72fc3e9c71c))
* **Virtual Library:** hide parent entry when lock_home_folder is enabled ([#209](https://github.com/OGKevin/kobo.koplugin/issues/209)) ([3def319](https://github.com/OGKevin/kobo.koplugin/commit/3def3195f49f556e8341ca7a2fa9ee626e6f8c26))
* **virtual library:** show description, language and series index in book info ([#235](https://github.com/OGKevin/kobo.koplugin/issues/235)) ([682c0a8](https://github.com/OGKevin/kobo.koplugin/commit/682c0a82c6d0a7cfa553f37e4cf17308ac2b5a41))

# v0.4.1 · 2026-02-20

## [0.4.1](https://github.com/OGKevin/kobo.koplugin/compare/v0.4.0...v0.4.1) (2026-02-20)


### Features

* **Virtual Library:** add cover path configuration ([#189](https://github.com/OGKevin/kobo.koplugin/issues/189)) ([69f5deb](https://github.com/OGKevin/kobo.koplugin/commit/69f5debdd4d3d74bf613c8bd720073ef577d018b)), closes [#185](https://github.com/OGKevin/kobo.koplugin/issues/185)

# v0.4.0 · 2026-01-11

## [0.4.0](https://github.com/OGKevin/kobo.koplugin/compare/v0.3.0...v0.4.0) (2026-01-11)


### Features

* **bluetooth:** add Libra 2 support ([#145](https://github.com/OGKevin/kobo.koplugin/issues/145)) ([5e259d4](https://github.com/OGKevin/kobo.koplugin/commit/5e259d4f68c4abde6b0a8249b6427547e5a3b517))
* **bluetooth:** add setting to control device ready notifications  ([#175](https://github.com/OGKevin/kobo.koplugin/issues/175)) ([34a0377](https://github.com/OGKevin/kobo.koplugin/commit/34a037729b4b7ade41359da2f0a86b195d26c08e)), closes [#70](https://github.com/OGKevin/kobo.koplugin/issues/70)
* **BT key bindings:** add option to dismiss pop-ups ([#154](https://github.com/OGKevin/kobo.koplugin/issues/154)) ([c92f872](https://github.com/OGKevin/kobo.koplugin/commit/c92f872f906b5db96b40e958de7bbf323a07ad7b)), closes [#149](https://github.com/OGKevin/kobo.koplugin/issues/149)
* **virtual library:** add Kobo DRM decryption support (https://github.com/OGKevin/kobo.koplugin/pull/172) ([cf8c23a](https://github.com/OGKevin/kobo.koplugin/commit/cf8c23ab4eb3c25347dacc0c750b418d808af6be))
* **virtual library:** set virtual library as Home folder ([#159](https://github.com/OGKevin/kobo.koplugin/issues/159)) ([353c938](https://github.com/OGKevin/kobo.koplugin/commit/353c938bc6e5340c19e2a16b2f259afd8005a980))


### Bug Fixes

* being able to disable the plugin ([#146](https://github.com/OGKevin/kobo.koplugin/issues/146)) ([a06ffbe](https://github.com/OGKevin/kobo.koplugin/commit/a06ffbecc7b4f6557e6ab38ab0df4c669dd0fc58))
* **bluetooth:** exit early when fd is nil ([#153](https://github.com/OGKevin/kobo.koplugin/issues/153)) ([5ed4833](https://github.com/OGKevin/kobo.koplugin/commit/5ed48338ff1c1324e3bbd00589db9e49b56c802d))
* **bluetooth:** speed up connect when no known WiFi ([#150](https://github.com/OGKevin/kobo.koplugin/issues/150)) ([d5183db](https://github.com/OGKevin/kobo.koplugin/commit/d5183db508a13fc9e634834d1c9b4b76ed4011b2)), closes [#117](https://github.com/OGKevin/kobo.koplugin/issues/117)
* **BT key bindings:** support registered actions after init ([#148](https://github.com/OGKevin/kobo.koplugin/issues/148)) ([b7118b4](https://github.com/OGKevin/kobo.koplugin/commit/b7118b4a20868c988956811507f23cfda72bc516)), closes [#138](https://github.com/OGKevin/kobo.koplugin/issues/138)
* **virtual library:** pass mimetype args to hasProvider ([#174](https://github.com/OGKevin/kobo.koplugin/issues/174)) ([8abac71](https://github.com/OGKevin/kobo.koplugin/commit/8abac719711403395b1548187e3b0beb09cd1359)), closes [#124](https://github.com/OGKevin/kobo.koplugin/issues/124) [#48](https://github.com/OGKevin/kobo.koplugin/issues/48)
* **virtual library:** remove refresh on device wakeup ([#162](https://github.com/OGKevin/kobo.koplugin/issues/162)) ([787236e](https://github.com/OGKevin/kobo.koplugin/commit/787236edd68ee4080baf0af359235b431d6911a6)), closes [#161](https://github.com/OGKevin/kobo.koplugin/issues/161)
* **virtual library:** resolve paths in realpath ([#159](https://github.com/OGKevin/kobo.koplugin/issues/159)) ([353c938](https://github.com/OGKevin/kobo.koplugin/commit/353c938bc6e5340c19e2a16b2f259afd8005a980)), closes [#155](https://github.com/OGKevin/kobo.koplugin/issues/155)
* **virtual library:** support navigation to virtual paths ([#166](https://github.com/OGKevin/kobo.koplugin/issues/166)) ([7e0f0e1](https://github.com/OGKevin/kobo.koplugin/commit/7e0f0e1d8210984ae9b572e8facfcddf43186a9e)), closes [#155](https://github.com/OGKevin/kobo.koplugin/issues/155)
* **virtual_library:** override default docsetting ([#152](https://github.com/OGKevin/kobo.koplugin/issues/152)) ([a624456](https://github.com/OGKevin/kobo.koplugin/commit/a624456c04c74614f7aeb83b6288344a80c1ae69)), closes [#129](https://github.com/OGKevin/kobo.koplugin/issues/129)


### Performance Improvements

* **bluetooth:** bluetooth now turns on faster when WiFi is initially off ([#150](https://github.com/OGKevin/kobo.koplugin/issues/150)) ([d5183db](https://github.com/OGKevin/kobo.koplugin/commit/d5183db508a13fc9e634834d1c9b4b76ed4011b2))
* optimize DRM detection by using database lookup instead of attempting to open the file ([#169](https://github.com/OGKevin/kobo.koplugin/issues/169)) ([53f4942](https://github.com/OGKevin/kobo.koplugin/commit/53f4942273fbacd44925e803775ee2e974657c2c)), closes [#73](https://github.com/OGKevin/kobo.koplugin/issues/73)
* resume from suspend no longer refreshes virtual library this means that resuming from suspend is faster ([#162](https://github.com/OGKevin/kobo.koplugin/issues/162)) ([787236e](https://github.com/OGKevin/kobo.koplugin/commit/787236edd68ee4080baf0af359235b431d6911a6)), closes [#161](https://github.com/OGKevin/kobo.koplugin/issues/161)

# v0.3.0 · 2025-12-27

## [0.3.0](https://github.com/OGKevin/kobo.koplugin/compare/v0.2.6...v0.3.0) (2025-12-27)


### ⚠ BREAKING CHANGES

* **bluetooth:** Key binding action IDs are now prefixed with category names (e.g., "Reader:next_page" instead of "next_page"). Existing key bindings must be manually reassigned after updating. This can be done by going to: Network -> Bluetooth -> Paired Devices -> Select a device -> *Reset key bindings*

### Features

* **bluetooth:** add trust/untrust support for Bluetooth devices ([#85](https://github.com/OGKevin/kobo.koplugin/issues/85)) ([c0e2a77](https://github.com/OGKevin/kobo.koplugin/commit/c0e2a77e4b8133d388e223a3b415ec7c8b8555b2))
* **bluetooth:** auto detect and connect to devices ([#87](https://github.com/OGKevin/kobo.koplugin/issues/87)) ([ff36cfc](https://github.com/OGKevin/kobo.koplugin/commit/ff36cfcdd09e0aa49e7590aa29ff3dfd1f9bdaa4))
* **bluetooth:** dynamic key binding actions from Dispatcher ([#92](https://github.com/OGKevin/kobo.koplugin/issues/92)) ([889f63d](https://github.com/OGKevin/kobo.koplugin/commit/889f63d0e677b1ca5885106332b90cc04fa2b12d))

### Bug Fixes

- **virtual library:** detect DRM by checking content ([#127](https://github.com/OGKevin/kobo.koplugin/issues/127)) ([d5b8eb6](https://github.com/OGKevin/kobo.koplugin/commit/d5b8eb681c5bdf85268b165a3734257c7d76be2d))

---
Special thanks to:

- @billiebakker https://github.com/OGKevin/kobo.koplugin/pull/115
- @Mn3m3nth https://github.com/OGKevin/kobo.koplugin/issues/44
- @CrazyCoder https://github.com/OGKevin/kobo.koplugin/issues/44

# v0.2.6 · 2025-12-09

## [0.2.6](https://github.com/OGKevin/kobo.koplugin/compare/v0.2.5...v0.2.6) (2025-12-09)


### Features

* **bluetooth:** add auto-resume option after device wake ([#109](https://github.com/OGKevin/kobo.koplugin/issues/109)) ([9214113](https://github.com/OGKevin/kobo.koplugin/commit/9214113c14cfa430de687c6ae536ea786d404b22))
* **bluetooth:** show status in reader footer ([#111](https://github.com/OGKevin/kobo.koplugin/issues/111)) ([d233c6c](https://github.com/OGKevin/kobo.koplugin/commit/d233c6cb39e6ae7714f9734743c8c2a2e44a288d))


### Bug Fixes

* **bluetooth:** reset auto-standby timer on key input ([1c66bf3](https://github.com/OGKevin/kobo.koplugin/commit/1c66bf37d0a3e607c6d25b1212b5482405ca7e6c))
