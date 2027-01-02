"""Public reference links should work in a text-only fetch, including fragments."""
from functools import lru_cache
import json
from pathlib import Path
import re
import unittest
from urllib.parse import urljoin, urlsplit

from scripts.seo import HOME_URLS, NS, ORIGIN, Page, ROOT, page_path, sitemap_entries


@lru_cache(maxsize=None)
def read_page(url):
    return Page(page_path(url))


class Sources(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.urls = {entry.findtext(f'{{{NS}}}loc') for entry in sitemap_entries()}

    def check_target(self, target):
        url = urlsplit(target)
        self.assertEqual(url.scheme, 'https', target)
        self.assertTrue(url.netloc, target)
        if url.netloc != 'veritaschain.org':
            return
        if url.path == '/incidents/incidents.json':
            self.assertTrue(Path(ROOT, url.path[1:]).is_file())
            return
        canonical = url._replace(fragment='').geturl()
        self.assertIn(canonical, self.urls)
        if url.fragment:
            self.assertIn(url.fragment, read_page(canonical).ids, target)

    def test_guide(self):
        guide = (ROOT / 'llms.txt').read_text(encoding='utf-8')
        links = re.findall(r'\]\(([^)]+)\)', guide)
        self.assertIn(ORIGIN + '/vso/#sources', links)
        for url in links:
            with self.subTest(url=url):
                self.check_target(url)

    def test_visible_references(self):
        paths = ['vso', 'what-is-vcp', 'vap', 'standardization']
        guides = ['ai-governance', 'ai-agent-audit-log', 'ai-agent-security', 'ai-audit-trail']
        entries = [f'{ORIGIN}/{p}/{lang}' for p in paths for lang in ('', 'ja/', 'zh/')]
        entries.extend(f'{ORIGIN}/guides/{p}/{lang}' for p in guides for lang in ('', 'ja/'))
        for url in entries + list(HOME_URLS.values()):
            with self.subTest(url=url):
                page = read_page(url)
                destinations = {urljoin(url, link) for link in page.static_refs}
                citations = set()
                for raw in page.json:
                    entity = json.loads(raw)
                    for obj in entity.get('@graph', [entity]):
                        for ref in obj.get('citation', []):
                            citations.add(ref if isinstance(ref, str) else ref['url'])
                self.assertTrue(citations)
                self.assertFalse(citations - destinations, f'Missing body links on {url}')
                for link in citations:
                    self.check_target(link)
                if url in HOME_URLS.values():
                    self.assertTrue(set(HOME_URLS.values()) - {url} <= destinations)
