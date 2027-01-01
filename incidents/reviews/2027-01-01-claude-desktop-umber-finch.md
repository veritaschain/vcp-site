# The Umber Finch check in Claude Desktop, and the Gemini 4 case repeated — source review

- Review date / 確認日: **2027-01-01 (Asia/Tokyo)**, third review of the day
- Scope / 対象: **A 1 January 2027 monitoring brief with two items, together with a verification report on that brief**
- Record decision / 登録判断: **one new record, V1215UMBERFINCH, PUBLISH WITH CORRECTIONS**. Google and Gemini 4 is **DO-NOT-PUBLISH-AS-NEW**; V1224GEMINI4 is not changed.

Disclosure: this review was prepared with Claude, a model made by Anthropic. Anthropic is the defendant in the first item. Google, the subject of the second, competes with Anthropic and has invested in it. No one outside VSO has reviewed this note. VSO develops VAP, which the brief discusses.

## English

VSO checked the register at vcp-site `a7bfbcc` (153 records). It held nothing on Umber Finch. On 1 January (Japan) it read [Anthropic's explanation](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude) in full and the public dockets of [Pokala](https://www.courtlistener.com/docket/75589152/pokala-v-anthropic-pbc/) and [Boswell](https://www.courtlistener.com/docket/75590402/boswell-v-anthropic-pbc/). It read as extracts both complaints ([Pokala](https://storage.courtlistener.com/recap/gov.uscourts.cand.488231/gov.uscourts.cand.488231.1.0.pdf), [Boswell](https://storage.courtlistener.com/recap/gov.uscourts.cand.488253/gov.uscourts.cand.488253.1.0.pdf)), Anthropic's [privacy policy](https://www.anthropic.com/legal/privacy) of 10 December 2026, and the technical analyses by [LiteLoaderCC](https://github.com/LiteLoaderCC/LiteloaderCC/blob/main/docs/device-check-umber-finch-conclusions.md) and [Objective-See](https://objective-see.org/blog/blog_0x8B.html).

### Why the case is recorded

No source says that an AI model took part, and the two scope rules of December do not apply. That a company develops AI is not enough by itself. The case is recorded as litigation against an AI provider about how the app for its AI assistant treated the people who use it. R09 (a lawsuit against Anthropic) and V1201ALIBABA (a provider's measure that reached its customers) are the nearest earlier cases. The category and the summary say that no AI involvement is reported.

### Umber Finch (V1215UMBERFINCH, new)

- **Three different facts.** What the code could read, what the server asked for and what was sent are separate. The figure of 136 fields belongs to the first. It comes from one offline run with placeholder inputs. The second has been seen in one captured session (26 checks). The third, for any given user, is known only from Anthropic.
- **"Was my account included?"** This is a question in Anthropic's own FAQ. The answer repeats the percentage and says that the data is being deleted. It gives no way to find out.
- **Deletion and evidence.** Anthropic says that it is deleting the data, except where the law requires it to keep some. Both complaints ask for the records to be preserved during the case and deleted afterwards. VSO does not say which should come first.
- **"Undisclosed".** CONFIRMED in a narrow sense, with the other side stated: the privacy policy does describe device data and fraud prevention in general terms.
- **"Without consent".** UNCONFIRMED. It is the allegation.
- **"Spyware".** The plaintiffs' word and that of some users. VSO does not use it as its own.
- **The plaintiffs.** Both complaints plead on information and belief that the plaintiffs' computers were affected (Pokala ¶120; Boswell ¶¶131, 138, 147–148). The record uses the case names and gives no other personal detail.
- **GDPR.** Not applied. No source says that people in the EU were included.
- **Other checks.** Notebookcheck reports, from users' analyses, two other device checks in Claude Desktop, called Sift and Glistening Summit. Anthropic's page does not mention them. VSO has not examined them and they are not part of the record.
- **Regulators.** No step found.

### Google and Gemini 4 (DO-NOT-PUBLISH-AS-NEW)

At 09:53 (Japan) on 1 January the SEC's list of Alphabet's 8-K filings showed nothing after the one of 29 December, and Google's statement carried the same date and opening text. "FBI investigating" stays UNCONFIRMED: it rests on a Financial Times report, and the FBI has reportedly declined to confirm or deny it. Google and Alphabet write of law enforcement without naming an agency. The brief's "insufficient access control and audit trail" and "could not be detected at once" stay UNCONFIRMED. No source describes Google's logs, and Google has not said when it noticed.

### The brief's closing note

"Attacks on Google and Anthropic in the same period": the attempts on Anthropic were considered in the [second review of the day](2027-01-01-bank-link-cucinelli-woolworths.md) and not recorded. They have no connection with Umber Finch.

### The brief's statements about VAP

- **"Verifiable Provenance Log", "Immutable Audit Trail" and "Provenance Attestation".** Not names of VAP components. None of the three occurs in the specification.
- **"Chain the input, decision and output of each access".** Umber Finch is an app reading a computer's settings. It is not an AI decision, and VAP is not a general-purpose logging framework (§1.3). Largely outside VAP.
- **"Could have shown transparency before the lawsuit".** Not kept. It is a statement about what did not happen.
- **"Tamper-proof", "prevent alteration", "verifiable in real time".** Not kept. VAP describes records as tamper-evident.
- **"Make the copying of code verifiable".** Incorrect, as in V1224GEMINI4. A copied file has the same hash as the original.

### Where this review departs from the verification report

- It marked the fraudulent concealment claim in Pokala as UNVERIFIABLE, because it had not opened the complaint. VSO has read it: it is a separate count, Count XI (¶¶262–277).
- It could not open the dockets. VSO has read them. The header of the public copy of the Pokala complaint now reads 4:26-cv-17187-HSG.
- It had not opened the privacy policy. VSO has.
- It marked "what was collected cannot be verified" as CONTRADICTED, because the kinds of data are public. VSO marks it UNCONFIRMED. The kinds are public, and what was taken from a given computer is not.
- It mentioned a reported inquiry by the US Federal Trade Commission in October, from secondary sources. It is earlier and not about this check, and it is left out.

The VAP specification referenced is v1.2.0 Draft 3 (SHA-256 `a35d5e08…19998`, re-computed from vap-spec `main` on 1 January 2027). No specification text is changed. Historical `excluded_counts` are not changed.

## 日本語

VSOは登録簿（vcp-site `a7bfbcc`、153件）を確認しました。Umber Finchについての記録はありませんでした。日本時間1月1日に、[Anthropicの説明](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)の全文と、[Pokala](https://www.courtlistener.com/docket/75589152/pokala-v-anthropic-pbc/)、[Boswell](https://www.courtlistener.com/docket/75590402/boswell-v-anthropic-pbc/)の両訴訟の公開記録を読みました。次の資料は、抽出した内容で読みました。2つの訴状（[Pokala](https://storage.courtlistener.com/recap/gov.uscourts.cand.488231/gov.uscourts.cand.488231.1.0.pdf)、[Boswell](https://storage.courtlistener.com/recap/gov.uscourts.cand.488253/gov.uscourts.cand.488253.1.0.pdf)）、2026年12月10日付のAnthropicの[プライバシーポリシー](https://www.anthropic.com/legal/privacy)、[LiteLoaderCC](https://github.com/LiteLoaderCC/LiteloaderCC/blob/main/docs/device-check-umber-finch-conclusions.md)と[Objective-See](https://objective-see.org/blog/blog_0x8B.html)の技術的な分析です。

開示：この確認メモは、AnthropicのモデルであるClaudeを使って作成しました。Anthropicは、1件目の被告です。2件目の対象であるGoogleは、Anthropicの競合で、出資者でもあります。VSOの外部の者による確認は受けていません。ブリーフはVAPにも触れており、VSOはそのVAPを開発しています。

### 登録する理由

AIモデルが関わったと述べた出典はなく、12月に定めた2つの登録範囲の規則も当てはまりません。AIを開発する企業であることだけでは、登録の理由になりません。本件は、AI提供者に対する訴訟で、AIアシスタントのアプリが利用者をどう扱ったかを争うものとして記録します。近い先例は、R09（Anthropicに対する訴訟）と、V1201ALIBABA（提供者の措置が顧客に及んだ事案）です。区分と要約に、AIの関与は報告されていないと書きました。

### Umber Finch（V1215UMBERFINCH、新規）

- **3つの別の事実。** コードが何を読めたか、サーバーが何を求めたか、何が送られたかは、別のことです。136項目という数字は、1つ目にあたります。仮の値を入れた、オフラインの1回の実行によるものです。2つ目は、記録された1回の通信で分かっています（26項目）。3つ目は、個々の利用者について、Anthropicからしか分かりません。
- **「Was my account included?」** Anthropic自身のFAQにある問いです。答えは、割合を繰り返し、データを削除していると述べています。確かめる方法は書かれていません。
- **削除と証拠。** Anthropicは、法律で保存を求められる場合を除いて、データを削除しているとしています。どちらの訴状も、裁判の間は記録を保存し、その後に削除するよう求めています。どちらを優先すべきかについて、VSOは何も述べません。
- **「非開示」。** 狭い意味でCONFIRMEDとし、反対側の事実も書きました。プライバシーポリシーは、端末のデータと不正対策について、一般的な形で説明しています。
- **「同意なし」。** UNCONFIRMEDです。原告の主張です。
- **「スパイウェア」。** 原告と一部の利用者の言葉です。VSOは、自らの言葉としては使いません。
- **原告。** どちらの訴状も、原告のコンピューターが影響を受けたことを「情報と信念に基づき」（on information and belief）主張しています（Pokala ¶120、Boswell ¶131、¶138、¶147〜148）。記録では事件名だけを使い、ほかの個人の情報は載せていません。
- **GDPR。** 当てはめません。EU域内の人が対象に含まれていたと述べた出典はありませんでした。
- **ほかの検査。** Notebookcheckは、利用者の分析をもとに、Claude Desktopにある別の2つの端末の検査、SiftとGlistening Summitについて伝えています。Anthropicのページは触れていません。VSOは調べておらず、記録の対象にしていません。
- **規制当局。** 動きは見つかりませんでした。

### GoogleとGemini 4（DO-NOT-PUBLISH-AS-NEW）

日本時間1月1日9時53分の時点で、SECにあるAlphabetの8-Kの一覧に、12月29日の届出より後のものはなく、Googleの声明の日付と冒頭の文章も変わっていませんでした。「FBI調査中」はUNCONFIRMEDのままです。根拠はFinancial Timesの報道で、FBIは肯定も否定もしなかったと伝えられています。GoogleとAlphabetは、機関の名前を挙げずに法執行機関と書いています。ブリーフの「アクセス制御・監査証跡が不十分」と「即時検知できず」も、UNCONFIRMEDのままです。Googleのログについて述べた出典はなく、Googleはいつ気づいたかを述べていません。

### ブリーフの総括

「Google/Anthropic同時期の攻撃」：Anthropicへの侵入の試みは、[同じ日の2回目の確認](2027-01-01-bank-link-cucinelli-woolworths.md)で検討し、登録していません。Umber Finchとは関係がありません。

### ブリーフのVAPに関する記述

- **「Verifiable Provenance Log」「Immutable Audit Trail」「Provenance Attestation」。** VAPの構成要素の名前ではありません。3つとも、仕様に出てきません。
- **「各アクセスの入力・判断・出力をチェーン化」。** Umber Finchは、アプリがコンピューターの設定を読むものです。AIの判断ではなく、VAPは汎用のログの枠組みではありません（§1.3）。大部分がVAPの範囲外です。
- **「訴訟前に透明性を提示できた」。** 採りません。起きなかったことについての記述です。
- **「改ざん不可能」「改ざん防止」「リアルタイムに検証可能」。** 採りません。VAPは、記録を改ざん検知可能（tamper-evident）とします。
- **「コードの転送を検証可能に」。** V1224GEMINI4と同じく、誤りです。複製されたファイルのハッシュは、元のファイルと同じです。

### 検証報告と異なる扱いにした点

- Pokalaの詐欺的な隠蔽の主張を、訴状を開けなかったためUNVERIFIABLEとしていました。VSOは訴状を読みました。独立した請求で、Count XI（¶262〜277）です。
- 訴訟記録を開けていませんでした。VSOは読みました。Pokalaの訴状の公開されている写しでは、頁上部の表示が4:26-cv-17187-HSGに変わっています。
- プライバシーポリシーを開いていませんでした。VSOは読みました。
- 「何が収集されたか検証不能」を、データの種類が公表されているためCONTRADICTEDとしていました。VSOはUNCONFIRMEDとします。種類は公表されていますが、特定のコンピューターから何が取られたかは公表されていません。
- 二次資料をもとに、10月の米連邦取引委員会による調査の報道に触れていました。この検査より前の、別の件なので、載せていません。

参照したVAP仕様はv1.2.0 Draft 3です（SHA-256 `a35d5e08…19998`。2027年1月1日に、vap-specの`main`から再計算）。仕様の本文は変更していません。過去の`excluded_counts`も変更していません。
