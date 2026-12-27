const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const source = fs.readFileSync('assets/js/vcp-header.js', 'utf8');
let Header;
const location = { pathname: "/" };
test('versioned header loads styles and motion at valid versioned URLs', () => {
  for (const query of ['', '?v=20261014']) {
    const assets = [];
    vm.runInNewContext(source, {
      URL, HTMLElement: class {}, window: { location },
      document: {
        currentScript: { src: `https://veritaschain.org/assets/js/vcp-header.js${query}` },
        getElementById: () => null,
        scripts: [],
        createElement: () => ({}),
        head: { appendChild: element => assets.push(element) }
      },
      customElements: { define() {} }
    });
    assert.deepEqual(assets.map(asset => asset.href || asset.src), [
      `https://veritaschain.org/assets/css/vcp-header.css${query}`,
      `https://veritaschain.org/assets/css/site-motion.css${query}`,
      `https://veritaschain.org/assets/js/site-motion.js${query}`
    ]);
    assert.equal(assets[2].defer, true);
  }
});
test('editorial pages keep their existing motion script while loading its stylesheet', () => {
  const assets = [];
  vm.runInNewContext(source, {
    URL, HTMLElement: class {},
    document: {
      currentScript: { src: 'https://veritaschain.org/assets/js/vcp-header.js?v=editorial' },
      scripts: [{ src: '' }, { src: 'https://veritaschain.org/assets/js/site-motion.js?v=previous' }],
      getElementById: id => id === 'vcp-header-css' ? {} : null,
      createElement: () => ({}),
      head: { appendChild: element => assets.push(element) }
    },
    customElements: { define() {} }
  });
  assert.deepEqual(assets.map(asset => asset.href || asset.src), [
    'https://veritaschain.org/assets/css/site-motion.css?v=editorial'
  ]);
});
vm.runInNewContext(source, {
  URL, HTMLElement: class {}, window: { location },
  document: { currentScript: { src: 'https://veritaschain.org/assets/js/vcp-header.js' }, getElementById: () => ({}) },
  customElements: { define(name, element) { Header = element; } }
});
function linksFor(language) {
  const paths = [...new Set([...source.matchAll(/href="(\/[^"$#]*)"/g)].map(match => match[1]))];
  const links = paths.map(path => ({ path, getAttribute() { return this.path; }, setAttribute(_, value) { this.path = value; } }));
  Header.prototype.localizeNavigation.call({ querySelectorAll() { return links; } }, language);
  return links;
}
test('translated navigation retains language and every destination exists', () => {
  for (const language of ['ja', 'zh']) {
    const links = linksFor(language);
    assert.ok(links.some(link => link.path === `/vap/${language}/`));
    assert.ok(links.some(link => link.path === `/certified/${language}/`));
    assert.ok(links.some(link => link.path === '/vcp/specification/'));
    assert.ok(links.some(link => link.path === '/explorer/app/'));
    for (const link of links) assert.ok(fs.existsSync(`.${link.path}index.html`), link.path);
  }
});
test('English navigation keeps canonical base routes', () => {
  const links = linksFor('en');
  assert.ok(links.some(link => link.path === '/vap/'));
  assert.ok(links.every(link => !/\/(ja|zh)\/$/.test(link.path)));
});

test('guides use Japanese translations and retain English for unavailable Chinese', () => {
  for (const route of ['ai-governance', 'ai-audit-trail', 'ai-agent-audit-log']) {
    assert.ok(linksFor('ja').some(link => link.path === `/guides/${route}/ja/`));
    assert.ok(linksFor('zh').some(link => link.path === `/guides/${route}/`));
    assert.ok(!linksFor('zh').some(link => link.path === `/guides/${route}/zh/`));
  }
});

test('language switches normalize explicit index files and trailing slashes', () => {
  location.pathname = '/ja/index.html';
  let urls = Header.prototype.generateLangUrls.call({ getAttribute: () => null });
  assert.equal(urls.en, '/');
  assert.equal(urls.ja, '/ja/');
  assert.equal(urls.zh, '/zh/');
  location.pathname = '/vap/zh';
  urls = Header.prototype.generateLangUrls.call({ getAttribute: () => null });
  assert.equal(urls.en, '/vap/');
  assert.equal(urls.ja, '/vap/ja/');
  assert.equal(urls.zh, '/vap/zh/');
});

test('Japanese language switch can point directly to EVIDECT', () => {
  location.pathname = '/use-cases/security-research/';
  const urls = Header.prototype.generateLangUrls.call({ getAttribute: name => name === 'ja-url' ? 'https://evidect.veritaschain.org/' : null });
  assert.equal(urls.en, '/use-cases/security-research/');
  assert.equal(urls.ja, 'https://evidect.veritaschain.org/');
});

test('certification receipts link to the published file in each language', () => {
  const paths = {
    en: '/certified/thanks.html',
    ja: '/ja/certified/thanks.html',
    zh: '/zh/certified/thanks.html'
  };
  for (const currentPath of Object.values(paths)) {
    location.pathname = currentPath;
    const html = fs.readFileSync('.' + currentPath, 'utf8');
    const header = html.match(/<vcp-header\b[^>]*>/)[0];
    const attributes = new Map([...header.matchAll(/([\w-]+)="([^"]+)"/g)].map(m => [m[1], m[2]]));
    const urls = Header.prototype.generateLangUrls.call({ getAttribute: key => attributes.get(key) });
    for (const [language, target] of Object.entries(paths)) {
      assert.equal(urls[language], target);
      assert.ok(fs.existsSync('.' + target));
    }
  }
});

test('LTEP stays in each locale and the directory has a regular site map fallback', () => {
  for (const language of ['en', 'ja', 'zh']) {
    const paths = linksFor(language).map(link => link.path);
    assert.ok(paths.includes(language === 'en' ? '/vap/ltep/' : '/vap/ltep/' + language + '/'));
    assert.ok(paths.includes('/sitemap/'));
    for (const path of ['/regtech/demo/', '/vcc/demo/']) assert.ok(paths.includes(path));
  }
});

test('all homepage locale paths resolve directly to the six canonical editions', () => {
  const targets = { en: '/', ja: '/ja/', zh: '/zh/', ko: '/ko/', es: '/es/', fr: '/fr/' };
  for (const [language, path] of Object.entries(targets)) {
    for (const current of new Set([path, path + 'index.html', path.slice(0, -1) || '/'])) {
      location.pathname = current;
      assert.equal(Header.prototype.detectLanguage(), language);
      const links = Header.prototype.generateLangUrls.call({ getAttribute: () => null });
      assert.deepEqual({ ...links }, targets, current);
    }
  }
  location.pathname = '/vap/ltep/zh/';
  const links = Header.prototype.generateLangUrls.call({ getAttribute: () => null });
  assert.deepEqual({ ...links }, { en: '/vap/ltep/', ja: '/vap/ltep/ja/', zh: '/vap/ltep/zh/' });
});

test('homepage-only translations cover the rendered menu and retain working English subpages', () => {
  const keys = new Set([...source.matchAll(/\$\{t\.(\w+)\}/g)].map(match => match[1]));
  const header = new Header();
  for (const language of ['ko', 'es', 'fr']) {
    for (const key of keys) assert.ok(header.translations[language][key]?.trim(), language + ': ' + key);
    const links = linksFor(language);
    assert.ok(links.some(link => link.path === '/vap/ltep/'));
    for (const link of links) assert.ok(fs.existsSync('.' + link.path + 'index.html'), link.path);
  }
});

test('versioned footer keeps the cache key after its stylesheet filename', () => {
  const footerSource = fs.readFileSync('assets/js/vcp-footer.js', 'utf8');
  for (const query of ['', '?v=homepage']) {
    const assets = [];
    vm.runInNewContext(footerSource, {
      URL, HTMLElement: class {},
      document: {
        currentScript: { src: 'https://veritaschain.org/assets/js/vcp-footer.js' + query },
        getElementById: () => null, createElement: () => ({}),
        getElementsByTagName: () => [{ appendChild: element => assets.push(element) }]
      },
      customElements: { define() {} }
    });
    assert.deepEqual(assets.map(asset => asset.href), ['https://veritaschain.org/assets/css/vcp-footer.css' + query]);
  }
});
