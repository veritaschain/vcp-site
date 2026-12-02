# React2Keys and the Canadian NEXCOL follow-up — source review

- Review date / 確認日: **2026-12-02 (Asia/Tokyo)**
- Scope / 対象: **A 2 December 2026 monitoring brief that reported CloudSEK's React2Keys analysis and figures given by Canada's foreign minister for the NEXCOL breach**
- Record decision / 登録判断: **new record V1130REACT2KEYS** (PUBLISH WITH CORRECTIONS); **DO-NOT-PUBLISH-AS-NEW** for the Canadian item, recorded as follow-ups on **V1130CANADAGOV**

Disclosure: this review was prepared with Claude, a model made by Anthropic. Anthropic's Claude Code is one of the services CloudSEK names.

## English

### React2Keys (V1130REACT2KEYS)

CloudSEK's report of 30 November rests on a log recovered from the attacker's infrastructure. Counts (more than 50,000 secrets, more than 19,000 victims, more than 400 organisations), the flaw (React2Shell, CVE-2025-55182) and the 9–19 November window (per SecurityWeek's summary of CloudSEK) are recorded as CloudSEK's findings. What the brief got wrong or overstated:

- Only for Claude Code does CloudSEK describe inference run on a victim's access (stolen and refreshed login tokens, billed to the victim). For OpenAI Codex, OpenRouter, Azure AI Foundry, OpenCode Zen and Google Gemini it describes checking whether stolen keys worked. "Unauthorised use" and "unauthorised access to AI execution environments" overstate this.
- "Used victims' AI subscriptions and cloud resources to expand the attack" is not in CloudSEK's report. CloudSEK says it had not confirmed the use of a lateral-movement target list.
- Payment services and cryptocurrency exchanges were not shown to be breached; their credentials were among the stolen secrets.
- "Actual compromise confirmed": no affected organisation's own statement was found, and organisations named in reports are not named in the record.

The brief's VAP note — that a valid key, contract and billing do not show that the actor was legitimate — matches §1.6(c) and question T5. Separating a credential's holder from the person who used it is not something VAP does on its own: the stolen use never reaches the victim's recording points, and only a provider-side record of the use could imply it (Appendix A, omission-evidence note). No such comparison is specified in v1.2.

### Canada (V1130CANADAGOV follow-ups)

Two follow-ups are added; the initial record is not changed. The Associated Press reports that Foreign Affairs Minister Anita Anand said about 125,000 documents were affected and that the roughly 4,600 people and organisations identified as affected had all been notified. The minister's statement, which the initial record read only as reproduced by Esprit de Corps, was found on a Global Affairs Canada page. Corrections to the brief: the figures are the foreign minister's, not the Prime Minister's; that the documents include military goods, and whether classified information was affected, are stated in no source VSO read. Reuters, the AP's own site, CBC and National Observer could not be retrieved. A CBC URL contains the words "black-october"; that is not a basis for linking the incident to V1030BLACKOCTOBER, and V1117BELLCANADA remains unlinked.

Historical `excluded_counts` are not changed.

## 日本語

### React2Keys（V1130REACT2KEYS）

CloudSEKの11月30日の報告は、攻撃者の基盤から回収したログに基づきます。件数（シークレット5万件超、被害者1万9,000超、組織400超）、脆弱性（React2Shell、CVE-2025-55182）、11月9日〜19日の期間（SecurityWeekによるCloudSEKの要約）は、CloudSEKの所見として記録しました。ブリーフの誤りや言い過ぎは次のとおりです。

- 被害者の権限で推論を実行したとCloudSEKが書いているのはClaude Codeだけです（盗んで更新したログイントークンで、被害者に課金）。OpenAI Codex、OpenRouter、Azure AI Foundry、OpenCode Zen、Google Geminiについては、盗んだキーが使えるかの確認です。「APIキーの不正利用」「AI実行環境への不正アクセス」は言い過ぎです。
- 「被害者のAI契約やクラウド資源で攻撃活動を拡大」はCloudSEKの報告にありません。CloudSEKは横展開の対象リストの使用を確認していないとしています。
- 決済サービスや暗号資産取引所が侵害されたとは示されていません。それらの資格情報が、盗まれたシークレットに含まれていたということです。
- 「実侵害確認」：被害組織自身の発表は見つけておらず、報道に出た組織名は記録に載せません。

正規のキー・契約・課金が成立していても行為者が正当とは限らない、というブリーフのVAPについての指摘は、§1.6(c)と問いT5に合っています。資格情報の保有者と実際に使った者を区別することは、VAP単独ではできません。盗まれた資格情報による利用は被害者の記録点を通らず、それを含意できるのは提供者側の利用記録だけです（Appendix Aのomission-evidenceの注記）。v1.2はそのような突合を定めていません。

### カナダ（V1130CANADAGOVへの続報）

続報を2件追加し、当初の記録は変更しません。AP通信によれば、Anita Anand外相は約12万5,000の文書が影響を受け、影響を確認した約4,600の個人・組織すべてに通知したと述べました。当初の記録ではEsprit de Corpsの転載でのみ確認していた外相の声明は、グローバル・アフェアーズ・カナダのページで見つかりました。ブリーフへの訂正：数字は首相ではなく外相の発言です。文書に軍事品が含まれること、機密情報への影響の有無は、VSOが読んだどの資料にも書かれていません。Reuters、APのサイト、CBC、National Observerは取得できませんでした。CBCのURLに「black-october」の語がありますが、V1030BLACKOCTOBERと結び付ける根拠にはせず、V1117BELLCANADAとも引き続き結び付けません。

過去の`excluded_counts`は変更しません。
