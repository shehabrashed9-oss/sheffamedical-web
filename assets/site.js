(function(){
var dl=window.dataLayer=window.dataLayer||[];
var WA='966545580231';

/* menu */
var hd=document.querySelector('.hd'),bg=document.querySelector('.burger');
if(hd&&bg){
  function set(o){hd.dataset.open=o?'true':'false';bg.setAttribute('aria-expanded',o?'true':'false');var EN=document.documentElement.lang==='en';bg.setAttribute('aria-label',o?(EN?'Close menu':'إغلاق القائمة'):(EN?'Open menu':'فتح القائمة'));bg.firstElementChild.innerHTML=o?'&#xf4f6;':'&#xf925;';document.body.style.overflow=o&&innerWidth<900?'hidden':'';}
  set(false);
  bg.addEventListener('click',function(){set(hd.dataset.open!=='true');});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&hd.dataset.open==='true'){set(false);bg.focus();}});
  hd.querySelector('.menu').addEventListener('click',function(e){if(e.target.closest('a'))set(false);});
  hd.addEventListener('focusout',function(e){if(hd.dataset.open==='true'&&e.relatedTarget&&!hd.contains(e.relatedTarget))set(false);});
}

/* dark mode toggle (remembered on this device) */
var root=document.documentElement;
function th(){var d=root.dataset.theme==='dark';document.querySelectorAll('[data-theme-toggle]').forEach(function(b){b.setAttribute('aria-pressed',d?'true':'false');b.setAttribute('aria-label',document.documentElement.lang==='en'?(d?'Light mode':'Dark mode'):(d?'الوضع النهاري':'الوضع الليلي'));});}
document.querySelectorAll('[data-theme-toggle]').forEach(function(b){b.addEventListener('click',function(){var d=root.dataset.theme!=='dark';if(d)root.dataset.theme='dark';else delete root.dataset.theme;try{localStorage.setItem('theme',d?'dark':'light');}catch(e){}th();});});th();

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
  dl.push({event:(c==='whatsapp'||c==='phone')?'contact_click':'social_click',channel:c,link_url:a.href,page_section:a.dataset.sec||'',package_name:a.dataset.pk||''});
});
/* package tabs: bring the current tab into view */
(function(){var l=document.querySelector('.pktabs a.on');if(!l)return;var w=l.parentNode;w.scrollLeft=l.offsetLeft-w.clientWidth/2+l.clientWidth/2;})();

/* RTL-safe horizontal position (browsers report negative scrollLeft in RTL) */
var RTL=document.documentElement.dir==='rtl';
function pos(el){return Math.abs(el.scrollLeft);}
function goX(el,x,smooth){el.scrollTo({left:RTL?-x:x,behavior:smooth===false?'auto':'smooth'});}
var still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;

/* carousel rows */
document.querySelectorAll('[data-rail]').forEach(function(r){
  var tr=r.querySelector('.rail-tr'),pv=r.querySelector('.prev'),nx=r.querySelector('.next');
  function upd(){var x=pos(tr);pv.disabled=x<4;nx.disabled=x+tr.clientWidth>=tr.scrollWidth-4;r.querySelector('.rail-nav').hidden=tr.scrollWidth<=tr.clientWidth+4;}
  [pv,nx].forEach(function(b){b.addEventListener('click',function(){goX(tr,Math.max(0,pos(tr)+(+b.dataset.dir)*tr.clientWidth*.85));});});
  tr.addEventListener('scroll',function(){window.requestAnimationFrame(upd);},{passive:true});
  window.addEventListener('resize',upd);upd();
});

/* hero slider */
var sd=document.querySelector('[data-slider]');
if(sd){
  var sls=[].slice.call(sd.querySelectorAll('.sl')),dts=[].slice.call(sd.querySelectorAll('.dots button')),n=sls.length,cur=0,seen=true,hold=false,paused=false,pz=sd.querySelector('.sl-pause');
  function show(i){cur=(i+n)%n;sls.forEach(function(s,k){var on=k===cur;s.classList.toggle('on',on);if(on)s.removeAttribute('aria-hidden');else s.setAttribute('aria-hidden','true');
    s.querySelectorAll('a').forEach(function(a){a.tabIndex=on?0:-1;});});
    dts.forEach(function(d,k){if(k===cur)d.setAttribute('aria-current','true');else d.removeAttribute('aria-current');});}
  show(0);
  dts.forEach(function(d,k){d.addEventListener('click',function(){show(k);});});
  ['mouseenter','focusin','touchstart'].forEach(function(ev){sd.addEventListener(ev,function(){hold=true;},{passive:true});});
  ['mouseleave','focusout'].forEach(function(ev){sd.addEventListener(ev,function(){hold=false;});});
  if('IntersectionObserver' in window){new IntersectionObserver(function(es){seen=es[0].isIntersecting;}).observe(sd);}
  if(pz){if(still||n<2)pz.hidden=true;pz.addEventListener('click',function(){paused=!paused;pz.setAttribute('aria-pressed',paused?'true':'false');pz.setAttribute('aria-label',paused?'تشغيل العرض التلقائي':'إيقاف العرض التلقائي');});}
  if(!still&&n>1){setInterval(function(){if(seen&&!hold&&!paused&&!document.hidden)show(cur+1);},6500);}
}

/* motion: reveal on scroll, staggered, plus counting stats */
if(!still&&'IntersectionObserver' in window){
  root.classList.add('js-rv');
  var tg=document.querySelectorAll('.sec .st,.sec .about>*,.ab-cards>.card,.rail,.ins>.card,.cnt-l>.card,.map,.ws,.trust>*,.grid>.card,.faq details,.book');
  tg.forEach(function(el){if(!el.hasAttribute('data-rv'))el.setAttribute('data-rv','');});
  [].forEach.call(document.querySelectorAll('[data-rv]'),function(el){var p=el.parentNode,k=[].indexOf.call(p.children,el)%6;el.style.transitionDelay=(k*0.07)+'s';});
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{rootMargin:'0px 0px -8% 0px',threshold:.08});
  document.querySelectorAll('[data-rv]').forEach(function(el){io.observe(el);});
  setTimeout(function(){document.querySelectorAll('[data-rv]:not(.in)').forEach(function(e){if(e.getBoundingClientRect().top<innerHeight)e.classList.add('in');});},3000);
  var co=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;co.unobserve(e.target);var el=e.target,to=+el.textContent,t0=null;
    function f(t){t0=t0||t;var k=Math.min(1,(t-t0)/1400);el.textContent=Math.round(to*(1-Math.pow(1-k,3)));if(k<1)requestAnimationFrame(f);}
    el.textContent='0';requestAnimationFrame(f);});},{threshold:.6});
  document.querySelectorAll('.ws bdi.n').forEach(function(el){if(/^\d+$/.test(el.textContent)){var w=el.closest('.ws');if(w&&!w.hasAttribute('aria-label'))w.setAttribute('aria-label',w.textContent.replace(/\s+/g,' ').trim());co.observe(el);}});
}

/* header shadow on scroll + back-to-top ring */
var tt=document.querySelector('.totop'),pg=tt&&tt.querySelector('.pg'),L=2*Math.PI*21;
if(pg)pg.style.strokeDasharray=L;
function onScroll(){var y=window.scrollY;if(hd)hd.classList.toggle('sc',y>40);
  if(tt){tt.classList.toggle('on',y>300);var m=document.documentElement.scrollHeight-innerHeight;pg.style.strokeDashoffset=L*(1-(m>0?y/m:0));}}
window.addEventListener('scroll',onScroll,{passive:true});onScroll();
if(tt)tt.addEventListener('click',function(){window.scrollTo({top:0,behavior:still?'auto':'smooth'});});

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
    window.open('https://wa.me/'+WA+'?text='+encodeURIComponent(L.join('\n')),'_blank','noopener');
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
    var err=f.querySelector('.err'),bad=[];
    [f.elements.name,dep].forEach(function(el){var ok=el.value.trim()!=='';el.setAttribute('aria-invalid',ok?'false':'true');if(!ok)bad.push(el);});
    if(bad.length){err.classList.add('on');bad[0].focus();return;}
    err.classList.remove('on');
    var per=f.querySelector('input[name="period"]:checked');
    var L=['السلام عليكم، أرغب في حجز موعد في مجمع الشفاء:',
      'الاسم: '+f.elements.name.value.trim(),
      'القسم: '+dep.value];
    if(doc.value)L.push('الطبيب: '+doc.value);
    if(d&&d.value)L.push('اليوم المفضل: '+d.value);
    if(per)L.push('الفترة: '+per.value);
    var n=f.elements.notes.value.trim();if(n)L.push('ملاحظات: '+n);
    dl.push({event:'contact_click',channel:'whatsapp',form:'booking',department:dep.value,page_section:'booking_form'});
    window.open('https://wa.me/'+WA+'?text='+encodeURIComponent(L.join('\n')),'_blank','noopener');
  });
}
})();
