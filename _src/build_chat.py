"""Data for the guided chat assistant (assets/chat.js).

Writes assets/chat-ar.json and assets/chat-en.json from the same content the pages use,
so the assistant never says anything the site does not already say. No prices: the
assistant links to the packages page instead.
"""
import json
from pathlib import Path

from content import (DEPTS, DEPT_ORDER, PHONE, PHONE_TEL, WA, WA_TXT, ADDRESS, MAPS, HOURS, HOURS_CLINICS,
                     INSURERS)

ROOT = Path(__file__).resolve().parent.parent


def _ar(doc):
    depts = [{'k': s, 'name': DEPTS[s]['name'], 'url': f'/{s}/'} for s in DEPT_ORDER]
    docs = [{'name': d['name'], 'short': d['short'], 'title': d['title'], 'dept': d['dept'],
             'days': d['days'], 'hours': d['hours'], 'url': f'/doctors/{d["slug"]}/'} for d in doc.values()]
    return {
        'lang': 'ar', 'phone': PHONE, 'tel': PHONE_TEL, 'wa': WA, 'waTxt': WA_TXT, 'maps': MAPS,
        'address': ADDRESS, 'hours': [f'{a}: {b}' for a, b in HOURS] + [HOURS_CLINICS],
        'depts': depts, 'docs': docs, 'insurers': [ar for _, ar, _ in INSURERS],
        'links': {'packages': '/packages/', 'insurance': '/insurance/', 'doctors': '/doctors/',
                  'departments': '/departments/', 'contact': '/contact/', 'articles': '/articles/'},
    }


def _en(doc):
    import en
    depts = [{'k': s, 'name': en.DEPTS[s]['name'], 'url': f'/en/{s}/'} for s in DEPT_ORDER]
    docs = []
    for d in doc.values():
        e = en.DOCTORS_EN.get(d['slug'])
        if not e:
            continue
        docs.append({'name': e['name'], 'short': e['short'], 'title': e['title'], 'dept': d['dept'],
                     'days': e['days'], 'hours': e['hours'], 'url': f'/en/doctors/{d["slug"]}/'})
    return {
        'lang': 'en', 'phone': PHONE, 'tel': PHONE_TEL, 'wa': WA, 'waTxt': WA_TXT, 'maps': MAPS,
        'address': en.ADDRESS, 'hours': [f'{a}: {b}' for a, b in en.HOURS] + [en.HOURS_CLINICS],
        'depts': depts, 'docs': docs, 'insurers': [n for _, _, n in INSURERS],
        'links': {'packages': '/packages/', 'insurance': '/en/insurance/', 'doctors': '/en/doctors/',
                  'departments': '/en/departments/', 'contact': '/en/contact/', 'articles': '/articles/'},
    }


def build_chat(doc):
    for lang, fn in (('ar', _ar), ('en', _en)):
        try:
            data = fn(doc)
        except Exception as exc:  # English content missing: skip, Arabic still works
            print(f'chat-{lang}: skipped ({exc})')
            continue
        (ROOT / 'assets' / f'chat-{lang}.json').write_text(json.dumps(data, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
