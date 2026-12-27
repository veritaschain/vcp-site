// Enhance the published examples. Without script, all cases and worksheets remain readable.
(() => {
  const lab = document.getElementById('main');
  const find = selector => lab.querySelector(selector);
  const trials = [...lab.querySelectorAll('.ids button')];
  const choices = [...lab.querySelectorAll('.choices button')];
  const cases = trials.map(button => document.getElementById(button.dataset.trial));
  const answer = find('#answer');
  const feedback = find('#feedback');
  const next = find('#next');
  const byHash = () => cases.findIndex(record => '#' + record.id === location.hash);
  let active = 0;

  function select(index) {
    active = index;
    const record = cases[active];
    const nextIndex = (active + 1) % cases.length;
    trials.forEach((button, i) => button.setAttribute('aria-pressed', String(i === active)));
    choices.forEach(button => button.setAttribute('aria-pressed', 'false'));
    answer.hidden = true;
    find('#hint').hidden = false;
    find('#case').textContent = record.id;
    find('#obs').textContent = record.querySelector('.observation').textContent;
    next.querySelector('span').textContent = cases[nextIndex].id;
  }

  function switchTrial(index) {
    select(index);
    // Preserve a link to a trial, never a reader's answer.
    if (location.protocol === 'https:' || location.protocol === 'http:') {
      history.replaceState(null, '', '#' + cases[index].id);
    }
    trials[index].focus({preventScroll: true});
    find('.mast').scrollIntoView({block: 'nearest'});
  }

  function choose(index) {
    const record = cases[active];
    choices.forEach((button, i) => button.setAttribute('aria-pressed', String(i === index)));
    feedback.textContent = record.id + '　/　' + (index === Number(record.dataset.answer)
      ? feedback.dataset.correct : feedback.dataset.review);
    find('#result').textContent = record.querySelector('.conclusion').textContent;
    find('#why').textContent = record.querySelector('.explanation').textContent;
    find('#ask').textContent = record.querySelector('.request').textContent;
    find('#csv').href = record.querySelector('a[download]').href;
    find('#hint').hidden = true;
    answer.hidden = false;
    find('#result').focus({preventScroll: true});
    answer.scrollIntoView({block: 'nearest'});
  }

  trials.forEach((button, i) => button.addEventListener('click', () => switchTrial(i)));
  choices.forEach((button, i) => button.addEventListener('click', () => choose(i)));
  next.addEventListener('click', () => switchTrial((active + 1) % cases.length));
  window.addEventListener('hashchange', () => {
    if (byHash() >= 0) switchTrial(byHash());
  });
  select(Math.max(0, byHash()));
  find('#records').hidden = true;
  find('.right').hidden = false;
  find('.ids').hidden = false;
  find('.ledger').hidden = false;
})();
