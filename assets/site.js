(function(){
var dl=window.dataLayer=window.dataLayer||[];
var WA='966545580231';
var root=document.documentElement,RTL=root.dir==='rtl',EN=root.lang==='en';
var still=!!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches);
var raf=window.requestAnimationFrame?function(f){return requestAnimationFrame(f);}:function(f){return setTimeout(f,16);};
/* open WhatsApp through a real link click: in-app browsers (Snapchat, TikTok, Instagram) can block window.open silently */
function waGo(u){var a=document.createElement('a');a.href=u;a.target='_blank';a.rel='noopener';document.body.appendChild(a);a.click();a.remove();}

/* menu */
var hd=document.querySelector('.hd'),bg=document.querySelector('.burger');
if(hd&&bg){
  function set(o){hd.dataset.open=o?'true':'false';bg.setAttribute('aria-expanded',o?'true':'false');bg.setAttribute('aria-label',o?(EN?'Close menu':'إغلاق القائمة'):(EN?'Open menu':'فتح القائمة'));bg.firstElementChild.innerHTML=o?'&#xf4f6;':'&#xf925;';document.body.style.overflow=o&&innerWidth<900?'hidden':'';
    /* an open menu always gets the full header back */
    if(o)root.classList.remove('hd-hide','hd-compact');root.classList.toggle('menu-open',!!o);}
  set(false);
  bg.addEventListener('click',function(){set(hd.dataset.open!=='true');});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&hd.dataset.open==='true'){set(false);bg.focus();}});
  hd.querySelector('.menu').addEventListener('click',function(e){if(e.target.closest('a'))set(false);});
  hd.addEventListener('focusout',function(e){if(hd.dataset.open==='true'&&e.relatedTarget&&!hd.contains(e.relatedTarget))set(false);});
  /* the menu is display:none from 1080px; close it there so the scroll lock and aria-expanded never get stuck */
  var mqD=window.matchMedia&&matchMedia('(min-width:1080px)');
  if(mqD){var mqF=function(e){if(e.matches&&hd.dataset.open==='true')set(false);};if(mqD.addEventListener)mqD.addEventListener('change',mqF);else if(mqD.addListener)mqD.addListener(mqF);}
}

/* dark mode toggle (remembered on this device), with a short colour-only crossfade while switching */
var thx;
/* the label names the action ("Light mode" while dark is on), so no aria-pressed: "Light mode, pressed" would contradict it.
   The phone browser bar follows the theme too (theme-color). */
function th(){var d=root.dataset.theme==='dark';document.querySelectorAll('[data-theme-toggle]').forEach(function(b){b.removeAttribute('aria-pressed');b.setAttribute('aria-label',EN?(d?'Light mode':'Dark mode'):(d?'الوضع النهاري':'الوضع الليلي'));});
  var tc=document.querySelector('meta[name="theme-color"]');if(tc)tc.setAttribute('content',d?'#0D1318':'#F4FAFD');}
document.querySelectorAll('[data-theme-toggle]').forEach(function(b){b.addEventListener('click',function(){
  if(!still){root.classList.add('theme-x');clearTimeout(thx);thx=setTimeout(function(){root.classList.remove('theme-x');},320);}
  var d=root.dataset.theme!=='dark';if(d)root.dataset.theme='dark';else delete root.dataset.theme;try{localStorage.setItem('theme',d?'dark':'light');}catch(e){}th();});});th();

/* open now (Yanbu time, UTC+3): Sat–Thu 24h, Fri 16:00–24:00 */
var now=new Date(Date.now()+(new Date().getTimezoneOffset()+180)*60000);
var open=!(now.getDay()===5&&now.getHours()<16);
document.querySelectorAll('[data-live]').forEach(function(el){
  el.classList.toggle('off',!open);
  el.lastChild.textContent=open?'مفتوح الآن':'مغلق الآن · نفتح اليوم 4 م';
});

/* contact + social clicks (same event names as the rest of the site) */
document.addEventListener('click',function(e){
  var a=e.target.closest('a[data-ch]');if(!a)return;
  var c=a.dataset.ch;
  dl.push({event:(c==='whatsapp'||c==='phone')?'contact_click':'social_click',channel:c,link_url:a.href.split('?')[0],page_section:a.dataset.sec||'',package_name:a.dataset.pk||''});
});

/* package tabs: bring the current tab into view (physical delta, so it works in RTL and LTR) */
(function(){var l=document.querySelector('.pktabs a.on');if(!l)return;var w=l.parentNode,a=l.getBoundingClientRect(),b=w.getBoundingClientRect();w.scrollLeft+=(a.left+a.width/2)-(b.left+b.width/2);})();

/* RTL-safe horizontal position (browsers report negative scrollLeft in RTL) */
function pos(el){return Math.abs(el.scrollLeft);}
function goX(el,x,smooth){el.scrollTo({left:RTL?-x:x,behavior:(smooth===false||still)?'auto':'smooth'});}

/* horizontal scrollers (rails + package tabs): edge fades on the side that still has more,
   mouse drag with momentum, Home/End on a focused rail. Updates are rAF-throttled. */
function scroller(tr,snap,extra){
  var t=false;
  function upd(){t=false;var x=pos(tr),max=tr.scrollWidth-tr.clientWidth;
    /* physical classes: in RTL the start edge is on the right */
    tr.classList.toggle(RTL?'ss-fr':'ss-fl',x>4);
    tr.classList.toggle(RTL?'ss-fl':'ss-fr',max>4&&x<max-4);
    if(extra)extra(x,max);}
  function q(){if(!t){t=true;raf(upd);}}
  tr.addEventListener('scroll',q,{passive:true});
  if('ResizeObserver' in window)new ResizeObserver(q).observe(tr);else window.addEventListener('resize',q,{passive:true});
  upd();

  /* drag with the mouse (touch already scrolls natively) */
  var dn=null,moved=false;
  tr.addEventListener('pointerdown',function(e){
    moved=false;
    if(e.pointerType!=='mouse'||e.button!==0||e.target.closest('button,input,select,textarea'))return;
    dn={x:e.clientX,sl:tr.scrollLeft,lx:e.clientX,lt:performance.now(),vx:0};});
  tr.addEventListener('pointermove',function(e){
    if(!dn)return;var dx=e.clientX-dn.x;
    if(!moved){if(Math.abs(dx)<6)return;moved=true;tr.classList.add('ss-drag');try{tr.setPointerCapture(e.pointerId);}catch(_){}}
    var n=performance.now(),dt=n-dn.lt;if(dt>0)dn.vx=.8*((e.clientX-dn.lx)/dt)+.2*dn.vx;dn.lx=e.clientX;dn.lt=n;
    tr.scrollLeft=dn.sl-dx;});
  function end(){
    if(!dn)return;var v=dn.vx;dn=null;if(!moved)return;
    var fling=still?0:-v*260,beh=still?'auto':'smooth';
    if(!snap){tr.classList.remove('ss-drag');if(fling)tr.scrollBy({left:fling,behavior:beh});return;}
    /* momentum: settle on the card whose start edge is nearest to where the flick would land */
    var r=tr.getBoundingClientRect(),best=null,bd=1e9;
    [].forEach.call(tr.children,function(c){var cr=c.getBoundingClientRect(),d=RTL?cr.right-r.right:cr.left-r.left,k=Math.abs(d-fling);if(k<bd){bd=k;best=c;}});
    tr.classList.remove('ss-drag');
    if(best){var cr=best.getBoundingClientRect();tr.scrollBy({left:RTL?cr.right-r.right:cr.left-r.left,behavior:beh});}
  }
  tr.addEventListener('pointerup',end);tr.addEventListener('pointercancel',end);tr.addEventListener('lostpointercapture',end);
  /* a drag must not open the card it started on */
  tr.addEventListener('click',function(e){if(moved){e.preventDefault();e.stopPropagation();moved=false;}},true);
  tr.addEventListener('dragstart',function(e){e.preventDefault();});

  /* Home / End when the rail itself has focus (arrow keys already scroll natively) */
  if(snap)tr.addEventListener('keydown',function(e){
    if(e.target!==tr||(e.key!=='Home'&&e.key!=='End'))return;e.preventDefault();
    goX(tr,e.key==='Home'?0:tr.scrollWidth-tr.clientWidth);});
}

/* carousel rows */
document.querySelectorAll('[data-rail]').forEach(function(r){
  var tr=r.querySelector('.rail-tr'),pv=r.querySelector('.prev'),nx=r.querySelector('.next'),nav=r.querySelector('.rail-nav');
  if(!tr)return;
  if(pv&&nx)[pv,nx].forEach(function(b){b.addEventListener('click',function(){goX(tr,Math.max(0,pos(tr)+(+b.dataset.dir)*tr.clientWidth*.85));});});
  var mx=0;
  scroller(tr,true,function(x,max){mx=max;if(pv)pv.disabled=x<4;if(nx)nx.disabled=x>=max-4;if(nav)nav.hidden=max<=4;});
  /* autoplay: one card every 3.5s, back to the start at the end; paused while hovered, focused, touched, off screen or reduced motion */
  if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  var held=0,seen=false,until=0;
  r.addEventListener('pointerenter',function(e){if(e.pointerType==='mouse')held|=1;});
  r.addEventListener('pointerleave',function(){held&=~1;});
  r.addEventListener('focusin',function(){held|=2;});r.addEventListener('focusout',function(){held&=~2;});
  ['touchstart','wheel','pointerdown'].forEach(function(t){r.addEventListener(t,function(){until=Date.now()+8000;},{passive:true});});
  if('IntersectionObserver' in window)new IntersectionObserver(function(es){seen=es[0].isIntersecting;},{threshold:.3}).observe(r);else seen=true;
  setInterval(function(){
    if(held||!seen||document.hidden||Date.now()<until||mx<=4)return;
    var c=tr.firstElementChild;if(!c)return;
    var step=c.getBoundingClientRect().width+(parseFloat(getComputedStyle(tr).columnGap)||16);
    var x=pos(tr);goX(tr,x>=mx-4?0:Math.min(mx,x+step));
  },3500);
});
document.querySelectorAll('.pktabs .in').forEach(function(tr){scroller(tr,false);});

/* hero slider: the active dot's fill (CSS animation "whp", 6.5s) is the autoplay clock, so the dot and the slide change always match.
   Hover (mouse), keyboard focus, a finger on the slide, the pause button, scrolling off screen or a hidden tab all pause it (.held). */
var sd=document.querySelector('[data-slider]');
if(sd){
  var sls=[].slice.call(sd.querySelectorAll('.sl')),dts=[].slice.call(sd.querySelectorAll('.dots button')),sn=sls.length,cur=0,pz=sd.querySelector('.sl-pause'),
      auto=!still&&sn>1&&('onanimationend' in window),
      hov=false,foc=false,tch=false,paused=false,seen=true,x0=0,y0=0;
  function sync(){sd.classList.toggle('held',hov||foc||tch||paused||!seen||document.hidden);}
  function show(i){cur=(i+sn)%sn;sls.forEach(function(s,k){var on=k===cur;s.classList.toggle('on',on);if(on)s.removeAttribute('aria-hidden');else s.setAttribute('aria-hidden','true');
    s.querySelectorAll('a').forEach(function(a){a.tabIndex=on?0:-1;});});
    dts.forEach(function(d,k){if(k===cur)d.setAttribute('aria-current','true');else d.removeAttribute('aria-current');});}
  show(0);
  dts.forEach(function(d,k){d.addEventListener('click',function(){show(k);});});
  var dw=sd.querySelector('.dots');
  if(dw)dw.addEventListener('keydown',function(e){var s=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(!s)return;if(RTL)s=-s;e.preventDefault();show(cur+s);dts[cur].focus();});
  sd.addEventListener('pointerenter',function(e){if(e.pointerType==='mouse'){hov=true;sync();}});
  sd.addEventListener('pointerleave',function(e){if(e.pointerType==='mouse'){hov=false;sync();}});
  sd.addEventListener('focusin',function(e){var v=true;try{v=e.target.matches(':focus-visible');}catch(x){}foc=v;sync();});
  sd.addEventListener('focusout',function(e){if(!e.relatedTarget||!sd.contains(e.relatedTarget)){foc=false;sync();}});
  /* swipe: finger toward the reading end goes to the next slide (left in English, right in Arabic) */
  sd.addEventListener('touchstart',function(e){var t=e.changedTouches[0];x0=t.clientX;y0=t.clientY;tch=true;sync();},{passive:true});
  sd.addEventListener('touchend',function(e){var t=e.changedTouches[0],dx=t.clientX-x0,dy=t.clientY-y0;tch=false;
    if(sn>1&&Math.abs(dx)>48&&Math.abs(dx)>Math.abs(dy)*1.5)show(cur+((dx<0)!==RTL?1:-1));sync();},{passive:true});
  sd.addEventListener('touchcancel',function(){tch=false;sync();},{passive:true});
  /* hold autoplay once the hero is mostly scrolled away, so a new slide never fades in under copy that is leaving */
  if('IntersectionObserver' in window){new IntersectionObserver(function(es){seen=es[0].intersectionRatio>=.4;sync();},{threshold:[0,.4]}).observe(sd);}
  document.addEventListener('visibilitychange',sync);
  if(pz){if(!auto)pz.hidden=true;pz.addEventListener('click',function(){paused=!paused;pz.setAttribute('aria-pressed',paused?'true':'false');
    pz.setAttribute('aria-label',paused?(EN?'Play slideshow':'تشغيل العرض التلقائي'):(EN?'Pause slideshow':'إيقاف العرض التلقائي'));sync();});}
  if(auto){sd.classList.add('auto');sync();
    sd.addEventListener('animationend',function(e){if(e.animationName==='whp'&&e.target===dts[cur])show(cur+1);});}
}

/* motion: scroll reveal with batch stagger, plus counting stats.
   - Items that enter together cascade (70ms apart, max 5 steps); an item scrolled in on its own has no delay.
   - Items already above the viewport (reload / back mid-page) are revealed on the first callback.
   - The delay lives in --rv-d (reveal transition only) and data-rv is removed after the reveal,
     so cards get their own hover transitions back with no lag.
   - Safety net at 3s: reveal everything in or above the viewport, or everything if the observer never fired. */
if(!still&&'IntersectionObserver' in window){
  root.classList.add('js-rv');
  var RV_STEP=70,RV_MAX=5,RV_DUR=650,rvFired=false;
  var tg=document.querySelectorAll('.sec .st,.sec .about>*,.ab-cards>.card,.rail,.ins>.card,.cnt-l>.card,.map,.ws,.trust>*,.grid>.card,.dg>.card,.drg>.card,.ig>.card,.pg>.pc,.ptg>li,.faq details,.book');
  tg.forEach(function(el){if(!el.hasAttribute('data-rv'))el.setAttribute('data-rv','');});
  var rvShow=function(el,k,ms){
    if(el.classList.contains('in'))return;
    var d=ms==null?k*RV_STEP:ms;
    el.style.setProperty('--rv-d',d+'ms');el.classList.add('in');
    setTimeout(function(){el.removeAttribute('data-rv');el.style.removeProperty('--rv-d');},RV_DUR+d+450);
  };
  /* card grids that enter together open as a diagonal wave from the reading-start corner: delay = (row + column) x 55ms, max 330ms.
     Rows and columns come from the observer's own boundingClientRect, so nothing forces a layout. */
  var GRID='.dg,.drg,.grid,.pg,.ptg,.ig';
  var io=new IntersectionObserver(function(es){rvFired=true;var k=0,gr=[];
    es.forEach(function(e){if(!e.isIntersecting&&e.boundingClientRect.bottom>0)return;io.unobserve(e.target);
      var p=e.target.parentNode;
      if(e.isIntersecting&&p&&p.matches&&p.matches(GRID))gr.push(e);else rvShow(e.target,e.isIntersecting?Math.min(k++,RV_MAX):0);});
    while(gr.length){
      var p=gr[0].target.parentNode,g=gr.filter(function(e){return e.target.parentNode===p;}),rows=[],cols=[];
      gr=gr.filter(function(e){return e.target.parentNode!==p;});
      if(g.length<2){rvShow(g[0].target,0);continue;}
      g.forEach(function(e){var b=e.boundingClientRect;e._r=Math.round(b.top/8);e._c=Math.round((RTL?-b.right:b.left)/8);
        if(rows.indexOf(e._r)<0)rows.push(e._r);if(cols.indexOf(e._c)<0)cols.push(e._c);});
      var num=function(a,b){return a-b;};rows.sort(num);cols.sort(num);
      g.forEach(function(e){rvShow(e.target,0,Math.min(6,rows.indexOf(e._r)+cols.indexOf(e._c))*55);});
    }
  },{rootMargin:'0px 0px -8% 0px',threshold:.08});
  document.querySelectorAll('[data-rv]').forEach(function(el){io.observe(el);});
  setTimeout(function(){document.querySelectorAll('[data-rv]:not(.in)').forEach(function(el){
    if(!rvFired||el.getBoundingClientRect().top<innerHeight){io.unobserve(el);rvShow(el,0);}});},3000);
  /* counters: width reserved up front so the label never shifts; start just after the fade-in begins */
  var co=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;co.unobserve(e.target);
    var el=e.target,fin=el.getAttribute('data-to'),to=+fin,t0=null,D=1200;
    function f(t){t0=t0||t;var k=Math.min(1,(t-t0)/D);el.textContent=k<1?Math.round(to*(1-Math.pow(1-k,3))):fin;if(k<1)requestAnimationFrame(f);}
    setTimeout(function(){el.textContent='0';requestAnimationFrame(f);},180);});},{threshold:.6});
  document.querySelectorAll('.ws bdi.n').forEach(function(el){var v=el.textContent.trim();if(/^\d+$/.test(v)){
    var w=el.closest('.ws');if(w&&!w.hasAttribute('aria-label'))w.setAttribute('aria-label',w.textContent.replace(/\s+/g,' ').trim());
    el.setAttribute('data-to',v);el.style.display='inline-block';el.style.minWidth=v.length+'ch';co.observe(el);}});
}

/* ONE shared scroll loop for the whole site.
   A single passive listener schedules at most one rAF per frame. Subscribers get (y, dy, maxScroll, viewportH)
   and only WRITE (classes, transform, opacity). Page height is re-measured only after resize / content resize.
   Other scripts: window.SHIFA.onScroll(function(y,dy,max,vh){...}); window.SHIFA.still = reduced motion. */
var SH=window.SHIFA=window.SHIFA||{},sSubs=[],sLastY=window.scrollY||0,sMax=0,sVh=innerHeight,sTick=false,sDirty=true;
function sFrame(){sTick=false;if(sDirty){sDirty=false;sVh=innerHeight;sMax=Math.max(0,root.scrollHeight-sVh);}
  var y=window.scrollY||0,dy=y-sLastY;sLastY=y;for(var i=0;i<sSubs.length;i++){try{sSubs[i](y,dy,sMax,sVh);}catch(err){if(window.console)console.error(err);}}}
function sReq(){if(!sTick){sTick=true;raf(sFrame);}}
function sRemeasure(){sDirty=true;sReq();}
SH.still=still;SH.request=sReq;SH.onScroll=function(fn){if(typeof fn==='function'){sSubs.push(fn);sRemeasure();}};
window.addEventListener('scroll',sReq,{passive:true});
window.addEventListener('resize',sRemeasure,{passive:true});
window.addEventListener('load',sRemeasure);
if('ResizeObserver' in window)new ResizeObserver(sRemeasure).observe(document.body);

/* header shadow + back-to-top ring */
var tt=document.querySelector('.totop'),pg=tt&&tt.querySelector('.pg'),L=2*Math.PI*21,hdSc=null,ttOn=null;
if(pg)pg.style.strokeDasharray=L;
SH.onScroll(function(y,dy,m){var a=y>40;if(hd&&a!==hdSc){hdSc=a;hd.classList.toggle('sc',a);}
  if(tt){var b=y>300;if(b!==ttOn){ttOn=b;tt.classList.toggle('on',b);}if(pg&&b)pg.style.strokeDashoffset=(L*(1-(m>0?Math.min(1,y/m):0))).toFixed(2);}});
if(tt)tt.addEventListener('click',function(){window.scrollTo({top:0,behavior:still?'auto':'smooth'});
  /* the button hides at the top; move keyboard focus to the start of the content instead of leaving it on a hidden control */
  var mn=document.getElementById('main');if(mn&&mn.focus)mn.focus({preventScroll:true});});

/* smart header: past the hero, phones/tablets (<900) tuck the whole header away on scroll down and bring it back on scroll up;
   desktop (>=900) only tucks the top bar away, nav + book button stay. The header never moves at the top, inside the hero,
   at the page bottom (phones), while the menu is open, with keyboard focus in it, or during an in-page anchor jump.
   Off under reduced motion. Header height goes to --hdh (scroll-padding, sticky bars, progress line). */
if(hd){
  var tb=hd.querySelector('.tb'),H=hd.offsetHeight,mqW=window.matchMedia?matchMedia('(min-width:900px)'):{matches:true},
      main=document.querySelector('main'),hero=main&&main.firstElementChild,hasIO='IntersectionObserver' in window,
      past=!hero,acc=0,lock=0,pinEnd=0;
  var measure=function(){if(hd.dataset.open==='true')return;H=hd.offsetHeight;root.style.setProperty('--hdh',H+'px');root.style.setProperty('--hd-tb',(tb?tb.offsetHeight:0)+'px');};
  measure();
  if('ResizeObserver' in window)new ResizeObserver(measure).observe(hd);else window.addEventListener('resize',measure);
  if(hero&&hasIO)new IntersectionObserver(function(es){past=!es[0].isIntersecting;sReq();},{rootMargin:'-120px 0px 0px 0px'}).observe(hero);
  var hState=function(s){var c=s===1,h=s===2,cl=root.classList;if(cl.contains('hd-compact')!==c)cl.toggle('hd-compact',c);if(cl.contains('hd-hide')!==h)cl.toggle('hd-hide',h);};
  var busy=function(){
    if(hd.dataset.open==='true'||Date.now()<lock)return true;
    try{return !!hd.querySelector(':focus-visible');}catch(e){return hd.contains(document.activeElement);}
  };
  if(!still)SH.onScroll(function(y,dy,m){
    var nw=Date.now();if(nw<lock&&nw<pinEnd)lock=Math.max(lock,Math.min(pinEnd,nw+300));
    if(hero&&!hasIO)past=hero.getBoundingClientRect().bottom<H;
    if(y<=H||!past||busy()){acc=0;hState(0);return;}
    if(mqW.matches){acc=0;hState(1);return;}
    if(y>=m-4){acc=0;hState(0);return;}
    if(dy&&(dy>0)!==(acc>0))acc=0;acc+=dy;if(acc>24)hState(2);else if(acc<-10)hState(0);
  });
  /* keyboard focus inside the header always brings it back */
  hd.addEventListener('focusin',function(){acc=0;hState(0);});
  /* in-page anchors (#book, #main): keep the full header while the page scrolls there, so scroll-padding lands the target just under it */
  var pin=function(){lock=Date.now()+1200;pinEnd=Date.now()+3000;hState(0);};
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a[href*="#"]');
    if(a&&a.hash&&a.hash.length>1&&a.pathname===location.pathname)pin();
  },true);
  window.addEventListener('hashchange',pin);

  /* reading progress on the tri-colour edge (created by JS only, so nothing is left behind if JS fails) */
  var bar=document.createElement('div'),sfill;
  bar.className='sprog';bar.setAttribute('aria-hidden','true');bar.innerHTML='<i></i>';
  hd.parentNode.insertBefore(bar,hd.nextSibling);sfill=bar.firstChild;
  var rd=null,lg=null;
  SH.onScroll(function(y,dy,m,vh){
    sfill.style.transform='scaleX('+(m>0?Math.min(1,Math.max(0,y/m)):0).toFixed(4)+')';
    var a=y>8,b=m>vh*.8;if(a!==rd){rd=a;root.classList.toggle('ss-read',a);}if(b!==lg){lg=b;root.classList.toggle('ss-long',b);}
  });
}else{
  /* v2 menu (header.nv): the old header code above never runs, so measure the menu for --hdh (sticky bars, scroll-padding)
     and add html.sc-dn while reading downwards, so the phone chat button steps aside (chat.css); it comes back on scroll up,
     near the top and near the page bottom. Off under reduced motion. */
  var nv=document.querySelector('header.nv');
  if(nv){
    var nvM=function(){var cs=getComputedStyle(nv);if(cs.position==='sticky'||cs.position==='fixed')root.style.setProperty('--hdh',Math.round(nv.offsetHeight+(parseFloat(cs.top)||0))+'px');};
    nvM();window.addEventListener('resize',nvM,{passive:true});
    if(!still){var nAcc=0,nDn=false,nSet=function(v){if(v!==nDn){nDn=v;root.classList.toggle('sc-dn',v);}};
      SH.onScroll(function(y,dy,m){
        if(y<300||y>=m-120){nAcc=0;nSet(false);return;}
        if(dy&&(dy>0)!==(nAcc>0))nAcc=0;nAcc+=dy;if(nAcc>24)nSet(true);else if(nAcc<-10)nSet(false);});}
  }
}

/* floating WhatsApp menu */
var fp=document.getElementById('fab-panel'),fbs=[].slice.call(document.querySelectorAll('[data-fab]'));
if(fp){
  var opener=null;
  function fab(o,src){fp.hidden=!o;fbs.forEach(function(b){b.setAttribute('aria-expanded',o?'true':'false');});
    if(o){opener=src||null;var a=fp.querySelector('a');if(a)a.focus();}else if(opener){opener.focus();opener=null;}}
  fbs.forEach(function(b){b.addEventListener('click',function(){fab(fp.hidden,b);});});
  fp.querySelector('[data-fab-close]').addEventListener('click',function(){fab(false);});
  fp.addEventListener('click',function(e){if(e.target.closest('a'))setTimeout(function(){fab(false);},50);});
  document.addEventListener('click',function(e){if(!fp.hidden&&!e.target.closest('.fab,[data-fab]'))fab(false);});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!fp.hidden)fab(false);});
  /* non-modal panel: close it when keyboard focus moves elsewhere (without pulling focus back) */
  fp.addEventListener('focusout',function(e){var t=e.relatedTarget;if(!fp.hidden&&t&&!fp.contains(t)&&!(t.closest&&t.closest('[data-fab]'))){opener=null;fab(false);}});
}

/* feedback form -> WhatsApp message */
document.querySelectorAll('form.wf').forEach(function(w){
  w.addEventListener('submit',function(e){
    e.preventDefault();
    var err=w.querySelector('.err'),msg=w.elements.msg,ok=msg.value.trim()!=='';
    msg.setAttribute('aria-invalid',ok?'false':'true');
    if(!ok){err.classList.add('on');msg.focus();return;}
    err.classList.remove('on');
    var L=[w.dataset.waIntro];
    [].forEach.call(w.querySelectorAll('[data-l]'),function(el){
      if((el.type==='radio'&&!el.checked)||!el.value.trim())return;
      L.push(el.dataset.l+': '+el.value.trim());});
    dl.push({event:'contact_click',channel:'whatsapp',form:'feedback',page_section:'feedback_form'});
    waGo('https://wa.me/'+WA+'?text='+encodeURIComponent(L.join('\n')));
  });
});

/* booking form -> WhatsApp message (nothing is stored on the site) */
var f=document.querySelector('form.bf');
if(f){
  var dep=f.elements.dept,doc=f.elements.doctor,docs=JSON.parse(f.dataset.docs||'{}');
  function fill(){
    var list=docs[dep.value]||[],keep=doc.value;
    doc.innerHTML='<option value="">أي طبيب متاح</option>'+list.map(function(n){return '<option>'+n+'</option>';}).join('');
    doc.value=list.indexOf(keep)>-1?keep:'';
    doc.closest('.fld').hidden=!list.length;
  }
  dep.addEventListener('change',fill);fill();
  var d=f.elements.day;if(d){var p2=function(x){return(x<10?'0':'')+x;};d.min=now.getFullYear()+'-'+p2(now.getMonth()+1)+'-'+p2(now.getDate());}
  f.addEventListener('submit',function(e){
    e.preventDefault();
    var err=f.querySelector('.err:not([data-agree-err])'),bad=[];
    [f.elements.name,f.elements.tel,dep].forEach(function(el){var ok=el===f.elements.tel?el.value.replace(/\D/g,'').length>=9:el.value.trim()!=='';el.setAttribute('aria-invalid',ok?'false':'true');if(!ok)bad.push(el);});
    if(bad.length){err.classList.add('on');bad[0].focus();return;}
    err.classList.remove('on');
    /* consent box (privacy policy): no WhatsApp message without it */
    var ag=f.querySelector('[data-agree]'),ae=f.querySelector('[data-agree-err]');
    if(ag&&!ag.checked){ag.setAttribute('aria-invalid','true');if(ae)ae.classList.add('on');ag.focus();return;}
    if(ag){ag.setAttribute('aria-invalid','false');if(ae)ae.classList.remove('on');}
    var per=f.querySelector('input[name="period"]:checked');
    var L=['السلام عليكم، أرغب في حجز موعد في مجمع الشفاء:',
      'الاسم: '+f.elements.name.value.trim(),
      'رقم الجوال: '+f.elements.tel.value.trim(),
      'القسم: '+dep.value];
    if(doc.value)L.push('الطبيب: '+doc.value);
    if(d&&d.value)L.push('اليوم المناسب: '+d.value);
    if(per)L.push('الفترة: '+per.value);
    var pay=f.querySelector('input[name="pay"]:checked');if(pay)L.push('طريقة الدفع: '+pay.value);
    var n=f.elements.notes.value.trim();if(n)L.push('ملاحظات: '+n);
    dl.push({event:'contact_click',channel:'whatsapp',form:'booking',department:dep.value,page_section:'booking_form'});
    waGo('https://wa.me/'+WA+'?text='+encodeURIComponent(L.join('\n')));
  });
}

/* forms: clear a field's error state as soon as the user fixes it */
document.querySelectorAll('form.bf,form.wf').forEach(function(fm){
  function fix(e){
    var el=e.target;
    if(el&&el.hasAttribute&&el.hasAttribute('data-agree')){if(el.checked){el.setAttribute('aria-invalid','false');var ae=fm.querySelector('[data-agree-err]');if(ae)ae.classList.remove('on');}return;}
    if(!el||!el.getAttribute||el.getAttribute('aria-invalid')!=='true')return;
    if(String(el.value||'').trim()==='')return;
    el.setAttribute('aria-invalid','false');
    if(!fm.querySelector('[aria-invalid="true"]')){var er=fm.querySelector('.err:not([data-agree-err])');if(er)er.classList.remove('on');}
  }
  fm.addEventListener('input',fix);
  fm.addEventListener('change',fix);
});
})();
/* insurer marquee pause button */
(function(){document.querySelectorAll('.insm-p').forEach(function(b){b.addEventListener('click',function(){var m=b.closest('.insm'),p=m.classList.toggle('paused');b.setAttribute('aria-pressed',p?'true':'false');});});})();
/* Smooth inertial scrolling for mouse wheels (desktop only). Touch, keyboard, scrollbar and trackpad pinch stay native.
   Off with reduced motion, inside scrollable boxes (chat, menus, rails), and while the menu or a dialog is open. */
(function(){
var mq=window.matchMedia;if(!mq||mq('(prefers-reduced-motion: reduce)').matches||!mq('(hover: hover) and (pointer: fine)').matches)return;
var root=document.documentElement,cur=window.scrollY,target=cur,run=false,ease=0.11,last=0;
function max(){return root.scrollHeight-innerHeight}
function canScroll(el,dy){
  for(;el&&el!==document.body&&el!==root;el=el.parentElement){
    var cs=getComputedStyle(el),oy=cs.overflowY;
    if((oy==='auto'||oy==='scroll')&&el.scrollHeight>el.clientHeight+1){
      if(dy<0?el.scrollTop>0:el.scrollTop+el.clientHeight<el.scrollHeight-1)return true;}
  }return false;}
function frame(){
  var d=target-cur;
  if(Math.abs(d)<0.5){cur=target;run=false;window.scrollTo({top:cur,behavior:'instant'});return;}
  cur+=d*ease;window.scrollTo({top:cur,behavior:'instant'});requestAnimationFrame(frame);}
function stop(){run=false;cur=target=window.scrollY;}
window.addEventListener('wheel',function(e){
  if(e.ctrlKey||e.defaultPrevented||Math.abs(e.deltaX)>Math.abs(e.deltaY))return;
  if(root.classList.contains('menu-open')||document.querySelector('dialog[open],.cb:not([hidden])'))return;
  var t=e.target instanceof Element?e.target:document.body;if(t.closest('textarea,select,[data-native-scroll]'))return;
  var dy=e.deltaY*(e.deltaMode===1?16:e.deltaMode===2?innerHeight:1);
  if(canScroll(t,dy))return;
  // trackpads send many small, already-smoothed deltas: leave them native
  var now=performance.now();if(e.deltaMode===0&&Math.abs(dy)<8&&now-last<40){last=now;return;}last=now;
  e.preventDefault();
  if(!run){cur=target=window.scrollY;}
  target=Math.max(0,Math.min(max(),target+dy*1.05));
  if(!run){run=true;requestAnimationFrame(frame);}
},{passive:false});
// any other scroll source (keys, anchors, scrollbar drag, scripts) takes over
['keydown','mousedown','touchstart'].forEach(function(ev){window.addEventListener(ev,function(){if(run)stop();},{passive:true});});
document.addEventListener('click',function(e){if(e.target.closest&&e.target.closest('a[href^="#"],[data-go-tool]'))stop();},true);
window.addEventListener('resize',function(){target=Math.min(target,max());},{passive:true});
})();
/* nav "More": close on outside click, Escape, or when a link is chosen */
(function(){var d=document.querySelector('.nav-more');if(!d)return;
document.addEventListener('click',function(e){if(d.open&&!d.contains(e.target))d.open=false;});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&d.open){d.open=false;d.querySelector('summary').focus();}});})();
/* floating 3D objects: gentle parallax while scrolling (skipped when reduced motion is on) */
(function(){var els=[].slice.call(document.querySelectorAll('.fx'));if(!els.length||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
var tick=false;function run(){tick=false;var h=innerHeight;els.forEach(function(e,i){var r=e.parentNode.getBoundingClientRect();if(r.bottom<-50||r.top>h+50)return;
var k=(i%2?-.07:.09);e.style.transform='translate3d(0,'+((r.top+r.height/2-h/2)*k).toFixed(1)+'px,0)';});}
addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(run);}},{passive:true});run();})();

/* doctors directory: search by name/specialty/condition, department chips, doctor gender */
(function(){
  var f=document.querySelector('[data-dfl]');if(!f)return;
  var en=f.hasAttribute('data-en'),sec=f.parentNode,cards=[].slice.call(sec.querySelectorAll('.drg > .drc')),
      none=sec.querySelector('.dnone'),ct=f.querySelector('.dct'),inp=f.querySelector('input'),st={d:'',g:'',q:''};
  function norm(s){return (s||'').toLowerCase().replace(/[\u064B-\u0652\u0640]/g,'').replace(/[أإآ]/g,'ا').replace(/ة/g,'ه').replace(/ى/g,'ي').replace(/^د\.?\s*|\sد\.?\s/g,' ').trim()}
  cards.forEach(function(c){c._q=norm(c.getAttribute('data-q'))});
  function run(){
    var words=norm(st.q).split(/\s+/).filter(Boolean),n=0;
    cards.forEach(function(c){
      var ok=(!st.d||c.getAttribute('data-dept')===st.d)&&(!st.g||c.getAttribute('data-g')===st.g)&&words.every(function(w){return c._q.indexOf(w)>-1});
      c.hidden=!ok;if(ok)n++;
    });
    if(none)none.hidden=n>0;
    if(ct)ct.innerHTML='<bdi class="n">'+n+'</bdi> '+(en?(n===1?'doctor':'doctors'):(n===cards.length?'طبيبًا وطبيبة':(n===1?'طبيب مطابق':'أطباء مطابقون')));
  }
  f.querySelectorAll('.dch').forEach(function(g){
    g.addEventListener('click',function(e){
      var b=e.target.closest('button');if(!b)return;
      g.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});
      if(b.hasAttribute('data-d'))st.d=b.getAttribute('data-d');else st.g=b.getAttribute('data-g');
      run();
    });
  });
  if(inp)inp.addEventListener('input',function(){st.q=inp.value;run()});
})();

/* doctor card details toggle (mobile) */
document.addEventListener('click',function(e){
  var b=e.target.closest&&e.target.closest('.drc .dtg');if(!b)return;
  var c=b.closest('.drc'),o=c.classList.toggle('open');b.setAttribute('aria-expanded',o?'true':'false');
});

/* map placeholder: load the Google Maps embed only when the visitor taps it (no Maps scripts on page load) */
document.addEventListener('click',function(e){
  var a=e.target.closest&&e.target.closest('a[data-map]');if(!a||e.ctrlKey||e.metaKey||e.shiftKey)return;
  e.preventDefault();
  var f=document.createElement('iframe');f.src=a.getAttribute('data-map');f.title=a.getAttribute('data-title')||'';
  f.setAttribute('referrerpolicy','no-referrer-when-downgrade');f.setAttribute('allowfullscreen','');
  if(a.closest('.co-m'))f.style.cssText='position:absolute;inset:0;width:100%;height:100%;border:0';
  a.replaceWith(f);
});
/* service chips filter: typing opens the folded list and hides chips that do not match */
document.querySelectorAll('.svcw').forEach(function(w){
  var i=w.querySelector('.svcf input');if(!i)return;
  var n=w.querySelector('.svcn'),lis=w.querySelectorAll('.svc3 li');
  var norm=function(t){return t.toLowerCase().replace(/[ً-ٟـ]/g,'').replace(/[أإآ]/g,'ا').replace(/ة/g,'ه').replace(/ى/g,'ي')};
  i.addEventListener('input',function(){
    var q=norm(i.value.trim()),hit=0;
    lis.forEach(function(li){var ok=!q||norm(li.textContent).indexOf(q)>-1;li.hidden=!ok;if(ok)hit++});
    n.hidden=!(q&&!hit);
  });
});
