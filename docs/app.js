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

// Over time: grow the bars and blocks in, column by column, when the scene scrolls into view.
const time = document.querySelector('.time');
if (time && 'IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  time.classList.add('wait');
  time.querySelectorAll('li').forEach((li, c) => li.querySelectorAll('i').forEach((i, n) => { i.style.transitionDelay = `${c * 0.5 + n * 0.06}s`; }));
  new IntersectionObserver((es, o) => { if (es[0].isIntersecting) { time.classList.remove('wait'); o.disconnect(); } }, { threshold: 0.4 }).observe(time);
}
