# Outerprise composition revision 01 · Reproducing V10

VeritasChain Standards Organization (VSO) · 9 December 2026

**V10 reproduced the expected mismatch.** Changing only the relationship scope
left the package digest intact. The five-field comparison rejected the return,
while a comparator using only the handoff ID and package digest accepted it.

| Check | V4 baseline | V10 control |
| --- | --- | --- |
| Relationship scope on return | `fiscal-sponsorship` | `document-sealing` |
| Package digest | MATCH | MATCH |
| Full return binding | MATCH | MISMATCH |
| Handoff ID and digest alone | Accept | Accept |
| Agreement with expected results | PASS | PASS |

## Inputs and method

The initiating record in [Section 6 of revision 01](https://www.ietf.org/archive/id/draft-jones-outerprise-composition-01.html#section-6)
uses the field order defined in [Section 3](https://www.ietf.org/archive/id/draft-jones-outerprise-composition-01.html#section-3).

| Field | Initiating value |
| --- | --- |
| Recipient | `recipient-01` |
| Relationship scope | `fiscal-sponsorship` |
| Handoff ID | `SLOT-01` |
| Digest algorithm | `sha-256` |
| Package digest S | `ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad` |

[check_v10.py](check_v10.py) recomputes S from the three V1 bytes `61 62 63`.
It constructs V4 with that digest, then changes only the scope to construct V10.
For each return the checker records digest equality, equality of all five fields,
the decision of the two-field comparator and the exact list of differing fields.
The expected results were available when the checker was written.

[verification-results.json](verification-results.json) records the inputs,
expectations and observations. V10 passes when the digest matches, the full
binding differs solely in `relationship_scope` and the two-field comparator
still accepts the return.

## Reproduce offline

The recorded run used Python 3.14.3. The checker requires only the Python 3.8+
standard library. Run these commands in this directory.

```sh
python3 -I check_v10.py > replay.json
cmp verification-results.json replay.json
shasum -a 256 -c SHA256SUMS
```

The checker exits with status 1 if the observations differ from the expected
results. The JSON is deterministic. [SHA256SUMS](SHA256SUMS) covers this
document, the checker and the result file.

## Source and scope

This is a follow-up to the [revision 00 review](../2026-12-09-outerprise-composition/README.md),
which included a local control named `SCOPE-01`. The present run uses the
published values for V4 and V10 from `draft-jones-outerprise-composition-01`.
It took place after [Section 7](https://www.ietf.org/archive/id/draft-jones-outerprise-composition-01.html#section-7)
recorded the author's V10 result. The findings cover the synthetic comparisons.
Signer authority, live handoffs and SCITT receipt conformance are outside the test.
The draft is a third party's individual Internet-Draft. This review does not
establish IETF adoption or endorsement, and it is not a validation of VSO
systems or of VAP/VCP.

We also compared the IETF files with [Zenodo record 25006894](https://doi.org/10.5281/zenodo.25006894)
byte for byte. Each format matched its counterpart. These archive checks
were performed separately from the offline replay.

| IETF source | Bytes | SHA-256 of both copies |
| --- | ---: | --- |
| [TXT](https://www.ietf.org/archive/id/draft-jones-outerprise-composition-01.txt) | 14,979 | `06c4a4d01a6d7f70055e1fdbf59eae90b8a6361e886326d0da15e14c811b7d19` |
| [XML](https://www.ietf.org/archive/id/draft-jones-outerprise-composition-01.xml) | 12,429 | `a2aa41f3c747ed94790a29f5fb3b01cc9ddad92d954724c61b034bd60d4a23c7` |

The Zenodo record's version field and both files are revision 01. Its
description text, checked on 9 December 2026, still names revision 00 dated
8 December 2026. The byte comparison above concerns the files only.
