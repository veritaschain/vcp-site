"""Keep the VSO initiative, its operator and its specifications distinct."""
from html.parser import HTMLParser
from pathlib import Path
import json
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://veritaschain.org/"
VSO = ORIGIN + "#organization"
COMPANY = ORIGIN + "#veritaschain-co-ltd"


class Links(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.destinations = set()
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.destinations.add(dict(attrs).get("href"))


def entities(html):
    for block in re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', html, re.S):
        node = json.loads(block)
        yield from node.get("@graph", [node])


class VsoIdentityTests(unittest.TestCase):
    def test_reader_paths(self):
        for lang in ("", "ja/", "zh/"):
            for directory in ("", "about/", "company/", "vso/policies/"):
                with self.subTest(page=directory + lang):
                    links = Links((ROOT / directory / lang / "index.html").read_text())
                    self.assertIn("/vso/" + lang, links.destinations)
            links = Links((ROOT / "vso" / lang / "index.html").read_text())
            for route in ("/about/", "/company/", "/what-is-vcp/", "/vap/"):
                self.assertIn(route + lang, links.destinations)

    def test_organization_and_operator(self):
        for lang in ("", "ja/", "zh/"):
            for route, subject in (("about/", VSO), ("vso/", VSO), ("company/", COMPANY)):
                with self.subTest(page=route + lang):
                    nodes = list(entities((ROOT / route / lang / "index.html").read_text()))
                    pages = [n for n in nodes if n.get("@type") in ("AboutPage", "WebPage")]
                    self.assertEqual(len(pages), 1)
                    self.assertEqual(pages[0]["publisher"]["@id"], VSO)
                    self.assertEqual(pages[0]["mainEntity"]["@id"], subject)
                    self.assertTrue(any(n.get("@id") == subject for n in nodes))

    def test_protocol_is_not_an_organization_alias(self):
        for path in ("", "ja/", "zh/", "clarification/", "vso/", "vso/ja/", "vso/zh/"):
            with self.subTest(path=path):
                items = entities((ROOT / path / "index.html").read_text())
                org = next(n for n in items if n.get("@id") == VSO)
                names = org["alternateName"]
                names = [names] if isinstance(names, str) else names
                self.assertIn("VSO", names)
                self.assertTrue({"VCP", "VAP", "VeritasChain Protocol"}.isdisjoint(names))
                self.assertEqual(org["parentOrganization"]["@id"], COMPANY)
