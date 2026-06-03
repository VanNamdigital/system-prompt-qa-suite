#!/usr/bin/env python3
"""
Checks candidate ledger completeness for a security scan.

Usage:
    python3 scripts/check_ledger_completeness.py --artifacts-dir <path>

Exit codes:
    0 - All ledgers are complete
    1 - Incomplete ledgers found
    2 - Artifacts directory not found
"""

import argparse
import json
import sys
from pathlib import Path


REQUIRED_RECEIPT_TYPES = {"discovery", "validation", "attack_path"}


def check_candidate_ledger(ledger_path: Path) -> dict:
    """Check a single candidate ledger for completeness."""
    result = {
        "path": str(ledger_path),
        "candidate_id": None,
        "receipt_types": set(),
        "missing": [],
        "valid": True,
    }

    try:
        lines = ledger_path.read_text(encoding="utf-8").strip().split("\n")
    except Exception as e:
        result["valid"] = False
        result["missing"].append(f"Cannot read ledger: {e}")
        return result

    for line in lines:
        line = line.strip()
        if not line:
            continue
        try:
            entry = json.loads(line)
        except json.JSONDecodeError:
            continue

        if "candidate_id" in entry:
            result["candidate_id"] = entry["candidate_id"]

        receipt_type = entry.get("receipt_type") or entry.get("type")
        if receipt_type:
            result["receipt_types"].add(receipt_type)

    for required in REQUIRED_RECEIPT_TYPES:
        if required not in result["receipt_types"]:
            result["missing"].append(f"Missing {required} receipt")
            result["valid"] = False

    return result


def find_candidate_ledgers(artifacts_dir: Path) -> list[Path]:
    """Find all candidate_ledger.jsonl files in the artifacts directory."""
    findings_dir = artifacts_dir / "05_findings"
    if not findings_dir.exists():
        return []

    ledgers = []
    for candidate_dir in findings_dir.iterdir():
        if candidate_dir.is_dir() and candidate_dir.name != "validation_summary.md":
            ledger = candidate_dir / "candidate_ledger.jsonl"
            if ledger.exists():
                ledgers.append(ledger)
    return ledgers


def main():
    parser = argparse.ArgumentParser(description="Check candidate ledger completeness")
    parser.add_argument("--artifacts-dir", required=True, help="Path to the scan artifacts directory")
    args = parser.parse_args()

    artifacts_dir = Path(args.artifacts_dir)
    if not artifacts_dir.exists():
        print(f"Artifacts directory not found: {artifacts_dir}")
        sys.exit(2)

    ledgers = find_candidate_ledgers(artifacts_dir)
    if not ledgers:
        print("No candidate ledgers found")
        sys.exit(0)

    incomplete = []
    for ledger_path in ledgers:
        result = check_candidate_ledger(ledger_path)
        if not result["valid"]:
            incomplete.append(result)

    if incomplete:
        print(f"INCOMPLETE — {len(incomplete)}/{len(ledgers)} ledgers have missing receipts:\n")
        for item in incomplete:
            print(f"  {item['candidate_id'] or item['path']}:")
            for m in item["missing"]:
                print(f"    - {m}")
        sys.exit(1)
    else:
        print(f"COMPLETE — all {len(ledgers)} candidate ledgers have required receipts")
        sys.exit(0)


if __name__ == "__main__":
    main()
