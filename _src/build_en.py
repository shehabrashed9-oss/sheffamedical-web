# -*- coding: utf-8 -*-
"""Builds the English (LTR) pages under /en/. Run from the repo root:
    PYTHONIOENCODING=utf-8 python _src/build_en.py
Reuses the language-neutral helpers of build.py (icons, WhatsApp links, images, constants) and the
English text in en.py. Writes only inside /en/; never touches the Arabic pages, sitemap.xml or robots.txt.
"""
import json, re, sys
from pathlib import Path
from datetime import date

SRC = Path(__file__).resolve().parent
sys.path.insert(0, str(SRC))
import build  # noqa: E402  (has a __main__ guard; importing builds nothing)
import en  # noqa: E402
import intro  # noqa: E402  (home-page film intro)
import privacy  # noqa: E402
from build import E, ic, wa_link, visual, I, SITE, V, GTM, ORG_ID, DOC, ROOT, rank, _yrs  # noqa: E402

RANK_EN = {0: 'Consultant', 1: 'Specialist', 2: 'Registrar', 3: 'Doctor'}
from content import (NINS, DEPTS as AR_DEPTS, DEPT_ORDER, PHONE, PHONE_TEL, WA_TXT, EMAIL, MAPS, MAP_EMBED,  # noqa: E402
                     SOCIAL, REVIEWS)

sys.stdout.reconfigure(encoding='utf-8')
WRITTEN = []
D = en.DEPTS
DE = en.DOCTORS_EN
WA_ICON = '<i class="br" aria-hidden="true">&#xf1d2;</i>'
BOOK_MSG = 'Hello, I would like to book an appointment at Al Shifa Medical Complex.'


def fwd(cls=''):
    """Forward arrow. The icon font's arrow points left (RTL forward); class fl flips it in LTR (see site.css)."""
    return ic('left', ('fl ' + cls).strip())


def initials(name):
    w = [x for x in name.replace('Dr.', '').split() if x not in ('El-Sayeda',)]
    return w[0][0] if w else 'S'


# ---------------------------------------------------------------- layout
WA_MENU = [
    ('Book an appointment', 'cal', BOOK_MSG),
    ('Ask about the price of a service', 'file', 'Hello, I would like to ask about the price of a service.'),
    ('Insurance and instalments', 'shield', 'Hello, I would like to ask about medical insurance or instalments.'),
    ('Lab and X-ray results', 'lab', 'Hello, I would like to ask about a lab or X-ray result.'),
    ('Complaint or suggestion', 'info', 'Hello, I have a complaint or a suggestion.'),
]


def ar_path(url):
    """English URL -> the Arabic equivalent (same path without /en)."""
    return url[3:] if url.startswith('/en/') else '/'


# v2 nav (English): same markup as build.header() / build_v2.nav(), English labels, LTR. Styles: assets/v2k.css.
# same links and order as the Arabic nav (build.header main + build_v2.MORE)
V2_MAIN = [('/en/departments/', 'Departments'), ('/en/doctors/', 'Doctors'), ('/en/offers/', 'Offers'), ('/en/packages/', 'Packages & prices'),
           ('/en/insurance/', 'Insurance'), ('/en/contact/', 'Contact us')]
V2_MORE = [('/en/about/', 'About us'), ('/en/corporate/', 'Corporate services'), ('/en/labor-checks/', 'Worker & licence checks'),
           ('/en/e-services/', 'E-services'), ('/en/tools/', 'Medical calculators'), ('/en/articles/', 'Medical articles'),
           ('/en/faq/', 'FAQ'), ('/en/careers/', 'Careers'), ('/en/feedback/', 'Complaints & suggestions')]


def v2_arrow():
    """v2 round arrow. Not fwd(): class fl is a floating decoration inside .v2k; site.css flips .v2k .ar for lang=en."""
    return f'<span class="ar" aria-hidden="true">{ic("left")}</span>'


def header(url):
    import build_v2 as v2

    def link(u, t):
        on = ' aria-current="page"' if url.startswith(u) else ''
        ar = ' hreflang="ar"' if not u.startswith('/en/') else ''
        return f'<a href="{u}"{on}{ar}>{E(t)}</a>'
    a = ''.join(link(u, t) for u, t in V2_MAIN)
    more = ''.join(link(u, t) for u, t in V2_MORE)
    prefs = (f'<div class="nv-pf"><div class="nv-lang" role="group" aria-label="Language">'
             f'<a href="{ar_path(url)}" hreflang="ar" lang="ar" dir="rtl">عربي</a><span aria-current="true">English</span></div>'
             f'<button type="button" class="nv-th" data-theme-toggle aria-pressed="false">{v2.MOON}{v2.SUN}<span>Dark mode</span></button></div>')
    return (f'<div class="v2k v2k-nv"><header class="nv" data-nv><a class="nv-lg" href="/en/" aria-label="{en.NAME} – home"><img src="/assets/logo.svg" alt="{en.NAME}" width="96" height="40"></a>'
            f'<nav class="nv-l" aria-label="Main menu">{a}'
            f'<div class="nv-mr"><button type="button" class="nv-mb" aria-expanded="false" aria-controls="nvmore">More <i aria-hidden="true"></i></button>'
            f'<div class="nv-mp" id="nvmore" hidden><div class="nv-mg">{more}</div></div></div></nav>'
            f'<div class="nv-tp">{prefs}</div>'
            f'<a class="nv-cta" href="#book">Book now {v2_arrow()}</a>'
            f'<button class="nv-m" type="button" aria-expanded="false" aria-controls="nvd" aria-label="Menu"><span></span><span></span></button>'
            f'<div class="nv-d" id="nvd" hidden>{a}<details class="nv-dm"><summary>More</summary>{more}</details>{prefs}'
            f'<a class="nv-cta" href="#book">Book an appointment {v2_arrow()}</a></div></header></div>')


def footer():
    """v2 footer (English version of build_v2.footer()) + the bottom dock on phones + the WhatsApp menu."""
    hrs = ''.join(f'<li><span>{E(a)}</span> <b class="n">{E(b)}</b></li>' for a, b in en.HOURS)
    soc = ''.join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="{l}"><i class="br" aria-hidden="true">{g}</i></a>' for c, u, g, l in SOCIAL)
    book = wa_link(BOOK_MSG)
    return f'''<div class="v2k"><footer class="fo"><div class="wrap fo-g">
<div><img src="/assets/logo.svg" alt="{en.NAME}" width="120" height="50" loading="lazy"><p>{en.NAME}<br>{E(en.ADDRESS)}</p><div class="fo-cb"><span>A healthcare facility accredited by</span><img src="/assets/brands/cbahi.webp" alt="Saudi Central Board for Accreditation of Healthcare Institutions (CBAHI)" width="208" height="70" loading="lazy" decoding="async"></div><div class="fo-s">{soc}</div></div>
<div><b>Contact</b><a href="tel:{PHONE_TEL}" data-ch="phone" data-sec="footer"><bdi class="n">{PHONE}</bdi></a><a href="{book}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="footer">WhatsApp <bdi class="n">{WA_TXT}</bdi></a><a href="mailto:{EMAIL}">{EMAIL}</a><a href="{MAPS}" target="_blank" rel="noopener">Location on the map</a></div>
<div><b>Opening hours</b><ul>{hrs}</ul><small>{E(en.HOURS_CLINICS)}</small></div>
<div><b>Links</b><a href="/en/departments/">Departments</a><a href="/en/doctors/">Doctors</a><a href="/en/insurance/">Insurance</a><a href="/en/e-services/">E-services</a><a href="/en/faq/">FAQ</a><a href="/en/packages/">Packages &amp; prices</a><a href="/en/offers/">Offers</a><a href="/en/tools/">Medical calculators</a><a href="/en/articles/">Medical articles</a><a href="/en/corporate/">Corporate services</a><a href="/en/feedback/">Complaints &amp; suggestions</a><a href="/en/careers/">Careers</a></div>
</div><p class="wrap fo-c"><span>© 2026 Al Shefaa Alkamel General Medical Clinics. All rights reserved.</span>{privacy.footer_links('en')}<span class="fo-dev">Designed and developed by <a href="https://hybridspro.com/" target="_blank" rel="noopener">hybridspro</a></span></p></footer></div>
<nav class="dock" aria-label="Quick contact"><button type="button" class="w2" data-fab aria-controls="fab-panel" aria-expanded="false">{WA_ICON}<span>Book on WhatsApp</span></button>
<a class="call2" href="tel:{PHONE_TEL}" data-ch="phone" data-sec="dock" aria-label="Call {PHONE}">{ic("phone")}<span>Call</span></a></nav>
{wa_fab()}
{privacy.banner('en')}'''


def wa_fab():
    opts = ''.join(f'<a href="{wa_link(m)}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="fab:{E(l)}">{ic(k)}<span>{E(l)}</span>{fwd("go")}</a>' for l, k, m in WA_MENU)
    opts += f'<a href="/en/packages/">{ic("file")}<span>Packages & prices</span>{fwd("go")}</a>'
    return f'''<div class="fab">
<div class="fab-panel" id="fab-panel" role="dialog" aria-label="Contact us on WhatsApp" hidden>
<div class="fab-hd">{WA_ICON}<div><b>Welcome to Al Shifa Medical Complex</b><span>Choose a service to open a ready WhatsApp message</span></div>
<button type="button" class="fab-x" data-fab-close aria-label="Close">{ic("close")}</button></div>
<div class="fab-list">{opts}</div>
<p class="fab-ft"><span class="n">{E(en.HOURS_SHORT)}</span></p></div>
<div class="fab-stack"><button type="button" class="totop" aria-label="Back to top"><svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="21"/><circle class="pg" cx="24" cy="24" r="21"/></svg>{ic("left")}</button>
<a class="fab-call" href="tel:{PHONE_TEL}" data-ch="phone" data-sec="floating" aria-label="Call us {PHONE}"><span class="ping"></span>{ic("phone")}</a>
<button type="button" class="fab-btn" data-fab aria-controls="fab-panel" aria-expanded="false" aria-label="Contact us on WhatsApp"><span class="ping"></span>{WA_ICON}</button></div></div>'''


# site.js scrolls rails with negative scrollLeft (RTL only). In LTR that clamps to 0, so the English pages
# take over the prev/next clicks (capture phase on the rail) and scroll forward with positive values.
RAIL_FIX = ("<script>document.addEventListener('DOMContentLoaded',function(){document.querySelectorAll('[data-rail]').forEach(function(r){"
            "var tr=r.querySelector('.rail-tr');r.addEventListener('click',function(e){var b=e.target.closest('.rb');if(!b||!r.contains(b))return;"
            "e.stopPropagation();tr.scrollBy({left:(+b.dataset.dir)*tr.clientWidth*.85,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});},true);});});</script>")


def clinic_ld():
    return {
        '@type': 'MedicalClinic', '@id': ORG_ID, 'name': en.NAME, 'alternateName': en.NAME_AR,
        'url': SITE + '/en/', 'logo': SITE + '/assets/logo.svg', 'image': SITE + '/assets/og.jpg', 'telephone': PHONE_TEL, 'email': EMAIL,
        'priceRange': '$$', 'currenciesAccepted': 'SAR', 'paymentAccepted': 'Cash, Credit Card, Insurance, Tabby, Tamara',
        'address': {'@type': 'PostalAddress', 'streetAddress': 'Omar Ibn Al-Khattab Street', 'addressLocality': 'Yanbu', 'addressRegion': 'Al Madinah Region', 'addressCountry': 'SA'},
        'openingHoursSpecification': [
            {'@type': 'OpeningHoursSpecification', 'dayOfWeek': ['Saturday', 'Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday'], 'opens': '00:00', 'closes': '23:59'},
            {'@type': 'OpeningHoursSpecification', 'dayOfWeek': 'Friday', 'opens': '16:00', 'closes': '23:59'}],
        'sameAs': [u for _, u, _, _ in SOCIAL],
        'department': [{'@type': 'MedicalClinic', 'name': D[s]['name'], 'url': f'{SITE}/en/{s}/'} for s in DEPT_ORDER],
    }


def crumbs_nav(crumbs):
    items = ''.join((f'<li><a href="{u}">{E(n)}</a></li>' if i < len(crumbs) - 1 else f'<li aria-current="page">{E(n)}</li>') for i, (u, n) in enumerate(crumbs))
    return f'<nav aria-label="Breadcrumb"><ol class="crumbs">{items}</ol></nav>'


def place_crumbs(body, crumbs):
    if not crumbs:
        return body.replace('<!--crumbs-->', '')
    if '<!--crumbs-->' in body:
        return body.replace('<!--crumbs-->', crumbs_nav(crumbs), 1).replace('<!--crumbs-->', '')
    return f'<div class="wrap" style="padding-top:8px">{crumbs_nav(crumbs)}</div>' + body


def page(url, title, desc, body, ld=None, crumbs=None, clinic=False):
    """url is the English path, e.g. /en/doctors/dr-yahia/."""
    ar = ar_path(url)
    if len(title) > 65:
        title = title.replace(' | Al Shifa Medical Complex – Yanbu', ' | Al Shifa Yanbu').replace(' | Al Shifa Medical Complex', ' | Al Shifa Yanbu')
        title = title.replace(' – Al Shifa Medical Complex in Yanbu', ' | Al Shifa Yanbu')
    for a, b in ((' | Al Shifa Yanbu', ' | Al Shifa'), (' | Al Shifa', '')):
        if len(title) > 65 and title.endswith(a):  # Google cuts titles past ~65 characters
            title = title[:-len(a)] + b
    graph = [clinic_ld()] if clinic else []
    graph.append({'@type': 'WebPage', '@id': SITE + url, 'url': SITE + url, 'name': title, 'description': desc, 'inLanguage': 'en',
                  'isPartOf': {'@type': 'WebSite', 'name': en.NAME, 'url': SITE + '/en/'}, 'publisher': {'@id': ORG_ID}})
    if crumbs:
        graph.append({'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + u} for i, (u, n) in enumerate(crumbs)]})
    graph += ld or []
    ldj = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    doc = f'''<!doctype html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{SITE}{url}">
<link rel="alternate" hreflang="ar" href="{SITE}{ar}"><link rel="alternate" hreflang="en" href="{SITE}{url}"><link rel="alternate" hreflang="x-default" href="{SITE}{ar}">
<meta name="theme-color" content="#F4FAFD">
<script>try{{var t=localStorage.getItem('theme');if(t=='dark'){{document.documentElement.dataset.theme='dark';document.querySelector('meta[name=theme-color]').content='#0D1318'}}}}catch(e){{}}</script>
<link rel="icon" href="/assets/favicon.png">
<link rel="preload" href="/fonts/tajawal-la-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/tajawal-la-800.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css?v={V}">
{intro.head_script() + intro.css_link(V) if url == "/en/" else ""}
<link rel="stylesheet" href="/assets/chat.css?v={V}" media="print" onload="this.media='all'"><noscript><link rel="stylesheet" href="/assets/chat.css?v={V}"></noscript>
<link rel="stylesheet" href="/assets/v2k.css?v={V}">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_GB">
<meta property="og:locale:alternate" content="ar_SA">
<meta property="og:site_name" content="{en.NAME}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{SITE}/assets/og.jpg">
<meta property="og:url" content="{SITE}{url}">
<meta name="twitter:card" content="summary_large_image">
{GTM}
<script type="application/ld+json">{ldj}</script>
</head>
<body{' class="home"' if url == "/en/" else ""}>
{intro.overlay("en") if url == "/en/" else ""}
<a class="skip" href="#main">Skip to content</a>
{header(url)}
<main id="main" tabindex="-1">
{place_crumbs(body, crumbs)}
</main>
{footer()}
<script src="/assets/site.js?v={V}" defer></script>
<script src="/assets/motion.js?v={V}" defer></script>
<script src="/assets/chat.js?v={V}" defer></script>
<script src="/assets/v2k.js?v={V}" defer></script>
<script src="/assets/consent.js?v={V}" defer></script>
{intro.js_tag(V) if url == "/en/" else ""}
</body>
</html>
'''
    out = ROOT / url.strip('/') / 'index.html'
    assert out.resolve().is_relative_to((ROOT / 'en').resolve()), out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(re.sub(r'\n{2,}', '\n', doc), encoding='utf-8')
    WRITTEN.append(url)


# ---------------------------------------------------------------- components
def live_chip():
    return '<span class="chip live"><span>24 hours · Sat–Thu</span></span>'


def hours_chip(h24):
    return live_chip() if h24 else f'<span class="chip">{ic("clock")}Saturday – Thursday · mornings and evenings</span>'


def page_head(h1, lead, chips='', vis='', btns=True, kick=None, wa=None, call=False):
    bk = f'<a class="btn {"gh" if call else "pri"}" href="#book">{ic("cal")}Book an appointment</a>'
    w = f'<a class="btn wa" href="{wa or wa_link(BOOK_MSG)}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="hero">{WA_ICON}WhatsApp</a>'
    cl = f'<a class="btn pri" href="tel:{PHONE_TEL}" data-ch="phone" data-sec="hero">{ic("phone")}Call now <bdi class="n">{PHONE}</bdi></a>' if call else ''
    b = f'<div class="btns">{cl + w + bk if call else bk + w}</div>' if btns else ''
    k = f'<span class="kick">{E(kick)}</span>' if kick else ''
    m = re.search(r'<img src="([^"]+)"', vis or '')
    bg = f'<img class="bg" src="{m.group(1)}" alt="" width="900" height="1612" fetchpriority="high">' if m else ''
    mi = re.search(r'<i class="si"[^>]*>(.*?)</i>', vis or '') if not m else None
    deco = f'<i class="si deco" aria-hidden="true">{mi.group(1)}</i>' if mi else ''
    return f'''<section class="ph{" has-bg" if bg else ""}">{bg}<div class="wrap"><!--crumbs--><div class="in"><div>{k}<h1>{E(h1)}</h1><p class="lead">{E(lead)}</p>
<div class="chips">{chips}</div>{b}</div>{deco}</div></div></section>'''


def sec_head(kick, h2, p='', link=None):
    a = f'<a class="btn gh" href="{link[0]}">{link[1]} {fwd()}</a>' if link else ''
    return f'<div class="st"><div><span class="kick">{kick}</span><h2>{h2}</h2>{f"<p>{p}</p>" if p else ""}</div>{a}</div>'


def rail(items_html, label):
    return (f'<div class="rail" data-rail><div class="rail-tr" tabindex="0" role="region" aria-label="{E(label)}">{items_html}</div>'
            f'<div class="rail-nav"><button type="button" class="rb prev" data-dir="-1" aria-label="Previous">{ic("left")}</button>'
            f'<button type="button" class="rb next" data-dir="1" aria-label="Next">{ic("left")}</button></div></div>')


def dept_card(s):
    d, a = D[s], AR_DEPTS[s]
    sub = f'<small class="h24">{ic("clock")}24 hours · Sat–Thu</small>' if a['h24'] else f'<small>{ic("clock")}Mornings and evenings</small>'
    return f'<a class="card dc" href="/en/{s}/"><span class="ic">{ic(a["icon"])}</span><b>{E(d["name"])}</b>{sub}</a>'


def dept_grid():
    return '<div class="dg">' + ''.join(dept_card(s) for s in DEPT_ORDER) + '</div>'


def dept_rcard(s):
    d, a = D[s], AR_DEPTS[s]
    top = (f'<img src="/packages/img/{a["photo"]}-s.webp" alt="" loading="lazy" width="360" height="480">' if a['photo']
           else f'<span class="ph-ic">{ic(a["icon"])}</span>')
    h = f'<small class="h24">{ic("clock")}24 hours · Sat–Thu</small>' if a['h24'] else f'<small>{ic("clock")}Mornings and evenings</small>'
    return (f'<a class="card rc" href="/en/{s}/"><span class="top">{top}<span class="ic">{ic(a["icon"])}</span></span>'
            f'<span class="bd"><b>{E(d["name"])}</b><span>{E(d["blurb"])}</span>{h}</span></a>')


def tline(d):
    """One title format everywhere: «Rank | Specialty»."""
    n = rank(d)[0]
    dep = D[d["dept"]]["name"]
    return dep if n == 3 else f'{RANK_EN[n]} | {dep}'


def doc_card(d):
    """Al-Wasj doctor card (see build.doc_card)."""
    e = DE[d['slug']]
    dep = D[d['dept']]['name']
    url = f'/en/doctors/{d["slug"]}/'
    wa = wa_link(f'Hello, I would like to book an appointment with {e["name"]} ({dep}) at Al Shifa Medical Complex.')
    q = ' '.join([e['name'], e['title'], dep] + e['hl'])
    n = _yrs(d)
    yrb = (f'<span class="yrb"><b class="n" dir="ltr">{n}{"+" if "over" in e.get("years", "").lower() or "more" in e.get("years", "").lower() else ""}</b>'
           f'<span>years of experience</span></span>') if n else ''
    av = (f'<img class="av dph" src="/assets/doctors/{d["x"]["photo"]}.webp?v=p2" alt="" width="660" height="876" loading="lazy">' if d['x'].get('photo')
          else f'<span class="av{" f" if d["g"] == "f" else ""}" aria-hidden="true">{initials(e["name"])}</span>')
    rows = [('badge', e['quals'][0] if e.get('quals') else '')] + [('shield', ', '.join(e['hl'][:2])), ('cal', e['days'])]
    did = f'dd-{d["slug"]}'
    tt = f'<p class="tt">{E(e["title"])}</p>'
    if e.get('member'):  # membership line shown on the card
        tt += f'<p class="tm">{E(e["member"])}</p>'
    return (f'<article class="card drc wc" data-dept="{d["dept"]}" data-g="{d["g"]}" data-q="{E(q)}">'
            f'<a class="pv" href="{url}" tabindex="-1" aria-hidden="true"><span class="fr">{av}</span>'
            f'</a>'
            f'<div class="nm"><h3><a href="{url}">{E(e["name"])}</a></h3>{tt}</div>'
            f'<button type="button" class="dtg" aria-expanded="false" aria-controls="{did}">Details{fwd()}</button>'
            f'<div class="dt" id="{did}"><div class="dtop"><span class="dep">{E(dep)}</span>{yrb or '<span class="yrb yrb-0" aria-hidden="true"></span>'}</div>' + ''.join((f'<p>{ic(i)}<span>{E(t)}</span></p>' if t else '<p class="ph" aria-hidden="true"></p>') for i, t in rows) +
            f'<a class="more" href="{url}">View full profile{fwd()}</a></div>'
            f'<a class="btn bk" href="{wa}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="doctor_card">{ic("cal")}Book</a></article>')

def doc_grid(docs):
    return '<div class="drg">' + ''.join(doc_card(d) for d in docs) + '</div>'


def faq_block(items, title='Frequently asked questions'):
    if not items:
        return '', []
    qs = ''.join(f'<details class="card"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in items)
    ld = [{'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in items]}]
    return f'<section class="sec"><div class="wrap"><div class="st"><div><span class="kick">Questions</span><h2>{title}</h2></div></div><div class="faq">{qs}</div></div></section>', ld


def booking(pre=None, pre_doc=None):
    """English booking: WhatsApp buttons with English prefilled text (the site.js booking form writes an Arabic message)."""
    if pre_doc:
        e = DE[pre_doc]
        main_msg = f'Hello, I would like to book an appointment with {e["name"]} ({D[DOC[pre_doc]["dept"]]["name"]}) at Al Shifa Medical Complex.'
        main_lbl = f'Book with {e["short"]} on WhatsApp'
    elif pre:
        main_msg = f'Hello, I would like to book an appointment in {D[pre]["name"]} at Al Shifa Medical Complex.'
        main_lbl = f'Book {D[pre]["name"]} on WhatsApp'
    else:
        main_msg, main_lbl = BOOK_MSG, 'Book on WhatsApp'
    picks = ''.join(f'<a href="{wa_link(f"Hello, I would like to book an appointment in {D[s]["name"]} at Al Shifa Medical Complex.")}" target="_blank" rel="noopener" '
                    f'data-ch="whatsapp" data-sec="booking_dept">{E(D[s]["name"])}</a>' for s in DEPT_ORDER)
    return f'''<section class="sec" id="book"><div class="wrap"><div class="card book">
<div class="side"><span class="kick">Enquiry</span><h2>Ask in a minute</h2>
<p>Tap a button to open a ready WhatsApp message to our customer service team. They will contact you to confirm the appointment.</p>
<ul><li>{ic("phone")}<span>Call: <a href="tel:{PHONE_TEL}" data-ch="phone" data-sec="booking"><bdi class="n">{PHONE}</bdi></a></span></li>
<li>{WA_ICON}<span>WhatsApp: <a href="{wa_link()}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="booking"><bdi class="n">{WA_TXT}</bdi></a></span></li>
<li>{ic("clock")}<span class="n">{E(en.HOURS_SHORT)}</span></li>
<li>{ic("shield")}<span>We accept medical insurance, and instalments are available through Tabby and Tamara</span></li></ul></div>
<div class="ebk">
<div class="btns"><a class="btn pri" href="{wa_link(main_msg)}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="booking">{WA_ICON}{E(main_lbl)}</a>
<a class="btn wa" href="tel:{PHONE_TEL}" data-ch="phone" data-sec="booking">{ic("phone")}Call <bdi class="n">{PHONE}</bdi></a></div>
<p class="ebk-l">Or choose a department:</p>
<div class="tags">{picks}</div>
</div></div></div></section>'''


def services_block(srcs, title='Services', wide_over=10):
    """srcs: [(Arabic services.json dept, [Arabic groups] or None, Arabic regex filter or None)]. Shows the English items."""
    out = []
    for dep, groups, flt in srcs:
        for g, items in build.SVC.get(dep, {}).items():
            if groups is not None and g not in groups:
                continue
            tr = en.SVC[dep][g]
            assert len(tr) == len(items), f'services.json changed: {dep} / {g} has {len(items)} items, en.py has {len(tr)}'
            names = [t for (n, _), t in zip(items, tr) if (not flt or re.search(flt, n))]
            if not names:
                continue
            gl = en.GROUPS[g]
            out.append((gl if dep == srcs[0][0] else f'{gl} — {en.SVC_DEPT[dep]}', names))
    if not out:
        return ''
    seen = []
    for _, names in out:
        seen += [n for n in names if n not in seen]
    return f'<section class="sec"><div class="wrap"><div class="st"><div><span class="kick">What we offer</span><h2>{E(title)}</h2></div></div>{build.svc_chips(seen, en=True)}</div></section>'


def packages_link(keys=None):
    href = f'/en/packages/{keys[0]}/' if keys and len(keys) == 1 else '/en/packages/'
    return (f'<section class="sec" style="padding-top:0"><div class="wrap"><a class="card dc" style="min-height:0;flex-direction:row;align-items:center" href="{href}">'
            f'<span class="ic">{ic("file")}</span><b>Packages & prices</b></a></div></section>')


# ---------------------------------------------------------------- pages
# ---------------------------------------------------------------- home: the same v2 sections as the Arabic home (build_v2.py), in English
SERV_EN = [  # same cards, chips and order as build_v2.SERV (translated only)
    ('tube', 'Laboratory', ['Blood count', 'Blood sugar', 'Thyroid', 'Vitamins'], 'A laboratory open 24 hours from Saturday to Thursday, with lab test packages at a set price and code.', '/en/lab/'),
    ('xray', 'Radiology', ['X-rays', 'Ultrasound', 'Contrast X-rays'], 'X-rays and ultrasound 24 hours from Saturday to Thursday, in the same complex.', '/en/radiology/'),
    ('tooth', 'Dentistry', ['Cleaning', 'Fillings', 'Root canal treatment', "Children's teeth"], 'Scaling and cleaning, fillings, extractions and dental care for children.', '/en/dental/'),
    ('laser', 'Laser and cosmetics', ['Laser for women', 'Laser for men', 'Botox', 'Fillers'], 'Laser hair removal, Botox, fillers and skin glow sessions.', '/en/dermatology/'),
    ('eye', 'Ophthalmology', ['Eye test', 'Eye pressure', 'Contact lenses'], 'Eye examinations, eye tests and contact lenses.', '/en/ophthalmology/'),
    ('stroller', 'Obstetrics and gynaecology', ['Pregnancy follow-up', 'Ultrasound', 'Delayed pregnancy'], 'Pregnancy follow-up, ultrasound and contraception.', '/en/obgyn/'),
    ('stethoscope', 'General practice and emergency', ['Examination', 'IV fluids', 'Nebuliser', 'ECG'], 'A general practitioner and emergency care 24 hours from Saturday to Thursday, for adults and children.', '/en/general-practice/'),
    ('clipboard', 'Worker and licence checks', ['Residency', 'Municipality', 'Driving licence'], 'Medical checks for workers and driving licences.', '/en/labor-checks/'),
]


def v2_hero():
    from content import INSURERS

    def logo(k):
        return next((f'{k}.{x}' for x in ('svg', 'webp', 'png') if (ROOT / 'assets' / 'insurers' / f'{k}.{x}').exists()), None)
    li = [(logo(k), n) for k, _, n in INSURERS if logo(k)]
    ins = ''.join(f'<li><img src="/assets/insurers/{f}?v={V}" alt="{E(n)}" width="96" height="40" loading="lazy"></li>' for f, n in li)
    ins += ''.join(f'<li aria-hidden="true"><img src="/assets/insurers/{f}?v={V}" alt="" width="96" height="40" loading="lazy"></li>' for f, n in li)
    return f"""<section class="hx" data-hero aria-labelledby="h1"><div class="hx-p">
<div class="wv wv-h" data-scale=".7" aria-hidden="true"></div><div class="hx-bg" aria-hidden="true"><picture><source media="(max-width:700px)" srcset="/packages/img/building-dusk-s.webp"><img src="/packages/img/building-dusk.webp" alt="" width="900" height="1612" loading="lazy" decoding="async"></picture></div>
<h1 id="h1">Complete <em>medical care</em><br>in one place in Yanbu</h1>
<div class="hx-g">
<div class="hx-st"><span class="hx-ic" aria-hidden="true">{ic("clock")}</span><b class="n">24</b><span>hours</span><small>Saturday – Thursday · general practice, emergency, laboratory and radiology</small></div>
<div class="hx-mid"><figure class="hx-im"><img class="a" src="/packages/img/gp.webp" alt="A general practitioner examining a patient at Al Shifa Medical Complex" width="900" height="1612" fetchpriority="high"></figure><div class="hx-cb"><span>A healthcare facility accredited by</span><img src="/assets/brands/cbahi-t.webp" alt="Saudi Central Board for Accreditation of Healthcare Institutions (CBAHI)" width="420" height="137" decoding="async"></div></div>
<div class="hx-sd"><p>{len(DEPT_ORDER)} departments and clinics, {len(DOC)} doctors, and package prices published before your visit.</p>
<a class="pill" href="#book" data-sec="v2_hero">Book your appointment {v2_arrow()}</a></div>
</div>
<div class="hx-ins"><span>We work with {NINS} insurance companies, including:</span><div class="hx-mq"><ul>{ins}</ul></div></div>
</div></section>"""


def v2_services():
    cards = ''.join(f'<a class="sv" href="{u}"><span class="sv-i"><img src="/assets/3d/{i}.webp" alt="" width="200" height="200" loading="lazy"></span>'
                    f'<b>{E(t)}</b><ul class="chips">{"".join(f"<li>{E(c)}</li>" for c in ch)}</ul><p>{E(p)}</p></a>' for i, t, ch, p, u in SERV_EN)
    return f"""<section class="hz" data-hz aria-labelledby="hz-h"><div class="hz-s"><div class="wrap"><div class="row"><h2 id="hz-h" class="tt sm">Our services</h2><a class="lk" href="/en/departments/">All departments {v2_arrow()}</a></div></div>
<div class="hz-v"><div class="hz-t">{cards}</div></div></div></section>"""


def v2_reviews():
    cards = ''
    for i, (n, w, t, _) in enumerate(REVIEWS):
        cards += (f'<figure class="rq" style="--r:{(-4, 3, -2, 5, -3)[i % 5]}deg"><span class="q" aria-hidden="true">&#8221;</span><blockquote>{E(t)}</blockquote>'
                  f'<figcaption>— <bdi>{E(n)}</bdi> · {E(en.REVIEW_WHEN.get(w, ""))} · Google Maps</figcaption></figure>')
    return f"""<section class="rv2" aria-labelledby="rv-h"><div class="rv-c"><h2 id="rv-h" class="tt">What our<br><em>patients say</em></h2>
<a class="grate" href="{MAPS}" target="_blank" rel="noopener"><b class="n">4.4</b> out of 5 · based on 941 reviews on Google</a></div>
<div class="rv-t" aria-label="Google reviews"><div class="rv-r">{cards}{cards.replace("<figure ", "<figure aria-hidden=\"true\" ")}</div></div></section>"""


def v2_faq():
    items = [en.FAQ_BOOK, ('What are the opening hours?', en.FAQ_OPEN[1].replace('Yes. ', '', 1)), en.FAQ_INS, en.FAQ_TABBY, en.FAQ_WHERE, en.FAQ_VAT]
    q = ''.join(f'<details><summary>{E(a)}<span class="qa" aria-hidden="true">{ic("left")}</span></summary><p>{E(b)}</p></details>' for a, b in items)
    ld = [{'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': a, 'acceptedAnswer': {'@type': 'Answer', 'text': b}} for a, b in items]}]
    return f"""<section class="fq" aria-labelledby="fq-h"><div class="wrap fq-g"><h2 id="fq-h" class="tt">Frequently<br>asked questions</h2><div class="fq-l">{q}</div></div></section>""", ld


def v2_booking():
    """Same request form as the Arabic home: v2k.js writes the WhatsApp message in English on lang=en pages."""
    from content import WA
    docs = {D[k]['name']: [DE[d['slug']]['name'] for d in DOC.values() if d['dept'] == k] for k in DEPT_ORDER}
    opts = ''.join(f'<option>{E(D[k]["name"])}</option>' for k in DEPT_ORDER)
    fl = ''.join(f'<img class="fl f{i}" src="/assets/3d/{n}.webp" alt="" width="160" height="160" loading="lazy">' for i, n in enumerate(['heart', 'drop', 'tube', 'capsule', 'stethoscope']))
    return f"""<section class="bk" id="book" aria-labelledby="bk-h"><div class="bk-p"><div class="sp-fl" aria-hidden="true">{fl}</div>
<div class="bk-s"><span class="bk-k">Enquiry</span><h2 id="bk-h">Ask<br>in a minute</h2>
<p>Fill in your details and tap send. A ready WhatsApp message to our customer service team opens, and they contact you to confirm the appointment.</p>
<ul><li>{ic("phone")}<span>Call: <a href="tel:{PHONE_TEL}" data-ch="phone" data-sec="v2_booking"><bdi class="n">{PHONE}</bdi></a></span></li>
<li>{WA_ICON}<span>WhatsApp: <a href="{wa_link(BOOK_MSG)}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="v2_booking"><bdi class="n">{WA_TXT}</bdi></a></span></li>
<li>{ic("clock")}<span class="n">{E(en.HOURS_SHORT)}</span></li>
<li>{ic("shield")}<span>We accept medical insurance, and instalments are available through Tabby and Tamara</span></li></ul></div>
<form class="bf2" method="post" novalidate data-wa="{WA}" data-docs="{E(json.dumps(docs, ensure_ascii=False))}">
<div class="fd h"><label for="bf-name">Name</label><input id="bf-name" name="name" autocomplete="name" required></div>
<div class="fd h"><label for="bf-tel">Mobile number</label><input id="bf-tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" placeholder="05xxxxxxxx" required></div>
<div class="fd h"><label for="bf-dept">Department</label><select id="bf-dept" name="dept" required><option value="">Choose a department</option>{opts}</select></div>
<div class="fd h"><label for="bf-doc">Doctor <em>(optional)</em></label><select id="bf-doc" name="doctor"></select></div>
<div class="fd h"><label for="bf-day">Preferred day <em>(optional)</em></label><input id="bf-day" name="day" type="date"></div>
<div class="fd h"><span class="lb">Time of day <em>(optional)</em></span><div class="sg" role="radiogroup" aria-label="Time of day"><label><input type="radio" name="period" value="Morning"><span>Morning</span></label><label><input type="radio" name="period" value="Evening"><span>Evening</span></label></div></div>
<div class="fd"><span class="lb">Payment <em>(optional)</em></span><div class="sg" role="radiogroup" aria-label="Payment"><label><input type="radio" name="pay" value="Cash"><span>Cash</span></label><label><input type="radio" name="pay" value="Insurance"><span>Insurance</span></label></div></div>
<div class="fd"><label for="bf-notes">Notes <em>(optional)</em></label><textarea id="bf-notes" name="notes" rows="3"></textarea></div>
<p class="er" role="alert">Write your name and mobile number and choose a department to send the request.</p>
<div class="fd">{privacy.agree('en', 'bf2')}</div>
<p class="er" data-agree-err role="alert">{privacy.agree_msg('en')}</p>
<button class="pill bk-go" type="submit">{WA_ICON} Send the request on WhatsApp</button>
</form></div></section>"""


def v2_contact():
    hrs = ''.join(f'<li><span>{E(a)}</span> <b class="n">{E(b)}</b></li>' for a, b in en.HOURS)
    soc = ''.join(f'<a href="{u}" target="_blank" rel="noopener" data-ch="{c}" data-sec="v2_contact" aria-label="{l}"><i class="br" aria-hidden="true">{g}</i></a>' for c, u, g, l in SOCIAL)
    book = wa_link(BOOK_MSG)
    return f"""<section class="co" aria-labelledby="co-h"><div class="wrap"><div class="co-h"><h2 id="co-h" class="tt sm">Get in touch directly</h2>
<p class="sub">We are happy to answer your questions and arrange your appointments.</p></div>
<div class="co-g"><div class="co-l">
<a class="cc" href="{MAPS}" target="_blank" rel="noopener"><span class="cc-i">{ic("pin")}</span><span><b>Location</b><span>{E(en.ADDRESS)}</span></span>{v2_arrow()}</a>
<a class="cc" href="tel:{PHONE_TEL}" data-ch="phone" data-sec="v2_contact"><span class="cc-i">{ic("phone")}</span><span><b>Call us</b><bdi class="n">{PHONE}</bdi></span>{v2_arrow()}</a>
<a class="cc" href="{book}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="v2_contact"><span class="cc-i wa">{WA_ICON}</span><span><b>WhatsApp chat</b><bdi class="n">{WA_TXT}</bdi></span>{v2_arrow()}</a>
<div class="cc"><span class="cc-i">{ic("clock")}</span><span><b>Opening hours</b><ul>{hrs}</ul><small>{E(en.HOURS_CLINICS)}</small></span></div>
<div class="cc"><span class="cc-i">{ic("users")}</span><span><b>Follow us</b><span class="cc-s">{soc}</span></span></div></div>
<div class="co-m">{build.map_ph("Al Shifa Medical Complex on the map", "Show map")}
<a class="co-o" href="{MAPS}" target="_blank" rel="noopener">{ic("pin")} Open in Google Maps</a></div></div></div></section>"""


def v2_cta():
    return f"""<section class="ct" aria-labelledby="ct-h"><div class="wrap"><h2 id="ct-h" class="tt">Your health<br>starts here</h2>
<p class="sub">{E(en.ADDRESS)} · 24 hours from Saturday to Thursday</p>
<div class="ct-b"><a class="pill" href="{wa_link(BOOK_MSG)}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="v2_cta">{WA_ICON} Book on WhatsApp</a>
<a class="pill gh" href="tel:{PHONE_TEL}" data-ch="phone" data-sec="v2_cta">{ic("phone")} <bdi class="n">{PHONE}</bdi></a></div></div>
<div class="wv" aria-hidden="true"></div></section>"""


def build_home():
    """Same order as the Arabic home (build.build_home): v2 hero and services, packages link, doctors, insurance,
    then v2 reviews, FAQ, booking form, contact cards with the click-to-load map, and the closing waves."""
    docs = list(DOC.values())
    k = lambda h: f'<div class="v2k">{h}</div>'
    import en_packages, en_articles, content
    pk = (f'<section class="sec"><div class="wrap">{sec_head("Offers and packages", "Packages with clear prices", "Lab, gynaecology, eye, dental, skin and laser packages at the approved price, each with its code.", ("/en/packages/", "All packages and prices"))}'
          f'{rail(en_packages.pkg_cards(list(content.PKG)), "Packages")}</div></section>')
    arts = (f'<section class="sec"><div class="wrap">{sec_head("Medical articles", "Read before your visit", "", ("/en/articles/", "All articles"))}'
            f'<ol class="artl">{en_articles.art_list(en_articles.ARTICLES_EN[:4])}</ol></div></section>')
    dr = (f'<section class="sec"><div class="wrap">{sec_head("Our medical team", "Our doctors", "", ("/en/doctors/", "All doctors"))}'
          f'{rail("".join(doc_card(d) for d in docs), "Our doctors")}</div></section>')
    ins = f'''<section class="sec"><div class="wrap"><div class="ins">
<div class="card insc"><span class="ic">{ic("shield")}</span><div><span class="kick">Medical insurance</span><h2>We accept medical insurance</h2>
<p>To check that your insurance company covers the service you need, send us the company name and the service before your visit.</p>
<a class="btn wa" href="{wa_link("Hello, I would like to check my insurance cover. Insurance company: ")}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="insurance">{WA_ICON}Ask about your cover</a></div></div>
<div class="card insc tab"><span class="ic">{ic("check")}</span><div><span class="kick">Instalments</span><h2>Pay in instalments with Tabby and Tamara</h2>
<div class="paylg"><img src="/assets/brands/tabby.svg" alt="Tabby" width="92" height="36" loading="lazy"><img src="/assets/brands/tamara.webp" alt="Tamara" width="111" height="36" loading="lazy"></div>
<p>Split the cost of your services into instalments with Tabby and Tamara. Ask us which services are available in instalments.</p>
<a class="btn pri" href="{wa_link("Hello, I would like to ask about paying in instalments with Tabby or Tamara.")}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="installments">{WA_ICON}Ask about instalments</a></div></div>
</div><div class="insw"><h3>Our contracted insurers <small>{NINS} companies</small></h3>{build.ins_logos('en')}<p class="insnote">Don't see your company? <a href="{wa_link("Hello, I would like to check my insurance cover. Insurance company: ")}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="insurance">Ask us on WhatsApp</a></p></div></div></section>'''

    vfaq, vld = v2_faq()
    page('/en/', 'Al Shifa Medical Complex – Medical Centre and Emergency in Yanbu',
         'Al Shifa Medical Complex in Yanbu: general practice, emergency, lab and radiology 24 hours Sat–Thu, Friday from 4 pm, and specialist clinics. Call 014 322 5499.',
         k(v2_hero()) + k(v2_services()) + pk + dr + ins + arts + k(v2_reviews()) + k(vfaq) + k(v2_booking()) + k(v2_contact()) + k(v2_cta()),
         ld=vld, clinic=True)


def build_departments_hub():
    body = page_head('Departments and clinics at Al Shifa',
                     'Thirteen departments and clinics in one place in Yanbu. General practice, emergency, laboratory, radiology and worker medicals are open 24 hours from Saturday to Thursday (Friday from 4:00 pm), and the specialist clinics are open Saturday to Thursday, mornings and evenings.',
                     chips=live_chip(), vis=visual(icon='hosp'))
    body += f'<section class="sec" style="padding-top:12px"><div class="wrap">{dept_grid()}</div></section>' + booking()
    page('/en/departments/', 'Departments and Clinics | Al Shifa Medical Complex – Yanbu',
         'Departments at Al Shifa Medical Complex in Yanbu: general practice, emergency, internal medicine, paediatrics, gynaecology, eyes, ENT, skin, dental and lab.',
         body, crumbs=[('/en/', 'Home'), ('/en/departments/', 'Departments')])


def build_dept(s):
    d, a = D[s], AR_DEPTS[s]
    docs = [x for x in DOC.values() if x['dept'] == s]
    if s == 'emergency':
        docs = [DOC['dr-ahmed'], DOC['dr-madiha']]
    chips = hours_chip(a['h24'])
    if docs:
        chips += f'<span class="chip">{ic("doc")}{E(", ".join(DE[x["slug"]]["short"] for x in docs))}</span>'
    wa = wa_link(f'Hello, I would like to book an appointment in {d["name"]} at Al Shifa Medical Complex.')
    body = page_head(d['h1'], d['desc'], chips=chips, vis=visual(a['photo'], a['icon']), kick=d['name'], wa=wa, call=(s == 'emergency'))
    body += services_block([(n, a['groups'], None) for n in a['svc']], title=f'{d["name"]} services')
    if a['extra']:
        _, dep, groups = a['extra'][:3]
        body += services_block([(dep, groups, a['extra'][3] if len(a['extra']) > 3 else None)], title=d['extra_title'])
    import en_services, en_packages
    body += en_services.sub_links(s)
    for k in a['pkgs'][:1]:
        body += en_packages.price_block(k)
    if len(a['pkgs']) > 1:
        body += f'<section class="sec"><div class="wrap"><div class="st"><div><span class="kick">Packages</span><h2>Department packages</h2></div></div>{en_packages.pkg_grid(a["pkgs"])}</div></section>'
    if docs:
        body += f'<section class="sec"><div class="wrap"><div class="st"><div><span class="kick">Doctors</span><h2>{E(d["name"])} doctors</h2></div></div>{doc_grid(docs)}</div></section>'
    faq, fld = faq_block(en.dept_faq(s) + [en.FAQ_INS, en.FAQ_WHERE])
    body += booking(pre=s) + faq
    page(f'/en/{s}/', d['title'], d['meta'], body, ld=fld, crumbs=[('/en/', 'Home'), ('/en/departments/', 'Departments'), (f'/en/{s}/', d['name'])])


def build_doctors():
    used = [k for k in DEPT_ORDER if any(x['dept'] == k for x in DOC.values())]
    chips = ''.join(f'<button type="button" data-d="{k}" aria-pressed="false">{E(D[k]["name"])}</button>' for k in used)
    tools = (f'<div class="dfl" data-dfl data-en><label class="dsr">{ic("search")}<input type="search" placeholder="Search by doctor name, specialty or condition" aria-label="Find a doctor"></label>'
             f'<div class="dch" role="group" aria-label="Department"><button type="button" data-d="" aria-pressed="true">All departments</button>{chips}</div>'
             '<div class="dch dg" role="group" aria-label="Doctor gender"><button type="button" data-g="" aria-pressed="true">All</button>'
             '<button type="button" data-g="m" aria-pressed="false">Male doctor</button><button type="button" data-g="f" aria-pressed="false">Female doctor</button></div>'
             f'<p class="dct" aria-live="polite"><bdi class="n">{len(DOC)}</bdi> doctors</p></div>')
    groups = (f'<h2 class="sr-only">All doctors</h2>{tools}{doc_grid(list(DOC.values()))}'
              '<p class="dnone" hidden>No doctor matches this search. Try another word, or <a href="#book">request an appointment</a> and we will help you choose.</p>')
    body = page_head('Doctors at Al Shifa', f'{len(DOC)} doctors in general practice, internal medicine, paediatrics, obstetrics and gynaecology, ophthalmology, ENT, orthopaedics, dermatology and dentistry.',
                     chips=f'<span class="chip">{ic("users")}{len(DOC)} doctors</span>', vis=visual(icon='doc'))
    body = body.replace('<section class="ph', '<section class="ph hcov', 1).replace('</section>', '<figure class="dcov"><img src="/assets/doctors/team-cover.webp?v=2" alt="The doctors of Al Shifa Medical Complex in Yanbu" width="1600" height="900" fetchpriority="high"></figure></section>', 1)
    body += f'<section class="sec" style="padding-top:6px"><div class="wrap">{groups}</div></section>' + booking()
    page('/en/doctors/', 'Doctors at Al Shifa Medical Complex in Yanbu',
         'Meet the doctors at Al Shifa Medical Complex in Yanbu: each doctor\'s specialty, main services and working days, and book your appointment on WhatsApp.',
         body, crumbs=[('/en/', 'Home'), ('/en/doctors/', 'Doctors')])
    for d in DOC.values():
        e, dep = DE[d['slug']], D[d['dept']]
        facts = ''.join(f'<li>{ic(i)}<span>{t}</span></li>' for i, t in [
            ('check', f'<b>{E(e["years"])}</b> of experience' if e.get('years') else ''),
            ('cal', E(e['days'])), ('users', 'Speaks ' + E(e['langs']) if e.get('langs') else '')] if t)
        yrs = f'<ul class="dfacts">{facts}</ul>'
        avx = (f'<img class="av avx dph" src="/assets/doctors/{d["x"]["photo"]}.webp?v=p2" alt="{E(e["name"])}" width="660" height="876">' if d['x'].get('photo')
               else '')
        wa = wa_link(f'Hello, I would like to book an appointment with {e["name"]} – {e["title"]}.')
        head = f'''<section class="ph"><div class="wrap"><!--crumbs--><div class="dhero{"" if avx else " np"}">{avx}<div class="dhi"><span class="kick">{E(dep["name"])}</span>
<h1 style="margin:4px 0 2px">{E(e["name"])}</h1><p class="lead" style="color:var(--skyt);font-weight:600">{E(e["title"])}</p>{yrs}
<div class="btns" style="margin-top:18px"><a class="btn pri" href="#book">{ic("cal")}Book with {E(e["short"])}</a>
<a class="btn wa" href="{wa}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="doctor">{WA_ICON}WhatsApp</a>
<a class="btn gh" href="tel:{PHONE_TEL}" data-ch="phone" data-sec="doctor">{ic("phone")}Call</a></div>
<nav class="djump" aria-label="Profile sections"><a href="#about">About</a><a href="#help">Can help with</a>{'<a href="#quals">Qualifications</a>' if (e.get('quals') or e.get('exp') or e.get('courses')) else ''}<a href="#times">Times</a></nav></div></div></div></section>'''
        def lst(h, items, icon):
            return f'<h3>{h}</h3><ul class="qual">' + ''.join(f'<li>{ic(icon)}<span>{E(q)}</span></li>' for q in items) + '</ul>' if items else ''
        qs = lst('Qualifications', e.get('quals'), 'check') + lst('Experience', e.get('exp'), 'doc') + lst('Courses and certificates', e.get('courses'), 'file')
        qcard = f'<div class="card qcard" id="quals"><h2>Qualifications and experience</h2>{qs}</div>' if qs else ''
        note = f'<blockquote class="dnote"><b>In the doctor\'s words</b><p>{E(e["note"])}</p></blockquote>' if e.get('note') else ''
        tags = ''.join(f'<span>{E(t)}</span>' for t in e['hl'])
        prof = f'''<section class="sec" style="padding-top:10px"><div class="wrap"><div class="prof"><div class="pcol">
<div class="card" id="about"><h2>About</h2><p>{E(e["bio"])}</p>{note}</div>
<div class="card" id="help"><h2>Can help with</h2><div class="tags">{tags}</div>
<a class="btn gh" style="margin-top:12px" href="/en/{d["dept"]}/">All {E(dep["name"])} services {fwd()}</a></div>{qcard}</div>
<div class="pcol pside"><div class="card" id="times"><h2>Times and location</h2><ul class="sched"><li>{ic("cal")}<span><b>Days</b><span>{E(e["days"])}</span></span></li>
<li>{ic("clock")}<span><b>Hours</b><span class="n">{E(e["hours"])}</span></span></li>
<li>{ic("pin")}<span><b>Location</b><span>{en.NAME}, {E(en.ADDRESS)}</span></span></li></ul>
<p style="font-size:14px;margin-top:12px">Times may change; please contact us to confirm your appointment before you come.</p>
<a class="btn pri" style="margin-top:14px;width:100%" href="#book">{ic("cal")}Book with {E(e["short"])}</a></div></div></div></div></section>'''
        others = [x for x in DOC.values() if x['dept'] == d['dept'] and x['slug'] != d['slug']]
        more = f'<section class="sec"><div class="wrap"><div class="st"><div><h2>Other doctors in this department</h2></div></div>{doc_grid(others)}</div></section>' if others else ''
        import en_articles  # same "articles in the specialty" section as the Arabic profile
        mine = [a for a in en_articles.ARTICLES_EN if a['doc'] == d['slug']]
        if mine:
            more = f'<section class="sec"><div class="wrap">{sec_head("Medical articles", "Articles in this specialty", "", ("/en/articles/", "All articles"))}<div class="grid arts">{"".join(en_articles.art_card(a) for a in mine)}</div></div></section>' + more
        ld = [{'@type': 'Physician', 'name': e['name'], 'alternateName': d['name'], 'description': e['bio'], 'url': f'{SITE}/en/doctors/{d["slug"]}/',
               'telephone': PHONE_TEL, 'jobTitle': e['title'], 'worksFor': {'@id': ORG_ID}, 'address': clinic_ld()['address'], 'knowsAbout': e['hl']}]
        if d['x'].get('photo'):
            ld[0]['image'] = f'{SITE}/assets/doctors/{d["x"]["photo"]}.webp'
        desc = e['bio'] if len(e['bio']) <= 160 else e['bio'][:159].rsplit(' ', 1)[0].rstrip(',;') + '…'
        page(f'/en/doctors/{d["slug"]}/', f'{e["short"]} – {e["title"]}, Yanbu | Al Shifa', desc,
             head + prof + more + booking(pre_doc=d['slug']), ld=ld,
             crumbs=[('/en/', 'Home'), ('/en/doctors/', 'Doctors'), (f'/en/doctors/{d["slug"]}/', e['short'])])


def build_about():
    deps = ', '.join(D[s]['name'] for s in DEPT_ORDER)
    hrs = ''.join(f'<li><b>{E(a)}:</b> <span class="n">{E(b)}</span></li>' for a, b in en.HOURS)
    lnk = 'style="color:var(--skyt);font-weight:600"'
    body = page_head('About Al Shifa Medical Complex', 'A general medical complex on Omar Ibn Al-Khattab Street in Yanbu. We see patients 24 hours from Saturday to Thursday in general practice, emergency, the laboratory and radiology, and we have specialist clinics for adults and children.',
                     chips=live_chip(), vis=visual('lab'), kick='About us')
    body += f'''<section class="sec" style="padding-top:10px"><div class="wrap"><div class="prose">
<h2>What we offer</h2>
<p>Al Shifa brings together the departments a family needs in one place: {E(deps)}.</p>
<p>We offer pregnancy follow-up with ultrasound, laser hair removal, Botox and fillers, comprehensive lab tests and check-up packages, X-rays and ultrasound, and medical examinations for expatriate workers and licences.</p>
<h2>Opening hours</h2><ul>{hrs}<li>{E(en.HOURS_CLINICS)}.</li></ul>
<h2>Insurance and payment</h2>
<p>We accept medical insurance, and instalments are available through Tabby and Tamara. Package prices are published on the <a href="/packages/" hreflang="ar" {lnk}>packages and prices page (in Arabic)</a>.</p>
<h2>Accreditation</h2><div class="cbahi"><img src="/assets/brands/cbahi.webp" alt="Saudi Central Board for Accreditation of Healthcare Institutions (CBAHI)" width="208" height="70" loading="lazy"></div>
<h2>Location</h2><p>{E(en.ADDRESS)}. <a href="{MAPS}" target="_blank" rel="noopener" {lnk}>Open the map</a>.</p>
</div></div></section>
<section class="sec"><div class="wrap"><div class="st"><div><span class="kick">Departments</span><h2>Our departments</h2></div></div>{dept_grid()}</div></section>'''
    body += booking()
    page('/en/about/', 'About Al Shifa Medical Complex in Yanbu',
         'Al Shifa Medical Complex on Omar Ibn Al-Khattab Street, Yanbu: general practice, emergency, lab and radiology 24 hours Sat–Thu, and 13 departments and clinics.',
         body, crumbs=[('/en/', 'Home'), ('/en/about/', 'About us')], clinic=True)


def build_contact():
    hrs = ''.join(f'<li><span>{E(a)}</span><b class="n">{E(b)}</b></li>' for a, b in en.HOURS)
    body = page_head('Contact us', 'Book an appointment or ask about a service or price by phone or WhatsApp.', chips=live_chip(), btns=False, kick=en.NAME)
    body += f'''<section class="sec" style="padding-top:8px"><div class="wrap"><div class="ig">
<a class="card ic-card" href="tel:{PHONE_TEL}" data-ch="phone" data-sec="contact"><span class="ic">{ic("phone")}</span><h2>Phone</h2><p class="n" style="font-size:20px;color:var(--ink)"><bdi>{PHONE}</bdi></p><span class="more">Call now {fwd()}</span></a>
<a class="card ic-card" href="{wa_link()}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="contact"><span class="ic" style="color:var(--wa)">{WA_ICON}</span><h2>WhatsApp</h2><p class="n" style="font-size:20px;color:var(--ink)"><bdi>{WA_TXT}</bdi></p><span class="more">Start a chat {fwd()}</span></a>
<a class="card ic-card" href="mailto:{EMAIL}"><span class="ic">{ic("mail")}</span><h2>Email</h2><p style="color:var(--ink)">{EMAIL}</p><span class="more">Send a message {fwd()}</span></a>
</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="ig" style="grid-template-columns:1fr">
<div class="card ic-card"><span class="ic">{ic("clock")}</span><h2>Opening hours</h2><ul>{hrs}</ul><p>{E(en.HOURS_CLINICS)}.</p></div></div>
<div class="map" style="margin-top:12px">{build.map_ph("Al Shifa Medical Complex on the map", "Show map")}</div>
<div class="btns" style="margin-top:12px"><a class="btn wa" href="{MAPS}" target="_blank" rel="noopener">{ic("pin")}Open in Google Maps</a></div></div></section>'''
    body += booking()
    page('/en/contact/', 'Contact Us – Al Shifa Medical Complex in Yanbu',
         'Contact Al Shifa Medical Complex in Yanbu: phone 014 322 5499, WhatsApp 054 558 0231, email info@sheffamedical.com, Omar Ibn Al-Khattab Street, Yanbu.',
         body, crumbs=[('/en/', 'Home'), ('/en/contact/', 'Contact us')], clinic=True)



def build_portal():
    from content import ADDRESS as _A, MAPS as _M, WA_TXT as _W
    ext = ' target="_blank" rel="noopener"'
    items = [
        ('cal', 'Book an appointment', 'Choose a department and send a ready WhatsApp message; our customer service team will confirm your appointment.', 'Start booking', '#book', ''),
        ('info', 'Instant assistant', 'Quick answers about opening hours, departments, doctors and insurance, at any time.', 'Open the assistant', None, ''),
        ('shield', 'Check your insurance cover', f'We are contracted with {NINS} insurance companies. Send us your company and the service, and we confirm your cover before your visit.', 'Ask on WhatsApp',
         wa_link('Hello, I would like to check my insurance cover. Insurance company: '), ext + ' data-ch="whatsapp" data-sec="e_services"'),
        ('file', 'Packages & prices', 'Approved package prices with the code of each package, and instalments with Tabby and Tamara. (Arabic)', 'See packages', '/packages/', ' hreflang="ar"'),
        ('users', 'Find a doctor', 'Meet our doctors, their specialties and working days, and book with the doctor you prefer.', 'All doctors', '/en/doctors/', ''),
        ('mail', 'Complaints & suggestions', 'Your feedback goes straight to our customer service management as a WhatsApp message. (Arabic)', 'Send feedback', '/feedback/', ' hreflang="ar"'),
        ('pin', 'Location & directions', f'{E(en.ADDRESS)}. Open the location in Google Maps.', 'Open the map', _M, ext),
        ('phone', 'Call us', f'Customer service on <bdi class="n">{PHONE}</bdi>, WhatsApp <bdi class="n">{_W}</bdi>.', 'Call now', f'tel:{PHONE_TEL}', ' data-ch="phone" data-sec="e_services"'),
    ]
    body = page_head('E-services', "All of Al Shifa's digital services in one place: book your appointment, ask the assistant and check your cover before your visit.",
                     vis=visual(icon='cal'), kick='No waiting')
    body += f'<section class="sec" style="padding-top:8px"><div class="wrap"><h2 class="sr-only">E-services</h2>{build.portal_tiles(items).replace(ic("left"), fwd())}</div></section>'
    body += booking()
    page('/en/e-services/', 'E-services – Al Shifa Medical Complex in Yanbu',
         'Book your appointment at Al Shifa in Yanbu, check your insurance cover, browse packages and doctors, and ask the instant assistant, all from one page.',
         body, crumbs=[('/en/', 'Home'), ('/en/e-services/', 'E-services')])

def build_insurance():
    body = page_head('Medical insurance and instalments', 'We accept medical insurance, and you can split the cost of your services into instalments with Tabby and Tamara. Check your cover before your visit with a single message.',
                     vis=visual(icon='shield'), btns=False, kick='Payment and cover')
    body += f'''<section class="sec" style="padding-top:8px"><div class="wrap"><div class="ig">
<div class="card ic-card"><span class="ic">{ic("shield")}</span><h3>Medical insurance</h3><p>We accept medical insurance. Send us the name of your insurance company and the service you need, and our customer service team will confirm your cover before your visit.</p>
<a class="btn wa" style="margin-top:12px" href="{wa_link("Hello, I would like to check my insurance cover. Insurance company: ")}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="insurance">{WA_ICON}Ask about your cover</a></div>
<div class="card ic-card"><span class="ic">{ic("check")}</span><h3>Instalments with Tabby and Tamara</h3>
<div class="paylg"><img src="/assets/brands/tabby.svg" alt="Tabby" width="92" height="36" loading="lazy"><img src="/assets/brands/tamara.webp" alt="Tamara" width="111" height="36" loading="lazy"></div>
<p>Split the cost of your services into instalments with Tabby and Tamara. Ask us which services are available in instalments.</p>
<a class="btn wa" style="margin-top:12px" href="{wa_link("Hello, I would like to ask about paying in instalments with Tabby or Tamara.")}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="installments">{WA_ICON}Ask about instalments</a></div>
<div class="card ic-card"><span class="ic">{ic("file")}</span><h3>Clear prices</h3><p>Package prices are published with the approved price and the code of each package. They do not include 15% VAT. The price pages are in Arabic.</p>
<a class="btn wa" style="margin-top:12px" href="/packages/" hreflang="ar">Packages & prices (Arabic) {fwd()}</a></div>
</div></div></section>'''
    body += f'<section class="sec"><div class="wrap">{sec_head("Medical insurance", "Our contracted insurers", f"We are contracted with {NINS} insurance companies. Cover depends on your policy class and the service, so check it with us before your visit.")}{build.ins_logos("en")}</div></section>'
    faq, fld = faq_block([en.FAQ_INS, en.FAQ_TABBY, en.FAQ_VAT])
    body += faq + booking()
    page('/en/insurance/', 'Medical Insurance and Instalments – Al Shifa Medical Complex in Yanbu',
         'Al Shifa Medical Complex in Yanbu accepts medical insurance, and instalments are available through Tabby and Tamara. Check your cover on WhatsApp 054 558 0231.',
         body, ld=fld, crumbs=[('/en/', 'Home'), ('/en/insurance/', 'Insurance and instalments')])


def build_faq():
    general = [en.FAQ_BOOK, en.FAQ_OPEN, en.FAQ_INS, en.FAQ_TABBY, en.FAQ_VAT, en.FAQ_WHERE]
    allq = list(general)
    body = page_head('Frequently asked questions', 'Answers about booking, opening hours, insurance and instalments, and questions about each department.', btns=False, vis=visual(icon='info'), kick='Questions')
    sec = lambda t, items: (f'<section class="sec" style="padding-top:8px"><div class="wrap"><div class="st"><div><h2>{E(t)}</h2></div></div><div class="faq">'
                            + ''.join(f'<details class="card"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in items) + '</div></div></section>')
    body += sec('General questions', general)
    for s in DEPT_ORDER:
        f = [x for x in en.dept_faq(s) if x not in allq]
        if f:
            allq += f
            body += sec(D[s]['name'], f)
    ld = [{'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in allq]}]
    body += booking()
    page('/en/faq/', 'FAQ – Al Shifa Medical Complex in Yanbu',
         'Frequently asked questions about Al Shifa Medical Complex in Yanbu: booking, opening hours, insurance, instalments with Tabby and Tamara, and departments.',
         body, ld=ld, crumbs=[('/en/', 'Home'), ('/en/faq/', 'FAQ')])


def main():
    build_home()
    build_departments_hub()
    for s in DEPT_ORDER:
        build_dept(s)
    build_doctors()
    build_about()
    build_contact()
    build_insurance()
    build_portal()
    build_faq()
    import en_services, en_articles, en_packages, en_pages
    for m in (en_packages, en_services, en_articles, en_pages):
        # the modules import build_en by name, a second copy when this file runs as __main__: record their URLs here
        WRITTEN.extend(u for u in m.build() if u not in WRITTEN)
    missing = [u for u in en.EN_URLS if '/en' + u not in WRITTEN]
    assert not missing, f'EN_URLS without an English page: {missing}'
    print(f'{len(WRITTEN)} English pages (sitemap.xml not changed):')
    for u in WRITTEN:
        print('  ' + SITE + u)


if __name__ == '__main__':
    main()
