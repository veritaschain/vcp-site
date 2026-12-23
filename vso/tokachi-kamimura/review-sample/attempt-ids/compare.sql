-- SQLite. Each side contributes once per input row.
WITH tagged(id, want, got) AS (
  SELECT id, 1, 0 FROM requests
  UNION ALL
  SELECT id, 0, 1 FROM records
)
SELECT id, SUM(want) AS expected, SUM(got) AS seen
FROM tagged
GROUP BY id
HAVING SUM(want) <> SUM(got)
ORDER BY id;
