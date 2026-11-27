(() => {
  const N = window.NN;
  const band = document.getElementById('traffic');
  const dlg = document.getElementById('statsDlg');
  if (!N || !band || !dlg) return;

  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const tz = -new Date().getTimezoneOffset();
  const DAY = 86400000;
  const pad = (n) => String(n).padStart(2, '0');
  const iso = (d) => `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
  const parseIso = (s) => new Date(`${s}T00:00:00`);
  const addDays = (s, n) => { const d = parseIso(s); d.setDate(d.getDate() + n); return iso(d); };
  const today = () => iso(new Date());
  const fmt = (n) => Number(n || 0).toLocaleString('en-GB');
  const dm = (s) => parseIso(s).toLocaleDateString('en-GB', { day: 'numeric', month: 'short' });
  const dmy = (s) => parseIso(s).toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric' });
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  let regions = null;
  try { regions = new Intl.DisplayNames(['en'], { type: 'region' }); } catch {  }
  const countryName = (c) => (!c ? 'Unknown' : (regions && regions.of(c)) || c);

  const startOfWeek = (s) => addDays(s, -((parseIso(s).getDay() + 6) % 7));
  const monthStart = (s, o = 0) => { const d = parseIso(s); return iso(new Date(d.getFullYear(), d.getMonth() + o, 1)); };
  const monthEnd = (s, o = 0) => { const d = parseIso(s); return iso(new Date(d.getFullYear(), d.getMonth() + o + 1, 0)); };

  function presets() {
    const t = today();
    const y = Number(t.slice(0, 4));
    const qs = Math.floor((Number(t.slice(5, 7)) - 1) / 3) * 3;
    return [
      { label: 'Today', from: t, to: t },
      { label: 'Yesterday', from: addDays(t, -1), to: addDays(t, -1) },
      { label: 'This week', from: startOfWeek(t), to: t },
      { label: 'Last 7 days', from: addDays(t, -6), to: t },
      { label: 'Last 30 days', from: addDays(t, -29), to: t },
      { label: 'This month', from: monthStart(t), to: t },
      { label: 'Last month', from: monthStart(t, -1), to: monthEnd(t, -1) },
      { label: 'Last 90 days', from: addDays(t, -89), to: t },
      { label: 'This quarter', from: iso(new Date(y, qs, 1)), to: t },
      { label: 'This year', from: `${y}-01-01`, to: t },
      { label: 'Last year', from: `${y - 1}-01-01`, to: `${y - 1}-12-31` },
    ];
  }

  const MONTHS = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'];
  const UNITS = { day: 1, days: 1, week: 7, weeks: 7, month: 30, months: 30, year: 365, years: 365 };

  function parseDay(text) {
    const c = text.trim().toLowerCase();
    if (c === 'today') return today();
    if (c === 'yesterday') return addDays(today(), -1);
    if (/^\d{4}-\d{2}-\d{2}$/.test(c)) return c;
    const m = /^(\d{1,2})\s*([a-z]{3})[a-z]*\.?\s*(\d{4})?$/.exec(c) || /^([a-z]{3})[a-z]*\.?\s*(\d{1,2}),?\s*(\d{4})?$/.exec(c);
    if (!m) return null;
    const [day, mon] = /^\d/.test(m[1]) ? [m[1], m[2]] : [m[2], m[1]];
    const mi = MONTHS.indexOf(mon);
    if (mi < 0) return null;
    let year = m[3] ? Number(m[3]) : new Date().getFullYear();
    let out = iso(new Date(year, mi, Number(day)));
    if (!m[3] && out > today()) out = iso(new Date(year - 1, mi, Number(day)));
    return out;
  }

  function parseRange(input) {
    const t = String(input || '').trim().toLowerCase();
    if (!t) return null;
    const p = presets().find((x) => x.label.toLowerCase() === t);
    if (p) return { ...p };
    if (t === 'all time' || t === 'all' || t === 'ever') return { from: null, to: null, label: 'All time' };
    let m = /^(last|past)\s+(\d+)?\s*(day|days|week|weeks|month|months|year|years)$/.exec(t);
    if (m) {
      const n = Number(m[2] || 1);
      return { from: addDays(today(), -(n * UNITS[m[3]]) + 1), to: today(), label: `Last ${n} ${m[3]}` };
    }
    if (t === 'last week') return { from: addDays(startOfWeek(today()), -7), to: addDays(startOfWeek(today()), -1), label: 'Last week' };
    m = /^(since|from|after)\s+(.+)$/.exec(t);
    if (m) { const f = parseDay(m[2]); return f ? { from: f, to: today(), label: `Since ${dm(f)}` } : null; }
    m = /^(until|before|to)\s+(.+)$/.exec(t);
    if (m) { const e = parseDay(m[2]); return e ? { from: null, to: e, label: `Until ${dm(e)}` } : null; }
    m = /^(.+?)\s*(?:-|–|to|until)\s*(.+)$/.exec(t);
    if (m) {
      const a = parseDay(m[1]);
      const b = parseDay(m[2]);
      if (a && b) { const [f, e] = a <= b ? [a, b] : [b, a]; return { from: f, to: e, label: `${dm(f)} – ${dm(e)}` }; }
    }
    const one = parseDay(t);
    if (one) return { from: one, to: one, label: dmy(one) };
    if (/^\d{4}$/.test(t)) return { from: `${t}-01-01`, to: `${t}-12-31`, label: t };
    const mo = MONTHS.indexOf(t.slice(0, 3));
    if (mo >= 0 && /^[a-z]+(\s+\d{4})?$/.test(t)) {
      let year = Number((/\d{4}/.exec(t) || [])[0] || new Date().getFullYear());
      if (!/\d{4}/.test(t) && iso(new Date(year, mo, 1)) > today()) year -= 1;
      const first = new Date(year, mo, 1);
      return { from: iso(first), to: iso(new Date(year, mo + 1, 0)), label: first.toLocaleDateString('en-GB', { month: 'long', year: 'numeric' }) };
    }
    return null;
  }

  const rangeLabel = (r) => {
    if (!r || (!r.from && !r.to)) return 'All time';
    if (r.label) return r.label;
    if (r.from === r.to) return dmy(r.from);
    return r.from ? `${dm(r.from)} – ${dm(r.to)}` : `Until ${dm(r.to)}`;
  };

  async function fetchStats(r) {
    const from = r.from ? parseIso(r.from).getTime() / 1000 : 0;
    const to = parseIso(addDays(r.to || today(), 1)).getTime() / 1000;
    const res = await fetch(`${N.base}api/stats?from=${from}&to=${to}&tz=${tz}`, { credentials: 'same-origin' });
    if (!res.ok) throw new Error('stats ' + res.status);
    return res.json();
  }

  const dayKey = (s) => Math.round(Date.UTC(Number(s.slice(0, 4)), Number(s.slice(5, 7)) - 1, Number(s.slice(8, 10))) / DAY);

  function buckets(data, r) {
    const map = new Map(data.series.map(([b, n, rr, v]) => [b, { n, r: rr, v }]));
    const zero = { n: 0, r: 0, v: 0 };
    if (data.unit === 'hour') {
      const off = data.offset * 60;
      const k0 = Math.floor((data.from + off) / 3600);
      const k1 = Math.floor((data.to - 1 + off) / 3600);
      const out = [];
      for (let k = k0; k <= k1; k++) {
        const d = new Date((k * 3600 - off) * 1000);
        out.push({ ...(map.get(k) || zero), label: d.toLocaleString('en-GB', { weekday: 'short', day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' }), tick: d.toLocaleTimeString('en-GB', { hour: '2-digit', minute: '2-digit' }) });
      }
      return { unit: 'hour', list: out };
    }
    const startIso = r.from || (data.first ? iso(new Date(data.first * 1000)) : today());
    const endIso = r.to || today();
    const days = [];
    for (let k = dayKey(startIso); k <= dayKey(endIso); k++) days.push({ ...(map.get(k) || zero), d: new Date(k * DAY) });
    const o = (d, opt) => d.toLocaleDateString('en-GB', { timeZone: 'UTC', ...opt });
    if (days.length <= 92) {
      return { unit: 'day', list: days.map((x) => ({ n: x.n, r: x.r, v: x.v, label: o(x.d, { weekday: 'short', day: 'numeric', month: 'short', year: 'numeric' }), tick: o(x.d, { day: 'numeric', month: 'short' }) })) };
    }
    const months = new Map();
    for (const x of days) {
      const key = x.d.getUTCFullYear() * 12 + x.d.getUTCMonth();
      const m = months.get(key) || { n: 0, r: 0, v: 0, d: x.d };
      m.n += x.n; m.r += x.r; m.v += x.v;
      months.set(key, m);
    }
    return { unit: 'month', list: [...months.values()].map((m) => ({ n: m.n, r: m.r, v: m.v, label: o(m.d, { month: 'long', year: 'numeric' }), tick: o(m.d, { month: 'short', year: '2-digit' }) })) };
  }

  function niceMax(v) {
    if (v <= 4) return 4;
    const p = 10 ** Math.floor(Math.log10(v));
    for (const s of [1, 2, 2.5, 5, 10]) if (s * p >= v) return s * p;
    return 10 * p;
  }

  function barPath(x, y, w, h, r) {
    if (h <= 0) return '';
    r = Math.min(r, w / 2, h);
    return `M${x},${y + h}V${y + r}Q${x},${y} ${x + r},${y}H${x + w - r}Q${x + w},${y} ${x + w},${y + r}V${y + h}Z`;
  }

  function drawChart(el, model, compact) {
    const W = Math.max(260, Math.round(el.clientWidth || 600));
    const H = compact ? 150 : 280;
    const L = 36, R = 6, T = 10, B = 26;
    const list = model.list;
    const n = Math.max(1, list.length);
    const top = niceMax(Math.max(0, ...list.map((b) => b.n + b.r)));
    const iw = W - L - R;
    const ih = H - T - B;
    const slot = iw / n;
    const bw = Math.max(1, Math.min(compact ? 18 : 26, slot - Math.max(1, Math.min(6, slot * 0.28))));
    const y = (v) => T + ih - (v / top) * ih;
    let s = `<svg viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" role="img" aria-label="Visits per ${model.unit}: new visitors and returning visits">`;
    for (const t of [0, top / 2, top]) {
      s += `<line class="grid${t === 0 ? ' base' : ''}" x1="${L}" x2="${W - R}" y1="${y(t)}" y2="${y(t)}"/>`;
      s += `<text class="ax" x="${L - 8}" y="${y(t) + 4}" text-anchor="end">${fmt(t)}</text>`;
    }
    const every = Math.max(1, Math.ceil(n / (compact ? 5 : Math.max(4, Math.floor(iw / 90)))));
    list.forEach((b, i) => {
      const x = L + i * slot + (slot - bw) / 2;
      const hn = (b.n / top) * ih;
      const hr = (b.r / top) * ih;
      const gap = hn > 0 && hr > 0 ? 2 : 0;
      const rad = Math.min(4, bw / 2);
      if (hr > 0 && hn > 0) {
        s += `<path class="bar-new" d="M${x},${T + ih}V${T + ih - hn}H${x + bw}V${T + ih}Z"/>`;
        s += `<path class="bar-ret" d="${barPath(x, T + ih - hn - hr, bw, Math.max(0.5, hr - gap), rad)}"/>`;
      } else if (hn > 0) {
        s += `<path class="bar-new" d="${barPath(x, T + ih - hn, bw, hn, rad)}"/>`;
      } else if (hr > 0) {
        s += `<path class="bar-ret" d="${barPath(x, T + ih - hr, bw, hr, rad)}"/>`;
      }
      s += `<rect class="hit" data-i="${i}" x="${L + i * slot}" y="${T}" width="${slot}" height="${ih}"/>`;
      if (i % every === 0) s += `<text class="ax" x="${L + i * slot + slot / 2}" y="${H - 6}" text-anchor="middle">${esc(b.tick)}</text>`;
    });
    s += '</svg><div class="tip" hidden></div>';
    el.innerHTML = s;
    const tip = $('.tip', el);
    const svg = $('svg', el);
    let cur = null;
    const show = (ev) => {
      const hit = ev.target.closest && ev.target.closest('.hit');
      if (!hit) { hide(); return; }
      const i = Number(hit.dataset.i);
      const b = list[i];
      if (cur) cur.classList.remove('on');
      cur = hit; hit.classList.add('on');
      tip.innerHTML = `<strong>${esc(b.label)}</strong><span><i class="sw sw-new"></i>New visitors<b>${fmt(b.n)}</b></span><span><i class="sw sw-ret"></i>Returning visits<b>${fmt(b.r)}</b></span><span class="tv">Page views<b>${fmt(b.v)}</b></span>`;
      tip.hidden = false;
      const box = el.getBoundingClientRect();
      const cx = L + i * slot + slot / 2;
      const left = Math.min(Math.max(cx - tip.offsetWidth / 2, 0), box.width - tip.offsetWidth);
      tip.style.left = `${left}px`;
      tip.style.top = `${Math.max(0, y(b.n + b.r) - tip.offsetHeight - 10)}px`;
    };
    const hide = () => { tip.hidden = true; if (cur) cur.classList.remove('on'); cur = null; };
    svg.addEventListener('pointermove', show);
    svg.addEventListener('pointerleave', hide);
  }

  function kpis(el, t, five) {
    const items = [['Visits', t.visits], ['New visitors', t.new], ['Returning visits', t.returning]];
    if (five) items.push(['Page views', t.views]);
    items.push(['Countries', t.countries]);
    el.innerHTML = items.map(([k, v]) => `<div class="kpi"><span>${k}</span><strong>${fmt(v)}</strong></div>`).join('');
  }

  const badge = (c) => `<span class="cc">${esc(c || '··')}</span>`;

  let bandData = null;
  let bandModel = null;
  async function loadBand() {
    const r = presets().find((p) => p.label === 'Last 30 days');
    try {
      bandData = await fetchStats(r);
    } catch {
      $('[data-t="countries"]', band).innerHTML = '<li class="muted">Traffic stats are unavailable right now.</li>';
      return;
    }
    bandModel = buckets(bandData, r);
    kpis($('[data-t="kpis"]', band), bandData.totals, false);
    drawChart($('[data-t="chart"]', band), bandModel, true);
    const top = bandData.countries.slice(0, 5);
    const max = Math.max(1, ...top.map((c) => c[1]));
    $('[data-t="countries"]', band).innerHTML = top.length
      ? top.map(([c, v]) => `<li>${badge(c)}<span class="cn">${esc(countryName(c))}</span><span class="cbar"><i style="width:${(v / max) * 100}%"></i></span><b>${fmt(v)}</b></li>`).join('')
      : '<li class="muted">No visits yet. You could be the first.</li>';
    if (bandData.first) $('[data-t="alltime"]', band).textContent = ` · ${fmt(bandData.allVisits)} visits since ${dmy(iso(new Date(bandData.first * 1000)))}`;
  }

  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((es) => { if (es.some((e) => e.isIntersecting)) { io.disconnect(); loadBand(); } }, { rootMargin: '600px' });
    io.observe(band);
  } else loadBand();

  let range = { ...presets().find((p) => p.label === 'Last 30 days') };
  let firstIso = null;
  let view = 'chart';
  let model = null;
  let data = null;

  async function loadExplorer() {
    $('.rp-label', dlg).textContent = rangeLabel(range);
    const chartEl = $('[data-x="chart"]', dlg);
    chartEl.classList.add('loading');
    try {
      data = await fetchStats(range);
    } catch {
      chartEl.classList.remove('loading');
      chartEl.innerHTML = '<p class="muted pad">Traffic stats are unavailable right now.</p>';
      return;
    }
    chartEl.classList.remove('loading');
    if (data.first) firstIso = iso(new Date(data.first * 1000));
    model = buckets(data, range);
    kpis($('[data-x="kpis"]', dlg), data.totals, true);
    renderView();
    const rows = data.countries;
    const total = Math.max(1, data.totals.visits);
    $('[data-x="countries"]', dlg).innerHTML = rows.length
      ? `<table class="dt ctable"><thead><tr><th>Country</th><th class="nr">Visits</th><th class="nr">New</th><th class="nr">Returning</th><th class="nr">Page views</th><th>Share</th></tr></thead><tbody>${rows.map(([c, v, nw, pv]) => `<tr><td>${badge(c)}${esc(countryName(c))}</td><td class="nr">${fmt(v)}</td><td class="nr">${fmt(nw)}</td><td class="nr">${fmt(v - nw)}</td><td class="nr">${fmt(pv)}</td><td><span class="cbar wide"><i style="width:${(v / total) * 100}%"></i></span><small>${((v / total) * 100).toFixed(1)}%</small></td></tr>`).join('')}</tbody></table>`
      : '<p class="muted pad">No visits in this range.</p>';
  }

  function renderView() {
    if (!model) return;
    const chartEl = $('[data-x="chart"]', dlg);
    const tableEl = $('[data-x="table"]', dlg);
    chartEl.hidden = view !== 'chart';
    tableEl.hidden = view !== 'table';
    $$('[data-view]', dlg).forEach((b) => b.setAttribute('aria-selected', String(b.dataset.view === view)));
    if (view === 'chart') drawChart(chartEl, model, false);
    else {
      const unit = { hour: 'Hour', day: 'Day', month: 'Month' }[model.unit];
      tableEl.innerHTML = `<table class="dt"><thead><tr><th>${unit}</th><th class="nr">New visitors</th><th class="nr">Returning visits</th><th class="nr">Visits</th><th class="nr">Page views</th></tr></thead><tbody>${model.list.slice().reverse().map((b) => `<tr><td>${esc(b.label)}</td><td class="nr">${fmt(b.n)}</td><td class="nr">${fmt(b.r)}</td><td class="nr">${fmt(b.n + b.r)}</td><td class="nr">${fmt(b.v)}</td></tr>`).join('')}</tbody></table>`;
    }
  }

  $$('[data-view]', dlg).forEach((b) => b.addEventListener('click', () => { view = b.dataset.view; renderView(); }));

  function openExplorer() {
    N.openDialog(dlg);
    loadExplorer();
  }
  document.addEventListener('click', (ev) => { if (ev.target.closest('[data-stats-open]')) openExplorer(); });
  const chartBtn = $('[data-t="chart"]', band);
  chartBtn.addEventListener('click', openExplorer);
  chartBtn.addEventListener('keydown', (ev) => { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); openExplorer(); } });

  let rt;
  window.addEventListener('resize', () => {
    clearTimeout(rt);
    rt = setTimeout(() => {
      if (bandModel) drawChart($('[data-t="chart"]', band), bandModel, true);
      if (dlg.open) renderView();
    }, 150);
  });

  const rp = $('[data-rp]', dlg);
  const rpBtn = $('[data-rp-btn]', rp);
  const panel = $('[data-rp-panel]', rp);
  const text = $('[data-rp-text]', rp);
  const parsedEl = $('[data-rp-parsed]', rp);
  const applyBtn = $('[data-rp-apply]', rp);
  const hint = $('[data-rp-hint]', rp);
  let draft = { from: null, to: null };
  let month = parseIso(monthStart(today()));
  let hover = null;
  let parsed = null;

  function monthHtml(m) {
    const first = new Date(m.getFullYear(), m.getMonth(), 1);
    const off = (first.getDay() + 6) % 7;
    const now = today();
    const end = draft.to || hover;
    let h = `<div class="rp-month"><div class="rp-mname">${m.toLocaleDateString('en-GB', { month: 'long', year: 'numeric' })}</div><div class="rp-grid">`;
    h += ['Mo', 'Tu', 'We', 'Th', 'Fr', 'Sa', 'Su'].map((d) => `<span class="rp-dow">${d}</span>`).join('');
    for (let i = 0; i < 42; i++) {
      const d = new Date(m.getFullYear(), m.getMonth(), i - off + 1);
      const day = iso(d);
      const outside = d.getMonth() !== m.getMonth();
      const future = day > now;
      const isStart = day === draft.from;
      const isEnd = !!(draft.from && end && day === end && end !== draft.from);
      const between = !!(draft.from && end && day > draft.from && day < end);
      const cls = ['rp-day', outside && 'out', between && 'mid', isStart && end && end > draft.from && 'start', isEnd && 'end', (isStart || isEnd) && 'sel', day === now && 'now'].filter(Boolean).join(' ');
      h += `<button type="button" class="${cls}" data-day="${day}"${future ? ' disabled' : ''}><span>${d.getDate()}</span></button>`;
    }
    return h + '</div></div>';
  }

  function drawCals() {
    $('[data-rp-m1]', rp).innerHTML = monthHtml(month);
    $('[data-rp-m2]', rp).innerHTML = monthHtml(new Date(month.getFullYear(), month.getMonth() + 1, 1));
    $('[data-rp-next]', rp).disabled = new Date(month.getFullYear(), month.getMonth() + 1, 1) > parseIso(monthStart(today()));
    applyBtn.disabled = !parsed && !draft.from;
    hint.textContent = parsed ? `${parsed.from ? dmy(parsed.from) : 'The first visit'} → ${dmy(parsed.to || today())}` : draft.from ? (draft.to ? `${dmy(draft.from)} → ${dmy(draft.to)}` : `${dmy(draft.from)} → pick the last day`) : 'Pick the first day, then the last.';
  }

  function drawPresets() {
    $('[data-rp-presets]', rp).innerHTML = presets().map((p, i) => `<button type="button" class="rp-preset${range.label === p.label ? ' on' : ''}" data-preset="${i}"><span>${p.label}</span><small>${p.from === p.to ? dm(p.from) : `${dm(p.from)}`}</small></button>`).join('');
    $('[data-rp-all]', rp).classList.toggle('on', !range.from && !range.to);
    $('[data-rp-allsince]', rp).textContent = firstIso ? `since ${dm(firstIso)}` : '';
  }

  function openPanel() {
    draft = { from: range.from, to: range.to };
    parsed = null;
    text.value = '';
    parsedEl.hidden = true;
    month = parseIso(monthStart(range.to ? addDays(range.to, -27) : today()));
    if (month > parseIso(monthStart(today(), -1))) month = parseIso(monthStart(today(), -1));
    drawPresets();
    drawCals();
    panel.hidden = false;
    rpBtn.setAttribute('aria-expanded', 'true');
    setTimeout(() => text.focus(), 0);
  }
  function closePanel() {
    panel.hidden = true;
    rpBtn.setAttribute('aria-expanded', 'false');
  }
  function apply(r) {
    range = { from: r.from || null, to: r.to || null, label: r.label || null };
    closePanel();
    loadExplorer();
  }

  rpBtn.addEventListener('click', () => (panel.hidden ? openPanel() : closePanel()));
  dlg.addEventListener('pointerdown', (ev) => { if (!panel.hidden && !rp.contains(ev.target)) closePanel(); });
  dlg.addEventListener('keydown', (ev) => { if (ev.key === 'Escape' && !panel.hidden) { ev.preventDefault(); closePanel(); rpBtn.focus(); } });
  dlg.addEventListener('cancel', (ev) => { if (!panel.hidden) ev.preventDefault(); });

  rp.addEventListener('click', (ev) => {
    const pr = ev.target.closest('[data-preset]');
    if (pr) { apply(presets()[Number(pr.dataset.preset)]); return; }
    if (ev.target.closest('[data-rp-all]')) { apply({ from: null, to: null, label: 'All time' }); return; }
    if (ev.target.closest('[data-rp-prev]')) { month = new Date(month.getFullYear(), month.getMonth() - 1, 1); drawCals(); return; }
    if (ev.target.closest('[data-rp-next]')) { month = new Date(month.getFullYear(), month.getMonth() + 1, 1); drawCals(); return; }
    if (ev.target.closest('[data-rp-cancel]')) { closePanel(); return; }
    if (ev.target.closest('[data-rp-apply]')) {
      if (parsed) apply(parsed);
      else if (draft.from) apply({ from: draft.from, to: draft.to || draft.from });
      return;
    }
    const tryBtn = ev.target.closest('.rp-try button');
    if (tryBtn) { text.value = tryBtn.textContent; text.dispatchEvent(new Event('input')); text.focus(); return; }
    const day = ev.target.closest('[data-day]');
    if (day && !day.disabled) {
      const d = day.dataset.day;
      parsed = null; text.value = ''; parsedEl.hidden = true;
      if (!draft.from || draft.to) draft = { from: d, to: null };
      else if (d < draft.from) draft = { from: d, to: draft.from };
      else draft = { from: draft.from, to: d };
      drawCals();
    }
  });
  rp.addEventListener('mouseover', (ev) => {
    const day = ev.target.closest('[data-day]');
    if (!day || !draft.from || draft.to) return;
    if (hover !== day.dataset.day) { hover = day.dataset.day; drawCals(); }
  });
  $('.rp-cals', rp).addEventListener('mouseleave', () => { if (hover) { hover = null; drawCals(); } });
  text.addEventListener('input', () => {
    parsed = parseRange(text.value);
    parsedEl.hidden = !text.value.trim();
    parsedEl.classList.toggle('ok', !!parsed);
    parsedEl.textContent = parsed ? `${parsed.from ? dm(parsed.from) : 'First visit'} → ${dm(parsed.to || today())}` : 'Not sure yet';
    if (parsed && parsed.from) { draft = { from: parsed.from, to: parsed.to }; month = parseIso(monthStart(parsed.from)); }
    drawCals();
  });
  text.addEventListener('keydown', (ev) => { if (ev.key === 'Enter') { ev.preventDefault(); if (parsed) apply(parsed); } });
})();
