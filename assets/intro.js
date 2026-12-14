/* home intro: picks the film for the screen shape, ties the words, the logo and the start button to video.currentTime,
   and closes on skip or start; it plays again on the next load (the language button sets a one-shot
   sessionStorage 'shifaIntroSkip' so the other-language home opens without replaying it). Still mode (reduced motion, Save-Data, autoplay
   refused, video error): the last frame with the closing line, the logo and the start button. */
(function () {
  var d = document.documentElement, iv = document.getElementById('intro');
  if (!iv || !d.classList.contains('iv-on')) { if (iv) iv.remove(); return; }
  var v = iv.querySelector('.iv-v'), lines = [].slice.call(iv.querySelectorAll('.iv-l')),
      tLogo = +iv.dataset.logo, tGo = +iv.dataset.start, raf = 0, done = false,
      prevFocus = document.activeElement;

  function langSkip() { try { sessionStorage.setItem('shifaIntroSkip', '1'); } catch (e) {} }
  function setLine(l, on) { if (l.classList.contains('on') !== on) l.classList.toggle('on', on); }

  function tick() {
    var t = v.currentTime;
    lines.forEach(function (l) { setLine(l, t >= +l.dataset.in && t < +l.dataset.out); });
    iv.classList.toggle('logo', t >= tLogo);
    iv.classList.toggle('go', t >= tGo);
    iv.classList.toggle('at-end', t >= tLogo);
    if (!done) raf = requestAnimationFrame(tick);
  }

  function still() {
    d.classList.add('iv-still');
    cancelAnimationFrame(raf); done = true;
    try { v.pause(); v.removeAttribute('src'); while (v.firstChild) v.firstChild.remove(); v.load(); } catch (e) {}
    lines.forEach(function (l) { setLine(l, l.classList.contains('iv-fin')); });
    iv.classList.add('logo', 'go', 'at-end');
  }

  function close() {
    if (iv.classList.contains('out')) return;
    done = true; cancelAnimationFrame(raf);
    try { v.pause(); } catch (e) {}
    iv.classList.add('out');
    setTimeout(function () {
      d.classList.remove('iv-on', 'iv-still'); iv.remove();
      var m = document.getElementById('main');
      if (m) m.focus({ preventScroll: true }); else if (prevFocus && prevFocus.focus) prevFocus.focus();
    }, 560);
  }

  [].forEach.call(iv.querySelectorAll('[data-iv-close]'), function (b) { b.addEventListener('click', close); });
  iv.querySelector('.iv-lang').addEventListener('click', langSkip);
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && document.getElementById('intro')) close(); });
  iv.querySelector('.iv-skip').focus({ preventScroll: true });

  if (d.classList.contains('iv-still')) { still(); return; }

  // only the film for this screen shape is ever requested
  var k = window.matchMedia && matchMedia('(orientation: portrait)').matches ? 'p' : 'l',
      tpl = iv.querySelector('template[data-iv-src="' + k + '"]').content;
  [].forEach.call(tpl.querySelectorAll('source'), function (s) { v.appendChild(s.cloneNode(true)); });
  v.poster = tpl.querySelector('img[data-first]').getAttribute('src');
  v.muted = true; v.defaultMuted = true; v.playsInline = true; v.loop = false; v.preload = 'auto';
  var srcs = v.querySelectorAll('source');
  srcs[srcs.length - 1].addEventListener('error', still);   // the last source failing means none can play
  v.addEventListener('error', still);
  v.addEventListener('ended', function () { done = true; cancelAnimationFrame(raf); tick(); });
  v.load();
  var p = v.play();
  if (p && p.catch) p.catch(function () { still(); });
  raf = requestAnimationFrame(tick);
})();
