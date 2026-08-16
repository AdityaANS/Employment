#!/usr/bin/env python3
"""
csv_to_json.py

Reads a CSV file, applies a transform to each row, and writes JSON.

Usage:
    python csv_to_json.py input.csv output.json
    python csv_to_json.py input.csv output.json --indent 2
    python csv_to_json.py input.csv output.json --pretty=false
"""

import argparse
import csv
import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass
class Row:
    """One transformed record. Adjust fields to match your CSV's columns."""
    id: int
    name: str
    email: str
    is_active: bool


def transform_row(raw: dict[str, str]) -> Row:
    """
    Converts one raw CSV row (all strings) into a typed Row.
    This is the function you'll customize for your actual schema —
    everything else in the script is plumbing.
    """
    return Row(
        id=int(raw["id"]),
        name=raw["name"].strip(),
        email=raw["email"].strip().lower(),
        is_active=raw["is_active"].strip().lower() in ("1", "true", "yes"),
    )


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


def write_json(path: Path, rows: list[Row], indent: int | None) -> None:
    data = [asdict(r) for r in rows]
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=indent)
        f.write("\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert a CSV file to JSON.")
    parser.add_argument("input", type=Path, help="Path to the input CSV file")
    parser.add_argument("output", type=Path, help="Path to write the output JSON file")
    parser.add_argument(
        "--indent", type=int, default=2, help="JSON indent width (default: 2)"
    )
    args = parser.parse_args()

    if not args.input.exists():
        print(f"Error: input file not found: {args.input}", file=sys.stderr)
        sys.exit(1)

    raw_rows = read_csv(args.input)

    transformed: list[Row] = []
    errors = 0
    for i, raw in enumerate(raw_rows, start=2):  # start=2: row 1 is the header
        try:
            transformed.append(transform_row(raw))
        except (KeyError, ValueError) as e:
            print(f"Skipping row {i}: {e}", file=sys.stderr)
            errors += 1

    write_json(args.output, transformed, args.indent)

    print(f"Wrote {len(transformed)} records to {args.output}")
    if errors:
        print(f"{errors} row(s) skipped due to errors", file=sys.stderr)


if __name__ == "__main__":
    main()
