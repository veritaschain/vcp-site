"""Keep the canonical homepage cluster separate from the English shortcut."""
import json
import re
import unittest

from scripts.seo import HOME_PATHS, HOME_URLS, NS, ORIGIN, XHTML, Page, page_path, sitemap_entries


class HomepageLocales(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sitemap = {entry.findtext(f'{{{NS}}}loc'): entry for entry in sitemap_entries()}
        cls.homes = {lang: Page(page_path(url)) for lang, url in HOME_URLS.items()}

    def test_six_canonical_editions_and_static_discovery(self):
        self.assertEqual(HOME_PATHS, {
            'en': '/', 'ja': '/ja/', 'zh-CN': '/zh/', 'ko': '/ko/', 'es': '/es/', 'fr': '/fr/'
        })
        directory = Page(page_path(ORIGIN + '/sitemap/'))
        expected = {**HOME_URLS, 'x-default': ORIGIN + '/'}
        for lang, page in self.homes.items():
            url = HOME_URLS[lang]
            with self.subTest(lang=lang):
                self.assertTrue(page.indexable)
                self.assertEqual(page.lang, lang)
                self.assertEqual(page.canonical, [url])
                self.assertEqual(page.meta['og:url'], [url])
                self.assertEqual(page.alternates, expected)
                xml = self.sitemap[url].findall(f'{{{XHTML}}}link')
                self.assertEqual(len(xml), len(expected))
                self.assertEqual({x.get('hreflang'): x.get('href') for x in xml}, expected)
                self.assertIn(HOME_PATHS[lang], directory.static_refs)

    def test_graph_uses_local_page_and_shared_publisher(self):
        locales = {'en': 'en_US', 'ja': 'ja_JP', 'zh-CN': 'zh_CN',
                   'ko': 'ko_KR', 'es': 'es_ES', 'fr': 'fr_FR'}
        for lang, page in self.homes.items():
            with self.subTest(lang=lang):
                url = HOME_URLS[lang]
                self.assertEqual(page.meta['og:locale'], [locales[lang]])
                nodes = {}
                for raw in page.json:
                    obj = json.loads(raw)
                    nodes.update({n['@type']: n for n in obj.get('@graph', [obj])})
                web = nodes['WebPage']
                self.assertEqual(web['url'], url)
                self.assertEqual(web['@id'], url + '#webpage')
                self.assertEqual(web['inLanguage'], lang)
                self.assertEqual(web['name'], page.title)
                self.assertEqual(web['description'], page.meta['description'][0])
                self.assertEqual(web['publisher']['@id'], ORIGIN + '/#organization')
                self.assertEqual(nodes['WebSite']['@id'], ORIGIN + '/#website')
                self.assertTrue(set(HOME_URLS).issubset(nodes['WebSite']['inLanguage']))
                self.assertEqual(nodes['FAQPage']['@id'], url + '#faq')
                self.assertEqual(nodes['FAQPage']['inLanguage'], lang)

    def test_waste_review_matches_the_vap_example(self):
        for lang, page in self.homes.items():
            with self.subTest(lang=lang):
                home = page.path.read_text(encoding='utf-8')
                self.assertIn('href="#waste-review"', home)
                self.assertEqual(home.count('id="waste-review"'), 1)
                article = home.split('<article id="waste-review"', 1)[1].split('</article>', 1)[0]
                self.assertIn('for="review-noon">12:00', article)
                self.assertIn('for="review-later">16:15', article)
                weights = re.findall(r'>([0-9][.,][0-9])&nbsp;t<', article)
                self.assertEqual([x.replace(',', '.') for x in weights],
                                 ['9.8', '9.8', '9.6', '7.2', '2.4'])
                local = lang in ('en', 'ja', 'zh-CN')
                suffix = HOME_PATHS[lang] if local else '/'
                self.assertIn(f'href="/standardization/submissions{suffix}#waste-20261228"', article)
                self.assertIn('2026-12-27-vap-waste-tracking.md', article)
                if local:
                    vap = page_path(ORIGIN + '/vap' + suffix).read_text(encoding='utf-8')
                    self.assertIn('<article id="waste-review"' + article + '</article>', vap)

    def test_english_shortcut_is_not_an_indexable_duplicate(self):
        alias = ORIGIN + '/en/'
        self.assertNotIn(alias, self.sitemap)
        page = Page(page_path(alias))
        self.assertFalse(page.indexable)
        self.assertEqual(page.canonical, [HOME_URLS['en']])
        self.assertTrue({'/', HOME_URLS['en']}.intersection(page.static_refs))
        self.assertRegex(page.path.read_text(), r'(?i)http-equiv=["\']refresh["\']\s+content=["\']0;\s*url=(?:https://veritaschain\.org)?/["\']')
