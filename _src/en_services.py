# -*- coding: utf-8 -*-
"""English service sub-pages (/en/<slug>/), the twins of build.build_service() for content.SERVICES.
Translated only from content.py (no new services, prices or claims). Same sections in the same order as the
Arabic page: hero, price list, services list, related packages, doctors, "All <dept> services" card, booking, FAQ.

    import build_en as B, en_services as S; S.build()

build_en is imported lazily (it imports this module for sub_links on the English department pages).
"""
import en
from content import SERVICES

# slug -> English text. faq items are (q, a) pairs or the tokens 'CLINIC' (the parent clinic's opening hours),
# 'VAT', 'TABBY', ('DEPT', dept_slug, index) for a department FAQ already translated in en.DEPTS.
SERVICES_EN = {
    'dental/cleaning': dict(
        label='Teeth cleaning and scaling',
        h1='Teeth cleaning and scaling in Yanbu',
        title='Teeth Cleaning and Scaling in Yanbu | Al Shifa Medical Complex',
        meta='Scaling, teeth polishing and gum treatment at the dental clinic of Al Shifa Medical Complex in Yanbu. Book on WhatsApp at 054 558 0231.',
        intro='Scaling and polishing remove the deposits that a toothbrush alone cannot. At the dental clinic of Al Shifa Medical Complex '
              'we offer scaling, teeth polishing, cleaning of gum pockets and gum treatment.',
        faq=[('How often should I have my teeth scaled?',
              'Your dentist decides this after the examination, based on the condition of your gums and the amount of deposits.'), 'VAT']),
    'dental/fillings': dict(
        label='Cosmetic fillings and root canal treatment',
        h1='Cosmetic fillings and root canal treatment in Yanbu',
        title='Cosmetic Fillings & Root Canal Treatment in Yanbu | Al Shifa',
        meta='Cosmetic fillings, root canal treatment, extractions and dental abscess drainage at Al Shifa Medical Complex in Yanbu, with dental X-rays in the clinic.',
        intro='At the dental clinic of Al Shifa Medical Complex we treat tooth decay with tooth-coloured cosmetic fillings, and offer single-canal and '
              'multi-canal root canal treatment, simple and surgical extractions and wisdom tooth extraction, with dental X-rays in the clinic.',
        faq=[('Are dental X-rays available at the clinic?',
              'Yes. Small dental X-rays and panoramic X-rays (OPG) are available inside the complex.'), 'TABBY']),
    'dental/kids': dict(
        label="Children's dentistry",
        h1="Children's dentistry in Yanbu",
        title="Children's Dentistry in Yanbu | Al Shifa Medical Complex",
        meta="Children's dental treatment at Al Shifa Medical Complex in Yanbu: check-ups, baby tooth extraction, pulp treatment and fillings, with Dr. Maryam Abdel-Ghaffar.",
        intro='The dental clinic at Al Shifa Medical Complex sees children for check-ups and follow-up, baby tooth extraction, '
              'pulpotomy and pulpectomy, and fillings.',
        faq=['CLINIC', 'VAT']),
    'laser': dict(
        label='Laser hair removal',
        h1='Laser hair removal in Yanbu',
        title='Laser Hair Removal in Yanbu – Full Body and Areas | Al Shifa',
        meta='Full-body and area laser hair removal at Al Shifa Medical Complex in Yanbu: face, underarms, bikini, arms and legs, beard shaping for men, and carbon laser.',
        intro='Laser hair removal sessions in the dermatology and cosmetics department at Al Shifa Medical Complex: the full body with or without '
              'the back and abdomen, areas such as the face, underarms, bikini, arms and legs, beard shaping for men, and carbon laser for the skin.',
        faq=[('How many laser sessions will I need?',
              'The number depends on the area and on your hair and skin type, and the doctor decides it at the first session.'), 'TABBY', 'VAT']),
    'laser/men': dict(
        label='Laser for men',
        h1='Laser for men in Yanbu',
        title='Laser for Men in Yanbu – Beard Shaping and Body | Al Shifa',
        meta='Laser hair removal for men at Al Shifa Medical Complex in Yanbu: beard shaping, the full body and individual areas.',
        intro='The dermatology and cosmetics department at Al Shifa Medical Complex offers laser hair removal for men: beard shaping, '
              'the full body, and areas such as the back, arms and legs.',
        faq=[('Is laser available for men?',
              'Yes. Laser beard shaping, full-body and area laser are available for men. Contact us to arrange the appointment.'), 'VAT']),
    'offers/laser': dict(
        label='Laser offers',
        h1='Laser offers in Yanbu',
        title='Laser Offers in Yanbu – Session Prices | Al Shifa Yanbu',
        meta='Laser hair removal prices and offers at Al Shifa Medical Complex in Yanbu: single sessions and packages of 3 and 5 sessions for the full body and areas.',
        intro="Laser hair removal session prices at Al Shifa Medical Complex: single sessions and session packages for the full body and areas. "
              "The prices are from the complex's approved price list.",
        faq=['TABBY', 'VAT']),
    'cosmetic/botox-filler': dict(
        label='Botox and fillers',
        h1='Botox and fillers in Yanbu',
        title='Botox and Fillers in Yanbu | Al Shifa Medical Complex',
        meta='Botox and fillers at Al Shifa Medical Complex in Yanbu: Botox for the face, forehead and sweating, lip fillers, and lip tinting.',
        intro='In the dermatology and cosmetics department at Al Shifa Medical Complex we offer Botox for the face, neck, forehead and around the eyes, '
              'Botox for sweating, lip and face fillers, and lip tinting and hydration.',
        faq=[('Do I need a consultation before Botox or fillers?',
              'Yes. The doctor assesses your case and explains the suitable options before the procedure.'), 'TABBY', 'VAT']),
    'cosmetic/skin': dict(
        label='Skin glow, peels and hair PRP',
        h1='Skin glow, peels and hair PRP in Yanbu',
        title='Skin Glow, Peels and Hair PRP in Yanbu | Al Shifa',
        meta='Skin glow sessions, chemical peels and hair PRP at Al Shifa Medical Complex in Yanbu, with eyebrow tinting and mesotherapy.',
        intro='Skincare sessions at Al Shifa Medical Complex: facial glow with Dermapen and hyaluronic acid, chemical peels for the face, neck and back, '
              'mesotherapy, hair PRP sessions, and eyebrow tinting.',
        faq=['TABBY', 'VAT']),
    'obgyn/pregnancy': dict(
        label='Pregnancy follow-up and ultrasound',
        h1='Pregnancy follow-up and ultrasound in Yanbu',
        title='Pregnancy Follow-up and Ultrasound in Yanbu | Al Shifa',
        meta='Pregnancy follow-up with ultrasound at Al Shifa Medical Complex in Yanbu: early, second and third trimester and 3D scans, and maternity packages.',
        intro="The obstetrics and gynaecology clinic at Al Shifa Medical Complex follows your pregnancy with ultrasound from the first weeks to the "
              "third trimester, with 3D fetal ultrasound and pregnancy tests in the complex's laboratory.",
        faq=['CLINIC', 'VAT']),
    'obgyn/fertility': dict(
        label='Delayed pregnancy and family planning',
        h1='Delayed pregnancy and family planning in Yanbu',
        title='Delayed Pregnancy and Family Planning in Yanbu | Al Shifa',
        meta='Follow-up of delayed pregnancy and hormones, and IUD and implant insertion and removal, at the gynaecology clinic of Al Shifa Medical Complex in Yanbu.',
        intro="The obstetrics and gynaecology clinic at Al Shifa Medical Complex offers hormone and delayed-pregnancy follow-up with fertility tests "
              "in the complex's laboratory, and family planning methods such as IUD and implant insertion and removal.",
        faq=['CLINIC']),
    'lab/packages': dict(
        label='Comprehensive lab test packages',
        h1='Comprehensive lab test packages in Yanbu',
        title='Comprehensive Lab Test Packages in Yanbu | Al Shifa',
        meta='Lab test packages at the laboratory of Al Shifa Medical Complex in Yanbu: full check-up, vitamins, thyroid, kidney health and more, at clear prices.',
        intro='Ready-made lab test packages at the laboratory of Al Shifa Medical Complex, combining the most requested tests at one price. '
              'The laboratory is open 24 hours from Saturday to Thursday.',
        faq=[('DEPT', 'lab', 1), 'VAT']),
    'internal-medicine/diabetes': dict(
        label='Diabetes and thyroid follow-up',
        h1='Diabetes and thyroid follow-up in Yanbu',
        title='Diabetes and Thyroid Follow-up in Yanbu | Al Shifa',
        meta='Diabetes, thyroid, blood pressure and cholesterol follow-up at the internal medicine clinic of Al Shifa Medical Complex in Yanbu, with HbA1c and thyroid tests.',
        intro="The internal medicine specialist at Al Shifa Medical Complex follows up patients with diabetes, thyroid conditions, high blood pressure "
              "and cholesterol, with HbA1c, thyroid and lipid tests in the complex's laboratory, which is open 24 hours from Saturday to Thursday.",
        faq=['CLINIC', 'VAT']),
    'ophthalmology/vision-test': dict(
        label='Eye test and refraction',
        h1='Eye test and refraction in Yanbu',
        title='Eye Test and Refraction in Yanbu | Al Shifa Medical Complex',
        meta='Computerised refraction, visual acuity, eye pressure and fundus examination at the eye clinic of Al Shifa Medical Complex in Yanbu.',
        intro='At the eye clinic of Al Shifa Medical Complex we measure your eyesight with computerised refraction and visual acuity, and examine '
              'eye pressure and the fundus with the slit lamp, with contact lenses also available.',
        faq=['CLINIC', 'VAT']),
    'labor-checks/license': dict(
        label='Driving and fishing licence medicals',
        h1='Driving and fishing licence medicals in Yanbu',
        title='Driving and Fishing Licence Medicals in Yanbu | Al Shifa',
        meta='Medical checks for driving licences, delivery drivers and fishing licences at Al Shifa Medical Complex in Yanbu, 24 hours from Saturday to Thursday.',
        intro='At Al Shifa Medical Complex we offer the driving licence medical check, delivery driver checks and fishing licence checks, '
              'with an eye test and the required lab tests in the same place.',
        faq=[('DEPT', 'labor-checks', 0)]),
}

# English names of the price lists (content.PKG), used only by the fallback below
PKG_EN = {'lab': 'Laboratory packages', 'obgyn': 'Obstetrics & gynaecology packages', 'eyes': 'Eye packages',
          'ent': 'Ear, nose & throat packages', 'dental': 'Dental packages', 'laser': 'Laser', 'filler': 'Fillers & Botox',
          'skin': 'Skin glow & skincare', 'hair': 'Hair PRP'}


def faq_items(slug):
    parent = SERVICES[slug]['parent']
    out = []
    for x in SERVICES_EN[slug]['faq']:
        if x == 'CLINIC':
            out.append(en.FAQ_CLINIC(en.CLINIC_NAME[parent]))
        elif x == 'VAT':
            out.append(en.FAQ_VAT)
        elif x == 'TABBY':
            out.append(en.FAQ_TABBY)
        elif isinstance(x, tuple) and x[0] == 'DEPT':
            out.append(en.DEPTS[x[1]]['faq'][x[2]])
        else:
            out.append(x)
    return out


def _card(href, icon, label, ar=False):
    import build_en as B
    hl = ' hreflang="ar"' if ar else ''
    return (f'<a class="card dc" style="min-height:0;flex-direction:row;align-items:center" href="{href}"{hl}>'
            f'<span class="ic">{B.ic(icon)}</span><b>{B.E(label)}</b></a>')


def _price_block(sec, flt=None, mode=None):
    """en_packages.price_block when it exists; otherwise one price section with a link to the English price list."""
    try:
        from en_packages import price_block
    except ImportError:
        price_block = None
    if price_block:
        return price_block(sec, flt, mode)
    import re
    import build
    items = build.PKGITEMS[sec]
    if flt:
        items = [x for x in items if re.search(flt, x['name']) or (x['group'] and re.search(flt, x['group']))]
    if not items:
        return ''
    import build_en as B
    return (f'<section class="sec"><div class="wrap"><div class="st"><div><span class="kick">Prices</span><h2>{B.E(PKG_EN[sec])}</h2></div></div>'
            f'{_card(f"/en/packages/{sec}/", "file", f"See the {PKG_EN[sec]} price list")}</div></section>')


def _pkg_grid(keys):
    try:
        from en_packages import pkg_grid
    except ImportError:
        pkg_grid = None
    if pkg_grid:
        return pkg_grid(keys)
    return '<div class="dg">' + ''.join(_card(f'/en/packages/{k}/', 'file', PKG_EN[k]) for k in keys) + '</div>'


def build_one(slug):
    import build_en as B
    v, e = SERVICES[slug], SERVICES_EN[slug]
    ps = v['parent']
    p, a = B.D[ps], B.AR_DEPTS[ps]
    docs = [x for x in B.DOC.values() if x['dept'] == ps]
    chips = B.hours_chip(a['h24'])
    if docs:
        chips += f'<span class="chip">{B.ic("doc")}{B.E(", ".join(B.DE[x["slug"]]["short"] for x in docs))}</span>'
    wa = B.wa_link(f'Hello, I would like to book an appointment in {p["name"]} at Al Shifa Medical Complex.')
    body = B.page_head(e['h1'], e['intro'], chips=chips, vis=B.visual(v['photo'], v['icon']), kick=p['name'], wa=wa)
    if v['pkg_list']:
        sec, flt = v['pkg_list'][:2]
        mode = v['pkg_list'][2] if len(v['pkg_list']) > 2 else None
        body += _price_block(sec, flt, mode)
    if v['src']:
        body += B.services_block(v['src'], title='Available services')
    others = [k for k in v['pkgs'] if not v['pkg_list'] or k != v['pkg_list'][0]]
    if others:
        body += f'<section class="sec"><div class="wrap"><div class="st"><div><span class="kick">Packages</span><h2>Related packages</h2></div></div>{_pkg_grid(others)}</div></section>'
    if docs:
        body += f'<section class="sec"><div class="wrap"><div class="st"><div><span class="kick">Doctors</span><h2>Your doctor</h2></div></div>{B.doc_grid(docs)}</div></section>'
    body += f'<section class="sec" style="padding-top:0"><div class="wrap">{_card(f"/en/{ps}/", a["icon"], "All " + p["name"] + " services")}</div></section>'
    faq, fld = B.faq_block(faq_items(slug) + [en.FAQ_BOOK, en.FAQ_WHERE])
    body += B.booking(pre=ps) + faq
    url = f'/en/{slug}/'
    B.page(url, e['title'], e['meta'], body, ld=fld,
           crumbs=[('/en/', 'Home'), (f'/en/{ps}/', p['name']), (url, e['label'])])
    return url


def build():
    """Writes /en/<slug>/ for every service page. Returns the URLs written."""
    return [build_one(s) for s in SERVICES]


def sub_links(parent):
    """English department pages: cards linking to the department's service pages ('' when it has none)."""
    subs = [s for s, v in SERVICES.items() if v['parent'] == parent]
    if not subs:
        return ''
    import build_en as B
    cards = ''.join(f'<a class="card dc" href="/en/{s}/"><span class="ic">{B.ic(SERVICES[s]["icon"])}</span>'
                    f'<b>{B.E(SERVICES_EN[s]["label"])}</b><small>Details {B.fwd()}</small></a>' for s in subs)
    return (f'<section class="sec"><div class="wrap"><div class="st"><div><span class="kick">Department services</span>'
            f'<h2>Explore the services in detail</h2></div></div><div class="dg">{cards}</div></div></section>')
