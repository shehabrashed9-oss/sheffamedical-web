# -*- coding: utf-8 -*-
"""Builds /v2/: a new home page in the Roveia-style layout (floating pill nav, rounded hero panel that darkens on scroll,
sticky department showcase, stacked package cards, horizontal service rail, dark 3-step panel, drifting review cards,
FAQ, blue-wave call to action). Uses only the real site data from content.py / build.py. Run from the repo root:
    PYTHONIOENCODING=utf-8 python _src/build_v2.py
Writes only /v2/index.html (noindex, not in the sitemap). Styles: assets/v2.css, script: assets/v2.js.
"""
import html, json, re, sys
from pathlib import Path

SRC = Path(__file__).resolve().parent
sys.path.insert(0, str(SRC))
import build  # noqa: E402  (has a __main__ guard; importing builds nothing)
import privacy  # noqa: E402
from build import E, ic, sar, wa_link, DOC, ROOT, GTM, PKG, PKGINFO, SVC, doc_av  # noqa: E402
from content import (DEPTS, DEPT_ORDER, PHONE, PHONE_TEL, WA_TXT, EMAIL, ADDRESS, MAPS, HOURS, HOURS_CLINICS,  # noqa: E402
                     INSURERS, NINS, REVIEWS, SOCIAL, MAP_EMBED, WA, FAQ_BOOK, FAQ_INS, FAQ_TABBY, FAQ_WHERE, FAQ_VAT)

V = build.V + '-v2p'  # bump the suffix when v2.css or v2.js change
WA_I = '<i class="br" aria-hidden="true">&#xf1d2;</i>'
BOOK = wa_link('السلام عليكم، أرغب في حجز موعد في مجمع الشفاء.')


def arrow():
    return '<span class="ar" aria-hidden="true">' + ic('left') + '</span>'


MOON = '<svg class="mo" viewBox="0 0 24 24" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>'
SUN = ('<svg class="su" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.5"/><path d="M12 1.5v2.5M12 20v2.5M1.5 12H4M20 12h2.5'
       'M4.6 4.6l1.8 1.8M17.6 17.6l1.8 1.8M4.6 19.4l1.8-1.8M17.6 6.4l1.8-1.8"/></svg>')
MAIN = [('/departments/', 'الأقسام'), ('/doctors/', 'الأطباء'), ('/v2/offers/', 'العروض'), ('/packages/', 'الباقات والأسعار'),
        ('/insurance/', 'التأمين'), ('/contact/', 'تواصل معنا')]
MORE = [('/about/', 'من نحن'), ('/corporate/', 'خدمات الشركات'), ('/labor-checks/', 'فحوصات العمالة والرخص'),
        ('/e-services/', 'الخدمات الإلكترونية'), ('/tools/', 'الحاسبات الطبية'), ('/articles/', 'مقالات طبية'),
        ('/faq/', 'الأسئلة الشائعة'), ('/careers/', 'الوظائف'), ('/feedback/', 'الشكاوى والاقتراحات')]


def prefs():
    """Language switch and dark-mode toggle: in the top bar on desktop, at the foot of the mobile drawer."""
    return (f'<div class="nv-pf"><div class="nv-lang" role="group" aria-label="اللغة"><span aria-current="true">عربي</span>'
            f'<a href="/en/" hreflang="en" lang="en">English</a></div>'
            f'<button type="button" class="nv-th" data-theme-toggle aria-pressed="false">{MOON}{SUN}<span>الوضع الليلي</span></button></div>')


def nav(cur=''):
    def link(u, t):
        return f'<a href="{u}"{" aria-current=\"page\"" if u == cur else ""}>{E(t)}</a>'
    a = ''.join(link(u, t) for u, t in MAIN)
    more = ''.join(link(u, t) for u, t in MORE)
    return (f'<header class="nv" data-nv><a class="nv-lg" href="/v2/" aria-label="مجمع الشفاء – الرئيسية"><img src="/assets/logo.svg" alt="مجمع الشفاء" width="96" height="40"></a>'
            f'<nav class="nv-l" aria-label="القائمة الرئيسية">{a}'
            f'<div class="nv-mr"><button type="button" class="nv-mb" aria-expanded="false" aria-controls="nvmore">المزيد <i aria-hidden="true"></i></button>'
            f'<div class="nv-mp" id="nvmore" hidden><div class="nv-mg">{more}</div></div></div></nav>'
            f'<div class="nv-tp">{prefs()}</div>'
            f'<a class="nv-cta" href="{BOOK}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="v2_nav">احجز الآن {arrow()}</a>'
            f'<button class="nv-m" type="button" aria-expanded="false" aria-controls="nvd" aria-label="القائمة"><span></span><span></span></button>'
            f'<div class="nv-d" id="nvd" hidden>{a}<details class="nv-dm"><summary>المزيد</summary>{more}</details>{prefs()}'
            f'<a class="nv-cta" href="{BOOK}" target="_blank" rel="noopener">احجز عبر واتساب {arrow()}</a></div></header>')


def hero():
    def logo(k):
        return next((f'{k}.{x}' for x in ('svg', 'webp', 'png') if (ROOT / 'assets' / 'insurers' / f'{k}.{x}').exists()), None)
    li = [(logo(k), n) for k, n, _ in INSURERS if logo(k)]
    ins = ''.join(f'<li><img src="/assets/insurers/{f}?v={build.V}" alt="{E(n)}" width="96" height="40" loading="lazy"></li>' for f, n in li)
    ins += ''.join(f'<li aria-hidden="true"><img src="/assets/insurers/{f}?v={build.V}" alt="" width="96" height="40" loading="lazy"></li>' for f, n in li)
    return f'''<section class="hx" data-hero aria-labelledby="h1"><div class="hx-p">
<div class="wv wv-h" data-scale=".7" aria-hidden="true"></div><div class="hx-bg" aria-hidden="true"><picture><source media="(max-width:700px)" srcset="/packages/img/building-dusk-s.webp"><img src="/packages/img/building-dusk.webp" alt="" width="900" height="1612" loading="lazy" decoding="async"></picture></div>
<h1 id="h1">رعاية <em>طبية متكاملة</em><br>في مكان واحد بينبع</h1>
<div class="hx-g">
<div class="hx-st"><span class="hx-ic" aria-hidden="true">{ic("clock")}</span><b class="n">24</b><span>ساعة</span><small>السبت – الخميس · طب عام وطوارئ ومختبر وأشعة</small></div>
<div class="hx-mid"><figure class="hx-im"><img class="a" src="/packages/img/gp.webp" alt="طبيب عام يفحص مراجعًا في مجمع الشفاء" width="900" height="1612" fetchpriority="high"></figure><div class="hx-cb"><span>منشأة صحية معتمدة من</span><img src="/assets/brands/cbahi-t.webp" alt="المركز السعودي لاعتماد المنشآت الصحية (سباهي)" width="420" height="137" decoding="async"></div></div>
<div class="hx-sd"><p>{len(DEPT_ORDER)} قسمًا وعيادة، و{len(DOC)} طبيبًا وطبيبة، وأسعار باقات منشورة قبل زيارتك.</p>
<a class="pill" href="/e-services/" data-book data-sec="v2_hero">احجز موعدك {arrow()}</a></div>
</div>
<div class="hx-ins"><span>نتعاقد مع {NINS} شركة تأمين، منها:</span><div class="hx-mq"><ul>{ins}</ul></div></div>
</div></section>'''


def showcase():
    n = len(DEPT_ORDER)
    names = ''.join(f'<li data-i="{i}"><a href="/{s}/">{E(DEPTS[s]["name"])}</a></li>' for i, s in enumerate(DEPT_ORDER))
    bgs, cards = '', ''
    for i, s in enumerate(DEPT_ORDER):
        d = DEPTS[s]
        bgs += f'<img data-i="{i}" src="/packages/img/{d["photo"]}.webp" alt="" width="900" height="1612" loading="lazy">'
        groups = list(SVC.get(d['name'], {}))[:4] if d['name'] in SVC else []
        if s == 'labor-checks':
            groups = list(SVC.get('الفحوصات الطبية للعمالة والرخص', {}))[:4]
        chips = ''.join(f'<li>{E(g)}</li>' for g in groups)
        nd = sum(1 for x in DOC.values() if x['dept'] == s)
        meta = ('24 ساعة · السبت–الخميس' if d['h24'] else 'صباحي ومسائي') + (f' · {nd} {"طبيب" if nd < 3 else "أطباء"}' if nd else '')
        cards += (f'<div class="sc-c" data-i="{i}"><p class="sc-m">{E(meta)}</p><h3>{E(d["name"])}</h3>'
                  f'{f"<ul class=chips>{chips}</ul>" if chips else ""}<p>{E(d.get("desc", ""))}</p>'
                  f'<a class="lk" href="/{s}/">تفاصيل القسم {arrow()}</a></div>')
    return f'''<section class="sc" data-show style="--n:{n}" aria-labelledby="sc-h"><div class="sc-s">
<div class="sc-bg" aria-hidden="true">{bgs}</div>
<h2 id="sc-h" class="sc-k">أقسامنا وعياداتنا</h2>
<ol class="sc-l">{names}</ol>
<div class="sc-d">{cards}</div>
</div></section>'''


def stack():
    out = ''
    for i, k in enumerate(PKG):
        title, photo = PKG[k]
        cnt, mn = PKGINFO[k]
        price = f'<span class="st-pr">يبدأ من <bdi class="n">{mn}</bdi> {sar()}</span>' if mn else ''
        out += (f'<a class="stk" href="/packages/{k}/" style="--i:{i}"><img src="/packages/img/{photo}.webp" alt="" width="900" height="1612" loading="lazy">'
                f'<span class="stk-t"><b>{E(title)}</b><small>{E(cnt)}</small>{price}<span class="lk">شاهد الباقات {arrow()}</span></span></a>')
    return f'''<section class="sk" aria-labelledby="sk-h"><div class="wrap"><h2 id="sk-h" class="tt">الباقات <em>بأسعار واضحة</em></h2>
<p class="sub">السعر المعتمد وكود كل باقة منشوران قبل زيارتك. الأسعار غير شاملة ضريبة القيمة المضافة <bdi class="n" dir="ltr">15%</bdi>.</p>
<div class="stks">{out}</div></div></section>'''


SERV = [  # (3d icon, title, chips, line, link)
    ('tube', 'المختبر', ['صورة الدم', 'السكر', 'الغدة الدرقية', 'الفيتامينات'], 'مختبر يعمل 24 ساعة من السبت إلى الخميس، وباقات تحاليل بالسعر والكود.', '/lab/'),
    ('xray', 'الأشعة', ['الأشعة السينية', 'السونار', 'الأشعة بالصبغة'], 'أشعة وسونار 24 ساعة من السبت إلى الخميس في نفس المجمع.', '/radiology/'),
    ('tooth', 'الأسنان', ['التنظيف', 'الحشوات', 'علاج العصب', 'أسنان الأطفال'], 'تنظيف الجير والحشوات والخلع وعلاج أسنان الأطفال.', '/dental/'),
    ('laser', 'الليزر والتجميل', ['ليزر النساء', 'ليزر الرجال', 'البوتوكس', 'الفيلر'], 'ليزر إزالة الشعر والبوتوكس والفيلر وجلسات النضارة.', '/dermatology/'),
    ('eye', 'العيون', ['قياس النظر', 'ضغط العين', 'العدسات اللاصقة'], 'كشف وفحوصات العيون والعدسات اللاصقة.', '/ophthalmology/'),
    ('stroller', 'النساء والولادة', ['متابعة الحمل', 'السونار', 'تأخر الحمل'], 'متابعة الحمل والسونار ووسائل منع الحمل.', '/obgyn/'),
    ('stethoscope', 'الطب العام والطوارئ', ['الكشف', 'المحاليل', 'البخار', 'تخطيط القلب'], 'طبيب عام وطوارئ 24 ساعة من السبت إلى الخميس للكبار والأطفال.', '/general-practice/'),
    ('clipboard', 'فحوصات العمالة والرخص', ['الإقامة', 'البلدية', 'رخصة القيادة'], 'الفحوصات الطبية للعمالة ورخص القيادة.', '/labor-checks/'),
]


def services():
    cards = ''.join(f'<a class="sv" href="{u}"><span class="sv-i"><img src="/assets/3d/{i}.webp" alt="" width="200" height="200" loading="lazy"></span>'
                    f'<b>{E(t)}</b><ul class="chips">{"".join(f"<li>{E(c)}</li>" for c in ch)}</ul><p>{E(p)}</p></a>' for i, t, ch, p, u in SERV)
    return f'''<section class="hz" data-hz aria-labelledby="hz-h"><div class="hz-s"><div class="wrap"><div class="row"><h2 id="hz-h" class="tt sm">خدماتنا</h2><a class="lk" href="/departments/">كل الأقسام {arrow()}</a></div></div>
<div class="hz-v"><div class="hz-t">{cards}</div></div></div></section>'''


def doctors():
    cards = ''
    for d in DOC.values():
        yrs = d['x'].get('years', '')
        cards += (f'<a class="dr" href="/doctors/{d["slug"]}/"><span class="dr-p">{doc_av(d)}</span><b>{E(d["name"])}</b>'
                  f'<small>{E(d["title"])}</small>{f"<span class=dr-y>{E(yrs)} من الخبرة</span>" if yrs else ""}</a>')
    return f'''<section class="drs" data-drs aria-labelledby="dr-h"><div class="drs-s"><div class="wrap"><div class="row"><h2 id="dr-h" class="tt sm">أطباء المجمع</h2>
<a class="lk" href="/doctors/">كل الأطباء {arrow()}</a></div></div><div class="drs-v"><div class="drs-t">{cards}</div></div><div class="wv wv-g" data-color="#60A146" data-scale=".6" aria-hidden="true"></div></div></section>'''


def steps():
    st = [('اختر القسم أو الطبيب', 'تصفّح الأقسام والأطباء والباقات وأسعارها قبل زيارتك.'),
          ('تواصل معنا', f'احجز عبر واتساب <bdi class="n" dir="ltr">{WA_TXT}</bdi> أو اتصل على <bdi class="n" dir="ltr">{PHONE}</bdi>'),
          ('احضر موعدك', 'الطب العام والطوارئ والمختبر والأشعة 24 ساعة من السبت إلى الخميس، والعيادات صباحًا ومساءً.')]
    li = ''.join(f'<li><span class="sp-n">الخطوة {i + 1}</span><h3>{E(t)}</h3><p>{p}</p></li>' for i, (t, p) in enumerate(st))
    fl = ''.join(f'<img class="fl f{i}" src="/assets/3d/{n}.webp" alt="" width="160" height="160" loading="lazy">' for i, n in enumerate(['capsule', 'stethoscope', 'heart', 'tube', 'drop']))
    return f'''<section class="sp" aria-labelledby="sp-h"><div class="sp-p"><div class="sp-fl" aria-hidden="true">{fl}</div>
<div class="sp-h"><h2 id="sp-h">احجز موعدك<br>في 3 خطوات</h2><a class="pill wh" href="{BOOK}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="v2_steps">{WA_I} احجز عبر واتساب</a></div>
<ol class="sp-l">{li}</ol></div></section>'''


def reviews():
    cards = ''
    for i, (n, w, t, ta) in enumerate(REVIEWS):
        cards += (f'<figure class="rq" style="--r:{(-4, 3, -2, 5, -3)[i % 5]}deg"><span class="q" aria-hidden="true">&#8221;</span><blockquote>{E(ta)}</blockquote>'
                  f'<figcaption>— <bdi>{E(n)}</bdi> · {E(w)} · خرائط جوجل</figcaption></figure>')
    return f'''<section class="rv2" aria-labelledby="rv-h"><div class="rv-c"><h2 id="rv-h" class="tt">ماذا يقول<br><em>مراجعونا</em></h2>
<a class="grate" href="{MAPS}" target="_blank" rel="noopener"><b class="n">4.4</b> من 5 · بناءً على 941 تقييمًا على جوجل</a></div>
<div class="rv-t" aria-label="تقييمات جوجل"><div class="rv-r">{cards}{cards.replace("<figure ", "<figure aria-hidden=\"true\" ")}</div></div></section>'''


def faq():
    items = [FAQ_BOOK, ('ما مواعيد عمل المجمع؟', 'الطب العام والطوارئ والمختبر والأشعة تعمل 24 ساعة من السبت إلى الخميس، ويوم الجمعة من 4 مساءً إلى 12 منتصف الليل.'),
             FAQ_INS, FAQ_TABBY, FAQ_WHERE, FAQ_VAT]
    q = ''.join(f'<details><summary>{E(a)}<span class="qa" aria-hidden="true">{ic("left")}</span></summary><p>{E(b)}</p></details>' for a, b in items)
    ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': a, 'acceptedAnswer': {'@type': 'Answer', 'text': b}} for a, b in items]}
    return f'''<section class="fq" aria-labelledby="fq-h"><div class="wrap fq-g"><h2 id="fq-h" class="tt">الأسئلة<br>الشائعة</h2><div class="fq-l">{q}</div></div></section>''', ld


def cta():
    return f'''<section class="ct" aria-labelledby="ct-h"><div class="wrap"><h2 id="ct-h" class="tt">صحتك تبدأ<br>من هنا</h2>
<p class="sub">{E(ADDRESS)} · 24 ساعة من السبت إلى الخميس</p>
<div class="ct-b"><a class="pill" href="{BOOK}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="v2_cta">{WA_I} احجز عبر واتساب</a>
<a class="pill gh" href="tel:{PHONE_TEL}" data-ch="phone" data-sec="v2_cta">{ic("phone")} <bdi class="n">{PHONE}</bdi></a></div></div>
<div class="wv" aria-hidden="true"></div></section>'''


def footer():
    hrs = ''.join(f'<li><span>{E(a)}</span> <b class="n">{E(b)}</b></li>' for a, b in HOURS)
    soc = ''.join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="{l}"><i class="br" aria-hidden="true">{g}</i></a>' for c, u, g, l in SOCIAL)
    return f'''<footer class="fo"><div class="wrap fo-g">
<div><img src="/assets/logo.svg" alt="مجمع الشفاء" width="120" height="50"><p>مجمع الشفاء الكامل الطبي العام<br>{E(ADDRESS)}</p><div class="fo-cb"><span>منشأة صحية معتمدة من</span><img src="/assets/brands/cbahi.webp" alt="المركز السعودي لاعتماد المنشآت الصحية (سباهي)" width="208" height="70" loading="lazy" decoding="async"></div><div class="fo-s">{soc}</div></div>
<div><b>تواصل</b><a href="tel:{PHONE_TEL}"><bdi class="n">{PHONE}</bdi></a><a href="{BOOK}" target="_blank" rel="noopener">واتساب <bdi class="n">{WA_TXT}</bdi></a><a href="mailto:{EMAIL}">{EMAIL}</a><a href="{MAPS}" target="_blank" rel="noopener">الموقع على الخريطة</a></div>
<div><b>ساعات العمل</b><ul>{hrs}</ul><small>{E(HOURS_CLINICS)}</small></div>
<div><b>روابط</b><a href="/departments/">الأقسام</a><a href="/doctors/">الأطباء</a><a href="/packages/">الباقات والأسعار</a><a href="/insurance/">التأمين</a><a href="/articles/">المقالات</a></div>
</div><p class="wrap fo-c"><span>© 2026 مجمع الشفاء الكامل الطبي العام. جميع الحقوق محفوظة.</span>{privacy.footer_links('ar')}<span class="fo-dev">تصميم وتطوير <a href="https://hybridspro.com/" target="_blank" rel="noopener">hybridspro</a></span></p></footer>'''


def booking():
    """Dark panel with floating 3D objects (same look as the steps panel): request form that opens a ready WhatsApp message."""
    docs = {DEPTS[k]['name']: [d['name'] for d in DOC.values() if d['dept'] == k] for k in DEPT_ORDER}
    opts = ''.join(f'<option>{E(DEPTS[k]["name"])}</option>' for k in DEPT_ORDER)
    fl = ''.join(f'<img class="fl f{i}" src="/assets/3d/{n}.webp" alt="" width="160" height="160" loading="lazy">' for i, n in enumerate(['heart', 'drop', 'tube', 'capsule', 'stethoscope']))
    hrs = ' · '.join(f'{a}: {b}' for a, b in HOURS)
    return f'''<section class="bk" id="book" aria-labelledby="bk-h"><div class="bk-p"><div class="sp-fl" aria-hidden="true">{fl}</div>
<div class="bk-s"><span class="bk-k">استفسار</span><h2 id="bk-h">استفسر<br>في دقيقة</h2>
<p>اكتب بياناتك واضغط إرسال، فتُفتح لك رسالة واتساب جاهزة إلى خدمة العملاء، ويتواصلون معك لتأكيد الموعد.</p>
<ul><li>{ic("phone")}<span>اتصال: <a href="tel:{PHONE_TEL}" data-ch="phone" data-sec="v2_booking"><bdi class="n">{PHONE}</bdi></a></span></li>
<li>{WA_I}<span>واتساب: <a href="{BOOK}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="v2_booking"><bdi class="n">{WA_TXT}</bdi></a></span></li>
<li>{ic("clock")}<span class="n">{E(hrs)}</span></li>
<li>{ic("shield")}<span>نقبل التأمين الطبي، والتقسيط متاح عبر تابي وتمارا</span></li></ul></div>
<form class="bf2" method="post" novalidate data-wa="{WA}" data-docs="{E(json.dumps(docs, ensure_ascii=False))}">
<div class="fd h"><label for="bf-name">الاسم</label><input id="bf-name" name="name" autocomplete="name" required></div>
<div class="fd h"><label for="bf-tel">رقم الجوال</label><input id="bf-tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" dir="ltr" style="text-align:right" placeholder="05xxxxxxxx" required></div>
<div class="fd h"><label for="bf-dept">القسم</label><select id="bf-dept" name="dept" required><option value="">اختر القسم</option>{opts}</select></div>
<div class="fd h"><label for="bf-doc">الطبيب <em>(اختياري)</em></label><select id="bf-doc" name="doctor"></select></div>
<div class="fd h"><label for="bf-day">اليوم المناسب <em>(اختياري)</em></label><input id="bf-day" name="day" type="date"></div>
<div class="fd h"><span class="lb">الفترة <em>(اختياري)</em></span><div class="sg" role="radiogroup" aria-label="الفترة"><label><input type="radio" name="period" value="صباحًا"><span>صباحًا</span></label><label><input type="radio" name="period" value="مساءً"><span>مساءً</span></label></div></div>
<div class="fd"><span class="lb">طريقة الدفع <em>(اختياري)</em></span><div class="sg" role="radiogroup" aria-label="طريقة الدفع"><label><input type="radio" name="pay" value="كاش"><span>كاش</span></label><label><input type="radio" name="pay" value="تأمين"><span>تأمين</span></label></div></div>
<div class="fd"><label for="bf-notes">ملاحظات <em>(اختياري)</em></label><textarea id="bf-notes" name="notes" rows="3"></textarea></div>
<p class="er" role="alert">اكتب الاسم ورقم الجوال واختر القسم لإكمال الطلب.</p>
<div class="fd">{privacy.agree('ar', 'bf2')}</div>
<p class="er" data-agree-err role="alert">{privacy.agree_msg('ar')}</p>
<button class="pill bk-go" type="submit">{WA_I} أرسل الطلب على واتساب</button>
</form></div></section>'''


def contact():
    """Map in a rounded panel next to stacked contact cards."""
    hrs = ''.join(f'<li><span>{E(a)}</span> <b class="n">{E(b)}</b></li>' for a, b in HOURS)
    soc = ''.join(f'<a href="{u}" target="_blank" rel="noopener" data-ch="{c}" data-sec="v2_contact" aria-label="{l}"><i class="br" aria-hidden="true">{g}</i></a>' for c, u, g, l in SOCIAL)
    return f'''<section class="co" aria-labelledby="co-h"><div class="wrap"><div class="co-h"><h2 id="co-h" class="tt sm">تواصل معنا مباشرة</h2>
<p class="sub">يسعدنا الرد على استفساراتكم وترتيب مواعيدكم.</p></div>
<div class="co-g"><div class="co-l">
<a class="cc" href="{MAPS}" target="_blank" rel="noopener"><span class="cc-i">{ic("pin")}</span><span><b>الموقع</b><span>{E(ADDRESS)}</span></span>{arrow()}</a>
<a class="cc" href="tel:{PHONE_TEL}" data-ch="phone" data-sec="v2_contact"><span class="cc-i">{ic("phone")}</span><span><b>الاتصال المباشر</b><bdi class="n">{PHONE}</bdi></span>{arrow()}</a>
<a class="cc" href="{BOOK}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="v2_contact"><span class="cc-i wa">{WA_I}</span><span><b>محادثة واتساب</b><bdi class="n">{WA_TXT}</bdi></span>{arrow()}</a>
<div class="cc"><span class="cc-i">{ic("clock")}</span><span><b>ساعات العمل</b><ul>{hrs}</ul><small>{E(HOURS_CLINICS)}</small></span></div>
<div class="cc"><span class="cc-i">{ic("users")}</span><span><b>تابعنا</b><span class="cc-s">{soc}</span></span></div></div>
<div class="co-m">{build.map_ph()}
<a class="co-o" href="{MAPS}" target="_blank" rel="noopener">{ic("pin")} افتح في خرائط جوجل</a></div></div></div></section>'''


# /v2/ does not load site.css: the consent banner styles are copied in from the privacy block at the end of site.css
_css = (ROOT / 'assets' / 'site.css').read_text(encoding='utf-8')
CK_CSS = re.sub(r'\s*\n\s*', '', _css[_css.index('/* ---- privacy'):])


def page(title, body, cur='', ld=None, desc=''):
    ldj = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(",", ":"))}</script>' if ld else ''
    return f'''<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title>
{f'<meta name="description" content="{E(desc)}">' if desc else ''}
<meta name="robots" content="noindex,nofollow">
<meta name="theme-color" content="#FFFFFF">
<script>try{{if(localStorage.getItem('theme')=='dark')document.documentElement.dataset.theme='dark'}}catch(e){{}}</script>
<link rel="icon" href="/assets/favicon.png">
<link rel="preload" href="/fonts/tajawal-ar-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/chat.css?v={V}">
<link rel="stylesheet" href="/assets/v2.css?v={V}">
{GTM}
<style>{CK_CSS}</style>
{ldj}
</head>
<body>
{nav(cur)}
<main id="main">{body}</main>
{footer()}
<script src="/assets/v2.js?v={V}" defer></script>
<script src="/assets/chat.js?v={V}" defer></script>
{privacy.banner('ar')}
<script src="/assets/consent.js?v={V}" defer></script>
</body>
</html>
'''


def write(rel, doc):
    out = ROOT / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(re.sub(r'\n{2,}', '\n', doc), encoding='utf-8')
    print(rel, 'written')


# ---- offers: every package card that carries an offer badge, read from the approved sources (_src/data/packages_src)
OFFER_SECS = ['lab', 'obgyn', 'dental', 'eyes', 'ent']
LISTS = [('/offers/laser/', 'عروض الليزر', 'أسعار جلسات الليزر وباقات 3 و5 جلسات'), ('/packages/skin/', None, None),
         ('/packages/hair/', None, None), ('/packages/filler/', None, None)]


def read_offers(sec):
    h = (build.PKSRC / f'{sec}.html').read_text(encoding='utf-8')
    out = []
    for m in re.finditer(r'<article class="pk">(.*?)</article>', h, re.S):
        a = m.group(1)
        txt = lambda x: html.unescape(re.sub(r'<[^>]+>', '', x)).strip()
        name = txt(re.search(r'<h2>(.*?)</h2>', a, re.S).group(1))
        badge = re.search(r'class="was"[^>]*>(.*?)</', a, re.S)
        price = re.search(r'<span class="now"><b>([\d,]+)</b>', a).group(1)
        code = re.search(r'كود (\d+)', a)
        inc = re.search(r'<span class="inc">(.*?)</span>', a, re.S)
        out.append(dict(name=name, badge=txt(badge.group(1)) if badge else '', price=price,
                        code=code.group(1) if code else '', inc=txt(inc.group(1)) if inc else ''))
    return out


def offers():
    secs = [(k, PKG[k][0], read_offers(k)) for k in OFFER_SECS if k in PKG]
    secs = [x for x in secs if x[2]]
    total = sum(len(x[2]) for x in secs)
    tabs = ''.join(f'<li><a href="#of-{k}">{E(t)} <span class="n">{len(it)}</span></a></li>' for k, t, it in secs)
    blocks = ''
    for k, t, it in secs:
        cards = ''
        for o in it:
            msg = f'السلام عليكم، أرغب في حجز عرض «{o["name"]}»' + (f' (كود {o["code"]})' if o['code'] else '') + ' في مجمع الشفاء.'
            hot = ' hot' if o['badge'].startswith('وفّر') else ''
            cards += (f'<article class="of"><div class="of-h">{f"<span class=\"of-b{hot}\">{E(o['badge'])}</span>" if o["badge"] else ""}'
                      f'{f"<span class=\"of-c n\">كود {E(o['code'])}</span>" if o["code"] else ""}</div>'
                      f'<h3>{E(o["name"])}</h3>{f"<p>{E(o['inc'])}</p>" if o["inc"] else ""}'
                      f'<div class="of-f"><b class="of-p"><span class="n">{E(o["price"])}</span> {sar()}</b>'
                      f'<a class="of-w" href="{wa_link(msg)}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="v2_offers">{WA_I} احجز العرض</a></div></article>')
        blocks += (f'<section class="ofs" id="of-{k}" aria-labelledby="of-{k}-h"><div class="ofs-h"><h2 id="of-{k}-h" class="tt sm">{E(t)}</h2>'
                   f'<a class="lk" href="/packages/{k}/">التفاصيل والشروط {arrow()}</a></div><div class="of-g">{cards}</div></section>')
    more = ''
    for u, t, d in LISTS:
        k = u.strip('/').split('/')[-1]
        if t is None:
            if k not in PKG:
                continue
            t, d = PKG[k][0], 'قائمة الأسعار المعتمدة'
        more += f'<a class="of-l" href="{u}"><b>{E(t)}</b><small>{E(d)}</small>{arrow()}</a>'
    body = f'''<section class="oh"><div class="oh-p"><span class="oh-k">العروض</span>
<h1>عروض <em>مجمع الشفاء</em></h1>
<p class="sub">{total} عرضًا على التحاليل والنساء والولادة والأسنان والعيون والأنف والأذن، بالسعر المعتمد وكود كل عرض. احجز أي عرض مباشرة عبر واتساب، والتقسيط متاح عبر تابي وتمارا.</p>
<ul class="of-t">{tabs}</ul></div></section>
<div class="wrap">{blocks}
<section class="ofs" aria-labelledby="of-more-h"><div class="ofs-h"><h2 id="of-more-h" class="tt sm">قوائم أسعار أخرى</h2></div><div class="of-ls">{more}</div></section>
<p class="of-n">{E(FAQ_VAT[1])}</p></div>
{cta()}'''
    return body


def build_v2():
    fq, ld = faq()
    body = hero() + showcase() + stack() + services() + doctors() + steps() + reviews() + fq + booking() + contact() + cta()
    write('v2/index.html', page('مجمع الشفاء الكامل الطبي العام – ينبع', body, ld=ld))
    write('v2/offers/index.html', page('العروض | مجمع الشفاء الكامل الطبي – ينبع', offers(), cur='/v2/offers/',
                                       desc='عروض مجمع الشفاء الكامل الطبي بينبع على التحاليل والنساء والولادة والأسنان والعيون والأنف والأذن، بالسعر المعتمد.'))


if __name__ == '__main__':
    build_v2()
