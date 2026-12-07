# Engine entry contract

An entry is an index record, not bundled executable code. Every engine has:
- Stable `ENG-NNNN` identifier and a distinct name.
- `family` and `kind` (`third_party` or `internal_reference`).
- Explicit local evidence status. Initial records are `REFERENCE`; never infer technical maturity from a name.
- A real `upstream` URI. Internal references have `canonical_path`; external engines use `source_reference` and optional `canonical_evidence`.
- Functional scope, hypothetical consumer applications and blockers/restrictions.

## Categories
`ai`, `media`, `search-data`, `geo-spatial`, `automation`, `documents`, `system-performance`, `graphics`.

## Provenance and boundaries
`App-Factory-Core/CURRENT.yaml` determines Master, Golden Index and Registry; the catalog repository manages canonical CAP IDs and approved per-app association states. This repo only provides engine-specific inventory, benchmarks and optional shared adapters.

No `ENG` ID is a `CAP` ID, Golden ID or license grant. A canonical Golden retains its own status in Core, independent of any entry in this registry. Platform or licensing risk requires explicit evidence and test scope.

## Optional packaged adapters (future)
An adapter should state supported platform/ABI, build flags, pinned dependency/source SHA, version, license notices, library size and memory consumption, rollback, API surface, error model and target tests. No automatic download of models or native media binaries on consumers. Prefer selective installation and hardware/native APIs when suitable.

## Cross-app integration
Approved consumer product scope -> pinned engine contract -> license audit -> isolated tests -> artifact size and benchmark comparison -> dedicated consumer PR -> CI/runtime/device gates. Never auto-merge changes merely because an engine is listed.
