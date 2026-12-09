# Uber's driver-data breach through Fireworks AI, and US banks' AI-agent liability terms — source review

- Review date / 確認日: **2026-12-09 (Asia/Tokyo)**
- Scope / 対象: **A 9 December 2026 monitoring brief reporting a lawsuit against Uber over a breach at its AI vendor, and US banks shifting liability for customers' AI agents with a California investigation, together with a verification report on that brief**
- Record decision / 登録判断: **one new record**, V1009UBER (PUBLISH WITH CORRECTIONS); **dated follow-ups** on V1024FIREWORKS and V1027USBANKS. The bank terms are DO-NOT-PUBLISH-AS-NEW; a California investigation is on HOLD.

Disclosure: this review was prepared with Claude, a model made by Anthropic. Anthropic is not a party to either item.

## English

The brief's first item is not covered by an existing record. V1024FIREWORKS covers Fireworks AI's second intrusion and V1102NOTION a customer's disclosure; Uber's notice of 10 November had not been reviewed. It is recorded as a new record, V1009UBER, in the same way as V1102NOTION. The verification report proposed adding it as a follow-up to the Fireworks record; VSO records it separately because Uber's dates fit Fireworks' first incident rather than the second, which V1024FIREWORKS covers, and because a customer's notice is a separate primary source. The second item repeats V1027USBANKS (verified 1 November); it adds no new primary fact about the terms, and two dated follow-ups are added to that record.

### Uber and Fireworks AI (V1009UBER)

Sources read: the California Attorney General's [listing](https://oag.ca.gov/ecrime/databreach/reports/sb24-632751) (breach date 7 October) and Uber's [sample letter](https://oag.ca.gov/system/files/Multistate%20Template%20-%20Final.pdf) of 10 November, from copies retrieved on 21 November and 6 December; Fireworks AI's [update](https://fireworks.ai/security/bulletins/october-2026-security-incident-update) (entry of 17 November); the [complaint](https://www.classaction.org/media/uber-complaint.pdf) in Radziak v. Uber Technologies, Inc. and Fireworks.AI, Inc., No. 3:26-cv-13917 (N.D. Cal.), and its [docket](https://www.pacermonitor.com/public/case/67930514/Radziak_v_Uber_Technologies,_Inc_et_al); TechCrunch, BleepingComputer and the readable part of Bloomberg Law's article of 8 December. Confirmed: a service provider told Uber on 9 October that its internal credentials had been compromised, and by 13 October Uber had determined they were used to access Uber data. An Uber spokesperson named the provider as Fireworks AI. Uber's state filings, as reported, give 149,346 people and list names, addresses, dates of birth and driver's licence numbers. Uber said its alerts for unauthorised access to its Fireworks environment did not go off because the intruders used Fireworks' internal credentials. Corrections:

- **The lawsuit was not first filed on about 8 December.** Radziak, naming both Uber and Fireworks.AI, Inc., was filed on 17 November by a Pennsylvania driver. Bloomberg Law reports a further suit by a Wisconsin driver against Uber on 8 December; whether Fireworks is a defendant and the case number were not seen. Other cases reported by secondary sources were not checked, and VSO did not establish which case came first. All claims in these suits are untested allegations.
- **Which breach.** Fireworks' update of 17 November describes two separate incidents: 3 August to 7 October 2026 (stolen Fireworks credentials and a vulnerability in one of its services) and 23 to 30 October (development machines at a third-party cloud provider, used to reach part of its production systems). Uber's dates fall within the first and precede the second; neither company links Uber's data to either. BleepingComputer's account tying Uber's breach to the 24 October incident does not fit Uber's own dates. The brief's "multiple breaches around October" leaves this open.
- **The data.** Names, addresses, dates of birth and driver's licence numbers are reported from Uber's filings. That images of driver's licences were taken is alleged in the complaints; VSO did not find it in an Uber document it could read.
- **"AI agent vendor"** is Bloomberg Law's headline wording. The complaint describes Fireworks as providing infrastructure and tools for building, deploying and running AI models. No source describes the intrusion as an AI agent's action. The case is recorded because the vendor is an AI inference and training platform, as with V1024FIREWORKS and V1102NOTION.
- **"No tamper-evident audit trail, so access could not be checked afterwards"** is UNCONFIRMED in its first part (no source says what records existed; non-publication is not evidence of absence) and CONTRADICTED in its second: Uber established that the credentials were used to access its data and gave a breach date, and Fireworks says Unit 42 has completed its forensic investigation of the first incident.
- **GDPR** is not applied. The notices were filed with US state attorneys general, the complaint's class is people in the United States, and no source says data of people in the EU was involved.

A dated follow-up on V1024FIREWORKS records Fireworks' update of 17 November, which gives the second incident as 23 to 30 October, reaching part of production systems and affecting account and billing information for all accounts created before 30 October. Area: security of AI development platforms and credential paths; questions T1, T3, T5.

### US banks (V1027USBANKS)

DO-NOT-PUBLISH-AS-NEW for the bank terms. Reuters' article of 7 December ([as republished by The Star](https://www.thestar.com.my/tech/tech-news/2026/12/07/us-banks-face-pushback-on-efforts-to-shift-liability-for-ai-agents-to-consumers); reuters.com could not be retrieved) exists and matches the brief's headline, but the terms are not December changes: JPMorgan amended its agreement in October, Wells Fargo's revised agreement took effect on 24 November, Bank of America added a web page in November and Citi updated its terms "recently". Two dated follow-ups are added:

- **Wells Fargo's own text.** The [online access agreement](https://www.wellsfargo.com/online-banking/online-access-agreement/) in the version effective 24 November has a section 15 on third-party AI agents: use is at the customer's own risk, agent-initiated transactions are treated as the customer's, the bank has no obligation to investigate an agent's instructions and does not monitor agent activity, and customers are asked to keep evidence that they revoked an agent's access. Several provisions are qualified by applicable law.
- **California.** Rohit Chopra is Secretary of the [Business and Consumer Services Agency](https://bcsa.ca.gov/about/), which includes the Department of Financial Protection and Innovation; he is not the DFPI's commissioner. Reuters reports that he said in an interview that his office is closely tracking how banks amend these terms. VSO found no agency document opening an investigation. **HOLD** for "California is investigating": it is recorded only as a reported statement in the follow-up.

Further corrections:

- **"Agents' decisions are a black box and there is no audit trail of actions beyond their authorisation"** is UNCONFIRMED; no source says so. The Wells Fargo terms ask the customer, not the agent's provider, to keep records of revocation.
- **Regulation E.** Reuters' "$500 in most cases" is a simplification; under [12 CFR 1005.6](https://www.consumerfinance.gov/rules-policy/regulations/1005/6/) the limit depends on when the consumer gives notice. How Regulation E applies to credentials given to an AI agent is not settled by the text, as V1027USBANKS already records. VSO does not assess whether any bank's terms comply.
- **"Consistent with the EU AI Act's six-month log retention for high-risk systems"** is removed. Article 19(1) and Article 26(6) of Regulation (EU) 2024/1689 apply to providers and deployers of high-risk AI systems placed on the market or used in the EU, and the Annex III obligations are deferred to 2 December 2027 by Regulation (EU) 2026/1744. No basis is given for applying them to US banks' terms for US customers.

### The brief's watch item

The brief lists formal EU proceedings against OpenAI and Anthropic as something to watch. VSO found no Commission announcement in searches on 9 December (Japan time); secondary sites still trace the story to Bloomberg's report of 4 December. V1125AIOFFICE is unchanged.

### The brief's statements about VAP

- **"VAP's recording requirements (actor, input, operation, result)"** broadly match the Provenance Layer's abstract data model (§4.2.2: actor, input, context, action, outcome). Those are records of an AI system's decisions, kept by the party that operates it. Nothing in either item was recorded under VAP, and an intruder's use of a vendor's credentials is not such a decision.
- **"Merkle batching and external anchoring for tamper detection"** is accurate for records a party anchors (INT-006): alteration after anchoring is tamper-evident.
- **"Omission detection with the Completeness Invariant (INT-008)"** needs its limit: INT-008 makes post-anchor omission and split-view presentation detectable at anchor granularity. It does not by itself reveal an event that was never included in an anchored batch, and events never measured are outside the framework (Appendix A, Pre-measurement drop).
- **"Would have allowed immediate identification and containment of the unauthorised access"** is removed. It is a counterfactual, and VAP provides no monitoring, intervention or override capability (§4.4.4); it does not prevent, block or intercept any behaviour.
- **"VAP's causal traceability (input → decision → result)"**: "causal traceability" is not a defined component. The Traceability Layer requires that causal relationships between events can be expressed (TRC-001).
- **"Recorded in a form that cannot be altered"** should read tamper-evident.
- **"Would have objectively proved deviation from the authorised scope and clarified the division of responsibility"** is removed. VAP does not warrant the correctness, fairness or safety of the underlying AI decisions, only the integrity, completeness (at anchor granularity) and attributability of their records (§1.6(c)); courts and authorities evaluate evidence. An agent that logs in with a customer's credentials and is not detected appears in a bank's records as the customer.
- **"Urgency of adopting VAP … lawsuits and loss of trust are becoming routine"** is a generalisation from two items and is not used.

As of 9 December 2026 there are no external implementations of VAP and no Evidence Pack has been accepted in any proceeding.

The VAP specification referenced is v1.2.0 Draft 3 (SHA-256 `a35d5e08…19998`, re-computed at vap-spec `ee5f3d7`).

## 日本語

ブリーフの1件目は、既存の記録の範囲に入っていません。V1024FIREWORKSはFireworks AIの2回目の侵入を、V1102NOTIONは顧客企業の公表を記録したもので、Uberの11月10日の通知はまだ確認していませんでした。V1102NOTIONと同じ扱いで、新しい記録V1009UBERとします。検証報告はFireworksの記録への続報として加えることを提案していましたが、Uberの日付はV1024FIREWORKSが扱う2つ目ではなく1つ目のインシデントに合うこと、顧客企業の通知はそれ自体が別の一次情報であることから、別の記録にしました。2件目はV1027USBANKS（11月1日検証）の再掲で、規約について新しい一次事実はありません。この記録に日付つきの続報を2つ加えます。

### UberとFireworks AI（V1009UBER）

読んだ資料：カリフォルニア州司法長官の[掲載](https://oag.ca.gov/ecrime/databreach/reports/sb24-632751)（侵害の日付は10月7日）と、Uberの11月10日付の[通知文の見本](https://oag.ca.gov/system/files/Multistate%20Template%20-%20Final.pdf)（11月21日と12月6日に取得された写し）、Fireworks AIの[更新](https://fireworks.ai/security/bulletins/october-2026-security-incident-update)（11月17日の記載）、Radziak v. Uber Technologies, Inc. and Fireworks.AI, Inc., No. 3:26-cv-13917（カリフォルニア北部地区）の[訴状](https://www.classaction.org/media/uber-complaint.pdf)と[事件記録](https://www.pacermonitor.com/public/case/67930514/Radziak_v_Uber_Technologies,_Inc_et_al)、TechCrunch、BleepingComputer、Bloomberg Law の12月8日の記事のうち読める部分。確認できたこと：ある委託先が10月9日、内部の認証情報が侵害されたとUberに伝え、Uberは10月13日までに、それがUberのデータへのアクセスに使われたと確認しました。Uberの広報担当者は委託先をFireworks AIと明かしました。報道によれば、Uberの州への届出は14万9,346人とし、氏名、住所、生年月日、運転免許証番号を挙げています。Uberは、Fireworks上の自社環境への不正アクセスの警報が、侵入者がFireworksの内部の認証情報を使ったために作動しなかったとしています。訂正は次のとおりです。

- **最初の提訴は12月8日ごろではありません。** UberとFireworks.AI, Inc.の両方を被告とするRadziak事件は、11月17日にペンシルベニア州のドライバーが提起しました。Bloomberg Lawは、12月8日にウィスコンシン州のドライバーがUberを提訴したと報じていますが、Fireworksが被告に含まれるかと事件番号は確認できていません。二次資料が挙げるほかの訴訟は確認しておらず、どれが最初の訴訟かも確かめていません。訴訟の主張はすべて未審理です。
- **どの侵害か。** Fireworksの11月17日の更新は、2つの別々のインシデントを示しています。2026年8月3日から10月7日まで（盗まれたFireworksの認証情報と同社のサービスの脆弱性）と、10月23日から30日まで（第三者のクラウド事業者にある開発用マシンを経由し、本番システムの一部に到達）です。Uberの日付は前者の期間内にあり、後者より前ですが、Uberのデータをどちらかに結び付けた会社はありません。Uberの侵害を10月24日のインシデントと結び付けるBleepingComputerの記述は、Uber自身の日付と合いません。ブリーフの「10月頃に複数のセキュリティ侵害」は、この点を決めていません。
- **データ。** 氏名、住所、生年月日、運転免許証番号は、Uberの届出の内容として報じられています。運転免許証の画像が取られたというのは訴状の主張で、VSOが読めたUberの文書には見当たりません。
- **「AIエージェントのベンダー」**はBloomberg Lawの見出しの表現です。訴状はFireworksを、AIモデルを構築・展開・実行するための基盤とツールの提供者と記述しています。侵入をAIエージェントの行為とする資料はありません。本件を記録するのは、ベンダーがAIの推論・学習基盤であるためで、V1024FIREWORKS、V1102NOTIONと同じです。
- **「改ざん検知可能な監査証跡がなく、アクセス経緯を事後に検証することが困難だった」**は、前半がUNCONFIRMED（どのような記録があったかを述べた資料はなく、公表されていないことは記録がなかった証拠ではない）、後半がCONTRADICTEDです。Uberは認証情報が自社のデータへのアクセスに使われたことを確認して侵害の日付を示し、Fireworksは1つ目のインシデントについてUnit 42がフォレンジック調査を終えたとしています。
- **GDPR**は当てはめません。通知は米国の州司法長官に届け出られ、訴状の集団は米国内の人で、EU域内の人のデータが含まれるとする資料はありません。

V1024FIREWORKSには、Fireworksの11月17日の更新を日付つきの続報として記録します。2つ目のインシデントの期間を10月23日から30日までとし、本番システムの一部に到達し、10月30日より前に作られたすべてのアカウントのアカウント情報と課金情報が影響を受けたとしています。区分は「AI 開発基盤と資格情報経路のセキュリティ」、問いはT1、T3、T5です。

### 米国の銀行（V1027USBANKS）

銀行の規約はDO-NOT-PUBLISH-AS-NEWです。Reutersの12月7日の記事（[The Starの転載](https://www.thestar.com.my/tech/tech-news/2026/12/07/us-banks-face-pushback-on-efforts-to-shift-liability-for-ai-agents-to-consumers)で確認。reuters.comは取得できなかった）は実在し、見出しもブリーフと一致しますが、規約は12月の改定ではありません。JPMorganは10月に規約を改定し、Wells Fargoの改定規約は11月24日に発効し、Bank of Americaは11月にウェブページを加え、Citiは「最近」規約を更新しています。日付つきの続報を2つ加えます。

- **Wells Fargo自身の文面。** 11月24日発効の版の[オンラインアクセス規約](https://www.wellsfargo.com/online-banking/online-access-agreement/)は、第15条で第三者のAIエージェントを扱っています。利用は顧客自身の責任とし、エージェントが始めた取引を顧客のものとみなし、銀行はエージェントの指示を調べる義務を負わず、エージェントの活動を監視しないとし、顧客にはエージェントのアクセスを取り消した証拠を残すよう求めています。いくつかの規定には、適用法による留保が付いています。
- **カリフォルニア州。** Rohit Chopra氏は、金融保護・イノベーション局（DFPI）を傘下に置く[ビジネス・消費者サービス庁](https://bcsa.ca.gov/about/)の長官で、DFPIの局長ではありません。Reutersは、同氏がインタビューで、各行による規約の改定を注視していると述べたと報じています。調査の開始を示す同庁の文書は見つかりませんでした。「カリフォルニア州が調査している」は**HOLD**とし、続報には報じられた発言としてだけ記録します。

ほかの訂正は次のとおりです。

- **「エージェントの意思決定がブラックボックスで、認可範囲を超えた行動の監査証跡が不在」**はUNCONFIRMEDです。そう述べた資料はありません。Wells Fargoの規約が取消の記録を残すよう求めている相手は、エージェントの提供者ではなく顧客です。
- **Regulation E。** Reutersの「多くの場合500ドル」は簡略化した説明で、[12 CFR 1005.6](https://www.consumerfinance.gov/rules-policy/regulations/1005/6/)では上限は消費者が通知した時期によって変わります。AIエージェントに渡した認証情報にRegulation Eがどう当てはまるかが条文から決まらないことは、V1027USBANKSに記録済みです。VSOは、各行の規約が適合するかを評価しません。
- **「EU AI Actの高リスクシステムのログ義務（6か月保持）とも整合」**は削除します。Regulation (EU) 2024/1689の第19条(1)と第26条(6)は、EU域内で市場に出され、または使われる高リスクAIシステムの提供者と導入者に課される義務で、附属書IIIの義務はRegulation (EU) 2026/1744により2027年12月2日に延期されています。米国の銀行の米国の顧客向けの規約に当てはめる根拠は示されていません。

### ブリーフの注視項目

ブリーフは、EUによるOpenAIとAnthropicへの正式な手続を注視項目に挙げています。日本時間12月9日の検索で、欧州委員会の発表は見つかりませんでした。二次サイトの記述は、いまも12月4日のBloombergの報道にさかのぼります。V1125AIOFFICEは変えません。

### ブリーフのVAPについての記述

- **「VAPの記録要件（実行主体・入力・操作・結果）」**は、Provenance Layerの抽象データモデル（§4.2.2：actor、input、context、action、outcome）におおむね対応します。これはAIシステムの判断の記録で、そのシステムを運用する当事者が残すものです。どちらの事案でもVAPのもとで記録されたものはなく、侵入者がベンダーの認証情報を使ったことはそうした判断ではありません。
- **「Merkleバッチング・外部アンカーによる改ざん検知」**は、当事者がアンカーした記録については正しい記述です（INT-006）。アンカー後の改変は改ざん検知可能（tamper-evident）です。
- **「Completeness Invariant（INT-008）で省略検出を可能にし」**には限定が要ります。INT-008は、アンカー後の欠落と相手によって異なる内容を見せること（split-view）を、アンカーの単位で検出できるようにします。一度もアンカー済みのバッチに入らなかったイベントはINT-008だけでは明らかにならず、計測されなかったイベントは枠組みの外にあります（Appendix AのPre-measurement drop）。
- **「ベンダー経由の不正アクセスを即時特定・封じ込め可能だった」**は削除します。反実仮想であり、VAPは監視・介入・オーバーライドの機能を持ちません（§4.4.4）。どのような振る舞いも防止・遮断・阻止しません。
- **「VAPの因果トレーサビリティ（入力→決定→結果）」**：「因果トレーサビリティ」という構成要素は定義されていません。Traceability Layerは、イベント間の因果関係を表現できることを求めています（TRC-001）。
- **「改ざん不可能な形で記録」**は、改ざん検知可能（tamper-evident）と書くべきです。
- **「認可範囲逸脱を客観的に立証し、責任分界を明確化できた」**は削除します。VAPが保証するのは記録の完全性、網羅性（アンカーの単位で）、帰属性だけで、元のAIの判断の正しさ、公正さ、安全性は保証しません（§1.6(c)）。証拠を評価するのは裁判所と当局です。顧客の認証情報でログインし、検知されなかったエージェントは、銀行の記録には顧客として残ります。
- **「VAP導入の緊急性……訴訟・信頼喪失が日常化」**は2件からの一般化で、使いません。

2026年12月9日の時点で、VAPの外部実装はなく、どの手続でもEvidence Packは受理されていません。

参照したVAP仕様はv1.2.0 Draft 3（SHA-256 `a35d5e08…19998`、vap-spec `ee5f3d7` で再計算）です。
