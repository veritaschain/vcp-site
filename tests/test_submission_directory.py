"""Checks on the public, country-level outreach snapshot."""
import csv
from pathlib import Path
import re
import subprocess
import sys
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / 'standardization/submissions'


class SubmissionDirectory(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (PUBLIC / 'countries.csv').open(encoding='utf-8', newline='') as source:
            cls.rows = list(csv.DictReader(source))
        cls.vap = {r['code'] for r in cls.rows if r['vap_dates_jst']}
        cls.vcp = {r['code'] for r in cls.rows if r['vcp_dates_jst']}

    def test_public_scope(self):
        self.assertEqual(list(self.rows[0]), ['code', 'region', 'en', 'ja', 'zh', 'vap_dates_jst', 'vcp_dates_jst'])
        self.assertEqual(len(self.rows), len(self.vap | self.vcp))
        self.assertEqual((len(self.vap), len(self.vcp), len(self.vap & self.vcp)), (161, 26, 25))
        self.assertFalse({'EU', 'CO', 'ZA', 'NE', 'PW', 'LA', 'MZ'} & self.vap)
        for row in self.rows:
            self.assertRegex(row['code'], r'^[A-Z]{2}$')
            self.assertIn(row['vcp_dates_jst'], ('', '2026-10-26'))
            self.assertIn(row['vap_dates_jst'], ('', '2026-12-14', '2026-12-15', '2026-12-14|2026-12-15'))
            self.assertNotRegex(' '.join(row.values()), r'@|https?://|[0-9a-f]{16}')
        archive = (ROOT / 'standardization/index.html').read_text(encoding='utf-8')
        codes = re.findall(r'data-outreach-date="2026-10-26" data-country="([A-Z]{2})"', archive)
        self.assertCountEqual(self.vcp, codes)

    def test_static_lists(self):
        for lang in ('', 'ja/', 'zh/'):
            html = (PUBLIC / lang / 'index.html').read_text(encoding='utf-8')
            entries = re.findall(r'<li data-code="([A-Z]{2})" data-record="(\w+)"', html)
            self.assertCountEqual([code for code, _ in entries], self.vap | self.vcp)
            self.assertEqual({code for code, group in entries if group in ('vap', 'both')}, self.vap)
            self.assertEqual({code for code, group in entries if group in ('vcp', 'both')}, self.vcp)
            self.assertNotRegex(html, r'mail\.google\.com|/Users/|mailto:|outreach\.json')
            for page in ('', 'standardization/', 'vap/', 'what-is-vcp/'):
                source = (ROOT / page / lang / 'index.html').read_text(encoding='utf-8')
                self.assertIn(f'href="/standardization/submissions/{lang}"', source)
        ET.parse(PUBLIC / 'world.svg')

    def test_reproducible_build(self):
        # Generate in memory in a fresh process so the website stays read-only.
        program = """
import build_submissions as build
from unittest.mock import patch
from pathlib import Path

def compare(path, content, **kwargs):
    if path.read_text(encoding='utf-8') != content:
        raise RuntimeError(f'Stale page or map: {path}')

with patch.object(Path, 'write_text', compare), patch.object(Path, 'mkdir'):
    build.main()
"""
        subprocess.run([sys.executable, '-c', program], cwd=ROOT / 'scripts', check=True)


if __name__ == '__main__':
    unittest.main()
