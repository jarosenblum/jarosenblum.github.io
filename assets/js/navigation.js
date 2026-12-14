(() => {
  const button = document.querySelector('.nav-toggle');
  const nav = document.getElementById('primary-navigation');
  if (!button || !nav) return;
  const smallScreen = window.matchMedia('(max-width: 59.99rem)');
  const close = () => {
    button.setAttribute('aria-expanded', 'false');
    nav.classList.remove('is-open');
  };
  document.documentElement.classList.add('nav-ready');
  button.addEventListener('click', () => {
    const open = button.getAttribute('aria-expanded') !== 'true';
    button.setAttribute('aria-expanded', String(open));
    nav.classList.toggle('is-open', open);
  });
  nav.addEventListener('click', event => { if (event.target.closest('a')) close(); });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && button.getAttribute('aria-expanded') === 'true') {
      close(); button.focus();
    }
  });
  document.addEventListener('click', event => {
    if (!event.target.closest('.site-header')) close();
  });
  smallScreen.addEventListener('change', close);
})();
