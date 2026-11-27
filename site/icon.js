(() => {
  const D = JSON.parse(document.getElementById('icon-data').textContent);
  const { $, $$, toast, copyText, saveBlob, store } = window.NN;

  const S = {
    style: D.style,
    fillMode: store.get('fillMode', 'inherit'),
    fill: store.get('fill', '#ea580c'),
    bgMode: store.get('bgMode', 'transparent'),
    bg: store.get('bg', '#ffffff'),
    shape: store.get('shape', 'rounded'),
    pad: +store.get('pad', 0),
    format: store.get('format', 'svg'),
    svgSize: store.get('svgSize', 'natural'),
    pngSize: store.get('pngSize', '512'),
    custom: +store.get('customSize', 200),
  };
  const save = () => ['fillMode', 'fill', 'bgMode', 'bg', 'shape', 'pad', 'format', 'svgSize', 'pngSize']
    .forEach(k => store.set(k, S[k]));

  const r1 = n => Math.round(n * 10) / 10;
  const hexOk = h => /^#[0-9a-f]{6}$/i.test(h);

  function pathMarkup(g, fill) {
    return g.p.filter(([d]) => d).map(([d, op]) =>
      `<path fill="${fill}"${op < 1 ? ` opacity="${op}"` : ''} d="${d}"/>`).join('');
  }

  function outSize() {
    const v = S.format === 'png' ? S.pngSize : S.svgSize;
    if (v === 'natural') return null;
    if (v === 'custom') return Math.max(8, Math.min(4096, Math.round(S.custom || 0) || 200));
    return +v;
  }

  function build({ png = false, preview = false } = {}) {
    const g = D.glyphs[S.style];
    const fill = S.fillMode === 'custom' ? S.fill : (png ? '#000000' : 'currentColor');
    const hasBg = S.bgMode === 'fill';
    const pad = S.pad / 100;
    const size = preview ? null : outSize();
    const tight = !png && !hasBg && pad === 0;
    let w, h, body;
    if (tight) {
      w = g.w; h = g.h;
      body = pathMarkup(g, fill);
    } else {
      const side = r1(Math.max(g.w, g.h) / (1 - 2 * pad));
      const ox = r1((side - g.w) / 2), oy = r1((side - g.h) / 2);
      w = h = side;
      let bg = '';
      if (hasBg) {
        if (S.shape === 'circle') bg = `<circle cx="${side / 2}" cy="${side / 2}" r="${side / 2}" fill="${S.bg}"/>`;
        else bg = `<rect width="${side}" height="${side}"${S.shape === 'rounded' ? ` rx="${r1(side * 0.22)}"` : ''} fill="${S.bg}"/>`;
      }
      body = bg + `<g transform="translate(${ox} ${oy})">${pathMarkup(g, fill)}</g>`;
    }
    let dims = '';
    let pxW = null, pxH = null;
    if (size) {
      if (w === h) { pxW = pxH = size; }
      else if (w > h) { pxW = size; pxH = Math.round(size * h / w); }
      else { pxH = size; pxW = Math.round(size * w / h); }
      dims = ` width="${pxW}" height="${pxH}"`;
    }
    const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w} ${h}"${dims}>${body}</svg>`;
    return { svg, w, h, pxW, pxH };
  }

  function fileName(ext) {
    const parts = [D.name, S.style];
    if (S.fillMode === 'custom') parts.push(S.fill.slice(1).toLowerCase());
    if (S.bgMode === 'fill') parts.push('on-' + S.bg.slice(1).toLowerCase());
    const size = outSize();
    if (size) parts.push(size + 'px');
    return parts.join('-') + '.' + ext;
  }

  function renderStage() {
    const stage = $('#stage');
    stage.dataset.bg = S.bgMode;
    stage.style.color = S.fillMode === 'custom' ? S.fill : '';
    $('#stageArt').innerHTML = build({ preview: true }).svg;
  }

  function renderSamples() {
    const g = D.glyphs[S.style];
    const tinted = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${g.w} ${g.h}" aria-hidden="true">${pathMarkup(g, 'currentColor')}</svg>`;
    $$('[data-sample], [data-sample-inherit]').forEach(el => { el.innerHTML = tinted; });
    $$('[data-sample]').forEach(el => { el.style.color = S.fillMode === 'custom' ? S.fill : ''; });
    $$('[data-app]').forEach(el => {
      el.style.background = S.bgMode === 'fill' ? S.bg : '';
    });
    $$('.style-card').forEach(a => a.classList.toggle('on', a.dataset.style === S.style));
  }

  function renderControls() {
    $$('.seg[data-key]').forEach(seg => {
      const v = String(S[seg.dataset.key]);
      $$('[role="radio"]', seg).forEach(b => b.setAttribute('aria-checked', String(b.dataset.val === v)));
    });
    $$('.swatches[data-key]').forEach(sw => {
      const v = S[sw.dataset.key].toLowerCase();
      $$('.sw[data-val]', sw).forEach(b => b.setAttribute('aria-pressed', String(b.dataset.val === v)));
    });
    $$('#stylePick [role="radio"]').forEach(a => a.setAttribute('aria-checked', String(a.dataset.style === S.style)));
    $('#fillPick').value = S.fill;
    $('#bgPick').value = S.bg;
    $('.swatches[data-key="fill"]').classList.toggle('dim', S.fillMode !== 'custom');
    $('#bgOpts').hidden = S.bgMode !== 'fill';
    $('#pad').value = S.pad;
    $('#padOut').textContent = S.pad + '%';

    const png = S.format === 'png';
    $('#fillHex').textContent = S.fillMode === 'custom' ? S.fill : (png ? '#000000 (default)' : 'currentColor');
    $('#bgHex').textContent = S.bgMode === 'fill' ? S.bg : 'transparent';
    $('#fillHint').innerHTML = S.fillMode === 'custom'
      ? `The colour <code>${S.fill}</code> is written into the file.`
      : png
        ? 'A PNG can\'t inherit colour, so "inherit" exports in the default black. Choose a fixed colour for anything else.'
        : 'Uses <code>fill="currentColor"</code>: the icon takes the text colour of wherever you place it.';

    $('#svgSizeWrap').hidden = png;
    $('#pngSizeWrap').hidden = !png;
    $('#svgSize').value = S.svgSize;
    $('#pngSize').value = S.pngSize;
    const custom = (png ? S.pngSize : S.svgSize) === 'custom';
    $('#customWrap').hidden = !custom;
    $('#customSize').value = S.custom;

    const out = build({ png });
    const size = outSize();
    $('#dims').textContent = size ? `${out.pxW} × ${out.pxH} px` : `viewBox ${out.w} × ${out.h}`;
    $('#sizeHint').textContent = png
      ? 'PNG is square and rendered from the vector, so it stays sharp at any size.'
      : size
        ? 'Adds fixed width and height attributes. The SVG is still a vector and can be scaled later.'
        : 'Natural size has no width or height, so the SVG scales to fill its container.';
    $('#dlBtn span').textContent = 'Download ' + (png ? 'PNG' : 'SVG');
    $('#fname').textContent = fileName(png ? 'png' : 'svg');
  }

  function renderCode() {
    const g = D.glyphs[S.style];
    $('#codeInline').textContent = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${g.w} ${g.h}">${pathMarkup(g, 'currentColor')}</svg>`;
    const url = `${D.svgBase}${S.style}/${D.name}.svg`;
    $('#codeImg').textContent = $('#codeImg').textContent.replace(/https?:\/\/\S+?\.svg/, url);
    $('#codeCss').textContent = $('#codeCss').textContent.replace(/https?:\/\/[^"]+?\.svg/g, url);
    $('#codeReact').textContent = $('#codeReact').textContent.replace(/(from ")[^"]+\/[a-z-]+"/, '$1' + D.pkg + '/' + S.style + '"');
  }

  function render() {
    renderStage();
    renderControls();
    renderSamples();
    renderCode();
  }

  function setStyle(st) {
    if (!D.glyphs[st]) return;
    S.style = st;
    const u = new URL(location.href);
    if (st === D.defaultStyle) u.searchParams.delete('style'); else u.searchParams.set('style', st);
    history.replaceState(null, '', u);
    render();
  }

  function download() {
    if (S.format === 'svg') {
      const { svg } = build();
      saveBlob(new Blob([svg + '\n'], { type: 'image/svg+xml' }), fileName('svg'));
      toast('Downloaded ' + fileName('svg'));
      return;
    }
    const size = outSize() || 512;
    const { svg } = build({ png: true });
    const sized = svg.replace(/ width="\d+" height="\d+"/, '').replace('<svg ', `<svg width="${size}" height="${size}" `);
    const img = new Image();
    img.onload = () => {
      const c = document.createElement('canvas');
      c.width = c.height = size;
      const ctx = c.getContext('2d');
      ctx.imageSmoothingQuality = 'high';
      ctx.drawImage(img, 0, 0, size, size);
      c.toBlob(b => {
        if (!b) { toast('PNG export failed'); return; }
        saveBlob(b, fileName('png'));
        toast('Downloaded ' + fileName('png'));
      }, 'image/png');
    };
    img.onerror = () => toast('PNG export failed');
    img.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(sized);
  }

  function jsx() {
    const g = D.glyphs[S.style];
    const paths = g.p.filter(([d]) => d).map(([d, op]) =>
      `      <path fill="currentColor"${op < 1 ? ` opacity={${op}}` : ''} d="${d}" />`).join('\n');
    const comp = D.pascal + S.style.split('-').map(w => w[0].toUpperCase() + w.slice(1)).join('');
    const color = S.fillMode === 'custom' ? S.fill : 'currentColor';
    return `export function ${comp}({ size = 24, color = "${color}", title, ...props }) {
  return (
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${g.w} ${g.h}"
      width={size} height={size} style={{ color }}
      role={title ? "img" : undefined} aria-hidden={title ? undefined : true} {...props}>
      {title ? <title>{title}</title> : null}
${paths}
    </svg>
  );
}`;
  }

  $$('.seg[data-key]').forEach(seg => seg.addEventListener('click', e => {
    const b = e.target.closest('[role="radio"]'); if (!b) return;
    const key = seg.dataset.key;
    S[key] = b.dataset.val;
    if (key === 'bgMode' && S.bgMode === 'fill' && S.pad === 0) S.pad = S.shape === 'circle' ? 20 : 16;
    if (key === 'shape' && S.shape === 'circle' && S.pad < 18) S.pad = 20;
    save(); render();
  }));
  $$('.swatches[data-key]').forEach(sw => sw.addEventListener('click', e => {
    const b = e.target.closest('.sw[data-val]'); if (!b) return;
    const key = sw.dataset.key;
    S[key] = b.dataset.val;
    if (key === 'fill') S.fillMode = 'custom';
    save(); render();
  }));
  $('#fillPick').addEventListener('input', e => { if (hexOk(e.target.value)) { S.fill = e.target.value; S.fillMode = 'custom'; save(); render(); } });
  $('#bgPick').addEventListener('input', e => { if (hexOk(e.target.value)) { S.bg = e.target.value; S.bgMode = 'fill'; save(); render(); } });
  $('#pad').addEventListener('input', e => { S.pad = +e.target.value; save(); render(); });
  $('#svgSize').addEventListener('change', e => { S.svgSize = e.target.value; save(); render(); });
  $('#pngSize').addEventListener('change', e => { S.pngSize = e.target.value; save(); render(); });
  $('#customSize').addEventListener('input', e => { S.custom = +e.target.value; store.set('customSize', S.custom); renderControls(); });

  $('#stylePick').addEventListener('click', e => {
    const a = e.target.closest('[data-style]'); if (!a) return;
    e.preventDefault(); setStyle(a.dataset.style);
  });
  $$('.style-card').forEach(a => a.addEventListener('click', e => {
    e.preventDefault(); setStyle(a.dataset.style);
    $('#stage').scrollIntoView({ behavior: 'smooth', block: 'center' });
  }));
  $('#stylePick').addEventListener('keydown', e => {
    if (!['ArrowLeft', 'ArrowRight'].includes(e.key)) return;
    const keys = Object.keys(D.glyphs);
    const i = keys.indexOf(S.style) + (e.key === 'ArrowRight' ? 1 : -1);
    const st = keys[(i + keys.length) % keys.length];
    setStyle(st);
    $(`#stylePick [data-style="${st}"]`).focus();
    e.preventDefault();
  });

  $('#dlBtn').addEventListener('click', download);
  $('#copySvg').addEventListener('click', () => copyText(build().svg, 'SVG copied'));
  $('#copyJsx').addEventListener('click', () => copyText(jsx(), 'JSX component copied'));

  const tabs = $$('.tabs [role="tab"]');
  tabs.forEach(t => t.addEventListener('click', () => {
    tabs.forEach(o => {
      o.setAttribute('aria-selected', String(o === t));
      document.getElementById(o.getAttribute('aria-controls')).hidden = o !== t;
    });
  }));
  $$('[data-copy]').forEach(b => b.addEventListener('click', () => copyText($(b.dataset.copy).textContent, 'Copied')));

  render();
})();
