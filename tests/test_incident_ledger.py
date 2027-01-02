"""Issued incident ledger snapshots and labels shown on the live website."""
import copy
import hashlib
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from build_incidents import LEDGER_13, RELEASE_13, record_badges, validate_registrations
from incident_evidence import validate_evidence_metadata


class LedgerRegistrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ledger = json.loads(LEDGER_13.read_text(encoding='utf-8'))
        data = json.loads((ROOT / 'incidents/incidents.json').read_text(encoding='utf-8'))
        cls.site = {'as_of': data['as_of'], 'records': [
            {k: r[k] for k in ('id', 'registry_status', 'verified', 'registration', 'publication_verdict') if k in r}
            for r in data['records']
        ]}
        cls.ids = {r['id'] for r in cls.ledger['records']}

    def test_addendum_has_five_stable_ids_and_intact_source_bindings(self):
        self.assertEqual(self.ids, {'V1224VIRGINIA', 'V1224SARASWAT', 'V1218PAYFIN',
                                    'V1215PLAUD', 'V0101PROJECTDISCOVERY'})
        self.assertEqual(self.ledger['issued_on'], '2027-01-02')
        self.assertEqual(self.ledger['decision']['maintainer'], 'VeritasChain Standards Organization (VSO)')
        records = self.ledger['records']
        validate_evidence_metadata({'as_of': self.ledger['issued_on'], 'records': records})
        self.assertEqual(sum(len(r['claims']) for r in records), 31)
        self.assertEqual(sum(len(r['sources']) for r in records), 16)
        for r in records:
            self.assertEqual(r['publication_verdict'], 'PUBLISH WITH CORRECTIONS')
            for language in ('en', 'ja'):
                for k in ('source_review_scope', 'caveats'):
                    self.assertTrue(r[k][language].strip())
        # Pin the published edition while allowing later follow-ups on the website.
        self.assertEqual(hashlib.sha256(LEDGER_13.read_bytes()).hexdigest(), 'e045aae70a5a22d46ecd0e34d2133d21c1cf6508b5880c32e5ef05fc1e548b0c')

    def test_v13_references_in_both_languages(self):
        validate_registrations(self.site, self.ledger)
        for r in self.site['records']:
            for lang, label in [('ja', '登録済み · 台帳v1.3'), ('en', 'Registered · Ledger v1.3')]:
                badges = record_badges(lang, r)
                self.assertEqual(label in badges, r['id'] in self.ids)
                self.assertEqual(RELEASE_13 in badges, r['id'] in self.ids)

    def test_wrong_or_missing_reference_rejected(self):
        for change in ({'reference': 'https://example.org/'}, {'date': '2027-01-01'}, {}):
            site = copy.deepcopy(self.site)
            record = next(r for r in site['records'] if r['id'] in self.ids)
            if change:
                record['registration'].update(change)
            else:
                del record['registration']
            with self.assertRaisesRegex(ValueError, 'registration'):
                validate_registrations(site, self.ledger)

    def test_ledger_omission_or_extra_registration_rejected(self):
        site = copy.deepcopy(self.site)
        record = next(r for r in site['records'] if r['id'] in self.ids)
        site['records'].remove(record)
        with self.assertRaisesRegex(ValueError, 'registration IDs'):
            validate_registrations(site, self.ledger)
        site['records'].extend([record, dict(record, id='NOTINLEDGER')])
        with self.assertRaisesRegex(ValueError, 'registration IDs'):
            validate_registrations(site, self.ledger)

    def test_unapproved_or_mismatched_decision_rejected(self):
        for change in ({'action': 'proposed'}, {'record_ids': []}, {'date': '2027-01-01'}):
            ledger = copy.deepcopy(self.ledger)
            ledger['decision'].update(change)
            with self.assertRaisesRegex(ValueError, 'registration decision'):
                validate_registrations(self.site, ledger)

    def test_draft_or_incomplete_scope_rejected(self):
        draft = copy.deepcopy(self.ledger)
        draft['edition_type'] = 'draft'
        with self.assertRaisesRegex(ValueError, 'registration decision'):
            validate_registrations(self.site, draft)
        for field in ('source_review_scope', 'caveats'):
            ledger = copy.deepcopy(self.ledger)
            ledger['records'][0][field]['ja'] = ''
            with self.assertRaisesRegex(ValueError, field):
                validate_registrations(self.site, ledger)
