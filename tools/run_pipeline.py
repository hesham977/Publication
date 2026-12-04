#!/usr/bin/env python3
"""Run validation and generate reproducible animal-level and group-level outputs."""

import argparse
import csv
import os
import statistics
from collections import defaultdict

from validate_histomorphometry import validate_rows


def read_valid_numeric_rows(path):
    rows, issues = validate_rows(path)
    errors = [issue for issue in issues if issue[0] == "error"]
    if errors:
        for severity, line_no, message in issues:
            location = f"line {line_no}: " if line_no else ""
            print(f"{severity.upper()}: {location}{message}")
        raise SystemExit(1)
    return [r for r in rows if r["value"] is not None]


def animal_level(rows):
    grouped = defaultdict(list)
    for row in rows:
        grouped[(row["group"], row["parameter"], row["animal_id"], row["unit"])].append(row["value"])

    output = []
    for (group, parameter, animal_id, unit), values in sorted(grouped.items()):
        output.append({
            "group": group,
            "parameter": parameter,
            "animal_id": animal_id,
            "unit": unit,
            "technical_n": len(values),
            "animal_mean": statistics.mean(values),
        })
    return output


def group_level(animal_rows):
    grouped = defaultdict(list)
    for row in animal_rows:
        grouped[(row["group"], row["parameter"], row["unit"])].append(row["animal_mean"])

    output = []
    for (group, parameter, unit), values in sorted(grouped.items()):
        output.append({
            "group": group,
            "parameter": parameter,
            "unit": unit,
            "biological_n": len(values),
            "mean": statistics.mean(values),
            "sd": statistics.stdev(values) if len(values) > 1 else float("nan"),
            "median": statistics.median(values),
            "min": min(values),
            "max": max(values),
        })
    return output


def write_csv(path, fieldnames, rows):
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main():  # pragma: no cover
    parser = argparse.ArgumentParser(description="Run the reproducible histomorphometry pipeline.")
    parser.add_argument("csv_file")
    parser.add_argument("--outdir", default="analysis_output")
    args = parser.parse_args()

    rows = read_valid_numeric_rows(args.csv_file)
    animal_rows = animal_level(rows)
    group_rows = group_level(animal_rows)

    os.makedirs(args.outdir, exist_ok=True)

    write_csv(
        os.path.join(args.outdir, "animal_level_summary.csv"),
        ["group", "parameter", "animal_id", "unit", "technical_n", "animal_mean"],
        animal_rows,
    )
    write_csv(
        os.path.join(args.outdir, "group_level_summary.csv"),
        ["group", "parameter", "unit", "biological_n", "mean", "sd", "median", "min", "max"],
        group_rows,
    )

    print(f"Wrote {len(animal_rows)} animal-level rows.")
    print(f"Wrote {len(group_rows)} group-level rows.")
    print(f"Output directory: {args.outdir}")


if __name__ == "__main__":
    main()
