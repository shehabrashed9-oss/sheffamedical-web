/* Scroll motion pass: depth and momentum you can feel while scrolling. Calm, medical, never in the way.
   Rides on window.SHIFA (site.js): ONE shared rAF scroll bus, no extra scroll listeners here.
   Everything is an enhancement: content is fully visible without this file, and nothing runs under
   prefers-reduced-motion (SHIFA.still). Only transform / translate / scale / opacity / clip-path change per frame.
   1. scroll velocity signal (SHIFA.vel, SHIFA.onVel)
   2. hero + page-head depth (CSS scroll timeline where supported, otherwise a --hp variable written here)
   3. insurer logo rows follow the scroll: faster going down, they slow and turn back going up
   4. rails lean very slightly with scroll speed
   5. tinted sections open from a rounded card to full width as they pass
   6. footer lifts into place, its brand line draws from the middle
   7. magnetic primary buttons (desktop mouse only)
   8. back-to-top ring turns green at the very bottom */
(function(){
var SH=window.SHIFA,root=document.documentElement;
if(!SH||!SH.onScroll||SH.still)return;
var RTL=root.dir==='rtl',raf=window.requestAnimationFrame?function(f){return requestAnimationFrame(f);}:function(f){return setTimeout(f,16);};
var mm=function(q){return !!(window.matchMedia&&matchMedia(q).matches);};
if(mm('(prefers-reduced-motion: reduce)'))return;
function clamp(v,a,b){return v<a?a:v>b?b:v;}
function each(sel,fn,ctx){[].forEach.call((ctx||document).querySelectorAll(sel),fn);}
var hasIO='IntersectionObserver' in window,hasRO='ResizeObserver' in window;

/* ---------- 1. velocity: smoothed px/ms from the bus, decays to exactly 0 when the page stops ---------- */
var vel=0,vT=0,vGot=false,vLoop=false,vSubs=[],vLast=0;
SH.vel=0;
SH.onVel=function(fn){if(typeof fn==='function')vSubs.push(fn);};
function vEmit(n){if(n===vLast)return;vLast=n;SH.vel=n;var sv=Math.abs(n)>.02;if(root.classList.contains('sv')!==sv)root.classList.toggle('sv',sv);
  for(var i=0;i<vSubs.length;i++){try{vSubs[i](n);}catch(e){if(window.console)console.error(e);}}}
function vTick(){
  if(!vGot)vel*=.88;vGot=false;
  if(Math.abs(vel)<.004){vel=0;vLoop=false;vEmit(0);return;}
  vEmit(Math.round(clamp(vel/2.6,-1,1)*1000)/1000);raf(vTick);}
SH.onScroll(function(y,dy){
  if(!dy||!vSubs.length)return;
  var t=performance.now(),dt=t-vT;vT=t;dt=dt>120?16:Math.max(8,dt);
  vel+=(dy/dt-vel)*.18;vGot=true;
  if(!vLoop){vLoop=true;raf(vTick);}
});

/* ---------- 2. hero / page-head depth ----------
   Progress p = scroll / hero height: 0 at the top, 1 when the hero's bottom meets the header's bottom
   (the header is sticky and in flow, so that happens exactly at scrollY = hero height).
   Path A (Chrome/Edge 115+, Safari 26): CSS animation-timeline:scroll(root) over 0..--hx-h, JS does nothing per frame.
   Path B (others): one subscriber writes --hp on the hero (and the stats panel); writes stop once p is clamped. */
var hx=document.querySelector('main>.wh,main>.ph');
if(hx){
  var stats=hx.classList.contains('wh')?hx.nextElementSibling:null;
  if(stats&&!stats.classList.contains('wh-stats'))stats=null;
  var hH=0,sdt=!!(window.CSS&&CSS.supports&&CSS.supports('animation-timeline:scroll()'));
  var hMeasure=function(){var h=hx.offsetHeight;if(h&&h!==hH){hH=h;root.style.setProperty('--hx-h',h+'px');SH.request&&SH.request();}};
  hMeasure();
  if(hasRO)new ResizeObserver(hMeasure).observe(hx);else window.addEventListener('resize',hMeasure,{passive:true});
  root.classList.add('hx');
  if(sdt)root.classList.add('hx-sdt');
  else{
    var hpLast=-1;
    SH.onScroll(function(y){
      if(!hH)return;var p=Math.round(clamp(y/hH,0,1)*1000)/1000;if(p===hpLast)return;hpLast=p;
      hx.style.setProperty('--hp',p);if(stats)stats.style.setProperty('--hp',p);});
  }
}

/* ---------- 3. insurer marquee follows the scroll ----------
   The CSS keyframes stay the base (they still run if this fails). Scrolling down pushes the rows forward up to ~3.6x,
   scrolling up slows, stops and gently reverses them. Hover / focus / the pause button still freeze them (play-state untouched). */
var mq=[];
each('.insm',function(m){
  var live=!hasIO,anims=[];
  each('.insm-tr',function(tr){if(tr.getAnimations){var a=tr.getAnimations()[0];if(a){
    /* push it 50 whole loops forward (same frame) so a reversed rate never reaches 0 and finishes */
    try{var d=a.effect&&a.effect.getComputedTiming().duration;if(typeof d==='number'&&d>0)a.currentTime=(a.currentTime||0)+d*50;}catch(e){}
    anims.push({a:a,r:1});}}},m);
  if(!anims.length)return;
  var o={m:m,anims:anims,live:live};mq.push(o);
  if(hasIO)new IntersectionObserver(function(es){o.live=es[0].isIntersecting;if(!o.live)setRate(o,1);}).observe(m);
});
function setRate(o,r){o.anims.forEach(function(x){if(Math.abs(x.r-r)<.02&&r!==1)return;if(x.r===r)return;x.r=r;
  try{if(x.a.updatePlaybackRate)x.a.updatePlaybackRate(r);else x.a.playbackRate=r;}catch(e){}});}
if(mq.length)SH.onVel(function(n){
  var r=n===0?1:Math.round(clamp(1+n*2.6,-1.6,3.6)*100)/100;
  mq.forEach(function(o){if(o.live&&!o.m.classList.contains('paused'))setRate(o,r);else if(r===1)setRate(o,1);});
});

/* ---------- 4. rails lean with scroll speed (max 0.8deg desktop / 0.5deg phones), sharp again at rest ---------- */
var rails=[],railVis=[];
each('[data-rail] .rail-tr',function(tr){rails.push(tr);});
if(rails.length){
  if(hasIO){var rio=new IntersectionObserver(function(es){es.forEach(function(e){var i=railVis.indexOf(e.target);
      if(e.isIntersecting&&i<0)railVis.push(e.target);else if(!e.isIntersecting&&i>-1){railVis.splice(i,1);e.target.style.transform='';}});},{rootMargin:'10% 0px'});
    rails.forEach(function(r){rio.observe(r);});}
  else railVis=rails.slice();
  var wide=mm('(min-width:900px)');
  window.addEventListener('resize',function(){wide=mm('(min-width:900px)');},{passive:true});
  SH.onVel(function(n){
    var deg=n*(wide?.8:.5)*(RTL?1:-1),t=n===0?'':'translate3d(0,'+(n*-6).toFixed(1)+'px,0) skewY('+deg.toFixed(3)+'deg)';
    for(var i=0;i<railVis.length;i++){var r=railVis[i],rt=r.classList.contains('ss-drag')?'':t;if(r.style.transform!==rt)r.style.transform=rt;}
  });
}

/* ---------- 5. tinted sections open up: an inset rounded panel that settles full width, and pulls in again as it leaves ----------
   The static tint stays without JS. Sections holding sticky bars are skipped (the panel needs its own stacking context). */
var tints=[];
each('main>.sec:nth-of-type(even)',function(s){
  if(s.style.background||s.style.backgroundColor||s.querySelector('.tl-nav,.art-doc,.pktabs,[style*="sticky"]'))return;
  var b=document.createElement('span');b.className='sbg';b.setAttribute('aria-hidden','true');
  s.insertBefore(b,s.firstChild);s.classList.add('sx');tints.push({s:s,b:b,top:0,h:0,last:''});
});
/* footer pieces (measured with the tints) */
var ft=document.querySelector('footer.ft'),ftW=ft&&ft.querySelector(':scope>.wrap'),ftTop=0,ftH=0,ftLast=-1;
function measure(){
  var sy=window.scrollY||0;
  tints.forEach(function(t){var r=t.s.getBoundingClientRect();t.top=r.top+sy;t.h=r.height;});
  if(ft){var r=ft.getBoundingClientRect();ftTop=r.top+sy;ftH=r.height;}
  SH.request&&SH.request();
}
if(tints.length||ftW){
  if(tints.length)root.classList.add('js-tint');
  measure();
  var mT=false,mQ=function(){if(!mT){mT=true;raf(function(){mT=false;measure();});}};
  if(hasRO)new ResizeObserver(mQ).observe(document.body);
  window.addEventListener('resize',mQ,{passive:true});window.addEventListener('load',mQ);
}
if(tints.length)SH.onScroll(function(y,dy,m,vh){
  var mx=Math.min(innerWidth*.05,56);
  for(var i=0;i<tints.length;i++){var t=tints[i];
    if(t.top>y+vh*1.2||t.top+t.h<y-vh*.2)continue;
    var en=clamp((y+vh-t.top)/(vh*.55),0,1),ex=clamp((t.top+t.h-y)/(vh*.45),0,1),P=Math.min(en,ex);
    P=1-Math.pow(1-P,3);
    var c=P>=.999?'none':'inset('+((1-P)*20).toFixed(1)+'px '+((1-P)*mx).toFixed(1)+'px round '+((1-P)*32).toFixed(1)+'px)';
    if(c!==t.last){t.last=c;t.b.style.clipPath=c;}
  }
});

/* ---------- 6. footer: content starts a little higher and settles as you reach it; the brand line draws from the centre ---------- */
if(ft&&ftW){
  root.classList.add('ft-fx');
  SH.onScroll(function(y,dy,m,vh){
    if(!ftH)return;
    var p=Math.round(clamp((y+vh-ftTop)/Math.min(ftH,vh*.9),0,1)*1000)/1000;if(p===ftLast)return;ftLast=p;
    ftW.style.transform=p>=1?'':'translate3d(0,'+(-(1-p)*48).toFixed(1)+'px,0)';
    ftW.style.opacity=p>=1?'':(.85+.15*p).toFixed(3);
    ft.style.setProperty('--ftp',p);
  });
}

/* ---------- 7. magnetic primary buttons (desktop mouse only; keyboard focus never moves anything) ---------- */
if(mm('(hover:hover) and (pointer:fine)')){
  var MSEL='.btn.pri,.btn.wht,.btn.wa,.wh .btn,.tb-cta',MSKIP='.rail-tr,.dock,.menu,.fab,.fab-panel,.cb,form';
  var mb=null,mr=null,mtx=0,mty=0,mcx=0,mcy=0,mRun=false,mOut=[];
  var mFrame=function(){
    var busy=false;
    if(mb){mcx+=(mtx-mcx)*.18;mcy+=(mty-mcy)*.18;mb.style.translate=mcx.toFixed(2)+'px '+mcy.toFixed(2)+'px';busy=true;}
    for(var i=mOut.length-1;i>=0;i--){var o=mOut[i];o.x*=.82;o.y*=.82;
      if(Math.abs(o.x)<.1&&Math.abs(o.y)<.1){o.el.style.translate='';mOut.splice(i,1);}else{o.el.style.translate=o.x.toFixed(2)+'px '+o.y.toFixed(2)+'px';busy=true;}}
    if(busy)raf(mFrame);else mRun=false;};
  var mGo=function(){if(!mRun){mRun=true;raf(mFrame);}};
  var mRelease=function(){if(!mb)return;mOut.push({el:mb,x:mcx,y:mcy});mb=null;mr=null;mtx=mty=mcx=mcy=0;mGo();};
  document.addEventListener('pointerover',function(e){
    if(e.pointerType!=='mouse')return;
    var b=e.target.closest&&e.target.closest(MSEL);if(!b||b===mb)return;
    if(b.closest(MSKIP))return;
    mRelease();
    for(var i=mOut.length-1;i>=0;i--)if(mOut[i].el===b){mcx=mOut[i].x;mcy=mOut[i].y;mOut.splice(i,1);}
    var r=b.getBoundingClientRect();if(r.width>360)return;mb=b;mr=r;},{passive:true});
  document.addEventListener('pointermove',function(e){
    if(!mb||e.pointerType!=='mouse')return;
    if(!mr)mr=mb.getBoundingClientRect();
    var x=e.clientX,y=e.clientY;
    if(x<mr.left-2||x>mr.right+2||y<mr.top-2||y>mr.bottom+2){mRelease();return;}
    mtx=clamp((x-(mr.left+mr.width/2))*.22,-6,6);mty=clamp((y-(mr.top+mr.height/2))*.3,-5,5);mGo();},{passive:true});
  document.addEventListener('pointerout',function(e){if(mb&&(!e.relatedTarget||!mb.contains(e.relatedTarget)))mRelease();},{passive:true});
  SH.onScroll(function(){mr=null;});
}

/* ---------- 8. back-to-top: ring completes in green at the very bottom ---------- */
var tt=document.querySelector('.totop'),ttDone=null;
if(tt)SH.onScroll(function(y,dy,m){var d=m>0&&y>=m-2;if(d!==ttDone){ttDone=d;tt.classList.toggle('done',d);}});
})();

/* 9. Moving background: soft brand shapes (blobs, rings, medical crosses, dots) behind the content.
   Each layer moves at its own speed while scrolling, so the page feels deep. Shapes loop vertically,
   so they are there on every screen of long pages. Static (and still visible) under reduced motion. */
(function(){
var SH=window.SHIFA,root=document.documentElement;if(!SH||!SH.onScroll||document.querySelector('.bgfx'))return;
var still=SH.still||(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches);
var phone=window.matchMedia&&matchMedia('(max-width: 699px)').matches;
// [type, x% (from the reading start), y% of one loop, size px, speed (fraction of scroll), rotation per 1000px, colour class]
var S=[
 ['blob',  4, 10, 420, .10,   0,'c1'],['blob', 70, 55, 380, .14,   0,'c2'],['blob', 30, 92, 340, .08,  0,'c3'],
 ['ring', 84, 18, 150, .32,  20,'c1'],['ring',  8, 66,  96, .46, -30,'c2'],['ring', 56, 40,  60, .58, 40,'c3'],
 ['plus', 16, 34,  34, .52,  90,'c2'],['plus', 90, 76,  26, .70,-120,'c1'],['plus', 44, 12,  20, .84, 150,'c3'],['plus', 66, 88, 30, .40, -70,'c2'],
 ['dots', 74, 30,  90, .24,   0,'c1'],['dots', 22, 80,  70, .36,   0,'c3'],
 ['pill', 38, 62,  70, .62,  60,'c1'],['pill', 92, 46,  52, .78, -80,'c3']
];
if(phone)S=S.filter(function(s,i){return i%3!==2;});
var wrap=document.createElement('div');wrap.className='bgfx';wrap.setAttribute('aria-hidden','true');
var els=S.map(function(s){var e=document.createElement('i');e.className='bgs '+s[0]+' '+s[6];
  var sz=phone?Math.round(s[3]*.7):s[3];e.style.width=sz+'px';e.style.height=(s[0]==='pill'?Math.round(sz*.42):sz)+'px';
  e.style.insetInlineStart=s[1]+'%';wrap.appendChild(e);return {el:e,y:s[2]/100,sp:s[4],rot:s[5],h:sz};});
document.body.insertBefore(wrap,document.body.firstChild);
var vh=innerHeight,span;
function size(){vh=innerHeight;span=vh*1.6;}
function draw(y){
  for(var i=0;i<els.length;i++){var o=els[i],p=o.y*span-y*o.sp;p=((p%span)+span)%span-vh*.3;
    o.el.style.transform='translate3d(0,'+p.toFixed(1)+'px,0)'+(o.rot?' rotate('+(y*o.rot/1000).toFixed(1)+'deg)':'');}
}
size();draw(window.scrollY||0);
window.addEventListener('resize',function(){size();draw(window.scrollY||0);},{passive:true});
if(still)return;
SH.onScroll(function(y){draw(y);});
requestAnimationFrame(function(){wrap.classList.add('on');});
})();
