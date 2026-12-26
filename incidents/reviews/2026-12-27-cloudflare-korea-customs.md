# Cloudflare's unnamed cases, and the Korea Customs Service's declaration website — source review

- Review date / 確認日: **2026-12-27 (Asia/Tokyo)**
- Scope / 対象: **A 26 December 2026 monitoring brief with two items, together with a verification report on that brief**
- Record decision / 登録判断: **two new records, V1222CLOUDFLARE and V1222KCS, each PUBLISH WITH CORRECTIONS**. No existing record is changed.

Disclosure: this review was prepared with Claude, a model made by Anthropic. No one outside VSO has reviewed it. VSO develops VAP, which the brief discusses. Neither item names an Anthropic product. The only AI provider named is OpenAI, whose models Cloudflare uses in a defensive service.

## English

VSO checked the register at vcp-site `307d3a5` (139 records), which held neither case. On 27 December (Japan) it read the following in a browser: [Cloudflare's page](https://blog.cloudflare.com/defending-against-ai-powered-cyber-attacks/) in full; [Yonhap](https://www.yna.co.kr/view/AKR20261225038052002), [Reuters](https://www.reuters.com/world/south-korea-customs-agency-says-suspected-ai-hack-exposed-data-about-860000-2026-12-25/), [ZDNet Korea](https://zdnet.co.kr/view/?no=20261225215652), [NBNTV](https://www.nbntv.co.kr/news/articleView.html?idxno=4029737) and [Global News Agency's reproduction of the release](https://www.globalnewsagency.kr/news/articleView.html?idxno=513373). The Korean pages were read partly through the browser's machine translation and partly in the original as given by a search engine. [Digital Daily](https://www.ddaily.co.kr/page/view/2026122517100466801) was read as a search-engine extract.

### Cloudflare (V1222CLOUDFLARE, new)

- **One record, not three.** The cases come from one document by one author, no organisation is named, and it cannot be told whether some of them concern the same organisation. The record counts no victims.
- **"Occurred within a December investigation period" (UNCONFIRMED).** No case is dated. 1 December is the starting point for the rise in calls.
- **"Broke through authentication and access controls".** Confirmed with a correction to the wording. In the invoice case the login was never completed and the old address checked no permission. In the four-stage case the main site held and the intruder went round it.
- **"Directly observed AI agents".** Confirmed as Cloudflare's statement. The evidence it publishes is the timing and form of requests. The page uses the words AI agent for the invoice case and three retry sequences, not for the four-stage case or the 28 GB case, and gives no criterion for telling an agent from a script.
- **"Not revoked although a limit had been triggered".** Confirmed for the last stage of the four-stage case. The 28 GB case also had a rate limit, and the page says nothing there about revocation.
- **3,000%.** Confirmed as a statement about calls. No number of calls and no comparison period.
- **A difference inside the page.** 141 sessions in the text, 200 in the log extract beside it. The record gives both.
- **The page changed after the brief.** It was last modified on 26 December at 15:44 UTC. Compared with a third-party copy of 22 December, the cases and figures are the same.

### Korea Customs Service (V1222KCS, new)

- **"Joint investigation with the National Intelligence Service and KISA" (UNCONFIRMED).** The release speaks of asking for a joint inspection of the system.
- **"Notification completed on 25 December".** Confirmed as Yonhap's report, with two further outlets. The release and Reuters speak of a plan. Sending does not show receipt.
- **"An attack using AI".** Confirmed as the agency's judgement. No basis is published. The operator, a public body that runs the system under contract, is reported to describe fast and automated access.
- **Left out by the brief.** The last six characters of the passport number were masked; only some declaration details are concerned; the exact scale is under investigation; one report puts the start of the access at 20 December, two days before it was found; the operator is reported to have notified the Personal Information Protection Commission.
- **The release itself was not found** on the agency's website or on the government's press portal. If it is published there, the source should be replaced.
- **No link to other attacks in Korea is recorded.** Reuters mentions a wave of them; no source connects this one with V1013 or any other record.

### Not recorded

- **TISI's Dialog Play chatbot service: HOLD (registration undecided).** The brief left it out because no use of AI by the attacker is reported. That is not the only test: this register has recorded a leak from the records of an AI service before (V1206POSTHOG). VSO has not been able to read TISI's notice of 25 December, and does not know whether the service answers with a language model.
- **Suspended transfers at Indian banks, and access to a system connected with Japan's Mynaportal.** Left out by the brief because no use of AI is reported. VSO has not read the primary notices and expresses no view.

### The brief's proposals for VAP and VCP

- **"That a security control acted and that it stopped the attack are different facts".** The brief's sentence, not Cloudflare's. Kept, because the four-stage case shows it. It corresponds to question T4 and candidate F8, which is not adopted.
- **The five test-case names.** The brief's own labels. Three of them concern the security of web applications and lie outside VAP. "Mitigation Without Revocation" overlaps F8, and "Unverified Agent Attribution" overlaps T1 and F7. No new candidate is opened.
- **"VAP/VCP need to treat authentication, permission, execution and revocation as separate objects of verification".** Not adopted as a requirement. These are events in a web service, not decisions of an AI system.
- **Checking, for VCP, whether a trade went through by another route.** A research question. VCP can record a refusal and compare two parties' records of one event (VCP-XREF, §5.6). A route that nobody recorded is outside both.

### Where this review departs from the verification report

- It could not open Cloudflare's page, Reuters or Yonhap at the addresses given in the brief. All three are genuine and were read.
- It marked "broke through" as CONTRADICTED. The page itself describes unauthorised access through missing permission checks and lists bypasses of multi-factor authentication among current attacks, so VSO confirms the claim and corrects the wording.
- It gave two different times for a last update of Cloudflare's page. The page's own metadata says 26 December, 15:44 UTC.
- It said that the filing with the Personal Information Protection Commission rested on one outlet. Three more report it, and name the operator as the body that filed.
- It did not mention the operator's description of the access or the estimated start on 20 December.
- It could not read the VCP specification or the candidate list. Both were read for this review.

The VAP specification referenced is v1.2.0 Draft 3 (SHA-256 `a35d5e08…19998`, re-computed at vap-spec `ddde413`). No specification text is changed. Historical `excluded_counts` are not changed.

## 日本語

VSOは登録簿（vcp-site `307d3a5`、139件）を確認し、どちらの事案も記録にないことを確かめました。日本時間12月27日に、次の資料をブラウザで読みました。[Cloudflareのページ](https://blog.cloudflare.com/defending-against-ai-powered-cyber-attacks/)（全文）、[聯合ニュース](https://www.yna.co.kr/view/AKR20261225038052002)、[Reuters](https://www.reuters.com/world/south-korea-customs-agency-says-suspected-ai-hack-exposed-data-about-860000-2026-12-25/)、[ZDNet Korea](https://zdnet.co.kr/view/?no=20261225215652)、[内外経済TV](https://www.nbntv.co.kr/news/articleView.html?idxno=4029737)、[グローバルニュース通信による発表の転載](https://www.globalnewsagency.kr/news/articleView.html?idxno=513373)です。韓国語のページは、一部をブラウザの機械翻訳で、一部を検索エンジンが示す原文で読みました。[デジタルデイリー](https://www.ddaily.co.kr/page/view/2026122517100466801)は検索エンジンの抜粋で読みました。

開示：この確認メモは、AnthropicのモデルであるClaudeを使って作成しました。VSOの外部の者による確認は受けていません。ブリーフはVAPにも触れており、VSOはそのVAPを開発しています。どちらの事案にもAnthropicの製品名は出てきません。名前の出るAI事業者は、Cloudflareが防御用のサービスでモデルを使っているOpenAIだけです。

### Cloudflare（V1222CLOUDFLARE、新規）

- **3件ではなく1件の記録とする。** 事例は1つの発行元による1つの文書に基づいており、組織名はなく、一部が同じ組織のものかどうかも分かりません。被害組織の数は数えません。
- **「2026年12月の調査対象期間内に発生」（UNCONFIRMED）。** 日付のある事例はありません。12月1日は依頼の増加の起点です。
- **「認証・アクセス制御の突破」。** 表現を訂正したうえで確認しました。請求書の事例では、ログインが完了しておらず、古いアドレスは権限を確かめていませんでした。4段階の事例では、正面のサイトは持ちこたえ、侵入者は迂回しました。
- **「AIエージェントを直接観測」。** Cloudflareの説明として確認しました。公開されている証拠は、要求の間隔と形です。AIエージェントという語が使われているのは請求書の事例と3つの再試行で、4段階の事例と28GBの事例では使われていません。エージェントとスクリプトを見分ける基準も書かれていません。
- **「制限が作動しても失効されず」。** 4段階の事例の最後の段階について確認しました。28GBの事例にもレート制限はありましたが、失効については何も書かれていません。
- **3,000%。** 依頼についての説明として確認しました。件数も比較の期間もありません。
- **ページ内の食い違い。** セッションの数は、本文では141件、並記されたログの抜粋では200件です。記録には両方を書きました。
- **ページはブリーフの後に更新されています。** 最終更新は12月26日15:44（UTC）です。12月22日付の第三者の写しと比べ、事例と数字は同じでした。

### 韓国関税庁（V1222KCS、新規）

- **「国家情報院・KISAとの合同調査」（UNCONFIRMED）。** 発表が述べているのは、システムの合同点検を要請することです。
- **「25日に通知を完了」。** 聯合ニュースの報道として確認しました。ほかの2つの媒体も同じ内容です。発表とReutersは予定としています。送信は受領を示しません。
- **「AIを利用した攻撃」。** 同庁の判断として確認しました。根拠は公表されていません。委託を受けてシステムを運営する公共機関は、高速で自動化されたアクセスだったと説明したと報じられています。
- **ブリーフが省いた点。** 旅券番号の後ろ6桁は伏せ字だったこと、申告内容は一部であること、正確な規模は調査中であること、アクセスの始まりを、見つかる2日前の12月20日と推定する報道があること、運営機関が個人情報保護委員会に届け出たと報じられていること。
- **発表そのものは見つかりませんでした。** 同庁のウェブサイトにも政府の報道ポータルにもありません。掲載されれば、出典を差し替えます。
- **韓国のほかの攻撃との関連は記録しません。** Reutersは一連の攻撃に触れていますが、この件をV1013などの記録と結び付ける出典はありません。

### 記録しなかったもの

- **TISIのチャットボットサービス「Dialog Play」：HOLD（登録未決）。** ブリーフは、攻撃者によるAIの使用が報告されていないとして除外しています。しかし、それだけが基準ではありません。この登録簿は、AIサービスの記録からの流出を記録したことがあります（V1206POSTHOG）。VSOは、TISIの12月25日の告知を読めておらず、このサービスが言語モデルで応答するものかどうかも分かっていません。
- **インドの複数の銀行での送金停止と、マイナポータルに関連するシステムへのアクセス。** ブリーフは、AIの使用が報告されていないとして除外しています。VSOは一次の告知を読んでおらず、見解を示しません。

### ブリーフのVAP・VCPに関する提案

- **「セキュリティ制御が作動した事実と、攻撃を阻止できた事実は異なる」。** Cloudflareの文ではなく、ブリーフの文です。4段階の事例がそれを示しているため、維持します。問いT4と候補F8（未採択）に対応します。
- **5つのテストケース名。** ブリーフ独自の呼び名です。3つはウェブアプリケーションのセキュリティに関するもので、VAPの対象外です。「Mitigation Without Revocation」はF8と、「Unverified Agent Attribution」はT1・F7と重なります。新しい候補は設けません。
- **「認証状態、アクセス許可、実行結果、失効を、それぞれ独立した検証対象として扱う必要がある」。** 要求事項としては採りません。これらはウェブサービスの出来事で、AIシステムの判断ではありません。
- **VCPについて、別の経路で取引が成立していないかを確かめること。** 研究上の問いです。VCPは拒否を記録でき、1つのイベントについての双方の記録を突き合わせることができます（VCP-XREF、§5.6）。誰も記録しなかった経路は、そのどちらにも現れません。

### 検証報告と異なる扱いにした点

- Cloudflareのページ、Reuters、聯合ニュースを、ブリーフの示すアドレスでは開けなかったとされていました。3つとも実在し、VSOは読みました。
- 「突破」をCONTRADICTEDとしていました。ページ自体が、権限確認の欠落による不正なアクセスを説明し、現在の攻撃の例に多要素認証の回避を挙げています。VSOは主張を確認したうえで、表現を訂正しました。
- Cloudflareのページの最終更新について、2つの異なる時刻を挙げていました。ページ自身のメタデータは12月26日15:44（UTC）としています。
- 個人情報保護委員会への届出は1媒体だけの報道としていました。さらに3つの媒体が報じており、届け出たのは運営機関だとしています。
- 運営機関によるアクセスの説明と、12月20日という始まりの推定に触れていませんでした。
- VCPの仕様と候補の一覧を読めなかったとされていました。今回はどちらも読みました。

参照したVAP仕様は v1.2.0 Draft 3（SHA-256 `a35d5e08…19998`、vap-spec `ddde413` で再計算）です。仕様の本文は変更していません。過去の`excluded_counts`も変更していません。
