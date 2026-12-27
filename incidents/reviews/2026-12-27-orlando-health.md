# Orlando Health's shutdown and the ARTEX name, and the Korea Customs Service repeated — source review

- Review date / 確認日: **2026-12-27 (Asia/Tokyo), second review of the day**
- Scope / 対象: **A 27 December 2026 monitoring brief with two items, together with a verification report on that brief**
- Record decision / 登録判断: **one new record, V1220ORLANDOHEALTH, PUBLISH WITH CORRECTIONS**. The Korea Customs Service item is **DO-NOT-PUBLISH-AS-NEW**; V1222KCS is unchanged.

Disclosure: this review was prepared with Claude, a model made by Anthropic. No one outside VSO has reviewed it. VSO develops VAP, which the brief discusses. The American Hospital Association's summary of an FBI report says that ARTEX works with outside language models, and names Anthropic's Claude and OpenAI's ChatGPT. No source read says which model was used against Orlando Health.

## English

VSO checked the register at vcp-site `033f72cd` (141 records). It held no record of Orlando Health, and it held the Korea Customs Service as V1222KCS. On 27 December (Japan) it read in a browser [Orlando Health's Cyber Event page](https://www.orlandohealth.com/updates) in full, at 00:11 UTC, and reports by [BleepingComputer](https://www.bleepingcomputer.com/news/security/orlando-health-confirms-ai-powered-artex-cyberattack/), WKMG ([24](https://www.clickorlando.com/news/local/2026/12/24/before-orlando-health-cyber-event-extortion-group-executed-data-breach-lawsuit-says/), [25](https://www.clickorlando.com/news/local/2026/12/25/orlando-health-confirms-cyberattack-from-ai-powered-hacking-tool/) and [26](https://www.clickorlando.com/news/local/2026/12/26/orlando-health-says-cyberattack-contained/) December), WESH ([24](https://www.wesh.com/article/orlando-health-data-breach-ai-hacking-tool-lawsuits/74792304) and [26](https://www.wesh.com/article/orlando-health-cyberattack-contained-system-restoration/74796422) December), FOX 35 ([21](https://www.fox35orlando.com/news/cyber-event-disrupts-orlando-health-electronic-systems-phone-lines) and [24](https://www.fox35orlando.com/news/orlando-health-cyberattack-disrupts-care-patient-claims-lawsuits-allege-data-theft) December, and the opening part of [26](https://www.fox35orlando.com/news/orlando-health-contains-cyberattack-incident-from-monday-officials-say) December), [WFTV through Yahoo News](https://www.yahoo.com/news/us/articles/orlando-health-confirms-cyberattack-nurse-044129834.html) and [The HIPAA Journal](https://www.hipaajournal.com/orlando-health-cyber-incident/). [The Next Web](https://thenextweb.com/news/orlando-health-cyberattack-artex-ai-hospitals) was read partly in the browser and partly as an extract, and the [American Hospital Association's summary](https://www.aha.org/news/headline/2026-11-16-fbi-google-warn-threat-actors-using-artex-other-ai-platforms-accelerate-cyberattacks) as an extract.

### Orlando Health (V1220ORLANDOHEALTH, new)

- **"After outside experts certified the systems as clean, recovery planning began" (CONTRADICTED).** On 26 December neither had happened. The group was working to obtain the attestation, and planning with Epic and other vendors was to follow it.
- **"Confirmed to be ARTEX".** Recorded as the group's own statement. It says that it is defending against ARTEX and gives no basis. "Confirmed" comes from headlines. One outlet writes of an "AI-generated" attack, which is not the group's description either.
- **"Contained".** Recorded with the group's qualification: it believes so, on its investigation to date. The wording changed between 23, 25 and 26 December, and the undated question-and-answer entry still described active defence when the page was read.
- **"Audit trails were insufficient" and "a black box" (UNCONFIRMED).** No source read says anything about the group's logs. Unpublished evidence is not missing evidence.
- **"Reconstruction is difficult" (UNCONFIRMED).** The brief's reading.
- **Class actions.** Three proposed ones are reported. Two concern a claim about November by an extortion group, Vortex. They are not about the December attack, and no source read connects the two events. All allegations are untested.
- **Left out by the brief.** The group took the systems offline itself; whether data was accessed is not stated; the start of the intrusion is not published; MyChart was partly restored on 24 December; hospitals in Alabama are reported to be affected.
- **Law.** The brief names HIPAA and, for a US hospital group, the EU AI Act. The [HIPAA breach rule](https://www.hhs.gov/hipaa/for-professionals/breach-notification/index.html) and [Florida's statute](https://m.flsenate.gov/Statutes/501.171) set deadlines that run from a breach being found or determined, and the group has reported none, so no deadline is worked out here. The EU AI Act is not applied: no source shows a connection with the EU, and an attacker's use of a tool does not put the victim's systems in a high-risk class.

### Korea Customs Service (V1222KCS, unchanged)

- The verification report found no new primary fact after the record was made early on 27 December: no corrected number, no basis for the AI judgement, no attacker and no model.
- **"Missing audit trails delayed the scoping"** has no source. One outlet says that the agency is investigating from its access records.
- The brief applies rules equivalent to the GDPR. The record applies Korean law only and does not assess compliance.

### The brief's statements about VAP

- **"Solution by VAP".** Not adopted. The AI in both cases is reported to be the attacker's, and VAP does not record an attacker's tools. A hospital's or a customs website's access logs are not records of AI decisions (§1.3).
- **"Excludes the possibility of alteration".** Corrected. v1.2 makes alteration and post-anchor omission detectable (§4.1.1).
- **"The basis for the containment decision can be proven afterwards" with an Evidence Pack.** Not adopted. An Evidence Pack (§9.3, a recommendation) carries an AI system's recorded events and the material to check them. It does not show that a judgement by people was right, and v1.2 does not warrant the correctness, fairness, or safety of AI decisions either (§1.6).
- **Applying MAP.** MAP v0.1.2 is a Working Draft for AI used in care (§2.2.2). No AI of that kind is reported to be involved.
- **"Without cryptographic proof of provenance, accountability and decisions on recovery cannot stand".** Not adopted. The group is making its recovery decisions with its own investigation and consultants.
- **"Cases are rising sharply".** The verification report found no general measurement. This register cannot supply one, because it is not a sample.

### Where this review departs from the verification report

- It could not open BleepingComputer's article and relied on a search extract. VSO read it.
- It could not find a FOX 35 report of 26 or 27 December. There is one, published on 26 December at 3:06 PM EST. The brief's source list is right on that point.
- It marked the ARTEX and containment claims "partly confirmed" or "confirmed with limits". VSO uses the register's four verdicts and puts the limits in the notes.
- It gave two federal case numbers and one complaint's details from search extracts of a docket website. The pages did not open for VSO, so the record does not confirm the numbers.
- It said "at least three" class actions and listed four filings. VSO records the three that the press reports.
- It proposed the title "after cyberattack it attributes to Artex". VSO's title adds that no basis is given and that the attestation was pending.

The VAP specification referenced is v1.2.0 Draft 3 (SHA-256 `a35d5e08…19998`, re-computed at vap-spec `582a5e2`). No specification text is changed. Historical `excluded_counts` are not changed.

## 日本語

VSOは登録簿（vcp-site `033f72cd`、141件）を確認しました。Orlando Healthの記録はなく、韓国関税庁はV1222KCSとして記録済みでした。日本時間12月27日に、[Orlando Healthの「Cyber Event」のページ](https://www.orlandohealth.com/updates)の全文を00:11（UTC）にブラウザで読み、あわせて次の報道を読みました。[BleepingComputer](https://www.bleepingcomputer.com/news/security/orlando-health-confirms-ai-powered-artex-cyberattack/)、WKMG（12月[24日](https://www.clickorlando.com/news/local/2026/12/24/before-orlando-health-cyber-event-extortion-group-executed-data-breach-lawsuit-says/)、[25日](https://www.clickorlando.com/news/local/2026/12/25/orlando-health-confirms-cyberattack-from-ai-powered-hacking-tool/)、[26日](https://www.clickorlando.com/news/local/2026/12/26/orlando-health-says-cyberattack-contained/)）、WESH（[24日](https://www.wesh.com/article/orlando-health-data-breach-ai-hacking-tool-lawsuits/74792304)、[26日](https://www.wesh.com/article/orlando-health-cyberattack-contained-system-restoration/74796422)）、FOX 35（[21日](https://www.fox35orlando.com/news/cyber-event-disrupts-orlando-health-electronic-systems-phone-lines)、[24日](https://www.fox35orlando.com/news/orlando-health-cyberattack-disrupts-care-patient-claims-lawsuits-allege-data-theft)、[26日](https://www.fox35orlando.com/news/orlando-health-contains-cyberattack-incident-from-monday-officials-say)の冒頭部分）、[Yahoo News経由のWFTV](https://www.yahoo.com/news/us/articles/orlando-health-confirms-cyberattack-nurse-044129834.html)、[The HIPAA Journal](https://www.hipaajournal.com/orlando-health-cyber-incident/)です。[The Next Web](https://thenextweb.com/news/orlando-health-cyberattack-artex-ai-hospitals)は一部をブラウザで、一部を抽出された本文で、[米国病院協会の要約](https://www.aha.org/news/headline/2026-11-16-fbi-google-warn-threat-actors-using-artex-other-ai-platforms-accelerate-cyberattacks)は抽出された本文で読みました。

開示：この確認メモは、AnthropicのモデルであるClaudeを使って作成しました。VSOの外部の者による確認は受けていません。ブリーフはVAPにも触れており、VSOはそのVAPを開発しています。FBIの報告についての米国病院協会の要約は、ARTEXは外部の言語モデルと連携するとし、AnthropicのClaudeとOpenAIのChatGPTの名前を挙げています。Orlando Healthに対してどのモデルが使われたかを述べた出典はありません。

### Orlando Health（V1220ORLANDOHEALTH、新規）

- **「外部専門家によるクリーン証明後に復旧計画を開始」（CONTRADICTED）。** 12月26日の時点で、どちらも起きていません。同グループは証明を得るために作業しており、Epicなどの事業者との計画はその後に始まるとしていました。
- **「ARTEXによる攻撃と確認」。** 同グループ自身の説明として記録しました。表現はARTEXに対して防御しているというもので、根拠は示されていません。「確認した」は見出しの言葉です。「AIが生成した」攻撃と書いた媒体もありますが、これも同グループの説明ではありません。
- **「封じ込め」。** これまでの調査に基づきそう考えている、という同グループの限定を付けて記録しました。表現は12月23日、25日、26日の間で変わっています。日付のない質疑応答の項目は、ページを読んだ時点でも、防御を続けていると書いていました。
- **「監査証跡が不十分」「ブラックボックス」（UNCONFIRMED）。** 同グループのログについて述べた出典はありません。公表されていない証拠は、存在しない証拠ではありません。
- **「時系列再現が困難」（UNCONFIRMED）。** ブリーフの解釈です。
- **集団訴訟。** 3件の申立てが報じられています。2件が扱うのは、11月についての恐喝グループVortexの主張です。12月の攻撃についてのものではなく、2つの出来事を結び付ける出典はありません。主張はすべて未検証です。
- **ブリーフが省いた点。** システムを止めたのは同グループ自身であること、データへのアクセスの有無が述べられていないこと、侵入の始まりが公表されていないこと、MyChartが12月24日に一部復旧したこと、アラバマ州の病院にも影響があると報じられていること。
- **法律。** ブリーフはHIPAAに加え、米国の病院グループにEU AI Actを挙げています。[HIPAAの侵害通知の規則](https://www.hhs.gov/hipaa/for-professionals/breach-notification/index.html)と[フロリダ州法](https://m.flsenate.gov/Statutes/501.171)の期限は、侵害の発見や判定から数えます。同グループは侵害を報告していないため、ここでは期限を計算しません。EU AI Actは当てはめません。EUとの関わりを示す出典はなく、攻撃者がツールを使ったことで被害者のシステムが高リスクに分類されることもありません。

### 韓国関税庁（V1222KCS、変更なし）

- 検証報告によれば、12月27日未明の登録の後に新しい一次事実は出ていません。人数の訂正、AIと判断した根拠、攻撃者、モデルのいずれもありません。
- **「監査証跡の欠如により確定が遅れている」** には出典がありません。ある媒体は、同庁がアクセスの記録をもとに調査していると報じています。
- ブリーフはGDPRに相当する規則を当てはめています。記録は韓国法だけを扱い、守られたかどうかは評価しません。

### ブリーフのVAPに関する記述

- **「VAPによる解決策」。** 採りません。どちらの事案でも、AIは攻撃者のものだと説明されており、VAPは攻撃者のツールを記録しません。病院や税関のウェブサイトのアクセスログは、AIの判断の記録ではありません（§1.3）。
- **「改ざん可能性を排除」。** 訂正します。v1.2は、改変と、アンカー後の欠落を検知可能にするものです（§4.1.1）。
- **Evidence Packで「封じ込め判断の根拠を事後的に証明可能」。** 採りません。Evidence Pack（§9.3、推奨）は、AIシステムの記録されたイベントと、それを確かめるための資料を収めたものです。人の判断が正しかったことを示すものではなく、AIの判断の正しさ、公平さ、安全性についても、v1.2は請け合いません（§1.6）。
- **MAPの適用。** MAP v0.1.2は、診療に使われるAIのためのWorking Draftです（§2.2.2）。そのようなAIの関与は報告されていません。
- **「暗号的出所証明がなければ説明責任と復旧判断が成立しない」。** 採りません。同グループは、自らの調査とコンサルタントによって復旧の判断を進めています。
- **「ケースが急増」。** 検証報告は、一般的な計測を見つけていません。この登録簿は標本ではないため、代わりに示すこともできません。

### 検証報告と異なる扱いにした点

- BleepingComputerの記事を開けず、検索の抜粋に依拠していました。VSOは記事を読みました。
- FOX 35の12月26日または27日の記事を確認できなかったとしていました。12月26日15:06（EST）公開の記事があります。この点でブリーフの出典の記載は正しいものです。
- ARTEXと封じ込めの主張を「一部CONFIRMED」「限定付きCONFIRMED」としていました。VSOは登録簿の4つの判定を使い、限定は注記に書きました。
- 連邦裁判所の2件の事件番号と、1件の訴状の内容を、訴訟記録サイトの検索抜粋から挙げていました。VSOではページが開かなかったため、記録では番号を確認済みとしていません。
- 集団訴訟を「少なくとも3件」とし、4件の申立てを並べていました。VSOは、報道のある3件を記録しました。
- 題名の案は「Artexによるとするサイバー攻撃を受け」というものでした。VSOの題名には、根拠が示されていないことと、証明がまだ得られていないことを加えました。

参照したVAP仕様は v1.2.0 Draft 3（SHA-256 `a35d5e08…19998`、vap-spec `582a5e2`で再計算）です。仕様の本文は変更していません。過去の`excluded_counts`も変更していません。
