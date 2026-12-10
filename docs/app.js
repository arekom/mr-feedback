{
  const $ = (s, r = document) => r.querySelector(s);
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const replay = (el, c) => { el.classList.remove(c); void el.offsetWidth; el.classList.add(c); };

  // A looping scene. Its waits only count down while it's playing and on screen.
  const player = (box, button, name) => {
    let seen = false, playing = !calm, left = 0, wake = null;
    setInterval(() => {
      if (!playing || !seen || document.hidden || !wake) return;
      left -= 50;
      if (left <= 0) { const r = wake; wake = null; r(); }
    }, 50);
    const set = on => {
      playing = on;
      box.classList.toggle('paused', !on);
      button.setAttribute('aria-label', `${on ? 'Pause' : 'Play'} the ${name}`);
    };
    button.onclick = () => set(!playing);
    set(playing);
    new IntersectionObserver(es => { seen = es.at(-1).isIntersecting; }).observe(box);
    return ms => new Promise(r => { left = ms; wake = r; });
  };
  const point = (box, hand, el) => {
    const s = box.getBoundingClientRect(), r = el.getBoundingClientRect();
    hand.style.transform = `translate(${r.left - s.left + r.width * .62}px, ${r.top - s.top + r.height * .5}px)`;
  };

  // The demo: a short scene per comment, then a finale, on a loop.
  const beats = [
    { who: 'ditto', by: 'Lee and Kim', ask: 'This button is just an icon. Screen readers can’t tell what it does.', ans: 'Two reviewers, one rule. I’ve given it a label.', note: 'Save “Label icon buttons” as a rule?', yes: 'Save rule', no: 'Skip', pick: 'yes', end: 'Saved. I’ll remember that.', tag: 'Rule saved' },
    { who: 'nit', by: 'Sam', ask: 'Could the leaf icon be a bit greener?', ans: 'That’s only about this icon. I’ve tweaked it, no rule needed.', note: 'Fixed, and the rules stay as they are.', tag: 'Fixed' },
    { who: 'loop', by: 'Kim, again', ask: 'All 200 plant photos load at once. Again.', ans: 'That’s a repeat of R-001. They lazy-load now, and I’ve got a sharper rule.', note: 'Update R-001 with the sharper wording?', yes: 'Update rule', no: 'Skip', pick: 'yes', end: 'Updated. That’s 3 times now.', tag: 'Updated' },
    { who: 'block', by: 'Max', ask: 'Rewrite the whole app in Rust.', ans: 'It waters plants and it works. This one’s your call.', note: 'Rewrite it in Rust?', yes: 'Do it', no: 'Leave it', pick: 'no', end: 'Left as it is. Here’s a polite reply for Max.', tag: 'Left' },
  ];
  const stage = $('#stage'), ask = $('#ask'), ans = $('#ans'), note = $('#note'), hand = $('#hand'), mr = $('.w-mr .mr');
  const ones = [...stage.querySelectorAll('.one')];
  const wait = player(stage, $('#pause'), 'demo');

  const look = (el, x, y) => { el.style.setProperty('--ex', x + 'px'); el.style.setProperty('--ey', y + 'px'); };
  const reply = text => { ans.textContent = text; replay(ans, 'in2'); };
  const moveHand = el => point(stage, hand, el);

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
    replay(mr, 'talk');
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

  // The writing style scene: read your replies, save the habits, learn from an edit.
  {
    const box = $('#scene'), wait = player(box, $('#pause2'), 'writing style demo');
    const past = [...box.querySelectorAll('.past p')], habits = [...box.querySelectorAll('.book li')], steps = [...document.querySelectorAll('.duo ol li')];
    const mr = $('.mr', box), from = $('.from', box), draft = $('.draft', box), label = $('#label'), typed = $('#typed'), keep = $('#keep'), stamp = $('.book em', box), hand = $('#hand2');
    const step = n => { box.dataset.step = n; steps.forEach((s, i) => s.classList.toggle('now', i === n - 1)); };
    const type = async text => { for (const c of text) { typed.textContent += c; await wait(50); } };
    const save = async () => {
      stamp.classList.remove('on');
      keep.classList.add('on');
      point(box, hand, mr);
      await wait(500);
      hand.classList.add('on');
      point(box, hand, keep);
      await wait(1000);
      keep.classList.add('press');
      await wait(180);
      keep.classList.remove('press');
      stamp.classList.add('on');
      replay(mr, 'tip');
      await wait(500);
      keep.classList.remove('on');
      hand.classList.remove('on');
    };
    (async () => {
      await wait(1200);
      for (;;) {
        past.forEach(p => { p.className = 'wait'; });
        habits.forEach(h => h.classList.remove('in3'));
        stamp.classList.remove('on');
        step(1);
        await wait(400);
        for (const p of past) { p.className = ''; replay(p, 'in2'); look(mr, 1, -5); await wait(600); }
        await wait(700);
        for (const p of past) {
          p.className = 'read';
          await wait(650);
          p.className = 'read gone';
          await wait(450);
          replay(mr, 'talk');
        }
        await wait(500);

        $('#hush').textContent = 'Sound like you?';
        step(2);
        replay($('#hush'), 'in2');
        look(mr, 5, 1);
        await wait(500);
        for (const h of habits.slice(0, 4)) { h.classList.add('in3'); await wait(550); }
        await wait(500);
        await save();
        $('#hush').textContent = 'Noted!';
        replay($('#hush'), 'in2');
        await wait(1300);

        from.classList.remove('hide');
        draft.className = 'say draft hide';
        typed.textContent = '';
        step(3);
        replay(from, 'in2');
        look(mr, 0, -5);
        await wait(1200);
        label.textContent = 'His draft';
        draft.className = 'say draft typing';
        replay(mr, 'talk');
        await type('yep, will lazy-load them');
        await wait(1300);
        label.textContent = 'You change it';
        while (typed.textContent.length > 5) { typed.textContent = typed.textContent.slice(0, -1); await wait(50); }
        await wait(250);
        await type('on it 👍');
        await wait(350);
        label.textContent = 'You sent';
        draft.className = 'say draft sent';
        await wait(800);
        look(mr, 5, 1);
        habits[4].classList.add('in3');
        await wait(700);
        await save();
        look(mr, 0, 0);
        await wait(3200);
      }
    })();
  }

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
