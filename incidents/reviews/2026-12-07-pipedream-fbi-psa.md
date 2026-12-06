# The Pipedream breach and the FBI's 5 December public service announcement — source review

- Review date / 確認日: **2026-12-07 (Asia/Tokyo)**
- Scope / 対象: **A 6 December 2026 monitoring brief that reported a breach at Pipedream, an integration platform used by AI agent products, and the FBI's public service announcement I-120526-PSA of 5 December, together with a verification report on that brief**
- Record decision / 登録判断: **new record V1202PIPEDREAM** (PUBLISH WITH CORRECTIONS); **DO-NOT-PUBLISH-AS-NEW** for the FBI announcement, which names no victim and is not an incident

Disclosure: this review was prepared with Claude, a model made by Anthropic. Perplexity, a party to the Pipedream incident, offers AI assistant and agent products that compete with Anthropic's. Neither fact changes the verdicts below.

## English

### Pipedream (V1202PIPEDREAM)

The primary record is Pipedream's own status page for the incident ([Pipedream Status](https://status.pipedream.com/incidents/b0z0nrj3gdk9)), read in Chrome on 7 December (Japan), when the incident was still unresolved and the service offline. The downstream notices are Perplexity's two status pages ([connectors](https://status.perplexity.com/incidents/01M915PACNW98P5015NZ4NTQHE), [Slack](https://status.perplexity.com/incidents/01M910J9KVFNZVQ1SESSS2VFZF)) and the [Tasklet Trust Center](https://trust.tasklet.ai/updates). Pipedream's ownership is taken from [Workday's results release](https://www.sec.gov/Archives/edgar/data/1327811/000132781126000010/wday-01312026x991.htm) of 24 February 2026, which reports that Workday closed the acquisition.

What the brief got wrong or overstated:

- "Damage continuing" should read "service still offline, incident unresolved". Pipedream says it removed all known attacker access and halted suspicious requests on 3 December, and no continuing compromise is stated. Keys already taken stay usable until the vendors revoke them; Pipedream is asking them to, and whether they have is not stated.
- The 2 December step was access to a copy of some code, which Pipedream says it detected and contained the same day. It does not say the code was copied out.
- On 4 December Pipedream saw attempts to regain access; it does not report a successful re-entry.
- The first notice was posted at 17:27 UTC on 4 December (02:27 on 5 December in Japan). The brief gave this date in UTC and the detailed update (20:22 UTC on 5 December, 05:22 on 6 December in Japan) in Japan time.
- AI involvement is Pipedream's assessment, and it hardened between updates: on 4 December the incident appeared consistent with attacks using multi-agent frameworks; on 5 December Pipedream said it had determined that the speed, scale and tactics are aligned with a broader pattern of attacks using agentic frameworks. No tool, model, actor or indicator is given, and no independent assessment was found. The record also notes that the downstream products affected are AI agent products, which their own notices establish.
- "Affected Perplexity Computer and others": what reached Perplexity was the shutdown of its Pipedream-powered connectors and Slack for Computer, and access to a small number of its customers' Slack API keys. Perplexity detected the malicious activity and notified Pipedream; its Slack incident was first posted at 17:10 UTC on 4 December, before Pipedream's first notice.
- Slack is involved as the service whose keys were accessed; no statement by Slack or Salesforce was found. The verification report could not read Tasklet's page; VSO read it in Chrome. Tasklet says its Pipedream-powered connections are unavailable, that it is investigating the impact and still assessing whether OAuth tokens stored with Pipedream may be affected, and that users should rotate keys. It does not say its users' keys were taken.
- "Number of people affected: not disclosed" is right, but the undisclosed figures are the numbers of customers, end users and keys. Pipedream speaks of a subset of its customers and a limited number of workspaces.
- The brief's "measures against recurrence" are containment and response steps, most taken on 3 December. Vendor revocation requests and the use of the latest cybersecurity models to find and patch remaining vulnerabilities are ongoing.
- The brief's statement that no independent technical verification by major outlets was found stands, within VSO's search. It is a statement about coverage and is not recorded as a claim.

The record is classified under "Security of AI development platforms and credential paths" with questions T1, T4, T5, T9 and T10.

### FBI public service announcement I-120526-PSA: DO-NOT-PUBLISH-AS-NEW

The [announcement](https://www.ic3.gov/PSA/2026/PSA261205) (5 December 2026, "Cyber Actors Use Super Intelligence to Automate Attacks Against US Government and Private Sector") exists, and the brief's four recommendations match its text: systems that read untrusted outside data must be barred from initiating payments, modifying records or changing settings without human validation; permanent machine credentials should give way to short-lived, task-specific tokens; sign-in, audit and API telemetry should be preserved; and core containment such as revoking compromised credentials should run automatically, with people reviewing afterwards. "Updated" means a new announcement that updates the TTPs and indicators of the FBI's 13 November product on ARTEX and asks to be read with it; it does not revise an earlier text. It lists IP addresses as historically observed infrastructure and names no victim and no incident count. It does not mention Pipedream, and VSO does not link the two. ARTEX activity is already recorded in V1106STORM3358, V1110BARRACUDA, V1123CSIRTITA and V1127COLLEGEBOARD; the announcement adds no primary fact about any of them. Historical `excluded_counts` are not changed.

### The brief's statements about VAP and VCP

- "VAP/VCP" should read "VAP". VCP is the finance profile and does not apply; "VCP's direct application outside financial trading is unverified" should say so.
- "Identifying misuse through legitimate API keys" and "detecting unrecorded operations" describe capabilities VAP does not have. VAP makes records auditable and attributable after the fact and provides no monitoring, intervention or override capability (§4.4.4). An event that no record implies remains outside the framework (§11.1; Appendix A, Pre-measurement drop).
- XREF (TRC-005) is part of the Shared Assurance Core (§1.5), but it is optional, profile-defined and arranged in advance among parties that log corresponding events. No VAP profile defines it for an agent operator, a connector platform and a destination service, and an attacker keeps no counterpart record.
- "Provenance proof of delegated authority" should be read as making the delegation record auditable and attributable. The Accountability Layer records a delegation chain with scope and validity period (§4.4.3); DAP v0.1.0, a Working Draft, adds grant, revocation and transfer events and requires recorded actions to be covered by a then-valid grant (Invariant DAP-1). DAP covers only what crosses a logging point (DAP §5.5(3)).
- VAP v1.2 has no requirement for records of API-key issuance, rotation or revocation. Candidate F12 in the CHANGE-002 preparation register concerns a recorder's signing keys and is not adopted.
- The proposed test case should be read as checking, after the fact, whether a third party could show the existence and attribution of a call that has no corresponding decision record, where the agent operator, the platform and the destination had each kept anchored records and had agreed XREF in advance. It is not a test of distinguishing calls at run time.

The VAP specification referenced is v1.2.0 Draft 3 (SHA-256 `a35d5e08…19998`, read at vap-spec `f6b98d0`), with DAP v0.1.0 Draft 4. Historical `excluded_counts` are not changed.

## 日本語

### Pipedream（V1202PIPEDREAM）

一次の記録は、Pipedream自身のインシデントのステータスページです（[Pipedream Status](https://status.pipedream.com/incidents/b0z0nrj3gdk9)）。日本時間12月7日にChromeで読み、その時点でインシデントは未解決、サービスは停止したままでした。下流の告知は、Perplexityの2つのステータスページ（[コネクタ](https://status.perplexity.com/incidents/01M915PACNW98P5015NZ4NTQHE)、[Slack](https://status.perplexity.com/incidents/01M910J9KVFNZVQ1SESSS2VFZF)）と[Tasklet Trust Center](https://trust.tasklet.ai/updates)です。Pipedreamの所有関係は、Workdayが買収を完了したとする2026年2月24日の[決算発表](https://www.sec.gov/Archives/edgar/data/1327811/000132781126000010/wday-01312026x991.htm)によります。

ブリーフの誤りや言い過ぎは次のとおりです。

- 「被害継続中」は「サービス停止が継続、インシデントは未解決」とすべきです。Pipedreamは12月3日に把握している攻撃者のアクセスをすべて除き、不審なリクエストを止めたとしており、侵害が続いているとは述べていません。持ち出されたキーは事業者が失効させるまで使えます。Pipedreamは失効を求めていますが、失効したかどうかは示されていません。
- 12月2日に起きたのはコードの一部のコピーへのアクセスで、Pipedreamは同日に検知・封じ込めたとしています。外部に持ち出されたとは述べていません。
- 12月4日にPipedreamが見たのはアクセスを取り戻そうとする試みで、再侵入の成功は報告されていません。
- 初報は12月4日17:27（UTC、日本時間12月5日02:27）です。ブリーフは初報をUTCの日付で、詳細な更新（12月5日20:22 UTC、日本時間12月6日05:22）を日本時間で書いています。
- AIの関与はPipedreamの評価で、更新の間に表現が強まりました。12月4日にはマルチエージェント型フレームワークを使う攻撃と「一致するようだ」とし、12月5日には速度・規模・手口がエージェント型フレームワークを使う広範な攻撃のパターンと一致すると「判断した」としています。ツール、モデル、行為者の名前も指標もなく、独立した評価は見つけていません。記録には、影響が及んだ下流の製品がAIエージェント製品であること（各社の告知で確認できる）も併記しました。
- 「Perplexity Computerなどに被害が波及」：Perplexityに及んだのは、Pipedream経由のコネクタとSlack for Computerの停止と、自社顧客の少数のSlack APIキーへのアクセスです。不正な活動を検知してPipedreamに通知したのはPerplexityで、SlackのインシデントはPipedreamの初報より前の12月4日17:10（UTC）に掲載されていました。
- Slackは、キーがアクセスされたサービスとして関係します。SlackやSalesforceの発表は見つけていません。検証報告はTaskletのページを読めませんでしたが、VSOはChromeで読みました。Taskletは、Pipedream経由の接続が使えないこと、影響を調査中で、Pipedreamに保存されたOAuthトークンへの影響も評価中であること、キーを更新すべきことを示しています。利用者のキーが取られたとは述べていません。
- 「被害人数：非公表」は正しいものの、公表されていないのは顧客、エンドユーザー、キーの数です。Pipedreamは顧客の一部、少数のワークスペースと述べています。
- ブリーフの「再発防止策」は封じ込めと対応の措置で、多くは12月3日に行われました。事業者への失効要請と、最新のサイバーセキュリティ用モデルを使った残りの脆弱性の特定・修正は継続中です。
- 大手報道機関による独立した技術検証が見当たらないというブリーフの記述は、VSOの検索の範囲でも同じです。報道の状況についての記述なので、記録の主張には入れていません。

記録の区分は「AI 開発基盤と資格情報経路のセキュリティ」、問いは T1、T4、T5、T9、T10 です。

### FBIの公共広告 I-120526-PSA：DO-NOT-PUBLISH-AS-NEW

[公共広告](https://www.ic3.gov/PSA/2026/PSA261205)（2026年12月5日、「Cyber Actors Use Super Intelligence to Automate Attacks Against US Government and Private Sector」）は実在し、ブリーフの4つの推奨は本文と一致します。外部の未検証の情報を読むシステムに、人の確認なしで支払い・記録の変更・設定の変更を始めさせない構造にすること、恒久的な機械用の認証情報を短期でタスクごとの権限のトークンに置き換えること、サインイン・監査・APIの記録を保全すること、侵害された認証情報の失効などの基本的な封じ込めを自動で実行し、人が後から確認することです。「更新」とは、FBIの11月13日のARTEXについての文書のTTPと指標を更新する新しい告知で、併せて読むよう求めるものです。以前の文書を改訂したものではありません。IPアドレスは過去に観測された基盤として示され、被害組織の名前も件数もありません。Pipedreamには触れておらず、VSOも両者を結び付けません。ARTEXの活動は V1106STORM3358、V1110BARRACUDA、V1123CSIRTITA、V1127COLLEGEBOARD に記録済みで、この告知はそのいずれについても新しい一次事実を加えません。過去の `excluded_counts` は変えません。

### ブリーフの VAP と VCP についての記述

- 「VAP/VCP」は「VAP」とすべきです。VCP は金融のプロファイルで本件には当てはまらず、「金融取引以外への直接適用は未検証」もそう書き直すべきです。
- 「正規APIキーによる不正操作の識別」や「記録されなかった操作の検出」は、VAP が持たない機能を表しています。VAP は記録を事後に監査可能・帰属可能にするもので、監視・介入・オーバーライドの機能は持ちません（§4.4.4）。どの記録からも存在が示されない事象はフレームワークの外に残ります（§11.1、Appendix A の Pre-measurement drop）。
- XREF（TRC-005）は Shared Assurance Core の一部ですが（§1.5）、任意の要素で、プロファイルが定め、対応するイベントを記録する当事者が事前に取り決めて使います。エージェントの運営者、コネクタ基盤、呼び出し先のサービスについて XREF を定める VAP のプロファイルはなく、攻撃者は対応する記録を残しません。
- 「委譲権限の来歴証明」は、委譲の記録を監査可能・帰属可能にすることとして読むべきです。Accountability Layer は範囲と有効期間を持つ委任の連鎖を記録します（§4.4.3）。DAP v0.1.0（Working Draft）は許可・失効・送信のイベントを加え、記録された操作がその時点で有効な許可に含まれることを求めます（Invariant DAP-1）。DAP が扱うのは記録点を通ったものだけです（DAP §5.5(3)）。
- VAP v1.2 には、APIキーの発行・更新・失効の記録についての要件はありません。CHANGE-002 準備用登録簿の候補 F12 は記録者の署名鍵を扱うもので、採択されていません。
- 研究用テストケースは、エージェントの運営者、連携基盤、呼び出し先がそれぞれアンカー済みの記録を持ち、事前に XREF を取り決めていた場合に、対応する判断の記録がない呼び出しの存在と帰属を、第三者が事後に示せるかを確かめるものとして読むべきです。実行時に呼び出しを見分ける試験ではありません。

参照した VAP 仕様は v1.2.0 Draft 3（SHA-256 `a35d5e08…19998`、vap-spec `f6b98d0` で確認）と DAP v0.1.0 Draft 4 です。過去の `excluded_counts` は変えません。
