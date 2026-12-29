# v1.50.0 · 2026-12-29

# [1.50.0](https://github.com/BaconDroid/rakuyomi/compare/v1.49.0...v1.50.0) (2026-12-29)


### Bug Fixes

* **frontend:** recognize SQLite disk-full startup error ([63d76c3](https://github.com/BaconDroid/rakuyomi/commit/63d76c35b570332d99901c4797e962d8e771ba52))


### Features

* **frontend:** add update-all button for outdated sources ([fd38901](https://github.com/BaconDroid/rakuyomi/commit/fd38901d471b735492e22f74e48318bf82299bce))
* **frontend:** explain startup errors in plain words ([43a23e5](https://github.com/BaconDroid/rakuyomi/commit/43a23e5ad059ac08f74e9ed2a5f9814857aa80fd))

# v1.49.0 · 2026-12-29

# [1.49.0](https://github.com/BaconDroid/rakuyomi/compare/v1.48.0...v1.49.0) (2026-12-29)


### Bug Fixes

* **build:** compile translations in Nix package and clean CI/docs ([5370846](https://github.com/BaconDroid/rakuyomi/commit/5370846af1a245339078df2d37017fede534d2bf))
* **frontend:** show source list examples again ([#103](https://github.com/BaconDroid/rakuyomi/issues/103)) ([ca8af13](https://github.com/BaconDroid/rakuyomi/commit/ca8af1301e1a12042851b0214db94c647a96fefe))
* **tests:** drop leftover doc comment and tidy stripped test files ([9dbee0d](https://github.com/BaconDroid/rakuyomi/commit/9dbee0d9e492cf996409e81b22fd0ec20f4f260d))


### Features

* **frontend:** add ISO 639-3 fallback for language names ([607663b](https://github.com/BaconDroid/rakuyomi/commit/607663ba7eb5600da937f8fffcd74ba944cfa8a7))
* **frontend:** normalize source languages and show display names ([4173dbb](https://github.com/BaconDroid/rakuyomi/commit/4173dbb601147a5f7aeff60045e5c045a2e094f7))


### Performance Improvements

* **backend:** share clients, cache indexes and coalesce sync ([dc4267a](https://github.com/BaconDroid/rakuyomi/commit/dc4267a1ae1ead4a630f3285319915f6bece73fb))
* **backend:** trim payloads, reuse canvas pixels and bound runtime threads ([be78b8a](https://github.com/BaconDroid/rakuyomi/commit/be78b8acf13f415d63b7cc5cf370f93fbdfc7a23))

# v1.48.0 · 2026-12-28

# [1.48.0](https://github.com/BaconDroid/rakuyomi/compare/v1.47.1...v1.48.0) (2026-12-28)


### Features

* fit details, ship without source lists and share the start flow ([#102](https://github.com/BaconDroid/rakuyomi/issues/102)) ([540538b](https://github.com/BaconDroid/rakuyomi/commit/540538b5aa243ca85c19002c18bf546b39075fd6))

# v1.47.1 · 2026-12-28

## [1.47.1](https://github.com/BaconDroid/rakuyomi/compare/v1.47.0...v1.47.1) (2026-12-28)


### Bug Fixes

* **backend:** probe staged sources before replacing an install ([377a2bd](https://github.com/BaconDroid/rakuyomi/commit/377a2bd80aa06edba8d8435a46aff61be936259a))
* **backend:** reject failed downloads and validate sources first ([#98](https://github.com/BaconDroid/rakuyomi/issues/98)) ([47f1705](https://github.com/BaconDroid/rakuyomi/commit/47f1705d04b45dc2ef9cbf7319ca76a82db507af))
* **chapters:** compare volume then chapter for adjacent chapters ([73cef6a](https://github.com/BaconDroid/rakuyomi/commit/73cef6af49c8c5b1e4b316a9b2547d4146af79d9))
* **chapters:** keep mixed lists and date candidates safe ([876defa](https://github.com/BaconDroid/rakuyomi/commit/876defa9aaa3b4e1d3085460400c7eb002526c67))
* **chapters:** refresh offline, use shown order and guard locked ([#95](https://github.com/BaconDroid/rakuyomi/issues/95)) ([6205915](https://github.com/BaconDroid/rakuyomi/commit/6205915f45ede61064ecef6124fcb36ba347b79d))
* **details:** show descriptions as plain text ([#96](https://github.com/BaconDroid/rakuyomi/issues/96)) ([4461645](https://github.com/BaconDroid/rakuyomi/commit/44616456190c002aa6ec576a1504184a68c9abe7))
* **frontend:** ignore left and up swipes on manga info ([8304ff1](https://github.com/BaconDroid/rakuyomi/commit/8304ff14912489ea58b31e45b5e474df464bf6d8))
* **frontend:** keep markdown plain text and cover listing fixes ([53b5579](https://github.com/BaconDroid/rakuyomi/commit/53b557926b132de83050ddc64c1adf6d963c43cc))
* **shared:** implement FromStr for TrackingService ([#92](https://github.com/BaconDroid/rakuyomi/issues/92)) ([2843538](https://github.com/BaconDroid/rakuyomi/commit/28435387283a492c3c0bdaf1c18d487c53b6c2ab))
* source URLs, APK names, download logs and dialog texts ([b0d4a82](https://github.com/BaconDroid/rakuyomi/commit/b0d4a8268d433dc87442581870147067da4dbfb3))
* **storage:** count only chapter files, share the size limit ([#97](https://github.com/BaconDroid/rakuyomi/issues/97)) ([73f59ac](https://github.com/BaconDroid/rakuyomi/commit/73f59acd2ea145811530304cb4395cd8fd27a828))
* **ui:** notifications, job progress and list memory ([#94](https://github.com/BaconDroid/rakuyomi/issues/94)) ([60e7365](https://github.com/BaconDroid/rakuyomi/commit/60e7365551d44ddd1be25f744f01368880e46ef0)), closes [#52](https://github.com/BaconDroid/rakuyomi/issues/52)

# v1.47.0 · 2026-12-23

# [1.47.0](https://github.com/BaconDroid/rakuyomi/compare/v1.46.5...v1.47.0) (2026-12-23)


### Bug Fixes

* **e2e:** let the testing plugin load and accept large UI dumps ([#87](https://github.com/BaconDroid/rakuyomi/issues/87)) ([fafc538](https://github.com/BaconDroid/rakuyomi/commit/fafc5388b77bfbe5dbfb0b03880422a227a8593a))


### Features

* release the Phase 1 simplification ([1b29b45](https://github.com/BaconDroid/rakuyomi/commit/1b29b45f2c8655633cf0da4d7036c779468f1940)), closes [88-#90](https://github.com/88-/issues/90)
