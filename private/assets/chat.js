/* Chat assistant: answers only from the site's own data (assets/chat-<lang>.json): approved package prices,
   clinic services, doctors and FAQ answers, with fuzzy Arabic matching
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
  insH:'We work with {n} insurance companies, including:',insMore:'Cover depends on your policy class and the service, so please check with us before your visit.',insAsk:'Check my cover on WhatsApp',tabby:'Instalments are available with Tabby and Tamara.',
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
  insH:'نتعاقد مع {n} شركة تأمين، منها:',insMore:'التغطية تختلف حسب فئة الوثيقة والخدمة، فتأكد منها معنا قبل الزيارة.',insAsk:'تأكد من تغطيتك على واتساب',tabby:'والتقسيط متاح عبر تابي وتمارا.',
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

function hours(){var f=document.createDocumentFragment();var o=isOpen();if(o!==null)f.appendChild(el('p','cb-open'+(o?' on':''),o?(EN?'We are open now.':'نحن مفتوحون الآن.'):(EN?'We are closed now; Friday hours start at 4 pm.':'مغلق الآن، ونفتح يوم الجمعة من 4 مساءً.')));f.appendChild(el('p',null,T.hoursH));f.appendChild(list(D.hours.map(function(h){return {t:h};})));say(f);
  chips([{t:T.book,go:book,pri:true},backChip()]);}
function depts(){var f=document.createDocumentFragment();f.appendChild(el('p',null,T.deptsH));f.appendChild(list(D.depts.map(function(d){return {t:d.name,href:d.url};})));say(f);
  chips([{t:T.book,go:book,pri:true},backChip()]);}
function docs(){say(T.docsH);var has=D.depts.filter(function(d){return D.docs.some(function(x){return x.dept===d.k;});});
  chips(has.map(function(d){return {t:d.name,go:function(){docsIn(d);}};}).concat([{t:T.allDocs,href:D.links.doctors},backChip()]));}
function docsIn(d){var f=document.createDocumentFragment();f.appendChild(el('p',null,T.docsIn+d.name+':'));
  D.docs.filter(function(x){return x.dept===d.k;}).forEach(function(x){var c=el('div','cb-doc');var a=el('a',null,x.name);a.href=x.url;c.appendChild(a);
    c.appendChild(el('small',null,x.title));c.appendChild(el('small',null,T.days+': '+x.days));c.appendChild(el('small',null,T.times+': '+x.hours));f.appendChild(c);});
  say(f);chips([{t:T.book,go:function(){bookDept(d);},pri:true},backChip()]);}
function ins(){var f=document.createDocumentFragment();f.appendChild(el('p',null,T.insH.replace('{n}',D.insurers.length)));f.appendChild(el('p','cb-tags',D.insurers.join(' · ')));
  f.appendChild(el('p',null,T.insMore+' '+T.tabby));say(f);
  chips([{t:T.insAsk,href:waUrl(T.waIns),pri:true,track:function(){track('insurance');}},{t:T.insPage,href:D.links.insurance},backChip()]);}
function pk(){say(T.pkH);if(!D.pk||!D.pk.length){chips([{t:T.pkGo,href:D.links.packages,pri:true},backChip()]);return;}
  var secs=[];D.pk.forEach(function(p){if(secs.indexOf(p.s)<0)secs.push(p.s);});
  chips(secs.map(function(s){return {t:s,go:function(){var l=D.pk.filter(function(p){return p.s===s;}).slice().sort(function(a,b){return parseFloat(a.p.replace(/,/g,''))-parseFloat(b.p.replace(/,/g,''));});showPk(l);}};})
    .concat([{t:T.pkGo,href:D.links.packages},backChip()]));}
function where(){say(T.whereH+D.address);chips([{t:T.maps,href:D.maps},{t:T.call+' '+D.phone,href:'tel:'+D.tel},{t:T.wa+' '+D.waTxt,href:waUrl(''),track:function(){track('contact');}},backChip()]);}
function er(){say(T.erH);chips([{t:T.erCall+' '+D.phone,href:'tel:'+D.tel,pri:true},{t:'997',href:'tel:997'},backChip()]);}

/* ---------- smart answers from the site's own data (prices, services, doctors, FAQ). Nothing leaves the page. ---------- */
function norm(s){return (s||'').toLowerCase().replace(/[ً-ٰٟـ]/g,'').replace(/[أإآٱ]/g,'ا').replace(/ة/g,'ه').replace(/ى/g,'ي').replace(/ؤ/g,'و').replace(/ئ/g,'ي')
  .replace(/[٠-٩]/g,function(d){return String(d.charCodeAt(0)-1632);}).replace(/[^ء-يa-z0-9 ]+/g,' ').replace(/\s+/g,' ').trim();}
/* Saudi / Egyptian everyday words -> the words the site uses */
var SYN={'ضرس':'اسنان','اضراس':'اسنان','سن':'اسنان','سنان':'اسنان','تسوس':'حشو','حشوه':'حشو','عصب':'جذور','تلبيس':'تركيب','جير':'تنظيف','تلميع':'تنظيف','بياض':'تبييض',
  'تحليل':'تحاليل','فحص':'تحاليل','فحوصات':'تحاليل','سكري':'سكر','مختبر':'تحاليل','معمل':'تحاليل','دهون':'كوليسترول','غده':'درقيه','فيتامين':'فيتامين','فيتامينات':'فيتامين','د':'فيتامين','حديد':'حديد','انيميا':'دم',
  'حامل':'حمل','حوامل':'حمل','جنين':'حمل','التراساوند':'سونار','الترا':'سونار','ايكو':'سونار','لولب':'لولب','نظر':'عيون','نظاره':'عيون','عين':'عيون',
  'اذن':'اذن','اذني':'اذن','ودن':'اذن','لوز':'لوزتين','حلق':'حنجره','جيوب':'جيوب','بشره':'بشره','نضاره':'بشره','حبوب':'حب','شباب':'حب','كلف':'تصبغات','نمش':'تصبغات',
  'بوتكس':'بوتوكس','بوتوكس':'بوتوكس','فلر':'فيلر','شفايف':'شفاه','شفه':'شفاه','تساقط':'شعر','صلع':'شعر','بلازما':'بلازما','ليزر':'ليزر','ابط':'ابط','رجل':'ساقين','رجلين':'ساقين',
  'سخونه':'حراره','حمي':'حراره','كحه':'سعال','زكام':'برد','ضغطي':'ضغط','اطفال':'اطفال','طفل':'اطفال','ولد':'اطفال','بنت':'اطفال','نسا':'نساء','ولاده':'نساء','دكتوره':'طبيب','دكتور':'طبيب','دكاتره':'طبيب',
  'اشعه':'اشعه','سيني':'اشعه','عظم':'عظام','ظهر':'ظهر','ركبه':'مفاصل'};
var STOP={},PW={};' كم سعر اسعار بكم بكام تكلفه تكلف السعر هل في فيه عندكم عندك عندي عن من الى على او و ايش وش ابي ابغي ابغا ابغى ودي عايز عاوز محتاج اريد ممكن لو سمحت يا انا لي ما هو هي هذا هذي ده دي كيف متي وين فين مين تسوون تعملون يوجد متوفر موجود كامل بالكامل كله كلها الحين الان the a an of is are do you have for how much what price cost '.split(' ').forEach(function(w){if(w)STOP[w]=1;});
'كم بكم بكام سعر اسعار السعر تكلفه تكلف ريال عرض عروض العروض باقه باقات الباقات خصم price cost offer package'.split(' ').forEach(function(w){PW[w]=1;});
function wantsPrice(n){return n.split(' ').some(function(w){return PW[w];})||/how much/.test(n);}
function toks(s){return norm(s).split(' ').map(function(w){if(w.length>4&&w.indexOf('ال')===0)w=w.slice(2);else if(w.length>3&&/^(وال|بال|لل|فال)/.test(w))w=w.replace(/^(وال|بال|فال|لل)/,'');
    if(w.length>3&&/^[وب]/.test(w)&&!SYN[w])w=w.slice(1);return SYN[w]||w;}).filter(function(w){return w&&!STOP[w]&&!PW[w]&&(w.length>1||/\d/.test(w));});}
function lev1(a,b){if(Math.abs(a.length-b.length)>1)return false;var i=0,j=0,e=0;while(i<a.length&&j<b.length){if(a[i]===b[j]){i++;j++;continue;}if(++e>1)return false;
    if(a.length>b.length)i++;else if(b.length>a.length)j++;else{i++;j++;}}return e+(a.length-i)+(b.length-j)<=1;}
function hitTok(q,w){if(w===q)return 1;if(q.length>=3&&w.length>=3&&(w.indexOf(q)===0||q.indexOf(w)===0))return .8;if(q.length>=4&&w.indexOf(q)>-1)return .6;if(q.length>=4&&lev1(q,w))return .6;return 0;}
function score(qt,text){var wt=toks(text);if(!wt.length||!qt.length)return 0;var s=0;
  qt.forEach(function(q){var b=0;for(var i=0;i<wt.length;i++){var h=hitTok(q,wt[i]);if(h>b)b=h;if(b===1)break;}s+=b;});return s/qt.length;}
var IDX=null;
function index(){if(IDX)return IDX;IDX=[];var dn={};(D.depts||[]).forEach(function(d){dn[d.k]=d;IDX.push({ty:'dept',d:d,tx:d.name});});
  (D.pk||[]).forEach(function(p){IDX.push({ty:'pk',p:p,tx:p.n+' '+p.g+' '+p.s,tx2:(p.t||[]).join(' ')});});
  (D.svc||[]).forEach(function(s){s.l.forEach(function(n){IDX.push({ty:'svc',n:n,d:dn[s.k],tx:n});});});
  (D.pages||[]).forEach(function(p){IDX.push({ty:'page',p:p,d:dn[p.k],tx:p.t});});
  (D.faq||[]).forEach(function(f){IDX.push({ty:'faq',f:f,d:dn[f.k],tx:f.q,tx2:f.a});});
  (D.docs||[]).forEach(function(x){IDX.push({ty:'doc',x:x,d:dn[x.dept],tx:x.name+' '+x.short+' '+x.title});});
  return IDX;}
function missing(qt,text){var wt=toks(text);return qt.filter(function(q){return !wt.some(function(w){return hitTok(q,w)>=.6;});});}
function search(q){var qt=toks(q);if(!qt.length)return [];var r=[];
  index().forEach(function(it){var s=score(qt,it.tx);if(it.tx2){var s2=score(qt,it.tx+' '+it.tx2)*.85;if(s2>s)s=s2;}if(it.ty==='pk')s+=.01;if(s>=.5)r.push({it:it,s:s});});
  r.sort(function(a,b){return b.s-a.s;});return r;}
var SYMPT=/سخون|حراره|حمي|كحه|سعال|زكام|رشح|برد|صداع|دوخه|دوار|اسهال|ترجيع|استفراغ|مغص|الم|وجع|تعبان|مريض|fever|cough|pain|headache|sick/;
var HAVE=/عندكم|يوجد|في عندكم|فيه|متوفر|تسوون|تعملون|تعملوا|بتعملوا|do you|available/;
var ctx={dept:null};
function money(p){return p+(EN?' SAR':' ريال');}
function pkCard(p){var c=el('div','cb-doc cb-pk');var a=el('a',null,p.n+(p.g?' · '+p.g:''));a.href=p.u;c.appendChild(a);
  var pr=el('b','cb-pr',money(p.p));c.appendChild(pr);
  var meta=[p.s];if(p.c)meta.push((EN?'Code ':'كود ')+p.c);if(p.i)meta.push(p.i);c.appendChild(el('small',null,meta.join(' · ')));return c;}
function bookPk(p){var msg=T.waBook+'\n'+(EN?'Package: ':'الباقة: ')+p.n+(p.g?' ('+p.g+')':'')+(p.c?' — '+(EN?'code ':'كود ')+p.c:'')+'\n'+(EN?'Price: ':'السعر: ')+money(p.p);
  return {t:(EN?'Book ':'احجز ')+(p.n.length>30?p.n.slice(0,28).replace(/\s+\S*$/,'')+'…':p.n),href:waUrl(msg),pri:true,track:function(){track('book_package',{package_code:p.c||p.n});}};}
function showPk(list,q){var f=document.createDocumentFragment();
  var miss=q?missing(toks(q),list[0].n+' '+list[0].g+' '+list[0].s+' '+(list[0].t||[]).join(' ')):[];
  if(miss.length){f.appendChild(el('p',null,(EN?'I could not find a published price for “':'لا يوجد سعر منشور لـ«')+miss.join(' ')+(EN?'”. Our team can tell you on WhatsApp. Closest packages:':'» حاليًا، ويسعد فريقنا بإفادتك على واتساب. هذه أقرب الباقات:')));}
  else f.appendChild(el('p',null,list.length>1?(EN?'Here is what I found:':'هذه الباقات والأسعار المتاحة:'):(EN?'Here it is:':'هذه الباقة:')));
  list.slice(0,5).forEach(function(r){f.appendChild(pkCard(r));});
  f.appendChild(el('p','cb-tags',EN?'Prices exclude 15% VAT.':'الأسعار غير شاملة ضريبة القيمة المضافة 15%.'));say(f);
  var ch=miss.length?[{t:EN?'Ask on WhatsApp':'اسأل على واتساب',href:waUrl(T.waQ+q),pri:true,track:function(){track('price_question');}},bookPk(list[0])]:[bookPk(list[0])];if(list[0].u)ch.push({t:(EN?'All ':'كل ')+list[0].s,href:list[0].u});ch.push(backChip());chips(ch);}
function isOpen(){try{var p=new Intl.DateTimeFormat('en-US',{timeZone:'Asia/Riyadh',weekday:'short',hour:'numeric',hour12:false}).formatToParts(new Date());var wd='',h=0;
  p.forEach(function(x){if(x.type==='weekday')wd=x.value;if(x.type==='hour')h=+x.value%24;});return wd!=='Fri'||h>=16;}catch(e){return null;}}
function smart(q){var n=norm(q),r=search(q);if(!r.length)return false;
  var wantPrice=wantsPrice(n),top=r[0];
  var pks=r.filter(function(x){return x.it.ty==='pk'&&x.s>=(wantPrice?Math.max(.6,top.s-.4):top.s-.25);}).map(function(x){return x.it.p;});
  if(wantPrice&&pks.length){showPk(pks,q);return true;}
  if(top.it.ty==='doc'&&top.s>=.8){var dd=top.it.d;if(dd){ctx.dept=dd;}var x=top.it.x;var f=document.createDocumentFragment();var c=el('div','cb-doc');var a=el('a',null,x.name);a.href=x.url;c.appendChild(a);
    c.appendChild(el('small',null,x.title));c.appendChild(el('small',null,T.days+': '+x.days));c.appendChild(el('small',null,T.times+': '+x.hours));f.appendChild(c);say(f);
    chips([{t:T.bookWith+' '+x.short,go:function(){bookDone(dd||{name:''},x);},pri:true},backChip()]);return true;}
  if(top.it.ty==='faq'&&top.s>=.75){say(top.it.f.a);if(top.it.d)ctx.dept=top.it.d;var ch=[];if(top.it.d)ch.push({t:T.book+' · '+top.it.d.name,go:function(){bookDept(top.it.d);},pri:true});
    if(top.it.f.u)ch.push({t:EN?'Details':'التفاصيل',href:top.it.f.u});ch.push(backChip());chips(ch);return true;}
  if(top.it.ty==='pk'){showPk(pks.length?pks:[top.it.p],q);return true;}
  if(top.it.ty==='svc'||top.it.ty==='page'||top.it.ty==='dept'){var d=top.it.d||top.it.d;if(top.it.ty==='dept')d=top.it.d;ctx.dept=d;
    var name=top.it.ty==='svc'?top.it.n:top.it.ty==='page'?top.it.p.t:d.name;
    var msg=(top.it.ty==='dept'?(EN?'Yes, we have ':'نعم، لدينا قسم ')+d.name+'.':(EN?'Yes, ':'نعم، ')+name+(EN?' is available at ':' متوفر في ')+(d?d.name:'')+'.');
    if(wantPrice)msg+=' '+(EN?'The price is set after the doctor\'s assessment; our team will confirm it on WhatsApp.':'السعر يحدده الطبيب بعد الكشف، ويؤكده لك فريقنا على واتساب.');
    var rel=(D.pk||[]).filter(function(p){return score(toks(name),p.n+' '+p.s)>=.6;});
    say(msg);if(rel.length&&!wantPrice){chips([{t:EN?'See related packages':'اعرض الباقات المرتبطة',go:function(){showPk(rel,name);}}]);}
    var docsD=d?(D.docs||[]).filter(function(x){return x.dept===d.k;}):[];
    var ch=[{t:T.book+(d?' · '+d.name:''),go:function(){d?bookDept(d):book();},pri:true}];
    if(wantPrice)ch.push({t:EN?'Ask the price on WhatsApp':'اسأل عن السعر على واتساب',href:waUrl(T.waQ+(EN?'price of ':'سعر ')+name),track:function(){track('price_question');}});
    if(top.it.ty==='page')ch.push({t:EN?'Details':'التفاصيل',href:top.it.p.u});else if(d)ch.push({t:d.name,href:d.url});
    if(docsD.length)ch.push({t:T.docsIn+d.name,go:function(){docsIn(d);}});ch.push(backChip());chips(ch);return true;}
  return false;}

/* typed questions: smart search first, then broad topics; nothing leaves the page */
var KW=[
  [/حجز|احجز|موعد|book|appointment/i,book],
  [/ساع|دوام|مفتوح|متى|وقت|جمع|hour|open|time|friday/i,hours],
  [/طوار|اسعاف|إسعاف|عاجل|emergenc|urgent/i,er],
  [/تأمين|تامين|بوبا|تعاوني|ميدغلف|ملاذ|تقسيط|تابي|تمارا|insur|bupa|tabby|tamara|instal/i,ins],
  [/سعر|اسعار|أسعار|باق|عرض|(^|\s)ب?كم(\s|$)|price|cost|package|offer/i,pk],
  [/دكتور|طبيب|طبيبة|دكتورة|doctor|dr\b/i,docs],
  [/قسم|عياد|تخصص|depart|clinic|special/i,depts],
  [/موقع|مكان|عنوان|وين|فين|خريطة|اتصال|رقم|هاتف|where|location|address|map|phone|call/i,where]
];
function ask(q){q=q.trim();if(!q)return;say(q,'me');var n=norm(q);
  if(/^(السلام|سلام|هلا|اهلا|مرحبا|هاي|صباح|مساء|hi|hello|hey)( .*)?$/.test(n)&&toks(q).length<=2){say(EN?'Hello! Ask me about prices, packages, doctors or services, or pick from the menu.':'أهلًا وسهلًا! اسألني عن أسعار الباقات أو الخدمات أو الأطباء أو مواعيد العمل، أو اختر من القائمة.');menu();return;}
  if(/^(شكرا|مشكور|يعطيك|تسلم|thanks|thank you)/.test(n)){say(EN?'You are welcome. Anything else?':'العفو، في الخدمة دائمًا. هل تحتاج شيئًا آخر؟');menu();return;}
  if(/طوار|اسعاف|عاجل|emergenc|urgent/.test(n)){er();return;}
  if(/مفتوح|فاتحين|شغالين|الحين|الان|open now/.test(n)&&!wantsPrice(n)){hours();return;}
  if(SYMPT.test(n)&&!wantsPrice(n)){var gp=(D.depts||[]).filter(function(d){return d.k==='general-practice';})[0];ctx.dept=gp;
    say(EN?'Sorry you are unwell. Our general practice clinic sees adults and children 24 hours, with lab tests on site. If it is severe or life-threatening, call 997.':'سلامتك. عيادة الطب العام تستقبل الكبار والأطفال على مدار 24 ساعة بدون موعد، والمختبر داخل المجمع. إذا كانت الحالة شديدة أو خطيرة اتصل بالهلال الأحمر على 997.');
    say(T.note);chips([gp?{t:T.book+' · '+gp.name,go:function(){bookDept(gp);},pri:true}:{t:T.book,go:book,pri:true},{t:T.call+' '+D.phone,href:'tel:'+D.tel},{t:T.er,go:er},backChip()]);return;}
  if(/حجز|احجز|موعد|book|appointment/.test(n)){var r=search(q),d=null;for(var i=0;i<r.length&&i<6;i++){if(r[i].it.d){d=r[i].it.d;break;}}
    if(r.length&&r[0].it.ty==='doc'){bookDone(r[0].it.d||{name:''},r[0].it.x);return;}if(d){bookDept(d);return;}if(ctx.dept&&toks(q).length===0){bookDept(ctx.dept);return;}book();return;}
  if(smart(q))return;
  for(var k=0;k<KW.length;k++){if(KW[k][0].test(q)){KW[k][1]();return;}}
  say(T.nf);chips([{t:T.askWa,href:waUrl(T.waQ+q),pri:true,track:function(){track('question');}},{t:T.pk,go:pk},backChip()]);}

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
