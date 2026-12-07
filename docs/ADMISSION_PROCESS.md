# Admission and verification process

1. **Discovery (REFERENCE):** classify engine, record official sources, identify existing Core/Golden/CAP records; no binaries or weights copied.
2. **Deduplication (candidate decision):** reconcile semantic overlap with canonical capability catalog before creating any CAP; avoid duplicating a canonical reference engine or Golden.
3. **Provenance:** pin full 40-character upstream commit SHA, precise source paths, version/build flags, transitive licenses, patents and platform restrictions.
4. **Design:** select smallest useful function; document adapter API, errors, lifecycle, cancellation, privacy and resource bounds.
5. **Evidence:** note whether tests merely exist or actually passed against immutable source. Compare against native alternatives and capture artifact sizes.
6. **Consumer pilot:** separate approved product PR with exact-head validation; emulator, physical device, provider and Play are distinct evidence dimensions.
7. **Promotion:** do not change official Golden state here. Follow Core Golden Registry and existing E0–E5 donor admission gates.

## FFmpeg first pilot
Scope a minimal **MediaInspector / thumbnail generator** proof-of-concept, preferably outside app binaries. Compare Android-native Media3/MediaMetadataRetriever for the same task and evaluate APK delta, RAM, CPU, conversion correctness, error handling, storage permissions, licensing and cancellation. The existing FFmpeg research [PR #197](https://github.com/riccardopinato/Idee-app-Archivi-riferimenti/pull/197) is research, not a verified package.

## No unsupported claims
A README, manifest, PR, CI check or reference link is not proof of working integration. Display candidate, source verified, donor certified, Golden certified and production-ready states separately.
