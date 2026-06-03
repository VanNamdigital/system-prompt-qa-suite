#!/usr/bin/env python3
"""
Validates the format of a security scan report markdown file.

Usage:
    python3 scripts/validate_report_format.py --report-md <path-to-report.md>

Exit codes:
    0 - Report is valid
    1 - Report has validation errors
    2 - Report file not found or unreadable
"""

import argparse
import re
import sys
from pathlib import Path


REQUIRED_SECTIONS = [
    "Metadata",
    "Executive Summary",
    "Findings Table",
    "Findings by Security Area",
    "Attack Chains",
    "Reviewed Surfaces",
    "PASS Summary",
    "JSON Summary",
]

REQUIRED_JSON_FIELDS = [
    "verdict",
    "severity_counts",
    "files_reviewed",
    "total_findings",
    "scan_date",
    "target",
]

VALID_SEVERITIES = {"CRITICAL", "HIGH", "MEDIUM", "LOW", "INFO"}
VALID_VERDICTS = {"PASS", "WARN", "FAIL"}
VALID_SECURITY_AREAS = set(range(1, 26))  # Areas 1-25


def extract_headings(content: str) -> list[str]:
    """Extract all markdown headings (## and ### level)."""
    headings = []
    for line in content.split("\n"):
        match = re.match(r"^#{2,3}\s+(.+)$", line.strip())
        if match:
            headings.append(match.group(1).strip())
    return headings


def check_required_sections(headings: list[str]) -> list[str]:
    """Check that all required sections are present."""
    errors = []
    heading_set = set(headings)
    for section in REQUIRED_SECTIONS:
        found = any(section.lower() in h.lower() for h in heading_set)
        if not found:
            errors.append(f"Missing required section: '{section}'")
    return errors


def check_json_summary(content: str) -> list[str]:
    """Check that JSON summary block exists and has required fields."""
    errors = []

    # Find JSON block
    json_match = re.search(r"```json\s*\n(\{.*?\})\s*```", content, re.DOTALL)
    if not json_match:
        errors.append("Missing JSON summary block (```json ... ```)")
        return errors

    import json
    try:
        data = json.loads(json_match.group(1))
    except json.JSONDecodeError as e:
        errors.append(f"JSON summary is not valid JSON: {e}")
        return errors

    for field in REQUIRED_JSON_FIELDS:
        if field not in data:
            errors.append(f"JSON summary missing required field: '{field}'")

    # Validate verdict
    if "verdict" in data and data["verdict"] not in VALID_VERDICTS:
        errors.append(f"Invalid verdict: '{data['verdict']}'. Must be one of {VALID_VERDICTS}")

    # Validate severity_counts
    if "severity_counts" in data:
        sc = data["severity_counts"]
        for sev in ["critical", "high", "medium", "low", "info"]:
            if sev not in sc:
                errors.append(f"severity_counts missing key: '{sev}'")
            elif not isinstance(sc[sev], int):
                errors.append(f"severity_counts.{sev} must be an integer")

    return errors


def check_findings_table(content: str) -> list[str]:
    """Check that findings table has correct format."""
    errors = []

    # Find the findings table
    table_match = re.search(
        r"\|\s*#\s*\|.*Area.*\|.*Severity.*\|.*File.*\|.*Description.*\|.*Proof.*\|.*Fix.*\|",
        content,
        re.IGNORECASE,
    )
    if not table_match:
        errors.append("Missing or malformed findings table header")
        return errors

    return errors


def check_security_area_coverage(content: str) -> list[str]:
    """Check that security areas 1-24 have explicit PASS or findings."""
    errors = []
    headings = extract_headings(content)

    # Check for area headings like "Area 1" or "Security Area 1"
    area_pattern = re.compile(r"(?:Area|Security Area)\s+(\d+)", re.IGNORECASE)
    found_areas = set()
    for h in headings:
        match = area_pattern.search(h)
        if match:
            found_areas.add(int(match.group(1)))

    # Check coverage (areas 1-24, not 25 which is synthesized)
    for area in range(1, 25):
        if area not in found_areas:
            # Also check for PASS mentions
            pass_pattern = re.compile(rf"Area\s+{area}.*PASS", re.IGNORECASE)
            if not pass_pattern.search(content):
                errors.append(f"Area {area} has no explicit PASS or findings section")

    return errors


def check_json_section_placement(content: str) -> list[str]:
    """Check that JSON summary is at the end of the report."""
    errors = []

    json_match = re.search(r"```json\s*\n\{", content)
    if not json_match:
        return errors

    # Check that nothing substantive comes after the JSON block
    json_end = content.find("```", json_match.end() + 3)
    if json_end == -1:
        errors.append("JSON code block is not properly closed")
        return errors

    remaining = content[json_end + 3:].strip()
    if remaining and len(remaining) > 50:
        errors.append("JSON summary should be at the end of the report; significant content found after it")

    return errors


def validate_report(report_path: str) -> list[str]:
    """Run all validations on the report."""
    path = Path(report_path)
    if not path.exists():
        return [f"Report file not found: {report_path}"]

    try:
        content = path.read_text(encoding="utf-8")
    except Exception as e:
        return [f"Cannot read report file: {e}"]

    if len(content.strip()) < 100:
        return ["Report file is too short (< 100 characters)"]

    errors = []
    headings = extract_headings(content)

    errors.extend(check_required_sections(headings))
    errors.extend(check_json_summary(content))
    errors.extend(check_findings_table(content))
    errors.extend(check_security_area_coverage(content))
    errors.extend(check_json_section_placement(content))

    return errors


def main():
    parser = argparse.ArgumentParser(description="Validate security scan report format")
    parser.add_argument("--report-md", required=True, help="Path to the report markdown file")
    args = parser.parse_args()

    errors = validate_report(args.report_md)

    if errors:
        print(f"VALIDATION FAILED — {len(errors)} error(s):\n")
        for i, error in enumerate(errors, 1):
            print(f"  {i}. {error}")
        sys.exit(1)
    else:
        print("VALIDATION PASSED — report format is correct")
        sys.exit(0)


if __name__ == "__main__":
    main()
