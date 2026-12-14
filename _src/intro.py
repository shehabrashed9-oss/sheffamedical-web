"""Home-page intro: Shehab's 14.6 s film (9:16 for portrait screens, 16:9 for the rest) with the words, the official
logo and the start button written in HTML over it, timed to video.currentTime by assets/intro.js.

Shown on every load of the home page (Shehab, 14 Dec 2026), except right after the intro's own language button
(one-shot sessionStorage 'shifaIntroSkip'); a skip button from the first second. Reduced motion or Save-Data:
the last frame as a still, with the closing line, the logo and the start button, and no video at all.
The video sources sit in <template>s so the browser downloads only the one the script picks.
"""
from html import escape as E

V_INTRO = '1'  # bump when the films or the stills change

# (from, to, Arabic, English): seconds on the film's own clock
LINES = [
    (0.4, 3.1, 'من أكثر من 30 سنة..', 'For over 30 years..'),
    (3.5, 6.0, 'عالجنا الجد.. والأب..', 'We cared for the grandfather.. and the father..'),
    (6.05, 7.3, 'واليوم أحفادهم', 'And today, their grandchildren'),
    (8.9, 11.1, 'مجمع الشفاء.. مع ينبع وأهلها', 'Al-Shifa.. with Yanbu and its people'),
]
LOGO_AT, START_AT = 12.6, 13.2

T = {
    'ar': dict(label='مقدمة مجمع الشفاء', video='فيلم تعريفي: عائلة من ينبع على مدى ثلاثة أجيال مع مجمع الشفاء، ينتهي فوق المبنى وسط السحاب على شكل قلب',
               skip='تخطي', start='ابدأ', logo='مجمع الشفاء الكامل الطبي العام', other='English', other_href='/en/', other_lang='en'),
    'en': dict(label='Al Shifa introduction', video='Short film: a Yanbu family across three generations at Al Shifa, ending above the building in a heart-shaped opening in the clouds',
               skip='Skip', start='Start', logo='Al Shifa Alkamel General Medical Clinics', other='عربي', other_href='/', other_lang='ar'),
}


def words(text):
    return ''.join(f'<span class="w" style="--i:{i}">{E(w)}</span> ' for i, w in enumerate(text.split())).rstrip()


def head_script():
    """Runs before first paint: decide whether the intro shows, so a returning visitor never sees it flash."""
    return ("<script>(function(){var d=document.documentElement,s=0;try{s=sessionStorage.getItem('shifaIntroSkip');sessionStorage.removeItem('shifaIntroSkip')}catch(e){}"
            "if(!s){d.classList.add('iv-on');var m=window.matchMedia,c=navigator.connection;"
            "if((m&&m('(prefers-reduced-motion: reduce)').matches)||(c&&c.saveData))d.classList.add('iv-still')}})()</script>")


def css_link(V):
    return f'<link rel="stylesheet" href="/assets/intro.css?v={V}">'


def js_tag(V):
    return f'<script src="/assets/intro.js?v={V}" defer></script>'


def overlay(lang='ar'):
    t = T[lang]
    a = '/assets/intro/'
    v = f'?v={V_INTRO}'
    src = lambda k: (f'<template data-iv-src="{k}"><source src="{a}intro-{k}.webm{v}" type=\'video/webm; codecs="av01.0.08M.08"\'>'
                     f'<source src="{a}intro-{k}.mp4{v}" type="video/mp4"><img data-first src="{a}intro-{k}-first.webp{v}" alt="">'
                     f'<img data-last src="{a}intro-{k}-last.webp{v}" alt=""></template>')
    lines = ''.join(f'<p class="iv-l{" iv-fin" if i == len(LINES) - 1 else ""}" data-in="{a_}" data-out="{b_}">{words(ar if lang == "ar" else en)}</p>'
                    for i, (a_, b_, ar, en) in enumerate(LINES))
    d = 'rtl' if lang == 'ar' else 'ltr'
    return (f'<section class="iv" id="intro" lang="{lang}" dir="{d}" aria-label="{E(t["label"])}" data-intro data-logo="{LOGO_AT}" data-start="{START_AT}">'
            f'<video class="iv-v" muted playsinline preload="none" disablepictureinpicture aria-label="{E(t["video"])}"></video>'
            f'{src("p")}{src("l")}<div class="iv-shade" aria-hidden="true"></div>'
            f'<div class="iv-cap">{lines}</div>'
            f'<div class="iv-end"><img class="iv-logo" src="{a}logo.svg{v}" alt="{E(t["logo"])}" width="784" height="520" loading="lazy">'
            f'<button type="button" class="iv-go" data-iv-close>{E(t["start"])}</button></div>'
            f'<div class="iv-top"><a class="iv-lang" href="{t["other_href"]}" lang="{t["other_lang"]}" hreflang="{t["other_lang"]}">{t["other"]}</a>'
            f'<button type="button" class="iv-skip" data-iv-close>{E(t["skip"])}</button></div></section>')
