/* Cookie consent banner (TASK-PRIVACY 3.4). The head script (build.py GTM) sets Consent Mode v2 to denied and defines
   window.sfTags, which loads GTM (and through it GA4 and the Meta, TikTok and Snapchat pixels) only after «قبول».
   The choice is kept 6 months in localStorage (sf_consent); [data-ck-open] reopens the banner. */
(function () {
  var K = 'sf_consent', MAX = 15811200000, b = document.getElementById('ck'), root = document.documentElement;
  if (!b) return;
  function read() {
    try { var c = JSON.parse(localStorage.getItem(K) || 'null'); if (c && (c.v === 'granted' || c.v === 'denied') && Date.now() - c.t < MAX) return c.v; } catch (e) {}
    return null;
  }
  /* on «رفض» after an earlier «قبول»: remove the measurement cookies the tags left on this site */
  function wipe() {
    var host = location.hostname, doms = ['', host, '.' + host, '.' + host.replace(/^www\./, '')];
    document.cookie.split(';').forEach(function (c) {
      var n = c.split('=')[0].trim();
      if (!/^(_ga|_gid|_gat|_gcl|_fbp|_fbc|_ttp|_tt_|_scid|_sctr|_sc_|ttcsid|tt_)/.test(n)) return;
      doms.forEach(function (d) { document.cookie = n + '=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/' + (d ? '; domain=' + d : ''); });
    });
  }
  function show(focus) {
    b.hidden = false; root.classList.add('ck-on');
    if (focus) { var y = b.querySelector('[data-ck]'); if (y) y.focus(); }
  }
  function hide() { b.hidden = true; root.classList.remove('ck-on'); }
  b.addEventListener('click', function (e) {
    var t = e.target.closest('[data-ck]'); if (!t) return;
    var v = t.getAttribute('data-ck'), was = read();
    try { localStorage.setItem(K, JSON.stringify({ v: v, t: Date.now() })); } catch (err) {}
    hide();
    if (v === 'granted') { if (window.sfTags) window.sfTags(); return; }
    if (window.gtag) window.gtag('consent', 'update', { ad_storage: 'denied', analytics_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied' });
    wipe();
    /* the tags are already running on this page: reload so nothing stays active */
    if (window.sfTagsOn || was === 'granted') location.reload();
  });
  document.addEventListener('click', function (e) {
    if (e.target.closest && e.target.closest('[data-ck-open]')) { e.preventDefault(); show(true); }
  });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !b.hidden && read()) hide(); });
  if (!read()) show(false);
})();
