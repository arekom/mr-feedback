{
  const $ = (s, r = document) => r.querySelector(s);
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const replay = (el, c) => { el.classList.remove(c); void el.offsetWidth; el.classList.add(c); };

  // The review: one entry per comment, with his answer and what you can decide.
  const beats = [
    { who: 'ditto', by: 'Lee and Kim', ask: 'These two tests only differ by input. Merge them with it.each.', ans: 'Two reviewers, one rule. I’ve merged the tests.', note: 'Save “Merge near-duplicate tests” as a rule?', yes: ['Save rule', 'Saved. I’ll remember that.'], no: ['Skip', 'Skipped. Nothing saved.'] },
    { who: 'nit', by: 'Sam', ask: 'I’d call this prop items, not cartItems.', ans: 'That’s only about this prop. I’ll rename it, no rule needed.', note: 'Fixed, and the rules stay as they are.', yes: ['Next comment'] },
    { who: 'loop', by: 'Kim, again', ask: 'cart.empty.title is empty in Arabic. Again.', ans: 'That’s a repeat of R-001. I’ll add a draft and sharpen the rule.', note: 'Update R-001 with the sharper wording?', yes: ['Update rule', 'Updated. That’s 3 times now.'], no: ['Skip', 'Skipped. R-001 stays as it was.'] },
    { who: 'block', by: 'Max', ask: 'Rewrite this whole file with classes.', ans: 'The rest of the repo uses hooks, so this one’s your call.', note: 'Make the change Max asked for?', yes: ['Do it', 'On it. You’ll see it before it’s committed.'], no: ['Leave it', 'Left as it is. Here’s a polite reply for Max.'] },
  ];
  const stage = $('#stage'), ask = $('#ask'), ans = $('#ans'), note = $('#note'), yes = $('#yes'), no = $('#no'), mr = $('.w-mr .mr');
  let at = 0, next = 0, auto = 0, busy = false;

  const show = i => {
    clearTimeout(next);
    at = i % beats.length;
    busy = false;
    const b = beats[at];
    stage.dataset.who = b.who;
    $('b', ask).textContent = b.by;
    $('span', ask).textContent = b.ask;
    ans.textContent = b.ans;
    note.textContent = b.note;
    yes.textContent = b.yes[0];
    no.hidden = !b.no;
    no.style.display = b.no ? '' : 'none';
    if (b.no) no.textContent = b.no[0];
    replay(ask, 'in2');
    replay(ans, 'in2');
    replay($('.w-' + b.who + ' .ch'), 'hop');
    replay(mr, 'write');
  };
  const decide = key => {
    if (busy) return;
    const line = beats[at][key][1];
    if (!line) return show(at + 1);
    busy = true;
    ans.textContent = line;
    replay(mr, 'tip');
    next = setTimeout(() => show(at + 1), 2400);
  };
  const stopAuto = () => clearInterval(auto);
  yes.onclick = () => decide('yes');
  no.onclick = () => decide('no');
  stage.querySelectorAll('button.who').forEach(b => { b.onclick = () => show(+b.dataset.i); });
  // Plays by itself while it is on screen, until you touch it.
  ['pointerdown', 'pointerenter', 'focusin'].forEach(e => stage.addEventListener(e, stopAuto, { once: true }));
  let seen = true;
  new IntersectionObserver(([e]) => { seen = e.isIntersecting; }).observe(stage);
  if (!calm) auto = setInterval(() => { if (seen && !document.hidden) show(at + 1); }, 5500);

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
  const all = [...document.querySelectorAll('.ch')];
  let raf = 0;
  if (!calm) addEventListener('pointermove', e => {
    if (raf) return;
    raf = requestAnimationFrame(() => {
      raf = 0;
      const look = all.map(c => {
        const r = c.getBoundingClientRect();
        if (r.bottom < 0 || r.top > innerHeight) return null;
        const x = e.clientX - r.left - r.width / 2, y = e.clientY - r.top - r.height / 2, d = Math.hypot(x, y) || 1;
        const k = Math.min(1, d / 160) * r.width * .016;
        return [x / d * k, y / d * k];
      });
      look.forEach((v, i) => { if (v) { all[i].style.setProperty('--ex', v[0] + 'px'); all[i].style.setProperty('--ey', v[1] + 'px'); } });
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
