# Scoped external fixture review: Ed25519 and ML-DSA-87

**Review date:** 4 December 2026 · **Reviewer:** Tokachi Kamimura, VSO

This record reports VSO's review of an externally supplied synthetic fixture for
[`draft-jones-scitt-pqc-migration-01`](https://www.ietf.org/archive/id/draft-jones-scitt-pqc-migration-01.txt),
§§2 and 4. The subject is that specific fixture, not VAP/VCP, a VSO product, or a
production deployment. The Internet-Draft is work in progress; this review does
not establish IETF adoption or endorsement.

[日本語のお知らせ](https://veritaschain.org/vso/announcements/2026-12-04-pqc-frozen-fixture-review/ja/)
· [English notice](https://veritaschain.org/vso/announcements/2026-12-04-pqc-frozen-fixture-review/)
· [中文公告](https://veritaschain.org/vso/announcements/2026-12-04-pqc-frozen-fixture-review/zh/)

## Evidence and results

The original [verification-results.json](verification-results.json) is retained
byte for byte, including its commands, return codes, hashes and scope. Its
recorded execution time is **2026-12-04 09:20:27 UTC / 18:20:27 JST**.

| Check | Ed25519 | ML-DSA-87 |
| --- | --- | --- |
| Reconstructed signing input | MATCH; 132 bytes | MATCH; 133 bytes |
| Supplied frozen signature | PASS; 64 bytes | PASS; 4,627 bytes |
| Complete tagged COSE envelope | MATCH; 188 bytes | MATCH; 4,753 bytes |
| One-bit change to signed payload | REJECTED; offset 131 | REJECTED; offset 132 |

All **8 entries** in the supplied `SHA256SUMS` matched. Both envelopes carry
tag 18 and four array elements, with an empty unprotected map, the expected
protected header, the same 113-byte payload, and the supplied standalone
signature. The original record reports minimal definite lengths and no trailing
bytes; complete byte-for-byte reconstruction also matched. Negative controls
changed `0x7d` to `0x7c` in the final signed payload byte (zero-based offsets above).

**Environment:** OpenSSL 4.0.3, 29 September 2026, library 4.0.3, default provider.
ML-DSA-87 used pure message encoding and an empty context. The draft reports a
producer run using OpenSSL 3.5.9. These are runs within the **OpenSSL implementation
family**, not cross-library interoperability.

## Keep the review layers separate

1. **Reporting-text review:** concerns preserving successful checks when a
   recipient policy withholds acceptance. The public draft's Appendix A records
   that contribution; it does not acknowledge cryptographic conformance testing.
2. **Signing-input reconstruction:** the reviewer reconstructed inputs and saved
   outputs before comparing, but had already seen the published expected values.
   This is not a blind reconstruction. The original JSON records the earlier
   saved-manifest digest and unchanged outputs; those historical files are not
   replaced by the publication recheck.
3. **Frozen-signature verification:** the supplied signatures were checked against
   reconstructed inputs and supplied public test keys, using OpenSSL directly.
   No new signatures were generated and the producer's `check.py` was not run.
4. **Envelope comparison and negative controls:** exact byte agreement and the
   specified one-bit mutation were assessed separately from signature validity.

VSO performed the review of the external fixture. This is **not an external
party's validation or certification of VSO, VAP/VCP, or VSO's implementations**.
It does not change the separate status of independent reproduction of VSO's
research implementations. No email endorsement or partnership is claimed.

## Publication recheck and reproducibility

[publication-recheck.json](publication-recheck.json) records a separate,
tool-assisted pre-publication run on 4 December 2026. It repeats the scoped checks
with [check_fixture.py](check_fixture.py) and obtains the same results. It does
not replace the original execution record and is not an additional independent
review. The publication checker was written with the expected results available.

The public draft defines all bytes needed to reconstruct the key-independent
inputs. With Python 3 and these files in one directory:

```sh
python3 -I check_fixture.py > encoding-recheck.json
```

The frozen public keys, signatures and envelopes were supplied in a reviewer ZIP.
**That ZIP is not redistributed here, and this record does not provide a public
download location for it.** To rerun the signature checks, obtain that exact
bundle from its producer through an authorized channel. Do not substitute a
newly generated ML-DSA signature: its envelope digest can differ.

```sh
python3 -I check_fixture.py \
  --bundle /path/to/Outerprise-PQ-Review.zip \
  --openssl /path/to/openssl \
  > frozen-fixture-recheck.json
```

The script checks the received archive digest and all eight manifest entries,
reconstructs both inputs and envelopes, invokes OpenSSL for positive and mutation
checks, and exits nonzero on disagreement. It reads only the known fixture
members, never executes the bundled code, and does not use the older XML file in
the ZIP as its rules. It is a checker for this one fixture, not a general-purpose
COSE parser, JCS implementation or conformance suite.

## Artifact identity

| Artifact | SHA-256 |
| --- | --- |
| Original verification-results.json | `4f596d2cdfbf6b7028e13be5d164dc679b89ed7557a5b56797e1c277b3bdf9df` |
| Received reviewer ZIP | `85ec4f67c935db28dcf73f31610e3fb1c35d755f0510f234cd3de99873a2871c` |
| Official revision -01 text retrieved for this publication | `d9410c82419281ae98a9d0ea3ec56e5835e2bfd9a507fd02b20c8d124b898643` |
| Ed25519 signing input | `7724acc7cde3b83b2217465a33d4b34805215ebc85b24426d44ba65a615ea031` |
| ML-DSA-87 signing input | `b530337af1150c63882df6b15b6535a95406bec900f9c01750fce958f3196409` |
| Complete Ed25519 tagged envelope | `5c5b2da0a95ee190415a1f9ea34b5ce2e086b368d4eaa5f31bf39acbe2ff2ed9` |
| Complete ML-DSA-87 tagged envelope | `ee07e15f98fac394fd87676393ff971b2acf9a1ded0fd29c3dfc7df0177b25d5` |

[SHA256SUMS](SHA256SUMS) covers the four companion files distributed with this
record. A matching hash establishes byte agreement with the named artifact,
not the authority or truth of the artifact's assertions.

## Explicit exclusions

- Cross-library interoperability or general implementation conformance.
- Signer identity, institutional/role authority, trust-anchor approval or revocation.
- SCITT receipt validation, trusted time, transparency service operation or witnesses.
- Production readiness, comprehensive security, physical-copy authenticity,
  confidentiality, or long-term preservation/renewal.
- Certification, regulatory approval, IETF endorsement, or validation of VSO systems.

The private correspondence is not published or quoted. The producer's reviewer
archive and earlier XML are not republished. Public references identify the
reviewed work; they are not testimonials.
