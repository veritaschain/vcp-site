# DoorDash's AI-tool intrusion, Apiiro's MIOU report and the Woolworths database breach — source review

- Review date / 確認日: **2026-12-05 (Asia/Tokyo)**
- Scope / 対象: **A 4 December 2026 monitoring brief that reported DoorDash's disclosure of an intrusion using automated AI tools, Apiiro's report on malicious MCP servers (MIOU), and the Woolworths customer-database breach, together with a verification report on that brief**
- Record decision / 登録判断: **new record V1203DOORDASH** (PUBLISH WITH CORRECTIONS); **new record V1126MIOU** (PUBLISH WITH CORRECTIONS); **not recorded** for Woolworths

Disclosure: this review was prepared with Claude, a model made by Anthropic. Claude is one of the three coding agents Apiiro names as clients that start the MIOU servers; Apiiro describes no flaw in any of them, and the record treats the three alike.

## English

### DoorDash (V1203DOORDASH)

The primary sources are DoorDash's Help Center notices for consumers and for Dashers (engagement number B177701). The incident is not a re-dating of DoorDash's October 2025 incident: that one was attributed to a social-engineering scam targeting an employee and has its own notice and reference number. What the brief got wrong or overstated:

- "Officially confirmed" is stronger than DoorDash's words. The notice says its investigation *indicates* that unauthorised actors used automated AI tools. No tool, model or vulnerability is named, and DoorDash does not say how it established the use of AI.
- "Attack period 22 October to 25 November" is the period in DoorDash's notification, as reported by BleepingComputer, during which the actors probed DoorDash's systems for vulnerabilities. DoorDash has not said when access began or how long it lasted; SecurityWeek describes the same window as the period of access. The dates are not in the Help Center notice.
- The Dasher data is the number of deliveries made or assigned, the date of first delivery and certain referral bonus amounts, for a relatively small subset of Dashers, and the notice says this "may have been" accessed.
- The four countries come from Bloomberg and SecurityWeek, citing DoorDash; the notice names none. Deliveroo and Wolt not being affected comes from SecurityWeek.
- No Form 8-K on the incident was listed on SEC EDGAR on 5 December. VSO did not check state attorneys general or the privacy regulators of Australia, New Zealand or Canada.

All four article addresses in the brief resolve to the cited articles. The Bloomberg Law address carries the same Bloomberg News story as bloomberg.com; the Wall Street Journal article is paywalled and its text was not read.

### Apiiro's MIOU report (V1126MIOU)

Apiiro's report ("Your Coding Agent Started the MCP Server. The Server Started a Stealer.", Shmulik Cohen, 26 November 2026, updated 29 November) and its detection repository apiiro/miou-detection are the primary sources; The Hacker News reported the findings on 3 December. The verification report VSO received had flagged the brief's Apiiro address as a possible fabrication because a plain fetch returned no article text. That flag is withdrawn: Apiiro's own repository links to the same address, and the page renders the article in a browser. What the brief got wrong or overstated:

- "36 live repositories" was the count when Apiiro reported them to GitHub on 17 and 18 November. By 26 November GitHub had removed 17 and 19 were still up; two new Aster server repositories appeared on 28 November. Only two of the 36 are MCP servers.
- "About $50,000" is about $49,900 at 16 November prices received since February by 23 addresses hardcoded in the clipboard hijacker, excluding transfers Apiiro attributed to the operators. It is a traced inflow, not a loss figure, and no victim count was published.
- "Right after an AI coding agent started them" and "before the first tool call" are Apiiro's results in one Windows test, using a minimal MCP client of its own that starts the server the way Claude Desktop does. Apiiro did not report runs under Claude Desktop, Cursor or Cline themselves. The server runs because the user clones it and configures the agent to start it.

The brief left MIOU out of its incident count. VSO records it, as it has recorded other malicious distributions aimed at AI developer tools (for example V1117AGENTFRAMEWORK), because the primary source describes a live operation with traced payments.

### Woolworths (not recorded)

Woolworths Group disclosed on 4 December that cyber criminals had gained access to a customer database holding about 14 million Australian member and customer records; the number of people affected was still being assessed ([ABC News, 4 December](https://www.abc.net.au/news/2026-12-04/woolworths-database-hacked-cyber-criminals/107463078)). No source states that AI was involved, so it is not recorded as an AI incident. The 14 million figure is the size of the database, not a count of people affected. To be reassessed if AI involvement is stated.

### The brief's statements about VAP and VCP

- "The completeness guarantee of VAP v1.2 Draft 3 is limited to anchored records" has the right limit and the wrong word. §1.6(c) says conformance does not warrant the AI decisions and speaks only of the integrity, completeness at anchor granularity and attributability of records. Events never included in an anchored batch, or never measured, are outside its reach (§11.1; Appendix A).
- "VCP's direct application is unverified" should read: VCP is the finance profile and does not apply.
- The brief's table of research priorities is its own. None of the items is an adopted change; the related candidates in the CHANGE-002 preparation register (F7, F12) are not adopted.
- Test cases for MCP server start, initialisation and shutdown could check how a deployment declares what it does not observe. They could not detect events outside its logging points. DAP v0.1.0 Draft 4 §16.2 (informative) maps MCP `tools/call` to `ACTION_PROPOSED`/`ACTION_EXECUTED` and maps nothing to a server's start.

Historical `excluded_counts` are not changed.

## 日本語

### DoorDash（V1203DOORDASH）

一次資料は、DoorDashのヘルプセンターの利用者向けとDasher向けの告知（問い合わせ番号B177701）です。2025年10月の事案の日付を移し替えたものではありません。2025年の事案は従業員を狙ったソーシャルエンジニアリング詐欺によるもので、告知も問い合わせ番号も別です。ブリーフの誤りや言い過ぎは次のとおりです。

- 「公式確認」はDoorDashの言葉より強い表現です。告知は、権限のない者が自動化されたAIツールを使ったことが調査で「示されている（indicates）」としています。ツール、モデル、脆弱性の名前はなく、AIの使用をどう判断したかも述べていません。
- 「攻撃期間 10月22日〜11月25日」は、BleepingComputerが報じたDoorDashの通知で、攻撃者がシステムの脆弱性を探っていた期間です。アクセスの開始時期と期間は公表されていません。SecurityWeekは同じ期間をアクセスの期間と書いています。ヘルプセンターの告知には日付がありません。
- Dasherの情報は、比較的少数のDasherについての、実施または割り当てられた配達件数、初回配達日、一部の紹介報酬額で、告知はアクセスされた「可能性がある」としています。
- 4か国はBloombergとSecurityWeekがDoorDashの説明として報じたもので、告知自体は国名を挙げていません。DeliverooとWoltが影響を受けていないのはSecurityWeekの報道です。
- 12月5日時点で、SEC EDGARに本件のForm 8-Kはありませんでした。州司法長官や豪州、NZ、カナダの個人情報保護当局の記録は確認していません。

ブリーフの記事URL4本は、いずれも該当の記事につながります。Bloomberg LawのURLは、bloomberg.comと同じBloomberg Newsの記事です。Wall Street Journalの記事は有料で、本文は読んでいません。

### ApiiroのMIOU報告（V1126MIOU）

一次資料は、Apiiroの報告（「Your Coding Agent Started the MCP Server. The Server Started a Stealer.」、Shmulik Cohen、2026年11月26日、11月29日更新）と検知ルールのリポジトリ apiiro/miou-detection です。The Hacker Newsが12月3日に報じました。VSOが受け取った検証報告は、単純な取得で本文が返らなかったことから、ブリーフのApiiroのURLを捏造の疑いとしていました。この指摘は撤回します。Apiiro自身のリポジトリが同じURLにリンクしており、ブラウザでは記事が表示されます。ブリーフの誤りや言い過ぎは次のとおりです。

- 「稼働中のリポジトリ36件」は、Apiiroが11月17日と18日にGitHubへ報告した時点の件数です。11月26日までに17件が削除され、19件が残っていました。11月28日には新たにAsterサーバーのリポジトリが2件現れています。36件のうちMCPサーバーは2件です。
- 「約5万ドル」は、クリップボード乗っ取りに埋め込まれた23のアドレスが2月以降に受け取った額で、運用者間の送金とみられるものを除き、11月16日時点の価格で約4万9,900ドルです。追跡した入金であって損失額ではなく、被害者数は公表されていません。
- 「AIコーディングエージェントによる起動直後」「最初のツール呼び出しより前」は、Claude Desktopと同じ方法でサーバーを起動する自作の最小限のMCPクライアントを使った、ApiiroのWindowsでの1回の試験の結果です。Claude Desktop、Cursor、Cline自体での実行は報告されていません。サーバーが動くのは、利用者がクローンしてエージェントに起動させる設定をしたからです。

ブリーフはMIOUを事件の集計から外していました。VSOは、一次資料が送金の追跡を伴う稼働中の活動を記述しているため、AI開発ツールを狙ったほかの悪意ある配布（たとえばV1117AGENTFRAMEWORK）と同じく記録します。

### Woolworths（登録しない）

Woolworths Groupは12月4日、サイバー犯罪者が約1,400万件の豪州の会員・顧客の記録を持つ顧客データベースにアクセスしたと公表しました。影響を受けた人数は調査中です（[ABC News、12月4日](https://www.abc.net.au/news/2026-12-04/woolworths-database-hacked-cyber-criminals/107463078)）。AIの関与を述べた資料はなく、AIの事件としては登録しません。1,400万件はデータベースの規模で、影響を受けた人数ではありません。AIの関与が述べられた場合は再評価します。

### ブリーフのVAPとVCPについての記述

- 「現行VAP v1.2 Draft 3の完全性保証はアンカー済みの記録範囲に限定される」は、限定は正しく、言葉が違います。§1.6(c)によれば、適合はAIの判断の正しさ、公正さ、安全性を意味せず、対象は記録の完全性（integrity）、アンカー粒度での網羅性、帰属可能性に限られます。アンカー済みバッチに一度も入らなかったイベントや、計測されなかったイベントは届く範囲の外です（§11.1、Appendix A）。
- 「VCPの今回の事例への直接適用は未検証」は、「VCPは金融のプロファイルで、本件には当てはまらない」とすべきです。
- ブリーフの研究課題の優先度表はブリーフ自身の評価です。採択された変更はなく、関係するCHANGE-002準備用登録簿の候補（F7、F12）も未採択です。
- MCPサーバーの起動・初期化・終了の試験ケースで確かめられるのは、配備が観測していないものをどう宣言するかで、記録点の外のイベントを検出することではありません。DAP v0.1.0 Draft 4の§16.2（参考）は、MCPの`tools/call`を`ACTION_PROPOSED`/`ACTION_EXECUTED`に対応づけ、サーバーの起動には何も対応づけていません。

過去の`excluded_counts`は変更しません。
