"""Data for the chat assistant (assets/chat.js).

Writes assets/chat-ar.json and assets/chat-en.json from the same content the pages use,
so the assistant never says anything the site does not already say. The Arabic file also
carries the approved package prices (read from _src/data/packages_src through build.py),
the clinic services of every department, the service pages and the FAQ answers, so the
assistant can answer price and availability questions directly.
"""
import html
import json
import re
from pathlib import Path

from content import (DEPTS, DEPT_ORDER, PHONE, PHONE_TEL, WA, WA_TXT, ADDRESS, MAPS, HOURS, HOURS_CLINICS,
                     INSURERS, PKG, SERVICES, FAQ_INS, FAQ_WHERE, FAQ_VAT)

ROOT = Path(__file__).resolve().parent.parent
PKSRC = ROOT / '_src' / 'data' / 'packages_src'


def _txt(s):
    return html.unescape(re.sub(r'<[^>]+>', ' ', s)).replace('\xa0', ' ').strip()


def _pkg_tests(sec):
    """Names of what each package includes (Arabic and English), keyed by package name."""
    h = (PKSRC / f'{sec}.html').read_text(encoding='utf-8')
    out = {}
    for m in re.finditer(r'<article class="pk">(.*?)</article>', h, re.S):
        a = m.group(1)
        name = _txt(re.search(r'<h2>(.*?)</h2>', a, re.S).group(1))
        det = re.search(r'<details>.*?<ul>(.*?)</ul>', a, re.S)
        if det:
            out[name] = [re.sub(r'\s+', ' ', _txt(li)) for li in re.findall(r'<li>(.*?)</li>', det.group(1), re.S)]
    return out


def _packages(pkgitems):
    rows = []
    for sec, items in pkgitems.items():
        tests = _pkg_tests(sec)
        if not items:  # price list without a group heading (hair plasma)
            h = (PKSRC / f'{sec}.html').read_text(encoding='utf-8')
            items = [{'name': _txt(m.group(1)), 'price': m.group(2), 'code': '', 'inc': '', 'group': None}
                     for m in re.finditer(r'<li><div class="rn">(.*?)(?:<em.*?</em>)?</div><div class="rp">(?:<s>.*?</s>)?<b>([\d,]+)</b>', h, re.S)]
        for it in items:
            rows.append({'n': it['name'], 'p': it['price'], 'c': it['code'], 'i': it['inc'], 'g': it['group'] or '',
                         's': PKG[sec][0], 'u': f'/packages/{sec}/', 't': tests.get(it['name'], [])[:40]})
    return rows


def _services(svc):
    out = []
    for s in DEPT_ORDER:
        d = DEPTS[s]
        seen = []
        for dep in d.get('svc', []):
            for g, items in svc.get(dep, {}).items():
                if d['groups'] is not None and g not in d['groups']:
                    continue
                seen += [n for n, _ in items if n not in seen]
        if seen:
            out.append({'k': s, 'l': seen})
    return out


def _ar(doc, pkgitems=None, svc=None):
    depts = [{'k': s, 'name': DEPTS[s]['name'], 'url': f'/{s}/'} for s in DEPT_ORDER]
    docs = [{'name': d['name'], 'short': d['short'], 'title': d['title'], 'dept': d['dept'],
             'days': d['days'], 'hours': d['hours'], 'url': f'/doctors/{d["slug"]}/'} for d in doc.values()]
    faq = []
    for s in DEPT_ORDER:
        for q, a in DEPTS[s].get('faq', []):
            faq.append({'q': q, 'a': a, 'k': s})
    for slug, v in SERVICES.items():
        for q, a in v.get('faq', []):
            faq.append({'q': q, 'a': a, 'k': v['parent'], 'u': f'/{slug}/'})
    for q, a in (FAQ_INS, FAQ_WHERE, FAQ_VAT):
        faq.append({'q': q, 'a': a})
    seenq, faq_u = set(), []
    for f in faq:
        if f['q'] + f['a'] not in seenq:
            seenq.add(f['q'] + f['a'])
            faq_u.append(f)
    pages = [{'t': v['h1'].replace(' في ينبع', ''), 'u': f'/{slug}/', 'k': v['parent']} for slug, v in SERVICES.items()]
    data = {
        'lang': 'ar', 'phone': PHONE, 'tel': PHONE_TEL, 'wa': WA, 'waTxt': WA_TXT, 'maps': MAPS,
        'address': ADDRESS, 'hours': [f'{a}: {b}' for a, b in HOURS] + [HOURS_CLINICS],
        'depts': depts, 'docs': docs, 'insurers': [ar for _, ar, _ in INSURERS],
        'links': {'packages': '/packages/', 'insurance': '/insurance/', 'doctors': '/doctors/',
                  'departments': '/departments/', 'contact': '/contact/', 'articles': '/articles/'},
        'faq': faq_u, 'pages': pages,
    }
    if pkgitems:
        data['pk'] = _packages(pkgitems)
    if svc:
        data['svc'] = _services(svc)
    return data


def _en(doc, *_):
    import en
    depts = [{'k': s, 'name': en.DEPTS[s]['name'], 'url': f'/en/{s}/'} for s in DEPT_ORDER]
    docs = []
    for d in doc.values():
        e = en.DOCTORS_EN.get(d['slug'])
        if not e:
            continue
        docs.append({'name': e['name'], 'short': e['short'], 'title': e['title'], 'dept': d['dept'],
                     'days': e['days'], 'hours': e['hours'], 'url': f'/en/doctors/{d["slug"]}/'})
    # the same English FAQ answers the /en/ pages already show, so typed questions find an answer
    faq = [{'q': q, 'a': a, 'k': s} for s in DEPT_ORDER for q, a in en.dept_faq(s)]
    faq += [{'q': q, 'a': a} for q, a in (en.FAQ_BOOK, en.FAQ_INS, en.FAQ_TABBY, en.FAQ_WHERE, en.FAQ_VAT)]
    seenq, faq_u = set(), []
    for f in faq:
        if f['q'] + f['a'] not in seenq:
            seenq.add(f['q'] + f['a'])
            faq_u.append(f)
    return {
        'lang': 'en', 'phone': PHONE, 'tel': PHONE_TEL, 'wa': WA, 'waTxt': WA_TXT, 'maps': MAPS,
        'address': en.ADDRESS, 'hours': [f'{a}: {b}' for a, b in en.HOURS] + [en.HOURS_CLINICS],
        'depts': depts, 'docs': docs, 'insurers': [n for _, _, n in INSURERS],
        'links': {'packages': '/packages/', 'insurance': '/en/insurance/', 'doctors': '/en/doctors/',
                  'departments': '/en/departments/', 'contact': '/en/contact/', 'articles': '/articles/'},
        'faq': faq_u,
    }


def build_chat(doc, pkgitems=None, svc=None):
    for lang, fn in (('ar', _ar), ('en', _en)):
        try:
            data = fn(doc, pkgitems, svc)
        except Exception as exc:  # English content missing: skip, Arabic still works
            print(f'chat-{lang}: skipped ({exc})')
            continue
        (ROOT / 'assets' / f'chat-{lang}.json').write_text(json.dumps(data, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
