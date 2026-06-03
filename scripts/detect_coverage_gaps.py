#!/usr/bin/env python3
"""
Detects coverage gaps in a security scan by checking the coverage ledger.

Usage:
    python3 scripts/detect_coverage_gaps.py --artifacts-dir <path>

Exit codes:
    0 - No coverage gaps found
    1 - Coverage gaps detected
    2 - Artifacts directory not found
"""

import argparse
import re
import sys
from pathlib import Path


# All security areas 1-24 (25 is synthesized attack chains)
ALL_AREAS = set(range(1, 25))

# High-impact areas that MUST have explicit coverage
HIGH_IMPACT_AREAS = {2, 3, 4, 5, 6, 7, 8, 9, 22, 23, 24, 25}


def parse_coverage_ledger(ledger_path: Path) -> dict:
    """Parse the coverage ledger and extract area coverage."""
    result = {
        "areas_covered": set(),
        "areas_with_findings": set(),
        "areas_pass": set(),
        "areas_deferred": set(),
        "total_rows": 0,
    }

    try:
        content = ledger_path.read_text(encoding="utf-8")
    except Exception:
        return result

    # Look for area references in the ledger
    area_pattern = re.compile(r"(?:area|Area)\s*(\d+)", re.IGNORECASE)
    disposition_pattern = re.compile(
        r"(reportable|suppressed|not_applicable|deferred|PASS)", re.IGNORECASE
    )

    current_area = None
    for line in content.split("\n"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue

        area_match = area_pattern.search(line)
        if area_match:
            current_area = int(area_match.group(1))
            result["areas_covered"].add(current_area)
            result["total_rows"] += 1

        disp_match = disposition_pattern.search(line)
        if disp_match and current_area:
            disposition = disp_match.group(1).lower()
            if disposition == "reportable":
                result["areas_with_findings"].add(current_area)
            elif disposition in ("suppressed", "not_applicable", "pass"):
                result["areas_pass"].add(current_area)
            elif disposition == "deferred":
                result["areas_deferred"].add(current_area)

    return result


def check_discovery_reports(discovery_dir: Path) -> dict:
    """Check which areas are covered by discovery group reports."""
    result = {
        "group_a_areas": set(),
        "group_b_areas": set(),
        "group_c_areas": set(),
        "group_d_areas": set(),
    }

    group_mapping = {
        "group-a": "group_a_areas",
        "group-b": "group_b_areas",
        "group-c": "group_c_areas",
        "group-d": "group_d_areas",
    }

    area_pattern = re.compile(r"(?:area|Area)\s*(\d+)", re.IGNORECASE)

    for group_dir_name, result_key in group_mapping.items():
        group_dir = discovery_dir / group_dir_name
        if not group_dir.exists():
            continue

        report = group_dir / "finding_discovery_report.md"
        if not report.exists():
            continue

        try:
            content = report.read_text(encoding="utf-8")
        except Exception:
            continue

        for match in area_pattern.finditer(content):
            result[result_key].add(int(match.group(1)))

    return result


def main():
    parser = argparse.ArgumentParser(description="Detect coverage gaps in security scan")
    parser.add_argument("--artifacts-dir", required=True, help="Path to the scan artifacts directory")
    args = parser.parse_args()

    artifacts_dir = Path(args.artifacts_dir)
    if not artifacts_dir.exists():
        print(f"Artifacts directory not found: {artifacts_dir}")
        sys.exit(2)

    gaps = []

    # Check coverage ledger
    coverage_ledger = artifacts_dir / "03_coverage" / "repository_coverage_ledger.md"
    if coverage_ledger.exists():
        coverage = parse_coverage_ledger(coverage_ledger)
        uncovered = ALL_AREAS - coverage["areas_covered"]
        if uncovered:
            for area in sorted(uncovered):
                priority = "HIGH" if area in HIGH_IMPACT_AREAS else "MEDIUM"
                gaps.append(f"[{priority}] Area {area} has no coverage ledger row")

        deferred = coverage["areas_deferred"]
        if deferred:
            for area in sorted(deferred):
                gaps.append(f"[INFO] Area {area} is deferred — needs follow-up")
    else:
        gaps.append("[WARN] No coverage ledger found at 03_coverage/repository_coverage_ledger.md")

    # Check discovery reports
    discovery_dir = artifacts_dir / "02_discovery"
    if discovery_dir.exists():
        group_coverage = check_discovery_reports(discovery_dir)
        all_discovered = (
            group_coverage["group_a_areas"]
            | group_coverage["group_b_areas"]
            | group_coverage["group_c_areas"]
            | group_coverage["group_d_areas"]
        )
        undiscovered = ALL_AREAS - all_discovered
        if undiscovered:
            for area in sorted(undiscovered):
                priority = "HIGH" if area in HIGH_IMPACT_AREAS else "MEDIUM"
                gaps.append(f"[{priority}] Area {area} not mentioned in any discovery report")
    else:
        gaps.append("[WARN] No discovery directory found")

    # Check merged candidates
    merged = artifacts_dir / "02_discovery" / "merged_candidates.jsonl"
    if not merged.exists():
        gaps.append("[WARN] No merged_candidates.jsonl found")

    # Report
    if gaps:
        print(f"COVERAGE GAPS — {len(gaps)} issue(s) found:\n")
        for gap in gaps:
            print(f"  {gap}")
        sys.exit(1)
    else:
        print("NO GAPS — all security areas have explicit coverage")
        sys.exit(0)


if __name__ == "__main__":
    main()
