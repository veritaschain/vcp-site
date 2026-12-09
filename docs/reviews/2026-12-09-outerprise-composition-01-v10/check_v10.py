#!/usr/bin/env python3
"""Replay the V4 baseline and V10 scope control in Outerprise composition -01."""

import hashlib
import json
from typing import NamedTuple


class Binding(NamedTuple):
    recipient: str
    relationship_scope: str
    handoff_id: str
    digest_algorithm: str
    package_digest: str


# Section 6 gives S in hexadecimal and defines the initiating tuple in this order.
S = "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
ORIGINAL = Binding("recipient-01", "fiscal-sponsorship", "SLOT-01", "sha-256", S)


def finding(equal):
    return "MATCH" if equal else "MISMATCH"


def compare(returned, expected_binding, expected_differences):
    differences = [
        field for field, value in ORIGINAL._asdict().items()
        if getattr(returned, field) != value
    ]
    pair_matches = (
        returned.handoff_id == ORIGINAL.handoff_id
        and returned.package_digest == ORIGINAL.package_digest
    )
    observed = {
        "package_digest": finding(returned.package_digest == ORIGINAL.package_digest),
        "full_return_binding": finding(returned == ORIGINAL),
        "handoff_id_and_digest_only_accepts": pair_matches,
        "differing_fields": differences,
    }
    expected = {
        "package_digest": "MATCH",
        "full_return_binding": expected_binding,
        "handoff_id_and_digest_only_accepts": True,
        "differing_fields": expected_differences,
    }
    return {
        "return": returned._asdict(),
        "expected": expected,
        "observed": observed,
        "passed": observed == expected,
    }


def main():
    # Recompute S from V1 so the returns can be compared to the printed digest.
    octets = "61 62 63"
    digest = hashlib.sha256(bytes.fromhex(octets)).hexdigest()
    v4 = Binding("recipient-01", "fiscal-sponsorship", "SLOT-01", "sha-256", digest)
    v10 = v4._replace(relationship_scope="document-sealing")
    cases = {
        "V4": compare(v4, "MATCH", []),
        "V10": compare(v10, "MISMATCH", ["relationship_scope"]),
    }
    passed = digest == S and all(case["passed"] for case in cases.values())
    report = {
        "draft": "draft-jones-outerprise-composition-01",
        "section": 6,
        "v1_input_hex": octets,
        "computed_sha256": digest,
        "initiating_record": ORIGINAL._asdict(),
        "cases": cases,
        "passed": passed,
    }
    print(json.dumps(report, indent=2))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
