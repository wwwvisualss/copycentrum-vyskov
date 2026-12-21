// Výběr služby ve formuláři: seznam vyjede jako papír z tiskárny.
// Skutečná hodnota zůstává ve skrytém <select name="sluzba">, takže se odešle stejně jako dřív.
(() => {
  const p = document.querySelector('.pick'); if (!p) return;
  const sel = p.querySelector('select'), btn = p.querySelector('.pick-btn'),
        val = p.querySelector('.pick-val'), list = p.querySelector('.pick-list'),
        opts = [...list.children];
  let act = 0;
  const sync = () => {
    val.textContent = sel.value;
    opts.forEach(o => o.setAttribute('aria-selected', o.dataset.v === sel.value));
  };
  const mark = i => {
    act = (i + opts.length) % opts.length;
    opts.forEach((o, k) => o.classList.toggle('act', k === act));
    const o = opts[act];
    list.setAttribute('aria-activedescendant', o.id);
    if (o.offsetTop < list.scrollTop) list.scrollTop = o.offsetTop;
    else if (o.offsetTop + o.offsetHeight > list.scrollTop + list.clientHeight)
      list.scrollTop = o.offsetTop + o.offsetHeight - list.clientHeight;
  };
  const isOpen = () => p.hasAttribute('data-open');
  const open = () => {
    p.setAttribute('data-open', ''); btn.setAttribute('aria-expanded', 'true');
    list.scrollTop = 0;
    mark(Math.max(0, opts.findIndex(o => o.dataset.v === sel.value)));
    list.focus({ preventScroll: true });
  };
  const close = focus => {
    if (!isOpen()) return;
    p.removeAttribute('data-open'); btn.setAttribute('aria-expanded', 'false');
    if (focus) btn.focus({ preventScroll: true });
  };
  const choose = i => { sel.value = opts[i].dataset.v; sync(); close(true); };

  btn.addEventListener('click', () => isOpen() ? close() : open());
  btn.addEventListener('keydown', e => {
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); open(); }
  });
  list.addEventListener('keydown', e => {
    const k = e.key;
    if (k === 'ArrowDown') { e.preventDefault(); mark(act + 1); }
    else if (k === 'ArrowUp') { e.preventDefault(); mark(act - 1); }
    else if (k === 'Home') { e.preventDefault(); mark(0); }
    else if (k === 'End') { e.preventDefault(); mark(opts.length - 1); }
    else if (k === 'Enter' || k === ' ') { e.preventDefault(); choose(act); }
    else if (k === 'Escape') { e.preventDefault(); close(true); }
    else if (k === 'Tab') close();
  });
  opts.forEach((o, i) => {
    o.addEventListener('click', () => choose(i));
    o.addEventListener('pointermove', () => mark(i));
  });
  document.addEventListener('click', e => { if (!p.contains(e.target)) close(); });
  // ostatní skripty mění službu přes setSrv()
  window.setSrv = v => { sel.value = v; sync(); };
  sync();
})();
