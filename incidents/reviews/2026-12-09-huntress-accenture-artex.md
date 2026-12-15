# Huntress's ARTEX-linked intrusions and Accenture's ARTEX-style financial sector intrusion — source review

- Review date / 確認日: **2026-12-09 (Asia/Tokyo)**
- Scope / 対象: **An 8 December 2026 monitoring brief that reported two investigators' accounts as previously unreported serious AI agent attacks, listed five other cases as excluded, and proposed a VAP research scenario, together with a verification report on that brief**
- Record decision / 登録判断: **two new records**, both PUBLISH WITH CORRECTIONS: V1126HUNTRESS, V0730USFINANCE. The brief's five excluded cases are not recorded.

Disclosure: this review was prepared with Claude, a model made by Anthropic. ARTEX works by driving external language models; neither report names the model used. Neither fact changes the verdicts below.

## English

Neither case was in the register, so neither is DO-NOT-PUBLISH-AS-NEW. The brief called both "previously unreported"; that is not right in the sense of public reporting, since each investigator had published its own account (Huntress on 7 December, Accenture on 1 December), but neither had been reviewed by VSO. Both primary sources named in the brief exist and match it in their figures; the `utm_source=chatgpt.com` parameters on the brief's links are removed in the records. The brief's headings call both cases attacks by AI agents. In both, AI involvement is the investigator's assessment, worded "assess is linked" by Huntress and held at moderate confidence by Accenture, which observed no ARTEX-specific markers. No independent technical verification by a major outlet or a government agency was found for either.

### Huntress (V1126HUNTRESS)

Source: Huntress's [analysis](https://www.huntress.com/blog/detecting-artex-intrusions) by Mark O'Halloran and Lindsey O'Donnell-Welch (7 December), read on 9 December (Japan). Confirmed: at least four incidents since 15 November that Huntress assesses are linked to ARTEX; more than 270 commands in under an hour, 82 of them in ten minutes; and, at an organisation being onboarded to Huntress while already compromised, a script added to checkout pages to capture payment information, a persistence mechanism that restored it when removed, access to credentials and secrets, and tampering with the build and deployment pipeline. Corrections:

- **"Audit logs" (UNCONFIRMED).** Huntress says the attackers altered or removed *some system logs* to hinder the investigation. It does not call them audit logs. The brief's VAP section builds on the audit-log reading.
- **The 270 commands.** They come from "one incident on November 26". Huntress does not say it was the checkout-page incident.
- **26 November.** It is the date of the incident Huntress handled during onboarding; when the compromise began is not disclosed.
- **"AI used: ARTEX".** ARTEX is a framework that drives external language models, not an AI model, and Huntress names no model. The link rests on traits Huntress lists (zz-prefixed JSP files, artx_* files, a leaked intent ID, echo test commands, LLM-style delimiters, Chinese section labels).
- **Recommendations (UNCONFIRMED as Huntress's).** Of the brief's four measures, only log preservation is close to Huntress's advice (a separately monitored, tamper-protected SIEM). Build-pipeline integrity checks, continuous checkout-page tamper detection and credential revocation are the brief's own; Huntress also lists monitoring for activity spikes, limiting internet-facing assets, patching, MFA and segmentation.
- **Not stated.** Whether payment data was actually taken, from how many customers, how the attackers got in, and whether the script and its persistence have been removed.

The report cites a New York Times account linking ARTEX to US government intrusions; VSO's [hold on those intrusions](2026-12-06-alibaba-cli-us-agencies-hold.md) is unchanged. Area: AI used by attackers; questions T3, T4, T6, T10.

### Accenture APEX Labs (V0730USFINANCE)

Source: Accenture APEX Labs' [alert](https://accenture.github.io/cyber-intelligence/artex-intrusion/) (TLP:CLEAR, "December 2026"), read in full on 9 December (Japan) from the published page and its source in the public [Accenture/cyber-intelligence](https://github.com/Accenture/cyber-intelligence) repository. The verification report could not date it; the [commit that added it](https://github.com/Accenture/cyber-intelligence/commit/25baa6f2b1fb511f2855ceb7b40a1c8781aa3a7e) is dated 1 December 2026 (16:15 UTC−5) and was merged a minute later in pull request #6. accenture.github.io is the Pages site of Accenture's GitHub organisation, already used as a primary source in V1115MICOLLAB. Every figure in the brief matches (start 30 July, investigation in October, 0.9 seconds, 13 documents in 19 seconds, about 8.6 GB in about 8,000 files, moderate confidence). Corrections:

- **The victim** is "a US-based financial sector organization", industry label financial services; whether it is a bank is not stated.
- **The AI assessment** is "ARTEX-derived or comparable agentic tooling" at moderate confidence, resting on the automated, high-velocity pattern and a ScopeWeaver console (an ARTEX derivative) on the attacker's IP address in October. The brief omits three limits Accenture states: no ARTEX-specific markers were observed; the characteristics are not unique to ARTEX; and the evidence does not establish when the console was deployed or whether it was used in July. Activity began on 30 July, before the earliest publicly documented malicious use of ARTEX in August.
- **Uploaded files.** Accenture confirms the writes of .aspx and .html files but says that does not by itself establish they ran as web shells.
- **The access path**, which the brief summarises as weak account recovery and authentication management, is set out in the report: failed password sweep, reset abuse, an attacker-enrolled TOTP factor, administrator sign-in, self-registration, then an API Management key to SAS tokens for Azure storage.

Area: AI used by attackers; questions T3, T5, T10.

### The five excluded cases

The brief excluded HashiCorp, NHN Payco, LG Energy Solution, WHI Holdings and LLM Council because AI involvement was unconfirmed or the harm was unclear. None is in the register and none is recorded here. The verification report notes points that go beyond the brief's one-line reasons, which VSO has not checked against primary sources:

- **HashiCorp**: the report gives HCSEC-2026-64 (7 December) as the company's notice; the leak of release signing keys is a researcher's claim that HashiCorp has not confirmed.
- **NHN Payco**: Korean outlets report that an ARTEX console was seen on an IP address linked to the NHN Cloud intrusion behind the leak. That is a press report, not an investigator's or a regulator's finding. Watch: re-review if NHN, a Korean authority or a named investigator links the intrusion to ARTEX.
- **WHI Holdings**: what was halted was the share offering and the listing procedure, after a cloud-storage breach without MFA; no AI involvement is mentioned.
- **LLM Council**: a newly published vulnerability (CVE-2026-77304), not a known one updated, and not an incident.

Historical `excluded_counts` are not changed.

### The brief's statements about VAP and VCP

- **"VAP/VCP"** should read "VAP". VCP is the finance profile (§2.2.1: trading systems, market infrastructure, risk management and credit-scoring AI); it does not cover payment pages, build pipelines, identity systems or document storage. "Direct application to VCP payment systems is unverified" should say that VCP does not apply.
- **"The evidence base for judging legitimacy is itself under attack"** is a fair reading of Huntress's log finding, with "some system logs" in place of audit logs.
- **The research scenario** ("if an attacker altered business systems, the build platform and internal audit logs, how far can independent external anchors establish the reliability of the trail") can be answered in part from v1.2 as written, after the fact and only for records a party anchored under VAP. Entries anchored before a compromise remain checkable against their anchors (INT-006); alteration of anchored entries is tamper-evident; post-anchor omission and split-view presentation are detectable at anchor granularity (INT-008), and completeness is verifiable only at anchor time and batch granularity (§4.1.2). Entries changed or removed before anchoring, and events never recorded, are outside what anchors show (§11.1; Appendix A, Pre-measurement drop). The answer also depends on where keys and anchoring credentials sit: v1.2 does not require them to be outside the trust boundary of the system being recorded, and who operates an anchor target (R2) and key-compromise declarations (F12) are unadopted candidates in the CHANGE-002 preparation register.
- **"Shared Assurance Core: external anchoring, integrity verification, XREF, RECOVERY"**: these are Shared Assurance Core elements (§1.5), but XREF (TRC-005) needs parties that agreed in advance to log corresponding events, and bounded RECOVERY (INT-009) governs an operator's own recovery operations; neither applies to an attacker's actions. The scenario should not be read as a test of detecting or stopping an attack. VAP provides no monitoring, intervention or override capability (§4.4.4).
- **"Cannot prove the absence of unobserved events"** is right (§1.6(c); Appendix A).

The VAP specification referenced is v1.2.0 Draft 3 (SHA-256 `a35d5e08…19998`, re-computed at vap-spec `ee5f3d7`), with the CHANGE-002 preparation register at the same commit.

## 日本語

どちらの事例も登録簿に未登録で、DO-NOT-PUBLISH-AS-NEWには当たりません。ブリーフは2件を「未報告」としていましたが、公表の意味では正しくありません。どちらも調査会社が自ら公表しています（Huntressは12月7日、Accentureは12月1日）。ただし、VSOはまだ確認していませんでした。ブリーフが挙げた一次情報は2件とも実在し、数値も一致します。ブリーフのリンクに付いた `utm_source=chatgpt.com` は記録では外しています。ブリーフの見出しは2件ともAIエージェントによる攻撃としていますが、AIの関与はどちらも調査会社の評価です。Huntressの表現は「関連すると評価する」、Accentureは中程度の確度で、ARTEX固有の痕跡は観測していません。大手報道機関や政府機関による独立した技術的な検証は、どちらについても見つかっていません。

### Huntress（V1126HUNTRESS）

出典：Mark O'HalloranとLindsey O'Donnell-WelchによるHuntressの[分析](https://www.huntress.com/blog/detecting-artex-intrusions)（12月7日）。日本時間12月9日に読みました。確認できたこと：11月15日以降、ARTEXに関連するとHuntressが評価する事案が少なくとも4件あること。1時間足らずで270回を超えるコマンド（うち82回は10分間）。侵害を受けたままHuntressの導入が進められていた組織で、決済情報を取得するためのスクリプトが決済ページに加えられ、削除しても永続化の仕組みが復元したこと、認証情報とシークレットへのアクセス、ビルド・デプロイのパイプラインの改ざん。訂正は次のとおりです。

- **「監査ログ」（UNCONFIRMED）。** Huntressの記述は、調査を妨げようとして*一部のシステムログ*を改変・削除したというものです。監査ログとは書いていません。ブリーフのVAPの節は、監査ログという読み方を前提にしています。
- **270回のコマンド。** 「11月26日のある事案」の数値で、Huntressはそれが決済ページの事案だとは述べていません。
- **11月26日。** Huntressが導入の途中で対応した事案の日付です。侵害がいつ始まったかは示されていません。
- **「使用AI：ARTEX」。** ARTEXは外部の言語モデルを動かすフレームワークで、AIモデルではありません。Huntressはモデルの名前を挙げていません。関連の根拠は、Huntressが挙げる特徴（zzで始まるJSPファイル、artx_*のファイル、漏れ出たインテントID、echoによるテストコマンド、LLMに特有の区切り記号、中国語の見出し）です。
- **推奨対策（Huntressの推奨としてはUNCONFIRMED）。** ブリーフの4項目のうち、Huntressの助言に近いのはログの保全（別に監視され改ざんから保護されたSIEM）だけです。ビルド基盤の完全性検証、決済ページの継続的な改ざん検知、認証情報の失効はブリーフ自身の提案です。Huntressは、活動の急増の監視、公開資産の削減、パッチ管理、多要素認証、ネットワークの分離も挙げています。
- **示されていないこと。** 決済情報が実際に取られたか、何人分か、攻撃者がどう侵入したか、スクリプトと永続化の仕組みが取り除かれたか。

報告は、ARTEXを米国の政府機関への侵入と結び付けるNew York Timesの報道に触れていますが、それらの侵入についてのVSOの[保留](2026-12-06-alibaba-cli-us-agencies-hold.md)は変えません。区分は「攻撃者による AI の利用」、問いはT3、T4、T6、T10です。

### Accenture APEX Labs（V0730USFINANCE）

出典：Accenture APEX Labsの[アラート](https://accenture.github.io/cyber-intelligence/artex-intrusion/)（TLP:CLEAR、「December 2026」）。日本時間12月9日に、公開ページと、公開リポジトリ[Accenture/cyber-intelligence](https://github.com/Accenture/cyber-intelligence)にあるその元のファイルで全文を読みました。検証報告は公表日を特定できていませんでしたが、[追加したコミット](https://github.com/Accenture/cyber-intelligence/commit/25baa6f2b1fb511f2855ceb7b40a1c8781aa3a7e)の日時は2026年12月1日16時15分（UTC−5）で、1分後にプルリクエスト#6でマージされています。accenture.github.ioはAccentureのGitHub組織のPagesサイトで、V1115MICOLLABでも一次情報として使っています。ブリーフの数値（7月30日の開始、10月の調査、0.9秒、19秒で13文書、約8,000ファイル・約8.6 GB、中程度の確度）はすべて一致します。訂正は次のとおりです。

- **被害組織**は「米国の金融セクターの組織」で、業種の表示は金融サービスです。銀行かどうかは示されていません。
- **AIについての評価**は「ARTEX由来または同等のエージェント型ツール」で、確度は中程度です。根拠は、自動化された高速な実行のパターンと、10月に攻撃者のIPアドレスにあったScopeWeaver（ARTEXの派生ツール）の画面です。ブリーフは、Accentureが示す3つの限定を落としています。ARTEX固有の痕跡は観測されていないこと、特徴はARTEXに固有ではないこと、画面がいつ置かれたか、7月に使われたかは証拠から分からないことです。活動の開始（7月30日）は、公に記録されたARTEXの最初の悪用（8月）より前です。
- **アップロードされたファイル。** Accentureは.aspxと.htmlのファイルの書き込みを確認していますが、それだけではウェブシェルとして実行されたとはいえないとしています。
- **侵入の経路**は、ブリーフが「アカウント復旧機構や認証管理の不備」とまとめたもので、報告に順を追って書かれています。パスワードの総当たりの失敗、リセットの悪用、攻撃者が登録したTOTP、管理者としてのサインイン、自己登録、そしてAPI ManagementのキーからAzureのストレージ用のSASトークンへ、という流れです。

区分は「攻撃者による AI の利用」、問いはT3、T5、T10です。

### 除外された5件

ブリーフは、HashiCorp、NHN Payco、LG Energy Solution、WHIホールディングス、LLM Councilを、AIの関与が未確認であるか被害が不明だとして除外していました。いずれも登録簿になく、ここでも記録しません。検証報告は、ブリーフの一行の理由を超える点を挙げていますが、VSOは一次情報と照合していません。

- **HashiCorp**：検証報告は同社の告知をHCSEC-2026-64（12月7日）としています。リリース署名鍵の流出は研究者の主張で、HashiCorpは確認していません。
- **NHN Payco**：韓国の報道は、流出の発端となったNHN Cloudへの侵入に関係するIPアドレスでARTEXの画面が見られたと伝えています。報道であって、調査会社や当局の所見ではありません。監視を続け、NHN、韓国の当局、または名前の出た調査者がこの侵入をARTEXと結び付けた場合に見直します。
- **WHIホールディングス**：中止されたのは株式の売出しと上場の手続で、MFAのないクラウドストレージへの侵入が原因です。AIの関与には触れていません。
- **LLM Council**：既知の脆弱性の更新ではなく、新たに公開された脆弱性（CVE-2026-77304）で、事故ではありません。

過去の `excluded_counts` は変えません。

### ブリーフの VAP と VCP についての記述

- **「VAP/VCP」**は「VAP」とすべきです。VCPは金融のプロファイルで（§2.2.1：取引システム、市場インフラ、リスク管理、信用スコアリングのAI）、決済ページ、ビルドのパイプライン、本人確認の仕組み、文書のストレージは対象ではありません。「VCPの決済システムへの直接適用も未検証」は、VCPは当てはまらないと書くべきです。
- **「操作の正当性を判断するための証拠基盤そのものが攻撃対象になっている」**は、監査ログを「一部のシステムログ」と読み替えれば、Huntressのログについての所見の妥当な読み方です。
- **研究シナリオ**（攻撃者が業務システム、ビルド基盤、内部監査ログをすべて改ざんした場合でも、独立した外部アンカーでどこまで証跡の信頼性を検証できるか）は、v1.2の本文から一部答えられます。ただし事後の確認で、当事者がVAPのもとでアンカーした記録に限られます。侵害の前にアンカーされた記載はアンカーと照合でき（INT-006）、アンカー済みの記載の改変は改ざん検知可能（tamper-evident）で、アンカー後の欠落と相手によって異なる内容を見せること（split-view）はアンカー単位で検出できます（INT-008）。完全性を検証できるのはアンカーの時点とバッチの単位だけです（§4.1.2）。アンカーの前に変えられた・消された記載と、記録されなかったイベントは、アンカーが示せる範囲の外にあります（§11.1、Appendix AのPre-measurement drop）。答えは鍵とアンカーの認証情報の置き場所にも左右されます。v1.2はそれらを記録される側のシステムの信頼境界の外に置くことを求めておらず、アンカー先を誰が運用するか（R2）と鍵の侵害の宣言（F12）は、CHANGE-002準備用登録簿の未採択の候補です。
- **「Shared Assurance Coreの外部アンカリング、完全性検証、XREF、RECOVERY」**：いずれもShared Assurance Coreの要素ですが（§1.5）、XREF（TRC-005）は対応するイベントを記録することを事前に取り決めた当事者が必要で、範囲を限ったRECOVERY（INT-009）は運用者自身の復旧操作を律するものです。どちらも攻撃者の行為には当てはまりません。このシナリオを、攻撃を検出・阻止する試験として読むべきではありません。VAPは監視・介入・オーバーライドの機能を持ちません（§4.4.4）。
- **「未観測イベントの不存在まで証明できるわけではない」**は正しい記述です（§1.6(c)、Appendix A）。

参照したVAP仕様はv1.2.0 Draft 3（SHA-256 `a35d5e08…19998`、vap-spec `ee5f3d7` で再計算）と、同じコミットのCHANGE-002準備用登録簿です。
