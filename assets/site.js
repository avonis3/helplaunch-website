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

  // contact form → Formspree
  var form = document.querySelector('form[data-formspree]');
  if (form) form.addEventListener('submit', function (e) {
    e.preventDefault();
    var msg = form.querySelector('.fmsg'), btn = form.querySelector('button[type=submit]');
    btn.disabled = true; btn.firstChild.textContent = 'Sending… ';
    fetch(form.action, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } })
      .then(function (r) {
        if (!r.ok) throw 0;
        form.reset(); msg.className = 'fmsg ok';
        msg.textContent = 'Sent. We will reply within one working day, usually on WhatsApp.';
      })
      .catch(function () {
        msg.className = 'fmsg err';
        msg.textContent = 'That did not go through. Please message us on WhatsApp at +91 82916 49511 or email info@helplaunch.in.';
      })
      .finally(function () { btn.disabled = false; btn.firstChild.textContent = 'Send project details '; });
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

  /* ---------- HERO STAGE: tap through Messages / Documents / Data / Running ---------- */
  var stage = document.querySelector('.stage');
  if (stage) {
    var scenes = stage.querySelectorAll('.scene'), tabs = stage.querySelectorAll('.stage-tabs button'),
        dots = stage.querySelectorAll('.dots i'), dotCount = stage.querySelector('[data-dotcount]');
    var cur = -1, timer = null, play = null;
    var intro = [
      function () { return gsap.fromTo(stage.querySelectorAll('.s-chat .bub'), { autoAlpha: 0, y: 14 }, { autoAlpha: 1, y: 0, stagger: .55, duration: .5 }); },
      function () {
        var t = gsap.timeline();
        t.fromTo(stage.querySelectorAll('.doc'), { rotate: 0, x: 0 }, { rotate: function (i) { return [-7, 4, 0][i]; }, x: function (i) { return [-14, 10, 0][i]; }, duration: .6, stagger: .08 })
         .fromTo(stage.querySelector('.scanbar'), { top: '0%', autoAlpha: 1 }, { top: '84%', duration: 1.6, ease: 'none' }, '<')
         .fromTo(stage.querySelectorAll('.field'), { autoAlpha: 0, x: 18 }, { autoAlpha: 1, x: 0, stagger: .3, duration: .45 }, '<.2')
         .to(stage.querySelector('.scanbar'), { autoAlpha: 0, duration: .3 });
        return t;
      },
      function () {
        var lit = { n: 0 }, t = gsap.timeline();
        t.to(lit, { n: dots.length, duration: 1.6, ease: 'none', onUpdate: function () {
            var n = Math.round(lit.n);
            dots.forEach(function (d, i) { d.classList.toggle('lit', i < n); });
            if (dotCount) dotCount.textContent = Math.round(n / dots.length * 135);
          } })
         .fromTo(stage.querySelectorAll('.chart i'), { scaleY: 0 }, { scaleY: 1, stagger: .06, duration: .5 }, '<.2');
        return t;
      },
      function () { return gsap.fromTo(stage.querySelectorAll('.tile'), { autoAlpha: 0, y: 16, scale: .97 }, { autoAlpha: 1, y: 0, scale: 1, stagger: .18, duration: .5 }); }
    ];
    var show = function (i) {
      if (i === cur) return;
      if (play) play.kill();
      scenes.forEach(function (s, k) { if (k !== i) gsap.to(s, { autoAlpha: 0, y: -16, duration: .3 }); });
      gsap.fromTo(scenes[i], { autoAlpha: 0, y: 16 }, { autoAlpha: 1, y: 0, duration: .4, delay: cur < 0 ? 0 : .2 });
      tabs.forEach(function (t, k) { t.classList.toggle('on', k === i); t.setAttribute('aria-selected', k === i); });
      cur = i; play = intro[i]();
    };
    var auto = function () { clearInterval(timer); timer = setInterval(function () { show((cur + 1) % scenes.length); }, 6500); };
    tabs.forEach(function (t, k) { t.addEventListener('click', function () { show(k); auto(); }); });
    gsap.set(scenes, { autoAlpha: 0 });
    show(0); auto();
    gsap.from('.hero h1, .hero-cta, .hero-proof', { y: 26, autoAlpha: 0, duration: 1, ease: 'power3.out', stagger: .1, delay: .1 });
    gsap.from(stage, { y: 40, autoAlpha: 0, duration: 1.2, ease: 'power3.out', delay: .3 });
  }

  /* ---------- SERVICES: sideways track ---------- */
  var pin = document.querySelector('.svc-pin');
  if (pin) mm.add('(min-width: 901px)', function () {
    var track = pin.querySelector('.svc-track'), bar = pin.querySelector('.svc-progress i');
    var dist = function () { return Math.max(0, track.scrollWidth - window.innerWidth + 56); };
    gsap.to(track, { x: function () { return -dist(); }, ease: 'none',
      scrollTrigger: { trigger: pin.closest('section'), start: 'top top', end: function () { return '+=' + dist(); }, pin: true, scrub: .5, invalidateOnRefresh: true,
        onUpdate: function (s) { if (bar) bar.style.transform = 'scaleX(' + s.progress + ')'; } } });
  });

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

  window.addEventListener('load', function () { ScrollTrigger.refresh(); });
})();
