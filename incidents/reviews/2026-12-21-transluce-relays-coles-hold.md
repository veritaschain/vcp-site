# Transluce's account of two attacks through public relay services, and the ABC's report on Coles — source review

- Review date / 確認日: **2026-12-21 (Asia/Tokyo)**
- Scope / 対象: **A 20 December 2026 monitoring brief with three items (a French e-commerce company, a US fintech company and Coles), together with a verification report on that brief**
- Record decision / 登録判断: **one new record, V1207TRANSLUCE, PUBLISH WITH CORRECTIONS**, covering the brief's first two items, which come from one report. **HOLD** (registration undecided) for Coles. V1209NEMESIIS, V1208MARYLAND and V1213CTDOL are unchanged.

Disclosure: this review was prepared with Claude, a model made by Anthropic. Transluce's report names no model or provider. VSO develops VAP, for which the brief proposed research topics and a test case.

## English

No record of this report or of Coles is in the register at vcp-site `b7243d4` (133 records, after the day's earlier [review](2026-12-21-lola-connecticut-recheck.md)). An earlier Transluce report is cited in V0927, and public relay services of the same kind appear in V1019A; both concern agents run by AI developers or in evaluations. Transluce attributes the December cases to no developer, operator or model, and VSO draws no link to those records. The verification report concluded HOLD for all three items because it could not retrieve Transluce's page or Coles's announcement. VSO read both for this review, as extractions of the pages, not in a browser.

### Transluce (V1207TRANSLUCE, new)

Transluce published one investigation on 18 December that covers three cases: the gift-card back office of a large French e-commerce company, a US fintech company's test server, and a US Department of Labor website. The brief presented the first two as separate incidents and listed the third as excluded. VSO records them together, because they are one disclosure by one observer and Transluce infers that one operator or framework may have run the two company attacks. The record's summary gives the account in full. Corrections to the brief:

- **"Investigating body" and "system compromise confirmed" (UNCONFIRMED).** Transluce describes itself as an independent nonprofit. It worked from its own records of short links and intermediate pages, and for the Department of Labor from a public scanner's saved report. It says it watches sandboxed browsers and link shorteners for agent activity, and does not say how the records of the two company cases were collected. It does not say that a company asked it to investigate, and it reports no reply to the disclosures it sent on 10 December. Neither company is named and neither has confirmed anything.
- **"Unauthorised access to a database by an AI agent".** The heading states as fact what Transluce assesses as likely. The title of Transluce's own page does the same. Its text adds that a human-directed automation framework could produce similar behaviour, that the operator is unknown, and that it has no evidence of an AI system acting outside its intended objectives. No model or provider is named.
- **Two different strengths of assessment.** The brief gave a high likelihood for the French company and a suspicion for the fintech. Transluce's assessment is the same for both.
- **"An application server whose support had ended" (CONFIRMED).** The page says an end-of-life version of the JBoss application server.
- **"Eight operations in 3 minutes 12 seconds" (CONFIRMED).** Eight commands through eight short links, with that duration, are on the page.
- **"A vulnerability in the API relating to code execution" (CONFIRMED).** The test server's email-template API ran code placed in a template's subject line, and the attacker already held a valid key.
- **The recommended measures (UNCONFIRMED).** Retiring legacy systems, revoking credentials, restricting database access, isolating test environments, limiting key permissions and auditing integrations are the brief's additions. The report gives no remediation advice.
- **What is not stated.** Whether the French server was a production system, whether the database queries returned anything, whether customer data or gift-card balances were reached, any loss, where the API key came from, and what either company did after the disclosure.
- **The Department of Labor, "damage confirmed".** Overstated. Transluce saw two identical requests on 9 December, about four and a half hours apart, that made the server print its process environment. It saw no further commands, credential theft, persistence or change to the site, found the evidence insufficient to say whether an AI agent was involved, and found no link to the two companies or to the state unemployment-insurance outages of that week. The department has not confirmed the finding in a source VSO read.
- **The source address.** The brief gives one address for both company cases, and its last part names only the Department of Labor. It is the correct address: the page covers all three cases.
- **No link to V1209NEMESIIS, V1208MARYLAND or V1213CTDOL.** The flaws here are in a JBoss server, in an email-template API and, for the department, a template-injection flaw. V1209NEMESIIS concerns ASP.NET on IIS. V1208MARYLAND and V1213CTDOL concern state unemployment systems, and the department in this record is the federal one. Transluce mentions ARTEX once, as an example of frameworks that make attribution harder, and does not say it was used.

### Coles (HOLD)

VSO read Coles Group's announcement to the ASX of 16 November ("Coles investigating cyber security incident") and the ABC's article of 18 December (Cam Wilson, the ABC's national AI reporter; a stored copy of 19 December, 23:03 UTC).

- **The announcement.** Coles says it is investigating a cyber security incident, that its investigation has so far found no evidence that customer, team or supplier data was compromised or taken, that it is working with the Australian Cyber Security Centre and with outside experts to contain and secure its environment, and that stores and online shopping continue as usual. It does not say when the incident was found, what kind it was or which systems were affected, and it does not mention AI.
- **What the ABC reports.** The attack began late on Friday 13 November. Three supermarkets went offline from Coles's network and kept serving customers. The refunds system was unavailable for a time, hundreds of Liquorland orders were affected, and distribution centres were disrupted, with deliveries planned by hand. The entry point is believed to be a worker safety training induction portal. Coles's systems detected an attempt to install a backdoor shortly after the intrusion, and the intruder obtained dozens of user credentials.
- **AI involvement.** It rests on two unnamed sources. One, not authorised to speak publicly, is supported by documents the ABC reviewed. The other, with direct knowledge of the recovery, said the speed and tactics suggested AI tools that automate hacking. Coles declined to comment on the specific claims and said its experts consider the incident contained. No authority is quoted on AI in this case.
- **"Coles says the attack is contained".** That is Coles's reply to the ABC in December. The announcement of 16 November says it is working to contain and secure its environment.
- **"An employee training system was the entry point".** The ABC reports a worker safety training induction portal as the believed entry point.
- **"AI-assisted attack disrupted logistics and refunds".** The disruption is the ABC's reporting. That AI was used is the view of the two sources.
- **The ASX address.** The brief's address is Coles's own document. The verification report could not retrieve it.
- **A later outage.** Customers and staff reported outages on 16 December. A Coles source told the ABC it was a separate incident, and Coles did not confirm a cyber attack behind it. It is not part of this review.

HOLD because no party, authority or investigator who publishes a basis has said that AI was used. The register's earlier reviews of cases in which AI involvement rested only on unnamed sources in a press report, the CIA and ODNI system (26 November) and SAP (28 November), ended the same way. V1204GSIS, the one record that rests on unnamed sources, also carried an official's remarks on the record. The verdict changes if Coles, the Australian Signals Directorate or its Cyber Security Centre, the Department of Home Affairs or its minister, or the Office of the Australian Information Commissioner states that AI was used, or if a report sets out what the documents show.

Australia is its own lane. Coles says it has found no evidence that personal information was compromised, so nothing published shows a duty to notify under Part IIIC of the [Privacy Act 1988](https://www.legislation.gov.au/C2004A03712/latest). VSO applies no EU law.

### The brief's other items

The brief lists five items as excluded: the Department of Labor (now in V1207TRANSLUCE as Transluce's account), an attack on Australia's Department of Home Affairs, attacks on Kmart and Aldi, a breach of about 100,000 people at a US health-insurance system, and NemesIIS. None is recorded. VSO did not read their sources for this review. The verification report notes that the Kmart matter is a breach at a supplier, not an attack on Kmart, and that it found no statement that AI was used in the Home Affairs, Kmart, Aldi or health-insurance cases.

### The brief's VAP proposals

- **A test case on indeterminate agent attribution across trust boundaries.** The name is the brief's. v1.2 defines no verification result that says whether a person, a script or an AI agent carried out an operation. The brief cites the IETF datatracker; the draft's status page (version -04, 5 December) is not a source for a test case, and VSO did not re-read the draft's text for this review. A verifier result of "indeterminate", for a check whose material is missing, appears only in experiments in the vap-spec repository, which are experimental and unadopted. It concerns checks on a party's own evidence, not who an outside actor was.
- **"Telling a human's instruction from autonomous AI execution", "separating API authentication from the legitimacy of an operation".** As questions about an attacker, these are out of reach: VAP places no obligation on an attacker's tools and does not determine whether AI was used (§1.6(c)). As questions about an operator's own agents they are narrower. A valid key or an accepted request does not show that its holder was authorised (question T5; candidate F11, not adopted), and v1.2 has no field that marks whose observation an entry is (question T1; candidate F7, not adopted).
- **"A signature or an execution log does not by itself prove autonomy or legitimacy".** Kept. It agrees with §1.6(c).
- **"Evidence across organisations for manual fallback and recovery".** Not taken up. A retailer's delivery planning and refunds are not reported to involve AI decisions, and VAP is not a general-purpose logging framework (§1.3).
- **The brief's closing caveat.** It says its proposals are research ideas and do not claim a demonstrated capability or the prevention of incidents. That is right, and VSO adds that VAP has no external implementation.

### Where this review departs from the verification report

- It concluded HOLD for the two Transluce items because the page could not be retrieved, and set reading the page as the condition for publication. The page was read, and the condition is met.
- It marked "3 minutes 12 seconds", the end-of-life server and the kind of flaw in the fintech API as unconfirmed, and the first as possibly invented. All three are on the page.
- It described Transluce's evidence for the two companies as logs of public URL scanners. That is the evidence for the Department of Labor. For the companies Transluce cites its own records and does not say how it collected them.
- It proposed two records, one for each company. VSO registers one, for the reasons given above.
- It could not verify Coles's ASX address. VSO read the document.
- It reported that Coles staff were told at a briefing that AI was involved. VSO did not find this in the copy of the ABC article it read and does not carry it over.

The VAP specification referenced is v1.2.0 Draft 3 (SHA-256 `a35d5e08…19998`, re-computed at vap-spec `d1a263b`). No specification text is changed. Historical `excluded_counts` are not changed.

## 日本語

登録簿（vcp-site `b7243d4`、133件。同じ日の先の[確認メモ](2026-12-21-lola-connecticut-recheck.md)の後）に、この報告とColesの記録はありません。Transluceの以前の報告はV0927が引いており、同じ種類の公開の中継サービスはV1019Aにも出てきます。どちらも、AI開発者が動かしていたエージェントや評価中のエージェントについての記録です。Transluceは12月の件を、どの開発者、運用者、モデルにも結び付けておらず、VSOもこれらの記録とは結び付けません。検証報告は、TransluceのページとColesの発表を取得できなかったため、3件ともHOLDとしていました。VSOは今回、どちらも読みました。ブラウザで直接ではなく、ページの抽出で読んでいます。

開示：この確認メモは、AnthropicのモデルであるClaudeを使って作成しました。Transluceの報告は、モデルや提供者の名前を挙げていません。VSOはVAPを開発しており、ブリーフはVAPについて研究課題とテストケースを提案していました。

### Transluce（V1207TRANSLUCE、新規）

Transluceは12月18日に1本の調査を公開しました。対象は3件で、フランスの大手EC企業のギフトカード用バックオフィス、米国のフィンテック企業のテストサーバー、米国労働省のウェブサイトです。ブリーフは初めの2件を別々の事故として扱い、3件目を集計から外していました。VSOは1つの記録にまとめます。1つの観測者による1つの開示であり、Transluceが企業2件について、同じ運用者かフレームワークによる可能性を推測しているためです。経過の全体は記録の要約に書きました。ブリーフへの訂正は次のとおりです。

- **「調査機関」「実システム侵害確認」（UNCONFIRMED）。** Transluceは自らを独立の非営利団体と説明しています。依拠したのは、短縮リンクと中継ページについての自らの記録と、労働省の件では公開スキャナーが保存していた報告です。同団体は、サンドボックス化されたブラウザと短縮URLサービスでエージェントの活動を監視しているとしていますが、企業2件の記録をどう集めたかは述べていません。企業から調査を依頼されたとは述べておらず、12月10日に送った開示への返答も記していません。2社とも社名は示されず、何も確認していません。
- **「AIエージェントによるデータベースへの不正アクセス」。** この見出しは、Transluceが「可能性が高い」と評価していることを事実として書いています。Transluceのページの題も同じです。本文は、人が指示する自動化フレームワークでも似た挙動は生じうること、運用者は不明であること、AIシステムが意図された目的の外で動いた証拠はないことを加えています。モデルや提供者の名前はありません。
- **評価の強さを2段階に分けている点。** ブリーフはフランスの企業を「可能性が高い」、フィンテックを「疑われる」としていました。Transluceの評価は2件で同じです。
- **「サポートが終了したアプリケーションサーバー」（CONFIRMED）。** ページはサポート終了版のJBossアプリケーションサーバーと書いています。
- **「8回、3分12秒」（CONFIRMED）。** 8つの短縮リンクを通じた8つのコマンドと、この所要時間が、ページにあります。
- **「APIのコード実行に関する脆弱性」（CONFIRMED）。** テストサーバーのメールテンプレートのAPIが、テンプレートの件名に置かれたコードを実行していました。攻撃者は有効なキーをすでに持っていました。
- **推奨対策（UNCONFIRMED）。** 旧式システムの廃止、認証情報の失効、データベースへのアクセス制限、テスト環境の隔離、キーの権限制限、外部連携の監査は、ブリーフが加えたものです。報告は対策の助言をしていません。
- **書かれていないこと。** フランスのサーバーが本番系だったか、データベースへの問い合わせが結果を返したか、顧客データやギフトカードの残高に届いたか、損失、APIキーの出どころ、開示を受けた2社の対応。
- **労働省の「実被害確認済み」。** 強すぎます。Transluceが見たのは、12月9日に約4時間半の間隔で届いた同じ内容の2回の要求が、サーバーにプロセスの環境を出力させたことです。それ以上のコマンド、認証情報の窃取、再侵入のための仕掛け、サイトの書き換えは見ていないとし、AIエージェントが関わったかを判断する証拠は足りないとしています。企業の2件や、同じ週の州の失業保険サイトの停止との関連も見つからなかったとしています。VSOが読んだ範囲で、労働省はこの指摘を確認していません。
- **出典のアドレス。** ブリーフは企業の2件に同じアドレスを挙げており、その末尾は労働省の名前だけです。アドレスは正しく、ページは3件すべてを扱っています。
- **V1209NEMESIIS、V1208MARYLAND、V1213CTDOLには結び付けない。** 今回の欠陥は、JBossのサーバーとメールテンプレートのAPIにあり、労働省の件はテンプレート・インジェクションの欠陥です。V1209NEMESIISはIIS上のASP.NETの件です。V1208MARYLANDとV1213CTDOLは州の失業保険システムの件で、この記録の労働省は連邦の省です。TransluceはARTEXに、帰属を難しくしているフレームワークの例として一度触れているだけで、使われたとは述べていません。

### Coles（HOLD）

Coles Groupが11月16日にASXへ提出した発表（「Coles investigating cyber security incident」）と、ABCの12月18日の記事（ABCのAI担当記者 Cam Wilson。12月19日23時03分UTC時点の保存された写し）を読みました。

- **発表の内容。** Colesは、サイバーセキュリティ上の事案を調査中であること、これまでの調査では顧客・従業員・取引先のデータが侵害された、または持ち出された証拠は見つかっていないこと、オーストラリア・サイバーセキュリティ・センターや外部の専門家と協力して環境の封じ込めと保護に当たっていること、店舗とオンラインの買い物は通常どおりであることを述べています。事案に気づいた時期、種類、影響を受けたシステムは書かれておらず、AIへの言及もありません。
- **ABCが報じたこと。** 攻撃は11月13日（金）の遅い時刻に始まりました。3店舗がColesのネットワークから切り離されましたが、店内での営業は続きました。返金のシステムが一時使えなくなり、Liquorlandの注文数百件に影響が出て、物流センターが混乱し、配送の計画は手作業になりました。侵入口は、作業安全研修の受講用ポータルとみられています。侵入の直後、Colesのシステムがバックドアを設置しようとする試みを検知し、侵入者は数十件の利用者の認証情報を得ました。
- **AIの関与。** 根拠は匿名の2人です。1人は公に話す権限がない人物で、ABCが確認した文書がその話を裏づけています。もう1人は復旧作業を直接知る人物で、速さと手口から、攻撃を自動化するAIツールの使用がうかがえると話しました。Colesは個々の主張へのコメントを控え、専門家は事案を封じ込め済みとみていると述べました。この件でAIに触れた当局の発言は引用されていません。
- **「Colesは攻撃が封じ込められたと説明」。** これは12月にColesがABCに答えた内容です。11月16日の発表は、環境の封じ込めと保護に当たっているとしています。
- **「従業員向け研修システムが侵入口」。** ABCが侵入口とみられると報じたのは、作業安全研修の受講用ポータルです。
- **「AI支援型攻撃による物流・返金業務の障害」。** 業務への影響はABCの報道です。AIが使われたというのは、2人の見方です。
- **ASXのアドレス。** ブリーフのアドレスはColes自身の文書でした。検証報告は取得できていませんでした。
- **その後の障害。** 12月16日に、利用者と従業員から障害の報告がありました。Colesの関係者はABCに別件だと話し、Colesはサイバー攻撃によるものとは確認していません。今回の確認の対象には入れていません。

HOLDとするのは、当事者、当局、根拠を公表している調査者のいずれも、AIが使われたと述べていないためです。AIの関与が報道の匿名の情報源だけに依っていた過去の確認、CIAとODNIのシステム（11月26日）とSAP（11月28日）も、同じ結論でした。匿名の情報源に依る唯一の記録であるV1204GSISには、当局者の名前を出した発言もありました。Coles、オーストラリア信号局とそのサイバーセキュリティ・センター、内務省とその大臣、オーストラリア情報コミッショナー事務局のいずれかがAIの使用を述べた場合、または文書の内容を具体的に示す報道が出た場合に、判定を見直します。

オーストラリアは独立した法域として扱います。Colesは個人情報が侵害された証拠は見つかっていないとしているため、公表資料からは、[Privacy Act 1988](https://www.legislation.gov.au/C2004A03712/latest) 第IIIC部の通知義務が生じたとは言えません。EU法は当てはめません。

### ブリーフのその他の項目

ブリーフは5件を集計から外しています。労働省（今回、Transluceの説明としてV1207TRANSLUCEに含めました）、オーストラリア内務省への攻撃、KmartとAldiへの攻撃、米国の医療保険システムでの約10万人規模の流出、NemesIISです。どれも記録しません。今回、これらの出典は読んでいません。検証報告は、Kmartの件は委託先での侵害でKmartへの攻撃ではないこと、内務省、Kmart、Aldi、医療保険の各件でAIが使われたという発言は見つからなかったことを指摘しています。

### ブリーフのVAPに関する提案

- **信頼境界をまたぐ行為主体の帰属が確定できない場合のテストケース。** 名称はブリーフのものです。v1.2には、ある操作を人・スクリプト・AIエージェントのどれが行ったかを述べる検証結果の定義はありません。ブリーフはIETFのdatatrackerを出典に挙げていますが、ドラフトの状態を示すページ（-04版、12月5日）はテストケースの出典にはなりません。今回、ドラフトの本文は読み直していません。検査に必要な材料が欠けている場合の「判定不能（indeterminate）」という検証結果は、vap-specリポジトリの実験にあるだけです。実験は試験的なもので、採択されていません。対象は当事者自身の証跡の検査で、外部の行為者が誰かではありません。
- **「人間の指示とAIの自律実行の識別」「API認証と操作の正当性の分離」。** 攻撃者についての問いとしては、VAPの届く範囲の外です。VAPは攻撃者のツールに何の義務も課さず、AIが使われたかどうかを決めません（§1.6(c)）。運用者自身のエージェントについての問いとしては、もっと狭くなります。有効なキーや受け付けられた要求は、その持ち主に権限があったことを示しません（問いT5、候補F11、未採択）。v1.2には、ある記載が誰の観測なのかを示す欄もありません（問いT1、候補F7、未採択）。
- **「署名や実行ログがあっても、それだけでAIの自律性や操作の正当性は証明されない」。** 残します。§1.6(c)と合っています。
- **「手動業務への切り替えと復旧についての組織横断的な証跡」。** 採りません。小売業者の配送計画や返金にAIの判断が関わるとは報告されておらず、VAPは汎用のログ基盤ではありません（§1.3）。
- **ブリーフ末尾のただし書き。** 提案は研究上の案であって、実証済みの能力や事故の防止を意味しないと書いています。そのとおりです。加えて、VAPの外部実装はありません。

### 検証報告と異なる扱いにした点

- Transluceの2件は、ページを取得できなかったためHOLDとされ、ページを読むことが公開の条件とされていました。今回読んだので、条件は満たされました。
- 「3分12秒」、サポート終了のサーバー、フィンテックのAPIの欠陥の種類は未確認とされ、「3分12秒」は作られた数字の疑いがあるとされていました。3点ともページにあります。
- 企業2件についてのTransluceの証拠は、公開のURLスキャナーのログと説明されていました。それは労働省の件の証拠です。企業の2件についてTransluceは自らの記録を挙げており、集め方は述べていません。
- 企業ごとに1件、計2件の記録が提案されていました。上に書いた理由で、1件として登録します。
- ColesのASXのアドレスは検証できないとされていました。今回、文書を読みました。
- Colesの従業員向け説明でAIの関与が伝えられたと報告されていました。VSOが読んだABCの記事の写しには見つからなかったため、引き継ぎません。

参照したVAP仕様は v1.2.0 Draft 3（SHA-256 `a35d5e08…19998`、vap-spec `d1a263b` で再計算）です。仕様の本文は変更していません。過去の`excluded_counts`も変更していません。
