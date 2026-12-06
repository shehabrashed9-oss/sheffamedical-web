/* Guided chat assistant: answers only from the site's own data (assets/chat-<lang>.json)
   and hands booking over to WhatsApp. Nothing typed here is stored or sent anywhere. */
(function(){
var EN=document.documentElement.lang==='en',dl=window.dataLayer=window.dataLayer||[];
var still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var T=EN?{
  open:'Chat with our assistant',close:'Close chat',title:'Al Shifa assistant',sub:'Quick answers · booking on WhatsApp',
  hi:'Hello and welcome to Al Shifa Medical Complex. How can we help you?',
  note:'This assistant gives general information only, not medical advice.',
  book:'Book an appointment',hours:'Opening hours',depts:'Departments',docs:'Doctors',ins:'Insurance & instalments',pk:'Packages & prices',where:'Location & contact',er:'Emergency',
  pickDept:'Which department would you like to book?',pickDoc:'Any preferred doctor?',anyDoc:'Any available doctor',
  bookReady:'Your WhatsApp message is ready. Our team will confirm the time with you.',sendWa:'Send on WhatsApp',
  hoursH:'We are open:',deptsH:'Our departments and clinics:',docsH:'Choose a department to see its doctors:',docsIn:'Doctors in ',days:'Days',times:'Hours',profile:'Profile',bookWith:'Book',
  insH:'We work with 21 insurance companies, including:',insMore:'Cover depends on your policy class and the service, so please check with us before your visit.',insAsk:'Check my cover on WhatsApp',tabby:'Instalments are available with Tabby and Tamara.',
  pkH:'Package prices are published with the approved price and the code of each package (VAT not included).',pkGo:'See packages & prices',
  whereH:'We are on ',maps:'Open in Google Maps',call:'Call',wa:'WhatsApp',
  erH:'Our emergency department is open 24 hours. In a life-threatening emergency call the Saudi Red Crescent on 997.',erCall:'Call the clinic',
  back:'Main menu',allDocs:'All doctors',insPage:'Insurance page',ph:'Type a question…',send:'Send',nf:'I could not find an answer to that here. Our team can help you on WhatsApp.',askWa:'Ask on WhatsApp',
  waBook:'Hello, I would like to book an appointment at Al Shifa Medical Complex.',waDept:'Department: ',waDoc:'Doctor: ',waIns:'Hello, I would like to check my insurance cover. Insurance company: ',waQ:'Hello, I have a question: '
}:{
  open:'تحدّث مع المساعد',close:'إغلاق المحادثة',title:'مساعد مجمع الشفاء',sub:'إجابات سريعة · الحجز عبر واتساب',
  hi:'أهلًا بك في مجمع الشفاء الطبي. كيف نقدر نساعدك؟',
  note:'المساعد يقدّم معلومات عامة فقط، ولا يقدّم استشارات طبية.',
  book:'احجز موعدًا',hours:'مواعيد العمل',depts:'الأقسام والعيادات',docs:'الأطباء',ins:'التأمين والتقسيط',pk:'الباقات والأسعار',where:'الموقع والتواصل',er:'الطوارئ',
  pickDept:'في أي قسم تريد الحجز؟',pickDoc:'هل تفضّل طبيبًا معيّنًا؟',anyDoc:'أي طبيب متاح',
  bookReady:'رسالة الحجز جاهزة على واتساب، وسيتواصل معك فريق خدمة العملاء لتأكيد الموعد.',sendWa:'إرسال عبر واتساب',
  hoursH:'مواعيد العمل:',deptsH:'أقسام وعيادات المجمع:',docsH:'اختر القسم لعرض أطبائه:',docsIn:'أطباء ',days:'الأيام',times:'الفترات',profile:'الملف',bookWith:'احجز',
  insH:'نتعاقد مع 21 شركة تأمين، منها:',insMore:'التغطية تختلف حسب فئة الوثيقة والخدمة، فتأكد منها معنا قبل الزيارة.',insAsk:'تأكد من تغطيتك على واتساب',tabby:'والتقسيط متاح عبر تابي وتمارا.',
  pkH:'أسعار الباقات منشورة بالسعر المعتمد وكود كل باقة، وهي غير شاملة ضريبة القيمة المضافة.',pkGo:'عرض الباقات والأسعار',
  whereH:'موقعنا: ',maps:'افتح على خرائط جوجل',call:'اتصال',wa:'واتساب',
  erH:'قسم الطوارئ يعمل على مدار 24 ساعة. في الحالات الخطيرة التي تهدد الحياة اتصل بالهلال الأحمر السعودي على 997.',erCall:'اتصل بالمجمع',
  back:'القائمة الرئيسية',allDocs:'كل الأطباء',insPage:'صفحة التأمين',ph:'اكتب سؤالك…',send:'إرسال',nf:'لم أجد إجابة لهذا السؤال هنا. يسعد فريقنا بمساعدتك على واتساب.',askWa:'اسأل على واتساب',
  waBook:'السلام عليكم، أرغب في حجز موعد في مجمع الشفاء.',waDept:'القسم: ',waDoc:'الطبيب: ',waIns:'السلام عليكم، أرغب في التأكد من تغطية التأمين. شركة التأمين: ',waQ:'السلام عليكم، لدي استفسار: '
};
var D=null,box,log,inp,launch,opener;
function waUrl(t){return 'https://wa.me/'+(D?D.wa:'966545580231')+'?text='+encodeURIComponent(t);}
function el(tag,cls,txt){var e=document.createElement(tag);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;return e;}
function track(sec,extra){var o={event:'contact_click',channel:'whatsapp',page_section:'chatbot',chat_step:sec};for(var k in extra)o[k]=extra[k];dl.push(o);}

function say(text,who){var m=el('div','cb-m '+(who||'bot'));if(typeof text==='string')m.textContent=text;else m.appendChild(text);log.appendChild(m);
  requestAnimationFrame(function(){log.scrollTop=log.scrollHeight;});return m;}
function chips(list){var w=el('div','cb-chips');list.forEach(function(c){var b;
    if(c.href){b=el('a','cb-chip'+(c.pri?' pri':''),c.t);b.href=c.href;if(/^https?:/.test(c.href)){b.target='_blank';b.rel='noopener';}if(c.track)b.addEventListener('click',c.track);}
    else{b=el('button','cb-chip'+(c.pri?' pri':''),c.t);b.type='button';b.addEventListener('click',function(){w.remove();say(c.t,'me');c.go();});}
    w.appendChild(b);});
  log.appendChild(w);requestAnimationFrame(function(){log.scrollTop=log.scrollHeight;});return w;}
function backChip(){return {t:T.back,go:menu};}
function list(items){var u=el('ul','cb-list');items.forEach(function(i){var li=el('li');if(i.href){var a=el('a',null,i.t);a.href=i.href;li.appendChild(a);}else li.textContent=i.t;u.appendChild(li);});return u;}

function menu(){chips([
  {t:T.book,go:book,pri:true},{t:T.hours,go:hours},{t:T.depts,go:depts},{t:T.docs,go:docs},
  {t:T.ins,go:ins},{t:T.pk,go:pk},{t:T.where,go:where},{t:T.er,go:er}]);}

function book(){say(T.pickDept);chips(D.depts.map(function(d){return {t:d.name,go:function(){bookDept(d);}};}).concat([backChip()]));}
function bookDept(d){var ds=D.docs.filter(function(x){return x.dept===d.k;});
  if(!ds.length){bookDone(d,null);return;}
  say(T.pickDoc);chips(ds.map(function(x){return {t:x.short+' · '+x.title,go:function(){bookDone(d,x);}};}).concat([{t:T.anyDoc,go:function(){bookDone(d,null);}},backChip()]));}
function bookDone(d,x){var msg=T.waBook+'\n'+T.waDept+d.name+(x?'\n'+T.waDoc+x.name:'');
  say(T.bookReady);chips([{t:T.sendWa,href:waUrl(msg),pri:true,track:function(){track('book',{department:d.name});}},backChip()]);}

function hours(){var f=document.createDocumentFragment();f.appendChild(el('p',null,T.hoursH));f.appendChild(list(D.hours.map(function(h){return {t:h};})));say(f);
  chips([{t:T.book,go:book,pri:true},backChip()]);}
function depts(){var f=document.createDocumentFragment();f.appendChild(el('p',null,T.deptsH));f.appendChild(list(D.depts.map(function(d){return {t:d.name,href:d.url};})));say(f);
  chips([{t:T.book,go:book,pri:true},backChip()]);}
function docs(){say(T.docsH);var has=D.depts.filter(function(d){return D.docs.some(function(x){return x.dept===d.k;});});
  chips(has.map(function(d){return {t:d.name,go:function(){docsIn(d);}};}).concat([{t:T.allDocs,href:D.links.doctors},backChip()]));}
function docsIn(d){var f=document.createDocumentFragment();f.appendChild(el('p',null,T.docsIn+d.name+':'));
  D.docs.filter(function(x){return x.dept===d.k;}).forEach(function(x){var c=el('div','cb-doc');var a=el('a',null,x.name);a.href=x.url;c.appendChild(a);
    c.appendChild(el('small',null,x.title));c.appendChild(el('small',null,T.days+': '+x.days));c.appendChild(el('small',null,T.times+': '+x.hours));f.appendChild(c);});
  say(f);chips([{t:T.book,go:function(){bookDept(d);},pri:true},backChip()]);}
function ins(){var f=document.createDocumentFragment();f.appendChild(el('p',null,T.insH));f.appendChild(el('p','cb-tags',D.insurers.join(' · ')));
  f.appendChild(el('p',null,T.insMore+' '+T.tabby));say(f);
  chips([{t:T.insAsk,href:waUrl(T.waIns),pri:true,track:function(){track('insurance');}},{t:T.insPage,href:D.links.insurance},backChip()]);}
function pk(){say(T.pkH);chips([{t:T.pkGo,href:D.links.packages,pri:true},backChip()]);}
function where(){say(T.whereH+D.address);chips([{t:T.maps,href:D.maps},{t:T.call+' '+D.phone,href:'tel:'+D.tel},{t:T.wa+' '+D.waTxt,href:waUrl(''),track:function(){track('contact');}},backChip()]);}
function er(){say(T.erH);chips([{t:T.erCall+' '+D.phone,href:'tel:'+D.tel,pri:true},{t:'997',href:'tel:997'},backChip()]);}

/* typed questions: match keywords to a topic; nothing leaves the page */
var KW=[
  [/حجز|احجز|موعد|book|appointment/i,book],
  [/ساع|دوام|مفتوح|متى|وقت|جمع|hour|open|time|friday/i,hours],
  [/طوار|اسعاف|إسعاف|عاجل|emergenc|urgent/i,er],
  [/تأمين|تامين|بوبا|تعاوني|ميدغلف|ملاذ|تقسيط|تابي|تمارا|insur|bupa|tabby|tamara|instal/i,ins],
  [/سعر|اسعار|أسعار|باق|عرض|كم|price|cost|package|offer/i,pk],
  [/دكتور|طبيب|طبيبة|دكتورة|doctor|dr\b/i,docs],
  [/قسم|عياد|تخصص|depart|clinic|special/i,depts],
  [/موقع|مكان|عنوان|وين|فين|خريطة|اتصال|رقم|هاتف|where|location|address|map|phone|call/i,where]
];
function ask(q){q=q.trim();if(!q)return;say(q,'me');
  for(var i=0;i<KW.length;i++){if(KW[i][0].test(q)){KW[i][1]();return;}}
  var hit=D.depts.filter(function(d){return q.indexOf(d.name)>-1||d.name.indexOf(q)>-1;})[0];if(hit){docsIn(hit);return;}
  say(T.nf);chips([{t:T.askWa,href:waUrl(T.waQ+q),pri:true,track:function(){track('question');}},backChip()]);}

function build(){
  box=el('div','cb');box.id='cb-panel';box.setAttribute('role','dialog');box.setAttribute('aria-modal','false');box.setAttribute('aria-labelledby','cb-t');box.hidden=true;
  var hd=el('div','cb-hd');var tt=el('div');var h=el('p','cb-t',T.title);h.id='cb-t';tt.appendChild(h);tt.appendChild(el('small',null,T.sub));hd.appendChild(tt);
  var x=el('button','cb-x');x.type='button';x.setAttribute('aria-label',T.close);x.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>';x.addEventListener('click',function(){toggle(false);});hd.appendChild(x);
  log=el('div','cb-log');log.setAttribute('role','log');log.setAttribute('aria-live','polite');
  var f=el('form','cb-f');inp=el('input');inp.type='text';inp.placeholder=T.ph;inp.setAttribute('aria-label',T.ph);inp.autocomplete='off';inp.maxLength=200;
  var s=el('button','cb-s');s.type='submit';s.setAttribute('aria-label',T.send);s.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12l16-8-6 16-2-6z"/></svg>';
  f.appendChild(inp);f.appendChild(s);f.addEventListener('submit',function(e){e.preventDefault();var v=inp.value;inp.value='';if(D)ask(v);});
  box.appendChild(hd);box.appendChild(log);box.appendChild(el('p','cb-note',T.note));box.appendChild(f);document.body.appendChild(box);
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!box.hidden)toggle(false);});
}
function start(){say(T.hi);menu();}
function load(cb){if(D){cb();return;}
  var v=(document.querySelector('script[src*="chat.js"]')||{}).src||'';v=(v.split('v=')[1]||'');
  fetch((document.querySelector('script[src*="chat.js"]')||{src:''}).src.replace(/chat\.js.*$/,'')+'chat-'+(EN?'en':'ar')+'.json?v='+v).then(function(r){return r.json();}).then(function(j){D=j;cb();})
    .catch(function(){D={wa:'966545580231'};say(T.nf);chips([{t:T.askWa,href:waUrl(''),pri:true}]);});}
function toggle(o){if(!box)build();box.hidden=!o;launch.setAttribute('aria-expanded',o?'true':'false');document.documentElement.classList.toggle('cb-on',o);
  if(o){opener=document.activeElement;if(!log.childNodes.length)load(start);setTimeout(function(){(box.querySelector('.cb-chip')||inp).focus({preventScroll:true});},still?0:180);dl.push({event:'chatbot_open'});}
  else if(opener&&opener.focus){opener.focus();}}

launch=el('button','cb-launch');launch.type='button';launch.setAttribute('aria-controls','cb-panel');launch.setAttribute('aria-expanded','false');launch.setAttribute('aria-label',T.open);
launch.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5h16v11H9l-5 4z"/><circle cx="9" cy="10.5" r="1"/><circle cx="12" cy="10.5" r="1"/><circle cx="15" cy="10.5" r="1"/></svg><span>'+(EN?'Assistant':'المساعد')+'</span>';
launch.addEventListener('click',function(){toggle(!box||box.hidden);});
document.body.appendChild(launch);
document.addEventListener('click',function(e){var b=e.target.closest('[data-chat-open]');if(b){e.preventDefault();toggle(true);}});
})();
