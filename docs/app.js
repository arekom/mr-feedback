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
  cards.forEach(li => li.querySelectorAll('i').forEach((i, n) => { i.style.transitionDelay = `${0.3 + n * 0.07}s`; }));
  let step = 0, timer = null;
  const show = () => {
    if (step === cards.length + 2) { time.classList.add('reset'); cards.forEach(li => li.classList.remove('on')); step = 1; requestAnimationFrame(() => requestAnimationFrame(() => { time.classList.remove('reset'); cards[0].classList.add('on'); })); }
    else { if (cards[step]) cards[step].classList.add('on'); step++; }
  };
  time.classList.add('play');
  new IntersectionObserver(es => {
    if (es[0].isIntersecting && !timer) { show(); timer = setInterval(show, 1400); }
    else if (!es[0].isIntersecting && timer) { clearInterval(timer); timer = null; }
  }, { threshold: 0.4 }).observe(time);
}
