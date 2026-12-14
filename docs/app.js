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
