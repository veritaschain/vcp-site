#!/usr/bin/env python3
"""Build the English, Japanese and Chinese corrections pages from corrections.json.

vso/corrections/corrections.json is the only source. Edit it, then run:
    python3 scripts/build_corrections.py
Entries are append-only records: correct an entry by adding a new one.
"""
import html
import json
from pathlib import Path

from editorial_header import HEADER_ASSETS, editorial_header
from site_security import apply_csp

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'vso' / 'corrections' / 'corrections.json'
BASE = 'https://veritaschain.org/vso/corrections/'

STYLE = ('*{box-sizing:border-box}html{color-scheme:light}body{margin:0;background:#ffffff;color:#303033;'
         'font-family:system-ui,-apple-system,sans-serif;line-height:1.85}a{color:#005db3;overflow-wrap:anywhere}'
         'a:hover{color:#003e76}header,main,footer{max-width:960px;margin:auto;padding:28px 24px}header{display:flex;'
         'flex-wrap:wrap;justify-content:space-between;gap:18px;border-bottom:1px solid #d8d8de}nav{display:flex;'
         'gap:18px;flex-wrap:wrap}main{padding-top:48px;padding-bottom:56px}h1,h2{color:#1d1d1f;line-height:1.45}'
         'h1{font-size:clamp(2.1rem,5vw,3.75rem);letter-spacing:-.02em;margin:18px 0 24px}h2{font-size:1.15rem;'
         'margin:0 0 6px}p{margin:10px 0}.eyebrow{color:#0064be;font-size:.9rem;letter-spacing:.06em}'
         '.intro{font-size:1.05rem;color:#3a3a3e}ol{list-style:none;padding:0;margin:32px 0 0}'
         'li.entry{margin:0 0 18px;padding:20px 22px;border:1px solid #d8d8de;border-radius:14px;background:#fafafa}'
         '.date{color:#754b10;font-size:.85rem}.records{font-size:.9rem;color:#545459}.records a{margin-right:14px}'
         'footer{border-top:1px solid #d8d8de;font-size:.9rem}')

TEXT = {
    'en': {
        'url': BASE,
        'title': 'Corrections log | VCP / VSO — VeritasChain',
        'h1': 'Corrections log',
        'desc': 'Dated corrections to VSO specifications, repository READMEs and veritaschain.org, newest first, each linked to its change record.',
        'eyebrow': 'VCP / VSO · CORRECTIONS',
        'intro': ('VSO corrects its public statements by adding dated records rather than silently rewriting them. '
                  'This page lists corrections to the specifications, repository READMEs and this website, newest first. '
                  'Each entry links to its change record. Dated announcements and blog posts are kept as records of what '
                  'was published at the time; where they are affected, they carry a note.'),
        'records': 'Records:',
        'back': 'VSO announcements',
        'updated': 'Last updated',
        'home': '/#news-container',
        'langname': 'English',
    },
    'ja': {
        'url': BASE + 'ja/',
        'title': '訂正記録 | VCP / VSO — VeritasChain',
        'h1': '訂正記録',
        'desc': 'VSOの仕様、リポジトリのREADME、veritaschain.orgに対する日付入りの訂正を新しい順に掲載し、それぞれの変更記録にリンクしています。',
        'eyebrow': 'VCP / VSO · 訂正記録',
        'intro': ('VSOは、公開した記述を黙って書き換えず、日付入りの記録を追加して訂正します。'
                  'このページは、仕様、リポジトリのREADME、本サイトに対する訂正を新しい順に掲載します。'
                  '各項目は変更記録にリンクしています。日付入りのお知らせとブログ記事は公開当時の記録として残し、'
                  '影響を受けるものには注記を付けています。'),
        'records': '記録：',
        'back': 'VSOのお知らせ',
        'updated': '最終更新',
        'home': '/ja/#news-container',
        'langname': '日本語',
    },
    'zh': {
        'url': BASE + 'zh/',
        'html_lang': 'zh-CN',
        'title': '更正记录 | VCP / VSO — VeritasChain',
        'h1': '更正记录',
        'desc': '按日期从新到旧列出VSO规范、仓库README和veritaschain.org的更正，并提供各项更改记录的链接。',
        'eyebrow': 'VCP / VSO · 更正记录',
        'intro': ('VSO以新增日期记录的方式更正公开表述，而不悄然改写历史。'
                  '本页按日期从新到旧列出规范、仓库README和网站的更正，并链接至各项更改记录。'
                  '带日期的公告和博客文章保留为当时的记录；受影响的内容附有说明。'
                  '既有记录的中文译文于2026年11月1日补充，原始更正日期不变。'),
        'records': '记录：',
        'back': 'VSO公告',
        'updated': '最近更新',
        'home': '/zh/#news-container',
        'langname': '简体中文',
    },
}


def esc(value):
    return html.escape(value, quote=True)


def page(lang, data):
    t = TEXT[lang]
    policy = {'en': 'Editorial policy', 'ja': '編集方針', 'zh': '编辑方针'}[lang]
    policy_url = '/vso/editorial/' + ('' if lang == 'en' else lang + '/')
    html_lang = t.get('html_lang', lang)
    alternates = ''.join(
        f'<link rel="alternate" hreflang="{TEXT[code].get("html_lang", code)}" href="{TEXT[code]["url"]}">'
        for code in TEXT)
    alternates += f'<link rel="alternate" hreflang="x-default" href="{TEXT["en"]["url"]}">'
    nav = ''.join(
        f'<a href="{TEXT[code]["url"]}" lang="{TEXT[code].get("html_lang", code)}"' + (' aria-current="page"' if code == lang else '') +
        f'>{TEXT[code]["langname"]}</a>' for code in TEXT)
    ld = json.dumps({
        '@context': 'https://schema.org', '@type': 'WebPage', 'name': t['h1'], 'description': t['desc'],
        'url': t['url'], 'inLanguage': html_lang, 'dateModified': data['updated'],
        'publisher': {'@type': 'Organization', 'name': 'VeritasChain Standards Organization (VSO)'},
    }, ensure_ascii=False)
    items = []
    for entry in data['entries']:
        body = entry[lang]
        records = ' '.join(f'<a href="{esc(url)}">{esc(label)}</a>' for label, url in body.get('records', entry['records']))
        items.append(
            f'<li class="entry"><div class="date"><time datetime="{entry["date"]}">{entry["date"]}</time></div>'
            f'<h2>{esc(body["title"])}</h2><p>{esc(body["text"])}</p>'
            f'<p class="records">{t["records"]} {records}</p></li>')
    return (
        '<!DOCTYPE html>\n'
        f'<html lang="{html_lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f'<title>{esc(t["title"])}</title>\n'
        f'<meta name="description" content="{esc(t["desc"])}">\n'
        f'<meta property="og:title" content="{esc(t["title"])}">\n'
        f'<meta property="og:description" content="{esc(t["desc"])}">\n'
        f'<meta property="og:url" content="{t["url"]}">\n'
        '<meta property="og:type" content="website">\n'
        '<meta property="og:image" content="https://veritaschain.org/assets/OGP.png">\n'
        '<meta name="twitter:card" content="summary_large_image">\n'
        f'<meta name="twitter:title" content="{esc(t["title"])}">\n'
        f'<meta name="twitter:description" content="{esc(t["desc"])}">\n'
        '<meta name="twitter:image" content="https://veritaschain.org/assets/OGP.png">\n'
        f'<link rel="canonical" href="{t["url"]}">\n{alternates}\n'
        f'<link rel="icon" href="/favicon.ico"><style>{STYLE}</style>\n'
        f'<script type="application/ld+json">{ld}</script><script defer src="/assets/js/analytics.js?v=20261103"></script><link rel="stylesheet" href="/assets/css/interior.css">{HEADER_ASSETS}</head>\n'
        f'<body>{editorial_header(lang)}<header class="vso-context-bar"><a href="{t["home"]}">{t["back"]}</a><nav aria-label="Language">{nav}</nav></header>\n'
        f'<main><div class="eyebrow">{t["eyebrow"]} · {t["updated"]} <time datetime="{data["updated"]}">{data["updated"]}</time></div>'
        f'<h1>{t["h1"]}</h1><p class="intro">{esc(t["intro"])}</p>\n'
        f'<ol>{"".join(items)}</ol></main>\n'
        f'<footer>VeritasChain Standards Organization (VSO) · <a href="{policy_url}">{policy}</a><br><a href="mailto:standards@veritaschain.org">standards@veritaschain.org</a></footer>'
        '</body></html>\n')


def main():
    data = json.loads(SRC.read_text(encoding='utf-8'))
    for lang in TEXT:
        directory = ROOT / 'vso' / 'corrections'
        if lang != 'en':
            directory /= lang
        directory.mkdir(parents=True, exist_ok=True)
        output = directory / 'index.html'
        output.write_text(apply_csp(page(lang, data), output), encoding='utf-8')
        print(f'Wrote {output.relative_to(ROOT)} ({len(data["entries"])} entries)')


if __name__ == '__main__':
    main()
