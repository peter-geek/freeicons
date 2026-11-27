(() => {
  const C = window.NN_CONF;
  const { $, $$, store, toast, saveBlob, copyText } = window.NN;
  const STYLES = C.styles;
  const [ICON_COPY, ICON_DL] = C.icons.split('|');
  window.ICONS_STYLES = window.ICONS_STYLES || {};

  const tiles = $$('#grid .tile');
  const names = tiles.map(t => t.dataset.name);
  const saved = store.get('style', C.defaultStyle);
  const params = new URLSearchParams(location.search);
  const state = {
    style: STYLES.includes(saved) ? saved : C.defaultStyle,
    cat: '',
    q: params.get('q') || '',
    color: store.get('color', ''),
    size: +store.get('size', 28),
  };

  const loading = {};
  function loadStyle(st) {
    if (window.ICONS_STYLES[st]) return Promise.resolve();
    if (loading[st]) return loading[st];
    loading[st] = new Promise((resolve, reject) => {
      const s = document.createElement('script');
      s.src = `${C.data}${st}.js`;
      s.onload = () => resolve();
      s.onerror = () => { delete loading[st]; reject(new Error('Could not load ' + st)); };
      document.head.appendChild(s);
    });
    return loading[st];
  }
  const glyph = (n, st) => window.ICONS_STYLES[st] && window.ICONS_STYLES[st][n];
  function svgMarkup(n, st, attrs = '') {
    const g = glyph(n, st);
    if (!g) return '';
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${g.w} ${g.h}"${attrs}>` +
      g.p.map(([d, op]) => `<path fill="currentColor"${op < 1 ? ` opacity="${op}"` : ''} d="${d}"/>`).join('') + '</svg>';
  }
  const fileName = (n, st) => `${n}-${st}.svg`;

  let io;
  function hydrateTile(t) {
    t.querySelector('.glyph').innerHTML = svgMarkup(t.dataset.name, state.style, ' aria-hidden="true"');
    t.dataset.style = state.style;
    if (!t.querySelector('.quick')) {
      t.insertAdjacentHTML('afterbegin', `<div class="quick"><button type="button" data-act="copy" title="Copy SVG" aria-label="Copy ${t.dataset.name} SVG">${ICON_COPY}</button><button type="button" data-act="dl" title="Download SVG" aria-label="Download ${t.dataset.name} SVG">${ICON_DL}</button></div>`);
    }
  }
  function renderGlyphs() {
    $('#count').textContent = 'Loading icons…';
    loadStyle(state.style).then(() => {
      if (io) io.disconnect();
      io = new IntersectionObserver(entries => entries.forEach(en => {
        if (en.isIntersecting && en.target.dataset.style !== state.style) hydrateTile(en.target);
      }), { rootMargin: '400px' });
      tiles.forEach(t => { t.dataset.style = ''; io.observe(t); });
      const href = st => st === C.defaultStyle ? '' : '?style=' + st;
      tiles.forEach(t => { t.querySelector('a.name').href = C.iconBase + t.dataset.name + href(state.style); });
      filter();
    }).catch(() => { $('#count').textContent = 'Could not load this style.'; });
  }

  function filter() {
    const raw = state.q.trim().toLowerCase();
    const q = raw.replace(/\s+/g, '-');
    let shown = 0;
    tiles.forEach(t => {
      const ok = (!state.cat || t.dataset.cat === state.cat) &&
        (!q || t.dataset.name.includes(q) || t.dataset.k.includes(raw) || t.dataset.cat.toLowerCase().includes(raw));
      t.hidden = !ok;
      if (ok) shown++;
    });
    $('#empty').hidden = shown > 0;
    $('#count').textContent = `${shown.toLocaleString()} icon${shown === 1 ? '' : 's'} · ${state.style}`;
  }

  function applyTweaks() {
    const root = document.documentElement;
    root.style.setProperty('--icon-size', state.size + 'px');
    if (state.color) root.style.setProperty('--icon-color', state.color);
    else root.style.removeProperty('--icon-color');
    $('#size').value = state.size;
    if (state.color) $('#color').value = state.color;
  }

  function renderTabs() {
    $$('#styleTabs button').forEach(b => b.setAttribute('aria-selected', String(b.dataset.style === state.style)));
  }

  async function downloadZip(styles, zipName) {
    if (!window.JSZip) { toast('Zip library failed to load. Check your connection.'); return; }
    toast('Preparing zip…');
    try { await Promise.all(styles.map(loadStyle)); } catch { toast('Could not load icon data'); return; }
    const zip = new JSZip();
    const root = zip.folder('SVGs');
    for (const st of styles) {
      const f = root.folder(st);
      for (const n of names) f.file(fileName(n, st), svgMarkup(n, st) + '\n');
    }
    const blob = await zip.generateAsync({ type: 'blob', compression: 'DEFLATE' });
    saveBlob(blob, zipName);
    toast('Downloaded ' + zipName);
  }

  $('#search').addEventListener('input', e => { state.q = e.target.value; filter(); });
  $('#styleTabs').addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    state.style = b.dataset.style; store.set('style', state.style); renderTabs(); renderGlyphs();
  });
  $('#cats').addEventListener('click', e => {
    const a = e.target.closest('a[data-cat]'); if (!a) return;
    e.preventDefault();
    state.cat = a.dataset.cat;
    $$('#cats a').forEach(x => x.classList.toggle('on', x === a));
    filter();
  });
  $('#color').addEventListener('input', e => { state.color = e.target.value; store.set('color', state.color); applyTweaks(); });
  $('#size').addEventListener('input', e => { state.size = +e.target.value; store.set('size', state.size); applyTweaks(); });

  $('#grid').addEventListener('click', e => {
    const act = e.target.closest('[data-act]'); if (!act) return;
    e.preventDefault();
    const n = act.closest('.tile').dataset.name;
    const svg = svgMarkup(n, state.style) + '\n';
    if (act.dataset.act === 'copy') copyText(svg, 'Copied ' + fileName(n, state.style));
    else { saveBlob(new Blob([svg], { type: 'image/svg+xml' }), fileName(n, state.style)); toast('Downloaded ' + fileName(n, state.style)); }
  });

  $('#dlGrid').addEventListener('click', e => {
    const b = e.target.closest('[data-zip]'); if (!b) return;
    const z = b.dataset.zip;
    if (z === 'all') downloadZip(STYLES, 'freeicons-all.zip');
    else downloadZip([z], `freeicons-${z}.zip`);
  });

  document.addEventListener('keydown', e => {
    if (e.key === '/' && !['INPUT', 'TEXTAREA', 'SELECT'].includes(document.activeElement.tagName)) {
      e.preventDefault(); $('#search').focus();
    }
  });

  renderTabs();
  applyTweaks();
  renderGlyphs();
})();
