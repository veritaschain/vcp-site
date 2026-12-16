# PostHog's stolen AI keys, Allstate's SEC disclosure, Zscaler's Cairn campaign and BACS's new figures — source review

- Review date / 確認日: **2026-12-16 (Asia/Tokyo), third review of the day**
- Scope / 対象: **A 16 December 2026 monitoring brief that reported four items and excluded three others, together with a verification report on that brief**
- Record decision / 登録判断: **three new records**, all PUBLISH WITH CORRECTIONS: V1206POSTHOG, V1118ALLSTATE and V1209ZSCALER. **One dated follow-up** to V1124BACS. Nestlé, Roche and Preferred Networks are not recorded.

Disclosure: this review was prepared with Claude, a model made by Anthropic. Twenty-five of the keys taken from PostHog were Anthropic keys, and Claude Code, an Anthropic product, was the harness in the campaign Zscaler describes. Both are described on the same terms as other vendors' products. VSO develops VAP, and the PostHog case bears on a question VSO works on (candidate F13).

## English

None of the three new cases was in the register at vcp-site `135739b` (123 records). The sources named in each record were read on 16 December (Japan), from copies stored between 15 and 16 December. No source links any of the four items to another.

### PostHog (V1206POSTHOG)

Confirmed from PostHog's account and its advisory PSA-2026-00003 (both 11 December). The brief's figures are right. Points added or narrowed:

- **Whose keys.** They belonged to customers and to customers' own users. Some had been copied again by PostHog's AI features.
- **329 is the number taken.** Keys saved in AI Observability settings are a separate group: treated as exposed, with no evidence that they were read.
- **"The attacker's use of AI has not been confirmed".** Correct as worded. PostHog does not address the question.
- **"A past case not reported before".** PostHog published it itself five days before the brief. It was new to the brief, not to the public.
- **What the logs cover.** Missing from the brief. PostHog says its logs do not show every action and that some services had none.

### Allstate (V1118ALLSTATE)

Confirmed from the Form 8-K (15 December) and Allstate's statement of 25 November, updated 1 December. Corrections:

- **"Insurance operations halted" (CONTRADICTED as worded).** Allstate took applications offline itself. Three functions were temporarily disrupted; claims and roadside assistance ran on backup plans. Press reports show that customers could not file claims or pay through the website or app.
- **"Continuous attacks over several weeks" (UNCONFIRMED).** The filing speaks of periods of suspicious activity from 18 November.
- **"AI-driven".** The company's present belief, without a basis. The filing does not mention AI agents.
- **Item 8.01, and no material impact expected.** Both missing from the brief, although the second is in the headline of the Reuters report that it cites.
- **"Cancelled late fees".** A commitment that affected customers would not be charged.

The registration follows V1209ABACUS, V1130FORTRA and V1203DOORDASH, in which the affected organisation itself states AI involvement.

### Zscaler's report on Cairn (V1209ZSCALER)

Confirmed from ThreatLabz (9 December). Corrections:

- **The heading.** "Zscaler: more than 50 organisations attacked with the AI agent Cairn" can be read as an attack by or on Zscaler. Zscaler investigated.
- **The tools.** Cairn is the framework, Claude Code its harness and DeepSeek-Flash-Cyber the model. The report does not say that a Claude model was used.
- **Instructions during a run.** Goals and written rules are documented. Hints during a run are a feature of Cairn and were in the logs ThreatLabz saw, but none is quoted.
- **Remedies (UNCONFIRMED).** "Continuous vulnerability management" and "independent monitoring of execution" are not in the report.

Zscaler does not mention Unit 42, Amazon or Perplexity. VSO does not merge this campaign with V1120MONAILABEL, V1202PERPLEXITY or V1130PAYMENTCARDS. The shared tool is open source.

### BACS (follow-up to V1124BACS)

The brief counted this as a separate new item. It is the same office reporting further on the same development, and no individual incident is described.

- **"Evidence of more than 1,000 incidents".** Found while analysing internet infrastructure used by AI agents. No place, period or success rate is given. It is not a count of attacks in Switzerland.
- **29 cases, none fully autonomous.** From the media briefing, as reported by Reuters. Neither statement is in the press release.
- **The chart.** Its numbers were lost from the brief: 40 a month on average, 82 in November, 101 in the first two weeks of December, all kinds of attack included.
- **The remedies.** All are BACS's own. For critical flaws the wording is within 24 hours, not "in principle" within 24 hours. The brief omitted multi-factor authentication and non-digital fallbacks.
- **Not read.** The report itself (PDF). The server refuses automated retrieval.

### Where this review departs from the verification report

- It marked the list of tools in the Zscaler case CONTRADICTED. All three are named in the source, so VSO records it as CONFIRMED with their roles.
- It marked "continuous for several weeks" CONTRADICTED. The filing does not say the opposite, so VSO records it as UNCONFIRMED.
- It marked instructions during a run CONFIRMED without a limit. VSO adds one.
- It could not retrieve Zscaler's page or the CHANGE-002 register. VSO read both.
- It proposed the identifiers V1211POSTHOG and V1215ALLSTATE. VSO uses the date on which the event began or was detected where one is known.
- It proposed questions T7 and T13 for Allstate, T2 and T5 for PostHog and T3 and T11 for Zscaler. VSO does not use them. T11, for example, concerns review by an organisation's own people, not an attacker's operator.

### The excluded items, and other leads

- **Nestlé and Roche.** The verification report found no statement by either company, BACS or the press that AI was involved. Reuters mentions both as background to BACS's briefing. VSO did not read the companies' statements in this review.
- **Preferred Networks.** Stays on HOLD. No new primary fact was found.
- **Not yet reviewed.** The verification report names three further cases, from secondary sources only: attacks on Portuguese public bodies reported by Modat and CERT.PT, an intrusion at Apify, and flaws in CircleCI's MCP server. Unit 42's report of 12 November on another Cairn campaign (CL-STA-1238) was checked by VSO in November and has no record. All four are candidates for separate reviews.

### The brief's VAP proposals

- **VAP/VCP.** VAP only. VCP, the finance profile, does not apply to any of the four.
- **Test case "Sensitive Data Leakage via Audit Evidence".** It overlaps candidate F13, question T8 and the existing [secret-value screening experiment](https://github.com/veritaschain/vap-spec/tree/main/experiments/secret-value-screening) (fourteen synthetic cases). That experiment shows the limit: a third party can show that a record holds a secret of a known shape, not that it holds none. What PostHog adds is a synthetic case for a derived copy that carries a secret onward, and a concrete instance of F13's first open point, credentials that arrive inside an input.
- **Removing secrets before an Evidence Pack is generated.** v1.2 defines no such step. A secret has to be kept out when the record is written; once anchored in plain text it cannot be withdrawn.
- **Proof of recovery, verification of secondary losses, automated verification at scale.** Not in v1.2. A record that a remedy was ordered is not evidence that it took effect (candidate F8).
- **Separating human instruction from autonomous execution.** v1.2 records the type of actor (§4.2.2) and the operator, approvals, delegation and overrides (§4.4.3). It defines no event for a change of goal during a run.
- None of F7, F8 and F13 is adopted. VAP has no external implementation, and no Evidence Pack has been accepted in any proceeding.

The VAP specification referenced is v1.2.0 Draft 3 (SHA-256 `a35d5e08…19998`, re-computed at vap-spec `69b90eb`). No specification text is changed. Historical `excluded_counts` are not changed.

## 日本語

3件の新規事例は、vcp-site `135739b`（123件）の時点で登録簿にありませんでした。各記録に挙げた資料は12月16日（日本時間）に、12月15〜16日に保存された写しで読みました。4件を互いに結び付けた資料はありません。

開示：この確認メモは、AnthropicのモデルであるClaudeを使って作成しました。PostHogから持ち出されたキーのうち25件はAnthropicのもので、Zscalerが記したキャンペーンではAnthropicの製品Claude Codeがハーネスとして使われていました。どちらも他社の製品と同じ基準で記しています。VSOはVAPを開発しており、PostHogの件はVSOが取り組む問い（候補F13）に関わります。

### PostHog（V1206POSTHOG）

PostHogの説明とアドバイザリPSA-2026-00003（いずれも12月11日）で確認しました。ブリーフの数字は正しいものです。補った点と限定した点は次のとおりです。

- **誰のキーか。** 顧客と、顧客の利用者のものです。一部はPostHogのAI機能によって、さらに複製されていました。
- **329件は持ち出された数。** AI Observabilityの設定に保存されていたキーは別の集まりで、露出したものとして扱われていますが、読まれた証拠はありません。
- **「攻撃者自身によるAIの利用は確認されていない」。** 書き方としては正しいものです。PostHogはこの点に触れていません。
- **「過去の未報告事例」。** PostHog自身がブリーフの5日前に公表しています。ブリーフにとって初めてだっただけです。
- **ログの範囲。** ブリーフにない点です。PostHogは、ログがすべての行動を示してはおらず、一部のサービスにはログがなかったとしています。

### Allstate（V1118ALLSTATE）

Form 8-K（12月15日）と、11月25日の声明（12月1日更新）で確認しました。訂正は次のとおりです。

- **「保険業務が停止」（この書き方としてはCONTRADICTED）。** アプリケーションを止めたのはAllstate自身です。一時的に妨げられたのは3つの業務で、保険金請求とロードサービスは代替の計画で対応しました。報道によれば、顧客はウェブサイトとアプリで請求や支払いができませんでした。
- **「数週間にわたる継続的な攻撃」（UNCONFIRMED）。** 提出書類が述べているのは、11月18日以降の不審な活動の「期間」です。
- **「AI駆動型」。** 会社の現時点での見方で、根拠は示されていません。AIエージェントへの言及はありません。
- **Item 8.01での開示と、重大な影響を見込まないという記載。** どちらもブリーフにありません。後者は、ブリーフが挙げたReutersの記事の見出しに含まれています。
- **「延滞料金の取り消し」。** 影響を受けた顧客には請求しないという約束です。

登録は、影響を受けた組織自身がAIの関与を述べているV1209ABACUS、V1130FORTRA、V1203DOORDASHにならいました。

### ZscalerのCairnに関する報告（V1209ZSCALER）

ThreatLabz（12月9日）で確認しました。訂正は次のとおりです。

- **見出し。** 「Zscaler：AIエージェント『Cairn』で50超の組織を攻撃」は、Zscalerが攻撃した、あるいは攻撃されたとも読めます。Zscalerは調査した側です。
- **ツール。** Cairnがフレームワーク、Claude Codeがそのハーネス、DeepSeek-Flash-Cyberがモデルです。Claudeのモデルが使われたとは書かれていません。
- **実行途中の指示。** 目標と文章の規則は記されています。実行中のヒントはCairnの機能で、ThreatLabzが見たログにも含まれていましたが、実例の引用はありません。
- **再発防止策（UNCONFIRMED）。** 「継続的な脆弱性管理」と「独立した実行監視」は報告にありません。

ZscalerはUnit 42、Amazon、Perplexityに触れていません。VSOはこのキャンペーンをV1120MONAILABEL、V1202PERPLEXITY、V1130PAYMENTCARDSと統合しません。共通するツールはオープンソースです。

### BACS（V1124BACSの続報）

ブリーフは独立した新規の項目に数えていました。同じ当局が同じ動向について続けて報告したもので、個別の事案は記されていません。

- **「1,000件超の証拠」。** AIエージェントが使うインターネット上のインフラを分析する中で見つかったものです。場所、期間、成否は示されておらず、スイス国内の攻撃数ではありません。
- **29件、完全自律型は0件。** Reutersが伝えた記者向け説明での発言です。どちらも報道発表にはありません。
- **グラフ。** ブリーフでは数値が落ちていました。従来の月平均40件、11月82件、12月の最初の2週間で101件で、あらゆる種類の攻撃を含みます。
- **再発防止策。** すべてBACS自身の推奨です。重大な欠陥への対応は「原則24時間以内」ではなく「24時間以内」です。多要素認証と、デジタルに頼らない代替手段が抜けていました。
- **読めていないもの。** 報告書の本体（PDF）です。サーバーが自動取得を拒否します。

### 検証報告と異なる扱いにした点

- Zscalerの件のツールの列挙をCONTRADICTEDとしていました。3つとも原典に挙げられているため、役割を添えてCONFIRMEDとしました。
- 「数週間にわたり継続的」をCONTRADICTEDとしていました。提出書類は反対のことを述べているわけではないため、UNCONFIRMEDとしました。
- 実行途中の指示を、限定なしでCONFIRMEDとしていました。限定を加えました。
- ZscalerのページとCHANGE-002登録簿を取得できていませんでした。VSOは両方を読みました。
- IDとしてV1211POSTHOGとV1215ALLSTATEを提案していました。VSOは、分かっている場合は出来事が始まった日か検知された日を使います。
- 問いとして、AllstateにT7とT13、PostHogにT2とT5、ZscalerにT3とT11を提案していました。VSOは採りません。たとえばT11は、組織の側の人による確認についての問いで、攻撃者の運用者についてのものではありません。

### 除外された項目と、そのほかの手がかり

- **NestléとRoche。** 検証報告は、両社、BACS、報道のいずれにも、AIが関わったという記述を見つけていません。ReutersはBACSの説明の背景として両社に触れています。この確認では、両社の発表をVSOは読んでいません。
- **Preferred Networks。** HOLDのままです。新しい一次の事実は見つかっていません。
- **未審査のもの。** 検証報告は、二次資料だけに基づいてさらに3件を挙げています。ModatとCERT.PTが報告したポルトガルの公的機関への攻撃、Apifyへの侵入、CircleCIのMCPサーバーの欠陥です。別のCairnのキャンペーン（CL-STA-1238）についてのUnit 42の11月12日の報告は、VSOが11月に確認していますが、記録がありません。この4件は、別の審査の候補です。

### ブリーフのVAPに関する提案

- **VAP/VCP。** VAPだけです。金融のプロファイルであるVCPは、4件のどれにも当てはまりません。
- **テストケース「Sensitive Data Leakage via Audit Evidence」。** 候補F13、問いT8、既存の[秘密値スクリーニングの実験](https://github.com/veritaschain/vap-spec/tree/main/experiments/secret-value-screening)（合成データ14件）と重なります。その実験は限界も示しています。第三者は、既知の形の秘密値が記録にあることは示せますが、ないことは示せません。PostHogの件が加えるのは、派生した複製が秘密値を運んでしまう合成ケースと、F13の最初の未決点（入力に含まれて届く資格情報）の具体例です。
- **Evidence Packの生成前の機密情報の除去。** v1.2にそのような工程の定義はありません。秘密値は、記録を書く時点で入れないようにする必要があります。平文でアンカーした後は取り消せません。
- **復旧結果の証明、二次的損害の検証、大規模事故での検証の自動化。** v1.2にはありません。是正を命じたという記録は、それが効いた証拠ではありません（候補F8）。
- **人間の指示とAIの自律実行の区別。** v1.2は行為者の種別（§4.2.2）と、運用者・承認・委任・上書き（§4.4.3）を記録します。実行途中の目標変更を表すイベントの定義はありません。
- F7、F8、F13はいずれも未採択です。VAPの外部実装はなく、手続で受理されたEvidence Packもありません。

参照したVAP仕様は v1.2.0 Draft 3（SHA-256 `a35d5e08…19998`、vap-spec `69b90eb` で再計算）です。仕様の本文は変更していません。過去の`excluded_counts`も変更していません。
