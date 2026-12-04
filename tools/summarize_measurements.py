#!/usr/bin/env python3
"""Summarize numeric histomorphometry measurements from a CSV file."""

import argparse
import csv
import statistics
from collections import defaultdict


def main():
    parser = argparse.ArgumentParser(
        description="Summarize histomorphometry values by experimental group and parameter."
    )
    parser.add_argument("csv_file", help="Input CSV file")
    args = parser.parse_args()

    grouped = defaultdict(list)

    with open(args.csv_file, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        required = {"group", "parameter", "value"}
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise SystemExit(f"Missing required columns: {', '.join(sorted(missing))}")

        for row in reader:
            try:
                value = float(row["value"])
            except (TypeError, ValueError):
                continue
            grouped[(row["group"], row["parameter"])].append(value)

    print("group,parameter,n,mean,sd,median")
    for (group, parameter), values in sorted(grouped.items()):
        n = len(values)
        mean = statistics.mean(values)
        sd = statistics.stdev(values) if n > 1 else 0.0
        median = statistics.median(values)
        print(f"{group},{parameter},{n},{mean:.4f},{sd:.4f},{median:.4f}")


if __name__ == "__main__":
    main()
