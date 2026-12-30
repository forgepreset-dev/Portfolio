/* Case studies: click a picture to enlarge, click a poster to play. Works from the keyboard; without JS the links open the full file. */
(() => {
  const d = document.createElement('dialog'); d.className = 'lbx'; d.setAttribute('aria-label', 'Enlarged design');
  d.innerHTML = '<img alt=""><button type="button">Close</button>'; document.body.appendChild(d);
  const im = d.querySelector('img');
  d.addEventListener('click', e => { if (e.target !== im || true) d.close(); });
  document.addEventListener('click', e => {
    const a = e.target.closest('a[data-zoom]');
    if (a) { e.preventDefault(); im.src = a.href; im.alt = a.querySelector('img').alt; d.showModal(); return; }
    const b = e.target.closest('button[data-v]'); if (!b || b.classList.contains('on')) return;
    document.querySelectorAll('video').forEach(v => v.pause());
    const v = document.createElement('video'); v.src = b.dataset.v; v.controls = true; v.playsInline = true; v.poster = b.querySelector('img').src;
    v.setAttribute('aria-label', b.getAttribute('aria-label').replace(/^Play /, '')); const h = document.createElement('div'); h.className = 'vb on'; h.style.borderRadius = '14px'; h.style.overflow = 'hidden'; h.appendChild(v); b.replaceWith(h); v.play().catch(() => {}); v.focus();
  });
})();
