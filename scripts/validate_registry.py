#!/usr/bin/env python3
"""Dependency-free checks for the engine registry schema (not engine certification)."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "registry" / "engines.yaml"
ALLOWED = {"ai", "media", "search-data", "geo-spatial", "automation", "documents", "system-performance", "graphics"}

def main() -> int:
    data = REGISTRY.read_text(encoding="utf-8")
    ids = re.findall(r"^  - id: (ENG-\\d{4})$", data, re.M)
    names = re.findall(r"^    name: (.+)$", data, re.M)
    families = re.findall(r"^    family: (.+)$", data, re.M)
    statuses = re.findall(r"^    status: (.+)$", data, re.M)
    upstream = re.findall(r"^    upstream: (https://[^\\s]+)$", data, re.M)
    checks = [
        (bool(ids), "registry has entries"),
        (len(ids) == len(set(ids)), "engine IDs are unique"),
        (len(ids) == len(names) == len(families) == len(statuses) == len(upstream), "required fields present"),
        (all(f in ALLOWED for f in families), "known engine categories"),
        (all(s == "REFERENCE" for s in statuses), "bootstrap entries are not falsely certified"),
        (ids == [f"ENG-{i:04d}" for i in range(1, len(ids) + 1)], "IDs consecutive in initial registry"),
    ]
    for okay, description in checks:
        print(("PASS" if okay else "FAIL") + " " + description)
    return 0 if all(okay for okay, _ in checks) else 1

if __name__ == "__main__":
    sys.exit(main())
