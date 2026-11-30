(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];

  const store = {
    get(k, d) { try { const v = localStorage.getItem('csi:' + k); return v === null ? d : v; } catch { return d; } },
    set(k, v) { try { localStorage.setItem('csi:' + k, v); } catch {  } },
  };

  let tt;
  function toast(msg) {
    const el = $('#toast');
    if (!el) return;
    el.textContent = msg;
    el.classList.add('show');
    clearTimeout(tt);
    tt = setTimeout(() => el.classList.remove('show'), 1800);
  }

  function saveBlob(blob, name) {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = name;
    document.body.appendChild(a);
    a.click();
    setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 500);
  }

  async function copyText(text, msg = 'Copied') {
    try { await navigator.clipboard.writeText(text); toast(msg); }
    catch {
      const t = document.createElement('textarea');
      t.value = text; document.body.appendChild(t); t.select();
      try { document.execCommand('copy'); toast(msg); } catch { toast('Copy failed'); }
      t.remove();
    }
  }

  const btn = $('#themeBtn');
  if (btn) btn.addEventListener('click', () => {
    const root = document.documentElement;
    const cur = root.getAttribute('data-theme') || (matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
    const next = cur === 'dark' ? 'light' : 'dark';
    root.setAttribute('data-theme', next);
    store.set('theme', next);
  });

  function openDialog(d) {
    if (!d) return;
    if (typeof d.showModal === 'function') d.showModal(); else d.setAttribute('open', '');
    document.documentElement.classList.add('dlg-open');
  }
  function openHire() {
    const d = $('#hireDlg');
    const pre = $('#hireAscii');
    if (pre && !pre.dataset.loaded) {
      pre.dataset.loaded = '1';
      fetch(pre.dataset.src).then((r) => r.ok ? r.text() : Promise.reject()).then((html) => {
        pre.innerHTML = html;
        pre.classList.add('ready');
      }).catch(() => { delete pre.dataset.loaded; });
    }
    openDialog(d);
  }
  $$('dialog.dlg').forEach((d) => {
    d.addEventListener('click', (ev) => {
      if (ev.target === d || ev.target.closest('[data-close]')) d.close();
    });
    d.addEventListener('close', () => {
      if (!$('dialog.dlg[open]')) document.documentElement.classList.remove('dlg-open');
    });
  });
  document.addEventListener('click', (ev) => {
    const open = ev.target.closest('[data-donate]');
    if (open) { ev.preventDefault(); openDialog($('#donateDlg')); return; }
    const hire = ev.target.closest('[data-hire]');
    if (hire) { ev.preventDefault(); openHire(); return; }
    const cp = ev.target.closest('dialog [data-copy]');
    if (cp) copyText(cp.dataset.copy, 'Copied ' + cp.dataset.copy);
  });

  const base = document.body.dataset.base || '/';
  const ua = navigator.userAgent || '';
  if (!navigator.webdriver && !/bot|crawl|spider|headless|lighthouse/i.test(ua)) {
    const send = () => {
      try {
        fetch(base + 'api/hit', { method: 'POST', credentials: 'same-origin', keepalive: true, headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ p: location.pathname }) }).catch(() => {});
      } catch {  }
    };
    if (document.visibilityState === 'prerender') document.addEventListener('visibilitychange', send, { once: true });
    else send();
  }

  window.NN = { $, $$, store, toast, saveBlob, copyText, openDialog, base };
})();
