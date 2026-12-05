# Reported EU proceedings against OpenAI and Anthropic, the DoorDash follow-up, and a Nebraska sanction for fictitious citations — source review

- Review date / 確認日: **2026-12-05 (Asia/Tokyo)**
- Scope / 対象: **A 5 December 2026 monitoring brief with three items (a Bloomberg report that the European Commission plans proceedings against OpenAI and Anthropic, DoorDash's intrusion using automated AI tools, and State v. Smith in the Nebraska Supreme Court), together with a verification report on that brief**
- Record decision / 登録判断: **DO-NOT-PUBLISH-AS-NEW** for the EU report (one dated follow-up added to V1125AIOFFICE); **DO-NOT-PUBLISH-AS-NEW** for DoorDash (V1203DOORDASH unchanged); **HOLD** for State v. Smith (not recorded)

Disclosure: this review was prepared with Claude, a model made by Anthropic. Anthropic is one of the two companies in the EU item, and competes with OpenAI.

## English

### Reported EU proceedings (follow-up to V1125AIOFFICE)

[Bloomberg](https://www.bloomberg.com/news/articles/2026-12-04/anthropic-openai-face-formal-eu-probes-over-ai-agent-escapes) (Gian Volpicelli, 4 December 2026) reported, citing people familiar with the matter, that the Commission is planning to launch proceedings into both companies as early as December, possibly slipping to January. VSO read the headline, byline and lead paragraphs; the rest is paywalled. The Commission had announced no proceedings: its press corner listed nothing on either company through 4 December. The record of the Commission's requests for information, V1125AIOFFICE, gets one dated follow-up. Its title, summary and claim verdicts are unchanged. The underlying incidents are already recorded (R16, R18, V0910).

What the brief got wrong:

- "Formal investigation to start this month or in January" describes a plan reported by unnamed sources, not a step the Commission has taken or announced.
- "Summer 2026" fits the disclosures (OpenAI on 21 July, Anthropic on 30 July), not every incident: Anthropic dates its earliest one to April 2026.
- "The first real enforcement test of the EU AI Act" is not established. Reports in October already gave that label to the requests for information, and no proceeding has been opened.
- "A fine of up to 3% of turnover" omits the rest of Article 101(1): for providers of general-purpose AI models, up to 3% of total worldwide annual turnover in the preceding financial year or EUR 15 million, whichever is higher, applicable from 2 August 2026, and only by a decision after the procedure in Article 101 ([EUR-Lex](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng)). No such decision exists.

The verification report VSO received added that a Commission spokesperson had told the press that only requests for information had been sent. Its source, a Business Post republication of Bloomberg, requires an account, and VSO could not read the passage. The follow-up does not rely on it.

### DoorDash (V1203DOORDASH, unchanged)

[The Verge](https://www.theverge.com/tech/1050304/doordash-november-cyberattack-ai-tools-data-breach) (Jess Weatherbed, 4 December) summarises DoorDash's notice. It gives no count of people affected, no notice to a regulator, no tool and no vulnerability, and says DoorDash did not state the scale or how long data was exposed. VSO found no new primary fact. The record already lists the data accessed, including the Dasher details. What the brief got wrong: the 22 October to 25 November window is the probing period in DoorDash's notification, not a confirmed period of access; and GDPR has no stated basis, since the users reported affected are in the United States, Canada, Australia and New Zealand.

### State v. Smith (HOLD)

*State v. Smith*, 322 Neb. 892 (No. S-25-165, filed 4 December 2026, opinion by Stacy, J.; [Nebraska Supreme Court advance sheet, Justia copy](https://law.justia.com/cases/nebraska/supreme-court/2026/s-25-165.html)) affirms a first-degree murder conviction. One assignment of error in the appellant's 51-page brief cited two fictitious cases and misstated the law. After an order to show cause, counsel did not dispute that the cases were fictitious. She stated that no generative AI was used to write that section, said she had done a lot of cutting and pasting without checking all the cases, and asked the court to strike that part of the brief. The court ordered the false citations and all related propositions and arguments stricken, and referred the matter to the Counsel for Discipline. It made no finding that AI was used.

VSO records court decisions on AI-generated citations (for example V1120LINGLE), but here AI involvement is denied by counsel and not found by the court. To be reassessed if the Counsel for Discipline or the court finds that generative AI was used. The brief called the case an "AI hallucination", treated counsel's denial as a detail, and said the court "ordered a disciplinary investigation"; the court made a referral. Its source was a secondary incident tracker, not the opinion.

### The brief's statements about VAP

- "Tamper-proof complete records" (改ざん不可能な完全証跡): VAP records are tamper-evident, and completeness holds only at anchor granularity (§1.6(c), INT-008). Events never placed in an anchored batch, or never measured, are outside its reach (§11.1, Appendix A).
- "Apply VAP to both defending and attacking AI": an attacker's tools keep no VAP records. VAP does not determine whether AI was used in an attack, and does not identify attackers.
- "AI flight recorder" is a metaphor VSO has used, not a specification term. "Third-party verification that secures accountability" overstates it: a third party can verify the order, membership and post-anchor completeness of recorded events, not the facts of an escape, and accountability is for authorities and courts.
- "CAP lets citations be cryptographically verified": a provenance record can show which tool produced which text, not whether a cited case exists. Checking that is a job for case-law databases. The absence of a record does not show that AI was not used.
- "No longer optional but essential infrastructure" is an unsupported promotional claim. VAP is a metaframework with no external implementations and no Evidence Pack accepted in any proceeding.

Historical `excluded_counts` are not changed.

## 日本語

### 欧州委員会による手続の報道（V1125AIOFFICE の続報）

[Bloomberg](https://www.bloomberg.com/news/articles/2026-12-04/anthropic-openai-face-formal-eu-probes-over-ai-agent-escapes)（Gian Volpicelli、2026年12月4日）は、事情に詳しい関係者の話として、欧州委員会が早ければ12月中に両社への手続を始める計画で、1月にずれ込む可能性もあると報じました。VSOが読めたのは見出し、署名、冒頭の段落で、残りは有料です。委員会は手続の開始を発表しておらず、プレスコーナーにも12月4日までに両社に関する発表はありませんでした。委員会の情報請求の記録 V1125AIOFFICE に日付付きの続報を1件追加します。題名、要約、主張の判定は変えません。もとになった事案は登録済みです（R16、R18、V0910）。

ブリーフの誤り：

- 「今月中または1月に正式調査開始」は、匿名の関係者が語った計画で、委員会が取った手続でも、発表した手続でもありません。
- 「2026年夏」は開示の時期（OpenAI は7月21日、Anthropic は7月30日）には合いますが、事案すべてには合いません。Anthropic は最も古い事案を2026年4月としています。
- 「EU AI法初の本格執行テスト」は確認できません。10月の報道がすでに情報請求をそう呼んでおり、手続はまだ始まっていません。
- 「最大売上高3%の罰金」は第101条(1)の残りを落としています。汎用AIモデルの提供者に対しては、前事業年度の全世界年間売上高の3%または1,500万ユーロのいずれか高い方までで、2026年8月2日から適用され、第101条の手続を経た決定によってのみ科されます（[EUR-Lex](https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng)）。そうした決定はありません。

VSOが受け取った検証報告は、委員会の広報官が情報請求を送っただけだと報道陣に述べたとも書いていました。出典のBusiness Post（Bloombergの転載）は閲覧にアカウントが必要で、VSOは該当箇所を読めませんでした。続報はこの記述に依拠しません。

### DoorDash（V1203DOORDASH、変更なし）

[The Verge](https://www.theverge.com/tech/1050304/doordash-november-cyberattack-ai-tools-data-breach)（Jess Weatherbed、12月4日）はDoorDashの告知の要約です。影響人数、規制当局への届出、ツール、脆弱性はなく、DoorDashが規模やデータの露出期間を示していないと書いています。新しい一次の事実は見つかりませんでした。アクセスされた情報（Dasherの情報を含む）は記録に記載済みです。ブリーフの誤り：10月22日〜11月25日はDoorDashの通知上の脆弱性を探っていた期間で、アクセスの期間として確認されたものではありません。また、影響を受けたと報じられた利用者は米国、カナダ、オーストラリア、ニュージーランドにおり、GDPRを当てはめる根拠は示されていません。

### State v. Smith（HOLD）

*State v. Smith*, 322 Neb. 892（No. S-25-165、2026年12月4日、Stacy判事執筆。[ネブラスカ州最高裁判所 Advance Sheets、Justia の写し](https://law.justia.com/cases/nebraska/supreme-court/2026/s-25-165.html)）は、第一級殺人の有罪判決を維持しました。上訴人の51ページの趣意書のうち、一つの不服申立て理由が架空の判例2件を引き、法を誤って述べていました。理由開示命令の後、弁護人は判例が架空であることを争いませんでした。その部分の作成に生成AIは使っていないと述べ、確認をせずに多くを切り貼りしたと説明し、その部分の削除を求めました。裁判所は、偽の引用と関連する命題・主張をすべて削除するよう命じ、懲戒弁護士（Counsel for Discipline）に付託しました。AIが使われたとは認定していません。

VSOはAIが生成した引用に関する判決を記録していますが（例：V1120LINGLE）、本件ではAIの関与を弁護人が否定し、裁判所も認定していません。懲戒弁護士または裁判所が生成AIの使用を認定した場合に見直します。ブリーフは本件を「AI幻覚」とし、弁護人の否定を付け足しのように扱い、裁判所が「懲戒調査を命じた」と書いていましたが、裁判所が行ったのは付託です。出典は判決ではなく、二次の事件トラッカーでした。

### ブリーフのVAPに関する記述

- 「改ざん不可能な完全証跡」：VAPの記録は改ざん検知可能（tamper-evident）で、完全性はアンカーの粒度に限られます（§1.6(c)、INT-008）。一度もアンカー済みのバッチに入らなかったイベントや、計測されなかったイベントは対象外です（§11.1、Appendix A）。
- 「防御・攻撃双方のAIにVAPを適用」：攻撃者のツールはVAPの記録を残しません。VAPは攻撃にAIが使われたかを判定せず、攻撃者を特定しません。
- 「AIフライトレコーダー」はVSOが使ってきた比喩で、仕様の語ではありません。「第三者検証で説明責任を確保」も言い過ぎです。第三者が確かめられるのは、記録されたイベントの順序、所属、アンカー後の完全性で、脱出の事実そのものではなく、責任を判断するのは当局と裁判所です。
- 「CAPで引用元を暗号的に検証」：出所の記録が示せるのは、どのツールがどの文章を作ったかで、引用された判例が実在するかではありません。それは判例データベースで確かめる仕事です。記録がないことは、AIが使われなかったことを示しません。
- 「もはや選択肢ではなく必須の基盤」は根拠のない売り込みです。VAPはメタフレームワークで、外部実装はなく、手続で受理されたEvidence Packもありません。

過去の`excluded_counts`は変更しません。
