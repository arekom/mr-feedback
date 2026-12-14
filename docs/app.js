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

// Demo player: themed controls; the browser's own controls stay as the fallback without JS.
const player = document.querySelector('.player');
if (player) {
  const v = player.querySelector('video'), big = player.querySelector('.big'), bar = player.querySelector('.bar');
  const pp = bar.querySelector('.pp'), seek = bar.querySelector('.seek'), time = bar.querySelector('.time');
  const mute = bar.querySelector('.mute'), fs = bar.querySelector('.fs');
  const fmt = (t) => { t = Math.floor(t || 0); return `${Math.floor(t / 60)}:${String(t % 60).padStart(2, '0')}`; };
  const total = () => (isFinite(v.duration) ? v.duration : 96);
  v.controls = false; big.hidden = false; bar.hidden = false;
  const toggle = () => (v.paused ? v.play() : v.pause());
  big.addEventListener('click', () => { v.play(); });
  v.addEventListener('click', toggle);
  pp.addEventListener('click', toggle);
  v.addEventListener('play', () => { player.classList.add('playing'); big.hidden = true; pp.setAttribute('aria-label', 'Pause'); });
  v.addEventListener('pause', () => { player.classList.remove('playing'); pp.setAttribute('aria-label', 'Play'); });
  v.addEventListener('ended', () => { big.hidden = false; });
  v.addEventListener('timeupdate', () => {
    if (!seek.matches(':active')) seek.value = Math.round((v.currentTime / total()) * 1000);
    time.textContent = `${fmt(v.currentTime)} / ${fmt(total())}`;
  });
  seek.addEventListener('input', () => {
    if (v.readyState === 0) v.load();
    v.currentTime = (seek.value / 1000) * total();
  });
  mute.addEventListener('click', () => {
    v.muted = !v.muted;
    player.classList.toggle('muted', v.muted);
    mute.setAttribute('aria-label', v.muted ? 'Unmute' : 'Mute');
  });
  fs.addEventListener('click', () => {
    if (document.fullscreenElement) document.exitFullscreen();
    else if (player.requestFullscreen) player.requestFullscreen();
    else if (v.webkitEnterFullscreen) v.webkitEnterFullscreen();
  });
  document.addEventListener('fullscreenchange', () => {
    fs.setAttribute('aria-label', document.fullscreenElement ? 'Exit full screen' : 'Full screen');
  });
}
