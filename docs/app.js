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

// Over time: the three PRs fill in one after another, hold, then start again while the scene is on screen.
const time = document.querySelector('.time');
if (time && 'IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const cards = [...time.querySelectorAll('li')];
  // Comments type out one line after another, then the rules pop in.
  cards.forEach(li => {
    const lines = li.querySelectorAll('.cm i');
    lines.forEach((i, n) => { i.style.transitionDelay = `${0.3 + n * 0.13}s`; });
    li.querySelectorAll('.rl i').forEach((i, n) => { i.style.transitionDelay = `${0.3 + lines.length * 0.13 + n * 0.05}s`; });
  });
  let step = 0, timer = null;
  const show = () => {
    if (step === cards.length + 2) { time.classList.add('reset'); cards.forEach(li => li.classList.remove('on')); step = 1; requestAnimationFrame(() => requestAnimationFrame(() => { time.classList.remove('reset'); cards[0].classList.add('on'); })); }
    else { if (cards[step]) cards[step].classList.add('on'); step++; }
  };
  time.classList.add('play');
  // Run only while the scene is on screen and the tab is visible, since hidden tabs pause the reset's animation frames.
  let inView = false;
  const sync = () => {
    const run = inView && !document.hidden;
    if (run && !timer) { show(); timer = setInterval(show, 1700); }
    else if (!run && timer) { clearInterval(timer); timer = null; }
  };
  new IntersectionObserver(es => { inView = es[es.length - 1].isIntersecting; sync(); }, { threshold: 0.4 }).observe(time);
  document.addEventListener('visibilitychange', sync);
}

// What: a generic AI reply scrambles into the user's own words, holds, then starts again while on screen.
const voice = document.querySelector('.voice');
if (voice && 'IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const box = voice.querySelector('.you'), label = box.querySelector('small'), p = box.querySelector('p');
  const from = voice.querySelector('.gen p').textContent, to = p.textContent;
  const labels = [voice.querySelector('.gen small').textContent, label.textContent];
  const abc = 'abcdefghijklmnopqrstuvwxyz';
  let timers = [];
  const later = (f, ms) => timers.push(setTimeout(f, ms));
  const generic = () => { box.classList.remove('sent-on'); box.classList.add('was'); label.textContent = labels[0]; p.textContent = from; };
  const scramble = () => {
    const frames = 34; let f = 0;
    p.classList.add('mix');
    const tick = () => {
      const k = ++f / frames, len = Math.round(from.length + (to.length - from.length) * k), done = Math.floor(to.length * k);
      let out = '';
      for (let i = 0; i < len; i++) out += i < done ? to[i] : (from[i] === ' ' ? ' ' : abc[Math.random() * 26 | 0]);
      p.textContent = out;
      if (f < frames) later(tick, 40); else { p.textContent = to; p.classList.remove('mix'); box.classList.remove('was'); label.textContent = labels[1]; later(() => box.classList.add('sent-on'), 1300); }
    };
    tick();
  };
  const round = () => { generic(); later(scramble, 2600); later(round, 7600); };
  voice.classList.add('play');
  // Keep the box as tall as the longer generic reply, so the page doesn't jump when it shrinks.
  const fit = () => { const was = p.textContent; p.textContent = from; box.style.minHeight = ''; box.style.minHeight = box.offsetHeight + 'px'; p.textContent = was; };
  fit(); addEventListener('resize', fit);
  new IntersectionObserver(es => {
    timers.forEach(clearTimeout); timers = [];
    if (es[0].isIntersecting) round(); else { p.textContent = to; p.classList.remove('mix'); box.classList.remove('was'); label.textContent = labels[1]; }
  }, { threshold: 0.5 }).observe(voice);
}
