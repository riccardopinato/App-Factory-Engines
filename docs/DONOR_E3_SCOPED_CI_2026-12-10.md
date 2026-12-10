# C2 — E3 source-only verification of two donor candidates

**Date:** 2026-12-10  
**Factory baseline:** `24971bfc4913d4d9be399c138185fb089e30c970`  
**Status:** scoped `E3_EXACT_HEAD_CI_SCOPED_UNPROMOTED`, **not** registered Core `CERTIFIED_DONOR`, **not** `CERTIFIED_GOLDEN`.

## 1. Art Drift shared Drift Core

- Donor source: `riccardopinato/ArtDrift-Infinite-Art-Gallery@dac4e9267dcecb5ebc0d7c22605f42030536c709`.
- Tests: `packages/drift_core/test/drift_core_test.dart`, `fasttrack_source_aspect_world_test.dart`, `museum_optional_controls_test.dart`, `optional_world_start_test.dart`.
- Exact source push CI: [run 48313495499](https://github.com/riccardopinato/ArtDrift-Infinite-Art-Gallery/actions/runs/48313495499), job Android SUCCESS; steps **Shared engine analyze** and **Shared engine tests** SUCCESS; runner logs confirm `cd packages/drift_core && flutter test` and individual cases including tile limit 180, on-screen priority, deterministic world and camera.
- Gallery consumer: `GalleryDrift@f8b19a5669c3149a60ffd0de04ec7c54aa588c60`, [run 48514621838](https://github.com/riccardopinato/GalleryDrift/actions/runs/48514621838), CI SUCCESS, source contract and Flutter tests PASS.
- **Critical boundary:** GalleryDrift `pubspec.yaml` consumes **older pinned core commit** `564396436d7b6d185b1bcf219ff7d00735b2b91d`, not current Art HEAD. Cross-app adoption is evident for the pinned variant; this is **not** E5 proof of the current donor HEAD. Do not silently change the app dependency.

## 2. GalleryDrift AlbumPager

- Donor source: `GalleryDrift@f8b19a5669c3149a60ffd0de04ec7c54aa588c60`.
- Source: `lib/services/album_pager.dart`; tests: `test/album_pager_test.dart`.
- Same exact-source [run 48514621838](https://github.com/riccardopinato/GalleryDrift/actions/runs/48514621838): `flutter test` SUCCESS. Runner logs explicitly show PASS for final bounded page, indexed order >800 assets without full loading, prefetch boundaries, retry after exception and seeding.
- Only **pure Dart paging policy** has E3 test evidence. `gallery_thumbnail_cache.dart`, MediaStore permission/deletion, large gallery on real Android and rights/privacy behavior are **not** certified by these tests.

## 3. Other lanes unchanged

- TinyAI model catalog contains 52 models and zero E4/E5; internal adapters are not promoted to E3 Android by this step.
- AppLab Store P2 remains process donor candidate, independently governed by Release Kit/Golden; a Store handoff is not Store PASS.
- All registry `ENG-0001..0017` remain `REFERENCE`; no Core registry/index, consumer app, Golden, paid service or release action changed.

## 4. Closure rules

A verified CI and runnable pure function may justify a scoped donor proposal, but **formal admission belongs to Core and stays on hold while D is preparatory**. Before Gallery latest-core E5, update the consumer's Core dependency through an authorized app PR and demonstrate exact-head tests. For AlbumPager E5 use an independent consumer with tests. Physical Android, ABI, privacy, licensing and Play gates remain separate.
