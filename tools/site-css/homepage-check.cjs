'use strict';

// Bounded, offline acceptance checks for the six public homepages.
// Uses the same pinned browser and local-only routing as the CSS comparison;
// screenshots are evidence for review, not a softened pixel-comparison gate.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const os = require('node:os');
const { chromium } = require('playwright');
const { openPage, settle } = require('./render-check.cjs');

const output = path.join(process.env.CSS_EVIDENCE_DIR || path.join(os.tmpdir(), 'vcp-site-css-render'), 'homepage');
const widths = [
  { width: 1440, height: 900 },
  { width: 390, height: 844 },
  { width: 360, height: 800 }
];
const routeFor = (route, language) => route + (language === 'en' ? '' : language + '/');

async function assertNoHorizontalOverflow(page, label) {
  const dimensions = await page.evaluate(() => ({
    viewport: document.documentElement.clientWidth,
    document: document.documentElement.scrollWidth,
    body: document.body.scrollWidth
  }));
  assert.ok(dimensions.document <= dimensions.viewport, label + ': document overflow ' + JSON.stringify(dimensions));
  assert.ok(dimensions.body <= dimensions.viewport, label + ': body overflow ' + JSON.stringify(dimensions));
  return dimensions;
}

async function checkSkipLink(page) {
  await page.keyboard.press('Tab');
  assert.equal(await page.locator('.home-skip').evaluate(element => element === document.activeElement), true, 'Skip link is the first keyboard stop');
  await page.keyboard.press('Enter');
  await page.waitForFunction(() => document.activeElement === document.querySelector('#main-content'));
  assert.equal(new URL(page.url()).hash, '#main-content', 'Skip link retains the native fragment destination');
  await page.keyboard.press('Tab');
  assert.equal(await page.locator('.home-actions a').first().evaluate(element => element === document.activeElement), true, 'Tab after skipping reaches the primary hero action');
  return 'native target focus and next Tab to primary action passed';
}

async function checkMobileLanguageSpace(page) {
  const panel = await page.locator('vcp-header .nav-menu.active').boundingBox();
  const settings = await page.locator('#vso-cookie-settings').boundingBox();
  assert.ok(panel && settings && panel.y + panel.height <= settings.y,
    'The scrollable menu must end above the visible cookie settings button');
  const last = page.locator('vcp-header .language-menu a[hreflang]').last();
  await last.scrollIntoViewIfNeeded();
  const box = await last.boundingBox();
  assert.ok(box && box.y >= panel.y - 1 && box.y + box.height <= settings.y,
    'The last language must be fully reachable without covering its label');
}

async function checkNavigation(page, language, viewport, name) {
  // Keep the initial screenshots and skip-link check in the first-visit state,
  // then use the normal decline action before testing links behind the banner.
  const consent = page.locator('#vso-analytics-panel');
  if (await consent.isVisible()) {
    await consent.locator('button').first().click();
    await consent.waitFor({ state: 'hidden' });
  }
  const dropdowns = page.locator('vcp-header .nav-menu > .nav-item.dropdown');
  const count = await dropdowns.count();
  assert.equal(count, 6, 'Five navigation groups and one language menu');
  const languages = dropdowns.last();
  assert.ok(await languages.evaluate(element => element.classList.contains('language-menu')), 'Language menu follows the primary groups');
  const mobile = viewport.width <= 1024;
  const toggle = page.locator('vcp-header .nav-toggle');
  const nav = page.locator('vcp-header .nav-menu');

  if (mobile) {
    assert.equal(await toggle.getAttribute('aria-expanded'), 'false');
    assert.equal(await nav.evaluate(element => element.inert), true, 'Closed mobile links are excluded from keyboard focus');
    const closed = await nav.boundingBox();
    assert.ok(closed && closed.x + closed.width <= 0, 'Closed mobile menu is outside the viewport');
    await toggle.focus();
    await page.keyboard.press('Enter');
    await page.locator('vcp-header .nav-menu.active').waitFor();
    assert.equal(await toggle.getAttribute('aria-expanded'), 'true');
    assert.equal(await nav.evaluate(element => element.inert), false, 'Open mobile links are interactive');
    const opened = await nav.boundingBox();
    assert.ok(opened && opened.x >= 0 && opened.x + opened.width <= viewport.width, 'Open menu fits the viewport');
  }

  for (let i = 0; i < count; i++) {
    const group = dropdowns.nth(i);
    const button = group.locator('.dropdown-toggle');
    await button.scrollIntoViewIfNeeded();
    await button.focus();
    if (mobile) await page.keyboard.press('Enter');
    const firstLink = group.locator('.dropdown-menu a').first();
    await firstLink.waitFor({ state: 'visible' });
    await firstLink.focus();
    assert.equal(await firstLink.evaluate(element => element === document.activeElement), true, 'Group ' + (i + 1) + ' is keyboard reachable');
    assert.equal(await button.getAttribute('aria-expanded'), 'true', 'Expanded state is announced');
    if (mobile) assert.equal(await page.locator('vcp-header .dropdown.active').count(), 1, 'One mobile group expanded');
    await assertNoHorizontalOverflow(page, language + ' ' + viewport.width + ' menu ' + (i + 1));
    await page.keyboard.press('Escape');
    await firstLink.waitFor({ state: 'hidden' });
    assert.equal(await button.getAttribute('aria-expanded'), 'false', 'Escape collapses the group');
    assert.equal(await button.evaluate(element => element === document.activeElement), true, 'Escape restores focus without reopening the group');
    await page.keyboard.press('ArrowDown');
    assert.equal(await button.getAttribute('aria-expanded'), 'true');
    assert.equal(await firstLink.evaluate(element => element === document.activeElement), true, 'ArrowDown reopens and focuses the first link');
  }
  const entries = languages.locator('a[hreflang]');
  assert.deepEqual(await entries.evaluateAll(links => Object.fromEntries(links.map(a => [a.hreflang, a.getAttribute('href')]))),
    { en: '/', ja: '/ja/', zh: '/zh/', ko: '/ko/', es: '/es/', fr: '/fr/' }, 'All options lead to the same page in the selected language');
  assert.equal(await entries.count(), 6);
  for (const link of await entries.all()) assert.ok(await link.isVisible(), 'Every language is visible in the open menu');
  if (mobile) await checkMobileLanguageSpace(page);
  const current = languages.locator('a[aria-current="page"]');
  assert.equal(await current.count(), 1);
  assert.equal(await current.getAttribute('hreflang'), language, 'The menu identifies the current language');
  assert.equal(await page.locator('vcp-header > .language-switcher').count(), 0, 'No second strip under the header');

  const hrefs = await page.locator('vcp-header .dropdown-menu a').evaluateAll(links => links.map(link => link.getAttribute('href')));
  for (const route of ['/vap/', '/vcp/developers/', '/vso/announcements/', '/vso/corrections/', '/vso/policies/', '/certified/']) {
    assert.ok(hrefs.includes(routeFor(route, language)), 'Navigation keeps ' + language + ': ' + route);
  }
  const guideLanguage = language === 'ja' ? 'ja' : 'en';
  for (const route of ['/guides/', '/guides/ai-agent-audit-log/', '/guides/ai-governance/', '/guides/ai-audit-trail/']) {
    assert.ok(hrefs.includes(routeFor(route, guideLanguage)), 'Guides keep an available translation: ' + route);
  }
  assert.ok(hrefs.includes('/explorer/app/'), 'Demo retains its language-independent application URL');
  assert.ok(hrefs.includes('/vcp/specification/'), 'Specification hub keeps its available canonical URL');

  if (mobile) {
    await page.screenshot({ path: path.join(output, name + '-menu.png'), animations: 'disabled' });
    // A single pointer click must switch groups even when the previous panel
    // collapses and changes the next button's vertical position.
    for (let i = 0; i < count; i++) {
      const button = dropdowns.nth(i).locator('.dropdown-toggle');
      await button.click();
      assert.equal(await button.getAttribute('aria-expanded'), 'true', 'One click opens mobile group ' + (i + 1));
      assert.equal(await page.locator('vcp-header .dropdown.active').count(), 1);
    }
    await toggle.click();
    assert.equal(await toggle.getAttribute('aria-expanded'), 'false');
    assert.equal(await page.locator('vcp-header .nav-menu.active').count(), 0);
    assert.equal(await page.locator('vcp-header .dropdown.active').count(), 0, 'Closing menu resets expanded groups');
    assert.equal(await nav.evaluate(element => element.inert), true, 'Closing removes links from keyboard focus again');
    await toggle.click();
    await page.keyboard.press('Escape');
    assert.equal(await toggle.getAttribute('aria-expanded'), 'false', 'Escape closes mobile navigation');
    assert.equal(await toggle.evaluate(element => element === document.activeElement), true, 'Closing returns focus to the mobile toggle');
  } else {
    // The introduction now links to the protocol. Click non-interactive text below the menu.
    const homeURL = page.url();
    await page.locator('.home-steps h3').first().click();
    assert.equal(page.url(), homeURL, 'Dismissing the menu keeps the current page');
    assert.equal(await page.locator('vcp-header .dropdown.active').count(), 0, 'Clicking outside closes the desktop panel');
  }
  const ltep = routeFor('/vap/ltep/', language);
  assert.ok(hrefs.includes(ltep), 'A direct LTEP link follows the current language');
  if (mobile) await toggle.click();
  const launch = nav.locator('.vcp-directory-launch');
  await launch.click();
  const dialog = page.locator('.vcp-directory dialog[open]');
  const links = dialog.locator('nav a');
  await links.first().waitFor({state: 'attached'});
  const xml = fs.readFileSync(path.join(__dirname, '../../sitemap.xml'), 'utf8');
  const targets = [...xml.matchAll(/<loc>([^<]+)<\/loc>/g)].map(m => new URL(m[1]).pathname);
  assert.ok(targets.includes(ltep));
  const expected = [...new Set([...targets, '/regtech/demo/', '/vcc/demo/'])].sort();
  assert.deepEqual(await links.evaluateAll(nodes => nodes.map(a => a.pathname).sort()), expected,
    'The menu includes every sitemap entry and both public demos exactly once');
  const originalOrder = await links.evaluateAll(nodes => nodes.map(a => a.pathname));
  const search = dialog.locator('input');
  const firstMatch = dialog.locator('nav a:not([hidden])').first();
  for (const query of ['VCP', ' ｖＣｐ ', 'VeritasChainProtocol', 'VeritasChain Protocol']) {
    await search.fill(query);
    assert.equal(await firstMatch.getAttribute('href'), routeFor('/what-is-vcp/', language), query);
    assert.match(await firstMatch.innerText(), /VeritasChain Protocol/);
  }
  const alternate = language === 'ja' ? 'en' : 'ja';
  await dialog.locator('select.language').selectOption(alternate);
  assert.equal(await firstMatch.getAttribute('href'), routeFor('/what-is-vcp/', alternate));
  await dialog.locator('select.language').selectOption('');
  await search.fill('');
  assert.deepEqual(await links.evaluateAll(nodes => nodes.map(a => a.pathname)), originalOrder,
    'Clearing a VCP search restores the whole directory in its original order');
  const vap = routeFor('/vap/', language);
  const question = {en: 'What is VAP?', ja: 'VAPとは？', zh: '什么是VAP？'}[language];
  for (const query of ['VAP', '　ｖＡｐ　', question, 'Verifiable AI Provenance', 'VerifiableAIProvenanceFramework', 'Verifiable AI Provenance Framework']) {
    await search.fill(query);
    assert.equal(await firstMatch.getAttribute('href'), vap, query);
    assert.match(await firstMatch.innerText(), /Verifiable AI Provenance Framework/);
  }
  await search.fill('vap');
  await dialog.locator('select.language').selectOption(alternate);
  assert.equal(await firstMatch.getAttribute('href'), routeFor('/vap/', alternate));
  await dialog.locator('select.language').selectOption('');
  const selectTopic = async index => {
    const select = dialog.locator('select.topic');
    if (await select.isVisible()) await select.selectOption(String(index));
    else await dialog.locator('.topics button').nth(index).click();
  };
  await selectTopic(11); // Blog
  assert.equal(await dialog.locator('a[href="' + vap + '"]').isVisible(), false);
  await selectTopic(2); // VAP and profiles
  assert.equal(await firstMatch.getAttribute('href'), vap);
  await selectTopic(0);
  await search.fill('VAP LTEP');
  assert.equal(await dialog.locator('a[href="' + vap + '"]').isVisible(), false);
  await search.fill('');
  assert.deepEqual(await links.evaluateAll(nodes => nodes.map(a => a.pathname)), originalOrder,
    'Clearing a VAP search restores the whole directory in its original order');
  await dialog.locator('input').fill('LTEP');
  await dialog.locator('select.language').selectOption(language);
  await dialog.locator('a[href="' + ltep + '"]').waitFor({state: 'visible'});
  assert.ok(await dialog.locator('nav a:not([hidden])').evaluateAll((rows, lang) =>
    rows.every(a => a.hreflang === lang), language));
  await dialog.locator('.close').click();
  await dialog.waitFor({state: 'detached'});
  assert.ok(await launch.evaluate(e => e === document.activeElement), 'Directory returns focus to the menu');
  if (mobile) await toggle.click();
  return { groups: count, localizedLinks: hrefs.length, mobileMenu: mobile ? 'keyboard open, all groups and close passed' : 'all groups keyboard reachable' };
}

// A system interruption may leave a touch with no matching end event.
// Exercise the actual canvas and animation loop with reduced motion initially on.
async function checkTouchGlobe(page) {
  const globe = page.locator('.outreach-earth');
  const control = page.locator('.outreach-gesture button');
  await control.waitFor({ state: 'visible' });
  await globe.scrollIntoViewIfNeeded();
  assert.equal(await control.getAttribute('data-spinning'), 'false');
  const box = await globe.boundingBox();
  const touch = (type, id, shift) => globe.dispatchEvent(type, {
    pointerType: 'touch', pointerId: id, isPrimary: true, bubbles: true, button: 0,
    clientX: box.x + box.width / 2 + shift, clientY: box.y + box.height / 2
  });
  const snapshot = () => globe.evaluate(el => el.toDataURL());
  const paint = () => page.evaluate(() => new Promise(resolve =>
    requestAnimationFrame(() => requestAnimationFrame(() => resolve()))));
  await paint();
  const initial = await snapshot();
  await touch('pointerdown', 41, 0); // Deliberately omit the end of this gesture.
  await touch('pointerdown', 42, 40);
  await touch('pointermove', 42, -45);
  await touch('pointerup', 42, -45);
  await paint();
  assert.ok(await snapshot() !== initial, 'A fresh touch recovers from a missing pointerup');
  assert.equal(await control.getAttribute('data-spinning'), 'false', 'A swipe respects pause');

  await control.click();
  await touch('pointerdown', 43, -40);
  await touch('pointermove', 43, 45);
  await touch('pointerup', 43, 45);
  await paint();
  assert.equal(await control.getAttribute('data-spinning'), 'true', 'Swiping preserves playback');
  // With reduced motion, the only change after release is resumed autoplay.
  await page.waitForFunction(before => document.querySelector('.outreach-earth').toDataURL() !== before,
    await snapshot(), { polling: 180, timeout: 6000 });
  await control.click();
  assert.equal(await control.getAttribute('data-spinning'), 'false');
  return 'interrupted touch, next swipe, pause and resume passed';
}

// These homepages deliberately link to English technical pages while those
// translations are unavailable. Keep the complete homepage switcher local.
async function checkLocalizedHome(browser, language, viewport) {
  const file = language + '/index.html';
  const instance = await openPage(browser, file, 'homepage', false, viewport, '');
  const { page, errors } = instance;
  const name = language + '-' + viewport.width;
  try {
    page.setDefaultTimeout(5000);
    await page.waitForSelector('vcp-header .nav-toggle, vcp-header .main-nav', { state: 'attached' });
    await settle(page);
    const consent = page.locator('#vso-analytics-panel');
    if (await consent.isVisible()) {
      const decline = consent.locator('button').first();
      assert.equal(await decline.innerText(), {ko:'거부', es:'Rechazar', fr:'Refuser'}[language]);
      await decline.click();
    }
    await assertNoHorizontalOverflow(page, name);
    assert.equal(await page.locator('main > section').count(), 8);
    assert.equal(await page.locator('main h1').getAttribute('lang'), language);
    assert.equal(await page.locator('.news-row').count(), 3);
    assert.equal(await page.locator('vcp-header .nav-logo').getAttribute('href'), '/' + language + '/');
    assert.equal(await page.locator('vcp-footer').getAttribute('lang'), language);
    assert.equal(await page.locator('.home-actions a').last().getAttribute('href'), '/vcp/developers/');
    assert.equal(await page.locator('#faq details').count(), 4);
    assert.ok(await page.locator('.outreach-earth').isVisible());
    await page.screenshot({ path: path.join(output, name + '-above-fold.png'), animations: 'disabled' });
    if (viewport.width === 390) await checkTouchGlobe(page);
    const mobile = viewport.width <= 1024;
    if (mobile) await page.locator('vcp-header .nav-toggle').click();
    const menu = page.locator('vcp-header .language-menu');
    const toggle = menu.locator('.dropdown-toggle');
    if (mobile) await toggle.click();
    else await toggle.focus();
    await menu.locator('a').first().waitFor({ state: 'visible' });
    assert.equal(await menu.locator('a').count(), 6);
    assert.equal(await menu.locator('[aria-current="page"]').getAttribute('hreflang'), language);
    assert.deepEqual(await menu.locator('a').evaluateAll(items => Object.fromEntries(
      items.map(link => [link.hreflang, link.getAttribute('href')])
    )), {en:'/',ja:'/ja/',zh:'/zh/',ko:'/ko/',es:'/es/',fr:'/fr/'});
    if (mobile) await checkMobileLanguageSpace(page);
    await assertNoHorizontalOverflow(page, name + ' language panel');
    assert.deepEqual(errors, []);
    return {file, language, viewport, failures: []};
  } finally {
    await instance.context.close();
  }
}

async function checkPage(browser, language, viewport) {
  const file = language === 'en' ? 'index.html' : language + '/index.html';
  const name = language + '-' + viewport.width;
  let instance;
  const result = { file, language, viewport, failures: [], screenshots: [name + '-above-fold.png', name + '-full.png'] };
  try {
    instance = await openPage(browser, file, 'homepage', false, viewport, '');
    const { page, errors } = instance;
    page.setDefaultTimeout(5000);
    await page.waitForFunction(() => document.querySelector('vcp-header .nav-menu') && document.querySelector('vcp-footer footer'));
    await settle(page);
    await page.screenshot({ path: path.join(output, name + '-above-fold.png'), animations: 'disabled' });
    await page.screenshot({ path: path.join(output, name + '-full.png'), fullPage: true, animations: 'disabled' });
    assert.equal(await page.locator('main h1').count(), 1, 'One primary heading');
    assert.equal(await page.locator('main > section').count(), 8, 'Eight homepage sections');
    result.dimensions = await assertNoHorizontalOverflow(page, language + ' ' + viewport.width + ' initial');

    const protocol = page.locator('.home-intro a[href="' + routeFor('/what-is-vcp/', language) + '"]');
    assert.equal(await protocol.isVisible(), true, 'The introduction links to the local VCP explanation');
    assert.match(await protocol.innerText(), /VeritasChain Protocol\s*[(（]VCP[)）]/, 'The link names the protocol and its abbreviation');
    const framework = page.locator('.home-intro a[href="' + routeFor('/vap/', language) + '"]');
    assert.equal(await framework.isVisible(), true, 'The introduction links to the local VAP explanation');
    assert.match(await framework.innerText(), /VAP/);
    const heroLinks = await page.locator('.home-actions a').evaluateAll(links => links.map(link => link.getAttribute('href')));
    assert.deepEqual(heroLinks, ['/explorer/app/', routeFor('/vcp/developers/', language)], 'Primary actions are demo and localized implementation resources');
    assert.equal(await page.locator('main > .home-hero + .section-news').count(), 1, 'Announcements immediately follow the hero');
    assert.equal(await page.locator('.section-news .news-row').count(), 3, 'Latest three announcements');
    assert.equal(await page.locator('.home-profile-table tbody tr').count(), 3, 'Three principal domain profile entries');
    assert.equal(await page.locator('.home-profile-table a[href*="/vap/lap/"]').count(), 0, 'External LAP proposal is outside the profile table');
    assert.equal(await page.locator('#related-lap-proposal a[href*="/vap/lap/"]').count(), 1, 'Related external LAP proposal remains linked separately');

    result.skipLink = await checkSkipLink(page);
    result.navigation = await checkNavigation(page, language, viewport, name);
    if (viewport.width === 390) result.globe = await checkTouchGlobe(page);
    const status = page.locator('#current-status');
    await status.scrollIntoViewIfNeeded();
    assert.equal(await status.isVisible(), true, 'Current status is visible');
    assert.equal(await status.locator('a[href="' + routeFor('/certified/', language) + '"]').isVisible(), true, 'Current certification status is linked');
    assert.equal(await status.locator('a[href="' + routeFor('/vso/corrections/', language) + '"]').isVisible(), true, 'Corrections are linked');
    const questions = page.locator('#faq details');
    await questions.first().locator('summary').click();
    assert.equal(await questions.first().getAttribute('open'), '', 'FAQ works without custom scripting');
    await assertNoHorizontalOverflow(page, language + ' ' + viewport.width + ' status');
    assert.deepEqual(errors, [], 'No JavaScript page errors');
    result.blockedOrigins = [...instance.blocked].sort();
    result.pageErrors = [...errors];
  } catch (error) {
    result.failures.push(error.message);
    if (instance) {
      result.pageErrors = [...instance.errors];
      result.blockedOrigins = [...instance.blocked].sort();
      await instance.page.screenshot({ path: path.join(output, name + '-failure.png'), animations: 'disabled' }).catch(() => {});
    }
  } finally {
    if (instance) await instance.context.close();
  }
  return result;
}

// The dated article supplies its own translation destinations in a static context bar.
// Exercise the real document so those rules cannot silently shrink the global bar.
async function checkEditorialHeader(browser, viewport) {
  const file = 'vso/announcements/2026-12-05-vap-ltep-proposal/ja/index.html';
  const { context, page, errors } = await openPage(browser, file, 'default', false, viewport, '');
  try {
    const nav = page.locator('vcp-header .main-nav');
    const shell = nav.locator('.nav-container');
    const section = page.locator('header.vso-context-bar');
    const group = nav.locator('.dropdown-toggle').first();
    await shell.waitFor({ state: 'visible' });
    const shellBounds = await shell.boundingBox();
    assert.equal(shellBounds.width, Math.min(viewport.width, 1184), 'Header uses the full available track');
    assert.ok((await section.boundingBox()).y >= 56, 'The local links start below the fixed bar');
    const localLanguages = section.locator('nav a[hreflang]');
    const languageMenu = nav.locator('.nav-menu .language-menu');
    const menuLanguages = languageMenu.locator('a[hreflang]');
    const destinations = links => links.evaluateAll(items => items.map(a => a.getAttribute('href')).sort());
    assert.equal(await localLanguages.count(), 3, 'Static article keeps all three language links');
    assert.deepEqual(await destinations(menuLanguages), await destinations(localLanguages), 'Menu preserves the article’s own translation URLs');
    assert.equal(await languageMenu.locator('a[aria-current="page"]').getAttribute('href'), '/' + file.replace(/index\.html$/, ''));
    assert.equal(await section.locator('a[aria-current="page"]').textContent(), '日本語');
    for (const link of await localLanguages.all()) assert.equal(await link.isVisible(), false, 'Enhanced page does not repeat language links');
    assert.ok(await section.locator('a[href="/vso/announcements/ja/"]').isVisible(), 'Local archive navigation remains available');
    await page.emulateMedia({ media: 'print' });
    for (const link of await localLanguages.all()) assert.ok(await link.isVisible(), 'Static language links remain in print');
    await page.emulateMedia({ media: 'screen' });
    const logo = nav.locator('.nav-logo img');
    assert.ok(await logo.evaluate(image => image.complete && image.naturalWidth > 0), 'Official logo has loaded');
    const mobile = viewport.width <= 1024;
    if (mobile) {
      const toggle = nav.locator('.nav-toggle');
      await toggle.focus();
      await page.keyboard.press('Tab');
      assert.equal(await section.locator('a').first().evaluate(a => a === document.activeElement), true, 'Tab skips the closed menu');
      assert.equal(await group.getAttribute('aria-expanded'), 'false');
      const cdp = await context.newCDPSession(page);
      const { root } = await cdp.send('DOM.getDocument');
      const { nodeId } = await cdp.send('DOM.querySelector', { nodeId: root.nodeId, selector: '#vcp-nav-menu button' });
      const { nodes } = await cdp.send('Accessibility.getPartialAXTree', { nodeId, fetchRelatives: false });
      assert.ok(nodes[0]?.ignored, 'The closed menu is excluded from the browser accessibility tree');
      await cdp.detach();
      await toggle.click();
    }
    await group.focus();
    await page.keyboard.press('ArrowDown');
    assert.equal(await group.getAttribute('aria-expanded'), 'true');
    assert.ok(await nav.locator('.dropdown-menu a').first().evaluate(a => a === document.activeElement));
    await page.keyboard.press('Escape');
    assert.equal(await group.getAttribute('aria-expanded'), 'false');
    await languageMenu.locator('.dropdown-toggle').focus();
    await page.keyboard.press('ArrowDown');
    for (const link of await menuLanguages.all()) assert.ok(await link.isVisible(), 'Article language is reachable in navigation');
    await page.keyboard.press('Escape');
    await assertNoHorizontalOverflow(page, 'Editorial header ' + viewport.width);
    assert.deepEqual(errors, []);
    return { file, viewport, failures: [], shellWidth: shellBounds.width };
  } finally { await context.close(); }
}

// Main content must meet the fixed header, or the local context row on an editorial page.
async function checkHeaderSpacing(browser, route, viewport) {
  const file = route + 'index.html';
  const { context, page } = await openPage(browser, file, 'default', false, viewport, '');
  try {
    const nav = page.locator('vcp-header .main-nav');
    await nav.waitFor({ state: 'visible' });
    const editorial = route.startsWith('blog/');
    const section = page.locator('body > header.vso-context-bar');
    const content = page.locator(editorial ? 'body > header.vso-context-bar + section' : 'body > vcp-header + div');
    const languageMenu = nav.locator('.nav-menu .language-menu');
    const active = languageMenu.locator('a[aria-current="page"]');
    assert.equal(await active.getAttribute('href'), '/' + route);
    const base = '/' + route.replace(/(?:ja|zh)\/$/, '');
    const destinations = await languageMenu.locator('a[hreflang]').evaluateAll(items => items.map(a => a.getAttribute('href')).sort());
    assert.deepEqual(destinations, [base, base + 'ja/', base + 'zh/'].sort(), 'Switching language keeps the same translated page');
    const navBounds = await nav.boundingBox();
    const contentBounds = await content.boundingBox();
    let headerBottom = navBounds.y + navBounds.height;
    if (editorial) {
      const sectionBounds = await section.boundingBox();
      assert.ok(Math.abs(sectionBounds.y - headerBottom) <= 1, file + ': context row must meet the fixed menu');
      headerBottom = sectionBounds.y + sectionBounds.height;
    }
    const contentGap = contentBounds.y - headerBottom;
    assert.ok(Math.abs(contentGap) <= 1, file + ': content must follow the header; gap ' + contentGap);
    await assertNoHorizontalOverflow(page, file + ' ' + viewport.width);
    return { file, viewport, contentGap, failures: [] };
  } finally { await context.close(); }
}

// These historical templates carried article-local styles and links into the shared header.
const historicalPosts = [
  '2026-01-19-eu-ai-act-vcp-v1-1-cryptographic-audit-trails',
  '2026-01-20-five-incidents-algorithmic-trading-flight-recorder',
  '2026-01-20-vericapture-cpp-vcp-contribution',
  '2026-01-22-cap-srp-cryptographic-proof-ai-refused',
  '2026-01-22-vcp-v1-1-eu-ai-act-compliance-guide'
];

async function checkHistoricalHeader(browser, slug, viewport) {
  const route = '/blog/posts/' + slug + '/';
  const file = route.slice(1) + 'index.html';
  const { context, page } = await openPage(browser, file, 'default', false, viewport, '');
  try {
    const brand = page.locator('vcp-header .nav-logo .logo-text');
    await brand.waitFor({ state: 'visible' });
    const paint = await brand.evaluate(el => {
      const style = getComputedStyle(el);
      return { color: style.color, fill: style.webkitTextFillColor, background: style.backgroundImage };
    });
    assert.equal(paint.background, 'none', file + ': wordmark has an article background image');
    assert.equal(paint.fill, paint.color, file + ': wordmark text fill must use the navigation ink');
    assert.doesNotMatch(paint.fill, /transparent|rgba\([^)]*, 0\)/, file + ': wordmark text is transparent');

    const expected = [['Back to Blog', '/blog/', null]];
    if (slug.startsWith('2026-01-22-')) {
      expected.push(['VCP specification', 'https://github.com/veritaschain/vcp-spec', null],
        ['English', route, 'page']);
    }
    const links = page.locator('header.vso-context-bar a');
    const actual = await links.evaluateAll(items => items.map(a => [a.textContent.trim(), a.getAttribute('href'), a.getAttribute('aria-current')]));
    assert.deepEqual(actual, expected, file + ': local navigation must match this article');
    for (const link of await links.all()) assert.ok(await link.isVisible(), file + ': local link hidden');
    assert.equal(await page.locator('vcp-header .language-menu').count(), 0, file + ': no language menu without an alternate translation');
    return { file, viewport, paint, links: actual, failures: [] };
  } finally { await context.close(); }
}

// Narrow cards must keep long addresses readable even when a site's web font is wider.
async function checkNarrowText(browser, file, selector, expectedEmail) {
  const viewport = { width: 320, height: 800 };
  const { context, page } = await openPage(browser, file, 'default', false, viewport, '');
  try {
    const target = page.locator(selector);
    assert.equal(await target.count(), 1, file + ': expected contact or source note');
    assert.ok(await target.isVisible(), file + ': text must stay visible');
    if (expectedEmail) {
      assert.equal(await target.getAttribute('href'), 'mailto:' + expectedEmail);
      assert.equal((await target.innerText()).trim(), expectedEmail);
    } else {
      assert.match(await target.innerText(), /^https:\/\/www\.marigold\.cz\/tech-news\//);
    }
    const bounds = await target.evaluate(el => {
      const container = el.parentElement.getBoundingClientRect();
      const range = document.createRange();
      range.selectNodeContents(el);
      const lines = [...range.getClientRects()].filter(r => r.width > 0);
      return {
        lines: lines.length,
        fits: lines.length > 0 && lines.every(r => r.left >= Math.max(0, container.left) - 1 &&
          r.right <= Math.min(innerWidth, container.right) + 1),
        wrap: getComputedStyle(el).overflowWrap
      };
    });
    assert.ok(bounds.fits, file + ': text fragments must fit inside their container and viewport');
    assert.equal(bounds.wrap, 'anywhere', file + ': long unbroken text can wrap');
    if (!expectedEmail) assert.ok(bounds.lines > 1, file + ': the source URL wraps across lines');
    await assertNoHorizontalOverflow(page, file + ' at 320px');
    return { file, viewport, bounds, failures: [] };
  } finally { await context.close(); }
}

// A full-width summary can be far outside its column without causing page overflow.
async function checkVapReferences(browser, language) {
  const file = routeFor('vap/', language) + 'index.html';
  const { context, page, errors } = await openPage(browser, file, 'default', false, widths[0], '');
  const measurements = [];
  try {
    const summary = page.locator('.vap-references summary');
    const history = page.locator('.vap-references details .note');
    for (const width of [320, 390, 768, 1056, 1440, 2208]) {
      const label = file + ' at ' + width + 'px';
      await page.setViewportSize({ width, height: 844 });
      await settle(page);
      await summary.focus();
      for (const open of [false, true]) {
        if (open) await page.keyboard.press('Enter');
        assert.equal(await history.isVisible(), open, label + ': disclosure state');
        const result = await page.evaluate(() => {
          const box = selector => document.querySelector(selector).getBoundingClientRect();
          const card = box('.submission-index-link a');
          const title = box('.vap-references > .note h2');
          const toggle = box('.vap-references summary');
          const cards = document.querySelectorAll('.vap-references > .note, .vap-references details, .seo-resources, .vap-research-update, .vap-research-resources');
          const text = document.querySelectorAll('.vap-references h2, .vap-references p, .vap-contacts p');
          return {
            edgeError: Math.max(...[...cards].map(e => {
              const r = e.getBoundingClientRect();
              return Math.max(Math.abs(card.left - r.left), Math.abs(card.right - r.right));
            })),
            insetError: Math.abs(title.left - box('.vap-references summary h2').left),
            historyError: document.querySelector('.vap-references details').open
              ? Math.abs(title.left - box('.vap-references details p').left) : null,
            height: toggle.height,
            textFits: [...text].every(e => e.scrollWidth <= e.clientWidth + 1)
          };
        });
        assert.ok(result.edgeError <= 1 && result.insetError <= 1, label + ': align card edges and summary text');
        if (open) assert.ok(result.historyError <= 1, label + ': align expanded history text');
        assert.ok(result.height >= 44 && result.textFits, label + ': readable disclosure and wrapped text');
        await assertNoHorizontalOverflow(page, label);
        measurements.push({ width, open, ...result });
      }
      await page.keyboard.press('Space');
      assert.equal(await history.isVisible(), false, label + ': Space closes history');
    }
    assert.deepEqual(errors, [], file + ': unexpected browser errors');
    return { file, measurements, failures: [] };
  } finally { await context.close(); }
}

// Cover translated page types that can overflow even when the homepage fits.
async function checkResponsiveContent(browser, language) {
  const routes = ['certified/cab/', 'docs/brokers/', 'certified/faq/', 'standardization/'];
  if (language !== 'en') routes.push('vap/eip/', 'blog/posts/2026-02-06-saaspocalypse-flight-recorder/');
  const measurements = [];
  for (const route of routes) {
    const file = routeFor(route, language) + 'index.html';
    const { context, page, errors } = await openPage(browser, file, 'default', false, { width: 320, height: 800 }, '');
    try {
      if (route === 'certified/faq/') {
        const answers = page.locator('.faq-answer');
        const longest = await answers.evaluateAll(items => {
          const heights = items.map(a => a.scrollHeight);
          return heights.indexOf(Math.max(...heights));
        });
        const answer = answers.nth(longest);
        await answer.locator('..').locator('button').first().press('Enter');
        await settle(page);
        assert.ok(await answer.evaluate(a => a.classList.contains('active') && a.scrollHeight <= a.clientHeight + 1),
          file + ': the entire expanded answer must be readable');
      }
      for (const width of [320, 768, 1024, 1440]) {
        await page.setViewportSize({ width, height: 900 });
        await settle(page);
        const label = file + ' at ' + width + 'px';
        await assertNoHorizontalOverflow(page, label);
        if (route === 'certified/cab/' || route === 'docs/brokers/') {
          const flow = page.locator(route === 'certified/cab/' ? '.cab-flow' : '.broker-flow');
          const data = await flow.evaluate(e => ({
            layout: getComputedStyle(e).flexDirection,
            fits: e.scrollWidth <= e.clientWidth + 1
          }));
          assert.ok(data.fits, label + ': diagram fits its column');
          assert.equal(data.layout, width < 1024 ? 'column' : 'row', label + ': diagram orientation');
        }
        if (route === 'standardization/') {
          const error = await page.evaluate(() => {
            const link = document.querySelector('.submission-index-link a').getBoundingClientRect();
            const archive = document.querySelector('#regulatory-outreach').getBoundingClientRect();
            return Math.max(Math.abs(link.left - archive.left), Math.abs(link.right - archive.right));
          });
          assert.ok(error <= 1, label + ': match the archive and submission link edges');
        }
        if (route === 'vap/eip/' && width === 320) {
          const cards = page.locator('.eip-timeline .inline-block');
          assert.ok(await cards.evaluateAll(items => items.length > 1 && items.every(e => e.clientWidth >= 200)),
            label + ': keep timeline cards readable');
        }
        measurements.push({ file, width });
      }
      assert.deepEqual(errors, [], file + ': unexpected browser errors');
    } finally { await context.close(); }
  }
  return { language, measurements, failures: [] };
}

async function main() {
  fs.mkdirSync(output, { recursive: true });
  const browser = await chromium.launch({
    executablePath: process.env.CSS_BROWSER_PATH || undefined,
    headless: true,
    args: ['--no-sandbox', '--hide-scrollbars', '--disable-lcd-text', '--force-color-profile=srgb']
  });
  const report = {
    browser: browser.version(),
    network: 'All requests intercepted by openPage; local files only, external fonts/icons omitted.',
    scope: 'EN/JA/ZH/KO/ES/FR homepages at 1440, 390 and 360 pixels, plus the three Explorer landing pages, EIP/PAP status banners, the dated Japanese notice and six historical English posts at 1440 and 390 pixels, seven contact/media pages at 320 pixels and the VAP disclosures at six widths from 320 to 2208 pixels, plus translated diagrams, FAQ answers, archive edges, timelines and historical statistics cards; content, routes, navigation, FAQ and horizontal overflow.',
    cases: []
  };
  try {
    for (const language of ['en', 'ja', 'zh']) {
      for (const viewport of widths) {
        const result = await checkPage(browser, language, viewport);
        report.cases.push(result);
        console.log((result.failures.length ? 'FAIL' : 'PASS') + ' homepage ' + language + ' ' + viewport.width + 'px' + (result.failures.length ? ': ' + result.failures.join('; ') : ''));
        fs.writeFileSync(path.join(output, 'report.json'), JSON.stringify(report, null, 2) + '\n');
      }
    }
    for (const language of ['ko', 'es', 'fr']) {
      for (const viewport of widths) {
        report.cases.push(await checkLocalizedHome(browser, language, viewport));
        console.log('PASS homepage ' + language + ' ' + viewport.width + 'px');
      }
    }
    for (const language of ['en', 'ja', 'zh']) {
      report.cases.push(await checkResponsiveContent(browser, language));
      console.log('PASS translated responsive content ' + language);
      report.cases.push(await checkVapReferences(browser, language));
      console.log('PASS VAP reference layout and keyboard disclosure ' + language);
    }
    for (const viewport of widths.slice(0, 2)) {
      report.cases.push(await checkEditorialHeader(browser, viewport));
      console.log('PASS editorial header ' + viewport.width + 'px');
      for (const route of [
        'explorer/', 'explorer/ja/', 'explorer/zh/', 'vap/eip/ja/', 'vap/pap/ja/',
        'blog/posts/2026-01-27-verification-imperative-eu-regulatory-convergence/'
      ]) {
        report.cases.push(await checkHeaderSpacing(browser, route, viewport));
        console.log('PASS header spacing ' + route + ' ' + viewport.width + 'px');
      }
    }
    for (const slug of historicalPosts) {
      for (const viewport of widths.slice(0, 2)) {
        report.cases.push(await checkHistoricalHeader(browser, slug, viewport));
        console.log('PASS historical header ' + slug + ' ' + viewport.width + 'px');
      }
    }
    const narrowCases = [
      ...['', 'ja/', 'zh/'].map(prefix => [prefix + 'certified/thanks.html', 'a.receipt-contact', 'certified@veritaschain.org']),
      ['clarification/index.html', 'a.clarification-email-address', 'support@veritaschain.org'],
      ...['', 'ja/', 'zh/'].map(prefix => ['media/' + prefix + 'index.html', '.media-source-note > p > code'])
    ];
    for (const [file, selector, email] of narrowCases) {
      report.cases.push(await checkNarrowText(browser, file, selector, email));
      console.log('PASS narrow text ' + file + ' 320px');
    }
    fs.writeFileSync(path.join(output, 'report.json'), JSON.stringify(report, null, 2) + '\n');
  } finally { await browser.close(); }
  const failures = report.cases.filter(result => result.failures.length);
  console.log(JSON.stringify({ cases: report.cases.length, failures: failures.length, evidence: output }));
  assert.equal(failures.length, 0, 'Homepage acceptance checks failed; inspect homepage/report.json');
}

if (require.main === module) main().catch(error => { console.error(error); process.exitCode = 1; });
module.exports = { checkPage, assertNoHorizontalOverflow, main };

