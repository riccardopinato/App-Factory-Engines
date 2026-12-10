#!/usr/bin/env python3
"""Dependency-free checks for the engine registry schema (not engine certification)."""
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "registry" / "engines.yaml"
ALLOWED = {"ai", "media", "search-data", "geo-spatial", "automation", "documents", "system-performance", "graphics"}

def main() -> int:
    data = REGISTRY.read_text(encoding="utf-8")
    ids = re.findall(r"^  - id: (ENG-\d{4})$", data, re.M)
    names = re.findall(r"^    name: (.+)$", data, re.M)
    families = re.findall(r"^    family: (.+)$", data, re.M)
    statuses = re.findall(r"^    status: (.+)$", data, re.M)
    upstream = re.findall(r"^    upstream: (https://[^\s]+)$", data, re.M)
    checks = [
        (bool(ids), "registry has entries"),
        (len(ids) == len(set(ids)), "engine IDs are unique"),
        (len(ids) == len(names) == len(families) == len(statuses) == len(upstream), "required fields present"),
        (all(f in ALLOWED for f in families), "known engine categories"),
        (all(s == "REFERENCE" for s in statuses), "bootstrap entries are not falsely certified"),
        (ids == [f"ENG-{i:04d}" for i in range(1, len(ids) + 1)], "IDs consecutive in initial registry"),
    ]

    candidates = sorted((ROOT / "registry").glob("donor_candidates_*.json"))
    for candidate in candidates:
        try:
            intake = json.loads(candidate.read_text(encoding="utf-8"))
            entries = intake.get("entries", [])
            valid_header = (
                intake.get("schema_version") == 1
                and intake.get("record_type") == "INTERNAL_DONOR_INTAKE_NOT_CERTIFICATION"
                and intake.get("engine_registry_state") == "REFERENCE_ONLY"
                and intake.get("core_donor_registry_mutated") is False
                and intake.get("ci_executed_by_this_intake") is False
                and intake.get("device_tested") is False
                and isinstance(entries, list) and bool(entries)
            )
            identifiers = [e.get("id") for e in entries]
            valid_entries = valid_header and len(identifiers) == len(set(identifiers))
            for entry in entries:
                src = entry.get("source_sha", "")
                crosswalk = entry.get("crosswalk_engine", "")
                valid_entries = valid_entries and (
                    bool(re.fullmatch(r"[0-9a-f]{40}", src))
                    and isinstance(entry.get("source_paths"), list)
                    and bool(entry["source_paths"])
                    and isinstance(entry.get("test_paths"), list)
                    and bool(entry["test_paths"])
                    and isinstance(entry.get("open_gates"), list)
                    and bool(entry["open_gates"])
                    and (entry.get("evidence_level", "").startswith("E2_")
                         or entry.get("evidence_level") == "E3_EXACT_HEAD_CI_SCOPED_UNPROMOTED")
                    and (crosswalk in ids or crosswalk.endswith("_NO_NEW_ENG"))
                )
            for entry in entries:
                if entry.get("evidence_level") != "E3_EXACT_HEAD_CI_SCOPED_UNPROMOTED":
                    continue
                proof = entry.get("exact_source_ci") or {}
                run = proof.get("run_url") or ""
                valid_entries = valid_entries and (
                    proof.get("tested_source_sha") == entry.get("source_sha")
                    and proof.get("conclusion") == "success"
                    and proof.get("physical_device") is False
                    and bool(re.fullmatch(
                        r"https://github[.]com/riccardopinato/[A-Za-z0-9._-]+/actions/runs/[0-9]+",
                        run))
                    and isinstance(proof.get("test_paths"), list)
                    and bool(proof.get("test_paths"))
                    and isinstance(proof.get("covered_scope"), str)
                    and bool(proof.get("covered_scope"))
                )
                consumer_proof = entry.get("consumer_ci")
                if consumer_proof:
                    valid_entries = valid_entries and (
                        consumer_proof.get("repo") == entry.get("consumer_repo")
                        and consumer_proof.get("consumer_source_sha") == entry.get("consumer_sha")
                        and consumer_proof.get("consumed_core_git_sha") == entry.get("consumer_git_pin")
                        and consumer_proof.get("certified_e5") is False
                        and consumer_proof.get("source_version_matches_art_head") is False
                    )
            checks.append((bool(valid_header), candidate.name + ": intake not certification"))
            checks.append((bool(valid_entries), candidate.name + ": SHA, dedup and E2 evidence contract"))
        except (ValueError, KeyError, TypeError, OSError, AttributeError) as exc:
            checks.append((False, candidate.name + ": malformed intake " + str(exc)))

    for okay, description in checks:
        print(("PASS" if okay else "FAIL") + " " + description)
    return 0 if all(okay for okay, _ in checks) else 1

if __name__ == "__main__":
    sys.exit(main())
