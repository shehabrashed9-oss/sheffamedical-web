# -*- coding: utf-8 -*-
"""Builds the full sheffamedical.com site (Arabic, RTL) into the repo root.
Run from anywhere:  python _src/build.py
Content lives in _src/content.py and _src/data/services.json. Prices are read from packages/*/index.html.
"""
import html, json, os, re, sys
from pathlib import Path
from datetime import date

sys.stdout.reconfigure(encoding='utf-8')
SRC = Path(__file__).resolve().parent
ROOT = SRC.parent
sys.path.insert(0, str(SRC))
from content import *  # noqa

SITE = 'https://sheffamedical.com'
V = '20261206'  # cache-buster for site.css / site.js
E = html.escape
SVC = json.load(open(SRC / 'data' / 'services.json', encoding='utf-8'))
DOC = {d[0]: dict(slug=d[0], name=d[1], short=d[2], g=d[3], title=d[4], dept=d[5], hl=d[6], bio=d[7], days=d[8], hours=d[9]) for d in DOCTORS}
PAGES = []  # (url, priority)


def initials(name):
    w = [x for x in name.replace('د.', '').split() if x not in ('السيدة',)]
    return w[0][0] if w else 'ش'


def sar():
    return '<i class="sar" role="img" aria-label="ريال">&#xe900;</i>'


def ic(k, cls=''):
    return f'<i class="si{(" " + cls) if cls else ""}" aria-hidden="true">{I[k]}</i>'


# ---------------------------------------------------------------- packages (read approved prices)
def read_pkgs(sec):
    h = (ROOT / 'packages' / sec / 'index.html').read_text(encoding='utf-8')
    items = []
    for m in re.finditer(r'<article class="pk">(.*?)</article>', h, re.S):
        a = m.group(1)
        name = re.sub(r'<[^>]+>', '', re.search(r'<h2>(.*?)</h2>', a, re.S).group(1)).strip()
        price = re.search(r'<span class="now"><b>([\d,]+)</b>', a).group(1)
        code = re.search(r'كود (\d+)', a)
        inc = re.search(r'<span class="inc">(.*?)</span>', a, re.S)
        items.append(dict(group=None, name=html.unescape(name), price=price, code=code.group(1) if code else '',
                          inc=html.unescape(re.sub(r'<[^>]+>', '', inc.group(1))).strip() if inc else ''))
    for p in re.finditer(r'<div class="panel"><h2 class="gh">(.*?)</h2><ul class="rows">(.*?)</ul>', h, re.S):
        g = html.unescape(re.sub(r'<[^>]+>', '', p.group(1))).strip()
        for li in re.finditer(r'<li><div class="rn">(.*?)(?:<em.*?</em>)?</div><div class="rp">(?:<s>.*?</s>)?<b>([\d,]+)</b>', p.group(2), re.S):
            items.append(dict(group=g, name=html.unescape(re.sub(r'<[^>]+>', '', li.group(1))).strip(), price=li.group(2), code='', inc=''))
    return items


def pkg_min(sec):
    h = (ROOT / 'packages' / 'index.html').read_text(encoding='utf-8')
    m = re.search(r'href="' + sec + r'/".*?<small>(.*?)</small>', h, re.S)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', m.group(1)))
    n = re.search(r'من\s*([\d,]+)', t)
    cnt = t.split('·')[0].strip()
    return cnt, (n.group(1) if n else '')


PKGINFO = {k: pkg_min(k) for k in PKG}
PKGITEMS = {k: read_pkgs(k) for k in PKG}


# ---------------------------------------------------------------- layout
NAV = [('/', 'الرئيسية', 'home'), ('/departments/', 'الأقسام', 'hosp'), ('/doctors/', 'الأطباء', 'doc'),
       ('/packages/', 'الباقات والأسعار', 'file'), ('/corporate/', 'خدمات الشركات', 'case'), ('/about/', 'من نحن', 'info'),
       ('/contact/', 'تواصل معنا', 'phone')]


def wa_link(text=None):
    from urllib.parse import quote
    return f'https://wa.me/{WA}' + (f'?text={quote(text)}' if text else '')


def header(cur):
    def a(u, t, k, menu=False):
        on = ' aria-current="page"' if (cur == u or (u != '/' and cur.startswith(u))) else ''
        return f'<a href="{u}"{on}>{ic(k) if menu else ""}{t}</a>'
    nav = ''.join(a(*n) for n in NAV[1:])
    menu = ''.join(a(*n, menu=True) for n in NAV)
    return f'''<header class="hd"><div class="wrap">
<div class="bar"><a class="logo" href="/" aria-label="مجمع الشفاء الكامل الطبي العام — الرئيسية"><img src="/assets/logo.svg" alt="مجمع الشفاء الكامل الطبي العام" width="111" height="74"></a>
<nav class="nav" aria-label="القائمة الرئيسية">{nav}</nav>
<a class="btn pri cta" href="#book">{ic("cal")}احجز موعدك</a>
<button class="burger" type="button" aria-controls="menu" aria-expanded="false" aria-label="فتح القائمة"><i class="si" aria-hidden="true">{I["menu"]}</i></button></div>
<nav class="menu" id="menu" aria-label="القائمة">{menu}<a class="btn pri" href="#book" style="margin-top:6px;justify-content:center">{ic("cal")}احجز موعدك</a></nav>
</div></header>'''


def footer():
    deps = ''.join(f'<li><a href="/{s}/">{E(DEPTS[s]["name"])}</a></li>' for s in DEPT_ORDER)
    hrs = ''.join(f'<li>{E(a)}: <span class="n">{E(b)}</span></li>' for a, b in HOURS)
    soc = ''.join(f'<a href="{u}" target="_blank" rel="noopener" data-ch="{c}" aria-label="{l}"><i class="br" aria-hidden="true">{g}</i></a>' for c, u, g, l in SOCIAL)
    links = ''.join(f'<li><a href="{u}">{t}</a></li>' for u, t, _ in NAV[2:]) + '<li><a href="/careers/">الوظائف</a></li>'
    return f'''<footer class="ft"><div class="wrap"><div class="g">
<div><img class="flogo" src="/assets/logo.svg" alt="مجمع الشفاء الكامل الطبي العام" width="87" height="58" loading="lazy">
<p>مجمع الشفاء الكامل الطبي العام — {E(ADDRESS)}.</p>
<div class="cl"><a href="tel:{PHONE_TEL}" data-ch="phone" data-sec="footer">{ic("phone")}<span>هاتف <bdi class="n">{PHONE}</bdi></span></a>
<a href="{wa_link()}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="footer"><i class="br" aria-hidden="true">&#xf1d2;</i><span>واتساب <bdi class="n">{WA_TXT}</bdi></span></a>
<a href="mailto:{EMAIL}">{ic("mail")}<span>{EMAIL}</span></a>
<a href="{MAPS}" target="_blank" rel="noopener">{ic("pin")}<span>افتح الموقع على الخريطة</span></a></div>
<div class="soc">{soc}</div></div>
<div><h2>الأقسام</h2><ul>{deps}</ul></div>
<div><h2>روابط</h2><ul>{links}</ul></div>
<div><h2>ساعات العمل</h2><ul>{hrs}<li>{E(HOURS_CLINICS)}</li></ul></div>
</div><div class="bt"><span>© <span class="n">{date.today().year}</span> مجمع الشفاء الكامل الطبي العام، ينبع</span><span>أسعار الباقات غير شاملة ضريبة القيمة المضافة <bdi class="n" dir="ltr">15%</bdi></span></div></div></footer>
<nav class="dock" aria-label="تواصل سريع"><a href="tel:{PHONE_TEL}" data-ch="phone" data-sec="dock">{ic("phone")}اتصال</a>
<a href="{wa_link()}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="dock"><i class="br" aria-hidden="true">&#xf1d2;</i>واتساب</a>
<a class="p" href="#book">{ic("cal")}احجز موعدك</a></nav>'''


GTM = "<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);})(window,document,'script','dataLayer','GTM-WC9KP74G');</script>"

ORG_ID = SITE + '/#clinic'


def clinic_ld():
    return {
        '@type': 'MedicalClinic', '@id': ORG_ID, 'name': 'مجمع الشفاء الكامل الطبي العام', 'alternateName': 'Al Shefaa Alkamel General Medical Clinics',
        'url': SITE + '/', 'logo': SITE + '/assets/logo.svg', 'image': SITE + '/assets/og.jpg', 'telephone': PHONE_TEL, 'email': EMAIL,
        'priceRange': '$$', 'currenciesAccepted': 'SAR', 'paymentAccepted': 'Cash, Credit Card, Insurance, Tabby, Tamara',
        'address': {'@type': 'PostalAddress', 'streetAddress': 'شارع عمر بن الخطاب', 'addressLocality': 'ينبع', 'addressRegion': 'المدينة المنورة', 'addressCountry': 'SA'},
        'openingHoursSpecification': [
            {'@type': 'OpeningHoursSpecification', 'dayOfWeek': ['Saturday', 'Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday'], 'opens': '00:00', 'closes': '23:59'},
            {'@type': 'OpeningHoursSpecification', 'dayOfWeek': 'Friday', 'opens': '16:00', 'closes': '23:59'}],
        'sameAs': [u for _, u, _, _ in SOCIAL],
        'department': [{'@type': 'MedicalClinic', 'name': DEPTS[s]['name'], 'url': f'{SITE}/{s}/'} for s in DEPT_ORDER],
    }


def page(url, title, desc, body, ld=None, crumbs=None, og_img='/assets/og.jpg', prio='0.7', robots=None):
    if len(title) > 70:
        title = title.replace(' | مجمع الشفاء الكامل الطبي', ' | مجمع الشفاء')
    graph = [clinic_ld()] if url in ('/', '/about/', '/contact/') else []
    graph.append({'@type': 'WebPage', '@id': SITE + url, 'url': SITE + url, 'name': title, 'description': desc, 'inLanguage': 'ar',
                  'isPartOf': {'@type': 'WebSite', 'name': 'مجمع الشفاء الكامل الطبي العام', 'url': SITE + '/'}, 'publisher': {'@id': ORG_ID}})
    if crumbs:
        graph.append({'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + u} for i, (u, n) in enumerate(crumbs)]})
    graph += ld or []
    ldj = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, separators=(',', ':'))
    doc = f'''<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
{f'<meta name="robots" content="{robots}">' if robots else ''}
<link rel="canonical" href="{SITE}{url}">
<meta name="theme-color" content="#F4FAFD">
<link rel="icon" href="/assets/favicon.png">
<link rel="preload" href="/fonts/plex-ar-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/plex-ar-600.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css?v={V}">
<meta property="og:type" content="website">
<meta property="og:locale" content="ar_SA">
<meta property="og:site_name" content="مجمع الشفاء الكامل الطبي العام">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{SITE}{og_img}">
<meta property="og:url" content="{SITE}{url}">
<meta name="twitter:card" content="summary_large_image">
<meta name="facebook-domain-verification" content="qu8tcwc8gmt51kscusngxy5ivps7m0">
{GTM}
<script type="application/ld+json">{ldj}</script>
</head>
<body>
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-WC9KP74G" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<a class="skip" href="#main">تخطَّ إلى المحتوى</a>
{header(url)}
<main id="main" tabindex="-1">
{crumb_html(crumbs) if crumbs else ''}{body}
</main>
{footer()}
<script src="/assets/site.js?v={V}" defer></script>
</body>
</html>
'''
    out = ROOT / url.strip('/') / 'index.html' if url not in ('/404.html',) else ROOT / '404.html'
    if url == '/':
        out = ROOT / 'index.html'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(re.sub(r'\n{2,}', '\n', doc), encoding='utf-8')
    if not robots:
        PAGES.append((url, prio))


def crumb_html(crumbs):
    items = ''.join((f'<li><a href="{u}">{E(n)}</a></li>' if i < len(crumbs) - 1 else f'<li aria-current="page">{E(n)}</li>') for i, (u, n) in enumerate(crumbs))
    return f'<div class="wrap" style="padding-top:8px"><nav aria-label="مسار التنقل"><ol class="crumbs">{items}</ol></nav></div>'


# ---------------------------------------------------------------- components
def live_chip():
    return '<span class="chip live" data-live><span>مفتوح على مدار 24 ساعة</span></span>'


def dept_card(s):
    d = DEPTS[s]
    sub = f'<small class="h24">{ic("clock")}24 ساعة</small>' if d['h24'] else f'<small>{ic("clock")}صباحي ومسائي</small>'
    return f'<a class="card dc" href="/{s}/"><span class="ic">{ic(d["icon"])}</span><b>{E(d["name"])}</b>{sub}</a>'


def dept_grid(slugs=None):
    return '<div class="dg">' + ''.join(dept_card(s) for s in (slugs or DEPT_ORDER)) + '</div>'


def pkg_card(k):
    title, photo = PKG[k]
    cnt, mn = PKGINFO[k]
    price = f' · من <bdi class="n">{mn}</bdi> {sar()}' if mn else ''
    if photo:
        img = f'<img src="/packages/img/{photo}-s.webp" alt="" loading="lazy" width="360" height="480">'
        cls = 'card pc'
    else:
        img, cls = ic('ear'), 'card pc noimg'
    return f'<a class="{cls}" href="/packages/{k}/">{img}<span class="t"><b>{E(title)}</b><small>{E(cnt)}{price}</small></span></a>'


def pkg_grid(keys):
    return '<div class="pg">' + ''.join(pkg_card(k) for k in keys) + '</div>'


def doc_card(d):
    return (f'<a class="card drc" href="/doctors/{d["slug"]}/"><span class="av{" f" if d["g"] == "f" else ""}" aria-hidden="true">{initials(d["name"])}</span>'
            f'<span><b>{E(d["name"])}</b><span>{E(d["title"])}</span><small>{ic("cal")}{E(d["days"])}</small></span></a>')


def doc_grid(docs):
    return '<div class="drg">' + ''.join(doc_card(d) for d in docs) + '</div>'


def faq_block(items, title='الأسئلة الشائعة'):
    if not items:
        return '', []
    qs = ''.join(f'<details class="card"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in items)
    ld = [{'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in items]}]
    return f'<section class="sec"><div class="wrap"><div class="st"><div><span class="kick">أسئلة</span><h2>{title}</h2></div></div><div class="faq">{qs}</div></div></section>', ld


def booking(pre=None, pre_doc=None):
    docs = {}
    for s in DEPT_ORDER:
        docs[DEPTS[s]['name']] = [d['name'] for d in DOC.values() if d['dept'] == s]
    opts = ''.join(f'<option{" selected" if DEPTS[s]["name"] == pre else ""}>{E(DEPTS[s]["name"])}</option>' for s in DEPT_ORDER)
    docs_attr = E(json.dumps(docs, ensure_ascii=False))
    doc_opt = f'<option selected>{E(pre_doc)}</option>' if pre_doc else ''
    hrs = ' · '.join(f'{a}: {b}' for a, b in HOURS)
    return f'''<section class="sec" id="book"><div class="wrap"><div class="card book">
<div class="side"><span class="kick">احجز موعدك</span><h2>اطلب موعدك في دقيقة</h2>
<p>اكتب بياناتك واضغط إرسال، تفتح لك رسالة واتساب جاهزة إلى خدمة العملاء، ويتواصلون معك لتأكيد الموعد.</p>
<ul><li>{ic("phone")}<span>اتصال: <a href="tel:{PHONE_TEL}" data-ch="phone" data-sec="booking"><bdi class="n">{PHONE}</bdi></a></span></li>
<li><i class="br" aria-hidden="true">&#xf1d2;</i><span>واتساب: <a href="{wa_link()}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="booking"><bdi class="n">{WA_TXT}</bdi></a></span></li>
<li>{ic("clock")}<span class="n">{E(hrs)}</span></li>
<li>{ic("shield")}<span>نقبل التأمين الطبي، والتقسيط متاح عبر تابي وتمارا</span></li></ul></div>
<form class="bf" novalidate data-docs="{docs_attr}">
<div class="fld"><label for="bf-name">الاسم</label><input id="bf-name" name="name" autocomplete="name" required></div>
<div class="fld half"><label for="bf-dept">القسم</label><select id="bf-dept" name="dept" required><option value="">اختر القسم</option>{opts}</select></div>
<div class="fld half"><label for="bf-doc">الطبيب <em>(اختياري)</em></label><select id="bf-doc" name="doctor">{doc_opt}</select></div>
<div class="fld half"><label for="bf-day">اليوم المفضل <em>(اختياري)</em></label><input id="bf-day" name="day" type="date"></div>
<div class="fld half"><span style="font-size:14px;font-weight:600">الفترة <em style="font-style:normal;color:var(--mut);font-weight:400">(اختياري)</em></span>
<div class="seg" role="radiogroup" aria-label="الفترة"><label><input type="radio" name="period" value="صباحية"><span>صباحية</span></label><label><input type="radio" name="period" value="مسائية"><span>مسائية</span></label></div></div>
<div class="fld"><label for="bf-notes">ملاحظات <em>(اختياري)</em></label><textarea id="bf-notes" name="notes" rows="3"></textarea></div>
<p class="err" role="alert">اكتب الاسم واختر القسم لإكمال الطلب.</p>
<div class="go"><button class="btn pri" type="submit"><i class="br" aria-hidden="true">&#xf1d2;</i>إرسال الطلب على واتساب</button></div>
<p class="note">لا تُحفظ بياناتك في الموقع؛ تُرسل مباشرة في رسالة واتساب إلى خدمة العملاء.</p>
</form></div></div></section>'''


def services_block(srcs, title='الخدمات', wide_over=10):
    out = []
    for dep, groups, flt in srcs:
        gs = SVC.get(dep, {})
        for g, items in gs.items():
            if groups is not None and g not in groups:
                continue
            names = [n for n, _ in items if (not flt or re.search(flt, n))]
            if not names:
                continue
            out.append((g if dep == srcs[0][0] else f'{g} — {dep}', names))
    if not out:
        return ''
    big = sum(len(n) for _, n in out) > 40
    html_ = ''
    for i, (g, names) in enumerate(out):
        op = '' if (big and len(names) > 6) else ' open'
        wide = ' wide' if len(names) > wide_over else ''
        lis = ''.join(f'<li>{E(n)}</li>' for n in names)
        html_ += f'<details class="card sg{wide}"{op}><summary><span>{E(g)}</span><em>{len(names)}</em></summary><ul>{lis}</ul></details>'
    return f'<section class="sec"><div class="wrap"><div class="st"><div><span class="kick">ماذا نقدّم</span><h2>{title}</h2></div></div><div class="svc">{html_}</div></div></section>'


def price_block(sec, flt=None, mode=None, title=None):
    items = PKGITEMS[sec]
    if flt:
        items = [x for x in items if re.search(flt, x['name']) or (x['group'] and re.search(flt, x['group']))]
    if not items:
        return ''
    limit = None if mode == 'all' else 6
    shown = items if limit is None else items[:limit]
    rows, cur = '', object()
    for x in shown:
        if x['group'] != cur and x['group']:
            rows += f'<h3>{E(x["group"])}</h3>'
        cur = x['group']
        sub = ' · '.join(t for t in [x['inc'], f'كود {x["code"]}' if x['code'] else ''] if t)
        rows += (f'<li><span class="nm">{E(x["name"])}{f"<small>{E(sub)}</small>" if sub else ""}</span>'
                 f'<span class="pr"><b>{x["price"]}</b>{sar()}</span></li>')
    more = f'<a class="btn wa" href="/packages/{sec}/">كل {E(PKG[sec][0])} وتفاصيلها {ic("left")}</a>'
    return f'''<section class="sec"><div class="wrap"><div class="st"><div><span class="kick">الأسعار</span><h2>{E(title or PKG[sec][0])}</h2>
<p>الأسعار من قائمة أسعار المجمع المعتمدة.</p></div><span class="vat">الأسعار غير شاملة ضريبة القيمة المضافة <bdi class="n" dir="ltr">15%</bdi></span></div>
<ul class="card pt">{rows}</ul><div class="btns" style="margin-top:14px">{more}</div></div></section>'''


def page_head(h1, lead, chips='', visual='', btns=True, kick=None):
    b = (f'<div class="btns"><a class="btn pri" href="#book">{ic("cal")}احجز موعدك</a>'
         f'<a class="btn wa" href="{wa_link()}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="hero"><i class="br" aria-hidden="true">&#xf1d2;</i>واتساب</a></div>') if btns else ''
    k = f'<span class="kick">{E(kick)}</span>' if kick else ''
    return f'''<section class="ph"><div class="wrap"><div class="in"><div>{k}<h1>{E(h1)}</h1><p class="lead">{E(lead)}</p>
<div class="chips">{chips}</div>{b}</div>{visual}</div></div></section>'''


def visual(photo=None, icon=None):
    if photo:
        return f'<figure><img src="/packages/img/{photo}.webp" alt="" width="800" height="600" fetchpriority="high"></figure>'
    return f'<div class="icon-hero">{ic(icon)}</div>' if icon else ''


def hours_chip(h24):
    if h24:
        return live_chip()
    return f'<span class="chip">{ic("clock")}السبت – الخميس · صباحي ومسائي</span>'


# ---------------------------------------------------------------- pages
def build_home():
    docs = list(DOC.values())
    hero = f'''<section class="hero"><div class="wrap"><div class="in">
<div><span class="kick">ينبع البحر · {E(ADDRESS)}</span>
<h1>مجمع الشفاء الكامل الطبي العام<span>مستوصف في ينبع مفتوح على مدار 24 ساعة</span></h1>
<p class="lead">نستقبلكم على مدار 24 ساعة في الطب العام والطوارئ والمختبر والأشعة، ومعنا عيادات تخصصية للباطنة والأطفال والنساء والولادة والعيون والأنف والأذن والحنجرة والعظام والأسنان والجلدية والتجميل والليزر.</p>
<div class="chips" style="display:flex;flex-wrap:wrap;gap:8px;margin-top:16px">{live_chip()}<span class="chip">{ic("shield")}نقبل التأمين الطبي</span><span class="chip">{ic("check")}تقسيط تابي وتمارا</span></div>
<div class="btns"><a class="btn pri" href="#book">{ic("cal")}احجز موعدك</a><a class="btn wa" href="{wa_link()}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="hero"><i class="br" aria-hidden="true">&#xf1d2;</i>واتساب <bdi class="n">{WA_TXT}</bdi></a></div>
<div class="facts"><div class="fact"><b>24</b><span>ساعة: طب عام وطوارئ ومختبر وأشعة</span></div>
<div class="fact"><b>{len(DEPT_ORDER)}</b><span>قسمًا وعيادة تحت سقف واحد</span></div>
<div class="fact"><b>{len(docs)}</b><span>طبيبًا وطبيبة</span></div></div></div>
<div class="collage"><figure><img src="/packages/img/obgyn.webp" alt="" width="800" height="1000" fetchpriority="high"><figcaption>النساء والولادة</figcaption></figure>
<figure><img src="/packages/img/dental-s.webp" alt="" width="400" height="400"><figcaption>الأسنان</figcaption></figure>
<figure><img src="/packages/img/lab-s.webp" alt="" width="400" height="400"><figcaption>المختبر 24 ساعة</figcaption></figure></div>
</div></div></section>'''
    deps = f'''<section class="sec"><div class="wrap"><div class="st"><div><span class="kick">الأقسام والعيادات</span><h2>كل ما تحتاجه في مكان واحد</h2>
<p>الطب العام والطوارئ والمختبر والأشعة على مدار الساعة، والعيادات التخصصية في فترتين صباحية ومسائية.</p></div>
<a class="btn gh" href="/departments/">كل الأقسام {ic("left")}</a></div>{dept_grid()}</div></section>'''
    pk = f'''<section class="sec"><div class="wrap"><div class="st"><div><span class="kick">الباقات والأسعار</span><h2>باقات بأسعار واضحة</h2>
<p>باقات التحاليل والنساء والعيون والأسنان والجلدية والليزر، بالسعر المعتمد وكود كل باقة.</p></div>
<span class="vat">الأسعار غير شاملة ضريبة القيمة المضافة <bdi class="n" dir="ltr">15%</bdi></span></div>{pkg_grid(list(PKG))}
<div class="btns" style="margin-top:14px"><a class="btn wa" href="/packages/">كل الباقات والأسعار {ic("left")}</a></div></div></section>'''
    dr = f'''<section class="sec"><div class="wrap"><div class="st"><div><span class="kick">فريقنا الطبي</span><h2>أطباء المجمع</h2></div>
<a class="btn gh" href="/doctors/">كل الأطباء {ic("left")}</a></div>{doc_grid(docs)}</div></section>'''
    hrs = ''.join(f'<li><span>{E(a)}</span><b class="n">{E(b)}</b></li>' for a, b in HOURS)
    info = f'''<section class="sec"><div class="wrap"><div class="ig">
<div class="card ic-card"><span class="ic">{ic("clock")}</span><h3>ساعات العمل</h3><ul>{hrs}</ul><p>{E(HOURS_CLINICS)}.</p></div>
<div class="card ic-card"><span class="ic">{ic("pin")}</span><h3>موقعنا</h3><p>{E(ADDRESS)}.</p><a class="more" href="{MAPS}" target="_blank" rel="noopener">افتح الخريطة {ic("left")}</a></div>
<div class="card ic-card"><span class="ic">{ic("shield")}</span><h3>التأمين والتقسيط</h3><p>نقبل التأمين الطبي، والتقسيط متاح عبر تابي وتمارا. للتأكد من تغطية شركتك تواصل معنا قبل الزيارة.</p>
<a class="more" href="tel:{PHONE_TEL}" data-ch="phone" data-sec="insurance">اتصل بنا {ic("left")}</a></div></div></div></section>'''
    faq, fld = faq_block([FAQ_BOOK, ('هل المجمع مفتوح على مدار الساعة؟', 'نعم، الطب العام والطوارئ والمختبر والأشعة تعمل على مدار 24 ساعة من السبت إلى الخميس، ويوم الجمعة من 4 مساءً حتى 12 منتصف الليل. والعيادات التخصصية من السبت إلى الخميس في فترتين صباحية ومسائية.'),
                          FAQ_INS, FAQ_TABBY, FAQ_WHERE])
    page('/', 'مجمع الشفاء الكامل الطبي العام – مستوصف في ينبع مفتوح 24 ساعة',
         'مجمع الشفاء الكامل الطبي العام في ينبع: طب عام وطوارئ ومختبر وأشعة على مدار 24 ساعة، وعيادات الأسنان والجلدية والليزر والنساء والعيون. للحجز 014 322 5499.',
         hero + deps + pk + dr + info + booking() + faq, ld=fld, prio='1.0')


def build_departments_hub():
    body = page_head('أقسام وعيادات مجمع الشفاء', 'ثلاثة عشر قسمًا وعيادة في مكان واحد بينبع. الطب العام والطوارئ والمختبر والأشعة وفحوصات العمالة على مدار 24 ساعة، والعيادات التخصصية من السبت إلى الخميس صباحًا ومساءً.',
                     chips=live_chip(), visual=visual(icon='hosp'))
    body += f'<section class="sec" style="padding-top:12px"><div class="wrap">{dept_grid()}</div></section>' + booking()
    page('/departments/', 'الأقسام والعيادات | مجمع الشفاء الكامل الطبي – ينبع',
         'أقسام مجمع الشفاء الكامل الطبي بينبع: الطب العام والطوارئ، الباطنة، الأطفال، النساء والولادة، العيون، الأنف والأذن والحنجرة، العظام، الجلدية، الأسنان، والمختبر.',
         body, crumbs=[('/', 'الرئيسية'), ('/departments/', 'الأقسام')], prio='0.8')


def sub_links(parent):
    subs = [(s, v) for s, v in SERVICES.items() if v['parent'] == parent]
    if not subs:
        return ''
    cards = ''.join(f'<a class="card dc" href="/{s}/"><span class="ic">{ic(v["icon"])}</span><b>{E(v["h1"].replace(" في ينبع", ""))}</b><small>{ic("arrow")}التفاصيل</small></a>' for s, v in subs)
    return f'<section class="sec"><div class="wrap"><div class="st"><div><span class="kick">خدمات القسم</span><h2>تعرّف على الخدمات بالتفصيل</h2></div></div><div class="dg">{cards}</div></div></section>'


def build_dept(s):
    d = DEPTS[s]
    docs = [x for x in DOC.values() if x['dept'] == s]
    if s == 'emergency':
        docs = [DOC['dr-ahmed'], DOC['dr-madiha']]
    chips = hours_chip(d['h24'])
    if docs:
        chips += f'<span class="chip">{ic("doc")}{E("، ".join(x["short"] for x in docs))}</span>'
    body = page_head(d['h1'], d['desc'], chips=chips, visual=visual(d['photo'], d['icon']), kick=d['name'])
    body += services_block([(n, d['groups'], None) for n in d['svc']], title=f'خدمات {d["name"]}')
    if d['extra']:
        t, dep, groups = d['extra'][:3]
        body += services_block([(dep, groups, d['extra'][3] if len(d['extra']) > 3 else None)], title=t)
    body += sub_links(s)
    for k in d['pkgs'][:1]:
        body += price_block(k)
    if len(d['pkgs']) > 1:
        body += f'<section class="sec"><div class="wrap"><div class="st"><div><span class="kick">الباقات</span><h2>باقات القسم</h2></div></div>{pkg_grid(d["pkgs"])}</div></section>'
    if docs:
        body += f'<section class="sec"><div class="wrap"><div class="st"><div><span class="kick">الأطباء</span><h2>أطباء {E(d["name"])}</h2></div></div>{doc_grid(docs)}</div></section>'
    faq, fld = faq_block(d['faq'] + [FAQ_INS, FAQ_WHERE])
    body += booking(pre=d['name']) + faq
    page(f'/{s}/', d['title'], d['meta'], body, ld=fld, crumbs=[('/', 'الرئيسية'), ('/departments/', 'الأقسام'), (f'/{s}/', d['name'])],
         prio='0.9')


def build_service(slug):
    v = SERVICES[slug]
    p = DEPTS[v['parent']]
    docs = [x for x in DOC.values() if x['dept'] == v['parent']]
    chips = hours_chip(p['h24'])
    if docs:
        chips += f'<span class="chip">{ic("doc")}{E("، ".join(x["short"] for x in docs))}</span>'
    body = page_head(v['h1'], v['intro'], chips=chips, visual=visual(v['photo'], v['icon']), kick=p['name'])
    if v['pkg_list']:
        sec, flt = v['pkg_list'][:2]
        mode = v['pkg_list'][2] if len(v['pkg_list']) > 2 else None
        body += price_block(sec, flt, mode)
    if v['src']:
        body += services_block(v['src'], title='الخدمات المتاحة')
    others = [k for k in v['pkgs'] if not v['pkg_list'] or k != v['pkg_list'][0]]
    if others:
        body += f'<section class="sec"><div class="wrap"><div class="st"><div><span class="kick">الباقات</span><h2>باقات ذات صلة</h2></div></div>{pkg_grid(others)}</div></section>'
    if docs:
        body += f'<section class="sec"><div class="wrap"><div class="st"><div><span class="kick">الأطباء</span><h2>الطبيب المختص</h2></div></div>{doc_grid(docs)}</div></section>'
    body += (f'<section class="sec" style="padding-top:0"><div class="wrap"><a class="card dc" style="min-height:0;flex-direction:row;align-items:center" href="/{v["parent"]}/">'
             f'<span class="ic">{ic(p["icon"])}</span><b>كل خدمات {E(p["name"])}</b></a></div></section>')
    faq, fld = faq_block(v['faq'] + [FAQ_BOOK, FAQ_WHERE])
    body += booking(pre=p['name']) + faq
    page(f'/{slug}/', v['title'], v['meta'], body, ld=fld,
         crumbs=[('/', 'الرئيسية'), (f'/{v["parent"]}/', p['name']), (f'/{slug}/', v['h1'].replace(' في ينبع', ''))],
         prio='0.8')


def build_doctors():
    groups = ''
    for s in DEPT_ORDER:
        docs = [x for x in DOC.values() if x['dept'] == s]
        if docs:
            groups += f'<h2 style="font-size:19px;font-weight:600;margin:22px 0 10px"><a href="/{s}/">{E(DEPTS[s]["name"])}</a></h2>{doc_grid(docs)}'
    body = page_head('أطباء مجمع الشفاء', f'{len(DOC)} طبيبًا وطبيبة في الطب العام والباطنة والأطفال والنساء والولادة والعيون والأنف والأذن والحنجرة والعظام والجلدية والأسنان.',
                     chips=f'<span class="chip">{ic("users")}{len(DOC)} طبيبًا وطبيبة</span>', visual=visual(icon='doc'))
    body += f'<section class="sec" style="padding-top:6px"><div class="wrap">{groups}</div></section>' + booking()
    page('/doctors/', 'أطباء مجمع الشفاء الكامل الطبي في ينبع', 'تعرّف على أطباء مجمع الشفاء الكامل الطبي بينبع: التخصص وأبرز الخدمات وأيام العمل، واحجز موعدك على واتساب.',
         body, crumbs=[('/', 'الرئيسية'), ('/doctors/', 'الأطباء')], prio='0.8')
    for d in DOC.values():
        dep = DEPTS[d['dept']]
        avx = f'<span class="av avx{" f" if d["g"] == "f" else ""}" aria-hidden="true">{initials(d["name"])}</span>'
        head = f'''<section class="ph"><div class="wrap"><div style="display:flex;gap:18px;align-items:center;flex-wrap:wrap">{avx}<div><span class="kick">{E(dep["name"])}</span>
<h1 style="margin:4px 0 2px">{E(d["name"])}</h1><p class="lead" style="color:var(--skyt);font-weight:500">{E(d["title"])}</p></div></div>
<div class="btns" style="margin-top:18px"><a class="btn pri" href="#book">{ic("cal")}احجز مع {E(d["short"])}</a>
<a class="btn wa" href="{wa_link("السلام عليكم، أرغب في حجز موعد مع " + d["name"] + " — " + d["title"])}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="doctor"><i class="br" aria-hidden="true">&#xf1d2;</i>واتساب</a></div></div></section>'''
        tags = ''.join(f'<span>{E(t)}</span>' for t in d['hl'])
        prof = f'''<section class="sec" style="padding-top:10px"><div class="wrap"><div class="prof">
<div class="card"><h2>نبذة</h2><p>{E(d["bio"])}</p><h2 style="margin-top:18px">أبرز الخدمات</h2><div class="tags">{tags}</div>
<a class="btn gh" style="margin-top:12px" href="/{d["dept"]}/">كل خدمات {E(dep["name"])} {ic("left")}</a></div>
<div class="card"><h2>أيام العمل</h2><ul class="sched"><li>{ic("cal")}<span><b>الأيام</b><span>{E(d["days"])}</span></span></li>
<li>{ic("clock")}<span><b>الفترات</b><span class="n">{E(d["hours"])}</span></span></li>
<li>{ic("pin")}<span><b>المكان</b><span>مجمع الشفاء، {E(ADDRESS)}</span></span></li></ul>
<p style="font-size:14px;margin-top:12px">المواعيد قابلة للتغيير؛ تواصل معنا لتأكيد الموعد قبل الحضور.</p></div></div></div></section>'''
        others = [x for x in DOC.values() if x['dept'] == d['dept'] and x['slug'] != d['slug']]
        more = f'<section class="sec"><div class="wrap"><div class="st"><div><h2>أطباء آخرون في القسم</h2></div></div>{doc_grid(others)}</div></section>' if others else ''
        ld = [{'@type': 'Physician', 'name': d['name'], 'description': d['bio'], 'url': f'{SITE}/doctors/{d["slug"]}/', 'telephone': PHONE_TEL,
               'jobTitle': d['title'], 'worksFor': {'@id': ORG_ID}, 'address': clinic_ld()['address'], 'knowsAbout': d['hl']}]
        title = f'{d["short"]} – {d["title"]} في ينبع | مجمع الشفاء الكامل الطبي'
        page(f'/doctors/{d["slug"]}/', title, d['bio'][:155], head + prof + more + booking(pre=dep['name'], pre_doc=d['name']), ld=ld,
             crumbs=[('/', 'الرئيسية'), ('/doctors/', 'الأطباء'), (f'/doctors/{d["slug"]}/', d['short'])], prio='0.7')


def build_about():
    deps = '، '.join(DEPTS[s]['name'] for s in DEPT_ORDER)
    hrs = ''.join(f'<li><b>{E(a)}:</b> <span class="n">{E(b)}</span></li>' for a, b in HOURS)
    body = page_head('عن مجمع الشفاء الكامل الطبي العام', 'مجمع طبي عام في ينبع، في شارع عمر بن الخطاب، يستقبل المراجعين على مدار 24 ساعة في الطب العام والطوارئ والمختبر والأشعة، ويضم عيادات تخصصية للكبار والأطفال.',
                     chips=live_chip(), visual=visual('lab'), kick='من نحن')
    body += f'''<section class="sec" style="padding-top:10px"><div class="wrap"><div class="prose">
<h2>ماذا نقدّم</h2>
<p>يجمع مجمع الشفاء الأقسام التي تحتاجها الأسرة في مكان واحد: {E(deps)}.</p>
<p>نقدّم متابعة الحمل بالسونار، وليزر إزالة الشعر، والبوتوكس والفيلر، والتحاليل الشاملة وباقات الفحص، والأشعة السينية والسونار، والكشف الطبي للعمالة الوافدة والرخص.</p>
<h2>ساعات العمل</h2><ul>{hrs}<li>{E(HOURS_CLINICS)}.</li></ul>
<h2>التأمين والدفع</h2>
<p>نقبل التأمين الطبي، والتقسيط متاح عبر تابي وتمارا. وأسعار الباقات منشورة في <a href="/packages/" style="color:var(--skyt);font-weight:600">صفحة الباقات والأسعار</a>.</p>
<h2>الموقع</h2><p>{E(ADDRESS)}. <a href="{MAPS}" target="_blank" rel="noopener" style="color:var(--skyt);font-weight:600">افتح الخريطة</a>.</p>
</div></div></section>
<section class="sec"><div class="wrap"><div class="st"><div><span class="kick">الأقسام</span><h2>أقسام المجمع</h2></div></div>{dept_grid()}</div></section>'''
    body += booking()
    page('/about/', 'عن مجمع الشفاء الكامل الطبي العام في ينبع', 'مجمع الشفاء الكامل الطبي العام في ينبع، شارع عمر بن الخطاب: طب عام وطوارئ ومختبر وأشعة على مدار 24 ساعة، و13 قسمًا وعيادة. نقبل التأمين الطبي والتقسيط عبر تابي وتمارا.',
         body, crumbs=[('/', 'الرئيسية'), ('/about/', 'من نحن')], prio='0.6')


def build_contact():
    hrs = ''.join(f'<li><span>{E(a)}</span><b class="n">{E(b)}</b></li>' for a, b in HOURS)
    body = page_head('تواصل معنا', 'اطلب موعدك أو استفسر عن خدمة أو سعر على الهاتف أو واتساب، أو أرسل طلب الحجز من النموذج.', chips=live_chip(), btns=False, kick='مجمع الشفاء')
    body += f'''<section class="sec" style="padding-top:8px"><div class="wrap"><div class="ig">
<a class="card ic-card" href="tel:{PHONE_TEL}" data-ch="phone" data-sec="contact"><span class="ic">{ic("phone")}</span><h3>اتصال</h3><p class="n" style="font-size:20px;color:var(--ink)"><bdi>{PHONE}</bdi></p><span class="more">اتصل الآن {ic("left")}</span></a>
<a class="card ic-card" href="{wa_link()}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="contact"><span class="ic" style="color:var(--wa)"><i class="br" aria-hidden="true">&#xf1d2;</i></span><h3>واتساب</h3><p class="n" style="font-size:20px;color:var(--ink)"><bdi>{WA_TXT}</bdi></p><span class="more">ابدأ المحادثة {ic("left")}</span></a>
<a class="card ic-card" href="mailto:{EMAIL}"><span class="ic">{ic("mail")}</span><h3>البريد الإلكتروني</h3><p style="color:var(--ink)">{EMAIL}</p><span class="more">أرسل رسالة {ic("left")}</span></a>
</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="ig" style="grid-template-columns:1fr">
<div class="card ic-card"><span class="ic">{ic("clock")}</span><h3>ساعات العمل</h3><ul>{hrs}</ul><p>{E(HOURS_CLINICS)}.</p></div></div>
<div class="map" style="margin-top:12px"><iframe src="{MAP_EMBED}" title="موقع مجمع الشفاء على الخريطة" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
<div class="btns" style="margin-top:12px"><a class="btn wa" href="{MAPS}" target="_blank" rel="noopener">{ic("pin")}افتح في خرائط جوجل</a></div></div></section>'''
    body += booking()
    page('/contact/', 'تواصل معنا – مجمع الشفاء الكامل الطبي في ينبع', 'تواصل مع مجمع الشفاء الكامل الطبي بينبع: هاتف 014 322 5499، واتساب 054 558 0231، البريد info@sheffamedical.com، شارع عمر بن الخطاب، ينبع.',
         body, crumbs=[('/', 'الرئيسية'), ('/contact/', 'تواصل معنا')], prio='0.7')


def build_corporate():
    body = page_head('خدمات الشركات والجهات', 'نخدم الشركات والمؤسسات في ينبع بالكشف الطبي للعمالة الوافدة، وفحوصات الرخص، وباقات التحاليل للموظفين، على مدار 24 ساعة.',
                     chips=live_chip(), visual=visual(icon='case'), btns=False, kick='للشركات')
    body += f'''<section class="sec" style="padding-top:8px"><div class="wrap"><div class="ig">
<a class="card ic-card" href="/labor-checks/"><span class="ic">{ic("badge")}</span><h3>الكشف الطبي للعمالة الوافدة</h3><p>الكشف الطبي للإقامة والبلدية بنماذجه المختلفة، مع التحاليل المطلوبة في نفس المكان.</p><span class="more">التفاصيل {ic("left")}</span></a>
<a class="card ic-card" href="/labor-checks/license/"><span class="ic">{ic("file")}</span><h3>فحوصات الرخص</h3><p>الكشف الطبي لرخصة القيادة، وفحص مناديب التوصيل، وفحص رخصة الصيد.</p><span class="more">التفاصيل {ic("left")}</span></a>
<a class="card ic-card" href="/lab/packages/"><span class="ic">{ic("lab")}</span><h3>باقات التحاليل للموظفين</h3><p>باقات تحاليل جاهزة بأسعار واضحة، ومختبر يعمل على مدار 24 ساعة.</p><span class="more">الباقات {ic("left")}</span></a>
</div></div></section>
<section class="sec"><div class="wrap"><div class="card book" style="grid-template-columns:1fr">
<div class="side"><span class="kick">طلب تعاقد</span><h2>تريد ترتيب فحوصات لموظفي شركتك؟</h2>
<p>أرسل اسم الجهة وعدد الموظفين ونوع الفحص المطلوب، ويتواصل معك فريق المجمع.</p>
<div class="btns" style="margin-top:16px"><a class="btn pri" href="mailto:{EMAIL}?subject={E("طلب تعاقد – خدمات الشركات")}">{ic("mail")}{EMAIL}</a>
<a class="btn wa" href="{wa_link("السلام عليكم، أرغب في الاستفسار عن التعاقد لفحوصات موظفي شركتنا.")}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="corporate"><i class="br" aria-hidden="true">&#xf1d2;</i>واتساب</a></div></div></div></div></section>'''
    faq, fld = faq_block([DEPTS['labor-checks']['faq'][0], FAQ_INS, FAQ_WHERE])
    body += faq
    page('/corporate/', 'خدمات الشركات – فحص العمالة والرخص في ينبع | مجمع الشفاء', 'خدمات مجمع الشفاء الكامل الطبي للشركات في ينبع: الكشف الطبي للعمالة الوافدة، فحوصات الرخص، وباقات التحاليل للموظفين، على مدار 24 ساعة.',
         body, ld=fld, crumbs=[('/', 'الرئيسية'), ('/corporate/', 'خدمات الشركات')], prio='0.7')


def build_careers():
    body = page_head('الوظائف', 'نرحب بانضمام الكفاءات الطبية والإدارية إلى فريق مجمع الشفاء في ينبع.', btns=False, visual=visual(icon='users'), kick='انضم إلينا')
    body += f'''<section class="sec" style="padding-top:8px"><div class="wrap"><div class="card book" style="grid-template-columns:1fr">
<div class="side"><h2>أرسل سيرتك الذاتية</h2><p>أرسل سيرتك الذاتية إلى بريد الموارد البشرية، واكتب في عنوان الرسالة المسمى الوظيفي الذي تتقدم له، وسنتواصل معك عند توفر فرصة مناسبة.</p>
<div class="btns" style="margin-top:16px"><a class="btn pri" href="mailto:{HR_EMAIL}?subject={E("طلب توظيف – ")}">{ic("mail")}{HR_EMAIL}</a></div></div></div></div></section>'''
    page('/careers/', 'الوظائف – مجمع الشفاء الكامل الطبي في ينبع', 'الوظائف في مجمع الشفاء الكامل الطبي بينبع: أرسل سيرتك الذاتية إلى hr@sheffamedical.com.',
         body, crumbs=[('/', 'الرئيسية'), ('/careers/', 'الوظائف')], prio='0.4')


def build_404():
    body = page_head('الصفحة غير موجودة', 'ربما تغيّر رابط الصفحة. يمكنك الرجوع إلى الرئيسية أو اختيار القسم الذي تبحث عنه.', btns=False)
    body += f'<section class="sec" style="padding-top:0"><div class="wrap"><div class="btns" style="margin-bottom:18px"><a class="btn pri" href="/">{ic("home")}الرئيسية</a></div>{dept_grid()}</div></section>' + booking()
    page('/404.html', 'الصفحة غير موجودة | مجمع الشفاء الكامل الطبي', 'الصفحة غير موجودة.', body, robots='noindex')


def build_sitemap():
    today = date.today().isoformat()
    urls = PAGES + [('/packages/', '0.8')] + [(f'/packages/{k}/', '0.7') for k in PKG]
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    xml += ''.join(f'<url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod><priority>{p}</priority></url>\n' for u, p in urls)
    (ROOT / 'sitemap.xml').write_text(xml + '</urlset>\n', encoding='utf-8')
    (ROOT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nDisallow: /book/admin/\nDisallow: /idara/\n\nSitemap: {SITE}/sitemap.xml\n', encoding='utf-8')


if __name__ == '__main__':
    build_home()
    build_departments_hub()
    for s in DEPT_ORDER:
        build_dept(s)
    for s in SERVICES:
        build_service(s)
    build_doctors()
    build_about()
    build_contact()
    build_corporate()
    build_careers()
    build_404()
    build_sitemap()
    print(len(PAGES), 'pages + 404, sitemap, robots')
