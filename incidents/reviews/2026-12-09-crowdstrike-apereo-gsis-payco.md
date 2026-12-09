# CrowdStrike's Apereo CAS campaign, the Greek GSIS intrusion, NHN Payco and Australia — source review

- Review date / 確認日: **2026-12-09 (Asia/Tokyo)**
- Scope / 対象: **A 9 December 2026 monitoring brief that reported one "previously unreported" AI-assisted attack campaign, two serious incidents newly suspected of AI involvement and, outside its count, Australian breaches and the Attorney-General's remarks, together with a verification report on that brief**
- Record decision / 登録判断: **two new records**, both PUBLISH WITH CORRECTIONS: V1004APEREOCAS, V1204GSIS. **HOLD** for NHN Payco (not recorded). **Not recorded** for Australia (DO-NOT-PUBLISH-AS-NEW for the Attorney-General's remarks).

Disclosure: this review was prepared with Claude, a model made by Anthropic. CrowdStrike names two models only as comparisons for the attacker's capabilities; neither is an Anthropic model. This does not change the verdicts below.

## English

The brief counted one high-confidence AI-assisted campaign and two incidents suspected of AI involvement. After review, VSO records two: CrowdStrike's campaign, and the Greek intrusion with AI use reported by unnamed sources. NHN Payco is held. The `utm_source=chatgpt.com` parameters on the brief's links are removed in the records.

### CrowdStrike: Apereo CAS (V1004APEREOCAS)

Source: CrowdStrike Counter Adversary Operations' [analysis](https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/) (7 December), read on 9 December (Japan). Confirmed: three intrusions between 4 and 9 October 2026 against Apereo CAS single sign-on servers at a US logistics company, a multinational insurer and a US insurer, each faster and more complex than the last; a likely initial vector in an unauthenticated SpEL injection in CAS with no CVE, matching the CAS vulnerability disclosure of 8 September; and the assessment that the campaign was almost certainly conducted via a human-assisted automated agent or LLM-assisted framework. Corrections:

- **"Previously unreported" (CONTRADICTED).** CrowdStrike published it on 7 December. The victims are unnamed, and VSO had not recorded it.
- **"About 9,000 MFA secrets".** About 9,000 TOTP seeds were taken from the Oracle MFA database in Case 2 alone (the multinational insurer), within about ten minutes. The verification report could not find the figure in the primary text; VSO found it there on re-reading, so the claim is CONFIRMED.
- **What was taken** belongs to particular intrusions: SAML signing keys, Kerberos keytabs and OAuth/JWT signing material in Case 2; a wildcard TLS private key and a LAPS password in Case 3; SSO tickets for six downstream applications in Case 1.
- **"An AI agent acting on human instructions".** CrowdStrike's wording keeps two possibilities open ("agent or LLM-assisted framework"). The operator intervened at key phase transitions while the agent generated and executed most commands. A separate, moderate-confidence assessment says the model was likely custom or fine-tuned; two named models are comparisons only. No adversary is named; ARTEX is not mentioned.
- **Recommendations (UNCONFIRMED as CrowdStrike's).** CrowdStrike recommends CAS 7.3.8.3 or later, egress restrictions, monitoring of child processes of the Java CAS process, and restricting interpreters. Isolating the platform, rotating keys and preserving independent audit trails are the brief's own.

Secondary coverage is not cited in the record; VSO did not retrieve The Register's article named in the brief. Area: AI used by attackers; questions T5, T6, T10.

### Greece: GSIS (V1204GSIS)

No ministry or GSIS statement or technical report was found, so the record rests on press accounts read on 9 December (Japan): [Proto Thema, 5 December](https://en.protothema.gr/2026/12/05/hackers-may-still-be-inside-greek-government-systems-after-stealing-tax-login-details/), [Greek City Times, 6 December](https://greekcitytimes.com/2026/12/06/taxisnet-passwords-cyberattack/) (the secretary general's remarks to ERTnews), [Proto Thema, 7 December](https://en.protothema.gr/2026/12/07/four-days-of-cyberwar-at-the-general-secretariat-for-information-systems-an-unprecedented-attack-but-were-still-standing-say-officials-battling-the-hackers/), [To Vima, 8 December](https://www.tovima.com/society/ai-suspected-in-cyberattack-on-greeces-government-it-systems/) and [Parapolitika, 8 December](https://en.parapolitika.gr/greece/332896/cyberattack-on-greeces-tax-authority-the-artex-ai-hacking-tool-explained). The case was not among the two ARTEX-related cases published on 9 December (V1126HUNTRESS, V0730USFINANCE), so it is not DO-NOT-PUBLISH-AS-NEW. Corrections:

- **Detection (CONTRADICTED).** GSIS staff detected the intrusion on the morning of Friday 4 December; some sources say it had been under way for about 72 hours. 30 November is the date of reports about separate intrusions at the foreign and justice ministries, which this review does not cover.
- **Java (UNCONFIRMED).** Whether a known Java vulnerability was the entry point is a question under investigation. The secretary general said a recently disclosed Java flaw must be fixed in state applications, without calling it the entry point.
- **ARTEX (UNCONFIRMED).** Parapolitika states it without a source. The brief's Kathimerini article could not be retrieved by VSO's tools, so its URL is not treated as a checked source. No official has named ARTEX.
- **AI involvement.** The statement that AI agents were used comes from unnamed sources (Proto Thema, 5 December). The secretary general spoke on ERT, by name, about AI helping attackers find flaws; Greek City Times presents it as a general remark, Proto Thema as his account of the intruders. The verification report called the brief's "anonymous" wording partly contradicted; VSO keeps it as CONFIRMED with that note.
- **Data.** No leak of citizens' data is confirmed (the secretary general; the ministry's data protection officer), but sources report stolen tax-account login details and traces of file-extraction tools.

NIS2 may apply to the systems as public administration in an EU member state; GDPR breach duties arise only if a personal-data breach is confirmed. Area: AI used by attackers; questions T3, T10.

### NHN Payco (HOLD, not recorded)

Reuters (via [Yahoo News](https://www.yahoo.com/news/world/articles/south-koreas-nhn-payco-says-054151989.html), 8 December) reports the company's figures: about 5.7 million individual users and 360,000 merchant members, with names, mobile numbers, bank account numbers and some identification document images affected, and login credentials, payment passwords and card information not compromised; it does not mention AI. The ARTEX link comes from Korean press reports attributed to an unnamed security-industry source, who said an ARTEX console was seen on an external IP address that NHN Cloud had asked customers to check. NHN Payco's notice does not mention ARTEX, and VSO could not retrieve Yonhap's article. The 9 December update that withdrawn members are included is within the 5.7 million, not in addition to it. HOLD does not mean the reporting is false. Re-review if NHN, a Korean authority or a named investigator links the intrusion to ARTEX or to AI tooling.

URL checks: the brief's Reuters link has a slug ("more-than-57-million-users") that does not match Reuters' headline ("about 6 million users"); VSO treats it as a possibly fabricated URL and uses the syndicated copy above. `partner.payco.com` is a top page, not the notice.

### Australia (not recorded)

Woolworths was reviewed on 5 December and [not recorded](2026-12-05-doordash-miou-woolworths.md); its disclosure is of about 14 million member and customer records, not 14 million people. Australia Post's figures (about five million customers and 335,000 current and former team members) are reported from its statement, which VSO did not retrieve; neither company says AI was used. The Attorney-General's remark that AI is driving faster exploitation is commentary, not a new primary fact about either breach: DO-NOT-PUBLISH-AS-NEW. VSO could not retrieve the transcript URL in the brief, so it is not treated as a checked source.

Historical `excluded_counts` are not changed.

### The brief's statements about VAP and VCP

- **"VAP is a post-hoc verification framework"** should read "metaframework". VCP is the finance profile (§2.2.1) and does not apply to identity systems or government portals.
- **"A cryptographically valid credential is not necessarily an operation by its legitimate holder"** is right. A signature binds a record to a key (INT-005, §6.1.2), not to whoever held the key.
- **XREF and external anchoring** are specification terms (TRC-005; INT-006). XREF works only between parties that agreed in advance to log corresponding events; it is not a channel a cloud provider and its customers have by default. "External anchoring independent of the authentication platform" is VSO's application of INT-006; v1.2 does not require anchoring credentials or recording keys to sit outside the trust boundary of the system being recorded.
- **"Trail continuity before and after key revocation and reissue"** has no v1.2 requirement behind it. Anchor continuity (INT-007) concerns anchor targets, not signing-key rotation, and key-compromise declarations are candidate F12, not adopted.
- **"VAP does not prevent key theft or unauthorised operations, and does not guarantee the absence of unobserved events"** is consistent with §1.6(c) and Appendix A. VAP makes records auditable and attributable after the fact; completeness is verifiable only at anchor granularity (§4.1.2).
- **The research scenario** ("with a compromised signing key, how far can independent evidence establish who acted and how reliable the trail is") can be answered in part from v1.2: entries anchored before the compromise remain checkable (INT-006, INT-008); entries signed afterwards verify like genuine ones and can be separated only by another record, such as a counterparty's under XREF or the defender's own telemetry.

The VAP specification referenced is v1.2.0 Draft 3 (SHA-256 `a35d5e08…19998`, re-computed at vap-spec `ee5f3d7`).

## 日本語

ブリーフは、AI関与の確度が高い攻撃事例群1件と、AIの関与が疑われる重大事故2件を数えていました。確認の結果、VSOが記録するのは2件です。CrowdStrikeの事例と、匿名の関係者がAIの使用を伝えるギリシャの侵入です。NHN Paycoは保留とします。ブリーフのリンクに付いた `utm_source=chatgpt.com` は記録では外しています。

### CrowdStrike：Apereo CAS（V1004APEREOCAS）

出典：CrowdStrike Counter Adversary Operationsの[分析](https://www.crowdstrike.com/en-us/blog/crowdstrike-observed-llm-assisted-campaign-against-apereo-cas/)（12月7日）。12月9日（日本時間）に読みました。確認できたのは、2026年10月4日から9日に、米国の物流会社、多国籍保険会社、米国の保険会社のApereo CASシングルサインオン基盤に対して3件の侵入があり、回を追うごとに速く複雑になったこと、侵入口として可能性が高いのはCVE番号のないCASの認証不要のSpELインジェクションで、9月8日のCASの脆弱性公表と一致すること、そして人間が補助する自動化エージェントまたはLLM支援フレームワークを介した攻撃であることは「ほぼ確実」という評価です。訂正：

- **「未報告」（CONTRADICTED）。** CrowdStrikeが12月7日に公表しています。被害組織名は非公表で、VSOは未登録でした。
- **「約9,000件の多要素認証用の秘密情報」。** 事例2（多国籍保険会社）だけで、約10分のうちにOracleのMFAデータベースから約9,000件のTOTPシードが取得されました。検証報告は一次本文で数字を見つけられませんでしたが、VSOが読み直して本文で確認したため、CONFIRMEDとします。
- **取られたもの**は侵入ごとに異なります。SAML署名鍵、Kerberosのkeytab、OAuth/JWTの署名材料は事例2、ワイルドカードTLSの秘密鍵とLAPSのパスワードは事例3、下流の6つのアプリケーション向けのSSOチケットの生成は事例1です。
- **「人間の指示を受けるAIエージェント」。** CrowdStrikeの表現は2つの可能性を残しています（「エージェントまたはLLM支援フレームワーク」）。運用者は主要な局面の切り替わりで介入し、コマンドの大半はエージェントが生成・実行しました。モデルが独自またはファインチューニングされたものという評価は別で、中程度の確度です。名前のある2つのモデルは比較対象にすぎません。攻撃者の名前はなく、ARTEXへの言及もありません。
- **推奨策（CrowdStrikeの推奨としてはUNCONFIRMED）。** CrowdStrikeの推奨は、CASの7.3.8.3以降への更新、外向き通信の制限、Java CASプロセスの子プロセスの監視、インタプリタの制限です。基盤の隔離、鍵の再発行、独立した監査証跡の保全はブリーフ自身の提案です。

二次報道は記録の出典にしていません。ブリーフが挙げたThe Registerの記事は、VSOは取得していません。区分：攻撃者が使うAI、問いT5、T6、T10。

### ギリシャ：GSIS（V1204GSIS）

省やGSISの発表・技術報告は見つからず、記録は12月9日（日本時間）に読んだ報道に依っています。[Proto Thema（12月5日）](https://en.protothema.gr/2026/12/05/hackers-may-still-be-inside-greek-government-systems-after-stealing-tax-login-details/)、[Greek City Times（12月6日、事務総長のERTnewsでの発言）](https://greekcitytimes.com/2026/12/06/taxisnet-passwords-cyberattack/)、[Proto Thema（12月7日）](https://en.protothema.gr/2026/12/07/four-days-of-cyberwar-at-the-general-secretariat-for-information-systems-an-unprecedented-attack-but-were-still-standing-say-officials-battling-the-hackers/)、[To Vima（12月8日）](https://www.tovima.com/society/ai-suspected-in-cyberattack-on-greeces-government-it-systems/)、[Parapolitika（12月8日）](https://en.parapolitika.gr/greece/332896/cyberattack-on-greeces-tax-authority-the-artex-ai-hacking-tool-explained)です。12月9日に公開したARTEX関連の2件（V1126HUNTRESS、V0730USFINANCE）には含まれていないため、DO-NOT-PUBLISH-AS-NEWには当たりません。訂正：

- **検知時期（CONTRADICTED）。** GSISの職員が侵入を検知したのは12月4日（金）の朝で、一部の関係者はその時点で約72時間続いていたとしています。11月30日は、外務省・法務省への別の侵入が報じられた日付で、この確認の対象外です。
- **Java（UNCONFIRMED）。** 既知のJavaの脆弱性が侵入口だったかは調査中の問いです。事務総長は、最近公表されたJavaの欠陥を国のアプリケーションで修正する必要があると述べましたが、侵入口とは述べていません。
- **ARTEX（UNCONFIRMED）。** Parapolitikaは出典を示さずに書いています。ブリーフのKathimeriniの記事はVSOのツールで取得できず、そのURLは確認済みの出典として扱いません。ARTEXの名前を挙げた当局者はいません。
- **AIの関与。** AIエージェントが使われたという話は匿名の関係者によるものです（Proto Thema、12月5日）。事務総長はERTで、実名で、AIが攻撃者の欠陥発見を助けていると語りました。Greek City Timesは一般的な発言として、Proto Themaは侵入者についての説明として伝えています。検証報告はブリーフの「匿名」の記述を一部CONTRADICTEDとしましたが、VSOはこの注記つきでCONFIRMEDとします。
- **データ。** 市民のデータの流出は確認されていません（事務総長、同省のデータ保護責任者）。ただし関係者は、税務アカウントのログイン情報の取得とファイルを抜き出すツールの痕跡を伝えています。

EU加盟国の行政機関として、システムはNIS2の対象となりえます。GDPRの侵害対応の義務は、個人データの侵害が確認された場合に限って問題になります。区分：攻撃者が使うAI、問いT3、T10。

### NHN Payco（保留、記録しない）

Reuters（[Yahoo News転載](https://www.yahoo.com/news/world/articles/south-koreas-nhn-payco-says-054151989.html)、12月8日）は同社の数字として、個人会員約570万人と加盟店会員36万人、氏名・携帯電話番号・銀行口座番号と一部の身分証の画像が対象で、ログイン情報・決済パスワード・カード情報は含まれないと伝えています。AIへの言及はありません。ARTEXとの関連は、匿名の業界関係者の話を伝える韓国の報道によるもので、NHN Cloudが顧客に点検を求めた外部のIPアドレスでARTEXの管理画面が見られたという内容です。NHN Paycoの公告にARTEXの記載はなく、VSOは聯合ニュースの記事を取得できませんでした。12月9日に判明した退会済み会員は約570万人の内数で、上乗せではありません。保留は、報道が誤りだという判定ではありません。NHN、韓国の当局、または名前の出た調査者がこの侵入をARTEXやAIツールに結び付けた段階で見直します。

URLの確認：ブリーフのReutersのリンクはスラッグ（「more-than-57-million-users」）がReutersの見出し（「about 6 million users」）と合わず、捏造の疑いのあるURLとして扱い、上の転載を使います。`partner.payco.com` はトップページで、公告ではありません。

### オーストラリア（記録しない）

Woolworthsは12月5日に確認し、[記録しないと判断](2026-12-05-doordash-miou-woolworths.md)しています。開示は約1,400万件の会員・顧客の記録で、1,400万人ではありません。Australia Postの数字（顧客約500万人、現・元従業員33万5,000人）は同社の発表として報じられたもので、VSOは発表そのものを取得していません。どちらの会社もAIの使用には触れていません。司法長官の、AIが脆弱性の悪用を速めているという発言は論評で、どちらの侵害についての新しい一次事実でもないため、DO-NOT-PUBLISH-AS-NEWとします。ブリーフのトランスクリプトのURLはVSOが取得できず、確認済みの出典として扱いません。

過去の`excluded_counts`は変更しません。

### ブリーフのVAP・VCPについての記述

- **「VAPは事後検証のフレームワーク」**は「メタフレームワーク」とすべきです。VCPは金融のプロファイルで（§2.2.1）、ID基盤や政府のポータルには当てはまりません。
- **「暗号学的に正常な認証情報でも、正当な主体による操作とは限らない」**は正しい記述です。署名は記録を鍵に結び付けますが（INT-005、§6.1.2）、鍵を持っていた者には結び付けません。
- **XREFと外部アンカリング**は仕様の用語です（TRC-005、INT-006）。XREFは、対応するイベントの記録を事前に取り決めた当事者の間でしか働かず、クラウド事業者と顧客の間に初めからある経路ではありません。「認証基盤から独立した外部アンカリング」はVSOによるINT-006の応用で、v1.2は、アンカーの資格情報や記録の署名鍵を、記録される側のシステムの信頼境界の外に置くことを求めていません。
- **「鍵の失効・再発行前後の証跡連続性」**に当たるv1.2の要件はありません。アンカーの継続性（INT-007）はアンカー先についての要件で、署名鍵の切り替えとは別の概念です。鍵侵害の宣言は候補F12で、未採択です。
- **「VAPは署名鍵の窃取や不正操作を防止するものではなく、未観測イベントの不存在も保証しない」**は§1.6(c)とAppendix Aに合っています。VAPは記録を事後に監査可能・帰属可能にします。完全性を検証できるのはアンカーの単位だけです（§4.1.2）。
- **研究シナリオ**（署名鍵が侵害された状況で、独立した証拠から操作主体と証跡の信頼性をどこまで検証できるか）には、v1.2から一部答えられます。侵害の前にアンカーされた記載は照合できます（INT-006、INT-008）。侵害の後に署名された記載は本物と同じように検証を通り、見分けられるのは、XREFでの相手方の記録や防御側自身の観測データのような別の記録があるときだけです。

参照したVAP仕様はv1.2.0 Draft 3（SHA-256 `a35d5e08…19998`、vap-spec `ee5f3d7` で再計算）です。
