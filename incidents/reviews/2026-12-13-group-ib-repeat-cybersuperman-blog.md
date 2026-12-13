# Group-IB repeated, and Group-IB's CyberSuperMan post — source review

- Review date / 確認日: **2026-12-13 (Asia/Tokyo)**
- Scope / 対象: **A 13 December 2026 monitoring brief that repeats Group-IB's "Heist on Autopilot" report, citing an i10x article of 12 December, together with a verification report on that brief**
- Record decision / 登録判断: **no new record**. Group-IB is **DO-NOT-PUBLISH-AS-NEW** (V1210GROUPIB); **one dated correction and one dated follow-up** are added to V1210GROUPIB.

Disclosure: this review was prepared with Claude, a model made by Anthropic. Group-IB names no model.

## English

### What is new, and what is not

- **i10x, 12 December.** The [article](https://i10x.ai/news/group-ib-ai-attack-agents-54-financial-firms-54-hours-logs-banks-payment) exists (published 09:30 UTC, i10X News Desk). It says it did not see the full report, the recovered logs or any victim's statement, and that the counts are Group-IB's. What it adds is its own arithmetic: $70 to $150 per target (Group-IB's $700 to $1,500 for ten companies in two weeks, divided by ten), templates and scripts per hour, and servers added per day. It adds no primary fact and is not cited in the record.
- **Group-IB's [press release](https://www.group-ib.com/media-center/press-releases/ai-agent-financial-data-breach/)** is unchanged since 08:11 UTC on 10 December. It names CyberStrikeAI among the freely available frameworks, gives one organisation in the first half of 2026, and gives the $700 to $1,500 case. It gives no per-target figure and no country.
- **Group-IB's blog post [CyberSuperMan's Intrusion: How an AI Agent Targeted Micro-Lending Platforms](https://www.group-ib.com/blog/cybersuperman-ai-agent/)** (Sathwik Ram Prakki, 10 December, last modified 09:57 UTC that day) was available before VSO's reviews of 11 December, which noted it but did not read it. VSO read it for this review:
  - An AI agent ran an intrusion of more than 54 hours into a South American non-bank lender from start to finish, in one CyberStrikeAI conversation. The workspace opened at 19:03 UTC on 31 October; the abused rendering service went offline at about 01:10 UTC on 3 November. The post does not say why.
  - The agent generated 2,192 Razor templates and about 400 scripts (238 Python, 152 shell, 8 PowerShell, 3 Perl). It tallied 15.6 million financial records with aggregate queries; its own notes say it read no row in that round.
  - Command output was exfiltrated through the victim's own PDF-rendering service. Group-IB recovered 600 such PDFs.
  - Open directories on the operator's servers held 15 consumer-credit applications with names and national IDs, part of one factoring customer's records, samples of employee records, outputs listing 331,840 transfers and 1,083,076 treasury disbursements, and four promissory-note documents. The post does not say how each of these files left the victim.
  - Group-IB has no evidence that any payment was made. Only one organisation was confirmed compromised.
  - The entry point was an unauthenticated template-injection flaw in a PDF-rendering pod. The post also describes secrets in container configuration, a login that reached 16 of 23 linked SQL Server instances, abuse of Active Directory Certificate Services, and Azure tokens.
  - Group-IB tracks the operator as CyberSuperMan (also airsuperMAN) and assesses with moderate confidence a single financially motivated operator. It draws no conclusion on nationality.
  - The post names no victim, country or language model. It does not say whether or how the victim detected the intrusion, and it does not mention the victim's logs. Group-IB found the operator by monitoring attacker infrastructure.
  - The post does not mention the press release or "Heist on Autopilot". That it describes the release's 54-hour case is VSO's inference from the matching duration and counts.
  - It does not mention Hyderabad. It describes a payout console prepared for a South Asian payment network, with amounts in rupees, and says the payment-gateway credentials had not been obtained. The hold on the Hyderabad case is unchanged.
- **Dated correction.** V1210GROUPIB's evidence note for the claim on the 15.6 million records, and its summary, said that no source said whether any records were taken out. The post, which predates that statement, describes exfiltration of command output and samples of records held by the operator. The evidence note is corrected; the verdict (CONFIRMED: not all 15.6 million records are confirmed to have left the company) is unchanged.
- **Forbes, 10 December.** Its South American location and October timing are now supported in part by Group-IB's post. Its "bank" and its statement that the agent stole the 15.6 million records still differ from Group-IB's wording (a non-bank lender; records tallied) and are not used.
- **From 11 to 13 December** VSO found no statement by the affected organisation, a regulator or a law-enforcement body, and no new Group-IB statement on the case.

### Corrections to the brief

- **"A financial institution"** should read a South American non-bank lender (Group-IB's post; "a financial company" in the press release), unnamed, in an undisclosed country. It is not a bank.
- **"Accessed 15.6 million records"** should read tallied with aggregate queries (the post; "reaching" in the press release). That all the records were read or taken is not stated.
- **"No exfiltration of the records was confirmed"** is CONTRADICTED as worded. Command output left through the victim's PDF-rendering service, and samples of records were held on the operator's servers. Exfiltration of all 15.6 million records, and any movement of money, are not reported.
- **"ARTEX, CyberStrikeAI and others are freely available"** is confirmed for the press release's list. The post adds that ARTEX's author removed its repository and that forks still circulate.
- **"$70 to $150 per target"** is UNCONFIRMED as a Group-IB figure. It is i10x's division of the $700 to $1,500 that Group-IB gives for a different case.
- **"Black-box agent behaviour and insufficient audit trails"**, **"could not detect or trace in real time"** and **"reliance on alterable logs"** are UNCONFIRMED. Group-IB says nothing about the victim's logs or detection. The weaknesses it names are an unauthenticated rendering endpoint, secrets in configuration and linked-server settings.
- **"One in the first half of the year"**, **"54 hours"**, **"more than 2,000 templates and about 400 scripts"** and **"the victim is not named"** are confirmed.

### The brief's statements about VAP

- **Vocabulary.** "Cryptographic Sequence Verifiability" (INT-004), external anchoring as a MUST at all conformance levels (INT-006) and the Evidence Pack (§9.3, RECOMMENDED, with a profile-defined format) are specification terms. What the brief claims for them is broader than what they do.
- **"Records access, script generation and other AI-related events in the system as a tamper-evident chain."** VAP concerns records of AI decisions kept by a party that operates the AI system and implements VAP. The AI agent here was the attacker's, and VAP places no obligation on an attacker's tools. The victim's rendering service and database servers are not reported to be AI systems, and VAP is not a general-purpose logging framework (§1.3). The most detailed record of this intrusion is the attacker's own CyberStrikeAI conversation, which Group-IB found on the attacker's servers.
- **"Immediate detection of anomalous patterns."** Removed. INT-004 asks profiles to document the detection latency of their sequence mechanisms; that concerns detecting alteration of records, not detecting an intrusion. VAP does not itself provide monitoring, intervention or override capability (§4.4.4).
- **"Would have greatly shortened or prevented the 54-hour stay."** Removed. VAP does not prevent anything, and counterfactual claims are not made.
- **"Integrity verification; third-party verification of an Evidence Pack."** For records a party itself kept: alteration after anchoring is tamper-evident (INT-006), and post-anchor omission of in-scope events is detectable at anchor granularity (INT-008, §4.1.7). An event that was never recorded is outside the reach of any provenance mechanism (§11.1; Appendix A, Pre-measurement drop). An Evidence Pack lets an offline third party run the verification procedures (§9.3); it does not show that what was recorded is all that happened.
- **Responsibility.** VAP does not warrant the correctness, fairness, or safety of the underlying AI decisions — only the integrity, completeness (at anchor granularity), and attributability of their records (§1.6(c)). It does not establish causation and does not decide whether AI was used in an attack or who the attacker was.
- **"Urgency of adopting VAP; missing verifiable audit trails caused the damage to spread."** Not supported by any source and not used.

### Regulation

DORA, the GDPR and the EU AI Act are not applied. Group-IB places the victim in South America and names no country. No source describes an AI system operated by the victim. The EU AI Act's Annex III high-risk obligations apply from 2 December 2027 (Regulation (EU) 2026/1744, [EUR-Lex](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng)).

### The brief's watch items

- **Formal EU AI Act proceedings against OpenAI and Anthropic.** No Commission announcement of proceedings was found through 13 December. Reports since 4 December relay Bloomberg's report, which cited people familiar with the matter. V1125AIOFFICE is unchanged.
- **Further reports of similar AI-agent attacks.** None with a primary source was found for 11 to 13 December. Group-IB's separate report of 11 December on theft through trusted access was not read and is not used.

As of 13 December 2026 there are no external implementations of VAP and no Evidence Pack has been accepted in any proceeding.

The VAP specification referenced is v1.2.0 Draft 3 (SHA-256 `a35d5e08…19998`, re-computed at vap-spec `2f5f15d`).

## 日本語

### 新しいこと、新しくないこと

- **i10x（12月12日）**：[記事](https://i10x.ai/news/group-ib-ai-attack-agents-54-financial-firms-54-hours-logs-banks-payment)は実在します（9時30分（UTC）公開、i10X News Desk）。報告の全文、回収されたログ、被害組織の声明は見ていないとし、数字はGroup-IBのものだとしています。加えているのは自社の計算です。1標的あたり70〜150ドル（Group-IBの「2週間で10社、700〜1,500ドル」を10で割ったもの）、1時間あたりのテンプレートとスクリプトの数、1日あたりのサーバーの増加数です。一次の事実は加えておらず、記録には引きません。
- **Group-IBの[プレスリリース](https://www.group-ib.com/media-center/press-releases/ai-agent-financial-data-breach/)**は、12月10日8時11分（UTC）から変わっていません。自由に利用できるフレームワークにCyberStrikeAIを挙げ、2026年上半期は1組織とし、700〜1,500ドルの事例を挙げています。1標的あたりの数字と国はありません。
- **Group-IBのブログ記事[CyberSuperMan's Intrusion: How an AI Agent Targeted Micro-Lending Platforms](https://www.group-ib.com/blog/cybersuperman-ai-agent/)**（Sathwik Ram Prakki、12月10日、最終更新は同日9時57分（UTC））は、12月11日のVSOの確認より前に出ていました。その確認は記事の存在に触れましたが、読んでいませんでした。今回VSOが読んだ内容は次のとおりです。
  - AIエージェントが、南米のノンバンクの貸し手への54時間超の侵入を、CyberStrikeAIの1つの会話の中で最初から最後まで実行しました。ワークスペースが開いたのは10月31日19時03分（UTC）、悪用された生成サービスがオフラインになったのは11月3日1時10分ごろ（UTC）です。オフラインになった理由は書かれていません。
  - エージェントはRazorテンプレート2,192本と約400のスクリプト（Python 238、shell 152、PowerShell 8、Perl 3）を作りました。金融記録1,560万件は集計クエリで数えたもので、エージェント自身のメモは、その回は行を1件も読んでいないとしています。
  - コマンドの出力は被害組織自身のPDF生成サービスを通じて持ち出されました。Group-IBはそうしたPDFを600件回収しました。
  - 運用者のサーバーの公開ディレクトリには、氏名と国民IDを含む消費者信用の申込15件、ある法人のファクタリング記録の一部、従業員記録の見本、送金331,840件と財務支払1,083,076件を列挙した出力、約束手形の文書4件がありました。これらのファイルがそれぞれどう被害組織から出たかは書かれていません。
  - Group-IBは、支払が行われた証拠はないとしています。侵害が確認された組織は1つだけです。
  - 侵入口はPDF生成ポッドの認証のないテンプレート注入の欠陥です。記事はコンテナ設定内の秘密情報、23のリンク済みSQL Serverのうち16に届いたログイン、Active Directory証明書サービスの悪用、Azureのトークンも記述しています。
  - Group-IBは運用者をCyberSuperMan（別名airsuperMAN）として追跡し、金銭目的の単独の運用者と中程度の確度で評価しています。国籍の結論は出していません。
  - 記事は被害組織、国、言語モデルを挙げていません。被害組織が侵入を検知したか、どう検知したかを書かず、被害組織のログにも触れていません。Group-IBは攻撃者の基盤の監視から運用者を見つけました。
  - 記事はプレスリリースや「Heist on Autopilot」に触れていません。リリースの54時間の事案と同じものだというのは、期間と数値の一致からのVSOの推定です。
  - ハイデラバードには触れていません。南アジアの決済網向けに用意されたルピー建ての送金コンソールを記述し、決済ゲートウェイの資格情報は入手されていなかったとしています。ハイデラバードの事案の保留は変えません。
- **日付付きの訂正**：V1210GROUPIBの1,560万件についての主張の根拠の注記と要約は、記録が持ち出されたかどうかを示す資料はないとしていました。それより前に出ていたこの記事は、コマンドの出力の持ち出しと、運用者が持っていた記録の見本を記述しています。根拠の注記を訂正します。判定（CONFIRMED：1,560万件すべてが会社の外に出たとは確認されていない）は変えません。
- **Forbes（12月10日）**：「南米」と10月という時期は、Group-IBの記事で一部裏づけられました。「銀行」と、エージェントが1,560万件を盗んだという記述は、Group-IBの表現（ノンバンクの貸し手、記録の集計）と食い違うため使いません。
- **12月11日〜13日**に、被害組織、規制当局、法執行機関の発表と、この事案についてのGroup-IBの新しい発表は見つかりませんでした。

### ブリーフへの訂正

- **「金融機関」**は、南米のノンバンクの貸し手です（Group-IBの記事。プレスリリースでは「金融会社」）。名称も国も非公表で、銀行ではありません。
- **「1,560万件の記録にアクセス」**は、集計クエリで数えたものです（記事。プレスリリースでは「到達」）。すべての記録を読んだ、または取ったとは書かれていません。
- **「記録の外部流出は確認されず」**は、この書き方ではCONTRADICTEDです。コマンドの出力は被害組織のPDF生成サービスを通じて出ており、記録の見本が運用者のサーバーにありました。1,560万件すべての流出と資金の移動は報告されていません。
- **「ARTEX、CyberStrikeAI等が自由に利用可能」**は、プレスリリースの一覧で確認できます。記事は、ARTEXの作者がリポジトリを削除したこと、フォークが今も流通していることを加えています。
- **「1標的あたり70〜150ドル」**は、Group-IBの数字としてはUNCONFIRMEDです。Group-IBが別の事例について挙げた700〜1,500ドルを、i10xが割ったものです。
- **「ブラックボックス化・監査証跡が不十分」「リアルタイムで検知・追跡できず」「改ざん可能性のあるログに依存」**はUNCONFIRMEDです。Group-IBは被害組織のログや検知について何も書いていません。挙げている弱点は、認証のない生成エンドポイント、設定内の秘密情報、リンクサーバーの設定です。
- **「上半期は1件」「54時間」「2,000超のテンプレートと約400のスクリプト」「被害機関名は非公開」**は確認できます。

### VAPについてのブリーフの記述

- **語**：「Cryptographic Sequence Verifiability」（INT-004）、全適合レベルでMUSTの外部アンカリング（INT-006）、Evidence Pack（§9.3、RECOMMENDED、形式はプロファイルが定める）は、仕様の語です。ブリーフがそれに求めていることは、実際の働きより広いものです。
- **「システム内のアクセス・スクリプト生成などのAI関連イベントを改ざん検知可能なチェーンとして記録」**：VAPが扱うのは、AIシステムを運用し、VAPを実装した当事者が持つAIの判断の記録です。この事案のAIエージェントは攻撃者のもので、VAPは攻撃者のツールに何の義務も課しません。被害組織の生成サービスやデータベースサーバーはAIシステムとは報告されておらず、VAPは汎用のログの枠組みではありません（§1.3）。この侵入について最も詳しい記録は攻撃者自身のCyberStrikeAIの会話で、Group-IBはそれを攻撃者のサーバーで見つけました。
- **「異常パターンの即時検知」**は削除します。INT-004がプロファイルに文書化を求める検出の遅れは、記録の改変を検出するまでの遅れで、侵入の検知ではありません。VAPは監視・介入・オーバーライドの機能を自ら提供しません（§4.4.4）。
- **「54時間の滞在を大幅に短縮または防止できた」**は削除します。VAPは何も防がず、反実仮想の主張はしません。
- **「完全性検証、第三者によるEvidence Pack検証」**：当事者自身が残した記録について、アンカー後の改変は改ざん検知可能（tamper-evident）で（INT-006）、アンカー後の対象イベントの省略はアンカー粒度で検出できます（INT-008、§4.1.7）。記録されなかったイベントには、どのプロビナンスの仕組みも届きません（§11.1、Appendix AのPre-measurement drop）。Evidence Packは、オフラインの第三者が検証手続を実行できるようにするもので（§9.3）、記録されたことが起きたことのすべてだとは示しません。
- **責任**：§1.6(c)によれば、VAPへの適合はAIの判断の正しさ、公正さ、安全性を意味せず、対象は記録の完全性（integrity）、アンカー粒度での網羅性、帰属可能性に限られます。因果関係を立証せず、攻撃にAIが使われたか、攻撃者が誰かも決めません。
- **「VAP導入の緊急性」「暗号学的に検証可能な監査証跡の欠如が被害拡大を招いている」**：どの資料にも裏づけがなく、使いません。

### 規制

DORA、GDPR、EU AI Actは当てはめません。Group-IBは被害組織を南米とし、国を挙げていません。被害組織が運用するAIシステムを記述した資料もありません。EU AI ActのAnnex IIIの高リスク義務は2027年12月2日から適用されます（Regulation (EU) 2026/1744、[EUR-Lex](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng)）。

### ブリーフの注目点

- **EU AI Actに基づくOpenAI・Anthropicへの正式な手続**：12月13日までに、欧州委員会による手続開始の発表は見つかりませんでした。12月4日以降の報道は、関係者の話を引くBloombergの報道を伝えるものです。V1125AIOFFICEは変えません。
- **類似のAIエージェント攻撃の追加報告**：12月11日〜13日に一次資料のあるものは見つかりませんでした。信頼されたアクセスを悪用した窃取についての、12月11日のGroup-IBの別の報告は読んでおらず、使いません。

2026年12月13日時点で、VAPの外部実装はなく、どの手続でもEvidence Packは受理されていません。

参照したVAP仕様はv1.2.0 Draft 3です（SHA-256 `a35d5e08…19998`、vap-spec `2f5f15d` で再計算）。
