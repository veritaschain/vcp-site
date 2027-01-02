# C-mail revision 01 · What can a QR return establish?

VeritasChain Standards Organization (VSO) · 15 December 2026 · [日本語](#日本語)

A simple test for the paper return in [Section 7][return] of Vince Jones’s
[C-mail Internet-Draft][draft] is to **swap the QR code while keeping the receiving
workflow fixed**. The lookup may return a different candidate. The verifier’s
expected transaction, relationship, slot, source revision, request and source
commitment must all stay fixed. A registry entry selected solely by the scanned
digest cannot supply those expectations.

## Results from the public example

We reconstructed the payload `P` and the bytes to be signed `T` in
[Section 9][example]. The request is the ASCII string `request-A` and the source
is `abc`, both without a final newline. We used the published key digest `H(K)`
as an input to the 39-byte protected header `B`. The [encoding in Section 5][cose]
wraps `B` and `P` as byte strings and uses empty external authenticated data.

| Value | Bytes | SHA-256 | Result |
| --- | ---: | --- | --- |
| Payload `P` | 109 | `65fe26fc4cd383f2fc93b4aa1167a6fa5b86a3c11d942c0b559924d48d90a4f7` | Published bytes and digest match |
| Signing input `T` | 165 | `228e3123ffaf6cdac1732a8371ee6ed0be9919ec7f9268cd70ff47242895b63a` | Published digest matches |

**Scope.** We did not verify the saved ML-DSA-87 signature, calculate the full
record digest `H(E)`, assess the signer’s authority or scan a physical QR code.
Checking the saved signature requires the companion public key and envelope.

### Reproduce the checks

Run the [Python script](check_section9.py) from this directory. It works offline
with the Python 3 standard library.

```sh
python3 check_section9.py
```

To compare the payload byte for byte with the published hex, save the
[IETF archive text][text] unchanged in this directory and run the following command.

```sh
python3 check_section9.py --draft draft-jones-cmail-evidence-crosswalk-01.txt
```

The optional check pins the 30,611-byte text file by SHA-256
`9be60b85b960050e05af7cc11411175fcdbea26aa85a88b8c792a809bf6c1166`.
The [second IETF copy][mirror] had the same bytes. We ran the check with
Python 3.12.16 and 3.14.3.

## Suggested cases for implementers

These examples apply [Section 7][history] and [Section 8][checks]. We did not run
a C-mail verifier on them. Assume all other mandatory checks match. Each example
preserves any independently verified signature result.

| Condition | Expected observation | Decision |
| --- | --- | --- |
| Keep the envelope `E` for relationship `R1` fixed. Supply `R2` independently. | Relationship `MISMATCH` | Reject the record for that purpose. |
| Omit the independently expected relationship. | Relationship check `BLOCKED` | Withhold acceptance. |
| Two otherwise valid, distinct records name the same predecessor in the same stream. | Preserve both digests. We suggest reporting branch selection as `BLOCKED`. | Await authorized resolution before choosing a branch. |
| A required predecessor is absent from the registry and remains unavailable. | Registry lookup `NOT ASSESSED` under [§3.1][absent]. The predecessor check is `BLOCKED`. | Withhold acceptance and leave history open. |
| The supplied predecessor bytes hash to a different digest from the signed `previous` field. | Predecessor binding `MISMATCH` | Reject the record for that purpose. |

**Why a single lookup can return two records.** Suppose a predecessor at
sequence 4 has two distinct successors. Each receives sequence 5. They share
the same [registry position][tuple] `(relationship, transaction, slot, sequence)`.
An index that stores only one digest per position can overwrite evidence of
the other branch. Keep both digests and deduplicate exact resubmissions by
record digest. Choosing the last arrival would hide the conflict.

The earlier [Public Pair Key review](../2026-12-13-outerprise-public-pair-key/README.md)
also discusses independent request selection. Its reporting vocabulary is specific
to that draft.

## 日本語

QRコードを差し替えると、検索で見つかる記録は変わり得る。照合の基準となる取引、関係、
スロット、原資料の版、要求、原資料のハッシュ値は、受け手がQRコードとは独立に決めておく。

[第9節][example]の公開値からペイロード `P`（109バイト）と署名対象 `T`（165バイト）を再構成した。
`P` のバイト列と両方のSHA-256値は公開例と一致した。鍵のハッシュ値は公開値を使用した。
保存された署名、COSEレコード全体のハッシュ値、署名者の権限は検証していない。

上表の5件は実装者向けの検討例で、実行結果は含まない。例えば、照合に必要な関係情報を
取得できない場合は `BLOCKED`、独立に取得した関係情報と署名対象の値が矛盾する場合は
`MISMATCH` とする。同じ記録から二つの後続記録が分岐した場合は両方のダイジェストを保持し、
権限のある判断者が競合を解消するまで分岐の選択を保留する。

[draft]: https://datatracker.ietf.org/doc/draft-jones-cmail-evidence-crosswalk/01/
[text]: https://www.ietf.org/archive/id/draft-jones-cmail-evidence-crosswalk-01.txt
[mirror]: https://www.ietf.org/ietf-ftp/internet-drafts/draft-jones-cmail-evidence-crosswalk-01.txt
[tuple]: https://www.ietf.org/archive/id/draft-jones-cmail-evidence-crosswalk-01.html#section-3.1-3.3
[absent]: https://www.ietf.org/archive/id/draft-jones-cmail-evidence-crosswalk-01.html#section-3.1-6
[cose]: https://www.ietf.org/archive/id/draft-jones-cmail-evidence-crosswalk-01.html#section-5-3
[return]: https://www.ietf.org/archive/id/draft-jones-cmail-evidence-crosswalk-01.html#section-7-2
[history]: https://www.ietf.org/archive/id/draft-jones-cmail-evidence-crosswalk-01.html#section-7-4
[checks]: https://www.ietf.org/archive/id/draft-jones-cmail-evidence-crosswalk-01.html#section-8-2
[example]: https://www.ietf.org/archive/id/draft-jones-cmail-evidence-crosswalk-01.html#section-9
