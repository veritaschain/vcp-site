# VSO practical templates / VSO実務テンプレート

Version / 版: **2026-12-04**  
Publisher / 作成: **VeritasChain Standards Organization (VSO)**  
Hub: [English](https://veritaschain.org/guides/templates/) / [日本語](https://veritaschain.org/guides/templates/ja/)

## English

These four editable worksheets help teams record the scope, authority, evidence, unresolved questions and follow-up of a bounded technical review. They are **VSO practical worksheets, not normative schemas, an Evidence Pack, conformance tests or certificates**. Their field IDs are editing aids, not a machine-readable protocol or verifier output contract. Completion does not establish that every real-world operation was observed, that evidence is complete, or that a review is independent. It also does not establish security, legal compliance or business acceptance.

The filled examples are **entirely synthetic tabletop illustrations**. Every role, system, ID, date, scenario and supposed observation is fictional. No test, CI run, actual customer review, artifact receipt or independent reproduction was performed for these examples. Example evidence IDs do not resolve to real evidence. No private keys, access tokens, actual customer information or real personal information are included. The intake example deliberately says that no original was supplied and no digest was computed.

### Files and use

There are 32 editable worksheet files: four subjects × two languages × blank/example × Markdown/CSV. The `blank` files have empty working values; metadata is prefilled. The `example` files demonstrate how to leave unresolved items open. Duplicate a blank, retain this template version, add your own record ID and revision, and fill only what you can support. Preserve originals and previous review records separately. Do not alter signed data, fixed distributions, historical tests or a verifier's raw result to fit a form.

Markdown is for text editors. CSV uses UTF-8 with a BOM, a header row and four columns: `field_id` (stable editing key), `field_label` (translated label), `value` (your record), and `guidance` (instructions). All blank/example variants share the same field IDs for each subject. Import the CSV as text if spreadsheet software would reinterpret IDs or dates. No provided CSV cell begins with a formula-trigger character. When adding untrusted text, use your organization's safe text-import procedure: later edits can introduce spreadsheet formulas. Instructions are included in each row; repeat a worksheet or add clearly identified rows where a case needs more than one artifact or finding.

| Worksheet | Purpose and principal fields |
| --- | --- |
| MCP tool review | Tool/client/server versions; environment; operation and side effects; data destinations; delegation and approval; untrusted content; alternate paths; cases and stop conditions; evidence; unknowns; follow-up; execution and assistance. |
| Observation scope | Evaluation question; systems and interval; included operations; collection points; expected-set basis; exclusions and direct APIs; outages and retries; undelivered items; trust assumptions; coverage and responsible roles. |
| Evidence intake | Receipt and submitter statements; original and copy locations; byte count and SHA-256; verifier and trust configuration; actual inputs and per-check outputs; missing items; separate technical and business conclusions; sharing and retention. |
| Findings and closure | Observation and affected revision; evidence; impact; unknowns; remedy; owner and due date; agreed closure criteria; changed revision; retest conditions and evidence; closure decision; residual risk and follow-up. |

Use precise states such as not supplied, not performed, unknown and outside scope with their reasons. Suggested administrative states in the closure worksheet are local workflow labels, not standardized VCP/VAP result codes. A claimed reason for non-delivery does not by itself establish permitted withholding or a missing-item finding. A matching hash or signature does not establish the truth of the recorded event or permission for the action.

### Data handling and status

Do not paste secrets, private keys, tokens, customer photos, personal details or unrestricted evidence into these files. Keep originals in an approved store, use access-controlled references and confirm authorized recipients, retention and publication permission separately. Downloading a template grants no permission to test a third-party system or to publish another party's records. This repository's content license does not determine permission to disclose any material you add.

Experimental extensions and proposed repairs remain **unadopted**; independent third-party reproduction remains **unestablished**. Record first-party CI, internal synthetic testing, saved-evidence rechecks, assisted execution and independent fresh execution distinctly. Record who prepared, ran, controlled the environment, changed settings or assisted, and any relevant relationship. A completed independence field or another person's review alone does not establish independent reproduction.

### Existing guides and checklists

- [AI agent audit-log guide and planning checklist](https://veritaschain.org/guides/ai-agent-audit-log/#evaluation) ([existing English TXT](https://veritaschain.org/guides/ai-agent-audit-log/evaluation-checklist-en.txt)).
- [VeraSnap receiving guide and intake record](https://veritaschain.org/verasnap/receiving-evidence/#record).
- [AI Decision Auditability Benchmark: existing downloads](https://veritaschain.org/benchmark/#downloads).
- [Evidence glossary](https://veritaschain.org/guides/evidence-glossary/) and [verification limits](https://veritaschain.org/vap/limits/).

These worksheets supplement those materials; they do not replace or revise their checklists, Evidence Pack, fixed downloads or normative requirements.

### License and attribution

The repository's existing [LICENSE](../../LICENSE) is Creative Commons Attribution 4.0 International ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). These new worksheets follow that license. Give appropriate credit, link the license and indicate changes when adapting. Suggested credit: “VeritasChain Standards Organization (VSO), Practical Templates, version 2026-12-04, https://veritaschain.org/guides/templates/, CC BY 4.0; adapted by [your organization], [date].” Reuse does not imply VSO approval, certification or endorsement. The license does not add rights to third-party material or data inserted into a worksheet.

## 日本語

4種類の編集可能な作業シートで、限定した技術レビューの対象範囲、権限、証拠、未確認事項、次の対応を整理します。**VSOの実務用ワークシートであり、規範スキーマ、Evidence Pack、適合性試験、認証書ではありません。** 項目IDは編集を助ける識別子であり、機械処理用プロトコルや検証器の出力契約ではありません。記入完了だけで、実世界の全操作を観測したこと、証拠の充足性、独立性、安全性、法令適合、業務上の受入れは成立しません。

記入例は**すべて架空の机上シナリオ**です。役割、システム、ID、日時、状況、観測したとする内容も架空です。実際の試験、CI、顧客レビュー、原本受領、独立再現は実施していません。証拠IDは実在の資料を指しません。秘密鍵、トークン、実顧客情報、実在する個人の情報は含みません。証拠受領の例は、原本未提供・ハッシュ未計算と明示しています。

### ファイル・使い方

4種類 × 英日 × 空欄・記入例 × Markdown・CSVの計32ファイルです。`blank` はメタデータ以外が空欄、`example` は不明な項目を未解決のまま残す記入例です。空欄版を複製し、テンプレート版を保持して自分の記録ID・改訂を加え、根拠のある内容を記録してください。原本と旧記録は別に保存します。書式に合わせるために署名済みデータ、固定配布物、過去の試験記録、検証器の生の結果を書き換えません。

Markdownはテキスト編集用です。CSVはBOM付きUTF-8、見出し行と4列で構成します。`field_id` は編集用キー、`field_label` は表示名、`value` は記入値、`guidance` は記入の目安です。同じシートの英日・空欄・記入例は同じ項目IDを使用します。表計算ソフトがID・日付を変換する場合は文字列として読み込んでください。配布CSVに数式を開始する文字で始まるセルはありませんが、編集後の外部入力には数式が混入し得ます。信頼できない文字列は組織の安全な取込方法に従ってください。複数資料・複数指摘では、シートを複製するか識別可能な行を追加します。

| シート | 目的・主要項目 |
| --- | --- |
| MCPツールレビュー | クライアント・サーバー・ツールの版、環境、操作・作用、データ送信先、委任・承認、信頼しない入力、迂回経路、試験・停止条件、証拠、未確認事項、対応、実行・支援。 |
| 観測範囲 | 評価する問い、対象システム・期間・操作、収集地点、期待集合の根拠、除外・直接API、収集停止・再試行、未受領項目、信頼の前提、捕捉範囲、担当。 |
| 証拠受領 | 受領・申告内容、原本・コピーの保管先、バイト数・SHA-256、検証器・信頼設定、実入力・個別結果、不足資料、技術的結論と業務判断、共有・保持。 |
| 指摘事項・是正確認 | 観測・対象版・根拠、影響、未確認事項、是正、担当・期限、合意した完了基準、変更版、再確認条件・証拠、完了判断、残余リスク・追加対応。 |

未提出、未実施、不明、対象外は理由とともに記録します。是正確認の管理状態は組織内の進捗ラベルで、VCP/VAPの標準結果コードではありません。未提出理由の申告だけで、許可された非開示や根拠のある欠落判定は成立しません。ハッシュ・署名の一致だけで、出来事の真実性や操作の権限は確認できません。

### 情報の取扱い・状態

秘密鍵、認証情報、顧客写真、個人情報、アクセス制限のない証拠を貼り付けないでください。原本は承認された保管先で管理し、アクセス制限した参照先IDを使い、共有先・保持期間・公開許可は別に確認します。テンプレートを取得しても、第三者システムの試験や他者の記録公開が許可されるわけではありません。本リポジトリのライセンスは、記入した資料の開示許可を決めるものではありません。

実験的拡張・修正案は**未採択**、第三者による独立再現は**未成立**です。自社CI、内部の合成試験、保存証拠の再検証、支援付き実行、独立した新規実行を区別します。誰が作成・実行し、環境を管理し、設定変更・支援を行ったかと、関係性を記録してください。独立性の欄を埋めたり、別の担当者が資料を確認したりするだけでは独立再現は成立しません。

### 既存ガイド・チェックリスト

- [AIエージェント監査ログのガイド・計画チェックリスト](https://veritaschain.org/guides/ai-agent-audit-log/ja/#evaluation)（[既存の日本語TXT](https://veritaschain.org/guides/ai-agent-audit-log/evaluation-checklist-ja.txt)）。
- [VeraSnap受領ガイド・受付記録](https://veritaschain.org/verasnap/receiving-evidence/ja/#record)。
- [AI判断監査可能性ベンチマーク：既存ダウンロード](https://veritaschain.org/benchmark/ja/#downloads)。
- [証拠の用語集](https://veritaschain.org/guides/evidence-glossary/ja/)・[検証の限界](https://veritaschain.org/vap/limits/ja/)。

本シートは既存資料を補助します。既存のチェックリスト、Evidence Pack、固定ダウンロード、規範要件を置き換えたり改訂したりしません。

### 利用条件・出典表示

リポジトリ既存の[LICENSE](../../LICENSE)はCreative Commons Attribution 4.0 International（[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)）です。本シートも同じ条件に従います。出典とライセンスへのリンクを示し、変更した場合はその旨を明記してください。表示例：「VeritasChain Standards Organization (VSO)、実務テンプレート、2026-12-04版、https://veritaschain.org/guides/templates/ja/、CC BY 4.0。［組織名］が［日付］に改変」。再利用はVSOの承認、認証、推奨を示しません。追加した第三者資料・データについて新しい権利を付与するものではありません。
