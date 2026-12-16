# AWS Defect Detection Application registered under a new scope rule — second review

- Review date / 確認日: **2026-12-16 (Asia/Tokyo)**
- Scope / 対象: **The AWS case held earlier the same day ([first review](2026-12-16-everyones-ai-aws-dda-hold.md)), and the question that review left to the maintainers: whether a disclosed defect in how a system writes its own audit record is within scope without reported exploitation**
- Record decision / 登録判断: **one new record, V1214AWSDDA (PUBLISH WITH CORRECTIONS).** "Everyone's AI" stays on **HOLD**.

Disclosure: this review was prepared with Claude, a model made by Anthropic. Amazon is an investor in Anthropic. The scope decision was made by the maintainer, who chairs VSO. VSO develops VAP, and the case bears on questions VSO works on (candidates F7 and F11). That is a reason to state the limits of the rule.

## English

### The rule

From 16 December 2026, a defect in how a system writes its own audit record can be recorded without any report of exploitation when all of the following hold:

1. The system is used to develop, deploy or run AI.
2. The defect makes the system write something wrong in its own audit record (for example the actor, the action, the time or the result), or leave out an entry that it should write.
3. The vendor or maintainer has already disclosed the defect publicly. VSO does not publish an undisclosed defect that it finds in source code.
4. The title and the summary say that no exploitation is reported, and the record does not describe the defect in more operational detail than is needed. Deployments may not have been updated.

Other vulnerabilities with no reported exploitation remain out of scope. The rule does not by itself reopen earlier HOLD decisions; Letta Cloud, the Vite attacks and Preferred Networks were held for other reasons.

**Why a rule was needed.** The registry records what can be shown about events involving AI. A wrong entry in an audit record is a fact about the evidence itself, whether or not anyone made use of it. Without limits the same reasoning would turn the registry into a list of vulnerabilities, so the rule covers only defects in the record.

**The argument against it.** Nobody is reported to have been affected, and a reader may take a registry entry to mean that something happened. Condition 4 answers that only in part. The record therefore opens with the statement that no exploitation is reported, and its category is "disclosed defect", not "incident".

### The case

- **Conditions 1 and 2.** The Edge CV Portal trains, compiles and deploys inspection models. Under CVE-2026-150290 its audit entry names the system where a signed-in user started the job.
- **Condition 3.** AWS published bulletin 2026-216-AWS, the CVE record and GitHub advisory GHSA-c5j3-v9p6-23g2 on 14 December. The advisory states the effect on the audit log.
- **Condition 4.** The title and the first sentence of the summary say so. The record does not name the request field.

Re-checked on 16 December at about 11:15 JST: CISA's assessment in all three CVE records is "Exploitation: none" (15 December), and none of the three is in CISA's Known Exploited Vulnerabilities catalogue, version 2026.12.15. The first review had not read the catalogue.

The record covers CVE-2026-150290 only. CVE-2026-150291 and CVE-2026-150126 are authorisation flaws with no reported effect on the audit record; they are mentioned for context and would not qualify alone.

| Claim in the brief | Verdict |
|---|---|
| AWS disclosed three vulnerabilities on 14–15 December | CONFIRMED |
| The audit log records "system-initiated", making the user hard to identify | CONFIRMED (CVE-2026-150290 only) |
| CVE-2026-150291 allows all three effects | CONTRADICTED |
| Tracking and attribution are impossible | UNCONFIRMED |
| Risk of suspended operations and data-leak litigation | UNCONFIRMED |

Library mapping: area "Security of AI development platforms and credential paths"; questions T1 (whose record), T5 (a valid sign-in is not authorisation) and T9 (no domain profile fits).

### What would change the record

A report of exploitation, or a statement by AWS on what it found for the period before its own portal was remediated on 18 October, would be added as a dated follow-up. If AWS or the project corrects the advisory's statement about the audit log, the record will be corrected.

The articles published earlier on 16 December say that neither case had become a record. That was accurate when they were published.

The VAP specification referenced is v1.2.0 Draft 3 (SHA-256 `a35d5e08…19998`, re-computed at vap-spec `fff7cd2`). No specification text is changed. Historical `excluded_counts` are not changed.

## 日本語

### 基準

2026年12月16日から、システムが自らの監査記録を書く仕組みの欠陥は、次のすべてを満たすとき、悪用の報告がなくても記録できます。

1. AIの開発・配備・運用に使うシステムであること。
2. その欠陥によって、システムが自らの監査記録に誤った内容（行為者、行為、時刻、結果など）を書くか、書くべき記録を書かないこと。
3. 提供元か保守者が、その欠陥をすでに公表していること。VSOがソースコードから見つけた未公表の欠陥は公開しません。
4. 悪用の報告がないことを見出しと要約に書き、必要以上に具体的な手順を書かないこと。更新されていない配備が残っている可能性があるためです。

それ以外の、悪用の報告がない脆弱性は、引き続き対象外です。この基準だけで過去のHOLDを見直すことはありません。Letta Cloud、Viteへの攻撃、Preferred NetworksをHOLDとした理由は別のものです。

**基準が必要だった理由。** この登録簿が記録するのは、AIが関わる出来事について何を示せるかです。監査記録の誤りは、誰かが使ったかどうかにかかわらず、証拠そのものについての事実です。ただし、同じ理屈を制限なく使うと、登録簿は脆弱性の一覧になってしまいます。そのため、記録そのものの欠陥に限りました。

**反対の論点。** 影響を受けた人は報告されておらず、登録簿にあるだけで何かが起きたと受け取られるおそれがあります。条件4が応えるのは、その一部だけです。そこで、要約を悪用の報告がないという文で始め、分類も「事件」ではなく「公表された欠陥」としました。

### この事例

- **条件1・2。** Edge CV Portalは、検査用のモデルの学習、コンパイル、配備を行います。CVE-2026-150290では、サインインした利用者が起動したジョブについて、監査記録がシステムの名前になります。
- **条件3。** AWSは12月14日、勧告2026-216-AWS、CVEレコード、GitHubの勧告GHSA-c5j3-v9p6-23g2を公表しました。監査ログへの影響はGitHubの勧告に書かれています。
- **条件4。** 見出しと要約の最初の文に書きました。リクエストの項目名は記録に書いていません。

12月16日11:15頃（日本時間）に再確認しました。3件のCVEレコードにあるCISAの評価はいずれも「Exploitation: none」（12月15日）で、CISAのKnown Exploited Vulnerabilitiesカタログ（バージョン2026.12.15）にも載っていません。最初の確認では、このカタログを読んでいませんでした。

記録の対象はCVE-2026-150290だけです。CVE-2026-150291とCVE-2026-150126は認可の欠陥で、監査記録への影響は報告されていません。背景として触れるだけで、単独では対象になりません。

| ブリーフの主張 | 判定 |
|---|---|
| 12月14〜15日にAWSが3件の脆弱性を開示 | CONFIRMED |
| 監査ログが「system-initiated」と記録し、利用者の特定が困難 | CONFIRMED（CVE-2026-150290のみ） |
| CVE-2026-150291で3つすべてが可能 | CONTRADICTED |
| 追跡・帰属が不可能 | UNCONFIRMED |
| 運用停止やデータ漏洩訴訟のリスク | UNCONFIRMED |

ライブラリの対応：区分は「AI 開発基盤と資格情報経路のセキュリティ」、問いはT1（誰の記録か）、T5（有効なサインインは認可ではない）、T9（合う領域プロファイルがない）です。

### 記録を変える条件

悪用が報告された場合や、AWSが10月18日に自社運用のポータルを是正するまでの期間について調査結果を公表した場合は、日付付きの続報を加えます。監査ログについての勧告の記述が訂正された場合は、記録を訂正します。

12月16日の先の記事は、2件とも記録になっていないと書いています。公開した時点では正しい記述でした。

参照したVAP仕様はv1.2.0 Draft 3（SHA-256 `a35d5e08…19998`、vap-spec `fff7cd2` で再計算）です。仕様の本文は変えていません。過去の `excluded_counts` も変えていません。
