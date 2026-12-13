/* Litpax: save website enquiries and count contact clicks.
   Runs alongside each page's own WhatsApp handler and never blocks it. */
(() => {
  const page = location.pathname;
  const send = (url, data) => {
    try {
      const fd = new FormData();
      Object.entries(data).forEach(([k, v]) => fd.append(k, v == null ? '' : String(v)));
      if (navigator.sendBeacon && navigator.sendBeacon(url, fd)) return;
      fetch(url, {method: 'POST', body: fd, keepalive: true, credentials: 'same-origin'}).catch(() => {});
    } catch (e) {}
  };
  const okPhone = p => /^[+\d][\d\s-]{7,}$/.test(p);
  const val = (f, n) => (f.elements[n] && f.elements[n].value || '').trim();
  const product = () => {
    const h = document.querySelector('main h1');
    return (h ? h.innerText : document.title.split('|')[0]).replace(/\s+/g, ' ').trim().slice(0, 250);
  };

  /* quote forms (#qf) and contact form (#cf) */
  document.addEventListener('submit', e => {
    const f = e.target;
    if (!(f instanceof HTMLFormElement)) return;
    if (f.id === 'qf') {
      const name = val(f, 'name'), phone = val(f, 'phone');
      if (!name || !okPhone(phone)) return;
      send('/api/enquiry.php', {
        type: /\/custom$/.test(page) ? 'custom' : 'quote', name, phone, city: val(f, 'city'), quantity: val(f, 'qty'),
        details: val(f, 'cap'), message: val(f, 'msg'), product: product(), page, channel: 'whatsapp', website: val(f, 'website')
      });
    } else if (f.id === 'cf') {
      const name = val(f, 'name'), phone = val(f, 'phone'), msg = val(f, 'msg'), email = val(f, 'email');
      if (!name || !okPhone(phone) || (email && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email))) return;
      const tp = document.querySelector('.tp.on'), topic = tp ? tp.dataset.t : 'Enquiry';
      const sv = e.submitter && e.submitter.dataset.via, via = sv === 'mail' ? 'email' : sv === 'call' ? 'form' : 'whatsapp';
      send('/api/enquiry.php', {
        type: /dealer/i.test(topic) ? 'dealer' : /oem|custom/i.test(topic) ? 'custom' : /service|warranty/i.test(topic) ? 'service' : /export/i.test(topic) ? 'export' : via === 'form' ? 'callback' : 'contact',
        name, phone, email, city: val(f, 'city'), message: msg, product: topic, page, channel: via
      });
    }
  }, true);

  /* contact clicks */
  document.addEventListener('click', e => {
    const a = e.target.closest && e.target.closest('a,button');
    if (!a) return;
    if (a.id === 'cgSend') {
      const names = [...document.querySelectorAll('.cg-card.sel')].map(c => c.dataset.name);
      if (names.length) send('/api/enquiry.php', {type: 'catalogue', product: names.join(', ').slice(0, 250), message: names.map((n, i) => `${i + 1}. ${n}`).join('\n'), page, channel: 'whatsapp'});
      return;
    }
    if (a.id === 'cgShare') return send('/api/event.php', {type: 'share', label: 'Catalogue', page});
    if (a.id === 'cgPrint') return send('/api/event.php', {type: 'pdf', label: 'Catalogue', page});
    const href = a.getAttribute('href') || '';
    let type = '';
    if (href.startsWith('tel:')) type = 'call';
    else if (/wa\.me\//.test(href)) type = 'whatsapp';
    else if (href.startsWith('mailto:')) type = 'email';
    else if (/share\.google|maps\.app|google\.[a-z.]+\/maps/.test(href)) type = 'directions';
    if (!type) return;
    const label = (type === 'call' || type === 'whatsapp') ? (href.match(/\d{10,}/) || [''])[0] + ' · ' + (a.innerText || '').trim().slice(0, 60) : (a.innerText || '').trim().slice(0, 80);
    send('/api/event.php', {type, label, page});
  }, true);
})();
