# Ivanti's suspended ITSM cloud, Storm-3429, and Microsoft's count of ARTEX-related hosts — source review

- Review date / 確認日: **2026-12-23 (Asia/Tokyo)**
- Scope / 対象: **A 22 December 2026 monitoring brief with two items (Ivanti's cloud suspension and a Microsoft statistic about ARTEX), together with a verification report on that brief**
- Record decision / 登録判断: **one new record, V1217IVANTI, PUBLISH WITH CORRECTIONS**. The Microsoft statistic is not recorded. V1106STORM3358 is unchanged.

Disclosure: this review was prepared with Claude, a model made by Anthropic. Neither Ivanti nor Microsoft names a model. VSO develops VAP, for which the brief proposed research topics and a test case.

## English

No record of this case is in the register at vcp-site `a6e1f86` (134 records). VSO read four primary sources in a browser on 23 December (Japan): [Ivanti's notice](https://hub.ivanti.com/s/article/Ivanti-IT-Service-Management-Security-Incident?language=en_US) (last change-log entry 22 December, 3:40 pm MT), [Ivanti's status page](https://status.ivanticloud.com/incidents/7s1snlgcr914) (last update 22 December, 22:46 UTC), [Microsoft's post](https://x.com/MsftSecIntel/status/2135135786915807389) (21 December, 22:10 UTC) and [Nomios's advisory](https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/) (21 December). The incident is still open, and these pages change.

### Ivanti (V1217IVANTI, new)

The record's summary gives the account in full. Corrections to the brief:

- **"AI platform used: ARTEX; attacker: Storm-3429" (UNCONFIRMED as joined).** Ivanti names ARTEX. Microsoft names Storm-3429 and speaks of an agentic offensive framework without saying which. Microsoft's post points to Ivanti's notice, so the two describe connected events. Neither says that the party that entered Ivanti's cloud is the party that used the credentials in customers' tenants.
- **"All environments suspended".** True of the commercial service. Ivanti says that its FedRAMP environment has not been taken offline and shares no resources with the commercial one. IT Asset Management, on the same platform, is suspended.
- **"AI-agent attack".** Ivanti's term is an automated attack that came from AI tooling. "Agentic" is Microsoft's term, for the activity in customers' tenants. No basis is published by either, and no model is named.
- **The dates.** 17 and 20 December are Ivanti's, 19 December is Microsoft's, and Nomios saw attempts from about 01:38 UTC on 20 December. The suspension was posted at 03:22 UTC on 21 December.
- **"The number of affected companies is undetermined".** Ivanti gives four figures that count different things: one customer whose tenant data may have been affected, a limited number of environments where credentials were used, hundreds of customers reporting attempts, and all commercial customers for the credentials to be treated as compromised.
- **A figure that changed in place.** The Hacker News and SecurityWeek quoted the first of those figures as a handful on 21 and 22 December. The version that VSO read says one. Its change log does not mention the change. VSO read the earlier wording only as those outlets quote it.
- **"Unauthorised access to customers' authentication infrastructure" (UNCONFIRMED).** The sources describe sign-in to Entra ID tenants as an application. ADFS, SAML and LDAP are on Ivanti's list of credentials to rotate, which shows possible exposure, not entry.
- **"Nomios's official forensic investigation", "independent investigation".** The page is a threat-intelligence advisory from Nomios's own operations centre. It does not say that Ivanti commissioned it, and it offers the company's services.
- **The measures.** Rotation, least privilege and review of sign-in and Graph logs are in the sources. "Independent" monitoring and a separate trust boundary for the recovery environment are not.
- **"The attacker abused legitimate functions and accessed a database".** Both are Ivanti's statements. It does not say that the first led to the second, or which function was abused.

No affected customer, no authority and no regulator is named in a source that VSO read. A search for official warnings in the verification report found none; VSO did not repeat it.

### Microsoft's 12,551 hosts (not recorded)

[Microsoft's blog post](https://www.microsoft.com/en-us/security/blog/2026/12/21/meeting-the-pace-of-ai-powered-attacks-new-agentic-defenses-against-artex/) (page date 21 December; metadata: published 22 December 02:00 UTC, modified 17:38 UTC) says that analysis of internet-facing infrastructure between 1 October and 21 December identified 12,551 publicly accessible hosts potentially associated with ARTEX and its variants in 71 countries.

- It is a count of infrastructure, with no affected organisation. Microsoft says that it is not the number of attacks or of affected organisations, nor the origin of the actors. The brief says the same, correctly.
- **"Has spread to 71 countries worldwide" (UNCONFIRMED).** The post makes no comparison with an earlier count. It does not say how hosts were identified or whether repeats were removed.
- **"Both state-backed attackers and cybercriminals".** Microsoft says this of ARTEX and other such frameworks in general, not of the 12,551 hosts.
- The post does not mention Ivanti or Storm-3429, so VSO does not use it for V1217IVANTI. It mentions Storm-3358 only as an example of a hunting playbook, which adds nothing to V1106STORM3358.

### The brief's exclusions

The brief leaves out OpenAI's EIM1 report and the CyberStrikeAI attack on an internet provider as repeats of its own earlier issues, and Erie Indemnity because AI involvement is unconfirmed. None of the three is in the register, and VSO did not review them here. They are carried over as candidates. The verification report found no mention of AI in Erie's Form 8-K.

### The brief's VAP and VCP proposals

- **"VAP/VCP".** VCP is the finance profile, for algorithmic trading. It does not apply to this case, and the brief's idea of tracing fraudulent orders has no counterpart here, since no order is at issue.
- **"Separating application authentication from the authenticity of the acting party".** v1.2 binds a record to a key (INT-005). It does not show who controlled the key or that the operation was authorised (§1.6(c); question T5; candidates F9 and F11, not adopted).
- **"Evidence of authority delegated to an outside SaaS".** §4.4.3 has fields for a delegation chain with scope and validity period. They record a delegation. They do not check or limit it.
- **"Independent cross-organisational evidence (XREF)".** TRC-005 is optional and needs parties that have arranged in advance to log corresponding events and anchor them separately. No source reports such an arrangement among Ivanti, its customers and Microsoft.
- **"Verifying operations before and after revocation", "independence of the recovery environment".** Outside VAP. INT-007 concerns the continuity of anchoring and INT-009 concerns recovery operations on a sequence of recorded events. Neither concerns a service's disaster recovery.
- **"Availability of evidence during an outage".** An Evidence Pack (§9.3, RECOMMENDED) can be checked without access to the system that produced it. That covers what was recorded and exported earlier, not what went unrecorded during the outage.
- **The proposed test case, "Transitive Trust Compromise via Third-Party SaaS".** The name is the brief's. As worded, it would verify the legitimacy of an operation, which VAP does not do. What can be kept is a narrower question: whether a third party can tell, from the records, that a credential was accepted, and separately whether anyone shows that its use was authorised.
- **The brief's closing caveat.** It says that full autonomy and the final scale of damage are undetermined and that its proposals are untested. That is right, and VSO adds that VAP has no external implementation.

### Where this review departs from the verification report

- It could not retrieve Ivanti's notice and described it as requiring a login. The notice opened in a browser without one, and VSO read it in full.
- It could not retrieve Microsoft's post or the status page itself. VSO read both.
- It gave "a handful" as the current count. The notice now says one.
- It did not mention the FedRAMP environment or that IT Asset Management is suspended according to the notice.
- It credited the advice on least privilege to Nomios alone. Ivanti gives it too.
- It marked "official forensic investigation" as CONTRADICTED. VSO treats it as a label to correct, because the page neither uses nor rejects the word.

The VAP specification referenced is v1.2.0 Draft 3 (SHA-256 `a35d5e08…19998`, re-computed at vap-spec `cfd02ba`). No specification text is changed. Historical `excluded_counts` are not changed.

## 日本語

登録簿（vcp-site `a6e1f86`、134件）にこの件の記録はありません。VSOは日本時間12月23日に、4つの一次資料をブラウザで読みました。[Ivantiの告知](https://hub.ivanti.com/s/article/Ivanti-IT-Service-Management-Security-Incident?language=en_US)（変更履歴の最後は12月22日午後3時40分、米国山岳部時間）、[Ivantiのステータスページ](https://status.ivanticloud.com/incidents/7s1snlgcr914)（最後の更新は12月22日22:46 UTC）、[Microsoftの投稿](https://x.com/MsftSecIntel/status/2135135786915807389)（12月21日22:10 UTC）、[Nomiosの勧告](https://www.nomios.co.uk/news-blog/ivanti-itsm-incident-nomios-soc-findings-guidance/)（12月21日）です。事案は続いており、これらのページは更新されます。

開示：この確認メモは、AnthropicのモデルであるClaudeを使って作成しました。IvantiもMicrosoftもモデル名を挙げていません。VSOはVAPを開発しており、ブリーフはVAPについて研究課題とテストケースを提案していました。

### Ivanti（V1217IVANTI、新規）

経過の全体は記録の要約に書きました。ブリーフへの訂正は次のとおりです。

- **「使用AI攻撃基盤はARTEX、攻撃者はStorm-3429」（結び付けた形ではUNCONFIRMED）。** ARTEXの名を挙げたのはIvantiです。Storm-3429の名を挙げたのはMicrosoftで、エージェント型の攻撃フレームワークが使われたとしつつ、どれかは述べていません。Microsoftの投稿はIvantiの告知を参照先に示しており、両者はつながりのある出来事を述べています。ただし、Ivantiのクラウドに入った者と、顧客のテナントで認証情報を使った者が同じだとは、どちらも述べていません。
- **「全環境停止」。** 商用のサービスについては正しい記述です。Ivantiは、FedRAMP環境は停止しておらず、商用の環境と資源を共有していないとしています。同じ基盤のIT Asset Managementは停止しています。
- **「AIエージェント型攻撃」。** Ivantiの語は、AIツールに由来する自動化された攻撃です。「エージェント型」は、顧客のテナントでの活動についてのMicrosoftの語です。どちらも根拠を公表しておらず、モデル名もありません。
- **日付。** 12月17日と20日はIvanti、19日はMicrosoftの日付で、Nomiosは12月20日01:38 UTCごろから試行を観測しました。停止の告知は12月21日03:22 UTCです。
- **「被害企業の総数は未確定」。** Ivantiは、数える対象の違う4つの数を示しています。テナントのデータに影響があり得る顧客が1社、認証情報が使われた環境が限られた数、試みを報告した顧客が数百、認証情報を侵害されたものとして扱うべき対象が商用の全顧客です。
- **告知の中で置き換わった数。** The Hacker NewsとSecurityWeekは12月21〜22日に、最初の数を「少数」と引いていました。VSOが読んだ版では1社です。変更履歴はこの変更に触れていません。以前の文言は、2媒体の引用でしか読んでいません。
- **「顧客企業の認証基盤への不正アクセス」（UNCONFIRMED）。** 資料が述べているのは、アプリケーションとしてのEntra IDテナントへのサインインです。ADFS、SAML、LDAPは、Ivantiが更新を求める認証情報の一覧にあります。一覧が示すのは露出の可能性で、侵入ではありません。
- **「Nomios公式フォレンジック調査」「独立調査」。** このページは、Nomios自身の監視センターによる脅威情報の勧告です。Ivantiから委託されたとは述べておらず、自社のサービスを案内しています。
- **再発防止策。** 認証情報の更新、最小権限、サインインとGraphのログの確認は資料にあります。監視が「独立した」ものであることと、復旧環境の信頼境界の分離はありません。
- **「正規機能を悪用し、データベースにアクセスした」。** どちらもIvantiの記述です。前者が後者につながったとも、どの機能が悪用されたかも述べていません。

VSOが読んだ資料に、影響を受けた顧客、当局、規制機関の名前はありません。検証報告は当局の注意喚起を探し、見つからなかったとしています。VSOは探し直していません。

### Microsoftの12,551台（登録しない）

[Microsoftのブログ](https://www.microsoft.com/en-us/security/blog/2026/12/21/meeting-the-pace-of-ai-powered-attacks-new-agentic-defenses-against-artex/)（ページの日付は12月21日。メタデータでは公開12月22日02:00 UTC、更新17:38 UTC）は、10月1日から12月21日までのインターネットに面した基盤の分析で、ARTEXとその派生型に関連する可能性がある、公開された状態のホストを71カ国で12,551台特定したとしています。

- 基盤を数えたもので、影響を受けた組織はありません。Microsoftは、攻撃の数でも、影響を受けた組織の数でも、攻撃者の所在地でもないとしています。この点はブリーフの記述も正しいものです。
- **「世界71カ国に拡大」（UNCONFIRMED）。** ブログは以前の数と比べていません。ホストの特定方法も、重複を除いたかどうかも書いていません。
- **「国家支援型攻撃者とサイバー犯罪者の双方」。** ARTEXと同種のフレームワーク一般についての記述で、12,551台についてのものではありません。
- ブログはIvantiにもStorm-3429にも触れていないため、V1217IVANTIの資料には使いません。Storm-3358には、調査手順の例として触れているだけで、V1106STORM3358に加えることはありません。

### ブリーフが除外したもの

ブリーフは、OpenAIのEIM1の報告と、通信事業者へのCyberStrikeAIの攻撃を、自らの以前の号との重複として、Erie IndemnityをAIの関与が未確認として除外しています。3件とも登録簿になく、VSOは今回確認していません。審査の候補として持ち越します。検証報告は、ErieのForm 8-KにAIへの言及は見つからなかったとしています。

### ブリーフのVAPとVCPに関する提案

- **「VAP/VCP」。** VCPはアルゴリズム取引を対象とする金融のプロファイルで、本件には当てはまりません。不正注文の帰属に応用するという案も、注文が関わらない本件には対応するものがありません。
- **「アプリケーション認証と操作主体の真正性の分離」。** v1.2は記録を鍵に結び付けます（INT-005）。鍵を誰が握っていたか、操作が認可されていたかは示しません（§1.6(c)、問いT5、候補F9とF11、未採択）。
- **「外部SaaSへの委譲権限の証跡」。** §4.4.3には、範囲と有効期間を持つ委任の連鎖を記録する欄があります。委任を記録するもので、検査や制限はしません。
- **「組織横断的な独立証跡の照合（XREF）」。** TRC-005は任意で、対応するイベントを記録し、別々にアンカーすることを事前に取り決めた当事者が必要です。Ivanti、その顧客、Microsoftの間にそうした取り決めがあると報告する資料はありません。
- **「認証情報失効前後の操作検証」「災害復旧環境の独立性」。** VAPの範囲外です。INT-007が扱うのはアンカーの継続、INT-009が扱うのは記録されたイベント列の回復操作で、サービスの災害復旧ではありません。
- **「サービス停止中の証跡の可用性」。** Evidence Pack（§9.3、RECOMMENDED）は、生成元のシステムにアクセスせずに検査できます。対象は以前に記録され書き出されたもので、停止中に記録されなかったものは含みません。
- **テストケース案「Transitive Trust Compromise via Third-Party SaaS」。** 名称はブリーフのものです。文言どおりなら操作の正当性を検証することになりますが、VAPはそれを行いません。残せるのはもっと狭い問いです。認証情報が受け付けられたことを第三者が記録から確かめられるか、それとは別に、その使用が認可されていたことを誰かが示しているか、です。
- **ブリーフ末尾のただし書き。** 完全自律性と最終的な被害規模は未確定で、提案は未実証だとしています。そのとおりです。加えて、VAPの外部実装はありません。

### 検証報告と異なる扱いにした点

- Ivantiの告知は、ログインが必要で取得できないとされていました。ブラウザではログインなしで開き、全文を読みました。
- Microsoftの投稿とステータスページそのものは取得できないとされていました。どちらも読みました。
- 現在の数として「少数」を挙げていました。告知は現在1社としています。
- FedRAMP環境と、告知によればIT Asset Managementも停止していることに触れていませんでした。
- 最小権限の勧めをNomiosだけのものとしていました。Ivantiも勧めています。
- 「公式フォレンジック調査」をCONTRADICTEDとしていました。ページはこの語を使っても否定してもいないため、VSOは呼び方の訂正として扱います。

参照したVAP仕様は v1.2.0 Draft 3（SHA-256 `a35d5e08…19998`、vap-spec `cfd02ba` で再計算）です。仕様の本文は変更していません。過去の`excluded_counts`も変更していません。
