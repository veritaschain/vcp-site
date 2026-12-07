# Neos, SOCRadar's payment-processor report, Triple Whale, Interac and MOXFIVE — source review

- Review date / 確認日: **2026-12-08 (Asia/Tokyo)**
- Scope / 対象: **A 7 December 2026 monitoring brief that reported five cases as serious AI agent incidents, together with a verification report on that brief**
- Record decision / 登録判断: **five new records**, all PUBLISH WITH CORRECTIONS: V1202NEOS, V1130PAYMENTCARDS, V1120TRIPLEWHALE, V1205INTERAC, V1202MOXFIVE

Disclosure: this review was prepared with Claude, a model made by Anthropic. SOCRadar says the operator in one case used a model from DeepSeek, which offers models that compete with Anthropic's; DeepSeek is not a party to any of these incidents. Neither fact changes the verdicts below.

## English

None of the five cases was already in the register, so none is DO-NOT-PUBLISH-AS-NEW. The brief's heading called all five serious AI agent incidents. On the primary sources, only two describe AI agents used by an attacker (SOCRadar's report and Triple Whale's own account), two describe AI-assisted methods (Interac, MOXFIVE), and one describes a compromise of an AI service with no AI disclosed in the attack (Neos). Every primary source named in the brief exists and matches it; the `utm_source=chatgpt.com` parameters on the brief's links are removed in the records. In each case the account of AI involvement rests on the affected party or a security firm, and no independent technical verification by a major outlet was found.

### Neos (V1202NEOS)

Sources: Neos's [first report](https://news.neoscorp.jp/information-261202/) (2 December) and [second report](https://news.neoscorp.jp/information-261207/) (7 December), read on 8 December (Japan). The figures (100 companies including Neos, 149 bots, 19 companies' administrator passwords reset) are right. Corrections: the 19 resets did not lead to sign-in, and every attempted unauthorised sign-in failed; the period combines API abuse (20 to 24 November) and chat-screen access (21 November to 1 December); the four measures are at different stages, and the brief omits the planned protection of chat-screen URLs. Neither report mentions AI in the attack, so the case is recorded as a compromise of an AI service, not as an AI agent incident (claim verdict UNCONFIRMED). Area: Security of AI development platforms and credential paths; questions T1, T2, T4, T9.

### SOCRadar's payment-processor report (V1130PAYMENTCARDS)

Source: [SOCRadar](https://socradar.io/blog/ai-agents-compromised-payment-processors-737793-cards/) (30 November, updated 4 December), read in Chrome on 8 December (Japan), with [The Register](https://www.theregister.com/security/2026/12/02/thieves-steal-thousands-of-payment-cards-and-their-cvvs-in-agentic-attack-on-payment-platforms/5314012) (2 December) as a secondary source. Corrections: 737,793 is a count of structurally valid card numbers, not cards checked against a payment network. **The brief's "184,965 unexpired cards with CVVs" is contradicted**: SOCRadar gives 400,250 unexpired by date and 184,965 with CVVs, both out of 737,793, and its table by issuing country shows more cards with CVVs than unexpired cards for some countries (Canada: 23,682 against 18,765). The verification report repeated the brief's reading. 4,053,935 is a count of rows from five organisations. "About $3 per target" is Strix's logged cost for 24 runs; the whole operation's cost is not known. 17 to 25 November is the Strix period; when Cairn's thefts took place is not stated. Nine organisations were reached and eight had confirmed exposure, not all of them payment processors; card data came from three. By issuing country Spain, the UK and Australia lead, Australia nearly level with the UK. The entry point for the Spanish platform, which the brief omits, is remote code execution in a payment widget that SOCRadar calls React2Shell; SOCRadar gives no CVE number, so the verification report's CVE is not used. Victims are unnamed and none has confirmed. Area: AI used by attackers; questions T1, T5, T10.

### Triple Whale (V1120TRIPLEWHALE)

Sources: Triple Whale's [update](https://www.triplewhale.com/blog/security-incident-update) (Maxx Blank, 3 December) and its [statement on X](https://x.com/triplewhale/status/2123848682646765890) (20 November, 18:39 UTC), both read in Chrome on 8 December (Japan). The 3 December post is a follow-up to the 20 November statement, which said the investigation was complete and did not mention AI. It is recorded as a new incident because the register had no earlier record; the record's dates start from detection on 31 October. ARTEX is named by the company with no indicator or forensic basis. The data categories also include email addresses and phone numbers; passwords, bank details and full card details were not accessed. The CRM finding of 2 December widened the scope stated on 20 November. Area: AI used by attackers; questions T2, T7, T10.

### Interac (V1205INTERAC)

Source: Interac's [statement](https://www.interac.ca/en/content/news/interac-statement-on-data-security-incident-payment-and-verification-services-not-affected/) (5 December), read in Chrome on 8 December (Japan). Interac's words are "AI-assisted methods"; it does not speak of agents (claim that this is an AI agent attack: UNCONFIRMED), and it gives no basis. The brief omits that a limited number of payment card numbers, not linked to personal details and without the extra information needed to pay, were also accessed. No report to the Office of the Privacy Commissioner was mentioned or found. The case is separate from V1130CANADAGOV. Area: AI used by attackers; questions T3, T9, T10.

### MOXFIVE (V1202MOXFIVE)

Source: MOXFIVE's [field note](https://www.moxfive.com/blog/inside-an-ai-assisted-cyber-attack-how-an-attacker-used-an-llm-to-breach-an-ai-company) by Andrew Kopcienski, read in full in Chrome on 8 December (Japan); the page shows December 2026 and its structured data gives 2 December. The verification report could not retrieve the article and recommended HOLD. VSO read the full text: every figure in the brief matches (at least nine developer accounts, 770 credential rows, 42 AI provider keys, at least 16 methods, no malware, replacement keys taken during the response), as does "confirmed with high confidence". The HOLD is therefore not applied. The victim, the model provider and the attacker are unnamed, which the record states. The basis MOXFIVE gives for LLM assistance is behavioural. Area: AI used by attackers; questions T4, T5, T8, T10.

### The brief's statements about VAP and VCP

- "VAP/VCP" should read "VAP". VCP is the finance profile, covering algorithmic trading; it does not cover payment networks, back-office reporting or any of these five cases. "VCP's direct application is unverified" should say that VCP does not apply.
- "VAP is a post-hoc verification framework that does not prevent attacks or guarantee the absence of unrecorded events" is right in substance. VAP is a metaframework; it makes records auditable and attributable after the fact and provides no monitoring, intervention or override capability (§4.4.4). Its non-guarantee statement is §1.6(c), and an event that no record implies remains outside the framework (§11.1; Appendix A, Pre-measurement drop).
- "Separating an AI's own claim of authorisation from the actual authorisation trail": in VAP v1.2 a signature binds a record to a key (INT-005) and does not show that anyone with authority approved the action (§1.6(c)). The Accountability Layer's approver and delegation-chain fields (§4.4.3) are entries made by whoever keeps the record. VAP places no obligation on an attacker's tools. Candidates F7 and F11 in the CHANGE-002 preparation register are not adopted.
- "A record that a countermeasure was carried out is not evidence that it took effect" is borne out by MOXFIVE's findings. VAP v1.2 does not link a recorded action to an evidenced outcome (candidate F8, not adopted) and does not verify revocation or rotation.
- "Evidence Pack" is a defined term (§9.3; format profile-defined in v1.2). No Evidence Pack has been accepted in any proceeding.
- The proposed research test cases (a mismatch between an agent's self-declared authorisation and an independent authorisation trail; misuse continuing after credentials are revoked) should be read as checks, after the fact, of whether a third party could show such a mismatch from anchored records kept by the parties that implement VAP. They are not tests of detecting or stopping misuse.

The VAP specification referenced is v1.2.0 Draft 3 (SHA-256 `a35d5e08…19998`, re-computed at vap-spec `ee5f3d7`), with the CHANGE-002 preparation register at the same commit. Historical `excluded_counts` are not changed.

## 日本語

5事例はいずれも登録簿に未登録で、DO-NOT-PUBLISH-AS-NEWに当たるものはありません。ブリーフの見出しは5件すべてを重大AIエージェント事故としていましたが、一次情報で攻撃者がAIエージェントを使ったと述べるのは2件（SOCRadarの報告とTriple Whale自身の説明）、AI支援の手法とするのが2件（Interac、MOXFIVE）、攻撃へのAIの関与が開示されていないAIサービスの侵害が1件（ネオス）です。ブリーフが挙げた一次情報はすべて実在し、内容も一致します。ブリーフのリンクに付いた `utm_source=chatgpt.com` は記録では外しています。どの事例でも、AIの関与の説明は当事者か調査会社によるもので、大手報道機関による独立した技術検証は見つけていません。

### ネオス（V1202NEOS）

出典：ネオスの[第一報](https://news.neoscorp.jp/information-261202/)（12月2日）と[第二報](https://news.neoscorp.jp/information-261207/)（12月7日）。日本時間12月8日に読みました。数値（ネオスを含む100社、149 BOT、19社の管理者パスワードのリセット）は正しいものの、次の訂正が必要です。19件のリセットはログインにつながっておらず、不正ログインの試行はすべて失敗しています。期間にはAPIの悪用（11月20日〜24日）とチャット画面へのアクセス（11月21日〜12月1日）の2段階が含まれます。4つの対策は実施段階が異なり、ブリーフはチャット画面のURLの保護強化（予定）を落としています。両報とも攻撃にAIが使われたとは述べていないため、AIエージェント事故ではなく、AIサービスが侵害された事案として記録しました（該当する主張はUNCONFIRMED）。区分は「AI 開発基盤と資格情報経路のセキュリティ」、問いはT1、T2、T4、T9です。

### SOCRadarの決済処理事業者の報告（V1130PAYMENTCARDS）

出典：[SOCRadar](https://socradar.io/blog/ai-agents-compromised-payment-processors-737793-cards/)（11月30日、12月4日更新）。日本時間12月8日にChromeで読みました。二次情報として[The Register](https://www.theregister.com/security/2026/12/02/thieves-steal-thousands-of-payment-cards-and-their-cvvs-in-agentic-attack-on-payment-platforms/5314012)（12月2日）。訂正は次のとおりです。737,793件は構造検証を通ったカード番号の数で、決済網に照合したものではありません。**ブリーフの「セキュリティコード付きの有効期限内カード184,965件」は一次情報と矛盾します（CONTRADICTED）。** SOCRadarの数値は、737,793件のうち日付上の未失効が400,250件、CVV付きが184,965件で、発行国別の表にはCVV付きが未失効を上回る国があります（カナダはCVV付き23,682件、未失効18,765件）。検証報告もブリーフの読み方を繰り返していました。4,053,935件は5組織からの行数です。「標的当たり約3ドル」はStrixのログにある24回分の費用で、作戦全体の費用は分かっていません。11月17日〜25日はStrixの期間で、Cairnによる窃取の日時は示されていません。到達された組織は9、露出が確認されたのは8で、すべてが決済処理事業者ではなく、カードデータの出どころは3社です。発行国別ではスペイン、英国、オーストラリアが多く、オーストラリアは英国とほぼ並びます。ブリーフが落としたスペインの基盤への侵入口は、SOCRadarがReact2Shellと呼ぶ決済ウィジェットのリモートコード実行です。SOCRadarはCVE番号を示していないため、検証報告が挙げたCVEは使っていません。被害組織は匿名で、確認した組織はありません。区分は「攻撃者による AI の利用」、問いはT1、T5、T10です。

### Triple Whale（V1120TRIPLEWHALE）

出典：Triple Whaleの[更新](https://www.triplewhale.com/blog/security-incident-update)（Maxx Blank、12月3日）と[Xの声明](https://x.com/triplewhale/status/2123848682646765890)（11月20日18:39 UTC）。いずれも日本時間12月8日にChromeで読みました。12月3日の投稿は、調査完了としAIに触れていなかった11月20日の声明の続報です。登録簿に先行する記録がないため新しい事件として記録し、記録の日付は10月31日の検知から始めています。ARTEXは同社が名を挙げたもので、指標やフォレンジックの根拠は示されていません。データの種類にはメールアドレスと電話番号も含まれ、パスワード、銀行口座、カードの完全な情報にはアクセスされていません。12月2日のCRMについての判明は、11月20日に示した範囲を広げるものです。区分は「攻撃者による AI の利用」、問いはT2、T7、T10です。

### Interac（V1205INTERAC）

出典：Interacの[声明](https://www.interac.ca/en/content/news/interac-statement-on-data-security-incident-payment-and-verification-services-not-affected/)（12月5日）。日本時間12月8日にChromeで読みました。Interacの表現は「AI-assisted methods」（AI支援の手法）で、エージェントには触れておらず（AIエージェントによる攻撃という主張はUNCONFIRMED）、根拠も示していません。ブリーフは、個人情報と紐付かず支払いに必要な追加の情報を含まない一部の決済カード番号にもアクセスされたことを落としています。プライバシー・コミッショナー事務局への報告は声明になく、見つけてもいません。V1130CANADAGOVとは別の事案です。区分は「攻撃者による AI の利用」、問いはT3、T9、T10です。

### MOXFIVE（V1202MOXFIVE）

出典：Andrew KopcienskiによるMOXFIVEの[記事](https://www.moxfive.com/blog/inside-an-ai-assisted-cyber-attack-how-an-attacker-used-an-llm-to-breach-an-ai-company)。日本時間12月8日にChromeで全文を読みました。ページの表示は2026年12月で、構造化データの公開日は12月2日です。検証報告は記事を取得できずHOLDを勧めていましたが、VSOは全文を読み、ブリーフの数値（開発者アカウント9以上、認証情報770行、AIプロバイダーのキー42件、手法16種類以上、マルウェア不使用、対応中の代替キーの再取得）と「高い確度で確認」の表現がすべて一致することを確かめました。このためHOLDとはしていません。被害企業、モデル提供者、攻撃者は匿名で、記録にそう書いています。MOXFIVEがLLMの支援を認めた根拠は行動の特徴です。区分は「攻撃者による AI の利用」、問いはT4、T5、T8、T10です。

### ブリーフの VAP と VCP についての記述

- 「VAP/VCP」は「VAP」とすべきです。VCPはアルゴリズム取引を扱う金融のプロファイルで、決済網、バックオフィスの報告、本件の5事例のいずれにも当てはまりません。「VCPの直接的な適用効果は未検証」は、VCPは当てはまらないと書くべきです。
- 「現行のVAPは事後検証のフレームワークであり、攻撃防止や未記録イベントの不存在を保証しない」は内容として正しいものです。VAPはメタフレームワークで、記録を事後に監査可能・帰属可能にするもので、監視・介入・オーバーライドの機能は持ちません（§4.4.4）。非保証の条項は§1.6(c)で、どの記録からも存在が示されない事象はフレームワークの外に残ります（§11.1、Appendix AのPre-measurement drop）。
- 「AIの自己申告と実際の認可証跡の分離」：VAP v1.2では、署名は記録を鍵に結び付けますが（INT-005）、権限のある者がその操作を承認したことは示しません（§1.6(c)）。Accountability Layerの承認者と委任の連鎖の欄（§4.4.3）は、記録を持つ者が書き込むものです。VAPは攻撃者のツールに何の義務も課しません。CHANGE-002準備用登録簿の候補F7とF11は未採択です。
- 「対策を実施したという記録は、対策が有効になった証拠ではない」はMOXFIVEの所見が裏付けています。VAP v1.2は記録された操作を証拠のある結果につなぐことを定めておらず（候補F8、未採択）、失効や更新を確かめません。
- 「Evidence Pack」は仕様の用語です（§9.3、v1.2では形式はプロファイルが定める）。手続で受理されたEvidence Packはありません。
- 研究用テストケース（エージェントの認可の自己申告と独立した認可証跡の不一致、認証情報の失効後も続く不正操作）は、VAPを実装する当事者のアンカー済みの記録から、そうした不一致を第三者が事後に示せるかを確かめるものとして読むべきです。不正操作を検出・阻止する試験ではありません。

参照したVAP仕様はv1.2.0 Draft 3（SHA-256 `a35d5e08…19998`、vap-spec `ee5f3d7` で再計算）と、同じコミットのCHANGE-002準備用登録簿です。過去の `excluded_counts` は変えません。
