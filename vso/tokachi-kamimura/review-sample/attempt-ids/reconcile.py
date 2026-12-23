"""Compare synthetic, in-scope attempt IDs. Run with Python 3.9+."""
from collections import Counter
import json
from pathlib import Path


def compare(requests, records):
    expected, seen = Counter(requests), Counter(records)
    return [[key, expected[key], seen[key]]
            for key in sorted(expected.keys() | seen.keys())
            if expected[key] != seen[key]]


if __name__ == "__main__":
    cases = json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8"))
    for name, requests, records, want in cases:
        rows = compare(requests, records)
        if rows != want:
            raise AssertionError((name, rows, want))
        print(name, rows)
