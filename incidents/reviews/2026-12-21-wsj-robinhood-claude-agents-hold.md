# The Wall Street Journal's experiment with Claude agents trading on Robinhood — source review

- Review date / 確認日: **2026-12-21 (Asia/Tokyo), third review of the day / 同日3回目の確認**
- Scope / 対象: **A 21 December 2026 monitoring brief on a Wall Street Journal reporter's experiment in which Claude agents traded $1,000 in a Robinhood account and lost about a third of it, together with a verification report on that brief**
- Record decision / 登録判断: **no new record.** **HOLD** (registration undecided). V1027USBANKS and V1118MUSE are unchanged.

Disclosure: this review was prepared with Claude, a model made by Anthropic, and the agents in the experiment were Claude agents. The finding below that no source reports an agent acting outside what it was allowed is one that favours Anthropic. The sources are linked so that the reading can be checked, and no second reviewer has checked it. VSO develops VAP and VCP; the brief proposed VAP as a remedy, and the case falls in VCP's subject area.

## English

No record of this experiment, of the reporter or of Robinhood's agentic trading is in the register at vcp-site `124657a` (134 records, after the day's two earlier reviews). Two records are near it and are not changed: V1027USBANKS, on US banks that restricted third-party AI agents logging in with customers' credentials and told customers that responsibility stays with them, and V1118MUSE, on unintended actions by Meta's Muse agent. Robinhood announced a connector for Muse on 17 December. That is a product announcement and adds no fact about the conduct recorded in V1118MUSE.

### What was read

Read on 21 December, as stored extractions of the pages and not in a browser: the Journal's video and its transcript as carried by Yahoo Finance (19 December, 16:00 PST); the opening paragraphs of the Journal's article as republished by Techstreet Now from the Hindustan Times; the Journal's post on X announcing the article, as shown in a search result; Crypto Briefing's summary of the article (20 December, secondary); Robinhood's support pages "Onboarding an external agent" and "Trading with your agent"; Robinhood's release of 17 December; Robinhood's third-quarter results as filed with the SEC (27 October); and 17 CFR 240.17a-3 and 240.15l-1.

**Not read: the Journal's article itself.** wsj.com refused retrieval, and the republished copy stops after about three paragraphs. Every statement below that rests on the article alone is marked as secondary.

### What the sources show

- The Journal announced the article on X on 19 December under the headline "I Let AI Agents Manage My Portfolio. Here's How They Did." The reporter is Gunjan Banerji. The video, dated the same day, is titled "I Gave $1,000 to AI Agents and Let Them Invest It: Here's How It Went."
- In the video the reporter says that she gave $1,000 to a team of agents, connected Robinhood to Claude, allowed the agents to trade options and lost more than 30% of the money. Options were a small part of the trades and about 90% of the losses, mainly because of the premiums paid up front. By arrangement with her editors, losses came out of the newsroom's budget and any gains were to go to charity. The republished opening says the Journal bars its reporters from actively trading stocks or options.
- The video describes four strategies and does not name the agents: an index-fund agent that rebalanced and bought dips, one that bought an equal-weighted fund, a short-term options agent and a technology agent styled as a hedge fund manager.
- Crypto Briefing's summary of the article (secondary) gives a result for each: the index agent up about 0.3%, the contrarian agent down 25%, the AI-focused agent down 32% and the "YOLO" agent down 36%, with options about a fifth of activity and 87 to 90% of dollar losses. It also says that the reporter urged the agents toward more risk, that Claude warned early about the risks of trading autonomously and suggested backtesting or paper trading first, that the setup needed standing permissions so that the agents could rebalance on their own, and that the agents produced frequent alerts that needed a person.
- No source read says that an agent placed an order outside what the reporter had allowed, ignored an approval setting or reported a trade wrongly. No comment from Robinhood or Anthropic on the experiment was found.

**Not established:** the dates on which trading began and ended (the article's subheading speaks of weeks; the video places the setup around the middle of the year), the final balance, the Claude model and version, the client used (Robinhood documents Claude Code and Claude Desktop), the instructions given to the agents, and the approval setting in force.

### Robinhood's own description of the feature

- An external agent connects through the Robinhood Trading MCP to a dedicated, separately funded, self-directed account. It can place orders only in that account, and it can read the customer's other Robinhood accounts, including positions, balances and order history. Claude Code and Claude Desktop are among the documented clients.
- A setting called "Trade approvals" decides whether the customer must place each proposed trade. Robinhood's page gives the default as on for its built-in agents and **off for external (MCP) agents**, and says that some trades may still need approval when it is off.
- Agents can place long equity, options and crypto orders. Orders appear in the account's Activity section and in the customer's history. The pages read do not mention a marker that distinguishes agent-placed orders, or a log of the agent's tool calls that the customer can obtain.
- The customer is told that they are responsible for the trades the agent places and assume all risk for them. The release of 17 December adds that Robinhood "does not control, supervise, monitor, recommend, or audit" third-party agents.
- Figures: about 200,000 customers had opened agentic trading accounts, with more than $1.6 billion of notional trading volume to date (third-quarter results, 27 October); more than 250,000 customers since the launch in May, and more than 100 million tool calls a day (release of 17 December).

### Why it is not recorded

What is reported is that agents traded within what the account holder allowed, in strategies she chose and made riskier, and lost money in the market. The loss fell on the party that had agreed to bear it. VSO found no report of an order that differed from what was authorised, of a false report by an agent, of a wrong or missing entry in a record, of harm to a third party, or of action by an authority.

The register has no written rule for this case, so this is a judgement about scope: VSO does not treat a loss from a risk that the account holder chose as an incident. The case differs from CoffeeBench and ClinicianBench, which are on HOLD as research results. Here the money, the account and the orders were real. What is missing is anything reported as going wrong in the agents' conduct or in a record.

The verdict changes if the article, the reporter, Robinhood or Anthropic states that an agent traded outside its instructions or permissions, ignored the approval setting or misreported a trade; if Robinhood or Anthropic discloses a defect that makes the record of agent orders or tool calls wrong or incomplete (the scope rule of 16 December); if a regulator acts on Robinhood's agentic trading, or a customer brings a complaint, an arbitration or a lawsuit (any claim in which would be an untested allegation); or if the maintainer decides that losses from user-chosen risk in agent trading are within scope.

### Corrections to the brief

- **Headline.** The address the brief cites belongs to "I Let AI Agents Manage My Portfolio. Here's How They Did." The headline the brief gives, about losing a third, is described by the verification report as another version of the same article's headline shown on third-party pages. VSO did not see it on a Journal page. The address is real.
- **"About 30%" and "about a third".** The video says more than 30%. "A third" comes from the other headline and from summaries.
- **"Options were about 20% of trades and 87 to 90% of losses".** The video says about 90% of losses. The 20% and the 87% come from summaries of the article (secondary).
- **"Standing authority to rebalance and execute" (CONFIRMED, secondary).** From Crypto Briefing's summary. Robinhood's default for external agents is consistent with it. The setting actually used is not established.
- **"The basis for decisions, the inputs and the limits of authority are a black box" (UNCONFIRMED).** No source says so.
- **"Only alterable logs exist" (UNCONFIRMED).** No source discusses whether any log can be altered. Robinhood shows agent orders in the account's activity and history, and as a broker-dealer it must make a memorandum of each order (17 CFR 240.17a-3(a)(6)).
- **"Verification after the fact is difficult" (CONTRADICTED).** The reporter reconstructed the result of each agent and the share of losses that came from options, and published them.
- **"Robinhood does not supervise or audit the agents" (CONFIRMED).** It is Robinhood's own statement of 17 December.
- **"It shifts all responsibility to users, so accountability is lacking".** The first half is confirmed as Robinhood's terms for agent trades. The second half is the brief's assessment. Robinhood's disclaimer does not remove its recordkeeping duties as a broker-dealer.
- **"More than 200,000 accounts and more than $100 million in trades" (CONTRADICTED).** Robinhood's figures are about 200,000 customers and more than $1.6 billion of notional volume (27 October), then more than 250,000 customers and more than 100 million tool calls a day (17 December). The brief's "100 million" matches the number of tool calls, not an amount in dollars.
- **MiFID II.** Not applied. The account is a US self-directed brokerage account, and no offer of the feature to clients in the EU is shown.
- **"Raises litigation risk" (UNCONFIRMED).** No complaint, arbitration, lawsuit or regulatory inquiry about Robinhood's agentic trading was found.
- **The brief's Robinhood page.** The address resolves to a page titled "Onboarding an external agent", not "Agentic Trading overview".

### United States rules (the only jurisdiction applied)

- **Order records.** 17 CFR 240.17a-3(a)(6) requires a broker-dealer to make a memorandum of each brokerage order, showing its terms, the account, and the times of receipt and entry, and identifying any other person who entered or accepted the order on the customer's behalf. Where the customer entered the order on an electronic system, a notation of that entry is enough. The text does not mention an order entered by a customer's software agent, and the sources read do not say how such orders are noted.
- **Regulation Best Interest** (17 CFR 240.15l-1) applies when a broker-dealer makes a recommendation to a retail customer. Robinhood says that agent output is not its recommendation. VSO found no statement by the SEC or FINRA on that position, and none on this experiment.
- Finder (27 August, as republished by WSB-TV; secondary) reports a letter of 23 June 2026 from members of the House Financial Services Committee asking the SEC who is accountable when an agent places a trade. VSO did not read the letter and found no reply from the SEC.
- FINRA's 2027 oversight report (7 December) lists a section on artificial intelligence. VSO read only the contents page and makes no statement about what the section says.

### The brief's statements about VAP

- **"A solution".** VAP is not a remedy for a trading loss. It concerns records, and nothing reported in this case turns on a record being missing, altered or disputed.
- **"An unalterable audit trail".** Anchored records are tamper-evident (INT-006), not unalterable.
- **"The whole chain: model version, input data, reasoning process, permission settings and execution".** The v1.2 data model has fields for the actor's identifier and version, the input sources and their hash, the context, the action and the outcome (§4.2.2), and a delegation chain with a scope and a validity period (§4.4.3). "The whole chain" overstates what can be checked. Completeness is verifiable only for anchored batches, at batch granularity, and concerns omission after anchoring (INT-008 and its scope note). An event that was never recorded is not revealed by it.
- **"Reasoning process".** v1.2 has an explainability field whose methods are SHAP, LIME, GRADCAM, RULE_TRACE and NONE (§4.2.2). None of them names a language model's own account of its reasoning. A recorded explanation is a record of what the system output; it is not evidence of what happened inside the model.
- **"Independent third parties can reconstruct and verify the decision".** A third party can check that recorded events were not altered, their order, and the key under which they were signed. Whether a decision was a good one is outside VAP (§1.6(c)).
- **"The cause of the loss and the responsibility for it can be established".** VAP does not determine causes or liability; authorities and courts evaluate the evidence (§1.6). Here the cause was stated without it: the reporter traces about 90% of the loss to the options trading that she allowed.
- **"Without verifiable provenance, losses and the gap in responsibility will keep growing".** Removed. The loss came from market risk, and a record does not reduce it.
- **Which specification.** This is the first item in these reviews that falls in VCP's subject area. VCP v1.2 §1.2 lists algorithmic and AI-driven trading platforms and retail trading systems (MT4/MT5). Its retail tier is written for MT4/MT5 integration and is stated not to be intended for regulatory-grade trading systems (§2.2.3). The specification does not mention a language-model agent that reaches a broker through an MCP endpoint, and VSO does not claim that it covers one. DAP, the capability for delegated agent access, is an unreleased working draft whose names are provisional. VAP §1.3 limits the framework's target to domains where failure can cause serious and irreversible harm, and a $1,000 account opened for an experiment is far from that description.
- **Who would need to implement it.** The records of this experiment sit with three parties: Robinhood (orders and executions), the customer's Claude client (instructions and tool calls) and Anthropic. None of them implements VAP or VCP. VAP has no external implementation, and no Evidence Pack has been accepted in any proceeding.

**What VAP would not have done.** It would not have prevented or reduced the loss, stopped an order or enforced an approval setting; it has no monitoring or intervention capability (§4.4.4). It would not have judged whether options were suitable for the account. It would not have shown that the agents' decisions were sound. It would not have recovered instructions or tool calls that were never recorded.

The VAP specification referenced is v1.2.0 Draft 3 (SHA-256 `a35d5e08…19998`, re-computed at vap-spec `4bda8a1`). VCP v1.2 was read at vcp-spec `5b4a307`. The v1.3 working drafts were not used.

### Where this review departs from the verification report

- The report left the approval default for Claude unconfirmed. Robinhood's page states the default for external agents.
- The report could not retrieve the register's files and used the public pages and summaries of pull requests. VSO read `incidents.json`, `vap-map.json` and the scope rule in the repository.
- The report had not read the VCP specification. VSO read §1.1, §1.2 and §2.2.3.
- The report says, on secondary sources, that the feature is limited to US residents. The two support pages read do not state a residency requirement. VSO says only that no offer in the EU is shown.
- The report describes what FINRA's oversight reports say about AI agents. VSO did not read those sections and does not carry the description over.
- The report's draft entry and its suggested area and question labels are not adopted while the item is on HOLD.

### Not recorded

The item is not recorded (HOLD, registration undecided). Historical `excluded_counts` are not changed.

### Sources

- The Wall Street Journal, article (not retrieved): https://www.wsj.com/articles/i-let-ai-agents-manage-my-portfolio-heres-how-they-did-8429b1dd
- The Wall Street Journal on X: https://x.com/WSJ/status/2134439383864340959
- The Wall Street Journal, video, via Yahoo Finance: https://finance.yahoo.com/video/gave-1-000-ai-agents-000000389.html
- Opening of the article as republished: https://thetechstreetnow.com/i-let-ai-agents-manage-my-portfolio-heres-how-they-did/
- Crypto Briefing (secondary): https://cryptobriefing.com/wsj-claude-ai-agents-stock-trading-loss/
- Robinhood, "Onboarding an external agent" (the brief's address, https://robinhood.com/us/en/support/articles/agentic-trading-overview/ , resolves to it): https://robinhood.com/us/en/support/articles/onboarding-an-external-agent/
- Robinhood, "Trading with your agent": https://robinhood.com/us/en/support/articles/trading-with-your-agent/
- Robinhood, release of 17 December 2026: https://robinhood.com/newsroom/robinhood-muse-chatgpt-grokbot/
- Robinhood, third-quarter 2026 results (SEC): https://www.sec.gov/Archives/edgar/data/0001783879/000178387926000170/q32026robinhoodamendedex991.htm
- 17 CFR 240.17a-3: https://www.ecfr.gov/current/title-17/section-240.17a-3
- 17 CFR 240.15l-1 (the eCFR page did not load; read at Cornell LII): https://www.ecfr.gov/current/title-17/section-240.15l-1 , https://www.law.cornell.edu/cfr/text/17/240.15l-1
- Finder, as republished by WSB-TV (secondary): https://www.wsbtv.com/news/what-happens-your/76DGXPURQUZDZBNRZTVFNDBVFE/
- FINRA, 2027 Annual Regulatory Oversight Report (contents page only): https://www.finra.org/rules-guidance/guidance/reports/2027-finra-annual-regulatory-oversight-report
- VAP v1.2.0 Draft 3: https://github.com/veritaschain/vap-spec/blob/main/spec/v1.2/VAP_Framework_Specification.md
- VCP v1.2: https://github.com/veritaschain/vcp-spec/blob/main/VCP-Specification-v1_2_en.md

## 日本語

開示：この確認メモは、AnthropicのモデルであるClaudeを使って作成しました。実験で使われたエージェントもClaudeのエージェントです。「エージェントが許された範囲を超えたという報告は、読んだ資料のどれにもない」という下記の確認は、Anthropicに有利な内容です。読み取りを確かめられるように出典のリンクを付けています。第三者によるレビューは受けていません。VSOはVAPとVCPを開発しています。ブリーフはVAPを解決策として提案しており、この事例はVCPの対象領域に入ります。

登録簿（vcp-site `124657a`、134件。同じ日の先の2回の確認の後）に、この実験、記者、Robinhoodのエージェント取引についての記録はありません。近い記録は2件で、どちらも変更しません。V1027USBANKSは、顧客の資格情報でログインする第三者のAIエージェントを米国の銀行が制限し、責任は顧客に残ると顧客に伝えた件です。V1118MUSEは、MetaのエージェントMuseの意図しない動作の件です。Robinhoodは12月17日にMuse向けのコネクタを発表しました。これは製品の発表で、V1118MUSEに記録した動作についての新しい事実ではありません。

### 読んだ資料

12月21日に読んだ資料は次のとおりです。いずれもページから抽出して保存された本文で、ブラウザで直接読んだものではありません。Yahoo Financeに掲載されたWSJの動画とその書き起こし（12月19日16:00 PST）。Techstreet NowがHindustan Timesから転載したWSJの記事の冒頭。記事を告知するWSJのXへの投稿（検索結果での表示）。Crypto Briefingによる記事の要約（12月20日、二次）。Robinhoodのサポートページ「Onboarding an external agent」と「Trading with your agent」。Robinhoodの12月17日の発表。SECに提出されたRobinhoodの第3四半期決算（10月27日）。17 CFR 240.17a-3と240.15l-1。

**読めていないもの：WSJの記事の本文。** wsj.comは取得を拒否し、転載は3段落ほどで切れています。以下のうち記事だけに基づく記載は、二次情報と明記しています。

### 資料から分かること

- WSJは12月19日にXで記事を告知しました。見出しは「I Let AI Agents Manage My Portfolio. Here's How They Did.」、記者はGunjan Banerji氏です。同じ日付の動画の題は「I Gave $1,000 to AI Agents and Let Them Invest It: Here's How It Went」です。
- 動画で記者は、エージェントのチームに1,000ドルを任せ、RobinhoodをClaudeにつなぎ、エージェントにオプション取引を許可し、30%を超える損失が出たと述べています。オプションは取引のうち小さな部分でしたが、損失の約90%を占めました。主な理由は、最初に支払うプレミアムです。編集部との取り決めで、損失は編集部の予算から出し、利益が出た場合は寄付することになっていました。転載された記事の冒頭によれば、WSJは記者が株式やオプションを活発に売買することを禁じています。
- 動画は4つの戦略を説明しており、エージェントの名前は挙げていません。リバランスと押し目買いをするインデックスファンド型、均等加重のファンドを買ったもの、短期のオプション型、テクノロジー株を扱うヘッジファンドマネージャー風のものです。
- Crypto Briefingによる記事の要約（二次）は、エージェントごとの結果を挙げています。インデックス型は約0.3%の利益、コントラリアン型は25%の損失、AI特化型は32%の損失、「YOLO」型は36%の損失で、オプションは取引の約5分の1、金額での損失の87〜90%です。同じ要約によれば、記者はエージェントにより大きなリスクを取るよう促し、Claudeは早い段階で自律的な取引のリスクを警告して、先にバックテストかペーパートレードをするよう勧めました。エージェントが自分でリバランスできるようにするには常時の権限が必要で、エージェントは人の対応が必要な通知を頻繁に出しました。
- エージェントが記者の許可した範囲の外で注文した、承認の設定を無視した、取引を誤って報告した、と述べる資料は、読んだ中にはありません。この実験についてのRobinhoodとAnthropicのコメントは見つかりませんでした。

**確認できていないこと：** 取引の開始日と終了日（記事の副題は数週間としており、動画は設定を年の中頃としています）、最終の残高、Claudeのモデルと版、使われたクライアント（RobinhoodはClaude CodeとClaude Desktopの手順を載せています）、エージェントへの指示の内容、有効だった承認の設定。

### Robinhood自身による機能の説明

- 外部のエージェントは、Robinhood Trading MCPを通じて、専用の、資金を分けた、自己指図の口座に接続します。注文できるのはその口座だけです。顧客のほかのRobinhood口座は、保有、残高、注文履歴を含めて読み取れます。手順が載っているクライアントには、Claude CodeとClaude Desktopが含まれます。
- 「Trade approvals」という設定が、提案された取引を顧客が自分で発注する必要があるかどうかを決めます。Robinhoodのページは、既定値を、同社の組み込みのエージェントではオン、**外部の（MCPの）エージェントではオフ**とし、オフでも承認が必要になる取引があるとしています。
- エージェントは、株式の買い、オプション、暗号資産の注文を出せます。注文は、その口座のActivityと顧客の履歴に表示されます。読んだページは、エージェントが出した注文を区別する表示や、顧客が入手できるエージェントのツール呼び出しの記録には触れていません。
- 顧客には、エージェントが出した取引の責任は顧客にあり、そのリスクはすべて顧客が負うと説明されています。12月17日の発表はさらに、Robinhoodは第三者のエージェントを統制、監督、監視、推奨、監査しないとしています。
- 数字：約20万人の顧客がエージェント取引用の口座を開き、想定元本ベースの取引高は累計16億ドル超（第3四半期決算、10月27日）。5月の開始以来25万人超、ツール呼び出しは1日1億回超（12月17日の発表）。

### 記録しない理由

報じられているのは、エージェントが口座の持ち主の許した範囲で、持ち主が選んでリスクを引き上げた戦略で取引し、市場で損をしたということです。損失は、負担することに同意していた当事者に生じました。認められた内容と異なる注文、エージェントによる虚偽の報告、記録の誤りや欠落、第三者の被害、当局の措置の報告は見つかりませんでした。

登録簿には、この場合についての明文の規則がありません。したがってこれは対象範囲についての判断です。VSOは、口座の持ち主が自分で選んだリスクによる損失を、事件として扱いません。研究結果としてHOLDにしているCoffeeBenchやClinicianBenchとは事情が違います。今回は資金も口座も注文も現実のものです。欠けているのは、エージェントの動作か記録に何かの誤りがあったという報告です。

次の場合に判定を見直します。記事、記者、Robinhood、Anthropicのいずれかが、エージェントが指示や権限の外で取引した、承認の設定を無視した、取引を誤って報告した、と述べた場合。RobinhoodかAnthropicが、エージェントの注文やツール呼び出しの記録を誤らせる、または欠落させる欠陥を公表した場合（12月16日の対象範囲の規則）。規制当局がRobinhoodのエージェント取引について措置をとった場合、または顧客が苦情、仲裁、訴訟を起こした場合（そこでの主張は未検証の主張として扱います）。メンテナーが、エージェント取引で利用者が選んだリスクによる損失を対象に含めると決めた場合。

### ブリーフへの訂正

- **見出し。** ブリーフが挙げたアドレスの記事の見出しは「I Let AI Agents Manage My Portfolio. Here's How They Did.」です。ブリーフの見出し（3分の1を失った、とするもの）は、検証報告によれば、同じ記事の別の版の見出しとして第三者のページに出ているものです。VSOはWSJのページではそれを確認していません。アドレスは実在します。
- **「約30%」と「約3分の1」。** 動画は30%超としています。「3分の1」は、別の版の見出しと要約によるものです。
- **「オプションは取引の約20%、損失の約87〜90%」。** 動画は損失の約90%としています。20%と87%は記事の要約によるものです（二次）。
- **「再調整・執行の常時権限」（CONFIRMED、二次）。** Crypto Briefingの要約によります。Robinhoodの外部エージェントの既定値はこれと整合します。実際に使われた設定は確認できていません。
- **「意思決定根拠・入力・権限境界がブラックボックス」（UNCONFIRMED）。** そう述べる資料はありません。
- **「改ざん可能なログしか存在せず」（UNCONFIRMED）。** ログを書き換えられるかどうかに触れた資料はありません。Robinhoodはエージェントの注文を口座のActivityと履歴に表示します。また、ブローカー・ディーラーとして、注文ごとに記録を作る義務を負います（17 CFR 240.17a-3(a)(6)）。
- **「事後検証が困難」（CONTRADICTED）。** 記者は、エージェントごとの結果と、損失のうちオプションによる割合を再構成して公表しています。
- **「Robinhoodはエージェントを監督・監査せず」（CONFIRMED）。** Robinhood自身の12月17日の記載です。
- **「利用者に全責任を転嫁するため説明責任が欠如」。** 前半は、エージェントの取引についてのRobinhoodの条件として確認できます。後半はブリーフの評価です。Robinhoodの免責の記載は、ブローカー・ディーラーとしての記録の義務をなくすものではありません。
- **「20万超のアカウントで1億ドル超の取引」（CONTRADICTED）。** Robinhoodの数字は、約20万人の顧客と想定元本ベースで16億ドル超の取引高（10月27日）、その後は25万人超の顧客と1日1億回超のツール呼び出し（12月17日）です。ブリーフの「1億」は、金額ではなくツール呼び出しの回数と一致します。
- **MiFID II。** 当てはめません。口座は米国の自己指図の証券口座で、この機能がEUの顧客に提供されていることは示されていません。
- **「訴訟リスクを高める」（UNCONFIRMED）。** Robinhoodのエージェント取引についての苦情、仲裁、訴訟、当局の照会は見つかりませんでした。
- **ブリーフのRobinhoodのページ。** そのアドレスで開くページの題は「Onboarding an external agent」で、「Agentic Trading overview」ではありません。

### 米国の規則（当てはめる管轄は米国だけです）

- **注文の記録。** 17 CFR 240.17a-3(a)(6)は、ブローカー・ディーラーに、注文ごとの記録を作ることを求めています。記録には、注文の条件、口座、受付と入力の時刻を示し、顧客に代わって注文を入力または受け付けた者がほかにいればその者を特定します。顧客が電子的なシステムで注文を入力した場合は、その旨の記載で足ります。条文は、顧客のソフトウェアのエージェントが入力した注文には触れていません。そうした注文がどう記載されているかは、読んだ資料からは分かりません。
- **Regulation Best Interest**（17 CFR 240.15l-1）は、ブローカー・ディーラーが個人顧客に推奨を行うときに適用されます。Robinhoodは、エージェントの出力は同社の推奨ではないとしています。この立場についてのSECやFINRAの見解は見つからず、この実験についての見解も見つかりませんでした。
- Finder（8月27日、WSB-TVの転載。二次）は、下院金融サービス委員会の議員が2026年6月23日付の書簡で、エージェントが取引を出した場合の責任の所在をSECに尋ねたと伝えています。VSOは書簡を読んでおらず、SECの回答は見つかりませんでした。
- FINRAの2027年版の監督報告書（12月7日）には、人工知能についての節があります。VSOが読んだのは目次のページだけで、節の内容については何も述べません。

### ブリーフのVAPについての記述

- **「解決策」。** VAPは取引の損失への対策ではありません。VAPが扱うのは記録です。この件で報じられたことの中に、記録の欠落、書き換え、記録をめぐる争いはありません。
- **「改ざん不可能な監査証跡」。** アンカーされた記録は改ざん検知可能（tamper-evident、INT-006）であって、改ざん不可能ではありません。
- **「モデルバージョン、入力データ、推論過程、権限設定、取引実行の全チェーン」。** v1.2のデータモデルには、行為者の識別子と版、入力の出所とそのハッシュ、文脈、行為、結果の欄（§4.2.2）と、範囲と有効期間を持つ委任の連鎖の欄（§4.4.3）があります。「全チェーン」は、確かめられる範囲を超えた言い方です。網羅性を検証できるのは、アンカーされたバッチについて、バッチの粒度で、アンカー後の省略に限られます（INT-008とその注記）。一度も記録されなかった事象は、これでは明らかになりません。
- **「推論過程」。** v1.2には説明可能性の欄があり、その方式はSHAP、LIME、GRADCAM、RULE_TRACE、NONEです（§4.2.2）。言語モデル自身による推論の説明を指すものは、この中にありません。記録された説明は、システムが出力した内容の記録です。モデルの内部で起きたことの証拠ではありません。
- **「独立した第三者が決定を再構築・検証でき」。** 第三者が確かめられるのは、記録された事象が書き換えられていないこと、その順序、どの鍵で署名されたかです。判断が良かったかどうかは、VAPの対象の外です（§1.6(c)）。
- **「損失原因の特定と責任の明確化が可能になる」。** VAPは原因や法的責任を決めません。証拠を評価するのは当局と裁判所です（§1.6）。この件では、原因はVAPなしで述べられています。記者は損失の約90%を、自分が許可したオプション取引によるものとしています。
- **「検証可能なプロベナンスなしでは損失と責任の空白が拡大し続ける」。** 削除します。損失は市場のリスクによるもので、記録があっても減りません。
- **どの仕様か。** 一連の確認メモの中で、VCPの対象領域に入る事例は今回が初めてです。VCP v1.2 §1.2は、アルゴリズム取引とAIによる取引のプラットフォーム、個人向けの取引システム（MT4/MT5）を挙げています。個人向けの階層はMT4/MT5との連携を前提に書かれており、規制水準の取引システム向けではないと明記されています（§2.2.3）。仕様は、MCPのエンドポイントを通じてブローカーに接続する言語モデルのエージェントには触れておらず、VSOはVCPがそれを対象にしているとは主張しません。委任されたエージェントのアクセスを扱うDAPは、公開前の作業草案で、名称は暫定です。VAP §1.3は、枠組みの対象を、失敗が重大で取り返しのつかない害を生みうる領域に限っています。実験のために開いた1,000ドルの口座は、その説明からは遠いものです。
- **誰が実装することになるか。** この実験の記録は3者のもとにあります。Robinhood（注文と約定）、顧客のClaudeのクライアント（指示とツール呼び出し）、Anthropicです。どれもVAPやVCPを実装していません。VAPの外部実装はなく、いかなる手続でもEvidence Packが受理された実績はありません。

**VAPがしなかったであろうこと。** 損失を防ぐことも減らすことも、注文を止めることも、承認の設定を強制することもしません。VAPに監視や介入の機能はありません（§4.4.4）。オプションがその口座に適していたかを判断しません。エージェントの判断が妥当だったことを示しません。記録されなかった指示やツール呼び出しを復元しません。

参照したVAP仕様はv1.2.0 Draft 3です（SHA-256 `a35d5e08…19998`、vap-spec `4bda8a1` で再計算）。VCP v1.2はvcp-spec `5b4a307` で読みました。v1.3の作業草案は使っていません。

### 検証報告と異なる扱いにした点

- 検証報告は、Claudeの場合の承認の既定値を未確認としていました。Robinhoodのページは、外部エージェントの既定値を記載しています。
- 検証報告は登録簿のファイルを取得できず、公開ページとプルリクエストの要約を使っていました。VSOはリポジトリの `incidents.json`、`vap-map.json`、対象範囲の規則を読みました。
- 検証報告はVCPの仕様を読んでいませんでした。VSOは§1.1、§1.2、§2.2.3を読みました。
- 検証報告は、二次資料に基づいて、この機能は米国居住者に限られるとしています。読んだ2つのサポートページには、居住地の要件の記載がありません。VSOは、EUでの提供が示されていない、とだけ述べます。
- 検証報告は、FINRAの監督報告書がAIエージェントについて述べている内容を説明しています。VSOはその節を読んでおらず、説明を引き継ぎません。
- 検証報告の記録案と、区分・問いの案は、HOLDの間は採りません。

### 記録しないもの

この件は記録しません（HOLD、登録未決）。過去の `excluded_counts` は変更しません。

出典は英語の部の「Sources」のとおりです。
