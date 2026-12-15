# Microsoft's ClickFix campaign that runs OpenCode, Group-IB's "Heist on Autopilot" and the Hyderabad lender — source review

- Review date / 確認日: **2026-12-11 (Asia/Tokyo)**
- Scope / 対象: **A 10 December 2026 monitoring brief that reported two "groups of serious attack cases" (Group-IB's report on AI agents in financial institutions, including a Hyderabad lender's losses, and Microsoft's account of a ClickFix campaign that runs the OpenCode coding agent), listed five other cases as excluded, and proposed VAP research topics, together with a verification report on that brief**
- Record decision / 登録判断: **two new records**, both PUBLISH WITH CORRECTIONS: V1208CLICKFIX, V1210GROUPIB. The Hyderabad lender case is HOLD and is not a separate record. The brief's five excluded cases are not recorded.

Disclosure: this review was prepared with Claude, a model made by Anthropic. Microsoft names three models by identifier and none of their providers; Group-IB names no model. Neither fact changes the verdicts below.

## English

Neither case was in the register, so neither is DO-NOT-PUBLISH-AS-NEW. The register's only earlier OpenCode records are V1129RHYSIDA, where an operator ran OpenCode on its own server, V1030BLACKOCTOBER and V1130REACT2KEYS; Microsoft's campaign shares the tool with them and nothing else, and Microsoft does not mention them. The `utm_source=chatgpt.com` parameters on the brief's links are removed in the records.

### Microsoft (V1208CLICKFIX)

Source: Microsoft Threat Intelligence's [post](https://www.microsoft.com/en-us/security/blog/2026/12/08/clickfix-campaign-targets-crypto-users-with-ai-coding-agent/) by Sagar Patil, Ric Robielos and Microsoft Security Research (8 December), read on 11 December (Japan). BleepingComputer's report of 9 December could not be retrieved during this review; its date rests on the verification report. Confirmed: the reCAPTCHA-style lure shown to people looking up cryptocurrency prices; the PowerShell command pasted into the Run dialog; the fake "PDF Viewer" extension for Chrome, Edge, Brave and Opera; the AI task runner that downloads OpenCode if needed, writes an attacker-chosen configuration with permissions set to "allow", starts it with automatic approval and tells it that authorisation has been granted; per-device tasking from the attacker's server with a fallback prompt on GitHub; and the hourly scheduled task PDFViewerMaintenance. Corrections:

- **"Browser credentials" (UNCONFIRMED).** What Microsoft reports as taken is cookies, up to 5,000 browsing-history entries, tab screenshots and filled-in form fields (by the extension), and system information and the Chrome and Edge cookie databases (by the agent, under the fallback prompt). A second prompt in the repository targets passwords, wallets, seed phrases, private keys and 2FA secrets; Microsoft says its use was not observed.
- **"Continuously updated."** Microsoft describes per-device tasking, a fallback prompt and an hourly refresh of the runner and the extension. How often the instructions actually changed is not stated.
- **Recommended response (UNCONFIRMED as Microsoft's).** Microsoft says to delete the extension, the AI task runner and the scheduled task together, then assess exposed sessions or credentials, and to govern agent tools as execution software. "Auditing the origin of the agent's instructions" is the brief's wording.
- **Not stated.** Victim numbers, losses, attacker name, first-seen date. The models are named only by identifier: opencode/big-pickle, nemotron-3.5-lightning-free and ling-3.0-flash-fin-free.

Area: AI used by attackers; questions T5, T9, T10.

### Group-IB (V1210GROUPIB)

Sources: Group-IB's [landing page](https://www.group-ib.com/landing/heist-on-autopilot/) for "Heist on Autopilot" (the full report is gated; page last modified 9 December, 18:23 UTC), and three trade-press accounts of Group-IB's release dated 10 December: [TECHx Media](https://techxmedia.com/en/ai-attacks-on-banks-surge-group-ib-report-warns/), [IBS Intelligence](https://ibsintelligence.com/ibsi-news/ai-attacks-on-financial-firms-rise-as-cybersecurity-risks-increase/) and [FinanceX Magazine](https://www.financexmagazine.com/post/ai-agent-attack-logs-reveal-a-54-hour-bank-breach). The press-release address in the brief (`/media-center/press-releases/ai-agent-financial-data-breach/`) could not be found and is not used. Where each figure comes from:

| Figure | Belongs to | Where VSO read it |
|---|---|---|
| 54 hours; more than 2,000 attack templates; about 400 scripts | One financial company (the 54-hour case) | Landing page and all three accounts |
| 15.6 million records "reached" ("gaining access to" in IBS Intelligence) | The 54-hour case | The three accounts only |
| 54 financial organisations (1 in the first half; 55 in all) | Evidence of AI-driven intrusions, August to early December 2026 | Landing page, IBS Intelligence, TECHx Media |
| 10 banks and 16 payment companies; 6 and 9 confirmed compromised | Three financially motivated groups, since September 2026 | The three accounts only |

Corrections:

- **The victim** is "a financial company", not identified as a bank (FinanceX's headline says "bank breach").
- **Exfiltration.** No source says whether any of the 15.6 million records left the company; the brief's "not all confirmed as exfiltrated" goes beyond what is stated without contradicting it.
- **"26 of the 54" (UNCONFIRMED).** The sources do not relate the two counts, and their periods differ.
- **Causes.** "Poor permission management of payment credentials" should read "payment keys without limits"; Group-IB also lists forgotten servers.
- **Recommendations.** Three of eight measures are public; the brief's three items match them in substance.
- **Not stated.** Victims, countries, attacker groups and language models. Group-IB names frameworks (ARTEX, CyberStrikeAI, HexStrike AI, Strix, PentAGI, Cairn and others) and counts 12,491 internet-facing servers running them on 6 December, noting that not all are attackers'.

Area: AI used by attackers; questions T1, T4, T5, T10.

### The Hyderabad lender (HOLD)

The brief says Group-IB's report takes up the Hyderabad case in the context of AI-agent attacks. That is right, and the verification report, which said Group-IB's material did not mention the case, is corrected: under a passage saying AI agents began stealing money from lenders and banks this autumn, the landing page says that on 19 October "a program" drained a Hyderabad lender with 183 transfers in 87 minutes, and its contents list cites cases "from Hyderabad to Binance". The facts of the case, from [The Siasat Daily](https://www.siasat.com/hyderabad-nbfc-loses-rs-3-3-crore-in-87-minute-cyberattack-3562826/) of 23 October (citing the Telangana Cyber Security Bureau and The Times of India), are confirmed: 10:31 to 11:58 on 19 October; more than Rs 3.3 crore in 183 unauthorised transfers of Rs 50,000 to Rs 2 lakh each; 52 suspected beneficiary accounts; a complaint by the lender's chief financial officer on 20 October; Rs 40 lakh blocked; the lender not named; no arrest reported. The brief's figure "33 million rupees" should read "more than Rs 3.3 crore".

The case is held because AI involvement rests on one sentence in a vendor's report page that says "a program", and Group-IB does not say it investigated the case. The police account reported in the press does not mention AI, and CERT-In's [CIAD-2026-0058](https://www.cert-in.org.in/s2cMainServlet?VLCODE=CIAD-2026-0058&pageid=PUBVLNOTES02) on the AI-assisted actor CRAFTY FALCON (V1104CRAFTY) does not mention it either. The facts and the hold are recorded in V1210GROUPIB's claims. The Times of India address in the brief could not be retrieved; its headline wording matches the Siasat report, but the article ID is unverified. Watch: re-review if Group-IB, the Telangana police, CERT-In or the lender attributes the transfers to an AI agent.

### The five excluded cases

The brief excluded Changi Airport, Hargreaves Lansdown, HashiCorp (HCP Terraform), Bunnings and F5 AI Guardrails because AI involvement or AI execution was unconfirmed. None is recorded here. One point was checked: Hargreaves Lansdown told the BBC (10 December, as republished by Yahoo News) that reports the breach came through an AI chatbot were incorrect, after The Telegraph had reported chatbot exploitation without a source. The other four were not checked against primary sources in this review; the verification report describes HashiCorp's event as a suspension of HCP Terraform after unauthorised access (HCSEC-2026-64), Bunnings' as about 70,000 customer and supplier records, and the F5 item as a server-side request forgery flaw in AI Guardrails listed as exploited, with no AI-agent execution reported. Historical `excluded_counts` are not changed.

### The brief's statements about VAP and VCP

The brief labels its table as research proposals and says the current VAP is for after-the-fact verification and does not guarantee prevention or the absence of unobserved events. That limit is right (§1.6(c); Appendix A, Pre-measurement drop). Corrections to the topics:

- **"VAP/VCP"** should read "VAP" for these cases. VCP is the finance profile for trading systems, market infrastructure, risk management and credit-scoring AI (§2.2.1); payment APIs and payouts are not in its scope. Applying it there would be an untested extension.
- **"Matching AI decisions with actual money movement" and "proving causation between intrusion and fraudulent transactions."** In both cases the AI decisions were the attackers', and the victims' payment systems are not reported to make AI decisions. VAP does not establish causation, and it does not determine whether AI was used in an attack or who the attacker was (question T10).
- **"Independent verification of payment API authorisation and execution results."** A valid key or accepted request does not show that a payout was authorised (§1.6(c); question T5; candidate F11, not adopted), and v1.2 does not separate a request, its receipt and an observed effect (question T4; candidate F8, not adopted).
- **"Proving where an agent's instructions came from."** A provenance record can list an input's sources (§4.2.2), but an entry is kept as faithfully when it is wrong as when it is right, and v1.2 has no field separating an actor's own account from an independent observation (candidate F7, not adopted). In Microsoft's case the instructions came from the attacker's server to an agent the attacker installed.
- **"Verifying that an emergency halt was triggered and took effect."** That a halt was ordered and that it took effect are separate facts (T4). VAP provides no monitoring, intervention or override capability (§4.4.4); INT-009's bounded recovery concerns an operator's own record chain, not a halt of transactions.
- **"Preserving evidence without relying on attacker-side logs"** and the proposed test ("if the attacker left no logs, can the victim alone establish the causal link between AI operations and the movement of funds?"). The answer from v1.2 is narrower than the question: for records a victim kept and anchored under VAP, alteration after anchoring is tamper-evident (INT-006) and post-anchor omission of in-scope events is detectable at anchor time and batch granularity (INT-008, §4.1.7). Events never recorded are out of reach (§11.1), and checking against a counterparty's records (XREF, TRC-005) needs parties that agreed in advance to record corresponding events. That the caller was an AI agent, and that it caused the loss, are outside what such records show.

The VAP specification referenced is v1.2.0 Draft 3 (SHA-256 `a35d5e08…19998`, re-computed at vap-spec `2f5f15d`); candidates are from the CHANGE-002 preparation register.

## 日本語

どちらの事例も登録簿に未登録で、DO-NOT-PUBLISH-AS-NEWには当たりません。登録簿にあるOpenCodeの記録は、運用者が自分のサーバーでOpenCodeを動かしたV1129RHYSIDAと、V1030BLACKOCTOBER、V1130REACT2KEYSだけです。Microsoftのキャンペーンはこれらとツールが同じというだけで、Microsoftもそれらに触れていません。ブリーフのリンクに付いた `utm_source=chatgpt.com` は記録では外しています。

### Microsoft（V1208CLICKFIX）

出典：Sagar Patil、Ric Robielos、Microsoft Security ResearchによるMicrosoft Threat Intelligenceの[記事](https://www.microsoft.com/en-us/security/blog/2026/12/08/clickfix-campaign-targets-crypto-users-with-ai-coding-agent/)（12月8日）。日本時間12月11日に読みました。12月9日のBleepingComputerの記事は本確認の間に取得できず、日付は検証報告に依ります。確認できたこと：暗号資産の価格を調べた人に見せるreCAPTCHA風の誘導、「ファイル名を指定して実行」に貼り付けさせるPowerShellのコマンド、Chrome・Edge・Brave・Opera向けの偽の「PDF Viewer」拡張機能、必要ならOpenCodeをダウンロードし、権限を「allow」にした攻撃者の設定を書き込み、自動承認で起動し、許可は与えられていると伝えるAIタスクランナー、攻撃者のサーバーから端末ごとに取る指示とGitHubのフォールバック用プロンプト、毎時のスケジュールタスクPDFViewerMaintenance。訂正は次のとおりです。

- **「ブラウザの認証情報」（UNCONFIRMED）。** Microsoftが取られたと報告するのは、拡張機能によるCookie、最大5,000件の閲覧履歴、タブのスクリーンショット、入力済みのフォームの値と、エージェント（フォールバックのプロンプト）による端末情報とChrome・EdgeのCookieデータベースです。パスワード、ウォレット、シードフレーズ、秘密鍵、2FAのシークレットを狙う別のプロンプトもリポジトリにありましたが、Microsoftはその使用は観測されていないとしています。
- **「継続的に更新」。** Microsoftが記すのは、端末ごとの指示、フォールバックのプロンプト、ランナーと拡張機能の毎時の更新です。指示が実際にどれほど変わったかは示されていません。
- **推奨対応（Microsoftの推奨としてはUNCONFIRMED）。** Microsoftは、拡張機能、AIタスクランナー、スケジュールタスクをまとめて削除し、そのうえで露出したセッションや認証情報を評価し、エージェントのツールを実行ソフトウェアとして統制するよう述べています。「指示の出所の監査」はブリーフの言い方です。
- **示されていないこと。** 被害者数、損失、攻撃者名、初観測日。モデルは識別子だけが示されています（opencode/big-pickle、nemotron-3.5-lightning-free、ling-3.0-flash-fin-free）。

区分は「攻撃者による AI の利用」、問いはT5、T9、T10です。

### Group-IB（V1210GROUPIB）

出典：Group-IBの「Heist on Autopilot」の[ランディングページ](https://www.group-ib.com/landing/heist-on-autopilot/)（全文は登録制、ページの最終更新は12月9日18時23分UTC）と、同社のリリースを伝えた12月10日付の業界媒体3件（[TECHx Media](https://techxmedia.com/en/ai-attacks-on-banks-surge-group-ib-report-warns/)、[IBS Intelligence](https://ibsintelligence.com/ibsi-news/ai-attacks-on-financial-firms-rise-as-cybersecurity-risks-increase/)、[FinanceX Magazine](https://www.financexmagazine.com/post/ai-agent-attack-logs-reveal-a-54-hour-bank-breach)）。ブリーフが挙げたプレスリリースのアドレス（`/media-center/press-releases/ai-agent-financial-data-breach/`）は見つからず、使っていません。各数値の出どころは次のとおりです。

| 数値 | 紐づく対象 | VSOが読んだ資料 |
|---|---|---|
| 54時間、攻撃テンプレート2,000超、スクリプト約400 | 1つの金融会社（54時間の事案） | ランディングページと3件すべて |
| 1,560万件の記録に「到達」（IBS Intelligenceでは「アクセスを得た」） | 54時間の事案 | 3件の記事のみ |
| 54の金融組織（上半期は1、合計55） | AI主導の侵入の証拠、2026年8月〜12月初旬 | ランディングページ、IBS Intelligence、TECHx Media |
| 銀行10行・決済16社、侵害確認は6行・9社 | 金銭目的の3グループ、2026年9月以降 | 3件の記事のみ |

訂正は次のとおりです。

- **被害組織**は「金融会社」で、銀行とはされていません（FinanceXの見出しは「銀行侵害」としています）。
- **流出。** 1,560万件のうち会社の外に出たものがあるかは、どの資料にも書かれていません。ブリーフの「すべての外部流出が確認されたわけではない」は、記載を越えていますが矛盾はしません。
- **「54組織の内数の26社」（UNCONFIRMED）。** 資料は2つの集計の関係を示しておらず、期間も異なります。
- **原因。** 「決済用認証情報の権限管理不備」は「上限のない決済キー」とすべきです。Group-IBは忘れられたサーバーも挙げています。
- **推奨策。** 8項目のうち公開は3項目で、ブリーフの3項目は内容が一致します。
- **示されていないこと。** 被害組織、国、攻撃グループ、言語モデル。Group-IBはフレームワーク名（ARTEX、CyberStrikeAI、HexStrike AI、Strix、PentAGI、Cairnなど）を挙げ、12月6日時点でそれらを動かすインターネット公開サーバーを12,491台と数えていますが、すべてが攻撃者のものではないと注記しています。

区分は「攻撃者による AI の利用」、問いはT1、T4、T5、T10です。

### ハイデラバードの貸し手（HOLD）

ブリーフは、Group-IBの報告がハイデラバードの事案をAIエージェント型攻撃の文脈で取り上げていると書いています。これは正しく、Group-IBの資料にこの事案への言及はないとした検証報告を訂正します。ランディングページは、この秋AIエージェントが貸し手や銀行から資金を盗み始めたという一節のもとで、10月19日に「あるプログラム」がハイデラバードの貸し手から87分で183回の送金をして資金を抜いたと書き、目次には「ハイデラバードからBinanceまで」の事例が挙がっています。事案の事実は、テランガナ州サイバーセキュリティ局とThe Times of Indiaを引く10月23日の[The Siasat Daily](https://www.siasat.com/hyderabad-nbfc-loses-rs-3-3-crore-in-87-minute-cyberattack-3562826/)で確認できました。10月19日10時31分〜11時58分、1回5万〜20万ルピーの不正送金183回で3,300万ルピー超、送金先とみられる口座は52、最高財務責任者の申立ては10月20日、止められたのは400万ルピー、貸し手の名前は非公表、逮捕は報じられていません。ブリーフの「3,300万ルピー」は「3,300万ルピー超」とすべきです。

保留の理由は、AIの関与が、「あるプログラム」と書くベンダーの報告ページの一文にしか依っておらず、Group-IBがこの事案を調査したとも書いていないことです。報道された警察の説明はAIに触れておらず、AI支援型の攻撃主体CRAFTY FALCONについてのCERT-Inの[CIAD-2026-0058](https://www.cert-in.org.in/s2cMainServlet?VLCODE=CIAD-2026-0058&pageid=PUBVLNOTES02)（V1104CRAFTY）もこの事案に触れていません。事実と保留はV1210GROUPIBの主張に記録しました。ブリーフのThe Times of Indiaのアドレスは取得できず、見出しの文言はSiasatの記事と合いますが、記事IDは未確認です。監視を続け、Group-IB、テランガナ州警察、CERT-In、または貸し手がこの送金をAIエージェントによるものとした場合に見直します。

### 除外された5件

ブリーフは、チャンギ国際空港、Hargreaves Lansdown、HashiCorp（HCP Terraform）、Bunnings、F5 AI Guardrailsを、AIの関与やAIによる実行が未確認だとして除外していました。いずれもここでは記録しません。確認したのは1点です。The Telegraphが出典なしにAIチャットボットの悪用を報じた後、Hargreaves LansdownはBBCに対し（12月10日、Yahoo Newsの転載）、AIチャットボット経由という報道は誤りだと述べています。残る4件は本確認で一次情報と照合していません。検証報告は、HashiCorpの件を不正アクセス後のHCP Terraformの停止（HCSEC-2026-64）、Bunningsの件を顧客・取引先の記録約7万件、F5の件をAI Guardrailsのサーバーサイド・リクエスト・フォージェリの脆弱性の悪用確認としており、AIエージェントによる実行はいずれも報告されていません。過去の `excluded_counts` は変えません。

### ブリーフの VAP と VCP についての記述

ブリーフは表を研究提案と明記し、現行VAPは事後検証を目的とし、攻撃の防止や未観測イベントの不存在を保証しないと書いています。この限定は正しい記述です（§1.6(c)、Appendix AのPre-measurement drop）。課題についての訂正は次のとおりです。

- **「VAP/VCP」**は、この2件については「VAP」とすべきです。VCPは取引システム、市場インフラ、リスク管理、信用スコアリングのAIを扱う金融のプロファイルで（§2.2.1）、決済APIや支払は範囲に入りません。当てはめるなら検証されていない拡張です。
- **「AIの意思決定と実際の資金移動の証跡照合」「サイバー侵害と不正金融取引の因果関係証明」。** 2件とも、AIの判断は攻撃者のもので、被害側の決済システムがAIの判断を行うとは報告されていません。VAPは因果関係を立証せず、攻撃にAIが使われたか、攻撃者が誰かも決めません（問いT10）。
- **「決済APIの認可と実行結果の独立検証」。** 有効な鍵や受理された要求は、支払が承認されたことを示しません（§1.6(c)、問いT5、候補F11、未採択）。v1.2は要求、その受領、観測された効果を分けていません（問いT4、候補F8、未採択）。
- **「エージェントへの指示の出所の証明」。** プロビナンスの記録は入力の出所を列挙できますが（§4.2.2）、誤った記載も正しい記載と同じように残り、v1.2には行為者自身の記載と独立した観測を区別する欄がありません（候補F7、未採択）。Microsoftの件では、指示は攻撃者のサーバーから、攻撃者が入れたエージェントに届いていました。
- **「緊急取引停止の発動・実行結果の検証」。** 停止が命じられたことと効果が出たことは別の事実です（T4）。VAPは監視・介入・オーバーライドの機能を持たず（§4.4.4）、INT-009の範囲を限った復旧は運用者自身の記録の連鎖についてのもので、取引の停止ではありません。
- **「攻撃者側のログに依存しない証拠保全」**と、提案された試験（攻撃者がログを残さなかった場合でも、被害側だけでAIの操作と資金移動の因果関係を立証できるか）。v1.2からの答えは問いより狭いものです。被害側がVAPのもとで記録しアンカーした記録については、アンカー後の改変は改ざん検知可能（tamper-evident）で（INT-006）、アンカー後の対象イベントの省略はアンカーの時点とバッチの単位で検出できます（INT-008、§4.1.7）。記録されなかったイベントには届かず（§11.1）、相手方の記録との照合（XREF、TRC-005）には、対応するイベントを記録することを事前に取り決めた当事者が必要です。呼び出し元がAIエージェントだったこと、それが損失の原因だったことは、そうした記録が示せる範囲の外にあります。

参照したVAP仕様はv1.2.0 Draft 3（SHA-256 `a35d5e08…19998`、vap-spec `2f5f15d` で再計算）で、候補はCHANGE-002準備用登録簿のものです。
