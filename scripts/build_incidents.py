#!/usr/bin/env python3
"""Build the incident verification records, the incident library and the "What VAP does not do" page.

Sources (edit these, then run `python3 scripts/build_incidents.py`):
    incidents/incidents.json  -- the only source for /incidents/, /incidents/ja/ and one page per record and
                                 language under /incidents/records/ (published, CC BY 4.0)
    incidents/vap-map.json    -- VSO's area and evidence-question classification of every record in
                                 incidents.json, for /incidents/library/ and /incidents/library/ja/
    incidents/authorization/studies.json -- VSO's five bilingual T5 reading exercises
    vap/limits/limits.json    -- the only source for /vap/limits/ and /vap/limits/ja/

Each record states what VSO verified on the date shown. Correct a record by
editing it and adding a dated entry to its "corrections" list. A record added to
incidents.json must also be given an entry in vap-map.json; the build fails until
it has one.

The list pages carry the title and summary of each record; its checked claims,
sources and corrections are on the record's own page. Googlebot indexes only the
first 2 MB of an HTML file, which the single long page had outgrown. The build
also keeps the sitemap entries of the record pages in step with incidents.json.
"""
import argparse
import html
import json
import re
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from editorial_header import HEADER_ASSETS, editorial_header
from seo import NS, XHTML
from site_security import apply_csp
from incident_evidence import binding_html, followups_html, source_id, validate_evidence_metadata

ROOT = Path(__file__).resolve().parents[1]
SITE = 'https://veritaschain.org'
INCIDENTS = ROOT / 'incidents' / 'incidents.json'
STUDIES = ROOT / 'incidents' / 'authorization' / 'studies.json'
LEDGER_13 = ROOT / 'incidents' / 'ledger' / 'v1.3' / 'ledger.json'
RELEASE_13 = 'https://github.com/veritaschain/vcp-site/releases/tag/vso-incident-ledger-v1.3'
REGISTERED_13 = 'registered (ledger v1.3)'
VAP_MAP = ROOT / 'incidents' / 'vap-map.json'
LIMITS = ROOT / 'vap' / 'limits' / 'limits.json'
RECORDS = '/incidents/records/'

# AI developers whose models VSO uses in its own verification work. Records in
# which one of them is a party or the subject carry a note saying so.
VSO_USES_MODELS_FROM = {'Anthropic'}

LOCALES = {'en': 'en_US', 'ja': 'ja_JP'}
VERDICTS = ('CONFIRMED', 'UNCONFIRMED', 'CONTRADICTED', 'UNVERIFIABLE')
PUBLICATION_VERDICTS = ('VERIFIED', 'PARTIALLY VERIFIED', 'PUBLISH WITH CAVEATS', 'PUBLISH WITH HEAVY CAVEATS',
                        'PUBLISH WITH CORRECTIONS', 'PUBLISH AS NEW', 'PROCEDURAL FACTS ONLY')

STYLE = ('*{box-sizing:border-box}html{color-scheme:light}body{margin:0;background:#ffffff;color:#303033;'
         'font-family:system-ui,-apple-system,sans-serif;line-height:1.85}a{color:#005db3;overflow-wrap:anywhere}'
         'a:hover{color:#003e76}header,main,footer{max-width:960px;margin:auto;padding:28px 24px}header{display:flex;'
         'flex-wrap:wrap;justify-content:space-between;gap:18px;border-bottom:1px solid #d8d8de}nav{display:flex;'
         'gap:18px;flex-wrap:wrap}main{padding-top:48px;padding-bottom:56px}h1,h2,h3{color:#1d1d1f;line-height:1.45}'
         'h1{font-size:clamp(2.1rem,5vw,3.75rem);letter-spacing:-.02em;margin:18px 0 24px}h2{font-size:1.2rem;'
         'margin:0 0 8px}h3{font-size:1rem;margin:18px 0 4px}p{margin:10px 0}.eyebrow{color:#0064be;font-size:.9rem;'
         'letter-spacing:.06em}.intro{font-size:1.05rem;color:#3a3a3e}section.box{margin:28px 0;padding:20px 22px;'
         'border:1px solid #d8d8de;border-radius:14px;background:#f5f5f7}blockquote{margin:12px 0;padding:4px 0 4px 16px;'
         'border-left:3px solid #0064be;color:#3a3a3e}ol.records,ol.patterns{list-style:none;padding:0;margin:32px 0 0}'
         'li.entry{overflow-wrap:anywhere;margin:0 0 22px;padding:22px 24px;border:1px solid #d8d8de;border-radius:14px;background:#fafafa}'
         '.meta{color:#754b10;font-size:.85rem}.badges{margin:6px 0 4px}.badge{display:inline-block;margin:0 8px 6px 0;'
         'padding:1px 10px;border:1px solid #acacb4;border-radius:999px;font-size:.78rem;color:#3a3a3e}'
         '.badge.alleg{border-color:#f59e0b;color:#754b10}.badge.note{border-color:#005db3;color:#174f85}'
         'table{width:100%;border-collapse:collapse;font-size:.92rem;margin:8px 0}td{border-top:1px solid #d8d8de;'
         'padding:6px 8px;vertical-align:top}td.v{white-space:nowrap;font-size:.78rem;letter-spacing:.04em;color:#3a3a3e}'
         '@media(max-width:600px){li.entry{padding:18px 16px}td.v{white-space:normal}}'
         '.small{font-size:.9rem;color:#545459}ul.src{margin:4px 0;padding-left:20px;font-size:.9rem}'
         'ul.toc{columns:2;column-gap:28px;padding-left:18px;font-size:.92rem}@media(max-width:640px){ul.toc{columns:1}}'
         'footer{border-top:1px solid #d8d8de;font-size:.9rem}')

SECTION_16 = ('VAP and its domain profiles define mechanisms for producing cryptographically verifiable evidence of AI system '
              'decisions. Conformance to VAP or any profile: (a) does not constitute compliance with the EU AI Act, GDPR, '
              'MiFID II/III, CAT Rule 613, NIS2, FDA SaMD guidance, or any other law or regulation; (b) does not constitute '
              'a legal determination that any technical mechanism (including crypto-shredding) satisfies a specific legal '
              'obligation; (c) does not warrant the correctness, fairness, or safety of the underlying AI decisions — only '
              'the integrity, completeness (at anchor granularity), and attributability of their records. VAP generates '
              'evidence; competent authorities and courts evaluate it.')
SECTION_16_JA = ('VAP とその領域プロファイルは、AI システムの判断について暗号学的に検証可能な証拠を作る仕組みを定めます。'
                 'VAP またはいずれかのプロファイルへの適合は、(a) EU AI Act、GDPR、MiFID II/III、CAT Rule 613、NIS2、FDA の SaMD '
                 'ガイダンスその他の法令への準拠を意味しません。(b) いかなる技術的仕組み（crypto-shredding を含む）が特定の法的義務を'
                 '満たすという法的判断を意味しません。(c) 基になる AI の判断が正しい、公正である、または安全であることを保証しません。'
                 'VAP が扱うのは、その記録の完全性（integrity）、アンカー粒度での網羅性（completeness）、帰属可能性だけです。'
                 'VAP は証拠を作り、その評価は権限のある当局と裁判所が行います。')
DECLARATION = ('VAP makes AI decision records auditable, attributable, and — at anchor granularity — completeness-verifiable '
               'after the fact. It does not prevent, block, or intercept any AI behaviour, and it does not warrant that any '
               'recorded decision was correct, fair, or safe (§1.6). Events that were never measured are permanently outside '
               'its reach by construction, and no revision of this framework will change that.')
DECLARATION_JA = ('VAP は、AI の判断記録を事後に監査可能・帰属可能にし、アンカー粒度で網羅性を検証できるようにします。'
                  'AI の挙動を防止・遮断・傍受することはなく、記録された判断が正しい、公正である、または安全であることを保証しません'
                  '（§1.6）。計測されなかった事象は構造上、恒久的に射程の外にあり、本フレームワークをどう改訂してもそれは変わりません。')

COMMON = {
    'en': {
        'langname': 'English',
        'spec_vs': 'VAP v1.2 §1.6 (verbatim)',
        'decl_vs': 'VAP v1.2, Declaration (verbatim)',
        'status_h': 'Contract figure correction',
        'status': ('The previously published paid-service contract figure was withdrawn on '
                   '24 October 2026 pending reconciliation with primary records; this does not establish a count of zero.'),
        'status_link': ('Dated correction', 'https://github.com/veritaschain/vap-spec/blob/main/disclosures/2026-10-24-commercial-contracts.md'),
        'corrections': ('Corrections log', '/vso/corrections/'),
        'records_page': ('Incident verification records', '/incidents/'),
        'library_page': ('Incident library and VAP mapping', '/incidents/library/'),
        'review_page': ('2026 review · When AI says “done,” who can check?', '/incidents/review-2026/'),
        'limits_page': ('What VAP does not do', '/vap/limits/'),
        'back': ('VAP overview', '/vap/'),
    },
    'ja': {
        'langname': '日本語',
        'spec_vs': 'VAP v1.2 §1.6（原文）',
        'decl_vs': 'VAP v1.2 Declaration（原文）',
        'status_h': '契約件数の訂正',
        'status': ('以前に公表した有償契約の件数は、一次記録との照合が済むまで2026年10月24日に取り下げました。これは件数がゼロだという意味ではありません。'),
        'status_link': ('日付入りの訂正（英語）', 'https://github.com/veritaschain/vap-spec/blob/main/disclosures/2026-10-24-commercial-contracts.md'),
        'corrections': ('訂正記録', '/vso/corrections/ja/'),
        'records_page': ('事件検証記録', '/incidents/ja/'),
        'library_page': ('事件ライブラリとVAPの対応', '/incidents/library/ja/'),
        'review_page': ('2026年特集　AIの「完了」を、誰が確かめるのか', '/incidents/review-2026/ja/'),
        'limits_page': ('VAPにできないこと', '/vap/limits/ja/'),
        'back': ('VAP の概要', '/vap/ja/'),
        'ref_tr': '参考訳',
    },
}


def esc(value):
    return html.escape(str(value), quote=True)


def a(label, url):
    return f'<a href="{esc(url)}">{esc(label)}</a>'


def head(lang, title, desc, url, alt_urls, ld, extra_style='', extra_assets=''):
    alternates = ''.join(f'<link rel="alternate" hreflang="{code}" href="{SITE}{alt_urls[code]}">' for code in ('en', 'ja'))
    alternates += f'<link rel="alternate" hreflang="x-default" href="{SITE}{alt_urls["en"]}">'
    return (
        '<!DOCTYPE html>\n'
        f'<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f'<title>{esc(title)}</title>\n'
        f'<meta name="description" content="{esc(desc)}">\n'
        f'<meta property="og:title" content="{esc(title)}">\n'
        f'<meta property="og:description" content="{esc(desc)}">\n'
        f'<meta property="og:url" content="{SITE}{url}">\n'
        '<meta property="og:type" content="website">\n'
        '<meta property="og:site_name" content="VeritasChain Standards Organization (VSO)">\n'
        f'<meta property="og:locale" content="{LOCALES[lang]}">\n'
        + ''.join(f'<meta property="og:locale:alternate" content="{LOCALES[code]}">\n' for code in ('en', 'ja') if code != lang) +
        '<meta property="og:image" content="https://veritaschain.org/assets/OGP.png">\n'
        '<meta name="twitter:card" content="summary_large_image">\n'
        f'<meta name="twitter:title" content="{esc(title)}">\n'
        f'<meta name="twitter:description" content="{esc(desc)}">\n'
        '<meta name="twitter:image" content="https://veritaschain.org/assets/OGP.png">\n'
        f'<link rel="canonical" href="{SITE}{url}">\n{alternates}\n'
        f'<link rel="icon" href="/favicon.ico"><style>{STYLE}{extra_style}</style>\n{extra_assets}'
        f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script><script defer src="/assets/js/analytics.js?v=20261103"></script><link rel="stylesheet" href="/assets/css/interior.css">{HEADER_ASSETS}</head>\n')


def top(lang, alt_urls, body_class=''):
    c = COMMON[lang]
    nav = ''.join(
        f'<a href="{alt_urls[code]}" lang="{code}"' + (' aria-current="page"' if code == lang else '') +
        f'>{COMMON[code]["langname"]}</a>' for code in ('en', 'ja'))
    body_attr = f' class="{esc(body_class)}"' if body_class else ''
    return f'<body{body_attr}>{editorial_header(lang)}<header class="vso-context-bar">{a(*c["back"])}<nav aria-label="Language">{nav}</nav></header>\n'


def footer():
    return ('<footer>VeritasChain Standards Organization (VSO)<br>'
            '<a href="mailto:standards@veritaschain.org">standards@veritaschain.org</a></footer></body></html>\n')


def section_16(lang):
    c = COMMON[lang]
    out = f'<section class="box"><h3>{c["spec_vs"]}</h3><blockquote lang="en">{esc(SECTION_16)}</blockquote>'
    if lang == 'ja':
        out += f'<p class="small">{c["ref_tr"]}：{esc(SECTION_16_JA)}</p>'
    return out + '</section>\n'


def status(lang):
    c = COMMON[lang]
    return (f'<section class="box"><h3>{c["status_h"]}</h3><p>{esc(c["status"])}</p>'
            f'<p class="small">{a(*c["status_link"])} · {a(*c["corrections"])}</p></section>\n')


# ---------------------------------------------------------------- incidents

INC = {
    'en': {
        'url': '/incidents/',
        'title': 'AI Incident Reports | {n} Cases with Sources and Evidence | VSO',
        'h1': 'AI incident reports',
        'eyebrow': 'VSO · INCIDENT VERIFICATION',
        'desc': ('Search {n} AI incident reports by organization, review month or record ID. '
                 'Check the sources behind each claim and see which details remain unconfirmed.'),
        'intro': ('Search {n} reports of AI incidents and related events. See which sources '
                  'VSO reviewed, what the evidence supports and what remains uncertain.'),
        'jump': 'How VSO checks reports',
        'compare': 'Compare cases by topic',
        'guide': ('AI agent security evaluation checklist', '/guides/ai-agent-security/#checklist'),
        'example': ('How 838 claims were assessed in 122 records from the 15 December 2026 snapshot (analysis published 16 December 2026)',
                    '/blog/posts/2026-12-16-ai-incident-claims/'),
        'delivery_example': ('From public access to confirmed delivery: reading a synthetic CDN log (in Japanese)',
                             '/blog/posts/2026-12-26-ai-data-exposure-cdn-access-evidence/ja/'),
        'find': 'Months refer to the first VSO review. The event date appears in each record.',
        'scope': ('VSO checks reports against court filings, regulators’ releases and statements from the parties where '
                  'available. Otherwise it uses the most reliable reporting it can obtain. Each record identifies the '
                  'source type and the limits of any proposed use of VAP. These dated checks do not track live case status '
                  'or establish that VAP was used or effective in any incident.'),
        'rules_h': 'How to read a record',
        'rules': [
            'Litigation: every claim made in a case is an untested allegation unless a court has decided it.',
            'Jurisdiction: each record is read under its own jurisdiction only. EU law is not applied to matters outside the EU.',
            'CONFIRMED — found in the cited sources; a claim confirmed only from secondary reporting is marked “(secondary)”. UNCONFIRMED — not found in the sources checked; this is not a finding that the claim is false. CONTRADICTED — a cited source states otherwise. UNVERIFIABLE — the source could not be retrieved, for example a paywalled court docket.',
            'Outcome of the check: VERIFIED — the core claims checked out. PARTIALLY VERIFIED — some did; the rest are marked in the record. PUBLISH WITH CAVEATS — the claims checked out, with limits stated in the record that any use must keep. PUBLISH WITH CORRECTIONS — the report VSO checked contained claims that did not hold up; the summary states only what was verified or attributes it to its source, and the claims that did not hold up are listed with their verdicts. PUBLISH WITH HEAVY CAVEATS — as above, with wider limits; a parenthesis says what may be published in full. PUBLISH AS NEW — the report contained new primary facts and is recorded as its own incident rather than as a follow-up; “after corrections” means corrections were applied first. PROCEDURAL FACTS ONLY — only court and filing facts, and the parties’ public responses, are listed.',
            'Registered — entered in VSO’s incident ledger. Verified, pending registration — checked against sources, not yet entered in the ledger.',
            'Defects in record-keeping: since 16 December 2026, a defect that makes a system used to develop, deploy or run AI write something wrong in its own audit record, or leave out an entry it should write, can be recorded without any report of exploitation, provided that the vendor or maintainer has already disclosed it publicly. The headline and the summary then say that no exploitation is reported. Other vulnerabilities with no reported exploitation remain out of scope.',
            'AI model assets reached in an intrusion: since 30 December 2026, unauthorised access to an organisation that develops or hosts AI models can be recorded without any report that the attacker used AI, provided that the organisation itself or an authority has stated publicly that a model’s weights, files, source code or training datasets were accessed, copied, altered or deleted. The summary then says that no use of AI by the attacker is reported, and says what the statement leaves open. Being an AI company is not enough by itself.',
        ],
        'method_h': 'Method',
        'registration_h': 'What changes a record to registered?',
        'ledger_link': 'VSO AI Incident Ledger v1.3 · Registration decision and five records',
        'registration': ('Publication on this website is not itself ledger registration. Before a pending record is relabelled, '
                         'a dated, versioned VSO ledger must include its stable record ID, source-review scope and caveats; '
                         'the maintainer’s registration decision and a public reference to that ledger version must also be recorded. '
                         'The 2 January 2027 addendum registers five records and preserves the earlier decisions. '
                         'These are site-publication requirements, not a regulatory approval, cryptographic verification or endorsement of an incident claim.'),
        'method': ('VSO’s verification is AI-assisted: VSO uses AI models, including Anthropic’s Claude, to search for and '
                   'compare sources. Each record lists the sources it relies on, linked wherever VSO has confirmed the address, '
                   'so that readers can check them. Several records involve AI developers. They are held to the same rules '
                   'and marked: a developer is marked when it is a party, or its model or tool is central to the record, in its '
                   'role as developer or provider of the AI system at issue. Records involving Anthropic, whose Claude models VSO '
                   'uses in this work, say so.'),
        'excluded': 'Not listed: {items}. Follow-up reporting on an incident already listed is not recorded as a new incident.',
        'reasons': {'HOLD': 'on hold', 'DO-NOT-PUBLISH-AS-NEW': 'not recorded as new incidents (no new primary facts)',
                    'awaiting re-verification': 'awaiting re-verification', 'registration undecided': 'registration undecided'},
        'data': 'Data (JSON, CC BY 4.0)',
        'verified': 'Verified',
        'event': 'Event',
        'allegations': 'Allegations — untested',
        'party_note': 'Involves {p}, whose models VSO uses in its verification work',
        'party_other': 'Involves AI developer {p}',
        'no_link': 'link not yet confirmed',
        'claims': 'Checked claims',
        'relevance': 'Where VAP is relevant',
        'would_not': 'What VAP would not have done',
        'sources': 'Sources',
        'primary': 'primary',
        'secondary': 'secondary',
        'corr': 'Corrections to VSO’s earlier statements',
        'later': 'Developments noted on recheck (not a full status check)',
        'rechecked': 'sources rechecked',
        'src_label': 'source',
        'undisclosed': 'date not disclosed',
        'status_reg': {'registered (ledger v1.2)': 'Registered', REGISTERED_13: 'Registered · Ledger v1.3', 'verified, pending registration': 'Verified, pending registration'},
    },
    'ja': {
        'url': '/incidents/ja/',
        'title': 'AIインシデント事例一覧｜{n}件の出典と検証結果 | VSO',
        'h1': 'AIインシデント事例一覧',
        'eyebrow': 'VSO · 検証記録',
        'desc': ('AIインシデントと関連事例{n}件を、組織名・検証月・記録IDで検索できます。'
                 '情報漏洩やAIエージェントの権限をめぐる報告について、出典、確認できた事実、未確認の点を示します。'),
        'intro': ('AIインシデントと関連事例の報告{n}件を掲載。VSOが出典と照合し、'
                  '確認できた事実と未確認の点を事例ごとにまとめました。'),
        'jump': '検証方法と掲載基準',
        'compare': '分野別に事例を比較する',
        'guide': ('AIエージェントのセキュリティ評価チェックリスト', '/guides/ai-agent-security/ja/#checklist'),
        'example': ('AIインシデントの影響範囲を調べる例　架空のリクエスト120件から表示先と顧客IDを分けて集計する',
                    '/blog/posts/2026-12-25-ai-incident-affected-user-count/ja/'),
        'delivery_example': ('AIの要約を公開したとき、閲覧の有無を配信ログからどこまで確かめられるか',
                             '/blog/posts/2026-12-26-ai-data-exposure-cdn-access-evidence/ja/'),
        'find': '月はVSOが初めて検証した時期です。発生日は各記録に記載しています。',
        'scope': ('VSOは報告内容を裁判書類、規制当局の発表、当事者の声明などの一次情報と照合します。入手できない場合は、'
                  '入手可能な範囲で最も信頼できる報道を使います。各記録には資料の種類とVAPの適用を考える際の限界を明記しています。'
                  '検証日以降の進展を随時追うものではなく、各事件でのVAPの実装や有効性を立証するものでもありません。'),
        'rules_h': '記録の読み方',
        'rules': [
            '訴訟：裁判所が判断していない限り、事件で主張されている内容はすべて未検証の主張です。',
            '法域：各記録はその法域の枠内でだけ扱います。EU 域外の事案に EU 法を当てはめません。',
            'CONFIRMED：引用した情報源で確認できた（二次報道だけで確認したものは「（二次資料）」と付記）。UNCONFIRMED：確認した範囲では見つからなかった（誤りだと判断したわけではない）。CONTRADICTED：引用した情報源が異なる内容を示している。UNVERIFIABLE：有料の裁判記録など、情報源を取得できなかった。',
            '検証の結論：VERIFIED は中核の主張が裏付けられたもの。PARTIALLY VERIFIED は一部が裏付けられ、残りを記録中に示したもの。PUBLISH WITH CAVEATS は裏付けられたが、利用時に必ず付ける限定を記録中に示したもの。PUBLISH WITH CORRECTIONS は検証した報道に裏付けのない主張が含まれていたもので、要約には検証できた内容か出典を明示した内容だけを記し、裏付けのない主張は判定とともに一覧に示しています。PUBLISH WITH HEAVY CAVEATS は同様で限定の範囲が広いもの（括弧内は全面的に掲載できる範囲）。PUBLISH AS NEW は新しい一次情報を含み、続報ではなく独立の事件として記録したもの（「after corrections」は訂正を施したうえでという意味）。PROCEDURAL FACTS ONLY は裁判所と提出書類に関する事実と、当事者の公の反応だけを掲載したものです。',
            '登録済み：VSO の事件台帳に登録したもの。検証済み・登録待ち：情報源と照合済みで、台帳への登録前のもの。',
            '記録の仕組みの欠陥：2026年12月16日から、AIの開発・配備・運用に使うシステムが自らの監査記録に誤った内容を書く、または書くべき記録を書かない欠陥は、提供元か保守者がすでに公表しているものに限り、悪用の報告がなくても掲載します。悪用の報告がないことは、見出しと要約に明記します。それ以外の、悪用の報告がない脆弱性は対象外です。',
            '侵入によるAIモデルの資産への影響：2026年12月30日から、AIモデルを開発または提供する組織への不正アクセスは、モデルの重み、ファイル、ソースコード、学習用データセットのいずれかが閲覧、複製、改変、削除されたことを、その組織自身か当局が公表しているものに限り、攻撃者がAIを使ったという報告がなくても掲載します。攻撃者によるAIの利用が報告されていないことと、公表の内容から分からない点は、要約に明記します。AI企業であることだけでは対象になりません。',
        ],
        'method_h': '方法',
        'registration_h': '「登録済み」へ変更する条件',
        'ledger_link': 'VSO AI事件台帳 v1.3 · 登録決定と追補5件',
        'registration': ('本サイトへの掲載だけでは台帳登録になりません。登録待ちの記録の表示を変更するには、日付と版を明示したVSO台帳に、'
                         '固定の記録ID、出典確認の範囲、留保事項を収録し、管理者の登録判断と、その台帳版を参照できる公開先を記録する必要があります。'
                         '2027年1月2日付の追補で5件を登録し、それ以前の登録判断は維持しています。これはサイト上の掲載要件であり、'
                         '規制当局の承認、暗号学的な検証、事件の主張へのお墨付きを意味しません。'),
        'method': ('VSO の検証は AI の支援を受けています。Anthropic の Claude を含む AI モデルを、情報源の検索と照合に使っています。'
                   '各記録には根拠とした情報源を挙げ、所在を確認できたものにはリンクを付けて、読み手が自ら確かめられるようにしています。'
                   'いくつかの記録には AI 開発者が関わっています。それらにも同じ規則を当てて印を付けています。印を付けるのは、問題の AI システムの開発者・提供者としての立場で当事者である場合か、そのモデルやツールが記録の中心にある場合です。'
                   'VSO がこの作業で Claude のモデルを使っている Anthropic が関わる記録には、その旨を記しています。'),
        'excluded': '掲載していないもの：{items}。掲載済みの事件の続報は、新しい事件として記録しません。',
        'reasons': {'HOLD': '保留', 'DO-NOT-PUBLISH-AS-NEW': '新しい一次情報がないため新規事件として記録していないもの',
                    'awaiting re-verification': '再検証待ち', 'registration undecided': '登録未決'},
        'data': 'データ（JSON、CC BY 4.0）',
        'verified': '検証日',
        'event': '発生',
        'allegations': '主張（未検証）',
        'party_note': '{p} が関わる記録（VSO は検証作業で同社のモデルを使っています）',
        'party_other': 'AI 開発者 {p} が関わる記録',
        'no_link': 'リンク未確認',
        'claims': '検証した主張',
        'relevance': 'VAP が関わる点',
        'would_not': 'VAPにできないこと',
        'sources': '情報源',
        'primary': '一次',
        'secondary': '二次',
        'corr': 'VSO の過去の記述に対する訂正',
        'later': '再確認の際に把握した動き（網羅的な確認ではありません）',
        'rechecked': '情報源を再確認',
        'src_label': '出典',
        'undisclosed': '時期は非公表',
        'status_reg': {'registered (ledger v1.2)': '登録済み', REGISTERED_13: '登録済み · 台帳v1.3', 'verified, pending registration': '検証済み・登録待ち'},
    },
}


def validate_registrations(data, ledger):
    # Later follow-ups can change a live record without changing its original registration.
    decision = ledger['decision']
    ids = [r['id'] for r in ledger['records']]
    if (ledger['version'] != '1.3' or ledger['edition_type'] != 'addendum'
            or ledger['public_reference'] != RELEASE_13 or not decision['maintainer'].strip()
            or decision['action'] != 'register' or decision['date'] != ledger['issued_on']
            or decision['record_ids'] != ids or not ids or len(ids) != len(set(ids))):
        raise ValueError('Invalid ledger v1.3 registration decision')
    validate_evidence_metadata({'as_of': ledger['issued_on'], 'records': ledger['records']})
    for entry in ledger['records']:
        for field in ('source_review_scope', 'caveats'):
            if not all(entry.get(field, {}).get(lang, '').strip() for lang in ('en', 'ja')):
                raise ValueError(f"{entry['id']}: missing ledger {field}")
    expected = {'date': decision['date'], 'reference': RELEASE_13}
    registered = set()
    for r in data['records']:
        state = r['registry_status']
        if state == REGISTERED_13:
            if (r.get('registration') != expected
                    or not r['verified'] <= decision['date'] <= data['as_of']):
                raise ValueError(f"{r['id']}: invalid registration date or reference")
            registered.add(r['id'])
        elif 'registration' in r or state not in ('registered (ledger v1.2)', 'verified, pending registration'):
            raise ValueError(f"{r['id']}: unsupported registration")
    if registered != set(ids):
        raise ValueError('Website registration IDs do not match ledger v1.3')


def validate_incidents(data):
    validate_evidence_metadata(data)
    ids = set()
    for r in data['records']:
        rid = r['id']
        assert rid not in ids, f'duplicate id {rid}'
        ids.add(rid)
        assert r['publication_verdict'].split(' (')[0] in PUBLICATION_VERDICTS, (rid, r['publication_verdict'])
        for c in r['claims']:
            assert c['verdict'] in VERDICTS, (rid, c['verdict'])
        for field in ('title', 'jurisdiction', 'summary', 'vap_would_not'):
            assert r[field]['en'].strip() and r[field]['ja'].strip(), (rid, field)
        if 'search_description' in r:
            assert all(r['search_description'][lang].strip() for lang in ('en', 'ja')), (rid, 'search_description')
        assert r['sources'] or r.get('references_without_url'), (rid, 'no sources')
        for s in r['sources']:
            assert s['url'].startswith('https://') or s['url'].startswith('http://'), (rid, s['url'])
            assert s['kind'] in ('primary', 'secondary'), (rid, s)
    return ids


def record_url(lang, rid):
    return f'{RECORDS}{rid.lower()}/' + ('ja/' if lang == 'ja' else '')


def record_modified(r):
    """Date of the last dated change to a record: a check, a recheck, a correction, a follow-up or registration."""
    dates = [r['verified'], r.get('rechecked') or '', r.get('registration', {}).get('date', '')]
    dates += [x['date'] for x in r.get('corrections', [])]
    dates += [x.get('claim_as_of') or x['date'] for x in r.get('later', [])]
    dates += [x['claim_as_of'] for x in r['claims'] if x.get('claim_as_of')]
    return max(dates)


def record_meta(lang, r):
    t = INC[lang]
    event = t['undisclosed'] if r['event_date'] == 'undisclosed' else r['event_date']
    return (f'<div class="meta">{esc(r["id"])} · {t["event"]} {esc(event)} · '
            f'{t["verified"]} <time datetime="{esc(r["verified"])}">{esc(r["verified"])}</time>'
            + (f' ({t["rechecked"]} <time datetime="{esc(r["rechecked"])}">{esc(r["rechecked"])}</time>)' if r.get('rechecked') else '')
            + f' · {esc(r["jurisdiction"][lang])}</div>')


def record_badges(lang, r):
    t = INC[lang]
    state = r['registry_status']
    label = t['status_reg'][state]
    registration = (a(label, r['registration']['reference']) if state == REGISTERED_13 else esc(label))
    badges = [f'<span class="badge">{esc(r["publication_verdict"])}</span>',
              f'<span class="badge">{registration}</span>']
    if r.get('allegations'):
        badges.append(f'<span class="badge alleg">{t["allegations"]}</span>')
    for party in r.get('ai_provider_party') or []:
        key = 'party_note' if party in VSO_USES_MODELS_FROM else 'party_other'
        badges.append(f'<span class="badge note">{esc(t[key].format(p=party))}</span>')
    return f'<div class="badges">{"".join(badges)}</div>'


def record_html(lang, r, studies=()):
    """The full record, as shown on its own page."""
    t = INC[lang]
    claims = ''.join(f'<tr><td>{esc(c["claim"][lang])}{binding_html(r, c, lang)}</td><td class="v">{esc(c["verdict"])}</td></tr>' for c in r['claims'])
    sources = ''.join(
        '<li' + (f' id="{esc(source_id(r["id"], source["id"]))}"' if source.get("id") else '') + '>'
        + f'{a(source["label"], source["url"])} <span class="small">({t[source["kind"]]})</span></li>'
        for source in r['sources'])
    sources += ''.join(f'<li>{esc(x)} <span class="small">({t["no_link"]})</span></li>' for x in r.get('references_without_url', []))
    corr = ''.join(f'<li><time datetime="{esc(c["date"])}">{esc(c["date"])}</time> — {esc(c[lang])}</li>'
                   for c in r.get('corrections', []))
    out = (f'<article class="record" id="{esc(r["id"])}">{record_meta(lang, r)}'
           f'<h1>{esc(r["title"][lang])}</h1>{record_badges(lang, r)}'
           + followups_html(r, lang, 'h2')
           + (f'<h2>{"初回の検証記録" if lang == "ja" else "Initial verification snapshot"} ({esc(r["verified"])})</h2>' if r.get('later') else '')
           + f'<p>{esc(r["summary"][lang])}</p>')
    if claims:
        out += f'<h2>{t["claims"]}</h2><table>{claims}</table>'
    if r.get('vap_relevance', {}).get(lang, '').strip():
        out += f'<h2>{t["relevance"]}</h2><p>{esc(r["vap_relevance"][lang])}</p>'
    out += f'<h2>{t["would_not"]}</h2><p>{esc(r["vap_would_not"][lang])}</p>'
    if sources:
        out += f'<h2>{t["sources"]}</h2><ul class="src">{sources}</ul>'
    if corr:
        out += f'<h2>{t["corr"]}</h2><ul class="src">{corr}</ul>'
    if r['id'] in studies:
        out += f'<p>{authorization_link(lang, r["id"])}</p>'
    return out + '</article>'


def record_entry(lang, r):
    """The record on the list page: what it is about, and where the full record is."""
    ja = lang == 'ja'
    url = record_url(lang, r['id'])
    n_claims, n_sources = len(r['claims']), len(r['sources']) + len(r.get('references_without_url', []))
    follow = ''
    if r.get('later'):
        latest = max(x['date'] for x in r['later'])
        text = (f'続報{len(r["later"])}件を記録しています（最新は{latest}）。以下は初回検証時の要約です。' if ja else
                f'Recorded follow-ups: {len(r["later"])} (latest {latest}). The summary below is the initial snapshot.')
        follow = f'<p class="small"><strong>{esc(text)}</strong></p>'
    counts = [f'検証した主張{n_claims}件' if ja else f'{n_claims} checked claim' + ('' if n_claims == 1 else 's')] if n_claims else []
    counts.append(f'情報源{n_sources}件' if ja else f'{n_sources} source' + ('' if n_sources == 1 else 's'))
    full = f'記録の全文（{"、".join(counts)}）' if ja else f'Full record ({", ".join(counts)})'
    back = '索引に戻る' if ja else 'Back to the index'
    meta = (f'<div class="meta">{esc(r["id"])} · {INC[lang]["verified"]} '
            f'<time datetime="{esc(r["verified"])}">{esc(r["verified"])}</time></div>')
    return (f'<li class="entry" id="{esc(r["id"])}">{meta}<h2>{a(r["title"][lang], url)}</h2>'
            f'{record_badges(lang, r)}{follow}<p>{esc(r["summary"][lang])}</p>'
            f'<p class="small">{a(full, url)} · {a(back, "#records")}</p></li>')


GUIDES = {
    'en': (('AI audit trail: example and checklist', '/guides/ai-audit-trail/'),
           ('AI agent audit logs', '/guides/ai-agent-audit-log/'),
           ('Auditing AI agent permissions', '/guides/ai-agent-security/')),
    'ja': (('AI監査証跡の例と確認項目', '/guides/ai-audit-trail/ja/'),
           ('AIエージェントの監査ログ', '/guides/ai-agent-audit-log/ja/'),
           ('AIエージェントの権限の調べ方', '/guides/ai-agent-security/ja/')),
}


RECORD_CSS = ('.crumbs{font-size:.9rem}.record h1{font-size:clamp(1.35rem,3.2vw,1.95rem);letter-spacing:0;line-height:1.5;margin:12px 0 16px}'
              '.record h2{font-size:1.05rem;margin:26px 0 6px}.record{overflow-wrap:anywhere}'
              '@media(max-width:600px){td.v{white-space:normal}}')


def clip(text, limit, lang):
    """Shorten to whole sentences where possible; otherwise mark the cut."""
    text = re.sub(r'\s+', ' ', text).strip()
    if len(text) <= limit:
        return text
    stop = r'。' if lang == 'ja' else r'(?<=[a-z0-9)”]{2})\.(?= [A-Z])'
    ends = [m.end() for m in re.finditer(stop, text[:limit + 1])]
    if ends and ends[-1] >= limit * .55:
        return text[:ends[-1]]
    cut = text[:limit - 1]
    return (cut if lang == 'ja' else cut.rsplit(' ', 1)[0].rstrip(' ,;:—-')) + '…'


def related_records(r, records, vmap):
    """Earlier records in the same area. Looking only backwards keeps published pages stable."""
    mine = vmap['records'][r['id']]
    key = lambda x: (x['verified'], x['id'])
    earlier = [x for x in records if key(x) < key(r) and vmap['records'][x['id']]['area'] == mine['area']]
    shared = lambda x: len(set(mine['questions']) & set(vmap['records'][x['id']]['questions']))
    return sorted(earlier, key=lambda x: (shared(x), *key(x)), reverse=True)[:4]


def record_page(lang, r, records, vmap, studies):
    ja = lang == 'ja'
    t, c = INC[lang], COMMON[lang]
    alt = {code: record_url(code, r['id']) for code in ('en', 'ja')}
    url = alt[lang]
    # Search results and shared links may show only the start of a title. In Japanese the verb that marks a
    # claim as an allegation comes last, so the label goes first.
    label = ('【主張・未検証】' if ja else 'Allegations: ') if r.get('allegations') else ''
    dated = (f'{r["verified"]}の初回検証時：' if ja else f'As first verified on {r["verified"]}: ') if r.get('later') else ''
    title = f'{label}{r["title"][lang]} | VSO'
    # An optional search_description replaces the opening of the summary where that opening is not about the event.
    about = (r.get('search_description') or r['summary'])[lang]
    desc = clip(label + dated + about, 120 if ja else 158, lang)
    page = SITE + url
    org = {'@type': 'Organization', '@id': SITE + '/#organization', 'name': 'VeritasChain Standards Organization (VSO)',
           'url': SITE + '/'}
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Article', '@id': page + '#article', 'mainEntityOfPage': page, 'url': page,
         'headline': r['title'][lang], 'description': desc, 'inLanguage': lang, 'identifier': r['id'],
         'dateModified': record_modified(r), 'author': org, 'publisher': {'@id': SITE + '/#organization'},
         'image': SITE + '/assets/OGP.png', 'license': 'https://creativecommons.org/licenses/by/4.0/',
         'isPartOf': {'@type': 'Dataset', 'name': t['h1'], 'url': SITE + t['url']},
         'citation': [s['url'] for s in r['sources']]},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'VSO', 'item': SITE + ('/ja/' if ja else '/')},
            {'@type': 'ListItem', 'position': 2, 'name': t['h1'], 'item': SITE + t['url']},
            {'@type': 'ListItem', 'position': 3, 'name': r['id'], 'item': page}]}]}
    area = next(x for x in vmap['areas'] if x['id'] == vmap['records'][r['id']]['area'])
    library = LIB[lang]['url']
    related = related_records(r, records, vmap)
    more = ''
    if related:
        heading = '同じ分野の過去の記録' if ja else 'Earlier records in the same area'
        rows = ''.join(f'<li>{a(x["title"][lang], record_url(lang, x["id"]))} <span class="small">({esc(x["id"])})</span></li>' for x in related)
        more = (f'<section class="box"><h2>{heading}</h2><p class="small">{a(area[lang], library + "#area-" + area["id"])}</p>'
                f'<ul class="src">{rows}</ul></section>')
    body = (f'<main><nav class="crumbs" aria-label="{"パンくず" if ja else "Breadcrumb"}">{a(t["h1"], t["url"])} › {esc(r["id"])}</nav>'
            f'{record_html(lang, r, studies)}'
            f'<section class="box"><h2>{t["rules_h"]}</h2><p>{esc(t["scope"])}</p>'
            f'<p class="small">{a(t["jump"], t["url"] + "#review-method")} · {a(t["data"], "/incidents/incidents.json")} · {a(*c["corrections"])}</p>'
            f'<p class="small">{"記録の調べ方" if ja else "Guides"}{"：" if ja else ": "}{" · ".join(a(*x) for x in GUIDES[lang])}</p></section>'
            f'{more}<p class="small">{a("一覧でこの記録を見る" if ja else "This record in the list", t["url"] + "#" + r["id"])}</p></main>\n')
    return head(lang, title, desc, url, alt, ld, RECORD_CSS) + top(lang, alt) + body + footer()


INDEX_CSS = (
    'html{scroll-padding-top:90px}html[lang="ja"] li.entry h2{padding-inline-end:.5em}#records{margin:24px 0 14px;padding:20px 22px;border-radius:18px;background:#f5f5f7}'
    '#records summary{cursor:pointer;color:#005db3;font-weight:600;padding:10px 0}'
    '#records details{border-top:1px solid #d8d8de}#records details:last-child{margin-bottom:-6px}'
    '#records ul.toc{margin:6px 0 16px}#records li{break-inside:avoid;overflow-wrap:anywhere;margin-bottom:14px}'
    '#records .query{display:flex;gap:8px;margin-top:6px}#records input,#records button{font:inherit;padding:9px 12px;'
    'border-radius:10px;line-height:1.5;border:1px solid #85858a;color:#1d1d1f;background:white}'
    '#records input{min-width:0;flex:1}#records button{color:#0056a8;cursor:pointer}'
    '#records :focus-visible{outline:3px solid #005db3;outline-offset:2px}'
    '.case-links{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:16px 0 24px}'
    '.case-links a{background:white;border:1px solid #d8d8de;border-radius:14px;padding:12px 14px;line-height:1.5}'
    '.case-links strong{display:block;font-size:.85rem;color:#424246;margin-bottom:4px}'
    '@media(max-width:700px){h1:lang(ja){font-size:clamp(1.7rem,7.6vw,2.5rem);word-break:keep-all}.case-links{grid-template-columns:1fr}#records{padding:16px}#records button{padding:8px}}'
)


def incident_index(lang, records):
    # Group by the initial review date, preserving every fragment and the record order.
    ja = lang == 'ja'
    months = {}
    for r in records:
        months.setdefault(r['verified'][:7], []).append(r)
    sections = []
    for month, items in months.items():
        count = f'{len(items)}件' if ja else str(len(items))
        links = ''.join(
            f'<li><time datetime="{esc(r["verified"])}">{esc(r["verified"])}</time> · '
            f'{esc(r["id"])}<br>{a(r["title"][lang], "#" + r["id"])}</li>' for r in items)
        sections.append(f'<details><summary>{esc(month)} (<span>{count}</span>)</summary>'
                        f'<ul class="toc">{links}</ul></details>')
    examples = [
        ('V1217EIM1', 'OpenAI · EIM1', 'What access was approved?', 'どこまで接続が許されていたか'),
        ('V1206POSTHOG', 'PostHog', 'What did the logs contain?', 'ログに何が残っていたか'),
        ('V1214AWSDDA', 'AWS', 'Whose name appeared in the audit log?', '監査ログに誰の操作と残ったか'),
    ]
    ids = {r['id'] for r in records}
    if any(rid not in ids for rid, *_ in examples):
        raise ValueError('Featured incident missing from the index')
    cards = ''.join(f'<a href="#{rid}"><strong>{name}</strong>{jp if ja else en}</a>'
                    for rid, name, en, jp in examples)
    title = '事例を探す' if ja else 'Find a report'
    label = '組織名、キーワード、記録ID' if ja else 'Organization, keyword or record ID'
    clear = 'クリア' if ja else 'Clear'
    topic = '事例から読み解く' if ja else 'Explore three cases'
    return (f'<section id="records" aria-labelledby="index-title"><h2 id="index-title">{title}</h2>'
            f'<div role="search" hidden><label for="record-query">{label}</label>'
            '<div class="query"><input id="record-query" type="search" autocomplete="off" maxlength="120" '
            f'spellcheck="false"><button type="button">{clear}</button></div>'
            '<p class="small" role="status" aria-live="polite"></p></div>'
            f'<p class="small">{INC[lang]["find"]}</p>{"".join(sections)}</section>'
            f'<nav class="case-links" aria-label="{topic}">{cards}</nav>')


def incidents_page(lang, data):
    t = dict(INC[lang])
    for key in ('title', 'intro', 'desc'):
        t[key] = t[key].format(n=len(data['records']))
    alt = {code: INC[code]['url'] for code in ('en', 'ja')}
    ld = {'@context': 'https://schema.org', '@type': 'Dataset', 'name': t['h1'], 'description': t['desc'],
          'url': SITE + t['url'], 'inLanguage': lang, 'dateModified': data['as_of'],
          'license': 'https://creativecommons.org/licenses/by/4.0/',
          'distribution': {'@type': 'DataDownload', 'encodingFormat': 'application/json',
                           'contentUrl': SITE + '/incidents/incidents.json'},
          'creator': {'@type': 'Organization', 'name': 'VeritasChain Standards Organization (VSO)'}}
    records = sorted(data['records'], key=lambda r: (r['verified'], r['id']), reverse=True)
    fmt = '{r}（{n}件）' if lang == 'ja' else '{r} ({n})'
    items = ('、' if lang == 'ja' else ', ').join(
        fmt.format(r=t['reasons'].get(x['reason'], x['reason']), n=x['count'])
        for x in data.get('excluded_counts', []) if x['count'])
    rules = ''.join(f'<li>{esc(x)}</li>' for x in t['rules'])
    c = COMMON[lang]
    heading = esc(t['h1']).replace('事例一覧', '<wbr>事例一覧')
    body = (f'<main><div class="eyebrow">{t["eyebrow"]} · {data["as_of"]}</div><h1>{heading}</h1>'
            f'<p class="intro">{esc(t["intro"])}</p>'
            f'<p><strong>{authorization_link(lang)}</strong></p>'
            f'{incident_index(lang, records)}'
            f'<p>{a(t["jump"], "#review-method")} · {a(t["compare"], c["library_page"][1])}</p>'
            f'<p class="small">{a(t["data"], "/incidents/incidents.json")} · {a(*c["limits_page"])} · {a(*c["corrections"])}</p>\n'
            f'<section class="box" id="review-method"><h2>{t["rules_h"]}</h2><p>{esc(t["scope"])}</p><ul>{rules}</ul>'
            f'<h3 id="registration-criteria">{t["registration_h"]}</h3><p>{esc(t["registration"])}</p>'
            f'<p>{a(t["ledger_link"], RELEASE_13)}</p>'
            f'<h3>{t["method_h"]}</h3><p>{esc(t["method"])}</p><p>{a(*t["guide"])}</p>'
            f'<p>{a(*t["example"])}</p>'
            f'<p>{a(*t["delivery_example"])}</p>'
            + (f'<p class="small">{esc(t["excluded"].format(items=items))}</p>' if items else '') +
            '</section>\n' + section_16(lang) + status(lang) +
            f'<ol class="records">{"".join(record_entry(lang, r) for r in records)}</ol></main>\n')
    script = '<script defer src="/assets/js/incident-index.js"></script>'
    return head(lang, t['title'], t['desc'], t['url'], alt, ld, INDEX_CSS, script) + top(lang, alt) + body + footer()


# ---------------------------------------------------------------- library

LIB_STYLE = ('ol.questions{list-style:none;padding:0;margin:20px 0 0}ul.lib{list-style:none;padding:0;margin:12px 0 0}'
             'ul.lib>li{margin:0 0 10px;border:1px solid #d8d8de;border-radius:12px;background:#fafafa}'
             'ul.lib details>summary{cursor:pointer;padding:12px 16px 10px 40px;list-style:none;position:relative}'
             'ul.lib details>summary::-webkit-details-marker{display:none}'
             'ul.lib details>summary:before{content:"+";position:absolute;left:18px;top:12px;color:#0064be}'
             'ul.lib details[open]>summary:before{content:"−"}ul.lib .body{padding:0 18px 14px 40px}'
             'ul.lib .meta{display:block}ul.lib .chips{display:block}'
             'ul.lib .t{display:block;color:#1d1d1f;font-weight:600;line-height:1.5;margin:2px 0 4px}'
             '.chip{display:inline-block;margin:0 6px 4px 0;padding:0 8px;border:1px solid #acacb4;border-radius:6px;'
             'font-size:.75rem;color:#174f85;text-decoration:none}a.chip:hover{border-color:#005db3;color:#003e76}'
             'section.area{margin:36px 0 0}section.area>h2{font-size:1.1rem}'
             'table.qtab td,table.qtab th{border-top:1px solid #d8d8de;padding:6px 8px;vertical-align:top;text-align:left}'
             'table.qtab th{color:#545459;font-weight:500;font-size:.85rem}table.qtab td.n{text-align:right;white-space:nowrap}')

LIB = {
    'en': {
        'url': '/incidents/library/',
        'title': 'AI incident library and VAP mapping | VSO — VeritasChain',
        'h1': 'AI incident library and VAP mapping',
        'eyebrow': 'VSO · INCIDENT LIBRARY',
        'desc': ('Every AI incident VSO has verified, by area and evidence question: what VAP v1.2 makes auditable, '
                 'what it does not, and related unadopted work.'),
        'intro': ('This library lists every record on the incident verification records page and maps each one to the '
                  'questions about evidence that it raised. For each question it sets out what VAP v1.2 makes auditable and '
                  'attributable, what the current specification does not address, and the related candidate work, none of '
                  'which has been adopted. It is a reading aid. The verification records remain the authority for what was '
                  'verified, and nothing here assumes that VAP was in use in any incident.'),
        'links_records': 'Verification records',
        'data': 'Records (JSON)',
        'map_data': 'Mapping (JSON, CC BY 4.0)',
        'dataset_name': 'VSO AI incident library: areas and evidence questions for each verified record',
        'read_h': 'How to read this page',
        'read': [
            'Areas and the labels T1–T13 are VSO’s editorial classification. They are navigation aids, not registry fields, ledger entries or identifiers in the VAP specification.',
            'A record can raise several questions. Assigning a question is VSO’s reading of the record, not a finding about any party.',
            'Litigation: every claim made in a case is an untested allegation unless a court has decided it. Each record is read under its own jurisdiction only.',
            'Where a record describes VAP’s relevance, it is a design inference, not an implemented capability. “Not in VAP v1.2” describes the current text; related candidate work is listed so that readers can follow it, and none of it is adopted or scheduled for a release.',
            'Records are added here when they are added to the verification records. The build that publishes both pages fails if a record has not been classified.',
        ],
        'find_h': 'What the records show so far',
        'findings': [
            'The records almost always existed. In most incidents an operator, a developer or an affected party held logs and used them to reconstruct what happened.',
            'What outsiders could not check recurs: whose record it was ({T1}), whether a review found everything ({T2}), what was in scope and observed ({T3}), whether requests, alerts and remedies took effect ({T4}), and whether a valid credential meant authorisation ({T5}).',
            'In VSO’s reading of these {n} records, none turned on what the core of VAP v1.2 is built to detect: omission or alteration of anchored records by the party holding them, after anchoring (INT-008). Where records were erased, it was the actor erasing records that had not been anchored. The case these records make is therefore for parts that are not yet in the specification.',
            'The number of records is not evidence of need. VSO chose which reports to check, the choice leans towards cases that look relevant to VAP, and many records come from a few disclosing companies.',
        ],
        'count_fmt': 'T{q}: {n} records',
        'n_fmt': '{n} records',
        'q_h': 'Evidence questions and VAP v1.2',
        'q_intro': 'Clause references are to {spec} (SHA-256 {sha}). Candidate rows are in the {reg}.',
        'q_table': ('Label', 'Question', 'Records'),
        'v12': 'What VAP v1.2 makes auditable',
        'not_v12': 'Not in VAP v1.2',
        'cand': 'Related candidate work (unadopted)',
        'cand_none': 'None. This is outside VAP by design.',
        'cand_none_neutral': 'None.',
        'limits_ref': 'See also',
        'records': 'Records',
        'lib_h': 'Library',
        'relevance': 'Where VAP is relevant',
        'would_not': 'What VAP would not have done',
        'questions': 'Questions raised',
        'full': 'Full verification record, with checked claims and sources',
        'event': 'Event',
        'undisclosed': 'date not disclosed',
        'allegations': 'Allegations — untested',
        'excluded': 'Not listed, as on the verification records page: {items}.',
        'method_h': 'Method and interests',
        'method': ('VSO used AI tools including Anthropic’s Claude and OpenAI’s Codex to help classify records. Anthropic is a party '
                   'to, or its models are central in, {n} of these records ({ids}). The classification has not been reviewed '
                   'by anyone outside VSO. VSO develops VAP and has an interest in how these incidents are read; that is why '
                   'each question states what the current specification does not address.'),
    },
    'ja': {
        'url': '/incidents/library/ja/',
        'title': 'AI事件ライブラリとVAPの対応 | VSO — VeritasChain',
        'h1': 'AI事件ライブラリとVAPの対応',
        'eyebrow': 'VSO · 事件ライブラリ',
        'desc': ('VSO が検証したすべての AI 事件を区分と証拠の問いで整理し、VAP v1.2 で監査可能になること、'
                 'ならないこと、未採択の関連作業を示します。'),
        'intro': ('このライブラリは、事件検証記録のページに載せたすべての記録を一覧にし、それぞれが投げかけた証拠についての問いに対応づけています。'
                  '問いごとに、VAP v1.2 が監査可能・帰属可能にすること、現行の仕様が扱っていないこと、関連する候補作業（いずれも未採択）を示します。'
                  'これは読むための手引きです。何が検証されたかの典拠は事件検証記録であり、このページはどの事件についても VAP が使われていたことを仮定していません。'),
        'links_records': '事件検証記録',
        'data': '記録データ（JSON）',
        'map_data': '対応データ（JSON、CC BY 4.0）',
        'dataset_name': 'VSO AI事件ライブラリ：検証記録ごとの区分と証拠の問い',
        'read_h': 'このページの読み方',
        'read': [
            '区分と T1〜T13 のラベルは VSO の編集上の分類です。案内のためのもので、レジストリの欄、台帳の登録、VAP 仕様の識別子ではありません。',
            '1 件の記録が複数の問いにかかわることがあります。問いの割り当ては VSO による記録の読みであり、どの当事者についての認定でもありません。',
            '訴訟：裁判所が判断していない限り、事件で主張されている内容はすべて未検証の主張です。各記録はその法域の枠内でだけ扱います。',
            '記録に示す VAP との関連は設計上の推論であり、実装された機能ではありません。「VAP v1.2 にないこと」は現行の本文についての記述です。関連する候補作業は追えるように挙げていますが、いずれも採択されておらず、リリースの予定もありません。',
            '記録は事件検証記録に追加された時点でここにも加わります。両ページを生成する処理は、分類されていない記録があると失敗します。',
        ],
        'find_h': 'これまでの記録から見えること',
        'findings': [
            '記録はほぼ常に存在していました。大半の事件で、運営者、開発者、または影響を受けた当事者がログを持っており、それを使って経緯を再構成しています。',
            '外部から確かめられなかった点は繰り返し現れます。誰の記録だったか（{T1}）、見直しで全部見つかったか（{T2}）、何が対象でどこを観測していたか（{T3}）、要求・警報・是正が効いたか（{T4}）、有効な資格情報が認可を意味したか（{T5}）。',
            'VSO の読みでは、ここにある {n} 件のいずれも、VAP v1.2 の中核が検出の対象とするもの（記録を持つ当事者による、アンカー後のアンカー済み記録の省略や改変。INT-008）が争点になってはいません。記録が消された事件では、消したのは行為者自身で、消された記録はアンカーされていませんでした。したがって、これらの記録が必要性を示しているのは、まだ仕様にない部分についてです。',
            '件数は必要性の証拠ではありません。どの報道を検証するかは VSO が選んでおり、その選択は VAP に関係しそうな事件に偏ります。多くの記録は少数の企業の開示に由来します。',
        ],
        'count_fmt': 'T{q}：{n}件',
        'n_fmt': '{n}件',
        'q_h': '証拠の問いと VAP v1.2',
        'q_intro': '条項の参照先は {spec}（SHA-256 {sha}）です。候補の行は{reg}にあります。',
        'q_table': ('ラベル', '問い', '件数'),
        'v12': 'VAP v1.2 で監査可能になること',
        'not_v12': 'VAP v1.2 にないこと',
        'cand': '関連する候補作業（未採択）',
        'cand_none': 'ありません。設計上、VAP の外にあります。',
        'cand_none_neutral': 'ありません。',
        'limits_ref': 'あわせて参照',
        'records': '記録',
        'lib_h': 'ライブラリ',
        'relevance': 'VAP が関わる点',
        'would_not': 'VAPにできないこと',
        'questions': 'かかわる問い',
        'full': '検証した主張と情報源を含む検証記録の全文',
        'event': '発生',
        'undisclosed': '時期は非公表',
        'allegations': '主張（未検証）',
        'excluded': '事件検証記録のページと同じく、次のものは掲載していません：{items}。',
        'method_h': '方法と利害',
        'method': ('VSO は分類作業に Anthropic の Claude や OpenAI の Codex などの AI ツールを使っています。Anthropic は、これらの記録のうち {n} 件（{ids}）で'
                   '当事者であるか、そのモデルが記録の中心にあります。分類は VSO の外部の査読を受けていません。VSO は VAP を開発しており、'
                   'これらの事件がどう読まれるかに利害があります。各問いに現行の仕様が扱っていないことを示しているのはそのためです。'),
    },
}


def validate_map(vmap, records):
    """Every record must be classified once, into a known area, with known questions."""
    areas = {x['id'] for x in vmap['areas']}
    questions = {q['id'] for q in vmap['questions']}
    for q in vmap['questions']:
        for field in ('label', 'question', 'v12', 'not_v12'):
            assert q[field]['en'].strip() and q[field]['ja'].strip(), (q['id'], field)
        for row in q['candidates']:
            assert row in vmap['candidates'], (q['id'], 'unknown candidate row', row)
    missing = sorted(set(records) - set(vmap['records']))
    if missing:
        raise SystemExit('vap-map.json: records not classified (add an area and questions): ' + ', '.join(missing))
    unknown = sorted(set(vmap['records']) - set(records))
    if unknown:
        raise SystemExit('vap-map.json: classifies unknown records: ' + ', '.join(unknown))
    for rid, m in vmap['records'].items():
        assert m['area'] in areas, (rid, 'unknown area', m['area'])
        assert m['questions'], (rid, 'no questions')
        assert len(set(m['questions'])) == len(m['questions']), (rid, 'duplicate question')
        for q in m['questions']:
            assert q in questions, (rid, 'unknown question', q)


def library_page(lang, data, vmap, limits):
    t = LIB[lang]
    c = COMMON[lang]
    inc = INC[lang]
    alt = {code: LIB[code]['url'] for code in ('en', 'ja')}
    records = {r['id']: r for r in data['records']}
    qdefs = {q['id']: q for q in vmap['questions']}
    order = sorted(records.values(), key=lambda r: (r['verified'], r['id']), reverse=True)
    by_q = {q['id']: [r['id'] for r in order if q['id'] in vmap['records'][r['id']]['questions']] for q in vmap['questions']}
    limit_ids = {p['id'] for p in limits['patterns']}
    modified = max(data['as_of'], vmap['updated'])
    org = {'@type': 'Organization', '@id': SITE + '/#organization', 'name': 'VeritasChain Standards Organization (VSO)', 'url': SITE + '/'}
    page_id = SITE + t['url']
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', '@id': page_id, 'url': page_id, 'name': t['h1'], 'description': t['desc'],
         'inLanguage': lang, 'dateModified': modified, 'isPartOf': {'@type': 'WebSite', 'url': SITE + '/', 'name': org['name']},
         'publisher': org, 'license': 'https://creativecommons.org/licenses/by/4.0/',
         'isBasedOn': SITE + '/incidents/incidents.json',
         'breadcrumb': {'@id': page_id + '#breadcrumb'}, 'mainEntity': {'@id': page_id + '#records'}},
        {'@type': 'BreadcrumbList', '@id': page_id + '#breadcrumb', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'VeritasChain', 'item': SITE + ('/ja/' if lang == 'ja' else '/')},
            {'@type': 'ListItem', 'position': 2, 'name': INC[lang]['h1'], 'item': SITE + inc['url']},
            {'@type': 'ListItem', 'position': 3, 'name': t['h1'], 'item': page_id}]},
        {'@type': 'ItemList', '@id': page_id + '#records', 'name': t['lib_h'], 'numberOfItems': len(order),
         'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': r['title'][lang], 'url': SITE + record_url(lang, r['id'])}
                             for i, r in enumerate(order, 1)]},
        {'@type': 'Dataset', '@id': SITE + '/incidents/vap-map.json', 'name': t['dataset_name'], 'description': vmap['about'][lang],
         'url': page_id, 'inLanguage': lang, 'dateModified': vmap['updated'], 'creator': org,
         'license': 'https://creativecommons.org/licenses/by/4.0/', 'isBasedOn': SITE + '/incidents/incidents.json',
         'distribution': {'@type': 'DataDownload', 'encodingFormat': 'application/json', 'contentUrl': SITE + '/incidents/vap-map.json'}}]}

    def chip(qid, link=True):
        label = qdefs[qid]['label'][lang]
        if link:
            return f'<a class="chip" href="#{esc(qdefs[qid]["slug"])}" title="{esc(label)}">{esc(qid)}</a>'
        return f'<span class="chip" title="{esc(label)}">{esc(qid)}</span>'

    links = (f'<p><strong>{a(*c["review_page"])}</strong></p>\n'
             f'<p class="small">{a(t["links_records"], inc["url"])} · {a(t["data"], "/incidents/incidents.json")} · '
             f'{a(t["map_data"], "/incidents/vap-map.json")} · {a(*c["limits_page"])} · {a(*c["corrections"])}</p>\n')
    read = ''.join(f'<li>{esc(x)}</li>' for x in t['read'])
    counts = {qid: t['count_fmt'].format(q=qid[1:], n=len(by_q[qid])) for qid in ('T1', 'T2', 'T3', 'T4', 'T5')}
    findings = ''.join(f'<li>{esc(x.format(n=len(records), **counts))}</li>' for x in t['findings'])
    reg = vmap['register']
    spec = vmap['spec']
    q_intro = esc(t['q_intro']).format(spec=a(spec['label'], spec['url']), sha=esc(spec['sha256'][:8] + '…' + spec['sha256'][-4:]),
                                       reg=a(reg['label'][lang], reg['url']))
    head_row = ''.join(f'<th>{esc(x)}</th>' for x in t['q_table'])
    qtab = ''.join(f'<tr><td>{chip(q["id"])}</td><td><a href="#{esc(q["slug"])}">{esc(q["label"][lang])}</a></td>'
                   f'<td class="n">{len(by_q[q["id"]])}</td></tr>' for q in vmap['questions'])
    qitems = []
    for q in vmap['questions']:
        if q['candidates']:
            cand = ' · '.join(a(vmap['candidates'][row][lang], reg['url'] + '#' + vmap['candidates'][row]['anchor'])
                              for row in q['candidates'])
        else:
            cand = esc(t['cand_none'] if q['limits'] in ('attacker-run', 'people-procedure') else t['cand_none_neutral'])
        see = ''
        if q['limits']:
            assert q['limits'] in limit_ids, (q['id'], 'unknown limits pattern', q['limits'])
            sep = '：' if lang == 'ja' else ': '
            see = f'<p class="small">{t["limits_ref"]}{sep}{a(c["limits_page"][0], c["limits_page"][1] + "#" + q["limits"])}</p>'
        recs = ' '.join(f'<a class="chip" href="#lib-{esc(rid)}" title="{esc(records[rid]["title"][lang])}">{esc(rid)}</a>'
                        for rid in by_q[q['id']])
        example = f'<p>{authorization_link(lang)}</p>' if q['id'] == 'T5' else ''
        qitems.append(
            f'<li class="entry" id="{esc(q["slug"])}"><div class="meta">{esc(q["id"])} · '
            f'{esc(t["n_fmt"].format(n=len(by_q[q["id"]])))}</div>'
            f'<h2>{esc(q["label"][lang])}</h2><p>{esc(q["question"][lang])}</p>{example}'
            f'<h3>{t["v12"]}</h3><p>{esc(q["v12"][lang])}</p>'
            f'<h3>{t["not_v12"]}</h3><p>{esc(q["not_v12"][lang])}</p>'
            f'<h3>{t["cand"]}</h3><p>{cand}</p>{see}'
            f'<h3>{t["records"]}</h3><p>{recs}</p></li>')
    area_toc = []
    sections = []
    for area in vmap['areas']:
        members = [r for r in order if vmap['records'][r['id']]['area'] == area['id']]
        if not members:
            continue
        area_toc.append(f'<li><a href="#area-{esc(area["id"])}">{esc(area[lang])}</a> ({len(members)})</li>')
        items = []
        for r in members:
            m = vmap['records'][r['id']]
            event = t['undisclosed'] if r['event_date'] == 'undisclosed' else r['event_date']
            alleg = f' <span class="badge alleg">{t["allegations"]}</span>' if r.get('allegations') else ''
            body = ''
            if r.get('vap_relevance', {}).get(lang, '').strip():
                body += f'<h3>{t["relevance"]}</h3><p>{esc(r["vap_relevance"][lang])}</p>'
            body += f'<h3>{t["would_not"]}</h3><p>{esc(r["vap_would_not"][lang])}</p>'
            body += (f'<h3>{t["questions"]}</h3><p>'
                     + ' '.join(f'{chip(q)} {esc(qdefs[q]["label"][lang])}' for q in m['questions']) + '</p>')
            body += f'<p class="small">{a(t["full"], record_url(lang, r["id"]))}</p>'
            items.append(
                f'<li id="lib-{esc(r["id"])}" data-reveal><details><summary><span class="meta">{esc(r["id"])} · {t["event"]} {esc(event)} · '
                f'{esc(r["jurisdiction"][lang])}</span><span class="t">{esc(r["title"][lang])}</span>'
                f'<span class="chips">{"".join(chip(q, link=False) for q in m["questions"])}{alleg}</span></summary>'
                f'<div class="body">{body}</div></details></li>')
        sections.append(f'<section class="area" id="area-{esc(area["id"])}"><h2>{esc(area[lang])} ({len(members)})</h2>'
                        f'<ul class="lib">{"".join(items)}</ul></section>')
    fmt = '{r}（{n}件）' if lang == 'ja' else '{r} ({n})'
    excluded = ('、' if lang == 'ja' else ', ').join(
        fmt.format(r=inc['reasons'].get(x['reason'], x['reason']), n=x['count'])
        for x in data.get('excluded_counts', []) if x['count'])
    anthropic = [r['id'] for r in order if 'Anthropic' in (r.get('ai_provider_party') or [])]
    method = t['method'].format(n=len(anthropic), ids=('、' if lang == 'ja' else ', ').join(anthropic))
    body = (f'<main><div class="eyebrow">{t["eyebrow"]} · {max(data["as_of"], vmap["updated"])}</div><h1>{t["h1"]}</h1>'
            f'<p class="intro">{esc(t["intro"])}</p>' + links +
            f'<p><strong>{authorization_link(lang)}</strong></p>'
            f'<section class="box"><h3>{t["read_h"]}</h3><ul>{read}</ul></section>\n'
            f'<section class="box"><h2>{t["find_h"]}</h2><ol>{findings}</ol></section>\n'
            f'<h2 id="questions">{t["q_h"]}</h2><p class="small">{q_intro}</p>'
            f'<table class="qtab"><tr>{head_row}</tr>{qtab}</table>'
            f'<ol class="questions">{"".join(qitems)}</ol>\n'
            f'<h2 id="library">{t["lib_h"]} ({len(records)})</h2><ul class="toc" data-reveal>{"".join(area_toc)}</ul>'
            + ''.join(sections) +
            (f'<p class="small">{esc(t["excluded"].format(items=excluded))}</p>' if excluded else '') +
            f'<section class="box"><h3>{t["method_h"]}</h3><p>{esc(method)}</p></section>\n'
            + section_16(lang) + status(lang) + '</main>\n')
    assets = ('<link rel="stylesheet" href="/assets/css/incident-library-motion.css?v=20261121">\n'
              '<script defer src="/assets/js/site-motion.js?v=20261121"></script>\n')
    return (head(lang, t['title'], t['desc'], t['url'], alt, ld, LIB_STYLE, assets)
            + top(lang, alt, 'incident-library') + body + footer())


# ---------------------------------------------------------------- authorization

AUTH_URLS = {'en': '/incidents/authorization/', 'ja': '/incidents/authorization/ja/'}
AUTH_STYLE = (
    '.auth-guide{overflow-wrap:anywhere}.auth-guide h1{font-size:clamp(1.9rem,4.8vw,3.15rem);line-height:1.23}'
    '.auth-guide h1:lang(ja){line-height:1.45;font-size:clamp(1.6rem,6.9vw,3.15rem)}'
    '.auth-guide h1 span{display:inline-block}.auth-guide .box{background:#f2f7fd;border-color:#d2e0ee}'
    '.auth-guide :is(article,[id]){scroll-margin-top:110px}.auth-guide .jump-list{margin:24px 0;padding:0;list-style:none}'
    '.jump-list a{display:grid;grid-template-columns:2rem minmax(0,1fr) auto;align-items:center;gap:12px;'
    'padding:12px 4px;border-top:1px solid #d8d8de;text-decoration:none;color:#142844;line-height:1.5}'
    '.jump-list li:last-child a{border-bottom:1px solid #d8d8de}.jump-list a:hover{background:#f6f9fe}'
    '.jump-list strong{text-wrap:balance}.jump-list small,.auth-guide .topic{font-weight:600;font-variant-numeric:tabular-nums;color:#095eac}'
    '.jump-list span{font-size:.85rem;color:#465b74}.auth-guide article{padding:28px 0;border-top:1px solid #d8d8de}'
    '.auth-guide article h2{font-size:clamp(1.28rem,3.6vw,1.72rem);letter-spacing:-.02em}'
    '.auth-guide .refs{display:flex;flex-wrap:wrap;gap:4px 20px;font-size:.9rem}'
    '.auth-guide .review{display:grid;grid-template-columns:1fr 1fr;margin:20px 0;gap:12px}'
    '.auth-guide .review>div{padding:18px;background:#f5f5f7;border-radius:14px}.auth-guide .review h3{margin:0}'
    '.auth-guide blockquote{color:#173659}.auth-guide .review>div:last-child{background:#f0f6fd}'
    '.auth-guide .review p{margin-bottom:0}.auth-guide .topic{font-size:.87rem;letter-spacing:.02em}'
    '.auth-guide :focus-visible{outline:3px solid #0d65bc;outline-offset:3px}'
    '@media(max-width:700px){.auth-guide .review{grid-template-columns:1fr}.jump-list a{grid-template-columns:1.55rem 1fr;'
    'gap:4px 8px}.jump-list span{grid-column:2}.auth-guide section.box{padding:18px}}'
    '@media print{.auth-guide article{break-before:page}.auth-guide :is(.back,.jump-list){display:none}}'
)


def authorization_link(lang, rid=''):
    if rid:
        label = 'この事例で照合する資料' if lang == 'ja' else 'Evidence to compare for this case'
    else:
        label = 'どこまで許可されたかを調べる5事例と資料の依頼文' if lang == 'ja' else 'How to audit permissions in five cases, with sample evidence requests'
    return a(label, AUTH_URLS[lang] + ('#' + rid if rid else ''))


def authorization_page(lang, records, vmap, guide):
    def tr(en, ja):
        return ja if lang == 'ja' else en

    url = AUTH_URLS[lang]
    suffix = 'ja/' if lang == 'ja' else ''
    title = tr('How to audit AI agent permissions and human access in five cases | VSO',
               'AIエージェントと人の権限をどう監査するか｜5事例と照会文例 | VSO')
    desc = tr('Compare approved scope with actual actions in five public records. See what remains unknown and which evidence to request about access, signing and monitoring.',
              '承認された範囲と実際の操作を、WorkOS、サンノゼ市、Discord、Binance、OpenAIの公表資料や報道から検討します。確認できない点、突き合わせる記録、資料の依頼文を5事例で紹介します。')
    h1 = tr('Who approved this action, and what actually happened?', '誰が何を許可し、実際に何が起きたか')
    intro = tr('Start with one action. Find the approval in force at the time, then compare the requested action with a record from the system that processed it. If that record is missing, the outcome may still be unknown.',
               'まず、ひとつの操作に絞ります。その時点で有効だった承認内容を調べ、依頼された操作と処理先の記録を突き合わせます。処理先の記録がなければ、結果は不明なままかもしれません。')
    page_heading = esc(h1)
    if lang == 'ja':
        first, second = h1.split('、', 1)
        page_heading = f'<span>{esc(first)}、</span><span>{esc(second)}</span>'
    t5 = next(q for q in vmap['questions'] if q['id'] == 'T5')
    scope_url = LIB[lang]['url'] + '#' + t5['slug']
    lab = a(tr('Try the purchase order exercise', '発注と台帳を見比べる'), '/evidence-lab/' + suffix)
    sheet = a(tr('Blank observation worksheet (CSV)', '観測範囲シート・空欄版（CSV）'),
              f'/downloads/practical-templates/observation-scope-{lang}-blank.csv')
    contents, articles = [], []
    for number, (rid, case) in enumerate(guide['studies'].items(), 1):
        if 'T5' not in vmap['records'][rid]['questions']:
            raise ValueError(f'{rid}: review the authorization guide after reclassification')
        allowed = {s['url'] for s in records[rid]['sources']}
        if not case['sources'] or any(s['url'] not in allowed for s in case['sources']):
            raise ValueError(f'{rid}: authorization guide citations must belong to this record')
        refs = ''.join(a(s[lang], s['url']) for s in case['sources'])
        record = a(tr('Full record and history', '元の記録・更新履歴'), record_url(lang, rid))
        heading, topic = esc(case['title'][lang]), esc(case['topic'])
        contents.append(f'<li><a href="#{esc(rid)}"><small>{number:02d}</small><strong>{heading}</strong>'
                        f'<span>{topic} ↓</span></a></li>')
        articles.append(
            f'<article id="{esc(rid)}"><p class="topic">{number:02d}　{topic} · {esc(rid)}</p>'
            f'<h2>{heading}</h2><h3>{tr("Public account", "公表資料・報道")}</h3>'
            f'<p>{esc(case["report"][lang])}</p><p class="refs">{refs}{record}</p>'
            f'<div class="review"><div><h3>{tr("Limits of the evidence", "この記録の限界")}</h3>'
            f'<p>{esc(case["limit"][lang])}</p></div>'
            f'<div><h3>{tr("What VSO would check", "VSOが提案する照合方法")}</h3>'
            f'<p>{esc(case["check"][lang])}</p></div></div>'
            f'<h3>{tr("Sample request for your own review", "自社の確認に使う依頼文例")}</h3>'
            f'<blockquote>{esc(case["ask"][lang])}</blockquote>'
            f'<p class="back small">{a(tr("Back to five questions", "5つの問いに戻る"), "#questions")}</p></article>')
    labels = tr('VSO selected five public records under its editorial tag T5. They include human actions and automated decisions. The questions and sample requests are VSO suggestions. They do not establish wrongdoing or use of VAP.',
                'VSOの編集上の分類T5から、人の操作や自動判定を含む5件を選びました。照合方法や依頼文はVSOの提案です。不正の認定やVAPの導入を示すものではありません。')
    privacy = tr('Use these examples only for records you are entitled to review. Ask for the minimum needed and exclude credentials and personal information.',
                 '確認権限のある範囲に限り、必要最小限の資料を依頼してください。認証情報や個人情報は含めません。')
    practice = tr('The system logged a block. Does the ledger agree?', '「ブロック」の判定と台帳は一致するか')
    lab_intro = tr('Compare three attempts to send the same purchase order in the Interactive Evidence Lab. This separate exercise uses synthetic data and does not recreate any incident.',
                   'Interactive Evidence Labで発注の3試行を比較できます。合成データを使う独立した演習です。上記の事例を再現したものではありません。')
    limits = tr('VSO’s own CI runs and external reviews are distinct.',
                'VSOの自社CIと外部レビューは区別します。')
    date = guide['reviewed']
    ld = {'@context': 'https://schema.org', '@type': 'WebPage', 'name': h1, 'description': desc,
          'url': SITE + url, 'dateModified': date, 'inLanguage': lang,
          'publisher': {'@type': 'Organization', 'name': 'VeritasChain Standards Organization (VSO)'}}
    body = (
        f'<main class="auth-guide"><div class="eyebrow">VSO · {tr("AUTHORIZATION", "権限の監査")} · {esc(date)}</div>'
        f'<h1>{page_heading}</h1><p class="intro">{intro}</p><p class="refs">{lab}{sheet}</p>'
        f'<ol class="jump-list" id="questions">{"".join(contents)}</ol>'
        f'<p class="small">{labels} {a(tr("All T5 records", "T5の記録一覧"), scope_url)}</p>'
        f'<p class="small">{privacy}</p>{"".join(articles)}'
        f'<section class="box"><h2>{practice}</h2><p>{lab_intro}</p><p class="refs">{lab}{sheet}</p></section>'
        f'<p class="small">{limits}</p><p class="refs">{a(*COMMON[lang]["records_page"])}'
        f'{a(*COMMON[lang]["limits_page"])}{a(*COMMON[lang]["corrections"])}</p></main>\n')
    return head(lang, title, desc, url, AUTH_URLS, ld, AUTH_STYLE) + top(lang, AUTH_URLS) + body + footer()


# ---------------------------------------------------------------- limits

LIM = {
    'en': {
        'url': '/vap/limits/',
        'title': 'What VAP does not do | VAP — VeritasChain',
        'h1': 'What VAP does not do',
        'eyebrow': 'VAP · LIMITS',
        'desc': ('Limits of the VAP metaframework, set out by the patterns that recur in VSO’s verified AI incident '
                 'records, with the specification clauses behind each.'),
        'intro': ('VSO checks reported AI incidents against primary sources where it can, and otherwise against reliable reporting, before writing about them. The same patterns '
                  'recur, and in most of them VAP has a limited role or none. This page sets those limits out pattern by '
                  'pattern, with the clauses of VAP v1.2 that state them. It does not say what VAP would have done in any incident.'),
        'basis': 'Basis in the specification',
        'examples': 'Verified examples',
        'illustration': 'Synthetic illustration — not an incident finding',
    },
    'ja': {
        'url': '/vap/limits/ja/',
        'title': 'VAPにできないこと | VAP — VeritasChain',
        'h1': 'VAPにできないこと',
        'eyebrow': 'VAP · 限界',
        'desc': ('VSO が検証した AI 事件の記録で繰り返し現れるパターンごとに、VAP メタフレームワークの限界と、'
                 'その根拠となる仕様の条項をまとめています。'),
        'intro': ('VSO は、報じられた AI 事件を、一次情報（取得できない場合は信頼できる報道）と照合してから扱っています。そこでは同じパターンが繰り返し現れ、'
                  'その多くで VAP の役割は限られているか、まったくありません。このページは、その限界をパターンごとに、'
                  '根拠となる VAP v1.2 の条項とともに示します。どの事件についても、VAP の効果を仮定して述べるものではありません。'),
        'basis': '仕様上の根拠',
        'examples': '検証済みの例',
        'illustration': '架空の説明例 — 実際の事件の認定ではありません',
    },
}


def limits_page(lang, limits, records):
    t = LIM[lang]
    c = COMMON[lang]
    alt = {code: LIM[code]['url'] for code in ('en', 'ja')}
    ld = {'@context': 'https://schema.org', '@type': 'WebPage', 'name': t['h1'], 'description': t['desc'],
          'url': SITE + t['url'], 'inLanguage': lang, 'dateModified': limits['updated'],
          'publisher': {'@type': 'Organization', 'name': 'VeritasChain Standards Organization (VSO)'}}
    decl = f'<section class="box"><h3>{c["decl_vs"]}</h3><blockquote lang="en">{esc(DECLARATION)}</blockquote>'
    if lang == 'ja':
        decl += f'<p class="small">{c["ref_tr"]}：{esc(DECLARATION_JA)}</p>'
    decl += '</section>\n'
    items = []
    for p in limits['patterns']:
        ex = ''
        if p['examples']:
            lis = ''.join(
                f'<li>{a(e["record"] + " " + records[e["record"]]["title"][lang], record_url(lang, e["record"]))} — {esc(e[lang])}</li>'
                for e in p['examples'])
            ex = f'<h3>{t["examples"]}</h3><ul class="src">{lis}</ul>'
        if p.get('illustration'):
            ex += f'<h3>{t["illustration"]}</h3><p>{esc(p["illustration"][lang])}</p>'
        items.append(f'<li class="entry" id="{esc(p["id"])}"><h2>{esc(p["title"][lang])}</h2><p>{esc(p["text"][lang])}</p>'
                     f'<p class="small">{t["basis"]}：{esc(p["basis"][lang])}</p>{ex}</li>'
                     if lang == 'ja' else
                     f'<li class="entry" id="{esc(p["id"])}"><h2>{esc(p["title"][lang])}</h2><p>{esc(p["text"][lang])}</p>'
                     f'<p class="small">{t["basis"]}: {esc(p["basis"][lang])}</p>{ex}</li>')
    spec = limits['spec']
    body = (f'<main><div class="eyebrow">{t["eyebrow"]} · {limits["updated"]}</div><h1>{t["h1"]}</h1>'
            f'<p class="intro">{esc(t["intro"])}</p>'
            f'<p class="small">{a(spec["label"], spec["url"])} · {a(*c["records_page"])} · {a(*c["library_page"])} · {a(*c["corrections"])}</p>\n'
            + decl + f'<ol class="patterns">{"".join(items)}</ol>\n' + section_16(lang) + status(lang) + '</main>\n')
    return head(lang, t['title'], t['desc'], t['url'], alt, ld) + top(lang, alt) + body + footer()


def write(rel, text, check=False):
    path = ROOT / rel.strip('/') / 'index.html'
    expected = apply_csp(text, path)
    if check:
        if not path.exists() or path.read_text(encoding='utf-8') != expected:
            raise SystemExit(f'Stale generated page: {path.relative_to(ROOT)}; run python3 scripts/build_incidents.py')
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(expected, encoding='utf-8')
    return path.relative_to(ROOT)


def prune_records(expected, check=False):
    """A record removed from incidents.json must not leave its page behind."""
    base = ROOT / RECORDS.strip('/')
    for path in sorted(base.iterdir()) if base.exists() else []:
        if path.name not in expected:
            if check:
                raise SystemExit(f'Stale record page: {path.relative_to(ROOT)}; run python3 scripts/build_incidents.py')
            shutil.rmtree(path) if path.is_dir() else path.unlink()


def sync_sitemap(data, records, check=False):
    """Keep the sitemap entries of the record pages, and the dates of the lists, in step with the data."""
    path = ROOT / 'sitemap.xml'
    root = ET.parse(path).getroot()
    loc = lambda entry: entry.findtext(f'{{{NS}}}loc')
    for entry in root.findall(f'{{{NS}}}url'):
        if loc(entry).startswith(SITE + RECORDS):
            root.remove(entry)
    lists = {SITE + x[lang]['url'] for x in (INC, LIB) for lang in ('en', 'ja')}
    position = None
    for index, entry in enumerate(root):
        if loc(entry) in lists:
            modified = entry.find(f'{{{NS}}}lastmod')
            modified.text = max(modified.text, data['as_of'])
        if loc(entry) == SITE + INC['ja']['url']:
            position = index + 1
    if position is None:
        raise ValueError('The incident list is missing from sitemap.xml')
    for r in records:
        urls = {code: SITE + record_url(code, r['id']) for code in ('en', 'ja')}
        for lang in ('en', 'ja'):
            entry = ET.Element(f'{{{NS}}}url')
            ET.SubElement(entry, f'{{{NS}}}loc').text = urls[lang]
            ET.SubElement(entry, f'{{{NS}}}lastmod').text = record_modified(r)
            for code, href in {**urls, 'x-default': urls['en']}.items():
                ET.SubElement(entry, f'{{{XHTML}}}link', {'rel': 'alternate', 'hreflang': code, 'href': href})
            root.insert(position, entry)
            position += 1
    ET.indent(root, space='  ')
    expected = ET.tostring(root, encoding='utf-8', xml_declaration=True)
    if check:
        if path.read_bytes() != expected:
            raise SystemExit('Stale incident entries: sitemap.xml; run python3 scripts/build_incidents.py')
    else:
        path.write_bytes(expected)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Check generated pages without writing them')
    args = parser.parse_args()
    data = json.loads(INCIDENTS.read_text(encoding='utf-8'))
    vmap = json.loads(VAP_MAP.read_text(encoding='utf-8'))
    limits = json.loads(LIMITS.read_text(encoding='utf-8'))
    ids = validate_incidents(data)
    validate_registrations(data, json.loads(LEDGER_13.read_text(encoding='utf-8')))
    records = {r['id']: r for r in data['records']}
    validate_map(vmap, records)
    for p in limits['patterns']:
        for e in p['examples']:
            if e['record'] not in ids:
                sys.exit(f'limits.json: pattern {p["id"]} cites unknown record {e["record"]}')
    guide = json.loads(STUDIES.read_text(encoding='utf-8'))
    out = [write(AUTH_URLS[lang], authorization_page(lang, records, vmap, guide), args.check) for lang in ('en', 'ja')]
    out += [write(INC[lang]['url'], incidents_page(lang, data), args.check) for lang in ('en', 'ja')]
    out += [write(LIB[lang]['url'], library_page(lang, data, vmap, limits), args.check) for lang in ('en', 'ja')]
    out += [write(LIM[lang]['url'], limits_page(lang, limits, records), args.check) for lang in ('en', 'ja')]
    ordered = sorted(data['records'], key=lambda r: (r['verified'], r['id']), reverse=True)
    for r in ordered:
        for lang in ('en', 'ja'):
            write(record_url(lang, r['id']), record_page(lang, r, ordered, vmap, guide['studies']), args.check)
    prune_records({r['id'].lower() for r in ordered}, args.check)
    sync_sitemap(data, ordered, args.check)
    print(('Checked ' if args.check else 'Wrote ') + ', '.join(str(p) for p in out) + f' and {2 * len(ids)} record pages ({len(ids)} records)')


if __name__ == '__main__':
    main()
