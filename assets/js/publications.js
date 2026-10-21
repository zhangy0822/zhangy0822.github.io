(() => {
  const tools = document.querySelector('.publication-tools');
  if (!tools) return;
  tools.hidden = false;
  const input = document.querySelector('#paper-search');
  const buttons = [...document.querySelectorAll('[data-filter]')];
  const papers = [...document.querySelectorAll('#publication-list .publication')];
  const years = [...document.querySelectorAll('.publication-year')];
  let role = 'all';
  const update = () => {
    const query = input.value.trim().toLocaleLowerCase();
    let count = 0;
    papers.forEach(paper => {
      const match = (role === 'all' || paper.dataset.role === role) && paper.textContent.toLocaleLowerCase().includes(query);
      paper.hidden = !match;
      if (match) count++;
    });
    years.forEach(year => { year.hidden = ![...year.querySelectorAll('.publication')].some(paper => !paper.hidden); });
    document.querySelector('#paper-count').textContent = `${count} ${count === 1 ? 'paper' : 'papers'}`;
    document.querySelector('#no-papers').hidden = count !== 0;
  };
  buttons.forEach(button => button.addEventListener('click', () => {
    role = button.dataset.filter;
    buttons.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
    update();
  }));
  input.addEventListener('input', update);
})();
