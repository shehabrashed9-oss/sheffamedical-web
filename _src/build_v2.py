# -*- coding: utf-8 -*-
"""Builds /v2/: a new home page in the Roveia-style layout (floating pill nav, rounded hero panel that darkens on scroll,
sticky department showcase, stacked package cards, horizontal service rail, dark 3-step panel, drifting review cards,
FAQ, blue-wave call to action). Uses only the real site data from content.py / build.py. Run from the repo root:
    PYTHONIOENCODING=utf-8 python _src/build_v2.py
Writes only /v2/index.html (noindex, not in the sitemap). Styles: assets/v2.css, script: assets/v2.js.
"""
import json, re, sys
from pathlib import Path

SRC = Path(__file__).resolve().parent
sys.path.insert(0, str(SRC))
import build  # noqa: E402  (has a __main__ guard; importing builds nothing)
from build import E, ic, sar, wa_link, DOC, ROOT, GTM, PKG, PKGINFO, SVC, doc_av  # noqa: E402
from content import (DEPTS, DEPT_ORDER, PHONE, PHONE_TEL, WA_TXT, EMAIL, ADDRESS, MAPS, HOURS, HOURS_CLINICS,  # noqa: E402
                     INSURERS, NINS, REVIEWS, SOCIAL, FAQ_BOOK, FAQ_INS, FAQ_TABBY, FAQ_WHERE, FAQ_VAT)

V = build.V + '-v2i'  # bump the suffix when v2.css or v2.js change
WA_I = '<i class="br" aria-hidden="true">&#xf1d2;</i>'
BOOK = wa_link('السلام عليكم، أرغب في حجز موعد في مجمع الشفاء.')


def arrow():
    return '<span class="ar" aria-hidden="true">' + ic('left') + '</span>'


def nav():
    links = [('/departments/', 'الأقسام'), ('/doctors/', 'الأطباء'), ('/packages/', 'الباقات والأسعار'),
             ('/insurance/', 'التأمين'), ('/about/', 'من نحن'), ('/contact/', 'تواصل معنا')]
    a = ''.join(f'<a href="{u}">{E(t)}</a>' for u, t in links)
    return (f'<header class="nv" data-nv><a class="nv-lg" href="/v2/" aria-label="مجمع الشفاء – الرئيسية"><img src="/assets/logo.svg" alt="مجمع الشفاء" width="96" height="40"></a>'
            f'<nav class="nv-l" aria-label="القائمة الرئيسية">{a}</nav>'
            f'<a class="nv-cta" href="{BOOK}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="v2_nav">احجز الآن {arrow()}</a>'
            f'<button class="nv-m" type="button" aria-expanded="false" aria-controls="nvd" aria-label="القائمة"><span></span><span></span></button>'
            f'<div class="nv-d" id="nvd" hidden>{a}<a class="nv-cta" href="{BOOK}" target="_blank" rel="noopener">احجز عبر واتساب {arrow()}</a></div></header>')


def hero():
    def logo(k):
        return next((f'{k}.{x}' for x in ('svg', 'webp', 'png') if (ROOT / 'assets' / 'insurers' / f'{k}.{x}').exists()), None)
    li = [(logo(k), n) for k, n, _ in INSURERS if logo(k)]
    ins = ''.join(f'<li><img src="/assets/insurers/{f}" alt="{E(n)}" width="96" height="40" loading="lazy"></li>' for f, n in li)
    ins += ''.join(f'<li aria-hidden="true"><img src="/assets/insurers/{f}" alt="" width="96" height="40" loading="lazy"></li>' for f, n in li)
    return f'''<section class="hx" data-hero aria-labelledby="h1"><div class="hx-p">
<div class="hx-bg" aria-hidden="true"><img src="/packages/img/building-dusk.webp" alt="" width="900" height="1612" loading="lazy"></div>
<h1 id="h1">رعاية <em>طبية متكاملة</em><br>في مكان واحد بينبع</h1>
<div class="hx-g">
<div class="hx-st"><span class="hx-ic" aria-hidden="true">{ic("clock")}</span><b class="n">24</b><span>ساعة يوميًا</span><small>طب عام وطوارئ ومختبر وأشعة</small></div>
<figure class="hx-im"><img class="a" src="/packages/img/gp.webp" alt="طبيب عام يفحص مراجعًا في مجمع الشفاء" width="900" height="1612" fetchpriority="high"></figure>
<div class="hx-sd"><p>{len(DEPT_ORDER)} قسمًا وعيادة، و{len(DOC)} طبيبًا وطبيبة، وأسعار باقات منشورة قبل زيارتك.</p>
<a class="pill" href="{BOOK}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="v2_hero">احجز موعدك {arrow()}</a></div>
</div>
<div class="hx-ins"><span>نتعامل مع {NINS} شركة تأمين، منها:</span><div class="hx-mq"><ul>{ins}</ul></div></div>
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
        meta = ('24 ساعة' if d['h24'] else 'صباحي ومسائي') + (f' · {nd} {"طبيب" if nd < 3 else "أطباء"}' if nd else '')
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
    ('tube', 'المختبر', ['صورة الدم', 'السكر', 'الغدة الدرقية', 'الفيتامينات'], 'مختبر يعمل على مدار الساعة، وباقات تحاليل بالسعر والكود.', '/lab/'),
    ('shield', 'الأشعة', ['الأشعة السينية', 'السونار', 'الأشعة بالصبغة'], 'أشعة وسونار على مدار الساعة في نفس المجمع.', '/radiology/'),
    ('tooth', 'الأسنان', ['التنظيف', 'الحشوات', 'علاج العصب', 'أسنان الأطفال'], 'تنظيف الجير والحشوات والخلع وعلاج أسنان الأطفال.', '/dental/'),
    ('drop', 'الليزر والتجميل', ['ليزر النساء', 'ليزر الرجال', 'البوتوكس', 'الفيلر'], 'ليزر إزالة الشعر والبوتوكس والفيلر وجلسات النضارة.', '/dermatology/'),
    ('eye', 'العيون', ['فحص النظر', 'قياس الضغط', 'العدسات'], 'كشف وفحوصات العيون والعدسات اللاصقة.', '/ophthalmology/'),
    ('heart', 'النساء والولادة', ['متابعة الحمل', 'السونار', 'تأخر الإنجاب'], 'متابعة الحمل والسونار ووسائل منع الحمل.', '/obgyn/'),
    ('stethoscope', 'الطب العام والطوارئ', ['الكشف', 'المحاليل', 'البخار', 'تخطيط القلب'], 'طبيب عام وطوارئ على مدار 24 ساعة للكبار والأطفال.', '/general-practice/'),
    ('clipboard', 'فحوصات العمالة والرخص', ['الإقامة', 'الرخصة', 'الشهادة الصحية'], 'الفحوصات الطبية للعمالة ورخص القيادة.', '/labor-checks/'),
]


def services():
    cards = ''.join(f'<a class="sv" href="{u}"><span class="sv-i"><img src="/assets/3d/{i}.webp" alt="" width="200" height="200" loading="lazy"></span>'
                    f'<b>{E(t)}</b><ul class="chips">{"".join(f"<li>{E(c)}</li>" for c in ch)}</ul><p>{E(p)}</p></a>' for i, t, ch, p, u in SERV)
    return f'''<section class="hz" data-hz aria-labelledby="hz-h"><div class="hz-s"><div class="wrap"><h2 id="hz-h" class="tt sm">خدماتنا</h2></div>
<div class="hz-v"><div class="hz-t">{cards}</div></div></div></section>'''


def doctors():
    cards = ''
    for d in DOC.values():
        yrs = d['x'].get('years', '')
        cards += (f'<a class="dr" href="/doctors/{d["slug"]}/"><span class="dr-p">{doc_av(d)}</span><b>{E(d["name"])}</b>'
                  f'<small>{E(d["title"])}</small>{f"<span class=dr-y>{E(yrs)} من الخبرة</span>" if yrs else ""}</a>')
    return f'''<section class="drs" data-drs aria-labelledby="dr-h"><div class="drs-s"><div class="wrap"><div class="row"><h2 id="dr-h" class="tt sm">أطباء المجمع</h2>
<a class="lk" href="/doctors/">كل الأطباء {arrow()}</a></div></div><div class="drs-v"><div class="drs-t">{cards}</div></div></div></section>'''


def steps():
    st = [('اختر القسم أو الطبيب', 'تصفّح الأقسام والأطباء والباقات وأسعارها قبل زيارتك.'),
          ('تواصل معنا', f'احجز عبر واتساب <bdi class="n" dir="ltr">{WA_TXT}</bdi> أو اتصل على <bdi class="n" dir="ltr">{PHONE}</bdi>'),
          ('احضر موعدك', 'الطب العام والطوارئ والمختبر والأشعة على مدار 24 ساعة، والعيادات صباحًا ومساءً.')]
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
<a class="grate" href="{MAPS}" target="_blank" rel="noopener"><b class="n">4.4</b> <span aria-hidden="true">★★★★★</span> من 941 تقييمًا على جوجل</a></div>
<div class="rv-t" aria-label="تقييمات جوجل"><div class="rv-r">{cards}{cards.replace("<figure ", "<figure aria-hidden=\"true\" ")}</div></div></section>'''


def faq():
    items = [FAQ_BOOK, ('هل المجمع مفتوح على مدار الساعة؟', 'نعم، الطب العام والطوارئ والمختبر والأشعة تعمل على مدار 24 ساعة من السبت إلى الخميس، ويوم الجمعة من 4 مساءً إلى 12 منتصف الليل.'),
             FAQ_INS, FAQ_TABBY, FAQ_WHERE, FAQ_VAT]
    q = ''.join(f'<details><summary>{E(a)}<span class="qa" aria-hidden="true">{ic("left")}</span></summary><p>{E(b)}</p></details>' for a, b in items)
    ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': a, 'acceptedAnswer': {'@type': 'Answer', 'text': b}} for a, b in items]}
    return f'''<section class="fq" aria-labelledby="fq-h"><div class="wrap fq-g"><h2 id="fq-h" class="tt">الأسئلة<br>الشائعة</h2><div class="fq-l">{q}</div></div></section>''', ld


def cta():
    return f'''<section class="ct" aria-labelledby="ct-h"><div class="wrap"><h2 id="ct-h" class="tt">صحتك تبدأ<br>من هنا</h2>
<p class="sub">{E(ADDRESS)} · مفتوح 24 ساعة</p>
<div class="ct-b"><a class="pill" href="{BOOK}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="v2_cta">{WA_I} احجز عبر واتساب</a>
<a class="pill gh" href="tel:{PHONE_TEL}" data-ch="phone" data-sec="v2_cta">{ic("phone")} <bdi class="n">{PHONE}</bdi></a></div></div>
<div class="wv" aria-hidden="true"></div></section>'''


def footer():
    hrs = ''.join(f'<li><span>{E(a)}</span> <b class="n">{E(b)}</b></li>' for a, b in HOURS)
    soc = ''.join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="{l}"><i class="br" aria-hidden="true">{g}</i></a>' for c, u, g, l in SOCIAL)
    return f'''<footer class="fo"><div class="wrap fo-g">
<div><img src="/assets/logo.svg" alt="مجمع الشفاء" width="120" height="50"><p>مجمع الشفاء الكامل الطبي العام<br>{E(ADDRESS)}</p><div class="fo-s">{soc}</div></div>
<div><b>تواصل</b><a href="tel:{PHONE_TEL}"><bdi class="n">{PHONE}</bdi></a><a href="{BOOK}" target="_blank" rel="noopener">واتساب <bdi class="n">{WA_TXT}</bdi></a><a href="mailto:{EMAIL}">{EMAIL}</a><a href="{MAPS}" target="_blank" rel="noopener">الموقع على الخريطة</a></div>
<div><b>ساعات العمل</b><ul>{hrs}</ul><small>{E(HOURS_CLINICS)}</small></div>
<div><b>روابط</b><a href="/departments/">الأقسام</a><a href="/doctors/">الأطباء</a><a href="/packages/">الباقات والأسعار</a><a href="/insurance/">التأمين</a><a href="/articles/">المقالات</a></div>
</div><p class="wrap fo-c">© مجمع الشفاء الكامل الطبي العام</p></footer>'''


def build_v2():
    fq, ld = faq()
    body = hero() + showcase() + stack() + services() + doctors() + steps() + reviews() + fq + cta()
    title = 'مجمع الشفاء الكامل الطبي العام – ينبع'
    doc = f'''<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title>
<meta name="robots" content="noindex,nofollow">
<meta name="theme-color" content="#FFFFFF">
<link rel="icon" href="/assets/favicon.png">
<link rel="preload" href="/fonts/tajawal-ar-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/v2.css?v={V}">
{GTM}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(",", ":"))}</script>
</head>
<body>
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-WC9KP74G" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
{nav()}
<main id="main">{body}</main>
{footer()}
<script src="/assets/v2.js?v={V}" defer></script>
</body>
</html>
'''
    out = ROOT / 'v2' / 'index.html'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(re.sub(r'\n{2,}', '\n', doc), encoding='utf-8')
    print('v2 written')


if __name__ == '__main__':
    build_v2()
