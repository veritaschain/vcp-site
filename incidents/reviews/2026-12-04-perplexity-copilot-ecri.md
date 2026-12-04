# Perplexity and Cairn, the GitHub Copilot outage, and ECRI's 2026 hazard list — source review

- Review date / 確認日: **2026-12-04 (Asia/Tokyo)**
- Scope / 対象: **A 4 December 2026 monitoring brief that reported Perplexity's account of a Cairn-based attack, a GitHub Copilot outage on 3 December and ECRI's list of health technology hazards for 2026**
- Record decision / 登録判断: **new record V1202PERPLEXITY** (PUBLISH WITH CORRECTIONS); **not recorded** for the Copilot outage; **DO-NOT-PUBLISH-AS-NEW** for ECRI

Disclosure: this review was prepared with Claude, a model made by Anthropic.

## English

### Perplexity (V1202PERPLEXITY)

Perplexity's post of 2 December is the primary source. The timeline (24 October to 6–8 November), the use of Cairn, the objective (credentials able to invoke two unnamed frontier models through Amazon Bedrock), the peak of roughly 48,000 requests in 13 minutes Perplexity's statement that its controls held, the operator's use of more than 40 disposable accounts, and Perplexity's own defensive use of its Computer agent (detection, grouping accounts, monitoring, and hardening changes drafted by the agent and reviewed by engineers) are recorded as Perplexity's account. A second brief dated 3 December raised the same incident; its additional details were checked against Perplexity's post and added. The incident is not a duplicate of V1026CAIRN or V1120MONAILABEL: the target, period and discloser differ, and Perplexity states no link to other Cairn operators. What the brief got wrong or overstated:

- The breaches at two other companies are Perplexity's reconstruction from the attacker's recovered workspaces and the agent's own notes. Perplexity cautions that agents can overstate partial access and did not test the recovered credentials. The companies are not named and have not confirmed the breaches.
- "Audit trails were insufficient" runs the wrong way. Perplexity's platform flagged the probing from application logs. The gap is that the third-party breaches rest only on attacker-side records.
- "Autonomous" needs qualifying: an operator's prompt set the goal and launched the run.
- "EU AI Act incident reporting" has no stated EU nexus; serious-incident reporting applies to providers of high-risk AI systems, not to targets.
- "Immutable audit trail" and "rapid root-cause analysis and prevention of recurrence" are not VAP capabilities. VAP records are tamper-evident; VAP does not block attacks or make every action reproducible.

### GitHub Copilot outage of 3 December (not recorded)

GitHub's status page (incident 1hp0szvgfvx1) confirms degraded availability of Copilot AI Model Providers from 11:29 to 11:57 UTC on 3 December, elevated error rates on the MAI Code 2 model, and GitHub's statement that high volumes of uncached input tokens contributed to capacity constraints; a detailed root-cause analysis is promised. This is an availability outage in which no AI decision is reported to have harmed anyone, so it is not recorded as an incident. The brief's claim that the request path was a black box that delayed finding the cause is unsupported (GitHub named a contributing factor ten minutes in), and its suggestion that the outage may breach the EU AI Act's logging or transparency rules is wrong: Article 12 applies to high-risk systems and Article 50 does not concern availability. A mirror of GitHub's status feed shows a similar MAI Code 2 incident on 2 December; VSO did not confirm it on GitHub's own page. To be reassessed if the root-cause analysis reports an AI-specific factor.

### ECRI Top 10 Health Technology Hazards for 2026 (DO-NOT-PUBLISH-AS-NEW)

ECRI published the list, with misuse of AI chatbots ranked first, on 21 January 2026; the MedTech Dive article the brief cites is dated 22 January 2026. The brief's date of 3 December 2026 is contradicted. The content (incorrect diagnoses suggested, invented body parts, risk of patient harm) is ECRI's, and ECRI names several chatbots, not one vendor's. No 2027 edition was found. This is a re-report of a publication from about ten months earlier and is not recorded.

Historical `excluded_counts` are not changed.

## 日本語

### Perplexity（V1202PERPLEXITY）

一次資料は12月2日のPerplexityの投稿です。時系列（10月24日〜11月6日〜8日）、Cairnの使用、狙い（Amazon Bedrock経由で名称非公表のフロンティアモデル2種を呼び出せる認証情報）、13分間で約4万8,000リクエストのピーク、統制は維持されたという説明、運用者が40以上の使い捨てアカウントを使ったこと、Perplexity自身が防御にComputerエージェントを使ったこと（検知、アカウントの関連付け、監視、エージェントが作りエンジニアがレビューした強化の変更）は、Perplexityの説明として記録しました。12月3日付の別のブリーフも同じ事件を取り上げており、その追加の詳細はPerplexityの投稿で確認して反映しました。V1026CAIRNやV1120MONAILABELとの重複ではありません。標的、期間、開示者が異なり、Perplexityは他のCairn運用者との関係を述べていません。ブリーフの誤りや言い過ぎは次のとおりです。

- 他の2社の侵害は、攻撃者から回収したワークスペースとエージェント自身の記録からのPerplexityの再構成です。Perplexityはエージェントが部分的なアクセスを過大に記しうると注記し、回収した認証情報を試していません。2社は匿名で、侵害を確認していません。
- 「監査証跡が不十分」は向きが逆です。Perplexityの基盤はアプリのログから探索を検知しました。空白は、他社の侵害の根拠が攻撃者側の記録しかないことです。
- 「自律」には限定が要ります。目標を設定し実行を開始したのは運用者のプロンプトです。
- 「EU AI法のインシデント報告義務」はEUとの関係が示されていません。重大インシデント報告は高リスクAIシステムの提供者の義務で、標的に生じるものではありません。
- 「改ざん不能な監査証跡」「迅速な根本原因究明と再発防止」はVAPの機能ではありません。VAPの記録は改ざん検知可能（tamper-evident）で、VAPは攻撃を止めず、すべての行為を再現可能にもしません。

### 12月3日のGitHub Copilot障害（登録しない）

GitHubのステータスページ（インシデント1hp0szvgfvx1）で、12月3日11:29〜11:57 UTCのCopilot AI Model Providersの可用性低下、MAI Code 2モデルのエラー率上昇、未キャッシュの入力トークンの多さが容量制約に寄与したというGitHubの説明を確認しました。詳細な根本原因分析は今後公表するとしています。AIの判断で誰かが害を受けたとされていない可用性障害であり、事件として登録しません。リクエスト経路がブラックボックスで原因特定が遅れたというブリーフの記述は根拠がなく（GitHubは開始10分で寄与要因を示しています）、EU AI法のログや透明性の規定に抵触しうるという記述は誤りです。第12条は高リスクシステムの規定で、第50条は可用性を扱いません。GitHubのステータスのミラーには12月2日にもMAI Code 2の類似障害がありますが、GitHub自身のページでは確認していません。根本原因分析がAI固有の要因を示した場合は再評価します。

### ECRI「2026年の医療技術ハザード トップ10」（DO-NOT-PUBLISH-AS-NEW）

ECRIはAIチャットボットの誤用を第1位とするこのリストを2026年1月21日に公表しました。ブリーフが引くMedTech Diveの記事も2026年1月22日付です。ブリーフの2026年12月3日という日付は事実に反します。内容（誤った診断の提案、存在しない身体部位、患者への害の可能性）はECRIのもので、ECRIは特定ベンダーではなく複数のチャットボットを挙げています。2027年版は見つかりませんでした。約10か月前の公表物の再報道であり、登録しません。

過去の`excluded_counts`は変更しません。
