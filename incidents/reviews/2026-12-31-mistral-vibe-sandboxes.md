# Mistral AI's Vibe sandboxes, and the 30 December deadline in the four-state lawsuit — source review

- Review date / 確認日: **2026-12-31 (Asia/Tokyo), second review**
- Scope / 対象: **Two items left open on 30 December: the security incident that Mistral AI made public on 27 December, and the defendants' deadline in V1216RIAG**
- Record decision / 登録判断: **one new record, V1227MISTRAL, PUBLISH WITH CORRECTIONS**; no change to V1216RIAG.

Disclosure: this review was prepared with Claude, a model made by Anthropic. Anthropic competes with Mistral AI and is a defendant in the four-state lawsuit. No one outside VSO has reviewed this note. VSO develops VAP.

## English

VSO checked the register at vcp-site `bc1ae42` (148 records), and again at `85b30c0` (149 records) before this record was merged on 1 January 2027 in Japan. It held no record of the Mistral incident; the [30 December note on Google](2026-12-30-google-gemini-code.md) said that VSO had not reviewed it. VSO read in a browser: [BleepingComputer's report](https://www.bleepingcomputer.com/news/security/mistral-ai-urges-vibe-sandbox-users-to-rotate-creds-after-breach/) in full, which quotes the customer e-mail, and Mistral's documentation on the [sandbox environment](https://docs.mistral.ai/vibe/code/web/sandbox-environment), [data handling](https://docs.mistral.ai/vibe/code/web/security), [audit logs](https://docs.mistral.ai/admin/monitor-comply/audit-logs) and [security advisories](https://docs.mistral.ai/resources/security-advisories). It read as extracts: The Hacker News, The Next Web, WinBuzzer, MACCUS, Reuters as republished by The Star, and Articles 33 and 34 of the GDPR. It has not seen the e-mail itself or opened AFP's report in Le Figaro.

### Mistral (V1227MISTRAL, new)

**Why it is recorded.** Not under the rule on AI model assets that the register adopted on 30 December. That rule needs a statement by the organisation or an authority that a model's weights, files, source code or datasets were reached, and Mistral has made none. The ground is an older one: a provider says that the part of its AI service that holds customers' data was entered. The register recorded PostHog's AI traces (V1206POSTHOG) and Pipedream's connections for AI agents (V1202PIPEDREAM) on that ground, and the [HOLD on Preferred Networks](2026-12-15-pfn-hold-nemesiis-agencies.md) names customer data processed by an AI service as something that would change its verdict. Here the place entered is the workspace in which an AI agent handles a customer's code and files.

Corrections to the coverage:

- **"Researchers stress-test new models" (CONTRADICTED).** This is Reuters' description of the sandboxes. Mistral's documentation and e-mail describe temporary workspaces for customers' coding and office tasks.
- **"Code and files were stolen" (UNCONFIRMED).** Mistral says that they may have been there and that it cannot confirm what was copied.
- **"Seven weeks" (CONFIRMED as an interval).** 24 December is 50 days after 4 November. When Mistral noticed the access is not published, so the interval does not show that it knew and waited.
- **"No logs" (UNCONFIRMED).** Mistral gives no reason for being unable to confirm the contents. Its documentation says that a sandbox is deleted at the end of a session. That is a fact about the product, not an explanation of this case.
- **Models and weights (UNCONFIRMED).** Neither included nor excluded.
- **A link with Google's incident (UNCONFIRMED).** Reuters could not determine one. The dates are about seven weeks apart.

Not published: when the access was noticed, how it was gained, how many customers were told, whose credentials were stolen, and which authorities took part. On 31 December Mistral's page of security advisories had no entry for the incident. A further search early on 1 January 2027 in Japan found no newer statement by the company.

**GDPR.** Mistral is a French company, so the regulation is named. The 72 hours in Article 33 run from when the controller becomes aware of a breach. That day is not published, nor is whether personal data was affected or in which role Mistral held it. VSO does not assess compliance.

### The four-state lawsuit (V1216RIAG, no change)

The docket gave 30 December as the date for responses to the states' motion for a preliminary injunction. On 31 December at about 16:20 in Japan (02:20 US Eastern) VSO found no report of a response, an extension or a hearing date. This does not show that nothing was filed. The public copies of the docket that VSO could reach are older than the deadline: Justia's was retrieved on 16 December and CourtListener's was last updated on 17 December. The Rhode Island Attorney General's page, in a copy of 30 December, lists only the documents of 16 December. The register is unchanged until a filing or a report of one can be read.

### What VAP can and cannot say about it

- A list of what an agent was given to read and a record of who opened the files are different records. v1.2 has fields for the first (§4.2.2), and DAP, a Working Draft, describes an event for it that stores commitments and not content (DAP §7.4, §12). The second is an access log of the hosting system, which is outside VAP (§1.3).
- Mistral's statement that it cannot confirm the contents does not show that its records were missing or altered, and VSO does not say so.
- There is no external implementation of VAP, and no Evidence Pack has been accepted in any proceeding.

The VAP text consulted is v1.2.0 Draft 3 (SHA-256 `a35d5e08…19998`, recomputed at vap-spec `431b553`) and DAP v0.1.0 Draft 4. No specification text was changed. The historical `excluded_counts` are unchanged.

**Correction, 1 January 2027 (Japan).** The first version of this note also named V1102NOTION as a record made on the same ground. That was wrong. Notion's data was exposed at its supplier, Fireworks AI, and Notion says that its own systems were not breached. The reference has been removed. The decision on V1227MISTRAL does not change.

## 日本語

VSOは登録簿（vcp-site `bc1ae42`、148件）を確認し、日本時間2027年1月1日に統合する前にも、もう一度（`85b30c0`、149件）確認しました。Mistralの事案の記録はありませんでした。[12月30日のGoogleについての確認メモ](2026-12-30-google-gemini-code.md)には、VSOはこの事案を確認していないと書いていました。ブラウザで読んだ資料は次のとおりです。顧客宛ての通知を引用している[BleepingComputerの記事](https://www.bleepingcomputer.com/news/security/mistral-ai-urges-vibe-sandbox-users-to-rotate-creds-after-breach/)の全文と、Mistralの文書のうち[サンドボックス環境](https://docs.mistral.ai/vibe/code/web/sandbox-environment)、[データの扱い](https://docs.mistral.ai/vibe/code/web/security)、[監査ログ](https://docs.mistral.ai/admin/monitor-comply/audit-logs)、[セキュリティアドバイザリ](https://docs.mistral.ai/resources/security-advisories)です。抜粋で読んだのは、The Hacker News、The Next Web、WinBuzzer、MACCUS、The Starに転載されたReutersの記事、GDPRの第33条と第34条です。通知そのものは見ておらず、Le Figaroに載ったAFPの記事は開いていません。

開示：この確認メモは、AnthropicのモデルであるClaudeを使って作成しました。AnthropicはMistral AIの競合で、4州による訴訟の被告です。VSOの外部の者による確認は受けていません。VSOはVAPを開発しています。

### Mistral（V1227MISTRAL、新規）

**記録する理由。** 12月30日に登録簿が採用した、AIモデルの資産についての規則によるものではありません。その規則は、モデルの重み、ファイル、ソースコード、データセットに到達されたと、組織自身または当局が述べていることを求めています。Mistralはそう述べていません。根拠は、以前からあるものです。AIサービスのうち、顧客のデータを扱う部分に侵入されたと、提供者自身が述べている場合です。登録簿は、PostHogのAIトレース（V1206POSTHOG）と、PipedreamのAIエージェント向けの接続（V1202PIPEDREAM）を、この根拠で記録しています。[Preferred NetworksのHOLD](2026-12-15-pfn-hold-nemesiis-agencies.md)も、AIサービスが処理する顧客データへの影響を、判定が変わる条件に挙げています。本件で侵入されたのは、AIエージェントが顧客のコードやファイルを扱う作業環境です。

報道への訂正：

- **「研究者が新しいモデルに負荷をかけて試す環境」（CONTRADICTED）。** Reutersによるサンドボックスの説明です。Mistralの文書と通知が述べているのは、顧客のコーディングや事務作業のための一時的な作業環境です。
- **「コードやファイルが盗まれた」（UNCONFIRMED）。** Mistralは、入っていた可能性があり、何が複製されたかは確認できないと述べています。
- **「7週間」（間隔としてCONFIRMED）。** 12月24日は、11月4日から50日後です。Mistralがいつ気づいたかは公表されていないため、知りながら待っていたことを示すものではありません。
- **「ログがなかった」（UNCONFIRMED）。** Mistralは、中身を確認できない理由を述べていません。同社の文書には、サンドボックスはセッションの終わりに削除されるとあります。これは製品についての事実で、本件の理由の説明ではありません。
- **モデルと重み（UNCONFIRMED）。** 含まれるとも含まれないとも述べていません。
- **Googleの事案との関係（UNCONFIRMED）。** Reutersは判断できなかったとしています。時期は約7週間離れています。

公表されていないのは、いつ気づいたか、どう侵入されたか、何人の顧客に知らせたか、盗まれたのは誰の資格情報か、どの当局が関わったかです。12月31日の時点で、Mistralのセキュリティアドバイザリのページに、本件の項目はありませんでした。日本時間2027年1月1日の未明にも検索しましたが、同社の新しい発表は見つかりませんでした。

**GDPR。** Mistralはフランスの企業なので、この規則の名前を挙げています。第33条の72時間は、管理者が侵害を知った時から数えます。その日は公表されていません。個人データに影響があったか、Mistralがどの立場でデータを扱っていたかも公表されていません。VSOは、義務が守られたかどうかを評価しません。

### 4州による訴訟（V1216RIAG、変更なし）

事件記録では、仮差止めの申立てに対する応答の期限が12月30日とされていました。日本時間12月31日16時20分ごろ（米国東部時間2時20分ごろ）の時点で、応答、期限の延長、審理の期日についての報道は見つかりませんでした。これは、何も提出されていないことを示すものではありません。VSOが見られた事件記録の公開の写しは、期限より前のものです。Justiaの写しは12月16日に取得されたもので、CourtListenerの最終更新は12月17日でした。ロードアイランド州司法長官のページは、12月30日の写しで、12月16日の書類だけを載せています。提出された書類か、それについての報道を読めるまで、登録簿は変更しません。

### VAPについて言えること、言えないこと

- エージェントが何を渡されて読んだかの一覧と、誰がファイルを開いたかの記録は、別の記録です。v1.2には1つ目のための欄があり（§4.2.2）、Working DraftであるDAPには、内容ではなくコミットメントを保存するイベントがあります（DAP §7.4、§12）。2つ目は、作業環境を動かすシステムのアクセスログで、VAPの対象外です（§1.3）。
- 中身を確認できないというMistralの説明は、記録がなかったことも、改変されたことも示しません。VSOはそのようには述べません。
- VAPの外部の実装はなく、手続で受理されたEvidence Packもありません。

参照したVAP仕様は v1.2.0 Draft 3（SHA-256 `a35d5e08…19998`、vap-spec `431b553` で再計算）と、DAP v0.1.0 Draft 4です。仕様の本文は変更していません。過去の`excluded_counts`も変更していません。

**訂正（日本時間2027年1月1日）。** このメモの最初の版は、同じ根拠による記録として V1102NOTION も挙げていました。これは誤りです。Notionのデータが露出したのは取引先のFireworks AIで、Notionは自社のシステムは侵害されていないと述べています。この記載を削除しました。V1227MISTRALの判断は変わりません。
