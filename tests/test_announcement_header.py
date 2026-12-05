"""Every public announcement needs both site navigation and its own language links."""

from html.parser import HTMLParser
from pathlib import Path
import unittest


class HeaderMarkup(HTMLParser):
    def __init__(self):
        super().__init__()
        self.language = ''
        self.components = []
        self.scripts = []
        self.local_bars = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'html':
            self.language = attrs['lang'].split('-')[0]
        elif tag == 'vcp-header':
            self.components.append(attrs)
        elif tag == 'script' and attrs.get('src', '').split('?')[0] == '/assets/js/vcp-header.js':
            self.scripts.append(attrs['src'])
        elif tag == 'header' and 'vso-context-bar' in attrs.get('class', '').split():
            self.local_bars += 1


class AnnouncementHeaderTests(unittest.TestCase):
    def test_archives_and_dated_articles_have_one_localized_site_header(self):
        folder = Path(__file__).resolve().parents[1] / 'vso' / 'announcements'
        pages = sorted(folder.rglob('index.html'))
        self.assertTrue(pages)
        for page in pages:
            with self.subTest(page=page.relative_to(folder)):
                parsed = HeaderMarkup()
                parsed.feed(page.read_text(encoding='utf-8'))
                self.assertEqual(len(parsed.scripts), 1)
                self.assertEqual(len(parsed.components), 1)
                self.assertEqual(parsed.components[0].get('lang'), parsed.language)
                self.assertEqual(parsed.components[0].get('show-lang-switcher'), 'false')
                self.assertEqual(parsed.local_bars, 1)
