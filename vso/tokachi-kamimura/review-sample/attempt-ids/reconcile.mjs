import { readFileSync } from "node:fs";
import { deepStrictEqual } from "node:assert";

function counts(ids) {
  const m = new Map();
  for (const id of ids) m.set(id, (m.get(id) ?? 0) + 1);
  return m;
}

function compare(requests, records) {
  const e = counts(requests), s = counts(records);
  const keys = new Set([...e.keys(), ...s.keys()]);
  return [...keys].sort()
    .map(id => [id, e.get(id) ?? 0, s.get(id) ?? 0])
    .filter(([, expected, seen]) => expected !== seen);
}

const cases = JSON.parse(readFileSync(new URL("./cases.json", import.meta.url), "utf8"));
for (const [name, requests, records, want] of cases) {
  const rows = compare(requests, records);
  deepStrictEqual(rows, want, name);
  console.log(name, rows);
}
