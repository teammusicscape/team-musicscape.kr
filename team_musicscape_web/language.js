/* Language navigation shared by the homepage and work pages. */
(() => {
  const current = new URL(window.location.href);
  const leaf = current.pathname.split('/').pop() || 'index';
  const base = leaf.replace(/\.html$/, '').replace(/-(en|zh)$/, '');
  if (!/^(index|work-\d+)$/.test(base)) return;
  document.querySelectorAll('.lang-btn').forEach(button => {
    const language = button.dataset.lang;
    if (language !== 'en' && language !== 'ko') {
      button.disabled = true;
      button.title = 'Translation not available';
      return;
    }
    button.setAttribute('aria-pressed', String(document.documentElement.lang === language));
    button.addEventListener('click', () => {
      const target = new URL(current);
      target.pathname = current.pathname.slice(0, current.pathname.lastIndexOf('/') + 1)
        + base + (language === 'en' ? '-en' : '') + '.html';
      window.location.assign(target.href);
    });
  });
})();
