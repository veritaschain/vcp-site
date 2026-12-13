# Lightdash's account of an attack by "a fleet of AI agents", and three further accounts of NemesIIS exploitation — source review

- Review date / 確認日: **2026-12-14 (Asia/Tokyo)**
- Scope / 対象: **A 13 December 2026 monitoring brief that reported an attack on Lightdash Cloud as a previously unreported serious incident and a Lupovis post as major new information on the NemesIIS exploitation already registered, and proposed five VAP research tasks and a verification scenario, together with a verification report on that brief**
- Record decision / 登録判断: **one new record**, PUBLISH WITH CORRECTIONS: V1206LIGHTDASH. **Three dated follow-ups** are added to V1209NEMESIIS (Lupovis, Infrawatch, SOCRadar); no new record is made for them.

Disclosure: this review was prepared with Claude, a model made by Anthropic. Lightdash names no AI model or provider used in the attack. One of the sources added to V1209NEMESIIS, SOCRadar, names a DeepSeek model; Anthropic competes with DeepSeek. None of these facts changes the verdicts below.

## English

Lightdash was not in the register, so it is not DO-NOT-PUBLISH-AS-NEW. The Lupovis post concerns exploitation that is registered as V1209NEMESIIS, so it is not a new incident; it is also more than a repeat, because it reports victims and an assessment that no source in that record gave. The primary sources were read on 14 December (Japan) from stored copies: Lightdash's report (copy of 13 December, 01:32 UTC) and status page, Lupovis (13 December, 11:30 UTC), Infrawatch (13 December, 09:29 UTC), SOCRadar (12 December, 17:16 UTC), and again Microsoft's guidance and Huntress's running analysis (copies of 12 December). The `utm_source=chatgpt.com` parameters on the brief's links are removed in the records. All three addresses the brief gave exist and are the pages it describes.

### Lightdash (V1206LIGHTDASH)

Confirmed: in a report dated 8 December, Lightdash says an attacker operated inside Lightdash Cloud from 09:46 UTC on 6 December to 02:10 UTC on 7 December; that a BigQuery connection test sent the server's own Google identity token to an endpoint the attacker chose; that export files of 47 organisations were downloaded from shared EU storage; and that a flaw in the checks on user SQL for the DuckDB engine let cached dbt project files be read. The assessment of AI involvement is Lightdash's own: it says fingerprints suggest "an autonomous attack using a fleet of AI agents" and that the tooling resembles ARTEX, and it also says it found no direct identifier of the framework in its logs, that the resemblance does not show who operated it, and that the attacker and the intent are not established. Corrections:

- **Who says AI agents were involved.** The brief's heading gives no subject. It is the affected company's assessment, hedged in the company's own words; no model or provider is named, and no other party's analysis was found. The record's category says so, and the record is not treated as an ARTEX incident.
- **47 organisations.** This is the number whose export files were downloaded by one route. A handful of organisations had dbt project files read by a second route, one of them outside the 47, and user names and email addresses on an internal instance were accessed by a third. The brief omits the names and email addresses.
- **"About 16 hours".** The window in the report is 16 hours and 24 minutes; probes on 26 October, 23 November and early on 6 December came before it.
- **"Recovery completed on 11 December".** That is when the status page marked the incident resolved. Service returned just after midnight UTC on 8 December, and the report says the investigation is ongoing.
- **"Encryption keys".** The key in question is Lightdash's own. "No evidence" is the company's statement during an investigation that has not finished.
- **Causes.** The report gives two advisory identifiers (GHSA-xrw9-27fh-f28w and GHSA-r366-33mp-92px), says both flaws affect self-hosted deployments, and describes a third route, through an internal instance, that is still under review. VSO did not read the advisory pages.
- **"Storage separated per customer" (UNCONFIRMED).** The report says each instance now has its own storage. Lightdash Cloud has shared instances, so that is not separation per customer on the report's wording. The verification report marked this contradicted; the record says unconfirmed, because the report does not describe how organisations on a shared instance are kept apart.
- **Evidence given to customers.** Confirmed: an evidence packet of the data accessed, a complete list of each customer's files the attacker could see with whether each was downloaded, and preserved copies. The report mentions no hashes, signatures or independent timestamps. These are not VAP Evidence Packs.
- **"Previously unreported" (CONTRADICTED).** Lightdash disclosed the incident on its public status page from 7 December and published the report on 8 December. The verification report found no press coverage in the outlets it checked. VSO had not reviewed the incident, so it is a new record.

The registration follows earlier records in which the affected organisation itself stated AI involvement (V1203DOORDASH, V1205INTERAC, V1120TRIPLEWHALE, V1130FORTRA); here the company also states the limits of its own assessment. Area: AI used by attackers; questions T1, T2, T5, T10.

### NemesIIS: Lupovis, Infrawatch and SOCRadar (follow-ups on V1209NEMESIIS)

**Lupovis (11 December).** Confirmed as Lupovis's account: at least ten servers at at least seven unnamed organisations, about 5.5 GB from a South Korean pharmaceutical company in the post's summary (about 4.5 GB from SharePoint in its body), and a test-results table of 40,001 rows at an Indian diagnostic laboratory. Corrections to the brief:

- **"Forensic investigation".** The post analyses data that Lupovis says it obtained from the operator's infrastructure. It is not an investigation commissioned by a victim, and no victim has confirmed it.
- **"The AI agent was told it was a legitimate penetration test".** This is Lupovis's assessment, stated as one because it cannot see the operator's screen. It rests on the wording of the operator's status reports and on the exploit's README. No prompt, agent log or configuration file is cited.
- **Framework and model.** None is named. Lupovis does not mention ARTEX and does not link this operator to what Microsoft observed. The follow-up does not attribute this activity to ARTEX.
- **Period.** 8 to 11 December in Lupovis's figure, not 9 to 11.
- **Remedies.** Three of the brief's five (isolating compromised devices, independent monitoring of external access, confirmation of authorisation by the owner of the target system) are not in the post.

**Infrawatch (11 December) and SOCRadar (12 December).** The brief did not cite these; the verification report found them. Infrawatch says it is almost certain that a Chinese-speaking actor used ARTEX or a fork to plant 123 web shells on 81 US government servers in under 13 hours, from logs in an open directory on the actor's staging server; it names no model and no agency and says it told CISA before publishing. SOCRadar describes a second operator from files on that operator's server in Singapore: loaders on 532 IIS servers in 56 countries, 23 organisations intruded by hand, and on the same server an ARTEX installation backed by a DeepSeek model. SOCRadar says almost all of the ARTEX activity it found was unauthenticated reconnaissance, that the NemesIIS intrusions were worked by hand outside the ARTEX folders, and that the files do not show whether ARTEX agents wrote the exploit. The follow-up says the same and does not go further.

**Why follow-ups and not DO-NOT-PUBLISH-AS-NEW or new records.** Each of the three is a primary analysis with facts that V1209NEMESIIS did not hold: victims by sector, a second basis for the ARTEX link, and the first model named. Each also concerns the same flaw and the same wave of exploitation, rests on attacker-side files and has no confirmation from a victim, so none is made a separate record. The conditions VSO set on 13 December for a follow-up (Microsoft or Huntress attributing a count to ARTEX or naming a model) are not met: Huntress's latest update is still #8, and neither names a model in the copies read.

### The verification report

Three points in the verification report are not carried over. It could not read the register and saw 114 records on the public page; the register at vcp-site `275f10f` held 116, including V1209NEMESIIS and V1130FORTRA, which is why the Lupovis item is a follow-up and not part of a first registration. It said the DAP working draft was unpublished; DAP v0.1.0 Draft 4 is published in vap-spec under `capabilities/dap/`. Its CVSS score, its date for CISA's catalogue and a second-hand report of a Sophos confirmation came from search excerpts or secondary sources and are not used.

### The brief's statements about VAP and VCP

The brief closed by saying its proposals are research proposals and do not mean a demonstrated effect on incidents. That is right, and the notes below keep to it.

- **"An independent authorisation trail from the owner of the system acted on", and the scenario in which an instruction looks authorised but the owner never approved it.** The Accountability Layer records an operator, the last approval and a delegation chain with scope and validity (§4.4.3). Those are entries in the recording operator's own records: they show what was stated, not that the person stating it had authority over the target (§1.6(c); candidate F11, not adopted). Cross-party provenance (XREF, TRC-005) lets parties that log corresponding events under a profile be compared, and a missing counterparty record is then itself evidence; it applies only between parties that arranged it. The DAP working draft (v0.1.0 Draft 4, not released, no implementation) describes a topology in which the party that mediates access to a principal's resources keeps its own log; it states that it is not an authorisation protocol and does not decide whether an access was lawful. In Lupovis's account the operator kept no such record and the owners of the servers were party to no arrangement, so nothing in VAP reaches that case. As a research question the scenario is fair if stated with its condition: where the party directing an agent and the owner of the system acted on each keep and anchor a record of a grant, can a third party detect that they disagree. A sentence in a prompt saying that a test is authorised is an input to the agent, not a grant recorded by the owner.
- **"Evidence Packs generated per victim organisation".** An Evidence Pack in v1.2 is a bundle of the recording operator's own events, audit paths, AnchorRecords, anchor proofs, public keys and policies for offline checking (§9.3). Its format is left to profiles, and v1.2 defines no per-customer pack. Lightdash is not reported to implement VAP, and an attacker makes no VAP records. What Lightdash sent customers shows that such material is asked for after an incident; it is not an example of an Evidence Pack.
- **"Distinguish the trail of viewing from that of external transfer".** The framework defines no separate event classes for the two; action types are left to profiles (§4.2.2). The DAP working draft defines separate read and external-transfer events and a transfer-closure invariant for an operator's own agent, measured at that operator's logging point. Neither describes an intruder's reads of a storage bucket, and an access that was never recorded is outside the framework (§11.1; Appendix A, Pre-measurement drop).
- **"Separate customers' trails and disclose selectively".** A Merkle inclusion proof lets one event be checked against an anchored root without the rest of the batch (§4.1.3, Mechanism B). That is VSO's reading; v1.2 has no rule on selective disclosure between customers, and the Completeness Invariant is stated per batch (INT-008), not per customer. Crypto-shredding (§6.3) is erasure, not disclosure control.
- **"After-the-fact verification that does not depend on the attacker's records".** What a defender recorded and anchored can be checked without anything from the attacker. What the defender did not record cannot. The three accounts added to V1209NEMESIIS rest on files from attackers' servers, and VAP does not assess whether such files are authentic (question T10).
- **VCP** is the finance profile (§2.2.1) and applies to neither case.

The VAP specification referenced is v1.2.0 Draft 3 (SHA-256 `a35d5e08…19998`, re-computed at vap-spec `163f38f`), with the CHANGE-002 preparation register and the DAP working draft at the same commit. Stage disclosure: VAP has no external implementation, and no Evidence Pack has been accepted in any proceeding.

### Not recorded

The five cases excluded on 13 December were not re-read in this review and are not recorded. Historical `excluded_counts` are not changed.

## 日本語

Lightdashは登録簿に未登録で、DO-NOT-PUBLISH-AS-NEWには当たりません。Lupovisの記事は、V1209NEMESIISとして登録済みの悪用についてのもので、新規の事件ではありません。ただし、その記録のどの出典にもなかった被害組織と評価を伝えているため、単なる再掲でもありません。一次情報は、日本時間12月14日に、保存された写しで読みました。Lightdashの報告（12月13日01:32 UTCの写し）と状況ページ、Lupovis（12月13日11:30 UTC）、Infrawatch（12月13日09:29 UTC）、SOCRadar（12月12日17:16 UTC）、そしてMicrosoftのガイダンスとHuntressの随時更新の分析（12月12日の写し）です。ブリーフのリンクに付いた `utm_source=chatgpt.com` は記録では外しています。ブリーフが挙げた3つのアドレスはすべて実在し、内容もブリーフの説明どおりのページです。

### Lightdash（V1206LIGHTDASH）

確認できたこと：12月8日付の報告で、Lightdashは、攻撃者が12月6日09:46 UTCから12月7日02:10 UTCまでLightdash Cloudの内部で活動したこと、BigQueryの接続テストがサーバー自身のGoogleのIDトークンを攻撃者の指定したエンドポイントに送ったこと、EUの共有ストレージから47組織のエクスポートファイルがダウンロードされたこと、DuckDBエンジン向けの利用者SQLの検査の欠陥でdbtプロジェクトのキャッシュファイルが読まれたことを述べています。AIの関与の評価はLightdash自身のものです。同社は、痕跡が「an autonomous attack using a fleet of AI agents」を示唆し、ツールの挙動はARTEXに似ているとする一方、ログにフレームワークの直接の識別子は見つかっていない、似ていることは運用者を示さない、攻撃者も意図も確定していない、とも述べています。訂正は次のとおりです。

- **AIエージェントの関与を誰が述べているか。** ブリーフの見出しには主語がありません。被害を受けた会社の評価で、同社自身の言葉で留保が付いています。モデルや提供元の名前はなく、ほかの当事者による分析も見つかっていません。記録の区分にもそう書き、ARTEXの事件としては扱いません。
- **47組織。** 一つの経路でエクスポートファイルをダウンロードされた組織の数です。第二の経路で少数の組織のdbtプロジェクトのファイルが読まれ（うち1組織は47組織の外）、第三の経路で内部インスタンスの利用者の氏名とメールアドレスがアクセスされました。ブリーフは氏名とメールアドレスを落としています。
- **「約16時間」。** 報告の期間は16時間24分です。その前に、10月26日、11月23日、12月6日未明の探索がありました。
- **「復旧完了12月11日」。** 状況ページが解決済みと表示した日です。サービスは12月8日の0時（UTC）過ぎに再開しており、報告は調査が続いているとしています。
- **「暗号鍵」。** Lightdash自身の鍵です。「証拠はない」は、終わっていない調査の途中での同社の説明です。
- **原因。** 報告は勧告の識別子を2つ挙げ（GHSA-xrw9-27fh-f28w、GHSA-r366-33mp-92px）、どちらもセルフホスト版に影響するとし、内部インスタンスを通る第三の経路は調査中だとしています。VSOは勧告のページを読んでいません。
- **「顧客単位でのストレージ分離」（UNCONFIRMED）。** 報告は、インスタンスごとに専用のストレージを持つようにしたとしています。Lightdash Cloudには共有インスタンスがあるため、報告の書き方では顧客単位の分離ではありません。検証報告はCONTRADICTEDとしていましたが、共有インスタンス上の組織どうしがどう分けられているかを報告は述べていないため、記録ではUNCONFIRMEDとしました。
- **顧客に渡された証拠。** 確認できました。アクセスされたデータの証拠一式、攻撃者から見えた各顧客のファイルの完全な一覧とダウンロードの有無、保全された複製です。報告はハッシュ、署名、独立のタイムスタンプには触れていません。これはVAPのEvidence Packではありません。
- **「未報告」（CONTRADICTED）。** Lightdashは12月7日から公開の状況ページで事故を公表し、12月8日に報告を公開しています。検証報告は、確認した範囲の媒体で報道を見つけていません。VSOはまだ確認していなかったため、新しい記録とします。

登録は、被害を受けた組織自身がAIの関与を述べた過去の記録（V1203DOORDASH、V1205INTERAC、V1120TRIPLEWHALE、V1130FORTRA）に従っています。今回は、会社が自らの評価の限界もあわせて述べています。区分は「攻撃者による AI の利用」、問いはT1、T2、T5、T10です。

### NemesIIS：Lupovis、Infrawatch、SOCRadar（V1209NEMESIISへの続報）

**Lupovis（12月11日）。** Lupovisの説明として確認できたこと：名前を伏せた少なくとも7組織の少なくとも10台、韓国の製薬会社から約5.5GB（記事の要約。本文ではSharePointから約4.5GB）、インドの臨床検査機関の40,001行の検査結果テーブル。ブリーフへの訂正は次のとおりです。

- **「フォレンジック調査」。** 記事は、Lupovisがオペレーターのインフラから入手したとするデータの分析です。被害組織の依頼による調査ではなく、被害組織による確認もありません。
- **「AIエージェントに正規のペネトレーションテストであるかのような指示が与えられていた」。** Lupovisの評価です。オペレーターの画面は見えないので評価にとどまる、と記事自身が断っています。根拠はオペレーターの状況報告の文言とエクスプロイトのREADMEで、プロンプト、エージェントのログ、設定ファイルは挙げられていません。
- **フレームワークとモデル。** 名前は挙がっていません。LupovisはARTEXに触れず、このオペレーターをMicrosoftの観測と結び付けてもいません。続報も、この活動をARTEXに帰属させていません。
- **期間。** Lupovisの図では12月8〜11日で、9〜11日ではありません。
- **対策。** ブリーフの5項目のうち3つ（侵害機器の隔離、外部アクセスの独立監視、対象システムの所有者による認可の確認）は記事にありません。

**Infrawatch（12月11日）とSOCRadar（12月12日）。** ブリーフは引いておらず、検証報告が見つけたものです。Infrawatchは、攻撃者のステージング用サーバーの公開ディレクトリにあったログをもとに、中国語話者の攻撃者がARTEXかそのフォークを使ったことはほぼ確実だとし、13時間足らずで米国の政府機関のサーバー81台にWebシェル123個が設置されたとしています。モデルの名前も機関の名前も挙げておらず、公表の前にCISAに知らせたとしています。SOCRadarは、シンガポールにあるオペレーターのサーバーのファイルをもとに、2人目のオペレーターを記しています。56か国のIISサーバー532台へのローダーの設置、手作業での23組織への侵入、そして同じサーバーにあったDeepSeekのモデルを使うARTEXの環境です。SOCRadarは、見つかったARTEXの活動のほぼすべては認証なしの偵察で、NemesIISによる侵入はARTEXのフォルダーの外で手作業で行われ、ARTEXのエージェントがエクスプロイトを書いたかどうかはファイルからは分からない、としています。続報もそのとおりに書き、それ以上は述べていません。

**続報とし、DO-NOT-PUBLISH-AS-NEWにも新規記録にもしない理由。** 3つはどれも一次の分析で、V1209NEMESIISになかった事実を含みます。分野ごとの被害組織、ARTEXとの結び付きの2つ目の根拠、初めて挙がったモデルの名前です。一方で、どれも同じ脆弱性の同じ悪用の波についてのもので、攻撃者側のファイルに依っており、被害組織による確認がないため、別の記録にはしません。VSOが12月13日に続報の条件としたこと（MicrosoftかHuntressが件数をARTEXに帰属させるか、モデルの名前を挙げること）は満たされていません。Huntressの最新の更新は#8のままで、読んだ写しではどちらもモデルの名前を挙げていません。

### 検証報告について

検証報告のうち3点は採っていません。検証報告は登録簿を読めず、公開ページで114件と見ていましたが、vcp-site `275f10f` の登録簿は116件で、V1209NEMESIISとV1130FORTRAを含んでいます。Lupovisの件を初回登録の一部ではなく続報としたのはこのためです。検証報告はDAPのWorking Draftを未公開としていましたが、DAP v0.1.0 Draft 4はvap-specの `capabilities/dap/` で公開されています。CVSSの値、CISAのカタログへの追加日、Sophosが確認したという伝聞は、検索結果の抜粋や二次情報によるもので、使っていません。

### ブリーフのVAPとVCPについての記述

ブリーフは最後に、提案は研究提案であり、実証済みの事故防止効果を意味しないと書いていました。そのとおりで、以下もその範囲にとどめます。

- **「操作対象の所有者による独立した認可証跡」と、指示が正当な権限を持つように見えても所有者が承認していない場合の検証シナリオ。** Accountability Layerは、運用者、最後の承認、範囲と有効期間を持つ委任の連鎖を記録します（§4.4.3）。これは記録する運用者自身の記録の中の記載で、何が述べられたかを示すものであり、述べた者が対象について権限を持っていたことは示しません（§1.6(c)、候補F11、未採択）。当事者間の相互参照（XREF、TRC-005）は、プロファイルのもとで対応する事象を記録する当事者どうしを照合できるようにし、その場合は相手方の記録がないこと自体が証拠になります。当てはまるのは、あらかじめ取り決めた当事者の間だけです。DAPのWorking Draft（v0.1.0 Draft 4。未リリースで、実装はありません）は、本人の資源へのアクセスを仲介する当事者が自らの記録を持つ構成を記していますが、認可のプロトコルではなく、アクセスが適法だったかどうかも判断しないと明記しています。Lupovisの説明では、オペレーターはそうした記録を残しておらず、サーバーの所有者はどの取り決めの当事者でもないため、VAPはこの事例に届きません。研究の問いとしては、条件を付ければ妥当です。エージェントに指示する当事者と、操作される系の所有者が、それぞれ付与の記録を残してアンカーしている場合に、両者の食い違いを第三者が検出できるか、という問いです。テストは認可されているというプロンプトの中の一文は、エージェントへの入力であって、所有者が記録した付与ではありません。
- **「被害組織単位のEvidence Pack生成」。** v1.2のEvidence Packは、記録する運用者自身の事象、監査経路、AnchorRecord、アンカーの証明、公開鍵、ポリシーを束ね、オフラインで確かめられるようにするものです（§9.3）。形式はプロファイルに委ねられており、v1.2は顧客単位のパックを定義していません。LightdashがVAPを実装しているとは報告されておらず、攻撃者はVAPの記録を作りません。Lightdashが顧客に送ったものは、事故の後にこうした資料が求められることを示していますが、Evidence Packの実例ではありません。
- **「データ閲覧と外部転送の証跡の区別」。** 枠組みはこの2つを別の事象の種別として定義しておらず、操作の種別はプロファイルに委ねられています（§4.2.2）。DAPのWorking Draftは、運用者自身のエージェントについて、読み取りと外部への転送を別の事象とし、転送の閉包の不変量を定義していますが、測るのはその運用者の記録点を通ったものです。どちらも、侵入者がストレージのバケットを読んだことを記述するものではなく、一度も記録されなかったアクセスは枠組みの外にあります（§11.1、付録A「Pre-measurement drop」）。
- **「顧客間の証跡分離と選択的開示」。** Merkleの包含証明を使えば、バッチのほかの事象を示さずに、1つの事象をアンカー済みのルートと照合できます（§4.1.3、Mechanism B）。これはVSOの読みです。v1.2には顧客間の選択的開示の規定がなく、Completeness Invariantはバッチ単位で述べられていて（INT-008）、顧客単位ではありません。crypto-shredding（§6.3）は消去であって、開示の制御ではありません。
- **「攻撃者側の記録に依存しない事後検証」。** 防御側が記録してアンカーしたものは、攻撃者からの資料なしに確かめられます。防御側が記録しなかったものは確かめられません。V1209NEMESIISに加えた3つの説明は攻撃者のサーバーにあったファイルに依っており、そうしたファイルが本物かどうかをVAPは評価しません（問いT10）。
- **VCP**は金融のプロファイル（§2.2.1）で、どちらの事例にも当てはまりません。

参照したVAP仕様はv1.2.0 Draft 3（SHA-256 `a35d5e08…19998`、vap-spec `163f38f` で再計算）で、CHANGE-002準備用登録簿とDAPのWorking Draftも同じコミットのものです。段階開示：VAPに外部の実装はなく、いずれかの手続で受理されたEvidence Packもありません。

### 記録しないもの

12月13日に除外した5件は本確認では読み直しておらず、記録しません。過去の `excluded_counts` は変えません。
