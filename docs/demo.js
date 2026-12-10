{
  const demo = document.getElementById('demo'), $ = s => demo.querySelector(s), $$ = s => [...demo.querySelectorAll(s)];
  const hat = $('.hat'), tip = hat.firstElementChild, boxes = $$('.box'), rules = $$('.rules li'), panel = $('.rules');
  const still = matchMedia('(prefers-reduced-motion: reduce)');
  const ins = $$('ins'), fixOf = [ins[0], ins[1]];
  let anims = [], bits = [];
  // every move is one animation with a start time, so the page without them is the finished picture
  const go = (el, frames, delay, duration, easing = 'ease-out', fill = 'backwards') => { const a = el.animate(frames, { delay, duration, easing, fill }); anims.push(a); return a; };
  const clear = () => { anims.forEach(a => a.cancel()); anims = []; bits.forEach(b => b.remove()); bits = []; };
  // position inside the demo, without its border
  const pos = el => { const d = demo.getBoundingClientRect(), r = el.getBoundingClientRect(); return { x: r.left - d.left - 2, y: r.top - d.top - 2, w: r.width, h: r.height }; };
  // the hat sits on the top right corner of whatever he's working on, clear of the "Fixed" label
  const on = el => { const p = pos(el), tag = el !== panel && $('.ln em').offsetWidth; return { x: p.x + p.w - hat.offsetWidth - (tag ? tag + 12 : 14), y: p.y - hat.offsetHeight + 7 }; };
  const at = p => `translate(${Math.round(p.x)}px, ${Math.round(p.y)}px)`;
  const rest = () => { hat.style.transform = at(on(panel)); };

  const play = () => {
    clear(); rest();
    if (still.matches) return;
    const READ = 1100, FOUND = 1750, WORK = 2300, EACH = 1750, END = WORK + 3 * EACH;

    go($('.typed'), { clipPath: ['inset(0 100% 0 0)', 'inset(0 0 0 0)'] }, 200, 700, 'steps(26)');
    const st = $$('.state span'), t = [READ - 100, FOUND, WORK, WORK + EACH, WORK + 2 * EACH, END];
    st.forEach((s, i) => i < 5 ? go(s, [{ opacity: 1 }, { opacity: 1 }], t[i], t[i + 1] - t[i], 'linear', 'none') : go(s, { opacity: [0, 1] }, t[i], 200));

    // he reads: each comment gets a red ring in turn
    boxes.forEach((b, i) => {
      const from = READ + i * 260, done = WORK + i * EACH + 1250;
      go(b, [{ boxShadow: '0 0 0 0 #d9301a00' }, { boxShadow: '0 0 0 3px #d9301a', offset: .06 }, { boxShadow: '0 0 0 3px #d9301a', offset: .94 }, { boxShadow: '0 0 0 0 #d9301a00' }], from, done - from, 'linear', 'none');
    });

    // the hat's route: in from above, one hop per comment, then home to the rules
    const stops = [...boxes.map(on), on(panel)], f = [], key = (ms, p, easing = 'linear') => f.push({ offset: ms / END, transform: at(p), easing });
    const start = { x: stops[0].x, y: stops[0].y - 130 };
    key(0, start); key(WORK - 420, start, 'cubic-bezier(.5, 0, .9, .6)');
    stops.forEach((p, i) => {
      key(WORK + i * EACH, p);
      if (i === 3) return;
      const n = stops[i + 1], leave = WORK + (i + 1) * EACH - 420;
      key(leave, p, 'ease-out'); key(leave + 190, { x: (p.x + n.x) / 2 + (n.x === p.x ? 26 : 0), y: Math.min(p.y, n.y) - 34 }, 'ease-in');
    });
    go(hat, f, 0, END, 'linear', 'none');
    go(hat, { opacity: [0, 1] }, WORK - 420, 160);

    boxes.forEach((b, i) => {
      const T = WORK + i * EACH, max = i === 2, s = stops[i];
      // landing, then a tip of the hat; for Max he just shakes it
      go(tip, { transform: ['none', 'scale(1.12, .78)', 'none'] }, T, 200, 'ease-out', 'none');
      go(tip, { transform: max ? ['none', 'rotate(-9deg)', 'rotate(9deg)', 'rotate(-9deg)', 'none'] : ['none', 'translateY(-16px) rotate(-26deg)', 'none'] }, T + 220, 520, 'ease-in-out', 'none');
      if (!max) for (let k = 0; k < 12; k++) {
        const bit = document.createElement('i'); bit.className = 'bit'; bit.style.cssText = `left:${s.x + hat.offsetWidth / 2}px;top:${s.y + hat.offsetHeight * .7}px;background:${['#d9301a', '#17211b', '#2da44e'][k % 3]}`;
        demo.append(bit); bits.push(bit);
        const a = Math.PI * (1 + k / 11), r = 46 + k * 17 % 40;
        go(bit, [{ opacity: 1, transform: 'none' }, { opacity: 1, offset: .6 }, { opacity: 0, transform: `translate(${Math.cos(a) * r * 1.5}px, ${Math.sin(a) * r + 14}px) rotate(200deg) scale(.5)` }], T + 400, 620, 'cubic-bezier(.1, .7, .4, 1)', 'none');
      }
      // the reply writes itself
      const R = T + 420;
      go(b.querySelector('.hint'), [{ opacity: 1 }, { opacity: 1 }], 0, R, 'linear', 'none');
      go(b.querySelector('.txt'), { clipPath: ['inset(0 100% 0 0)', 'inset(0 0 0 0)'] }, R, 420, 'steps(18)');
      go(b.querySelector('.tag'), [{ opacity: 0, transform: 'scale(.5)' }, { opacity: 1, transform: 'none' }], R + 420, 200, 'cubic-bezier(.2, 1.6, .4, 1)');
      if (max) return;
      // the fix types itself into the line above
      const w = fixOf[i].offsetWidth;
      go(fixOf[i], { width: ['0px', w + 'px'] }, R + 180, 420, 'steps(15)');
      go(fixOf[i].closest('.ln').querySelector('em'), [{ opacity: 0, transform: 'scale(.5)' }, { opacity: 1, transform: 'none' }], R + 600, 200, 'cubic-bezier(.2, 1.6, .4, 1)');
      // and the rule flies over to the list
      const from = pos(b), to = pos(rules[i]);
      go(rules[i], [{ opacity: 0, transform: `translate(${from.x + 40 - to.x}px, ${from.y + 20 - to.y}px) scale(.6)` }, { opacity: 1, offset: .2 }, { opacity: 1, transform: 'none' }], R + 620, 560, 'cubic-bezier(.4, 0, .2, 1)');
    });
    go($('.done'), [{ background: '#d9301a', opacity: 0 }, { background: '#fff', opacity: 1 }], END, 500);
  };

  document.getElementById('again').addEventListener('click', () => { if (demo.getBoundingClientRect().top < 0) demo.scrollIntoView(); play(); });
  let w = innerWidth;
  addEventListener('resize', () => { if (innerWidth !== w) { w = innerWidth; clear(); rest(); } });
  // holds the first frame, then plays once it's properly in view
  play(); anims.forEach(a => a.pause());
  document.fonts.ready.then(() => new IntersectionObserver((es, o) => { if (es[0].isIntersecting) { o.disconnect(); play(); } }, { rootMargin: '0px 0px -45% 0px' }).observe(demo));
}
