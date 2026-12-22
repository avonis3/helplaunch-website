/* HelpLaunch, shopfront design. No libraries. Content is readable without JS. */
(function () {
  var root = document.documentElement, $ = function (s, c) { return (c || document).querySelector(s); }, $$ = function (s, c) { return [].slice.call((c || document).querySelectorAll(s)); };
  var reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var store = { get: function (k) { try { return sessionStorage.getItem(k) || ''; } catch (e) { return ''; } }, set: function (k, v) { try { sessionStorage.setItem(k, v); } catch (e) {} } };

  /* menu */
  var burger = $('.burger'), nav = $('#nav');
  if (burger) {
    var setNav = function (o) { nav.classList.toggle('open', o); burger.setAttribute('aria-expanded', o); burger.textContent = o ? 'Close' : 'Menu'; };
    burger.addEventListener('click', function () { setNav(!nav.classList.contains('open')); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && nav.classList.contains('open')) { setNav(false); burger.focus(); } });
  }

  /* the visitor's business name, painted everywhere it appears */
  var board = $('#nm'), WA = 'https://wa.me/918291649511?text=';
  var measure = document.createElement('canvas').getContext('2d');
  function fit() {
    if (!board) return;
    var t = board.value || board.placeholder;
    measure.font = '800 100px "Anek Latin", "Anek Devanagari", sans-serif';
    var w = measure.measureText(t).width * 1.16; // wide cut is wider than the canvas default
    board.style.setProperty('--fs', Math.max(16, Math.min(/[\u0900-\u097F]/.test(t) ? 46 : 58, (board.clientWidth - 12) / w * 100)) + 'px');
  }
  function paint(name) {
    name = name.trim();
    var shown = name || 'Your Business Name';
    $$('[data-nm]').forEach(function (n) { n.textContent = shown; });
    var slug = name.normalize('NFKD').toLowerCase().replace(/[^a-z0-9]/g, '');
    $$('[data-slug]').forEach(function (n) { n.textContent = slug || 'yourbusiness'; });
    root.style.setProperty('--nmfs', Math.min(2.4, 42 / Math.max(shown.length, 1)).toFixed(2));
    var msg = name ? 'Hi HelpLaunch, my business is ' + name + '. Please check how we look online.' : "Hi HelpLaunch, I'd like to discuss a project.";
    $$('[data-wa]').forEach(function (a) { a.href = WA + encodeURIComponent(msg); });
    $$('[data-ask]').forEach(function (a) { a.href = WA + encodeURIComponent('Hi HelpLaunch, ' + (name ? 'my business is ' + name + '. ' : '') + a.dataset.ask); });
    fit();
  }
  var saved = store.get('hl-name');
  if (board) {
    board.value = saved;
    board.addEventListener('input', function () { store.set('hl-name', board.value); paint(board.value); clearTimeout(guessing); guessing = setTimeout(guess, 700); });
    board.addEventListener('keydown', function (e) { if (e.key === 'Enter') { board.blur(); clearTimeout(guessing); guess(); } });
    addEventListener('resize', fit);
    if (document.fonts) document.fonts.ready.then(fit);
  }
  paint(saved);

  /* the shutter drops, the shop changes, the shutter goes up */
  var shutter = $('.shutter'), busy = 0;
  function roll(change) {
    if (!shutter || reduced) { change && change(); return; }
    clearTimeout(busy);
    shutter.classList.remove('up'); shutter.classList.add('down');
    busy = setTimeout(function () { change && change(); shutter.classList.remove('down'); shutter.classList.add('up'); }, 480);
  }
  /* once there is a name, ask what kind of business it is, and guess from the name */
  var guessing = 0, kinds = $('.kinds'), hint = $('.hint'), WORDS = {
    clinic: /clinic|dental|dentist|hospital|diagnos|patholog|\blab|doctor|\bdr\b|physio|skin|ortho|क्लिनिक|डेंटल|हॉस्पिटल/i,
    food: /restaurant|cafe|café|dhaba|kitchen|foods?\b|sweet|baker|biryani|thali|catering|hotel|रेस्टोरेंट|ढाबा|मिठाई/i,
    salon: /salon|saloon|parlou?r|beauty|\bspa\b|hair|makeup|bridal|पार्लर|सैलून|ब्यूटी/i,
    events: /event|exhibition|expo|stall|decor|wedding|इवेंट/i,
    store: /hardware|store|shop|mart|traders?|trading|electric|paint|kirana|garment|saree|textile|furniture|mobile|jewel|stationer|medical|pharmacy|दुकान|स्टोर|किराना|ट्रेडर/i };
  function ask() { if (kinds) { var on = !!board.value.trim(); kinds.hidden = !on; hint.hidden = on; } }
  function guess() {
    ask(); var n = board.value.trim();
    if (!n) { store.set('hl-type', ''); store.set('hl-picked', ''); if (root.dataset.type !== 'any') roll(function () { setType('any'); }); return; }
    if (store.get('hl-picked')) return;
    var t = Object.keys(WORDS).filter(function (k) { return WORDS[k].test(n); })[0];
    if (t && t !== root.dataset.type) { store.set('hl-type', t); roll(function () { setType(t); }); }
  }
  /* the per-trade samples wait in templates, so a first visit (and Google) reads only the real page */
  function unpack() { var ts = $$('template[data-trades]'); ts.forEach(function (t) { t.replaceWith(t.content); }); if (ts.length) paint(store.get('hl-name')); }
  function setType(t) { if (t !== 'any') unpack(); root.dataset.type = t; $$('.kinds button').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.t === t); }); }
  var savedType = store.get('hl-type'); if (savedType) setType(savedType);
  if (board) ask();
  $$('.kinds button').forEach(function (b) {
    b.addEventListener('click', function () {
      if (root.dataset.type === b.dataset.t) return;
      store.set('hl-type', b.dataset.t); store.set('hl-picked', '1');
      $$('.kinds button').forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
      roll(function () { setType(b.dataset.t); });
    });
  });

  /* scroll: story steps and the closing shutter */
  var story = $('.story'), close = $('.close'), closeSh = $('.close-sh'), step = -1, ticking = false;
  function setStep(i) {
    if (i === step) return; step = i; story.dataset.s = i;
    $$('.st-t', story).forEach(function (t, k) { t.classList.toggle('on', k === i); });
    $$('.scr', story).forEach(function (s, k) { s.classList.toggle('on', k === i); s.classList.toggle('was', k < i); });
  }
  function onScroll() {
    ticking = false; var vh = innerHeight;
    if (story) { var r = story.getBoundingClientRect(), p = -r.top / (r.height - vh); setStep(Math.max(0, Math.min(3, Math.floor(p * 4)))); }
    if (close && !reduced) { var c = (vh - close.getBoundingClientRect().top) / Math.min(vh, close.offsetHeight); closeSh.style.setProperty('--cl', Math.max(0, Math.min(1, (c - .12) / .7)).toFixed(4)); }
  }
  addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  addEventListener('resize', onScroll); onScroll();
  if (close) close.addEventListener('focusin', function () { closeSh.style.setProperty('--cl', 1); });

  /* needs: one answer open at a time */
  var nb = $$('.nd-q button');
  nb.forEach(function (b) {
    b.addEventListener('click', function () {
      var y = b.getBoundingClientRect().top;
      nb.forEach(function (x) { var on = x === b; x.setAttribute('aria-expanded', on); document.getElementById(x.getAttribute('aria-controls')).hidden = !on; });
      scrollBy(0, b.getBoundingClientRect().top - y); // keep the tapped choice still when an answer above it closes
    });
  });

  /* tabs */
  $$('[data-tabs]').forEach(function (box) {
    var tabs = $$('[role=tab]', box);
    var pick = function (t, focus) {
      tabs.forEach(function (x) { var on = x === t; x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1; document.getElementById(x.getAttribute('aria-controls')).hidden = !on; });
      if (focus) t.focus();
    };
    tabs.forEach(function (t, i) {
      t.tabIndex = i ? -1 : 0;
      t.addEventListener('click', function () { pick(t); });
      t.addEventListener('keydown', function (e) {
        var d = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key];
        if (d) { e.preventDefault(); pick(tabs[(i + d + tabs.length) % tabs.length], true); }
      });
    });
  });

  /* before and after */
  $$('.cmp input').forEach(function (r) { r.addEventListener('input', function () { r.closest('.cmp').style.setProperty('--p', r.value + '%'); }); });

  /* work filters */
  var fb = $$('.filters button');
  fb.forEach(function (b) {
    b.addEventListener('click', function () {
      fb.forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
      $$('.cards .card').forEach(function (c) { c.hidden = b.dataset.f !== 'all' && (' ' + c.dataset.s + ' ').indexOf(' ' + b.dataset.f + ' ') < 0; });
    });
  });
  $$('[data-like]').forEach(function (a) { a.addEventListener('click', function () { store.set('hl-like', a.dataset.like); }); });

  /* analytics: only loaded on helplaunch.in, and never sends personal data */
  var track = function (n, p) { if (window.gtag) window.gtag('event', n, p || {}); };
  document.addEventListener('click', function (ev) {
    var a = ev.target.closest && ev.target.closest('a[href]'); if (!a) return;
    var h = a.getAttribute('href'), w = { page_path: location.pathname };
    if (h.indexOf('https://wa.me/') === 0) track('whatsapp_click', w);
    else if (h.indexOf('tel:') === 0) track('phone_click', w);
    else if (h.indexOf('mailto:') === 0) track('email_click', w);
  });

  /* contact form */
  var form = $('form[data-formspree]');
  if (form) {
    var svc = $('#f-what'), msg = $('#f-msg'), biz = $('#f-biz'), h = $('[data-h]');
    if (saved) biz.value = saved;
    if (location.hash === '#audit') { svc.value = 'Free website audit'; h.textContent = saved ? 'A free check for ' + saved + '.' : 'Check my business for free.'; msg.placeholder = 'For example: we have a website, but we get only two or three calls a month from it.'; }
    if (location.hash === '#project' && store.get('hl-like')) msg.value = 'I would like something like your ' + store.get('hl-like').toLowerCase().replace(/\bai\b/g, 'AI').replace('whatsapp', 'WhatsApp') + '. ';
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var out = $('.fmsg', form), btn = $('button[type=submit]', form), v = svc.value;
      btn.disabled = true; btn.textContent = 'Sending';
      fetch(form.action, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } })
        .then(function (r) { if (!r.ok) throw 0; track('generate_lead', { form_name: 'contact', service: v }); form.reset(); out.className = 'fmsg ok'; out.textContent = 'Sent. We will reply within one working day, usually on WhatsApp.'; })
        .catch(function () { out.className = 'fmsg err'; out.textContent = 'That did not go through. Message us on WhatsApp at +91 82916 49511 or email info@helplaunch.in.'; })
        .finally(function () { btn.disabled = false; btn.textContent = 'Send'; });
    });
  }
})();
