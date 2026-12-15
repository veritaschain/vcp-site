"""Check public attribution and traceable corrections without network access."""
import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://veritaschain.org'


def nodes(page):
    for raw in re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', page, re.S):
        data = json.loads(raw)
        for obj in data if isinstance(data, list) else [data]:
            yield from obj.get('@graph', [obj])


class EditorialTests(unittest.TestCase):
    def test_policies_and_publisher_pages(self):
        for suffix in ('', 'ja/', 'zh/'):
            policy = '/vso/editorial/' + suffix
            log = '/vso/corrections/' + suffix
            page = (ROOT / policy[1:] / 'index.html').read_text()
            self.assertIn(f'rel="canonical" href="{BASE}{policy}"', page)
            for section in ('publisher', 'sources', 'example', 'review', 'ai', 'corrections'):
                self.assertIn(f'id="{section}"', page)
            self.assertIn(f'href="{log}"', page)
            self.assertIn('mailto:standards@veritaschain.org', page)
            for parent in ('', 'vso/'):
                home = (ROOT / parent / suffix / 'index.html').read_text()
                org = next(x for x in nodes(home) if x.get('@type') == 'Organization')
                self.assertEqual(BASE + policy, org['publishingPrinciples'])
                self.assertEqual(BASE + log, org['correctionsPolicy'])
                self.assertIn(f'href="{policy}"', home)

    def test_announcement_source_and_visible_credit(self):
        articles = ROOT / 'vso/announcements'
        for file in articles.glob('20*/**/index.html'):
            with self.subTest(path=file.relative_to(ROOT)):
                page = file.read_text()
                items = [x for x in nodes(page) if x.get('@type') in ('Article', 'NewsArticle')]
                if not items:
                    # Legacy redirect pages have no article of their own.
                    self.assertIn('noindex', page)
                    continue
                self.assertEqual(1, len(items))
                author = items[0]['author']
                suffix = file.parent.name + '/' if file.parent.name in ('ja', 'zh') else ''
                self.assertEqual(BASE + '/vso/' + suffix, author['url'])
                self.assertIn(f'href="/vso/{suffix}">{author["name"]}</a>', page)
                self.assertIn(f'href="/vso/editorial/{suffix}"', page)
                self.assertIn(f'href="/vso/corrections/{suffix}"', page)
                self.assertIn('<time ', page)
