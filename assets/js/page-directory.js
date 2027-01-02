// Shared by the full navigation and the reading-room headers. Load the same
// canonical list that the publishing scripts regenerate for the HTML sitemap.
const copy = {
    en: {
        title: 'All pages', search: 'Search by title or URL', topic: 'Topic', language: 'Language',
        languages: 'All languages', close: 'Close', loading: 'Loading pages…',
        empty: 'No pages found. Try another term or clear your filters.', reset: 'Clear filters',
        error: 'The list could not be loaded.', map: 'Open the site map',
        groups: ['All topics', 'Start here', 'VAP & profiles', 'VCP & development', 'Research',
            'Practical guides', 'Tools & demos', 'Use cases', 'Certification', 'VSO & policies', 'News', 'Blog']
    },
    ja: {
        title: '全ページ', search: 'タイトル・URLで検索', topic: '分野', language: '言語',
        languages: 'すべての言語', close: '閉じる', loading: '読み込み中…',
        empty: '一致するページがありません。キーワードや絞り込み条件を変更してください。', reset: '条件をクリア',
        error: '一覧を読み込めませんでした。', map: 'サイトマップを開く',
        groups: ['すべての分野', 'はじめに', 'VAP・プロファイル', 'VCP・開発', '研究資料',
            '実務ガイド', 'ツール・デモ', '活用事例', '認証', 'VSO・運営方針', 'お知らせ', 'ブログ']
    },
    ko: {
        title: '전체 페이지', search: '제목 또는 URL로 검색', topic: '주제', language: '언어',
        languages: '모든 언어', close: '닫기', loading: '페이지를 불러오는 중…',
        empty: '검색 결과가 없습니다. 다른 검색어를 입력하거나 필터를 초기화하세요.', reset: '필터 초기화',
        error: '목록을 불러오지 못했습니다.', map: '사이트맵 열기',
        groups: ['모든 주제', '시작하기', 'VAP 및 프로파일', 'VCP 및 개발', '연구',
            '실무 가이드', '도구 및 데모', '활용 사례', '인증', 'VSO 및 정책', '소식', '블로그']
    },
    es: {
        title: 'Todas las páginas', search: 'Buscar por título o URL', topic: 'Tema', language: 'Idioma',
        languages: 'Todos los idiomas', close: 'Cerrar', loading: 'Cargando páginas…',
        empty: 'No se encontraron páginas. Prueba otra consulta o borra los filtros.', reset: 'Borrar filtros',
        error: 'No se pudo cargar la lista.', map: 'Abrir el mapa del sitio',
        groups: ['Todos los temas', 'Primeros pasos', 'VAP y perfiles', 'VCP y desarrollo', 'Investigación',
            'Guías prácticas', 'Herramientas y demos', 'Casos de uso', 'Certificación', 'VSO y políticas', 'Noticias', 'Blog']
    },
    fr: {
        title: 'Toutes les pages', search: 'Rechercher par titre ou URL', topic: 'Thème', language: 'Langue',
        languages: 'Toutes les langues', close: 'Fermer', loading: 'Chargement des pages…',
        empty: 'Aucune page trouvée. Essayez un autre terme ou effacez les filtres.', reset: 'Effacer les filtres',
        error: 'Impossible de charger la liste.', map: 'Ouvrir le plan du site',
        groups: ['Tous les thèmes', 'Pour commencer', 'VAP et profils', 'VCP et développement', 'Recherche',
            'Guides pratiques', 'Outils et démos', 'Cas d’usage', 'Certification', 'VSO et politiques', 'Actualités', 'Blog']
    },
    zh: {
        title: '全部页面', search: '搜索标题或网址', topic: '主题', language: '语言',
        languages: '全部语言', close: '关闭', loading: '加载中…',
        empty: '没有匹配的页面。请尝试其他关键词或清除筛选条件。', reset: '清除筛选',
        error: '无法加载列表。', map: '打开网站地图',
        groups: ['全部主题', '快速入门', 'VAP 与领域配置', 'VCP 与开发', '研究资料',
            '实用指南', '工具与演示', '应用案例', '认证', 'VSO 与政策', '公告', '博客']
    }
};

function groupFor(path) {
    if (/^\/(?:(?:ja|zh|ko|es|fr)\/)?$|^\/(overview|sitemap)\//.test(path)) return 1;
    if (/^\/(evidence-lab|explorer|benchmark|vcc|vap\/at\/vap-at-portal|vap\/cpp\/veracheck)\//.test(path)) return 6;
    if (/^\/vap\/cpp\/verasnap\/(eula|docs\/android-privacy)\//.test(path)) return 9;
    if (path.startsWith('/vap/')) return 2;
    if (/^\/(vcp|what-is-vcp|software|v1-1)\//.test(path)) return 3;
    if (/^\/(research|incidents|standardization)\//.test(path)) return 4;
    if (path.startsWith('/guides/')) return 5;
    if (/^\/(use-cases|solutions|docs|propfirms|regtech|sec|verasnap|services)\//.test(path)) return 7;
    if (path.startsWith('/certified/')) return 8;
    if (path.startsWith('/vso/announcements/')) return 10;
    if (path.startsWith('/blog/')) return 11;
    return 9;
}

const normalize = text => text.normalize('NFKC').toLowerCase();
async function readPages() {
    const response = await fetch('/sitemap/', { cache: 'no-cache' });
    if (!response.ok) throw new Error('Site directory unavailable');
    const doc = new DOMParser().parseFromString(await response.text(), 'text/html');
    const pages = [];
    for (const link of doc.querySelectorAll('.page-list a[href][lang]')) {
        const url = new URL(link.getAttribute('href'), location.origin);
        if (url.origin !== location.origin || url.search || url.hash) continue;
        const path = url.pathname;
        const title = link.textContent.trim();
        const lang = link.lang.split('-')[0];
        const date = path.match(/\/(\d{4}-\d{2}-\d{2})-/)?.[1] || '';
        pages.push({ path, title, lang, date, group: groupFor(path), search: normalize(title + ' ' + path) });
    }
    if (!pages.length) throw new Error('Empty site directory');
    // Public interactive demos are intentionally outside the indexable sitemap.
    for (const [path, title] of [['/regtech/demo/', 'VCP Tamper-Evidence Validation Demo'], ['/vcc/demo/', 'VCC Demo – VeritasChain Cloud']]) {
        if (!pages.some(row => row.path === path)) {
            pages.push({ path, title, lang: 'en', date: '', group: 6, search: normalize(title + ' ' + path) });
        }
    }
    return pages;
}

let active;
function createDirectory(lang, trigger) {
    const t = copy[lang];
    const host = document.createElement('div');
    host.className = 'vcp-directory';
    const root = host.attachShadow({ mode: 'open' });
    // Keep article-specific nav, button and link styles outside this panel.
    root.innerHTML = `
        <dialog aria-labelledby="directory-title" lang="${lang}">
            <div class="top">
                <h2 id="directory-title">${t.title}</h2>
                <span role="status"></span>
                <button class="close" type="button" aria-label="${t.close}"><svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M4 4l12 12M16 4 4 16"/></svg></button>
            </div>
            <div class="filters">
                <label class="search">
                    <svg width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="10" cy="10" r="7"/><path d="m15 15 6 6"/></svg>
                    <input type="search" placeholder="${t.search}" aria-label="${t.search}" autocomplete="off" autofocus>
                </label>
                <select class="topic" aria-label="${t.topic}"></select>
                <select class="language" aria-label="${t.language}">
                    <option value="">${t.languages}</option>
                    <option value="en">English</option><option value="ja">日本語</option><option value="zh">中文</option>
                    <option value="ko">한국어</option><option value="es">Español</option><option value="fr">Français</option>
                </select>
            </div>
            <div class="body">
                <div class="topics" role="group" aria-label="${t.topic}"></div>
                <div class="results">
                    <div class="notice">${t.loading}</div>
                    <button class="reset" type="button" hidden>${t.reset}</button>
                    <a href="/sitemap/" class="map" hidden>${t.map} →</a>
                    <nav aria-label="${t.title}"></nav>
                </div>
            </div>
        </dialog>`;
    const $ = selector => root.querySelector(selector);
    const dialog = $('dialog'), input = $('input'), language = $('.language'), topic = $('.topic');
    const buttons = t.groups.map((label, index) => {
        topic.add(new Option(label, String(index)));
        const button = document.createElement('button');
        button.textContent = label;
        button.setAttribute('aria-pressed', String(index === 0));
        button.onclick = () => { topic.value = String(index); filter(); };
        $('.topics').append(button);
        return button;
    });
    let entries = [];
    let promoted = null;
    function filter() {
        const query = normalize(input.value).trim().replace(/\s+/g, ' ')
            .replace(/^verifiableaiprovenanceframework$/, 'verifiable ai provenance framework')
            .replace(/^verifiableaiprovenance$/, 'verifiable ai provenance')
            .replace(/^(?:what is vap|vap ?とは|什么是 ?vap|vap ?是什么)\??$/, 'vap')
            .replace(/^veritaschainprotocol$/, 'veritaschain protocol')
            .replace(/^veritaschainstandardsorganization$/, 'veritaschain standards organization');
        const words = query.split(' ');
        const preferred = language.value || lang;
        // Only ja and zh have translated overview pages.
        const suffix = ['ja', 'zh'].includes(preferred) ? preferred + '/' : '';
        let overview = null;
        if (['vap', 'verifiable ai provenance', 'verifiable ai provenance framework'].includes(query)) overview = '/vap/' + suffix;
        if (query === 'vcp' || query === 'veritaschain protocol') overview = '/what-is-vcp/' + suffix;
        if (query === 'vso' || query === 'veritaschain standards organization') overview = '/vso/' + suffix;
        const group = Number(topic.value);
        buttons.forEach((b, i) => b.setAttribute('aria-pressed', String(i === group)));
        if (!entries.length) return;
        let count = 0;
        let first = null;
        for (const row of entries) {
            const show = (!group || row.group === group) && (!language.value || row.lang === language.value)
                && words.every(word => row.search.includes(word));
            row.link.hidden = !show;
            if (show) count++;
            if (show && row.path === overview) first = row.link;
        }
        // Keep keyboard order in sync with the displayed results. Restore the original
        // position when the search is cleared or the selected language changes.
        if (first !== (promoted?.link ?? null)) {
            const nav = $('nav');
            if (promoted) nav.insertBefore(promoted.link, promoted.next);
            promoted = first ? { link: first, next: first.nextSibling } : null;
            if (first) nav.prepend(first);
        }
        $('.results').scrollTop = 0;
        const unit = {
            ja: '件', zh: ' 个页面', ko: '개 페이지',
            es: count === 1 ? ' página' : ' páginas',
            fr: count <= 1 ? ' page' : ' pages'
        }[lang] || (count === 1 ? ' page' : ' pages');
        $('[role=status]').textContent = count + unit;
        $('.notice').hidden = $('.reset').hidden = count > 0;
        $('.notice').textContent = t.empty;
    }
    input.oninput = language.onchange = topic.onchange = filter;
    $('.reset').onclick = () => {
        input.value = language.value = '';
        topic.value = '0';
        filter();
        input.focus();
    };
    $('.close').onclick = () => dialog.close();
    dialog.onclick = e => { if (e.target === dialog) dialog.close(); };
    dialog.onclose = () => {
        host.remove();
        active = null;
        trigger.focus({ preventScroll: true });
    };
    const css = document.createElement('link');
    css.rel = 'stylesheet';
    css.href = '/assets/css/page-directory.css';
    const ready = new Promise((resolve, reject) => {
        css.onload = resolve;
        css.onerror = reject;
    });
    root.prepend(css);
    document.body.append(host);
    const load = readPages().then(pages => {
        // Prefer the visitor's language. Within news and blog, keep the index
        // first and show recent articles before older records. Individual incident
        // records are found by searching, so they follow the other pages.
        const incident = row => Number(row.path.startsWith('/incidents/records/'));
        entries = pages.sort((a, b) => Number(b.lang === lang) - Number(a.lang === lang)
            || incident(a) - incident(b) || a.group - b.group || (b.date || '9999').localeCompare(a.date || '9999'));
        const links = document.createDocumentFragment();
        for (const row of entries) {
            const link = document.createElement('a');
            link.href = row.path;
            link.hreflang = row.lang;
            if (row.path === location.pathname) link.setAttribute('aria-current', 'page');
            const title = document.createElement('span');
            title.lang = row.lang;
            title.textContent = row.title.replace(/\s+[|｜]\s*(?:VCP|VAP|VSO|VeritasChain)\b.*$/i, '');
            const badge = document.createElement('small');
            badge.textContent = ({ en: 'EN', ja: '日本語', zh: '中文', ko: '한국어', es: 'ES', fr: 'FR' })[row.lang] || row.lang;
            link.append(title, badge);
            links.append(link);
            row.link = link;
        }
        $('nav').replaceChildren(links);
        filter();
    }).catch(() => {
        $('.notice').textContent = t.error;
        $('.map').hidden = false;
    });
    return ready.then(() => {
        dialog.showModal();
        input.focus();
        return load;
    }).catch(error => { host.remove(); active = null; throw error; });
}

export function openDirectory(trigger) {
    const lang = (trigger.closest('[lang]')?.lang || 'en').split('-')[0];
    active ??= createDirectory(Object.hasOwn(copy, lang) ? lang : 'en', trigger);
    return active;
}

for (const trigger of document.querySelectorAll('.site-nav .vcp-directory-launch')) {
    trigger.setAttribute('aria-haspopup', 'dialog');
    trigger.addEventListener('click', event => {
        if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey || event.button !== 0) return;
        event.preventDefault();
        openDirectory(trigger).catch(() => location.assign(trigger.href));
    });
}
