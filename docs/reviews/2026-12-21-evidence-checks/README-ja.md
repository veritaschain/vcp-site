# 封印した記録のハッシュが一致したとき、何が分かるか

VeritasChain Standards Organization (VSO) · 2026年12月21日 · [English](README.md)

「受領者が受け入れたかを確認する処理は実行していない」と「受け入れたとの判定は保留した」は両立する。
前者は処理の実施状況、後者は証拠から出せる結論を表す。

## 今回の確認結果

| 公開インターネットドラフト | VSOが再計算した内容 | 今回は確認していない事項 |
| --- | --- | --- |
| [September 29 封印記録 第00版][seal] 要旨・第2節 | 9項目から署名対象の文を再構成。**427バイト**の長さとSHA-256が記載値に一致 | 元のアーカイブの内容、9月からの履歴、署名、権限 |
| [Migration Receipts 第01版][receipts] 第4節・[XML版付録C][xml] | 別の署名対象の文を30個の文字列から再構成。**1,464バイト**の長さとSHA-256が記載値に一致 | 原本のPDF、新旧の署名、先行する記録、送達、受入 |
| [Cryptric 第01版][bill] 第3〜6節 | 例示用の単価を使い、**150セントと175セント**を再計算 | 作業の承認・実施、課金対象イベント、実際の精算 |

最初のレビューは報告用語の確認に限った。その後、この記録を作るために公開草案の情報から上記の計算を行った。
付属パッケージの実行と署名検証は行っていない。草案の著者が報告した検証結果とVSOの計算結果を分けて扱う。
いずれも個人提出の草案であり、本記録によるVAP・VCPの要件変更、認証、推奨はない。

[計算結果](verification-results.json) · [Pythonコード](check_examples.py) ·
[テスト](test_examples.py) · [再現手順](#再現手順)

## 1. アーカイブの日付と封印の日付

[September 29の草案][seal]が扱うのは、9月29日付の資料を**2026年12月20日**に封印した記録である。
署名対象の文を再構成できても、9月の時点で資料がどのような状態だったかは未確認のままだ。
例えば、9月に別途保全したハッシュ値と現在の資料を照合し、そのハッシュ値が当時存在したと判断できる根拠も記録する。

件数は桁区切りのない10進文字列、`synthetic` は小文字の文字列 `false` とした。
二つの署名対象の文はいずれも、キーのUTF-8バイト列で昇順に並べ、キーと値のそれぞれに
4バイトのビッグエンディアンでバイト長を前置し、順に連結した。9項目の文のSHA-256は
`d345af72dc610a31fb6d65004d34705c687a0ef57b9aab2df9d21a3242298094` となった。

**第3〜7節に対する報告案**　1行だけ読んでも、誰が何を確認したのか分かるようにする。

| 確認事項 | 記載案 | 根拠 |
| --- | --- | --- |
| 実施した照合で一致したか | 検証者と対象ごとに `MATCH` | VSOは署名対象の文の長さとハッシュ値を照合した。元資料と署名の検証は草案の著者による報告である。 |
| 鍵の継続的な保管を検証したか | `NOT_RUN` | 草案では、この封印用に一時的な鍵を生成した。 |
| 署名者に封印する権限があったか | `WITHHELD` | 署名者または鍵に対し、この資料・行為・時点を対象とする権限付与の記録が必要。鍵の保管だけでは確定できない。 |
| 受領者は受け入れたか | 受入確認の処理は `NOT_RUN`、受入の判定は `WITHHELD` | 第5節によると送信用の資料は準備済みで、送信は行っていない。 |

`UNAVAILABLE` を使う場合は、入手できなかった入力を明記する。その入力を必要とする検査は `BLOCKED`、
実際に比較して値が食い違った場合は `MISMATCH` とする。ポリシー上の `FAIL` は、適用規則への違反を
確認した場合に規則と評価時点を添えて使う。以上は報告上の提案で、草案に新しい判定コードを追加するものではない。

## 2. 記録された状態と実際の出来事

[Migration Receipts][receipts] では、「受入」を一つの項目にまとめると、検査と結論を混同しやすい。
付録Cの文字列から再構成した文のSHA-256は
`26e390e6889b6deeca78bb403de98b3fc5e4987758161c8931badb706ebca7a6` となった。

| 項目 | 記録値 | 読み方 |
| --- | --- | --- |
| `cmail_transport`、`cmail_delivery`、`cmail_acceptance` | いずれも `NOT_RUN` | 作成時に何も送信しなかったと第7節に明記されている。 |
| `acceptance`、`signer_authorization` | いずれも `WITHHELD` | 受入も署名権限も肯定していない。 |
| `predecessor_sha256` | `"null"` | 4文字の文字列。JSONのnull値とは異なる。 |
| `predecessor_live_d_sha256` | 16進数64桁 | 先行する文のハッシュ値を収録。先行する文自体は入手・再計算していない。 |

**用語の改善案**　第7節では「受入確認の処理」と明記すると、付録Bの判定と付録Cの各項目との対応が分かる。
第10節では送達記録がない理由を区別したい。今回は未送信と明記されているため `NOT_RUN` と判断できる。
送信された可能性があり、必要な送達証拠が欠けている場合は、送達の評価を `BLOCKED` とする。
`NOT_RUN` という記録値の確認だけでは、送達の有無は判断できない。

## 3. 1ファイルの検証とバッチ全体の請求

[Cryptric][bill] への提案例では、顧客がルートRの下に1万ファイルあると申告する。
監査担当者がファイルFのハッシュ値を再計算し、Rへの包含を確認した場合は、
**F、R、適用したツリーの規則**を記録する。合意した基準時点の独立した原本一覧と突き合わせるまで、
全件が対象に含まれたかは未評価のままとする。

同じ注文、同じ課金対象の引き渡し1件を使う。例示用の単価は引き渡し1件100セント、提供者の計算単位
（CCU）当たり25セント。ルート署名は2単位、追加のツリー処理は1単位とする。顧客側の検証は提供者の計算量に加えない。

| 変えた条件 | 独立して確認できた範囲 | 例示額 |
| --- | --- | ---: |
| 顧客がルートを作成。個別検査は0件 | 顧客の申告のみ | 100 + 2 × 25 = **150セント** |
| 提供者の作業は同じ。監査担当者がFを手元で検証 | Fの包含を確認。全件性は未評価 | **150セント** |
| 同じ個別検査に加え、提供者が承認済みのツリー処理を完了 | Fに関する所見は同じ | 100 + 3 × 25 = **175セント** |
| 追加作業の請求はあるが、必要な完了証拠がない | Fに関する所見は同じ | **該当分の精算を保留** |

コードが再計算するのは公表された二つの合計額である。個別検査の比較と証拠不足の行はレビュー用の例である。
追加の25セントについては、採用したチェックポイント内の対象イベントを取引証明台帳（TAL）で特定し、
承認済みの処理IDと完了証拠をたどる。同じ処理の再試行は1回だけ数える。金額の一致だけではこれらを確認できない。

## 過去のレビューとのつながり

| 変えた条件 | 固定する対象 | 結果と検証範囲 |
| --- | --- | --- |
| [Outerprise Composition V10][v10] で返却側の関係の適用範囲だけを変更 | パッケージのハッシュ値と引き渡しID | 再実行済み。2項目だけの比較ではV4もV10も通る。全項目を比較するとV10は `MISMATCH`。[初版の9例と追加の対照例][vectors]も再現した。 |
| [Public Pair Key][pair] でA向けの応答をBに提示 | PDFと関係 | 文面の確認。Bの認証済み要求を独立に選ぶ。スロットと要求がともに不一致。期待する要求を入手できなければ `NOT_ASSESSED`。どちらもBは未使用のまま。 |
| [C-mail 第01版][cmail1] の公開入力を使用 | 公表された鍵のハッシュ値 | [第9節を再実行][cmailcode]。109バイトのペイロードと165バイトの署名入力のハッシュ値が一致。ペイロードはバイト列も一致。署名は未検証。 |
| [C-mail 第02版][cmail2] で検索と履歴の照合を区別 | 受信側が別途確定した期待値 | 文面の確認。QRの差し替えで候補が変わっても期待値は固定する。後続候補が競合したら、権限に基づいて選べるまで両方を残す。 |

C-mail第6〜7節の確認例として、台帳に記録がなかったという検索結果を `NOT ASSESSED` のまま保存する。
必要な先行記録が届くまでは履歴の照合を `BLOCKED` とする。後から別の保管先で見つかったら、
所定のハッシュ値と比較して `MATCH` または `MISMATCH` を追記し、最初の検索結果を残す。
判定語の表記や空白は草案ごとに異なる。

[12月4日の署名検証][pqc]は別の模擬データを使った。そこでの署名検証結果はそのデータに限られる。

## 再現手順

このディレクトリでPython 3.10以上とPOSIXシェルを使う。以下は公開ファイル4点を一時ディレクトリに保存する。
オフラインで試す場合は同じ4点の保存先を `inputs` に指定し、Pythonの行から実行する。
検証コードは標準ライブラリのみを使い、解析前に4点のハッシュ値を照合する。コード自体は通信しない。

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

実行環境はPython 3.14.3。全10テストには、同じ長さの別の値への変更、入力順の逆転、
重複キー、公開ファイルの変更、合計額の不一致を含む。[チェックサム一覧](SHA256SUMS)は
このレビューのファイルを対象とし、計算結果のJSONに公開入力4点のSHA-256を記載した。
再現対象は上記の例に限られる。VSOは本記録の作成にAIを使用した。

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
