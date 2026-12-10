# App Factory Engines

Registry and engineering workspace for **reusable local engines**, algorithms, model runtimes and media/data processing capabilities across the App Factory portfolio.

**Authority:** [App-Factory-Core](https://github.com/riccardopinato/App-Factory-Core) remains the source of truth for Master, Golden Index and Golden Registry. [Idee-app-Archivi-riferimenti](https://github.com/riccardopinato/Idee-app-Archivi-riferimenti) remains the canonical cross-app capability catalog and product admission record. This repository does **not** replace either.

## Scope

- Inventory third-party engine references with upstream links, provenance, applicable license, platform and verified evidence.
- Define reusable interfaces and benchmark plans; host internal adapters only when independently justified and tested.
- Cross-reference existing Core engines and Golden paths without duplicating their canonical source or inflating certification status.
- Keep optional heavy native codecs and AI models out of apps that do not need them.

## Inventory

## E3 scoped CI evidence — 10 December 2026

[**Verified ArtDrift/AlbumPager exact-head runs**](docs/DONOR_E3_SCOPED_CI_2026-12-10.md) on two source HEADs. Evidence applies only to proven Dart/core tests; donor registry and engine status remain unpromoted. Gallery pins an older shared Core SHA, not current Art HEAD.

## Donor reference intake — 10 December 2026

[**Scoped candidate dossier**](docs/DONOR_CANDIDATES_2026-12-10.md) · [Machine-readable candidate register](registry/donor_candidates_2026-12-10.json). Two added references, `ENG-0016` bounded AlbumPager and `ENG-0017` TinyAI Android bridges; 17 entries, **all `REFERENCE`**. Existing ArtDrift shared Drift Core and AppLab Store P2 are crosswalked, not cloned or certified. [PR #4](https://github.com/riccardopinato/App-Factory-Engines/pull/4).

See [registry/engines.yaml](registry/engines.yaml), [docs/ENGINE_CONTRACT.md](docs/ENGINE_CONTRACT.md) and [docs/ADMISSION_PROCESS.md](docs/ADMISSION_PROCESS.md).

Categories: `ai`, `media`, `search-data`, `geo-spatial`, `automation`, `documents`, `system-performance`, `graphics`.

**Statuses matter:** `REFERENCE` = link/documentation only; `CANDIDATE` = scoped technical proposal; `SOURCE_VERIFIED` = pinned-source and test evidence documented; `CERTIFIED_DONOR` and `CERTIFIED_GOLDEN` may be asserted only with canonical external evidence. The first release is catalog/bootstrap only, **not an implementation, runtime test or certification**.

## Non-goals

No automatic vendor source imports, model-weight mirroring, inherited license clearance, shared binary forced into all APKs, auto-modification of consumer apps or automatic promotion of a Golden. Every consumer change is separately scoped, approved and validated.

Factory baseline used for initial bootstrap: `riccardopinato/App-Factory-Core@814302aedbe1c2de8b7890b7a901ecb7211ef47e` (current baseline resolved 2026-12-07).
