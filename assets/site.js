/* HelpLaunch — site behaviour. Content is fully visible without JS; motion is layered on top. */
(function () {
  var root = document.documentElement;
  root.classList.remove('no-js'); root.classList.add('js');

  // header + mobile menu
  var hd = document.querySelector('.hd');
  var onScroll = function () { hd && hd.classList.toggle('solid', window.scrollY > 20); };
  onScroll(); window.addEventListener('scroll', onScroll, { passive: true });
  var burger = document.querySelector('.burger'), nav = document.querySelector('.hd nav');
  if (burger) burger.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    burger.setAttribute('aria-expanded', open);
    if (open) hd.classList.add('solid');
  });

  // work filters (/work/)
  var fbtns = document.querySelectorAll('.filters button');
  fbtns.forEach(function (b) {
    b.addEventListener('click', function () {
      fbtns.forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
      var f = b.dataset.f;
      document.querySelectorAll('.grid-cards .pcard').forEach(function (c) {
        c.hidden = !(f === 'all' || (' ' + c.dataset.s + ' ').indexOf(' ' + f + ' ') > -1);
      });
      if (window.ScrollTrigger) ScrollTrigger.refresh();
    });
  });

  // analytics events (GA4; no personal data is sent)
  var track = function (name, params) { if (window.gtag) window.gtag('event', name, params || {}); };
  document.addEventListener('click', function (ev) {
    var a = ev.target.closest && ev.target.closest('a[href]');
    if (!a) return;
    var h = a.getAttribute('href'), where = { page_path: location.pathname };
    if (h.indexOf('https://wa.me/') === 0) track('whatsapp_click', where);
    else if (h.indexOf('tel:') === 0) track('phone_click', where);
    else if (h.indexOf('mailto:') === 0) track('email_click', where);
  });

  // contact form → Formspree
  var form = document.querySelector('form[data-formspree]');
  if (form) form.addEventListener('submit', function (e) {
    e.preventDefault();
    var msg = form.querySelector('.fmsg'), btn = form.querySelector('button[type=submit]');
    var svcSel = form.querySelector('select'), svcVal = svcSel ? svcSel.value : '';
    btn.disabled = true; btn.firstChild.textContent = 'Sending… ';
    fetch(form.action, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } })
      .then(function (r) {
        if (!r.ok) throw 0;
        track('generate_lead', { form_name: 'contact', service: svcVal });
        form.reset(); msg.className = 'fmsg ok';
        msg.textContent = 'Sent. We will reply within one working day, usually on WhatsApp.';
      })
      .catch(function () {
        msg.className = 'fmsg err';
        msg.textContent = 'That did not go through. Please message us on WhatsApp at +91 82916 49511 or email info@helplaunch.in.';
      })
      .finally(function () { btn.disabled = false; btn.firstChild.textContent = 'Send project details '; });
  });

  // contact: arriving from "Get a free audit" preselects it
  if (location.hash === '#audit') {
    var sel = document.querySelector('#f-what');
    if (sel) for (var i = 0; i < sel.options.length; i++) if (sel.options[i].text === 'Free website audit') sel.selectedIndex = i;
  }
  // before/after sliders
  document.querySelectorAll('.cmp input').forEach(function (r) {
    var box = r.closest('.cmp');
    r.addEventListener('input', function () { box.style.setProperty('--p', r.value + '%'); });
  });
  // services sideways scroll buttons
  var sc = document.querySelector('.svc-scroll');
  document.querySelectorAll('.svc-btn').forEach(function (b) {
    b.addEventListener('click', function () {
      var card = sc.querySelector('.svc'); var step = card ? card.offsetWidth + 22 : 400;
      sc.scrollBy({ left: step * +b.dataset.dir, behavior: 'smooth' });
    });
  });

  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduced || !window.gsap || !window.ScrollTrigger) { root.classList.add('reduced'); return; }
  gsap.registerPlugin(ScrollTrigger);

  // smooth scroll
  if (window.Lenis) {
    var lenis = new Lenis({ duration: 1.1, smoothWheel: true });
    lenis.on('scroll', ScrollTrigger.update);
    gsap.ticker.add(function (t) { lenis.raf(t * 1000); });
    gsap.ticker.lagSmoothing(0);
    document.querySelectorAll('a[href^="#"]').forEach(function (a) {
      a.addEventListener('click', function (e) {
        var t = document.querySelector(a.getAttribute('href'));
        if (t) { e.preventDefault(); lenis.scrollTo(t, { offset: -80 }); }
      });
    });
  }

  var mm = gsap.matchMedia();

  /* ---------- HERO STAGE: Website / Google / WhatsApp / Enquiries ---------- */
  var stage = document.querySelector('.stage');
  if (stage) {
    var scenes = stage.querySelectorAll('.scene'), tabs = stage.querySelectorAll('.stage-tabs button'),
        caps = stage.querySelectorAll('.stage-cap p');
    var cur = -1, timer = null, play = null;
    var extra = [
      function (t) { t.fromTo(stage.querySelector('.wipe'), { clipPath: 'inset(0 0% 0 0)' }, { clipPath: 'inset(0 100% 0 0)', duration: 1.4, ease: 'power2.inOut', delay: .5 }, 0); },
      function () {}, function () {},
      function (t) { t.fromTo(stage.querySelectorAll('.tilechart i'), { scaleY: 0 }, { scaleY: 1, stagger: .05, duration: .5 }, .3); }
    ];
    var show = function (i) {
      if (i === cur) return;
      if (play) play.kill();
      scenes.forEach(function (s, k) { if (k !== i) gsap.to(s, { autoAlpha: 0, y: -14, duration: .3 }); });
      gsap.fromTo(scenes[i], { autoAlpha: 0, y: 14 }, { autoAlpha: 1, y: 0, duration: .4, delay: cur < 0 ? 0 : .2 });
      tabs.forEach(function (t, k) { t.classList.toggle('on', k === i); t.setAttribute('aria-selected', k === i); });
      caps.forEach(function (c, k) { gsap.to(c, { autoAlpha: k === i ? 1 : 0, duration: .3 }); });
      play = gsap.timeline({ delay: cur < 0 ? .4 : .25 });
      play.fromTo(scenes[i].querySelectorAll('[data-a]'), { autoAlpha: 0, y: 12 }, { autoAlpha: 1, y: 0, stagger: .4, duration: .45 }, 0);
      extra[i](play);
      cur = i;
    };
    var auto = function () { clearInterval(timer); timer = setInterval(function () { show((cur + 1) % scenes.length); }, 6000); };
    tabs.forEach(function (t, k) { t.addEventListener('click', function () { show(k); auto(); }); });
    gsap.set(scenes, { autoAlpha: 0 }); gsap.set(caps, { autoAlpha: 0 });
    show(0); auto();
    gsap.from('.hero h1, .hero p.lead, .hero-cta', { y: 24, autoAlpha: 0, duration: .9, ease: 'power3.out', stagger: .08, delay: .05 });
    gsap.from(stage, { y: 36, autoAlpha: 0, duration: 1.1, ease: 'power3.out', delay: .25 });
  }

  /* ---------- WORK: cards stack and recede ---------- */
  mm.add('(min-width: 901px)', function () {
    var cards = gsap.utils.toArray('.stack .wcard');
    cards.forEach(function (c, i) {
      if (i === cards.length - 1) return;
      gsap.fromTo(c, { scale: 1, filter: 'brightness(1)' }, { scale: .94, filter: 'brightness(.92)', ease: 'none',
        scrollTrigger: { trigger: cards[i + 1], start: 'top 85%', end: 'top 120px', scrub: true } });
    });
  });

  /* ---------- PROCESS: line draws, steps light up ---------- */
  var proc = document.querySelector('.proc');
  if (proc) {
    var steps = proc.querySelectorAll('.step');
    gsap.to(proc.querySelector('.proc-line i'), { scaleX: 1, ease: 'none',
      scrollTrigger: { trigger: proc, start: 'top 75%', end: 'bottom 55%', scrub: true,
        onUpdate: function (s) { steps.forEach(function (st, i) { st.classList.toggle('on', s.progress >= i / (steps.length - 1) - .02); }); } } });
  }

  /* ---------- HOW WE WORK: vertical timeline fills ---------- */
  var tlb = document.querySelector('.tl');
  if (tlb) {
    var tls = tlb.querySelectorAll('.tl-step');
    gsap.to(tlb.querySelector('.tl-line i'), { scaleY: 1, ease: 'none',
      scrollTrigger: { trigger: tlb, start: 'top 70%', end: 'bottom 60%', scrub: true,
        onUpdate: function (st) { tls.forEach(function (x, i) { x.classList.toggle('on', st.progress >= i / (tls.length - 1) - .02); }); } } });
  }

  /* ---------- HOME: journey cards hop up one after another ---------- */
  var jsteps = gsap.utils.toArray('.journey .jstep');
  if (jsteps.length) {
    var hop = gsap.timeline({ paused: true });
    jsteps.forEach(function (c, i) {
      hop.to(c, { y: -26, duration: .32, ease: 'power2.out' }, i * .42)
         .to(c, { y: 0, duration: .6, ease: 'bounce.out' }, i * .42 + .32);
    });
    ScrollTrigger.create({ trigger: '.journey', start: 'top 72%',
      onEnter: function () { hop.restart(); }, onEnterBack: function () { hop.restart(); } });
  }

  window.addEventListener('load', function () { ScrollTrigger.refresh(); });
})();
