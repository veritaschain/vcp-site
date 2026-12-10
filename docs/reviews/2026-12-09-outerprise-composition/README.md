# Outerprise composition — revision 00 vector review

VeritasChain Standards Organization (VSO) · 9 December 2026

All nine comparisons in [Section 6 of Vince Jones’s Outerprise draft](https://www.ietf.org/archive/id/draft-jones-outerprise-composition-00.html#section-6)
produced the expected results. Four matched and five deliberately mismatched.
One additional test shows why the relationship scope matters when a recipient
matches a return to an earlier handoff.

## What the extra test catches

[Section 3](https://www.ietf.org/archive/id/draft-jones-outerprise-composition-00.html#section-3)
identifies five fields for matching a return. The published return examples
V4–V6 vary only the handoff ID and package digest. A comparator that checks
just those two fields passes all three examples.

The local control `SCOPE-01` repeats V4 with one change. The original handoff
uses `scope-A` and the return uses `scope-B`. The recipient, handoff ID,
algorithm and package digest stay fixed. The digest field still matches.
The full comparison rejects the binding because the relationship scope differs.

| Return | Change from V4 | ID and digest only | All five fields |
| --- | --- | --- | --- |
| V4 | None | MATCH | MATCH |
| V5 | Handoff ID | MISMATCH | MISMATCH |
| V6 | Package digest | MISMATCH | MISMATCH |
| **SCOPE-01** (local) | **Relationship scope** | **MATCH** | **MISMATCH** |

The two-field comparator is an illustrative model. The control demonstrates
a gap in what V4–V6 can detect. It makes no claim about a deployed verifier.

## Published vectors

| Check | Input or comparison | Expected | Observed |
| --- | --- | --- | --- |
| V1 | SHA-256 of `61 62 63` against S | true | true |
| V2 | Same bytes plus a final LF against S | false | false |
| V3 | SHA-256 of `68 65 6c 6c 6f` against D | true | true |
| V4 | Return with all five fields equal | true | true |
| V5 | Return with a different handoff ID | false | false |
| V6 | Return with a different package digest | false | false |
| V7 | Evaluation with the expected handoff ID and decision digest | true | true |
| V8 | Evaluation with the package digest in place of the decision digest | false | false |
| V9 | Evaluation with a different handoff ID | false | false |

S and D are the published SHA-256 values for the V1 and V3 inputs. The script
derives the decision target from the V3 bytes. `recipient-A` and `scope-A`
are local placeholders for the values held constant in V4–V6. For V7–V9 the
comparison covers the two fields shown in the draft.

In [verification-results.json](verification-results.json), `observed` records
the Boolean comparison, and `passed` records agreement with the expected
Boolean. An expected mismatch therefore passes the test. The script reports
`SCOPE-01` separately from the nine published vectors.

## Reproduce the results

Run these commands in this directory with Python 3.8 or newer. The checker
uses the standard library and runs offline. The published run used Python 3.14.3.

```sh
python3 -I check_vectors.py > replay.json
cmp verification-results.json replay.json
shasum -a 256 -c SHA256SUMS
```

[check_vectors.py](check_vectors.py) exits with status 1 if a comparison
disagrees with its expected result or the illustrative comparator changes
behavior. The JSON output is deterministic. [SHA256SUMS](SHA256SUMS) covers
this review, the checker and the recorded output.

The inputs and expected values were transcribed from the public
[revision 00 text](https://www.ietf.org/archive/id/draft-jones-outerprise-composition-00.txt)
of `draft-jones-outerprise-composition-00`, an Internet-Draft dated 8 December 2026.
The retrieved text was 13,362 bytes with SHA-256
`5993b3e9737c080345a494f37941e5b5f40201c955096dc74668570645c63492`.
The expected values were available when the checker was written.

## Reporting the publication example

[Section 4](https://www.ietf.org/archive/id/draft-jones-outerprise-composition-00.html#section-4)
illustrates a separate reporting question. In the
[publication crosswalk](https://www.ietf.org/archive/id/draft-jones-live-publication-crosswalk-00.html#section-3),
each captured Crypto Rap revision 00 file comparison (TXT and XML) can retain
`MATCH` with `historical` recorded as a revision attribute. If downstream
archive coverage for revision 02 was deliberately left unchecked, we suggest
preserving the crosswalk’s `NOT CHECKED` and mapping it to `NOT RUN` in the
composition report.

This note interprets the published example. The executable checks cover
synthetic bytes and field comparisons only. Archive retrieval for Crypto Rap,
signature verification, actor authority, wire encoding and SCITT receipt
conformance are outside this run.

The draft is a third party's individual Internet-Draft. This review does not
establish IETF adoption or endorsement, and it is not a validation of VSO
systems or of VAP/VCP.
