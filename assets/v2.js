/* v2 home: scroll-driven panels (hero darkening, department showcase, stacked cards, horizontal services rail, steps). */
(function () {
  var RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var wide = function () { return innerWidth > 900; };
  var clamp = function (v, a, b) { return Math.max(a, Math.min(b, v)); };
  var prog = function (el) { var r = el.getBoundingClientRect(), span = r.height - innerHeight; return span > 0 ? clamp(-r.top / span, 0, 1) : 0; };

  /* mobile menu */
  var mb = document.querySelector('.nv-m'), dr = document.getElementById('nvd');
  if (mb && dr) mb.addEventListener('click', function () {
    var o = mb.getAttribute('aria-expanded') === 'true';
    mb.setAttribute('aria-expanded', String(!o)); dr.hidden = o;
  });

  var hero = document.querySelector('[data-hero]'), hp = hero && hero.querySelector('.hx-p');
  var show = document.querySelector('[data-show]');
  var hz = document.querySelector('[data-hz]'), hzt = hz && hz.querySelector('.hz-t');
  var stk = [].slice.call(document.querySelectorAll('.stk'));
  var drs = document.querySelector('[data-drs]'), drt = drs && drs.querySelector('.drs-t'), drMax = 0;
  /* doctors: section is as tall as the sideways travel, so the row slides while pinned and the page continues after the last doctor */
  function drSize() {
    if (!drs || RM) return;
    document.documentElement.classList.add('drs-on');
    drMax = Math.max(0, drt.scrollWidth - innerWidth);
    drs.style.height = (innerHeight + drMax) + 'px';
  }
  drSize();

  /* department showcase */
  var names = show ? [].slice.call(show.querySelectorAll('.sc-l li')) : [];
  var cards = show ? [].slice.call(show.querySelectorAll('.sc-c')) : [];
  var bgs = show ? [].slice.call(show.querySelectorAll('.sc-bg img')) : [];
  var cur = -1;
  function setDept(i) {
    if (i === cur) return; cur = i;
    [names, cards, bgs].forEach(function (L) { L.forEach(function (el, k) { el.classList.toggle('on', k === i); }); });
    if (wide() && names[i]) {
      var list = names[0].parentNode, h = list.clientHeight, li = names[i];
      var y = h / 2 - (li.offsetTop + li.offsetHeight / 2) + names[0].offsetTop;
      names.forEach(function (el) { el.style.setProperty('--y', y + 'px'); });
    } else if (names[i]) {
      var l = names[i].parentNode; l.scrollTo({ left: names[i].offsetLeft - l.clientWidth / 2 + names[i].offsetWidth / 2, behavior: RM ? 'auto' : 'smooth' });
    }
  }
  if (show) {
    setDept(0);
    names.forEach(function (li, k) {
      li.querySelector('a').addEventListener('click', function (e) {
        if (!wide()) { e.preventDefault(); setDept(k); return; }
        if (k !== cur) { e.preventDefault(); var r = show.getBoundingClientRect(), span = show.offsetHeight - innerHeight;
          scrollTo({ top: scrollY + r.top + span * (k + .5) / names.length, behavior: RM ? 'auto' : 'smooth' }); }
      });
    });
  }

  /* steps */
  var steps = [].slice.call(document.querySelectorAll('.sp-l li'));

  var tick = false;
  function frame() {
    tick = false;
    if (hp && wide() && !RM) {
      var d = clamp((prog(hero) - .15) / .55, 0, 1);
      hp.style.setProperty('--d', d.toFixed(3)); hp.classList.toggle('dk', d > .45);
    }
    if (show && wide() && !RM) setDept(Math.min(names.length - 1, Math.floor(prog(show) * names.length)));
    if (hz && hzt && wide() && !RM) {
      var max = hzt.scrollWidth - innerWidth;
      hzt.style.setProperty('--x', (prog(hz) * Math.max(0, max)).toFixed(1) + 'px'); /* RTL: content overflows to the left, so move right */
    }
    if (drs && drt && !RM) {
      var rr = drs.getBoundingClientRect(), span = drs.offsetHeight - innerHeight;
      var pr = span > 0 ? clamp(-rr.top / span, 0, 1) : 0;
      drt.style.setProperty('--x', (pr * drMax).toFixed(1) + 'px'); /* RTL: extra doctors sit to the left, so slide right */
    }
    if (wide() && !RM) stk.forEach(function (c, k) {
      var nx = stk[k + 1]; if (!nx) return;
      var a = c.getBoundingClientRect(), b = nx.getBoundingClientRect();
      var t = clamp(1 - (b.top - a.top) / a.height, 0, 1);
      c.style.setProperty('--s', (1 - t * .06).toFixed(3)); c.style.setProperty('--b', (1 - t * .35).toFixed(3));
    });
    var mid = innerHeight * .55;
    steps.forEach(function (s) { var r = s.getBoundingClientRect(); s.classList.toggle('on', r.top < mid && r.bottom > innerHeight * .2); });
  }
  function req() { if (!tick) { tick = true; requestAnimationFrame(frame); } }
  addEventListener('scroll', req, { passive: true }); addEventListener('resize', function () { cur = -1; drSize(); req(); });
  frame();

  /* doctors rail: drag with the mouse */
  [].forEach.call(document.querySelectorAll('[data-drag]'), function (el) {
    var down = false, x0 = 0, s0 = 0, moved = false;
    el.addEventListener('pointerdown', function (e) { if (e.pointerType !== 'mouse') return; down = true; moved = false; x0 = e.clientX; s0 = el.scrollLeft; });
    addEventListener('pointermove', function (e) { if (!down) return; var dx = e.clientX - x0; if (Math.abs(dx) > 4) { moved = true; el.classList.add('dg'); } el.scrollLeft = s0 - dx; });
    addEventListener('pointerup', function () { down = false; el.classList.remove('dg'); });
    el.addEventListener('click', function (e) { if (moved) { e.preventDefault(); moved = false; } }, true);
  });

  /* "more" menu in the nav */
  var mb = document.querySelector('.nv-mb'), mp = document.getElementById('nvmore');
  if (mb && mp) {
    var setMore = function (o) { mb.setAttribute('aria-expanded', o); mp.hidden = !o; };
    mb.addEventListener('click', function (e) { e.stopPropagation(); setMore(mp.hidden); });
    document.addEventListener('click', function (e) { if (!mp.hidden && !mp.contains(e.target)) setMore(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !mp.hidden) { setMore(false); mb.focus(); } });
  }

  /* dark mode: same stored choice ('theme' in localStorage) as the main site */
  var root = document.documentElement, tm = document.querySelector('meta[name="theme-color"]');
  function syncTheme() {
    var dk = root.dataset.theme === 'dark';
    [].forEach.call(document.querySelectorAll('[data-theme-toggle]'), function (b) {
      b.setAttribute('aria-pressed', dk); var l = b.querySelector('span'); if (l) l.textContent = dk ? 'الوضع النهاري' : 'الوضع الليلي';
    });
    if (tm) tm.content = dk ? '#0D1318' : '#FFFFFF';
  }
  [].forEach.call(document.querySelectorAll('[data-theme-toggle]'), function (b) {
    b.addEventListener('click', function () {
      var dk = root.dataset.theme !== 'dark';
      if (dk) root.dataset.theme = 'dark'; else delete root.dataset.theme;
      try { localStorage.setItem('theme', dk ? 'dark' : 'light'); } catch (e) {}
      syncTheme();
    });
  });
  syncTheme();

  /* booking form -> ready WhatsApp message (nothing is stored on the site) */
  var bf = document.querySelector('form.bf2');
  if (bf) {
    var dep = bf.elements.dept, doc = bf.elements.doctor, docs = JSON.parse(bf.dataset.docs || '{}'), day = bf.elements.day;
    var fillDocs = function () {
      var list = docs[dep.value] || [], keep = doc.value;
      doc.innerHTML = '<option value="">أي طبيب متاح</option>' + list.map(function (n) { return '<option>' + n + '</option>'; }).join('');
      doc.value = list.indexOf(keep) > -1 ? keep : '';
      doc.closest('.fd').hidden = !list.length;
    };
    dep.addEventListener('change', fillDocs); fillDocs();
    var t = new Date(), p2 = function (x) { return (x < 10 ? '0' : '') + x; };
    if (day) day.min = t.getFullYear() + '-' + p2(t.getMonth() + 1) + '-' + p2(t.getDate());
    var er = bf.querySelector('.er:not([data-agree-err])'), ag = bf.querySelector('[data-agree]'), ae = bf.querySelector('[data-agree-err]');
    if (ag) ag.addEventListener('change', function () { if (ag.checked) { ag.setAttribute('aria-invalid', 'false'); if (ae) ae.classList.remove('on'); } });
    bf.addEventListener('input', function (e) { if (e.target.getAttribute('aria-invalid') === 'true' && String(e.target.value).trim()) { e.target.setAttribute('aria-invalid', 'false'); if (!bf.querySelector('[aria-invalid="true"]')) er.classList.remove('on'); } });
    bf.addEventListener('change', function (e) { if (e.target === dep && dep.value) { dep.setAttribute('aria-invalid', 'false'); if (!bf.querySelector('[aria-invalid="true"]')) er.classList.remove('on'); } });
    bf.addEventListener('submit', function (e) {
      e.preventDefault();
      var bad = [];
      [bf.elements.name, bf.elements.tel, dep].forEach(function (el) { var ok = el === bf.elements.tel ? el.value.replace(/\D/g, '').length >= 9 : el.value.trim() !== ''; el.setAttribute('aria-invalid', ok ? 'false' : 'true'); if (!ok) bad.push(el); });
      if (bad.length) { er.classList.add('on'); bad[0].focus(); return; }
      er.classList.remove('on');
      /* consent box (privacy policy): no WhatsApp message without it */
      if (ag && !ag.checked) { ag.setAttribute('aria-invalid', 'true'); if (ae) ae.classList.add('on'); ag.focus(); return; }
      if (ag) { ag.setAttribute('aria-invalid', 'false'); if (ae) ae.classList.remove('on'); }
      var per = bf.querySelector('input[name="period"]:checked'), ENL = document.documentElement.lang === 'en';
      var L = ['السلام عليكم، أرغب في حجز موعد في مجمع الشفاء:', 'الاسم: ' + bf.elements.name.value.trim(), (ENL ? 'Mobile: ' : 'رقم الجوال: ') + bf.elements.tel.value.trim(), 'القسم: ' + dep.value];
      if (doc.value) L.push('الطبيب: ' + doc.value);
      if (day && day.value) L.push('اليوم المفضل: ' + day.value);
      if (per) L.push('الفترة: ' + per.value);
      var pay = bf.querySelector('input[name="pay"]:checked'); if (pay) L.push((ENL ? 'Payment: ' : 'طريقة الدفع: ') + pay.value);
      var nt = bf.elements.notes.value.trim(); if (nt) L.push('ملاحظات: ' + nt);
      (window.dataLayer = window.dataLayer || []).push({ event: 'contact_click', channel: 'whatsapp', form: 'booking', department: dep.value, page_section: 'v2_booking_form' });
      window.open('https://wa.me/' + bf.dataset.wa + '?text=' + encodeURIComponent(L.join('\n')), '_blank', 'noopener');
    });
  }

  /* reveal on scroll */
  if (!RM && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { rootMargin: '0px 0px -10% 0px' });
    [].forEach.call(document.querySelectorAll('.sk .tt,.sk .sub,.hz .tt,.fq .tt,.ct .tt,.ct .sub,.sv,.fq-l details,.ct-b,.sp-h,.co-h,.cc'), function (el) { el.classList.add('rvl'); io.observe(el); });
  }

  /* living wave at the bottom of the closing section: tall base + crests that bob on their own */
  /* each .wv can set its colour (data-color) and size (data-scale): blue under the closing section, green under the doctors */
  [].forEach.call(document.querySelectorAll('.wv'), function (root, n) {
    var COLOR = root.dataset.color || '#1F95E6', SC = parseFloat(root.dataset.scale || '1'), FILL = 0.5, W = 1440, PTS = 8, MARGIN = W * 0.18, TAU = Math.PI * 2;
    var LAYERS = [
      { wave: 400, opacity: 0.60, speed: 0.50, blur: 1.2, seed: 11 },
      { wave: 300, opacity: 0.75, speed: 0.60, blur: 1.0, seed: 29 },
      { wave: 150, amp: 80, opacity: 1.00, speed: 0.70, blur: 0.8, seed: 53 }
    ];
    var xs = [];
    for (var i = 0; i <= PTS; i++) xs.push(-MARGIN + i * ((W + 2 * MARGIN) / PTS));
    function rng(seed) { var s = seed >>> 0; return function () { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; }
    var NS = 'http://www.w3.org/2000/svg';
    var Ls = LAYERS.map(function (c, k) {
      var r = rng(c.seed);
      var pts = xs.map(function () { return { p1: r() * TAU, p2: r() * TAU, f1: 0.8 + r() * 0.4, f2: 0.8 + r() * 0.4 }; });
      var d = document.createElement('div');
      d.className = 'wv-l'; d.style.setProperty('--m', c.blur); d.style.opacity = c.opacity;
      var svg = document.createElementNS(NS, 'svg');
      svg.setAttribute('preserveAspectRatio', 'none');
      svg.innerHTML = '<defs><linearGradient id="wvg' + n + '-' + k + '" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="0">' +
        '<stop offset="0" stop-color="' + COLOR + '" stop-opacity="' + FILL + '"/><stop offset="1" stop-color="' + COLOR + '" stop-opacity="0"/></linearGradient></defs>' +
        '<path fill="url(#wvg' + n + '-' + k + ')"/>';
      d.appendChild(svg); root.appendChild(d);
      return { c: c, pts: pts, d: d, svg: svg, g: svg.querySelector('linearGradient'), p: svg.querySelector('path'), h: 0, mean: 0, amp: 0 };
    });
    function layout() {
      var base = (innerWidth <= 600 ? 250 : 200) * SC;
      Ls.forEach(function (L) {
        L.h = base + L.c.wave * SC; L.mean = L.c.wave * SC * 0.5;
        L.amp = (L.c.amp != null ? L.c.amp : L.c.wave * 0.45) * SC;
        L.d.style.height = L.h + 'px';
        L.svg.setAttribute('viewBox', '0 0 ' + W + ' ' + L.h);
        L.g.setAttribute('y2', L.h);
      });
    }
    function path(ys, h) {
      var s = 'M ' + xs[0].toFixed(1) + ' ' + ys[0].toFixed(1);
      for (var i = 0; i < xs.length - 1; i++) {
        var x0 = i ? xs[i - 1] : xs[i], y0 = i ? ys[i - 1] : ys[i], x1 = xs[i], y1 = ys[i], x2 = xs[i + 1], y2 = ys[i + 1];
        var x3 = i + 2 < xs.length ? xs[i + 2] : x2, y3 = i + 2 < ys.length ? ys[i + 2] : y2;
        s += ' C ' + (x1 + (x2 - x0) / 6).toFixed(1) + ' ' + (y1 + (y2 - y0) / 6).toFixed(1) + ' ' +
          (x2 - (x3 - x1) / 6).toFixed(1) + ' ' + (y2 - (y3 - y1) / 6).toFixed(1) + ' ' + x2.toFixed(1) + ' ' + y2.toFixed(1);
      }
      return s + ' L ' + xs[xs.length - 1].toFixed(1) + ' ' + h + ' L ' + xs[0].toFixed(1) + ' ' + h + ' Z';
    }
    function frame(t) {
      Ls.forEach(function (L) {
        var sp = L.c.speed;
        var ys = L.pts.map(function (q) {
          return L.mean + L.amp * (0.62 * Math.sin(t * sp * q.f1 + q.p1) + 0.38 * Math.sin(t * sp * 1.62 * q.f2 + q.p2));
        });
        L.p.setAttribute('d', path(ys, L.h));
      });
    }
    layout(); addEventListener('resize', layout);
    if (RM) { frame(0); return; }
    var on = false, raf = 0, vis = true;
    function loop(now) { frame(now / 1000); raf = requestAnimationFrame(loop); }
    function start() { if (!on && vis && !document.hidden) { on = true; raf = requestAnimationFrame(loop); } }
    function stop() { on = false; cancelAnimationFrame(raf); }
    frame(0);
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (es) { vis = es[0].isIntersecting; vis ? start() : stop(); }).observe(root);
    } else start();
    document.addEventListener('visibilitychange', function () { document.hidden ? stop() : start(); });
  });
})();
