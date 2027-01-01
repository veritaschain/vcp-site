# China's police and regulators on the bank-link attacks, Brunello Cucinelli, and Woolworths — source review

- Review date / 確認日: **2027-01-01 (Asia/Tokyo), second review**
- Scope / 対象: **A 31 December 2026 monitoring brief with two items and two cases that it left out, together with a verification report on that brief**
- Record decision / 登録判断: **two new records, V1230CUCINELLI and V1204WOOLWORTHS, each PUBLISH WITH CORRECTIONS**, and **two dated follow-ups to V1224BANKLINK**, which is DO-NOT-PUBLISH-AS-NEW. The attempts to break into Anthropic are not recorded.

Disclosure: this review was prepared with Claude, a model made by Anthropic. Anthropic is the subject of one of the cases left out. According to the American Hospital Association's [summary of an FBI report](https://www.aha.org/news/headline/2026-11-16-fbi-google-warn-threat-actors-using-artex-other-ai-platforms-accelerate-cyberattacks), ARTEX can be connected to models including Claude. No one outside VSO has reviewed this note. VSO develops VAP and VCP, which the brief discusses.

## English

VSO checked the register at vcp-site `c7a80df` (151 records). It held the attacks in China, recorded on 28 December, and neither of the two companies. On 1 January (Japan) it read in full, in a browser: the [warning of the Criminal Investigation Bureau](https://www.thepaper.cn/newsDetail_forward_34810358) of China's Ministry of Public Security, as reproduced on The Paper; The Paper's reports of [28](https://www.thepaper.cn/newsDetail_forward_34803029) and [30 December](https://www.thepaper.cn/newsDetail_forward_34810533) and its report on the [Payment & Clearing Association](https://www.thepaper.cn/newsDetail_forward_34812800); the [NVDB notice](https://www.ithome.com/1/050/384.htm) as reproduced by ITHome; the [Shenzhen notice](https://www.sohu.com/a/1121565323_161795) as carried on Sohu; [Brunello Cucinelli's release](https://investor.brunellocucinelli.com/yep-content/media/CS_Brunello_Cucinelli_SpA_-_31_12_ENG.pdf) of 31 December; the [transcript](https://minister.homeaffairs.gov.au/TonyBurke/Pages/press-conference-17122026.aspx) of the Australian minister's press conference of 17 December; and [Woolworths' announcement](https://www.woolworthsgroup.com.au/au/en/our-newsroom/media-releases/latest-news/2026/ASX-annoucement-31-dec-update-on-Woolworths-Group-cyber-incidents.html) of 31 December. Other sources were read as extracts, as each record says.

### China's direct connections (V1224BANKLINK, two follow-ups)

- **"Government bodies confirmed the use of AI".** Stronger than the texts. The police bureau and the Shanghai police say that AI was used, in warnings and not as findings in a case. NVDB says that it observed attackers who use AI and other tools. Shenzhen's regulator credits the account to media reports. None publishes a basis.
- **The verdict of 28 December.** "AI was used in the attack" was UNCONFIRMED because it rested on unnamed sources. The follow-up records that authorities now say so. It does not change the verdict on the loss that Caixin reported, because no authority says that it is speaking of that loss.
- **"VSO found no public statement by an authority".** The sentence stays in the title and summary, which describe the first check. The follow-up, shown above them, says that it applies to 28 December only.
- **The Shanghai figures.** More than 400 transfers and more than 18 million yuan, at one company. No date or place. The brief's "late December" comes from other cases.
- **A genuine certificate.** As The Paper relays it, the Shanghai video says that hackers used companies' own accounts and certificates. The security company 360 describes an order being altered and then signed with the company's certificate, and says that parts of this still have to be checked against victims' logs. The warnings by the police bureau and NVDB do not mention signatures.
- **Two cases run together.** Some sites write "17 hours, 400 transfers, 18 million yuan". The 17 hours are Urumqi's and the rest is Shanghai's.
- **The measures.** Each belongs to its own source. Stopping certificates and channels and keeping logs: the police bureau. Interfaces, throttling and hours: NVDB. Lists of recipients, limits at the bank and a second person: the Shanghai police. Manual checks by the banks: Reuters, from unnamed people.
- **The association's reply.** Payment institutions, it says, are not connected to the channel. Press reports in which institutions described attacks on their own systems stand. The claim about 50 companies stays UNCONFIRMED.

### Brunello Cucinelli (V1230CUCINELLI, new)

- **The release exists.** The brief could not obtain it. It is in the company's archive of press releases. The address that the brief gives as the company's source is the GDPR notice of 21 December, which mentions neither the demand nor AI.
- **What the word AI is attached to.** "Further incidents and attempted cyber intrusions" in the preceding days. The theft is in the next sentence. The release does not say whether the files left in those incidents, so that claim is UNCONFIRMED.
- **"Possibly used in earlier attempts".** Confirmed with a correction. The word is "presumably", and it covers incidents as well as attempts.
- **The measures.** Suspended functions and restricted access are in the notice of 21 December, about the earlier incident.
- **Why it is recorded and not held.** The affected company itself makes the statement, in a regulated announcement, as in V1203DOORDASH and V1221HELLOFRESH. It is weaker than both, and the title says so. If the company withdraws or narrows it, the record will be reassessed.

### Woolworths (V1204WOOLWORTHS, new)

- **Why it was left out.** VSO did not record it on [5 December](2026-12-05-doordash-miou-woolworths.md) because no source stated that AI was involved, and wrote that it would reassess if one did. The brief gives the same reason, and so does the verification report.
- **Why that no longer holds.** On 17 December the minister for cyber security named Woolworths as an example of attacks with AI-powered tools. VSO should have picked this up then. It did so today, from a passing line in The Paper.
- **How far the statement goes.** "Effectively", "for example", and later a refusal to specify what technology is being used in which situation. ARTEX at Woolworths is UNCONFIRMED.
- **Australia Post.** The same sentence names it. VSO has not read its notices, and registration is undecided.
- **Coles.** Still HOLD. The sentence does not name it.
- **"About A$1 billion".** Sales, not profit, for 8 to 30 December.

### The attempts on Anthropic (not recorded)

[Reuters](https://www.timeslive.co.za/news/business/2026-12-31-anthropic-saw-unsuccessful-hacking-attempts-around-same-time-as-google-ai-breach/) reported that the company detected and stopped attempts to break in, and its chief executive wrote that it had avoided being compromised. The rule on AI model assets needs a statement that such assets were accessed, copied, altered or deleted. There is none, and no use of AI by the attacker is reported. VSO read extracts only. Because the model that prepared this note is Anthropic's, the ground is stated here so that others can check it.

### The brief's proposals for VAP and VCP

- **"Important progress for research on VAP and VCP".** Not adopted. A company's payment order to its bank is outside VCP's scope (VCP v1.2 §1.2), and VAP is not a general-purpose logging framework (§1.3).
- **"A valid signature does not guarantee legitimacy in the business".** Sound, and the subject of question T5. v1.2 does not ask an assessment to report a valid signature, an approval and a match as separate results (candidates F9 and F11, not adopted).
- **"The police's request to preserve logs overlaps directly with the purpose of VAP and VCP".** Not adopted. The request is for the operation logs of finance systems, for an investigation. It is not about AI decision records.
- **The five test-case names.** The brief's own labels. The first three are one question that F9 and F11 already hold. `Partial Containment Failure` is a question about security controls. `Post-Incident Evidence Preservation` concerns any system's logs. No new candidate is opened.
- The brief says that its proposals have not been demonstrated. That is correct.

### Where this review departs from the verification report

- It found no mention of AI in the Woolworths case and agreed with leaving it out. The minister's transcript is public.
- It could not obtain the release of 31 December. VSO read it, and the two sentences that matter are consecutive.
- It judged the use of genuine certificates UNCONFIRMED. VSO records it as the Shanghai police's account, relayed by The Paper.
- It proposed taking "VSO found no public statement" out of the title. VSO keeps the historical title and dates the change in the follow-up, as the [README](../README.md) requires.
- It proposed changing the verdict on the use of AI. VSO leaves the verdict of 28 December and records the new statements in the follow-up.
- It did not mention 360's account of the attackers' platform.

The VAP specification referenced is v1.2.0 Draft 3 (SHA-256 `a35d5e08…19998`, re-computed at vap-spec `47892f3`). No specification text is changed. Historical `excluded_counts` are not changed.

## 日本語

VSOは登録簿（vcp-site `c7a80df`、151件）を確認しました。中国の攻撃は12月28日に記録済みで、2つの企業の記録はありませんでした。日本時間1月1日に、次の資料をブラウザで全文読みました。中国公安部刑事捜査局の[警告](https://www.thepaper.cn/newsDetail_forward_34810358)（澎湃新聞に転載されたもの）、澎湃新聞の[12月28日](https://www.thepaper.cn/newsDetail_forward_34803029)と[30日](https://www.thepaper.cn/newsDetail_forward_34810533)の記事、[中国支付清算協会](https://www.thepaper.cn/newsDetail_forward_34812800)についての記事、ITHomeに転載された[NVDBの注意喚起](https://www.ithome.com/1/050/384.htm)、Sohuに掲載された[深圳の注意喚起](https://www.sohu.com/a/1121565323_161795)、[Brunello Cucinelliの12月31日の発表](https://investor.brunellocucinelli.com/yep-content/media/CS_Brunello_Cucinelli_SpA_-_31_12_ENG.pdf)、オーストラリアの担当相の12月17日の会見の[記録](https://minister.homeaffairs.gov.au/TonyBurke/Pages/press-conference-17122026.aspx)、[Woolworthsの12月31日の発表](https://www.woolworthsgroup.com.au/au/en/our-newsroom/media-releases/latest-news/2026/ASX-annoucement-31-dec-update-on-Woolworths-Group-cyber-incidents.html)です。ほかの資料は、各記録に書いたとおり、抽出した本文で読みました。

開示：この確認メモは、AnthropicのモデルであるClaudeを使って作成しました。除外された案件の1つは、Anthropicについてのものです。米国病院協会による[FBIの報告の要約](https://www.aha.org/news/headline/2026-11-16-fbi-google-warn-threat-actors-using-artex-other-ai-platforms-accelerate-cyberattacks)によれば、ARTEXはClaudeなどのモデルと接続できます。VSOの外部の者による確認は受けていません。ブリーフはVAPとVCPにも触れており、VSOはその両方を開発しています。

### 中国の銀企直連（V1224BANKLINK、続報2件）

- **「政府機関がAIの利用を確認」。** 原文より強い表現です。公安部の局と上海警察はAIが使われたと述べていますが、警告の中での記述で、事件の捜査結果としてではありません。NVDBは、AIなどのツールを使う攻撃者を観測したとしています。深圳の当局は、報道によるものとしています。根拠を公表したところはありません。
- **12月28日の判定。** 「AIを用いた攻撃だった」は、匿名の情報源に依拠していたためUNCONFIRMEDでした。続報には、当局が今そう述べていることを記録します。財新の報じた損失についての判定は変えません。その損失のことだと述べた当局がないためです。
- **「VSOは当局の公表を見つけていない」。** 題名と要約は最初の確認を記録したものなので、この文は残します。その上に表示される続報で、12月28日の時点についての記述だと明記しました。
- **上海の数字。** 1社で400件超、1,800万元超です。日付と場所は示されていません。ブリーフの「12月下旬」は、別の事例によるものです。
- **本物の証明書。** 澎湃新聞が伝えるところでは、上海の動画は、ハッカーが企業自身の口座と証明書を使ったと説明しています。セキュリティ企業の360は、指示が書き換えられた後に企業の証明書で署名されたと説明し、一部は被害企業のログとの照合が必要だとしています。公安部の局とNVDBの文書は、署名に触れていません。
- **混ぜられた2つの事例。** 「17時間、400件、1,800万元」と書くサイトがあります。17時間はウルムチの事例で、残りは上海の事例です。
- **対策の出どころ。** それぞれ出典が違います。証明書と経路の停止、ログの保全は公安部の局。API、流量の制限、時間帯はNVDB。受取人のリスト、銀行側の限度額、2人目の確認は上海警察。銀行による手作業の確認は、匿名の関係者の話を伝えたReutersです。
- **協会の回答。** 支払機関はこの経路に接続していないとしています。自社のシステムへの攻撃を説明した支払機関がある、という報道は残っています。50社についての主張はUNCONFIRMEDのままです。

### Brunello Cucinelli（V1230CUCINELLI、新規）

- **発表の原本はあります。** ブリーフは取得できていませんでしたが、同社の発表一覧に掲載されています。ブリーフが企業の一次資料として示したアドレスは、12月21日のGDPRの通知で、金銭の要求にもAIにも触れていません。
- **AIという語が何に付いているか。** その前の数日の「further incidents and attempted cyber intrusions」です。窃取は次の文にあります。ファイルがそれらの事案で持ち出されたかどうかを発表は述べていないため、この主張はUNCONFIRMEDとしました。
- **「先行する試行で使われた可能性」。** 訂正したうえで確認しました。使われている語は「presumably」で、試みだけでなく事案も対象です。
- **対応策。** 機能の停止とアクセスの制限は、先の事案についての12月21日の通知にある記述です。
- **HOLDにせず登録した理由。** V1203DOORDASH、V1221HELLOFRESHと同じく、影響を受けた企業自身が、規制上の開示の中で述べているためです。どちらよりも弱い表現であり、題名にそう書きました。同社がこの説明を撤回したり狭めたりした場合は、再評価します。

### Woolworths（V1204WOOLWORTHS、新規）

- **除外していた理由。** VSOは[12月5日](2026-12-05-doordash-miou-woolworths.md)、AIが関わったと述べた資料がなかったため登録せず、そうした説明が出れば再評価すると書きました。ブリーフも検証報告も、同じ理由を挙げています。
- **それが成り立たなくなった理由。** 12月17日、サイバーセキュリティ担当相が、AIを用いたツールによる攻撃の例としてWoolworthsの名前を挙げました。VSOはその時点で気付くべきでした。今日、澎湃新聞の記事の短い一文から気付きました。
- **説明の及ぶ範囲。** 「effectively」「for example」という表現があり、その後の質問では、どの状況でどの技術が使われているかは述べないとしています。WoolworthsでARTEXが使われたという主張は、UNCONFIRMEDです。
- **Australia Post。** 同じ文に名前があります。VSOは同社の告知を読んでおらず、登録は未決です。
- **Coles。** HOLDのままです。この文に名前はありません。
- **「約10億豪ドル」。** 12月8日から30日までの売上の数字で、利益ではありません。

### Anthropicへの侵入の試み（登録しない）

[Reuters](https://www.timeslive.co.za/news/business/2026-12-31-anthropic-saw-unsuccessful-hacking-attempts-around-same-time-as-google-ai-breach/)は、同社が侵入の試みを検知して止めたと報じ、最高経営責任者は侵害を免れたと書きました。AIモデルの資産についての規則は、資産へのアクセス、複製、改変、削除があったという公の説明を条件としています。そうした説明はなく、攻撃者によるAIの使用も報告されていません。VSOが読んだのは抽出した本文だけです。この確認メモを作成したモデルはAnthropicのものなので、ほかの人が確かめられるように、理由をここに書いておきます。

### ブリーフのVAPとVCPへの提案

- **「VAP/VCPの研究にとって重要な進展」。** 採りません。企業から銀行への支払指示はVCPの適用範囲の外で（VCP v1.2 §1.2）、VAPは汎用のログの枠組みではありません（§1.3）。
- **「正当な署名を持つ取引でも、業務上の正当性を保証できない」。** 妥当な指摘で、問いT5の主題です。v1.2は、署名の有効性、承認、内容の一致を別々の結果として報告することを、評価に求めていません（候補F9・F11、未採択）。
- **「公安部のログ保全の要請はVAP/VCPの研究目的と直接重なる」。** 採りません。要請の対象は、捜査のための財務システムの操作ログです。AIの判断の記録についてのものではありません。
- **5つの検証ケース名。** ブリーフ独自の呼び名です。最初の3つは、F9とF11がすでに扱っている1つの問いです。`Partial Containment Failure`はセキュリティの管理策についての問い、`Post-Incident Evidence Preservation`はあらゆるシステムのログについてのものです。新しい候補は立てません。
- ブリーフは、提案が未実証だと書いています。そのとおりです。

### 検証報告と異なる扱いにした点

- Woolworthsの件にAIへの言及は見つからないとし、除外に同意していました。担当相の会見の記録は公開されています。
- 12月31日の発表の原本を取得できていませんでした。VSOは読みました。要となる2つの文は、続けて書かれています。
- 本物の証明書の使用をUNCONFIRMEDとしていました。VSOは、澎湃新聞が伝えた上海警察の説明として記録します。
- 題名から「VSOは当局の公表を見つけていない」を外すことを提案していました。VSOは[README](../README.md)の定めに従い、当時の題名を残し、続報で変化を日付つきで示します。
- AIの使用についての判定を変えることを提案していました。VSOは12月28日の判定を残し、新しい説明を続報に記録します。
- 攻撃者のプラットフォームについての360の説明に触れていませんでした。

参照したVAP仕様は v1.2.0 Draft 3（SHA-256 `a35d5e08…19998`、vap-spec `47892f3` で再計算）です。仕様の本文は変更していません。過去の`excluded_counts`も変更していません。
