# Engine benchmark protocol (plan, not executed results)

## Objective

Provide repeatable **head-to-head** evidence for engine adoption rather than generic technology popularity. Start with `ENG-0001 FFmpeg` vs Android-native media APIs; any subsequent media, document or AI benchmark gets its own fixture contract.

## Required reproducibility

- Pin *both* upstream source SHAs and exact Android SDK/NDK/Flutter/Gradle versions.
- Record device model and Android version; CPU architecture, thermal state, free RAM, and permissions.
- Compare equal functional output and documented acceptable tolerances, not mere command success.
- Include cold/warm runs (at least 5 each when feasible), report median and p95 rather than an invented performance score.
- Record base and delta size of APK/AAB, native ABI size, installation size, peak resident memory, CPU time, battery when measured, processing duration, codec support and output size/quality.
- Include deliberately malformed media and cancellation; enforce user-chosen inputs and outputs, no overwrite of originals, secure temp cleanup.
- Store fixture hashes, commands, console logs and success/failure provenance. Use only redistributeable or generated fixtures.
- Clearly separate CI runner from emulator and physical-device evidence.

## Pilot A — media inspection / thumbnails

| Task | Android baseline | FFmpeg candidate | Metric |
|---|---|---|---|
| Read video metadata | MediaMetadataRetriever / MediaExtractor | ffprobe or suitable libav API | fields returned, latency, memory |
| Generate thumbnail | MediaMetadataRetriever or available native API | libav decode/filter | latency, memory, output fidelity |
| Detect invalid container | Android native error handling | FFmpeg demux/probe | error safety, failure latency |
| Cancel long operation | bounded native call or worker | interruption/cancellation contract | cancellation success and leftovers |
| Build/package | no embedded FFmpeg binary | trimmed ARM64 native dependency | APK/AAB delta, startup impact |

No baseline or FFmpeg performance values have been measured by this repository yet.

## Explicit decision thresholds

A candidate may be adopted only if:
1. It solves a missing approved product requirement or demonstrates a measurable benefit over native options.
2. License, patent/codec exposure and platform/store obligations have been reviewed.
3. Distribution and memory costs fit the consumer application's budget.
4. Supported input/output fixtures and error paths pass reproducibly.
5. The consuming app has its own integration tests and authorization.

Otherwise remain reference-only.
