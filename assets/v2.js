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
  addEventListener('scroll', req, { passive: true }); addEventListener('resize', function () { cur = -1; req(); });
  frame();

  /* doctors rail: drag with the mouse */
  [].forEach.call(document.querySelectorAll('[data-drag]'), function (el) {
    var down = false, x0 = 0, s0 = 0, moved = false;
    el.addEventListener('pointerdown', function (e) { if (e.pointerType !== 'mouse') return; down = true; moved = false; x0 = e.clientX; s0 = el.scrollLeft; });
    addEventListener('pointermove', function (e) { if (!down) return; var dx = e.clientX - x0; if (Math.abs(dx) > 4) { moved = true; el.classList.add('dg'); } el.scrollLeft = s0 - dx; });
    addEventListener('pointerup', function () { down = false; el.classList.remove('dg'); });
    el.addEventListener('click', function (e) { if (moved) { e.preventDefault(); moved = false; } }, true);
  });

  /* reveal on scroll */
  if (!RM && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { rootMargin: '0px 0px -10% 0px' });
    [].forEach.call(document.querySelectorAll('.sk .tt,.sk .sub,.hz .tt,.drs .tt,.fq .tt,.ct .tt,.ct .sub,.sv,.dr,.fq-l details,.ct-b,.sp-h'), function (el) { el.classList.add('rvl'); io.observe(el); });
  }
})();
