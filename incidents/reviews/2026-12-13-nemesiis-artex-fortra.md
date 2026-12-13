# NemesIIS exploitation and ARTEX, and Fortra's "AI-driven" event at Cobalt Strike — source review

- Review date / 確認日: **2026-12-13 (Asia/Tokyo)**
- Scope / 対象: **A 12 December 2026 monitoring brief that reported Microsoft's account of ARTEX in the mass exploitation of NemesIIS (CVE-2026-142748) as a new serious attack and Fortra's licence revocation for Cobalt Strike as a previously unreported serious incident, listed five other cases as excluded, and proposed a VAP research scenario, together with a verification report on that brief**
- Record decision / 登録判断: **two new records**, both PUBLISH WITH CORRECTIONS: V1209NEMESIIS, V1130FORTRA. The brief's five excluded cases are not recorded.

Disclosure: this review was prepared with Claude, a model made by Anthropic. Neither Microsoft nor Huntress names the models ARTEX drove, and Fortra names no AI model or provider; the discovery of NemesIIS involved OpenAI's models. None of these facts changes the verdicts below.

## English

Neither case was in the register, so neither is DO-NOT-PUBLISH-AS-NEW. The primary sources were re-read on 13 December (Japan) from stored copies made on 12 and 13 December: Microsoft's guidance (published 11 December, 21:40 UTC), Huntress's running analysis (update #8, 12 December, 13:33 UTC), Searchlight Cyber's disclosure (8 December), Fortra's status page (30 November to 8 December), the Cobalt Strike team's post (7 December) and SecurityWeek's report (9 December). The `utm_source=chatgpt.com` parameters on the brief's links are removed in the records.

### NemesIIS and ARTEX (V1209NEMESIIS)

Confirmed: CVE-2026-142748 exists, is called NemesIIS by Searchlight Cyber, which reported it to Microsoft with OpenAI on 2 December, and was fixed by the 8 December .NET Framework update, with a reboot required. Microsoft says it directly observed the use of ARTEX, an agentic offensive framework, in many of the attacks exploiting the flaw, and gives an ARTEX marker (the framework name and an intent number written into commands). Huntress's figures match the brief at its update #6. Microsoft and Huntress both say patching does not remove access an attacker already has. Corrections:

- **Scope of the ARTEX observation.** Microsoft says *many* of the attacks, not all, and names no model or AI provider.
- **"Other AI attack platforms" (UNCONFIRMED).** Microsoft says *other unidentified frameworks*; it does not call them AI.
- **Counts.** 3,247 servers at about 2,945 organisations is Huntress's update #6 (10 December, 21:16 UTC). Update #8 gives at least 3,395 servers at about 3,066 organisations. Huntress does not attribute its counts to ARTEX; the brief's own note to that effect is right.
- **Start date.** Huntress's summary says 9 December; its updates #7 and #8 refer to a first exploitation observed on 8 December.
- **"Establishing persistence".** For Microsoft's ARTEX examples these are attempts (a web shell write, privilege-escalation tools, parts of which were blocked). Huntress separately reports persistence on some servers, not attributed to ARTEX.
- **Remedies.** All five of the brief's items appear in Microsoft's or Huntress's advice; "audit trail" is the brief's word for Huntress's IIS logs and output files. The brief omits the required reboot, the separate out-of-band update for CVE-2026-105519 and Microsoft's temporary controls.
- **Reuters (CONTRADICTED as a source).** The Reuters article the brief cites is dated 10 December, not 11 December, and concerns CVE-2026-105519; it mentions NemesIIS only as a separate flaw and does not mention ARTEX. VSO read it as relayed by WHTC.
- **CVE-2026-105519.** Microsoft's "highly likely" use of agentic frameworks against this flaw is a forecast, not an observation.

The verification report said Microsoft's guidance states that Windows Server 2012 and 2012 R2 have no fix. The guidance VSO read does not say so; it refers out-of-support configurations to the applicable ESU programme. That point is not used. V1126HUNTRESS (Huntress, 7 December) began before NemesIIS was disclosed and is a separate record. Area: AI used by attackers; questions T4, T5, T6, T10.

### Fortra and Cobalt Strike (V1130FORTRA)

Confirmed: Fortra's own words, on its status page (30 November) and in the Cobalt Strike team's post (7 December), are "AI-driven cybersecurity event". Fortra disabled four externally facing services, engaged an external incident response firm, revoked all current Cobalt Strike licence keys and released 4.13.1, which rejects 4.13 licences; an engagement on 4.13 keeps working until its licence expires. Corrections:

- **AI involvement.** "AI-driven" is Fortra's description. Fortra has not said what role AI played, whether an agent was involved or whose AI it was, and SecurityWeek reports that Fortra has not revealed how AI was involved. The record's category says so.
- **29 November.** The status page's first update is 30 November, 15:38 UTC. The earlier date comes from SecurityWeek's report that email-security services were disrupted from 29 November.
- **Customer information and packages.** On 7 December the Cobalt Strike team said it *believes* they were not affected, while the investigation continues. That is a belief, not a finding.
- **"Previously unreported" (CONTRADICTED).** Fortra published the event on its status page on 30 November and SecurityWeek reported it on 9 December. VSO had not reviewed it, so it is a new record.

The verification report could not confirm the status-page address or the external investigators. VSO read the page at that address: it is Fortra's "Important Update Regarding Fortra Cobalt Strike" and it says an external incident response firm was engaged. The registration follows earlier records in which the affected organisation itself stated AI involvement without giving a basis (V1203DOORDASH, V1205INTERAC, V1120TRIPLEWHALE). Area: AI used by attackers; questions T1, T4, T10.

### The five excluded cases

The brief excluded GitLab's hidden instructions for AI agents, a campaign using 531 websites to steer AI coding agents into handing over repositories, GitHub's leak of about 4,300 internal repositories, the HashiCorp HCP Terraform breach and the Changi Airport data breach, because harm or AI involvement was unconfirmed. None is recorded here. VSO did not re-read their primary sources in this review; the verification report found none of them stating AI-agent involvement together with harm. HashiCorp was also excluded on 9 December. Historical `excluded_counts` are not changed.

### The brief's statements about VAP and VCP

- **"Distinguish the record of a fix from evidence that unauthorised access was removed."** This is a fair statement of the gap. VAP v1.2 does not link a recorded action to an evidenced outcome; that is candidate F8 in the CHANGE-002 preparation register, not adopted.
- **"RECOVERY verification".** Bounded RECOVERY (INT-009) governs recovery operations that alter an operator's own event sequence (SKIP, REBUILD, MERGE, CHECKPOINT). It is not a test that a compromised system has recovered.
- **"XREF, external anchoring, an independent Evidence Pack".** XREF (TRC-005) is optional and applies between parties that log corresponding events under a profile. Anchored records are tamper-evident (INT-006), and post-anchor omission or split-view presentation is detectable at anchor granularity (INT-008); an Evidence Pack lets an offline third party run those checks (§9.3). These check records, not servers: access nobody recorded is outside the framework (§11.1; Appendix A, Pre-measurement drop), as the brief itself said. Where keys and anchoring credentials sit matters too: v1.2 does not require them to be outside the trust boundary of the system recorded, and R2 and F12 are unadopted candidates.
- **"Independent observation of unauthorised persistent access".** VAP provides no monitoring, intervention or override capability (§4.4.4). The item is not a VAP research task as worded.
- **"Effectiveness of credential revocation", "integrity of software distribution".** VAP does not determine whether a revocation took effect, and checking a vendor's download packages is outside it (§1.3). For VAP's own signing keys, F12 asks how compromise, revocation, expiry and rotation are told apart; it is unadopted.
- **TRC-003** asks that system state be reconstructable from the records kept; it reaches only what was recorded.
- **VCP** is the finance profile (§2.2.1) and applies to neither case.

The VAP specification referenced is v1.2.0 Draft 3 (SHA-256 `a35d5e08…19998`, re-computed at vap-spec `2f5f15d`), with the CHANGE-002 preparation register at the same commit.

## 日本語

どちらの事例も登録簿に未登録で、DO-NOT-PUBLISH-AS-NEWには当たりません。一次情報は、日本時間12月13日に、12月12〜13日に保存された写しで読み直しました。Microsoftのガイダンス（12月11日21:40 UTC公開）、Huntressの随時更新の分析（更新#8、12月12日13:33 UTC）、Searchlight Cyberの公表（12月8日）、Fortraの状況ページ（11月30日〜12月8日）、Cobalt Strikeチームの記事（12月7日）、SecurityWeekの記事（12月9日）です。ブリーフのリンクに付いた `utm_source=chatgpt.com` は記録では外しています。

### NemesIISとARTEX（V1209NEMESIIS）

確認できたこと：CVE-2026-142748は実在し、Searchlight CyberがNemesIISと呼んでいます。SearchlightがOpenAIと共同で12月2日にMicrosoftに報告し、12月8日の.NET Frameworkの更新で修正されました（再起動が必要）。Microsoftは、この脆弱性を悪用する攻撃の多くで、エージェント型攻撃フレームワークARTEXの使用を直接観測したとし、ARTEXの痕跡（コマンドに書き込まれるフレームワーク名とインテント番号）を示しています。Huntressの数値は更新#6の時点でブリーフと一致します。MicrosoftもHuntressも、修正では攻撃者がすでに得たアクセスは除去されないとしています。訂正は次のとおりです。

- **ARTEXの観測の範囲。** Microsoftは攻撃の「多く」としており、すべてではありません。モデルやAIの提供元の名前もありません。
- **「その他のAI攻撃基盤」（UNCONFIRMED）。** Microsoftの表現は「特定できていないほかのフレームワーク」で、AIだとは書いていません。
- **件数。** 約2,945組織・3,247台はHuntressの更新#6（12月10日21:16 UTC）の数値です。更新#8では約3,066組織で少なくとも3,395台です。Huntressは件数をARTEXに帰属させておらず、その旨のブリーフの注記は正しいです。
- **開始日。** Huntressの要約は12月9日ですが、更新#7と#8は12月8日に最初の悪用を観測したと書いています。
- **「永続化の確立」。** MicrosoftのARTEXの例では試行です（Webシェルの書き込み、権限昇格ツール。一部は遮断）。Huntressは別に一部のサーバーでの永続化を報告していますが、ARTEXには帰属させていません。
- **対策。** ブリーフの5項目はすべてMicrosoftかHuntressの助言にあります。「監査証跡」は、HuntressのいうIISログと出力ファイルをブリーフが言い換えたものです。ブリーフは、再起動が必要なこと、CVE-2026-105519の別の定例外の更新、Microsoftの暫定策を落としています。
- **Reuters（出典としてはCONTRADICTED）。** ブリーフが挙げるReutersの記事は12月11日ではなく12月10日付で、CVE-2026-105519についての記事です。NemesIISには別の脆弱性として触れるだけで、ARTEXには触れていません。VSOはWHTCの転載で読みました。
- **CVE-2026-105519。** この脆弱性にエージェント型のフレームワークが使われる可能性が「非常に高い」というMicrosoftの記述は予測で、観測ではありません。

検証報告は、Windows Server 2012と2012 R2には修正がないとMicrosoftのガイダンスが述べているとしていました。VSOが読んだガイダンスにはその記述はなく、サポート外の構成については該当するESUプログラムを確認するよう書いているだけです。この点は使っていません。V1126HUNTRESS（Huntress、12月7日）はNemesIISの公表より前に始まっており、別の記録です。区分は「攻撃者による AI の利用」、問いはT4、T5、T6、T10です。

### FortraとCobalt Strike（V1130FORTRA）

確認できたこと：状況ページ（11月30日）とCobalt Strikeチームの記事（12月7日）でのFortra自身の言葉は「AI-driven cybersecurity event」です。Fortraは外部公開の4サービスを無効にし、外部の事故対応会社に依頼し、Cobalt Strikeの現行ライセンスキーをすべて失効させ、4.13のライセンスを拒否する4.13.1を公開しました。4.13での作業はライセンスの期限まで動きます。訂正は次のとおりです。

- **AIの関与。** 「AI-driven」はFortraの説明です。Fortraは、AIの役割、エージェントが関わったか、誰のAIかを示しておらず、SecurityWeekも、AIがどう関わったかをFortraは明らかにしていないと伝えています。記録の区分にもそう書いています。
- **11月29日。** 状況ページの最初の更新は11月30日15:38 UTCです。それより前の日付は、メールセキュリティのサービスが11月29日から乱れたとするSecurityWeekの報道によるものです。
- **顧客情報とパッケージ。** 12月7日、Cobalt Strikeのチームは影響を受けていないと「考える」とし、調査は続いているとしました。見解であって、結論ではありません。
- **「未報告」（CONTRADICTED）。** Fortraは11月30日に状況ページで公表しており、SecurityWeekは12月9日に報じています。VSOはまだ確認していなかったため、新しい記録とします。

検証報告は、状況ページのアドレスと外部の調査者を確認できていませんでした。VSOはそのアドレスのページを読みました。Fortraの「Important Update Regarding Fortra Cobalt Strike」で、外部の事故対応会社に依頼したと書かれています。登録は、被害を受けた組織自身が根拠を示さずにAIの関与を述べた過去の記録（V1203DOORDASH、V1205INTERAC、V1120TRIPLEWHALE）に従っています。区分は「攻撃者による AI の利用」、問いはT1、T4、T10です。

### 除外された5件

ブリーフは、GitLabがAIエージェント向けの隠れた指示を埋め込んだ件、531のウェブサイトでAIコーディングエージェントにリポジトリを渡させようとした活動、GitHubの内部リポジトリ約4,300件の流出、HashiCorp HCP Terraformの侵害、チャンギ空港の情報流出を、被害やAIの関与が確認されていないとして除外していました。いずれもここでは記録しません。VSOは本確認でこれらの一次情報を読み直していません。検証報告は、AIエージェントの関与と被害の両方を示す一次情報をどれについても見つけていません。HashiCorpは12月9日にも除外しています。過去の `excluded_counts` は変えません。

### ブリーフのVAPとVCPについての記述

- **「脆弱性の修正記録と、実際に不正アクセスが排除されたことの証拠を区別する」。** 欠けている点を正しく述べています。VAP v1.2は、記録された操作を、効果を示す証拠に結び付けていません。CHANGE-002準備用登録簿の候補F8で、未採択です。
- **「RECOVERYの検証」。** 範囲を限ったRECOVERY（INT-009）は、運用者自身の事象の並びを変える復旧操作（SKIP、REBUILD、MERGE、CHECKPOINT）を扱うものです。侵害された系が回復したことを確かめる仕組みではありません。
- **「XREF、外部アンカリング、独立したEvidence Pack」。** XREF（TRC-005）は任意で、プロファイルのもとで対応する事象を記録する当事者の間に当てはまります。アンカー済みの記録は改ざん検知可能（tamper-evident）で（INT-006）、アンカー後の省略や見せ分けはアンカーの粒度で検出できます（INT-008）。Evidence Packは、その確認をオフラインの第三者が行えるようにします（§9.3）。確かめられるのは記録であってサーバーではなく、ブリーフ自身が述べたとおり、誰も記録しなかったアクセスは枠組みの外にあります（§11.1、付録A「Pre-measurement drop」）。鍵やアンカーの資格情報の置き場所も関わります。v1.2はそれらを記録される系の信頼境界の外に置くことを求めておらず、R2とF12は未採択の候補です。
- **「不正な永続アクセスの独立観測」。** VAPは監視・介入・上書きの機能を持ちません（§4.4.4）。この書き方ではVAPの研究課題になりません。
- **「認証情報失効の実効性」「ソフトウェア配布基盤の完全性」。** VAPは失効が効いたかどうかを判断せず、ベンダーのダウンロードパッケージの確認はその外にあります（§1.3）。VAP自身の署名鍵について、侵害・失効・期限切れ・更新をどう区別するかはF12が問うており、未採択です。
- **TRC-003**は、残された記録から系の状態を再構成できることを求めますが、記録されたものにしか届きません。
- **VCP**は金融のプロファイル（§2.2.1）で、どちらの事例にも当てはまりません。

参照したVAP仕様はv1.2.0 Draft 3（SHA-256 `a35d5e08…19998`、vap-spec `2f5f15d` で再計算）で、CHANGE-002準備用登録簿も同じコミットのものです。
