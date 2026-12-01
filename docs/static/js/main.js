(() => {
  const $ = (s) => [...document.querySelectorAll(s)];
  const d = document.body.dataset;

  // preloader: counts 0 → 100 once per visit, then slides up
  const pre = document.getElementById('pre'), root = document.documentElement;
  if (root.classList.contains('pre')) {
    const pn = document.getElementById('pn'), T = 1900, t0 = performance.now();
    const fin = () => { sessionStorage.seen = 1; pre.classList.add('done'); setTimeout(() => root.classList.remove('pre'), 900); };
    const tick = (t) => {
      const k = Math.min(1, (t - t0) / T);
      pn.textContent = Math.round((1 - Math.pow(1 - k, 2.2)) * 100);
      if (k < 1) requestAnimationFrame(tick); else setTimeout(fin, 250);
    };
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) fin(); else requestAnimationFrame(tick);
  }
  const mk = (u, v) => { const a = new Audio(u); a.volume = v; return a; };
  const sfx = { nav: mk(d.nav, .5), sel: mk(d.sel, .7), close: mk(d.close, .7) };

  // sound on/off (remembered)
  let on = localStorage.snd !== '0';
  const btn = document.getElementById('snd');
  const paint = () => { btn.textContent = on ? '🔊' : '🔇'; };
  const play = (k) => { if (!on) return; const a = sfx[k].cloneNode(); a.volume = sfx[k].volume; a.play().catch(() => {}); };
  paint();
  btn.onclick = () => { on = !on; localStorage.snd = on ? 1 : 0; paint(); play('sel'); };

  // hover sound (browsers only allow audio after the first click/key press)
  let last = 0;
  $('nav a, a.card, .btn, .card.hv, .ev a, .tl').forEach((e) => e.addEventListener('mouseenter', () => {
    const t = Date.now(); if (t - last > 80) { last = t; play('nav'); }
  }));

  // page transition + select/close sounds
  const panel = $('.panel')[0];
  let busy = false;
  const go = (url, snd) => {
    if (busy) return; busy = true; play(snd); sessionStorage.cov = 1;
    panel.classList.add('hold'); panel.classList.remove('out'); void panel.offsetWidth;
    panel.classList.remove('hold'); panel.classList.add('in');
    setTimeout(() => { location.href = url; }, 520);
  };
  document.addEventListener('click', (e) => {
    const a = e.target.closest('a[href]');
    if (!a || e.metaKey || e.ctrlKey || a.target || a.origin !== location.origin || a.hash) return;
    e.preventDefault();
    if (a.pathname === location.pathname) { play('sel'); return; }
    go(a.href, 'sel');
  });
  addEventListener('keydown', (e) => { if (e.key === 'Escape' && document.body.dataset.page !== 'home') go(document.body.dataset.home, 'close'); });
  addEventListener('pageshow', (e) => { if (e.persisted) { panel.classList.remove('in'); busy = false; sessionStorage.removeItem('cov'); } });
  if (sessionStorage.cov) {
    sessionStorage.removeItem('cov');
    requestAnimationFrame(() => { panel.classList.add('out'); document.documentElement.classList.remove('cov'); });
  }

  // skill bars fill on load
  $('.bar i').forEach((i) => setTimeout(() => { i.style.width = i.dataset.v + '%'; }, 350));

  // ransom-note lettering for Projects / Achievements titles
  $('.ransom').forEach((el) => {
    const t = el.textContent.trim(); el.setAttribute('aria-label', t); el.textContent = '';
    [...t].forEach((c, i) => {
      const s = document.createElement('span'); s.textContent = c; s.setAttribute('aria-hidden', 'true');
      const h = (c.charCodeAt(0) * 7 + i * 13) % 11;
      s.style.transform = `rotate(${(h % 7) - 3}deg)`;
      if (h % 4 === 0) s.className = 'k'; else if (h % 4 === 1) s.className = 'w';
      el.append(s);
    });
  });
})();
