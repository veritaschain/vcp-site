# React2Keys and the Canadian NEXCOL follow-up — source recheck

- Review date / 確認日: **2026-12-04 (Asia/Tokyo)**
- Scope / 対象: **A recheck of the 2 December 2026 monitoring brief after the records V1130REACT2KEYS and V1130CANADAGOV were published ([review of 2 December](2026-12-02-react2keys-canada-followup.md))**
- Record decision / 登録判断: **dated correction to V1130REACT2KEYS** (verdicts unchanged); **one dated follow-up on V1130CANADAGOV** citing a primary source for the figures (DO-NOT-PUBLISH-AS-NEW as a new incident)

Disclosure: this review was prepared with Claude, a model made by Anthropic. Anthropic's Claude Code is one of the services CloudSEK names, and Anthropic's models are named in several of the other uses.

## English

### React2Keys (V1130REACT2KEYS)

CloudSEK's report was read again in this session. The record's note on the claim that victims' AI subscriptions and cloud resources were used to expand the attack said CloudSEK does not describe that. CloudSEK does describe two uses of victims' cloud accounts: the scan worker deployed as an AWS Lambda function in an account reached with stolen credentials, and stolen AWS credentials used to submit Anthropic's use-case form so that gated Claude models on Amazon Bedrock could be used. It also describes Google Cloud projects checked for billing and Vertex/Gemini access, which it reads as an aim to monetise AI access, and an SSH key appended to victims' `authorized_keys` so that access survives patching. The note and the summary now say so. The verdict stays UNCONFIRMED: CloudSEK describes inference on a victim's subscription only for Claude Code and does not say that it served the attack.

Unchanged: the counts, the dates, the other ten verdicts, and the decision not to name organisations that appear in press reports. The Risky Bulletin URL on `news.risky.biz` was retrieved in this session and is kept.

### Canada (V1130CANADAGOV)

Global Affairs Canada's update of 2 December is the primary source for the foreign minister's figures, which the follow-up of 1 December cited from the Associated Press via SecurityWeek: about 4,600 individuals or organisations and about 125,000 documents from NEXCOL were "affected", and everyone involved was contacted directly. The update does not say that anything was stolen, does not mention military goods, classified information or the Prime Minister, and does not say that AI-enabled tools were used in this breach; its one reference to AI is a general remark. A dated follow-up citing it is added. The initial record and its verdicts are unchanged.

Not recorded: reports that the Defence Minister mentioned a temporary shutdown of several websites, including a military recruitment site. No government source read by VSO ties that shutdown to the NEXCOL breach, and a Canadian Centre for Cyber Security statement on it was not found on cyber.gc.ca.

Historical `excluded_counts` are not changed.

## 日本語

### React2Keys（V1130REACT2KEYS）

本セッションでCloudSEKの報告を読み直しました。被害者のAI契約とクラウド資源で攻撃を拡大したという主張について、記録の注記はCloudSEKがそれを記述していないとしていました。実際にはCloudSEKは、被害者のクラウドアカウントの使い方を二つ記述しています。盗んだ資格情報で入ったアカウントにスキャン用のワーカーをAWS Lambdaとして置いたこと、盗んだAWSの資格情報でAnthropicの利用申請フォームを送り、Amazon Bedrockで制限されていたClaudeのモデルを使える状態にしたことです。さらに、Google Cloudのプロジェクトで課金とVertex/Geminiへのアクセスを確かめていたこと（CloudSEKはAIアクセスの換金が狙いと読んでいます）、パッチ適用後もアクセスが残るよう被害者の`authorized_keys`にSSH鍵を追加していたことも記述しています。注記と要約をそのように改めました。判定は未確認のままです。被害者の契約での推論を書いているのはClaude Codeだけで、それが攻撃に使われたとは述べていないためです。

件数、日付、ほかの10件の判定、報道に出た組織名を載せない判断は変えていません。`news.risky.biz`のRisky BulletinのURLは本セッションで取得でき、そのまま残します。

### カナダ（V1130CANADAGOV）

12月1日の続報でAP通信（SecurityWeek転載）から引いた外相の数字の一次資料は、グローバル・アフェアーズ・カナダの12月2日の更新声明です。NEXCOLの約4,600の個人・組織と約12万5,000の文書が「影響を受けた（affected）」こと、関係者全員に直接連絡したことが書かれています。何かが盗まれたとは書いておらず、軍事品、機密情報、首相には触れておらず、この侵害でAIを用いたツールが使われたとも述べていません（AIへの言及は一般的な一文だけです）。これを引く日付付きの続報を追加しました。当初の記録とその判定は変えていません。

記録しないもの：国防相が軍の募集サイトを含む複数のサイトを一時停止したと述べたという報道。VSOが読んだ政府の資料に、その停止をNEXCOLの侵害と結び付けたものはなく、カナダ・サイバーセキュリティ・センターのこの件についての声明もcyber.gc.caで見つかりませんでした。

過去の`excluded_counts`は変更しません。
