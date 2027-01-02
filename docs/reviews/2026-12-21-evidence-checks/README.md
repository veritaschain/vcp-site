# What does a matching seal establish?

VeritasChain Standards Organization (VSO) · 21 December 2026 · [日本語](README-ja.md)

A record can say that no acceptance check ran and that the reviewer
withheld a finding of acceptance. Both statements can be accurate. One describes
an operation. The other tells the reader which conclusion they can draw.

## What we checked

| Public Internet-Draft | Our calculation | What remains open |
| --- | --- | --- |
| [September 29 seal, revision 00][seal] · abstract and §2 | Reconstructed the statement from 9 fields. Its **427 bytes** and SHA-256 match the published length and digest. | Original archive contents, history since September, signature and authority |
| [Migration Receipts, revision 01][receipts] · §4 and [Appendix C in XML][xml] | Reconstructed a different statement from 30 strings. Its **1,464 bytes** and SHA-256 match the published length and digest. | Original PDF, both signature schemes, predecessor, transport and acceptance |
| [Cryptric, revision 01][bill] · §§3–6 | Recalculated **150 and 175 cents** at the synthetic rates. | Authorization, performance of the work, billable events and actual settlement |

The initial review concerned wording. We subsequently ran these calculations
from the public drafts for this record. We did not run the companion packages
or verify signatures. The author’s reported verification runs remain separate
from the results below. These are individual drafts. This review changes no
VAP or VCP requirement and confers no certification or endorsement.

[Recorded results](verification-results.json) · [Python checker](check_examples.py) ·
[Tests](test_examples.py) · [Reproduction steps](#reproduce-the-calculations)

## 1. The date on the archive and the date of the seal

The [September 29 draft][seal] describes an artifact dated 29 September
and a seal made on **20 December 2026**. A reviewer who can reproduce the
seal statement still needs independent evidence of the artifact’s earlier
state. For example, compare a commitment preserved in September with the
artifact bytes now available. Record how the earlier date was established.

Our checker represents the counts as ungrouped decimal strings and
`synthetic` as the lowercase string `false`. For each statement in this
review it sorts keys by their UTF-8 bytes, prefixes each key and value with
its four-byte big-endian byte length, and concatenates the pairs.
The computed SHA-256 for this statement is
`d345af72dc610a31fb6d65004d34705c687a0ef57b9aab2df9d21a3242298094`.

**Suggested report for §§3–7.** Keep the subject of each result visible,
especially when a reader may see only one row.

| Question | Suggested entry | Basis |
| --- | --- | --- |
| Did the reported comparisons agree? | `MATCH` for each successful comparison, attributed to its runner | VSO checked the encoded statement length and digest. The draft reports the separate artifact and signature checks. |
| Did the exercise test persistent custody of the key? | `NOT_RUN` | The draft describes an ephemeral key. |
| Was the signer authorized to seal this artifact? | `WITHHELD` | Seek a grant binding the signer or key to this artifact, action and time. Custody alone would leave that question open. |
| Did the recipient accept? | Acceptance check `NOT_RUN`. Recipient acceptance `WITHHELD`. | Section 5 describes a prepared, unsent packet. |

Use `UNAVAILABLE` to describe a missing input if the local vocabulary allows
it. Use `BLOCKED` for a check that requires that input. A completed comparison
can establish `MISMATCH`. Reserve a policy-level `FAIL` for a demonstrated
violation of an applicable rule, with the rule and evaluation time recorded.
These reporting suggestions do not add result codes to the draft.

## 2. A recorded status and an observed event

[Migration Receipts][receipts] illustrates why a single field called
“acceptance” can be ambiguous. The published Appendix C strings produce
SHA-256 `26e390e6889b6deeca78bb403de98b3fc5e4987758161c8931badb706ebca7a6`.
The following entries describe what the statement records.

| Field | Value | How to read it |
| --- | --- | --- |
| `cmail_transport`, `cmail_delivery`, `cmail_acceptance` | `NOT_RUN` for each | Section 7 explicitly records that nothing was sent when the packet was built. |
| `acceptance`, `signer_authorization` | `WITHHELD` for each | The statement makes neither decision. |
| `predecessor_sha256` | `"null"` | Four text characters, distinct from a JSON null. |
| `predecessor_live_d_sha256` | 64 hexadecimal digits | The statement carries a predecessor digest. We did not obtain or hash the predecessor. |

**Editorial follow-up.** In §7, name the acceptance *check* so the wording
agrees with the verdict in Appendix B and the separate fields in Appendix C.
In §10, qualify the rule for an absent delivery record. Here the explicit
no-send record supports `NOT_RUN`. If a send may have occurred and the
required delivery evidence is missing, report the assessment as `BLOCKED`.
Checking that a field says `NOT_RUN` never tests delivery.

## 3. One file, one batch and two possible bills

In this proposed [Cryptric][bill] example a customer declares 10,000 files
under root R. A reviewer recomputes the digest of file F and checks its
inclusion under R. A useful audit entry identifies **F, R and the tree rules**.
Source completeness stays unassessed until someone reconciles the batch
against an independent inventory at the agreed cutoff.

Hold the order and one qualifying handoff fixed. The example charges 100
cents per handoff and 25 cents per provider compute unit (CCU). The root
signature costs two units. An additional eligible provider tree operation
costs one. Customer-side verification contributes zero provider units.

| Variation | Independent finding | Example amount |
| --- | --- | ---: |
| Customer-built root, no local file check | Customer declaration only | 100 + 2 × 25 = **150 cents** |
| Same work, reviewer checks F locally | F verified under R, completeness open | **150 cents** |
| Same local check, plus authorized and completed provider tree work | Same finding about F | 100 + 3 × 25 = **175 cents** |
| Extra work claimed, required completion evidence missing | Same finding about F | **Affected settlement blocked** |

The checker recalculates the two published totals. The paired audit rows
and missing-evidence case are review examples. For the extra 25 cents,
trace the qualifying Transaction Attestation Ledger (TAL) event in the
admitted checkpoint, the authorized operation ID and evidence of completion.
Count an exact retry once. Recomputing the total leaves these checks open.

## How earlier reviews help

| Controlled change | What stays fixed | Finding and scope |
| --- | --- | --- |
| [Outerprise Composition V10][v10] changes the return’s relationship scope | Package digest and handoff ID | Replayed. The two-field check accepts both V4 and V10. The full comparison detects `MISMATCH` in V10. We also reproduced the [nine original comparisons and the extra control][vectors]. |
| [Public Pair Key][pair] presents a return for slot A at B | PDF and relationship | Text review. Select B’s authenticated request independently. Both slot and request conflict. Without the expected request, record `NOT_ASSESSED`. Leave B unclaimed in either case. |
| [C-mail revision 01][cmail1] supplies public signing inputs | Published key digest | [Replayed §9][cmailcode]. The 109-byte payload and 165-byte signing input match their published digests. The payload also matches the published bytes. No signature check ran. |
| [C-mail revision 02][cmail2] distinguishes a lookup from a link check | Independently supplied receiving context | Text review. A QR swap may change the candidate. The receiver’s expected values stay fixed. Retain competing successors until an authorized choice is available. |

One practical test for C-mail §§6–7 is to keep a registry miss in the history
as `NOT ASSESSED`. A required predecessor check starts as `BLOCKED` if the
bytes are missing. If an archive later supplies them, append `MATCH` or
`MISMATCH` against the required digest. Preserve the original lookup result.
The wording and spacing of status names vary by draft.

The [4 December signature exercise][pqc] used a separate synthetic fixture.
Its signature results apply only to that fixture.

## Reproduce the calculations

Run from this directory with Python 3.10+ and a POSIX shell. This downloads
four public archive files to a temporary directory. To run offline, supply
those exact files in a directory, set `inputs` to its path and start with the Python command.
The checker verifies the four archive hashes before parsing the inputs.
It uses the standard library and makes no network requests.

```sh
set -eu
inputs=$(mktemp -d)
for name in september29-frozen-artifact-seal-00.txt \
            detached-ml-dsa-87-migration-receipts-01.txt \
            detached-ml-dsa-87-migration-receipts-01.xml \
            cryptric-01.txt
do
  file="draft-jones-$name"
  curl -fsS "https://www.ietf.org/archive/id/$file" -o "$inputs/$file"
done
python3 -B check_examples.py "$inputs" > "$inputs/results.json"
cmp "$inputs/results.json" verification-results.json
python3 -B test_examples.py "$inputs"
shasum -a 256 -c SHA256SUMS
```

We used Python 3.14.3. The ten tests include a changed field of identical
length, reversed input order, duplicate fields, a changed archive and an
inconsistent total. The [manifest](SHA256SUMS) covers the local review files.
The recorded JSON includes the SHA-256 of each source file. These checks
reproduce the worked examples only. VSO prepared this record with AI assistance.

[seal]: https://www.ietf.org/archive/id/draft-jones-september29-frozen-artifact-seal-00.txt
[receipts]: https://www.ietf.org/archive/id/draft-jones-detached-ml-dsa-87-migration-receipts-01.txt
[xml]: https://www.ietf.org/archive/id/draft-jones-detached-ml-dsa-87-migration-receipts-01.xml
[bill]: https://www.ietf.org/archive/id/draft-jones-cryptric-01.txt
[v10]: ../2026-12-09-outerprise-composition-01-v10/README.md
[vectors]: ../2026-12-09-outerprise-composition/README.md
[pair]: ../2026-12-13-outerprise-public-pair-key/README.md
[cmail1]: https://www.ietf.org/archive/id/draft-jones-cmail-evidence-crosswalk-01.txt
[cmailcode]: https://github.com/veritaschain/vcp-site/blob/65e7c119093bc52f558851729600bacf6c402d64/docs/reviews/2026-12-15-cmail-01/check_section9.py
[cmail2]: https://www.ietf.org/archive/id/draft-jones-cmail-evidence-crosswalk-02.txt
[pqc]: ../2026-12-04-pqc-frozen-fixture/README.md
