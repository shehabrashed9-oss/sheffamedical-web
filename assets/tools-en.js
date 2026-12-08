/* Medical calculators, English (/en/tools/). Same logic and numbers as assets/tools.js; only the text differs.
   Everything is computed on the device; nothing is stored or sent,
   except an anonymous "calculator_use" event (calculator name only) to GTM's dataLayer. */
(function(){
'use strict';
var dl=window.dataLayer=window.dataLayer||[];
var DAY=864e5;
var M=['January','February','March','April','May','June','July','August','September','October','November','December'];
var WD=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
var hijri;try{hijri=new Intl.DateTimeFormat('en-GB-u-ca-islamic-umalqura-nu-latn',{day:'numeric',month:'long',year:'numeric'})}catch(e){}
function today(){var d=new Date();return new Date(d.getFullYear(),d.getMonth(),d.getDate())}
function parseDate(v){var p=(v||'').split('-');if(p.length!==3)return null;var d=new Date(+p[0],+p[1]-1,+p[2]);return isNaN(d)?null:d}
function add(d,n){return new Date(d.getFullYear(),d.getMonth(),d.getDate()+n)}
function g(d){return d.getDate()+' '+M[d.getMonth()]+' '+d.getFullYear()}
function gw(d){return WD[d.getDay()]+', '+g(d)}
function h(d){try{if(!hijri)return '';var s=hijri.format(d);return /AH$/.test(s)?s:s+' AH'}catch(e){return ''}}
function n(x,dp){return '<bdi class="n">'+Number(x).toLocaleString('en-US',{maximumFractionDigits:dp||0,minimumFractionDigits:dp||0})+'</bdi>'}
function cnt(x,one,many){return n(x)+' '+(x===1?one:many)}
function big(label,val,sub){return '<div class="co-big"><small>'+label+'</small><b>'+val+'</b>'+(sub?'<span>'+sub+'</span>':'')+'</div>'}
function row(a,b){return '<li><span>'+a+'</span><b>'+b+'</b></li>'}
function list(rows){return '<ul class="co-list">'+rows.join('')+'</ul>'}
function cta(text,href,label){return '<div class="co-cta"><p>'+text+'</p><a class="btn pri" href="'+href+'">'+label+'</a></div>'}
function meter(pct,cls){return '<div class="co-meter '+(cls||'')+'"><i style="width:'+Math.max(2,Math.min(100,pct))+'%"></i></div>'}
function num(f,name){var el=f.elements[name];if(!el)return NaN;var v=parseFloat(String(el.value).replace(',','.'));
 var mn=parseFloat(el.min),mx=parseFloat(el.max);if(isNaN(v)||(!isNaN(mn)&&v<mn)||(!isNaN(mx)&&v>mx))return NaN;return v}
function val(f,name){var el=f.elements[name];return el?el.value:''}
function err(name,msg){var e=new Error(msg);e.field=name;throw e}
var E_W='Enter a valid weight in kilograms.',E_H='Enter your height in centimetres, for example 170.';
var OBG='/en/obgyn/',IM='/en/internal-medicine/';

var C={
 pregnancy:function(f){
  var lmp=parseDate(val(f,'lmp')),cyc=num(f,'cycle')||28,t=today();
  if(!lmp)err('lmp','Enter the date of the first day of your last period.');
  var days=Math.round((t-lmp)/DAY);
  if(days<0)err('lmp','This date is in the future. Enter the date of your last period.');
  if(days>300)err('lmp','This date is more than 42 weeks ago. Please check the date.');
  var adj=cyc-28,edd=add(lmp,280+adj),ga=days-adj; if(ga<0)ga=0;
  var w=Math.floor(ga/7),d=ga%7,left=Math.round((edd-t)/DAY),tri=ga<98?'First trimester':ga<196?'Second trimester':'Third trimester';
  var conc=add(lmp,14+adj);
  var ms=[[11,14,'First-trimester ultrasound scan and blood tests'],[18,22,'20-week ultrasound scan to check the baby\u2019s growth and development'],[24,28,'Pregnancy (gestational) diabetes test'],[28,28,'Start of the third trimester, with more frequent check-ups'],[37,40,'Full term and ready for birth']];
  var mrows=ms.map(function(m){var a=add(lmp,m[0]*7+adj),b=add(lmp,m[1]*7+6+adj),done=t>b;
   return '<li class="'+(done?'done':'')+'"><span>'+(m[1]!==m[0]?'Weeks ':'Week ')+n(m[0])+(m[1]!==m[0]?'–'+n(m[1]):'')+'<small>'+m[2]+'</small></span><b>'+(m[0]===m[1]?g(a):g(a)+' – '+g(b))+'</b></li>'}).join('');
  return big('Estimated due date',gw(edd),h(edd))
   +'<div class="co-two"><div><small>How far along you are today</small><b>'+(w?cnt(w,'week','weeks'):'')+(w&&d?' and ':'')+(d?cnt(d,'day','days'):'')+(!w&&!d?'Less than a day':'')+'</b></div><div><small>Stage</small><b>'+tri+'</b></div><div><small>Time left (approx.)</small><b>'+(left>0?cnt(left,'day','days'):'You are past the due date')+'</b></div></div>'
   +meter(ga/280*100,'grn')
   +'<h3 class="co-h">Key dates in your pregnancy</h3><ul class="co-list ms">'+mrows+'</ul>'
   +'<p class="co-note">The due date is calculated from the first day of your last period (the 280-day rule). Only about 4 in every 100 babies are born on the due date itself, and an early ultrasound scan dates a pregnancy more accurately. Approximate date of conception: '+g(conc)+'.</p>'
   +cta('Start your pregnancy follow-up with the obstetrics and gynaecology specialist at the complex.',OBG,'Obstetrics &amp; Gynaecology');
 },
 ovulation:function(f){
  var lmp=parseDate(val(f,'lmp')),cyc=num(f,'cycle');
  if(!lmp)err('lmp','Enter the date of the first day of your last period.');
  if(isNaN(cyc))err('cycle','A cycle is usually between 21 and 35 days long.');
  var t=today();if(lmp>t)err('lmp','This date is in the future.');
  // jump to the current cycle if the date entered is old
  var k=Math.max(0,Math.floor((t-lmp)/DAY/cyc));if(k>12)err('lmp','This date is too long ago. Enter the date of your last period.');
  var rows=[];for(var i=0;i<3;i++){var s=add(lmp,(k+i)*cyc),ov=add(s,cyc-14),f1=add(ov,-5),f2=add(ov,1);
   rows.push('<li><span>'+(i===0?'Current cycle':i===1?'Next cycle':'The cycle after')+'<small>Starts '+g(s)+'</small></span><b>Fertile: '+g(f1)+' – '+g(f2)+'<small>Expected ovulation: '+gw(ov)+'</small></b></li>')}
  var s0=add(lmp,k*cyc),ov0=add(s0,cyc-14),next=add(s0,cyc);
  return big('Expected ovulation',gw(ov0),'Most fertile days: '+g(add(ov0,-5))+' to '+g(add(ov0,1)))
   +'<div class="co-two"><div><small>Next period expected</small><b>'+g(next)+'</b></div><div><small>Cycle length</small><b>'+n(cyc)+' days</b></div></div>'
   +'<h3 class="co-h">Your next three cycles</h3><ul class="co-list">'+rows.join('')+'</ul>'
   +'<p class="co-note">This is an estimate and assumes a regular cycle. Ovulation can vary from month to month, so do not rely on this calculator for contraception.</p>'
   +cta('Trying to get pregnant for a while, or an irregular cycle? See our obstetrics and gynaecology specialist.',OBG,'Obstetrics &amp; Gynaecology');
 },
 bmi:function(f){
  var w=num(f,'w'),hc=num(f,'h');if(isNaN(w))err('w',E_W);if(isNaN(hc))err('h',E_H);
  var m=hc/100,b=w/(m*m),lo=18.5*m*m,hi=24.9*m*m,cat,cls,msg;
  if(b<18.5){cat='Underweight';cls='blu';msg='Your weight is below the healthy range.'}else if(b<25){cat='Healthy weight';cls='grn';msg='Your weight is within the healthy range. Keep it there.'}
  else if(b<30){cat='Overweight';cls='amb';msg='Losing '+n(w-hi,1)+' kg brings you back into the healthy range.'}else{cat='Obesity';cls='red';msg='Losing '+n(w-hi,1)+' kg brings you back into the healthy range, and even 5–10% of your weight makes a big difference.'}
  var pos=(Math.min(40,Math.max(15,b))-15)/25*100;
  return big('Body mass index',n(b,1),cat)
   +'<div class="co-scale" aria-hidden="true"><i style="left:'+pos+'%;right:auto;margin:0 0 0 -7px"></i><span>Underweight</span><span>Healthy</span><span>Overweight</span><span>Obesity</span></div>'
   +'<div class="co-two"><div><small>Healthy weight for your height</small><b>'+n(lo,1)+' – '+n(hi,1)+' kg</b></div><div><small>Assessment</small><b>'+msg+'</b></div></div>'
   +'<p class="co-note">BMI applies to adults aged 18 and over, and does not suit pregnant women or athletes with a lot of muscle mass. Categories follow the World Health Organization.</p>'
   +(b>=25||b<18.5?cta('We can help you with a safe weight plan and thyroid and blood sugar tests.',IM,'Internal Medicine'):'');
 },
 water:function(f){
  var w=num(f,'w'),hc=num(f,'h'),ex=+val(f,'ex')||0,hot=val(f,'hot')==='1';
  if(isNaN(w))err('w',E_W);if(isNaN(hc))err('h',E_H);
  var base=w*33,exm=ex/30*350,hotm=hot?500:0,tot=base+exm+hotm,cups=Math.round(tot/250),b=w/Math.pow(hc/100,2);
  return big('You need about this much a day',n(tot/1000,1)+' litres','About '+cnt(cups,'glass','glasses')+' (250 ml)')
   +list([row('Basic need for your weight',n(base/1000,1)+' litres'),row('Physical activity',exm?'+ '+n(exm/1000,2)+' litres':'None'),row('Hot weather',hot?'+ 0.5 litres':'None'),
     row('Your body mass index',n(b,1)+' <a href="#bmi" data-go-tool="bmi">(details)</a>')])
   +'<p class="co-note">This figure includes water from food and other drinks (about 20% comes from food). Pale yellow urine is a sign that you are drinking enough. People with kidney or heart disease should follow the amount their doctor sets.</p>';
 },
 calories:function(f){
  var sex=val(f,'sex'),age=num(f,'age'),w=num(f,'w'),hc=num(f,'h'),a=+val(f,'act');
  if(isNaN(age))err('age','Age must be between 18 and 90 years.');if(isNaN(w))err('w',E_W);if(isNaN(hc))err('h',E_H);
  var bmr=10*w+6.25*hc-5*age+(sex==='m'?5:-161),tdee=bmr*a,min=sex==='m'?1500:1200,lose=Math.max(min,tdee-500),gain=tdee+300;
  return big('To maintain your weight',n(Math.round(tdee/10)*10)+' calories a day')
   +list([row('To lose weight (about half a kilo a week)',n(Math.round(lose/10)*10)+' calories'),row('To gain weight gradually',n(Math.round(gain/10)*10)+' calories'),row('Calories you burn at complete rest',n(Math.round(bmr/10)*10)+' calories')])
   +'<p class="co-note">Calculated with the Mifflin-St Jeor equation. Eating fewer than '+n(min)+' calories a day is not advised without medical supervision. Pregnant and breastfeeding women and people with diabetes need a personal plan.</p>'
   +cta('Need a weight-loss plan with thyroid and blood sugar tests?',IM,'Internal Medicine');
 },
 sleep:function(f){
  var mode=val(f,'mode'),t=val(f,'t');if(!/^\d\d:\d\d$/.test(t))err('t','Choose a time.');
  var p=t.split(':'),base=(+p[0])*60+(+p[1]),fall=15,out=[];
  function fmt(mins){mins=((mins%1440)+1440)%1440;var hh=Math.floor(mins/60),mm=mins%60,pm=hh>=12,h12=hh%12||12;return '<bdi class="n">'+h12+':'+(mm<10?'0':'')+mm+' '+(pm?'pm':'am')+'</bdi>'}
  var cyc=[6,5,4];
  if(mode==='wake'){cyc.forEach(function(c){out.push(row('Go to sleep at '+fmt(base-c*90-fall),n(c)+' cycles · '+n(c*1.5,1)+' hours'))})
   return big('To wake up refreshed at '+fmt(base),'Go to sleep at '+fmt(base-6*90-fall),'or at one of these times')+list(out)+note()}
  cyc.forEach(function(c){out.push(row('Wake up at '+fmt(base+fall+c*90),n(c)+' cycles · '+n(c*1.5,1)+' hours'))});
  return big('If you go to sleep at '+fmt(base),'Wake up at '+fmt(base+fall+6*90),'or at one of these times')+list(out)+note();
  function note(){return '<p class="co-note">A sleep cycle lasts about 90 minutes, and we added 15 minutes for you to fall asleep. Adults need 7–9 hours of sleep a day. Loud snoring or constant sleepiness during the day is a reason to see a doctor.</p>'}
 },
 diabetes:function(f){
  var w=num(f,'w'),hc=num(f,'h'),waist=num(f,'waist'),sex=val(f,'sex');
  if(isNaN(w))err('w',E_W);if(isNaN(hc))err('h',E_H);if(isNaN(waist))err('waist','Enter your waist circumference in centimetres.');
  var b=w/Math.pow(hc/100,2),s=+val(f,'age');
  s+=b<25?0:b<=30?1:3;
  s+=sex==='m'?(waist<94?0:waist<=102?3:4):(waist<80?0:waist<=88?3:4);
  s+=(+val(f,'pa'))+(+val(f,'veg'))+(+val(f,'bp'))+(+val(f,'glu'))+(+val(f,'fam'));
  var lv=s<7?['Low','About 1 in 100','grn']:s<12?['Slightly elevated','About 1 in 25','grn']:s<15?['Moderate','About 1 in 6','amb']:s<21?['High','About 1 in 3','red']:['Very high','About 1 in 2','red'];
  return big('Risk score',n(s)+' out of 26',lv[0]+' risk')+meter(s/26*100,lv[2])
   +'<div class="co-two"><div><small>Chance of developing diabetes within 10 years</small><b>'+lv[1]+'</b></div><div><small>Your body mass index</small><b>'+n(b,1)+'</b></div></div>'
   +'<p class="co-note">This is the FINDRISC test. It is an estimate, not a diagnosis: diabetes is diagnosed with an HbA1c (average blood sugar) or fasting blood sugar test.</p>'
   +(s>=12?cta('Your score calls for an HbA1c test. Book with an internal medicine doctor.',IM,'Internal Medicine'):cta('Keep your weight and activity up, and have your blood sugar tested from time to time.','/en/lab/','Laboratory'));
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
// date pickers stop at today; cycle length defaults to 28 days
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
