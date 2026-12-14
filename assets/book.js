/* Three-step booking sheet: any [data-book] opens it; composes a WhatsApp message, stores nothing. Loaded after site.js. */
(function(){
var root=document.documentElement,dl=window.dataLayer=window.dataLayer||[];
var still=!!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches);
var bs=document.getElementById('book-sheet');
if(bs){
  var DEPS=[];try{DEPS=JSON.parse(bs.dataset.depts);}catch(e){}
  var WA=bs.dataset.wa,steps=bs.querySelectorAll('[data-step]'),prog=bs.querySelectorAll('.bs-prog i'),
      sn=bs.querySelector('[data-sn]'),stT=bs.querySelector('[data-st]'),back=bs.querySelector('.bs-back'),panel=bs.querySelector('.bs-p'),
      docsW=bs.querySelector('[data-docw]'),docsC=bs.querySelector('[data-docs]'),sum=bs.querySelector('[data-sum]'),err=bs.querySelector('.bs-err'),
      nameI=bs.querySelector('input[name="bs-name"]'),waLink=bs.querySelector('[data-walink]');
  var T=['اختر القسم','الطبيب والموعد','راجع طلبك'],S={dept:null,doc:'',day:'',per:''},cur=1,opener=null;
  function esc(t){var d=document.createElement('div');d.textContent=t;return d.innerHTML;}
  function go(n){cur=n;steps.forEach(function(s){s.hidden=+s.dataset.step!==n;});
    prog.forEach(function(i,k){i.classList.toggle('on',k<Math.min(n,3));});
    sn.textContent=Math.min(n,3);stT.textContent=n===4?'تم تجهيز الطلب':T[n-1];back.hidden=n===1||n===4;
    bs.querySelector('.bs-b').scrollTop=0;
    if(n===3){render();setTimeout(function(){nameI.focus({preventScroll:true});},still?0:320);}
    else{var f=steps[n-1].querySelector('button');if(f&&n!==1)f.focus({preventScroll:true});}}
  function chips(){docsC.innerHTML='';var d=S.dept&&S.dept.d||[];
    docsW.hidden=!d.length;if(!d.length)return;
    ['أي طبيب متاح'].concat(d).forEach(function(n){var b=document.createElement('button');b.type='button';b.className='bs-c';b.dataset.g='doc';
      b.textContent=n;b.setAttribute('aria-pressed',(S.doc||'أي طبيب متاح')===n?'true':'false');docsC.appendChild(b);});}
  function render(){var rows=[['القسم',S.dept?S.dept.n:'غير محدد'],['الطبيب',S.doc||'أي طبيب متاح'],['الموعد',[S.day||'أقرب موعد',S.per].filter(Boolean).join('، ')]];
    sum.innerHTML=rows.map(function(r){return '<div><dt>'+r[0]+'</dt><dd>'+esc(r[1])+'</dd></div>';}).join('');}
  function msg(){var L=['السلام عليكم، أرغب في حجز موعد في مجمع الشفاء.'];
    L.push('القسم: '+(S.dept?S.dept.n:'غير محدد، أرجو توجيهي'));if(S.doc)L.push('الطبيب: '+S.doc);
    L.push('الموعد المفضل: '+[S.day||'أقرب موعد',S.per].filter(Boolean).join('، '));
    var nm=nameI.value.trim();if(nm)L.push('الاسم: '+nm);return L.join('\n');}
  function open(src){opener=src||document.activeElement;var hd=document.querySelector('.hd'),bg=document.querySelector('.burger');if(hd&&bg&&hd.dataset.open==='true'){bg.click();opener=bg;}
    /* v2 phone drawer: close it under the sheet, so closing the sheet lands on the page (focus goes back to the menu button) */
    var nd=document.getElementById('nvd'),nb=document.querySelector('.nv-m');if(nd&&nb&&!nd.hidden){nb.click();opener=nb;}S={dept:null,doc:'',day:'',per:''};nameI.value='';err.textContent='';var ag0=bs.querySelector('[data-agree]');if(ag0){ag0.checked=false;ag0.removeAttribute('aria-invalid');}
    bs.querySelectorAll('.bs-c[aria-pressed="true"]').forEach(function(b){b.setAttribute('aria-pressed','false');});
    var pre=src&&(src.dataset.dept||''),pn=src&&(src.dataset.dn||''),pd=src&&(src.dataset.doc||'');
    DEPS.forEach(function(d){if(d.s===pre||(pn&&d.n===pn))S.dept=d;});
    if(S.dept&&pd&&S.dept.d.indexOf(pd)>-1)S.doc=pd;
    bs.hidden=false;bs.classList.remove('closing');root.classList.add('bs-on');
    if(S.dept){chips();go(2);}else go(1);
    setTimeout(function(){panel.focus({preventScroll:true});},10);
    dl.push({event:'booking_open',page_section:src&&src.dataset.sec||'',department:S.dept?S.dept.n:''});}
  function close(){if(bs.hidden)return;var done=function(){bs.hidden=true;bs.classList.remove('closing');root.classList.remove('bs-on');if(opener&&opener.focus)opener.focus({preventScroll:true});};
    if(still)done();else{bs.classList.add('closing');setTimeout(done,210);}}
  /* capture phase: take data-book clicks before site.js counts them as WhatsApp clicks */
  document.addEventListener('click',function(e){var t=e.target.closest('[data-book]');if(!t||e.ctrlKey||e.metaKey||e.shiftKey)return;
    e.preventDefault();e.stopPropagation();open(t);},true);
  bs.addEventListener('click',function(e){var t=e.target;
    if(t.closest('[data-bs-close]')){close();return;}
    var pk=t.closest('[data-pick]');if(pk){var v=pk.dataset.pick;S.dept=null;S.doc='';DEPS.forEach(function(d){if(d.s===v)S.dept=d;});chips();go(2);return;}
    var c=t.closest('.bs-c');if(c){var g=c.dataset.g;c.parentNode.querySelectorAll('.bs-c').forEach(function(b){b.setAttribute('aria-pressed',b===c?'true':'false');});
      var v2=c.textContent;if(g==='doc')S.doc=v2==='أي طبيب متاح'?'':v2;else if(g==='day')S.day=v2;else S.per=v2==='أي وقت'?'':v2;return;}
    if(t.closest('[data-next]')){go(3);return;}
    if(t.closest('.bs-back')){go(cur-1);return;}
    if(t.closest('[data-send]')){
      /* consent box (privacy policy): no WhatsApp message without it */
      var ag=bs.querySelector('[data-agree]');if(ag&&!ag.checked){ag.setAttribute('aria-invalid','true');err.textContent=err.dataset.agreeMsg||'';ag.focus();return;}
      if(ag)ag.setAttribute('aria-invalid','false');err.textContent='';
      var u='https://wa.me/'+WA+'?text='+encodeURIComponent(msg());waLink.href=u;
      /* analytics get the bare WhatsApp address only: the message holds the patient's name */
      dl.push({event:'contact_click',channel:'whatsapp',link_url:'https://wa.me/'+WA,page_section:'book_sheet'});
      dl.push({event:'booking_submit',department:S.dept?S.dept.n:''});
      window.open(u,'_blank','noopener');go(4);}
  });
  document.addEventListener('keydown',function(e){if(bs.hidden)return;
    if(e.key==='Escape'){close();return;}
    if(e.key==='Tab'){var f=[].filter.call(bs.querySelectorAll('button,a[href],input'),function(x){return x.offsetParent!==null;});if(!f.length)return;
      var a=f[0],z=f[f.length-1];if(e.shiftKey&&(document.activeElement===a||document.activeElement===panel)){e.preventDefault();z.focus();}else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus();}}});
  bs.addEventListener('change',function(e){if(e.target.matches&&e.target.matches('[data-agree]')&&e.target.checked){e.target.setAttribute('aria-invalid','false');err.textContent='';}});
  nameI.addEventListener('keydown',function(e){if(e.key==='Enter'){e.preventDefault();bs.querySelector('[data-send]').click();}});
  /* swipe the sheet down to close (phones) */
  var y0=null;panel.addEventListener('touchstart',function(e){if(bs.querySelector('.bs-b').scrollTop<=0&&e.target.closest('.bs-hd,.bs-grab'))y0=e.touches[0].clientY;},{passive:true});
  panel.addEventListener('touchmove',function(e){if(y0===null)return;var d=e.touches[0].clientY-y0;if(d>0)panel.style.translate='0 '+d+'px';},{passive:true});
  panel.addEventListener('touchend',function(e){if(y0===null)return;var d=e.changedTouches[0].clientY-y0;y0=null;panel.style.translate='';if(d>90)close();});
}
})();
