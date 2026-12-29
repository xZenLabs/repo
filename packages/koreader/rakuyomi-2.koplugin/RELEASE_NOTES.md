# v1.50.2 · 2026-12-29

## [1.50.2](https://github.com/BaconDroid/rakuyomi/compare/v1.50.1...v1.50.2) (2026-12-29)


### Bug Fixes

* **frontend:** restore the Continue Reading confirmation ([6a02881](https://github.com/BaconDroid/rakuyomi/commit/6a02881814472e8ccde41f774a5468ee9cceed6b))

# v1.50.1 · 2026-12-29

## [1.50.1](https://github.com/BaconDroid/rakuyomi/compare/v1.50.0...v1.50.1) (2026-12-29)


### Bug Fixes

* **release:** trigger v1.50.1 for post-v1.50.0 main ([1176ae1](https://github.com/BaconDroid/rakuyomi/commit/1176ae1823e21c2a83848809d9aac9cd4810dcfd))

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
