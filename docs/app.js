{
  const $ = (s, r = document) => r.querySelector(s);
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const replay = (el, c) => { el.classList.remove(c); void el.offsetWidth; el.classList.add(c); };

  // The demo: a short scene per comment, then a finale, on a loop.
  const beats = [
    { who: 'ditto', by: 'Lee and Kim', ask: 'This button is just an icon. Screen readers can’t tell what it does.', ans: 'Two reviewers, one rule. I’ve given it a label.', note: 'Save “Label icon buttons” as a rule?', yes: 'Save rule', no: 'Skip', pick: 'yes', end: 'Saved. I’ll remember that.', tag: 'Rule saved' },
    { who: 'nit', by: 'Sam', ask: 'Could the leaf icon be a bit greener?', ans: 'That’s only about this icon. I’ve tweaked it, no rule needed.', note: 'Fixed, and the rules stay as they are.', tag: 'Fixed' },
    { who: 'loop', by: 'Kim, again', ask: 'All 200 plant photos load at once. Again.', ans: 'That’s a repeat of R-001. They lazy-load now, and I’ve got a sharper rule.', note: 'Update R-001 with the sharper wording?', yes: 'Update rule', no: 'Skip', pick: 'yes', end: 'Updated. That’s 3 times now.', tag: 'Updated' },
    { who: 'block', by: 'Max', ask: 'Rewrite the whole app in Rust.', ans: 'It waters plants and it works. This one’s your call.', note: 'Rewrite it in Rust?', yes: 'Do it', no: 'Leave it', pick: 'no', end: 'Left as it is. Here’s a polite reply for Max.', tag: 'Left' },
  ];
  const stage = $('#stage'), ask = $('#ask'), ans = $('#ans'), note = $('#note'), hand = $('#hand'), pause = $('#pause'), mr = $('.w-mr .mr');
  const ones = [...stage.querySelectorAll('.one')];
  let seen = true, playing = !calm, left = 0, wake = null;

  // Waits only count down while the demo is playing and on screen.
  const wait = ms => new Promise(r => { left = ms; wake = r; });
  setInterval(() => {
    if (!playing || !seen || document.hidden || !wake) return;
    left -= 50;
    if (left <= 0) { const r = wake; wake = null; r(); }
  }, 50);
  const setPlaying = on => {
    playing = on;
    stage.classList.toggle('paused', !on);
    pause.setAttribute('aria-label', on ? 'Pause the demo' : 'Play the demo');
  };
  pause.onclick = () => setPlaying(!playing);
  setPlaying(playing);
  new IntersectionObserver(([e]) => { seen = e.isIntersecting; }).observe(stage);

  const look = (el, x, y) => { el.style.setProperty('--ex', x + 'px'); el.style.setProperty('--ey', y + 'px'); };
  const reply = text => { ans.textContent = text; replay(ans, 'in2'); };
  const moveHand = el => {
    const s = stage.getBoundingClientRect(), r = el.getBoundingClientRect();
    hand.style.transform = `translate(${r.left - s.left + r.width * .62}px, ${r.top - s.top + r.height * .5}px)`;
  };

  const scene = async (b, i) => {
    const one = $('.w-' + b.who), side = i < 2 ? -1 : 1;
    stage.dataset.who = b.who;
    stage.classList.add('quiet');
    stage.classList.remove('alone');
    note.textContent = `Comment ${i + 1} of ${beats.length}`;
    $('b', ask).textContent = b.by;
    $('span', ask).textContent = b.ask;
    ans.style.visibility = 'hidden';
    replay(ask, 'in2');
    replay($('.ch', one), 'hop');
    look(mr, side * 4, 3);
    look($('.ch', one), -side * 2, -2);
    await wait(1900);
    ans.style.visibility = '';
    reply(b.ans);
    replay(mr, 'write');
    await wait(1900);
    note.textContent = b.note;
    if (b.pick) {
      const btn = $('#' + b.pick);
      $('#yes').textContent = b.yes;
      $('#no').textContent = b.no;
      stage.classList.remove('quiet');
      look(mr, 4, 5);
      moveHand(note);
      await wait(700);
      hand.classList.add('on');
      moveHand(btn);
      await wait(1000);
      btn.classList.add('press');
      await wait(180);
      btn.classList.remove('press');
      reply(b.end);
      replay(mr, 'tip');
    }
    $('em', one).textContent = b.tag;
    one.classList.add('done');
    look(mr, 0, 0);
    await wait(700);
    hand.classList.remove('on');
    await wait(1500);
  };

  const finale = async () => {
    stage.dataset.who = '';
    stage.classList.add('quiet', 'alone');
    note.textContent = '4 comments handled, 1 rule saved, 1 rule updated';
    reply('All done. See you at the next PR!');
    replay(mr, 'tip');
    for (const o of ones) { replay($('.ch', o), 'hop'); await wait(140); }
    await wait(3200);
    ones.forEach(o => o.classList.remove('done'));
    await wait(400);
  };

  (async () => {
    await wait(600); // with reduced motion this holds the first frame until Play
    for (;;) {
      for (const [i, b] of beats.entries()) await scene(b, i);
      await finale();
    }
  })();

  // Poke a comment.
  document.querySelectorAll('.cast button').forEach(b => {
    b.onclick = () => {
      replay($('.ch', b), 'hop');
      b.classList.add('poked');
      clearTimeout(b.t);
      b.t = setTimeout(() => b.classList.remove('poked'), 1800);
    };
  });

  // Eyes follow the pointer.
  const all = [...document.querySelectorAll('.cast .ch, .crew .ch')];
  let raf = 0;
  if (!calm) addEventListener('pointermove', e => {
    if (raf) return;
    raf = requestAnimationFrame(() => {
      raf = 0;
      const spots = all.map(c => {
        const r = c.getBoundingClientRect();
        if (r.bottom < 0 || r.top > innerHeight) return null;
        const x = e.clientX - r.left - r.width / 2, y = e.clientY - r.top - r.height / 2, d = Math.hypot(x, y) || 1;
        const k = Math.min(1, d / 160) * r.width * .016;
        return [x / d * k, y / d * k];
      });
      spots.forEach((v, i) => { if (v) { all[i].style.setProperty('--ex', v[0] + 'px'); all[i].style.setProperty('--ey', v[1] + 'px'); } });
    });
  }, { passive: true });

  document.querySelectorAll('.copy').forEach(b => {
    b.onclick = async () => {
      const text = [...b.parentNode.querySelectorAll('code span')].map(s => s.textContent).join('\n');
      try { await navigator.clipboard.writeText(text); b.textContent = 'Copied'; }
      catch { getSelection().selectAllChildren($('code', b.parentNode)); b.textContent = 'Selected'; }
      setTimeout(() => { b.textContent = 'Copy'; }, 1800);
    };
  });
}
