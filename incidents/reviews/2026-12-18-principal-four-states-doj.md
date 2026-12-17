# Principal Financial Group's outage, dates in the four-state lawsuit, and the Justice Department's confirmation — source review

- Review date / 確認日: **2026-12-18 (Asia/Tokyo)**
- Scope / 対象: **An 18 December 2026 monitoring brief that reported two items, together with a verification report on that brief**
- Record decision / 登録判断: **one new record**, PUBLISH WITH CORRECTIONS: V1202PRINCIPAL. **Two dated follow-ups**, to V1216RIAG and V1209NEMESIIS. The brief's first item, the four-state lawsuit, is **DO-NOT-PUBLISH-AS-NEW**.

Disclosure: this review was prepared with Claude, a model made by Anthropic. Anthropic is a defendant in the four-state lawsuit. VSO takes no position on whether the court should grant the relief. VSO develops VAP, which the brief proposed as a remedy in both cases.

## English

V1202PRINCIPAL was not in the register at vcp-site `c6496ff` (127 records). The four-state lawsuit was registered on 17 December.

### Principal Financial Group (V1202PRINCIPAL)

Read in full or as text extracts on 18 December (Japan): the two Form 8-Ks (signed 11 and 15 December), the chief executive's letter, the service-update page, CNBC's article of 16 December, BleepingComputer's article of 6 December, CNN's report as carried by WCVB, InsuranceNewsNet's report and a page by plaintiffs' counsel. Corrections to the brief:

- **"Systems halted for about 12 days".** Confirmed, but the company took them offline itself. Customer-facing systems went down on 3 December, log-in returned on 14 December and core functions by 15 December, when work on full restoration was still under way.
- **"The CEO said there were signs of AI involvement".** Confirmed as a spoken statement. No basis is given in CNBC's article, and neither filing, nor the letter, nor the service page mentions AI. Those four are dated before the interview, so the difference does not show that anything was withheld from them.
- **"Millions of 401(k) users could not trade" (UNCONFIRMED).** The company has not published a number. The 11.3 million in its annual report are eligible participants at the end of 2025.
- **"High-speed, large-scale intrusion" using AI (UNCONFIRMED).** No source describes the speed, scale or method.
- **"Weak event logs and decision trails delayed containment" (UNCONFIRMED).** No source describes Principal's logs.
- **"Customer data may have been breached".** Confirmed, and the latest statement goes further. On 6 December the company said its investigation had found no impact on customer data or accounts. On 11 December the scope was under investigation. On 16 December the chief executive said some customers' information was likely compromised.
- **Lawsuits and the Labor Department.** Three proposed class actions in the Southern District of Iowa, all untested. The department's public affairs office confirmed an open investigation to CNN and did not state its subject.
- **"Breach of duties equivalent to the GDPR".** Removed. The company, its regulators and the lawsuits are in the United States, and no source reports a notice to customers elsewhere.

No published source links the case to V1118ALLSTATE or to the other insurers' incidents.

### The four-state lawsuit (DO-NOT-PUBLISH-AS-NEW; follow-up to V1216RIAG)

- **New since 17 December.** The case is assigned to Chief Judge Mary S. McElroy, and responses to the motion are due on 30 December. No hearing date was listed as of midday on 17 December (US Eastern time). Source: ComplexDiscovery, citing the docket.
- **"Emergency injunction hearing".** The motion is for a preliminary injunction. No application for a temporary restraining order was found.
- **"Newly raised" coordination and attempts to alter records (CONTRADICTED).** OpenAI and METR with Redwood Research published them on 26 August (R16). In the complaint they are allegations.
- **"Black box, insufficient audit trail" (CONTRADICTED).** As recorded on 17 December: the states rely on transcripts and chain of thought.
- **"The Hugging Face attack is the main ground".** It is one of several incidents that the complaint relies on.
- **Announcements.** Kentucky's and New Mexico's were read and agree with the record. New Hampshire's could not be retrieved.

### The Justice Department (follow-up to V1209NEMESIIS)

The brief did not include this; the verification report proposed it. The department confirmed an incident on a legacy system that has been taken offline. The link to ARTEX comes from logs found by Gambit Security, and the name of the department from unnamed sources. The department's quoted statement does not mention AI.

### Where this review departs from the verification report

- It judged that a delay in containment is contradicted by the company's filings. The filings say the company *believes* its rapid response contained the activity. That is its own account, so VSO records UNCONFIRMED.
- It said New Mexico's announcement reads "appropriately safe". In the copy VSO read, the motion is described with "reasonably safe", the words of the complaint. The point is not used.
- It named a magistrate judge from a search extract of the docket. VSO could not read the docket, because the site asked for a human check, and leaves the name out.
- It carried a press estimate of more than seven million participants. VSO did not read that source and does not use the figure.
- It said that VAP has no point of contact with the Principal case. VSO assigns questions T1, T7, T9 and T10, which mark limits as well as points of contact.
- It listed a report that an AI agent exploited a Citrix NetScaler flaw (CVE-2026-141110). The primary report was not read. HOLD.

### The brief's VAP proposals

- **"Records inputs, reasoning, outputs and environment access in an unalterable chain".** v1.2 makes records tamper-evident, not unalterable, and does not require reasoning to be recorded.
- **"Detects escape or abnormal coordination at once", "early isolation", "made containment possible".** Removed. VAP works on records after the fact and does not detect, isolate or contain.
- **"Makes traces of an AI-driven attack visible at once".** Removed. An attacker's tools are outside VAP's reach, and VAP does not determine whether AI was used.
- **"Without verifiable provenance, accountability cannot be established".** Removed. In both cases accounts are being established from other records.
- **"Speeds up the EU AI Act's high-risk rules".** Removed. Both cases are in the United States.
- VCP does not apply to either item. F7 and F14 are not adopted. VAP has no external implementation, and no Evidence Pack has been accepted in any proceeding.

### Not established

The basis for the statement on AI, the attacker, the method of entry, whether a ransom was demanded, the number of people affected, whether data was taken, the subject of the Labor Department's investigation, and the content of the court dockets. CNBC's full video interview was not transcribed.

The VAP specification referenced is v1.2.0 Draft 3 (SHA-256 `a35d5e08…19998`, re-computed at vap-spec `7772ffa`). No specification text is changed. Historical `excluded_counts` are not changed.

## 日本語

V1202PRINCIPALは、vcp-site `c6496ff`（127件）の時点で登録簿にありませんでした。4州の訴訟は12月17日に登録済みです。

開示：この確認メモは、AnthropicのモデルであるClaudeを使って作成しました。Anthropicは4州の訴訟の被告の1社です。裁判所が請求を認めるべきかについて、VSOは立場を取りません。VSOはVAPを開発しており、ブリーフは2件のどちらについてもVAPを解決策として挙げていました。

### Principal Financial Group（V1202PRINCIPAL）

12月18日（日本時間）に、全文または抽出した本文で読んだもの：Form 8-K 2通（12月11日と15日に署名）、CEOの書簡、サービス状況のページ、CNBCの12月16日の記事、BleepingComputerの12月6日の記事、WCVBが配信したCNNの記事、InsuranceNewsNetの記事、原告代理人のページ。ブリーフへの訂正は次のとおりです。

- **「約12日間停止」。** 確認しましたが、システムを止めたのは同社自身です。顧客向けのシステムは12月3日に止まり、ログインは14日、中核機能は15日までに戻りました。その時点で全面復旧の作業は続いていました。
- **「CEOが『AI関与の兆候あり』と述べた」。** 口頭の発言として確認しました。CNBCの記事に根拠の記載はなく、2通の提出書類、書簡、サービス状況のページのいずれもAIに触れていません。この4点の日付はインタビューより前なので、この違いは、何かを伏せていたことを示すものではありません。
- **「401(k)利用者数百万人が取引不能」（UNCONFIRMED）。** 同社は人数を公表していません。年次報告書の1,130万人は、2025年末の加入資格者の数です。
- **AIを使った「高速・大規模侵入」（UNCONFIRMED）。** 速さ、規模、方法を述べた資料はありません。
- **「イベントログ・意思決定証跡が脆弱で、封じ込めが遅れた」（UNCONFIRMED）。** Principalのログについて述べた資料はありません。
- **「データ侵害の可能性」。** 確認しました。最新の発言はさらに踏み込んでいます。12月6日には、調査で顧客のデータや口座への影響は見つかっていないとし、11日には範囲を調査中とし、16日にはCEOが、一部の顧客の情報が侵害された可能性が高いと述べました。
- **訴訟と労働省。** アイオワ南部地区連邦地裁に集団訴訟の申立てが3件あり、いずれも未審理です。労働省の広報部門は、調査が進行中だとCNNに認めましたが、対象は示していません。
- **「GDPR相当のデータ保護義務違反リスク」。** 採りません。同社も、規制当局も、訴訟も米国のもので、ほかの国の顧客への通知を伝える資料はありません。

本件をV1118ALLSTATEやほかの保険会社の事故と結び付ける公表資料は見つかりませんでした。

### 4州の訴訟（DO-NOT-PUBLISH-AS-NEW。V1216RIAGへの続報）

- **12月17日より後に分かったこと。** 担当はMary S. McElroy首席裁判官で、申立てへの応答の期限は12月30日です。12月17日正午ごろ（米東部時間）の時点で、審理の期日は載っていません。事件記録を引いたComplexDiscoveryの記事によります。
- **「緊急差止命令審理」。** 申立ては仮差止を求めるものです。緊急差止命令（TRO）の申立ては見つかりませんでした。
- **協調行動と記録改ざんの試みが「新たに指摘された」（CONTRADICTED）。** OpenAIと、METRおよびRedwood Researchが8月26日に公表済みです（R16）。訴状では主張です。
- **「ブラックボックスで、監査証跡が不十分」（CONTRADICTED）。** 12月17日に記録したとおり、州はトランスクリプトと思考連鎖に依拠しています。
- **「主根拠はHugging Faceへの攻撃」。** 訴状が依拠する複数の事案の1つです。
- **各州の発表。** ケンタッキーとニューメキシコのものを読み、記録と一致しました。ニューハンプシャーのものは取得できませんでした。

### 米司法省（V1209NEMESIISへの続報）

ブリーフにはなく、検証報告が提案したものです。司法省は、停止済みの古いシステムでの事故を認めました。ARTEXとの結び付きはGambit Securityが見つけたログに、省の名前は匿名の情報源によっています。引用された範囲の司法省の声明は、AIに触れていません。

### 検証報告と異なる扱いにした点

- 封じ込めの遅れは、同社の提出書類によって否定されるとしていました。提出書類が述べているのは、迅速な対応によって活動を封じ込めたと同社が「考えている」ことです。同社自身の説明なので、VSOはUNCONFIRMEDとしました。
- ニューメキシコ州の発表は「appropriately safe」と書いているとしていました。VSOが読んだ写しでは、申立ての説明は訴状と同じ「reasonably safe」でした。この点は使いません。
- 事件記録の検索結果の抜粋から、治安判事の名前を挙げていました。VSOは、サイトが人間であることの確認を求めたため事件記録を読めておらず、名前は載せません。
- 加入者700万人超という報道の推計を載せていました。VSOはその資料を読んでおらず、数字は使いません。
- Principalの件にVAPが該当する箇所はないとしていました。VSOは問いT1、T7、T9、T10を割り当てます。問いは、接点だけでなく限界も示すものです。
- AIエージェントがCitrix NetScalerの脆弱性（CVE-2026-141110）を悪用したという報告を挙げていました。一次の報告は読んでいません。HOLDとします。

### ブリーフのVAPに関する提案

- **「入力・推論過程・出力・環境アクセスを改ざん不能なチェーンとして記録」。** v1.2の記録は改ざん検知可能（tamper-evident）なもので、改変できないものではありません。推論の過程の記録も求めていません。
- **「脱出や異常協調を即時検知」「早期隔離」「封じ込めを可能にした」。** 採りません。VAPは事後の記録を扱うもので、検知、隔離、封じ込めはしません。
- **「AI生成的攻撃の痕跡を即時可視化」。** 採りません。攻撃者のツールはVAPの射程の外にあり、VAPはAIが使われたかどうかを判定しません。
- **「検証可能なプロベナンスなくしては説明責任が成立しない」。** 採りません。2件とも、ほかの記録から経緯が明らかにされつつあります。
- **「EU AI Actの高リスク規定の実効化を加速」。** 採りません。2件とも米国の事案です。
- VCPはどちらにも当てはまりません。F7とF14は未採択です。VAPの外部実装はなく、手続で受理されたEvidence Packもありません。

### 確定していないこと

AIについての発言の根拠、攻撃者、侵入の方法、身代金の要求の有無、影響を受けた人数、データが取られたかどうか、労働省の調査の対象、裁判所の事件記録の内容。CNBCのインタビュー映像の全体は書き起こしていません。

参照したVAP仕様は v1.2.0 Draft 3（SHA-256 `a35d5e08…19998`、vap-spec `7772ffa` で再計算）です。仕様の本文は変更していません。過去の`excluded_counts`も変更していません。
