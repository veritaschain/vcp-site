"""Render the VSO country index from its public, recipient-free CSV.

Run python3 scripts/build_submissions.py after editing the CSV or page copy.
No mailbox, private ledger or external API is used by the build.
"""
import csv
from datetime import date
from html import escape
import json
from pathlib import Path
import re

from build_submission_map import dot_map
from editorial_header import HEADER_ASSETS, editorial_header
from site_security import apply_csp

ROOT = Path(__file__).resolve().parents[1]
SITE = 'https://veritaschain.org'
BASE = '/standardization/submissions/'
DIRECTORY = ROOT / BASE.strip('/')
PUBLISHED = '2026-12-16'
DIRECTORY_DATE = '2026-12-27'
UPDATED = '2027-01-02'
DISCLOSURES = ('https://github.com/veritaschain/vap-spec/blob/'
               '8b90c56070221e47cea8c6f5ef7980ccc8e7ce07/disclosures/')
DECEMBER_REPORT = DISCLOSURES + '2026-12-16-vap-enquiries.md'
DECEMBER_24_REPORT = DISCLOSURES + '2026-12-24-vap-enquiries.md'
SEVEN_GROUPS = DISCLOSURES + '2026-12-24-vap-accountancy-charities.md'
RECENT_DISCLOSURES = ('https://github.com/veritaschain/vap-spec/blob/'
                      'cb3cb863e1d0be417e63663d1e136de87407b372/disclosures/')
# Each series counts the first enquiry per institution. Re-sends do not add contacts.
EARLY_CONTACTS = sum((117, 71, 295, 543))
DECEMBER_24_GROUPS = (12, 24, 30, 38, 40, 50, 44)
THROUGH_24 = EARLY_CONTACTS + sum(DECEMBER_24_GROUPS)
# (public record, contacts, emails including re-sends), as of 26 Dec at 20:08 JST
DECEMBER_25_GROUPS = (
    ('2026-12-25-vap-public-procurement.md', 54, 56),
    ('2026-12-25-vap-professional-registers.md', 62, 63),
)
DECEMBER_26_GROUPS = (
    ('2026-12-26-vap-environmental-monitoring.md', 74, 74),
    ('2026-12-26-vap-gambling-oversight.md', 67, 71),
    ('2026-12-26-vap-food-safety.md', 84, 86),
)
RECENT_GROUPS = DECEMBER_25_GROUPS + DECEMBER_26_GROUPS
RECENT_CONTACTS = sum(count for _, count, _ in RECENT_GROUPS)
RECENT_EMAILS = sum(emails for _, _, emails in RECENT_GROUPS)
INSTITUTION_CONTACTS = THROUGH_24 + RECENT_CONTACTS
# The later report counts offices, including departments. Keep that unit separate.
METROLOGY_RECORD = ('https://github.com/veritaschain/vap-spec/blob/'
                    '56953f5ec63fb65d0eaa6a8be9493b99d736498b/disclosures/'
                    '2026-12-26-vap-legal-metrology.md')
OFFICE_REPORTS = ('https://github.com/veritaschain/vap-spec/blob/'
                  'ed13b08dfbc8f69e508c445132af0767a5d81d16/disclosures/')
TRANSPORT = OFFICE_REPORTS + '2026-12-27-vap-road-and-rail.md'
IP_RECORDS = OFFICE_REPORTS + '2026-12-27-vap-ip-records.md'
METROLOGY_UPDATE = OFFICE_REPORTS + '2026-12-26-vap-legal-metrology.md'
OFFICE_INDEX = ('https://github.com/veritaschain/vap-spec/blob/'
                '4273205cba52538be3b144c5a6c20af61398e88d/README.md#for-regulators')
# Offices contacted in each follow-up series, in the order of the 27 December reports.
ADDITIONAL_OFFICES = (53, 76, 83, 82, 92, 112, 41)
# Separate office-level sending record. It does not extend the dated country CSV.
DECEMBER_28_RECORDS = ('https://github.com/veritaschain/vap-spec/blob/'
                       '283cd4712db75382d6c3579852cdb442f7dfdaff/disclosures/')
LATER_RECORDS = ('https://github.com/veritaschain/vap-spec/blob/'
                 '3dfe54cf6f6c1f1834b79b7c0ea59d2df3e2cd46/disclosures/')
# Dates in this section refer to correspondence, not additions to the map.
UPDATED_DATES = ('https://github.com/veritaschain/vap-spec/blob/'
                 '1f932c26091832d9d68a04a7b661247c5bafd0ab/disclosures/2026-12-29-vap-registry-dates.md')
FOLLOWUP_DISCLOSURES = ('https://github.com/veritaschain/vap-spec/blob/'
                        'ecf45f267923dfe8fa2ff95b91d1bf56c335b12e/disclosures/2026-12-')
FOLLOWUP_RECORDS = {
    'farm': '28-vap-agricultural-labels',
    'replies': '29-vap-us-state-replies',
    'relationships': '29-vap-register-relationships',
    'dates': '29-vap-registry-dates',
    'drawings': '29-vap-referenced-records',
    'plots': '29-vap-partial-completion',
}
REGISTRY_UPDATE = ('https://github.com/veritaschain/vap-spec/blob/'
                   'd2561b4bb8fe88fc69c3c8cd8af747a5de300edf/disclosures/2026-12-')
REGISTRY_SERIES = (
    ('28-vap-dental-optical-registers', 'whose-specialty-license', '専門免許は誰のものか'),
    ('29-vap-permit-dates', 'enquiry-results', '今回の照会結果'),
    ('29-vap-credential-searches', 'enquiry-results', '照会結果'),
    ('29-vap-registry-dates', 'separate-email-enquiry', 'メールによる追加照会'),
    ('29-vap-mortgage-sponsorship', 'enquiry-results', '照会結果'),
)
# Separate desk counts, including follow-ups at existing offices. No new map entries.
REGISTRY_30 = ('https://github.com/veritaschain/vap-spec/blob/'
               '67f48540882b538ed1c7d1992c6582f40f581932/disclosures/2026-12-')
REGISTRY_SERIES_30 = (
    ('29-vap-credential-evidence', 'which-branch-does-the-entry-identify', '会社の登録から支店まで特定できるか'),
    ('30-vap-elevator-records', 'what-did-the-permit-cover', '許可の対象は改修か運転か'),
    ('30-vap-insurance-appointments', 'enquiry-results', '今回の照会結果'),
    ('27-vap-travel-registers', 'when-did-the-renewed-registration-begin', '更新後の登録期間はいつ始まったか'),
)
REGISTRY_FOLLOWUP_30 = ('https://github.com/veritaschain/vap-spec/blob/'
                        'ae05890466718cfd3083867830b979655ddce558/disclosures/2026-12-')
REGISTRY_FOLLOWUP_SERIES_30 = (
    ('30-vap-notarial-records', 'enquiry-results', '今回の照会結果'),
    ('27-vap-travel-registers', 'what-did-the-search-match', '検索で一致したのは何か'),
)
# Dated replies and examples. Counts use the unit in each report and are not additive.
REGISTRY_31 = ('https://github.com/veritaschain/vap-spec/blob/'
               'b82437dc994e7d59a821176ffbfb7e405264a685/disclosures/2026-12-')
REGISTRY_SERIES_31 = (
    ('16-vap-enquiries', 'what-can-a-provider-directory-establish', '事業者一覧から何が分かるか'),
    ('30-vap-latvia-trade-mark-sources', 'follow-the-record-across-editions', '版をまたいで記録を照合する'),
    ('30-vap-pharmacy-records', 'does-this-number-belong-to-the-pharmacy', '番号の名義は薬局か薬剤師か'),
    ('30-vap-money-transmission', 'when-did-the-provider-first-appear-on-the-register', '登録簿に初めて掲載されたのはいつか'),
    ('30-vap-vehicle-dealers', 'which-makes-does-the-dealership-represent', '販売店が扱うメーカーをどこで確かめるか'),
    ('30-vap-alcohol-licensing', 'who-held-the-licence-at-that-address', 'その住所で当時の免許名義人は誰か'),
    ('30-vap-credential-renewals', 'did-the-agency-change-its-name-or-its-legal-identity', '事業者の名称が変わったのか法人が変わったのか'),
    ('31-vap-collection-records', 'enquiry-results', '照会結果と過去の回答から得た知見'),
)
REGISTRY_JAN_1 = ('https://github.com/veritaschain/vap-spec/blob/'
                  '224518ebc19852a07d2b769d19adc2b3a93edbc6/disclosures/')
REGISTRY_SERIES_JAN_1 = (
    ('2027-01-01-vap-credential-links', 'enquiry-results', '照会結果'),
    ('2026-12-30-vap-credential-renewals', 'what-do-the-date-and-the-licence-number-identify', '日付と免許番号はそれぞれ何を示すか'),
    ('2026-12-30-vap-money-transmission', 'did-the-same-party-control-the-company-throughout', '期間を通じて同じ者が会社を支配していたか'),
    ('2026-12-30-vap-insurance-appointments', 'which-line-of-insurance-goes-with-which-insurer', 'どの保険種目と保険会社が対応するか'),
    ('2026-12-30-vap-pharmacy-records', 'where-was-the-pharmacy-on-the-inspection-date', '検査日に薬局はどこにあったか'),
    ('2026-12-30-vap-vehicle-dealers', 'which-location-does-the-manufacturer-list', 'メーカーの販売店一覧にはどの店舗が載っているか'),
    ('2026-12-31-vap-collection-records', 'has-the-specialist-reviewed-the-question', '専門担当者の確認は済んだか'),
    ('2026-12-30-vap-elevator-records', 'does-a-completed-checklist-establish-an-inspection', 'チェックリストの記入で検査の実施を確認できるか'),
)
REGISTRY_JAN_2 = ('https://github.com/veritaschain/vap-spec/blob/'
                  'de694ea69c19cbf1a2a70470121e55136ec3016d/disclosures/')
TARIFF_CORRECTION = ('https://github.com/veritaschain/vap-spec/blob/'
                     'e11f0e5c898c784bdf55658393cddcb54670ca71/disclosures/'
                     '2027-01-01-vap-tariff-eligibility.md')
REGISTRY_SERIES_JAN_2 = (
    ('2027-01-01-vap-tariff-timeline', 'enquiry-results', '照会の集計'),
    ('2027-01-01-vap-tariff-eligibility', 'enquiry-results', '技術照会の状況'),
    ('2027-01-01-vap-remittance-allocation', 'enquiry-results', '技術照会の集計'),
    ('2026-12-31-vap-collection-records', 'does-a-shared-manager-identify-the-same-agency', '管理者が同じなら同じ事業者か'),
)
REGISTER_DISCLOSURES = ('https://github.com/veritaschain/vap-spec/blob/'
                        '376723d84ca29f63fcbcaa233db92ac069a66a26/disclosures/')
# Public report and the English and Japanese section identifiers.
REGISTER_RECORDS = {
    'scores': ('29-vap-contractor-scores', 'enquiry-results', '今回の照会結果'),
    'forms': ('29-vap-register-relationships', 'enquiry-results', '今回の新規照会'),
    'responses': ('29-vap-register-relationships', 'what-we-learned-from-nine-earlier-enquiries', '以前の照会に届いた9件の回答'),
    'therapy': ('28-vap-therapy-registers', 'enquiry-results', '照会結果'),
    'searches': ('28-vap-register-searches', 'enquiry-results', '照会結果'),
    'projects': ('28-vap-project-credentials', 'enquiry-results', '照会結果'),
    'property': ('28-vap-property-credentials', 'enquiry-results', '照会結果'),
    'branch': ('28-vap-branch-records', 'enquiry-results', '照会結果'),
    'signature': ('24-vap-accountancy-charities', 'which-signatures-did-the-registrar-specify', '登録官が示した署名の選択肢'),
    'farm': ('28-vap-agricultural-labels', 'check-the-certificate-entry', '証明書のどの欄を確認するか'),
    'ip': ('27-vap-ip-records', 'what-proves-the-registration-date', '実用新案の登録日は何で確かめるか'),
}
WASTE_REPORT = DECEMBER_28_RECORDS + '2026-12-27-vap-waste-tracking.md'
# These series count forms, initial emails or follow-up correspondence separately.
SCOPE_RECORDS = (
    '2026-12-27-vap-manifest-return.md', '2026-12-27-vap-lender-registers.md',
    '2026-12-28-vap-product-recovery.md', '2026-12-28-vap-water-records.md',
    '2026-12-28-vap-agricultural-labels.md', '2026-12-26-vap-food-safety.md',
    '2026-12-27-vap-ip-records.md',
)
WASTE_28 = {'US': 19, 'JP': 14, 'CA': 7, 'AU': 4, 'IE': 2, 'JE': 1, 'MU': 1, 'NZ': 1, 'GB': 1}
WASTE_TOPICS = (21, 19, 10)
WASTE_AFTERNOON_TOPICS = (15, 10, 5)
ENQUIRY_RECORD = ('https://github.com/veritaschain/vap-spec/blob/'
                  '95c8f6600c355d6a213527521ecd8a2012f2e99c/disclosures/2026-12-16-vap-enquiries.md')
VAP_RECORD = ('https://github.com/veritaschain/vap-spec/blob/'
              'fff7cd27624bac921c22910944f2218d9a934e94/disclosures/2026-12-14-vap-outreach.md')
REGIONS = ['asia', 'europe', 'africa', 'north', 'south', 'oceania']
LOCALES = {'en': ('English', 'en', 'en_US'), 'ja': ('日本語', 'ja', 'ja_JP'), 'zh': ('简体中文', 'zh-CN', 'zh_CN')}

TEXT = {
    'ja': dict(
        contact_link='12月26日20時08分までのVAP照会先は延べ{total}機関',
        contact_heading='VAP照会先の数え方',
        contact_detail=('12月14〜17日の{early}機関と、24日20時35分（日本時間）までの延べ{day}機関を合わせて、当時の累計は延べ{total}機関でした。'
                        '24日の第1〜7回の内訳は順に{groups}機関で、照会メール242通のうち同じ機関の別窓口への再送4通を除きました。'),
        contact_scope=('送信先を各回で数え、回をまたいで同じ機関が含まれる場合があります。再送・追加連絡・同じ照会のフォーム提出は加算しません。'
                       '10月のVCP提案と12月の別集計の88通は地図の対象ですが、機関数には含めていません。受領・承認・採択の件数ではありません。'),
        later='24日の全7回', later_dates='20時35分までに24日の提案先は68か国・地域になりました。追加の21か国・地域はすべて過去の提案先で、一覧とCSVに日付を追記しました。',
        latest_dates=('12月25日は{first}か国・地域、26日は{second}か国・地域に提案日を追記しました。いずれも掲載済みで、地図の範囲は変わりません。'
                      '国・地域ごとの日付には、不達や遅延の記録がない通常送信、または自動受信確認のあるメールを用いました。別窓口の案内や定型の回答予告だけでは日付を追加していません。'),
        recent_totals=('12月26日20時08分（日本時間）までの累計は延べ{total}機関です。25日と26日に始めた照会の{emails}通から、同じ機関への再送{retries}通を除き、延べ{added}機関を加えました。'
                       '送信先の集計には、再送後も不達だった1機関を含みます。'),
        recent_labels=('公共調達', '資格登録', '環境観測', '賭博・宝くじ等の監督', '食品安全'),
        recent_link='{name}（{count}機関）', recent_days=('12月25日開始', '12月26日開始'),
        metrology_title='法定計量の照会（12月26日20時37分、日本時間）',
        metrology=('44か国の97窓口に再送2通を含む99通を送りました。部門単位の窓口を含むため、上記の機関数とは別集計です。'
                   '休業・不在やメール受付終了の通知しかなかった国を除く39か国のうち、24か国にはすでに26日の記録があり、残る15か国に日付を追記しました。'),
        updated='2027年1月1日更新',
        waste_link='廃棄物の照会記録',
        waste_title='廃棄物の記録をめぐる初回照会　計{total}通',
        waste_intro=('VSOは、廃棄物の処理実績に関するAI要約を確かめるため、参照できる公開資料や記載欄を各窓口に尋ねました。'
                     '12月27日に日本国内へ{first}通、28日午前に{places}か国・地域へ{second}通を送り、午前までに計{morning}通となりました。'
                     '午後に14か国・地域へさらに{third}通を送りました。返信とフォームでの照会は含みません。'),
        waste_breakdown='12月28日午前の{second}通の内訳',
        waste_followup='14時05分（日本時間）時点で、午前の50窓口のうち1窓口から担当者の回答があり、10窓口は自動通知のみ、39窓口はどちらもありませんでした。',
        waste_afternoon='12月28日午後の{third}通の内訳',
        afternoon_topics=('同じ搬出分の記録の照合', '許可対象の業務と期間', '公表値の集計範囲と測定方法'),
        afternoon_status='14時10分（日本時間）までに6窓口から自動通知が届きました。午後の照会に対する担当者の回答や不達通知は、この時点では確認していません。',
        register_link='12月29日の照会',
        register_heading='12月29日　送信記録と、以前の照会に届いた回答',
        register_labels=dict(scores='工事の評点や免許の履歴など', forms='申請段階や資格の対象期間など',
                             responses='以前の照会に対する9件の回答', therapy='理学療法などの資格', searches='名簿検索の結果',
                             projects='技術者や事業者の資格', property='米国の不動産免許', branch='支店の所在地や所属関係',
                             signature='登録官の署名要件', farm='農産物の証明書', ip='実用新案の登録日'),
        register_batches=('12月29日、VSOは日米の窓口に公式フォームで照会しました。{scores}については日本時間1時00分55秒までに'
                          '送信完了表示を15件、自動通知を2通確認しました。{forms}については1時24分30秒までに送信完了表示を22件、'
                          '自動通知を8通確認しました。完了を確認できなかった1件は除き、どちらの回も担当者からの回答はその時点で0件です。'),
        register_responses=('{responses}は別に集計しました。たとえば米テキサス州の窓口によると、名簿には仲介業者とチーム名があっても、'
                            '個々の担当者がどのチームに所属するかは記録されていません。'),
        register_mail=('12月28日の照会メールは、{therapy}が4か国・地域の55窓口、{searches}が8か国・地域の66窓口、'
                       '{projects}が11か国・地域の75窓口宛てです。技術者の免許履歴に関する同じ質問で、8秒差で届いた受付メール2通は照会1件にまとめました。'),
        register_property=('{property}については12州の12窓口にメール11通とフォーム1件で照会しました。'
                           '別の回に{branch}について日米で送信完了を確認したフォームは10件です。'),
        register_guidance=('同日、VSOは{signature}についてデジタル証明書の要否を尋ねました。{farm}については、'
                           '同じ窓口から担当者の返信が2通届きました。VSOの送信は初回照会33通と返信2通の計35通です。'
                           'フィンランド特許登録庁は、{ip}と公報掲載をそれぞれ調べるための資料を案内しました。'),
        followup_labels=dict(farm='農産物', replies='米国7州の回答', relationships='登録情報の関係',
                             dates='名簿の更新日', drawings='添付図面', plots='分割完了届'),
        followup_heading='12月29日追記（日本時間）',
        followup_existing=('{farm}については1時14分までに33窓口中2窓口の担当者から計3通の返信があり、VSOの送信は'
                           '初回33通と返信3通の計36通になりました。{relationships}に関する22窓口のうち、1時54分までに'
                           '1窓口から担当者の回答がありました。{replies}は既存のメール5件・フォーム2件に対応し、照会数に加えません。'),
        followup_dates=('{dates}については1時51分05秒までに日米31窓口への送信を確認しました。自動通知10通のうち'
                        '1通は暫定照合です。担当者から回答があったのは当初1窓口で、2時12分までに2窓口になりました。'),
        followup_drawings='{drawings}については2時11分25秒までに日本27・米国2の計29窓口への送信を確認しました。自動通知11通のうち8通は暫定照合です。',
        followup_plots=('{plots}を扱った回は2時32分11秒までに国内11道県の36窓口への送信を確認しました。自動通知は17通で、'
                        'うち14通は本文の引用がなく、送信元・窓口・時刻による暫定照合です。'),
        later_label='3時05分には3窓口',
        outgoing_label='VSOから送った返信16通',
        followup_later='31窓口のうち、担当者からの回答は{later}に増えました。自動通知は10通のままです。4時39分時点の別集計で、{outgoing}は既存の照会12件に対応します。新たな照会には加えていません。',
        registry_link_jan2='1月2日の追記',
        registry_heading_jan2='2027年1月2日追記　電気料金・入金の配分・登録名義',
        registry_intro_jan2='以下は1月1日（日本時間）の技術照会の記録です。公開資料の探し方や、個別の事実を確かめるために必要な記録を尋ねました。',
        registry_notes_jan2=(
            ('利用日に有効だった料金表', '14時14分57秒時点で31窓口のうち、自動受付が3件、不在・遅延の案内が2件、到達未確認が26件です。同じ機関への宛先変更は1件の照会として扱いました。'),
            ('料金区分の適用条件と実際の設定', '18時01分時点で29窓口のうち2窓口から担当者の回答がありました。26件は到達未確認、1件は不達後の転送が未確認です。VAPの技術評価は含まれていません。'),
            ('1件の入金を複数の報告書に配分する方法', '14時43分39秒時点で57窓口のうち8窓口から自動返信があり、49窓口は到達未確認です。実際の送金や財産報告は行っていません。'),
            ('債権回収業者の登録名義', '12月31日の照会の続報です。6時時点で22窓口のうち1窓口から、公開資料では管理者と事業者の関係を確認できないとの回答がありました。'),
        ),
        registry_limits_jan2='以前に照会した機関の別部署も含みます。提案先の国・地域数や機関数には加えず、地図とCSVの集計は維持しています。受付や回答はVAPへの支持、採択、独立再現を示しません。',
        registry_more_jan2='決済の引き継ぎと証拠の照合に関するお知らせ',
        tariff_title='1月2日続報　電気料金の回答で訂正された年度',
        tariff_finding='担当者が最初の回答で示した年度を訂正しました。2026–27年度の公表済み料金表には、用途に条件のある宿泊施設の区分が載っています。1月2日時点で決定待ちだったのは2027–28年度の申請です。個々の施設にどの料金を適用したかは、利用日とメーターの設定記録で確かめます。',
        tariff_totals='2027年1月2日10時58分（日本時間）時点で、29窓口のうち2窓口から訂正を含め計3通の回答がありました。到達未確認は26件、転送未確認は1件のままです。3通ともVAPの技術評価は含んでいません。',
        tariff_source='訂正の経緯と照会の集計',
        decision_more='判定時に使えた証拠をどう確かめるか',
        registry_link_jan1='1月1日の照会記録',
        registry_heading_jan1='2027年1月1日\u3000資格・名簿・検査記録の照会（日本時間）',
        registry_intro_jan1='個人と事業者の資格がどちらも有効でも、その人が対象日の事業者名簿に載っていたかは別の資料で確かめます。以下はVSOの照会状況と、公開資料を使った演習のポイントです。',
        registry_notes_jan1=(
            ('防除業務の資格', '1月1日8時52分48秒時点で、5か国40窓口のうち8窓口から受信確認、別の2窓口から休業・遅延の通知が届きました。残る30窓口は到達未確認で、担当者からの回答は全体で0件です。英国でのフォーム再送は元の照会に含めました。'),
            ('警備会社の免許', '1月1日4時03分までに57窓口中7窓口の担当者から、挨拶を含む9通が届きました。同じ事業者の所属者が別の行に載っていても、各人に免許が交付されたとは限りません。'),
            ('送金業者の支配関係', '1月1日4時03分までに22窓口中4窓口の担当者から、取次ぎを含む5通の返信が届きました。社名と免許番号が変わらなくても、経営権が移っている場合があります。'),
            ('保険募集人', '1月1日2時02分までに50窓口中14窓口の担当者から計17通の連絡がありました。保険会社と種目が別々の一覧にある場合、その募集人がどの会社のどの種目を扱うかは、対象期間の記録で確かめます。'),
            ('薬局の所在地', '1月1日0時58分までに27窓口中7窓口の担当者から返信がありました。移転前後のどちらで検査を受けたかは、検査記録の住所や日付のある移転履歴で確かめます。'),
            ('自動車販売店', '1月1日0時03分までに48窓口中12窓口の担当者から計14通の返信が届きました。メーカーの一覧にある店舗と同じグループでも、別の店舗で同じメーカーの車を扱うかは個別に確認します。'),
            ('債権回収業者の許可', '12月31日8時までに22窓口中4窓口から受付5通と転送予定の通知1通が届きました。専門担当者への転送や確認が済んだかは不明です。'),
            ('エレベーターの検査', '12月31日7時03分までに45窓口中4窓口の担当者から計6通の返信が届きました。施工業者の事前チェック、検査官による検査の実施、合否の3点を分けて確かめます。'),
        ),
        registry_limits_jan1='同じ機関の別部署や過去の照会への返信を含むため、窓口数を地図やCSVの国・地域数、機関数には加えていません。受付や返信はVAPの技術評価や採択を示しません。',
        registry_more_jan1='AIの編集と資格の照合に関する更新',
        registry_link31='12月31日の照会記録',
        registry_heading31='2026年12月31日　登録簿で確認できることと照会の続報（日本時間）',
        registry_notes31=(
            ('事業者一覧', '12月30日23時11分までに、12月14〜17日に照会した1,026機関のうち101機関の担当者から計116通の返信が届きました。事業者一覧で分かるのは連絡先です。実施した検査は個別の記録で確かめます。'),
            ('ラトビアの商標', '12月30日付の記録は以前の照会への回答です。発行機関の名称が変わっても、同じ商標を二重に数えないように、番号の種類と元の登録日を照合します。'),
            ('薬局の登録', '31日3時03分までに27窓口中6窓口の担当者から返信がありました。番号の名義が薬剤師個人か、施設かを確かめます。'),
            ('送金業の登録日', '31日4時03分までに22窓口中2窓口の担当者から取次ぎを含む返信が3通届きました。初めて閲覧した日だけでは初回掲載日は分かりません。'),
            ('自動車販売店', '31日6時01分までに48窓口中10窓口の担当者から計11通の返信が届きました。店名にあるメーカー名だけでは契約先を特定できません。'),
            ('酒類販売の免許', '31日6時01分までに61窓口中9窓口の担当者から計11通の返信が届きました。窓口の指摘を受け、同じ場所で二つの免許が同時に有効という演習の前提を撤回し、対象日の名義人を調べる例に改めました。'),
            ('警備会社の免許', '31日6時01分までに57窓口中3窓口の担当者から返信がありました。VSOの照会メール1通は不達でした。同じ法人の改称と新法人への免許交付を区別します。'),
            ('債権回収業者の許可', '31日6時35分までに22窓口中4窓口から自動受付が届き、担当者の返信はありませんでした。1通に受付番号が二つ発行された場合も、照会は1件です。'),
        ),
        registry_limits31='機関数と分野別の窓口数は別集計です。同じ機関の別部署や既存の照会への返信を含むため、地図の国・地域数と提案先の機関数は据え置きました。照会への返信はVAPの評価や採択を示しません。',
        registry_more31='許可番号から業者数を判断する演習',
        registry_link30='12月30日の照会',
        registry_heading30='2026年12月30日　窓口からの回答と登録記録の読み方（日本時間）',
        registry_notes30=(
            ('住宅ローンの支店登録', '6時07分までに33窓口中7窓口の担当者から回答がありました。演習では、同じ通りにある2支店を部屋番号で区別します。'),
            ('エレベーターの許可', '10時06分時点で45窓口のうち、1窓口が資料の請求手順を案内し、14窓口は自動通知のみ、30窓口は返信未確認です。改修許可だけでは運転の可否は分かりません。'),
            ('保険募集人の登録', '50窓口に照会し、10時27分25秒までに自動返信・定型案内が20通届きました。個別の回答はまだありません。免許の有効期間と見積もり時点での保険会社からの委任を別々に確かめます。'),
            ('宿泊施設の登録更新', '12時01分までに112窓口中18窓口の担当者から返信がありました。演習では5月10日に更新期間が始まります。9日からの2泊のうち、最初の1泊は更新前の登録記録で確かめます。'),
        ),
        registry_followup30=(
            ('公証手続きの照会', '13時18分36秒時点で、6か国の51窓口に照会し、14窓口から自動通知16通を受け取りました。個別の質問への回答は未確認です。'),
            ('旅行代理店と販売窓口', '13時22分時点で、同じ112窓口のうち担当者から返信があったのは20窓口です。自動通知のみ28、案内の送信方法が不明なもの1、返信も不達通知も未確認のもの63。送信は照会112通と返信21通の計133通です。'),
        ),
        registry_limits30='件数は分野ごとの照会窓口数です。同じ機関の別部署を含むため、地図の国・地域数や機関数には加えていません。例はVSOが作成した架空の事例で、窓口の回答はVAPの評価や採択を示しません。',
        registry_more30='記録の対象と有効期間を確かめる演習',
        registry_heading='2026年12月29日　資格・許可に関する照会と回答（日本時間）',
        registry_notes=(
            ('歯科・検眼・眼鏡関連の登録簿', '4時49分までに48窓口中2窓口の担当者から回答がありました。うち1窓口は先に自動通知を送っています。VSOの送信50通は初回48通と返信2通です。'),
            ('許可の対象期間', '5時03分27秒時点で日米44窓口へのフォーム送信を確認しました。自動通知15通のうち7通は暫定照合です。送信後にエラーが出た1件は除外しました。'),
            ('不動産関連の資格検索', '9時22分34秒時点で送信54通のうち1通は不達でした。13窓口から自動返信が14通届きました。残る53通すべての到達は未確認です。'),
            ('投資顧問の州登録と届出', '10時46分に照会メールを1通送りました。先のフォーム送信31件とは別に記録しました。'),
            ('住宅ローン担当者のスポンサー', '12時35分19秒時点で米国28州・カナダ5州の33窓口への送信を確認しました。自動返信は5窓口から届き、担当者の回答はありませんでした。'),
        ),
        register_limits='照会先が重なるため、これらの件数を地図や機関数に加えていません。送信完了や資料の案内は、VAPの技術評価や採択を示しません。',
        register_more='AIエージェントの書き込み先と権限を確かめる',
        scope_heading='12月28日までの分野別の照会記録',
        scope_labels=('廃棄物管理票', '貸金業者の登録', '製品の引取り・冷媒回収', '上下水道・水資源', '農産物の認証・表示', '食品安全', '知的財産'),
        scope_forms='12月27日のフォーム送信分では、{0}について国内19市に照会し、8市の担当者から回答がありました。{1}については3か国・地域の21窓口に送り、3窓口から資料の案内、1窓口から回答時期の連絡がありました。',
        scope_emails='12月28日の初回照会メールは、{2}が17か国・地域へ36通、{3}が12か国へ37通（うち1通は受信拒否）、{4}が17か国へ33通です。',
        scope_updates='12月28日19時04分（日本時間）時点で、再送や返信を含むVSOの送信は、{5}が84機関へ89通、{6}が109窓口へ118回（メール117通とフォーム1件）です。',
        scope_patent_label='特許文献の翻訳箇所をめぐる照会',
        scope_patent='VSOは{link}の受付連絡に1通返信しました。12月28日19時13分（日本時間）時点で、知的財産の送信は計119回（メール118通とフォーム1件）です。照会先は109窓口のままで、引用元に関する回答を待っています。',
        scope_dental_label='歯科・検眼・眼鏡関連の登録簿',
        scope_dental='同日、{link}の読み方について、10か国・地域の48窓口に初回照会メールを48通送りました。19時14分36秒（日本時間）時点で、自動受付は4窓口、休業・不在の案内は3窓口、到達未確認は41窓口です。担当者からの回答は確認していません。',
        scope_note='分野間で照会先が重なるため合算しません。公表資料の読み方についての回答から、VAPの技術評価や採択は確認できません。',
        scope_more='照会の内容と、回答から分かること',
        waste_topics=('許可・登録が対象とする業務、車両、施設', '搬出・受入れ・訂正・処理の記録の照合', '公表された数量の集計期間と処理段階'),
        waste_uk='英国（北アイルランド）', waste_unit='{count}通',
        waste_status=('12月28日9時24分（日本時間）までに、この50通に対して11窓口から自動通知が12通届き、うち2窓口が受付番号を発行しました。'
                      '送信数には、窓口の移転により担当者が確認しない1通も含みます。送信数からは到達やVAPの正式受理・技術評価の有無を判断できません。'),
        waste_scope='同じ機関の別部署を含むため、延べ機関数とは別に集計しています。地図とCSVの記録は12月27日までです。',
        waste_demo='受入量と再生利用量を見比べる', waste_source='照会の公開記録を読む',
        dates27=('12月27日3時06分（日本時間）までの送信記録を照合しました。交通の43か国・地域と知的財産の97か国・地域のうち、35か国・地域が重なり、計105か国・地域に日付を記載しました。'
                 '不達や遅延の通知がない通常送信、自動受信確認、受付番号のある公式フォームを対象としました。休業や再送依頼の通知だけでは加えず、広域機関の加盟国にも広げていません。'),
        offices27='以下は部門を含む窓口単位の記録です。延べ機関数には加算しません。',
        transport='道路・鉄道（12月27日2時34分、日本時間）',
        transport_note='45か国・地域の74窓口に、再送を含めて78回送信しました。',
        ip='知的財産（12月27日3時06分、日本時間）',
        ip_note='99か国・地域の104窓口と広域5機関の計109窓口に、再送を含めて111回送信しました。',
        additional_heading='12月27日に照会したほかの7分野',
        additional_labels=('建設業の許可・工事記録', '作業の監督・資格登録', '教員の登録・免許', '看護職・助産師の登録', '保育施設の監督', '宿泊・旅行業などの登録', '廃棄物の受入れ・再生利用'),
        additional_count='{name}（{count}窓口）',
        additional_scope='同じ機関でも担当部署が異なれば、別の窓口として数えました。地図とCSVの国・地域数に変更はありません。窓口数は、照会の受領や提案の採択を示すものではありません。',
        additional_source='7分野の照会記録', additional_more='照会内容と回答状況',
        delay='12月27日2時時点で、法定計量の到達未確認89窓口のうち1件に遅延通知がありました。',
        additions='12月16・17日の記録から25か国・地域、24日の記録から11か国、27日の記録からトルコとイスラエルを追加しました。',
        reconciliation='従来の162か国・地域と照合し、12月16日の送信分から21か国・地域、17日分から4か国・地域を追加しました。24日10時13分（日本時間）までの66通の提案先は重複を除くと47か国・地域で、このうち36か国・地域は17日までの記録と重なります。国・地域の内訳はVSOの送信履歴で照合しました。',
        report_early='12月14〜17日の照会', report_latest='24日の第1〜4回',
        enquiry_update='12月17日7時02分時点で、14日からの技術照会先は534機関でした。',
        enquiry_followup='12月17日13時37分（日本時間）までに、VSOは1,026機関に再送や追加連絡を含めて計1,079通を送りました。29機関の担当者からの返信34通と自動通知が届いた照会143件は別集計です。VAPの技術検証を報告した返信はありません。当時の地図とCSVのVAP欄は14・15日分でした。',
        enquiry_source='照会の集計表', followup_label='12月18日の続報',
        enquiry_label='技術照会の続報（12月17日）',
        enquiry_latest='12月18日8時50分（日本時間）までに同じ1,026機関へ計1,104通を送り、56機関の担当者から63通の返信がありました。自動通知や定型の事務連絡が届いた照会は別集計で148件です。VAPの技術検証を報告した機関はありません。',
        latest_label='12月18日の集計と数え方',
        enquiry_dec19='12月19日10時47分（日本時間）までに、同じ1,026機関へ計1,127通を送り、79機関の担当者から88通の返信を受けました。VAPの技術検証を報告した機関はありません。この時点では地図とCSVの対象期間に変更はありませんでした。', dec19_label='12月19日の内訳',
        dec21_time='12月21日10時（日本時間）', dec21_totals='VAPの照会先は1,026機関、送信は1,128通です。80機関の担当者から89通の返信があり、953件で初回の返信か続報を待っています。', dec21_more='照会の内訳と別集計',
        dec22_time='12月22日18時07分（日本時間）', dec22_totals='VSOはVAPについて1,026機関に計1,140通を送り、91機関の担当者から102通の返信を受けました。初回の返信待ちは917件、続報待ちは27件です。VAPを技術的に検証したとの報告はありません。', dec22_more='照会の集計方法と内訳',
        dec23_time='2026年12月23日 13時00分（日本時間）時点', dec23_totals='VAPについて1,026機関へ計1,148通を送信し、98機関の担当者から110通の返信を受けました。初回の返信待ちは910件、続報待ちは27件です。VAPの技術検証を報告した機関はありません。', dec23_more='集計の範囲',
        dec24_time='2026年12月23日 17時02分（日本時間）時点', dec24_totals='VSOはVAPについて1,026機関へ計1,149通を送信し、98機関の担当者から110通の返信を受けました。回答待ち938件の内訳は初回の返信待ち910件、続報待ち28件です。技術検証を報告した機関はありません。',
        dec21_date='12月21日追記', dec21_note='同じ5件の照会への遅延通知は累計9通です。同一の再送分に届いた2通を含みます。この再送分の配信結果は未確定です。遅延通知は担当者の返信に含めません。', dec21_label='集計から除いたやり取り',
        title='VAP・VCPの提案先一覧 | VSO — VeritasChain',
        heading='提案先の国・地域', section='標準化', language='言語', skip='一覧へ移動',
        description='VeritasChain Standards Organization（VSO）が2026年10月26日と12月14〜17日・24〜27日にVAP・VCPを提案した国・地域を、規格別・地域別に検索できます。',
        asof='2026年12月16日公開', intro='2026年10月と12月にVSOが提案した国・地域を一覧で表示しています。',
        stats=['国・地域（重複除外）', 'VAP · 12月14〜17日・24〜27日', 'VCP · 10月26日'],
        map='VAPとVCPの提案先の分布。小さな島や地域は下の一覧で確認できます。', legend=['VAPのみ','VCPのみ','両方'],
        list='国・地域から探す', download='CSVをダウンロード', info='集計方法と出典', search='国名・地域名・2文字コード',
        region='地域で絞り込む', anywhere='全地域', project='規格で絞り込む', all='すべて', both='両方',
        regions=['アジア','ヨーロッパ','アフリカ','北米・中米・カリブ海','南米','オセアニア'],
        count='{count}件を表示', clear='条件をクリア', empty='該当する国・地域がありません。国名や絞り込み条件を変えてください。',
        note='両方に含まれる{overlap}か国・地域は1回ずつ数えています。',
        method='対象は次の送付記録です。過去の全提出先を網羅した累計ではありません。日付は日本時間です。',
        vap='2026年12月14日・15日の技術提案と照会。主台帳の188件から140か国・地域を確認し、別途送付した88通から重複を除いた21か国・地域を加えました。12月14日分の公開資料は初日の117件だけを扱っています。',
        vcp='2026年10月26日に技術資料を送付した26か国。メール25件と受付確認済みの公式フォーム1件を、同日の3件のお知らせと照合しました。',
        rules='同じ国・地域に複数回送付した場合も各規格で1件と数えました。EU・広域機関への送付から加盟国を加算していません。不達、窓口停止、配信遅延、一部不達の記録しかない先は除外しました。VAPには金融以外の分野への技術照会も含みます。',
        privacy='VSOが自らの送信記録を基に作成しました。この一覧には個別の宛先や通信内容を掲載していません。地図は分布の概略です。正確な掲載範囲は一覧とCSVで確認できます。',
        vaplink='12月14日の照会記録', rounds=['第1回・10か国','第2回・8か国','第3回・8か国'], corrections='訂正履歴', top='一覧の先頭へ'),
    'en': dict(
        contact_link='VAP through 26 Dec, 20:08 JST · {total} institutional contacts',
        contact_heading='How VSO counts institutional contacts',
        contact_detail=('VSO recorded {early} institutions on 14–17 December and {day} contacts on 24 December by 20:35 JST, for {total} institutional contacts. '
                        'The seven groups on 24 December accounted for {groups} contacts respectively. Four of the 242 enquiry emails went to other addresses at the same institutions.'),
        contact_scope=('Each group counts an institution once. An institution may appear in more than one group. Resends, follow-ups and forms for existing enquiries add no contacts. '
                       'The map includes October VCP proposals and a separate set of 88 December messages. The institution count excludes both. These figures do not establish receipt, endorsement or adoption.'),
        later='All seven groups on 24 December', later_dates='By 20:35 JST, the 24 December records covered 68 countries and territories. All 21 additional destinations were already on the map. The list and CSV now include their new dates.',
        latest_dates=('The list adds dates for {first} destinations on 25 December and {second} on 26 December. All were already on the map. '
                      'For these dates, VSO counted ordinary sends without a reported failure or delay and messages with automatic receipt acknowledgements. '
                      'A referral or a generic notice about response times alone did not qualify.'),
        recent_totals=('By 20:08 JST on 26 December, the cumulative count reached {total} institutional contacts. '
                       'The groups opened on 25 and 26 December added {added} contacts across {emails} emails, excluding {retries} repeat sends. '
                       'The count includes one institution where both delivery attempts failed.'),
        recent_labels=('Public procurement', 'Professional registers', 'Environmental monitoring', 'Gambling oversight', 'Food safety'),
        recent_link='{name} ({count})', recent_days=('Opened 25 December', 'Opened 26 December'),
        metrology_title='Legal metrology enquiries (26 December, 20:37 JST)',
        metrology=('VSO sent 99 emails, including two repeat sends, to 97 offices in 44 countries. This count includes departments, so VSO reports it separately from institutions. '
                   'After excluding countries with only absence or channel closure notices, 39 qualified for the date list. Of these, 24 already had a 26 December entry and 15 gained the date.'),
        updated='Updated 1 January 2027',
        waste_link='Waste enquiries',
        waste_title='Waste tracking · {total} initial enquiry emails',
        waste_intro=('VSO asked which public records and fields a reviewer could use to check an AI summary of waste treatment. '
                     'We sent {first} emails in Japan on 27 December and {second} across {places} countries and territories the next morning, bringing the count to {morning}. '
                     'We sent {third} more across 14 countries and territories that afternoon. The count excludes replies and form submissions.'),
        waste_breakdown='Morning of 28 December · {second} enquiries',
        waste_followup='By 14:05 JST, staff at one of those 50 offices had replied. Ten offices had sent only automated notices and 39 had sent neither.',
        waste_afternoon='Afternoon of 28 December · {third} enquiries',
        afternoon_topics=('Matching records for a single shipment', 'Activities and dates covered by permits', 'What published figures cover and how they were measured'),
        afternoon_status='By 14:10 JST, six offices had sent automated notices. VSO had seen no staff reply or delivery failure for the afternoon round.',
        register_link='29 December enquiries',
        register_heading='29 December · Form submissions and replies to earlier questions',
        register_labels=dict(scores='contractor scores and licence history', forms='application stages and credential periods',
                             responses='9 replies to earlier enquiries', therapy='therapy credentials', searches='register searches',
                             projects='project credentials', property='US real estate licensing', branch='branch addresses and affiliations',
                             signature='the registrar’s signature requirements', farm='agricultural certificates', ip='utility model registration dates'),
        register_batches=('On 29 December, VSO used official forms to contact offices in Japan and the US. For questions including {scores}, '
                          'we saw 15 submission confirmations and received 2 automated emails by 01:00:55 JST. For questions including {forms}, '
                          'we saw 22 confirmations and received 8 automated emails by 01:24:30 JST. We excluded one unconfirmed submission. '
                          'Neither group had a staff reply by its cutoff.'),
        register_responses=('We counted {responses} separately. For example, the Texas licensing office explained that its records show sponsorship '
                            'and team names under the broker but do not identify each agent’s team.'),
        register_mail=('On 28 December, VSO emailed 55 offices in four jurisdictions about {therapy}, 66 in eight about {searches} and '
                       '75 in 11 about {projects}. Two receipts eight seconds apart related to a single enquiry about an engineer’s licence history.'),
        register_property=('VSO contacted 12 offices in 12 states about {property} by 11 emails and one form. A separate round covering '
                           '{branch} produced 10 form confirmations in Japan and the US.'),
        register_guidance=('That day, VSO asked whether {signature} called for a digital certificate. One office sent two staff replies about '
                           '{farm}. VSO sent 35 emails in that series, comprising 33 initial enquiries and two replies. The Finnish Patent and '
                           'Registration Office identified separate sources for {ip} and Gazette notices.'),
        followup_labels=dict(farm='agricultural records', replies='seven US state offices', relationships='register relationships',
                             dates='register dates', drawings='referenced drawings', plots='partial completion'),
        followup_heading='29 December follow-up (JST)',
        followup_existing=('By 01:14, staff at two of 33 offices had sent three replies about {farm}. VSO sent 33 initial emails and '
                           'three replies, 36 in all. By 01:54, staff at one of 22 offices had replied about {relationships}. '
                           'Replies from {replies} relate to five emails and two forms already counted.'),
        followup_dates=('By 01:51:05, VSO had confirmed form submissions to 31 offices in Japan and the US in the round on {dates}. '
                        'One of ten automated notices was a provisional match. Staff at one office had replied then and at two by 02:12.'),
        followup_drawings=('By 02:11:25, VSO had confirmed submissions to 29 offices on {drawings}, 27 in Japan and two in the US. '
                           'Eight of 11 automated notices were provisional matches.'),
        followup_plots=('By 02:32:11, VSO had confirmed submissions to 36 offices across 11 Japanese prefectures in the round on '
                        '{plots}. Of 17 automated messages, 14 omitted the enquiry text. VSO matched them provisionally by sender, office and time.'),
        later_label='three of the 31 offices',
        outgoing_label='16 replies sent by VSO',
        followup_later=('By 03:05, staff at {later} had responded. The automated count stayed at ten. A separate tally at 04:39 '
                        'covers {outgoing} on 12 existing enquiries. These follow-ups added no new enquiries.'),
        registry_link_jan2='2 January update',
        registry_heading_jan2='2 January 2027 · Tariffs, payment allocation and licence holders',
        registry_intro_jan2='These snapshots cover technical enquiries on 1 January (JST). VSO asked where to find public guidance and which records could establish a particular fact.',
        registry_notes_jan2=(
            ('Tariff sheet in force on the service date', 'By 14:14:57, three of 31 offices had sent automated acknowledgements and two had sent absence or delay notices. Delivery to 26 remained unconfirmed. A rerouted message to the same authority counted once.'),
            ('Tariff eligibility and assignment', 'By 18:01, staff at two of 29 contacts had replied. Receipt was unconfirmed for 26 and forwarding after a delivery failure for one. Neither reply assessed VAP.'),
            ('Allocating one transfer across reports', 'By 14:43:39, eight of 57 offices had sent automated replies. Delivery to the other 49 remained unconfirmed. VSO made no payment and filed no property report.'),
            ('Collection agency licences', 'Follow-up to the 31 December enquiries. By 06:00, one of 22 offices had explained that public records could not establish a link between the manager and the agency.'),
        ),
        registry_limits_jan2='Some offices belong to institutions contacted earlier. These enquiries add no proposal destinations or institutions to the map or CSV. Acknowledgements and replies establish no endorsement, adoption or independent reproduction.',
        registry_more_jan2='Payment handoffs and evidence review',
        tariff_title='2 January follow-up · Which tariff year was pending?',
        tariff_finding='An office corrected the year in its first reply. The published 2026–27 schedule lists the lodging category with a condition on use. The application still pending on 2 January concerned 2027–28. To check the rate a particular property received, match the service date to the meter’s tariff record.',
        tariff_totals='By 10:58 JST on 2 January 2027, staff at two of 29 contacts had sent three replies, including the correction. Receipt remained unconfirmed for 26 enquiries and forwarding for one. None of the three replies assessed VAP.',
        tariff_source='Correction and enquiry counts',
        decision_more='How to check which evidence was available at decision time',
        registry_link_jan1='1 January update',
        registry_heading_jan1='1 January 2027 · Credentials, listings and inspection records (JST)',
        registry_intro_jan1='A worker and a firm can each hold a valid credential. To establish that the firm listed that worker on a given date, look for a record linking them. These examples pair VSO’s enquiry results with questions from its exercises.',
        registry_notes_jan1=(
            ('Pest management credentials', 'As of 08:52:48 on 1 January, 8 of 40 desks in five countries had acknowledged receipt. Two others reported a closure or delay. Delivery to 30 remained unconfirmed. No staff had replied. VSO counted a UK form submission and the original email as one enquiry.'),
            ('Security agency licences', 'By 04:03 on 1 January, staff at 7 of 57 desks had sent 9 messages, including a courtesy reply. Separate rows for people at one agency do not establish that each holds a personal licence.'),
            ('Control of a money transmitter', 'By 04:03 on 1 January, staff at 4 of 22 desks had sent 5 replies, including a referral. Control can change while the company name and licence number stay the same.'),
            ('Insurance agents', 'By 02:02 on 1 January, staff at 14 of 50 desks had sent 17 messages. When a register lists insurers and lines of insurance separately, look for a dated record linking the agent, insurer and line.'),
            ('Pharmacy location', 'By 00:58 on 1 January, staff at 7 of 27 desks had replied. To identify the site visited before or after a move, check the inspection address or a dated address history.'),
            ('Vehicle dealers', 'By 00:03 on 1 January, staff at 12 of 48 desks had sent 14 replies. A manufacturer’s listing for one dealership leaves the make sold by another branch of the same group unconfirmed.'),
            ('Collection agency permits', 'By 08:00 on 31 December, 4 of 22 offices had sent 5 acknowledgements and one notice of planned routing. Whether a specialist received or reviewed the enquiry remained open.'),
            ('Elevator inspections', 'By 07:03 on 31 December, staff at 4 of 45 desks had sent 6 replies. Check the contractor’s preparation, the inspector’s visit and the outcome separately.'),
        ),
        registry_limits_jan1='Some desks share an institution and some replies concern earlier enquiries. These figures leave the map and CSV totals unchanged. Acknowledgements and replies do not establish technical assessment or adoption of VAP.',
        registry_more_jan1='Read the update on AI edits and credential checks',
        registry_link31='31 December update',
        registry_heading31='31 December 2026 · How to read register entries and replies (JST)',
        registry_notes31=(
            ('Provider directory', 'By 23:11 on 30 December, staff at 101 of the 1,026 institutions contacted on 14–17 December had sent 116 replies. A directory gives a contact. The reviewer still needs records of the checks a provider performed.'),
            ('Latvian trade marks', 'The 30 December note follows up on an earlier enquiry. When the publishing office changes its name, compare the type of number and the original registration date before counting another mark.'),
            ('Pharmacy registration', 'By 03:03 on 31 December, staff at six of 27 offices had replied. Verify whether the number identifies the pharmacist or the facility.'),
            ('Money transmission', 'By 04:03 on 31 December, staff at two of 22 offices had sent three replies, including a referral. The date a reviewer first saw an entry cannot establish when it first appeared.'),
            ('Vehicle dealers', 'By 06:01 on 31 December, staff at 10 of 48 offices had sent 11 replies. A brand in the dealership name cannot establish a franchise agreement.'),
            ('Alcohol licensing', 'By 06:01 on 31 December, staff at nine of 61 offices had sent 11 replies. After feedback, VSO withdrew the assumption that two licences could cover the premises at once. The exercise now asks who held the licence on a specific date.'),
            ('Security agency licences', 'By 06:01 on 31 December, staff at three of 57 offices had replied. One email failed delivery. Distinguish a change of name from a licence issued to a new entity.'),
            ('Debt collection permits', 'By 06:35 on 31 December, four of 22 offices had sent automated acknowledgements. No staff replies had arrived. Two ticket numbers for the same email count as one enquiry.'),
        ),
        registry_limits31=('VSO counts institutions and offices separately. Departments can share a parent institution and replies can concern earlier enquiries. '
                           'The country, territory and institution totals are unchanged. Replies do not establish evaluation or adoption of VAP.'),
        registry_more31='How many collection agencies do the permit numbers identify?',
        registry_link30='30 December enquiries',
        registry_heading30='30 December 2026 · Office replies and how to read the records (JST)',
        registry_notes30=(
            ('Mortgage branch records', 'By 06:07, staff at seven of 33 offices had replied. The exercise uses suite numbers to distinguish two branches on the same street.'),
            ('Elevator permits', 'By 10:06, one of 45 offices had explained how to request records. Fourteen sent only automated notices and 30 had yet to reply. A permit for alterations alone leaves permission to operate unverified.'),
            ('Insurance appointments', 'VSO contacted 50 offices. By 10:27:25, 20 automated or routine notices had arrived, with no substantive replies. Check the licence term and the appointment with the insurer at the time of the quote separately.'),
            ('Accommodation registration', 'By 12:01, staff at 18 of 112 offices had replied. In the exercise, the renewed term starts on 10 May. For a two-night stay starting on 9 May, check the previous term for the first night.'),
        ),
        registry_followup30=(
            ('Notarial records', 'By 13:18:36, enquiries to 51 offices in six countries had produced 16 automatic notices from 14 offices. No answer to an individual question had been recorded.'),
            ('Travel agencies and sales desks', 'At 13:22, staff at 20 of the same 112 offices had replied. Another 28 sent automated notices only. One notice had an unclear origin and 63 offices had neither a recorded reply nor a delivery failure. VSO sent 112 enquiries and 21 replies, totalling 133 messages.'),
        ),
        registry_limits30=('Each series counts offices, including departments of the same institution. The map and the country, territory and institution totals are unchanged. '
                           'VSO wrote the fictional examples. Replies do not establish evaluation or adoption of VAP.'),
        registry_more30='Check what a record covers and when it applies',
        registry_heading='29 December 2026 · Licensing and permit enquiries (JST)',
        registry_notes=(
            ('Dental and optical registers', 'By 04:49, staff at two of 48 offices had replied. One had already sent an automated notice. VSO sent 48 initial emails and two replies, 50 in all.'),
            ('Permit periods', 'By 05:03:27, VSO had confirmed form submissions to 44 offices in Japan and the US. Seven of 15 automated notices were provisional matches. One submission that returned an error was excluded.'),
            ('Property credential searches', 'By 09:22:34, one of 54 emails had failed delivery. Thirteen offices sent 14 automated replies. Delivery of all 53 remaining emails was unconfirmed.'),
            ('Investment adviser registration and notice filing', 'VSO sent one email at 10:46 and recorded it separately from the earlier 31 forms.'),
            ('Mortgage sponsorship', 'By 12:35:19, VSO had emailed 33 desks in 28 US states and five Canadian provinces. Five desks sent automated replies. No staff replies had arrived.'),
        ),
        register_limits=('Offices can recur across groups. These figures leave the map and institution count unchanged. '
                         'Submission confirmations and guidance on sources do not establish technical review or adoption of VAP.'),
        register_more='Check where an AI agent wrote and whether it had permission',
        scope_heading='Enquiries by topic through 28 December',
        scope_labels=('waste manifests', 'lender registers', 'product take-back and refrigerant recovery', 'water and wastewater records', 'agricultural certification and labelling', 'food safety', 'intellectual property'),
        scope_forms='On 27 December, VSO used official forms to ask 19 Japanese cities about {0}. Staff in eight cities replied. Of 21 offices in three jurisdictions contacted about {1}, three pointed to sources and one gave a response timeframe.',
        scope_emails='On 28 December, VSO sent 36 initial emails across 17 countries and territories about {2}, 37 across 12 countries about {3} (one rejected), and 33 across 17 countries about {4}.',
        scope_updates='As of 19:04 JST on 28 December, including resends and replies, VSO had sent 89 emails to 84 institutions about {5} and made 118 submissions (117 emails and one form) to 109 offices about {6}.',
        scope_patent_label='enquiry about a translated patent passage',
        scope_patent='VSO replied once to the acknowledgement of its {link}. By 19:13 JST on 28 December, VSO had made 119 transmissions on intellectual property (118 emails and one form) to the same 109 offices. The source of the passage remains an open question.',
        scope_dental_label='dental, optometry and dispensing registers',
        scope_dental='That day VSO also sent 48 initial enquiries by email to 48 offices in 10 jurisdictions about {link}. By 19:14:36 JST, four offices had acknowledged receipt automatically and three had reported closures or absences. Delivery to 41 offices remained unconfirmed. VSO had received no staff responses.',
        scope_note='Recipients can overlap across topics, so we keep these figures separate. Guidance on public records does not establish technical assessment or adoption of VAP.',
        scope_more='What VSO asked and what the replies establish',
        waste_topics=('Activities, vehicles and sites covered by permits or registrations', 'Matching shipments to receipts, corrections and treatment records', 'Reporting periods and processing stages behind published quantities'),
        waste_uk='United Kingdom (Northern Ireland)', waste_unit='{count}',
        waste_status=('By 09:24 JST on 28 December, 11 offices in that round had sent 12 automated notices. Two issued case numbers. '
                      'The total includes one email sent to an old address. Its automated reply said no one would read it. '
                      'These figures do not establish delivery, formal acceptance or technical assessment of VAP.'),
        waste_scope=('These counts include departments within the same institution, so we keep them separate from the institutional total. '
                     'The map and CSV cover records through 27 December.'),
        waste_demo='Compare received and recycled quantities', waste_source='Read the public enquiry record',
        dates27=('VSO checked its sending records through 03:06 JST on 27 December. Of 43 transport and 97 intellectual property destinations that qualified, 35 overlapped. The list records that date for 105 countries and territories. '
                 'We counted ordinary sends without a failure or delay notice, automated acknowledgements and official forms with reference numbers. Closure or resubmission notices alone did not qualify. We excluded regional offices from the geographic count.'),
        offices27='These figures count offices, including departments. They are separate from the institutional contact total.',
        transport='Road and rail (27 December, 02:34 JST)',
        transport_note='VSO contacted 74 offices in 45 countries and territories in 78 attempts, including repeat submissions.',
        ip='Intellectual property (27 December, 03:06 JST)',
        ip_note='VSO made 111 attempts, including repeat submissions, to contact 109 offices. These comprise 104 offices in 99 countries and territories and five regional offices.',
        additional_heading='Seven other areas of enquiry on 27 December',
        additional_labels=('Construction licences and records', 'Work supervision and trade registers', 'Teacher registration and licensing', 'Nursing and midwifery registration', 'Child care oversight', 'Accommodation and travel registers', 'Waste receipts and recycling'),
        additional_count='{name} ({count} offices)',
        additional_scope='Separate departments of one institution can each count as an office. These figures do not change the country and territory counts on the map or in the CSV. They do not establish receipt or adoption.',
        additional_source='Records for all seven areas', additional_more='Questions and responses',
        delay='At 02:00 JST on 27 December, one of the 89 unconfirmed metrology deliveries had a delay notice.',
        additions='Records from 16–17 December added 25 destinations. The 24 December update added 11 more. Türkiye and Israel joined the list on 27 December.',
        reconciliation='The records for 16 December added 21 countries and territories to the original list. Those for 17 December added four more. The 66 emails sent by 10:13 JST on 24 December covered 47 distinct destinations. VSO had already contacted 36 of them by 17 December. VSO checked the destinations against its sent mail.',
        report_early='14–17 December enquiries', report_latest='Groups 1–4 on 24 December',
        enquiry_update='As of 07:02 JST on 17 December, VSO had contacted 534 institutions since 14 December.',
        enquiry_followup='By 13:37 JST on 17 December, VSO had sent 1,079 emails to 1,026 institutions, including resends and follow-ups. Staff at 29 institutions sent 34 replies. VSO counted 143 automated notices separately. No reply reported technical validation of VAP. At the time, the VAP map and CSV covered only 14–15 December.',
        enquiry_source='Enquiry totals', followup_label='18 December update',
        enquiry_label='17 December enquiry update',
        enquiry_latest='By 08:50 JST on 18 December, VSO had sent 1,104 emails to the same 1,026 institutions. Staff at 56 institutions sent 63 replies. Automated or routine notices covered 148 enquiries, counted separately. No institution reported validating VAP.',
        latest_label='18 December totals and counting method',
        enquiry_dec19='By 10:47 JST on 19 December, VSO had sent 1,127 emails to the same 1,026 institutions. Staff at 79 institutions sent 88 replies. None reported technical validation of VAP. The map and CSV still covered the original dates at that time.', dec19_label='19 December breakdown',
        dec21_time='21 December, 01:00 UTC', dec21_totals='VSO sent 1,128 VAP emails to 1,026 institutions. Staff at 80 institutions sent 89 replies. A total of 953 enquiries await a first or further reply.', dec21_more='See the breakdown and separate group',
        dec22_time='22 December, 09:07 UTC', dec22_totals='VSO sent 1,140 emails about VAP to 1,026 institutions. Staff at 91 institutions sent 102 replies. VSO awaits a first reply on 917 enquiries and a further reply on 27. No institution reported technical validation of VAP.', dec22_more='How VSO counted the enquiries',
        dec23_time='23 December 2026, 04:00 UTC', dec23_totals='VSO sent 1,148 emails to 1,026 institutions about VAP. Staff at 98 institutions sent 110 replies. A first reply is pending in 910 cases and a further reply in 27. No institution reported technical validation of VAP.', dec23_more='How the replies are counted',
        dec24_time='23 December 2026, 08:02 UTC', dec24_totals='VSO sent 1,149 emails to 1,026 institutions about VAP. Staff at 98 institutions sent 110 replies. Of 938 pending enquiries, 910 await a first reply and 28 a follow-up. No institution reported technical validation.',
        dec21_date='21 December update', dec21_note='Nine delay notices concern the same five enquiries. Two relate to one resend whose delivery remains unconfirmed. Delay notices do not count as staff replies.', dec21_label='Correspondence outside these counts',
        title='VAP and VCP proposals by country and territory | VSO — VeritasChain',
        heading='Proposals by country and territory', section='Standardization', language='Language', skip='Skip to the list',
        description='Explore the countries and territories where VeritasChain Standards Organization (VSO) made VAP and VCP proposals on 26 October, 14–17 December and 24–27 December 2026. Filter by region or specification.',
        asof='Published 16 December 2026', intro='This list shows the countries and territories where VSO made proposals in October and December 2026.',
        stats=['Distinct destinations', 'VAP · 14–17, 24–27 Dec', 'VCP · 26 Oct'],
        map='Map of VAP and VCP proposals by country and territory. See the list for small islands and territories.', legend=['VAP only','VCP only','Both'],
        list='Find a destination', download='Download CSV', info='Method and sources', search='Country, territory or two-letter code',
        region='Filter by region', anywhere='All regions', project='Filter by specification', all='All', both='Both',
        regions=['Asia','Europe','Africa','North America, Central America and the Caribbean','South America','Oceania'],
        count='Showing {count} destinations', clear='Clear filters', empty='No matching destinations. Try a different name or change the filters.',
        note='The total counts the {overlap} destinations common to both records once.',
        method='The index covers the dates below. It does not include every past submission. Dates use Japan Standard Time.',
        vap='Technical proposals and enquiries sent on 14 and 15 December 2026. VSO identified 140 countries and territories in its main register of 188 enquiries. A separate set of 88 messages added 21 distinct destinations. The published account for 14 December covers only the first 117 enquiries.',
        vcp='On 26 October 2026, VSO sent technical materials to 26 countries by 25 emails and one official form with a receipt. Three notices published that day document those contacts.',
        rules='Each destination counts once per specification, even when VSO contacted several offices. Contacting an EU or regional body adds no member countries. We exclude destinations where all routes failed, were closed, experienced delays or reported partial delivery failures. VAP enquiries also cover fields outside finance.',
        privacy='VSO compiled this list from its own records. Recipient details and correspondence remain private. The map is an overview. The list and CSV provide the complete set for these dates.',
        vaplink='14 December enquiry record', rounds=['First 10 countries','Next 8 countries','Final 8 countries'], corrections='Corrections', top='Back to the list'),
    'zh': dict(
        contact_link='截至 12 月 26 日日本时间 20:08，VAP 咨询对象累计 {total} 家次',
        contact_heading='VAP 咨询机构的统计方法',
        contact_detail=('12 月 14 日至 17 日的 {early} 家机构，加上 24 日截至日本时间 20:35 的 {day} 家，当时累计为 {total} 家次。'
                        '24 日七批的机构数依次为 {groups} 家。当天的 242 封咨询邮件中，有 4 封改发至同一机构的其他地址，未重复计入。'),
        contact_scope=('同一批次内每家机构只计一次，不同批次之间可能重复。重发、后续联系和同一咨询的表单提交不另计。'
                       '地图涵盖 10 月的 VCP 提案和 12 月另行统计的 88 封邮件，机构数不含这两项。该数字不代表收件、认可或采纳数量。'),
        later='24 日全部七批咨询', later_dates='截至日本时间 20:35，24 日的记录涵盖 68 个国家和地区。新增的 21 个目的地均已在地图上，名单和 CSV 已补充相应日期。',
        latest_dates=('12 月 25 日为 {first} 个国家和地区补充了提案日期，26 日为 {second} 个。它们均已列入地图，覆盖范围不变。'
                      '这两天按没有退信或延迟记录的常规发送、或有自动收件确认的邮件标注日期。仅收到转介指引或一般性答复时间通知时不补日期。'),
        recent_totals=('截至 12 月 26 日日本时间 20:08，VAP 咨询累计涉及 {total} 家次。25 日和 26 日开始的各批咨询共发送 {emails} 封邮件，扣除向同一机构重发的 {retries} 封，增加 {added} 家次。'
                       '按发送对象统计，包含重发后仍未送达的 1 家机构。'),
        recent_labels=('公共采购', '执业资格注册', '环境监测', '博彩与彩票监管', '食品安全'),
        recent_link='{name}（{count} 家）', recent_days=('12 月 25 日开始', '12 月 26 日开始'),
        metrology_title='法定计量咨询（12 月 26 日日本时间 20:37）',
        metrology=('VSO 向 44 个国家的 97 个联络窗口发送了 99 封邮件，其中 2 封为重发。由于窗口包括机构下属部门，这一数字与上面的机构数分开统计。'
                   '剔除仅收到休假、离岗或邮箱停止受理通知的国家后，39 个国家符合日期记录条件。24 个已有 26 日的记录，其余 15 个补充了日期。'),
        updated='更新于 2027 年 1 月 1 日',
        waste_link='废弃物咨询记录',
        waste_title='废弃物追踪 · 共发送 {total} 封首次咨询邮件',
        waste_intro=('VSO 就如何核对 AI 对废弃物处理情况的摘要，询问了可供查阅的公开资料和具体字段。'
                     '12 月 27 日向日本发送 {first} 封，28 日上午向 {places} 个国家和地区发送 {second} 封，至此共 {morning} 封。'
                     '当天下午又向 14 个国家和地区发送 {third} 封。统计不含回复和表单咨询。'),
        waste_breakdown='12 月 28 日上午的 {second} 封咨询邮件',
        waste_followup='截至日本时间 14:05，上午联系的 50 个窗口中，1 个有工作人员回复，10 个只有自动通知，39 个两者均无。',
        waste_afternoon='12 月 28 日下午的 {third} 封咨询邮件',
        afternoon_topics=('如何核对同一批废弃物的记录', '许可证涵盖的业务及有效期', '公示数据的统计范围和测量方法'),
        afternoon_status='截至日本时间 14:10，6 个窗口发出自动通知。下午这批咨询尚未收到工作人员的回复或退信通知。',
        register_link='12 月 29 日的咨询',
        register_heading='12 月 29 日的表单提交记录与此前咨询的回复',
        register_labels=dict(scores='承包商评分和执照历史', forms='申请阶段和资格有效期',
                             responses='此前咨询收到的 9 份回复', therapy='康复治疗等专业资质', searches='名册查询结果',
                             projects='项目人员和企业资质', property='美国房地产执照', branch='分支机构地址和隶属关系',
                             signature='登记官的签名要求', farm='农产品证书', ip='实用新型注册日期'),
        register_batches=('12 月 29 日，VSO 通过官方表单向日本和美国的相关部门咨询。关于{scores}等问题，截至日本时间 01:00:55，'
                          '共确认 15 份表单提交成功，收到 2 封自动邮件。关于{forms}等问题，截至 01:24:30，'
                          '共确认 22 份表单提交成功，收到 8 封自动邮件。未能确认提交成功的 1 份表单未计入。两个批次在各自的统计截止时间前均未收到工作人员回复。'),
        register_responses=('{responses}单独统计。例如，美国得克萨斯州的执照管理部门说明，登记信息可显示经纪人的担保关系及其名下的团队名称，'
                            '但该部门不记录每名从业人员所属的团队。'),
        register_mail=('12 月 28 日，VSO 就{therapy}向 4 个国家和地区的 55 个窗口发送邮件，就{searches}向 8 个国家和地区的 66 个窗口发送邮件，'
                       '就{projects}向 11 个国家和地区的 75 个窗口发送邮件。关于工程师执照历史的两封回执相隔 8 秒，均归入同一次咨询。'),
        register_property=('关于{property}，VSO 向 12 个州的 12 个窗口发送了 11 封邮件，提交了 1 份表单。'
                           '另一批关于{branch}的咨询在日本和美国共确认 10 份表单提交成功。'),
        register_guidance=('同日，VSO 就{signature}询问是否需要数字证书。关于{farm}，同一窗口的工作人员回复了两封邮件。'
                           '该批次 VSO 共发送 35 封邮件，包括 33 封初次咨询和 2 封回复。芬兰专利注册局分别介绍了查询{ip}和公告的资料来源。'),
        followup_labels=dict(farm='农产品', replies='美国七个州的回复', relationships='登记关系',
                             dates='名册更新日期', drawings='引用图纸', plots='分批完工申报'),
        followup_heading='12 月 29 日补充（日本时间）',
        followup_existing=('截至 1:14，{farm}相关的 33 个窗口中有 2 个窗口的工作人员共回复 3 封邮件。VSO 首次发信 33 封、回信 3 封，合计 36 封。'
                           '截至 1:54，涉及{relationships}的 22 个窗口中有 1 个窗口的工作人员回复。{replies}对应已统计的 5 封邮件和 2 份表单，不另计咨询。'),
        followup_dates=('截至 1:51:05，VSO 已确认向日美 31 个窗口提交涉及{dates}的表单。10 封自动通知中有 1 封为暂定匹配。'
                        '当时有 1 个窗口的工作人员回复，到 2:12 增至 2 个窗口。'),
        followup_drawings='截至 2:11:25，{drawings}相关咨询已向日本 27 个、美国 2 个窗口提交，共 29 个窗口。11 封自动通知中有 8 封为暂定匹配。',
        followup_plots=('截至 2:32:11，{plots}这一批已确认向日本 11 个道县的 36 个窗口提交表单。17 封自动通知中有 14 封未引用咨询内容，'
                        'VSO 依据发件人、窗口及时间暂定匹配。'),
        later_label='31 个窗口中有 3 个',
        outgoing_label='VSO 发出的 16 封回复',
        followup_later='截至 3:05，{later}已由工作人员答复，自动通知仍为 10 封。另据 4:39 的统计，{outgoing}对应 12 项既有咨询，不计作新咨询。',
        registry_link_jan2='1 月 2 日补充',
        registry_heading_jan2='2027 年 1 月 2 日补充 · 电价、入账分配及许可证持有人',
        registry_intro_jan2='以下是 1 月 1 日（日本时间）的技术咨询记录。VSO 询问了公开指南的查找方法，以及核实具体事实所需的记录。',
        registry_notes_jan2=(
            ('用电日生效的电价表', '截至 14:14:57，31 个窗口中有 3 个自动确认收件，2 个发来不在岗或延迟回复通知，另有 26 个尚未确认送达。改发至同一机构其他地址的咨询只计一次。'),
            ('电价适用条件与实际设置', '截至 18:01，VSO 收到了 29 个窗口中 2 个窗口的工作人员回复，26 个尚未确认送达，1 个退信后尚未确认转交。两份回复均未对 VAP 作技术评价。'),
            ('一笔汇款如何分配至多份报告', '截至 14:43:39，57 个窗口中有 8 个发来自动回复，49 个尚未确认送达。VSO 没有实际汇款或提交财产报告。'),
            ('债务催收机构的许可证持有人', '这是 12 月 31 日咨询的后续记录。截至 06:00，22 个窗口中有 1 个回复称，无法通过公开记录确认管理人与企业的关系。'),
        ),
        registry_limits_jan2='部分窗口属于此前已联系的机构。本次咨询不计入提案所涉国家、地区或机构数量，地图和 CSV 统计保持不变。收件确认或回复均不代表支持、采纳或独立复现。',
        registry_more_jan2='查看支付交接及证据核对公告',
        tariff_title='1 月 2 日后续 · 哪一年度的电价申请仍待审批？',
        tariff_finding='工作人员更正了首次回复中所指的年度。已公布的 2026–27 年度电价表列出了该住宿设施类别，并注明用途限制。截至 1 月 2 日，仍待审批的是 2027–28 年度的申请。核实某家住宿设施实际采用的电价，还要对照用电日期和电表的费率设置记录。',
        tariff_totals='截至 2027 年 1 月 2 日 10:58（日本时间），29 个窗口中有 2 个窗口的工作人员共回复了 3 次，其中 1 次为更正。仍有 26 项咨询尚未确认送达，1 项尚未确认转交。这 3 次回复均未包含对 VAP 的技术评价。',
        tariff_source='查看更正经过和咨询统计（英文）',
        decision_more='如何核实作出决定时可用的证据',
        registry_link_jan1='1 月 1 日的咨询记录',
        registry_heading_jan1='2027 年 1 月 1 日 · 资质、名册与检查记录的咨询进展（日本时间）',
        registry_intro_jan1='个人和企业的资质都有效，也要另查记录才能确认该企业在指定日期是否将此人列入名册。以下列出 VSO 的咨询进展和练习要点。',
        registry_notes_jan1=(
            ('有害生物防治资质', '截至 1 月 1 日 8 时 52 分 48 秒，5 个国家的 40 个窗口中，8 个确认收件，另有 2 个发来休假或延迟通知。其余 30 个尚未确认送达，尚无工作人员回复。英国的一次表单补交与原邮件合计为一项咨询。'),
            ('保安公司许可', '截至 1 月 1 日 4 时 03 分，57 个窗口中有 7 个窗口的工作人员共发来 9 封邮件，含问候。即使同一家公司的人员分行列出，也不能据此认定每个人都持有个人许可。'),
            ('汇款机构的控制权', '截至 1 月 1 日 4 时 03 分，22 个窗口中有 4 个窗口的工作人员共回复 5 封，含转介。即使公司名称和许可证编号未变，控制权也可能已经转移。'),
            ('保险代理人', '截至 1 月 1 日 2 时 02 分，50 个窗口中有 14 个窗口的工作人员共发来 17 封邮件。若保险公司和险种分别列示，须核对相关期间将代理人、公司和险种联系起来的记录。'),
            ('药房地址', '截至 1 月 1 日 0 时 58 分，27 个窗口中有 7 个窗口的工作人员作了回复。要确认检查地点是新址还是旧址，应查阅检查记录中的地址或带日期的迁址记录。'),
            ('汽车经销商', '截至 1 月 1 日 0 时 03 分，48 个窗口中有 12 个窗口的工作人员共回复 14 封。制造商列出某家门店，并不能证明同一集团的另一家门店也经销该品牌。'),
            ('催收机构许可', '截至 12 月 31 日 8 时，22 个窗口中有 4 个共发来 5 封收件确认和 1 封拟转交通知。尚未确认专员是否收到或审阅了咨询。'),
            ('电梯检查', '截至 12 月 31 日 7 时 03 分，45 个窗口中有 4 个窗口的工作人员共回复 6 封。需分别核实承包商的准备工作、检查员是否实施检查及检查结果。'),
        ),
        registry_limits_jan1='部分窗口属于同一机构，部分回复涉及此前的咨询。地图和 CSV 中的国家、地区及机构数量保持不变。收件确认或回复均不代表对方已对 VAP 作出技术评估或采纳 VAP。',
        registry_more_jan1='查看有关 AI 编辑和资质核对的更新',
        registry_link31='12 月 31 日的咨询记录',
        registry_heading31='2026 年 12 月 31 日 · 登记记录解读与咨询进展（日本时间）',
        registry_notes31=(
            ('服务商名录', '截至 12 月 30 日 23:11，12 月 14 日至 17 日咨询的 1,026 家机构中，有 101 家的工作人员共回复 116 封邮件。名录提供联系方式，具体执行了哪些检查还要查阅相关记录。'),
            ('拉脱维亚商标', '12 月 30 日的记录涉及此前的一次咨询。发布机构更名后，应核对编号类型和原始注册日期，避免重复计算同一商标。'),
            ('药房登记', '截至 31 日 3:03，27 个窗口中有 6 个窗口的工作人员回复。核对编号的持有人是药剂师本人还是药房。'),
            ('汇款服务登记', '截至 31 日 4:03，22 个窗口中有 2 个窗口的工作人员共回复 3 封邮件，其中包括转交办理的通知。首次查阅日期无法确定首次公布日期。'),
            ('汽车经销商', '截至 31 日 6:01，48 个窗口中有 10 个窗口的工作人员共回复 11 封邮件。仅凭店名中的品牌无法确认特许经营关系。'),
            ('酒类销售许可', '截至 31 日 6:01，61 个窗口中有 9 个窗口的工作人员共回复 11 封邮件。根据反馈，VSO 撤回了同一场所可同时持有两张有效执照的假设，改为核实指定日期的持证人。'),
            ('保安公司执照', '截至 31 日 6:01，57 个窗口中有 3 个窗口的工作人员回复，另有 1 封邮件投递失败。应区分同一法人更名和向新法人发放执照。'),
            ('债务催收许可', '截至 31 日 6:35，22 个窗口中有 4 个发出自动回执，尚未收到工作人员回复。一封邮件即使收到两个受理编号，也只算一次咨询。'),
        ),
        registry_limits31='机构与各领域的咨询窗口分别统计。部分窗口属于同一机构，部分回复涉及以往的咨询，地图上的国家和地区数量及机构总数保持不变。回复并不表明已评估或采纳 VAP。',
        registry_more31='练习如何根据许可编号核对催收机构数量',
        registry_link30='12 月 30 日的咨询',
        registry_heading30='2026 年 12 月 30 日 · 窗口回复与登记记录解读（日本时间）',
        registry_notes30=(
            ('房贷业务网点登记', '截至 6:07，33 个窗口中有 7 个窗口的工作人员回复。练习中，同一条街上的两个网点需要根据房间号区分。'),
            ('电梯许可', '截至 10:06，45 个窗口中有 1 个介绍了如何申请查阅资料，14 个仅发出自动通知，其余 30 个尚未收到回复。仅凭改造许可，无法确认电梯是否获准运行。'),
            ('保险代理人登记', 'VSO 向 50 个窗口发出咨询。截至 10:27:25，共收到 20 封自动回复或例行通知，尚未收到针对具体问题的答复。应分别核实执照的有效期和报价时保险公司的委任关系。'),
            ('住宿登记续期', '截至 12:01，112 个窗口中有 18 个窗口的工作人员回复。练习中，续期从 5 月 10 日开始。5 月 9 日起连住两晚，第一晚需要查阅续期前的登记记录。'),
        ),
        registry_followup30=(
            ('公证记录问询', '截至 13 时 18 分 36 秒，向六国的 51 个窗口发出问询，收到 14 个窗口的 16 封自动通知，尚未收到针对具体问题的答复。'),
            ('旅行社和销售网点', '截至 13 时 22 分，上述 112 个窗口中有 20 个由工作人员回复，28 个仅有自动通知，1 个无法确定是否为自动通知，63 个未见回复或退信。VSO 共发送 133 封邮件，其中问询 112 封、回复 21 封。'),
        ),
        registry_limits30='各领域按咨询窗口分别统计，可能涉及同一机构的不同部门。地图及国家、地区和机构总数保持不变。案例由 VSO 虚构，窗口回复并不表明已评估或采纳 VAP。',
        registry_more30='核实记录的适用范围与有效期',
        registry_heading='2026 年 12 月 29 日 · 资质与许可咨询及回复（日本时间）',
        registry_notes=(
            ('牙科、验光及眼镜行业登记', '截至 4:49，48 个窗口中有 2 个窗口的工作人员回复，其中 1 个此前发过自动通知。VSO 首次发信 48 封、回信 2 封，共 50 封。'),
            ('许可期限', '截至 5:03:27，VSO 已确认向日本和美国的 44 个窗口提交表单。15 封自动通知中有 7 封为暂定匹配。另有 1 次提交后报错，未计入。'),
            ('房地产相关资质查询', '截至 9:22:34，发出的 54 封邮件中有 1 封投递失败。13 个窗口共发来 14 封自动回复。其余 53 封是否全部送达尚未确认。'),
            ('投资顾问的州级注册与通知备案', 'VSO 于 10:46 发送了 1 封咨询邮件，与此前的 31 份表单分开记录。'),
            ('住房贷款经办人的许可关联公司（sponsorship）', '截至 12:35:19，VSO 已向美国 28 个州和加拿大 5 个省的 33 个窗口发信。5 个窗口发来自动回复，尚未收到工作人员的答复。'),
        ),
        register_limits='各批次的咨询对象可能重叠，因此未将上述数字加入地图和机构统计。提交成功或获得资料指引并不代表 VAP 已通过技术评审或获采纳。',
        register_more='核查 AI 智能体的写入目标和授权范围',
        scope_heading='截至 12 月 28 日的分领域咨询记录',
        scope_labels=('废弃物转移联单', '放贷机构登记', '产品回收与制冷剂回收', '供排水与水资源', '农产品认证与标签', '食品安全', '知识产权'),
        scope_forms='12 月 27 日，VSO 通过官方表单向日本 19 个城市咨询{0}，其中 8 个城市的工作人员作了回复。关于{1}，VSO 向 3 个国家和地区的 21 个窗口提交表单，3 个窗口提供了资料来源，1 个告知了答复时间。',
        scope_emails='12 月 28 日首次发送的咨询邮件按领域分别统计。{2}涉及 17 个国家和地区，共 36 封。{3}涉及 12 个国家，共 37 封（其中 1 封遭拒收）。{4}涉及 17 个国家，共 33 封。',
        scope_updates='截至 12 月 28 日日本时间 19:04，计入重发和回复后，VSO 就{5}向 84 家机构发送了 89 封邮件，就{6}向 109 个窗口发送了 118 次（117 封邮件和 1 份表单）。',
        scope_patent_label='专利文献译文引用问题',
        scope_patent='VSO 就{link}的收件通知回复了 1 封邮件。截至 12 月 28 日日本时间 19:13，知识产权领域的发送次数增至 119 次（118 封邮件和 1 份表单），仍涉及原来的 109 个窗口。译文出处问题尚待答复。',
        scope_dental_label='牙科、验光和配镜登记册',
        scope_dental='同日，VSO 就如何解读{link}向 10 个国家和地区的 48 个窗口发送了 48 封首次咨询邮件。截至日本时间 19:14:36，4 个窗口自动确认收件，3 个窗口发来休假或缺席通知，另有 41 个窗口尚未确认送达。尚无工作人员回复。',
        scope_note='不同领域的咨询对象可能重叠，因此不合并统计。对方关于公开资料的说明不能证明 VAP 已获技术评估或采纳。',
        scope_more='查看咨询内容和回复能确认的事项',
        waste_topics=('许可或登记涵盖的业务、车辆和设施', '如何核对同一批废弃物的发运、接收、更正和处理记录', '公布的数量对应的统计期间和处理阶段'),
        waste_uk='英国（北爱尔兰）', waste_unit='{count} 封',
        waste_status=('截至 12 月 28 日日本时间 09:24，当天联系的 11 个窗口共发出 12 封自动通知，其中 2 个窗口提供了查询编号。'
                      '发送数包括一封发往旧邮箱的邮件，自动通知说明该邮箱已迁移，无人查收。上述数字不能证明邮件已送达或 VAP 已获正式受理或技术评估。'),
        waste_scope='咨询对象包括同一机构的不同部门，因此这批邮件与机构累计数分开统计。地图和 CSV 的记录截至 12 月 27 日。',
        waste_demo='对比接收量与回收利用量', waste_source='查阅公开咨询记录',
        dates27=('VSO 核对了截至 12 月 27 日日本时间 03:06 的发送记录。交通领域有 43 个国家和地区符合条件，知识产权领域有 97 个。其中 35 个重合，共为 105 个国家和地区标注了当日日期。'
                 '统计包括未收到退信或延迟通知的常规发送、自动收件确认和获得受理编号的官方表单。仅收到休假或重发通知的记录不计入，也不计入区域机构的成员国。'),
        offices27='以下按联络窗口统计，包括机构下属部门，与机构累计数分开计算。',
        transport='道路与铁路（12 月 27 日日本时间 02:34）',
        transport_note='涉及 45 个国家和地区的 74 个窗口，含重发共发送 78 次。',
        ip='知识产权（12 月 27 日日本时间 03:06）',
        ip_note='涉及 99 个国家和地区的 104 个窗口及 5 个区域机构，共 109 个窗口，含重发共发送 111 次。',
        additional_heading='12 月 27 日咨询的其他七个领域',
        additional_labels=('建筑许可与工程记录', '作业监督与职业资格登记', '教师注册与执照', '护理和助产人员注册', '托育机构监管', '住宿及旅游业登记', '废弃物接收与回收利用'),
        additional_count='{name}（{count} 个窗口）',
        additional_scope='同一机构的不同部门按联络窗口分别统计。地图和 CSV 中的国家和地区数量保持不变。窗口数不能证明对方已收到咨询或采纳提案。',
        additional_source='七个领域的咨询记录', additional_more='咨询内容与回复情况',
        delay='截至 12 月 27 日日本时间 02:00，法定计量领域尚未确认送达的 89 个窗口中，1 个有延迟通知。',
        additions='12 月 16 日和 17 日的记录新增 25 个国家和地区，24 日的记录新增 11 个国家，27 日又新增土耳其和以色列。',
        reconciliation='与原名单相比，12 月 16 日的记录新增 21 个国家和地区，17 日又新增 4 个。截至 12 月 24 日 10:13（日本时间），当日的 66 封邮件涉及 47 个不同的国家和地区，其中 36 个已出现在截至 17 日的记录中。VSO 根据发件记录核对了名单。',
        report_early='12 月 14 日至 17 日的咨询', report_latest='24 日第 1 至 4 批咨询',
        enquiry_update='截至 12 月 17 日 07:02（日本时间），VSO 自 14 日起已向 534 家机构发出技术咨询。',
        enquiry_followup='截至 12 月 17 日 13:37（日本时间），VSO 已向 1,026 家机构发送共 1,079 封邮件，含重发及后续联络。29 家机构的工作人员回复了 34 封，另有 143 项咨询的自动通知。没有回信报告对 VAP 进行了技术验证。当时地图和 CSV 中的 VAP 数据仅涵盖 14 日和 15 日。',
        enquiry_source='咨询统计表', followup_label='12 月 18 日进展',
        enquiry_label='12 月 17 日技术咨询进展',
        enquiry_latest='截至 12 月 18 日 08:50（日本时间），VSO 向同一批 1,026 家机构共发送 1,104 封邮件，收到 56 家机构工作人员的 63 封回复。另有 148 项咨询收到自动通知或例行行政通知，单独统计。没有机构报告已对 VAP 进行技术验证。',
        latest_label='12 月 18 日的统计结果与口径',
        enquiry_dec19='截至 12 月 19 日 10:47（日本时间），VSO 向同一批 1,026 家机构发送了 1,127 封邮件，收到 79 家机构工作人员的 88 封回复。没有机构报告已对 VAP 进行技术验证。当时地图和 CSV 的统计周期未变。', dec19_label='12 月 19 日统计明细',
        dec21_time='12 月 21 日 9 时（北京时间）', dec21_totals='VSO 就 VAP 向 1,026 家机构发送了 1,128 封邮件，收到 80 家机构工作人员的 89 封回复。953 项咨询仍在等待首次回复或进一步回复。', dec21_more='查看明细和另一组统计',
        dec22_time='12 月 22 日 17 时 07 分（北京时间）', dec22_totals='VSO 就 VAP 向 1,026 家机构发送了 1,140 封邮件，收到 91 家机构工作人员的 102 封回复。其中，917 项咨询仍在等待首次回复，27 项在等待后续回复。没有机构报告已对 VAP 进行技术验证。', dec22_more='查看咨询统计口径和明细',
        dec23_time='2026 年 12 月 23 日 12:00（北京时间）', dec23_totals='VSO 就 VAP 向 1,026 家机构发送 1,148 封邮件，98 家机构的工作人员共回复 110 封。910 项咨询等待首次回复，27 项等待进一步回复。尚无机构报告已对 VAP 进行技术验证。', dec23_more='统计范围',
        dec24_time='2026 年 12 月 23 日 16:02（北京时间）', dec24_totals='VSO 就 VAP 向 1,026 家机构发送 1,149 封邮件，98 家机构的工作人员共回复 110 封。938 项待回复的咨询中，910 项等待首次回复，28 项等待进一步回复。尚无机构报告已对 VAP 进行技术验证。',
        dec21_date='12 月 21 日补充', dec21_note='同一批 5 项咨询累计收到 9 封延迟通知，其中两封涉及同一次重发。该次投递结果仍未确定。延迟通知不计入工作人员回复。', dec21_label='未计入统计的往来',
        title='VAP 与 VCP 提案涉及的国家和地区一览 | VSO — VeritasChain',
        heading='提案涉及的国家和地区', section='标准化', language='语言', skip='跳至列表',
        description='查询 VeritasChain Standards Organization（VSO）在 2026 年 10 月 26 日、12 月 14 日至 17 日和 24 日至 27 日的 VAP 与 VCP 提案所涉及的国家和地区，可按地区或规范筛选。',
        asof='发布于 2026 年 12 月 16 日', intro='以下是 VSO 在 2026 年 10 月和 12 月的提案所涉及的国家和地区。',
        stats=['国家和地区（去重）', 'VAP · 12 月 14–17 日及 24–27 日', 'VCP · 10 月 26 日'],
        map='VAP 与 VCP 提案涉及的国家和地区分布图。较小的岛屿和地区请参阅下方列表。', legend=['仅 VAP','仅 VCP','两者均有'],
        list='查找国家和地区', download='下载 CSV', info='统计方法与来源', search='国家、地区名称或两字母代码',
        region='按地区筛选', anywhere='全部地区', project='按规范筛选', all='全部', both='两者均有',
        regions=['亚洲','欧洲','非洲','北美洲、中美洲和加勒比地区','南美洲','大洋洲'],
        count='显示 {count} 项', clear='清除筛选', empty='未找到相符的国家或地区，请更改名称或筛选条件。',
        note='两份记录中共有 {overlap} 个国家和地区重合，合计时各计一次。',
        method='本页仅统计以下日期的发送记录。日期均为日本标准时间，未涵盖此前的全部提交。',
        vap='2026 年 12 月 14 日至 15 日发送的技术提案和咨询。主台账的 188 项咨询涉及 140 个计入统计的国家和地区。另有 88 封邮件，去重后新增 21 个国家和地区。12 月 14 日的公开记录仅涵盖首日的 117 项咨询。',
        vcp='2026 年 10 月 26 日，VSO 通过 25 封邮件及一份已确认收悉的官方表单，向 26 个国家发送了技术资料。当天发布的三则公告记录了这些联系。',
        rules='多次向同一国家或地区发送资料时，每项规范只计一次。向欧盟或区域机构发送资料时，不计入其成员国。如果所有渠道都出现投递失败、渠道关闭、延迟或部分投递失败，则该目的地不计入统计。VAP 技术咨询也涉及金融以外的领域。',
        privacy='VSO 根据自身的发送记录编制本页。具体收件人和通信内容不公开。地图仅展示大致分布，完整范围请参阅列表和 CSV。',
        vaplink='12 月 14 日咨询记录', rounds=['第一批 10 国','第二批 8 国','第三批 8 国'], corrections='更正记录', top='返回列表顶部')
}


def suffix(lang):
    return '' if lang == 'en' else lang + '/'


def page(lang, rows, groups):
    t = TEXT[lang]
    langtag = LOCALES[lang][1]
    url = SITE + BASE + suffix(lang)
    sec = '/standardization/' + suffix(lang)
    title, description = escape(t['title']), escape(t['description'])
    schema = json.dumps({
        '@context': 'https://schema.org', '@type': 'CollectionPage',
        'name': t['title'], 'description': t['description'], 'url': url,
        'inLanguage': langtag, 'datePublished': PUBLISHED, 'dateModified': UPDATED,
        'publisher': {'@type': 'Organization', 'name': 'VeritasChain Standards Organization (VSO)', 'url': SITE + '/'},
        'isPartOf': {'@type': 'WebSite', 'url': SITE + '/'},
    }, ensure_ascii=False)
    alternates, nav = [], []
    for key, (name, tag, _) in LOCALES.items():
        path = BASE + suffix(key)
        current = ' aria-current="page"' if key == lang else ''
        alternates.append(f'<link rel="alternate" hreflang="{tag}" href="{SITE + path}">')
        nav.append(f'<a href="{path}" lang="{tag}" hreflang="{tag}"{current}>{name}</a>')
    alternates.append(f'<link rel="alternate" hreflang="x-default" href="{SITE + BASE}">')
    sizes = [len(rows), sum(bool(r['vap_dates_jst']) for r in rows), sum(bool(r['vcp_dates_jst']) for r in rows)]
    overlap = sum(v == 'both' for v in groups.values())
    stats = ''.join(f'<div><dt>{label}</dt><dd>{n}</dd></div>' for n, label in zip(sizes, t['stats']))
    legend = ''.join(f'<span class="{kind}">{v}</span>' for kind, v in zip(('vap', 'vcp', 'both'), t['legend']) if kind in groups.values())
    choices = [('all', t['all']), ('vap', 'VAP'), ('vcp', 'VCP'), ('both', t['both'])]
    buttons = ''.join(f'<button type="button" data-filter="{k}" aria-pressed="{str(k == "all").lower()}">{v}</button>'
                      for k, v in choices)
    parts, options = [], []
    for region, heading in zip(REGIONS, t['regions']):
        items = []
        for row in sorted((r for r in rows if r['region'] == region), key=lambda r: r[lang]):
            code = row['code']
            keys = escape(' '.join(row[l] for l in LOCALES))
            marks = []
            for spec in ('vap', 'vcp'):
                dates = row[spec + '_dates_jst']
                if dates:
                    label = dates.replace('|', ' · ') + ' JST'
                    marks.append(f'<span class="mark {spec}" title="{label}">{spec.upper()}<span class="sr"> {label}</span></span>')
            items.append(f'<li data-code="{code}" data-record="{groups[code]}" data-names="{keys}">'
                         f'<span class="code">{code}</span><span class="name">{escape(row[lang])}</span>'
                         f'<span class="tags">{"".join(marks)}</span></li>')
        options.append(f'<option value="{region}">{heading}</option>')
        parts.append(f'<section class="region" data-area="{region}" aria-labelledby="{region}">'
                     f'<h3 id="{region}">{heading} <span>{len(items)}</span></h3>\n<ul>\n' +
                     '\n'.join(items) + '\n</ul></section>')
    announcements = '/vso/announcements/' + suffix(lang) + '#regulatory-outreach'
    refs = ' · '.join(f'<a href="{announcements}{n}-2026-10-26">{label}</a>'
                      for n, label in zip(('', '-additional', '-round3'), t['rounds']))
    anchor = '#日本語' if lang == 'ja' else ''
    vap_note = VAP_RECORD + anchor
    total = f'{INSTITUTION_CONTACTS:,}'
    separator = ', ' if lang == 'en' else '、'
    breakdown = t['contact_detail'].format(
        early=f'{EARLY_CONTACTS:,}', day=sum(DECEMBER_24_GROUPS), total=f'{THROUGH_24:,}',
        groups=separator.join(map(str, DECEMBER_24_GROUPS)))
    date_counts = [sum(day in row['vap_dates_jst'].split('|') for row in rows)
                   for day in ('2026-12-25', '2026-12-26')]
    new_dates = t['latest_dates'].format(first=date_counts[0], second=date_counts[1])
    recent = t['recent_totals'].format(total=total, emails=RECENT_EMAILS, added=RECENT_CONTACTS,
                                       retries=RECENT_EMAILS - RECENT_CONTACTS)
    group_links = []
    for label, (record, count, _) in zip(t['recent_labels'], RECENT_GROUPS, strict=True):
        link_text = t['recent_link'].format(name=label, count=count)
        group_links.append(f'<a href="{RECENT_DISCLOSURES}{record}{anchor}">{link_text} ↗</a>')
    split_at = len(DECEMBER_25_GROUPS)
    office_counts = [t['additional_count'].format(name=label, count=count)
                     for label, count in zip(t['additional_labels'], ADDITIONAL_OFFICES, strict=True)]
    scope_links = [f'<a href="{DECEMBER_28_RECORDS}{record}{anchor or "#enquiry-results"}">{escape(label)}</a>'
                   for record, label in zip(SCOPE_RECORDS, t['scope_labels'], strict=True)]
    patent_anchor = '#翻訳文の引用に関する照会の続報' if lang == 'ja' else '#follow-up-on-the-translated-passage'
    patent_url = LATER_RECORDS + '2026-12-27-vap-ip-records.md' + patent_anchor
    dental_url = LATER_RECORDS + '2026-12-28-vap-dental-optical-registers.md' + (anchor or '#enquiry-results')
    patent_link = f'<a href="{patent_url}">{t["scope_patent_label"]}</a>'
    dental_link = f'<a href="{dental_url}">{t["scope_dental_label"]}</a>'
    followup_links = {}
    for key, report in FOLLOWUP_RECORDS.items():
        source = f'{FOLLOWUP_DISCLOSURES}{report}.md' + ('#日本語' if lang == 'ja' else '')
        followup_links[key] = f'<a href="{source}">{escape(t["followup_labels"][key])}</a>'
    dates_update = UPDATED_DATES + ('#日本語' if lang == 'ja' else '')
    followup_links['later'] = f'<a href="{dates_update}">{escape(t["later_label"])}</a>'
    followup_links['outgoing'] = f'<a href="https://github.com/veritaschain/vap-spec/pull/258">{escape(t["outgoing_label"])}</a>'
    def registry_list(base, records, notes):
        items = []
        for (report, en_id, ja_id), (label, note) in zip(records, notes, strict=True):
            fragment = ja_id if lang == 'ja' else en_id
            source = f'{base}{report}.md#{fragment}'
            items.append(f'<li><a href="{source}">{escape(label)}</a> · {escape(note)}</li>')
        return ''.join(items)

    register_links = {}
    for key, (report, en_id, ja_id) in REGISTER_RECORDS.items():
        fragment = ja_id if lang == 'ja' else en_id
        source = f'{REGISTER_DISCLOSURES}2026-12-{report}.md#{fragment}'
        register_links[key] = f'<a href="{source}">{escape(t["register_labels"][key])}</a>'
    waste_count = sum(WASTE_28.values())
    waste_first = ADDITIONAL_OFFICES[-1]
    waste_morning = waste_first + waste_count
    waste_afternoon = sum(WASTE_AFTERNOON_TOPICS)
    countries = {row['code']: row[lang] for row in rows}
    countries['GB'] = t['waste_uk']
    waste_places = ' · '.join(f"{escape(countries[code])}\u00a0{count}" for code, count in WASTE_28.items())

    def topic_items(counts, labels):
        return ''.join(
            f"<li><strong>{t['waste_unit'].format(count=n)}</strong>{label}</li>"
            for n, label in zip(counts, labels, strict=True)
        )

    newlines = '\n'
    return f'''<!doctype html>
<!-- Generated by scripts/build_submissions.py from countries.csv -->
<html lang="{langtag}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="{LOCALES[lang][2]}">
<meta property="og:site_name" content="VeritasChain Standards Organization (VSO)">
<meta property="og:image" content="{SITE}/assets/OGP.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{description}">
<meta name="twitter:image" content="{SITE}/assets/OGP.png">
<link rel="canonical" href="{url}">
{newlines.join(alternates)}
<link rel="icon" href="/favicon.ico">
<link rel="stylesheet" href="{BASE}directory.css?v=20261224">
{HEADER_ASSETS}
<style>
#waste-20261228 {{ scroll-margin-top: 1rem; margin-bottom: 2.5rem; line-height: 1.65 }}
#waste-20261228 :is(h2, p, ul) {{ margin-bottom: .8rem }}
#waste-20261228 h3 {{ font-size: 1.04rem; margin-block: 1.4rem .65rem }}
#waste-20261228 ul {{ list-style: none; padding: 0; display: grid; gap: .9rem 1.6rem; grid-template-columns: repeat(3, minmax(0, 1fr)) }}
#waste-20261228 li {{ padding-top: .55rem; border-top: 2px solid var(--teal) }}
#waste-20261228 strong {{ display: block; font-size: 1.55rem; line-height: 1.4; color: var(--teal) }}
#waste-20261228 .note {{ color: var(--muted); font-size: .92rem }}
#waste-20261228 .tools {{ gap: .6rem 1.4rem }}
@media (max-width: 740px) {{
  #waste-20261228 ul {{ grid-template-columns: 1fr; gap: .55rem }}
  #waste-20261228 li {{ display: flex; gap: .85rem; align-items: baseline; border-top: 1px solid var(--line) }}
  #waste-20261228 strong {{ flex: 0 0 auto; font-size: 1.15rem }}
}}
</style>
<script type="application/ld+json">{schema}</script>
<script defer src="{BASE}directory.js"></script>
<script defer src="/assets/js/analytics.js?v=20261103"></script>
</head>
<body>
<a class="skip" href="#directory">{t['skip']}</a>
{editorial_header(lang)}
<header class="vso-context-bar"><a href="{sec}">← {t['section']}</a><nav aria-label="{t['language']}">{"".join(nav)}</nav></header>
<main>
<div class="mast">
    <div class="intro">
        <p class="kicker">VSO <span>/</span> VAP + VCP <span>/</span> 2026</p>
        <h1>{t['heading']}</h1>
        <p class="lead">{t['intro']}</p>
        <dl>{stats}</dl>
        <a class="institution-link" href="#institutions">{t['contact_link'].format(total=total)} <span aria-hidden="true">↓</span></a>
        <p class="summary">{t['note'].format(overlap=overlap)} {t['additions']}</p>
    </div>
    <figure><img src="{BASE}world.svg?v={DIRECTORY_DATE}" width="720" height="360" alt="{t['map']}">
        <figcaption>{legend}</figcaption>
    </figure>
</div>
<section id="directory" aria-labelledby="list-heading">
    <div class="list-head"><h2 id="list-heading">{t['list']}</h2>
        <div class="tools"><a href="#registry-limits-20270102">{t['registry_link_jan2']}</a><a href="#registry-limits-20270101">{t['registry_link_jan1']}</a><a href="#registry-limits-20261231">{t['registry_link31']}</a><a href="#registry-limits-20261230">{t['registry_link30']}</a><a href="#scope-20261229">{t['register_link']}</a><a href="#waste-20261228">{t['waste_link']}</a><a href="#method">{t['info']}</a>
        <a class="download" href="{BASE}countries.csv" download="VSO-submissions-{DIRECTORY_DATE}.csv"><svg width="16" height="16" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M10 2v10m-4-4 4 4 4-4M3 13v4h14v-4"/></svg>{t['download']}</a></div>
    </div>
    <div id="controls" hidden>
        <label class="search"><svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="8" cy="8" r="5.6"/><path d="m12.1 12.1 5.4 5.4"/></svg>
        <input id="query" type="search" autocomplete="off" aria-label="{t['search']}" placeholder="{t['search']}"></label>
        <select id="area" aria-label="{t['region']}"><option value="">{t['anywhere']}</option>{"".join(options)}</select>
        <div class="specs" role="group" aria-label="{t['project']}">{buttons}</div>
    </div>
    <div class="results"><span role="status" aria-live="polite" id="count" data-format="{t['count']}">{t['count'].format(count=len(rows))}</span>
        <button type="button" id="reset" hidden>{t['clear']}</button>
    </div>
    <p id="empty" hidden>{t['empty']}</p>
    {newlines.join(parts)}
</section>
<section id="waste-20261228" aria-labelledby="waste-title">
    <p class="kicker">VAP <span>/</span> 2026.12.27–28</p>
    <h2 id="waste-title">{t['waste_title'].format(total=waste_morning + waste_afternoon)}</h2>
    <p>{t['waste_intro'].format(first=waste_first, places=len(WASTE_28), second=waste_count, morning=waste_morning, third=waste_afternoon)}</p>
    <h3>{t['waste_breakdown'].format(second=waste_count)}</h3>
    <ul>{topic_items(WASTE_TOPICS, t['waste_topics'])}</ul>
    <p class="note">{waste_places}</p>
    <p>{t['waste_status']}</p>
    <p>{t['waste_followup']}</p>
    <h3>{t['waste_afternoon'].format(third=waste_afternoon)}</h3>
    <ul>{topic_items(WASTE_AFTERNOON_TOPICS, t['afternoon_topics'])}</ul>
    <p>{t['afternoon_status']}</p>
    <p class="note">{t['waste_scope']}</p>
    <div class="tools">
        <a href="/{suffix(lang)}#waste-review">{t['waste_demo']} →</a>
        <a href="{WASTE_REPORT}{anchor or '#enquiry-results'}">{t['waste_source']} ↗</a>
    </div>
</section>
<section id="method" aria-labelledby="method-title">
    <time datetime="{PUBLISHED}">{t['asof']}</time> · <time datetime="{UPDATED}">{t['updated']}</time>
    <h2 id="method-title">{t['info']}</h2>
    <p>{t['method']}</p>
    <p id="coverage-20261224">{t['reconciliation']} {t['later_dates']}</p>
    <p id="coverage-20261226">{new_dates}</p>
    <p id="coverage-20261227">{t['dates27']}</p>
    <h3 id="institutions">{t['contact_heading']}</h3>
    <p>{recent}</p>
    <p><strong>{t['recent_days'][0]}</strong> · {" · ".join(group_links[:split_at])}<br>
    <strong>{t['recent_days'][1]}</strong> · {" · ".join(group_links[split_at:])}</p>
    <p>{breakdown}</p>
    <p>{t['contact_scope']}</p>
    <a href="{DECEMBER_REPORT}{anchor}">{t['report_early']} ↗</a> · <a href="{DECEMBER_24_REPORT}{anchor}">{t['report_latest']} ↗</a> · <a href="{SEVEN_GROUPS}{anchor}">{t['later']} ↗</a>
    <p id="metrology-20261226"><a href="{METROLOGY_RECORD}{anchor}">{t['metrology_title']} ↗</a> · {t['metrology']}</p>
    <p><a href="{METROLOGY_UPDATE}{anchor or '#delivery-update'}">{t['delay']} ↗</a></p>
    <p id="offices-20261227">{t['offices27']}</p>
    <p><a href="{TRANSPORT}{anchor or '#enquiry-results'}">{t['transport']} ↗</a> · {t['transport_note']}</p>
    <p><a href="{IP_RECORDS}{anchor or '#enquiry-results'}">{t['ip']} ↗</a> · {t['ip_note']}</p>
    <h3 id="additional-offices-20261227">{t['additional_heading']}</h3>
    <p>{" · ".join(office_counts[:3])}<br>{" · ".join(office_counts[3:])}</p>
    <p>{t['additional_scope']}</p>
    <p><a href="{OFFICE_INDEX}">{t['additional_source']} ↗</a> · <a href="/vso/announcements/2026-12-27-records-and-corrections/{suffix(lang)}#enquiries">{t['additional_more']} →</a></p>
    <h3 id="scope-20261228">{t['scope_heading']}</h3>
    <p>{t['scope_forms'].format(*scope_links)}</p>
    <p>{t['scope_emails'].format(*scope_links)}</p>
    <p>{t['scope_updates'].format(*scope_links)}</p>
    <p>{t['scope_patent'].format(link=patent_link)}</p>
    <p>{t['scope_dental'].format(link=dental_link)}</p>
    <p>{t['scope_note']}</p>
    <p><a href="/vso/announcements/2026-12-28-evidence-scope/{suffix(lang)}#enquiries">{t['scope_more']} →</a></p>
    <h3 id="scope-20261229">{t['register_heading']}</h3>
    <p>{t['register_batches'].format(**register_links)}</p>
    <p>{t['register_responses'].format(**register_links)}</p>
    <p>{t['register_mail'].format(**register_links)}</p>
    <p>{t['register_property'].format(**register_links)}</p>
    <p>{t['register_guidance'].format(**register_links)}</p>
    <p id="followup-20261229"><strong>{t['followup_heading']}</strong></p>
    <p>{t['followup_existing'].format(**followup_links)}</p>
    <ul>
        <li>{t['followup_dates'].format(**followup_links)}</li>
        <li>{t['followup_drawings'].format(**followup_links)}</li>
        <li>{t['followup_plots'].format(**followup_links)}</li>
    </ul>
    <p>{t['followup_later'].format(**followup_links)}</p>
    <h3 id="registry-limits-20261229">{t['registry_heading']}</h3>
    <ul>{registry_list(REGISTRY_UPDATE, REGISTRY_SERIES, t['registry_notes'])}</ul>
    <p>{t['register_limits']}</p>
    <p><a href="/vso/announcements/2026-12-29-agent-authority/{suffix(lang)}">{t['register_more']} →</a></p>
    <h3 id="registry-limits-20261230">{t['registry_heading30']}</h3>
    <ul>{registry_list(REGISTRY_30, REGISTRY_SERIES_30, t['registry_notes30'])}{registry_list(REGISTRY_FOLLOWUP_30, REGISTRY_FOLLOWUP_SERIES_30, t['registry_followup30'])}</ul>
    <p>{t['registry_limits30']}</p>
    <p><a href="/vso/announcements/2026-12-30-commit-window/{suffix(lang)}#registry">{t['registry_more30']} →</a></p>
    <h3 id="registry-limits-20261231">{t['registry_heading31']}</h3>
    <ul>{registry_list(REGISTRY_31, REGISTRY_SERIES_31, t['registry_notes31'])}</ul>
    <p>{t['registry_limits31']}</p>
    <p><a href="/vso/announcements/2026-12-31-editor-handoff/{suffix(lang)}#registry">{t['registry_more31']} →</a></p>
    <h3 id="registry-limits-20270101">{t['registry_heading_jan1']}</h3>
    <p>{t['registry_intro_jan1']}</p>
    <ul>{registry_list(REGISTRY_JAN_1, REGISTRY_SERIES_JAN_1, t['registry_notes_jan1'])}</ul>
    <p>{t['registry_limits_jan1']}</p>
    <p><a href="/vso/announcements/2027-01-01-refusal-evidence/{suffix(lang)}">{t['registry_more_jan1']} →</a></p>
    <h3 id="registry-limits-20270102">{t['registry_heading_jan2']}</h3>
    <p>{t['registry_intro_jan2']}</p>
    <ul>{registry_list(REGISTRY_JAN_2, REGISTRY_SERIES_JAN_2, t['registry_notes_jan2'])}</ul>
    <p>{t['registry_limits_jan2']}</p>
    <p><a href="/vso/announcements/2027-01-02-payment-handoffs/{suffix(lang)}">{t['registry_more_jan2']} →</a></p>
    <h3 id="tariff-correction-20270102">{t['tariff_title']}</h3>
    <p>{t['tariff_finding']}</p>
    <p>{t['tariff_totals']}</p>
    <p><a href="{TARIFF_CORRECTION}#{'提案された料金区分は承認されたか' if lang == 'ja' else 'has-the-proposed-category-been-approved'}">{t['tariff_source']} ↗</a> · <a href="/vso/announcements/2027-01-02-decision-evidence/{suffix(lang)}">{t['decision_more']} →</a></p>
    <div class="sources">
        <div><h3>VAP</h3><p>{t['vap']}</p><a href="{vap_note}">{t['vaplink']} ↗</a><p id="enquiry-update-20261217">{t['enquiry_update']} <a href="/vso/announcements/2026-12-16-vcp-reproduction-kit/{suffix(lang)}#enquiries-20261217">{t['enquiry_label']} →</a></p>
        <p id="enquiry-update-20261218">{t['enquiry_followup']} <a href="{ENQUIRY_RECORD}">{t['enquiry_source']} ↗</a> · <a href="/vso/announcements/2026-12-18-publication-retry/{suffix(lang)}">{t['followup_label']} →</a></p>
        <p id="enquiry-count-20261218">{t['enquiry_latest']} <a href="/vso/announcements/2026-12-18-publication-retry/{suffix(lang)}#enquiries">{t['latest_label']} →</a></p>
        <p id="enquiry-count-20261219">{t['enquiry_dec19']} <a href="/vso/announcements/2026-12-20-policy-history/{suffix(lang)}#enquiries">{t['dec19_label']} →</a></p>
        <p id="enquiry-update-20261221"><strong>{t['dec21_date']}</strong> · {t['dec21_note']} <a href="/vso/announcements/2026-12-21-decision-records/{suffix(lang)}#enquiries">{t['dec21_label']} →</a></p>
        <p id="enquiries-20261221"><strong>{t['dec21_time']}</strong> · {t['dec21_totals']} <a href="/vso/announcements/2026-12-21-vap-public-review/{suffix(lang)}#enquiries">{t['dec21_more']} →</a></p>
        <p id="enquiries-20261222"><strong>{t['dec22_time']}</strong> · {t['dec22_totals']} <a href="/vso/announcements/2026-12-22-evidence-review/{suffix(lang)}#enquiries">{t['dec22_more']} →</a></p>
        <p id="enquiries-20261223"><strong><time datetime="2026-12-23T13:00:00+09:00">{t['dec23_time']}</time></strong> · {t['dec23_totals']} <a href="/vso/announcements/2026-12-23-monitoring-gaps/{suffix(lang)}#counts">{t['dec23_more']} →</a></p>
        <p id="enquiries-20261224"><strong><time datetime="2026-12-23T17:02:00+09:00">{t['dec24_time']}</time></strong> · {t['dec24_totals']} <a href="/vso/announcements/2026-12-23-monitoring-gaps/{suffix(lang)}#update-20261224">{t['dec23_more']} →</a></p></div>
        <div><h3>VCP</h3><p>{t['vcp']}</p>{refs}</div>
    </div>
    <p>{t['rules']}</p><p>{t['privacy']}</p>
    <a href="/vap/{suffix(lang)}">Verifiable AI Provenance Framework (VAP)</a> · <a href="/what-is-vcp/{suffix(lang)}">VeritasChain Protocol (VCP)</a> · <a href="/vso/corrections/{suffix(lang)}">{t['corrections']}</a>
</section>
</main>
<footer><a href="/vso/{suffix(lang)}">VeritasChain Standards Organization (VSO)</a><a href="#directory">{t['top']} ↑</a></footer>
</body>
</html>
'''


def main():
    with (DIRECTORY / 'countries.csv').open(encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f))
    groups = {}
    for row in rows:
        code = row['code']
        if not re.fullmatch('[A-Z]{2}', code) or code in groups or row['region'] not in REGIONS:
            raise ValueError(code)
        for lang in LOCALES:
            if not row[lang].strip():
                raise ValueError((code, lang))
        vap, vcp = row['vap_dates_jst'], row['vcp_dates_jst']
        if not (vap or vcp):
            raise ValueError(f'No record for {code}')
        for dates in (vap, vcp):
            for day in dates.split('|') if dates else []:
                date.fromisoformat(day)
        groups[code] = 'both' if vap and vcp else 'vap' if vap else 'vcp'
    (DIRECTORY / 'world.svg').write_text(dot_map(groups), encoding='utf-8')
    for lang in LOCALES:
        target = DIRECTORY / suffix(lang) / 'index.html'
        target.parent.mkdir(exist_ok=True)
        target.write_text(apply_csp(page(lang, rows, groups), target), encoding='utf-8')


if __name__ == '__main__':
    main()
