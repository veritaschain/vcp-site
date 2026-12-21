# Homepage submission globe

The sole source of the red fill, point highlights, translated labels and VAP/VCP
breakdown is the [dated public directory](../../standardization/submissions/countries.csv).
One record per country or territory. These are VSO sending records. They establish
neither recipient confirmation nor approval. Historical map colours, EU membership
and later totals of messages or institutions play no role in this map.

Geography comes from the public-domain Natural Earth 1:50m Admin 0 data pinned
in [the map notes](../../assets/maps/README.md). Boundaries are illustrative.
Shared edges are simplified together. Small areas use additional points at
Natural Earth label positions. Gibraltar uses the existing directory map point.
No external runtime service, tile requests, geolocation or recipient data are used.

## Rebuild

From this folder, with Node 24 and Python 3, use the pinned source above.

```sh
npm ci --ignore-scripts --no-audit --no-fund
node build.mjs /path/to/ne_50m_admin_0_countries.geojson
cd ../..
python3 -m unittest discover -s tests -p 'test_submission*.py'
```

For a new snapshot, version the map filename, update the fetch and preload
references, date, count and link on all three homepages, and adjust the snapshot
test. Check that the label, colour and marker for a small destination match
the new directory. The D3 Geo and TopoJSON runtime subset and its notices
are rebuilt locally alongside the map. Use a new asset version on runtime changes.
