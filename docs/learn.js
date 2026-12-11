{
  // The two examples share one set of rules: what's kept in the first decides what the check finds in the second.
  // Nothing leaves the page.
  const $ = s => document.querySelector(s), on = { api: true, form: true };
  const ALL = [
    { key: 'api', name: 'Keep API calls in hooks', from: 'PR 51 (Kim)', check: 'fetch calls inside a component' },
    { key: 'form', name: 'Use the existing form components', from: 'PR 58 (Lee)', check: 'new inputs that copy a shared one' },
  ];
  const md = $('#learn .md'), count = $('#learn [role=status]'), catches = $('#check'), plural = n => `${n} ${n === 1 ? 'rule' : 'rules'}`;

  const draw = fresh => {
    const kept = ALL.filter(r => on[r.key]);
    md.replaceChildren(...kept.map((r, i) => {
      const p = document.createElement('p'), b = document.createElement('b');
      b.textContent = `## R-00${i + 1} ${r.name}`;
      p.append(b, '- status: proposed', document.createElement('br'), `- from: ${r.from}`, document.createElement('br'), `- check: ${r.check}`);
      if (r.key === fresh) p.className = 'fresh';
      return p;
    }));
    if (!kept.length) md.textContent = 'Nothing saved. Your call.';
    count.textContent = plural(kept.length);
    for (const r of ALL) {
      const row = $(`[data-rule=${r.key}]`);
      row.classList.toggle('off', !on[r.key]);
      row.querySelectorAll('button').forEach((b, i) => b.setAttribute('aria-pressed', on[r.key] === !i));
    }
    catches.classList.toggle('missed', !on.api);
    if (!on.api) decide('');
    $('#check .sum').textContent = kept.length ? `${plural(kept.length)} checked, ${on.api ? '1 conflict' : 'no conflicts'}` : 'No rules to check';
  };

  // Fix it changes the code, Leave it doesn't
  const decide = what => {
    catches.classList.toggle('fixed', what === 'fix');
    catches.querySelectorAll('.choice button').forEach((b, i) => b.setAttribute('aria-pressed', what === ['fix', 'leave'][i]));
    $('#check .after').textContent = { fix: 'Fixed, not committed.', leave: 'Left as it is.' }[what] || '';
  };

  for (const r of ALL) document.querySelectorAll(`[data-rule=${r.key}] button`).forEach((b, i) => b.addEventListener('click', () => { on[r.key] = !i; draw(i ? '' : r.key); }));
  catches.querySelectorAll('.choice button').forEach((b, i) => b.addEventListener('click', () => decide(['fix', 'leave'][i])));
  document.querySelectorAll('#learn .choice, #check .choice, .eg span').forEach(e => { e.hidden = false; });
}
