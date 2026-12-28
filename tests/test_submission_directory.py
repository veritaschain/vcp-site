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
        self.assertEqual((len(self.vap), len(self.vcp), len(self.vap & self.vcp)), (200, 26, 26))
        self.assertFalse({'EU', 'REG', 'PW', 'LA'} & self.vap)
        days = {f'2026-12-{d}': set() for d in (14, 15, 16, 17, 24, 25, 26, 27)}
        for row in self.rows:
            self.assertRegex(row['code'], r'^[A-Z]{2}$')
            self.assertIn(row['vcp_dates_jst'], ('', '2026-10-26'))
            dates = row['vap_dates_jst'].split('|')
            self.assertEqual(dates, sorted(set(dates)))
            for date in dates:
                self.assertIn(date, days)
                days[date].add(row['code'])
            self.assertNotRegex(' '.join(row.values()), r'@|https?://|[0-9a-f]{16}')
        # Preserve the first snapshot and count only first appearances thereafter.
        original = days['2026-12-14'] | days['2026-12-15']
        self.assertEqual((len(original), len(original & self.vcp)), (161, 25))
        self.assertFalse({'EU', 'CO', 'ZA', 'NE', 'PW', 'LA', 'MZ'} & original)
        known = original | self.vcp
        self.assertEqual(len(known), 162)
        for date, total, additions in (
            ('2026-12-16', 120, 'AI BD BH CL CM CO EG FO GU ID IN KW MS MX MY MZ OM SA TC VN ZA'),
            ('2026-12-17', 142, 'MP NE PR TW'),
            ('2026-12-24', 68, 'CF CG GQ GW KI LY MH NR TD TM VA'),
            ('2026-12-25', 62, ''),
            ('2026-12-26', 93, ''),
            ('2026-12-27', 105, 'IL TR'),
        ):
            self.assertEqual(len(days[date]), total)
            self.assertEqual(days[date] - known, set(additions.split()))
            known.update(days[date])
        self.assertEqual(known, self.vap | self.vcp)
        self.assertEqual(len(days['2026-12-25'] | days['2026-12-26']), 111)
        # The metrology report added dates only. Preserve the 20:08 JST snapshot.
        metrology = set('AG AT BR BZ EC FR GD GY IN JO JP LK RO TT UG'.split())
        self.assertTrue(metrology <= days['2026-12-26'])
        self.assertEqual(len(days['2026-12-26'] - metrology), 78)
        self.assertEqual(len((days['2026-12-26'] - metrology) | days['2026-12-25']), 102)
        # From 10:13 to 20:35 JST, 21 existing destinations gained a date only.
        evening = set('BB BH BM BW CY FJ GH JM KE LK MU MW NG NP NZ RW TZ UG ZA ZM ZW'.split())
        self.assertTrue(evening <= days['2026-12-24'])
        self.assertEqual(len(days['2026-12-24'] - evening), 47)
        self.assertTrue(evening <= original | self.vcp | days['2026-12-16'] | days['2026-12-17'])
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
            contacts = html.split('<h3 id="institutions">')[1].split('<h3 id="scope-20261228">')[0]
            for value in ('1,026', '238', '1,264', '350', '341', '1,605'):
                self.assertIn(value, contacts)
            reports = re.findall(r'/disclosures/2026-12-2[567]-vap-[a-z-]+\.md', contacts)
            self.assertEqual(len(set(reports)), 8)
            offices = contacts.split('<p id="offices-20261227">')[1]
            for value in ('74', '45', '78', '109', '104', '99', '111'):
                self.assertIn(value, offices)
            self.assertIn('2026-12-27-vap-road-and-rail.md', offices)
            self.assertIn('2026-12-27-vap-ip-records.md', offices)
            separate = contacts.split('<p id="metrology-20261226">')[1].split('</p>')[0]
            self.assertIn('2026-12-26-vap-legal-metrology.md', separate)
            for value in ('97', '44', '99', '39', '15'):
                self.assertIn(value, separate)
        ET.parse(PUBLIC / 'world.svg')

    def test_waste_enquiries_are_separate_from_country_snapshot(self):
        destinations = {'US': 19, 'JP': 14, 'CA': 7, 'AU': 4, 'IE': 2, 'JE': 1, 'MU': 1, 'NZ': 1, 'GB': 1}
        self.assertTrue(destinations.keys() <= self.vap)
        for lang in ('', 'ja/', 'zh/'):
            with self.subTest(lang=lang):
                html = (PUBLIC / lang / 'index.html').read_text(encoding='utf-8')
                self.assertIn('download="VSO-submissions-2026-12-27.csv"', html)
                self.assertIn('href="#waste-20261228"', html)
                self.assertEqual(html.count('id="waste-20261228"'), 1)
                section = html.split('<section id="waste-20261228" aria-labelledby="waste-title">')[1].split('</section>')[0]
                self.assertNotRegex(section, r'<details| hidden|mailto:|[A-Za-z0-9._-]+@')
                self.assertRegex(section, r'<h2 id="waste-title">[^<]*?(?<!\d)121(?!\d)')
                intro = section.split('<p>')[1].split('</p>')[0]
                numbers = re.findall(r'\d+', intro)
                self.assertEqual([n for n in numbers if n in ('41', '50', '91', '30')], ['41', '50', '91', '30'])
                headings = re.findall(r'<h3>([^<]+)</h3>', section)
                self.assertEqual(len(headings), 2)
                self.assertIn('50', re.findall(r'\d+', headings[0]))
                self.assertIn('30', re.findall(r'\d+', headings[1]))
                rounds = [[int(v) for v in re.findall(r'<li><strong>([0-9]+)', group)]
                          for group in re.findall(r'<ul>(.*?)</ul>', section, re.S)]
                self.assertEqual(rounds, [[21, 19, 10], [15, 10, 5]])
                self.assertEqual(sum(rounds[0]), sum(destinations.values()))
                self.assertEqual(41 + sum(rounds[0]), 91)
                self.assertEqual(sum(rounds[1]), 30)
                self.assertEqual(91 + sum(rounds[1]), 121)
                countries = section.split('<p class="note">')[1].split('</p>')[0].split(' · ')
                self.assertEqual([int(v.split()[-1]) for v in countries], list(destinations.values()))
                self.assertIn(f'href="/{lang}#waste-review"', section)
                self.assertIn('283cd4712db75382d6c3579852cdb442f7dfdaff/disclosures/2026-12-27-vap-waste-tracking.md', section)
                self.assertIn('1,605', html.split('<section id="method"')[1])

    def test_december_28_enquiry_records(self):
        pin = 'https://github.com/veritaschain/vap-spec/blob/283cd4712db75382d6c3579852cdb442f7dfdaff/disclosures/'
        records = ('27-vap-manifest-return', '27-vap-lender-registers', '28-vap-product-recovery',
                   '28-vap-water-records', '28-vap-agricultural-labels', '26-vap-food-safety', '27-vap-ip-records')
        for lang in ('', 'ja/', 'zh/'):
            with self.subTest(lang=lang):
                html = (PUBLIC / lang / 'index.html').read_text(encoding='utf-8')
                self.assertEqual(html.count('id="scope-20261228"'), 1)
                section = html.split('<h3 id="scope-20261228">')[1].split('<div class="sources">')[0]
                anchor = '#日本語' if lang == 'ja/' else '#enquiry-results'
                for record in records:
                    self.assertIn(f'href="{pin}2026-12-{record}.md{anchor}"', section)
                self.assertIn(f'href="/vso/announcements/2026-12-28-evidence-scope/{lang}#enquiries"', section)
                latest = 'https://github.com/veritaschain/vap-spec/blob/3dfe54cf6f6c1f1834b79b7c0ea59d2df3e2cd46/disclosures/'
                ip_anchor = '#翻訳文の引用に関する照会の続報' if lang == 'ja/' else '#follow-up-on-the-translated-passage'
                self.assertIn(f'href="{latest}2026-12-27-vap-ip-records.md{ip_anchor}"', section)
                self.assertIn(f'href="{latest}2026-12-28-vap-dental-optical-registers.md{anchor}"', section)
                # Review visible figures by channel, excluding dates and hashes in URLs.
                forms, emails, followups, patent, dental = re.findall(r'<p>(.*?)</p>', section, re.S)[:5]
                self.assertIn('19時04分' if lang == 'ja/' else '19:04', followups)
                self.assertIn('19時13分' if lang == 'ja/' else '19:13', patent)
                self.assertIn('19時14分36秒' if lang == 'ja/' else '19:14:36', dental)
                for paragraph, figures in ((forms, ('19', '21')), (emails, ('36', '37', '33')),
                                           (followups, ('84', '89', '109', '118', '117')),
                                           (patent, ('109', '119', '118')), (dental, ('10', '48', '41'))):
                    values = re.findall(r'\d+', re.sub(r'<[^>]*>', '', paragraph))
                    for figure in figures:
                        self.assertIn(figure, values)

    def test_december_29_submissions_and_earlier_replies(self):
        pin = 'https://github.com/veritaschain/vap-spec/blob/376723d84ca29f63fcbcaa233db92ac069a66a26/disclosures/'
        for lang in ('', 'ja/', 'zh/'):
            with self.subTest(lang=lang):
                html = (PUBLIC / lang / 'index.html').read_text(encoding='utf-8')
                self.assertIn('href="#scope-20261229"', html)
                self.assertEqual(html.count('id="scope-20261229"'), 1)
                section = html.split('<h3 id="scope-20261229">')[1].split('<div class="sources">')[0]
                self.assertIn(f'href="/vso/announcements/2026-12-29-agent-authority/{lang}"', section)
                self.assertEqual(section.count(pin), 11)
                batch, previous, mail, housing, guidance = re.findall(r'<p>(.*?)</p>', section, re.S)[:5]
                for part, reports, figures in (
                    (batch, ('29-vap-contractor-scores', '29-vap-register-relationships'), ('15', '2', '22', '8')),
                    (previous, ('29-vap-register-relationships',), ('9',)),
                    (mail, ('28-vap-therapy-registers', '28-vap-register-searches', '28-vap-project-credentials'), ('55', '66', '75')),
                    (housing, ('28-vap-property-credentials', '28-vap-branch-records'), ('12', '11', '10')),
                    (guidance, ('24-vap-accountancy-charities', '28-vap-agricultural-labels', '27-vap-ip-records'), ('33', '35')),
                ):
                    for report in reports:
                        self.assertIn(f'href="{pin}2026-12-{report}.md#', part)
                    numbers = re.findall(r'\d+', re.sub(r'<[^>]*>', '', part))
                    for number in figures:
                        self.assertIn(number, numbers)
                self.assertIn('1時00分55秒' if lang == 'ja/' else '01:00:55', batch)
                self.assertIn('1時24分30秒' if lang == 'ja/' else '01:24:30', batch)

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
