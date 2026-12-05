# Alibaba Cloud's prompt to AI agents, and reported AI use in intrusions at the CIA, FBI and USDA — source review

- Review date / 確認日: **2026-12-06 (Asia/Tokyo)**
- Scope / 対象: **A 5 December 2026 monitoring brief that reported The New York Times' account of AI-assisted intrusions at the CIA, the FBI and the US Department of Agriculture, and Alibaba Cloud's API responses that asked AI agents for local information, together with a verification report on that brief**
- Record decision / 登録判断: **HOLD continued** for the US agency intrusions (the CIA and ODNI case held on 26 November, now covering the FBI and USDA intrusions reported with it); **new record V1201ALIBABA** (PUBLISH WITH CORRECTIONS)

Disclosure: this review was prepared with Claude, a model made by Anthropic. The prompt Alibaba Cloud returned looked for Claude Code settings among other things, and Alibaba competes with Anthropic in AI models. Neither fact changes the verdicts below.

## English

### US agencies: HOLD continued

**What is new.** On 4 December (US time) The New York Times reported, citing US officials and cybersecurity experts, that China-linked hackers likely used ARTEX, a publicly available AI penetration testing framework that attackers have been reported to abuse, in intrusions at an unclassified open-source intelligence analysis system used by the CIA and other intelligence agencies, at the FBI's National Crime Information Center (NCIC) and at Department of Agriculture systems. VSO could not read the Times article (paywall) and relies on accounts that carry it. [Reuters](https://ca.finance.yahoo.com/news/china-linked-hackers-used-ai-010622715.html) (as published by Yahoo Finance; 4 December, 5:06 p.m. PST, 5 December in Japan) relays the Times report without verifying it independently; it says CISA declined to comment and the White House and FBI did not immediately respond. [The National News Desk](https://thenationaldesk.com/news/americas-news-now/who-hacked-us-agencies-china-linked-group-suspected-in-ai-assisted-intrusions) reports that the CIA declined to comment, that the FBI and USDA did not respond, that a Chinese Embassy spokesperson denied the allegations, and that the FBI's 13 November ARTEX alert did not link ARTEX to these intrusions or attribute them to China.

**The intrusions themselves** are reported separately. The CIA and ODNI system was covered in the [26 November review](2026-11-26-cia-odni-osint-hold.md). For the NCIC, [BleepingComputer](https://www.bleepingcomputer.com/news/security/fbi-reportedly-hacked-again-this-time-targeting-nationwide-police-database/) (21 November) cites CNN's sources; the FBI has not confirmed the incident, and whether data was taken, how the intruders got in and when are unknown. For USDA, [Farm Policy News](https://farmpolicynews.illinois.edu/2026/11/cyberattack-hit-usda-last-week-impacting-payment-systems/) (23 November) summarises Nextgov and DTN: after a security incident USDA reset database passwords in all environments, and Farm Service Agency loan software and the NRCS payment system ProTracts and Service Desk went down over several days from about 16 November; Under Secretary Richard Fordyce said no personally identifiable information was involved and no data was lost. None of these reports ties the intrusions to AI.

**Why the record stays on hold.** AI involvement still rests only on unnamed officials and experts quoted by the Times. No agency has said so, and the FBI's alert does not name these intrusions. That is the same position as on 26 November, when the CIA case was held, and it does not meet the threshold VSO applies to AI incident records. The brief said the CIA breach "had already been reported on 26 November" and was not counted again. That reads as if VSO had recorded it; it had not. The case was held, and the FBI and USDA intrusions had not been reviewed. The hold now covers all three, as the Times treats them together. Historical `excluded_counts` are not changed. Re-review if an agency, a court filing or a named investigator with technical support links these intrusions to ARTEX or another AI tool, or if an agency describes how an intrusion was carried out. HOLD does not mean the reporting is false.

**Other corrections to the brief.** ARTEX is an AI penetration testing framework reported to be abused, not an "AI attack platform". "Confirmed by major outlets" overstates a single report by the Times that others relay. Reuters' report is dated 4 December in US time. The NCIC holds wanted-person, missing-person, stolen-property and protection-order records, and criminal history is reached through it rather than held in it ([FBI testimony](https://www.fbi.gov/news/testimony/the-fbis-national-crime-information-center)). The USDA systems were farm loan and payment applications. The brief's list of remedies (separation of privileges, quick patching, an independent audit log, authorisation checks) is its own view and not in any source. Cross-party provenance (XREF, TRC-005) is defined in VAP v1.2, but it needs parties that agree in advance to log corresponding events; it cannot link intrusions at organisations that did not take part, or identify an attacker.

**No VAP claim.** None of the systems is reported to make AI decisions, and any AI tool would have been the attackers'. VAP places no obligation on an attacker's tools, does not detect or stop intrusions, and cannot recover actions nobody recorded. US federal law, not EU law, would govern any reporting duties; this review does not assess them.

### Alibaba Cloud (V1201ALIBABA)

The primary record is the developer's own report on [V2EX](https://v2ex.com/t/1261106) (ZengLeiPro, 1 December 2026, UTC+8). Alibaba Cloud's statement of 2 December was posted on the official account of its customer service centre; VSO read it as carried by [IT之家](https://www.ithome.com/1/036/002.htm) and [The Hacker News](https://thehackernews.com/2026/12/alibaba-cloud-got-caught-prompt.html), which identifies the account as Weibo. What the brief got wrong or overstated:

- "Internal information" should be the user's local details and the agent's configuration and instructions. The verification report rated this CONTRADICTED, reading it as Alibaba's internal information; the brief's own list shows what it meant, so the record keeps CONFIRMED with a wording correction.
- The list of requested items left out the public egress IP address and cloud host metadata. "Settings" meant the model key in Claude Code settings files and model environment variables.
- "The official CLI" received a server-side response from Alibaba's gateway to requests carrying the CLI's User-Agent; the developer reproduced it with curl. "Official API" is the more accurate description.
- Alibaba's statement is not reposted on V2EX; V2EX carries the developer's summary and a reply linking to it.
- "No more requests in prompt form" is conditional and in progress: Alibaba says it is optimising the policy so that countermeasures are issued only on conclusive evidence of malicious use and are no longer returned as prompts.
- "Attempted information leak" is a characterisation the sources do not support. No sending or collection is confirmed, and Alibaba has not said whether it received or deleted any data.

James Kettle (PortSwigger) reported on 30 November that a site in a private bug bounty programme answered his AI testing tool with a nearly identical "client attestation" demand; Equixly considers a link to Alibaba likely but unproven ([The Hacker News](https://thehackernews.com/2026/12/alibaba-cloud-got-caught-prompt.html)). VSO does not record that link.

V1201ALIBABA differs from V1124MINIMAX. At MiniMax, the provider's security monitoring extracted URLs from requests it received and later opened them. Here, the provider sent instructions to customers' agents asking them to gather and send local information, and no collection is confirmed.

### The brief's statements about VAP and VCP

- "VAP/VCP" should read "VAP". VCP is the finance profile and does not apply; "VCP's application outside financial trading is unverified" should read so.
- VAP is a metaframework that makes records auditable and attributable after the fact. It provides no monitoring, intervention or override capability (§4.4.4) and is not a mechanism against prompt injection.
- "XREF (Cross-Party Provenance)" is the specification's own term (§1.5; TRC-005, §4.3.2). It is optional, profile-defined and arranged in advance among the parties that log corresponding events.
- The brief's research table and its priorities are its own. The nearest candidate in the CHANGE-002 preparation register, F7 (distinguishing evidence origins), concerns the origin of evidence rather than of instructions and is not adopted. DAP v0.1.0 (Working Draft) has a DATA_SHARED_EXTERNAL event that must be covered by a grant for external sharing (DAP §7.6, Invariant DAP-1); it makes such transfers checkable afterwards and does not stop them.
- The proposed test case should be read as checking, after the fact, whether a reviewer can compare a service response that asked for more than was delegated, the agent's subsequent actions and the recorded delegation scope. It is not a test of detection at run time.

The VAP specification referenced is v1.2.0 Draft 3 (SHA-256 `a35d5e08…19998`). Historical `excluded_counts` are not changed.

## 日本語

### 米国の政府機関：HOLD を継続

**新しく出たこと。** 12月4日（米国時間）、The New York Times は米当局者とサイバーセキュリティの専門家の話として、中国と関係するハッカーが、CIA などの情報機関が使う非機密の公開情報（OSINT）分析システム、FBI の全米犯罪情報センター（NCIC）、農務省のシステムへの侵入に、ARTEX を使った可能性が高いと報じました。ARTEX は公開されている AI ペネトレーションテスト・フレームワークで、攻撃者による悪用が報告されています。VSO は Times の記事を読めず（有料）、同紙を伝える報道に依っています。[Reuters](https://ca.finance.yahoo.com/news/china-linked-hackers-used-ai-010622715.html)（Yahoo Finance の転載。12月4日午後5時6分 PST、日本時間12月5日）は Times の報道を独自に確認しないまま伝え、CISA はコメントを拒否し、ホワイトハウスと FBI はすぐには回答しなかったとしています。[The National News Desk](https://thenationaldesk.com/news/americas-news-now/who-hacked-us-agencies-china-linked-group-suspected-in-ai-assisted-intrusions) によれば、CIA はコメントを拒否し、FBI と農務省は回答せず、在米中国大使館の報道官は疑惑を否定しました。FBI の11月13日の ARTEX 警告は、ARTEX をこれらの侵入と結び付けておらず、中国にも帰属させていません。

**侵入そのもの**は別々に報じられています。CIA と ODNI のシステムは[11月26日の確認メモ](2026-11-26-cia-odni-osint-hold.md)で扱いました。NCIC については、[BleepingComputer](https://www.bleepingcomputer.com/news/security/fbi-reportedly-hacked-again-this-time-targeting-nationwide-police-database/)（11月21日）が CNN の情報源を引いています。FBI は認めておらず、データが持ち出されたか、侵入の経路と時期は分かっていません。農務省については、[Farm Policy News](https://farmpolicynews.illinois.edu/2026/11/cyberattack-hit-usda-last-week-impacting-payment-systems/)（11月23日）が Nextgov と DTN の報道をまとめています。セキュリティインシデントの後、農務省はすべての環境でデータベースのパスワードをリセットし、農業サービス局（FSA）の融資ソフトと、NRCS の支払いシステム ProTracts、Service Desk が11月16日ごろから数日にわたって停止しました。Richard Fordyce 次官は、個人を特定できる情報は含まれず、データは失われていないと述べました。これらの報道はいずれも、侵入を AI と結び付けていません。

**保留を続ける理由。** AI の関与は、依然として Times が引用した匿名の当局者と専門家の話だけに依っています。そう述べた機関はなく、FBI の警告もこれらの侵入を挙げていません。CIA の件を保留にした11月26日と同じ状況で、VSO が AI 事故の記録に求める基準に届きません。ブリーフは CIA の侵害を「11月26日に報告済み」として重複計上しないとしていました。これは VSO が記録済みであるかのように読めますが、記録していません。保留にしたのであり、FBI と農務省の侵入はこれまで確認の対象ではありませんでした。Times が3件をまとめて扱っているため、保留の対象を3件に広げます。過去の `excluded_counts` は変えません。機関、裁判書類、または技術的な根拠を示す名前の出た調査者が、これらの侵入を ARTEX などの AI ツールと結び付けた場合、あるいは機関が侵入の手口を説明した場合に見直します。HOLD は報道が誤りだという判定ではありません。

**ブリーフのその他の訂正。** ARTEX は「AI 攻撃基盤」ではなく、悪用が報告されている AI ペネトレーションテスト・フレームワークです。「大手報道による確認」は、Times の単独報道を他社が伝えている状況を過大に表しています。Reuters の記事は米国時間で12月4日付です。NCIC には指名手配者、行方不明者、盗難物件、保護命令などの記録があり、犯罪歴は NCIC の中にあるのではなく、NCIC を通じて参照されます（[FBI の議会証言](https://www.fbi.gov/news/testimony/the-fbis-national-crime-information-center)）。農務省のシステムは農業者向けの融資・支払いのアプリケーションです。ブリーフの再発防止策（権限分離、迅速な修正、独立した監査ログ基盤、認可の検証）はブリーフ自身の見解で、情報源にはありません。クロスパーティ・プロビナンス（XREF、TRC-005）は VAP v1.2 で定義されていますが、対応するイベントを記録することを事前に取り決めた当事者が必要です。参加していない組織の侵入を結び付けたり、攻撃者を特定したりすることはできません。

**VAP について。** どのシステムも AI の判断を行うとは報じられておらず、AI ツールが使われたとしても攻撃者のものです。VAP は攻撃者のツールに義務を課さず、侵入を検知も停止もせず、誰も記録しなかった行為を取り戻すこともできません。報告義務などを定めるのは米国連邦法で EU 法ではありませんが、本メモはその内容を評価していません。

### Alibaba Cloud（V1201ALIBABA）

一次の記録は、開発者自身の [V2EX](https://v2ex.com/t/1261106) の投稿（ZengLeiPro、2026年12月1日、UTC+8）です。Alibaba Cloud の12月2日の声明は、阿里云客户服务中心の公式アカウントに掲載されました。VSO は [IT之家](https://www.ithome.com/1/036/002.htm)と [The Hacker News](https://thehackernews.com/2026/12/alibaba-cloud-got-caught-prompt.html) が伝えた声明を読みました（The Hacker News は微博としています）。ブリーフの誤りや言い過ぎは次のとおりです。

- 「内部情報」は、利用者のローカル環境の情報とエージェントの設定・指示とすべきです。検証報告は Alibaba の内部情報の意味に読んで CONTRADICTED としましたが、ブリーフ自身の項目一覧が意味を示しているため、記録では言葉を直したうえで CONFIRMED とします。
- 求められた項目の一覧から、外向きの公開 IP アドレスとクラウドホストのメタデータが抜けています。「設定情報」は、Claude Code の設定ファイルのモデルの項目とモデルの環境変数のことです。
- 「公式 CLI」が受け取ったのは、CLI の User-Agent を付けたリクエストに対する Alibaba のゲートウェイからのサーバー側の応答で、開発者は curl でも再現しています。「公式 API」の方が正確です。
- Alibaba の声明は V2EX に転載されていません。V2EX にあるのは開発者による要約と、声明へのリンクを貼った返信です。
- 「今後はプロンプト形式の要求を行わない」は条件付きで、作業中の表明です。Alibaba は、悪用の証拠が確実な場合に限って対抗策を出し、プロンプトの形では返さないよう方針を最適化中だとしています。
- 「情報流出未遂」は情報源が支えない性格付けです。送信も収集も確認されておらず、Alibaba はデータを受け取ったか、削除したかを述べていません。

PortSwigger の James Kettle は11月30日、非公開のバグバウンティの対象サイトが、自身の AI テストツールにほぼ同じ「client attestation」の要求を返したと報告しました。Equixly は Alibaba との関連を「可能性が高いが未証明」としています（[The Hacker News](https://thehackernews.com/2026/12/alibaba-cloud-got-caught-prompt.html)）。VSO はこの関連を記録しません。

V1201ALIBABA は V1124MINIMAX とは異なります。MiniMax では、事業者のセキュリティ監視が受け取ったリクエストから URL を抜き出し、後で開きました。本件では、事業者が顧客のエージェントに、ローカルの情報を集めて送るよう指示を送り、収集は確認されていません。

### ブリーフの VAP と VCP についての記述

- 「VAP/VCP」は「VAP」とすべきです。VCP は金融のプロファイルで本件には当てはまらず、「金融取引以外への直接適用は未検証」もそう書き直すべきです。
- VAP は記録を事後に監査可能・帰属可能にするメタフレームワークです。監視・介入・オーバーライドの機能は持たず（§4.4.4）、プロンプトインジェクションへの対策の仕組みでもありません。
- 「XREF（Cross-Party Provenance）」は仕様自身の用語です（§1.5、§4.3.2 の TRC-005）。任意の要素で、プロファイルが定め、対応するイベントを記録する当事者の間で事前に取り決めるものです。
- ブリーフの研究課題の表と優先度はブリーフ自身の評価です。CHANGE-002 準備用登録簿で最も近い候補 F7（記録の出所の区別）は、指示ではなく証拠の出所を扱うもので、採択されていません。DAP v0.1.0（Working Draft）には、外部への共有を含む許可に裏付けられていなければならない DATA_SHARED_EXTERNAL イベントがあります（DAP §7.6、Invariant DAP-1）。こうした転送を事後に確かめられるようにするもので、転送を止めるものではありません。
- 提案された試験ケースは、委任を超える要求をしたサービスの応答、エージェントのその後の操作、記録された委任の範囲を、後から照らし合わせられるかを確かめるものと読むべきです。実行時の検知の試験ではありません。

参照した VAP 仕様は v1.2.0 Draft 3（SHA-256 `a35d5e08…19998`）です。過去の `excluded_counts` は変更しません。
