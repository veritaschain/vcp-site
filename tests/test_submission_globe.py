"""Keep the public VSO globe in sync with the dated submission directory."""
import csv
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class SubmissionGlobe(unittest.TestCase):
    def test_coverage_and_locales(self):
        asset = 'assets/maps/submissions-20261221.json'
        data = json.loads((ROOT / asset).read_text(encoding='utf-8'))
        with (ROOT / 'standardization/submissions/countries.csv').open(encoding='utf-8') as csv_file:
            rows = list(csv.DictReader(csv_file))
        expected = {}
        for row in rows:
            name = {lang: row[lang] for lang in ('en', 'ja', 'zh')}
            name['kind'] = ' · '.join(p for p in ('VAP', 'VCP') if row[p.lower() + '_dates_jst'])
            self.assertTrue(name['kind'])
            expected[row['code']] = name
        self.assertEqual(len(rows), len(expected))
        self.assertEqual(data['records'], expected)
        polygons = {p['id'] for p in data['world']['objects']['land']['geometries'] if p['arcs']}
        self.assertLessEqual(data['markers'].keys(), expected.keys())
        self.assertLessEqual(expected.keys(), polygons | data['markers'].keys())
        self.assertIn('GI', data['markers'])
        for lon, lat in data['markers'].values():
            self.assertLessEqual(abs(lon), 180)
            self.assertLessEqual(abs(lat), 90)
        script = (ROOT / 'assets/js/submission-globe.js').read_text(encoding='utf-8')
        self.assertIn(f"fetch('/{asset}')", script)
        for prefix in ('', 'ja/', 'zh/'):
            page = (ROOT / (prefix + 'index.html')).read_text(encoding='utf-8')
            hero = page.split('<section class="home-hero"', 1)[1].split('</section>', 1)[0]
            self.assertIn(f'data-count="{len(expected)}"', hero)
            self.assertRegex(hero, rf'id="outreach-link" href="/standardization/submissions/{prefix}">[^<]*{len(expected)}')
            self.assertIn(f'href="/{asset}" as="fetch"', page)
            self.assertEqual(len(re.findall('src="/assets/js/submission-globe.js', page)), 1)
