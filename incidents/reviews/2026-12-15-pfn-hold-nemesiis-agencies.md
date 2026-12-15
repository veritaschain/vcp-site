# Preferred Networks' reports of unauthorised access, and the agencies named in the NemesIIS exploitation — source review

- Review date / 確認日: **2026-12-15 (Asia/Tokyo)**
- Scope / 対象: **A 15 December 2026 monitoring brief that reported unauthorised access to Preferred Networks (PFN) and the suspension of two of its AI services, and a wave of AI-led attacks on US government systems through NemesIIS (CVE-2026-142748), together with a verification report on that brief**
- Record decision / 登録判断: **no new record.** **HOLD** (registration undecided) for Preferred Networks. One dated follow-up is added to **V1209NEMESIIS** from Reuters' report of 14 December and the agency statements it quotes; TechCrunch's article of the same day is **DO-NOT-PUBLISH-AS-NEW**.

Disclosure: this review was prepared with Claude, a model made by Anthropic. The brief's outlook names a report by Anthropic. Preferred Networks develops its own AI models and offers AI services. None of these facts changes the verdicts below.

## English

Neither item is a new record in the register at vcp-site `0919659` (118 records): a search of `incidents.json` finds no record of Preferred Networks, and the NemesIIS exploitation is V1209NEMESIIS (registered on 13 December, with three dated follow-ups added on 14 December).

### Preferred Networks (HOLD)

VSO read PFN's first report (11 December, Japanese) and second report (14 December, Japanese and English) on PFN's own site on 15 December. Confirmed from those pages:

- A third party improperly obtained an account for a developer system, which served as the entry point, at 20:09 JST on 8 December; it began unauthorised access to that system at 19:07 on 9 December and began acquiring information at about 23:00 on 10 December.
- A PFN staff member noticed an anomaly-detection alert at 07:24 on 11 December; PFN set up an incident response headquarters at 09:37, began an emergency suspension of the system and of other systems that might have been entered at 12:00, and published the first report at about 20:00.
- PFN says some source code and files, some of which include customer information, were leaked or may have been leaked. The only commercial service environments confirmed to have been entered are Preferred Computing Platform (PFCP), a cloud service for deep-learning and AI workloads, and PreferredAI Localization ("プリロカ"), an AI localisation platform; both remain suspended, with no restoration date. Other commercial services continue under enhanced monitoring.
- PFN has not confirmed damage from misuse of the leaked customer information or any effect on services that take card payments; it is contacting affected customers and partners individually, reporting to the relevant authorities under the applicable laws, and working with external specialists, none of whom it names.

Corrections to the brief:

- **The address.** The brief's English address (`/en/news/pr20261214`) is PFN's own page, with the title the brief gives. The verification report could not retrieve it; VSO read it directly.
- **"Access and information acquisition from the 9th".** Unauthorised access began at 19:07 on 9 December; acquisition of information began at about 23:00 on 10 December.
- **"Files containing source code and customer information".** PFN's wording is source code and files, some of which include customer information. PFN gives no number of customers or individuals and no breakdown.
- **"Detection delayed by about 2.5 days because audit trails were inadequate" (UNCONFIRMED).** About 2 days and 11 hours passed between the account being obtained and the alert being noticed, and about 8 hours between the start of information acquisition and the alert. PFN gives no reason for the timing and says nothing about its logs; inadequate audit trails, reliance on alterable logs and a lack of accountability are the brief's inferences. PFN has published a timeline to the minute.
- **AI involvement (UNCONFIRMED).** Neither report, nor any source VSO read, says that an attacker used AI or that an AI model, workload or key on PFCP or PreferredAI Localization was affected. The company is an AI developer and the suspended services are AI services; that does not make the intrusion an AI incident.
- **"Suspected violations of the Act on the Protection of Personal Information and of GDPR-like requirements".** No violation has been found by anyone. PFN says it is reporting to the relevant authorities; it does not name them. Under the Act on the Protection of Personal Information, a leak of personal data that may have been carried out for an unlawful purpose is reportable to the Personal Information Protection Commission whatever the number of people (Article 26; Article 7, item 3 of the Enforcement Rules), with a prompt preliminary report and a final report within 60 days (Article 8 of the Rules). Whether personal data is involved is not stated. The GDPR is not applied: no EU data subject is shown.
- **"Consistent with the EU AI Act's logging requirements for high-risk AI".** Not applied. No placing on the EU market of a high-risk AI system is shown, and for Annex III systems those obligations apply from 2 December 2027 under Regulation (EU) 2026/1744.

HOLD because no one, including PFN, has stated that AI was involved in the intrusion, and the register's records of breaches at companies that offer AI services rest on a statement by a party or a government that AI was involved, or on the misuse of the AI system itself (V1202NEOS). The verdict changes if PFN, an authority or a reliable report states that the attacker used AI, or discloses an effect on AI models, workloads, API keys or customer data processed by the suspended AI services; it also changes if the maintainers decide that breaches of AI service providers are within scope without such a statement. A draft record was prepared and is not published.

### NemesIIS: Reuters' agency names (dated follow-up to V1209NEMESIIS)

Reuters (Raphael Satter, 14 December; read as republished by AOL, updated 16:07 UTC) says it reviewed data that the two hackers behind the intrusions left exposed online, which itemised victims and included logs of how their AI tools helped them compromise targets, and that it checked the data against the security companies' data. By Reuters' account, the data shows about 80 victims among federal, state and local bodies, among them NASA, the Department of Energy, the Patent and Trademark Office, the National Park Service, Oak Ridge National Laboratory and the Nevada National Security Site; for NASA, credentials and mailbox files were taken. The security companies named no agency. As Reuters quotes them, the Patent and Trademark Office said it had detected a deliberate intrusion with very limited impact and no evidence that sensitive data was compromised; the Department of Energy said it was assessing the reported activity; Kentucky said it had detected malicious activity and isolated the server; NASA does not generally comment; Oak Ridge, the Nevada site and CISA did not respond; the FBI declined to comment. Reuters names no tool, framework or model. Nextgov (11 December) reported a precautionary reset of all National Park Service passwords in response to an active security incident, believed to be tied to an unidentified, recently disclosed Microsoft vulnerability.

Corrections to the brief:

- **"A fresh wave".** TechCrunch's phrase covers the same exploitation already registered. No new operator, vulnerability or period is shown, so this is a follow-up, not a new record.
- **"Artex attacked at least 80 government systems autonomously".** TechCrunch attributes the count of at least 80 to SOCRadar and Infrawatch and describes autonomy as a property of the tool in general. Infrawatch assessed ARTEX or a fork as almost certain for 81 servers (already in the record); SOCRadar said the ARTEX activity it saw was almost all reconnaissance and that the NemesIIS intrusions were worked by hand. How autonomous these intrusions were is not established. The tool's name is ARTEX.
- **"NASA, the Department of Energy and the Patent Office were targeted".** The names come from Reuters' review of the attackers' own data. Of the bodies named, only the Patent and Trademark Office (an intrusion with very limited impact) and Kentucky (malicious activity detected) have confirmed anything, both as quoted by Reuters; VSO found no primary statement by either.
- **"No audit trail of decisions and tool use exists" (CONTRADICTED as worded).** The victims were identified from the attackers' own logs, which Reuters says record how the AI tools helped. Those logs are the attackers' files; their authenticity is Reuters' and the security companies' judgement, not VSO's.
- **"Violations of cybersecurity regulations".** No source finds a violation by anyone. CISA added CVE-2026-142748 to its Known Exploited Vulnerabilities catalogue on 9 December with a remediation date of 12 December for federal civilian agencies (as reported; VSO did not read the catalogue entry), and whether any agency met it is not known. The EU AI Act is not applied to US government systems.

Neither condition set on 13 December is met: in copies made on 14 December, Huntress's latest update is still #8 and Microsoft's post was last modified on 12 December; neither attributes a count to ARTEX or names a model. TechCrunch's article adds no primary fact beyond Reuters and Nextgov (DO-NOT-PUBLISH-AS-NEW). The other events it mentions in the same article — unemployment portals offline in at least seven states, Maryland's emergency (V1208MARYLAND), breaches confirmed by New Jersey and Pennsylvania, and the Social Security Administration cutting some connections with states — are not tied to NemesIIS there and were not reviewed here.

### The brief's outlook

Both items are past publications, not events of the coming week: Anthropic's Alignment Science post "Pretraining Data Can Play a Large Role in Misalignment" (9 December, as reported; VSO did not read the post) and the Financial Stability Board's final report "Sound Practices for Responsible Adoption of Artificial Intelligence (AI)" (15 October), which describes traceability for AI agents as following what an agent did, what triggered it, what it accessed and whether it stayed within its permissions, and states that the practices are non-prescriptive and not a binding international standard. Neither is a registrable incident.

### The verification report

Points not carried over: it marked PFN's English address unverifiable, but VSO read both reports directly; it did not compute the specification's SHA-256, which VSO re-computed at vap-spec `a06626e` (`a35d5e08…19998`, matching); it could not confirm "Draft 4" of DAP, which is at vap-spec `capabilities/dap/` (VSO-VAP-DAP-001, v0.1.0 Draft 4); its draft identifier V1208PFN, its area and its questions T5 and T9 are not adopted while the case is on HOLD; its estimate of a deadline for PFN's final report is not used, because whether personal data is involved is not stated; and its SOCRadar counts for the first operator (92 hosts, 78 organisations) come from a secondary summary and are not used.

### The brief's statements about VAP

The six terms the brief uses — Integrity Layer, Provenance Layer, Cryptographic Sequence Verifiability, Evidence Pack, external anchoring and non-repudiation — are all in v1.2 (§3.1, §1.5, INT-004, §9.3, INT-006, INT-005). What the brief says about them is corrected:

- **"Recorded in a form that cannot be altered".** Anchored records are tamper-evident (INT-006), not unalterable, and completeness is verifiable only at anchor time and at batch granularity (INT-008 scope note).
- **"Enabled rapid detection and a non-repudiable investigation".** A counterfactual written in the past tense: neither PFN nor any agency uses VAP, VAP has no external implementation and no Evidence Pack has been accepted in any proceeding. VAP does not provide monitoring, intervention or override capability (§4.4.4). Non-repudiation is a SHOULD (INT-005).
- **Logins and file access on a developer system.** These are not records of AI decisions; VAP is not a general-purpose logging framework (§1.3).
- **"Proof of the attack path and identification of responsibility" for an attacker's agent.** VAP covers what an operator records and anchors about its own systems. It places no obligation on an attacker's tools, does not identify attackers and does not assess the authenticity of files taken from an attacker's server. The victims' IIS servers are not AI decision systems.
- **Evidence Pack.** v1.2 RECOMMENDS that profiles define one; its format is profile-defined and it bundles the producing operator's own records (§9.3).
- **"The urgency of adopting VAP".** Removed. It is not supported by the facts of either case, and VAP has no external implementation.
- **VCP** is the finance profile (§2.2.1) and applies to neither case.

Agents acting under delegated authority are the subject of DAP, a v0.1.0 working draft that is not released; a stolen developer account is not delegated authority. A relevant candidate in the CHANGE-002 preparation register, not adopted: F7, distinguishing a producer's assertion, an external observation and a derived result — the agency names here are a journalist's reading of an attacker's files, checked against security companies' data.

The VAP specification referenced is v1.2.0 Draft 3 (SHA-256 `a35d5e08…19998`, re-computed at vap-spec `a06626e`).

### Not recorded

Preferred Networks is not recorded (HOLD, registration undecided). TechCrunch's article is not recorded as new. Historical `excluded_counts` are not changed.

## 日本語

2件とも、vcp-site `0919659` の登録簿（118件）の新規記録にはなりません。`incidents.json` を検索してもPreferred Networksの記録はなく、NemesIISの悪用はV1209NEMESIIS（12月13日登録、12月14日に日付付きの続報3件を追加）です。

### Preferred Networks（HOLD）

VSOは12月15日、PFNの自社サイトで第1報（12月11日、日本語）と第2報（12月14日、日本語・英語）を読みました。確認できたことは次のとおりです。

- 12月8日20:09（日本時間）、第三者が侵入経路となった開発者向けシステムのアカウントを不正に取得しました。12月9日19:07に同システムへの不正アクセスを開始し、12月10日23:00頃に情報の不正取得を開始しました。
- 12月11日07:24にPFNの担当者が異常検知のアラートを認識し、09:37に緊急対策本部を設置、12:00に同システムと侵入の可能性があるシステムの緊急停止を開始し、20:00頃に第1報を公表しました。
- PFNは、お客様情報を含むソースコードおよびファイルの一部が漏えい、または漏えいした可能性があるとしています。商用サービスの運営環境で侵入が確認されたのは、Preferred Computing Platform（PFCP、深層学習・AIワークロード向けのクラウドサービス）とプリロカ（PreferredAI Localization、AIローカライズプラットフォーム）だけで、どちらも一時停止中、再開時期は示されていません。その他の商用サービスは監視を強化して継続しています。
- 漏えいしたお客様情報の不正利用による被害も、クレジットカード決済が可能なサービスへの影響も確認されていないとしています。影響を受けるお客様と取引先には個別に説明し、関係法令に基づいて関係機関への報告などを進め、外部専門機関と連携しているとしています（機関名は非公表）。

ブリーフへの訂正は次のとおりです。

- **アドレス。** ブリーフの英語のアドレス（`/en/news/pr20261214`）はPFN自身のページで、題名もブリーフのとおりです。検証報告は取得できませんでしたが、VSOが直接読みました。
- **「9日以降にアクセス・情報取得」。** 不正アクセスの開始は12月9日19:07、情報取得の開始は12月10日23:00頃です。
- **「ソースコードや顧客情報を含むファイル」。** PFNの表現は、お客様情報を含むソースコードおよびファイルの一部です。お客様や個人の数、内訳は示していません。
- **「監査証跡が不十分で検知が遅れ（約2.5日）」（UNCONFIRMED）。** アカウントの取得からアラートの認識までは約2日11時間、情報取得の開始からは約8時間です。PFNは時間の理由を述べておらず、ログについても何も書いていません。監査証跡の不足、改ざん可能性のあるログへの依存、説明責任の欠如はブリーフの推測です。PFNは分単位の経緯を公表しています。
- **AIの関与（UNCONFIRMED）。** 第1報・第2報にも、VSOが読んだどの資料にも、攻撃者がAIを使ったことや、PFCPやプリロカ上のAIモデル、ワークロード、鍵に影響があったことは書かれていません。PFNがAIを開発する会社で、停止したのがAIサービスであっても、それだけで侵入がAI事故になるわけではありません。
- **「個人情報保護法・GDPR類似要件違反疑惑」。** 誰も違反を認定していません。PFNは関係機関への報告を進めているとしていますが、報告先の名前は挙げていません。個人情報保護法では、不正の目的をもって行われたおそれがある個人データの漏えい等は、人数にかかわらず個人情報保護委員会への報告の対象で（法第26条、施行規則第7条第3号）、速やかな速報と60日以内の確報が求められます（施行規則第8条）。個人データが含まれるかは示されていません。GDPRは当てはめません。EUのデータ主体は示されていません。
- **「AI Actのログ要件（高リスクAI）とも整合」。** 当てはめません。EU市場への高リスクAIシステムの提供は示されておらず、Annex IIIのシステムについてはRegulation (EU) 2026/1744によりその義務は2027年12月2日から適用されます。

HOLDとする理由は、PFNを含め誰も侵入へのAIの関与を述べていないことです。登録簿にあるAIサービス事業者の侵害の記録は、当事者や政府がAIの関与を述べたもの、またはAIシステム自体が悪用されたもの（V1202NEOS）に拠っています。PFN、当局、信頼できる報道が攻撃者のAI利用を述べた場合、または停止中のAIサービスが扱うAIモデル、ワークロード、APIキー、顧客データへの影響が公表された場合に、判定を見直します。そうした言明がなくてもAIサービス事業者の侵害を対象に含めるとメンテナーが判断した場合も同様です。記録案は用意しましたが、公開していません。

### NemesIIS：Reutersが挙げた機関名（V1209NEMESIISへの日付付きの続報）

Reuters（Raphael Satter、12月14日。AOLの転載、16:07 UTC更新で読んだ）は、侵入の背後にいる2人のハッカーがインターネット上に露出させたデータを確認したと報じています。データには被害組織の一覧と、AIツールが標的の侵害をどう助けたかを示すログが含まれ、セキュリティ企業のデータと照合したとしています。Reutersによれば、データには連邦・州・地方の機関など約80の被害組織があり、その中にNASA、エネルギー省、特許商標庁、国立公園局、オークリッジ国立研究所、ネバダ国家安全保障サイトが含まれます。NASAでは認証情報とメールボックスのファイルが取られていました。セキュリティ企業は機関名を挙げていません。Reutersの引用では、特許商標庁は意図的な侵入を検知したが影響はごく限られ、機微なデータが侵害された証拠はないとし、エネルギー省は報告された活動を評価中とし、ケンタッキー州は悪意ある活動を検知してサーバーを隔離したとしました。NASAは原則としてコメントせず、オークリッジ、ネバダのサイト、CISAは回答せず、FBIはコメントを控えました。Reutersはツール、フレームワーク、モデルの名前を挙げていません。Nextgov（12月11日）は、進行中のセキュリティインシデントへの予防措置として国立公園局の全パスワードが再設定されたと報じ、最近公表されたMicrosoftの脆弱性（特定されていない）の悪用と関係があるとみられるとしています。

ブリーフへの訂正は次のとおりです。

- **「新たな攻撃波」。** TechCrunchの言う波は、登録済みの同じ悪用です。新しいオペレーター、脆弱性、期間は示されておらず、新規記録ではなく続報です。
- **「Artexで自律的に少なくとも80の政府システムを攻撃」。** TechCrunchは少なくとも80という数をSOCRadarとInfrawatchに帰し、自律性はツール一般の性質として書いています。Infrawatchは81台についてARTEXかそのフォークの使用をほぼ確実と評価し（記録済み）、SOCRadarは、見たARTEXの活動はほぼすべて偵察で、NemesIISによる侵入は手作業だったとしています。今回の侵入がどこまで自律的だったかは確立していません。ツールの名前はARTEXです。
- **「NASA、エネルギー省、特許庁などが対象」。** 名前は、攻撃者自身のデータをReutersが確認したことによります。名前の挙がった機関で何かを認めたのは、特許商標庁（影響がごく限られた侵入）とケンタッキー州（悪意ある活動の検知）だけで、どちらもReutersの引用です。VSOはどちらの一次の発表も見つけていません。
- **「意思決定・ツール使用の監査証跡が存在せず」（この表現ではCONTRADICTED）。** 被害組織は攻撃者自身のログから特定されており、Reutersはそのログに、AIツールがどう助けたかが記録されているとしています。これは攻撃者のファイルで、その真正性の判断はReutersとセキュリティ企業のもので、VSOのものではありません。
- **「サイバーセキュリティ規制違反」。** 誰かの違反を認定した資料はありません。CISAは12月9日にCVE-2026-142748をKnown Exploited Vulnerabilitiesカタログに加え、連邦の文民機関の是正期限を12月12日としました（報道による。VSOはカタログの項目を読んでいない）。期限を守ったかどうかは分かりません。EU AI法は米国政府のシステムに当てはめません。

12月13日に定めた条件はどちらも満たされていません。12月14日の写しでは、Huntressの最新の更新は#8のままで、Microsoftの記事の最終更新は12月12日です。どちらも件数をARTEXに帰属させず、モデルの名前も挙げていません。TechCrunchの記事はReutersとNextgovを超える一次の事実を加えていません（DO-NOT-PUBLISH-AS-NEW）。同じ記事が触れているほかの出来事（少なくとも7州での失業保険ポータルの停止、メリーランド州の非常事態（V1208MARYLAND）、ニュージャージー州とペンシルベニア州が認めた侵害、社会保障局による州との接続の一部遮断）は、その記事でもNemesIISと結び付けられておらず、本確認では審査していません。

### ブリーフの見通し

2項目とも、今後1週間の予定ではなく、公表済みのものです。Anthropicの Alignment Science Blog の記事「Pretraining Data Can Play a Large Role in Misalignment」（報道によれば12月9日。VSOは記事本体を読んでいない）と、金融安定理事会（FSB）の最終報告「Sound Practices for Responsible Adoption of Artificial Intelligence (AI)」（10月15日）です。FSBの報告は、AIエージェントのトレーサビリティを、エージェントが何をしたか、何がきっかけか、何にアクセスしたか、権限の範囲内だったかを追えることと説明し、健全実務は規範的なものではなく拘束力のある国際基準でもないとしています。どちらも登録できる事件ではありません。

### 検証報告について

採らなかった点：PFNの英語のアドレスを確認不能としていましたが、VSOは第1報・第2報を直接読みました。仕様のSHA-256を計算していませんでしたが、VSOがvap-spec `a06626e` で再計算し、一致しました（`a35d5e08…19998`）。DAPの「Draft 4」を確認できないとしていましたが、vap-spec `capabilities/dap/` にあります（VSO-VAP-DAP-001、v0.1.0 Draft 4）。ID案V1208PFN、区分、問いT5・T9は、HOLDの間は採りません。PFNの確報期限の試算は、個人データが含まれるかが示されていないため使いません。SOCRadarの1人目のオペレーターについての数（92ホスト、78組織）は二次の要約によるもので、使いません。

### ブリーフのVAPについての記述

ブリーフが使う6つの語（Integrity Layer、Provenance Layer、Cryptographic Sequence Verifiability、Evidence Pack、外部アンカリング、非否認）は、いずれもv1.2にあります（§3.1、§1.5、INT-004、§9.3、INT-006、INT-005）。それらについての記述は次のとおり訂正します。

- **「改ざん不可能な形で記録」。** アンカー済みの記録は改ざん検知可能（INT-006）であって、改変不能ではありません。網羅性（completeness）はアンカーの時点・バッチの粒度でしか検証できません（INT-008の範囲の注記）。
- **「迅速検知と非否認の調査を可能にした」。** 過去形で書かれた反実仮想です。PFNもどの機関もVAPを使っておらず、VAPに外部の実装はなく、どの手続でも受理されたEvidence Packはありません。VAPは監視・介入・オーバーライドの機能を持ちません（§4.4.4）。非否認はSHOULDです（INT-005）。
- **開発者向けシステムへのログインとファイル取得。** AIの判断の記録ではありません。VAPは汎用のロギング枠組みではありません（§1.3）。
- **攻撃者のエージェントについての「攻撃経路の事後証明と責任特定」。** VAPが扱うのは、運用者が自らのシステムについて記録しアンカーしたものです。攻撃者のツールに義務を課さず、攻撃者を特定せず、攻撃者のサーバーから得たファイルの真正性も評価しません。被害を受けたIISサーバーはAIの判断を行うシステムではありません。
- **Evidence Pack。** v1.2はプロファイルが定義することをRECOMMENDEDとしており、書式はプロファイルが定め、作成する運用者自身の記録を束ねるものです（§9.3）。
- **「VAP導入の緊急性」。** 削除します。どちらの事件の事実からも裏付けられず、VAPに外部の実装はありません。
- **VCP**は金融のプロファイル（§2.2.1）で、どちらの事件にも当てはまりません。

委任された権限のもとで動くエージェントはDAPの対象ですが、DAPはv0.1.0のWorking Draftで、未リリースです。盗まれた開発者アカウントは委任された権限ではありません。CHANGE-002準備用登録簿の関連する候補（未採択）：F7（作成者の主張、外部の観察、派生した結果を区別する）。本件の機関名は、攻撃者のファイルを記者が読み、セキュリティ企業のデータと照合したものです。

参照したVAP仕様はv1.2.0 Draft 3（SHA-256 `a35d5e08…19998`、vap-spec `a06626e` で再計算）です。

### 記録しないもの

Preferred Networksは記録しません（HOLD、登録判断保留）。TechCrunchの記事は新規として記録しません。過去の `excluded_counts` は変えません。
