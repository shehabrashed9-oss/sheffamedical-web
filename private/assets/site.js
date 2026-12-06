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
