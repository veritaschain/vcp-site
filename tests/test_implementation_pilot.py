"""Keep the synthetic report, inquiry routes and localized pilot pages in sync."""
import csv
import json
from html.parser import HTMLParser
from pathlib import Path
import unittest
from urllib.parse import parse_qs, urlsplit


BASE = Path(__file__).resolve().parents[1] / 'services/vap-implementation'


class Links(HTMLParser):
    def __init__(self, page):
        super().__init__()
        self.links = []
        self.feed(page)

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            self.links.append(dict(attrs))


class ImplementationPilot(unittest.TestCase):
    def test_synthetic_record_relationships(self):
        report = json.loads((BASE / 'sample-report.json').read_text(encoding='utf-8'))
        self.assertIs(report['synthetic'], True)
        cases = report['examples']
        self.assertEqual([r['attempt'] for r in cases], ['T-01', 'T-02', 'T-03'])
        for row in cases:
            with self.subTest(attempt=row['attempt']):
                request, gate, approval = row['request'], row['gate'], row['approval']
                self.assertEqual(row['attempt'], request['attempt'])
                self.assertEqual(gate['attempt'], request['attempt'])
                self.assertEqual(gate['approval'], approval['id'])
                equal = all(request[k] == approval[k] for k in ('document', 'revision', 'target'))
                self.assertEqual(row['expected']['scope'], 'match' if equal else 'mismatch')
                if row['publisher'] is None:
                    self.assertEqual(row['expected']['publication'], 'unresolved')
                else:
                    self.assertEqual(row['publisher'], dict(request, status='published'))
                    self.assertEqual(row['expected']['publication'], 'recorded')
        self.assertEqual(cases[1]['gate']['decision'], 'deny')
        self.assertEqual(cases[1]['publisher']['revision'], 5)
        self.assertIsNone(cases[2]['publisher'])

    def test_inquiries_and_sample(self):
        for directory, budget in [('', 'JPY 1,000,000'), ('ja', '100万円')]:
            with self.subTest(directory=directory):
                page = (BASE / directory / 'index.html').read_text(encoding='utf-8')
                self.assertIn(budget, page)
                links = Links(page).links
                self.assertIn('pilot-brief.pdf', [link['href'] for link in links])
                self.assertTrue((BASE / directory / 'pilot-brief.pdf').read_bytes().startswith(b'%PDF-'))
                downloads = [link['href'] for link in links if 'download' in link]
                self.assertEqual(downloads, ['/services/vap-implementation/sample-report.json', 'pilot-checklist.csv'])
                with (BASE / directory / downloads[1]).open(encoding='utf-8-sig', newline='') as sheet:
                    rows = list(csv.reader(sheet))
                self.assertEqual(len(rows), 6)
                self.assertIn(budget, rows[-1][1])
                self.assertEqual(len(rows[0]), 6)
                for row in rows[1:]:
                    self.assertTrue(all(row[:3]))
                    self.assertEqual(row[3:], ['', '', ''])
                    self.assertIn(row[1], page)
                self.assertIn('href="/trust/' + ('ja/' if directory else '') + '#pilot-data"', page)
                routes = [urlsplit(link['href']) for link in links if link['href'].startswith('mailto:')]
                self.assertTrue(routes)
                self.assertEqual({route.path for route in routes}, {'enterprise@veritaschain.org'})
                queries = [parse_qs(route.query) for route in routes if route.query]
                self.assertEqual(len({entry['subject'][0] for entry in queries}), 2)
                for entry in queries:
                    self.assertEqual(set(entry), {'subject', 'body'})
