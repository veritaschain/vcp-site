# Singapore's joint advisory on ARTEX, a follow-up on Orlando Health, and the attacks in China repeated — source review

- Review date / 確認日: **2026-12-28 (Asia/Tokyo), second review of the day**
- Scope / 対象: **A 27 December 2026 monitoring brief with three items, together with a verification report on that brief**
- Record decision / 登録判断: **one new record, V1227SPFCSA, PUBLISH WITH CORRECTIONS**. Orlando Health is **DO-NOT-PUBLISH-AS-NEW**, and V1220ORLANDOHEALTH gains one dated follow-up. The attacks through China's bank-enterprise direct connections are **DO-NOT-PUBLISH-AS-NEW**; V1224BANKLINK is unchanged.

Disclosure: this review was prepared with Claude, a model made by Anthropic. No one outside VSO has reviewed it. VSO develops VAP and VCP, which the brief discusses. The American Hospital Association's summary of an FBI report says that ARTEX works with outside language models, and names Anthropic's Claude and OpenAI's ChatGPT. No source read says which model was used in Singapore.

## English

VSO checked the register at vcp-site `8f6cb87` (143 records). It held Orlando Health and the attacks in China, both recorded within the last two days, and nothing on Singapore's advisory. On 28 December (Japan) it read in a browser: the [advisory's page](https://www.csa.gov.sg/alerts-and-advisories/advisories/ad-2026-021/) at the Cyber Security Agency of Singapore (CSA) and the full text of the attached PDF (6 pages, dated 27 December 2026, 10AM); reports by [CNA](https://www.channelnewsasia.com/singapore/data-breaches-singapore-involved-ai-enabled-tools-including-aofs-spf-csa-6738081) and [The Straits Times](https://www.straitstimes.com/singapore/recent-data-breaches-involved-use-of-ai-agentic-offensive-frameworks-such-as-artex-police-csa); [Open Government Products' report on Parking.sg](https://opengovsg.substack.com/p/parkingsg-security-incident-how-did); [CNA's report on NHG Health](https://www.channelnewsasia.com/singapore/nhg-cybersecurity-incident-personal-data-synpaxe-6735791); and [Orlando Health's Cyber Event page](https://www.orlandohealth.com/updates), at 10:16 UTC. [BleepingComputer's report on NHG Health](https://www.bleepingcomputer.com/news/security/singapore-healthcare-data-breach-impacts-11-million-people/) was read as an extract.

### Singapore's joint advisory (V1227SPFCSA, new)

- **"Confirmed the involvement of AI agents" (CONFIRMED, with limits).** The advisory's own words are that the police and CSA "have established" the use of AI-enabled tools, including agentic offensive frameworks. It describes tools that can combine models and agents. It does not describe what an agent did by itself in any incident.
- **"In particular ARTEX" (CONFIRMED as a finding about the group).** The advisory does not say in how many incidents ARTEX was used, or in which.
- **"The identities of people" (CONFIRMED).** The words are individuals "who may be linked to select attacks". No number, place, suspicion or arrest is given.
- **The five measures (CONFIRMED).** All are in the text. Preserving logs and digital evidence is in paragraph 13 and is addressed to organisations that suspect a breach.
- **"The original could not be obtained".** It can be. The CSA page and the PDF are public.
- **NHG Health.** The brief is right not to treat ARTEX as established there. The record keeps it as UNCONFIRMED and does not open a separate record for NHG Health, because the only statement about AI is the minister's "may have been".
- **Parking.sg, which the brief leaves out.** The operator names ARTEX itself, in an annex, without saying how the tool was recognised. That is the operator's statement. The advisory does not mention Parking.sg. Whether it should have a record of its own is left open.
- **Other breaches.** Reports on the advisory also mention MoneyMax, Koufu, Aspial Lifestyle and others. The advisory names none of them, and VSO has not checked them.
- **Other records.** No source connects this advisory with V1209NEMESIIS, V1124BACS, V1123CSIRTITA, V1013, V1222KCS or V1220ORLANDOHEALTH. The Straits Times mentions attacks in South Korea and Japan as background only.
- **Law.** The advisory refers to the Personal Data Protection Act. VSO does not assess whether a duty to notify arose for anyone. EU law is not applied.

### Orlando Health (V1220ORLANDOHEALTH, one follow-up)

- The brief repeats what was recorded on 27 December. "Official confirmation of AI involvement" is the hospital group's own statement, for which it gives no basis.
- Two updates dated 27 December are new. Restoration work on the health record system is under way with Epic. The day before, the group had written that an attestation would enable it to begin planning the restoration. The new updates do not mention the attestation, and the follow-up says so.

### China's direct connections (V1224BANKLINK, unchanged)

- No statement by an authority was found, and nothing that shows how the use of AI was established.
- On 28 December [Yicai](https://www.yicai.com/news/103509435.html) reported, from one unnamed person at Kingdee, that several larger customers had lost several million to tens of millions of yuan. Kingdee had not confirmed the amounts. The record continues to give the loss that two of Caixin's sources confirmed at one company. A named company, a total or a statement by an authority would be a reason to add a follow-up.

### The brief's proposals for VAP and VCP

- **"Worth taking into VCP's threat model".** Not adopted. A company's transfer order to its bank is outside VCP's scope (VCP v1.2 §1.2), as this morning's review says.
- **`Compromised Payment Instruction`** and **`Authorization–Execution Mismatch`.** These are the brief's own labels and not names in any specification. The second describes a question that candidates F9 and F11 already hold in the CHANGE-002 preparation register, unadopted. No new candidate is opened.
- **`Manual Fallback Evidence Continuity`.** Not adopted. Paper records kept while a hospital's systems are down are not records of an AI system's decisions (§1.3).
- **`Post-Compromise Recovery Attestation`.** Not adopted. A consultant's finding that a network is clean is not an Evidence Pack (§9.3), and v1.2 disclaims any warranty of safety even for the AI decisions it records (§1.6). The question of whether a statement about a remedy is tied to an observation that it took effect is candidate F8.
- **"Instruction, approval, execution and settlement have to be verified independently".** This is a sound principle for payments. It is not a requirement of VAP or VCP.
- The brief says that its proposals do not demonstrate any effect of the current specifications. That is correct.

### Where this review departs from the verification report

- It judged "confirmed" CONTRADICTED, from copies of press reports that use "involved" and "revealed". The advisory's first sentence says "have established". VSO records CONFIRMED.
- It left the preservation of digital evidence unconfirmed, because it could not open the PDF. The text is in paragraph 13.
- It found no update by Orlando Health after 26 December and proposed no follow-up. There are two, dated 27 December.
- It put the ID as V1227SGSPFCSA. VSO uses V1227SPFCSA.
- It listed other affected companies from secondary sources. VSO names them only here, as not checked.

The VAP specification referenced is v1.2.0 Draft 3 (SHA-256 `a35d5e08…19998`, re-computed at vap-spec `283cd47`). VCP v1.2 is at vcp-spec `1671474`. No specification text is changed. Historical `excluded_counts` are not changed.

## 日本語

VSOは登録簿（vcp-site `8f6cb87`、143件）を確認しました。Orlando Healthと中国の攻撃は、どちらもこの2日以内に記録済みで、シンガポールの勧告の記録はありませんでした。日本時間12月28日に、次の資料をブラウザで読みました。シンガポール・サイバーセキュリティ庁（CSA）の[勧告のページ](https://www.csa.gov.sg/alerts-and-advisories/advisories/ad-2026-021/)と、添付されたPDFの全文（6ページ、2026年12月27日午前10時付）、[CNA](https://www.channelnewsasia.com/singapore/data-breaches-singapore-involved-ai-enabled-tools-including-aofs-spf-csa-6738081)と[The Straits Times](https://www.straitstimes.com/singapore/recent-data-breaches-involved-use-of-ai-agentic-offensive-frameworks-such-as-artex-police-csa)の記事、[Parking.sgについてのOpen Government Productsの報告](https://opengovsg.substack.com/p/parkingsg-security-incident-how-did)、[NHG HealthについてのCNAの記事](https://www.channelnewsasia.com/singapore/nhg-cybersecurity-incident-personal-data-synpaxe-6735791)、[Orlando Healthの「Cyber Event」のページ](https://www.orlandohealth.com/updates)（10:16 UTC）です。[NHG HealthについてのBleepingComputerの記事](https://www.bleepingcomputer.com/news/security/singapore-healthcare-data-breach-impacts-11-million-people/)は、抽出された本文で読みました。

開示：この確認メモは、AnthropicのモデルであるClaudeを使って作成しました。VSOの外部の者による確認は受けていません。ブリーフはVAPとVCPにも触れており、VSOはその両方を開発しています。FBIの報告についての米国病院協会の要約は、ARTEXは外部の言語モデルと連携するとし、AnthropicのClaudeとOpenAIのChatGPTの名前を挙げています。シンガポールでどのモデルが使われたかを述べた出典はありません。

### シンガポールの共同勧告（V1227SPFCSA、新規）

- **「AIエージェント関与を確認」（CONFIRMED、限定つき）。** 勧告自身の言葉は、警察とCSAが、エージェント型攻撃フレームワークを含むAI対応のツールの使用を「have established」（確かめた）というものです。勧告が説明しているのは、モデルやエージェントを組み合わせられるツールです。どの事案でエージェントが自ら何をしたかは述べていません。
- **「特にARTEX」（事案のまとまりについての判断としてCONFIRMED）。** 何件で、どの事案で使われたかは書かれていません。
- **「人物の身元も特定」（CONFIRMED）。** 対象は「who may be linked to select attacks」（一部の攻撃に関係する可能性のある）個人です。人数、所在、疑いの内容、逮捕の有無は示されていません。
- **5つの推奨対策（CONFIRMED）。** すべて本文にあります。ログとデジタル証拠の保全は第13項にあり、侵害が疑われる組織に向けたものです。
- **「公式掲載原文は直接取得できていない」。** 取得できます。CSAのページもPDFも公開されています。
- **NHG Health。** ARTEXの使用が確定したとは判断しない、というブリーフの扱いは適切です。記録ではUNCONFIRMEDとし、NHG Healthを単独の記録にはしません。AIについての説明が、保健相の「だったのかもしれない」という発言だけだからです。
- **ブリーフが省いたParking.sg。** 運営者自身が付録でARTEXを挙げています。どう見分けたかは述べていません。これは運営者の説明で、勧告はParking.sgに触れていません。単独の記録にするかどうかは、まだ決めていません。
- **ほかの侵害。** 勧告についての記事には、MoneyMax、Koufu、Aspial Lifestyleなども出てきます。勧告はどれも名指ししておらず、VSOは確認していません。
- **ほかの記録との関係。** この勧告をV1209NEMESIIS、V1124BACS、V1123CSIRTITA、V1013、V1222KCS、V1220ORLANDOHEALTHと結び付ける出典はありません。The Straits Timesは、韓国と日本での攻撃を背景として挙げているだけです。
- **法律。** 勧告は個人情報保護法（PDPA）に触れています。通知の義務が誰かに生じたかどうかを、VSOは評価しません。EU法は当てはめません。

### Orlando Health（V1220ORLANDOHEALTH、続報1件）

- ブリーフの内容は、12月27日に記録したものの繰り返しです。「AI関与の公式確認」は同グループ自身の説明で、根拠は示されていません。
- 12月27日付の2件の更新は新しい情報です。Epicとともに、電子カルテのシステムの復旧作業が進んでいます。前日には、証明が得られれば復旧の計画を始められるようになると書いていました。新しい更新はこの証明に触れておらず、続報にもそう書きました。

### 中国の銀企直連（V1224BANKLINK、変更なし）

- 当局の公表は見つからず、AIの使用をどう確かめたかを示すものもありませんでした。
- 12月28日、[第一財経](https://www.yicai.com/news/103509435.html)は、金蝶の匿名の内部関係者1人の話として、規模の大きい数社の顧客が数百万元から数千万元を失ったと報じました。金蝶は金額を認めていません。記録は、財新の情報源2人が認めた1社の損失のままとします。企業名、総額、当局の公表のいずれかが出れば、続報を加える理由になります。

### ブリーフのVAPとVCPへの提案

- **「VCPの脅威モデルに取り込む価値がある」。** 採りません。今朝の確認メモに書いたとおり、企業から銀行への振替指示はVCPの適用範囲の外です（VCP v1.2 §1.2）。
- **`Compromised Payment Instruction`** と **`Authorization–Execution Mismatch`。** ブリーフ独自の名前で、どの仕様にもありません。後者が表す問いは、CHANGE-002準備用登録簿の候補F9とF11（未採択）にすでにあります。新しい候補は立てません。
- **`Manual Fallback Evidence Continuity`。** 採りません。病院のシステムが止まっている間の紙の記録は、AIシステムの判断の記録ではありません（§1.3）。
- **`Post-Compromise Recovery Attestation`。** 採りません。ネットワークが健全だというコンサルタントの所見は、Evidence Pack（§9.3）ではありません。v1.2は、記録するAIの判断についても、安全性を請け合わないと明記しています（§1.6）。対処についての説明が、それが効いたという観測に結び付いているかという問いは、候補F8にあたります。
- **「指示・承認・執行・決済を独立して検証する必要がある」。** 支払の原則としては妥当です。VAPやVCPの要件ではありません。
- ブリーフは、提案が現行仕様の効果を実証したものではないと書いています。そのとおりです。

### 検証報告と異なる扱いにした点

- 「確認」をCONTRADICTEDとしていました。根拠は、「involved」「revealed」を使った報道の写しです。勧告の最初の文は「have established」と書いており、VSOはCONFIRMEDとしました。
- PDFを開けなかったため、デジタル証拠の保全を未確認としていました。本文の第13項にあります。
- Orlando Healthの12月26日より後の更新はないとし、続報を提案していませんでした。12月27日付の更新が2件あります。
- IDの案はV1227SGSPFCSAでした。VSOはV1227SPFCSAとします。
- 二次資料から、ほかの影響を受けた企業を挙げていました。VSOは、未確認のものとしてここで名前を挙げるだけにします。

参照したVAP仕様は v1.2.0 Draft 3（SHA-256 `a35d5e08…19998`、vap-spec `283cd47`で再計算）です。VCP v1.2は vcp-spec `1671474`にあります。仕様の本文は変更していません。過去の`excluded_counts`も変更していません。
