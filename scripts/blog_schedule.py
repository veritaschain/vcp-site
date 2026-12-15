#!/usr/bin/env python3
"""Validate, preview and prepare ONE due blog post; never push or deploy.

Scheduled source files live below maintenance/ (excluded from GitHub Pages).
Publication requires the normal reviewed PR, CI, merge and public verification.
See maintenance/blog-60-20261204/README.md for the transaction and clock rules.
"""
from __future__ import annotations

import argparse
import contextlib
import copy
from datetime import date, datetime, time, timedelta, timezone
import fcntl
import hashlib
import html
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import urlsplit, unquote
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
QUEUE = Path('maintenance/blog-60-20261204')
ORIGIN = 'https://veritaschain.org'
JST = ZoneInfo('Asia/Tokyo')
EXPECTED_COUNT = 60
SLUG = re.compile(r'[a-z0-9]+(?:-[a-z0-9]+)*\Z')
HEX = re.compile(r'[0-9a-f]{64}\Z')
STATUS = ('本記事はVSOによる実務上の考察です。実験的拡張・候補案は未採択であり、'
          '本サイトで扱うVAP研究実装の独立した第三者による再現は未成立です。自社CIの成功と独立再現は別の状態です。'
          'mainの変更は固定配布物に自動反映されません。記録の検証は、実世界の事実、'
          'AIの判断の正しさ、安全性、法令適合、保険での受理を保証しません。')
ARTICLE_FIELDS = {'id', 'title', 'slug', 'description', 'cluster', 'intent', 'body_html',
                  'sources', 'related', 'cover_alt', 'cover_file', 'reviewed_at', 'status_note'}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode()


def unique_object(pairs):
    value = {}
    for key, item in pairs:
        require(key not in value, 'Duplicate JSON key: ' + key)
        value[key] = item
    return value


def read_json(path):
    return json.loads(path.read_bytes(), object_pairs_hook=unique_object,
                      parse_constant=lambda value: (_ for _ in ()).throw(ValueError('Non-finite JSON number: ' + value)))


def aware(value):
    require(isinstance(value, str), 'Timestamp must be an ISO string with an offset')
    result = datetime.fromisoformat(value.replace('Z', '+00:00'))
    require(result.tzinfo is not None and result.utcoffset() is not None, 'Timestamp requires an explicit offset')
    return result.astimezone(JST)


def real_now():
    return datetime.now(timezone.utc).astimezone(JST)


def mutation_time(requested):
    actual = real_now()
    require(abs((requested - actual).total_seconds()) <= 5,
            'Future --now or stale/backdated --now cannot authorize a publication mutation')
    # A small clock tolerance never advances a deadline or backdates a release.
    return actual


def atomic_write(path, data):
    """Replace one file only after its sibling temporary file is fully written.

    This protects existing bytes from partial writes, not a crash-atomic
    multi-file transaction. The preparation backup remains the recovery source.
    """
    fd, temporary = tempfile.mkstemp(prefix='.blog-schedule-', suffix='.tmp', dir=path.parent)
    temporary = Path(temporary)
    try:
        os.fchmod(fd, path.stat().st_mode & 0o777 if path.exists() else 0o644)
        remaining = memoryview(data)
        while remaining:
            written = os.write(fd, remaining)
            if written <= 0:
                raise OSError('No progress while writing publication temporary file')
            remaining = remaining[written:]
        os.fsync(fd)
        os.close(fd); fd = None
        os.replace(temporary, path)
    finally:
        if fd is not None:
            os.close(fd)
        temporary.unlink(missing_ok=True)


def safe_child(base, relative):
    require(isinstance(relative, str) and relative and not Path(relative).is_absolute(), 'Relative path required')
    require('..' not in Path(relative).parts and '\\' not in relative, 'Unsafe path: ' + relative)
    target = base / relative
    require(target.resolve().is_relative_to(base.resolve()), 'Path escapes its permitted directory: ' + relative)
    for parent in (target, *target.parents):
        if parent == base.parent:
            break
        require(not parent.is_symlink(), 'Symlinks are not permitted: ' + relative)
    return target


def validate_url(value, local=False):
    require(isinstance(value, str) and value.strip() == value and not re.search(r'[\x00-\x20\\]', value), 'Invalid link URL')
    parsed = urlsplit(value)
    if local:
        require(value.startswith('/') and not value.startswith('//') and not parsed.netloc,
                'Related links must be site-relative')
        require('..' not in Path(unquote(parsed.path)).parts, 'Related path escapes site')
    else:
        require(parsed.scheme == 'https' and parsed.netloc and not parsed.username and not parsed.password,
                'Source links must use HTTPS without credentials')


class BodyValidator(HTMLParser):
    tags = set('p h2 h3 h4 ul ol li strong em b i code pre blockquote table thead tbody tfoot tr th td caption details summary div section a br hr dl dt dd sup sub span'.split())
    attrs = set('id class href title aria-label role scope colspan rowspan lang'.split())
    void = {'br', 'hr'}

    def __init__(self, body):
        super().__init__(convert_charrefs=True)
        self.stack = []; self.ids = set(); self.text = []; self.links = []
        self.feed(body); self.close()
        require(not self.stack, 'Unclosed body element: ' + ','.join(self.stack))
        require(len(''.join(self.text).strip()) >= 200, 'Article body is incomplete (fewer than 200 text characters)')

    def handle_starttag(self, tag, attrs):
        require(tag in self.tags, 'Unsupported article element: ' + tag)
        names = [name for name, _ in attrs]
        require(len(names) == len(set(names)), 'Duplicate HTML attribute')
        for name, value in attrs:
            require(name in self.attrs and value is not None, 'Unsupported article attribute: ' + name)
            require(not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', value), 'Control character in HTML attribute')
            if name == 'href':
                require(tag == 'a', 'href is permitted only on a link')
                if value.startswith('#'):
                    require(bool(re.fullmatch(r'#[a-z][a-z0-9-]*', value)), 'Invalid fragment')
                else:
                    validate_url(value, local=value.startswith('/'))
                self.links.append(value)
            if name == 'id':
                require(re.fullmatch(r'[a-z][a-z0-9-]*', value) and value not in self.ids
                        and value not in {'main', 'sources', 'related', 'status'}, 'Duplicate/reserved/invalid body ID')
                self.ids.add(value)
        if tag not in self.void:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        require(tag in self.void, 'Only void tags may self-close')
        self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        require(self.stack and self.stack[-1] == tag, 'Mismatched closing element: ' + tag)
        self.stack.pop()

    def handle_data(self, value):
        self.text.append(value)

    def handle_decl(self, value):
        raise ValueError('Document declarations are not allowed in body_html')


def validate_cover(path):
    data = path.read_bytes()
    require(0 < len(data) <= 3_000_000, 'Cover is missing or over 3 MB')
    if path.suffix == '.png':
        require(data.startswith(b'\x89PNG\r\n\x1a\n'), 'Invalid PNG cover')
    elif path.suffix == '.webp':
        require(data.startswith(b'RIFF') and data[8:12] == b'WEBP', 'Invalid WebP cover')
    elif path.suffix == '.svg':
        require(b'<!DOCTYPE' not in data.upper() and b'<!ENTITY' not in data.upper(), 'SVG declarations forbidden')
        root = ET.fromstring(data)
        require(root.tag == '{http://www.w3.org/2000/svg}svg', 'SVG namespace/root required')
        allowed = set('svg g defs linearGradient radialGradient stop rect circle ellipse line path polygon polyline text tspan title desc clipPath'.split())
        for element in root.iter():
            require(element.tag.rsplit('}', 1)[-1] in allowed, 'Active/unsupported SVG element')
            for name, value in element.attrib.items():
                require(not name.lower().startswith('on') and name.rsplit('}', 1)[-1] not in {'href', 'src'}, 'Active SVG attribute')
                require('javascript:' not in value.lower() and '@import' not in value.lower()
                        and not re.search(r'url\(\s*[\"\x27]?(?!#)', value, re.I), 'External SVG resource forbidden')
    else:
        raise ValueError('Cover must be .webp, .png or safe .svg')
    return data


def validate_article(path, root):
    article = read_json(path)
    require(type(article) is dict, 'Article must be a JSON object')
    require(set(article) <= ARTICLE_FIELDS, 'Unknown article field(s): ' + str(set(article) - ARTICLE_FIELDS))
    for key in ARTICLE_FIELDS - {'status_note', 'sources', 'related'}:
        require(isinstance(article.get(key), str) and article[key].strip(), 'Missing/non-string article field: ' + key)
    require(re.fullmatch(r'post-\d{3}', article['id']), 'ID must be post-NNN')
    require(SLUG.fullmatch(article['slug']), 'Unsafe slug')
    require('<' not in article['title'] and '\n' not in article['title'], 'Invalid title')
    require(len(article['title']) <= 160 and len(article['description']) <= 300, 'Title/description too long')
    require(date.fromisoformat(article['reviewed_at']).isoformat() == article['reviewed_at'], 'Review date must be YYYY-MM-DD')
    if 'status_note' in article:
        require(isinstance(article['status_note'], str), 'status_note must be a string')
    body = BodyValidator(article['body_html'])
    for fragment in [x[1:] for x in body.links if x.startswith('#')]:
        require(fragment in body.ids, 'Missing body fragment: ' + fragment)
    for key, label, local in [('sources', 'title', False), ('related', 'label', True)]:
        rows = article.get(key)
        require(type(rows) is list and rows, key + ' must be a nonempty array')
        for row in rows:
            require(type(row) is dict and set(row) == {label, 'url'}, 'Invalid ' + key + ' entry')
            require(isinstance(row[label], str) and row[label].strip(), 'Empty link label')
            validate_url(row['url'], local=local)
    for url in [r['url'] for r in article['related']] + [x for x in body.links if x.startswith('/')]:
        target = safe_child(root, unquote(urlsplit(url).path).lstrip('/') or 'index.html')
        if target.is_dir():
            target /= 'index.html'
        require(target.is_file(), 'Missing internal target: ' + url)
    require(re.fullmatch(r'[A-Za-z0-9_-]+\.(webp|png|svg)', article['cover_file']), 'Cover must be a safe filename in the article directory')
    cover = safe_child(path.parent, article['cover_file'])
    validate_cover(cover)
    return article, cover


def load_queue(root=ROOT, count=EXPECTED_COUNT):
    base = root / QUEUE
    manifest = read_json(base / 'manifest.json')
    require(type(manifest) is dict and set(manifest) == {'schema_version', 'timezone', 'articles'}, 'Invalid manifest fields')
    require(type(manifest['schema_version']) is int and manifest['schema_version'] == 1, 'Unsupported manifest')
    require(manifest['timezone'] == 'Asia/Tokyo', 'Queue timezone must be Asia/Tokyo')
    rows = manifest['articles']
    require(type(rows) is list and len(rows) == count, f'Expected exactly {count} articles')
    ids = set(); slugs = set(); titles = set(); bodies = set(); dates = []; result = []
    for row in rows:
        require(type(row) is dict and set(row) == {'id', 'file', 'scheduled_at', 'content_sha256', 'cover_sha256'}, 'Invalid manifest row')
        for field in ('content_sha256', 'cover_sha256'):
            require(isinstance(row[field], str) and HEX.fullmatch(row[field]), 'Invalid expected hash')
        path = safe_child(base, row['file'])
        require(path.suffix == '.json' and path.parts[-3] == 'articles', 'Expected articles/<id>/article.json')
        require(sha(path.read_bytes()) == row['content_sha256'], 'Article hash mismatch: ' + row['id'])
        article, cover = validate_article(path, root)
        require(row['id'] == article['id'] == path.parent.name and path.name == 'article.json', 'Article ID/path mismatch')
        require(sha(cover.read_bytes()) == row['cover_sha256'], 'Cover hash mismatch: ' + row['id'])
        when = aware(row['scheduled_at'])
        require(when.time() == time(8), 'Each planned release must be 08:00 Asia/Tokyo')
        for item, seen, what in [(row['id'], ids, 'ID'), (article['slug'], slugs, 'slug'),
                                 (article['title'], titles, 'title'), (sha(article['body_html'].encode()), bodies, 'body')]:
            require(item not in seen, 'Duplicate ' + what)
            seen.add(item)
        dates.append(when.date())
        result.append({'row': row, 'article': article, 'cover': cover, 'when': when})
    require(dates == sorted(dates) and all(b - a == timedelta(days=1) for a, b in zip(dates, dates[1:])), 'Schedule must contain consecutive unique days')
    config = (root / '_config.yml').read_text()
    require(re.search(r'^\s*-\s*maintenance/\s*$', config, re.M), 'GitHub Pages maintenance exclusion is missing')
    require(not (root / '.nojekyll').exists(), '.nojekyll would bypass the maintenance exclusion')
    return result


def target_paths(item):
    slug = item['article']['slug']
    folder = f"blog/posts/{item['when'].date().isoformat()}-{slug}/ja"
    cover = f"assets/blog/scheduled/{item['article']['id']}-{slug}{item['cover'].suffix}"
    return folder + '/index.html', cover


def read_state(root=ROOT):
    path = root / QUEUE / 'publication-state.json'
    if not path.exists():
        return {'schema_version': 1, 'records': []}
    value = read_json(path)
    require(type(value) is dict and set(value) == {'schema_version', 'records'} and type(value['schema_version']) is int and value['schema_version'] == 1
            and type(value['records']) is list, 'Invalid publication state')
    return value


def validate_state(items, state, root):
    lookup = {x['row']['id']: x for x in items}; ids = set(); release_days = set()
    for row in state['records']:
        require(type(row) is dict and row.get('id') in lookup and row['id'] not in ids, 'Unknown/duplicate publication record')
        require(set(row) == {'id', 'scheduled_at', 'release_started_at', 'public_verified_at', 'content_sha256',
                             'cover_sha256', 'html_sha256', 'html_path', 'cover_path'}, 'Unexpected publication state field')
        ids.add(row['id']); item = lookup[row['id']]
        release = aware(row['release_started_at'])
        require(release >= item['when'] and release.date() not in release_days, 'Premature/duplicate daily release')
        release_days.add(release.date())
        require(row['scheduled_at'] == item['row']['scheduled_at'], 'Planned date changed after preparation')
        require(row['content_sha256'] == item['row']['content_sha256'] and row['cover_sha256'] == item['row']['cover_sha256'], 'Prepared source hash changed')
        require((row['html_path'], row['cover_path']) == target_paths(item), 'Unexpected publication output path')
        for field, hashfield in [('html_path', 'html_sha256'), ('cover_path', 'cover_sha256')]:
            path = safe_child(root, row[field])
            require(path.is_file() and sha(path.read_bytes()) == row[hashfield], 'Prepared/published bytes changed: ' + row[field])
        if row['public_verified_at'] is not None:
            require(aware(row['public_verified_at']) >= release, 'Verification predates preparation')
    # The queue must be released in order, including after a missed day.
    require([r['id'] for r in state['records']] == [x['row']['id'] for x in items[:len(ids)]], 'Out-of-order publication state')
    for item in items:
        if item['row']['id'] not in ids:
            for path in target_paths(item):
                require(not (root / path).exists(), 'Unrecorded/future output already exists: ' + path)
    return ids


def select_due(items, state, now, root):
    ids = validate_state(items, state, root)
    # A staged release must be verified on the public host before the next one.
    if any(x['public_verified_at'] is None for x in state['records']):
        return None, 'awaiting_public_verification'
    for row in state['records']:
        if aware(row['release_started_at']).date() == now.date() or aware(row['public_verified_at']).date() == now.date():
            return None, 'daily_limit_reached'
    remaining = [x for x in items if x['row']['id'] not in ids]
    if not remaining:
        return None, 'complete'
    if now.time() < time(8):
        return None, 'before_daily_release_time'
    if remaining[0]['when'] > now:
        return None, 'not_due'
    return remaining[0], 'due'


STYLE = '''*{box-sizing:border-box}body{margin:0;background:#0b1220;color:#dbe6f5;font-family:system-ui,-apple-system,BlinkMacSystemFont,"Noto Sans JP",sans-serif;line-height:1.9}a{color:#7dd3fc;text-underline-offset:.22em}a:focus-visible{outline:3px solid #6ee7b7;outline-offset:4px}.skip{position:absolute;left:1rem;top:-5rem}.skip:focus{top:1rem;background:#111827;z-index:10}header,footer{border-color:#29364a;background:#0e1828;padding:1.4rem max(1.2rem,calc((100vw - 1100px)/2))}header{border-bottom:1px solid #29364a;display:flex;gap:1rem;justify-content:space-between;align-items:center;flex-wrap:wrap}.brand{font-size:1.1rem;font-weight:750;color:#f8fafc;text-decoration:none}nav{display:flex;gap:1.2rem;flex-wrap:wrap}main{max-width:920px;margin:auto;padding:3.5rem 1.3rem 5rem}.eyebrow{color:#6ee7b7;letter-spacing:.06em;font-size:.85rem}h1{font-size:clamp(1.85rem,4.5vw,3.2rem);line-height:1.4;color:#f8fafc;overflow-wrap:anywhere;text-wrap:balance}h2{margin-top:2.6rem;color:#f8fafc;line-height:1.5;font-size:1.55rem}h3{color:#f1f5f9;line-height:1.6;margin-top:1.8rem}.lead{font-size:1.15rem;color:#c8d9ef}.meta{font-size:.9rem;color:#9fb0c8}.cover{width:100%;height:auto;aspect-ratio:1200/630;object-fit:cover;border-radius:18px;margin:1.5rem 0 2rem;border:1px solid #334155}.article-body{overflow-wrap:anywhere}.article-body pre{overflow:auto;padding:1rem;background:#162338;border-radius:10px}.article-body code{font-family:ui-monospace,monospace;font-size:.9em}table{display:block;overflow:auto;border-collapse:collapse;width:100%;margin:1.4rem 0}th,td{padding:.75rem;border:1px solid #334155;text-align:left;min-width:8rem}th{background:#162338}blockquote,.status{border-left:4px solid #5eead4;background:#122433;padding:1rem 1.3rem;margin:2rem 0}.status{font-size:.94rem;border-radius:0 12px 12px 0}.sources a{overflow-wrap:anywhere}.related{padding:1.2rem;background:#132037;border-radius:12px}footer{border-top:1px solid #29364a;font-size:.9rem}ul,ol{padding-left:1.5rem}li+li{margin-top:.55rem}.preview{background:#78350f;color:#fff;padding:.7rem;text-align:center}@media(max-width:480px){main{padding-top:2rem}header{padding:1rem}.brand{font-size:1rem}nav{font-size:.87rem;gap:.8rem}h2{font-size:1.35rem}.cover{border-radius:12px}.lead{font-size:1.05rem}}'''


def render_article(item, release, preview=False):
    from site_security import apply_csp
    a = item['article']; page, cover = target_paths(item)
    url = ORIGIN + '/' + page.removesuffix('index.html')
    title = a['title'] + ' | VSO・VeritasChain Protocol (VCP)'
    e = html.escape
    data = {'@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': a['title'], 'name': title,
            'description': a['description'], 'url': url, 'mainEntityOfPage': url, 'inLanguage': 'ja',
            'datePublished': release.isoformat(), 'dateModified': release.isoformat(),
            'author': {'@type': 'Organization', 'name': 'VeritasChain Standards Organization (VSO)', 'url': ORIGIN + '/vso/ja/'},
            'publisher': {'@id': ORIGIN + '/#organization', '@type': 'Organization',
                          'name': 'VeritasChain Standards Organization (VSO)', 'url': ORIGIN + '/vso/ja/'},
            'image': ORIGIN + '/' + cover,
            'citation': [x['url'] for x in a['sources']]}
    structured = json.dumps(data, ensure_ascii=False).replace('<', '\\u003c')
    links = ''.join('<li><a href="' + e(x['url'], quote=True) + '">' + e(x['title']) + '</a></li>' for x in a['sources'])
    related = ''.join('<li><a href="' + e(x['url'], quote=True) + '">' + e(x['label']) + '</a></li>' for x in a['related'])
    result = f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(a['description'], quote=True)}">
<meta name="robots" content="{'noindex, nofollow' if preview else 'index, follow, max-image-preview:large'}"><link rel="canonical" href="{url}">
<meta property="og:type" content="article"><meta property="og:locale" content="ja_JP"><meta property="og:site_name" content="VeritasChain Standards Organization (VSO)">
<meta property="og:title" content="{e(title, quote=True)}"><meta property="og:description" content="{e(a['description'], quote=True)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{ORIGIN}/{cover}"><meta property="og:image:alt" content="{e(a['cover_alt'], quote=True)}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title, quote=True)}"><meta name="twitter:description" content="{e(a['description'], quote=True)}"><meta name="twitter:image" content="{ORIGIN}/{cover}"><meta name="twitter:image:alt" content="{e(a['cover_alt'], quote=True)}">
<meta property="article:published_time" content="{release.isoformat()}"><link rel="icon" href="/favicon.ico"><style>{STYLE}</style><script type="application/ld+json">{structured}</script>
{'' if preview else '<script defer src="/assets/js/analytics.js?v=20261103"></script>'}<link rel="stylesheet" href="/assets/css/interior.css"><link rel="stylesheet" href="/assets/css/journal.css"></head><body>
{'<div class="preview">非公開プレビュー — 公開日・検索登録・公開確認を示すものではありません</div>' if preview else ''}
<a class="skip" href="#main">本文へ</a><header><a class="brand" href="/ja/">VeritasChain / VSO</a><nav aria-label="主なメニュー"><a href="/blog/ja/">ブログ</a><a href="/guides/ja/">実務ガイド</a><a href="/research/ja/">研究資料</a></nav></header>
<main id="main"><article><p class="eyebrow">VSO PRACTICAL NOTES · {e(a['cluster'])}</p><h1>{e(a['title'])}</h1><p class="lead">{e(a['description'])}</p>
<p class="meta"><time datetime="{release.isoformat()}">{release.date().isoformat()}</time> · <a href="/vso/ja/" rel="author">VeritasChain Standards Organization (VSO)</a><br>資料確認日: {e(a['reviewed_at'])} · この記事の説明は確認時点の情報に基づきます。<br>制作にAIを使用。本文の合成例・VSOの提案と、参照資料の記載を区別しています。</p>
<img class="cover" src="/{cover}" alt="{e(a['cover_alt'], quote=True)}" width="1200" height="630" fetchpriority="high" decoding="async">
<div class="article-body">{a['body_html']}</div>
<aside class="status" id="status"><strong>公開状態と検証の限界</strong><p>{STATUS}</p>{'<p>' + e(a['status_note']) + '</p>' if a.get('status_note') else ''}<a href="/vap/limits/ja/">検証できること・できないこと</a> · <a href="/software/status/ja/">公開版と既知問題</a></aside>
<section class="sources" id="sources"><h2>参照資料</h2><p>各資料の内容と、本文中のVSOの考察を区別して参照してください。</p><ul>{links}</ul></section>
<section class="related" id="related"><h2>関連する実務資料</h2><ul>{related}</ul></section></article></main>
<footer><p>VeritasChain Standards Organization (VSO) / VeritasChain Protocol (VCP)</p><nav><a href="/vso/editorial/ja/">編集方針</a><a href="/vso/corrections/ja/">訂正ログ</a><a href="/blog/ja/">過去の記事</a><a href="/support/ja/">お問い合わせ</a><a href="/sitemap/">サイトマップ</a></nav></footer></body></html>
'''
    return apply_csp(result, page).encode()


def insert_card(index, item, release):
    a = item['article']; page, cover = target_paths(item); marker = '<!-- scheduled-blog:' + a['id'] + ' -->'
    require(marker not in index, 'Card is already present')
    pattern = re.compile(r'<div\s+class="blog-grid"[^>]*>')
    matches = list(pattern.finditer(index))
    require(len(matches) == 1, 'Expected one blog grid')
    e = html.escape
    card = f'''\n{marker}
<a href="/{page.removesuffix('index.html')}" class="blog-card" data-category="technical" data-tags="" style="text-decoration:none">
<div class="blog-card-image"><img src="/{cover}" width="1200" height="630" loading="lazy" decoding="async" alt="{e(a['cover_alt'], quote=True)}" style="width:100%;height:100%;object-fit:cover"></div>
<div class="blog-card-content"><span class="blog-category category-technical">実務ノート</span><h3 class="blog-title">{e(a['title'])}</h3><p class="blog-excerpt">{e(a['description'])}</p><div class="blog-meta"><time datetime="{release.isoformat()}">{release.date().isoformat()}</time></div></div></a>
<!-- /scheduled-blog:{a['id']} -->\n'''
    at = matches[0].end()
    return index[:at] + card + index[at:]


def add_sitemap(source, item, release):
    page, _ = target_paths(item); url = ORIGIN + '/' + page.removesuffix('index.html')
    tree = ET.fromstring(source)
    locations = [x.text for x in tree.iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
    require(url not in locations, 'URL already in sitemap')
    require(source.count('</urlset>') == 1, 'Unexpected sitemap serialization')
    # The new card also changes the Japanese listing. Preserve unrelated dates,
    # alternate links and the rest of the sitemap byte for byte.
    listing = ORIGIN + '/blog/ja/'
    require(locations.count(listing) == 1, 'Expected one Japanese blog listing in sitemap')
    day = release.astimezone(JST).date().isoformat()
    pattern = rf'(<url>\s*<loc>{re.escape(listing)}</loc>\s*<lastmod>)\d{{4}}-\d{{2}}-\d{{2}}(</lastmod>)'
    source, changed = re.subn(pattern, lambda match: match[1] + day + match[2], source)
    require(changed == 1, 'Expected one Japanese blog listing lastmod in sitemap')
    entry = f'  <url>\n    <loc>{url}</loc>\n    <lastmod>{day}</lastmod>\n  </url>\n'
    return source.replace('</urlset>', entry + '</urlset>')


def assert_no_future_discovery(items, state, root):
    released = {x['id'] for x in state['records']}
    future_urls = [path.removesuffix('index.html') for x in items if x['row']['id'] not in released for path in target_paths(x)]
    # Check public discovery outputs and generated metadata, not the excluded source queue.
    for path in root.rglob('*'):
        if not path.is_file() or set(path.relative_to(root).parts) & {'.git', 'node_modules', 'maintenance', 'src', 'dist'}:
            continue
        if path.suffix.lower() not in {'.html', '.xml', '.json', '.js'}:
            continue
        text = path.read_text(errors='replace')
        require(not any(url in text for url in future_urls), 'Future article is linked/disclosed in public output: ' + str(path.relative_to(root)))


def seal(root, start, count=EXPECTED_COUNT):
    require(start.time() == time(8), 'Start must be 08:00 Asia/Tokyo')
    destination = root / QUEUE / 'manifest.json'
    require(not destination.exists(), 'Manifest already sealed; do not silently replace approved hashes')
    require(not read_state(root)['records'], 'Cannot reseal a published queue')
    paths = sorted((root / QUEUE / 'articles').glob('*/article.json'))
    require(len(paths) == count, f'Need exactly {count} finished articles before sealing')
    rows = []
    for i, path in enumerate(paths):
        a, cover = validate_article(path, root)
        rows.append({'id': a['id'], 'file': str(path.relative_to(root / QUEUE)),
                     'scheduled_at': (start + timedelta(days=i)).isoformat(),
                     'content_sha256': sha(path.read_bytes()), 'cover_sha256': sha(cover.read_bytes())})
    destination.write_bytes(json_bytes({'schema_version': 1, 'timezone': 'Asia/Tokyo', 'articles': rows}))
    try:
        load_queue(root, count)
    except Exception:
        destination.unlink()
        raise
    return {'sealed': len(rows), 'first': rows[0]['scheduled_at'], 'last': rows[-1]['scheduled_at']}


def preview(items, destination, root):
    destination = destination.resolve()
    require(not destination.is_relative_to(root.resolve()), 'Preview output must be outside the repository')
    require(not destination.exists(), 'Preview output must be a new directory')
    destination.mkdir(parents=True)
    cards = []
    for item in items:
        page, cover = target_paths(item)
        path = destination / page; path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(render_article(item, item['when'], preview=True))
        image = destination / cover; image.parent.mkdir(parents=True, exist_ok=True)
        image.write_bytes(item['cover'].read_bytes())
        cards.append('<li><a href="/' + page + '">' + html.escape(item['article']['title']) + '</a></li>')
    (destination / 'index.html').write_text('<!doctype html><html lang="ja"><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><title>非公開プレビュー</title><h1>60記事のローカル確認</h1><ul>' + ''.join(cards) + '</ul></html>')
    return {'preview_articles': len(items), 'output': str(destination), 'publication': False}


def run_checks(stage):
    # Existing generators/checks run unchanged in an isolated tree.
    commands = [
        ['scripts/build-site-directory.py'], ['scripts/site_security.py', 'build'],
        ['scripts/seo.py', 'check'], ['scripts/analytics-tags.py', 'check'],
        ['scripts/site_security.py', 'check'], ['scripts/build-legacy-aliases.py', 'check'],
    ]
    for args in commands:
        result = subprocess.run([sys.executable, *args], cwd=stage, text=True, capture_output=True)
        require(result.returncode == 0, 'Staging check failed: ' + ' '.join(args) + '\n' + result.stdout + result.stderr)


def inventory(root):
    return {str(p.relative_to(root)): sha(p.read_bytes()) for p in root.rglob('*')
            if p.is_file() and not set(p.relative_to(root).parts) & {'.git', 'node_modules', '__pycache__', '.venv'}}


def prepare(root, items, now, backup_dir, check_runner=run_checks):
    now = mutation_time(now)
    state = read_state(root); item, reason = select_due(items, state, now, root)
    assert_no_future_discovery(items, state, root)
    if not item:
        return {'prepared': False, 'reason': reason}
    backup_dir = backup_dir.resolve()
    require(not backup_dir.is_relative_to(root.resolve()), 'Backup must be outside the repository')
    require(not backup_dir.exists(), 'Backup directory must be new (never overwrite previous evidence)')
    page, cover = target_paths(item)
    allowed = {page, cover, 'blog/ja/index.html', 'sitemap.xml', 'sitemap/index.html',
               'tools/site-security/policies.json', str(QUEUE / 'publication-state.json')}
    before = inventory(root)
    with tempfile.TemporaryDirectory(prefix='vso-blog-stage-') as temp:
        stage = Path(temp) / 'site'
        shutil.copytree(root, stage, ignore=shutil.ignore_patterns('.git', 'node_modules', '__pycache__', '.venv'), symlinks=True)
        target = safe_child(stage, page); target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(render_article(item, now))
        image = safe_child(stage, cover); image.parent.mkdir(parents=True, exist_ok=True)
        image.write_bytes(item['cover'].read_bytes())
        listing = stage / 'blog/ja/index.html'
        listing.write_text(insert_card(listing.read_text(), item, now))
        sitemap = stage / 'sitemap.xml'
        sitemap.write_text(add_sitemap(sitemap.read_text(), item, now))
        record = {'id': item['row']['id'], 'scheduled_at': item['row']['scheduled_at'],
                  'release_started_at': now.isoformat(), 'public_verified_at': None,
                  'content_sha256': item['row']['content_sha256'], 'cover_sha256': item['row']['cover_sha256'],
                  'html_sha256': sha(target.read_bytes()), 'html_path': page, 'cover_path': cover}
        new_state = copy.deepcopy(state); new_state['records'].append(record)
        check_runner(stage)
        # CSP is deterministic; do not silently record a different HTML after checks.
        require(sha(target.read_bytes()) == record['html_sha256'], 'Rendered HTML changed during validation')
        (stage / QUEUE / 'publication-state.json').write_bytes(json_bytes(new_state))
        staged_items = load_queue(stage, len(items))
        validate_state(staged_items, new_state, stage)
        assert_no_future_discovery(staged_items, new_state, stage)
        after = inventory(stage)
        changed = {p for p in set(before) | set(after) if before.get(p) != after.get(p)}
        require(changed <= allowed, 'Generator touched an unexpected file: ' + ', '.join(sorted(changed - allowed)))
        require(inventory(root) == before, 'Repository changed concurrently; no files copied')
        backup_dir.mkdir(parents=True)
        for name in sorted(changed):
            if (root / name).exists():
                saved = backup_dir / 'before' / name; saved.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(root / name, saved)
        report = {'status': 'prepared_not_deployed', 'id': record['id'], 'scheduled_at': record['scheduled_at'],
                  'release_started_at': now.isoformat(), 'public_verified_at': None,
                  'files': [{'path': p, 'before_sha256': before.get(p), 'after_sha256': after.get(p)} for p in sorted(changed)]}
        (backup_dir / 'preparation.json').write_bytes(json_bytes(report))
        attempted = []
        try:
            for name in sorted(changed):
                destination = safe_child(root, name); destination.parent.mkdir(parents=True, exist_ok=True)
                attempted.append(name)
                atomic_write(destination, (stage / name).read_bytes())
        except BaseException as error:
            failed_restore = []
            for name in reversed(attempted):
                try:
                    destination = safe_child(root, name); previous = backup_dir / 'before' / name
                    if previous.exists():
                        atomic_write(destination, previous.read_bytes())
                    else:
                        destination.unlink(missing_ok=True)
                except (OSError, ValueError) as restore_error:
                    failed_restore.append(name + ': ' + str(restore_error))
            if failed_restore:
                raise OSError('Publication stopped; rollback incomplete. Preserve backup ' + str(backup_dir)
                              + '; restore failures: ' + '; '.join(failed_restore)) from error
            raise
    return {'prepared': True, 'id': record['id'], 'backup': str(backup_dir), 'changed': sorted(changed),
            'public_verified': False, 'next': 'Review diff, run full PR CI, merge, wait for main CI and Pages, verify public bytes.'}


def verify_publication(root, items, now, fetch=None):
    now = mutation_time(now)
    state = read_state(root); validate_state(items, state, root)
    pending = [r for r in state['records'] if r['public_verified_at'] is None]
    require(len(pending) == 1, 'Exactly one prepared release must await public verification')
    record = pending[0]
    require(now >= aware(record['release_started_at']), 'Invalid verification time')
    if fetch is None:
        def fetch(url):
            with urlopen(Request(url, headers={'Cache-Control': 'no-cache', 'User-Agent': 'VSO-publication-verification/1.0'}), timeout=30) as response:
                require(response.status == 200 and response.geturl() == url, 'Unexpected public status/redirect: ' + url)
                return response.read()
    for pathfield, hashfield in [('html_path', 'html_sha256'), ('cover_path', 'cover_sha256')]:
        route = record[pathfield].removesuffix('index.html')
        require(sha(fetch(ORIGIN + '/' + route)) == record[hashfield], 'Public hash mismatch: ' + route)
    canonical = '/' + record['html_path'].removesuffix('index.html')
    for path in ('blog/ja/', 'sitemap.xml', 'sitemap/'):
        require(canonical in fetch(ORIGIN + '/' + path).decode(), 'Public discovery entry missing: ' + path)
    completed = real_now()
    require(completed >= now, 'Verification clock moved backwards; state was not changed')
    record['public_verified_at'] = completed.isoformat()
    atomic_write(safe_child(root, str(QUEUE / 'publication-state.json')), json_bytes(state))
    return {'verified': record['id'], 'public_verified_at': completed.isoformat(), 'checks': 'HTML/image SHA-256 and three public discovery paths; not an independent reproduction'}


@contextlib.contextmanager
def lock(root):
    name = 'vso-blog-' + sha(str(root.resolve()).encode())[:16] + '.lock'
    with open(Path(tempfile.gettempdir()) / name, 'a') as handle:
        fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument('--check', action='store_true')
    modes.add_argument('--seal', action='store_true')
    modes.add_argument('--preview', type=Path, metavar='OUTSIDE_REPO_DIR')
    modes.add_argument('--publish-due', action='store_true')
    modes.add_argument('--verify-publication', action='store_true')
    parser.add_argument('--now', help='Offset-aware evaluation time; publishing rejects future clock overrides')
    parser.add_argument('--start', default='2026-12-05T08:00:00+09:00')
    parser.add_argument('--backup-dir', type=Path)
    args = parser.parse_args(argv)
    now = aware(args.now) if args.now else real_now()
    with lock(ROOT):
        if args.seal:
            result = seal(ROOT, aware(args.start))
        else:
            items = load_queue(); state = read_state()
            validate_state(items, state, ROOT)
            assert_no_future_discovery(items, state, ROOT)
            if args.check:
                _, reason = select_due(items, state, now, ROOT)
                result = {'valid': True, 'articles': len(items), 'prepared': len(state['records']), 'next_state': reason}
            elif args.preview:
                result = preview(items, args.preview, ROOT)
            elif args.publish_due:
                require(args.backup_dir is not None, '--publish-due requires --backup-dir outside the repository')
                result = prepare(ROOT, items, aware(args.now) if args.now else real_now(), args.backup_dir)
            else:
                result = verify_publication(ROOT, items, aware(args.now) if args.now else real_now())
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, json.JSONDecodeError, ET.ParseError) as error:
        print('Blog schedule stopped: ' + str(error), file=sys.stderr)
        raise SystemExit(1)
