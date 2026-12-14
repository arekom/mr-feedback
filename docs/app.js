// Light or dark: follows the system until the visitor picks one, which the browser then remembers on this device only.
const themeRoot = document.documentElement, themeToggle = document.querySelector('.theme'), themeMeta = document.querySelector('meta[name="theme-color"]');
const applyTheme = t => {
  themeRoot.dataset.theme = t;
  if (themeToggle) themeToggle.setAttribute('aria-label', t === 'dark' ? 'Switch to light theme' : 'Switch to dark theme');
  if (themeMeta) themeMeta.content = getComputedStyle(themeRoot).getPropertyValue('--bg').trim();
};
const savedTheme = () => { try { return localStorage.getItem('theme'); } catch { return null; } };
applyTheme(themeRoot.dataset.theme === 'dark' ? 'dark' : 'light');
if (themeToggle) {
  themeToggle.hidden = false;
  themeToggle.addEventListener('click', () => {
    const t = themeRoot.dataset.theme === 'dark' ? 'light' : 'dark';
    applyTheme(t);
    try { localStorage.setItem('theme', t); } catch {}
  });
}
matchMedia('(prefers-color-scheme: dark)').addEventListener('change', e => { if (!savedTheme()) applyTheme(e.matches ? 'dark' : 'light'); });

// Copy buttons. If the browser blocks copying, select the command instead.
for (const b of document.querySelectorAll('.copy')) {
  let timer;
  b.addEventListener('click', async () => {
    const code = b.previousElementSibling;
    try { await navigator.clipboard.writeText(code.textContent); b.textContent = 'Copied'; }
    catch { getSelection().selectAllChildren(code); b.textContent = 'Selected'; }
    clearTimeout(timer);
    timer = setTimeout(() => { b.textContent = 'Copy'; }, 2500);
  });
}
