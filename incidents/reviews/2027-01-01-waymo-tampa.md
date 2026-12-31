# The Waymo collision in Tampa, and two cases already recorded — source review

- Review date / 確認日: **2027-01-01 (Asia/Tokyo)**
- Scope / 対象: **A 31 December 2026 monitoring brief with three items, together with a verification report on that brief**
- Record decision / 登録判断: **one new record, V1228WAYMOTAMPA, PUBLISH WITH CORRECTIONS**. Google and Gemini 4, and METR's assessments of Anthropic, are **DO-NOT-PUBLISH-AS-NEW**; V1224GEMINI4 and V1222METR are not changed.

Disclosure: this review was prepared with Claude, a model made by Anthropic. Anthropic is the subject of the third item. Waymo and Google both belong to Alphabet; Google competes with Anthropic and has invested in it. No one outside VSO has reviewed this note. VSO develops VAP, which the brief discusses.

## English

VSO checked the register at vcp-site `2b61bbc` (150 records). It held two records on Waymo, V1106WAYMO and V1111WAYMOFREEWAY, and nothing on Tampa. Between 31 December and 1 January (Japan) it read in full: the [FOX 13 report](https://www.fox13news.com/news/rental-company-employee-cited-tampa-red-light-waymo-crash) of 29 December; [Waymo's statement](https://x.com/ethanteicher/status/2137934520309383198), a reply on X by its spokesperson, with the question that it answers; and the operative text of Florida Statutes sections [316.061](https://www.flsenate.gov/Laws/Statutes/2026/316.061), [316.062](https://www.flsenate.gov/Laws/Statutes/2026/316.062), [316.027](https://www.flsenate.gov/Laws/Statutes/2026/316.027), [316.065](https://www.flsenate.gov/Laws/Statutes/2026/316.065) and [316.85](https://www.flsenate.gov/Laws/Statutes/2026/316.85), where they bear on the case. From [Waymo's page for first responders](https://waymo.com/first-responders/) it downloaded the guides for the [Jaguar I-PACE](https://storage.googleapis.com/gweb-mobius-waymo-cdn/waymo/uploads/0186190d983d81f3b54485f05b03bc27c4bacf58.pdf) and the [Ojai](https://storage.googleapis.com/gweb-mobius-waymo-cdn/waymo/uploads/65bddf2c7dc21194cb30fb305c615089af6a729a.pdf), both of June 2026, and read the pages on collisions, remote staff and vehicle data. It read as extracts the reports by [EV](https://eletric-vehicles.com/waymo/waymo-says-rental-car-ran-red-light-before-tampa-crash/), [EVwire](https://evwire.com/p/waymo-viral-crash-tampa-red-light-not-at-fault), [TechSpot](https://www.techspot.com/news/115165-waymo-robotaxi-accused-hit-run-after-stopping-several.html) and [EVXL](https://evxl.co/2026/12/30/waymo-tampa-crash-stopped-blocks-away-florida-law-autonomous/).

### The collision in Tampa (V1228WAYMOTAMPA, new)

- **"Outside the duty to remain at the scene".** UNCONFIRMED. FOX 13 says that the statute does not apply to autonomous vehicles. The exemption is in section 316.062(5), and it is about giving information and helping the injured. It applies if someone acting for the owner promptly contacts the police, or if the vehicle itself can alert them. The duty to stop and remain is in sections 316.061 and 316.027. Neither mentions autonomous vehicles, and both make the duty to remain last until the requirements of section 316.062 are met. What follows when section 316.062 does not apply is not written. VSO found no ruling and takes no side.
- **The time of the call.** Not published. It bears on whether contact was prompt. The other route to the exemption, a vehicle that can alert the police itself, is a question about how the car is built. As FOX 13 describes it, the car alerts the company and staff contact 911.
- **What decided the move.** The question to Waymo's spokesperson was whether a software error or a person had made the car drive on. The reply describes the light, the braking, the contact with 911 and the stop nearby. It does not take up the question.
- **Two guides, two descriptions.** On page 14 the I-PACE guide says that after a collision the vehicle brakes to a full stop. Page 14 of the Ojai guide adds finding a suitable place to park. FOX 13 gives Waymo's policy as finding a safe place to stop. The press identifies the car in Tampa as an I-PACE from a photograph. The guide does not cover what happens after the stop, and it says that the reaction depends on the collision. VSO does not conclude that the car acted against the guide.
- **"The police penalised the driver".** A citation for running a red light. It is an accusation and not a finding by a court.
- **"Black box" and "alterable sensor data".** UNCONFIRMED. No source describes the records of this trip. The guide says that data may be given to law enforcement on proper legal process.
- **Injury.** An article republished by Yahoo attributes to FOX 13 a statement that the employee had injuries that were not life-threatening. The FOX 13 text that VSO read does not contain it. The owner's account of a hospital visit is known only through press reports. The point matters because section 316.061 is for crashes with damage only and section 316.027 for injury. The record leaves it open.
- **"Hit-and-run".** The owner's description. No authority is reported to share it.
- **Names.** The owner, the employee and the analyst are not named.
- **NHTSA.** Press reports say that a crash with a hospital visit, an air bag or a tow has to be reported within five days. NHTSA's website refused access, so VSO has not checked the rule and says nothing about whether a report was due.

### Google and Gemini 4 (DO-NOT-PUBLISH-AS-NEW)

On 1 January (Japan) the SEC's list of Alphabet's 8-K filings showed nothing after the one of 29 December, and Google's statement carried the same text. The brief's “insufficient audit trail” stays UNCONFIRMED: no source describes Google's logs. A record of access, where one exists, can support a statement about what was reached. It cannot show the extent of what was not recorded.

### METR and Anthropic (DO-NOT-PUBLISH-AS-NEW)

METR's list of updates showed nothing newer on this subject, and neither report carried a correction notice. The brief gives the address of the control assessment for the figure of more than 40%. The figure is in the other report, the [alignment assessment](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/). It comes from evaluations that METR modified to make a reviewer stand out, and it is not a rate for internal use. The deletion of logs was possible for a time, and no sign that it happened is reported. “Black box” stays CONTRADICTED, as in V1222METR.

### The brief's closing note

- **"White House AI commitments' 31 December deadline".** Partly confirmed, from [Reuters](https://kfgo.com/2026/12/03/us-administration-officials-met-with-signers-of-ai-accord-on-thursday/) (3 December, read as an extract). Six companies that signed an AI accord agreed to form an internal team, hire an external auditor and announce a process for internal controls by 31 December 2026. A second date, 31 January 2027, covers a review by board committees and minimum standards. VSO has not found the White House's own text or checked what the companies have done. Google and Anthropic are among the six.

### The brief's statements about VAP

- **"Attributable Provenance" and "Anchored Batch".** Not names of VAP components. The first does not occur in the specification. The second occurs only as ordinary words.
- **"Show the extent of what was taken so that it cannot be altered".** Not kept. VAP describes records as tamper-evident: a change after anchoring can be detected.
- **"Guarantee completeness".** Not kept. INT-008 makes an omission after anchoring detectable, within the declared scope of an anchored batch. An event that was never recorded is outside it (Appendix A, pre-measurement drop).
- **"Deletion becomes detectable as an ERASURE event".** Incorrect. ERASURE (§6.3.3) is an entry that an operator adds when it destroys the key to protected fields. It is not a detector of unauthorised deletion.
- **DVP.** The automotive profile is Planned and has no specification. Among the key events that §5.5.1 lists, there is none for a collision that has happened, an instruction from a remote person or a contact with emergency services. VSO notes this for the profile's future work and opens no candidate here.

### Where this review departs from the verification report

- It advised HOLD because it had not obtained the police report or the text of Waymo's statement. VSO has read the statement and the two guides. The police report is still missing, and the record says so. Other records rest on named press reports in the same way.
- It marked "outside the duty to remain" as CONTRADICTED, because sections 316.061 and 316.027 have no exemption. It did not mention that both refer back to section 316.062. VSO marks the claim UNCONFIRMED.
- It had not read the guides. The difference between them is new here.
- It named the legal analyst. VSO does not.

The VAP specification referenced is v1.2.0 Draft 3 (SHA-256 `a35d5e08…19998`, re-computed at vap-spec `b82437d`). No specification text is changed. Historical `excluded_counts` are not changed.

## 日本語

VSOは登録簿（vcp-site `2b61bbc`、150件）を確認しました。Waymoについての記録はV1106WAYMOとV1111WAYMOFREEWAYの2件で、タンパの件はありませんでした。日本時間12月31日から1月1日にかけて、次の資料を全文読みました。12月29日の[FOX 13の報道](https://www.fox13news.com/news/rental-company-employee-cited-tampa-red-light-waymo-crash)と、[Waymoの声明](https://x.com/ethanteicher/status/2137934520309383198)（広報担当者によるXの返信。もとの問いも含む）です。フロリダ州法は、第[316.061](https://www.flsenate.gov/Laws/Statutes/2026/316.061)条、第[316.062](https://www.flsenate.gov/Laws/Statutes/2026/316.062)条、第[316.027](https://www.flsenate.gov/Laws/Statutes/2026/316.027)条、第[316.065](https://www.flsenate.gov/Laws/Statutes/2026/316.065)条、第[316.85](https://www.flsenate.gov/Laws/Statutes/2026/316.85)条のうち、本件に関わる部分の本文を読みました。[Waymoの救急隊・警察向けのページ](https://waymo.com/first-responders/)からは、[Jaguar I-PACE](https://storage.googleapis.com/gweb-mobius-waymo-cdn/waymo/uploads/0186190d983d81f3b54485f05b03bc27c4bacf58.pdf)と[Ojai](https://storage.googleapis.com/gweb-mobius-waymo-cdn/waymo/uploads/65bddf2c7dc21194cb30fb305c615089af6a729a.pdf)のガイド（どちらも2026年6月版）を取得し、衝突、遠隔の担当者、車両データに関するページを読みました。[EV](https://eletric-vehicles.com/waymo/waymo-says-rental-car-ran-red-light-before-tampa-crash/)、[EVwire](https://evwire.com/p/waymo-viral-crash-tampa-red-light-not-at-fault)、[TechSpot](https://www.techspot.com/news/115165-waymo-robotaxi-accused-hit-run-after-stopping-several.html)、[EVXL](https://evxl.co/2026/12/30/waymo-tampa-crash-stopped-blocks-away-florida-law-autonomous/)の記事は、抽出した本文で読みました。

開示：この確認メモは、AnthropicのモデルであるClaudeを使って作成しました。Anthropicは、3件目の対象そのものです。WaymoとGoogleはどちらもAlphabetの傘下にあり、GoogleはAnthropicの競合で、出資者でもあります。VSOの外部の者による確認は受けていません。ブリーフはVAPにも触れており、VSOはそのVAPを開発しています。

### タンパでの衝突（V1228WAYMOTAMPA、新規）

- **「現場残留義務の適用外」。** UNCONFIRMEDです。FOX 13は、この法律は自動運転車に適用されないと伝えています。例外があるのは第316.062条(5)で、情報の提供と負傷者の救護についての規定です。所有者側の者が速やかに警察に連絡した場合か、車両自体が警察に知らせる機能を持つ場合に当てはまります。停止して現場に残る義務は、第316.061条と第316.027条にあります。どちらにも自動運転車への言及はなく、どちらも、現場に残る義務は第316.062条の義務を果たすまでとしています。第316.062条が適用されない場合にどうなるかは、書かれていません。判断を示した裁判所や当局は見つからず、VSOはどちらの読み方も採りません。
- **連絡した時刻。** 公表されていません。連絡が速やかだったかどうかに関わります。例外に当てはまるもう1つの道である、車両自体が警察に知らせる機能は、車のつくりの問題です。FOX 13の説明では、車は会社に知らせ、担当者が911に連絡します。
- **移動を決めたもの。** Waymoの広報担当者への問いは、車が走り続けたのはソフトウェアの誤りか、人の判断か、でした。返信は、信号、ブレーキ、911との連携、近くでの停車を説明しています。この問いには触れていません。
- **2つのガイドの、2つの説明。** I-PACEのガイドの14ページは、衝突後に車両は完全に停止するまでブレーキをかけるとしています。Ojaiのガイドの14ページには、駐車に適した場所を見つけるという語句が加わっています。FOX 13が伝えるWaymoの方針は、安全な停止場所を探すというものです。報道は、写真からタンパの車をI-PACEとしています。ガイドは停止した後のことを扱っておらず、反応は衝突によって異なるとも書いています。VSOは、車がガイドに反して動いたとは結論しません。
- **「警察は運転手を処罰」。** 信号無視の違反切符です。違反があったという指摘で、裁判所の認定ではありません。
- **「ブラックボックス」「センサーデータの改ざん可能性」。** UNCONFIRMEDです。この走行の記録について述べた出典はありません。ガイドは、適正な法的手続きに応じて、法執行機関にデータを提供することがあるとしています。
- **負傷。** Yahooが転載した記事は、従業員が命に関わらない負傷をしたという説明を、FOX 13によるものとしています。VSOが読んだFOX 13の本文に、その記述はありません。病院に運ばれたという経営者の説明も、報道を通じてしか分かりません。第316.061条は物損のみ、第316.027条は負傷の場合の規定なので、この点は意味を持ちます。記録では未確定としています。
- **「当て逃げ」。** 経営者の表現です。同じ見方を示した当局は報じられていません。
- **氏名。** 経営者、従業員、アナリストの氏名は載せていません。
- **NHTSA。** 報道は、病院への搬送、エアバッグの作動、レッカー移動のいずれかがあった事故は、5日以内の報告が必要だとしています。NHTSAのサイトは閲覧を拒否したため、VSOはこの規則を確認しておらず、報告が必要だったかどうかについて何も述べません。

### GoogleとGemini 4（DO-NOT-PUBLISH-AS-NEW）

日本時間1月1日に見たところ、SECにあるAlphabetの8-Kの一覧に、12月29日の届出より後のものはなく、Googleの声明の本文も変わっていませんでした。ブリーフの「監査証跡が不十分」は、UNCONFIRMEDのままです。Googleのログについて述べた出典はありません。アクセスの記録があれば、何に到達したかの説明を裏付けることはできます。記録されなかったことの範囲は示せません。

### METRとAnthropic（DO-NOT-PUBLISH-AS-NEW）

METRの更新の一覧に、この件についての新しいものはなく、2つの報告のどちらにも訂正の表示はありませんでした。ブリーフは、「40%超」の出典として、制御体制の評価（control assessment）のアドレスを挙げています。この数字があるのは、もう1つの報告である[アラインメントの評価](https://metr.org/blog/2026-12-22-anthropic-alignment-assessment/)です。確認者の存在が目立つようにMETRが手を加えた評価での値で、社内利用での割合ではありません。ログの消去は、一定の期間、可能な状態にありましたが、実際に消去された兆候は報告されていません。「ブラックボックス」は、V1222METRと同じくCONTRADICTEDのままです。

### ブリーフの総括

- **「White House AIコミットメントの12月31日期限」。** 一部を確認しました。[Reuters](https://kfgo.com/2026/12/03/us-administration-officials-met-with-signers-of-ai-accord-on-thursday/)（12月3日、抽出した本文）によります。AI accordに署名した6社は、2026年12月31日までに、社内チームを作り、外部の監査人を雇い、内部統制の手順を公表することに合意しました。2027年1月31日という2つ目の期日は、取締役会の委員会による審査と、最低限の基準についてのものです。VSOは、ホワイトハウス自身の文書を見つけておらず、各社の対応も確認していません。6社には、GoogleとAnthropicが含まれています。

### ブリーフのVAPに関する記述

- **「Attributable Provenance」と「Anchored Batch」。** VAPの構成要素の名前ではありません。1つ目は、仕様に出てきません。2つ目は、普通の語としてしか出てきません。
- **「何が取られたかの範囲を改ざん不可能に示せる」。** 採りません。VAPは記録を改ざん検知可能（tamper-evident）とします。アンカー後の変更を検出できるという意味です。
- **「Completenessを保証」。** 採りません。INT-008は、アンカーされたバッチの宣言された範囲で、アンカー後の省略を検出できるようにするものです。一度も記録されなかった事象は、その外にあります（Appendix A、pre-measurement drop）。
- **「消去はERASUREイベントとして検出可能」。** 誤りです。ERASURE（§6.3.3）は、保護された項目の鍵を運用者が破棄したときに、運用者自身が追記する項目です。無断の消去を検出する仕組みではありません。
- **DVP。** 自動車のプロファイルはPlannedで、仕様文書はありません。§5.5.1が挙げる主なイベントの中に、実際に起きた衝突、遠隔の担当者からの指示、緊急通報への連絡はありません。今後のプロファイルの作業に向けた所見として記し、ここで候補は設けません。

### 検証報告と異なる扱いにした点

- 警察の報告書とWaymoの声明の原文を入手できていないことを理由に、HOLDを勧めていました。VSOは、声明と2つのガイドを読みました。警察の報告書は今も見つかっておらず、記録にそう書いています。名前の分かる報道に基づく記録は、ほかにもあります。
- 「現場残留義務の適用外」を、第316.061条と第316.027条に例外がないことを理由に、CONTRADICTEDとしていました。どちらも第316.062条を参照していることには触れていません。VSOはUNCONFIRMEDとします。
- ガイドを読んでいませんでした。2つのガイドの違いは、今回分かったことです。
- 法律アナリストの氏名を載せていました。VSOは載せません。

参照したVAP仕様は v1.2.0 Draft 3（SHA-256 `a35d5e08…19998`、vap-spec `b82437d` で再計算）です。仕様の本文は変更していません。過去の`excluded_counts`も変更していません。
