#!/usr/bin/env python3
"""Validate histomorphometry CSV files without modifying source data."""

import argparse
import csv
import math
from collections import Counter, defaultdict


REQUIRED = {"group", "animal_id", "parameter", "value"}


def validate_rows(path):
    issues = []
    rows = []

    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        fields = set(reader.fieldnames or [])
        missing = REQUIRED - fields
        if missing:
            return [], [("error", 1, f"Missing required columns: {', '.join(sorted(missing))}")]

        seen_rows = Counter()
        units_by_parameter = defaultdict(set)

        for line_no, row in enumerate(reader, start=2):
            group = (row.get("group") or "").strip()
            animal_id = (row.get("animal_id") or "").strip()
            parameter = (row.get("parameter") or "").strip()
            value_raw = (row.get("value") or "").strip()
            unit = (row.get("unit") or "").strip()

            if not group:
                issues.append(("error", line_no, "group is empty"))
            if not animal_id:
                issues.append(("error", line_no, "animal_id is empty"))
            if not parameter:
                issues.append(("error", line_no, "parameter is empty"))

            try:
                value = float(value_raw)
                if not math.isfinite(value):
                    issues.append(("error", line_no, "value is not finite"))
            except ValueError:
                issues.append(("error", line_no, f"value is not numeric: {value_raw!r}"))
                value = None

            if parameter and unit:
                units_by_parameter[parameter].add(unit)

            signature = tuple((k, row.get(k, "")) for k in reader.fieldnames or [])
            seen_rows[signature] += 1

            rows.append({
                "line_no": line_no,
                "group": group,
                "animal_id": animal_id,
                "parameter": parameter,
                "value": value,
                "unit": unit,
            })

    for signature, count in seen_rows.items():
        if count > 1:
            issues.append(("warning", 0, f"Detected {count} identical rows"))

    for parameter, units in sorted(units_by_parameter.items()):
        if len(units) > 1:
            issues.append((
                "warning",
                0,
                f"Inconsistent units for parameter {parameter!r}: {', '.join(sorted(units))}",
            ))

    return rows, issues


def main():
    parser = argparse.ArgumentParser(description="Validate a histomorphometry CSV file.")
    parser.add_argument("csv_file")
    args = parser.parse_args()

    _, issues = validate_rows(args.csv_file)

    if not issues:
        print("Validation passed: no issues detected.")
        return

    has_error = False
    for severity, line_no, message in issues:
        location = f"line {line_no}: " if line_no else ""
        print(f"{severity.upper()}: {location}{message}")
        if severity == "error":
            has_error = True

    if has_error:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
