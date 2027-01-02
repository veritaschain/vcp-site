"""Require public structured data and check FAQ pairs against the static page."""
from html.parser import HTMLParser
import json
import unittest

from scripts.seo import NS, ORIGIN, Page, page_path, sitemap_entries


def normalize(text):
    return ' '.join(text.split())


class FAQText(HTMLParser):
    """Read the visible FAQ, including expandable answers and inline links."""
    void = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link',
            'meta', 'source', 'track', 'wbr'}

    def __init__(self, html):
        super().__init__()
        self.stack = []
        self.parts = []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        if tag in self.void:
            return
        attrs = dict(attrs)
        parent_visible = self.stack[-1][1] if self.stack else True
        visible = (parent_visible and tag not in {'script', 'style', 'template'}
                   and 'hidden' not in attrs and attrs.get('aria-hidden') != 'true')
        in_faq = attrs.get('id') == 'faq' or bool(self.stack and self.stack[-1][2])
        self.stack.append((tag, visible, in_faq))

    def handle_endtag(self, tag):
        if self.stack and self.stack[-1][0] == tag:
            self.stack.pop()
            if tag in {'h3', 'summary', 'p'}:
                self.parts.append(' ')

    def handle_data(self, data):
        if self.stack and self.stack[-1][1:] == (True, True):
            self.parts.append(data)


class PublicStructuredData(unittest.TestCase):
    def test_canonical_pages_and_faq_pairs(self):
        for entry in sitemap_entries():
            url = entry.findtext(f'{{{NS}}}loc')
            with self.subTest(url=url):
                page = Page(page_path(url))
                if url == ORIGIN + '/guides/ai-flight-recorder/ja/classroom/':
                    # The print-only lesson deliberately uses scriptless Microdata.
                    source = page.path.read_text(encoding='utf-8')
                    self.assertIn(f'itemtype="https://schema.org/WebPage" itemid="{url}#webpage"', source)
                    self.assertIn('itemprop="mainEntity" itemscope itemtype="https://schema.org/LearningResource"', source)
                    self.assertIn(f'itemprop="url" href="{url}"', source)
                    continue

                self.assertTrue(page.json, 'Missing JSON-LD')
                for raw in page.json:
                    data = json.loads(raw)
                    for obj in data if isinstance(data, list) else [data]:
                        self.assertEqual(obj['@context'], 'https://schema.org')
                        for node in obj.get('@graph', [obj]):
                            if node['@type'] == 'WebPage':
                                self.assertEqual(node['url'], url)
                            if node['@type'] == 'FAQPage':
                                self.check_faq(page, node)

    def check_faq(self, page, node):
        visible = FAQText(page.path.read_text(encoding='utf-8'))
        body = normalize(''.join(visible.parts))
        self.assertTrue(node['mainEntity'])
        for question in node['mainEntity']:
            self.assertEqual(question['@type'], 'Question')
            answer = question['acceptedAnswer']
            self.assertEqual(answer['@type'], 'Answer')
            pair = normalize(question['name'] + ' ' + answer['text'])
            self.assertIn(pair, body, 'FAQ question and answer must be visible together')
