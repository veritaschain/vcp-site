# Outerprise Public Pair Keys · Request selection and binding verdicts

VeritasChain Standards Organization (VSO) · 13 December 2026

[Section 8 of revision 01](https://www.ietf.org/archive/id/draft-jones-outerprise-public-pair-key-pqc-01.html#section-8-1)
credits **Tokachi Kamimura** for reviewing revision 00 of Vince Jones’s
Internet-Draft and clarifying how a verifier selects the expected request
and reports binding results.

## Which request did the signer answer?

Suppose a PDF has two signature slots. A signed response for slot A can pass
signature, document digest and log inclusion checks when presented at slot B.
If the verifier follows the QR to request A and compares the response with A,
it can miss the substitution entirely.

[Revision 00, Section 5](https://www.ietf.org/archive/id/draft-jones-outerprise-public-pair-key-pqc-00.html#section-5-2)
already described this test. Revision 01 makes two steps explicit.

1. **Select the target independently.** [Section 3](https://www.ietf.org/archive/id/draft-jones-outerprise-public-pair-key-pqc-01.html#section-3-5)
   directs the verifier to obtain B’s authenticated request from the workflow
   before using the QR to locate evidence. An offline verifier can use a
   request supplied in advance.
2. **Compare the signed response with B.** [Section 4](https://www.ietf.org/archive/id/draft-jones-outerprise-public-pair-key-pqc-01.html#section-4-4)
   calls for separate checks of the relationship tuple `(issuer, ns, pair)`,
   the handoff and the slot. The signed `request` field must equal the
   SHA-256 digest of B’s exact request payload. Hashing the enclosing
   envelope would cover different bytes.

## Expected outcomes in revision 01

| What the verifier has | Expected binding result | Source |
| --- | --- | --- |
| No independently authenticated target request | `NOT_ASSESSED` because the verifier lacks a basis for comparison | [§3](https://www.ietf.org/archive/id/draft-jones-outerprise-public-pair-key-pqc-01.html#section-3-5) |
| A valid return for A presented at B within the same relationship and handoff | `relationship_binding=MATCH`, `slot_binding=MISMATCH`, `request_binding=MISMATCH` | [§5](https://www.ietf.org/archive/id/draft-jones-outerprise-public-pair-key-pqc-01.html#section-5-3) |
| Identical Pair Key bytes in different namespaces | `relationship_binding=MISMATCH` with `ns` identified as the differing field | [§5](https://www.ietf.org/archive/id/draft-jones-outerprise-public-pair-key-pqc-01.html#section-5-3) |

In all three cases the verifier reports `acceptance=WITHHELD` and leaves
the target slot unclaimed. It retains each independently established result
for the signature, document digest, key authorization and log inclusion.

## Scope and sources

This review compares the published text of two Internet-Draft revisions.
The table records the draft’s expectations. We did not execute a verifier,
scan a QR code or test cryptographic proofs for this review. The earlier
[Outerprise Composition V10 reproduction](https://github.com/veritaschain/vcp-site/blob/5bad9d4578dd0480f516c7a2508fa0bffbd8e9c5/docs/reviews/2026-12-09-outerprise-composition-01-v10/README.md)
covers a separate draft and fixture.

The following hashes cover the exact text files retrieved from the IETF archive.

| Revision | Bytes | SHA-256 |
| --- | ---: | --- |
| [00](https://www.ietf.org/archive/id/draft-jones-outerprise-public-pair-key-pqc-00.txt) | 16,423 | `e108ea9e3510f99c1d9eec003113f5a5aaa48fdda05f3f964cb86c3edab16752` |
| [01](https://www.ietf.org/archive/id/draft-jones-outerprise-public-pair-key-pqc-01.txt) | 19,521 | `930b1f859994fb7e0cdd3ee0e5824495f708ee0f6c6a04088cc1a1e8f25c649c` |
