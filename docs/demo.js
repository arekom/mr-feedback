{
  const demo = document.getElementById('demo'), $ = s => demo.querySelector(s), $$ = s => [...demo.querySelectorAll(s)];
  const hat = $('.hat'), tip = hat.firstElementChild, boxes = $$('.box'), rules = $$('.rules li'), files = $$('.file'), changed = $$('.changed li');
  const still = matchMedia('(prefers-reduced-motion: reduce)');
  // he ends up on the first list that's showing
  const panel = () => $$('.card').find(c => c.offsetHeight);
  let anims = [], bits = [];
  // every move is one animation with a start time, so the page without them is the finished picture
  const go = (el, frames, delay, duration, easing = 'ease-out', fill = 'backwards') => { const a = el.animate(frames, { delay, duration, easing, fill }); anims.push(a); return a; };
  const clear = () => { anims.forEach(a => a.cancel()); anims = []; bits.forEach(b => b.remove()); bits = []; };
  // position inside the demo, without its border
  const pos = el => { const d = demo.getBoundingClientRect(), r = el.getBoundingClientRect(); return { x: r.left - d.left - 2, y: r.top - d.top - 2, w: r.width, h: r.height }; };
  // the hat sits on the top right corner of whatever he's working on
  const on = el => { const p = pos(el); return { x: p.x + p.w - hat.offsetWidth - 14, y: p.y - hat.offsetHeight + 7 }; };
  const at = p => `translate(${Math.round(p.x)}px, ${Math.round(p.y)}px)`;
  const rest = () => { hat.style.transform = at(on(panel())); };

  const play = () => {
    clear(); rest();
    if (still.matches) return;
    // the first comment goes slowest, so each step can be read; the next ones speed up
    const READ = 1400, WORK = 3500, LONG = [4600, 3800, 2400], AT = LONG.map((_, i) => WORK + LONG.slice(0, i).reduce((a, b) => a + b, 0)), END = AT[2] + LONG[2];
    const pop = [{ opacity: 0, transform: 'scale(.5)' }, { opacity: 1, transform: 'none' }], bounce = 'cubic-bezier(.2, 1.6, .4, 1)';
    const hold = (el, frame, from, to) => go(el, [frame, frame], from, to - from, 'linear', 'none');

    go($('.typed'), { clipPath: ['inset(0 100% 0 0)', 'inset(0 0 0 0)'] }, 250, 850, 'steps(26)');
    const st = $$('.state span'), t = [READ, ...AT, END];
    st.forEach((s, i) => i < 4 ? hold(s, { opacity: 1 }, t[i], t[i + 1]) : go(s, { opacity: [0, 1] }, t[i], 200));

    // the four steps: grey until he gets there, red while he's on it
    const steps = $$('.steps li'), seen = new Set();
    const step = (k, from, to) => {
      if (!seen.has(k)) { seen.add(k); hold(steps[k], { color: '#17211b73' }, 0, from); }
      hold(steps[k], { background: '#d9301a', color: '#fff' }, from, to);
    };
    step(0, READ, WORK);

    // he reads: each comment gets a red ring in turn
    boxes.forEach((b, i) => {
      const from = READ + 150 + i * 500, done = AT[i] + LONG[i] - 500;
      go(b, [{ boxShadow: '0 0 0 0 #d9301a00' }, { boxShadow: '0 0 0 3px #d9301a', offset: .03 }, { boxShadow: '0 0 0 3px #d9301a', offset: .97 }, { boxShadow: '0 0 0 0 #d9301a00' }], from, done - from, 'linear', 'none');
    });

    // the hat's route: in from above, one hop per comment, then home to the list
    const stops = [...boxes.map(on), on(panel())], f = [], key = (ms, p, easing = 'linear') => f.push({ offset: ms / END, transform: at(p), easing });
    const start = { x: stops[0].x, y: stops[0].y - 130 };
    key(0, start); key(WORK - 450, start, 'cubic-bezier(.5, 0, .9, .6)');
    stops.forEach((p, i) => {
      key(t[i + 1], p);
      if (i === 3) return;
      const n = stops[i + 1], leave = t[i + 2] - 450;
      key(leave, p, 'ease-out'); key(leave + 200, { x: (p.x + n.x) / 2 + (n.x === p.x ? 26 : 0), y: Math.min(p.y, n.y) - 34 }, 'ease-in');
    });
    go(hat, f, 0, END, 'linear', 'none');
    go(hat, { opacity: [0, 1] }, WORK - 450, 160);

    boxes.forEach((b, i) => {
      const T = AT[i], max = i === 2, s = stops[i], FIX = T + 250, REPLY = max ? T + 800 : T + LONG[i] * .5, RULE = T + LONG[i] * .76;
      const raise = ms => go(tip, { transform: ['none', 'translateY(-16px) rotate(-26deg)', 'none'] }, ms, 560, 'ease-in-out', 'none');
      go(tip, { transform: ['none', 'scale(1.12, .78)', 'none'] }, T, 200, 'ease-out', 'none');

      // the reply writes itself
      step(2, REPLY, max ? T + LONG[i] : RULE);
      hold(b.querySelector('.hint'), { opacity: 1 }, 0, REPLY);
      go(b.querySelector('.txt'), { clipPath: ['inset(0 100% 0 0)', 'inset(0 0 0 0)'] }, REPLY, 650, 'steps(24)');
      go(b.querySelector('.tag'), pop, REPLY + 650, 220, bounce);

      // Max gets a shake of the hat and nothing else
      if (max) { go(tip, { transform: ['none', 'rotate(-10deg)', 'rotate(10deg)', 'rotate(-10deg)', 'none'] }, FIX, 600, 'ease-in-out', 'none'); return; }

      // the fix: the old lines go red, the new ones write themselves, and the other files he touched join the list
      step(1, FIX, REPLY);
      raise(FIX);
      for (let k = 0; k < 12; k++) {
        const bit = document.createElement('i'); bit.className = 'bit'; bit.style.cssText = `left:${s.x + hat.offsetWidth / 2}px;top:${s.y + hat.offsetHeight * .7}px;background:${['#d9301a', '#17211b', '#2da44e'][k % 3]}`;
        demo.append(bit); bits.push(bit);
        const a = Math.PI * (1 + k / 11), r = 46 + k * 17 % 40;
        go(bit, [{ opacity: 1, transform: 'none' }, { opacity: 1, offset: .6 }, { opacity: 0, transform: `translate(${Math.cos(a) * r * 1.5}px, ${Math.sin(a) * r + 14}px) rotate(200deg) scale(.5)` }], FIX + 200, 700, 'cubic-bezier(.1, .7, .4, 1)', 'none');
      }
      files[i].querySelectorAll('.ln').forEach((l, k) => {
        const swap = FIX + 750 + k * 250;
        hold(l.querySelector('del'), { opacity: 1 }, 0, swap);
        hold(l, { background: '#ffd7d5', textDecoration: 'line-through' }, FIX + 150, swap);
        go(l.querySelector('ins'), { clipPath: ['inset(0 100% 0 0)', 'inset(0 0 0 0)'] }, swap, 450, 'steps(20)');
      });
      go(files[i].querySelector('em'), pop, FIX + 1350, 220, bounce);
      (i ? changed.slice(3) : changed.slice(0, 3)).forEach((c, k) => go(c, [{ opacity: 0, transform: 'translateX(-40px)' }, { opacity: 1, transform: 'none' }], FIX + 1200 + k * 170, 300));

      // and the rule flies over to the list
      step(3, RULE, T + LONG[i]);
      raise(RULE - 100);
      const from = pos(b), to = pos(rules[i]);
      go(rules[i], [{ opacity: 0, transform: `translate(${from.x + 40 - to.x}px, ${from.y + 20 - to.y}px) scale(.6)` }, { opacity: 1, offset: .2 }, { opacity: 1, transform: 'none' }], RULE + 50, 700, 'cubic-bezier(.4, 0, .2, 1)');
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
