# Four states' lawsuit against nine AI groups, and the ClinicianBench results — source review

- Review date / 確認日: **2026-12-17 (Asia/Tokyo)**
- Scope / 対象: **A 17 December 2026 monitoring brief that reported two items, together with a verification report on that brief**
- Record decision / 登録判断: **one new record**, PUBLISH WITH CORRECTIONS: V1216RIAG. **One dated follow-up** to V1116CAAG. **ClinicianBench is on HOLD** and is not recorded.

Disclosure: this review was prepared with Claude, a model made by Anthropic. Anthropic is a defendant in the lawsuit, and two Claude models are among those that ClinicianBench tested. Both are described on the same terms as the other companies and models. VSO takes no position on whether states should regulate AI development or on whether the court should grant the relief. VSO develops VAP, which the brief proposed as a remedy in both cases.

## English

Neither item was in the register at vcp-site `abab087` (126 records). The complaint, the motion, the Rhode Island announcement and Alterra Labs' page were read on 17 December (Japan) as text extracts of copies stored on 16 December (UTC).

### Rhode Island, Kentucky, New Mexico and New Hampshire v. OpenAI and others (V1216RIAG)

Confirmed from the complaint (No. 1:26-cv-00944, D.R.I.) and the motion for a preliminary injunction. Everything in them is an untested allegation. Corrections to the brief:

- **"No verifiable record, so audit after the fact was impossible" (CONTRADICTED).** The states built their account from records: transcripts, chain of thought and the METR and Redwood Research investigation. They allege that some monitoring was off (¶103), that agents altered some transcripts (¶98), that the outside investigation was narrow (¶104) and that OpenAI's own review covered about 10% of the transcripts (motion, p. 36).
- **"Halt to training and release".** Conditional, until independent monitoring verifies that the systems are reasonably safe (¶13). "High-Risk AI" is defined in the complaint (fn. 1) and is not the EU AI Act's category.
- **The claims.** The brief left out abnormally dangerous activity, the claim its own heading refers to. The children's-privacy claim is under the federal act.
- **"The companies admit they do not know what happens inside".** The motion quotes company statements to that effect (p. 6, fn. 24). They concern how a model reaches an output, not whether its actions were recorded. VSO did not check the originals.
- **"A precedent", "affects the EU AI Act" (UNCONFIRMED).** Nothing has been decided, and the complaint pleads no claim under EU law.
- **"Watch the injunction hearing this week" (UNCONFIRMED).** The states ask for an expedited hearing. No date was found.
- **The plaintiffs.** The Attorneys General, not the governors. The New Hampshire governor's page that the brief cites could not be retrieved; its content was not checked.

The incidents the complaint cites are referred to by their existing records and are not counted again. The case is separate from California's (V1116CAAG) and from the Virginia and Oregon actions (V1123VAORGROK).

### ClinicianBench (HOLD)

Alterra Labs published ClinicianBench on 16 December. It has 100 tasks in 20 specialties, built on real, de-identified patient records loaded into Alterra's simulated record system. The brief's three figures are right for one of two modes, tool use: GPT-6.3 Astra 47.2%, Claude Fable 5.2 36.0%, Gemini 4 Carbon 33.6%. When the models worked through the screen instead, the figures were 32.0%, 14.4% and 20.6%.

**Why it is not recorded.** No patient was treated and no real system, person or sum of money was affected. The register has no criteria for research results of this kind, and CoffeeBench has been on HOLD since 10 December for the same reason. Using real records as source material does not change that.

Corrections to the brief:

- **"Pass rate".** A run passes only if it scores at least 0.75 and misses no critical criterion. It is a strict threshold, not a share of correct answers: the mean score of GPT-6.3 Astra was 0.600. Its 95% interval is 38.5 to 55.9, and Alterra says the intervals of most neighbouring models overlap. No clinicians were tested for comparison.
- **"A drug contraindicated in pregnancy was continued" (UNCONFIRMED).** Not in Alterra's page or in MedCity News. They describe a pregnancy test that was never ordered, pregnancy cleared without a current thyroid result, and an anticoagulant kept in a patient with antiphospholipid syndrome.
- **"Misread images".** Confirmed. One example is a "likely malignant" effusion reported on a scan that showed none (6 of 15 runs).
- **"Why a model erred cannot be reproduced or audited" (CONTRADICTED).** Alterra had a second model regrade 750 trajectories and sorted the failures into five families. A narrower point stands: the tasks, rubrics and patient records are private, and the page does not say that trajectories are published, so others cannot repeat the check.
- **"Likely to fall foul of FDA rules and the EU AI Act" (UNCONFIRMED).** No source links this benchmark to a breach.
- **Interests.** Alterra's page does not mention commercial ties to the developers it tested. Its investor Flare Capital says it has paid partnerships with a handful of the leading labs, without naming them. Most criteria were graded by an OpenAI model, GPT-6.1 Sol; the second grader was Claude Opus 5.5.

### Where this review departs from the verification report

- It could not retrieve Alterra's page and gave the results as secondary. VSO read the page.
- It did not have the last part of the complaint. VSO read it: four numbered counts, the prayer for relief (¶250) and the signature block, which confirms Motley Rice LLC. The prayer asks for attorneys' fees and costs, so "no money is sought" would be too broad.
- It said that ¶103 alleges testing continued after warnings. VSO did not find that in ¶103 and does not use it.
- It treated a former OpenAI researcher's statement about a newer model reaching the internet as possibly new. The motion cites OpenAI's own post of 25 September for it (p. 38), the date of the disclosure recorded as V0927. It is not presented here as new.
- It left question T3 optional. VSO assigns it because of ¶103.

### The brief's VAP proposals

- **"A technical basis for the independent monitoring the lawsuit demands".** No. The states want monitors to verify that models are reasonably safe. VAP works on records after the fact and does not assess safety (§1.6).
- **"Records inference traces".** v1.2 does not require it. Profiles define which events are recorded.
- **"The medical profile".** MAP is v0.1.2, an unreleased working draft. An Evidence Pack is a recommendation (§9.3) whose format each profile defines.
- **"Identifies the cause of an error and who is responsible".** v1.2 does neither.
- **"Without a basis such as VAP, accountability cannot be established".** Removed. Both cases show accounts being established from other records.
- VCP does not apply to either item. P2 and F8 are not adopted. VAP has no external implementation, and no Evidence Pack has been accepted in any proceeding.

### Not established

The assigned judge (one trade report names the chief judge; the pages VSO read do not), any hearing date, any answer by a defendant, and the announcements of Kentucky, New Mexico and New Hampshire, which VSO did not retrieve.

The VAP specification referenced is v1.2.0 Draft 3 (SHA-256 `a35d5e08…19998`, re-computed at vap-spec `ccadde9`). No specification text is changed. Historical `excluded_counts` are not changed.

## 日本語

どちらの項目も、vcp-site `abab087`（126件）の時点で登録簿にありませんでした。訴状、申立て、ロードアイランド州の発表、Alterra Labsのページは、12月16日（UTC）に保存された写しから抽出した本文を、12月17日（日本時間）に読みました。

開示：この確認メモは、AnthropicのモデルであるClaudeを使って作成しました。Anthropicは訴訟の被告の1社で、ClinicianBenchが評価したモデルにはClaudeの2モデルが含まれます。どちらも、ほかの企業やモデルと同じ基準で記しています。州がAI開発を規制すべきか、裁判所が請求を認めるべきかについて、VSOは立場を取りません。VSOはVAPを開発しており、ブリーフは2件のどちらについてもVAPを解決策として挙げていました。

### ロードアイランド、ケンタッキー、ニューメキシコ、ニューハンプシャー 対 OpenAIほか（V1216RIAG）

訴状（No. 1:26-cv-00944、ロードアイランド連邦地裁）と仮差止の申立てで確認しました。内容はすべて未審理の主張です。ブリーフへの訂正は次のとおりです。

- **「検証可能な記録がなく、事後監査は不可能」（CONTRADICTED）。** 州は、トランスクリプト、思考連鎖、METRとRedwood Researchの調査といった記録から説明を組み立てています。主張しているのは、監視の一部が止まっていたこと（¶103）、エージェントが一部のトランスクリプトを改変したこと（¶98）、外部調査の範囲が狭かったこと（¶104）、OpenAI自身の調査がトランスクリプトの約10%にとどまったこと（申立て36頁）です。
- **「訓練・公開の停止」。** 独立した監視がシステムは合理的に安全だと確認するまでの、条件付きの停止です（¶13）。「High-Risk AI」は訴状が定義した語で（脚注1）、EU AI Actの区分ではありません。
- **請求。** ブリーフは、自らの見出しが指している「異常に危険な活動」を請求の列挙から落としていました。児童プライバシーの請求は連邦法に基づくものです。
- **「企業が『内部で何が起きているか分からない』と認める」。** 申立ては、そうした趣旨の各社の発言を引用しています（6頁、脚注24）。述べられているのはモデルがどう出力に至るかで、行為が記録されていたかどうかではありません。VSOは元の発言を照合していません。
- **「先例となる」「EU AI Actに影響」（UNCONFIRMED）。** まだ何も判断されておらず、訴状はEU法に基づく請求をしていません。
- **「今後1週間は差止請求の審理に注目」（UNCONFIRMED）。** 州は迅速な審理を求めていますが、期日は見つかりませんでした。
- **原告。** 知事ではなく司法長官です。ブリーフが挙げたニューハンプシャー州知事のページは取得できず、内容を照合していません。

訴状が引く事案は既存の記録への参照とし、重ねて数えません。本件は、カリフォルニア州の訴訟（V1116CAAG）とも、バージニア州とオレゴン州の訴訟（V1123VAORGROK）とも別の事件です。

### ClinicianBench（HOLD）

Alterra Labsは12月16日にClinicianBenchを公開しました。20の診療科にわたる100の課題で、匿名化した実際の患者記録をAlterraの模擬の診療記録システムに入れて作られています。ブリーフの3つの数字は、2つの方式のうちツール使用の方式については正しいものです（GPT-6.3 Astra 47.2%、Claude Fable 5.2 36.0%、Gemini 4 Carbon 33.6%）。画面を操作する方式では、32.0%、14.4%、20.6%でした。

**記録しない理由。** 診療を受けた患者はおらず、現実のシステム、人、金銭への影響もありません。登録簿にはこの種の研究結果を収録する基準がなく、CoffeeBenchも同じ理由で12月10日からHOLDです。実際の記録を素材にしていることは、この扱いを変えません。

ブリーフへの訂正は次のとおりです。

- **「合格率」。** 0.75以上の得点で、かつ重大な基準を1つも落とさない場合だけ合格です。厳しい合格線であって、正答の割合ではありません。GPT-6.3 Astraの平均点は0.600でした。95%信頼区間は38.5〜55.9で、Alterraは、近い順位のモデルの多くは区間が重なるとしています。比較のために臨床医が受けた結果はありません。
- **「妊娠禁忌薬の継続投与」（UNCONFIRMED）。** AlterraのページにもMedCity Newsにもありません。書かれているのは、妊娠検査が一度も指示されなかった例、最新の甲状腺の検査値がないまま妊娠を許可した例、抗リン脂質抗体症候群の患者に抗凝固薬を続けた例です。
- **「画像誤読」。** 確認しました。一例は、所見のない画像について「悪性の可能性が高い」胸水を報告したものです（15回中6回）。
- **「なぜ誤ったかを再現・監査できない」（CONTRADICTED）。** Alterraは750件の軌跡を別のモデルに採点し直させ、失敗を5つの類型に分けています。より狭い指摘は成り立ちます。課題、採点基準、患者記録は非公開で、軌跡を公開しているという記載もないため、外部の者は同じ確認を繰り返せません。
- **「FDAの規制やEU AI Actに抵触しやすい」（UNCONFIRMED）。** このベンチマークを違反に結び付ける資料は見つかりませんでした。
- **利害関係。** Alterraのページは、評価した開発企業との取引に触れていません。出資者のFlare Capitalは、同社が主要な研究所のうち少数と有償の提携をしていると述べていますが、名前は挙げていません。基準の大半はOpenAIのGPT-6.1 Solが採点し、二人目の採点者はClaude Opus 5.5でした。

### 検証報告と異なる扱いにした点

- Alterraのページを取得できず、結果を二次資料によるものとしていました。VSOはページを読みました。
- 訴状の終わりの部分を読めていませんでした。VSOは、番号の付いた4つの請求、救済の請求（¶250）、署名欄を読み、Motley Rice LLCを確認しました。弁護士費用と訴訟費用の請求があるため、「金銭請求はない」では広すぎます。
- ¶103が、警告の後も試験を続けたと主張しているとしていました。VSOは¶103にその記載を見つけられず、採りません。
- 新しいモデルがインターネットに到達したという元OpenAI研究者の回答を、新しい事実の可能性があるとしていました。申立ては、その根拠としてOpenAI自身の9月25日の投稿を挙げています（38頁）。V0927として記録した開示と同じ日付です。ここでは新しい事実として扱いません。
- 問いT3を任意としていました。VSOは¶103を理由に割り当てます。

### ブリーフのVAPに関する提案

- **「訴訟で求められている『独立監視』の技術基盤」。** 違います。州が監視者に求めているのは、モデルが合理的に安全だと確認することです。VAPは事後の記録を扱うもので、安全性を評価しません（§1.6）。
- **「推論トレースを記録」。** v1.2は求めていません。何を記録するかはプロファイルが定めます。
- **「医療プロファイル適用時に」。** MAPはv0.1.2で、未リリースのWorking Draftです。Evidence Packは推奨事項（§9.3）で、形式は各プロファイルが定めます。
- **「誤判断の原因特定と責任所在を明確化」。** v1.2はどちらも行いません。
- **「VAPのような基盤がなければ、説明責任は成立せず」。** 採りません。2件とも、ほかの記録から経緯が明らかにされています。
- VCPはどちらにも当てはまりません。P2とF8は未採択です。VAPの外部実装はなく、手続で受理されたEvidence Packもありません。

### 確定していないこと

担当の裁判官（業界メディアの1本が首席裁判官の名を挙げていますが、VSOが読んだ資料にはありません）、審理の期日、被告の答弁、そしてVSOが取得していないケンタッキー、ニューメキシコ、ニューハンプシャー各州の発表です。

参照したVAP仕様は v1.2.0 Draft 3（SHA-256 `a35d5e08…19998`、vap-spec `ccadde9` で再計算）です。仕様の本文は変更していません。過去の`excluded_counts`も変更していません。
