/* Litpax: quick enquiry sheet ("we'll call you back") opened from the header, the mobile bar and any [data-enquire] link. */
(() => {
  const sheet = document.getElementById('lxSheet');
  if (!sheet) return;
  const form = sheet.querySelector('form'), body = sheet.querySelector('.lx-body'), done = sheet.querySelector('.lx-ok');
  const err = sheet.querySelector('.lx-err'), go = sheet.querySelector('.lx-go');
  const types = {buy: 'callback', service: 'service', dealer: 'dealer', export: 'export', oem: 'custom'};
  const labels = {buy: 'Buy a battery', service: 'Service & warranty', dealer: 'Become a dealer', export: 'Export enquiry', oem: 'OEM / custom pack'};
  let last = null;

  const open = topic => {
    last = document.activeElement;
    body.hidden = false; done.hidden = true; err.textContent = '';
    const r = form.querySelector('input[name=topic][value="' + (topic || 'buy') + '"]') || form.querySelector('input[name=topic]');
    r.checked = true;
    sheet.classList.add('open'); sheet.setAttribute('aria-hidden', 'false'); document.body.classList.add('lx-lock');
    setTimeout(() => (form.elements.name.value ? form.elements.phone : form.elements.name).focus(), 60);
  };
  const close = () => {
    sheet.classList.remove('open'); sheet.setAttribute('aria-hidden', 'true'); document.body.classList.remove('lx-lock');
    if (last && last.focus) last.focus();
  };

  document.addEventListener('click', e => {
    const a = e.target.closest && e.target.closest('[data-enquire], .hdr-cta a.btn[href="/contact"], .drawer a.btn[href="/contact"]');
    if (!a) return;
    e.preventDefault();
    const d = document.getElementById('drawer');
    if (d && d.classList.contains('open')) { const c = document.getElementById('closeMenu'); if (c) c.click(); }
    open(a.dataset.enquire || (/service/.test(location.pathname) ? 'service' : /export/.test(location.pathname) ? 'export' : 'buy'));
  });
  sheet.addEventListener('click', e => { if (e.target === sheet || e.target.closest('.lx-x')) close(); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && sheet.classList.contains('open')) close(); });
  form.querySelectorAll('input').forEach(i => i.addEventListener('input', () => i.classList.remove('bad')));

  form.addEventListener('submit', async e => {
    e.preventDefault();
    const name = form.elements.name.value.trim(), phone = form.elements.phone.value.trim();
    const okP = /^[+\d][\d\s-]{7,}$/.test(phone) && phone.replace(/\D/g, '').length >= 10;
    form.elements.name.classList.toggle('bad', !name); form.elements.phone.classList.toggle('bad', !okP);
    if (!name || !okP) { err.textContent = 'Please enter your name and a 10-digit phone number.'; return; }
    const topic = (form.querySelector('input[name=topic]:checked') || {}).value || 'buy';
    const fd = new FormData();
    const data = {type: types[topic] || 'callback', name, phone, city: form.elements.city.value.trim(), message: form.elements.msg.value.trim(),
      product: labels[topic] + ' · ' + (document.title.split('|')[0].trim()), page: location.pathname, channel: 'form', website: form.elements.website.value};
    Object.entries(data).forEach(([k, v]) => fd.append(k, v));
    go.disabled = true; err.textContent = '';
    try {
      const r = await fetch('/api/enquiry.php', {method: 'POST', body: fd, credentials: 'same-origin'});
      const j = await r.json().catch(() => ({}));
      if (!r.ok || !j.ok) throw new Error(j.error || 'failed');
      done.querySelector('.who').textContent = name.split(' ')[0];
      done.querySelector('.num').textContent = phone;
      body.hidden = true; done.hidden = false; form.elements.msg.value = '';
    } catch (x) {
      err.textContent = (x && x.message && x.message !== 'failed' && x.message.length < 120) ? x.message : 'Could not send right now. Please call or WhatsApp us using the buttons below.';
    } finally { go.disabled = false; }
  });
})();
