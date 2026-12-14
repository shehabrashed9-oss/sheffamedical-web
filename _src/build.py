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
import intro  # home-page film intro
import privacy  # privacy policy text, consent banner, booking consent line
try:
    from articles import ARTICLES
except ImportError:
    ARTICLES = []
try:
    from en import EN_URLS
except ImportError:
    EN_URLS = []

SITE = 'https://sheffamedical.com'
V = '20261214p'  # cache-buster for site.css / site.js
E = html.escape
SVC = json.load(open(SRC / 'data' / 'services.json', encoding='utf-8'))
DOC = {d[0]: dict(slug=d[0], name=d[1], short=d[2], g=d[3], title=d[4], dept=d[5], hl=d[6], bio=d[7], days=d[8], hours=d[9], x=DOC_EXTRA.get(d[0], {})) for d in DOCTORS}


def _yrs(d):
    """Years of experience as a number, for ordering (most experienced first; unknown last)."""
    import re as _re
    y = d['x'].get('years', '')
    n = _re.search(r'\d+', y)
    if not n:
        return 0
    n = int(n.group())
    return 2026 - n if 'منذ' in y else n


# Professional rank, read from the title's first word (consultant first, then specialist, registrar, doctor).
RANKS = [('استشاري', 0), ('أخصائي', 1), ('نائب', 2), ('طبيب', 3)]


def rank(d):
    t = d['title']
    for w, n in RANKS:
        if t.startswith(w):
            return n, t.split()[0]
    return 4, t


def tline(d):
    """One title format everywhere: «اللقب | التخصص»."""
    n, w = rank(d)
    dep = DEPTS[d["dept"]]["name"]
    return dep if n == 3 else f'{w} | {dep}'  # plain «طبيب/طبيبة» is dropped


# Order: by department (site order), then rank, then years of experience.
# Most years of experience first (Shehab's call); ties broken by rank, then department order.
DOC = dict(sorted(DOC.items(), key=lambda kv: (-_yrs(kv[1]), rank(kv[1])[0], DEPT_ORDER.index(kv[1]['dept']) if kv[1]['dept'] in DEPT_ORDER else 99)))
PAGES = []  # (url, priority)


def initials(name):
    w = [x for x in name.replace('د.', '').split() if x not in ('السيدة',)]
    return w[0][0] if w else 'ش'


def sar():
    return '<i class="sar" role="img" aria-label="ريال">&#xe900;</i>'


def map_ph(title='موقع مجمع الشفاء على الخريطة', label='اعرض الخريطة'):
    """Map placeholder: a link to Google Maps that site.js swaps for the embedded map on tap (no Maps scripts until then)."""
    return (f'<a class="map-ph" href="{MAPS}" target="_blank" rel="noopener" data-map="{E(MAP_EMBED)}" data-title="{E(title)}">'
            f'{ic("pin")}<span>{E(label)}</span></a>')


def ic(k, cls=''):
    return f'<i class="si{(" " + cls) if cls else ""}" aria-hidden="true">{I[k]}</i>'


# ---------------------------------------------------------------- packages (read approved prices)
# The approved package pages are kept as sources in _src/data/packages_src/; the /packages/ pages are rebuilt from them.
PKSRC = ROOT / '_src' / 'data' / 'packages_src'

def read_pkgs(sec):
    h = (PKSRC / f'{sec}.html').read_text(encoding='utf-8')
    items = []
    for m in re.finditer(r'<article class="pk">(.*?)</article>', h, re.S):
        a = m.group(1)
        name = re.sub(r'<[^>]+>', '', re.search(r'<h2>(.*?)</h2>', a, re.S).group(1)).strip()
        price = re.search(r'<span class="now"><b>([\d,]+)</b>', a).group(1)
        code = re.search(r'كود (\d+)', a)
        inc = re.search(r'<span class="inc">(.*?)</span>', a, re.S)
        bdg = re.search(r'class="was"[^>]*>(.*?)</span>', a, re.S)
        items.append(dict(group=None, name=html.unescape(name), price=price, code=code.group(1) if code else '',
                          inc=html.unescape(re.sub(r'<[^>]+>', '', inc.group(1))).strip() if inc else '',
                          badge=html.unescape(re.sub(r'<[^>]+>', '', bdg.group(1))).strip() if bdg else ''))
    for p in re.finditer(r'<div class="panel"><h2 class="gh">(.*?)</h2><ul class="rows">(.*?)</ul>', h, re.S):
        g = html.unescape(re.sub(r'<[^>]+>', '', p.group(1))).strip()
        for li in re.finditer(r'<li><div class="rn">(.*?)(<em.*?</em>)?</div><div class="rp">(?:<s>.*?</s>)?<b>([\d,]+)</b>', p.group(2), re.S):
            items.append(dict(group=g, name=html.unescape(re.sub(r'<[^>]+>', '', li.group(1))).strip(), price=li.group(3), code='', inc='',
                              badge=html.unescape(re.sub(r'<[^>]+>', '', li.group(2) or '')).strip()))
    return items


def pkg_min(sec):
    h = (PKSRC / 'index.html').read_text(encoding='utf-8')
    m = re.search(r'href="' + sec + r'/".*?<small>(.*?)</small>', h, re.S)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', m.group(1)))
    n = re.search(r'من\s*([\d,]+)', t)
    cnt = t.split('·')[0].strip()
    return cnt, (n.group(1) if n else '')


PKGINFO = {k: pkg_min(k) for k in PKG}
PKGITEMS = {k: read_pkgs(k) for k in PKG}


# ---------------------------------------------------------------- layout
NAV = [('/', 'الرئيسية', 'home'), ('/about/', 'من نحن', 'info'), ('/departments/', 'الأقسام', 'hosp'),
       ('/packages/', 'الباقات والأسعار', 'file'), ('/doctors/', 'الأطباء', 'doc'), ('/corporate/', 'خدمات الشركات', 'case'),
       ('/contact/', 'تواصل معنا', 'phone')]

# one-line blurbs for the home services rail (taken from each department's description)
BLURB = {
    'general-practice': 'كشف وتشخيص وعلاج للكبار والأطفال 24 ساعة من السبت إلى الخميس.',
    'emergency': 'الحالات العاجلة والجروح والمحاليل وتخطيط القلب 24 ساعة من السبت إلى الخميس.',
    'internal-medicine': 'متابعة السكر والضغط والغدة الدرقية والجهاز الهضمي.',
    'pediatrics': 'كشف ومتابعة وعلاج الالتهابات وأمراض الجهاز التنفسي عند الأطفال.',
    'obgyn': 'متابعة الحمل بالسونار، واللولب، ومتابعة الهرمونات وتأخر الحمل.',
    'ophthalmology': 'فحص شامل وقياس النظر وضغط العين وفحص قاع العين.',
    'ent': 'قياس السمع، وتنظيف وغسيل الأذن، ومنظار الأنف.',
    'orthopedics': 'آلام المفاصل والظهر والكسور، والحقن المفصلية والجبس.',
    'dermatology': 'علاج الأمراض الجلدية، وليزر إزالة الشعر، والبوتوكس والفيلر.',
    'dental': 'الحشوات التجميلية وعلاج العصب والتنظيف وأسنان الأطفال.',
    'lab': 'تحاليل الدم والسكر والهرمونات والفيتامينات 24 ساعة من السبت إلى الخميس.',
    'radiology': 'الأشعة السينية والسونار للبطن والحمل والمفاصل.',
    'labor-checks': 'الكشف الطبي للإقامة والبلدية وفحوصات الرخص.',
}

WA_MENU = [  # floating WhatsApp menu: (label, icon, prefilled message or link)
    ('حجز موعد', 'cal', 'السلام عليكم، أرغب في حجز موعد في مجمع الشفاء.'),
    ('الاستفسار عن سعر خدمة', 'file', 'السلام عليكم، أرغب في الاستفسار عن سعر خدمة.'),
    ('التأمين والتقسيط', 'shield', 'السلام عليكم، أرغب في الاستفسار عن التأمين الطبي أو التقسيط.'),
    ('نتائج التحاليل والأشعة', 'lab', 'السلام عليكم، أرغب في الاستفسار عن نتيجة تحليل أو أشعة.'),
    ('شكوى أو اقتراح', 'info', 'السلام عليكم، لدي شكوى أو اقتراح.'),
]


def wa_link(text=None):
    from urllib.parse import quote
    return f'https://wa.me/{WA}' + (f'?text={quote(text)}' if text else '')


def topbar(cur='/'):
    soc = ''.join(f'<a href="{u}" target="_blank" rel="noopener" data-ch="{c}" data-sec="topbar" aria-label="{l}"><i class="br" aria-hidden="true">{g}</i></a>' for c, u, g, l in SOCIAL)
    return f'''<div class="tb"><div class="wrap"><div class="in">
<span class="tb-live" data-live><span>مفتوح 24 ساعة · السبت – الخميس</span></span>
<a class="tb-ph" href="tel:{PHONE_TEL}" data-ch="phone" data-sec="topbar">{ic("phone")}<bdi class="n">{PHONE}</bdi></a>
<span class="tb-soc">{soc}</span>
{f'<a class="tb-lang" href="/en{cur}" hreflang="en" lang="en">EN</a>' if EN_URLS else ""}
<button type="button" class="tb-th" data-theme-toggle aria-label="الوضع الليلي" aria-pressed="false"><svg class="mo" viewBox="0 0 24 24" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg><svg class="su" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.5"/><path d="M12 1.5v2.5M12 20v2.5M1.5 12H4M20 12h2.5M4.6 4.6l1.8 1.8M17.6 17.6l1.8 1.8M4.6 19.4l1.8-1.8M17.6 6.4l1.8-1.8"/></svg></button></div></div></div>'''


def header(cur):
    """The /v2/ floating pill nav on every page (styles: assets/v2k.css, scoped under .v2k)."""
    import build_v2 as v2
    main = [('/departments/', 'الأقسام'), ('/doctors/', 'الأطباء'), ('/offers/', 'العروض'), ('/packages/', 'الباقات والأسعار'),
            ('/insurance/', 'التأمين'), ('/contact/', 'تواصل معنا')]

    def link(u, t):
        on = ' aria-current="page"' if cur.startswith(u) else ''
        return f'<a href="{u}"{on}>{E(t)}</a>'
    a = ''.join(link(u, t) for u, t in main)
    more = ''.join(link(u, t) for u, t in v2.MORE)
    en = f'/en{cur if cur in EN_URLS else "/"}'
    prefs = (f'<div class="nv-pf"><div class="nv-lang" role="group" aria-label="اللغة"><span aria-current="true">عربي</span>'
             f'<a href="{en}" hreflang="en" lang="en">English</a></div>'
             f'<button type="button" class="nv-th" data-theme-toggle aria-pressed="false">{v2.MOON}{v2.SUN}<span>الوضع الليلي</span></button></div>')
    return (f'<div class="v2k v2k-nv"><header class="nv" data-nv><a class="nv-lg" href="/" aria-label="مجمع الشفاء – الرئيسية"><img src="/assets/logo.svg" alt="مجمع الشفاء" width="96" height="40"></a>'
            f'<nav class="nv-l" aria-label="القائمة الرئيسية">{a}'
            f'<div class="nv-mr"><button type="button" class="nv-mb" aria-expanded="false" aria-controls="nvmore">المزيد <i aria-hidden="true"></i></button>'
            f'<div class="nv-mp" id="nvmore" hidden><div class="nv-mg">{more}</div></div></div></nav>'
            f'<div class="nv-tp">{prefs}</div>'
            f'<a class="nv-cta" href="/e-services/" data-book>احجز الآن {v2.arrow()}</a>'
            f'<button class="nv-m" type="button" aria-expanded="false" aria-controls="nvd" aria-label="القائمة"><span></span><span></span></button>'
            f'<div class="nv-d" id="nvd" hidden>{a}<details class="nv-dm"><summary>المزيد</summary>{more}</details>{prefs}'
            f'<a class="nv-cta" href="/e-services/" data-book>احجز موعدك {v2.arrow()}</a></div></header></div>')


def ft_fold(items, more='عرض المزيد', less='عرض أقل', keep=3):
    """Footer list: first `keep` links, the rest behind an arrow (native <details>, works without JS)."""
    head, rest = ''.join(items[:keep]), ''.join(items[keep:])
    if not rest:
        return f'<ul>{head}</ul>'
    return (f'<ul>{head}</ul><details class="ft-more"><summary><span class="o">{more}</span><span class="c">{less}</span>'
            f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></summary><ul>{rest}</ul></details>')


def footer():
    deps = [f'<li><a href="/{s}/">{E(DEPTS[s]["name"])}</a></li>' for s in DEPT_ORDER]
    hrs = ''.join(f'<li>{E(a)}: <span class="n">{E(b)}</span></li>' for a, b in HOURS)
    soc = ''.join(f'<a href="{u}" target="_blank" rel="noopener" data-ch="{c}" aria-label="{l}"><i class="br" aria-hidden="true">{g}</i></a>' for c, u, g, l in SOCIAL)
    links = [f'<li><a href="{u}">{t}</a></li>' for u, t, _ in NAV[1:]] + [
        f'<li><a href="{u}">{t}</a></li>' for u, t in [('/e-services/', 'الخدمات الإلكترونية'), ('/tools/', 'الحاسبات الطبية'), ('/insurance/', 'التأمين والتقسيط'), ('/articles/', 'مقالات طبية'), ('/faq/', 'الأسئلة الشائعة'), ('/feedback/', 'الشكاوى والاقتراحات'), ('/careers/', 'الوظائف')]]
    import build_v2 as v2
    return f'''<div class="v2k">{v2.footer()}</div>
<nav class="dock" aria-label="تواصل سريع"><button type="button" class="w2" data-fab aria-controls="fab-panel" aria-expanded="false"><i class="br" aria-hidden="true">&#xf1d2;</i><span>احجز عبر واتساب</span></button>
<a class="call2" href="tel:{PHONE_TEL}" data-ch="phone" data-sec="dock" aria-label="اتصال {PHONE}">{ic("phone")}<span>اتصال</span></a></nav>
{book_sheet()}
{wa_fab()}
{privacy.banner('ar')}'''


def wa_fab():
    opts = ''.join(f'<a href="{wa_link(m)}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="fab:{E(l)}">{ic(k)}<span>{E(l)}</span>{ic("left", "go")}</a>' for l, k, m in WA_MENU)
    opts += f'<a href="/packages/">{ic("file")}<span>الباقات والأسعار</span>{ic("left", "go")}</a>'
    return f'''<div class="fab">
<div class="fab-panel" id="fab-panel" role="dialog" aria-label="تواصل معنا على واتساب" hidden>
<div class="fab-hd"><i class="br" aria-hidden="true">&#xf1d2;</i><div><b>مرحبًا بك في مجمع الشفاء</b><span>اختر الخدمة المطلوبة، فتُفتح لك رسالة واتساب جاهزة</span></div>
<button type="button" class="fab-x" data-fab-close aria-label="إغلاق">{ic("close")}</button></div>
<div class="fab-list">{opts}</div>
<p class="fab-ft"><span class="n">{E(HOURS[0][0])}: {E(HOURS[0][1])} · {E(HOURS[1][0])}: {E(HOURS[1][1])}</span></p></div>
<div class="fab-stack"><button type="button" class="totop" aria-label="العودة إلى الأعلى"><svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="21"/><circle class="pg" cx="24" cy="24" r="21"/></svg>{ic("left")}</button>
<a class="fab-call" href="tel:{PHONE_TEL}" data-ch="phone" data-sec="floating" aria-label="اتصل بنا {PHONE}"><span class="ping"></span>{ic("phone")}</a>
<button type="button" class="fab-btn" data-fab aria-controls="fab-panel" aria-expanded="false" aria-label="تواصل معنا على واتساب"><span class="ping"></span><i class="br" aria-hidden="true">&#xf1d2;</i></button></div></div>'''


# Consent (TASK-PRIVACY 3.4, Dec 2026): Consent Mode v2 defaults to denied, and gtm.js (which loads the Meta,
# TikTok and Snapchat pixels and GA4) is not requested at all until the visitor presses «قبول» (assets/consent.js
# calls sfTags) or a stored acceptance under 6 months old exists (localStorage sf_consent). The old noscript
# iframe is gone: without JS there is no way to consent, so nothing loads.
# GTM (container GTM-WC9KP74G, the only tag). The dataLayer and the gtm.start push are created at once in
# the head, so every push from site.js / book.js / chat.js (booking, WhatsApp, phone clicks) queues and GTM
# replays it. Only the gtm.js file itself waits until after the window 'load' event and then the next idle
# moment (requestIdleCallback, 2000 ms timeout; setTimeout 1 where it is missing), so its ad tags no longer
# compete with the first paint and scripts on phones. The noscript iframe after <body> is unchanged.
GTM = ("<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}"
       "gtag('consent','default',{ad_storage:'denied',analytics_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'});"
       "(function(w,d,l,i){w.sfTags=function(){if(w.sfTagsOn)return;w.sfTagsOn=1;"
       "gtag('consent','update',{ad_storage:'granted',analytics_storage:'granted',ad_user_data:'granted',ad_personalization:'granted'});"
       "w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});"
       "function g(){var j=d.createElement('script');j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i;d.head.appendChild(j)}"
       "function q(){if('requestIdleCallback' in w){w.requestIdleCallback(g,{timeout:2000})}else{setTimeout(g,1)}}"
       "if(d.readyState=='complete'){q()}else{w.addEventListener('load',q)}};"
       "try{var c=JSON.parse(localStorage.getItem('sf_consent')||'null');if(c&&c.v=='granted'&&Date.now()-c.t<15811200000)w.sfTags()}catch(e){}"
       "})(window,document,'dataLayer','GTM-WC9KP74G');</script>")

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
        'hasMap': MAPS,
        'sameAs': [u for _, u, _, _ in SOCIAL],
        'department': [{'@type': 'MedicalClinic', 'name': DEPTS[s]['name'], 'url': f'{SITE}/{s}/'} for s in DEPT_ORDER],
    }


SVC_FOLD = 15  # longer service lists (the lab has 170+) start closed behind one arrow bar so the page stays short


def svc_chips(names, en=False):
    """Service chips. Lists over SVC_FOLD sit closed inside <details> (still in the HTML for search engines);
    tapping the bar opens them. Lists over 30 also get a filter box inside."""
    li = ''.join(f'<li>{E(n)}</li>' for n in names)
    if len(names) <= SVC_FOLD:
        return f'<ul class="svc3">{li}</ul>'
    lab = (f'Show all {len(names)} services', 'Hide the services', 'Search the services', 'No match. Call us to ask.') if en else           (f'عرض كل الخدمات ({len(names)})', 'إخفاء الخدمات', 'ابحث عن خدمة أو تحليل', 'لا توجد نتيجة مطابقة. اتصل بنا للاستفسار.')
    flt = (f'<label class="svcf"><span class="sr-only">{lab[2]}</span><input type="search" placeholder="{lab[2]}" autocomplete="off"></label>'
           if len(names) > 30 else '')
    return (f'<details class="svcm"><summary><span class="o">{lab[0]}</span><span class="c">{lab[1]}</span></summary>'
            f'<div class="svcw">{flt}<ul class="svc3">{li}</ul><p class="svcn" hidden>{lab[3]}</p></div></details>')

def page(url, title, desc, body, ld=None, crumbs=None, og_img='/assets/og.jpg', prio='0.7', robots=None):
    if len(title) > 62:
        title = (title.replace(' | مجمع الشفاء الكامل الطبي – ينبع', ' | مجمع الشفاء – ينبع')
                 .replace(' | مجمع الشفاء الكامل الطبي', ' | مجمع الشفاء').replace(' | مجمع الشفاء الطبي', ' | مجمع الشفاء')
                 .replace(' – مجمع الشفاء في ينبع', ' | مجمع الشفاء'))
    if len(title) > 65 and title.endswith(' | مجمع الشفاء'):  # Google cuts titles past ~65 characters
        title = title[:-len(' | مجمع الشفاء')]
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
{f'<link rel="alternate" hreflang="ar" href="{SITE}{url}"><link rel="alternate" hreflang="en" href="{SITE}/en{url}"><link rel="alternate" hreflang="x-default" href="{SITE}{url}">' if url in EN_URLS else ''}
<meta name="theme-color" content="#F4FAFD">
<script>try{{var t=localStorage.getItem('theme');if(t=='dark'){{document.documentElement.dataset.theme='dark';document.querySelector('meta[name=theme-color]').content='#0D1318'}}}}catch(e){{}}</script>
<link rel="icon" href="/assets/favicon.png">
<link rel="preload" href="/fonts/tajawal-ar-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/tajawal-ar-800.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css?v={V}">
{intro.head_script() + intro.css_link(V) if url == "/" else ""}
<link rel="stylesheet" href="/assets/book.css?v={V}" media="print" onload="this.media='all'"><noscript><link rel="stylesheet" href="/assets/book.css?v={V}"></noscript>
<link rel="stylesheet" href="/assets/chat.css?v={V}" media="print" onload="this.media='all'"><noscript><link rel="stylesheet" href="/assets/chat.css?v={V}"></noscript>
<link rel="stylesheet" href="/assets/v2k.css?v={V}">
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
<body{' class="home"' if url == "/" else ""}>
{intro.overlay("ar") if url == "/" else ""}
<a class="skip" href="#main">تخطَّ إلى المحتوى</a>
{header(url)}
<main id="main" tabindex="-1">
{place_crumbs(body, crumbs)}
</main>
{footer()}
<script src="/assets/site.js?v={V}" defer></script>
<script src="/assets/motion.js?v={V}" defer></script>
<script src="/assets/book.js?v={V}" defer></script>
<script src="/assets/chat.js?v={V}" defer></script>
<script src="/assets/v2k.js?v={V}" defer></script>
<script src="/assets/consent.js?v={V}" defer></script>
{intro.js_tag(V) if url == "/" else ""}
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


def place_crumbs(body, crumbs):
    """Breadcrumbs go inside the dark page banner when the page has one, else above the content."""
    if not crumbs:
        return body.replace('<!--crumbs-->', '')
    items = ''.join((f'<li><a href="{u}">{E(n)}</a></li>' if i < len(crumbs) - 1 else f'<li aria-current="page">{E(n)}</li>') for i, (u, n) in enumerate(crumbs))
    nav = f'<nav aria-label="مسار التنقل"><ol class="crumbs">{items}</ol></nav>'
    if '<!--crumbs-->' in body:
        return body.replace('<!--crumbs-->', nav, 1).replace('<!--crumbs-->', '')
    return crumb_html(crumbs) + body


def crumb_html(crumbs):
    items = ''.join((f'<li><a href="{u}">{E(n)}</a></li>' if i < len(crumbs) - 1 else f'<li aria-current="page">{E(n)}</li>') for i, (u, n) in enumerate(crumbs))
    return f'<div class="wrap" style="padding-top:8px"><nav aria-label="مسار التنقل"><ol class="crumbs">{items}</ol></nav></div>'


# ---------------------------------------------------------------- components
def live_chip():
    return '<span class="chip live" data-live><span>مفتوح 24 ساعة · السبت – الخميس</span></span>'


def dept_card(s):
    d = DEPTS[s]
    sub = f'<small class="h24">{ic("clock")}24 ساعة · السبت–الخميس</small>' if d['h24'] else f'<small>{ic("clock")}صباحي ومسائي</small>'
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
    badge = f'<span class="from">يبدأ من <bdi class="n">{mn}</bdi> {sar()}</span>' if mn else ''
    return (f'<a class="{cls}" href="/packages/{k}/"><span class="im">{img}{badge}</span>'
            f'<span class="t"><b>{E(title)}</b><small>{E(cnt)}</small><span class="go">شاهد الباقات {ic("left")}</span></span></a>')


def pkg_grid(keys):
    return '<div class="pg">' + ''.join(pkg_card(k) for k in keys) + '</div>'


def doc_av(d, cls='av'):
    """The doctor's own photo when one was sent, otherwise the first letter of the name (never a stock picture)."""
    p = d['x'].get('photo')
    if p:
        return f'<img class="av dph" src="/assets/doctors/{p}.webp?v=p2" alt="" width="660" height="876" loading="lazy">'
    return f'<span class="{cls}{" f" if d["g"] == "f" else ""}" aria-hidden="true">{initials(d["name"])}</span>'


YRB0 = '<span class="yrb yrb-0" aria-hidden="true"></span>'  # keeps the row when a doctor sent no years


def doc_card(d):
    """Al-Wasj doctor card: framed square photo with the department and an experience box on it, name and
    «rank | specialty», a details box (first qualification, main focus, days, full-profile link), full-width book button."""
    dep = DEPTS[d['dept']]['name']
    x = d['x']
    url = f'/doctors/{d["slug"]}/'
    wa = wa_link(f'السلام عليكم، أرغب في حجز موعد مع {d["name"]} ({dep}) في مجمع الشفاء.')
    q = ' '.join([d['name'], d['title'], dep] + d['hl'])
    n = _yrs(d)
    yrb = (f'<span class="yrb"><b class="n" dir="ltr">{n}{"+" if "تزيد" in x["years"] or "أكثر" in x["years"] else ""}</b>'
           f'<span>{"أعوام" if 3 <= n <= 10 else "عامًا"} من الخبرة</span></span>') if n else ''
    rows = [('badge', x['quals'][0] if x.get('quals') else '')] + [('shield', '، '.join(d['hl'][:2])), ('cal', d['days'])]
    did = f'dd-{d["slug"]}'
    tt = f'<p class="tt">{E(d["title"])}</p>'  # full title: rank + specialty, e.g. «أخصائي الباطنة», «طبيب عام»
    if x.get('member'):  # a membership line the doctor asked to show on the card
        tt += f'<p class="tm">{E(x["member"])}</p>'
    return (f'<article class="card drc wc" data-dept="{d["dept"]}" data-g="{d["g"]}" data-q="{E(q)}">'
            f'<a class="pv" href="{url}" tabindex="-1" aria-hidden="true"><span class="fr">{doc_av(d)}</span>'
            f'</a>'
            f'<div class="nm"><h3><a href="{url}">{E(d["name"])}</a></h3>{tt}</div>'
            f'<button type="button" class="dtg" aria-expanded="false" aria-controls="{did}">التفاصيل{ic("left")}</button>'
            f'<div class="dt" id="{did}"><div class="dtop"><span class="dep">{E(dep)}</span>{yrb or YRB0}</div>' + ''.join((f'<p>{ic(i)}<span>{E(t)}</span></p>' if t else '<p class="ph" aria-hidden="true"></p>') for i, t in rows) +
            f'<a class="more" href="{url}">عرض الملف الكامل{ic("left")}</a></div>'
            f'<a class="btn bk" href="{wa}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="doctor_card" data-book data-dept="{d["dept"]}" data-doc="{E(d["name"])}">{ic("cal")}احجز موعدك</a></article>')

def doc_grid(docs):
    return '<div class="drg">' + ''.join(doc_card(d) for d in docs) + '</div>'


def rail(items_html, label):
    """Horizontal scroller with previous/next buttons (Al-Wasj style carousel row)."""
    return (f'<div class="rail" data-rail><div class="rail-tr" tabindex="0" role="region" aria-label="{E(label)}">{items_html}</div>'
            f'<div class="rail-nav"><button type="button" class="rb prev" data-dir="-1" aria-label="السابق">{ic("left")}</button>'
            f'<button type="button" class="rb next" data-dir="1" aria-label="التالي">{ic("left")}</button></div></div>')


def sec_head(kick, h2, p='', link=None):
    a = f'<a class="btn gh" href="{link[0]}">{link[1]} {ic("left")}</a>' if link else ''
    return f'<div class="st"><div><span class="kick">{kick}</span><h2>{h2}</h2>{f"<p>{p}</p>" if p else ""}</div>{a}</div>'


def dept_rcard(s):
    d = DEPTS[s]
    top = (f'<img src="/packages/img/{d["photo"]}-s.webp" alt="" loading="lazy" width="360" height="480">' if d['photo']
           else '<span class="ph-ic"></span>')
    h = f'<small class="h24">{ic("clock")}24 ساعة · السبت–الخميس</small>' if d['h24'] else f'<small>{ic("clock")}صباحي ومسائي</small>'
    return (f'<a class="card rc" href="/{s}/"><span class="top">{top}<span class="ic">{ic(d["icon"])}</span></span>'
            f'<span class="bd"><b>{E(d["name"])}</b><span>{E(BLURB[s])}</span>{h}</span></a>')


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
<div class="side"><span class="kick">استفسار</span><h2>استفسر في دقيقة</h2>
<p>اكتب بياناتك واضغط إرسال، فتُفتح لك رسالة واتساب جاهزة إلى خدمة العملاء، ويتواصلون معك لتأكيد الموعد.</p>
<ul><li>{ic("phone")}<span>اتصال: <a href="tel:{PHONE_TEL}" data-ch="phone" data-sec="booking"><bdi class="n">{PHONE}</bdi></a></span></li>
<li><i class="br" aria-hidden="true">&#xf1d2;</i><span>واتساب: <a href="{wa_link()}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="booking"><bdi class="n">{WA_TXT}</bdi></a></span></li>
<li>{ic("clock")}<span class="n">{E(hrs)}</span></li>
<li>{ic("shield")}<span>نقبل التأمين الطبي، والتقسيط متاح عبر تابي وتمارا</span></li></ul></div>
<form class="bf" method="post" novalidate data-docs="{docs_attr}">
<div class="fld half"><label for="bf-name">الاسم</label><input id="bf-name" name="name" autocomplete="name" required></div>
<div class="fld half"><label for="bf-tel">رقم الجوال</label><input id="bf-tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" dir="ltr" style="text-align:right" placeholder="05xxxxxxxx" required></div>
<div class="fld half"><label for="bf-dept">القسم</label><select id="bf-dept" name="dept" required><option value="">اختر القسم</option>{opts}</select></div>
<div class="fld half"><label for="bf-doc">الطبيب <em>(اختياري)</em></label><select id="bf-doc" name="doctor">{doc_opt}</select></div>
<div class="fld half"><label for="bf-day">اليوم المناسب <em>(اختياري)</em></label><input id="bf-day" name="day" type="date"></div>
<div class="fld half"><span style="font-size:14px;font-weight:600">الفترة <em style="font-style:normal;color:var(--mut);font-weight:400">(اختياري)</em></span>
<div class="seg" role="radiogroup" aria-label="الفترة"><label><input type="radio" name="period" value="صباحًا"><span>صباحًا</span></label><label><input type="radio" name="period" value="مساءً"><span>مساءً</span></label></div></div>
<div class="fld"><span style="font-size:14px;font-weight:600">طريقة الدفع <em style="font-style:normal;color:var(--mut);font-weight:400">(اختياري)</em></span>
<div class="seg" role="radiogroup" aria-label="طريقة الدفع"><label><input type="radio" name="pay" value="كاش"><span>كاش</span></label><label><input type="radio" name="pay" value="تأمين"><span>تأمين</span></label></div></div>
<div class="fld"><label for="bf-notes">ملاحظات <em>(اختياري)</em></label><textarea id="bf-notes" name="notes" rows="3"></textarea></div>
<p class="err" role="alert">اكتب الاسم ورقم الجوال واختر القسم لإكمال الطلب.</p>
<div class="fld">{privacy.agree('ar', 'bf')}</div>
<p class="err" data-agree-err role="alert">{privacy.agree_msg('ar')}</p>
<div class="go"><button class="btn pri" type="submit"><i class="br" aria-hidden="true">&#xf1d2;</i>أرسل الطلب على واتساب</button></div>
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
    # one flat list of the clinic's services (no groups), as compact chips
    seen = []
    for _, names in out:
        seen += [n for n in names if n not in seen]
    return f'<section class="sec"><div class="wrap"><div class="st"><div><span class="kick">ماذا نقدّم</span><h2>{title}</h2></div></div>{svc_chips(seen)}</div></section>'


def of_card(name, price, sub='', badge='', code='', label='احجز العرض', what='عرض', full=None):
    """One price card in the /offers/ card style (.of in assets/v2.css), with a WhatsApp booking button."""
    msg = f'السلام عليكم، أرغب في حجز {what} «{full or name}»' + (f' {sub}' if what != 'عرض' and sub else '') + (f' (كود {code})' if code else '') + ' في مجمع الشفاء.'
    hot = ' hot' if badge.startswith('وفّر') else ''
    return (f'<article class="of"><div class="of-h">{f"<span class=\"of-b{hot}\">{E(badge)}</span>" if badge else ""}'
            f'{f"<span class=\"of-c n\">كود {E(code)}</span>" if code else ""}</div>'
            f'<h3>{E(name)}</h3>{f"<p>{E(sub)}</p>" if sub else ""}'
            f'<div class="of-f"><b class="of-p"><span class="n">{E(price)}</span> {sar()}</b>'
            f'<a class="of-w" href="{wa_link(msg)}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="prices">'
            f'<i class="br" aria-hidden="true">&#xf1d2;</i> {label}</a></div></article>')


def of_grid(groups):
    """Groups of price cards: [(group title or None, cards html)], wrapped so the /offers/ card styles apply."""
    out = ''.join((f'<h3 class="of-gh">{E(g)}</h3>' if g else '') + f'<div class="of-g">{c}</div>' for g, c in groups)
    return f'<div class="v2k ofw">{out}</div>'


def price_block(sec, flt=None, mode=None, title=None):
    items = PKGITEMS[sec]
    if flt:
        items = [x for x in items if re.search(flt, x['name']) or (x['group'] and re.search(flt, x['group']))]
    if not items:
        return ''
    limit = None if mode == 'all' else 6
    shown = items if limit is None else items[:limit]
    groups = []
    for x in shown:
        if not groups or groups[-1][0] != x['group']:
            groups.append([x['group'], ''])
        nm = f'{x["group"]} — {x["name"]}' if x['group'] else x['name']
        groups[-1][1] += of_card(x['name'], x['price'], x['inc'], x['badge'], x['code'], full=nm)
    more = f'<a class="btn wa" href="/packages/{sec}/">كل {E(PKG[sec][0])} وتفاصيلها {ic("left")}</a>'
    return f'''<section class="sec"><div class="wrap"><div class="st"><div><span class="kick">الأسعار</span><h2>{E(title or PKG[sec][0])}</h2>
<p>الأسعار من قائمة أسعار المجمع المعتمدة.</p></div><span class="vat">الأسعار غير شاملة ضريبة القيمة المضافة <bdi class="n" dir="ltr">15%</bdi></span></div>
{of_grid(groups)}<div class="btns" style="margin-top:18px">{more}</div></div></section>'''


def book_sheet():
    """Three-step booking sheet (department → doctor and time → name). It composes a WhatsApp message; nothing is stored.
    Any element with data-book opens it (data-dept / data-doc prefill); without JS those links go to /e-services/."""
    deps = [dict(s=s, n=DEPTS[s]['name'], d=[d['name'] for d in DOC.values() if d['dept'] == s]) for s in DEPT_ORDER]
    rows = ''.join(
        f'<li><button type="button" data-pick="{s}"><span class="ic">{ic(DEPTS[s]["icon"])}</span><b>{E(DEPTS[s]["name"])}</b>'
        f'<small>{"24 ساعة · السبت–الخميس" if DEPTS[s]["h24"] else "صباحي ومسائي"}</small>{ic("left", "go")}</button></li>' for s in DEPT_ORDER)
    rows += f'<li><button type="button" data-pick=""><span class="ic">{ic("info")}</span><b>لست متأكدًا من القسم</b><small>نوجّهك للقسم المناسب</small>{ic("left", "go")}</button></li>'
    chip = lambda g, v: f'<button type="button" class="bs-c" data-g="{g}" aria-pressed="false">{v}</button>'
    return f'''<div class="bs" id="book-sheet" role="dialog" aria-modal="true" aria-labelledby="bs-t" hidden data-depts="{E(json.dumps(deps, ensure_ascii=False))}" data-wa="{WA}">
<div class="bs-scrim" data-bs-close></div>
<div class="bs-p" tabindex="-1"><span class="bs-grab" aria-hidden="true"></span>
<div class="bs-hd"><button type="button" class="bs-back" aria-label="رجوع" hidden>{ic("left")}</button>
<div class="bs-ti"><p class="bs-k">حجز موعد · الخطوة <bdi class="n" data-sn>1</bdi> من <bdi class="n">3</bdi></p><h2 id="bs-t" data-st>اختر القسم</h2></div>
<button type="button" class="bs-x" data-bs-close aria-label="إغلاق">{ic("close")}</button></div>
<div class="bs-prog" aria-hidden="true"><i class="on"></i><i></i><i></i></div>
<div class="bs-b">
<div data-step="1"><ul class="bs-dl">{rows}</ul></div>
<div data-step="2" hidden><div class="bs-g" data-docw><h3>الطبيب</h3><div class="bs-cs" data-docs></div></div>
<div class="bs-g"><h3>اليوم المناسب</h3><div class="bs-cs">{chip("day", "أقرب موعد")}{chip("day", "اليوم")}{chip("day", "غدًا")}{chip("day", "خلال الأسبوع")}</div></div>
<div class="bs-g"><h3>الفترة</h3><div class="bs-cs">{chip("per", "صباحًا")}{chip("per", "مساءً")}{chip("per", "أي وقت")}</div></div>
<button type="button" class="bs-go" data-next>متابعة {ic("left")}</button></div>
<div data-step="3" hidden><label class="bs-f"><span>الاسم</span><input name="bs-name" autocomplete="name" placeholder="اكتب اسمك"></label>
<dl class="bs-sum" data-sum></dl>{privacy.agree('ar', 'bs')}<p class="bs-err" role="alert" data-agree-msg="{E(privacy.agree_msg('ar'))}"></p>
<button type="button" class="bs-go wa" data-send><i class="br" aria-hidden="true">&#xf1d2;</i>أرسل الطلب على واتساب</button>
<a class="bs-alt" href="tel:{PHONE_TEL}" data-ch="phone" data-sec="book_sheet">{ic("phone")}أو اتصل: <bdi class="n">{PHONE}</bdi></a>
</div>
<div data-step="4" hidden><div class="bs-ok"><span class="ic">{ic("check")}</span><h3>جهّزنا رسالتك على واتساب</h3>
<p>اضغط «إرسال» في واتساب، ويرد عليك فريق خدمة العملاء لتأكيد الموعد. إذا لم يفتح واتساب، استخدم الزر بالأسفل.</p>
<a class="bs-go wa" data-walink href="{wa_link()}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="book_sheet">فتح واتساب مرة أخرى</a>
<button type="button" class="bs-alt" data-bs-close>تم</button></div></div>
</div></div></div>'''


def page_head(h1, lead, chips='', visual='', btns=True, kick=None, call=False):
    wa_msg = f'السلام عليكم، أرغب في حجز موعد في {kick} بمجمع الشفاء.' if kick else 'السلام عليكم، أرغب في حجز موعد في مجمع الشفاء.'
    bk = f'<a class="btn {"gh" if call else "pri"}" href="#book" data-book data-dn="{E(kick or "")}">{ic("cal")}احجز موعدك</a>'
    wa = f'<a class="btn wa" href="{wa_link(wa_msg)}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="hero"><i class="br" aria-hidden="true">&#xf1d2;</i>واتساب</a>'
    cl = f'<a class="btn pri" href="tel:{PHONE_TEL}" data-ch="phone" data-sec="hero">{ic("phone")}اتصل الآن <bdi class="n">{PHONE}</bdi></a>' if call else ''
    b = f'<div class="btns">{cl + wa + bk if call else bk + wa}</div>' if btns else ''
    k = f'<span class="kick">{E(kick)}</span>' if kick else ''
    # Al-Wasj page banner: dark band, the section photo faded behind the text (or a large faint icon)
    m = re.search(r'<img src="([^"]+)"', visual or '')
    bg = f'<img class="bg" src="{m.group(1)}" alt="" width="900" height="1612" fetchpriority="high">' if m else ''
    mi = re.search(r'<i class="si"[^>]*>(.*?)</i>', visual or '') if not m else None
    deco = f'<i class="si deco" aria-hidden="true">{mi.group(1)}</i>' if mi else ''
    return f'''<section class="ph{" has-bg" if bg else ""}">{bg}<div class="wrap"><!--crumbs--><div class="in"><div>{k}<h1>{E(h1)}</h1><p class="lead">{E(lead)}</p>
<div class="chips">{chips}</div>{b}</div>{deco}</div></div></section>'''


def visual(photo=None, icon=None):
    if photo:
        return f'<figure><img src="/packages/img/{photo}.webp" alt="" width="800" height="600" fetchpriority="high"></figure>'
    return f'<div class="icon-hero">{ic(icon)}</div>' if icon else ''


# 3D objects that float slowly in section backgrounds (decorative, hidden from screen readers)
FX3D = {'general-practice': 'stethoscope', 'emergency': 'heart', 'internal-medicine': 'heart', 'pediatrics': 'leaves', 'obgyn': 'leaves',
        'ophthalmology': 'eye', 'ent': 'shield', 'orthopedics': 'shield', 'dermatology': 'drop', 'dental': 'tooth', 'lab': 'tube',
        'radiology': 'shield', 'labor-checks': 'clipboard'}


def fx(*objs):
    """objs: (name, slot) pairs; slot a = top end corner, b = bottom start corner."""
    return ''.join(f'<span class="fx {slot}" aria-hidden="true"><img src="/assets/3d/{n}.webp" alt="" loading="lazy" decoding="async" width="160" height="160"></span>' for n, slot in objs)


def fx_sec(html, *objs):
    """Put floating objects behind one home section."""
    return html.replace('<section class="sec', '<section class="fxs sec', 1).replace('<div class="wrap">', fx(*objs) + '<div class="wrap">', 1)


def hours_chip(h24):
    if h24:
        return live_chip()
    return f'<span class="chip">{ic("clock")}السبت – الخميس · صباحي ومسائي</span>'


# ---------------------------------------------------------------- pages
def build_home():
    docs = list(DOC.values())
    wa_book = wa_link('السلام عليكم، أرغب في حجز موعد في مجمع الشفاء.')
    slides = [
        dict(kick='ينبع البحر · شارع عمر بن الخطاب', h='<p class="h h1n" aria-hidden="true">مجمع الشفاء الطبي <b class="b24"><i aria-hidden="true"></i>24 ساعة · السبت–الخميس</b></p>',
             p='طب عام وطوارئ ومختبر وأشعة 24 ساعة من السبت إلى الخميس، وعيادات تخصصية للكبار والأطفال تحت سقف واحد.',
             img='gp', cap='الطب العام', b2=('/departments/', 'تعرّف على الأقسام', 'hosp')),
        dict(kick='عيادات تخصصية', h='<p class="h">ثلاثة عشر قسمًا وعيادة<span>في مكان واحد بينبع</span></p>',
             p='الباطنة والأطفال والنساء والولادة والعيون والأنف والأذن والحنجرة والعظام والأسنان، صباحًا ومساءً من السبت إلى الخميس.',
             img='dental', cap='الأسنان', b2=('/doctors/', 'أطباء المجمع', 'doc')),
        dict(kick='الجلدية والتجميل والليزر', h='<p class="h">ليزر وبوتوكس وفيلر<span>بأسعار معتمدة ومنشورة</span></p>',
             p='ليزر إزالة الشعر للنساء والرجال، والبوتوكس والفيلر، وجلسات النضارة، مع إمكانية التقسيط عبر تابي وتمارا.',
             img='laser', cap='الليزر', b2=('/offers/laser/', 'أسعار الليزر', 'file')),
        dict(kick='المختبر 24 ساعة · السبت–الخميس', h='<p class="h">باقات التحاليل<span>بالسعر والكود</span></p>',
             p='صورة الدم والسكر ووظائف الكلى والكبد والغدة الدرقية والفيتامينات، في مختبر يعمل 24 ساعة من السبت إلى الخميس.',
             img='lab', cap='المختبر', b2=('/lab/packages/', 'باقات التحاليل', 'lab')),
    ]
    # Al-Wasj hero: full-bleed dark photo slides that cross-fade, text at the bottom, glass stat cards under it
    sl = ''
    for i, s in enumerate(slides):
        pri = ' fetchpriority="high"' if i == 0 else ' loading="lazy"'
        sl += (f'<div class="sl{" on" if i == 0 else ""}" role="group" aria-roledescription="شريحة" aria-label="{i + 1} من {len(slides)}"{"" if i == 0 else " aria-hidden=\"true\""}>'
               f'<img class="bg" src="/packages/img/{s["img"]}.webp" alt="" width="900" height="1612"{pri}>'
               f'<div class="wrap tx"><span class="kick">{E(s["kick"])}</span>{s["h"]}<p class="lead">{E(s["p"])}</p>'
               f'<div class="btns"><a class="btn wa" href="{wa_book}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="hero"><i class="br" aria-hidden="true">&#xf1d2;</i>احجز عبر واتساب</a>'
               f'<a class="btn glass" href="tel:{PHONE_TEL}" data-ch="phone" data-sec="hero">{ic("phone")}اتصل الآن</a>'
               f'<a class="btn lnk" href="{s["b2"][0]}">{E(s["b2"][1])} {ic("left")}</a></div>'
               '</div></div>')
    dots = ''.join(f'<button type="button" aria-label="الشريحة {i + 1}"{" aria-current=\"true\"" if i == 0 else ""}></button>' for i in range(len(slides)))
    hero = f'''<section class="wh" aria-label="مجمع الشفاء" aria-roledescription="عرض شرائح" data-slider><h1 class="sr-only">مجمع الشفاء الطبي في ينبع · مفتوح 24 ساعة من السبت إلى الخميس</h1>{sl}
<div class="wrap wh-dots"><div class="dots">{dots}</div><button type="button" class="sl-pause" aria-pressed="false" aria-label="إيقاف العرض التلقائي"><i class="fi" aria-hidden="true"></i></button></div></section>
<div class="wrap wh-stats"><div class="ws"><b><bdi class="n">24</bdi><small>ساعة</small></b><span>طوارئ ومختبر وأشعة · السبت–الخميس</span></div>
<div class="ws"><b><bdi class="n">{len(DEPT_ORDER)}</bdi></b><span>قسمًا وعيادة</span></div>
<div class="ws"><b><bdi class="n">{len(docs)}</bdi></b><span>طبيبًا وطبيبة</span></div></div>
'''

    about = f'''<section class="sec"><div class="wrap"><div class="about">
<div class="ab-tx"><span class="kick">عن مجمع الشفاء</span><h2>مجمع طبي عام في قلب ينبع</h2>
<p>مجمع الشفاء الكامل الطبي العام في {E(ADDRESS)}. يستقبل المراجعين 24 ساعة من السبت إلى الخميس في الطب العام والطوارئ والمختبر والأشعة، ويضم عيادات تخصصية للكبار والأطفال، فتجد الكشف والتحليل والأشعة والعلاج في زيارة واحدة.</p>
<div class="cbahi"><img src="/assets/brands/cbahi.webp" alt="المركز السعودي لاعتماد المنشآت الصحية (سباهي)" width="208" height="70" loading="lazy"></div><a class="btn gh" href="/about/">اعرف المزيد عنا {ic("left")}</a></div>
<div class="ab-side"><figure class="ab-ph b3d"><img src="/assets/building-3d.webp" alt="مبنى مجمع الشفاء الكامل الطبي العام في شارع عمر بن الخطاب، ينبع" width="1100" height="760" loading="lazy"><figcaption>مبنى المجمع · شارع عمر بن الخطاب، ينبع</figcaption></figure><div class="ab-cards">
<div class="card abc"><span class="ic">{ic("clock")}</span><b>24 ساعة من السبت إلى الخميس</b><p>الطب العام والطوارئ والمختبر والأشعة 24 ساعة من السبت إلى الخميس، والجمعة من 4 مساءً.</p></div>
<div class="card abc"><span class="ic">{ic("users")}</span><b>فريق طبي متعدد التخصصات</b><p>{len(docs)} طبيبًا وطبيبة في الباطنة والأطفال والنساء والعيون والأنف والأذن والعظام والجلدية والأسنان.</p></div>
<div class="card abc"><span class="ic">{ic("file")}</span><b>أسعار واضحة</b><p>أسعار الباقات منشورة بالسعر المعتمد وكود كل باقة، قبل أن تزورنا.</p></div></div></div>
</div></div></div></section>'''

    svc = (f'<section class="sec"><div class="wrap">{sec_head("خدماتنا وعياداتنا", "الأقسام والعيادات", "الطب العام والطوارئ والمختبر والأشعة 24 ساعة من السبت إلى الخميس، والعيادات التخصصية في فترتين صباحية ومسائية.", ("/departments/", "كل الأقسام"))}'
           f'{rail("".join(dept_rcard(s) for s in DEPT_ORDER), "الأقسام والعيادات")}</div></section>')
    pk = (f'<section class="sec"><div class="wrap">{sec_head("العروض والباقات", "باقات بأسعار واضحة", "باقات التحاليل والنساء والعيون والأسنان والجلدية والليزر، بالسعر المعتمد وكود كل باقة.", ("/packages/", "كل الباقات والأسعار"))}'
          f'{rail("".join(pkg_card(k) for k in PKG), "الباقات")}'
          f'<p class="vat" style="margin-top:12px">الأسعار غير شاملة ضريبة القيمة المضافة <bdi class="n" dir="ltr">15%</bdi></p></div></section>')
    dr = (f'<section class="sec"><div class="wrap">{sec_head("فريقنا الطبي", "أطباء المجمع", "", ("/doctors/", "كل الأطباء"))}'
          f'{rail("".join(doc_card(d) for d in docs), "أطباء المجمع")}</div></section>')

    arts = (f'<section class="sec"><div class="wrap">{sec_head("مقالات طبية", "اقرأ قبل زيارتك", "", ("/articles/", "كل المقالات"))}'
            f'<ol class="artl">{art_list(ARTICLES[:4])}</ol></div></section>') if ARTICLES else ''
    call = (f'<section class="strip"><div class="wrap"><div class="st-tx"><p>احجز موعدك في دقيقة</p><small>واتساب أو اتصال مباشر · 24 ساعة من السبت إلى الخميس</small></div>'
            f'<a class="st-ph" href="tel:{PHONE_TEL}" data-ch="phone" data-sec="strip"><bdi class="n">{PHONE}</bdi></a>'
            f'<a class="btn wht" href="{wa_book}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="strip"><i class="br" aria-hidden="true">&#xf1d2;</i>واتساب</a></div></section>')
    ins = f'''<section class="sec"><div class="wrap"><div class="ins">
<div class="card insc"><span class="ic">{ic("shield")}</span><div><span class="kick">التأمين الطبي</span><h2>نقبل التأمين الطبي</h2>
<p>للتأكد من تغطية شركة التأمين للخدمة التي تحتاجها، أرسل لنا اسم الشركة والخدمة قبل الزيارة.</p>
<a class="btn wa" href="{wa_link("السلام عليكم، أرغب في التأكد من تغطية التأمين. شركة التأمين: ")}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="insurance"><i class="br" aria-hidden="true">&#xf1d2;</i>اسأل عن تغطيتك</a></div></div>
<div class="card insc tab"><span class="ic">{ic("check")}</span><div><span class="kick">التقسيط</span><h2>قسّط خدماتك مع تابي وتمارا</h2>
<div class="paylg"><img src="/assets/brands/tabby.svg" alt="تابي" width="92" height="36" loading="lazy"><img src="/assets/brands/tamara.webp" alt="تمارا" width="111" height="36" loading="lazy"></div>
<p>اسألنا عن الخدمات المتاحة للتقسيط قبل زيارتك.</p>
<a class="btn pri" href="{wa_link("السلام عليكم، أرغب في الاستفسار عن التقسيط عبر تابي أو تمارا.")}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="installments"><i class="br" aria-hidden="true">&#xf1d2;</i>استفسر عن التقسيط</a></div></div>
</div><div class="insw"><h3>شركات التأمين المتعاقد معها <small>{NINS} شركة</small></h3>{ins_logos()}<p class="insnote">لم تجد شركتك؟ <a href="{wa_link("السلام عليكم، أرغب في التأكد من تغطية التأمين. شركة التأمين: ")}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="insurance">اسألنا على واتساب</a></p></div></div></section>'''

    rv = ''.join(f'<figure class="card rv"><div class="rv-h"><span><b><bdi>{E(n)}</bdi></b><small>{E(w)} · خرائط جوجل</small></span></div>'
                 f'<span class="stars" role="img" aria-label="5 من 5">★★★★★</span><blockquote>{E(ta)}</blockquote></figure>' for n, w, t, ta in REVIEWS)
    revs = (f'<section class="sec rvs"><div class="wrap">{sec_head("آراء المراجعين", "تقييمات جوجل", "", (MAPS, "كل التقييمات على جوجل"))}'
            f'<a class="grate" href="{MAPS}" target="_blank" rel="noopener"><b class="n">4.4</b><span class="stars" aria-hidden="true">★★★★★</span><small>من 941 تقييمًا على جوجل</small></a>{rail(rv, "تقييمات جوجل")}</div></section>')
    hrs = ''.join(f'<li><span>{E(a)}</span><b class="n">{E(b)}</b></li>' for a, b in HOURS)
    soc = ''.join(f'<a href="{u}" target="_blank" rel="noopener" data-ch="{c}" data-sec="home_contact" aria-label="{l}"><i class="br" aria-hidden="true">{g}</i></a>' for c, u, g, l in SOCIAL)
    cnt = f'''<section class="sec"><div class="wrap">{sec_head("تواصل معنا", "تواصل معنا مباشرة", "يسعدنا الرد على استفساراتكم وترتيب مواعيدكم.")}
<div class="cnt"><div class="cnt-l">
<a class="card cl" href="{MAPS}" target="_blank" rel="noopener"><span class="ic">{ic("pin")}</span><span><b>الموقع</b><span>{E(ADDRESS)}</span></span></a>
<a class="card cl" href="tel:{PHONE_TEL}" data-ch="phone" data-sec="home_contact"><span class="ic">{ic("phone")}</span><span><b>الاتصال المباشر</b><bdi class="n">{PHONE}</bdi></span></a>
<a class="card cl" href="{wa_book}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="home_contact"><span class="ic wa"><i class="br" aria-hidden="true">&#xf1d2;</i></span><span><b>محادثة واتساب</b><bdi class="n">{WA_TXT}</bdi></span></a>
<div class="card cl"><span class="ic">{ic("clock")}</span><span><b>ساعات العمل</b><ul>{hrs}</ul><small>{E(HOURS_CLINICS)}</small></span></div>
<div class="card cl"><span class="ic">{ic("users")}</span><span><b>تابعنا</b><span class="soc">{soc}</span></span></div></div>
<div class="map">{map_ph()}</div></div></div></section>'''

    faq, fld = faq_block([FAQ_BOOK, ('هل المجمع مفتوح 24 ساعة؟', 'نعم، الطب العام والطوارئ والمختبر والأشعة تعمل 24 ساعة من السبت إلى الخميس، ويوم الجمعة من 4 مساءً حتى 12 منتصف الليل. والعيادات التخصصية من السبت إلى الخميس في فترتين صباحية ومسائية.'),
                          FAQ_INS, FAQ_TABBY, FAQ_WHERE])
    import build_v2 as v2
    vfaq, vld = v2.faq()
    vld.pop('@context', None)
    k = lambda h: f'<div class="v2k">{h}</div>'
    page('/', 'مجمع الشفاء الكامل الطبي العام – مستوصف وطوارئ في ينبع',
         'مجمع الشفاء الكامل الطبي العام في ينبع: طب عام وطوارئ ومختبر وأشعة 24 ساعة من السبت إلى الخميس والجمعة من 4 مساءً، وعيادات تخصصية. للحجز 014 322 5499.',
         k(v2.hero()) + k(v2.services()) + pk + dr + ins + arts
         + k(v2.reviews()) + k(vfaq) + k(v2.booking()) + k(v2.contact()) + k(v2.cta()), ld=[vld], prio='1.0')
    page('/offers/', 'العروض | مجمع الشفاء الكامل الطبي – ينبع',
         'عروض مجمع الشفاء الكامل الطبي بينبع على التحاليل والنساء والولادة والأسنان والعيون والأنف والأذن، بالسعر المعتمد.',
         k(v2.offers()), prio='0.8',
         ld=[{'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + u}
                                                             for i, (u, n) in enumerate([('/', 'الرئيسية'), ('/offers/', 'العروض')])]}])


def build_departments_hub():
    body = page_head('أقسام وعيادات مجمع الشفاء', 'ثلاثة عشر قسمًا وعيادة في مكان واحد بينبع. الطب العام والطوارئ والمختبر والأشعة وفحوصات العمالة 24 ساعة من السبت إلى الخميس، والعيادات التخصصية من السبت إلى الخميس صباحًا ومساءً.',
                     chips=live_chip(), visual=visual(photo='reception'))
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
    body = page_head(d['h1'], d['desc'], chips=chips, visual=visual(d['photo'], d['icon']), kick=d['name'], call=(s == 'emergency')).replace('<div class="wrap">', fx((FX3D.get(s, 'leaves'), 'h')) + '<div class="wrap">', 1)
    if d['prices']:
        groups = [(g, ''.join(of_card(n, pr, sub, label='احجز الفحص', what='فحص') for n, sub, pr in items)) for g, items in d['prices']]
        body += (f'<section class="sec"><div class="wrap"><div class="st"><div><span class="kick">الأسعار</span><h2>أسعار {E(d["name"])}</h2>'
                 f'<p>الأسعار من قائمة أسعار المجمع المعتمدة.</p></div></div>{of_grid(groups)}</div></section>')
    body += services_block([(n, d['groups'], None) for n in d['svc']], title=f'خدمات {d["name"]}')
    if d['extra']:
        t, dep, groups = d['extra'][:3]
        body += services_block([(dep, groups, d['extra'][3] if len(d['extra']) > 3 else None)], title=t)
    body += sub_links(s)
    if d['guide']:
        body += f'<section class="sec"><div class="wrap"><div class="prose">{d["guide"]}</div></div></section>'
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
    used = [k for k in DEPT_ORDER if any(x['dept'] == k for x in DOC.values())]
    chips = ''.join(f'<button type="button" data-d="{k}" aria-pressed="false">{E(DEPTS[k]["name"])}</button>' for k in used)
    tools = (f'<div class="dfl" data-dfl><label class="dsr">{ic("search")}<input type="search" placeholder="ابحث باسم الطبيب أو التخصص أو الحالة" aria-label="ابحث عن طبيب"></label>'
             f'<div class="dch" role="group" aria-label="القسم"><button type="button" data-d="" aria-pressed="true">كل الأقسام</button>{chips}</div>'
             '<div class="dch dg" role="group" aria-label="الطبيب أو الطبيبة"><button type="button" data-g="" aria-pressed="true">الكل</button>'
             '<button type="button" data-g="m" aria-pressed="false">طبيب</button><button type="button" data-g="f" aria-pressed="false">طبيبة</button></div>'
             f'<p class="dct" aria-live="polite"><bdi class="n">{len(DOC)}</bdi> طبيبًا وطبيبة</p></div>')
    groups = (f'<h2 class="sr-only">كل الأطباء</h2>{tools}{doc_grid(list(DOC.values()))}'
              '<p class="dnone" hidden>لا يوجد طبيب بهذا البحث. جرّب كلمة أخرى، أو <a href="#book">اطلب موعدًا</a> ونساعدك في اختيار الطبيب المناسب.</p>')
    body = page_head('أطباء مجمع الشفاء', f'{len(DOC)} طبيبًا وطبيبة في الطب العام والباطنة والأطفال والنساء والولادة والعيون والأنف والأذن والحنجرة والعظام والجلدية والأسنان.',
                     visual=visual(icon='doc'))
    body = body.replace('<section class="ph', '<section class="ph hcov', 1).replace('</section>', '<figure class="dcov"><img src="/assets/doctors/team-cover.webp?v=2" alt="أطباء مجمع الشفاء الكامل الطبي في ينبع" width="1600" height="900" fetchpriority="high"></figure></section>', 1)
    body += f'<section class="sec" style="padding-top:6px"><div class="wrap">{groups}</div></section>' + booking()
    page('/doctors/', 'أطباء مجمع الشفاء الكامل الطبي في ينبع', 'تعرّف على أطباء مجمع الشفاء الكامل الطبي بينبع: التخصص وأبرز الخدمات وأيام العمل، واحجز موعدك على واتساب.',
         body, crumbs=[('/', 'الرئيسية'), ('/doctors/', 'الأطباء')], prio='0.8')
    for d in DOC.values():
        dep = DEPTS[d['dept']]
        x = d['x']
        facts = ''.join(f'<li>{ic(i)}<span>{t}</span></li>' for i, t in [
            ('check', f'خبرة <b>{E(x["years"])}</b>' if x.get('years') else ''),
            ('cal', E(d['days'])), ('users', 'يتحدث ' + E(x['langs']) if x.get('langs') else '')] if t)
        yrs = f'<ul class="dfacts">{facts}</ul>'
        avx = (f'<img class="av avx dph" src="/assets/doctors/{x["photo"]}.webp?v=p2" alt="{E(d["name"])}" width="660" height="876">' if x.get('photo')
               else '')
        head = f'''<section class="ph"><div class="wrap"><!--crumbs--><div class="dhero{"" if avx else " np"}">{avx}<div class="dhi"><span class="kick">{E(dep["name"])}</span>
<h1 style="margin:4px 0 2px">{E(d["name"])}</h1><p class="lead" style="color:var(--skyt);font-weight:600">{E(d["title"])}</p>{yrs}
<div class="btns" style="margin-top:18px"><a class="btn pri" href="#book">{ic("cal")}احجز مع {E(d["short"])}</a>
<a class="btn wa" href="{wa_link("السلام عليكم، أرغب في حجز موعد مع " + d["name"] + " — " + d["title"])}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="doctor"><i class="br" aria-hidden="true">&#xf1d2;</i>واتساب</a>
<a class="btn gh" href="tel:{PHONE_TEL}" data-ch="phone" data-sec="doctor">{ic("phone")}اتصال</a></div>
<nav class="djump" aria-label="أقسام الملف"><a href="#about">نبذة</a><a href="#help">يساعدك في</a>{'<a href="#quals">المؤهلات والخبرة</a>' if (x.get('quals') or x.get('exp') or x.get('courses')) else ''}<a href="#times">المواعيد</a></nav></div></div></div></section>'''
        tags = ''.join(f'<span>{E(t)}</span>' for t in d['hl'])
        def lst(h, items, icon):
            return f'<h3>{h}</h3><ul class="qual">' + ''.join(f'<li>{ic(icon)}<span>{E(i)}</span></li>' for i in items) + '</ul>' if items else ''
        quals = (lst('المؤهلات العلمية', x.get('quals'), 'check') + lst('الخبرات العملية', x.get('exp'), 'doc') + lst('الدورات والشهادات', x.get('courses'), 'file'))
        qcard = f'<div class="card qcard" id="quals"><h2>المؤهلات والخبرة</h2>{quals}</div>' if quals else ''
        note = f'<blockquote class="dnote"><b>كلمة الطبيب</b><p>{E(x["note"])}</p></blockquote>' if x.get('note') else ''
        prof = f'''<section class="sec" style="padding-top:10px"><div class="wrap"><div class="prof"><div class="pcol">
<div class="card" id="about"><h2>نبذة</h2><p>{E(d["bio"])}</p>{note}</div>
<div class="card" id="help"><h2>يساعدك في</h2><div class="tags">{tags}</div>
<a class="btn gh" style="margin-top:12px" href="/{d["dept"]}/">كل خدمات {E(dep["name"])} {ic("left")}</a></div>{qcard}</div>
<div class="pcol pside"><div class="card" id="times"><h2>المواعيد والمكان</h2><ul class="sched"><li>{ic("cal")}<span><b>الأيام</b><span>{E(d["days"])}</span></span></li>
<li>{ic("clock")}<span><b>الفترات</b><span class="n">{E(d["hours"])}</span></span></li>
<li>{ic("pin")}<span><b>المكان</b><span>مجمع الشفاء، {E(ADDRESS)}</span></span></li></ul>
<p style="font-size:14px;margin-top:12px">المواعيد قابلة للتغيير؛ تواصل معنا لتأكيد الموعد قبل الحضور.</p>
<a class="btn pri" style="margin-top:14px;width:100%" href="#book">{ic("cal")}احجز مع {E(d["short"])}</a></div></div></div></div></section>'''
        others = [x for x in DOC.values() if x['dept'] == d['dept'] and x['slug'] != d['slug']]
        more = f'<section class="sec"><div class="wrap"><div class="st"><div><h2>أطباء آخرون في القسم</h2></div></div>{doc_grid(others)}</div></section>' if others else ''
        mine = [a for a in ARTICLES if a['doc'] == d['slug']]
        if mine:
            more = f'<section class="sec"><div class="wrap">{sec_head("مقالات طبية", "مقالات في التخصص", "", ("/articles/", "كل المقالات"))}<div class="grid arts">{"".join(art_card(a) for a in mine)}</div></div></section>' + more
        ld = [{'@type': 'Physician', 'name': d['name'], 'description': d['bio'], 'url': f'{SITE}/doctors/{d["slug"]}/', 'telephone': PHONE_TEL,
               'jobTitle': d['title'], 'worksFor': {'@id': ORG_ID}, 'address': clinic_ld()['address'], 'knowsAbout': d['hl']}]
        if x.get('photo'):
            ld[0]['image'] = f'{SITE}/assets/doctors/{x["photo"]}.webp'
        if x.get('quals'):
            ld[0]['hasCredential'] = [{'@type': 'EducationalOccupationalCredential', 'name': q} for q in x['quals']]
        title = f'{d["short"]} – {d["title"]} في ينبع | مجمع الشفاء الكامل الطبي'
        page(f'/doctors/{d["slug"]}/', title, cut(d['bio']), head + prof + more + booking(pre=dep['name'], pre_doc=d['name']), ld=ld,
             crumbs=[('/', 'الرئيسية'), ('/doctors/', 'الأطباء'), (f'/doctors/{d["slug"]}/', d['short'])], prio='0.7')


def cut(s, n=155):
    """Meta description: whole words only, ending with an ellipsis when shortened."""
    s = ' '.join(s.split())
    return s if len(s) <= n else s[:n].rsplit(' ', 1)[0].rstrip('،,.؛ ') + '…'


def art_card(a):
    d = DOC[a['doc']]
    return (f'<a class="card art" href="/articles/{a["slug"]}/"><span class="kick">{E(DEPTS[d["dept"]]["name"])}</span>'
            f'<b>{E(a["title"])}</b><p>{E(a["desc"])}</p><span class="mt">{ic("clock")}<bdi class="n">{a["read"]}</bdi> دقائق قراءة · {E(d["short"])}</span></a>')


def art_list(items):
    out = ''
    for i, a in enumerate(items):
        dep = DEPTS[DOC[a['doc']]['dept']]['name']
        out += (f'<li><a href="/articles/{a["slug"]}/"><span class="no n">{i + 1:02d}</span><span><b>{E(a["title"])}</b>'
                f'<small>{E(dep)} · <bdi class="n">{a["read"]}</bdi> دقائق قراءة</small></span></a></li>')
    return out


def build_articles():
    if not ARTICLES:
        return
    body = page_head('مقالات طبية', 'مقالات توعوية مبسّطة يكتبها أطباء المجمع في تخصصاتهم.',
                     chips=f'<span class="chip">{ic("file")}<bdi class="n">{len(ARTICLES)}</bdi> مقالًا</span>', visual=visual(icon='file'))
    body += f'<section class="sec" style="padding-top:6px"><div class="wrap"><div class="grid arts">{"".join(art_card(a) for a in ARTICLES)}</div></div></section>'
    page('/articles/', 'مقالات طبية – مجمع الشفاء الطبي في ينبع', 'مقالات طبية توعوية في الطب العام والباطنة والأطفال والنساء والعيون والأنف والأذن والعظام والجلدية والأسنان، من مجمع الشفاء الطبي في ينبع.',
         body, crumbs=[('/', 'الرئيسية'), ('/articles/', 'مقالات طبية')], prio='0.6')
    for a in ARTICLES:
        d = DOC[a['doc']]; dep = DEPTS[d['dept']]
        body = page_head(a['title'], a['desc'], kick=dep['name'], chips=f'<span class="chip">{ic("clock")}<bdi class="n">{a["read"]}</bdi> دقائق قراءة</span>', visual=visual(icon='file'))
        rel = [x for x in ARTICLES if x['slug'] != a['slug']][:3]
        body += f'''<section class="sec" style="padding-top:10px"><div class="wrap"><div class="artw">
<article class="card prose">{a["body"]}
<p class="note">معلومات توعوية عامة لا تغني عن الكشف واستشارة الطبيب. في الحالات الطارئة توجّه إلى أقرب طوارئ فورًا.</p></article>
<aside class="art-doc"><span class="kick">للاستشارة في {E(dep["name"])}</span>{doc_card(d)}</aside></div></div></section>
<section class="sec"><div class="wrap">{sec_head("مقالات طبية", "مقالات أخرى", "", ("/articles/", "كل المقالات"))}<div class="grid arts">{"".join(art_card(x) for x in rel)}</div></div></section>'''
        ld = [{'@type': 'MedicalWebPage', 'headline': a['title'], 'description': a['desc'], 'inLanguage': 'ar', 'url': f'{SITE}/articles/{a["slug"]}/',
               'publisher': {'@id': ORG_ID}, 'about': dep['name']}]
        page(f'/articles/{a["slug"]}/', f'{a["title"]} | مجمع الشفاء الطبي', a['desc'], body + booking(pre=dep['name'], pre_doc=d['name']), ld=ld,
             crumbs=[('/', 'الرئيسية'), ('/articles/', 'مقالات طبية'), (f'/articles/{a["slug"]}/', a['title'])], prio='0.6')


def build_about():
    deps = '، '.join(DEPTS[s]['name'] for s in DEPT_ORDER)
    hrs = ''.join(f'<li><b>{E(a)}:</b> <span class="n">{E(b)}</span></li>' for a, b in HOURS)
    body = page_head('عن مجمع الشفاء الكامل الطبي العام', 'مجمع طبي عام في ينبع، في شارع عمر بن الخطاب، يستقبل المراجعين 24 ساعة من السبت إلى الخميس في الطب العام والطوارئ والمختبر والأشعة، ويضم عيادات تخصصية للكبار والأطفال.',
                     chips=live_chip(), visual=visual('lab'), kick='من نحن')
    body += f'''<section class="sec" style="padding-top:10px"><div class="wrap"><div class="prose">
<h2>ماذا نقدّم</h2>
<p>يجمع مجمع الشفاء الأقسام التي تحتاجها الأسرة في مكان واحد: {E(deps)}.</p>
<p>نقدّم متابعة الحمل بالسونار، وليزر إزالة الشعر، والبوتوكس والفيلر، والتحاليل الشاملة وباقات الفحص، والأشعة السينية والسونار، والكشف الطبي للعمالة الوافدة والرخص.</p>
<h2>ساعات العمل</h2><ul>{hrs}<li>{E(HOURS_CLINICS)}.</li></ul>
<h2>التأمين والدفع</h2>
<p>نقبل التأمين الطبي، والتقسيط متاح عبر تابي وتمارا. وأسعار الباقات منشورة في <a href="/packages/" style="color:var(--skyt);font-weight:600">صفحة الباقات والأسعار</a>.</p>
<h2>الاعتماد</h2><div class="cbahi"><img src="/assets/brands/cbahi.webp" alt="المركز السعودي لاعتماد المنشآت الصحية (سباهي)" width="208" height="70" loading="lazy"></div><h2>الموقع</h2><p>{E(ADDRESS)}. <a href="{MAPS}" target="_blank" rel="noopener" style="color:var(--skyt);font-weight:600">افتح الخريطة</a>.</p>
</div></div></section>
<section class="sec"><div class="wrap"><div class="st"><div><span class="kick">الأقسام</span><h2>أقسام المجمع</h2></div></div>{dept_grid()}</div></section>'''
    body += booking()
    page('/about/', 'عن مجمع الشفاء الكامل الطبي العام في ينبع', 'مجمع الشفاء الكامل الطبي العام في ينبع، شارع عمر بن الخطاب: طوارئ ومختبر وأشعة 24 ساعة من السبت إلى الخميس، و13 قسمًا. نقبل التأمين الطبي والتقسيط عبر تابي وتمارا.',
         body, crumbs=[('/', 'الرئيسية'), ('/about/', 'من نحن')], prio='0.6')


def build_privacy():
    """/privacy/: the approved policy text (privacy.py), in the /about/ page layout."""
    t = privacy.AR
    body = page_head(t['title'], t['lead'], visual=visual(icon='shield'), btns=False, kick='مجمع الشفاء')
    body += f'''<section class="sec" style="padding-top:10px"><div class="wrap"><div class="prose">
{privacy.prose(t)}
<p><button type="button" class="btn wa" data-ck-open>إعدادات الخصوصية</button></p>
</div></div></section>'''
    page('/privacy/', 'سياسة الخصوصية | مجمع الشفاء الكامل الطبي العام', 'سياسة الخصوصية لموقع مجمع الشفاء الكامل الطبي العام في ينبع: البيانات التي نجمعها وأغراضها وطريقة حمايتها وحقوقكم وفق نظام حماية البيانات الشخصية.',
         body, crumbs=[('/', 'الرئيسية'), ('/privacy/', 'سياسة الخصوصية')], prio='0.3')


def build_contact():
    hrs = ''.join(f'<li><span>{E(a)}</span><b class="n">{E(b)}</b></li>' for a, b in HOURS)
    body = page_head('تواصل معنا', 'اطلب موعدك أو استفسر عن خدمة أو سعر على الهاتف أو واتساب، أو أرسل طلب الحجز من النموذج.', chips=live_chip(), btns=False, kick='مجمع الشفاء', visual=visual(photo='building-dusk'))
    body += f'''<section class="sec" style="padding-top:8px"><div class="wrap"><div class="ig">
<a class="card ic-card" href="tel:{PHONE_TEL}" data-ch="phone" data-sec="contact"><span class="ic">{ic("phone")}</span><h2>اتصال</h2><p class="n" style="font-size:20px;color:var(--ink)"><bdi>{PHONE}</bdi></p><span class="more">اتصل الآن {ic("left")}</span></a>
<a class="card ic-card" href="{wa_link()}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="contact"><span class="ic" style="color:var(--wa)"><i class="br" aria-hidden="true">&#xf1d2;</i></span><h2>واتساب</h2><p class="n" style="font-size:20px;color:var(--ink)"><bdi>{WA_TXT}</bdi></p><span class="more">ابدأ المحادثة {ic("left")}</span></a>
<a class="card ic-card" href="mailto:{EMAIL}"><span class="ic">{ic("mail")}</span><h2>البريد الإلكتروني</h2><p style="color:var(--ink)">{EMAIL}</p><span class="more">أرسل رسالة {ic("left")}</span></a>
</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="ig" style="grid-template-columns:1fr">
<div class="card ic-card"><span class="ic">{ic("clock")}</span><h2>ساعات العمل</h2><ul>{hrs}</ul><p>{E(HOURS_CLINICS)}.</p></div></div>
<div class="map" style="margin-top:12px">{map_ph()}</div>
<div class="btns" style="margin-top:12px"><a class="btn wa" href="{MAPS}" target="_blank" rel="noopener">{ic("pin")}افتح في خرائط جوجل</a></div></div></section>'''
    body += booking()
    page('/contact/', 'تواصل معنا – مجمع الشفاء الكامل الطبي في ينبع', 'تواصل مع مجمع الشفاء الكامل الطبي بينبع: هاتف 014 322 5499، واتساب 054 558 0231، البريد info@sheffamedical.com، شارع عمر بن الخطاب، ينبع.',
         body, crumbs=[('/', 'الرئيسية'), ('/contact/', 'تواصل معنا')], prio='0.7')


def build_corporate():
    body = page_head('خدمات الشركات والجهات', 'نخدم الشركات والمؤسسات في ينبع بالكشف الطبي للعمالة الوافدة، وفحوصات الرخص، وباقات التحاليل للموظفين، 24 ساعة من السبت إلى الخميس.',
                     chips=live_chip(), visual=visual(photo='corporate'), btns=False, kick='للشركات')
    body += f'''<section class="sec" style="padding-top:8px"><div class="wrap"><div class="ig">
<a class="card ic-card" href="/labor-checks/"><span class="ic">{ic("badge")}</span><h3>الكشف الطبي للعمالة الوافدة</h3><p>الكشف الطبي للإقامة والبلدية بنماذجه المختلفة، مع التحاليل المطلوبة في نفس المكان.</p><span class="more">التفاصيل {ic("left")}</span></a>
<a class="card ic-card" href="/labor-checks/license/"><span class="ic">{ic("file")}</span><h3>فحوصات الرخص</h3><p>الكشف الطبي لرخصة القيادة، وفحص مناديب التوصيل، وفحص رخصة الصيد.</p><span class="more">التفاصيل {ic("left")}</span></a>
<a class="card ic-card" href="/lab/packages/"><span class="ic">{ic("lab")}</span><h3>باقات التحاليل للموظفين</h3><p>باقات تحاليل جاهزة بأسعار واضحة، ومختبر يعمل 24 ساعة من السبت إلى الخميس.</p><span class="more">الباقات {ic("left")}</span></a>
</div></div></section>
<section class="sec"><div class="wrap"><div class="card book" style="grid-template-columns:1fr">
<div class="side"><span class="kick">طلب تعاقد</span><h2>تريد ترتيب فحوصات لموظفي شركتك؟</h2>
<p>أرسل اسم الجهة وعدد الموظفين ونوع الفحص المطلوب، ويتواصل معك فريق المجمع.</p>
<div class="btns" style="margin-top:16px"><a class="btn pri" href="mailto:{EMAIL}?subject={E("طلب تعاقد – خدمات الشركات")}">{ic("mail")}{EMAIL}</a>
<a class="btn wa" href="{wa_link("السلام عليكم، أرغب في الاستفسار عن التعاقد لفحوصات موظفي شركتنا.")}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="corporate"><i class="br" aria-hidden="true">&#xf1d2;</i>واتساب</a></div></div></div></div></section>'''
    faq, fld = faq_block([DEPTS['labor-checks']['faq'][0], FAQ_INS, FAQ_WHERE])
    body += faq
    page('/corporate/', 'خدمات الشركات – فحص العمالة والرخص في ينبع | مجمع الشفاء', 'خدمات مجمع الشفاء الكامل الطبي للشركات في ينبع: الكشف الطبي للعمالة الوافدة، فحوصات الرخص، وباقات التحاليل للموظفين، 24 ساعة من السبت إلى الخميس.',
         body, ld=fld, crumbs=[('/', 'الرئيسية'), ('/corporate/', 'خدمات الشركات')], prio='0.7')


def build_careers():
    body = page_head('الوظائف', 'نرحب بانضمام الكفاءات الطبية والإدارية إلى فريق مجمع الشفاء في ينبع.', btns=False, visual=visual(photo='careers'), kick='انضم إلينا')
    body += f'''<section class="sec" style="padding-top:8px"><div class="wrap"><div class="card book" style="grid-template-columns:1fr">
<div class="side"><h2>أرسل سيرتك الذاتية</h2><p>أرسل سيرتك الذاتية إلى بريد الموارد البشرية، واكتب في عنوان الرسالة المسمى الوظيفي الذي تتقدم له، وسنتواصل معك عند توفر فرصة مناسبة.</p>
<div class="btns" style="margin-top:16px"><a class="btn pri" href="mailto:{HR_EMAIL}?subject={E("طلب توظيف – ")}">{ic("mail")}{HR_EMAIL}</a></div></div></div></div></section>'''
    page('/careers/', 'الوظائف – مجمع الشفاء الكامل الطبي في ينبع', 'الوظائف في مجمع الشفاء الكامل الطبي بينبع: أرسل سيرتك الذاتية إلى hr@sheffamedical.com.',
         body, crumbs=[('/', 'الرئيسية'), ('/careers/', 'الوظائف')], prio='0.4')


def ins_logos(lang='ar'):
    """Contracted insurers as two auto-moving logo rows (opposite directions). Each row holds the list once
    for screen readers plus a hidden copy for the seamless loop. Uses assets/insurers/<key>.<ext>, else the name."""
    from content import INSURERS
    def item(k, name, dupe):
        f = next((ROOT / 'assets' / 'insurers' / f'{k}.{x}' for x in ('svg', 'webp', 'png') if (ROOT / 'assets' / 'insurers' / f'{k}.{x}').exists()), None)
        alt = '' if dupe else E(name)
        inner = (f'<img src="/assets/insurers/{f.name}?v={V}" alt="{alt}" width="140" height="56" loading="lazy" decoding="async">'
                 if f else f'<span class="insn">{E(name)}</span>')
        return f'<li title="{E(name)}">{inner}</li>'
    h = (len(INSURERS) + 1) // 2
    rows = [INSURERS[:h], INSURERS[h:]]
    label = 'شركات التأمين المتعاقد معها' if lang == 'ar' else 'Contracted insurers'
    pause = 'إيقاف الحركة' if lang == 'ar' else 'Pause'
    out = ''
    for i, r in enumerate(rows):
        names = [(k, ar if lang == 'ar' else en) for k, ar, en in r]
        a = ''.join(item(k, n, False) for k, n in names)
        b = ''.join(item(k, n, True) for k, n in names)
        out += (f'<div class="insm-row{" rev" if i else ""}"><div class="insm-tr"><ul class="insq" role="list">{a}</ul>'
                f'<ul class="insq" aria-hidden="true">{b}</ul></div></div>')
    return (f'<div class="insm" role="group" aria-label="{label}">{out}'
            f'<button class="insm-p" type="button" aria-pressed="false" aria-label="{pause}"><span aria-hidden="true"></span></button></div>')


def build_insurance():
    body = page_head('التأمين الطبي والتقسيط', 'نقبل التأمين الطبي، ويمكنك تقسيط قيمة خدماتك على دفعات عبر تابي وتمارا. تأكد من تغطيتك قبل الزيارة برسالة واحدة.',
                     visual=visual(icon='shield'), btns=False, kick='الدفع والتغطية')
    body += f'''<section class="sec" style="padding-top:8px"><div class="wrap"><div class="ig">
<div class="card ic-card"><span class="ic">{ic("shield")}</span><h3>التأمين الطبي</h3><p>نقبل التأمين الطبي. أرسل لنا اسم شركة التأمين والخدمة التي تحتاجها، ويؤكد لك فريق خدمة العملاء التغطية قبل زيارتك.</p>
<a class="btn wa" style="margin-top:12px" href="{wa_link("السلام عليكم، أرغب في التأكد من تغطية التأمين. شركة التأمين: ")}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="insurance"><i class="br" aria-hidden="true">&#xf1d2;</i>اسأل عن تغطيتك</a></div>
<div class="card ic-card"><span class="ic">{ic("check")}</span><h3>التقسيط عبر تابي وتمارا</h3><p>قسّط قيمة خدماتك على دفعات عبر تابي وتمارا. اسألنا عن الخدمات المتاحة للتقسيط.</p>
<a class="btn wa" style="margin-top:12px" href="{wa_link("السلام عليكم، أرغب في الاستفسار عن التقسيط عبر تابي أو تمارا.")}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="installments"><i class="br" aria-hidden="true">&#xf1d2;</i>استفسر عن التقسيط</a></div>
<div class="card ic-card"><span class="ic">{ic("file")}</span><h3>أسعار واضحة</h3><p>أسعار الباقات منشورة بالسعر المعتمد وكود كل باقة، وهي غير شاملة ضريبة القيمة المضافة <bdi class="n" dir="ltr">15%</bdi>.</p>
<a class="btn wa" style="margin-top:12px" href="/packages/">الباقات والأسعار {ic("left")}</a></div>
</div></div></section>'''
    body += f'<section class="sec"><div class="wrap">{sec_head("التأمين الطبي", "شركات التأمين المتعاقد معها", f"نتعاقد مع {NINS} شركة تأمين. التغطية تختلف حسب فئة الوثيقة والخدمة، فتأكد منها معنا قبل الزيارة.")}{ins_logos()}</div></section>'
    faq, fld = faq_block([FAQ_INS, FAQ_TABBY, FAQ_VAT])
    body += faq + booking()
    page('/insurance/', 'التأمين الطبي والتقسيط – مجمع الشفاء الكامل الطبي في ينبع', 'مجمع الشفاء الكامل الطبي في ينبع يقبل التأمين الطبي، والتقسيط متاح عبر تابي وتمارا. تأكد من تغطيتك على واتساب 054 558 0231.',
         body, ld=fld, crumbs=[('/', 'الرئيسية'), ('/insurance/', 'التأمين والتقسيط')], prio='0.6')


def portal_tiles(items):
    """E-services tiles: (icon, title, text, action label, href or None for the assistant, extra attrs)."""
    out = ''
    for icon, t, d, act, href, attrs in items:
        tag = f'a href="{href}"' if href else 'button type="button" data-chat-open'
        end = 'a' if href else 'button'
        out += (f'<li><{tag} class="card ptl"{attrs}><span class="ic">{ic(icon)}</span><span class="pt-t">{t}</span>'
                f'<span class="pt-d">{d}</span><span class="more">{act} {ic("left")}</span></{end}></li>')
    return f'<ul class="ptg" role="list">{out}</ul>'


def build_portal():  # /e-services/ (the real patient portal is a later phase)
    ext = ' target="_blank" rel="noopener"'
    items = [
        ('cal', 'احجز موعدًا', 'اختر القسم والطبيب واليوم المناسب، وتصلنا رسالتك على واتساب لتأكيد الموعد.', 'ابدأ الحجز', '#book', ''),
        ('info', 'المساعد الفوري', 'إجابات سريعة عن مواعيد العمل والأقسام والأطباء والتأمين، في أي وقت.', 'افتح المساعد', None, ''),
        ('shield', 'تأكد من تغطية التأمين', f'نتعاقد مع {NINS} شركة تأمين. أرسل اسم شركتك والخدمة، ونؤكد لك التغطية قبل الزيارة.', 'اسأل على واتساب',
         wa_link('السلام عليكم، أرغب في التأكد من تغطية التأمين. شركة التأمين: '), ext + ' data-ch="whatsapp" data-sec="e_services"'),
        ('file', 'الباقات والأسعار', 'أسعار الباقات المعتمدة بكود كل باقة، مع إمكانية التقسيط عبر تابي وتمارا.', 'عرض الباقات', '/packages/', ''),
        ('users', 'ابحث عن طبيب', 'تعرّف على أطباء المجمع وتخصصاتهم وأيام عملهم، واحجز مع الطبيب الذي تريده.', 'كل الأطباء', '/doctors/', ''),
        ('mail', 'الشكاوى والاقتراحات', 'رأيك يصل مباشرة إلى إدارة خدمة العملاء في رسالة واتساب.', 'أرسل ملاحظتك', '/feedback/', ''),
        ('lab', 'الحاسبات الطبية', 'موعد الولادة والتبويض والوزن الصحي والماء والسعرات ومواعيد النوم وخطر السكري، مجانًا.', 'افتح الحاسبات', '/tools/', ''),
        ('doc', 'مقالات طبية', 'مقالات توعوية مبسّطة في تخصصات أطباء المجمع، من مراجع طبية موثوقة.', 'اقرأ المقالات', '/articles/', ''),
        ('case', 'خدمات الشركات', 'فحوصات العمالة والرخص وعقود الرعاية الصحية للشركات والمؤسسات.', 'تفاصيل الخدمة', '/corporate/', ''),
        ('pin', 'الموقع والاتجاهات', f'{E(ADDRESS)}. افتح الموقع على خرائط جوجل للوصول بسهولة.', 'افتح الخريطة', MAPS, ext),
        ('phone', 'اتصل بنا', f'خدمة العملاء على <bdi class="n">{PHONE}</bdi>، وواتساب <bdi class="n">{WA_TXT}</bdi>.', 'اتصل الآن', f'tel:{PHONE_TEL}', ' data-ch="phone" data-sec="e_services"'),
    ]
    body = page_head('الخدمات الإلكترونية', 'كل خدمات مجمع الشفاء الرقمية في مكان واحد: احجز موعدك، واسأل المساعد، وتأكد من تغطيتك قبل الزيارة.',
                     visual=visual(photo='reception'), kick='خدمات بدون انتظار')
    body += f'<section class="sec" style="padding-top:8px"><div class="wrap"><h2 class="sr-only">الخدمات الإلكترونية</h2>{portal_tiles(items)}</div></section>'
    body += booking()
    page('/e-services/', 'الخدمات الإلكترونية – مجمع الشفاء الكامل الطبي في ينبع',
         'احجز موعدك في مجمع الشفاء بينبع، وتأكد من تغطية التأمين، وتصفّح الباقات والأطباء، واسأل المساعد الفوري، كلها من صفحة واحدة.',
         body, crumbs=[('/', 'الرئيسية'), ('/e-services/', 'الخدمات الإلكترونية')], prio='0.8')


TOOLS = [  # (id, icon, tab label, title, one-line lead)
    ('pregnancy', 'obgyn', 'الحمل والولادة', 'حاسبة الحمل وموعد الولادة', 'اعرفي موعد الولادة المتوقع، وفي أي أسبوع من الحمل أنتِ الآن، ومواعيد الفحوصات المهمة.'),
    ('ovulation', 'cal', 'التبويض', 'حاسبة التبويض وأيام الخصوبة', 'اعرفي موعد التبويض المتوقع وأيام الخصوبة الأعلى وموعد الدورة القادمة.'),
    ('bmi', 'im', 'كتلة الجسم', 'حاسبة مؤشر كتلة الجسم والوزن الصحي', 'اعرف مؤشر كتلة جسمك، ونطاق الوزن الصحي المناسب لطولك.'),
    ('water', 'info', 'شرب الماء', 'حاسبة كمية الماء اليومية', 'كم لترًا من الماء يحتاج جسمك يوميًا حسب وزنك وطولك ونشاطك وحرارة الجو.'),
    ('calories', 'clock', 'السعرات', 'حاسبة السعرات الحرارية اليومية', 'كم سعرة يحتاج جسمك يوميًا للحفاظ على وزنك أو إنقاصه أو زيادته.'),
    ('sleep', 'clock', 'النوم', 'حاسبة مواعيد النوم', 'اعرف أفضل وقت للنوم أو الاستيقاظ لتصحو في نهاية دورة نوم كاملة.'),
    ('diabetes', 'lab', 'خطر السكري', 'اختبار خطر الإصابة بالسكري من النوع الثاني', '8 أسئلة قصيرة تقدّر احتمال إصابتك بالسكري من النوع الثاني خلال 10 سنوات.'),
]


def _f(label, inner, hint=''):
    h = f'<small>{hint}</small>' if hint else ''
    return f'<label class="cf-f"><span>{label}</span>{inner}{h}</label>'


def _num(name, unit, mn, mx, step='1', ph=''):
    return (f'<span class="cf-in"><input type="number" name="{name}" inputmode="decimal" min="{mn}" max="{mx}" step="{step}" '
            f'placeholder="{ph}" required><b>{unit}</b></span>')


def _seg(name, opts, sel=0):
    out = ''.join(f'<label><input type="radio" name="{name}" value="{v}"{" checked" if i == sel else ""}><span>{t}</span></label>'
                  for i, (v, t) in enumerate(opts))
    return f'<span class="cf-seg" role="radiogroup">{out}</span>'


def _sel(name, opts, sel=0):
    o = ''.join(f'<option value="{v}"{" selected" if i == sel else ""}>{t}</option>' for i, (v, t) in enumerate(opts))
    return f'<span class="cf-in"><select name="{name}">{o}</select></span>'


SEX = [('m', 'ذكر'), ('f', 'أنثى')]
ACT = [('1.2', 'قليل الحركة (عمل مكتبي)'), ('1.375', 'نشاط خفيف (رياضة 1–3 أيام أسبوعيًا)'), ('1.55', 'نشاط متوسط (3–5 أيام)'),
       ('1.725', 'نشاط عالٍ (6–7 أيام)'), ('1.9', 'نشاط عالٍ جدًا (عمل بدني شاق)')]


def tool_forms():
    cyc = _num('cycle', 'يومًا', 21, 35, ph='28')
    yn = [('0', 'لا'), ('1', 'نعم')]
    return {
        'pregnancy': _f('أول يوم في آخر دورة شهرية', '<span class="cf-in"><input type="date" name="lmp" required></span>')
                     + _f('طول الدورة المعتاد', cyc, 'إن لم تكوني متأكدة اتركيه 28 يومًا'),
        'ovulation': _f('أول يوم في آخر دورة شهرية', '<span class="cf-in"><input type="date" name="lmp" required></span>')
                     + _f('طول الدورة المعتاد', cyc, 'من أول يوم في الدورة إلى أول يوم في الدورة التالية'),
        'bmi': _f('الوزن', _num('w', 'كغ', 25, 300, '0.1', '70')) + _f('الطول', _num('h', 'سم', 120, 230, '1', '170')),
        'water': _f('الوزن', _num('w', 'كغ', 25, 300, '0.1', '70')) + _f('الطول', _num('h', 'سم', 120, 230, '1', '170'))
                 + _f('الرياضة أو المجهود البدني يوميًا', _sel('ex', [('0', 'لا يوجد'), ('30', 'نصف ساعة'), ('60', 'ساعة'), ('90', 'ساعة ونصف أو أكثر')]))
                 + _f('الجو', _seg('hot', [('1', 'حار (مثل ينبع صيفًا)'), ('0', 'معتدل أو داخل مكان مكيف')])),
        'calories': _f('الجنس', _seg('sex', SEX)) + _f('العمر', _num('age', 'سنة', 18, 90, ph='35'))
                    + _f('الوزن', _num('w', 'كغ', 35, 300, '0.1', '70')) + _f('الطول', _num('h', 'سم', 130, 230, '1', '170'))
                    + _f('مستوى النشاط', _sel('act', ACT, 1)),
        'sleep': _f('أريد أن', _seg('mode', [('wake', 'أستيقظ الساعة'), ('bed', 'أنام الآن أو الساعة')]))
                 + _f('الوقت', '<span class="cf-in"><input type="time" name="t" value="06:00" required></span>'),
        'diabetes': _f('الجنس', _seg('sex', SEX)) + _f('العمر', _sel('age', [('0', 'أقل من 45'), ('2', '45–54'), ('3', '55–64'), ('4', '65 أو أكثر')]))
                    + _f('الوزن', _num('w', 'كغ', 30, 300, '0.1', '70')) + _f('الطول', _num('h', 'سم', 120, 230, '1', '170'))
                    + _f('محيط الخصر عند مستوى السرة', _num('waist', 'سم', 50, 200, '1', '90'))
                    + _f('هل تمارس نشاطًا بدنيًا 30 دقيقة على الأقل يوميًا؟', _seg('pa', [('0', 'نعم'), ('2', 'لا')]))
                    + _f('هل تأكل الخضار أو الفاكهة كل يوم؟', _seg('veg', [('0', 'نعم'), ('1', 'لا')]))
                    + _f('هل وصف لك طبيب دواءً للضغط من قبل؟', _seg('bp', [('0', 'لا'), ('2', 'نعم')]))
                    + _f('هل ظهر عندك ارتفاع في السكر من قبل (في تحليل أو أثناء الحمل)؟', _seg('glu', [('0', 'لا'), ('5', 'نعم')]))
                    + _f('هل أحد أقاربك مصاب بالسكري؟', _sel('fam', [('0', 'لا'), ('3', 'نعم: جد أو جدة أو عم أو خال أو ابن عم'), ('5', 'نعم: أب أو أم أو أخ أو أخت أو ابن')])),
    }


def build_tools():
    forms = tool_forms()
    tabs = ''.join(f'<a class="tl-t" href="#{k}" data-tool="{k}">{ic(i)}<span>{t}</span></a>' for k, i, t, _, _ in TOOLS)
    panes = ''
    for k, i, t, h, lead in TOOLS:
        panes += (f'<section class="card tpane" id="{k}" aria-labelledby="h-{k}"><div class="tp-h"><span class="ic">{ic(i)}</span><div>'
                  f'<h2 id="h-{k}"><button class="tp-b" type="button" aria-expanded="true" aria-controls="b-{k}">{h}</button></h2>'
                  f'<p>{lead}</p></div><span class="tp-chev" aria-hidden="true"></span></div><div class="tp-body" id="b-{k}">'
                  f'<form class="cf" method="post" data-calc="{k}" novalidate><div class="cf-g">{forms[k]}</div>'
                  f'<p class="cf-err" role="alert"></p><button class="btn pri" type="submit">احسب</button></form>'
                  f'<div class="cf-out" aria-live="polite" hidden></div></div></section>')
    body = page_head('الحاسبات الطبية', 'حاسبات بسيطة تساعدك على متابعة صحتك: موعد الولادة، والتبويض، والوزن الصحي، والماء، والسعرات، والنوم، وخطر السكري.',
                     btns=False, visual=visual(icon='lab'), kick='أدوات مجانية')
    body += (f'<section class="sec" style="padding-top:8px"><div class="wrap"><nav class="tl-nav" aria-label="الحاسبات">{tabs}</nav>'
             f'<div class="tgrid">{panes}</div>'
             '<p class="tnote">نتائج هذه الحاسبات تقديرية وللتوعية فقط، ولا تغني عن استشارة الطبيب. لا نحفظ أي بيانات تكتبها هنا، فالحساب يتم على جهازك. '
             'المراجع: منظمة الصحة العالمية (WHO) وهيئة الخدمات الصحية البريطانية (NHS) واختبار FINDRISC الفنلندي لخطر السكري.</p></div></section>')
    body += booking()
    body += f'<script src="/assets/tools.js?v={V}" defer></script>'
    page('/tools/', 'الحاسبات الطبية: الحمل والتبويض والوزن والماء – مجمع الشفاء في ينبع',
         'حاسبة الحمل وموعد الولادة، وحاسبة التبويض، ومؤشر كتلة الجسم، وكمية الماء والسعرات اليومية، ومواعيد النوم، واختبار خطر السكري. مجانًا من مجمع الشفاء في ينبع.',
         body, crumbs=[('/', 'الرئيسية'), ('/tools/', 'الحاسبات الطبية')], prio='0.7')


def build_feedback():
    body = page_head('الشكاوى والاقتراحات', 'رأيك يساعدنا على تحسين خدماتنا. اكتب ملاحظتك وتصلنا مباشرة في رسالة واتساب إلى إدارة خدمة العملاء.', btns=False, visual=visual(icon='info'), kick='رأيك يهمنا')
    body += f'''<section class="sec" style="padding-top:8px"><div class="wrap"><div class="card book">
<div class="side"><span class="kick">أرسل ملاحظتك</span><h2>شكوى أو اقتراح أو شكر</h2>
<p>اختر نوع الرسالة واكتب ملاحظتك، ثم اضغط إرسال، فتُفتح لك رسالة واتساب جاهزة، ويتابعها فريق خدمة العملاء.</p>
<ul><li>{ic("phone")}<span>أو اتصل: <a href="tel:{PHONE_TEL}" data-ch="phone" data-sec="feedback"><bdi class="n">{PHONE}</bdi></a></span></li>
<li>{ic("mail")}<span>البريد: <a href="mailto:{EMAIL}">{EMAIL}</a></span></li></ul></div>
<form class="wf" method="post" novalidate data-wa-intro="السلام عليكم، لدي ملاحظة لمجمع الشفاء:">
<div class="fld"><span style="font-size:14px;font-weight:600">نوع الرسالة</span>
<div class="seg" role="radiogroup" aria-label="نوع الرسالة"><label><input type="radio" name="kind" value="شكوى" data-l="النوع" checked><span>شكوى</span></label><label><input type="radio" name="kind" value="اقتراح" data-l="النوع"><span>اقتراح</span></label><label><input type="radio" name="kind" value="شكر" data-l="النوع"><span>شكر</span></label></div></div>
<div class="fld half"><label for="wf-name">الاسم <em>(اختياري)</em></label><input id="wf-name" name="name" data-l="الاسم" autocomplete="name"></div>
<div class="fld half"><label for="wf-dept">القسم <em>(اختياري)</em></label><select id="wf-dept" name="dept" data-l="القسم"><option value="">—</option>{"".join(f"<option>{E(DEPTS[s]['name'])}</option>" for s in DEPT_ORDER)}</select></div>
<div class="fld"><label for="wf-msg">ملاحظتك</label><textarea id="wf-msg" name="msg" rows="5" data-l="الملاحظة" required></textarea></div>
<p class="err" role="alert">اكتب ملاحظتك لإكمال الإرسال.</p>
<div class="go"><button class="btn pri" type="submit"><i class="br" aria-hidden="true">&#xf1d2;</i>إرسال على واتساب</button></div>
</form></div></div></section>'''
    page('/feedback/', 'الشكاوى والاقتراحات – مجمع الشفاء الكامل الطبي في ينبع', 'أرسل شكوى أو اقتراحًا أو شكرًا إلى مجمع الشفاء الكامل الطبي في ينبع، تصل مباشرة إلى خدمة العملاء على واتساب.',
         body, crumbs=[('/', 'الرئيسية'), ('/feedback/', 'الشكاوى والاقتراحات')], prio='0.4')


def build_faq():
    general = [FAQ_BOOK, ('هل المجمع مفتوح 24 ساعة؟', 'نعم، الطب العام والطوارئ والمختبر والأشعة تعمل 24 ساعة من السبت إلى الخميس، ويوم الجمعة من 4 مساءً حتى 12 منتصف الليل. والعيادات التخصصية من السبت إلى الخميس في فترتين صباحية ومسائية.'),
               FAQ_INS, FAQ_TABBY, FAQ_VAT, FAQ_WHERE]
    allq = list(general)
    body = page_head('الأسئلة الشائعة', 'إجابات عن الحجز وساعات العمل والتأمين والتقسيط، وأسئلة كل قسم.', btns=False, visual=visual(icon='info'), kick='أسئلة')
    sec = lambda t, items: (f'<section class="sec" style="padding-top:8px"><div class="wrap"><div class="st"><div><h2>{E(t)}</h2></div></div><div class="faq">'
                            + ''.join(f'<details class="card"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in items) + '</div></div></section>')
    body += sec('أسئلة عامة', general)
    for s in DEPT_ORDER:
        f = [x for x in DEPTS[s].get('faq', []) if x not in allq]
        if f:
            allq += f
            body += sec(DEPTS[s]['name'], f)
    ld = [{'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in allq]}]
    body += booking()
    page('/faq/', 'الأسئلة الشائعة – مجمع الشفاء الكامل الطبي في ينبع', 'الأسئلة الشائعة عن مجمع الشفاء الكامل الطبي في ينبع: الحجز، ساعات العمل، التأمين، التقسيط عبر تابي وتمارا، وأسئلة الأقسام.',
         body, ld=ld, crumbs=[('/', 'الرئيسية'), ('/faq/', 'الأسئلة الشائعة')], prio='0.5')


def build_packages():
    """Rebuild /packages/ and each section page in the site shell. Prices, codes, contents and
    WhatsApp links are copied verbatim from the approved source pages (only the frame changes)."""
    tabs_src = None
    for k, (title, photo) in PKG.items():
        h = (PKSRC / f'{k}.html').read_text(encoding='utf-8')
        ttl = html.unescape(re.search(r'<title>(.*?)</title>', h, re.S).group(1)).strip()
        desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', h).group(1))
        sxt = re.search(r'<div class="sxt"><h1>(.*?)</h1><p>(.*?)</p>', h, re.S)
        h1 = html.unescape(re.sub(r'<[^>]+>', '', sxt.group(1))).strip()
        lead = html.unescape(re.sub(r'<i class="sar"[^>]*>.*?</i>', 'ريال', sxt.group(2)))
        lead = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', lead)).strip()
        img = re.search(r'<div class="sxp"><img src="\.\./img/([^".]+)\.webp"', h)
        main = h[h.find('<main'):h.find('</main>')]
        main = main[main.find('>') + 1:]
        main = main[:main.find('<footer')] if '<footer' in main else main
        nav = re.search(r'<nav aria-label="الأقسام"><div class="wrap">(.*?)</div></nav>', h, re.S).group(1)
        nav = re.sub(r'href="\.\./([a-z]+)/"', r'href="/packages/\1/"', nav)
        vat = f'<span class="chip">الأسعار غير شاملة ضريبة القيمة المضافة <bdi class="n" dir="ltr">15%</bdi></span>'
        vis = f'<figure><img src="/packages/img/{img.group(1)}.webp"></figure>' if img else visual(icon='ear')
        tab = f'<span class="chip">{ic("check")}التقسيط متاح عبر تابي وتمارا</span>'
        body = page_head(h1, lead, chips=vat + tab, visual=vis, kick='الباقات والأسعار', btns=False)
        body += (f'<nav class="pktabs" aria-label="أقسام الباقات"><div class="wrap"><div class="in">{nav}</div></div></nav>'
                 f'<section class="sec pkm"><div class="wrap">{main}'
                 f'<p class="vat" style="margin-top:18px">الأسعار غير شاملة ضريبة القيمة المضافة <bdi class="n" dir="ltr">15%</bdi></p></div></section>') + booking()
        page(f'/packages/{k}/', ttl, desc, body, crumbs=[('/', 'الرئيسية'), ('/packages/', 'الباقات والأسعار'), (f'/packages/{k}/', h1)], prio='0.7')
    hub = page_head('باقات الشفاء', 'اختر القسم لعرض الباقات والأسعار المعتمدة وكود كل باقة، واحجز على واتساب.',
                    chips=f'<span class="chip">الأسعار غير شاملة ضريبة القيمة المضافة <bdi class="n" dir="ltr">15%</bdi></span>', visual=visual('lab'), kick='الباقات والأسعار', btns=False)
    hub += f'<section class="sec"><div class="wrap">{pkg_grid(list(PKG))}</div></section>' + booking()
    hsrc = (PKSRC / 'index.html').read_text(encoding='utf-8')
    page('/packages/', html.unescape(re.search(r'<title>(.*?)</title>', hsrc, re.S).group(1)).strip(), html.unescape(re.search(r'<meta name="description" content="([^"]*)"', hsrc).group(1)),
         hub, crumbs=[('/', 'الرئيسية'), ('/packages/', 'الباقات والأسعار')], prio='0.8')


def build_404():
    body = page_head('الصفحة غير موجودة', 'ربما تغيّر رابط الصفحة. يمكنك الرجوع إلى الرئيسية أو اختيار القسم الذي تبحث عنه.', btns=False)
    body += f'<section class="sec" style="padding-top:0"><div class="wrap"><div class="btns" style="margin-bottom:18px"><a class="btn pri" href="/">{ic("home")}الرئيسية</a></div>{dept_grid()}</div></section>' + booking()
    page('/404.html', 'الصفحة غير موجودة | مجمع الشفاء الكامل الطبي', 'الصفحة غير موجودة.', body, robots='noindex')


def build_sitemap():
    today = date.today().isoformat()
    urls = list(PAGES)
    try:
        urls += [('/en' + u, '0.6') for u in EN_URLS]
    except NameError:
        pass
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    xml += ''.join(f'<url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod><priority>{p}</priority></url>\n' for u, p in urls)
    (ROOT / 'sitemap.xml').write_text(xml + '</urlset>\n', encoding='utf-8')
    (ROOT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n', encoding='utf-8')


if __name__ == '__main__':
    import scope_v2
    scope_v2.main()
    try:
        from build_chat import build_chat
        build_chat(DOC, PKGITEMS, SVC)
    except ImportError:
        pass
    build_home()
    build_departments_hub()
    for s in DEPT_ORDER:
        build_dept(s)
    for s in SERVICES:
        build_service(s)
    build_doctors()
    build_about()
    build_privacy()
    build_contact()
    build_corporate()
    build_careers()
    build_insurance()
    build_feedback()
    build_portal()
    build_tools()
    build_faq()
    build_articles()
    build_packages()
    build_404()
    build_sitemap()
    print(len(PAGES), 'pages + 404, sitemap, robots')
