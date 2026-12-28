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

# v1.46.5 · 2026-12-19

## [1.46.5](https://github.com/BaconDroid/rakuyomi/compare/v1.46.4...v1.46.5) (2026-12-19)


### Bug Fixes

* **source:** correct fractional seconds and HTTP date zones ([#84](https://github.com/BaconDroid/rakuyomi/issues/84)) ([d3c8a66](https://github.com/BaconDroid/rakuyomi/commit/d3c8a664cb23ea1fa3f1d9c043dec79d358e64b6))

# v1.46.4 · 2026-12-19

## [1.46.4](https://github.com/BaconDroid/rakuyomi/compare/v1.46.3...v1.46.4) (2026-12-19)


### Bug Fixes

* **storage:** create the poster directory from one path snapshot ([#85](https://github.com/BaconDroid/rakuyomi/issues/85)) ([6b445b7](https://github.com/BaconDroid/rakuyomi/commit/6b445b7721be36dcd1168d40b7bcdd8d85c43990))
