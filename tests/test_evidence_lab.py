"""The three translations, interactive answers and printable evidence must agree."""
import csv
import html
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class EvidenceLab(unittest.TestCase):
    def test_published_scenarios(self):
        for lang in ('en', 'ja', 'zh'):
            suffix = '' if lang == 'en' else lang + '/'
            content = (ROOT / 'evidence-lab' / suffix / 'index.html').read_text(encoding='utf-8')
            self.assertIn('href="/evidence-lab/' + suffix + '"', (ROOT / suffix / 'index.html').read_text(encoding='utf-8'))
            options = re.findall(r'<button [^>]*aria-controls="answer"[^>]*>([^<]*)</button>', content)
            self.assertEqual(len(options), 3)
            for key, answer in [('A5', 2), ('A6', 0), ('A2', 1)]:
                with self.subTest(language=lang, attempt=key):
                    marker = f'<article id="{key}" data-answer="{answer}">'
                    self.assertEqual(content.count(marker), 1)
                    article = content.split(marker)[1].split('</article>')[0]
                    worksheet = f'evidence-lab/worksheets/PO9-{key}-{lang}.csv'
                    self.assertIn(f'href="/{worksheet}" download', article)
                    with (ROOT / worksheet).open(encoding='utf-8-sig', newline='') as sheet:
                        rows = list(csv.reader(sheet))
                    self.assertEqual(len(rows), 18)
                    self.assertTrue(all(len(row) == 4 for row in rows))
                    values = {row[0]: row[2] for row in rows[1:]}
                    self.assertEqual(values['scope_id'], 'PO9 / ' + key)
                    self.assertEqual(values['coverage_result'], html.unescape(options[answer]))
                    self.assertIn(values['coverage_result'], html.unescape(article))
                    self.assertIn(key, values['next_action'])
