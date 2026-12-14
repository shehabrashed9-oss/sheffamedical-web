# -*- coding: utf-8 -*-
"""English versions of /corporate/, /careers/, /feedback/ and /tools/ (same sections and order as the Arabic
pages built by build.build_corporate/careers/feedback/tools). Writes only under /en/ through build_en.page().
    import en_pages; en_pages.build()  -> list of URLs written
"""
from urllib.parse import quote


def _corporate(B):
    E, ic, fwd, wa_link, visual = B.E, B.ic, B.fwd, B.wa_link, B.visual
    EMAIL, WA_ICON = B.EMAIL, B.WA_ICON
    body = B.page_head('Corporate and organisation services',
                       'We serve companies and organisations in Yanbu with medical checks for expatriate workers, licence medicals and lab test packages for employees, 24 hours from Saturday to Thursday.',
                       chips=B.live_chip(), vis=visual(photo='corporate'), btns=False, kick='For companies')
    subj = quote('Contract request – Corporate services')
    body += f'''<section class="sec" style="padding-top:8px"><div class="wrap"><div class="ig">
<a class="card ic-card" href="/en/labor-checks/"><span class="ic">{ic("badge")}</span><h3>Medical checks for expatriate workers</h3><p>Residency and municipality medical checks in their different forms, with the required lab tests in the same place.</p><span class="more">Details {fwd()}</span></a>
<a class="card ic-card" href="/en/labor-checks/license/"><span class="ic">{ic("file")}</span><h3>Licence medicals</h3><p>Driving licence medicals, delivery driver checks and fishing licence checks.</p><span class="more">Details {fwd()}</span></a>
<a class="card ic-card" href="/en/lab/packages/"><span class="ic">{ic("lab")}</span><h3>Lab test packages for employees</h3><p>Ready lab test packages with clear prices, and a laboratory open 24 hours from Saturday to Thursday.</p><span class="more">Packages {fwd()}</span></a>
</div></div></section>
<section class="sec"><div class="wrap"><div class="card book" style="grid-template-columns:1fr">
<div class="side"><span class="kick">Contract request</span><h2>Want to arrange medical checks for your staff?</h2>
<p>Send us the name of your organisation, the number of employees and the type of check you need, and our team will contact you.</p>
<div class="btns" style="margin-top:16px"><a class="btn pri" href="mailto:{EMAIL}?subject={subj}">{ic("mail")}{EMAIL}</a>
<a class="btn wa" href="{wa_link("Hello, I would like to ask about a contract for medical checks for our company's employees.")}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="corporate">{WA_ICON}WhatsApp</a></div></div></div></div></section>'''
    faq, fld = B.faq_block([B.en.dept_faq('labor-checks')[0], B.en.FAQ_INS, B.en.FAQ_WHERE])
    body += faq
    B.page('/en/corporate/', 'Company Services – Worker & Licence Checks in Yanbu | Al Shifa',
           'Al Shifa Medical Complex services for companies in Yanbu: expatriate worker medicals, licence checks and staff lab test packages, 24 hours Sat–Thu.',
           body, ld=fld, crumbs=[('/en/', 'Home'), ('/en/corporate/', 'Corporate services')])


def _careers(B):
    from content import HR_EMAIL
    ic, visual = B.ic, B.visual
    body = B.page_head('Careers', 'We welcome qualified medical and administrative professionals to join the Al Shifa team in Yanbu.',
                       btns=False, vis=visual(photo='careers'), kick='Join us')
    body += f'''<section class="sec" style="padding-top:8px"><div class="wrap"><div class="card book" style="grid-template-columns:1fr">
<div class="side"><h2>Send your CV</h2><p>Send your CV to our human resources email and write the job title you are applying for in the subject line. We will contact you when a suitable opportunity is available.</p>
<div class="btns" style="margin-top:16px"><a class="btn pri" href="mailto:{HR_EMAIL}?subject={quote("Job application – ")}">{ic("mail")}{HR_EMAIL}</a></div></div></div></div></section>'''
    B.page('/en/careers/', 'Careers – Al Shifa Medical Complex in Yanbu',
           f'Careers at Al Shifa Medical Complex in Yanbu: send your CV to {HR_EMAIL}.',
           body, crumbs=[('/en/', 'Home'), ('/en/careers/', 'Careers')])


def _feedback(B):
    E, ic, visual = B.E, B.ic, B.visual
    PHONE, PHONE_TEL, EMAIL, WA_ICON = B.PHONE, B.PHONE_TEL, B.EMAIL, B.WA_ICON
    opts = ''.join(f'<option>{E(B.D[s]["name"])}</option>' for s in B.DEPT_ORDER)
    kinds = ''.join(f'<label><input type="radio" name="kind" value="{k}" data-l="Type"{" checked" if i == 0 else ""}><span>{k}</span></label>'
                    for i, k in enumerate(['Complaint', 'Suggestion', 'Thanks']))
    body = B.page_head('Complaints and suggestions', 'Your feedback helps us improve our services. Write your note and it reaches our customer service management directly as a WhatsApp message.',
                       btns=False, vis=visual(icon='info'), kick='Your opinion matters')
    body += f'''<section class="sec" style="padding-top:8px"><div class="wrap"><div class="card book">
<div class="side"><span class="kick">Send your feedback</span><h2>A complaint, a suggestion or a thank-you</h2>
<p>Choose the type of message and write your note, then tap send. A ready WhatsApp message opens, and our customer service team follows it up.</p>
<ul><li>{ic("phone")}<span>Or call: <a href="tel:{PHONE_TEL}" data-ch="phone" data-sec="feedback"><bdi class="n">{PHONE}</bdi></a></span></li>
<li>{ic("mail")}<span>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></span></li></ul></div>
<form class="wf" method="post" novalidate data-wa-intro="Hello, I have feedback for Al Shifa Medical Complex:">
<div class="fld"><span style="font-size:14px;font-weight:600">Type of message</span>
<div class="seg" role="radiogroup" aria-label="Type of message">{kinds}</div></div>
<div class="fld half"><label for="wf-name">Name <em>(optional)</em></label><input id="wf-name" name="name" data-l="Name" autocomplete="name"></div>
<div class="fld half"><label for="wf-dept">Department <em>(optional)</em></label><select id="wf-dept" name="dept" data-l="Department"><option value="">—</option>{opts}</select></div>
<div class="fld"><label for="wf-msg">Your note</label><textarea id="wf-msg" name="msg" rows="5" data-l="Note" required></textarea></div>
<p class="err" role="alert">Write your note to send it.</p>
<div class="go"><button class="btn pri" type="submit">{WA_ICON}Send on WhatsApp</button></div>
</form></div></div></section>'''
    B.page('/en/feedback/', 'Complaints & Suggestions – Al Shifa Medical Complex in Yanbu',
           'Send a complaint, a suggestion or a thank-you to Al Shifa Medical Complex in Yanbu. It goes straight to customer service on WhatsApp.',
           body, crumbs=[('/en/', 'Home'), ('/en/feedback/', 'Complaints and suggestions')])


TOOLS = [  # same ids, icons and order as build.TOOLS
    ('pregnancy', 'obgyn', 'Pregnancy', 'Pregnancy and due date calculator', 'Find your expected due date, how many weeks pregnant you are now, and the dates of key check-ups.'),
    ('ovulation', 'cal', 'Ovulation', 'Ovulation and fertile days calculator', 'Find your expected ovulation date, your most fertile days and when your next period is due.'),
    ('bmi', 'im', 'BMI', 'Body mass index and healthy weight calculator', 'Find your body mass index and the healthy weight range for your height.'),
    ('water', 'info', 'Water', 'Daily water intake calculator', 'How many litres of water your body needs a day, based on your weight, height, activity and the weather.'),
    ('calories', 'clock', 'Calories', 'Daily calorie calculator', 'How many calories your body needs a day to maintain, lose or gain weight.'),
    ('sleep', 'clock', 'Sleep', 'Sleep time calculator', 'Find the best time to go to sleep or wake up so you wake at the end of a full sleep cycle.'),
    ('diabetes', 'lab', 'Diabetes risk', 'Type 2 diabetes risk test', '8 short questions that estimate your chance of developing type 2 diabetes within 10 years.'),
]

SEX = [('m', 'Male'), ('f', 'Female')]
ACT = [('1.2', 'Sedentary (desk job)'), ('1.375', 'Lightly active (exercise 1–3 days a week)'), ('1.55', 'Moderately active (3–5 days)'),
       ('1.725', 'Very active (6–7 days)'), ('1.9', 'Extremely active (hard physical work)')]


def tool_forms(B):
    _f, _num, _seg, _sel = B.build._f, B.build._num, B.build._seg, B.build._sel
    cyc = _num('cycle', 'days', 21, 35, ph='28')
    date = '<span class="cf-in"><input type="date" name="lmp" required></span>'
    w = lambda mn: _f('Weight', _num('w', 'kg', mn, 300, '0.1', '70'))
    h = lambda mn: _f('Height', _num('h', 'cm', mn, 230, '1', '170'))
    return {
        'pregnancy': _f('First day of your last period', date) + _f('Usual cycle length', cyc, 'If you are not sure, leave it at 28 days'),
        'ovulation': _f('First day of your last period', date) + _f('Usual cycle length', cyc, 'From the first day of one period to the first day of the next'),
        'bmi': w(25) + h(120),
        'water': w(25) + h(120)
                 + _f('Exercise or physical effort a day', _sel('ex', [('0', 'None'), ('30', 'Half an hour'), ('60', 'One hour'), ('90', 'An hour and a half or more')]))
                 + _f('Weather', _seg('hot', [('1', 'Hot (like Yanbu in summer)'), ('0', 'Mild, or indoors with air conditioning')])),
        'calories': _f('Sex', _seg('sex', SEX)) + _f('Age', _num('age', 'years', 18, 90, ph='35'))
                    + w(35) + h(130) + _f('Activity level', _sel('act', ACT, 1)),
        'sleep': _f('I want to', _seg('mode', [('wake', 'Wake up at'), ('bed', 'Go to sleep now or at')]))
                 + _f('Time', '<span class="cf-in"><input type="time" name="t" value="06:00" required></span>'),
        'diabetes': _f('Sex', _seg('sex', SEX)) + _f('Age', _sel('age', [('0', 'Under 45'), ('2', '45–54'), ('3', '55–64'), ('4', '65 or over')]))
                    + w(30) + h(120)
                    + _f('Waist circumference at the level of the navel', _num('waist', 'cm', 50, 200, '1', '90'))
                    + _f('Are you physically active for at least 30 minutes a day?', _seg('pa', [('0', 'Yes'), ('2', 'No')]))
                    + _f('Do you eat vegetables or fruit every day?', _seg('veg', [('0', 'Yes'), ('1', 'No')]))
                    + _f('Has a doctor ever prescribed you medicine for blood pressure?', _seg('bp', [('0', 'No'), ('2', 'Yes')]))
                    + _f('Have you ever had high blood sugar (in a test or during pregnancy)?', _seg('glu', [('0', 'No'), ('5', 'Yes')]))
                    + _f('Do any of your relatives have diabetes?', _sel('fam', [('0', 'No'), ('3', 'Yes: grandparent, aunt, uncle or cousin'), ('5', 'Yes: parent, brother, sister or child')])),
    }


def _tools(B):
    E, ic, visual, V = B.E, B.ic, B.visual, B.V
    forms = tool_forms(B)
    tabs = ''.join(f'<a class="tl-t" href="#{k}" data-tool="{k}">{ic(i)}<span>{E(t)}</span></a>' for k, i, t, _, _ in TOOLS)
    panes = ''
    for k, i, t, h, lead in TOOLS:
        panes += (f'<section class="card tpane" id="{k}" aria-labelledby="h-{k}"><div class="tp-h"><span class="ic">{ic(i)}</span><div>'
                  f'<h2 id="h-{k}"><button class="tp-b" type="button" aria-expanded="true" aria-controls="b-{k}">{E(h)}</button></h2>'
                  f'<p>{E(lead)}</p></div><span class="tp-chev" aria-hidden="true"></span></div><div class="tp-body" id="b-{k}">'
                  f'<form class="cf" method="post" data-calc="{k}" novalidate><div class="cf-g">{forms[k]}</div>'
                  f'<p class="cf-err" role="alert"></p><button class="btn pri" type="submit">Calculate</button></form>'
                  f'<div class="cf-out" aria-live="polite" hidden></div></div></section>')
    body = B.page_head('Medical calculators', 'Simple calculators to help you look after your health: due date, ovulation, healthy weight, water, calories, sleep and diabetes risk.',
                       btns=False, vis=visual(icon='lab'), kick='Free tools')
    body += (f'<section class="sec" style="padding-top:8px"><div class="wrap"><nav class="tl-nav" aria-label="Calculators">{tabs}</nav>'
             f'<div class="tgrid">{panes}</div>'
             '<p class="tnote">The results of these calculators are estimates for awareness only and do not replace a consultation with a doctor. '
             'We do not store anything you type here: the calculation runs on your device. '
             'References: the World Health Organization (WHO), the UK National Health Service (NHS) and the Finnish FINDRISC diabetes risk test.</p></div></section>')
    body += B.booking()
    body += f'<script src="/assets/tools-en.js?v={V}" defer></script>'
    B.page('/en/tools/', 'Medical Calculators: Pregnancy, Ovulation, BMI | Al Shifa Yanbu',
           'Pregnancy due date, ovulation, BMI, daily water and calories, sleep times and type 2 diabetes risk calculators. Free from Al Shifa in Yanbu.',
           body, crumbs=[('/en/', 'Home'), ('/en/tools/', 'Medical calculators')])


def _privacy(B):
    """/en/privacy/: the approved English policy text (privacy.py), in the About page layout."""
    import privacy
    t = privacy.EN
    body = B.page_head(t['title'], t['lead'], vis=B.visual(icon='shield'), btns=False, kick='Al Shifa Medical Complex')
    body += f'''<section class="sec" style="padding-top:10px"><div class="wrap"><div class="prose">
{privacy.prose(t)}
<p><button type="button" class="btn wa" data-ck-open>Privacy settings</button></p>
</div></div></section>'''
    B.page('/en/privacy/', 'Privacy Policy | Al Shifa Medical Complex', 'Privacy policy of Al Shefaa Alkamel General Medical Clinics in Yanbu: the data we collect, why, how we protect it, and your rights under the Personal Data Protection Law.',
           body, crumbs=[('/en/', 'Home'), ('/en/privacy/', 'Privacy Policy')])


def build():
    import build_en as B
    start = len(B.WRITTEN)
    _corporate(B)
    _careers(B)
    _feedback(B)
    _tools(B)
    _privacy(B)
    return B.WRITTEN[start:]


if __name__ == '__main__':
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    print(build())
