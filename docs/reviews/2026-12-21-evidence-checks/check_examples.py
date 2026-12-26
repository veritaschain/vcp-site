"""Recompute two statement digests and the Cryptric worked example offline."""

import argparse
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path

SEAL = "draft-jones-september29-frozen-artifact-seal-00.txt"
RECEIPTS = "draft-jones-detached-ml-dsa-87-migration-receipts-01"
BILL = "draft-jones-cryptric-01.txt"
PINS = {
    SEAL: "a477162b8429bfa811ad4a020a952e648ff7bc5f55cfb1979e5c6eee14d001b3",
    RECEIPTS + ".txt": "6bce9d4347cc35ffb4454e3c9cdb67af093b0d5c142311545ad7c60432e3811e",
    RECEIPTS + ".xml": "9b4c222074575637b8cad77777820888d0e55fd466a8d5c25a808c9726993f5b",
    BILL: "f3dc9a6157d633d133fb7858b1b9a852400a563ca57422c279d8c2e84d3df9e5",
}


def read_pinned(folder, name):
    data = (folder / name).read_bytes()
    if hashlib.sha256(data).hexdigest() != PINS[name]:
        raise ValueError(f"Unexpected archive bytes for {name}")
    return data.decode("utf-8")


def extract(pattern, text):
    match = re.search(pattern, text)
    if not match:
        raise ValueError(f"Missing published input for {pattern}")
    return match.groups()


def encode(fields):
    """Canon_v1 for these string maps only. Each length counts UTF-8 bytes."""
    pairs = sorted((k.encode("utf-8"), v.encode("utf-8")) for k, v in fields.items())
    return b"".join(len(s).to_bytes(4, "big") + s for pair in pairs for s in pair)


def compare(fields, expected):
    size, digest = expected
    data = encode(fields)
    observed = hashlib.sha256(data).hexdigest()
    if len(data) != int(size.replace(",", "")) or observed != digest:
        raise ValueError(f"Statement differs: {len(data)} bytes, SHA-256 {observed}")
    return {"fields": len(fields), "bytes": len(data), "sha256": observed,
            "length_and_digest": "MATCH"}


def seal_fields(text):
    # Reconstruct from the abstract and section 2. Counts use bare decimals.
    name, size, entries = extract(r"artifact is (\S+)\s+\(([\d,]+) bytes, (\d+) entries", text)
    matched, checked = extract(r"artifact bytes: (\d+)/(\d+) MATCH", text)
    packet, synthetic = extract(r"packet_type=([^,]+), synthetic=(\w+)", text)
    return {
        "artifact_name": name,
        "artifact_bytes": size.replace(",", ""),
        "artifact_sha256": extract(r"Artifact SHA-256:\s+([a-f0-9]{64})", text)[0],
        "entry_count": entries,
        "fingerprints_checked": checked,
        "fingerprints_match": matched,
        "manifest_sha256": extract(r"manifest SHA-256\s+([a-f0-9]{64})", text)[0],
        "packet_type": packet,
        "synthetic": synthetic,
    }


def receipt_fields(xml):
    # The XML preserves the two wrapped profile strings without page breaks.
    root = ET.fromstring(xml)
    items = root.findall(".//section[name='Complete d_fields Map']/dl/*")
    if len(items) != 60:
        raise ValueError("Expected 30 Appendix C entries")
    fields = {}
    for term, definition in zip(items[::2], items[1::2]):
        key, value = term.findtext("tt"), definition.findtext("tt")
        if (term.tag, definition.tag) != ("dt", "dd") or not key or value is None:
            raise ValueError("Malformed Appendix C entry")
        if key in fields:
            raise ValueError("Duplicate field")
        fields[key] = value
    return fields


def billing(text):
    # One eligible delivery. Section 6 uses whole CCUs in both examples.
    handoff, rate, signing, base, tree, extended = map(int, extract(
        r"At (\d+) cents per handoff and (\d+) cents per CCU, one delivery and a "
        r"(\d+)-cycle root signature yield (\d+) cents\. Adding an authorized "
        r"(\d+)-cycle provider tree operation yields (\d+) cents", " ".join(text.split())))
    cycles = 1_000_000  # Section 3, reference core cycles per CCU.
    if signing % cycles or tree % cycles:
        raise ValueError("This calculation covers whole units only")
    subtotal = handoff + rate * (signing // cycles)
    extra = rate * (tree // cycles)
    if (subtotal, subtotal + extra) != (base, extended):
        raise ValueError("Unexpected section 6 totals")
    return {
        "example_cents": {
            "delivery_and_root_signature": subtotal,
            "additional_provider_tree_work": extra,
            "with_provider_tree_work": subtotal + extra,
        },
        "comparison_with_section_6": "MATCH",
    }


def run(folder):
    text = {name: read_pinned(folder, name) for name in PINS}
    seal = text[SEAL]
    first = compare(seal_fields(seal), extract(
        r"Canonical statement D \((\d+) bytes, SHA-256\s+([a-f0-9]{64})", seal))
    fields = receipt_fields(text[RECEIPTS + ".xml"])
    second = compare(fields, extract(
        r"supplied D is ([\d,]+) bytes and has SHA-256\s+([a-f0-9]{64})",
        text[RECEIPTS + ".txt"]))
    second["recorded_fields"] = {k: fields[k] for k in (
        "acceptance", "cmail_acceptance", "cmail_delivery", "cmail_transport",
        "legacy_verdict", "predecessor_live_d_sha256", "predecessor_sha256",
        "signer_authorization")}
    return {"input_sha256": PINS, "seal_statement": first,
            "migration_statement": second, "synthetic_billing": billing(text[BILL]),
            "not_run": ["artifact comparison", "signature verification",
                        "authority assessment", "delivery or acceptance checks",
                        "billing event validation", "settlement"]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="directory with the four original IETF files")
    try:
        result = run(parser.parse_args().archive)
    except (OSError, ValueError, ET.ParseError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, sort_keys=True))
