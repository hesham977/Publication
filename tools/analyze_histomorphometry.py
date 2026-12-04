#!/usr/bin/env python3
"""Analyze histomorphometry CSV data without treating technical measurements as independent n."""

import argparse
import csv
import math
import statistics
from collections import defaultdict


REQUIRED = {"group", "animal_id", "parameter", "value"}


def read_rows(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        missing = REQUIRED - set(reader.fieldnames or [])
        if missing:
            raise SystemExit("Missing required columns: " + ", ".join(sorted(missing)))
        for line_no, row in enumerate(reader, start=2):
            try:
                value = float(row["value"])
            except (TypeError, ValueError):
                print(f"Warning: skipped non-numeric value at line {line_no}")
                continue
            if not math.isfinite(value):
                print(f"Warning: skipped non-finite value at line {line_no}")
                continue
            rows.append({
                "group": row["group"].strip(),
                "animal_id": row["animal_id"].strip(),
                "parameter": row["parameter"].strip(),
                "value": value,
            })
    return rows


def animal_means(rows):
    technical = defaultdict(list)
    for row in rows:
        key = (row["group"], row["parameter"], row["animal_id"])
        technical[key].append(row["value"])

    collapsed = []
    for (group, parameter, animal_id), values in sorted(technical.items()):
        collapsed.append({
            "group": group,
            "parameter": parameter,
            "animal_id": animal_id,
            "technical_n": len(values),
            "animal_mean": statistics.mean(values),
        })
    return collapsed


def summarize(collapsed):
    groups = defaultdict(list)
    for row in collapsed:
        groups[(row["group"], row["parameter"])].append(row["animal_mean"])

    print("group,parameter,biological_n,mean,sd,median,min,max")
    for (group, parameter), values in sorted(groups.items()):
        n = len(values)
        sd = statistics.stdev(values) if n > 1 else float("nan")
        print(
            f"{group},{parameter},{n},"
            f"{statistics.mean(values):.4f},{sd:.4f},"
            f"{statistics.median(values):.4f},{min(values):.4f},{max(values):.4f}"
        )


def main():  # pragma: no cover
    parser = argparse.ArgumentParser(
        description=(
            "Collapse repeated measurements within each animal, then summarize "
            "independent biological replicates by group and parameter."
        )
    )
    parser.add_argument("csv_file", help="Input histomorphometry CSV")
    parser.add_argument(
        "--animal-table",
        action="store_true",
        help="Print animal-level means before group summaries.",
    )
    args = parser.parse_args()

    rows = read_rows(args.csv_file)
    if not rows:
        raise SystemExit("No valid numeric observations found.")

    collapsed = animal_means(rows)

    if args.animal_table:
        print("ANIMAL-LEVEL DATA")
        print("group,parameter,animal_id,technical_n,animal_mean")
        for row in collapsed:
            print(
                f'{row["group"]},{row["parameter"]},{row["animal_id"]},'
                f'{row["technical_n"]},{row["animal_mean"]:.4f}'
            )
        print()

    print("GROUP SUMMARY (animal means are the independent observations)")
    summarize(collapsed)


if __name__ == "__main__":
    main()
