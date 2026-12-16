(() => {
  const input = document.querySelector('#diagram-query');
  const buttons = [...document.querySelectorAll('[data-filter]')];
  const cards = [...document.querySelectorAll('.card[data-label]')];
  const count = document.querySelector('#diagram-count');
  const empty = document.querySelector('#diagram-empty');
  if (!input || !count || !empty) return;
  let filter = 'all';
  const normalize = (value) => value.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/#/g, '');
  const readQuery = () => {
    const query = normalize(input.value).trim().split(/\s+/).filter(Boolean);
    let found = 0;
    cards.forEach((card) => {
      const visible = (filter === 'all' || filter === card.dataset.label)
        && query.every((word) => normalize(card.textContent).includes(word));
      card.hidden = !visible;
      if (visible) found++;
    });
    count.textContent = `${found} of ${cards.length} diagrams`;
    empty.hidden = found > 0;
  };
  const clear = () => {
    input.value = '';
    filter = 'all';
    buttons.forEach((button) => button.setAttribute('aria-pressed', String(button.dataset.filter === 'all')));
    readQuery();
    input.focus();
  };
  input.addEventListener('input', readQuery);
  input.addEventListener('keydown', (event) => { if (event.key === 'Escape') clear(); });
  buttons.forEach((button) => button.addEventListener('click', () => {
    filter = button.dataset.filter;
    buttons.forEach((other) => other.setAttribute('aria-pressed', String(button === other)));
    readQuery();
  }));
  document.querySelector('#diagram-reset')?.addEventListener('click', clear);
  document.querySelector('#diagram-controls').hidden = false;
  readQuery();
})();
