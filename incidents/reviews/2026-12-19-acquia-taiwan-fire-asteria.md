# Acquia, Taiwan's fire-service dispatch systems, Asteria, and the "about 40 states" figure — source review

- Review date / 確認日: **2026-12-19 (Asia/Tokyo)**
- Scope / 対象: **An 18 December 2026 monitoring brief that reported four items and one statistic, together with a verification report on that brief**
- Record decision / 登録判断: **three new records**, each PUBLISH WITH CORRECTIONS: V1118ACQUIA, V1116TWFIRE and V1124ASTERIA. In the brief's fourth item, the multistate figure is **DO-NOT-PUBLISH-AS-NEW** and Connecticut is on **HOLD**. The insurance-claims statistic is not an incident and is not recorded.

Disclosure: this review was prepared with Claude, a model made by Anthropic. None of the three records names a product of an AI provider. VSO develops VAP, which the brief proposed as a subject of research in each item.

## English

None of the three was in the register at vcp-site `fded5c8` (128 records).

### Acquia (V1118ACQUIA)

Read in the browser on 19 December (Japan): the full text of Acquia's preliminary incident report of 16 December. Read as a text extract: CMSWire's article of 25 November. Corrections to the brief:

- **"AI-agent attack".** Acquia's words are "ARTEX-style, AI-assisted". It does not use the term AI agent. Its reasons are the ARTEX name left on resources the intruder created and the speed at which stolen keys were tried across cloud accounts.
- **"AI used: ARTEX-type attack platform".** Confirmed as the company's own description. ARTEX, on Acquia's account, is a tool released as a penetration-testing framework. It is not a model, and no model or provider is named.
- **"Signing keys and the audit-log platform were compromised" (UNCONFIRMED for the log platform).** The report says the intruder read stored secrets and signing keys and lists a log platform among the systems reached. It does not say that any log was altered or deleted, what the signing keys are for, or whether they were used.
- **"Detailed report".** The document is a preliminary report. A final root-cause analysis is promised.
- **Dates.** 18 to 23 November is the period for Acquia Cloud; Web Governance and Acquia DAM have their own. CMSWire reports that the status page dated the start of the activity to 19 November and that customers were asked to review logs back to 16 November.
- **Remedies.** All four that the brief lists are in Acquia's own list of improvements, including the verification of revocation. They are stated plans.

VSO does not link the case to V1202MOXFIVE or to other records that mention ARTEX. The scope rule of 16 December on defects in record-keeping is not the basis for this record: this is an intrusion, not a disclosed defect in how a system writes its own audit record.

### Taiwan's fire-service dispatch systems (V1116TWFIRE)

Read in the browser: the Investigation Bureau's release and the Central News Agency's article, both of 16 November. Read as a text extract: Newtalk's article of the same day. Corrections to the brief:

- **"AI used: BOSSAI".** BOSSAI is the name the Bureau gives to the automated attack system that the suspects are said to have set up. No model is named.
- **"Several AI agents".** The Bureau's statement. The prosecutors' release, as reported by CNA, does not mention AI.
- **A second route.** The prosecutors also describe radio equipment set to the fire department's channels and the suspected interception of dispatch traffic.
- **"Detained those involved".** Two of the three suspects were detained incommunicado, the third was released on bail, detention of a fourth man was refused, and the funeral operator was detained in the fraud case.
- **Remedies.** They are the Taoyuan Fire Department's, as reported by Newtalk, and are not in the Bureau's release.
- **"Information obtained by AI agents was used directly in real-world crime" (UNCONFIRMED).** These are allegations at the investigation stage. No indictment or judgment was found.

The announcement is a month old. It is recorded now because it was not in the register; the ID carries the date of the announcement, and the event date is April 2026. VSO does not record the suspects' surnames. Only Taiwan's law is in view.

### Asteria (V1124ASTERIA)

Read in the browser: the question-and-answer page as updated on 18 December and the announcements of 8, 16 and 18 December. Read as a text extract: the notice of 3 December. Corrections to the brief:

- **"AI involvement explained on 15 December" (UNCONFIRMED).** No document of that date was found. The statement is an undated answer on the Q&A page.
- **"The company judges AI involvement highly likely".** Confirmed as an assessment. The ground given is the method of the attack, which the same page does not disclose, and the answer does not say which intrusion it covers.
- **"Integration permissions granted to the contract-management system were abused" (UNCONFIRMED).** Not in the documents as they stood on 18 December.
- **Figures.** The company's numbers changed between 8 and 18 December (up to 20,635 account records, then 19,584; up to 2,543 inquiries, then 3,444), and password hashes, first described as not included, are now described as possibly included.
- **"63 API keys".** Confirmed from the press release of 18 December (2 and 61). The Q&A page updated the same day gives 2 and 31.
- **"Review of system-integration permissions" (UNCONFIRMED).** Not listed by the company.

Only Japan's law is in view. The company says it has reported to the Personal Information Protection Commission; the reporting duty is in Article 26 of the Act on the Protection of Personal Information (<https://laws.e-gov.go.jp/law/415AC0000000057>).

### US state unemployment systems ("about 40 states": DO-NOT-PUBLISH-AS-NEW; Connecticut: HOLD)

- **"About 40 states".** The Wall Street Journal's article is behind a paywall and was not read. According to the verification report, other outlets carry the figure as "close to 40" from an unnamed federal official, and it counts states that repelled attacks as well as states that were entered. No state or federal primary statement seen by VSO gives the number. V1208MARYLAND already records the Associated Press's figure of 17 as unconfirmed. A second anonymous figure, with a different source and a different definition, is not a new primary fact, and no follow-up is added.
- **"17 or more, then about 40".** Removed. The two numbers come from different unnamed officials and count different things.
- **Connecticut.** The Department of Labor's release of 16 December, read as a text extract, says that personal data and banking information of 66,399 people were exposed, about 3% of 2.2 million past and present filers, that no unemployment funds were stolen and that the system is expected back on 22 December. It does not mention AI and says no technical update is available. CT Mirror reports that the state's chief information officer spoke at a press conference on 17 December about AI-supported attacks in general.
- **"State senators said in an official statement on 17 December that it was an AI-assisted attack" (UNCONFIRMED).** VSO did not find such a statement. The verification report read one senator's statement of that date and found no mention of AI; VSO did not read it.

Connecticut's department is a different affected body from Maryland's, so it would be a record of its own and not a follow-up to V1208MARYLAND. It is on HOLD until a primary source from the state describes this attack as AI-assisted.

### Insurance claims, and the brief's three exclusions

The Financial Times's report on cyber-insurance claims is a statistic, not an incident, and is not recorded; VSO did not read the article. Mercor, the US State Department and Ardian stay excluded, as the brief proposed: on the verification report's reading, none of the affected bodies has said that AI was involved. VSO did not re-read those sources.

### Where this review departs from the verification report

- It could not find Asteria's press release of 18 December and treated its address as possibly invented. The page exists, and VSO read it.
- It judged "63 API keys" contradicted, from the Q&A page alone. The press release gives 61 for Click and the Q&A gives 31. VSO records the brief's figure as confirmed from the release and notes that the company's two pages differ.
- It proposed the access of 17 December as a dated follow-up to the Asteria record. Everything in the record was already published when VSO first verified it, so it is in the initial summary; `later` is for disclosures after that.
- It rated "AI used: ARTEX-type platform" and "AI used: BOSSAI" unconfirmed. VSO records both as confirmed statements of the company and of the Bureau, with the correction that neither is a model.
- It left the evidence questions open because it could not retrieve their definitions. VSO assigns T5, T6 and T10 to Acquia; T9 and T10 to Taiwan; T1, T7, T9 and T10 to Asteria.
- It rated the Connecticut senators' statement contradicted. VSO did not read the statement and records it as unconfirmed.
- It carried the Taiwan suspects' surnames. VSO leaves them out.

### The brief's VAP proposals

- **"VAP/VCP" in every item.** VCP is the profile for algorithmic trading. No item involves a trading decision, and VCP does not apply to any of them.
- **"Design the trust boundary of evidence for a simultaneous compromise of signing keys and the audit-log platform", proposed as a new test case.** Acquia does not say that its logs were compromised. The underlying question is already in the CHANGE-002 preparation register as candidate F12 (key-compromise declarations), which is not adopted, and is question T6 in the incident library. What v1.2 says: external anchoring is required at every conformance level (INT-006), an anchor continuity plan must keep local copies of AnchorRecords (INT-007), and omission from an anchored batch is detectable at batch granularity (INT-008). What it does not say: it defines no time-stamped declaration that a signing key was compromised and does not require recording keys or anchoring credentials to sit outside the trust boundary of the party being recorded. The English test-case name in the brief, "independent observation trail" and "the trust boundary and independence of external anchors" are not specification vocabulary.
- **Priorities marked "extremely high".** Removed. The register assigns no priorities, and nothing in it is adopted.
- **"Not only stopping fraudulent transactions"** (the unemployment item). VAP does not stop transactions. It works on records after the fact.
- **"Independently reconcile authorised and actual operations"** (Asteria). A valid credential does not show authorisation (question T5), but the company has not disclosed how access was gained, so the proposal has no stated facts to rest on.
- **"Link unauthorised operations to real-world harm through evidence across organisations"** (Taiwan). v1.2 lets parties that arranged it in advance check corresponding records against each other (XREF, TRC-005). Nothing suggests such an arrangement existed.
- **"Prevention effect not yet demonstrated"** (the brief's closing note). VAP has no prevention function to demonstrate. It has no external implementation, and no Evidence Pack has been accepted in any proceeding.

### Not established

Acquia: who was responsible, how the first credentials were obtained, the purpose, the number of customers affected, what the signing keys are for, the state of the logs, and the model, if any. Taiwan: whether anyone has been indicted, the number of records, the model, the method of entry, and what "cross-border" means beyond servers abroad. Asteria: the method, which intrusion the answer about AI covers, when that answer was added, which count of API keys is right, and the attacker. United States: the basis for "close to 40", and whether Connecticut attributes this attack to AI.

The VAP specification referenced is v1.2.0 Draft 3 (SHA-256 `a35d5e08…19998`, re-computed at vap-spec `9528995`). No specification text is changed. Historical `excluded_counts` are not changed.

## 日本語

3件とも、vcp-site `fded5c8`（128件）の時点で登録簿にありませんでした。

開示：この確認メモは、AnthropicのモデルであるClaudeを使って作成しました。3件の記録のいずれにも、AI事業者の製品名は出てきません。VSOはVAPを開発しており、ブリーフは各項目でVAPを研究の題材として挙げていました。

### Acquia（V1118ACQUIA）

12月19日（日本時間）にブラウザで読んだもの：Acquiaの12月16日の予備的な事故報告の全文。抽出した本文で読んだもの：CMSWireの11月25日の記事。ブリーフへの訂正は次のとおりです。

- **「AIエージェント型攻撃」。** Acquiaの語は「ARTEX-style, AI-assisted」です。AIエージェントという語は使っていません。理由として挙げているのは、侵入者が作ったリソースにARTEXの名前が残っていたことと、盗んだ鍵を複数のクラウドアカウントに試す速さです。
- **「使用AI：ARTEX型攻撃基盤」。** 同社自身の説明として確認しました。Acquiaの説明でも、ARTEXはペネトレーションテスト用の枠組みとして公開されたツールです。モデルではなく、モデルや提供者の名前は挙げられていません。
- **「署名鍵・監査ログ基盤が侵害」（ログ基盤についてはUNCONFIRMED）。** 報告は、侵入者が保存された秘密情報と署名鍵を読み取ったとし、到達されたシステムの一つにログ基盤を挙げています。ログが改変・削除されたかどうか、署名鍵の用途、署名鍵が使われたかどうかは書かれていません。
- **「詳細報告」。** 文書は予備報告です。最終的な根本原因の分析は後日示すとしています。
- **日付。** 11月18日から23日はAcquia Cloudの期間で、Web GovernanceとAcquia DAMは別の日付です。CMSWireによれば、ステータスページは活動の開始を11月19日としており、顧客には11月16日まで遡ってログを確認するよう求めました。
- **再発防止策。** ブリーフが挙げた4点は、失効の確認を含め、いずれもAcquia自身の改善の一覧にあります。同社が述べる計画です。

VSOはこの件を、V1202MOXFIVEとも、ARTEXに触れるほかの記録とも結び付けません。12月16日に定めた、記録の仕組みの欠陥についての対象範囲の規則は、この記録の根拠ではありません。これは侵入であって、システムが自らの監査記録を書く仕組みの欠陥が公表されたものではないためです。

### 台湾の消防の派遣システム（V1116TWFIRE）

ブラウザで読んだもの：調査局の発表と中央通訊社（CNA）の記事（どちらも11月16日）。抽出した本文で読んだもの：Newtalkの同日の記事。ブリーフへの訂正は次のとおりです。

- **「使用AI：BOSSAI」。** BOSSAIは、容疑者らが構築したとされる自動攻撃システムに調査局が付けている名前です。モデルの名前は挙げられていません。
- **「複数のAIエージェント」。** 調査局の説明です。CNAの報道の範囲では、検察の発表はAIに触れていません。
- **もう一つの経路。** 検察は、消防局の専用チャンネルを設定した無線機と、派遣の通信の傍受の疑いも挙げています。
- **「関係者の身柄を拘束」。** 容疑者3人のうち2人が勾留と接見禁止、1人は保釈、4人目の男性は勾留が認められず、葬儀業者は詐欺事件で勾留されています。
- **再発防止策。** 桃園市消防局のもので、Newtalkの報道によります。調査局の発表にはありません。
- **「AIエージェントが取得した機密情報が現実社会での犯罪に直接利用された」（UNCONFIRMED）。** 捜査段階の主張です。起訴も判決も見つかっていません。

発表から1か月たっています。登録簿になかったため、いま記録します。IDは発表の日付により、発生の時期は2026年4月です。容疑者の姓は記録しません。対象とするのは台湾の法だけです。

### アステリア（V1124ASTERIA）

ブラウザで読んだもの：12月18日に更新された質問と回答のページ、12月8日、16日、18日の発表。抽出した本文で読んだもの：12月3日の第一報。ブリーフへの訂正は次のとおりです。

- **「AI関与についての説明は12月15日」（UNCONFIRMED）。** その日付の文書は見つかりませんでした。記述は、Q&Aのページにある日付のない回答です。
- **「被害企業が可能性が高いと判断」。** 同社の判断として確認しました。理由は攻撃の手法とされていますが、同じページはその手口を開示しておらず、回答がどの不正アクセスを指すのかも示していません。
- **「契約管理システムに付与されていた連携権限が悪用された」（UNCONFIRMED）。** 12月18日時点の文書にはありません。
- **件数。** 同社の数字は12月8日と18日で変わりました（アカウント情報は最大20,635件から19,584件へ、問い合わせは最大2,543件から3,444件へ）。パスワードは、当初は含まれないとされていましたが、いまはハッシュ値を含む可能性があるとされています。
- **「APIキー63件」。** 12月18日のプレスリリースで確認しました（2件と61件）。同じ日に更新されたQ&Aのページは、2件と31件としています。
- **「システム間連携権限の見直し」（UNCONFIRMED）。** 同社は挙げていません。

対象とするのは日本の法だけです。同社は個人情報保護委員会に報告したとしています。報告の義務は、個人情報の保護に関する法律第26条にあります（<https://laws.e-gov.go.jp/law/415AC0000000057>）。

### 米国の州の失業保険システム（「約40州」はDO-NOT-PUBLISH-AS-NEW、コネティカット州はHOLD）

- **「約40州」。** Wall Street Journalの記事は有料で、読んでいません。検証報告によれば、ほかの媒体はこの数字を、匿名の連邦当局者による「40近く」として伝えており、侵入された州だけでなく、攻撃を退けた州も数えています。この数を示した州や連邦の一次の発表は、VSOが確認した範囲にはありません。V1208MARYLANDは、AP通信の17という数をすでに未確認として記録しています。出所も定義も異なる2つ目の匿名の数字は、新しい一次の事実ではないため、続報は加えません。
- **「17州以上から約40州へ」。** 採りません。2つの数字は別々の匿名の当局者によるもので、数えているものも違います。
- **コネティカット州。** 労働局の12月16日の発表（抽出した本文で読んだもの）は、66,399人の個人データと銀行関連の情報が露出したとし、過去と現在の申請者220万人の約3%に当たるとしています。失業保険の資金は盗まれておらず、システムは12月22日に再開の見込みです。AIには触れておらず、技術面の新しい情報はないとしています。CT Mirrorによれば、州の最高情報責任者が12月17日の記者会見で、AIに支援された攻撃一般について話しました。
- **「州上院議員らが12月17日の公式声明でAI支援型攻撃と説明」（UNCONFIRMED）。** そのような声明は見つかりませんでした。検証報告は、その日付の上院議員1人の声明を読み、AIへの言及はなかったとしています。VSOはその声明を読んでいません。

コネティカット州の労働局は、メリーランド州とは別の被害主体です。記録するなら独立の記録で、V1208MARYLANDへの続報ではありません。州の一次資料がこの攻撃をAIに支援されたものと述べるまで、HOLDとします。

### 保険金請求の統計と、ブリーフが除外した3件

Financial Timesのサイバー保険の請求についての報道は統計で、事件ではないため記録しません。VSOは記事を読んでいません。Mercor、米国務省、Ardianは、ブリーフの提案どおり除外のままとします。検証報告の読みでは、どの被害主体もAIの関与を述べていません。VSOはこれらの資料を読み直していません。

### 検証報告と異なる扱いにした点

- アステリアの12月18日のプレスリリースを見つけられず、アドレスが捏造である疑いを挙げていました。ページは実在し、VSOは読みました。
- Q&Aのページだけから、「APIキー63件」は否定されると判定していました。プレスリリースはClickを61件、Q&Aは31件としています。VSOは、ブリーフの数字をプレスリリースで確認できたものとして記録し、同社の2つのページが食い違っていることを注記します。
- 12月17日の不正アクセスを、アステリアの記録への日付つきの続報とする案でした。記録の内容はすべて、VSOが最初に確認した時点で公表済みだったので、最初の要約に入れました。`later`は、その後の開示のための欄です。
- 「使用AI：ARTEX型攻撃基盤」と「使用AI：BOSSAI」を未確認としていました。VSOはどちらも、会社と調査局の説明として確認できたものとし、どちらもモデルではないという訂正を付けます。
- 証拠の問いは、定義を取得できなかったため保留としていました。VSOは、AcquiaにT5、T6、T10、台湾にT9、T10、アステリアにT1、T7、T9、T10を割り当てます。
- コネティカット州の上院議員の声明を、否定されると判定していました。VSOはその声明を読んでおらず、未確認として記録します。
- 台湾の容疑者の姓を載せていました。VSOは載せません。

### ブリーフのVAPに関する提案

- **各項目の「VAP/VCP」。** VCPはアルゴリズム取引のプロファイルです。どの項目も取引の判断に関わるものではなく、VCPはいずれにも当てはまりません。
- **「署名鍵と監査ログ基盤が同時に侵害された場合を想定し、証拠の信頼境界を設計する」を新しいテストケースとする提案。** Acquiaは、ログが侵害されたとは述べていません。もとになる問いは、CHANGE-002準備用登録簿の候補F12（鍵侵害の宣言、未採択）としてすでにあり、事件ライブラリの問いT6でもあります。v1.2が述べていること：外部アンカーはすべての適合レベルで必須（INT-006）、アンカー継続計画ではAnchorRecordの手元の写しを保持する（INT-007）、アンカー済みのバッチからの省略はバッチ粒度で検出できる（INT-008）。述べていないこと：署名鍵が侵害されたことを時刻つきで宣言する仕組みは定めておらず、記録用の鍵やアンカー用の資格情報を、記録される側の信頼境界の外に置くことも求めていません。ブリーフの英語のテストケース名、「独立観測証跡」、「外部アンカーの信頼境界と独立性」は、仕様の語彙ではありません。
- **優先度「極めて高い」。** 採りません。登録簿は優先度を付けておらず、採択されたものもありません。
- **「不正取引の阻止だけでなく」（失業保険の項目）。** VAPは取引を止めません。事後の記録を扱うものです。
- **「認可された操作と実際の操作を独立して照合する」（アステリア）。** 有効な資格情報は認可を示しません（問いT5）。ただし、同社は侵入の方法を開示しておらず、この提案が拠って立つ事実は示されていません。
- **「デジタルの無許可操作と現実社会の被害を、組織横断的な証跡で関連付ける」（台湾）。** v1.2では、事前に取り決めた当事者どうしが、対応する記録を突き合わせられます（XREF、TRC-005）。この件にそのような取り決めがあったことを示すものはありません。
- **「事故防止効果は実証されていない」（ブリーフの末尾の注記）。** VAPには、実証の対象となる防止の機能がありません。外部実装はなく、手続で受理されたEvidence Packもありません。

### 確定していないこと

Acquia：誰の仕業か、最初の認証情報の入手経路、目的、影響を受けた顧客の数、署名鍵の用途、ログの状態、モデル（使われていた場合）。台湾：起訴の有無、件数、モデル、侵入の方法、域外のサーバー以外に「跨國」が何を指すか。アステリア：手口、AIについての回答がどの不正アクセスを指すか、その回答が加えられた日、APIキーの件数のどちらが正しいか、攻撃者。米国：「40近く」の根拠、コネティカット州がこの攻撃をAIによるものとしているかどうか。

参照したVAP仕様は v1.2.0 Draft 3（SHA-256 `a35d5e08…19998`、vap-spec `9528995` で再計算）です。仕様の本文は変更していません。過去の`excluded_counts`も変更していません。
