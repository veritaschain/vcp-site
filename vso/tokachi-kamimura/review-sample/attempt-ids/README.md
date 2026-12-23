# 依頼はA・B・C、ログはA・A・C。3件ずつでもBがいない

上村十勝（Tokachi Kamimura）｜AIセキュリティの技術レビュー教材

同じ処理範囲で、試行ごとに最終判断を一行だけ残す設計を想定します。申請受付や途中経過の行は数えません。架空のデータなので、顧客情報や実サービスは不要です。

| 試行ID | 依頼側 | 最終判断のログ | この表から読めること |
|---|---:|---:|---|
| A | 1 | 2 | 1行多い |
| B | 1 | 0 | 1行足りない |
| C | 1 | 1 | 件数は一致 |

照合先を確認するまでは、Aの実行回数とBの結果は不明です。両方の台帳から同じBが抜けた場合、差は出ません。外部の処理明細や独立した受付記録を確認します。

## 3通りの照合を試す

このディレクトリを取得し、次のうち試したいものを実行します。Python 3.9以上またはNode.js 18以上を使用します。追加パッケージは不要です。

```sh
python3 reconcile.py
python3 check_sql.py
node reconcile.mjs
```

各コマンドが同じ8例を照合し、想定と異なる場合に停止します。2番目はPython付属のSQLiteで compare.sql を実行します。ケースは [名前, 依頼ID列, 記録ID列, 期待する差分]、差分の各行は [ID, 依頼件数, 記録件数] の順です。

- same_total ではAとBに差。reordered では行の順序だけが違うため差はありません。
- same_set は同じ種類と総数でも内訳が変わる例です。入力側の重複も含む計数テストです。試行IDの一意性は別途確認します。
- unexpected、no_records、no_requests、empty では片方にしかないIDと空の入力を試します。
- both_omit_b は、比較する両方の資料に同じ記録がないときの限界を示します。

本番に当てはめる前に、IDの範囲、対象期間、再試行の採番規則、遅れて届く記録の締切を決めてください。ここでは空値を含まないASCIIの文字列を使っています。

## English

The fixture assumes one terminal decision per attempt for the same time window and scope. Run any of the commands above to compare eight synthetic cases. Each output row shows the attempt ID, the request count and the logged count. Two rows for A do not prove two executions. A missing record for B leaves the outcome open. Compare independent receipts to investigate business effects. Equal counts can also hide a shared omission.

[元の模擬例と適用範囲 / VSO source](https://veritaschain.org/vso/announcements/2026-12-23-monitoring-gaps/ja/) · [上村十勝の技術レビュー見本](https://veritaschain.org/vso/tokachi-kamimura/review-sample/ja/#attempt-ids) · [English review](https://veritaschain.org/vso/tokachi-kamimura/review-sample/#attempt-ids)

VSOのA・B・Cの例を基に、照合用コードと追加ケースを教材用に作成しました。VAPの適合性認証や本番環境の検査を行うツールではありません。
