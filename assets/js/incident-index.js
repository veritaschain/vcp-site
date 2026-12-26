// Only filter index links. All records and sources remain available at their original URLs.
(() => {
  const index = document.getElementById('records');
  if (!index) return;
  const search = index.querySelector('[role="search"]');
  const query = search.querySelector('input');
  const status = search.querySelector('[role="status"]');
  const ja = document.documentElement.lang === 'ja';
  const normalize = text => text.normalize('NFKC').toLowerCase().trim();
  const groups = Array.from(index.querySelectorAll('details'), section => ({
    section,
    count: section.querySelector('summary span'),
    items: Array.from(section.querySelectorAll('li'), link => {
      const id = link.querySelector('a').hash.slice(1);
      const entry = document.getElementById(id);
      return {link, text: normalize(entry.textContent)};
    })
  }));
  const total = groups.reduce((n, group) => n + group.items.length, 0);
  const countText = n => ja ? n + '件' : String(n);
  function filter() {
    const term = normalize(query.value);
    const words = term.split(/\s+/);
    let found = 0;
    for (const {section, count, items} of groups) {
      let n = 0;
      for (const item of items) {
        item.link.hidden = !words.every(word => item.text.includes(word));
        if (!item.link.hidden) n++;
      }
      count.textContent = countText(n);
      section.hidden = !n;
      section.open = Boolean(term && n);
      found += n;
    }
    status.textContent = found
      ? (ja ? total + '件中' + found + '件を表示' : found + ' of ' + total + ' reports')
      : (ja ? '該当する記録がありません。別の語句をお試しください。' : 'No matching reports. Try another term.');
  }
  query.addEventListener('input', filter);
  search.querySelector('button').addEventListener('click', () => {
    query.value = '';
    filter();
    query.focus();
  });
  filter();
  search.hidden = false;
})();
