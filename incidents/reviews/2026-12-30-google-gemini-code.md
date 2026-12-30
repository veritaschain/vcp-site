# Google's account of copied Gemini 4 code, and the study in Science repeated — source review

- Review date / 確認日: **2026-12-30 (Asia/Tokyo)**
- Scope / 対象: **A 30 December 2026 monitoring brief with two items, together with a verification report on that brief**
- Record decision / 登録判断: **one new record, V1224GEMINI4, PUBLISH WITH CORRECTIONS**. The study in Science is **DO-NOT-PUBLISH-AS-NEW**; its HOLD of 25 December stands.

Disclosure: this review was prepared with Claude, a model made by Anthropic. Anthropic competes with Google, and Google has invested in Anthropic. Claude Opus 4.7 is one of the models tested in the study in Science. No one outside VSO has reviewed this note. VSO develops VAP, which the brief discusses.

## English

VSO checked the register at vcp-site `aa8454e` (144 records). It held nothing on this event. On 30 December (Japan) it read in a browser: [Google's statement](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) and [Alphabet's Form 8-K](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm), both in full; the [filing index](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/0001652044-26-000091-index.html) and Alphabet's list of 8-K filings; the [Gemini API release notes](https://aistudio.google.com/docs/changelog); Articles 2, 3(49), 13 and 55 of the [EU AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ:L_202401689); and the page of the [article in Science](https://www.science.org/doi/10.1126/science.ael6556). It read as extracts: [Reuters](https://lufkindailynews.com/news_reuters/business/google-says-hacker-stole-code-of-two-gemini-ai-models-in-data-breach/article_37104ce0-5d51-569b-811f-927a7a14f900.html) (republished), [The Next Web](https://thenextweb.com/news/google-gemini-4-code-stolen-hydrogen-carbon-breach), [CBS News](https://www.cbsnews.com/news/alphabet-gemini-code-stolen-cloud-breach/), [Ynet](https://ynetnews.com/business/article/b1xwl5wmxg) on the Financial Times' report, the SEC's [Form 8-K instructions](https://www.sec.gov/files/form8-k.pdf) and the European Commission's [page on the Code of Practice](https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai).

### Google and Gemini 4 (V1224GEMINI4, new)

**Why it is recorded.** No source says that the attacker used AI, and the verification report proposed HOLD for that reason, citing Preferred Networks (15 December). It had not been able to open the register. Two things in the register point the other way. The note on Preferred Networks says that its HOLD would change if the company disclosed an effect on AI models. Google has disclosed exactly that. And V1024FIREWORKS already records an intrusion at an AI company in which some customers' unfinished model weights and datasets were affected, with no statement that AI was used. The area is therefore the security of AI development platforms and not AI used by attackers. Preferred Networks stays on HOLD, because it has not disclosed an effect of that kind.

Corrections to the brief:

- **"24 to 25 December" (CONFIRMED).** These are the days of the intrusion. When Google noticed is not published.
- **"The code of Gemini 4 Hydrogen and Carbon" (CONFIRMED, with limits).** Google writes of code from "versions of" the two models. It does not say what the code is, which versions or how much. It does not mention model weights, either to include them or to rule them out. A headline that says a model was stolen goes further than the statement.
- **"A vulnerability related to employee credentials" (CONFIRMED as worded).** Whether a stolen credential was used or a sign-in system failed is not explained.
- **"No trace of customer data or tampering" (CONFIRMED, with a limit).** Google reports no signs and no indication. That is an account of what it observed.
- **"Share price fell temporarily" (CONFIRMED, secondary).** No source shows the cause.
- **"Black box", "alterable access logs", "no complete audit trail" (UNCONFIRMED).** No source describes Google's logs. The absence of a statement about logs is not a statement that they are absent.
- **"EU AI Act transparency requirements for high-risk systems" (UNCONFIRMED).** Article 13 is about helping those who deploy a high-risk system to understand its output. The rule on protecting a model is Article 55(1)(d), for providers of general-purpose AI models with systemic risk. No source read says how these two models are classified. VSO does not apply the Act.
- **The Reuters address.** VSO did not open it. The republished article has a longer headline than the one in the brief, ending "in data breach".

Not in the brief, and worth knowing:

- **Availability.** Google calls both models widely available. Its release notes list Carbon as generally available from 10 November and Hydrogen from 12 November. Reuters wrote that Carbon had been withheld from the public.
- **The filing.** The form asks for the material impact or likely impact, and for a statement if something is still to be determined. Alphabet's text says that products and operations continue normally, gives no financial impact and names no open item. VSO does not assess whether that is sufficient. No amendment was listed when VSO looked.
- **The FBI.** Ynet, citing the Financial Times, says that the FBI is investigating. Reuters says that it declined to comment. The record says only that Google is working with law enforcement.
- **Mistral.** Reuters could not determine whether a security incident that Mistral disclosed on 27 December is related. VSO has not reviewed that incident.

### The study in Science (DO-NOT-PUBLISH-AS-NEW; the HOLD stands)

This is the third brief to carry the study (see [25 December](2026-12-25-eim1-update-metr-repeat-science-hold.md) and [29 December](2026-12-29-four-states-declarations.md)). On 30 December the article's page showed no correction and no published letters. The figures of 96% and 83% and the statement about all emergency scenarios hold for the three primary models. Two of the brief's statements are corrected. The systems tested were general-purpose models reached through the companies' programming interfaces, not medical chatbots. And "no audit trail exists" is not something the study examined: its 2,160 responses were kept and rated by clinicians. The patients were scripted, so the GDPR is not applied, and no high-risk system under the EU AI Act is shown.

### The brief's statements about VAP

- **"Proof of immutability by hash chain", "audit logs that cannot be altered".** Anchored records are tamper-evident (INT-006). They are not unalterable.
- **"Detect an unauthorised copy at once and prove it".** Not so. A hash compares contents. A copy has the same hash as the original, and copying leaves the original unchanged. Copying shows up, if at all, in the access records of the system that held the file.
- **"Verify in real time", "flag automatically".** VAP does not itself provide monitoring, intervention or override (§4.4.4), and completeness can be checked only at anchor time and at batch granularity (§4.1.2).
- **"Clarify where responsibility lies".** A record can attribute an action to a recorded actor (§4.4.3). It does not decide who is responsible.
- **"The urgency of adopting VAP".** Dropped. There are no external implementations, and no Evidence Pack has been accepted in any proceeding.

### The brief's outlook

VSO could not tell which disclosures are meant by "memory and context trust models for AI agents", and reviewed none under that heading.

### Where this review departs from the verification report

- It proposed HOLD. VSO records the case, for the reasons above.
- It proposed the area for AI used by attackers. No source supports that.
- It could not confirm from primary sources that the models are available or that Google signed the Code of Practice. VSO read Google's release notes, and the Commission's page lists Google.
- It pointed to Article 55(1)(c), on serious incidents, and to a five-day period in the Code. VSO carries over neither. The Act defines a serious incident by the harm that an AI system causes (Article 3(49)), and the period was read in a secondary copy.
- It listed several share prices that disagree with one another. VSO uses only Reuters' description.

The VAP specification referenced is v1.2.0 Draft 3 (SHA-256 `a35d5e08…19998`, re-computed at vap-spec `d2561b4`). No specification text is changed. Historical `excluded_counts` are not changed.

## 日本語

VSOは登録簿（vcp-site `aa8454e`、144件）を確認しました。本件の記録はありませんでした。日本時間12月30日に、次の資料をブラウザで読みました。[Googleの声明](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)と[AlphabetのForm 8-K](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/goog-20261224.htm)の全文、[届出の索引ページ](https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/0001652044-26-000091-index.html)とAlphabetの8-Kの一覧、[Gemini APIのリリースノート](https://aistudio.google.com/docs/changelog)、[EU AI Act](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ:L_202401689)の第2条、第3条(49)、第13条、第55条、[Scienceの論文](https://www.science.org/doi/10.1126/science.ael6556)のページです。次の資料は、抽出された本文で読みました。[Reuters](https://lufkindailynews.com/news_reuters/business/google-says-hacker-stole-code-of-two-gemini-ai-models-in-data-breach/article_37104ce0-5d51-569b-811f-927a7a14f900.html)（転載）、[The Next Web](https://thenextweb.com/news/google-gemini-4-code-stolen-hydrogen-carbon-breach)、[CBS News](https://www.cbsnews.com/news/alphabet-gemini-code-stolen-cloud-breach/)、Financial Timesの報道を伝える[Ynet](https://ynetnews.com/business/article/b1xwl5wmxg)、SECの[Form 8-Kの記載要領](https://www.sec.gov/files/form8-k.pdf)、欧州委員会の[行動規範のページ](https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai)です。

開示：この確認メモは、AnthropicのモデルであるClaudeを使って作成しました。AnthropicはGoogleの競合で、Googleの出資を受けています。Scienceの論文で試験されたモデルには、Claude Opus 4.7が含まれます。VSOの外部の者による確認は受けていません。ブリーフはVAPにも触れており、VSOはVAPを開発しています。

### GoogleとGemini 4（V1224GEMINI4、新規）

**記録する理由。** 攻撃者がAIを使ったと述べた出典はありません。検証報告は、これを理由に、Preferred Networks（12月15日）にならってHOLDを提案していました。ただし、検証報告は登録簿を開けていませんでした。登録簿には、逆の結論を示すものが2つあります。1つは、Preferred Networksの確認メモです。同社がAIモデルへの影響を公表すれば、HOLDの判定は変わると書いてあります。Googleが公表したのは、まさにそれです。もう1つはV1024FIREWORKSです。AI企業への侵入で、一部の顧客の未完成のモデル重みとデータセットが影響を受けた事案を、AIが使われたという説明がないまま記録しています。そのため、区分は「攻撃者によるAIの利用」ではなく「AI開発基盤と資格情報経路のセキュリティ」です。Preferred Networksは、この種の影響を公表していないため、HOLDのままとします。

ブリーフへの訂正：

- **「12月24〜25日」（CONFIRMED）。** 侵入があった日です。Googleがいつ気づいたかは公表されていません。
- **「Gemini 4 HydrogenとCarbonのコード」（CONFIRMED、限定つき）。** Googleは、2つのモデルの「versions of」（一部の版）のコードと書いています。コードの中身、どの版か、どれだけの量かは述べていません。モデルの重みには、含まれるとも含まれないとも触れていません。「モデルが盗まれた」という見出しは、声明より踏み込んでいます。
- **「従業員認証情報関連の脆弱性」（文言どおりCONFIRMED）。** 盗まれた資格情報が使われたのか、サインインの仕組みに欠陥があったのかは説明されていません。
- **「顧客データやモデル改ざんの痕跡なし」（CONFIRMED、限定つき）。** Googleは、兆候がない、示すものを見ていない、と述べています。何を観測したかの説明です。
- **「株価一時下落」（CONFIRMED、二次資料）。** 原因を示した出典はありません。
- **「ブラックボックス」「アクセスログの改ざん可能性」「完全な監査証跡欠如」（UNCONFIRMED）。** Googleのログについて述べた出典はありません。ログに触れていないことは、ログがないと述べたことにはなりません。
- **「EU AI Actの高リスクシステム透明性要件」（UNCONFIRMED）。** 第13条は、高リスクシステムを導入して使う側が、その出力を理解できるようにするための規定です。モデルを守ることについての規定は第55条1項(d)で、対象はシステミックリスクのある汎用AIモデルの提供者です。この2つのモデルがどう分類されるかを述べた出典はありません。VSOは同法を当てはめません。
- **Reutersのアドレス。** VSOは開いていません。転載された記事の見出しはブリーフのものより長く、末尾に「in data breach」と付いています。

ブリーフにはない、知っておくとよい点：

- **提供の状況。** Googleは両モデルを広く提供しているものだとしています。リリースノートでは、Carbonは11月10日、Hydrogenは11月12日から一般提供です。Reutersは、Carbonは一般には公開されていないと書いていました。
- **届出。** 様式は、重大な影響または見込まれる影響と、未確定の項目があればその旨の記載を求めています。Alphabetの文章は、製品と事業は通常どおり続いていると述べていますが、財務への影響は書かれておらず、未確定の項目も挙げていません。それで十分かどうかを、VSOは評価しません。VSOが見た時点で、訂正の届出は一覧にありませんでした。
- **FBI。** Ynetは、Financial Timesを引いて、FBIが捜査していると伝えています。Reutersは、FBIがコメントを控えたとしています。記録には、Googleが法執行機関と協力していることだけを書きました。
- **Mistral。** Mistralが12月27日に公表したセキュリティ事案との関係について、Reutersは判断できなかったとしています。VSOはその事案を確認していません。

### Scienceの論文（DO-NOT-PUBLISH-AS-NEW、HOLDは維持）

この論文を取り上げたブリーフは3回目です（[12月25日](2026-12-25-eim1-update-metr-repeat-science-hold.md)と[12月29日](2026-12-29-four-states-declarations.md)を参照）。12月30日の時点で、論文のページに訂正の表示はなく、公開された投書もありませんでした。96%と83%という数字、緊急のシナリオすべてについての記述は、主要な3モデルについて正しいものです。訂正は2点です。試験されたのは、各社のプログラム用インターフェースを通じて使う汎用のモデルで、医療用のチャットボットではありません。また、「監査証跡が存在しない」は、この研究が調べたことではありません。2,160件の応答は保存され、臨床医が評価しています。患者は台本によるものなので、GDPRは当てはめません。EU AI Actの高リスクシステムにあたるものも示されていません。

### ブリーフのVAPについての記述

- **「ハッシュチェーンによる不変証明」「改ざん不能監査ログ」。** アンカー済みの記録は改ざん検知可能（tamper-evident）です（INT-006）。改変できないわけではありません。
- **「不正コピーを即時検知・証明可能」。** できません。ハッシュは内容を比べるためのものです。写しのハッシュは元のファイルと同じで、複製しても元のファイルは変わりません。複製の跡が残るとすれば、ファイルを置いていたシステムのアクセス記録です。
- **「リアルタイム検証」「自動フラグ」。** VAP自体は監視・介入・上書きの機能を持ちません（§4.4.4）。記録がそろっているかを確かめられるのは、アンカー時点・バッチ単位に限られます（§4.1.2）。
- **「責任所在を明確化」。** 記録は、行為を、記録された行為者に帰属させられます（§4.4.3）。誰に責任があるかは決めません。
- **「VAPの導入の緊急性」。** 削りました。外部の実装はなく、手続で受理されたEvidence Packもありません。

### ブリーフの見通し

「AIエージェントのメモリ/コンテキスト信頼モデル関連の追加開示」がどの公表を指すのかは分かりませんでした。この項目では何も確認していません。

### 検証報告と異なる扱いにした点

- HOLDを提案していました。VSOは上記の理由で記録します。
- 区分の案は「攻撃者によるAIの利用」でした。それを裏付ける出典はありません。
- モデルが提供されていることと、Googleが行動規範に署名したことを、一次資料で確認できていませんでした。VSOはGoogleのリリースノートを読みました。欧州委員会のページの一覧にはGoogleが載っています。
- 重大インシデントについての第55条1項(c)と、行動規範の5日という期限を挙げていました。VSOはどちらも引き継ぎません。同法の「重大インシデント」は、AIシステムが引き起こす害によって定義されています（第3条(49)）。5日の期限は、二次的な写しで読まれたものです。
- 互いに食い違う株価をいくつか挙げていました。VSOはReutersの説明だけを使います。

参照したVAP仕様は v1.2.0 Draft 3（SHA-256 `a35d5e08…19998`、vap-spec `d2561b4`で再計算）です。仕様の本文は変更していません。過去の`excluded_counts`も変更していません。
