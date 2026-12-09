#!/usr/bin/env python3
"""Reproduce Outerprise composition -00, Section 6, and one local control."""

import hashlib
import json


# Published digest constants. The byte checks below compute their own values.
S = "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
D = "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824"


def result(case_id, expected, observed, **details):
    return {
        "id": case_id,
        "expected": expected,
        "observed": observed,
        "finding": "MATCH" if observed else "MISMATCH",
        "passed": observed == expected,
        **details,
    }


def check_hash(case_id, octets, reference, expected):
    digest = hashlib.sha256(bytes.fromhex(octets)).hexdigest()
    return result(
        case_id, expected, digest == reference,
        input_hex=octets, computed_sha256=digest, reference_sha256=reference,
    )


def handoff(identifier, digest, scope="scope-A"):
    # The draft holds the recipient and scope fixed. These labels are local.
    return {
        "recipient": "recipient-A",
        "relationship_scope": scope,
        "handoff_id": identifier,
        "digest_algorithm": "SHA-256",
        "package_digest": digest,
    }


def decision(identifier, digest):
    return {"handoff_id": identifier, "decision_digest": digest}


def check_binding(case_id, target, candidate, expected):
    fields = {
        name: "MATCH" if candidate[name] == value else "MISMATCH"
        for name, value in target.items()
    }
    return result(
        case_id, expected, candidate == target,
        target=target, candidate=candidate, field_findings=fields,
    )


def compare_pair_only(check):
    """Model a comparator that omits recipient, scope and algorithm."""
    return all(
        check["candidate"][name] == check["target"][name]
        for name in ("handoff_id", "package_digest")
    )


def main():
    hashes = [
        check_hash("V1", "61 62 63", S, True),
        check_hash("V2", "61 62 63 0a", S, False),
        check_hash("V3", "68 65 6c 6c 6f", D, True),
    ]
    original = handoff("SLOT-01", S)
    returns = [
        check_binding("V4", original, handoff("SLOT-01", S), True),
        check_binding("V5", original, handoff("SLOT-02", S), False),
        check_binding("V6", original, handoff("SLOT-01", D), False),
    ]
    # Section 6 derives the decision target from the bytes used in V3.
    target = decision("SLOT-01", hashes[2]["computed_sha256"])
    evaluations = [
        check_binding("V7", target, decision("SLOT-01", D), True),
        check_binding("V8", target, decision("SLOT-01", S), False),
        check_binding("V9", target, decision("SLOT-02", D), False),
    ]
    vectors = hashes + returns + evaluations
    changed_scope = handoff("SLOT-01", S, scope="scope-B")
    control = check_binding("SCOPE-01", original, changed_scope, False)
    pair_only = {
        check["id"]: compare_pair_only(check)
        for check in [*returns, control]
    }
    report = {
        "draft": "draft-jones-outerprise-composition-00",
        "section": 6,
        "published_vectors": vectors,
        "local_control": control,
        "handoff_id_and_digest_only": pair_only,
    }
    print(json.dumps(report, indent=2))
    expected_pairs = {"V4": True, "V5": False, "V6": False, "SCOPE-01": True}
    passed = all(check["passed"] for check in vectors) and control["passed"]
    return 0 if passed and pair_only == expected_pairs else 1


if __name__ == "__main__":
    raise SystemExit(main())
