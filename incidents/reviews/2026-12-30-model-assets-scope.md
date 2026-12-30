# A scope rule for AI model assets reached in an intrusion — second review

- Review date / 確認日: **2026-12-30 (Asia/Tokyo)**
- Scope / 対象: **The ground on which V1224GEMINI4 was recorded earlier the same day ([first review](2026-12-30-google-gemini-code.md)), which the README did not state**
- Record decision / 登録判断: **no new record, and no change to any record.** Preferred Networks stays on **HOLD**.

Disclosure: this rule and note were drafted with Claude, a model made by Anthropic, at the request of the maintainer, who chairs VSO. The rule was written after the case that prompted it. That case concerns Google, which competes with Anthropic and has invested in it. The rule applies in the same way to every developer, Anthropic included. No one outside VSO has reviewed it.

## English

### The rule

From 30 December 2026, unauthorised access to an organisation that develops or hosts AI models can be recorded without any report that the attacker used AI when all of the following hold:

1. The organisation itself or an authority has stated publicly that assets of one or more AI models were accessed, copied, altered or deleted. Assets are the model's weights or files, its source code, and the datasets used to train or tune it. An attacker's claim, or a press report that rests only on unnamed sources, does not meet this condition.
2. The statement concerns those assets and not only the organisation's other files. That the organisation is an AI company, or that a suspended service is an AI service, is not enough by itself.
3. The summary says that no use of AI by the attacker is reported, where that is so, and says what the statement leaves open. If the statement does not say whether weights were affected, the record says that it does not.
4. The record does not link to, quote or say how to obtain the copied material.

The rule adds a ground and does not limit the others. It does not by itself reopen earlier HOLD decisions.

**Why it is needed.** The register had two answers to the same question. The note of 15 December on Preferred Networks said that records of breaches at companies offering AI services rest on a statement that AI was involved, or on misuse of the AI system itself. It did not take V1024FIREWORKS into account. That record, made on 11 November, covers an intrusion that reached some customers' unfinished model weights and datasets, and it has no statement that AI was used. The same note then said that its own HOLD would change if the company disclosed an effect on AI models. A reader could not tell from the README which of these applied. The verification report of 30 December could not either, and it proposed HOLD for the Google case.

**The argument against it.** In a case like this no AI system decided anything, and what VAP can say about it is slight. Without limits, the register would become a list of thefts from AI companies. Condition 2 is there for that reason, and question T13 tells the reader that the case lies at the edge. There is a second argument: a rule written on the day of the case may have been shaped to fit it. It is checked below against the cases already decided.

### Checked against existing decisions

| Case | Under the rule | Result |
|---|---|---|
| V1224GEMINI4 (Google) | The company states that code of two models was copied. The summary says that no use of AI is reported and that weights are not mentioned | Meets all four conditions. No change |
| V1024FIREWORKS (Fireworks AI) | The company states that unfinished model weights and datasets were affected | Meets conditions 1, 2 and 4. Its summary does not say whether AI use is reported, because it was written before the rule. No change |
| Preferred Networks (HOLD, 15 December) | The company states that some source code and files were or may have been leaked. It does not say that they include a model's code, weights or training data | Does not meet condition 2. Stays on HOLD |
| V1222ANTHROPIC (Anthropic) | Part of a model's weights went to less protected storage inside the company, through scripts that an agent proposed | Recorded for the agent's part in it. The rule is not needed |
| V1009UBER (Uber) | A customer's data was taken through its AI vendor. No model asset is involved | Recorded on another ground. The rule is not needed |

### What the rule does not settle

- Theft by an insider is covered if the access was unauthorised. No such case has been reviewed under the rule.
- Copying a model's behaviour by querying it (distillation) is not access to its assets, and is not covered.
- Mistral's security incident, disclosed on 27 December, has not been reviewed.

No specification text is changed. Historical `excluded_counts` are not changed.

## 日本語

開示：この基準と確認メモは、VSOの議長であるメンテナーの依頼により、AnthropicのモデルであるClaudeを使って起草しました。基準は、きっかけとなった事案の後に書いたものです。その事案の当事者であるGoogleは、Anthropicの競合で、Anthropicに出資しています。基準は、Anthropicを含むすべての開発者に同じように適用します。VSOの外部の者による確認は受けていません。

### 基準

2026年12月30日から、AIモデルを開発または提供する組織への不正アクセスは、次のすべてを満たすとき、攻撃者がAIを使ったという報告がなくても記録できます。

1. 1つ以上のAIモデルの資産が閲覧、複製、改変、削除されたことを、その組織自身か当局が公表していること。資産とは、モデルの重みやファイル、ソースコード、学習や調整に使うデータセットです。攻撃者の主張や、匿名の情報源だけに基づく報道は、この条件を満たしません。
2. 公表の内容が、その組織のほかのファイルだけでなく、これらの資産に及んでいること。AI企業であることや、停止したサービスがAIのサービスであることだけでは足りません。
3. 攻撃者によるAIの利用が報告されていない場合は、そのことを要約に書くこと。公表の内容から分からない点も書くこと。重みに影響があったかどうかを公表が述べていなければ、述べていないと書きます。
4. 複製された資料へのリンク、引用、入手方法を記録に載せないこと。

この基準は、記録する理由を1つ加えるもので、ほかの理由を狭めません。過去のHOLDの判定を、これだけで見直すこともしません。

**必要な理由。** 登録簿には、同じ問いに対する答えが2つありました。Preferred Networksについての12月15日の確認メモは、AIのサービスを提供する企業への侵害の記録は、AIが関与したという説明か、AIシステム自体の悪用に基づいていると書いていました。これは、V1024FIREWORKSを考慮していませんでした。11月11日に確認したこの記録は、一部の顧客の未完成のモデル重みとデータセットに及んだ侵入を扱っており、AIが使われたという説明はありません。同じメモは続けて、同社がAIモデルへの影響を公表すればHOLDは変わる、とも書いていました。どちらが当てはまるのかは、READMEを読んでも分かりませんでした。12月30日の検証報告にも分からず、Googleの件にHOLDを提案していました。

**反対の理由。** この種の事案では、AIシステムは何も判断しておらず、VAPについて言えることはわずかです。限定がなければ、登録簿はAI企業からの窃取の一覧になってしまいます。条件2はそのために置いたもので、問いT13は、境界にある事案だと読み手に伝えます。反対の理由はもう1つあります。事案の当日に書いた基準は、その事案に合わせて作られたかもしれない、というものです。そのため、すでに判定した事案に当てはめて確かめました。

### これまでの判定との照合

| 事案 | 基準に当てはめると | 結果 |
|---|---|---|
| V1224GEMINI4（Google） | 2つのモデルのコードが複製されたと同社が公表。要約は、AIの利用が報告されていないことと、重みに触れていないことを書いている | 4つの条件をすべて満たす。変更なし |
| V1024FIREWORKS（Fireworks AI） | 未完成のモデル重みとデータセットに影響があったと同社が公表 | 条件1、2、4を満たす。基準より前に書かれたため、AIの利用が報告されているかどうかは要約にない。変更なし |
| Preferred Networks（12月15日、HOLD） | ソースコードとファイルの一部が漏えいした、またはその可能性があると同社が公表。モデルのコード、重み、学習データが含まれるとは述べていない | 条件2を満たさない。HOLDのまま |
| V1222ANTHROPIC（Anthropic） | エージェントが提案したスクリプトにより、モデルの重みの一部が、社内のより保護の弱いストレージに移った | エージェントの関与を理由に記録したもので、この基準は要らない |
| V1009UBER（Uber） | AIのベンダーを通じて顧客のデータが取られた。モデルの資産は関わらない | 別の理由で記録したもので、この基準は要らない |

### この基準では決まらないこと

- 内部者による窃取は、アクセスが不正であれば対象に含みます。この基準で確認した事案はまだありません。
- 問い合わせを重ねてモデルの振る舞いを写し取ること（蒸留）は、資産へのアクセスではないため、対象に含みません。
- 12月27日に公表されたMistralのセキュリティ事案は、確認していません。

仕様の本文は変更していません。過去の`excluded_counts`も変更していません。
