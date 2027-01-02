#!/usr/bin/env python3
"""Rebuild only the public signing inputs in draft-jones-cmail-evidence-crosswalk-01, §9."""

import argparse
from hashlib import sha256
from pathlib import Path

# H(K) is an input from §9. No key or private material is used here.
KEY_DIGEST = bytes.fromhex(
    "3e2844a93af4ddd475bbea2d712bcf2e3c66741e4347c08472dc463a0ebd196a"
)
PAYLOAD_HASH = "65fe26fc4cd383f2fc93b4aa1167a6fa5b86a3c11d942c0b559924d48d90a4f7"
SIGNING_INPUT_HASH = "228e3123ffaf6cdac1732a8371ee6ed0be9919ec7f9268cd70ff47242895b63a"
ARCHIVE_HASH = "9be60b85b960050e05af7cc11411175fcdbea26aa85a88b8c792a809bf6c1166"


def byte_string(data):
    """CBOR byte strings in this example have lengths below 256."""
    n = len(data)
    if n < 24:
        return bytes([0x40 + n]) + data
    if n < 256:
        return bytes([0x58, n]) + data
    raise ValueError("Unexpected length for this example")


def build_inputs():
    # Fixed CBOR headers encode the twelve-element array and its short text IDs.
    payload = b"".join((
        b"\x8c\x63cm1\x62T1\x62R1\x61A",
        byte_string(sha256(b"request-A").digest()),
        byte_string(sha256(b"abc").digest()),
        b"\x70draft-example-00\x62E1\xf6",
        b"\x1a" + (1_800_000_000).to_bytes(4, "big"),
        b"\x00\xf6",
    ))
    # B encodes {1: -50, 4: H(K)}. T wraps B and P as byte strings, with empty AAD.
    protected = bytes.fromhex("a2 01 38 31 04") + byte_string(KEY_DIGEST)
    signing_input = (
        b"\x84\x6aSignature1" + byte_string(protected)
        + byte_string(b"") + byte_string(payload)
    )
    return payload, protected, signing_input


def check_archive(path, payload):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != ARCHIVE_HASH:
        raise SystemExit("Archive digest differs from the pinned revision 01 text")
    block = raw.split(b"P in hex (concatenate lines):", 1)[1].split(b"H(P) in hex:", 1)[0]
    if bytes.fromhex(block.decode("ascii")) != payload:
        raise SystemExit("Reconstructed payload differs from the published bytes")
    print("Archive SHA-256 and published P bytes MATCH")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--draft", type=Path, help="Exact IETF revision 01 text file")
    args = parser.parse_args()
    payload, protected, signing_input = build_inputs()
    if len(protected) != 39:
        raise SystemExit("Unexpected length of B")
    for name, data, length, expected in (
        ("P", payload, 109, PAYLOAD_HASH),
        ("T", signing_input, 165, SIGNING_INPUT_HASH),
    ):
        digest = sha256(data).hexdigest()
        if len(data) != length or digest != expected:
            raise SystemExit(f"{name} MISMATCH ({len(data)} bytes, SHA-256 {digest})")
        print(f"{name} MATCH ({length} bytes, SHA-256 {digest})")
    if args.draft is not None:
        check_archive(args.draft, payload)
    print("Signature, envelope digest and authorization NOT RUN")


if __name__ == "__main__":
    main()
