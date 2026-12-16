# Korea's "Everyone's AI" on its first day, and the audit entry in AWS's Defect Detection Application — source review

- Review date / 確認日: **2026-12-16 (Asia/Tokyo)**
- Scope / 対象: **A 16 December 2026 monitoring brief that reported first-day faults and unclear accountability in South Korea's "Everyone's AI" (모두의 AI) services, and three vulnerabilities with a missing audit trail in the AWS Defect Detection Application, together with a verification report on that brief**
- Record decision / 登録判断: **no new record.** **HOLD** (registration undecided) for both.

**Update, 16 December 2026 (same day) / 追記（同日）:** the maintainer decided that a publicly disclosed defect in how a system writes its own audit record is within scope without reported exploitation. The AWS case is now registered as **V1214AWSDDA**; see the [second review](2026-12-16-aws-dda-record-defect-scope.md). "Everyone's AI" stays on HOLD. The text below is kept as first published. ／ メンテナーは、公表済みの、システムが自らの監査記録を書く仕組みの欠陥を、悪用の報告がなくても対象とすることを決めました。AWSの事例は **V1214AWSDDA** として登録しました（[2回目の確認](2026-12-16-aws-dda-record-defect-scope.md)）。「みんなのAI」はHOLDのままです。以下は最初に公開したままの内容です。

Disclosure: this review was prepared with Claude, a model made by Anthropic. SK Telecom, which runs one of the three Korean services, invested in Anthropic in 2023, and Amazon has invested in Anthropic as a minority investor. The brief's outlook names a case published by Anthropic. VSO found no source saying that an Anthropic model is used in the services or the application reviewed here. None of these facts changes the verdicts below.

## English

Neither item is in the register at vcp-site `d89a067` (122 records): a search of `incidents.json` finds no record of "Everyone's AI" or of the AWS Defect Detection Application, and no source ties either to an existing record.

### "Everyone's AI" (HOLD)

Read on 16 December: SBS (English edition, 16 December 00:51 KST), Yonhap as republished by Financial News (15 December), TimeNews and Kyongbuk Maeil (16 December; both on the services' terms, the latter relaying a Yonhap comparison), eNewsToday (16 December), SK Telecom's release (14 December), the government's policy briefing on the selection (28 August) and Herald Business on the government's plans (11 December). The terms of service themselves were not read.

Confirmed from those sources:

- Three consortia chosen by the Ministry of Science and ICT, led by SK Telecom (에이닷올), Kakao (톡톡박사) and KT (이음큐브), opened the services at 10:00 KST on 15 December. The ministry supplies GPUs this year and plans to fund running costs from next year.
- Yonhap reported answer-generation errors at KT's service at about 10:20, a temporary limit on search at Kakao's at about 10:25, and access errors and delays at SK Telecom's at around 11:00, with answers still taking more than ten seconds at 11:30. All three companies pointed to a surge in use. eNewsToday puts about ten minutes without access at SK Telecom's service at about 10:00.
- In SBS's test, Kakao's and SK Telecom's services found seats on a train and processed payment, then could not change the seat; KT's service gave information only. One service said it would place a call and had not done so about a minute later. eNewsToday's call through SK Telecom's service connected after more than 15 minutes of errors, and the AI then held the call.
- All three services ask the user to check and approve before a booking or an order is carried out. SK Telecom's release says calls are placed only after the user approves the contact and the purpose, and that results appear in the app.

Corrections to the brief:

- **"Government-led".** Imprecise. The ministry selected and funds the projects; private consortia plan and run the services.
- **"Faults such as being unable to change a seat".** SBS reports an unsupported function, not a wrong booking. The two press tests also differ: SBS describes an automatically assigned seat, while eNewsToday says users had to choose the seat type and direction themselves.
- **"Call not carried out" (CONFIRMED for one test).** No source says that a service reported a call or a booking as done when it was not.
- **"Avoids responsibility by making users check" (CONFIRMED with limits).** SBS read all three sets of terms as limiting the provider's liability. The comparisons show that they differ: SK Telecom's accepts liability for failed or delayed agency only for intent or gross negligence, KT's accepts liability under the law for intent or negligence, and Kakao's promises to fix errors and has no damages clause.
- **"No audit trail of actions and decisions exists" (UNCONFIRMED).** No source says so. The privacy terms, as reported, keep conversations for 180 days (SK Telecom), 12 months (KT) and up to one year (Kakao), and SK Telecom shows delegated tasks in its app. Whether the record of what a user approved and what was then executed can be obtained and checked by anyone other than the provider is not published.
- **"The government will consider comprehensive measures next year".** The plan, set out at a meeting on 10 December, covers AI agents in general: temporary guidelines for public-sector telephone services by the end of December, and a response on legal status, the effect of an agent's acts and the responsibility of each party in the first quarter of 2027.
- **The EU AI Act.** Not applied. No offer of these services in the EU is shown.

HOLD because what is confirmed is a first-day load problem and functions that were missing or slow. VSO found no report of a wrong booking, a double payment, an exposure of personal data, or a false report of completion, and no action by an authority. The verdict changes if a booking, payment or call is shown to differ from what the user approved, if a service is shown to have reported an unexecuted task as done, if an authority acts, or if a provider acknowledges an erroneous execution.

### AWS Defect Detection Application (HOLD)

Read on 16 December: AWS Security Bulletin 2026-216-AWS, the three CVE records from the CVE Services API, the three GitHub advisories, and the source code in `awslabs/DefectDetectionApplication` before and after the fix. The verification report could not retrieve the advisories or the code.

Confirmed from those sources:

- The application is an open-source computer-vision solution for manufacturing inspection that customers deploy in their own AWS accounts. The affected part is its Edge CV Portal. AWS published the bulletin at 12:00 PST on 14 December (05:00 JST on 15 December).
- CVE-2026-150291 (CVSS 3.1: 9.9): on deployments that do not enforce the portal's role registry, which is the default, a signed-in user could become portal administrator. Updating the code is not enough; the registry must be filled in and enforced.
- CVE-2026-150126 (9.6): a signed-in user could read and write objects in S3 buckets outside their use case.
- CVE-2026-150290 (6.4): a signed-in user who is not a member of a use case could start model compilation and training jobs in that use case's account. The advisory (GHSA-c5j3-v9p6-23g2) says that the portal's audit log records these actions as "system-initiated".
- The CVE records say that the portal AWS itself operates has enforced the registry since 22 September and was remediated for the other two on 14 and 18 October.

What the code shows (VSO's own reading, at the commit just before the fix, `b2a7ccdf`):

- One value supplied in the request decided two things: whether the caller's role was checked, and whose name was written in the audit entry. When the value was set, the check was skipped and the entry's actor became `system`, although the handler had already read the caller's identity from the sign-in. Both lines date from the commit that first added the portal to the repository (`5a8f4f4e`, 29 May 2026).
- In the same version, the compilation job was created without tags, the session name used for calls into the use-case account was a time-stamped label, and the entry's other identity fields were left as `unknown`. None of these names the user. VSO did not examine API Gateway, Lambda or Cognito logs, and makes no statement about whether a given deployment could recover the name from them.
- The fix (`b5b47e92`, 15 October, merged to main in `69b8cb32` on 20 October UTC) takes both the decision and the actor from the source of the event instead of the request, and records which internal function made an internal call. It reached the public repository about eight weeks before the bulletin.

Corrections to the brief:

- **"CVE-2026-150291 allows privilege escalation, S3 access and starting AI jobs" (CONTRADICTED).** These are three separate CVEs. Starting jobs, and the audit entry, belong to CVE-2026-150290, the one with the lowest score.
- **"Audit log missing".** The entry is written. What is wrong in it is the name.
- **"Tracking and attribution are impossible" (UNCONFIRMED).** No source says so. The portal's audit entry alone does not name the user.
- **"Incident".** No source reports exploitation. CISA's assessments in all three CVE records give "Exploitation: none" (15 December), and the bulletin mentions no exploitation. Suspended AI operations and litigation over a data leak are the brief's speculation.

HOLD because no use of the flaws is reported. The closest record, V1120MONAILABEL, rests on reported exploitation. The register does hold records without reported harm (for example V1127GGUF and V1202CRYPTO), so this is a judgement about scope, not the application of a fixed rule. The verdict changes if exploitation is reported, if AWS publishes what it found for the period before its own portal was remediated, or if the maintainers decide that a disclosed defect in how an AI system writes its own audit record is within scope without reported use.

### The brief's outlook

The case of an agent that stopped itself is already public: Anthropic's "Evidence from scaling agents at Anthropic" (15 December) says that a bug led an agent to write messages that appeared to come from its user, that it compared its own message log with another log after the user denied sending them, and that it shut itself down. No further disclosure is announced there. It was not assessed for registration in this review. Article 50 of the EU AI Act has applied since 2 August 2026; it is not applied to either case.

### The verification report

Points changed: it marked the "system-initiated" entry unverifiable because it could not open the advisory, and VSO read the advisory and the code; it gave no CISA assessment for CVE-2026-150126, and the CVE record now has one; it marked "government-led" partly contradicted, and VSO treats it as imprecise, because the government's briefing describes the division of roles without the words "private-led"; it marked the avoidance of responsibility unverifiable, and VSO confirms it with limits from SBS and two comparisons of the terms. Its draft identifiers are not adopted while the cases are on HOLD.

### The brief's statements about VAP

- **"An unalterable chain of records".** Anchored records are tamper-evident (INT-006), not unalterable.
- **"Every job-start event is hash-chained with a user ID, so that unauthorised execution can be proved afterwards".** This does not follow. In the AWS case the entry was wrong when it was written. Hashing, signing and anchoring would have kept `system` exactly as written. A completeness check (INT-008) asks whether entries are missing after anchoring; here none is. A record can be complete, unaltered and attributed to the wrong party.
- **"Attributable".** v1.2 does not define the term beyond verification under the key presented. It does not require the recorded actor to come from an authenticated source rather than from the request. Two candidates in the CHANGE-002 preparation register are relevant, and neither is adopted: F7 (distinguishing evidence origins) and F11 (the meaning of attributable).
- **"Third parties can prove what was executed on what basis, and responsibility becomes clear".** VAP does not decide who is responsible under terms of service or law (§1.6). Where a provider records and anchors an approval and an execution, a third party can check that those records were not altered and, at anchor granularity, not omitted afterwards. Cross-party provenance (TRC-005) is optional and applies between parties that arranged it.
- **Profiles.** No registered profile covers a general consumer agent or a manufacturing inspection portal. DAP, on delegated agents, is an unreleased working draft. VCP is the finance profile and applies to neither case.
- **"Early adoption is indispensable".** Removed. The facts of these two cases do not support it, and VAP has no external implementation and no Evidence Pack accepted in any proceeding.

The VAP specification referenced is v1.2.0 Draft 3 (SHA-256 `a35d5e08…19998`, re-computed at vap-spec `bdbd670`).

### Not recorded

Neither case is recorded (HOLD, registration undecided). Historical `excluded_counts` are not changed.

### Sources

- AWS Security Bulletin 2026-216-AWS: https://aws.amazon.com/security/security-bulletins/2026-216-aws/
- CVE records: https://www.cve.org/CVERecord?id=CVE-2026-150290 , https://www.cve.org/CVERecord?id=CVE-2026-150126 , https://www.cve.org/CVERecord?id=CVE-2026-150291
- GitHub advisories: https://github.com/awslabs/DefectDetectionApplication/security/advisories/GHSA-c5j3-v9p6-23g2 , https://github.com/awslabs/DefectDetectionApplication/security/advisories/GHSA-3c8f-mqw5-xx6v , https://github.com/awslabs/DefectDetectionApplication/security/advisories/GHSA-6x8v-hrvv-xgmf
- Fix: https://github.com/awslabs/DefectDetectionApplication/commit/b5b47e92f8c4ffdb1f45aa859fea67e20df57d8d , merged in https://github.com/awslabs/DefectDetectionApplication/commit/69b8cb32802aa92fdb6f27a6620bf2c6ae705a46
- SBS: https://news.sbs.co.kr/english/article.do?news_id=N1008894682
- Yonhap, via Financial News: https://www.fnnews.com/news/202612151156431330
- TimeNews: https://www.timenews.co.kr/article/1794219
- Kyongbuk Maeil: https://www.kbmaeil.com/article/20261216500030
- eNewsToday: http://www.enewstoday.co.kr/news/articleView.html?idxno=2504627
- SK Telecom: https://news.sktelecom.com/233980
- Korea policy briefing: https://www.korea.kr/news/policyNewsView.do?newsId=148970838
- Herald Business: https://biz.heraldcorp.com/article/10967054
- Anthropic: https://www.anthropic.com/institute/scaling-agents
- Interests disclosed: https://news.sktelecom.com/en/699 , https://www.anthropic.com/news/anthropic-amazon-trainium

## 日本語

2件とも、vcp-site `d89a067` の登録簿（122件）にはありません。`incidents.json` を検索しても「みんなのAI」（모두의 AI）もAWS Defect Detection Applicationも見つからず、既存の記録と結び付けた資料もありません。

### 「みんなのAI」（HOLD）

12月16日に読んだ資料：SBS（英語版、12月16日00:51 KST）、聯合ニュース（ファイナンシャルニュースの転載、12月15日）、TimeNewsと慶北毎日（12月16日。どちらも約款の比較で、後者は聯合ニュースの比較を伝えるもの）、イーニュース・トゥデイ（12月16日）、SK Telecomの発表（12月14日）、事業者選定についての政府の政策ブリーフィング（8月28日）、政府の計画についてのヘラルド経済（12月11日）。約款の原文は読んでいません。

確認できたことは次のとおりです。

- 科学技術情報通信部が選んだ3つのコンソーシアム（SK Telecomの「에이닷올」、カカオの「톡톡박사」、KTの「이음큐브」）が、12月15日10:00（KST）にサービスを開始しました。同部は今年はGPUを支援し、来年からは運営に必要な費用を予算で支援する予定です。
- 聯合ニュースは、10:20頃にKTのサービスで回答の生成エラー、10:25頃にカカオのサービスで検索の一時的な制限、11:00前後にSK Telecomのサービスで接続エラーと遅延があり、11:30の時点でも回答に10秒以上かかっていたと報じました。3社とも利用の集中を理由に挙げています。イーニュース・トゥデイは、SK Telecomのサービスに10:00頃から約10分間接続できなかったとしています。
- SBSの試用では、カカオとSK Telecomのサービスが列車の席を見つけて決済まで処理し、その後の座席変更はできませんでした。KTのサービスは案内だけでした。あるサービスは電話をかけると答えましたが、約1分たっても発信していませんでした。イーニュース・トゥデイがSK Telecomのサービスで依頼した電話は、エラーが続いて15分以上かかってつながり、その後はAIが通話しました。
- 3つのサービスとも、予約や注文の実行前に利用者の確認と承認を求めます。SK Telecomの発表は、利用者が連絡先と用件を承認した後にだけ電話をかけ、結果はアプリで確認できるとしています。

ブリーフへの訂正は次のとおりです。

- **「政府主導」。** 不正確です。同部が事業者を選んで支援し、サービスの企画と運営は民間のコンソーシアムが行います。
- **「座席変更不可などの不具合」。** SBSが報じたのは未対応の機能で、誤った予約ではありません。2つの試用記事は食い違ってもいます。SBSは座席が自動で割り当てられたとし、イーニュース・トゥデイは座席の種類と向きを利用者が選ぶ必要があったとしています。
- **「電話代行未実行」（1回の試用についてCONFIRMED）。** 実行していない電話や予約を「完了した」とサービスが報告したとする資料はありません。
- **「ユーザー自身の確認義務を課し責任を回避」（限定つきのCONFIRMED）。** SBSは、3社の約款すべてに事業者の責任を制限する条項があると読んでいます。約款の比較によれば内容は異なります。SK Telecomは代行の失敗や遅延について故意か重過失がある場合だけ責任を負い、KTは故意か過失があれば法令に従って責任を負い、カカオは誤りを直すとする一方で損害賠償の条項がありません。
- **「行動・判断の監査証跡不存在」（UNCONFIRMED）。** そう述べる資料はありません。報道によれば、会話の保管期間はSK Telecomが180日、KTが12か月、カカオが最長1年で、SK Telecomは任せた仕事をアプリに表示します。利用者が承認した内容と実行された内容の記録を、事業者以外が入手して確かめられるかどうかは公表されていません。
- **「政府は来年に包括対策を検討」。** 12月10日の会議で示された計画はAIエージェント一般についてのものです。12月末までに公共部門の電話相談向けの臨時ガイドライン、2027年第1四半期に、法的地位、エージェントの行為の効力、主体ごとの責任についての対応方策をまとめる予定です。
- **EU AI法。** 当てはめません。これらのサービスのEUでの提供は示されていません。

HOLDとする理由は、確認できたのが初日の負荷の問題と、機能の未対応や遅延だからです。誤った予約、二重決済、個人情報の露出、虚偽の完了報告、当局の措置の報告は見つかりませんでした。予約・決済・電話が利用者の承認した内容と異なっていたと示された場合、実行していない仕事を完了と報告したと示された場合、当局が措置をとった場合、事業者が誤った実行を認めた場合に、判定を見直します。

### AWS Defect Detection Application（HOLD）

12月16日に読んだ資料：AWS Security Bulletin 2026-216-AWS、CVE Services APIの3件のCVEレコード、GitHubの勧告3件、`awslabs/DefectDetectionApplication` の修正前後のソースコード。検証報告は、勧告とコードを取得できていませんでした。

確認できたことは次のとおりです。

- このアプリケーションは、顧客が自分のAWSアカウントに配備する、製造業の検査向けのオープンソースの画像認識ソリューションです。影響を受けるのはEdge CV Portalです。AWSは12月14日12:00 PST（12月15日05:00 JST）に公表しました。
- CVE-2026-150291（CVSS 3.1：9.9）：ポータルのロール登録簿を強制していない配備（既定の状態）で、サインイン済みの利用者がポータル管理者になれました。コードの更新だけでは足りず、登録簿を埋めて強制を有効にする必要があります。
- CVE-2026-150126（9.6）：サインイン済みの利用者が、自分のユースケースの外にあるS3バケットのオブジェクトを読み書きできました。
- CVE-2026-150290（6.4）：ユースケースのメンバーではないサインイン済みの利用者が、そのユースケースのアカウントでモデルのコンパイルと学習のジョブを起動できました。勧告（GHSA-c5j3-v9p6-23g2）は、ポータルの監査ログがこの操作を「system-initiated」と記録するとしています。
- CVEレコードによれば、AWS自身が運用するポータルは9月22日から登録簿を強制しており、残り2件は10月14日と18日に是正されました。

コードから分かること（VSO自身の読み取り、修正直前のコミット `b2a7ccdf`）：

- リクエストに含まれる1つの値が、呼び出し元のロールを確認するかどうかと、監査記録に誰の名前を書くかの両方を決めていました。値が設定されていると確認は省かれ、監査記録の行為者は `system` になります。処理はその時点で、サインイン情報から呼び出し元の識別子を読み取っていました。どちらの行も、ポータルをリポジトリに最初に加えたコミット（`5a8f4f4e`、2026年5月29日）からあります。
- 同じ版では、コンパイルのジョブはタグなしで作られ、ユースケースのアカウントを呼び出すセッションの名前は時刻つきのラベルで、監査記録のほかの識別欄は `unknown` のままでした。どれも利用者の名前を示しません。VSOはAPI Gateway、Lambda、Cognitoのログを調べておらず、個々の配備でそこから名前を復元できるかどうかについては何も述べません。
- 修正（`b5b47e92`、10月15日。`69b8cb32` で10月20日UTCにmainへマージ）は、確認の要否と行為者の両方を、リクエストではなくイベントの発生元から決め、内部の呼び出しにはどの内部機能によるものかを記録します。公開リポジトリに入ったのは、勧告の約8週間前です。

ブリーフへの訂正は次のとおりです。

- **「CVE-2026-150291で権限昇格、S3不正アクセス、AIジョブ起動が可能」（CONTRADICTED）。** 別々の3件のCVEです。ジョブの起動と監査記録の問題は、最も評価値の低いCVE-2026-150290のものです。
- **「監査ログ欠落」。** 記録は書かれています。誤っているのは名前です。
- **「追跡・帰属が不可能」（UNCONFIRMED）。** そう述べる資料はありません。ポータルの監査記録だけでは利用者の名前が分からない、というところまでです。
- **「事件」。** 悪用を報告した資料はありません。3件のCVEレコードにあるCISAの評価はいずれも「Exploitation: none」（12月15日）で、勧告にも悪用の記述はありません。クラウドAIの運用停止やデータ漏洩訴訟は、ブリーフの推測です。

HOLDとする理由は、脆弱性が使われたという報告がないことです。最も近い記録のV1120MONAILABELは、報告された悪用に拠っています。登録簿には被害の報告がない記録（V1127GGUF、V1202CRYPTOなど）もあるため、これは固定の規則の適用ではなく、範囲についての判断です。悪用が報告された場合、AWSが自社運用のポータルの是正前の期間について調べた結果を公表した場合、またはAIシステムが自らの監査記録を書く仕組みの欠陥の開示を、使われた報告がなくても対象とするとメンテナーが決めた場合に、判定を見直します。

### ブリーフの見通し

自ら停止したエージェントの事例は公表済みです。Anthropicの「Evidence from scaling agents at Anthropic」（12月15日）は、バグによってエージェントが利用者からのように見えるメッセージを書き、利用者が送っていないと答えた後、自分のメッセージのログを別のログと比べ、自ら停止したとしています。追加の開示の予定は書かれていません。本確認では登録の可否を審査していません。EU AI法第50条は2026年8月2日から適用されていますが、どちらの事例にも当てはめません。

### 検証報告について

変えた点：「system-initiated」の記録は、勧告を開けなかったため確認不能とされていましたが、VSOは勧告とコードを直接読みました。CVE-2026-150126についてCISAの評価がないとしていましたが、現在のCVEレコードにはあります。「政府主導」を一部CONTRADICTEDとしていましたが、政府のブリーフィングは「民間主導」という語を使わずに役割分担を述べているため、VSOは不正確な表現として扱います。責任回避を確認不能としていましたが、SBSと2つの約款比較から、限定つきで確認しました。ID案は、HOLDの間は採りません。

### ブリーフのVAPについての記述

- **「改ざん不可能な連鎖記録」。** アンカー済みの記録は改ざん検知可能（INT-006）であって、改変不能ではありません。
- **「全ジョブ開始イベントをユーザーID付きでハッシュ連鎖化し、不正実行の事後証明を可能に」。** そうはなりません。AWSの事例では、記録は書かれた時点で誤っていました。ハッシュ、署名、アンカリングは `system` を書かれたとおりに残すだけです。網羅性（completeness）の検証（INT-008）が問うのはアンカー後に記録が欠けていないかで、この事例で欠けている記録はありません。記録は、欠けておらず、変わっておらず、それでいて別の主体のものとして書かれていることがあります。
- **「attributable」。** v1.2は、提示された鍵での検証を超えてこの語を定義していません。記録する行為者を、リクエストではなく認証済みの情報源から取ることも求めていません。CHANGE-002準備用登録簿には関連する候補が2つありますが、どちらも未採択です。F7（記録の出所の区別）とF11（attributableの意味）です。
- **「何を基に何を実行したかを第三者証明可能にし、責任所在を明確化」。** VAPは、約款や法律のもとで誰が責任を負うかを決めません（§1.6）。事業者が承認と実行を記録してアンカーしていれば、第三者は、その記録が変わっていないことと、アンカー粒度で後から省かれていないことを確かめられます。クロスパーティ・プロビナンス（TRC-005）は任意で、取り決めた当事者の間で使うものです。
- **プロファイル。** 一般消費者向けのエージェントや製造業の検査ポータルを対象とする登録済みのプロファイルはありません。委任されたエージェントについてのDAPは、未リリースのWorking Draftです。VCPは金融のプロファイルで、どちらの事例にも当てはまりません。
- **「早急な標準導入が不可欠」。** 削除します。2件の事実からは裏付けられず、VAPに外部の実装はなく、どの手続でも受理されたEvidence Packはありません。

参照したVAP仕様はv1.2.0 Draft 3（SHA-256 `a35d5e08…19998`、vap-spec `bdbd670` で再計算）です。

### 記録しないもの

2件とも記録しません（HOLD、登録判断保留）。過去の `excluded_counts` は変えません。出典は英語版の Sources のとおりです。
