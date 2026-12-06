(function(){
var dl=window.dataLayer=window.dataLayer||[];
var WA='966545580231';

/* menu */
var hd=document.querySelector('.hd'),bg=document.querySelector('.burger');
if(hd&&bg){
  function set(o){hd.dataset.open=o?'true':'false';bg.setAttribute('aria-expanded',o?'true':'false');bg.setAttribute('aria-label',o?'إغلاق القائمة':'فتح القائمة');bg.firstElementChild.innerHTML=o?'&#xf4f6;':'&#xf925;';}
  set(false);
  bg.addEventListener('click',function(){set(hd.dataset.open!=='true');});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&hd.dataset.open==='true'){set(false);bg.focus();}});
  hd.querySelector('.menu').addEventListener('click',function(e){if(e.target.closest('a'))set(false);});
}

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
  dl.push({event:(c==='whatsapp'||c==='phone')?'contact_click':'social_click',channel:c,link_url:a.href,page_section:a.dataset.sec||''});
});

/* RTL-safe horizontal position (browsers report negative scrollLeft in RTL) */
function pos(el){return Math.abs(el.scrollLeft);}
function goX(el,x,smooth){el.scrollTo({left:-x,behavior:smooth===false?'auto':'smooth'});}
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
  var st=sd.querySelector('.sl-tr'),dts=[].slice.call(sd.querySelectorAll('.dots button')),n=dts.length,cur=0,timer=null,seen=true,hold=false;
  function idx(){return Math.round(pos(st)/st.clientWidth);}
  function show(i){cur=(i+n)%n;goX(st,cur*st.clientWidth);}
  function mark(){var i=idx();cur=i;dts.forEach(function(d,k){if(k===i)d.setAttribute('aria-current','true');else d.removeAttribute('aria-current');});}
  dts.forEach(function(d,k){d.addEventListener('click',function(){show(k);});});
  sd.querySelectorAll('.sl-ctl .rb').forEach(function(b){b.addEventListener('click',function(){show(cur+(+b.dataset.dir));});});
  st.addEventListener('scroll',function(){window.requestAnimationFrame(mark);},{passive:true});
  st.addEventListener('keydown',function(e){if(e.key==='ArrowLeft'){show(cur+1);e.preventDefault();}if(e.key==='ArrowRight'){show(cur-1);e.preventDefault();}});
  st.tabIndex=0;
  ['mouseenter','focusin','touchstart'].forEach(function(ev){sd.addEventListener(ev,function(){hold=true;},{passive:true});});
  ['mouseleave','focusout'].forEach(function(ev){sd.addEventListener(ev,function(){hold=false;});});
  if('IntersectionObserver' in window){new IntersectionObserver(function(es){seen=es[0].isIntersecting;}).observe(sd);}
  if(!still&&n>1){timer=setInterval(function(){if(seen&&!hold&&!document.hidden)show(cur+1);},6500);}
  window.addEventListener('resize',function(){goX(st,cur*st.clientWidth,false);});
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
}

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
