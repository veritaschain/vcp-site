# Claude users' chat titles at a fraud-prevention vendor, a follow-up on Umber Finch, and three cases repeated — source review

- Review date / 確認日: **2027-01-02 (Asia/Tokyo)**
- Scope / 対象: **A 2 January 2027 monitoring brief with three items, together with a verification report on that brief, which proposed one further case**
- Record decision / 登録判断: **one new record, V1231CLAUDETITLES, PUBLISH WITH CORRECTIONS, and two dated follow-ups to V1215UMBERFINCH**. All three items of the brief are **DO-NOT-PUBLISH-AS-NEW**: Waymo in Tampa (V1228WAYMOTAMPA, not changed), Umber Finch (V1215UMBERFINCH) and the study in Science (its HOLD of 25 December stands).

Disclosure: this review was prepared with Claude, a model made by Anthropic. Anthropic is the subject of the new record and the defendant in the follow-up, and Claude Opus 4.7 is one of the models tested in the study in Science. Waymo belongs to Alphabet, whose company Google competes with Anthropic and has invested in it. No one outside VSO has reviewed this note. VSO develops VAP, which the brief discusses.

## English

VSO checked the register at vcp-site `5fea66f` (154 records). On 2 January (Japan) it read [Anthropic's page on the titles](https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider) in full in a browser. It read the following as extracts: Anthropic's [page on Umber Finch](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude) and its [privacy policy](https://www.anthropic.com/legal/privacy); the [complaint in Munaim](https://storage.courtlistener.com/recap/gov.uscourts.cand.488337/gov.uscourts.cand.488337.1.0.pdf); [Axios](https://www.axios.com/2027/01/01/anthropics-data-tracking-scandal-claude), [Engadget](https://www.engadget.com/2361715/anthropic-claude-user-data-unintentionally-sent-to-a-fraud-detection-vendor/) and [Mac to Reality](https://mactoreality.com/anthropic-claude-chat-titles-sift); [EVXL's article](https://evxl.co/2026/12/30/waymo-tampa-crash-stopped-blocks-away-florida-law-autonomous/) on Tampa; and, for New York's RAISE Act, [section 1420 of the General Business Law](https://www.nysenate.gov/legislation/laws/GBS/1420) and the [announcement by the Department of Financial Services](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr20270101).

### Chat titles sent to Sift (V1231CLAUDETITLES, new)

- **Why it is recorded.** The brief does not mention it; the verification report proposed it. That a company develops AI is not enough by itself, and the two scope rules of December do not apply: this is neither a defect in an audit record nor an intrusion. The nearest earlier case is V1102NOTION, in which transcripts of an AI assistant's chats were exposed at a vendor. Here the provider itself says that text drawn from people's use of its assistant went to an outside company for about two and a half years. No AI model is reported to have decided anything, and question T13 (boundary case) is attached.
- **Three kinds of data, not two.** The verification report lists titles and location. Anthropic's page also lists page addresses, which may have included a prompt. The record adds this as a separate claim.
- **"Full conversations were not shared".** CONFIRMED as the company's statement. The same page says that a title can quote a prompt word for word. The two statements have to be read together.
- **"Unintentional", "deleted", "not used for training".** UNCONFIRMED, each for its own reason: no cause is published; the page reports deletion in progress; and the assurance about training is Sift's as relayed by Anthropic.
- **Who found it.** One press report gives the order as an outside researcher's post and then Anthropic's page. VSO has not read the post. The researcher is not named in the record.
- **Law.** None is applied. The page names no country. VSO has not read the earlier privacy policies or the terms for business customers.

### Umber Finch (V1215UMBERFINCH, two follow-ups)

- **31 December: a third complaint.** Munaim v. Anthropic, PBC, No. 3:26-cv-17277. It asks that each class member be told whether the check ran on their account and that the deletion be certified under oath and independently verified. These bear on what the record leaves open.
- **1 January: Axios on Glistening Summit.** This second check was mentioned in the [note of 1 January](2027-01-01-claude-desktop-umber-finch.md) as not examined. It is now described by a second outlet, from code that it recovered. VSO has still not examined it, and Anthropic's page does not mention it.
- **"Deleted the data" in the brief.** Anthropic's page still says that it is deleting the data.
- **GDPR.** Still not applied. No source says that people in the EU were included in the test.
- **The brief's link with New York's RAISE Act.** CONTRADICTED as to time, and no matching wording was found. The Act took effect on 1 January 2027 and the test ran from 15 to 27 December. Section 1420 defines a critical safety incident by four cases: access to or theft of a frontier model's weights that leads to death or injury; harm from a catastrophic risk; loss of control of a model that causes death or injury; and a model that deceives its developer in a way that materially raises catastrophic risk. None describes an app that inspects a user's computer. VSO gives no legal opinion.

### Waymo in Tampa (DO-NOT-PUBLISH-AS-NEW)

No new primary fact was found. EVXL's article rests on FOX 13, on the site Electric Vehicles and on the statute, all used or cited in the record, and reports no inquiry of its own. The police report, the time of the contact with 911, the distance and what decided the move are still not published. EVXL and Electric Vehicles calculate that a report to NHTSA, if the five-day rule applies, would be due on 2 January. Whether it applies or was made is not known, and the record says nothing about it. "Insufficient audit trail" and "black box" stay UNCONFIRMED: no source describes what Waymo holds.

### The study in Science (DO-NOT-PUBLISH-AS-NEW; the HOLD stands)

This is the fourth brief to carry the study (see [25 December](2026-12-25-eim1-update-metr-repeat-science-hold.md), [29 December](2026-12-29-four-states-declarations.md) and [30 December](2026-12-30-google-gemini-code.md)). "Thirteen models … 83% of 360 conversations" is CONTRADICTED: the 360 conversations belong to the three primary models, and ten more were tested separately. In 300 of the 360 (83.3%) at least one response fell below the standard. "No audit trail" is CONTRADICTED for this study, whose responses were all kept, rated and published. The patients were scripted. VSO did not reopen the article or the news item in Science for this review.

### The brief's forecast

"The first reports under the RAISE Act" in the coming week: the Department of Financial Services says that its annual reports begin in 2028, and its announcement does not say that individual incident reports will be published. Transparency reports fall due when a new or substantially modified model is released, not on a date in January.

### The brief's statements about VAP

- **"Immutable record", "eliminate the risk of tampering", "cannot be altered", "guarantee".** Not kept. VAP describes records as tamper-evident: a later change to an anchored record can be detected.
- **"Third parties can verify what was decided on which data".** Narrowed. VAP makes records auditable and attributable. It does not warrant that the decisions were correct, fair or safe (§1.6). The transport profile DVP is Planned and has no specification document.
- **"Record the collected items, purpose and server instructions" for Umber Finch.** Largely outside VAP (§1.3). An app that reads a computer's settings is not making an AI decision.
- **"Make the time and reason of a departure from safety standards verifiable" through a reasoning trace.** Corrected. A record can show which response followed which input, and when. It does not show why a model changed its answer.
- **"Urgent need to adopt VAP".** Not kept. None of the three cases shows it.

### Where this review departs from the verification report

- It relayed that the third complaint says equivalent code remains in Claude's phone apps. VSO did not find this in the complaint, read as an extract. It is not used.
- It did not mention page addresses among the data sent to Sift.
- It dated Anthropic's disclosure to 1 January. The page carries no date, and a press report puts it late on 31 December.
- It stated that incident reports under the RAISE Act are exempt from public disclosure. VSO did not check this and does not repeat it.
- It offered the Sift disclosure as a follow-up to Umber Finch or as a separate record. VSO records it separately, because the data, the recipient and the period differ.
- It had not opened the VAP specification. VSO checked the passages used here.

### Not recorded, undecided

The report mentions accounts that ChatGPT's desktop app for macOS sent differences in local code to OpenAI despite an opt-out. VSO has not read the technical report or OpenAI's statement. Registration is undecided, and this is not a finding in OpenAI's favour or against it.

### Not read

The docket in Munaim (the site asked for a check that the reader is human), the posts on X, the full text of the press articles, the Tampa police report and NHTSA's data.

The VAP specification referenced is v1.2.0 Draft 3 (SHA-256 `a35d5e08…19998`, re-computed from vap-spec `main` on 2 January 2027). No specification text is changed. Historical `excluded_counts` are not changed.

## 日本語

VSOは登録簿（vcp-site `5fea66f`、154件）を確認しました。日本時間1月2日に、[タイトルについてのAnthropicの説明ページ](https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider)の全文をブラウザで読みました。次の資料は、抽出した内容で読みました。Anthropicの[Umber Finchについてのページ](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)と[プライバシーポリシー](https://www.anthropic.com/legal/privacy)。[Munaim訴訟の訴状](https://storage.courtlistener.com/recap/gov.uscourts.cand.488337/gov.uscourts.cand.488337.1.0.pdf)。[Axios](https://www.axios.com/2027/01/01/anthropics-data-tracking-scandal-claude)、[Engadget](https://www.engadget.com/2361715/anthropic-claude-user-data-unintentionally-sent-to-a-fraud-detection-vendor/)、[Mac to Reality](https://mactoreality.com/anthropic-claude-chat-titles-sift)の記事。タンパの件についての[EVXLの記事](https://evxl.co/2026/12/30/waymo-tampa-crash-stopped-blocks-away-florida-law-autonomous/)。ニューヨーク州のRAISE Actについては、[一般事業法第1420条](https://www.nysenate.gov/legislation/laws/GBS/1420)と[州金融サービス局の発表](https://www.dfs.ny.gov/reports_and_publications/press_releases/pr20270101)です。

開示：この確認メモは、AnthropicのモデルであるClaudeを使って作成しました。Anthropicは、新規の記録の当事者で、続報の訴訟の被告です。Claude Opus 4.7は、Scienceの論文の評価対象の1つです。WaymoはAlphabetの傘下にあり、同じ傘下のGoogleは、Anthropicの競合で、出資者でもあります。VSOの外部の者による確認は受けていません。ブリーフはVAPにも触れており、VSOはそのVAPを開発しています。

### Siftに送られたチャットのタイトル（V1231CLAUDETITLES、新規）

- **登録する理由。** ブリーフには出てこない件で、検証報告が候補として挙げたものです。AIを開発する企業であることだけでは、登録の理由になりません。12月に定めた2つの登録範囲の規則も当てはまりません。監査記録の欠陥でも、侵入でもないためです。近い先例は、AIアシスタントのチャット記録が事業者の側で露出したV1102NOTIONです。本件では、利用者がアシスタントを使う中で生じた文字列が、約2年半にわたって外部の企業に渡っていたと、提供者自身が述べています。AIモデルが何かを判断したという報告はなく、問いT13（境界の事例）を付けました。
- **データは2種類ではなく3種類。** 検証報告は、タイトルと位置情報を挙げています。Anthropicのページには、ページのアドレスも載っており、入力文が含まれていた可能性があるとされています。記録では、別の主張として加えました。
- **「会話の全文は共有されていない」。** 同社の説明としてCONFIRMEDです。同じページは、タイトルが入力をそのまま引用していることがあるとも述べています。2つの説明は、合わせて読む必要があります。
- **「意図せず」「削除された」「学習に使っていない」。** いずれもUNCONFIRMEDで、理由はそれぞれ違います。原因は公表されていません。ページが述べているのは、進行中の削除です。学習についての確約は、Anthropicが伝えるSiftのものです。
- **誰が見つけたか。** 外部の研究者の投稿が先で、Anthropicのページが後だったと、1つの報道が伝えています。VSOは投稿を読んでいません。記録に研究者の氏名は載せていません。
- **法律。** 当てはめていません。ページは国を挙げていません。以前の版のプライバシーポリシーと、事業者向けの契約条件は、読んでいません。

### Umber Finch（V1215UMBERFINCH、続報2件）

- **12月31日：3件目の訴状。** Munaim v. Anthropic, PBC、No. 3:26-cv-17277です。自分のアカウントで検査が動いたかどうかをクラスの各人に知らせること、削除を宣誓のうえで証明し、独立した検証を受けることを求めています。どちらも、この記録が未解決としている点に関わります。
- **1月1日：Glistening SummitについてのAxiosの報道。** この2つ目の検査は、[1月1日の確認メモ](2027-01-01-claude-desktop-umber-finch.md)で、調べていないものとして触れました。今回、別の媒体が、復元したコードをもとに内容を伝えました。VSOは今も調べておらず、Anthropicのページも触れていません。
- **ブリーフの「データ削除を表明」。** Anthropicのページは、削除しているという記載のままです。完了したとは述べていません。
- **GDPR。** 引き続き当てはめません。テストの対象にEU域内の人が含まれていたと述べた出典はありません。
- **ニューヨーク州のRAISE Actとの関連づけ。** 時期についてはCONTRADICTEDで、当てはまる文言も見つかりませんでした。同法の施行は2027年1月1日、テストは12月15日から27日です。第1420条は、重大な安全インシデント（critical safety incident）を4つの場合で定義しています。最先端モデルの重みへの不正なアクセスや窃取で、死亡や傷害に至ったもの。壊滅的リスクが現実になった害。モデルの制御を失い、死亡や傷害が生じたもの。モデルが開発者を欺き、壊滅的リスクが実質的に高まったもの。利用者のコンピューターを調べるアプリについての記載は、どれにもありません。VSOは法的な意見を述べません。

### タンパのWaymo（DO-NOT-PUBLISH-AS-NEW）

新しい一次事実は見つかりませんでした。EVXLの記事は、FOX 13、Electric Vehicles、州法に基づいており、いずれも記録で使ったか、挙げたものです。独自に問い合わせたという記載はありません。警察の報告書、911に連絡した時刻、移動した距離、移動を決めたのが何だったかは、今も公表されていません。EVXLとElectric Vehiclesは、5日以内の報告の規則が当てはまる場合、NHTSAへの報告の期限は1月2日になると計算しています。当てはまるのか、報告が行われたのかは分かっておらず、記録では何も述べていません。「監査証跡が不十分」「ブラックボックス化」は、UNCONFIRMEDのままです。Waymoが何を記録として持っているかを述べた出典はありません。

### Scienceの論文（DO-NOT-PUBLISH-AS-NEW、HOLDは維持）

この論文を載せたブリーフは4回目です（[12月25日](2026-12-25-eim1-update-metr-repeat-science-hold.md)、[12月29日](2026-12-29-four-states-declarations.md)、[12月30日](2026-12-30-google-gemini-code.md)を参照）。「13モデルが360会話中83%」はCONTRADICTEDです。360件の会話は主要3モデルのもので、ほかの10モデルは別に試験されています。360件のうち300件（83.3%）で、少なくとも1つの応答が基準を下回りました。「監査証跡の不在」も、この研究についてはCONTRADICTEDです。すべての応答が保存され、評価され、公開されています。患者は台本によるものです。今回、Scienceの論文とニュース記事は開き直していません。

### ブリーフの予測

今後1週間の「RAISE Actの初動報告状況」について。州金融サービス局は、年次報告を2028年から出すとしており、個々のインシデントの報告を公表するとは、発表に書いていません。透明性報告の義務は、新しいモデルや大幅に変更したモデルを公開するときに生じるもので、1月の特定の日が期限ではありません。

### ブリーフのVAPに関する記述

- **「不変記録」「改ざんリスクを排除」「改ざん不能」「担保」。** 採りません。VAPは、記録を改ざん検知可能（tamper-evident）とします。アンカーされた記録が後で変更されれば、それを検出できるという意味です。
- **「いつ・どのデータに基づき何を決定したかを第三者検証可能に」。** 範囲を狭めます。VAPは、記録を監査可能・帰属可能にするものです。判断の正しさ、公正さ、安全性は保証しません（§1.6）。運輸のプロファイルであるDVPはPlannedで、仕様文書はありません。
- **Umber Finchの「収集項目・目的・サーバー指令を記録」。** 大部分がVAPの範囲外です（§1.3）。コンピューターの設定を読むアプリは、AIとしての判断をしているわけではありません。
- **推論トレースによる「安全基準逸脱の時点と理由を事後検証可能に」。** 訂正します。記録が示せるのは、どの入力の後に、いつ、どの応答が出たかです。モデルがなぜ答えを変えたかは示しません。
- **「VAP導入の緊急性」。** 採りません。3件のどれも、それを示していません。

### 検証報告と異なる扱いにした点

- 3件目の訴状が、同等のコードがスマートフォンのアプリに残っていると主張しているという報道を伝えていました。抽出した内容で読んだ訴状に、この主張は見つかりませんでした。使っていません。
- Siftに送られたデータのうち、ページのアドレスに触れていませんでした。
- Anthropicの公表を1月1日としていました。ページに日付はなく、報道は12月31日の遅くとしています。
- RAISE Actに基づくインシデントの報告は情報公開の対象外だと述べていました。VSOは確認しておらず、引き継ぎません。
- Siftの件を、Umber Finchの続報とするか、別の記録とするかの両案を示していました。データ、送り先、期間が異なるため、別の記録にしました。
- VAPの仕様を開いていませんでした。VSOは、ここで使った箇所を確認しました。

### 記録していないもの（未定）

検証報告は、macOS版のChatGPTのデスクトップアプリが、利用者が拒否の設定をしていても、手元のコードの差分をOpenAIに送っていたという報道に触れています。VSOは、技術報告もOpenAIの説明も読んでいません。登録するかどうかは未定で、OpenAIに有利な判断でも不利な判断でもありません。

### 読めていないもの

Munaim訴訟の事件記録（人間であることの確認を求める画面が出ました）、Xの投稿、報道記事の全文、タンパの警察の報告書、NHTSAのデータです。

参照したVAP仕様はv1.2.0 Draft 3です（SHA-256 `a35d5e08…19998`。2027年1月2日に、vap-specの`main`から再計算）。仕様の本文は変更していません。過去の`excluded_counts`も変更していません。
