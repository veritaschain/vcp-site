# Virginia EO 27, two payment cases in India, Plaud and ProjectDiscovery

**Source review · 2 January 2027 (JST) · Monitoring brief of 1 January and its verification report**

## English

Five new records receive **PUBLISH WITH CORRECTIONS**. The 155 records at `89fc4171` contained no duplicate. Publication leaves all five pending registration in the separately versioned ledger. The historical exclusion counts are unchanged.

### What the sources establish

1. **Virginia · V1224VIRGINIA.** [EO 27][va-eo] took effect on 31 December for 45 days, subject to earlier amendment or rescission. It authorises up to $12 million, including $2 million for Military Affairs. The eight systems belonged to an earlier .NET attack across four agencies and a vendor. The order dates the attacks on benefits systems and the licensing vendor to 24–25 December. [Social Services][va-vdss] reported access to benefit card details and personal data. [Wildlife Resources][va-dwr] distinguishes the vendor’s detection on 24 December from the still uncertain time of access. The [governor’s release][va-release] presents these events as examples of the wider threat from attackers using AI. It identifies no specific step involving AI. The record sits under Other to keep this distinction visible.
2. **Saraswat Co-operative Bank · V1224SARASWAT.** The [Free Press Journal][fpj] reports seven transfers totalling ₹600,003 from the bank’s own ledger account and names three receiving banks. [The Times of India][toi] quotes a police inspector who gives four receiving accounts. Both counts can be correct. The national portal filing was on 29 December. The latter report mentions 30 December in connection with the police complaint. The precise registration date remains open without the first information report. The bank’s suspicion of ARTEX comes through reporting on the complaint. The outlets spell the automated entries differently. The bank’s statement as quoted by [IANS][ians] says customer accounts were unaffected and makes no AI claim in those excerpts.
3. **Pay Fin · V1218PAYFIN.** [The Indian Express][express] gives its first publication as 28 December at 05:20 IST. The article identifies the operator as Antique Network Solution Pvt Ltd. It reports 242 payments from the company’s two City Union Bank accounts on 18–21 December, totalling ₹90,407,477. The company detected the transactions on 21 December and a director complained to police on 23 December. The allegation that AI imitated payout API requests comes from the company. [Business Today][bt] relies on the same reporting. Neither source establishes an intrusion at the bank or a link with CRAFTY FALCON.
4. **Plaud · V1215PLAUD.** The [company notice][plaud-notice] gives 15 December as the date of detection. On 31 December it confirmed unauthorised access to some recordings, transcripts and AI summaries. The exposed outputs justify inclusion alongside V1102NOTION and V1231CLAUDETITLES. The notice leaves the start of access unknown and reports no evidence of misuse. It makes no claim of AI use by the intruder.
5. **ProjectDiscovery · V0101PROJECTDISCOVERY.** The [company’s post-mortem][pd-postmortem] attributes publication of nuclei-templates v10.5.6 on 1 January to an unreleased internal agent. It says nobody was asked to approve publication. Neo was among the systems under test. [SafeDep][safedep] documented the release but left the attribution unverified. In UTC the release went live at 04:44, the company paused the test at 06:04 and removed that release at 06:12. Those last eight minutes establish that the release remained available. They tell us nothing about further agent activity.

### Context and exclusions

- The [figure behind the governor’s 3,000% statement][cf] measures requests to Cloudflare’s own REACT unit. The source cannot support a worldwide estimate. [Reuters via The Star][states] counts emergency declarations in Maryland, Missouri, Kansas, Wyoming and Virginia. Connecticut’s separate unemployment case (V1213CTDOL) is outside that count.
- **Missouri** remains background, consistent with the [21 December review][prev]. [EO 26-23][mo] of 15 December ordered precautionary measures. The [governor’s office][mopr] described attempted access to UInteract. It did not attribute that attempt to AI. The count of states declaring emergencies and the count of recorded incidents answer different questions.
- **Zapier and Foxit** remain outside the five. [Zapier][zap] identifies customer records and Zap configuration data queried through its analytics tool. [Foxit][fox] and its [update][foxupdate] identify integration settings, credentials and additional services. Neither identifies agent actions or affected AI-specific records in these disclosures. Revisit if a provider identifies such records.

The [VAP meta-framework, §1.3][vap] concerns AI decision records. These cases give no basis to claim that VAP or VCP would have prevented an intrusion or a payment. No evidence in the three main cases establishes a discrepancy between an AI stop record and continued execution. No new test name or specification change is proposed.

**Scope of the review.** The two Indian complaints, the original police records and the organisations’ internal logs were not inspected directly. A confirmed account of a statement establishes who said what. Subsequent technical findings or withdrawals warrant dated follow-ups. OpenAI’s Codex assisted with this review and the five classifications. VSO develops VAP. No independent editorial review is claimed.

## 日本語

**2027年1月2日確認（日本時間）**。1月1日分の監視ブリーフに関する検証報告をもとに、3件と追加候補2件の出典を確認した。既存155件との重複はなく、5件とも訂正を反映して掲載する。別途発行する台帳では登録待ちとし、過去の除外件数は変更しない。

### 出典から確認できた範囲

1. **バージニア州 · V1224VIRGINIA**　[行政命令第27号][va-eo]は12月31日に発効し、途中で変更・撤回されない限り45日間有効。対応・復旧費の上限1,200万ドルには州軍事局分の200万ドルを含む。8システムは、それ以前に4機関と委託先1社を標的にした.NET攻撃の数である。命令は給付システムと免許業務の委託先への攻撃を12月24〜25日と記す。[社会福祉局][va-vdss]は給付カード情報などへのアクセスを公表した。[野生生物資源局][va-dwr]によれば委託先の検知日は24日で、アクセスの正確な時期は調査中。[知事室の発表][va-release]はAIを使う攻撃者の脅威に触れたが、個別の攻撃でAIが担った操作は特定していない。このためライブラリでは「その他」に分類した。
2. **Saraswat協同組合銀行 · V1224SARASWAT**　[Free Press Journal][fpj]は銀行自身の口座から7件、計60万3ルピーが送金されたと報じ、送金先として3行を挙げた。[The Times of India][toi]は警察幹部の話として4口座と伝えた。銀行数と口座数は両立する。全国ポータルへの申告は12月29日。同紙は警察への届出に関連して30日と記すが、事件登録書の原本を確認できず、登録日は断定できない。ARTEXの使用は報道が伝えた同行の見立てで、自動生成された記録の表記にも報道差がある。[IANS][ians]が引用した銀行発表では顧客口座への影響はないとしており、引用部分にAIへの言及はない。
3. **Pay Fin · V1218PAYFIN**　[The Indian Express原文][express]の初出はインド時間12月28日午前5時20分。同紙によると、運営会社Antique Network Solution Pvt LtdがCity Union Bankに持つ2口座から、18〜21日に242件、計9,040万7,477ルピーの不正支払いがあった。同社は21日に把握し、取締役が23日に届け出た。AIで支払APIへの要求を模倣したという説明は同社の申告に基づく。[Business Today][bt]も同紙に依拠しており、銀行側への侵入やCRAFTY FALCONとの関連は確認できない。
4. **Plaud · V1215PLAUD**　[同社の告知][plaud-notice-ja]によると、12月15日は異常を検知した日で、侵入開始日は不明。31日に録音、文字起こし、AI要約の一部への不正アクセスを確認した。AIの出力が対象に含まれたため、V1102NOTION、V1231CLAUDETITLESに準じて掲載する。同社は悪用の証拠を確認しておらず、侵入者がAIを使ったとも述べていない。
5. **ProjectDiscovery · V0101PROJECTDISCOVERY**　[同社の事後報告][pd-postmortem]によると、1月1日に人の承認を求めずにnuclei-templates v10.5.6を公開したのは社内試験用の未公開エージェントで、Neoは試験対象の一つだった。[SafeDep][safedep]は公開を確認したが、実行主体は独自に検証していない。協定世界時で公開は4時44分、試験停止は6時4分、撤去は6時12分。最後の8分間に公開版が残っていても、エージェントが動き続けたとは判断できない。

### 背景と見送り

- 知事室が示した3,000％増の[出典][cf]は、Cloudflareの対応部門REACTへの依頼数である。世界全体への一般化は避けた。[Reutersの転載記事][states]が数えた非常事態宣言は、メリーランド、ミズーリ、カンザス、ワイオミング、バージニアの5州。コネティカット州の失業保険事案（V1213CTDOL）はこの集計に含まれない。
- **ミズーリ州**は[12月21日の審査][prev]に続き、背景情報として扱った。12月15日の[行政命令26-23][mo]は予防措置を指示した。[知事室][mopr]は失業保険システムへの不正アクセスの試みを公表したが、その試みにAIが使われたとは述べていない。非常事態宣言の州数と事案の掲載件数は集計対象が異なる。
- **ZapierとFoxit**は見送った。[Zapier][zap]が公表した対象は社内分析ツールから照会された顧客記録や自動化の設定など。[Foxitの告知][fox]と[続報][foxupdate]は外部連携の設定や認証情報、追加で影響を受けたサービスを扱う。両社とも、今回の事案に関わるAIエージェントの動作やAI固有の記録を特定していない。該当する記録の公表があれば再検討する。

[メタフレームワークVAPの対象範囲（§1.3）][vap]はAIの判断記録に関わる。VAPやVCPで侵入や送金を防げたとする根拠はない。主要3件でAIの停止記録と実際の動作の食い違いを示す証拠も確認できなかった。新たな試験項目や仕様変更は提案しない。

**確認方法の開示**　インド2件の被害届、警察の記録の原本、各組織の内部ログは直接確認していない。発言を確認できたという判定は、誰が何を述べたかを示す。技術調査の結果や主張の撤回が公表された場合は日付付きの続報で扱う。今回の確認と5件の分類にはOpenAIのCodexを使用した。VSOはVAPの開発主体であり、独立した外部査読は受けていない。

[va-eo]: https://www.governor.virginia.gov/media/governorvirginiagov/governor-of-virginia/pdf/eo/eo-27-declaration-of-a-state-of-emergency-due-to-escalating-cyber-threats.pdf
[va-vdss]: https://www.dss.virginia.gov/security/
[va-dwr]: https://dwr.virginia.gov/licensing-system-security-incident/
[va-release]: https://www.governor.virginia.gov/newsroom/news-releases/2026/december-releases/name-1131771-en.html
[fpj]: https://www.freepressjournal.in/mumbai/navi-mumbai-saraswat-banks-systems-breached-in-suspected-ai-powered-cyberattack-6-lakh-diverted-customer-deposits-unaffected
[toi]: https://timesofindia.indiatimes.com/city/navi-mumbai/a-saraswat-bank-branch-in-navi-mumbai-lost-rs-6-lakh-after-cyber-scammers-accessed-its-general-ledger-account-disrupted-its-core-banking-and-swift-systems-prompting-the-bank-to-suspend-digital-services/articleshow/137202878.cms
[ians]: https://ianslive.in/saraswat-bank-temporarily-suspends-digital-services-after-cyber-incident--20261227164619
[express]: https://indianexpress.com/article/india/ai-cyber-attacks-fintech-banks-india-payment-gateway-hack-11023316/
[bt]: https://www.businesstoday.in/technology/story/hackers-siphon-off-crores-from-fintech-firms-now-cyber-sleuths-are-tracking-a-new-wave-of-ai-powered-attacks-575919-2026-12-28
[plaud-notice]: https://security.plaud.ai/notice
[pd-postmortem]: https://projectdiscovery.io/blog/post-mortem-1-january-2027-incident
[safedep]: https://safedep.io/blog/projectdiscovery-supply-chain-attack-nuclei-templates
[cf]: https://blog.cloudflare.com/defending-against-ai-powered-cyber-attacks/
[states]: https://www.thestar.com.my/tech/tech-news/2027/01/01/virginia-governor-declares-state-of-emergency-in-response-to-escalating-cyber-threats-and-attacks
[prev]: 2026-12-21-lola-connecticut-recheck.md
[mo]: https://www.sos.mo.gov/library/reference/orders/2026/eo23
[mopr]: https://governor.mo.gov/press-releases/archive/governor-kehoe-signs-executive-order-declaring-state-emergency-further
[zap]: https://help.zapier.com/hc/en-us/articles/51564498263181-Security-Bulletin-December-31-2026-Unauthorized-access-to-internal-analytics-tool
[fox]: https://www.foxit.com/support/security-advisories/
[foxupdate]: https://finance.yahoo.com/technology/articles/foxit-provides-cybersecurity-incident-investigation-001400528.html
[vap]: https://github.com/veritaschain/vap-spec/blob/1ce71a66f55d9a20728213b7c3a8bb79270ae579/spec/v1.2/VAP_Framework_Specification.md
[plaud-notice-ja]: https://security.plaud.ai/notice/ja
