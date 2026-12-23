"""Run compare.sql on ephemeral data using the Python standard library."""
import json
from pathlib import Path
import sqlite3

root = Path(__file__).parent
query = (root / "compare.sql").read_text(encoding="utf-8")
cases = json.loads((root / "cases.json").read_text(encoding="utf-8"))
for name, requests, records, want in cases:
    db = sqlite3.connect(":memory:")
    try:
        for table, ids in (("requests", requests), ("records", records)):
            db.execute(f"CREATE TABLE {table} (id TEXT NOT NULL)")
            db.executemany(f"INSERT INTO {table} VALUES (?)", [(key,) for key in ids])
        rows = [list(row) for row in db.execute(query)]
        if rows != want:
            raise AssertionError((name, rows, want))
        print(name, rows)
    finally:
        db.close()
