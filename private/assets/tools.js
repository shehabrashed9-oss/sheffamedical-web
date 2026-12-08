/* Medical calculators (/tools/). Everything is computed on the device; nothing is stored or sent,
   except an anonymous "calculator_use" event (calculator name only) to GTM's dataLayer. */
(function(){
'use strict';
var dl=window.dataLayer=window.dataLayer||[];
var DAY=864e5;
var M=['يناير','فبراير','مارس','أبريل','مايو','يونيو','يوليو','أغسطس','سبتمبر','أكتوبر','نوفمبر','ديسمبر'];
var WD=['الأحد','الاثنين','الثلاثاء','الأربعاء','الخميس','الجمعة','السبت'];
var hijri;try{hijri=new Intl.DateTimeFormat('ar-SA-u-ca-islamic-umalqura-nu-latn',{day:'numeric',month:'long',year:'numeric'})}catch(e){}
function today(){var d=new Date();return new Date(d.getFullYear(),d.getMonth(),d.getDate())}
function parseDate(v){var p=(v||'').split('-');if(p.length!==3)return null;var d=new Date(+p[0],+p[1]-1,+p[2]);return isNaN(d)?null:d}
function add(d,n){return new Date(d.getFullYear(),d.getMonth(),d.getDate()+n)}
function g(d){return d.getDate()+' '+M[d.getMonth()]+' '+d.getFullYear()}
function gw(d){return WD[d.getDay()]+' '+g(d)}
function h(d){try{return hijri?hijri.format(d).replace(/\s?هـ$/,'')+' هـ':''}catch(e){return ''}}
function n(x,dp){return '<bdi class="n">'+Number(x).toLocaleString('en-US',{maximumFractionDigits:dp||0,minimumFractionDigits:dp||0})+'</bdi>'}
function cnt(x,one,two,few,many){return x===1?one:x===2?two:(x>=3&&x<=10)?n(x)+' '+few:n(x)+' '+many}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function big(label,val,sub){return '<div class="co-big"><small>'+label+'</small><b>'+val+'</b>'+(sub?'<span>'+sub+'</span>':'')+'</div>'}
function row(a,b){return '<li><span>'+a+'</span><b>'+b+'</b></li>'}
function list(rows){return '<ul class="co-list">'+rows.join('')+'</ul>'}
function cta(text,href,label){return '<div class="co-cta"><p>'+text+'</p><a class="btn pri" href="'+href+'">'+label+'</a></div>'}
function meter(pct,cls){return '<div class="co-meter '+(cls||'')+'"><i style="width:'+Math.max(2,Math.min(100,pct))+'%"></i></div>'}
function num(f,name){var el=f.elements[name];if(!el)return NaN;var v=parseFloat(String(el.value).replace(',','.'));
 var mn=parseFloat(el.min),mx=parseFloat(el.max);if(isNaN(v)||(!isNaN(mn)&&v<mn)||(!isNaN(mx)&&v>mx))return NaN;return v}
function val(f,name){var el=f.elements[name];return el?el.value:''}
function err(name,msg){var e=new Error(msg);e.field=name;throw e}

var C={
 pregnancy:function(f){
  var lmp=parseDate(val(f,'lmp')),cyc=num(f,'cycle')||28,t=today();
  if(!lmp)err('lmp','اكتبي تاريخ أول يوم في آخر دورة.');
  var days=Math.round((t-lmp)/DAY);
  if(days<0)err('lmp','التاريخ في المستقبل. اكتبي تاريخ آخر دورة سابقة.');
  if(days>300)err('lmp','التاريخ أقدم من 42 أسبوعًا. تأكدي من التاريخ.');
  var adj=cyc-28,edd=add(lmp,280+adj),ga=days-adj; if(ga<0)ga=0;
  var w=Math.floor(ga/7),d=ga%7,left=Math.round((edd-t)/DAY),tri=ga<98?'الثلث الأول':ga<196?'الثلث الثاني':'الثلث الثالث';
  var conc=add(lmp,14+adj);
  var ms=[[11,14,'فحص الثلث الأول بالسونار وتحاليل الدم'],[18,22,'سونار الأسبوع العشرين لفحص نمو الجنين وتكوينه'],[24,28,'تحليل سكر الحمل'],[28,28,'بداية الثلث الثالث وزيادة عدد المتابعات'],[37,40,'الحمل مكتمل وجاهزية للولادة']];
  var mrows=ms.map(function(m){var a=add(lmp,m[0]*7+adj),b=add(lmp,m[1]*7+6+adj),done=t>b;
   return '<li class="'+(done?'done':'')+'"><span>الأسبوع '+n(m[0])+(m[1]!==m[0]?'–'+n(m[1]):'')+'<small>'+m[2]+'</small></span><b>'+(m[0]===m[1]?g(a):g(a)+' – '+g(b))+'</b></li>'}).join('');
  return big('موعد الولادة المتوقع',gw(edd),h(edd))
   +'<div class="co-two"><div><small>عمر الحمل اليوم</small><b>'+(w?cnt(w,'أسبوع واحد','أسبوعان','أسابيع','أسبوعًا'):'')+(w&&d?' و':'')+(d?cnt(d,'يوم واحد','يومان','أيام','يومًا'):'')+(!w&&!d?'أقل من يوم':'')+'</b></div><div><small>المرحلة</small><b>'+tri+'</b></div><div><small>المتبقي تقريبًا</small><b>'+(left>0?cnt(left,'يوم واحد','يومان','أيام','يومًا'):'تجاوزتِ الموعد المتوقع')+'</b></div></div>'
   +meter(ga/280*100,'grn')
   +'<h3 class="co-h">مواعيد مهمة في حملك</h3><ul class="co-list ms">'+mrows+'</ul>'
   +'<p class="co-note">يُحسب الموعد من أول يوم في آخر دورة (قاعدة 280 يومًا). تقريبًا 4 من كل 100 ولادة فقط تحدث في اليوم المتوقع نفسه، والسونار المبكر أدق في تحديد عمر الحمل. تاريخ الإخصاب التقريبي: '+g(conc)+'.</p>'
   +cta('ابدئي متابعة حملك مع أخصائية النساء والولادة في المجمع.','../obgyn/','قسم النساء والولادة');
 },
 ovulation:function(f){
  var lmp=parseDate(val(f,'lmp')),cyc=num(f,'cycle');
  if(!lmp)err('lmp','اكتبي تاريخ أول يوم في آخر دورة.');
  if(isNaN(cyc))err('cycle','طول الدورة يكون عادة بين 21 و35 يومًا.');
  var t=today();if(lmp>t)err('lmp','التاريخ في المستقبل.');
  // jump to the current cycle if the date entered is old
  var k=Math.max(0,Math.floor((t-lmp)/DAY/cyc));if(k>12)err('lmp','التاريخ قديم جدًا. اكتبي تاريخ آخر دورة.');
  var rows=[];for(var i=0;i<3;i++){var s=add(lmp,(k+i)*cyc),ov=add(s,cyc-14),f1=add(ov,-5),f2=add(ov,1);
   rows.push('<li><span>الدورة '+(i===0?'الحالية':i===1?'القادمة':'التي بعدها')+'<small>تبدأ '+g(s)+'</small></span><b>الخصوبة: '+g(f1)+' – '+g(f2)+'<small>التبويض المتوقع: '+gw(ov)+'</small></b></li>')}
  var s0=add(lmp,k*cyc),ov0=add(s0,cyc-14),next=add(s0,cyc);
  return big('التبويض المتوقع',gw(ov0),'أيام الخصوبة الأعلى من '+g(add(ov0,-5))+' إلى '+g(add(ov0,1)))
   +'<div class="co-two"><div><small>الدورة القادمة المتوقعة</small><b>'+g(next)+'</b></div><div><small>طول الدورة</small><b>'+n(cyc)+' يومًا</b></div></div>'
   +'<h3 class="co-h">الدورات الثلاث القادمة</h3><ul class="co-list">'+rows.join('')+'</ul>'
   +'<p class="co-note">الحساب تقريبي ويفترض أن الدورة منتظمة. التبويض قد يتغير من شهر لآخر، ولا تعتمدي على هذه الحاسبة لمنع الحمل.</p>'
   +cta('تأخر الحمل أو الدورة غير منتظمة؟ استشيري أخصائية النساء والولادة.','../obgyn/','قسم النساء والولادة');
 },
 bmi:function(f){
  var w=num(f,'w'),hc=num(f,'h');if(isNaN(w))err('w','اكتب وزنًا صحيحًا بالكيلوغرام.');if(isNaN(hc))err('h','اكتب الطول بالسنتيمتر، مثل 170.');
  var m=hc/100,b=w/(m*m),lo=18.5*m*m,hi=24.9*m*m,cat,cls,msg;
  if(b<18.5){cat='نحافة';cls='blu';msg='وزنك أقل من النطاق الصحي.'}else if(b<25){cat='وزن صحي';cls='grn';msg='وزنك ضمن النطاق الصحي. حافظ عليه.'}
  else if(b<30){cat='زيادة في الوزن';cls='amb';msg='إنقاص '+n(w-hi,1)+' كغ يعيدك إلى النطاق الصحي.'}else{cat='سمنة';cls='red';msg='إنقاص '+n(w-hi,1)+' كغ يعيدك إلى النطاق الصحي، وحتى 5–10% من وزنك تحدث فرقًا كبيرًا.'}
  var pos=(Math.min(40,Math.max(15,b))-15)/25*100;
  return big('مؤشر كتلة الجسم',n(b,1),cat)
   +'<div class="co-scale" aria-hidden="true"><i style="right:'+pos+'%"></i><span>نحافة</span><span>صحي</span><span>زيادة</span><span>سمنة</span></div>'
   +'<div class="co-two"><div><small>الوزن الصحي لطولك</small><b>'+n(lo,1)+' – '+n(hi,1)+' كغ</b></div><div><small>التقييم</small><b>'+msg+'</b></div></div>'
   +'<p class="co-note">المؤشر للبالغين من 18 سنة فأكثر، ولا يناسب الحامل أو الرياضي ذا الكتلة العضلية الكبيرة. التصنيف حسب منظمة الصحة العالمية.</p>'
   +(b>=25||b<18.5?cta('نساعدك على خطة وزن آمنة وتحاليل للغدة والسكر.','../internal-medicine/','قسم الباطنة'):'');
 },
 water:function(f){
  var w=num(f,'w'),hc=num(f,'h'),ex=+val(f,'ex')||0,hot=val(f,'hot')==='1';
  if(isNaN(w))err('w','اكتب وزنًا صحيحًا بالكيلوغرام.');if(isNaN(hc))err('h','اكتب الطول بالسنتيمتر، مثل 170.');
  var base=w*33,exm=ex/30*350,hotm=hot?500:0,tot=base+exm+hotm,cups=Math.round(tot/250),b=w/Math.pow(hc/100,2);
  return big('تحتاج يوميًا تقريبًا',n(tot/1000,1)+' لتر','حوالي '+cnt(cups,'كوب واحد','كوبان','أكواب','كوبًا')+' (250 مل)')
   +list([row('الاحتياج الأساسي لوزنك',n(base/1000,1)+' لتر'),row('المجهود البدني',exm?'+ '+n(exm/1000,2)+' لتر':'لا يوجد'),row('حرارة الجو',hot?'+ 0.5 لتر':'لا يوجد'),
     row('مؤشر كتلة جسمك',n(b,1)+' <a href="#bmi" data-go-tool="bmi">(التفاصيل)</a>')])
   +'<p class="co-note">يشمل الرقم الماء من الطعام والمشروبات الأخرى (حوالي 20% من الطعام). علامة كفاية الماء أن يكون لون البول أصفر فاتحًا. مرضى الكلى والقلب يلتزمون بالكمية التي يحددها الطبيب.</p>';
 },
 calories:function(f){
  var sex=val(f,'sex'),age=num(f,'age'),w=num(f,'w'),hc=num(f,'h'),a=+val(f,'act');
  if(isNaN(age))err('age','العمر من 18 إلى 90 سنة.');if(isNaN(w))err('w','اكتب وزنًا صحيحًا بالكيلوغرام.');if(isNaN(hc))err('h','اكتب الطول بالسنتيمتر، مثل 170.');
  var bmr=10*w+6.25*hc-5*age+(sex==='m'?5:-161),tdee=bmr*a,min=sex==='m'?1500:1200,lose=Math.max(min,tdee-500),gain=tdee+300;
  return big('للحفاظ على وزنك',n(Math.round(tdee/10)*10)+' سعرة يوميًا')
   +list([row('لإنقاص الوزن (حوالي نصف كيلو أسبوعيًا)',n(Math.round(lose/10)*10)+' سعرة'),row('لزيادة الوزن تدريجيًا',n(Math.round(gain/10)*10)+' سعرة'),row('معدل الحرق وأنت في راحة تامة',n(Math.round(bmr/10)*10)+' سعرة')])
   +'<p class="co-note">الحساب بمعادلة Mifflin-St Jeor. لا يُنصح بأقل من '+n(min)+' سعرة يوميًا دون إشراف طبي. الحامل والمرضعة ومرضى السكري يحتاجون خطة خاصة.</p>'
   +cta('تحتاج خطة لإنقاص الوزن مع تحاليل للغدة والسكر؟','../internal-medicine/','قسم الباطنة');
 },
 sleep:function(f){
  var mode=val(f,'mode'),t=val(f,'t');if(!/^\d\d:\d\d$/.test(t))err('t','اختر الوقت.');
  var p=t.split(':'),base=(+p[0])*60+(+p[1]),fall=15,out=[];
  function fmt(mins){mins=((mins%1440)+1440)%1440;var hh=Math.floor(mins/60),mm=mins%60,pm=hh>=12,h12=hh%12||12;return '<bdi class="n">'+h12+':'+(mm<10?'0':'')+mm+'</bdi> '+(pm?'م':'ص')}
  var cyc=[6,5,4];
  if(mode==='wake'){cyc.forEach(function(c){out.push(row('نَم الساعة '+fmt(base-c*90-fall),n(c)+' دورات · '+n(c*1.5,1)+' ساعة'))})
   return big('لتستيقظ الساعة '+fmt(base)+' بنشاط','نَم الساعة '+fmt(base-6*90-fall),'أو في أحد الأوقات التالية')+list(out)+note()}
  cyc.forEach(function(c){out.push(row('استيقظ الساعة '+fmt(base+fall+c*90),n(c)+' دورات · '+n(c*1.5,1)+' ساعة'))});
  return big('إذا نمت الساعة '+fmt(base),'استيقظ الساعة '+fmt(base+fall+6*90),'أو في أحد الأوقات التالية')+list(out)+note();
  function note(){return '<p class="co-note">دورة النوم حوالي 90 دقيقة، وأضفنا 15 دقيقة حتى تغفو. البالغ يحتاج 7–9 ساعات يوميًا. الشخير الشديد أو النعاس المستمر في النهار يستدعي استشارة الطبيب.</p>'}
 },
 diabetes:function(f){
  var w=num(f,'w'),hc=num(f,'h'),waist=num(f,'waist'),sex=val(f,'sex');
  if(isNaN(w))err('w','اكتب وزنًا صحيحًا بالكيلوغرام.');if(isNaN(hc))err('h','اكتب الطول بالسنتيمتر، مثل 170.');if(isNaN(waist))err('waist','اكتب محيط الخصر بالسنتيمتر.');
  var b=w/Math.pow(hc/100,2),s=+val(f,'age');
  s+=b<25?0:b<=30?1:3;
  s+=sex==='m'?(waist<94?0:waist<=102?3:4):(waist<80?0:waist<=88?3:4);
  s+=(+val(f,'pa'))+(+val(f,'veg'))+(+val(f,'bp'))+(+val(f,'glu'))+(+val(f,'fam'));
  var lv=s<7?['منخفض','حوالي 1 من كل 100','grn']:s<12?['منخفض قليلًا','حوالي 1 من كل 25','grn']:s<15?['متوسط','حوالي 1 من كل 6','amb']:s<21?['مرتفع','حوالي 1 من كل 3','red']:['مرتفع جدًا','حوالي 1 من كل 2','red'];
  return big('درجة الخطر',n(s)+' من 26','الخطر '+lv[0])+meter(s/26*100,lv[2])
   +'<div class="co-two"><div><small>احتمال الإصابة خلال 10 سنوات</small><b>'+lv[1]+'</b></div><div><small>مؤشر كتلة جسمك</small><b>'+n(b,1)+'</b></div></div>'
   +'<p class="co-note">هذا اختبار FINDRISC، وهو تقدير وليس تشخيصًا. التشخيص يكون بتحليل السكر التراكمي أو سكر الصائم.</p>'
   +(s>=12?cta('درجتك تستدعي تحليل السكر التراكمي. احجز مع طبيب الباطنة.','../internal-medicine/','قسم الباطنة'):cta('حافظ على وزنك ونشاطك، واعمل تحليل السكر مرة كل فترة.','../lab/','المختبر'));
 }
};

function run(f){
 var k=f.getAttribute('data-calc'),out=f.nextElementSibling,e=f.querySelector('.cf-err');
 $all(f,'[aria-invalid]').forEach(function(x){x.removeAttribute('aria-invalid')});
 try{out.innerHTML=C[k](f);e.textContent='';out.hidden=false;
  dl.push({event:'calculator_use',calculator:k});
  requestAnimationFrame(function(){var r=out.getBoundingClientRect();if(r.top>innerHeight*.7||r.top<0)out.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start'})});
 }catch(x){e.textContent=x.message;out.hidden=true;var el=x.field&&f.elements[x.field];if(el){el.setAttribute('aria-invalid','true');el.focus()}}
}
function $all(r,s){return [].slice.call(r.querySelectorAll(s))}
$all(document,'form.cf').forEach(function(f){
 f.addEventListener('submit',function(ev){ev.preventDefault();run(f)});
});
// default dates: two months ago for the cycle forms, so the date picker opens near the right month
var t=today(),max=t.getFullYear()+'-'+('0'+(t.getMonth()+1)).slice(-2)+'-'+('0'+t.getDate()).slice(-2);
$all(document,'input[type=date]').forEach(function(i){i.max=max});
$all(document,'input[name=cycle]').forEach(function(i){i.value='28'});
var mode=document.querySelector('form[data-calc=sleep]');
if(mode)mode.addEventListener('change',function(e){if(e.target.name==='mode'){mode.elements.t.value=e.target.value==='wake'?'06:00':'23:00'}});

// nav: highlight the calculator in view, and jump links inside results
var tabs=$all(document,'.tl-t');
function mark(k){tabs.forEach(function(a){if(a.getAttribute('data-tool')===k)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current')})}
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting)mark(en.target.id)})},{rootMargin:'-40% 0px -55% 0px'});
 $all(document,'.tpane').forEach(function(p){io.observe(p)})}
// cards start closed; tapping a card's header opens it, and a tab or a #link opens its card
function setOpen(p,on){var b=p.querySelector('.tp-b'),d=p.querySelector('.tp-body');if(!b||!d)return;b.setAttribute('aria-expanded',on?'true':'false');d.hidden=!on;p.classList.toggle('open',on)}
var panes=$all(document,'.tpane'),hash=location.hash.slice(1);
panes.forEach(function(p){setOpen(p,p.id===hash);var b=p.querySelector('.tp-b');if(b)b.addEventListener('click',function(){var on=b.getAttribute('aria-expanded')!=='true';setOpen(p,on);if(on){var i=p.querySelector('input,select');if(i&&matchMedia('(hover:hover)').matches)i.focus({preventScroll:true})}})});
tabs.forEach(function(a){a.addEventListener('click',function(){var p=document.getElementById(a.getAttribute('data-tool'));if(p)setOpen(p,true)})});
window.addEventListener('hashchange',function(){var p=document.getElementById(location.hash.slice(1));if(p&&p.classList.contains('tpane'))setOpen(p,true)});
document.addEventListener('click',function(e){var a=e.target.closest('[data-go-tool]');if(a){var p=document.getElementById(a.getAttribute('data-go-tool'));if(p){e.preventDefault();setOpen(p,true);p.scrollIntoView({behavior:'smooth'});var fm=p.querySelector('form');var src=a.closest('.tpane').querySelector('form');['w','h'].forEach(function(nm){if(fm.elements[nm]&&src.elements[nm])fm.elements[nm].value=src.elements[nm].value});run(fm)}}});
})();
