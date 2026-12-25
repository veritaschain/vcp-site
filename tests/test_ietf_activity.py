import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))

import build_ietf_activity as b  # noqa: E402


class IetfActivityRecordTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(b.SRC.read_text(encoding='utf-8'))

    def test_data_is_valid_and_pages_are_current(self):
        b.validate(self.data)
        for lang in ('en', 'ja'):
            b.write(b.T[lang]['url'], b.page(lang, self.data), check=True)

    def test_records_are_in_date_order_and_the_scope_is_unchanged(self):
        dates = [r['date_utc'] for r in self.data['records']]
        self.assertEqual(dates, sorted(dates))
        self.assertEqual(self.data['scope']['sender'], 'kamimura@veritaschain.org')
        self.assertEqual(self.data['scope']['list'], 'scitt@ietf.org')

    def test_a_message_from_another_address_is_marked_and_explained(self):
        other = [r for r in self.data['records'] if r.get('sender') == b.OTHER_ADDRESS]
        self.assertEqual([r['archive_id'] for r in other], ['75V4RL2fr-CNEvJA-A7OMcD272w'])
        en = b.page('en', self.data)
        self.assertIn('Sent from another address', en)
        self.assertIn('One of the %d was sent by the same author from another address' % len(self.data['records']), en)
        self.assertIn('別のアドレスから送信', b.page('ja', self.data))
        # The other address itself is not written into the record or the pages.
        self.assertNotIn('@gmail.com', b.SRC.read_text(encoding='utf-8'))
        self.assertNotIn('@gmail.com', en)
        data = copy.deepcopy(self.data)
        marked = next(r for r in data['records'] if r.get('sender') == b.OTHER_ADDRESS)
        marked['notes'] = []
        with self.assertRaises(SystemExit):
            b.validate(data)
        data = copy.deepcopy(self.data)
        data['records'][0]['sender'] = 'kamimura@veritaschain.org'
        with self.assertRaises(SystemExit):
            b.validate(data)

    def test_archived_dates_are_read_as_utc_whatever_the_local_zone(self):
        self.assertEqual(b.archived_date_utc('Wed, 16 Dec 2026 12:14:01 -0000'), '2026-12-16T12:14:01Z')
        self.assertEqual(b.archived_date_utc('Wed, 16 Dec 2026 09:55:41 -0500'), '2026-12-16T14:55:41Z')
        self.assertEqual(b.archived_date_utc('Fri, 25 Dec 2026 17:16:11 +0900'), '2026-12-25T08:16:11Z')

    def test_threads_started_by_the_author_need_a_disposition(self):
        data = copy.deepcopy(self.data)
        started = next(r for r in data['records'] if r['context'] == 'started-by-author')
        del started['disposition']
        with self.assertRaises(SystemExit):
            b.validate(data)

    def test_unknown_or_unused_notes_fail(self):
        data = copy.deepcopy(self.data)
        data['records'][0]['notes'].append('no-such-note')
        with self.assertRaises(SystemExit):
            b.validate(data)
        data = copy.deepcopy(self.data)
        data['notes']['unused-note'] = {'en': 'x', 'ja': 'x', 'links': []}
        with self.assertRaises(SystemExit):
            b.validate(data)

    def test_url_must_match_archive_id(self):
        data = copy.deepcopy(self.data)
        data['records'][0]['url'] = 'https://mailarchive.ietf.org/arch/msg/scitt/other/'
        with self.assertRaises(SystemExit):
            b.validate(data)

    def test_pages_carry_the_standing_statements(self):
        en = b.page('en', self.data)
        self.assertIn('none has IETF standing', en)
        self.assertIn('Replies from other participants are not endorsement', en)
        self.assertIn('no Evidence Pack has been accepted in any proceeding', en)
        ja = b.page('ja', self.data)
        self.assertIn('賛同を意味しません', ja)


if __name__ == '__main__':
    unittest.main()
