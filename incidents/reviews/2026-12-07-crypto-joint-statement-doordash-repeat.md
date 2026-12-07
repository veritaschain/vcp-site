# The OpenAI–Anthropic statement on cryptography, and DoorDash repeated again — source review

- Review date / 確認日: **2026-12-07 (Asia/Tokyo)**
- Scope / 対象: **A 7 December 2026 monitoring brief with two items (a joint statement by OpenAI and Anthropic on weaknesses in cryptography found while testing unreleased models, and DoorDash's intrusion using automated AI tools), together with a verification report on that brief**
- Record decision / 登録判断: **new record V1202CRYPTO** (PUBLISH WITH CORRECTIONS), which takes in the US agencies' statement of 2 December and the companies' statement of 5 December; **DO-NOT-PUBLISH-AS-NEW** for DoorDash (V1203DOORDASH unchanged)

Disclosure: this review was prepared with Claude, a model made by Anthropic. Anthropic is one of the two companies that made the statement on cryptography, and competes with OpenAI. Neither fact changes the verdicts below.

## English

### Statements on cryptography (V1202CRYPTO)

The primary records are the joint statement on both companies' sites ([OpenAI](https://openai.com/index/joint-statement-recent-advances-cryptography/), [Anthropic](https://www.anthropic.com/news/joint-statement-cryptography)), both read in full in Chrome on 7 December (Japan); the joint statement of ONCD, NSA and CISA of 2 December ([whitehouse.gov PDF](https://www.whitehouse.gov/wp-content/uploads/2026/12/Encryption-Statement.pdf), [nsa.gov](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/)); the [NSA's advisory](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) of the same day; and the [nine-company statement](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography) of 2 December. CISA's own page could not be retrieved.

In a separate analysis of 5 December, VSO had held the agencies' statement because it could not then retrieve the primary text. It can now, so the hold is released. The companies' statement is treated as part of the same matter, and both are recorded together as V1202CRYPTO rather than as two records.

What the brief got right: the statement exists and is dated 5 December; the companies say they separately found the weaknesses while testing unreleased models, reported them to the US government, are bringing forward their own post-quantum migration to the first half of 2027, and do not regard the findings as an immediate threat to the public.

What the brief got wrong or left out:

- The brief implies that markets fell after the statement despite its reassurance. The order is reversed. The record realised loss (3 December, Glassnode as reported by TheStreet) and the Bitstamp low of $41,666 (23:09 UTC on 4 December) came before the statement, whose Anthropic page records a last modification at 19:47 UTC on 5 December. Bloomberg reports a rebound of up to 8.3% on 6 December and dates the trigger of the sell-off to the NSA's warning of 2 December. That is Bloomberg's account; the cause of the fall is not established.
- Neither statement names the cryptography affected. The companies say the findings do not affect NIST's post-quantum standards and are unrelated to Anthropic's recent lattice cryptography papers. Cloudflare's chief executive said on X, as TechCrunch reports, that anything using RSA or elliptic-curve cryptography could be affected; that is his reading, not the companies'.
- "Reported to the US government" is the companies' statement. They do not say which agency or when, and the agencies' statement names no company. The link rests on the companies' statement that the government referred to their discoveries.
- The brief left out that the companies restricted access to the findings, tightened security around their most capable models and are adding safeguards so that their models do not help develop new attacks.
- The government documents of 2 December differ in emphasis: the joint statement assesses no immediate and widespread threat; the NSA's advisory says the disclosures, together with quantum computing concerns, present a significant threat to systems that protect sensitive information. Reuters quotes the latter.
- "No verifiable audit trail, so room for tampering": no source alleges tampering or questions the findings. Withholding the methods is a choice the companies say they made after consulting the government. Whether they keep internal records of their testing is not disclosed, and the absence of public disclosure is not evidence that no records exist.
- "May conflict with EU AI Act high-risk transparency requirements": no basis. The findings were made in testing of unreleased models (Article 2(8) excludes research, testing and development before placing on the market, except testing in real-world conditions); Annex III does not cover this activity and its obligations are deferred to 2 December 2027 (Regulation (EU) 2026/1744). No regulatory or enforcement action concerning the findings was found in any jurisdiction.
- The Reuters address given in the brief could not be retrieved. The headline exists: The Star republished the Reuters report under it, and VSO read it there. It is not treated as a fabricated address.

The record is classified under "Other" with questions T1, T9 and T13.

### DoorDash (V1203DOORDASH, unchanged)

The DoorDash item repeats what V1203DOORDASH recorded on 5 December and what was rechecked on 6 December ([review](2026-12-06-eu-doordash-repeat-dnpan.md)). What VSO checked on 7 December (Japan time):

- DoorDash's [Help Center notice](https://help.doordash.com/en-us/consumers/article/november-2026-security-incident), retrieved again. It still gives no count of people affected, no country, no tool, no vulnerability and no date beyond "November".
- SEC EDGAR, read in Chrome: DoorDash's newest Form 8-K is the one filed on 23 November; its newest filings are Forms 4 dated 4 December.
- The California Attorney General's breach list: the only DoorDash entry is the 2019 breach. Other state registers were not searched.
- No notice by a regulator in the four countries reported, no count and no lawsuit over this incident were found.

The brief's errors are those already corrected: 22 October to 25 November is the probing period in DoorDash's notification, not a confirmed period of access; disclosure was on 3 December US time; GDPR has no stated basis; a class action is speculation.

### The brief's statements about VAP

- "VAP's Verifiable Provenance function": not a specification term. VAP is a metaframework (Verifiable AI Provenance Framework); its Provenance Layer is §4.2.
- "Proves the AI's input, reasoning process and output cryptographically": the Provenance Layer records actor, input, context, action (with an explainability method and factors) and outcome (§4.2.2). There is no field for a model's reasoning, and a record does not show that a decision or finding was correct (§1.6(c)).
- "Immutable records" and "all actions recorded immutably": VAP records are tamper-evident; completeness holds only at anchor granularity (INT-008). An attacker's tools keep no VAP records, and VAP does not determine whether AI was used.
- "Ensures transparency and trust", "strengthens anomaly detection" and "enables early containment": VAP does not provide monitoring, intervention or override capability (§4.4.4), does not prevent, block or intercept any AI behaviour (Declaration), and warrants nothing about the decisions recorded (§1.6(c)).
- "Urgency of adopting VAP": VSO knows of no external implementation of VAP and no Evidence Pack accepted in any proceeding. No registered domain profile covers the companies' testing (§4.6.3, rule 1).

Specification references are to vap-spec `44515d9`, spec v1.2 text SHA-256 `a35d5e08…19998` (unchanged since `f6b98d0`). Candidates R8 and P13 in the CHANGE-002 preparation register are cited as unadopted work. Historical `excluded_counts` are not changed.

## 日本語

### 暗号についての声明（V1202CRYPTO）

一次の記録は、両社のサイトに載った共同声明（[OpenAI](https://openai.com/index/joint-statement-recent-advances-cryptography/)、[Anthropic](https://www.anthropic.com/news/joint-statement-cryptography)、いずれも12月7日（日本時間）にChromeで全文を読んだ）、12月2日のONCD・NSA・CISAの共同声明（[whitehouse.gov のPDF](https://www.whitehouse.gov/wp-content/uploads/2026/12/Encryption-Statement.pdf)、[nsa.gov](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/)）、同日の[NSAの勧告](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)、12月2日の[9社の声明](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography)です。CISA自身のページは取得できませんでした。

VSOは12月5日の別の分析で、一次の本文を取得できなかったため各機関の声明を保留にしていました。今回は取得できたので保留を解きます。両社の声明は同じ件の一部として扱い、二つの記録にせず、V1202CRYPTOとしてまとめて記録します。

ブリーフが正しかった点：声明は実在し、12月5日付です。両社は、未公開モデルの試験中に弱点をそれぞれ見つけ、米国政府に報告し、自社の耐量子暗号への移行を2027年上半期に前倒しするとし、発見は一般への差し迫った脅威ではないとしています。

ブリーフの誤りと欠落：

- ブリーフは、両社が安心させたにもかかわらず声明の後に市場が下げたように書いています。順序は逆です。過去最大の実現損（12月3日、TheStreetが伝えるGlassnodeの集計）とBitstampの安値41,666ドル（12月4日23:09 UTC）は声明より前で、声明のAnthropicのページは最終更新を12月5日19:47（UTC）と記録しています。Bloombergは12月6日に最大8.3%の反発を報じ、売りのきっかけをNSAの12月2日の警告としています。これはBloombergの見方で、下落の原因は確定していません。
- どちらの声明も、影響を受ける暗号を名指ししていません。両社は、発見はNISTの耐量子標準に影響せず、Anthropicの最近の格子暗号の論文とは無関係だとしています。TechCrunchによれば、CloudflareのCEOはXで、RSAや楕円曲線暗号を使うものは影響を受けうると述べましたが、これは同氏の見方で、両社の説明ではありません。
- 「米国政府に報告」は両社の表明です。報告先の機関と時期は示されておらず、各機関の声明は企業名を挙げていません。両者を結び付けているのは、政府が自分たちの発見に触れたという両社の説明です。
- ブリーフは、両社が発見へのアクセスを制限し、最も能力の高いモデルの警備を強め、モデルが新たな攻撃の開発を手伝わないよう安全策を強めていることを落としています。
- 12月2日の政府文書は力点が異なります。共同声明は即時かつ広範な脅威ではないと評価し、NSAの勧告は、これらの開示は量子計算への懸念と合わせて、機微な情報を守るシステムへの重大な脅威になるとしています。Reutersが引いているのは後者です。
- 「検証可能な監査証跡がなく改ざんの可能性」：改ざんを主張したり、発見を疑ったりする情報源はありません。手法を公表しないのは、政府と協議したうえで両社が選んだと述べていることです。両社が試験の記録を社内に持っているかは公表されておらず、公表がないことは記録がないことの証拠ではありません。
- 「EU AI法の高リスクAIの透明性要件に抵触しうる」：根拠がありません。発見は未公開モデルの試験の中で得られたものです（第2条(8)は、市場に出す前の研究・試験・開発を、実環境での試験を除き適用除外としています）。附属書IIIはこの活動を対象とせず、その義務は2027年12月2日に延期されています（規則(EU) 2026/1744）。どの法域でも、発見についての規制当局や法執行機関の措置は見つけていません。
- ブリーフが示したReutersのアドレスは取得できませんでした。見出しは実在し、The StarがReutersの記事をその見出しで転載しており、VSOはそこで読みました。創作のアドレスとは扱いません。

記録の区分は「その他」、問いはT1、T9、T13です。

### DoorDash（V1203DOORDASH、変更なし）

DoorDashの項目は、12月5日にV1203DOORDASHとして記録し、12月6日に再確認した内容（[確認メモ](2026-12-06-eu-doordash-repeat-dnpan.md)）の繰り返しです。12月7日（日本時間）にVSOが確認したこと：

- DoorDashの[ヘルプセンターの告知](https://help.doordash.com/en-us/consumers/article/november-2026-security-incident)を再取得しました。影響人数、国名、ツール、脆弱性はなく、日付も「11月」だけです。
- SEC EDGARをChromeで確認しました。DoorDashの最新のForm 8-Kは11月23日提出のもので、最新の提出は12月4日付のForm 4です。
- カリフォルニア州司法長官の侵害一覧：DoorDashの掲載は2019年の侵害だけです。ほかの州の一覧は確認していません。
- 報じられた4か国の当局の公表、人数、本件の訴訟は見つかりませんでした。

ブリーフの誤りは訂正済みのものと同じです。10月22日〜11月25日はDoorDashの通知上の脆弱性を探っていた期間で、アクセスの期間として確認されたものではありません。公表は米国時間の12月3日です。GDPRを当てはめる根拠は示されていません。集団訴訟は推測です。

### ブリーフの VAP についての記述

- 「VAPのVerifiable Provenance機能」：仕様の語ではありません。VAPはメタフレームワーク（Verifiable AI Provenance Framework）で、Provenance Layerは§4.2です。
- 「AIの入力データ・推論過程・出力を暗号学的に証明」：Provenance Layerが記録するのは、行為者、入力、文脈、行為（説明可能性の手法と要因を含む）、結果です（§4.2.2）。モデルの推論過程の欄はなく、記録は判断や発見が正しいことを示しません（§1.6(c)）。
- 「不変記録」「全行動を不変にプロベナンス記録」：VAPの記録は改ざん検知可能（tamper-evident）で、網羅性はアンカー粒度に限られます（INT-008）。攻撃者のツールはVAPの記録を残さず、VAPはAIが使われたかどうかを判定しません。
- 「透明性と信頼を確保」「異常検知を強化」「早期封じ込めを可能に」：VAPは監視・介入・オーバーライドの機能を持たず（§4.4.4）、AIの挙動を防止・遮断・傍受せず（Declaration）、記録された判断について何も保証しません（§1.6(c)）。
- 「VAP導入の緊急性」：VSOの知る限り、VAPの外部実装はなく、手続で受理されたEvidence Packもありません。両社の試験を対象とする登録済みの領域プロファイルはありません（§4.6.3 規則1）。

仕様の参照は vap-spec `44515d9`、spec v1.2 本文の SHA-256 `a35d5e08…19998`（`f6b98d0` から変更なし）です。CHANGE-002準備用登録簿の候補R8とP13は、未採択の作業として参照しています。過去の `excluded_counts` は変更しません。
