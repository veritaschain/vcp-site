"""Run from this directory with python3 test_examples.py ARCHIVE_DIRECTORY."""

import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

import check_examples as review


class Examples(unittest.TestCase):
    folder = None

    @classmethod
    def setUpClass(cls):
        if cls.folder is None:
            raise unittest.SkipTest("Provide the pinned input directory via test_examples.py")
        cls.xml = review.read_pinned(cls.folder, review.RECEIPTS + ".xml")
        cls.seal = review.read_pinned(cls.folder, review.SEAL)
        cls.bill = review.read_pinned(cls.folder, review.BILL)
        saved = Path(__file__).with_name("verification-results.json")
        cls.expected = json.loads(saved.read_text(encoding="utf-8"))

    def test_recorded_results(self):
        self.assertEqual(review.run(self.folder), self.expected)

    def test_pinned_input_before_parsing(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / review.SEAL).write_bytes(self.seal.encode() + b"\n")
            with self.assertRaisesRegex(ValueError, "Unexpected archive bytes"):
                review.read_pinned(folder, review.SEAL)

    def test_lengths_count_octets_and_keys_are_sorted(self):
        self.assertEqual(review.encode({"é": "x", "a": "月"}), bytes.fromhex(
            "00000001 61 00000003 e69c88 00000002 c3a9 00000001 78"))

    def test_reordering_does_not_change_the_statement(self):
        fields = review.receipt_fields(self.xml)
        self.assertEqual(review.encode(fields), review.encode(dict(reversed(list(fields.items())))))

    def test_distinct_predecessor_fields(self):
        fields = review.receipt_fields(self.xml)
        self.assertEqual(fields["predecessor_sha256"], "null")
        self.assertRegex(fields["predecessor_live_d_sha256"], r"^[0-9a-f]{64}$")
        fields["predecessor_sha256"] = fields["predecessor_live_d_sha256"]
        expected = self.expected["migration_statement"]
        with self.assertRaisesRegex(ValueError, "Statement differs"):
            review.compare(fields, (str(expected["bytes"]), expected["sha256"]))

    def test_different_decision_same_length(self):
        fields = review.receipt_fields(self.xml)
        self.assertEqual((fields["cmail_acceptance"], fields["acceptance"]),
                         ("NOT_RUN", "WITHHELD"))
        fields["acceptance"] = "ACCEPTED"
        expected = self.expected["migration_statement"]
        self.assertEqual(len(review.encode(fields)), expected["bytes"])
        with self.assertRaisesRegex(ValueError, "Statement differs"):
            review.compare(fields, (str(expected["bytes"]), expected["sha256"]))

    def test_changed_seal_field(self):
        fields = review.seal_fields(self.seal)
        fields["entry_count"] = "21"
        self.assertNotEqual(hashlib.sha256(review.encode(fields)).hexdigest(),
                            self.expected["seal_statement"]["sha256"])

    def test_duplicate_field_rejected(self):
        xml = self.xml.replace("<tt>cmail_acceptance</tt>", "<tt>acceptance</tt>", 1)
        with self.assertRaisesRegex(ValueError, "Duplicate field"):
            review.receipt_fields(xml)

    def test_synthetic_amounts(self):
        values = review.billing(self.bill)["example_cents"]
        self.assertEqual(values["delivery_and_root_signature"], 150)
        self.assertEqual(values["additional_provider_tree_work"], 25)
        self.assertEqual(values["with_provider_tree_work"], 175)

    def test_inconsistent_example_total(self):
        changed = self.bill.replace("yields 175 cents", "yields 174 cents")
        with self.assertRaisesRegex(ValueError, "Unexpected section 6 totals"):
            review.billing(changed)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    Examples.folder = Path(sys.argv.pop())
    unittest.main(verbosity=2)
