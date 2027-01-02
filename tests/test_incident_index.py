"""The bilingual index stays usable even if scripts are unavailable."""
from html.parser import HTMLParser
import html
import json
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from build_incidents import clip, record_url
from seo import MAX_HTML_BYTES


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


class RecordPageTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = json.loads((ROOT / 'incidents/incidents.json').read_text())['records']

    def page(self, lang, record):
        return (ROOT / record_url(lang, record['id']).strip('/') / 'index.html').read_text()

    def test_every_record_has_a_linked_page_with_its_evidence(self):
        for lang, path in (('en', 'incidents/index.html'), ('ja', 'incidents/ja/index.html')):
            listing = (ROOT / path).read_text()
            for r in self.records:
                with self.subTest(lang=lang, record=r['id']):
                    self.assertIn(f'href="{record_url(lang, r["id"])}"', listing)
                    page = self.page(lang, r)
                    self.assertEqual(page.count('<h1>'), 1)
                    self.assertEqual(page.count('<td class="v">'), len(r['claims']))
                    for source in r['sources']:
                        self.assertIn(html.escape(source['url'], quote=True), page)
                    self.assertIn(html.escape(r['vap_would_not'][lang], quote=True), page)

    def test_allegations_are_labelled_before_the_title(self):
        # A cut-off search result must not read as a finding.
        for lang, label in (('en', 'Allegations: '), ('ja', '【主張・未検証】')):
            for r in self.records:
                with self.subTest(lang=lang, record=r['id']):
                    page = self.page(lang, r)
                    title = re.search('<title>(.*?)</title>', page)[1]
                    description = re.search('name="description" content="([^"]*)"', page)[1]
                    self.assertEqual(title.startswith(label), bool(r.get('allegations')))
                    self.assertEqual(description.startswith(label), bool(r.get('allegations')))

    def test_lists_stay_inside_the_part_googlebot_reads(self):
        for path in ('incidents/index.html', 'incidents/ja/index.html', 'incidents/library/index.html',
                     'incidents/library/ja/index.html'):
            with self.subTest(path=path):
                self.assertLess((ROOT / path).stat().st_size, MAX_HTML_BYTES)

    def test_clip_marks_a_cut(self):
        self.assertEqual(clip('Short text.', 40, 'en'), 'Short text.')
        self.assertEqual(clip('The first sentence ends here. The second one is long.', 40, 'en'), 'The first sentence ends here.')
        self.assertTrue(clip('One sentence that simply does not stop before the limit', 30, 'en').endswith('…'))
        self.assertEqual(clip('一つ目の文です。二つ目の文は長いので入りません。', 12, 'ja'), '一つ目の文です。')
