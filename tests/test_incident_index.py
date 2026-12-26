"""The bilingual index stays usable even if scripts are unavailable."""
from html.parser import HTMLParser
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class IndexParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.cards = []
        self.months = []
        self.in_list = False
        self.in_cards = False

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if 'id' in values:
            self.ids.append(values['id'])
        if tag == 'details':
            self.months.append([])
        if tag == 'ul' and values.get('class') == 'toc':
            self.in_list = True
        if tag == 'nav' and values.get('class') == 'case-links':
            self.in_cards = True
        if tag == 'a' and self.in_list:
            self.months[-1].append(values['href'])
        if tag == 'a' and self.in_cards:
            self.cards.append(values['href'])

    def handle_endtag(self, tag):
        if tag == 'ul':
            self.in_list = False
        if tag == 'nav':
            self.in_cards = False


class IndexTest(unittest.TestCase):
    def test_all_reports_have_static_links_grouped_by_initial_review_month(self):
        data = json.loads((ROOT / 'incidents/incidents.json').read_text())
        expected = {}
        for r in sorted(data['records'], key=lambda v: (v['verified'], v['id']), reverse=True):
            expected.setdefault(r['verified'][:7], []).append('#' + r['id'])
        for path in ('incidents/index.html', 'incidents/ja/index.html'):
            with self.subTest(path=path):
                parser = IndexParser()
                parser.feed((ROOT / path).read_text())
                self.assertEqual(parser.months, list(expected.values()))
                self.assertEqual(len(parser.cards), 3)
                self.assertEqual(len(parser.ids), len(set(parser.ids)))
                for link in parser.cards + [x for group in parser.months for x in group]:
                    self.assertIn(link.removeprefix('#'), parser.ids)
