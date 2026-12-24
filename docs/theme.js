(() => {
  const root = document.documentElement;
  const system = window.matchMedia('(prefers-color-scheme: dark)');
  let preference = null;
  try {
    const stored = localStorage.getItem('portfolio-theme');
    if (stored === 'light' || stored === 'dark') preference = stored;
  } catch { /* System preference remains available when storage is blocked. */ }
  const current = () => preference || (system.matches ? 'dark' : 'light');
  function apply() {
    root.dataset.theme = current();
    const button = document.querySelector('.theme-toggle');
    if (button) button.setAttribute('aria-pressed', String(current() === 'dark'));
  }
  apply();
  system.addEventListener('change', apply);
  document.addEventListener('DOMContentLoaded', () => {
    const button = document.querySelector('.theme-toggle');
    if (!button) return;
    button.hidden = false;
    apply();
    button.addEventListener('click', () => {
      preference = current() === 'dark' ? 'light' : 'dark';
      try { localStorage.setItem('portfolio-theme', preference); } catch { /* Keep this session's choice. */ }
      apply();
    });
  });
})();
