// The full list and the source links are usable without this enhancement.
(() => {
  const root = document.getElementById('directory');
  const search = root.querySelector('#query');
  const area = root.querySelector('#area');
  const buttons = [...root.querySelectorAll('[data-filter]')];
  const clear = root.querySelector('#reset');
  const count = root.querySelector('#count');
  const aliases = {
    JP: 'にほん ニホン にっぽん ニッポン', US: 'USA America アメリカ 米 アメリカ合衆国',
    GB: 'UK Britain イギリス 連合王国', KR: 'Korea 大韓民国', HK: 'ホンコン',
    AE: 'UAE', CZ: 'Czech Republic', CI: 'Ivory Coast', CD: 'DRC',
    FM: 'Micronesia', CH: 'スイス連邦', PS: 'Palestinian Territories', MO: 'Macau'
  };
  const normalize = text => text.normalize('NFKC').toLowerCase()
    .replace(/[ぁ-ゖ]/g, c => String.fromCharCode(c.charCodeAt(0) + 96))
    .normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[\s.・'’,-]/g, '');
  const collator = new Intl.Collator(document.documentElement.lang);
  const regions = [...root.querySelectorAll('[data-area]')].map(section => {
    const list = section.querySelector('ul');
    const rows = [...list.children].map(node => {
      const {code, record, names} = node.dataset;
      const name = node.querySelector('.name').textContent;
      const terms = [names, aliases[code] || ''].map(normalize);
      return { node, name, code: code.toLowerCase(), record, terms };
    });
    rows.sort((a, b) => collator.compare(a.name, b.name));
    list.append(...rows.map(row => row.node));
    return {section, total: section.querySelector('h3 span'), rows};
  });

  const codes = new Set(regions.flatMap(group => group.rows.map(row => row.code)));
  let active = 'all';
  function update() {
    const query = normalize(search.value);
    const exactCode = codes.has(query);
    let visible = 0;
    for (const {section, total, rows} of regions) {
      const here = !area.value || area.value === section.dataset.area;
      let matched = 0;
      for (const {node, record, code, terms} of rows) {
        const spec = active === 'all' || record === 'both' || record === active;
        const name = exactCode ? query === code : terms.some(text => text.includes(query));
        node.hidden = !(here && spec && name);
        if (!node.hidden) matched++;
      }
      section.hidden = matched === 0;
      total.textContent = matched;
      visible += matched;
    }
    for (const button of buttons) {
      button.setAttribute('aria-pressed', String(button.dataset.filter === active));
    }
    count.textContent = visible === 1 && document.documentElement.lang === 'en'
      ? 'Showing 1 destination' : count.dataset.format.replace('{count}', visible);
    clear.hidden = !search.value && active === 'all' && !area.value;
    root.querySelector('#empty').hidden = visible !== 0;
  }
  search.addEventListener('input', update);
  area.addEventListener('change', update);
  for (const button of buttons) button.addEventListener('click', () => {
    active = button.dataset.filter;
    update();
  });
  clear.addEventListener('click', () => {
    search.value = area.value = '';
    active = 'all';
    update();
    search.focus({preventScroll: true});
  });
  root.querySelector('#controls').hidden = false;
  update();
})();
