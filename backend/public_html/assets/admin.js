/* Litpax admin helpers */
(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];

  // image preview on file pick
  $$('input[type=file][data-preview]').forEach(i => i.addEventListener('change', () => {
    const img = document.getElementById(i.dataset.preview), f = i.files[0];
    if (img && f) { img.src = URL.createObjectURL(f); img.hidden = false; }
  }));

  // spec rows
  const specs = $('#specs');
  if (specs) {
    const tpl = () => { const r = specs.querySelector('.spec-row').cloneNode(true); r.querySelectorAll('input').forEach(i => i.value = ''); return r; };
    $('#specAdd').onclick = () => { const r = tpl(); specs.appendChild(r); r.querySelector('input').focus(); };
    specs.addEventListener('click', e => { if (e.target.closest('.spec-del')) { const rows = $$('.spec-row', specs); if (rows.length > 1) e.target.closest('.spec-row').remove(); else rows[0].querySelectorAll('input').forEach(i => i.value = ''); } });
  }

  // character counters + search preview
  const counters = $$('.count[data-for]');
  const form = counters.length ? counters[0].closest('form') : null;
  const upd = () => {
    counters.forEach(c => {
      const f = form.elements[c.dataset.for], n = f.value.length, max = +c.dataset.max;
      c.textContent = '· ' + n + ' / ' + max; c.classList.toggle('over', n > max);
    });
    const t = $('#sTitle'), d = $('#sDesc');
    if (t) {
      const title = (form.elements.seo_title || form.elements.title).value || (form.elements.title ? form.elements.title.value : '') || 'Page title';
      t.textContent = title.length > 62 ? title.slice(0, 60) + '…' : title;
      const desc = (form.elements.seo_desc || form.elements.description || {}).value || (form.elements.excerpt ? form.elements.excerpt.value : '');
      d.textContent = desc.length > 158 ? desc.slice(0, 155) + '…' : (desc || 'Add a description so Google shows your own words here.');
    }
    const sl = $('#sSlug');
    if (sl && form.elements.slug) sl.textContent = form.elements.slug.value || (form.elements.title.value.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '') || 'your-post');
  };
  if (form) { form.addEventListener('input', upd); upd(); }

  // blog editor
  const ed = $('#ed');
  if (ed) {
    document.execCommand('defaultParagraphSeparator', false, 'p');
    $$('.ed-bar button').forEach(b => b.addEventListener('click', async () => {
      ed.focus();
      const c = b.dataset.cmd;
      if (c === 'link') { const u = prompt('Link address (https://… or /products/…)'); if (u && /^(https?:\/\/|\/|mailto:|tel:)/.test(u)) document.execCommand('createLink', false, u); return; }
      if (c === 'image') {
        const inp = document.createElement('input'); inp.type = 'file'; inp.accept = 'image/jpeg,image/png,image/webp';
        inp.onchange = async () => {
          const fd = new FormData(); fd.append('file', inp.files[0]); fd.append('_csrf', ed.dataset.csrf);
          b.textContent = 'Uploading…';
          try { const r = await fetch(ed.dataset.upload, {method: 'POST', body: fd, credentials: 'same-origin'}).then(r => r.json()); if (r.ok) { ed.focus(); document.execCommand('insertHTML', false, '<p><img src="' + r.url + '" alt=""></p>'); } else alert(r.error || 'Upload failed'); }
          catch (e) { alert('Upload failed'); }
          b.textContent = 'Image';
        };
        inp.click(); return;
      }
      document.execCommand(c, false, b.dataset.v ? '<' + b.dataset.v + '>' : null);
    }));
    // paste as clean HTML
    ed.addEventListener('paste', e => {
      const html = e.clipboardData.getData('text/html');
      if (!html) return;
      e.preventDefault();
      const doc = new DOMParser().parseFromString(html, 'text/html');
      doc.querySelectorAll('style,script,meta,link,o\\:p').forEach(n => n.remove());
      doc.body.querySelectorAll('*').forEach(n => { [...n.attributes].forEach(a => { if (!['href', 'src', 'alt'].includes(a.name)) n.removeAttribute(a.name); }); });
      doc.body.querySelectorAll('span,font,div').forEach(n => n.replaceWith(...n.childNodes));
      document.execCommand('insertHTML', false, doc.body.innerHTML);
    });
    ed.closest('form').addEventListener('submit', () => { $('#edBody').value = ed.innerHTML; });
  }

  // close mobile menu on outside tap
  document.addEventListener('click', e => { if (document.body.classList.contains('nav-open') && !e.target.closest('.side,.menu-btn')) document.body.classList.remove('nav-open'); });
})();
