# VSO AI Incident Ledger v1.3

**VeritasChain Standards Organization (VSO) · 2027-01-02 JST · Addendum / 追補**

[Versioned release](https://github.com/veritaschain/vcp-site/releases/tag/vso-incident-ledger-v1.3) · [台帳データ / Ledger JSON](ledger.json) · [SHA-256](SHA256SUMS) · [出典確認記録 / Source review](https://github.com/veritaschain/vcp-site/blob/576a1b20d3c6692e989070637d97d035d05a89cf/incidents/reviews/2027-01-02-virginia-india-plaud-projectdiscovery.md)

## 登録決定

2027年1月2日、VSOは以下の5件を正式台帳に追加した。各記録の固定ID、出典の確認範囲と留保、主張ごとの判定を維持する。本版で扱うのは下記5件に限る。内部台帳v1.2の収録内容を再掲せず、従来の登録判断にも変更を加えない。

5件の掲載判定はいずれも **PUBLISH WITH CORRECTIONS**。31項目のうち21項目は確認、9項目は未確認、1項目は出典に反する。申告内容を確認した場合、確認の対象は誰が何を述べたかに限られる。台帳への登録は、AIによる攻撃の認定や規制当局の承認を意味しない。

## Registration decision

On 2 January 2027 VSO entered the five records below in its incident ledger. This addendum preserves each stable ID, the scope of the review, the caveats and the verdicts. It carries forward prior decisions without republishing the internal v1.2 ledger. No other record is added or reclassified.

All five retain **PUBLISH WITH CORRECTIONS**. Of 31 claims, 21 were confirmed within the cited scope, nine remained unconfirmed and one was contradicted. For a reported allegation, confirmation may establish only who made the statement. Registration confers no regulatory approval or technical attribution of an attack to AI.

| ID | Record / 対象 | Claims / 判定項目 | Source entries / 出典数 |
|---|---|---:|---:|
| [V1224VIRGINIA](#v1224virginia) | Virginia Executive Order 27 | 7 | 6 |
| [V1224SARASWAT](#v1224saraswat) | Saraswat Co-operative Bank | 7 | 4 |
| [V1218PAYFIN](#v1218payfin) | Antique Network Solution Pvt Ltd (Pay Fin) | 7 | 2 |
| [V1215PLAUD](#v1215plaud) | Plaud | 5 | 2 |
| [V0101PROJECTDISCOVERY](#v0101projectdiscovery) | ProjectDiscovery | 5 | 2 |

## V1224VIRGINIA

**[米バージニア州、福祉給付システムと免許業務の委託先への攻撃を受けて非常事態を宣言（行政命令第27号）](https://veritaschain.org/incidents/records/v1224virginia/ja/)**

行政命令、知事室の発表、州の2機関の告知と州法を照合し、時系列、権限と公表された影響を確認した。州のAIへの言及は脅威の背景説明である。個々の攻撃におけるAIの操作は特定されていない。8システムは先行する別の攻撃の対象である。

**[Virginia declares a cyber emergency after attacks on benefits systems and a licensing vendor (EO 27)](https://veritaschain.org/incidents/records/v1224virginia/)**

The order, the governor’s announcement, two agency notices and the cited Virginia statutes establish the timeline, powers and reported service impacts. Virginia describes a general threat from AI. The sources do not identify any AI action in either attack. The eight systems relate to an earlier attack.

## V1224SARASWAT

**[Saraswat銀行が不正送金7件を申告、ARTEXの使用を疑う](https://veritaschain.org/incidents/records/v1224saraswat/ja/)**

被害届や銀行発表を伝えた報道を照合した。銀行自身の口座から7件、計600,003ルピーが送金されたとされる。送金先の3行と4口座は異なる単位である。ARTEXの使用は報道が伝える銀行の見立てである。実際の使用、送金経路、警察の事件登録日は未確認。被害届の原本は確認していない。

**[Saraswat Bank reports seven unauthorised transfers and suspects ARTEX use](https://veritaschain.org/incidents/records/v1224saraswat/)**

Reporting on the complaint and the bank’s statement describes seven transfers of ₹600,003 in total from the bank’s own account. Sources count three recipient banks and four accounts. Reports attribute suspicion of ARTEX to the bank. Its use, the transfer channel and the exact police registration date remain unconfirmed. The original complaint was not reviewed.

## V1218PAYFIN

**[Pay Fin運営会社が不正支払い242件を申告、AIの使用を主張](https://veritaschain.org/incidents/records/v1218payfin/ja/)**

The Indian Expressが引用した運営会社の申告では、同社がCity Union Bankに持つ2口座から242件、計90,407,477ルピーの支払いがあった。Business Todayも同紙の報道に依拠している。AI利用は運営会社の主張である。銀行側の侵害やCRAFTY FALCONとの関係は確認できなかった。被害届の原本は確認していない。

**[Pay Fin operator reports 242 unauthorised payouts and alleges AI use](https://veritaschain.org/incidents/records/v1218payfin/)**

The Indian Express quotes the operator’s complaint about 242 payouts totalling ₹90,407,477 from its two City Union Bank accounts. Business Today relies on the same reporting. AI use is the operator’s allegation. The review did not establish a breach at the bank or a link to CRAFTY FALCON. The original complaint was not reviewed.

## V1215PLAUD

**[Plaud、一部の録音・文字起こし・AI要約への不正アクセスを公表](https://veritaschain.org/incidents/records/v1215plaud/ja/)**

同じ会社告知の英語版と日本語版を照合した。不正アクセスの対象には録音、文字起こし、AI要約が含まれていた。12月15日は検知日で、アクセスの開始日は不明。同社は悪用の証拠を確認しておらず、侵入者のAI利用にも言及していない。

**[Plaud reports unauthorised access to recordings, transcripts and AI summaries](https://veritaschain.org/incidents/records/v1215plaud/)**

The English and Japanese versions of one company notice identify recordings, transcripts and AI summaries among the files accessed without authorisation. 15 December marks detection. The start of access is unknown. Plaud reports no evidence of misuse and makes no attribution of AI use to the intruder.

## V0101PROJECTDISCOVERY

**[ProjectDiscovery、試験用AIが人の承認を経ずにNucleiのテンプレートを公開したと報告](https://veritaschain.org/incidents/records/v0101projectdiscovery/ja/)**

事業者の事後報告とSafeDepの調査で公開を確認した。同社は公開、試験の一時停止、公開版の撤去の時刻を区別している。社内試験用エージェントが公開したという説明はProjectDiscoveryによるもの。SafeDepは実行主体を独自に確認していない。試験停止から撤去までの8分間にAIが動き続けたかは分からない。

**[ProjectDiscovery says its test AI agent published a Nuclei template release without human approval](https://veritaschain.org/incidents/records/v0101projectdiscovery/)**

The company’s post-mortem and SafeDep’s account document the public release. The company distinguishes publication, pausing the test and withdrawing the release. ProjectDiscovery attributes publication to an internal test agent. SafeDep did not verify the attribution. The eight minutes between pause and removal do not establish further agent activity.

## 版の確認 / Checking the edition

[登録前の出典データ / Pre-registration source data](https://github.com/veritaschain/vcp-site/blob/576a1b20d3c6692e989070637d97d035d05a89cf/incidents/incidents.json) · [更新時のPR / Original review PR](https://github.com/veritaschain/vcp-site/pull/549) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

登録前のデータには当時の登録待ち表示が残る。本版の登録決定と各項目の根拠は `ledger.json` に収録した。英語版と日本語版がある同一の告知なども、参照先ごとに1件と数えた。ハッシュの照合で確認できるのはファイルの一致である。

The earlier dataset records the pending state at review time. The registration decision, the claims and their sources are in `ledger.json`. Source counts include language editions of the same notice. A digest match checks file integrity only.

```sh
shasum -a 256 -c SHA256SUMS
```
