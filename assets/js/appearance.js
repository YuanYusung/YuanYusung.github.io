// Persist an explicit theme choice, falling back to the system preference.
(() => {
  const root = document.documentElement;
  const toggle = document.querySelector('#theme-toggle a');
  const icon = document.querySelector('#theme-icon');
  const system = matchMedia('(prefers-color-scheme: dark)');
  let preference;
  try { preference = localStorage.getItem('theme'); } catch {}

  function apply() {
    const dark = preference === 'dark' || (preference !== 'light' && system.matches);
    if (dark) root.dataset.theme = 'dark';
    else delete root.dataset.theme;
    icon?.classList.toggle('fa-sun', !dark);
    icon?.classList.toggle('fa-moon', dark);
    toggle?.setAttribute('aria-pressed', String(dark));
  }

  apply();
  system.addEventListener('change', apply);
  toggle?.addEventListener('click', event => {
    event.preventDefault();
    preference = root.dataset.theme === 'dark' ? 'light' : 'dark';
    apply();
    try { localStorage.setItem('theme', preference); } catch {}
  });
})();
