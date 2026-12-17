// Cumulative chart: change requests added up over the newer PRs, and what check would have left.
// Data: [PR number, asked for so far, left after check in run 1, in run 2]. The two runs are drawn as one band.
{
  const svg = document.querySelector('.plot'), tip = document.querySelector('.ptip');
  const data = svg && JSON.parse(document.getElementById('series').textContent);
  const draw = () => {
    const W = svg.clientWidth, H = svg.clientHeight;
    if (!W) return;
    const s = data, pl = 40, pr = 12, pb = 28, pt = 10, max = s[s.length - 1][1] * 1.08;
    const x = (i) => pl + (i / (s.length - 1)) * (W - pl - pr), y = (v) => H - pb - (v / max) * (H - pb - pt);
    const step = Math.max(10, Math.round(max / 4 / 10) * 10);
    let g = '';
    for (let t = 0; t <= max; t += step) g += `<line x1="${pl}" x2="${W - pr}" y1="${y(t)}" y2="${y(t)}" stroke="var(--line)"/><text x="0" y="${y(t) + 5}">${t}</text>`;
    [1, Math.round(s.length / 2), s.length].forEach((n) => { g += `<text x="${x(n - 1) - (n === s.length ? 48 : 0)}" y="${H - 6}">PR ${n}</text>`; });
    const pts = (j) => s.map((p, i) => `${x(i)},${y(p[j])}`);
    // What check would have left: one line, widened into a band where the two runs differ.
    const lo = s.map((p, i) => `${x(i)},${y(Math.min(p[2], p[3]))}`), hi = s.map((p, i) => `${x(i)},${y(Math.max(p[2], p[3]))}`);
    g += `<polygon fill="var(--green)" fill-opacity=".09" points="${pts(1).join(' ')} ${hi.slice().reverse().join(' ')}"/>`;
    g += `<polygon fill="var(--green)" fill-opacity=".35" stroke="var(--green)" stroke-width="3" stroke-linejoin="round" points="${hi.join(' ')} ${lo.slice().reverse().join(' ')}"/>`;
    g += `<polyline fill="none" stroke="var(--ink)" stroke-width="3" points="${pts(1).join(' ')}"/>`;
    g += `<rect class="hit" x="${pl}" y="0" width="${W - pl - pr}" height="${H - pb}" fill="transparent"/>`;
    svg.innerHTML = g;
    svg.querySelector('.hit').addEventListener('pointermove', (e) => {
      const r = svg.getBoundingClientRect();
      const i = Math.max(0, Math.min(s.length - 1, Math.round(((e.clientX - r.left - pl) / (W - pl - pr)) * (s.length - 1))));
      const p = s[i];
      const a = Math.min(p[2], p[3]), b = Math.max(p[2], p[3]);
      tip.textContent = `After ${i + 1} of ${s.length} PRs: ${p[1]} changes asked for, ${a === b ? a : a + '–' + b} left after check.`;
    });
  };
  if (svg) { const ro = new ResizeObserver(draw); ro.observe(svg); }
}
