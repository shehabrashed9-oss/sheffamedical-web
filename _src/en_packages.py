# -*- coding: utf-8 -*-
"""English package and offer pages: /en/packages/, /en/packages/<sec>/ and /en/offers/.

Prices, codes, badges and contents are read at build time from the approved Arabic sources in
_src/data/packages_src/ (the same files build.build_packages() wraps), so the English pages can never
drift from the Arabic prices. Only the words are translated, through the explicit dictionary T below.
Any Arabic string in a source that T does not know raises KeyError, so a price-list edit cannot
silently show Arabic (or a guessed translation) on an English page: add the new string to T.

Public API (used by build_en.py):
    build()                                  -> writes the pages, returns the English URLs written
    price_block(sec, flt=None, mode=None, title=None)   English twin of build.price_block
    pkg_cards(keys) / pkg_grid(keys)         English twins of build.pkg_card / build.pkg_grid
"""
import html, re, sys
from pathlib import Path
from urllib.parse import quote

SRC = Path(__file__).resolve().parent
sys.path.insert(0, str(SRC))

AR = re.compile('[؀-ۿ]')

# ---------------------------------------------------------------- dictionary (Arabic source text -> English)
T = {
    # labels and badges
    'احجز على واتساب': 'Book on WhatsApp',
    'احجز': 'Book',
    'لفترة محدودة': 'Limited time',
    'أفضل سعر': 'Best price',
    'وفّر': 'Save',
    'ريال': 'SAR',
    # section names (tabs nav, content.PKG titles, page headings)
    'المختبر': 'Laboratory',
    'النساء والولادة': 'Obstetrics & gynaecology',
    'العيون': 'Eyes',
    'الأنف والأذن والحنجرة': 'Ear, nose & throat',
    'الأسنان': 'Dental',
    'الليزر': 'Laser',
    'الفيلر والبوتوكس': 'Fillers & Botox',
    'النضارة والبشرة': 'Skin glow & care',
    'بلازما الشعر': 'Hair PRP',
    'باقات المختبر': 'Laboratory packages',
    'باقات النساء والولادة': 'Obstetrics & gynaecology packages',
    'باقات العيون': 'Eye packages',
    'باقات الأنف والأذن والحنجرة': 'Ear, nose & throat packages',
    'باقات الأسنان': 'Dental packages',
    'باقات التحاليل': 'Lab test packages',
    'ليزر إزالة الشعر': 'Laser hair removal',
    'النضارة والعناية بالبشرة': 'Skin glow and skin care',
    # lab
    'الفحص الشامل للكبار': 'Comprehensive check-up for adults',
    'الفحص الشامل للأطفال': 'Comprehensive check-up for children',
    'سكر الدم العشوائي': 'Random blood sugar',
    'السكر التراكمي': 'Glycated haemoglobin (HbA1c)',
    'حمض اليوريك': 'Uric acid',
    'الكوليسترول الكلي': 'Total cholesterol',
    'الكوليسترول النافع': 'HDL (good) cholesterol',
    'الكوليسترول الضار': 'LDL (bad) cholesterol',
    'الدهون الثلاثية': 'Triglycerides',
    'الكرياتينين (وظائف الكلى)': 'Creatinine (kidney function)',
    'اليوريا (وظائف الكلى)': 'Urea (kidney function)',
    'إنزيم الكبد ALT': 'Liver enzyme ALT',
    'إنزيم الكبد AST': 'Liver enzyme AST',
    'هرمون الغدة الدرقية المحفّز': 'Thyroid-stimulating hormone (TSH)',
    'هرمون الغدة الدرقية الحر': 'Free thyroid hormone (Free T4)',
    'صورة دم كاملة': 'Complete blood count (CBC)',
    'فيتامين د': 'Vitamin D',
    'فيتامين ب12': 'Vitamin B12',
    'مخزون الحديد': 'Iron stores (ferritin)',
    'الحديد في الدم': 'Serum iron',
    'تحليل البول': 'Urine analysis',
    'تحليل البراز': 'Stool analysis',
    'الباطنية وفحص جرثومة المعدة': 'Internal medicine and H. pylori check',
    'جرثومة المعدة (أجسام مضادة)': 'H. pylori (antibodies)',
    'جرثومة المعدة (في البراز)': 'H. pylori (stool antigen)',
    'الكالسيوم': 'Calcium',
    'الغدة الدرقية': 'Thyroid',
    'فحص الأنيميا': 'Anaemia check',
    'صحة العظام': 'Bone health',
    'سرعة الترسيب': 'Erythrocyte sedimentation rate (ESR)',
    'عامل الروماتويد': 'Rheumatoid factor',
    'بروتين الالتهاب CRP': 'C-reactive protein (CRP)',
    'الفيتامينات (1)': 'Vitamins (1)',
    'الفيتامينات (2)': 'Vitamins (2)',
    'الدهون': 'Lipid profile',
    'فحص حب الشباب': 'Acne check',
    'ألم البطن المتكرر عند الأطفال والكبار': 'Recurrent abdominal pain in children and adults',
    'اختبار فيدال': 'Widal test',
    'التهاب الحلق المتكرر عند الأطفال': 'Recurrent sore throat in children',
    'الأجسام المضادة للبكتيريا السبحية': 'Streptococcal antibodies (ASOT)',
    'صحة الكلى': 'Kidney health',
    'أشعة تلفزيونية (سونار) على البطن': 'Abdominal ultrasound',
    # obstetrics and gynaecology
    'متابعة الحمل': 'Pregnancy follow-up',
    'أشعة تلفزيونية (سونار)': 'Ultrasound',
    'فصيلة الدم': 'Blood group',
    'تحاليل متابعة الحمل': 'Pregnancy follow-up tests',
    'التوكسوبلازما': 'Toxoplasma',
    'الحصبة الألمانية': 'Rubella',
    'تحليل VDRL': 'VDRL test',
    'التهاب الكبد الوبائي B': 'Hepatitis B (HBsAg)',
    'الهرمونات': 'Hormones',
    'هرمون الحليب (البرولاكتين)': 'Prolactin',
    'الخصوبة (1)': 'Fertility (1)',
    'الخصوبة (2)': 'Fertility (2)',
    'الهرمون المنشّط للبويضات': 'Follicle-stimulating hormone (FSH)',
    'الهرمون المحفّز للتبويض': 'Luteinising hormone (LH)',
    'مخزون المبيض': 'Ovarian reserve (AMH)',
    'تأخر الحمل': 'Delayed pregnancy',
    'منع الحمل': 'Contraception',
    'تركيب اللولب': 'IUD insertion',
    # eyes
    'فحص النظر للأطفال': "Children's eye test",
    'فحص النظر مع التوسيع': 'Dilated eye exam',
    'فحص قاع العين': 'Fundus examination',
    'قياس النظر (بقطرة التوسيع أو بدونها)': 'Refraction (with or without dilating drops)',
    'فحص العين لمرضى السكري': 'Eye check for people with diabetes',
    'قياس ضغط العين لمرضى ضغط الدم': 'Eye pressure measurement for people with high blood pressure',
    'قياس ضغط العين': 'Eye pressure (IOP) measurement',
    'الصداع': 'Headache',
    'نزيف تحت الملتحمة': 'Subconjunctival haemorrhage',
    'زمن النزف': 'Bleeding time',
    'زمن التجلط': 'Clotting time',
    'الكيس الدهني والتهاب الجفون': 'Chalazion and eyelid inflammation',
    # ENT
    'منظار الحنجرة والجيوب الأنفية': 'Laryngoscopy and sinus endoscopy',
    'منظار الحنجرة': 'Laryngoscopy',
    'منظار الأنف والجيوب الأنفية': 'Nasal and sinus endoscopy',
    'فحص السمع وضغط الأذن الوسطى': 'Hearing test and middle ear pressure',
    'تخطيط السمع': 'Audiometry (hearing test)',
    'قياس ضغط الأذن الوسطى': 'Middle ear pressure test (tympanometry)',
    'فحص السمع وتنظيف الأذنين': 'Hearing test and ear cleaning',
    'غسيل الأذنين': 'Ear wash (both ears)',
    'نزيف الأنف': 'Nosebleed',
    'كي نزيف الأنف': 'Nosebleed cauterisation',
    'سيولة الدم': 'Blood clotting test (PT/INR)',
    # dental
    'تنظيف وتلميع الأسنان': 'Teeth cleaning and polishing',
    'تنظيف الجير': 'Scaling & cleaning',
    'تلميع الأسنان': 'Polishing',
    '2 حشوة تجميلية + الثالثة مجانًا': '2 cosmetic fillings + the third free',
    '3 × حشوة تجميلية (Composite)': '3 × cosmetic filling (composite)',
    '3 حشوات تجميلية + تنظيف جير مجاني': '3 cosmetic fillings + free scaling',
    '3 × حشوة تجميلية': '3 × cosmetic filling',
    'تنظيف وإزالة الجير': 'Scaling and cleaning',
    '2 حشو عصب (قناتين لكل ضرس) + بوست فايبر وأشعة مجانًا': '2 root canal treatments (two canals per tooth) + free fibre post and X-ray',
    '2 × حشو عصب متعدد القنوات': '2 × multi-canal root canal treatment',
    '2 × بوست فايبر': '2 × fibre post',
    'أشعة سن': 'Dental X-ray',
    'حشو عصب + تنظيف جير + أشعة': 'Root canal treatment + scaling + X-ray',
    'حشو عصب مع حشوة تجميلية': 'Root canal treatment with a cosmetic filling',
    'علاج عصب الأسنان اللبنية (كلي – الجزء العلوي)': 'Nerve treatment for baby teeth (full – upper part)',
    'بتر لب (Pulpotomy)': 'Pulpotomy',
    'علاج عصب جزئي': 'Partial nerve treatment',
    'حشو عصب (قناتين) + بوست فايبر مجاني': 'Root canal treatment (two canals) + free fibre post',
    'حشو عصب متعدد القنوات': 'Multi-canal root canal treatment',
    'بوست فايبر': 'Fibre post',
    'حشو تجميلي + إزالة الجير + أشعة': 'Cosmetic filling + scaling + X-ray',
    'حشوة تجميلية': 'Cosmetic filling',
    'علاج عصب جزئي أو كلي لسنّين لبنيين + أشعة': 'Partial or full nerve treatment for two baby teeth + X-ray',
    '2 × علاج عصب جزئي': '2 × partial nerve treatment',
    'علاج عصب جزئي (التاج العلوي) لسنّين + أشعة': 'Partial nerve treatment (upper crown) for two teeth + X-ray',
    '2 × بتر لب (Pulpotomy)': '2 × pulpotomy',
    # laser
    'جلسة واحدة': 'One session',
    'منطقة الإبط': 'Armpit area',
    'منطقة البكيني': 'Bikini area',
    'منطقة الوجه': 'Face area',
    'جسم كامل بدون ظهر وبطن': 'Full body without back and abdomen',
    'جسم كامل مع ظهر وبطن': 'Full body with back and abdomen',
    '3 جلسات مع رتوش': '3 sessions with touch-ups',
    'منطقة الأندر آرم': 'Underarm area',
    '6 جلسات مع 6 رتوش': '6 sessions with 6 touch-ups',
    'ليزر الرجال': 'Laser for men',
    'جلسة تحديد اللحية': 'Beard shaping session',
    'جلسة منطقة الأندر آرم مع رتوش': 'Underarm session with a touch-up',
    '3 جلسات منطقة الأندر آرم مع رتوش': '3 underarm sessions with touch-ups',
    # fillers and Botox
    'البوتوكس': 'Botox',
    'بوتوكس الجبهة وحول العين + تشقير الحواجب مجانًا': 'Botox for the forehead and around the eyes + free eyebrow lightening',
    'بوتوكس كامل الوجه مع الرقبة + تشقير الحواجب مجانًا': 'Full-face Botox with the neck + free eyebrow lightening',
    'بوتوكس لعلاج تعرّق اليدين أو منطقة الأندر آرم': 'Botox for sweaty hands or underarms',
    'بوتوكس نفرتيتي': 'Nefertiti Botox',
    'بوتوكس الابتسامة اللثوية': 'Gummy smile Botox',
    'الفيلر': 'Fillers',
    '1 مل فيلر ستارفيل': '1 ml Starfill filler',
    '1 مل فيلر ستايلج': '1 ml Stylage filler',
    '1 مل فيلر توسيال': '1 ml Teosyal filler',
    '1 مل فيلر رادييس': '1 ml Radiesse filler',
    '3 مل فيلر': '3 ml filler',
    '1 مل فيلر + جلسة تفتيح تحت العين (انوفيال - RRS)': '1 ml filler + an under-eye brightening session (Inovial - RRS)',
    '1 مل فيلر تحت العين + 3 جلسات تفتيح تحت العين (انوفيال - RRS)': '1 ml under-eye filler + 3 under-eye brightening sessions (Inovial - RRS)',
    '1 مل فيلر ستارفيل + 1 مل بوتوكس + جلسة تشقير الحواجب': '1 ml Starfill filler + 1 ml Botox + an eyebrow lightening session',
    '3 مل فيلر + جلسة ديرمابن بالهيالورونيك أسيد': '3 ml filler + a Dermapen session with hyaluronic acid',
    # skin glow and care
    'النضارة — جلسة واحدة': 'Skin glow — one session',
    'النضارة — 3 جلسات': 'Skin glow — 3 sessions',
    'نضارة للوجه بالديرمابن والهيالورونيك أسيد': 'Facial glow with Dermapen and hyaluronic acid',
    'جلسة نضارة وعلاج حب الشباب والمسام الواسعة (إيلسس أو سكارلت)': 'Glow session with acne and enlarged-pore treatment (Elsis or Scarlet)',
    'جلسة تنظيف البشرة بالطحالب + نضارة الوجه (الديرمابن والهيالورونيك)': 'Algae skin-cleansing session + facial glow (Dermapen and hyaluronic acid)',
    'نضارة للوجه — إبرة المشاهير أو نوفيا': 'Facial glow — celebrity injection or Novia',
    'جلسة نضارة وتفتيح وشد للوجه بانوفيال أو نوفيا أو RRS': 'Facial glow, brightening and tightening session with Inovial, Novia or RRS',
    '3 جلسات نضارة للوجه بالديرمابن والهيالورونيك أسيد': '3 facial glow sessions with Dermapen and hyaluronic acid',
    '3 جلسات نضارة وتفتيح تحت العين أو مفاصل اليد — انوفيال': '3 glow and brightening sessions for under the eyes or the knuckles — Inovial',
    '3 جلسات نضارة وعلاج حب الشباب والمسام الواسعة (إيلسس أو سكارلت)': '3 glow sessions with acne and enlarged-pore treatment (Elsis or Scarlet)',
    '3 جلسات نضارة وتفتيح للوجه — انوفيال': '3 facial glow and brightening sessions — Inovial',
    'الشفايف': 'Lips',
    'جلسة توريد وترطيب الشفايف (هيالورونيك أسيد)': 'Lip tinting and hydration session (hyaluronic acid)',
    'جلسة توريد وتفتيح وترطيب الشفايف (انوفيال)': 'Lip tinting, brightening and hydration session (Inovial)',
    'تشقير الحواجب': 'Eyebrow lightening',
    'جلسة تشقير الحواجب': 'Eyebrow lightening session',
    'تشقير الحواجب من الوجه': 'Eyebrow lightening (face)',
    'جلسة ليزر كربوني مع تشقير حواجب': 'Carbon laser session with eyebrow lightening',
    'التقشير الكيميائي': 'Chemical peel',
    'جلسة تقشير (الرقبة والوجه) أو الأندر آرم مع المراجعة': 'Peel session (neck and face) or underarms, with a follow-up visit',
    'جلسة تقشير (الظهر) أو (الركبة) مع المراجعة': 'Peel session (back) or (knees), with a follow-up visit',
    # hair
    'جلسة بلازما الشعر': 'Hair PRP session',
    '3 جلسات بلازما للشعر': '3 hair PRP sessions',
    # offers page lists
    'عروض الليزر': 'Laser offers',
    'أسعار جلسات الليزر وباقات 3 و5 جلسات': 'Laser session prices and packages of 3 and 5 sessions',
    'قائمة الأسعار المعتمدة': 'Approved price list',
}

# Count words in "تشمل N ..." / "N باقة · ..." (Arabic plural forms -> English noun)
_NOUN = {'تحليلًا': 'tests', 'تحاليل': 'tests', 'تحليل': 'test', 'خدمات': 'services', 'خدمة': 'services', 'باقة': 'packages', 'باقات': 'packages'}
_DUAL = {'تحليلين': ('2', 'tests'), 'خدمتين': ('2', 'services'), 'خدمتان': ('2', 'services'), 'باقتان': ('2', 'packages'), 'باقتين': ('2', 'packages')}


def tr(s):
    """Translate one Arabic source string. Raises KeyError for anything not in T or the patterns below."""
    s = re.sub(r'\s+', ' ', s).strip()
    if not AR.search(s):
        return s
    if s in T:
        return T[s]
    m = re.fullmatch(r'كود (\d+)', s)
    if m:
        return f'Code {m.group(1)}'
    m = re.fullmatch(r'وفّر (\d+%)', s)
    if m:
        return f'Save {m.group(1)}'
    m = re.fullmatch(r'باقة (.+)', s)
    if m:
        return f'{tr(m.group(1))} package'
    m = re.fullmatch(r'احجز (.+) على واتساب', s)
    if m:
        return f'Book {tr(m.group(1))} on WhatsApp'
    m = re.fullmatch(r'تشمل (\d+) (\S+)', s)
    if m and m.group(2) in _NOUN:
        return f'Includes {m.group(1)} {_NOUN[m.group(2)]}'
    m = re.fullmatch(r'تشمل (\S+)', s)
    if m and m.group(1) in _DUAL:
        return 'Includes {} {}'.format(*_DUAL[m.group(1)])
    if ' — ' in s and s not in T:
        return ' — '.join(tr(p) for p in s.split(' — '))
    raise KeyError(f'en_packages: no English for package source text «{s}» — add it to en_packages.T')


def count_en(cnt):
    """'13 باقة' / '15 خدمة' / 'خدمتان' -> '13 packages' / '15 services' / '2 services'."""
    cnt = cnt.strip()
    if cnt in _DUAL:
        return '{} {}'.format(*_DUAL[cnt])
    m = re.fullmatch(r'(\d+) (\S+)', cnt)
    if m and m.group(2) in _NOUN:
        return f'{m.group(1)} {_NOUN[m.group(2)]}'
    raise KeyError(f'en_packages: no English for count «{cnt}»')


# ---------------------------------------------------------------- reading the Arabic sources
def _src(sec):
    import build
    return (build.PKSRC / f'{sec}.html').read_text(encoding='utf-8')


def _txt(x):
    return html.unescape(re.sub(r'<[^>]+>', '', x)).strip()


def _norm(x):
    return re.sub(r'[^a-z0-9]', '', x.lower())


SAR_AR = '<i class="sar" role="img" aria-label="ريال">&#xe900;</i>'
SAR_EN = '<i class="sar" role="img" aria-label="SAR">&#xe900;</i>'


def sar():
    return SAR_EN


def _wa(msg):
    import build
    return build.wa_link(msg)


def _price_plain(p):
    return p.replace(',', '')


def _li(m):
    """A contents row of a package card: <li><span>Arabic</span>[<bdi>English code</bdi>]</li>."""
    ar, bdi = m.group(1), m.group(2)
    name = tr(_txt(ar))
    if bdi is not None:
        b = html.unescape(bdi).strip()
        nb, nt = _norm(b), _norm(name)
        if nb and nb in nt:
            bdi = None
        elif nt and nt in nb:
            name, bdi = b, None
    out = f'<li><span>{html.escape(name, quote=False)}</span>'
    if bdi is not None:
        out += f'<bdi>{bdi}</bdi>'
    return out + '</li>'


def _article(m):
    """One package card (article.pk): rebuild the WhatsApp link in English from the card's own name, code and price."""
    a = m.group(0)
    pk = tr(html.unescape(re.search(r'data-pk="([^"]*)"', a).group(1)))  # same wording as the Arabic message: «باقة <name>»
    code = re.search(r'كود (\d+)', a)
    price = re.search(r'<span class="now"><b>([\d,]+)</b>', a).group(1)
    msg = f'Hello, I would like to book: {pk}' + (f' (code {code.group(1)})' if code else '') + f' — price {_price_plain(price)} SAR'
    a = re.sub(r'(<a class="wa" href=")[^"]*(")', lambda x: x.group(1) + html.escape(_wa(msg)) + x.group(2), a)
    a = re.sub(r'<span class="inc">(.*?)</span>', lambda x: f'<span class="inc">{_inc(x.group(1))}</span>', a, flags=re.S)
    return a


def _inc(h):
    """'تشمل <b>13</b> تحليلًا' -> 'Includes <b>13</b> tests' (keeps the bold number)."""
    t = tr(_txt(h))
    b = re.search(r'<b>(\d+)</b>', h)
    return t.replace(f' {b.group(1)} ', f' <b>{b.group(1)}</b> ', 1) if b else html.escape(t, quote=False)


def _row(m):
    """One price row (panel li): rebuild the WhatsApp link in English from the row's data-pk (with or without
    the group, exactly as the Arabic message) and its price."""
    li = m.group(0)
    pk = tr(html.unescape(re.search(r'data-pk="([^"]*)"', li).group(1)))
    price = re.search(r'<div class="rp">(?:<s>.*?</s>)?<b>([\d,]+)</b>', li, re.S).group(1)
    msg = f'Hello, I would like to book: {pk} — price {_price_plain(price)} SAR'
    return re.sub(r'(<a class="wai" href=")[^"]*(")', lambda x: x.group(1) + html.escape(_wa(msg)) + x.group(2), li)


def _translate_nodes(h):
    """Translate every Arabic text node and attribute value left in a fragment (via tr), then check nothing Arabic is left."""
    h = h.replace(SAR_AR, SAR_EN)

    def attr(x):
        v = html.unescape(x.group(2))
        return f'{x.group(1)}="{html.escape(tr(v))}"' if AR.search(v) else x.group(0)
    h = re.sub(r'\b(alt|aria-label|data-pk|title)="([^"]*)"', attr, h)

    def node(x):
        t = html.unescape(x.group(1))
        if not AR.search(t):
            return x.group(0)
        lead, core, trail = re.match(r'(\s*)(.*?)(\s*)$', t, re.S).groups()
        return '>' + lead + html.escape(tr(core), quote=False) + trail + '<'
    h = re.sub(r'>([^<>]*)<', node, h)
    left = [t for t in re.findall(r'>([^<>]*)<', h) if AR.search(t)] + [v for v in re.findall(r'="([^"]*)"', h) if AR.search(v)]
    if left:
        raise KeyError(f'en_packages: Arabic left after translation: {left[:5]}')
    return h


def main_en(sec):
    """The section's package content (the <main> of the source, without its footer), in English."""
    h = _src(sec)
    main = h[h.find('<main'):h.find('</main>')]
    main = main[main.find('>') + 1:]
    main = main[:main.find('<footer')] if '<footer' in main else main
    main = re.sub(r'<article class="pk">.*?</article>', _article, main, flags=re.S)
    main = re.sub(r'<li><span>(.*?)</span>(?:<bdi>(.*?)</bdi>)?</li>', _li, main, flags=re.S)
    main = re.sub(r'<li><div class="rn">.*?</li>', _row, main, flags=re.S)
    return _translate_nodes(main)


def head_en(sec):
    """h1, count text, min price, image name from the source header."""
    h = _src(sec)
    sxt = re.search(r'<div class="sxt"><h1>(.*?)</h1><p>(.*?)</p>', h, re.S)
    h1 = tr(_txt(sxt.group(1)))
    p = _txt(re.sub(r'<i class="sar"[^>]*>.*?</i>', '', sxt.group(2)))
    m = re.fullmatch(r'(.+?) · تبدأ من ([\d,]+)', p)
    if not m:
        raise KeyError(f'en_packages: unexpected header text «{p}» in {sec}.html')
    img = re.search(r'<div class="sxp"><img src="\.\./img/([^".]+)\.webp"', h)
    return h1, count_en(m.group(1)), m.group(2), img.group(1) if img else None


def tabs_en(sec):
    h = _src(sec)
    nav = re.search(r'<nav aria-label="الأقسام"><div class="wrap">(.*?)</div></nav>', h, re.S).group(1)
    nav = re.sub(r'href="\.\./([a-z]+)/"', r'href="/en/packages/\1/"', nav)
    return _translate_nodes(nav)


# ---------------------------------------------------------------- components for other English pages
def pkg_title(k):
    import build
    return tr(build.PKG[k][0])


def pkg_card(k):
    import build
    import build_en as B
    _, photo = build.PKG[k]
    cnt, mn = build.PKGINFO[k]
    if photo:
        img = f'<img src="/packages/img/{photo}-s.webp" alt="" loading="lazy" width="360" height="480">'
        cls = 'card pc'
    else:
        img, cls = B.ic('ear'), 'card pc noimg'
    badge = f'<span class="from">From <bdi class="n">{mn}</bdi> {sar()}</span>' if mn else ''
    return (f'<a class="{cls}" href="/en/packages/{k}/"><span class="im">{img}{badge}</span>'
            f'<span class="t"><b>{B.E(pkg_title(k))}</b><small>{B.E(count_en(cnt))}</small><span class="go">See packages {B.fwd()}</span></span></a>')


def pkg_cards(keys):
    return ''.join(pkg_card(k) for k in keys)


def pkg_grid(keys):
    return '<div class="pg">' + pkg_cards(keys) + '</div>'


def price_block(sec, flt=None, mode=None, title=None):
    """English twin of build.price_block: same rows, same filter (flt is matched against the Arabic name/group,
    exactly as in Arabic), same 6-row limit unless mode == 'all'."""
    import build
    import build_en as B
    E = B.E
    items = build.PKGITEMS[sec]
    if flt:
        items = [x for x in items if re.search(flt, x['name']) or (x['group'] and re.search(flt, x['group']))]
    if not items:
        return ''
    shown = items if mode == 'all' else items[:6]
    out, cur = '', object()
    for x in shown:
        if x['group'] != cur:
            out += ('</div>' if out else '') + (f'<h3 class="of-gh">{E(tr(x["group"]))}</h3>' if x['group'] else '') + '<div class="of-g">'
        cur = x['group']
        name = tr(x['name'])
        full = f'{tr(x["group"])} — {name}' if x['group'] else name
        badge = tr(x['badge']) if x['badge'] else ''
        inc = tr(x['inc']) if x['inc'] else ''
        msg = f'Hello, I would like to book the offer “{full}”' + (f' (code {x["code"]})' if x['code'] else '') + ' at Al Shifa Medical Complex.'
        hot = ' hot' if x['badge'].startswith('وفّر') else ''
        out += (f'<article class="of"><div class="of-h">{f"<span class=\"of-b{hot}\">{E(badge)}</span>" if badge else ""}'
                f'{f"<span class=\"of-c n\">Code {E(x['code'])}</span>" if x["code"] else ""}</div>'
                f'<h3>{E(name)}</h3>{f"<p>{E(inc)}</p>" if inc else ""}'
                f'<div class="of-f"><b class="of-p"><span class="n">{E(x["price"])}</span> {sar()}</b>'
                f'<a class="of-w" href="{_wa(msg)}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="prices">{B.WA_ICON} Book this offer</a></div></article>')
    rows = f'<div class="v2k ofw">{out}</div></div>'
    more = f'<a class="btn wa" href="/en/packages/{sec}/">All {E(pkg_title(sec))} and details {B.fwd()}</a>'
    return f'''<section class="sec"><div class="wrap"><div class="st"><div><span class="kick">Prices</span><h2>{E(title or pkg_title(sec))}</h2>
<p>Prices from the complex's approved price list.</p></div><span class="vat">Prices exclude <bdi class="n" dir="ltr">15%</bdi> VAT</span></div>
{rows}<div class="btns" style="margin-top:18px">{more}</div></div></section>'''


# ---------------------------------------------------------------- pages
VAT_CHIP = '<span class="chip">Prices exclude <bdi class="n" dir="ltr">15%</bdi> VAT</span>'

SEO = {  # English <title> and description per section (counts and lowest prices are filled in from the sources)
    'lab': ('Lab Test Packages and Prices in Yanbu | Al Shifa', 'lab test packages'),
    'obgyn': ('Obstetrics & Gynaecology Packages in Yanbu | Al Shifa', 'obstetrics and gynaecology packages'),
    'eyes': ('Eye Packages and Prices in Yanbu | Al Shifa', 'eye packages'),
    'ent': ('ENT Packages and Prices in Yanbu | Al Shifa', 'ear, nose and throat packages'),
    'dental': ('Dental Packages and Prices in Yanbu | Al Shifa', 'dental packages'),
    'laser': ('Laser Hair Removal Prices in Yanbu | Al Shifa', 'laser hair removal prices'),
    'filler': ('Fillers and Botox Prices in Yanbu | Al Shifa', 'filler and Botox prices'),
    'skin': ('Skin Glow and Skin Care Prices in Yanbu | Al Shifa', 'skin glow and skin care prices'),
    'hair': ('Hair PRP Prices in Yanbu | Al Shifa', 'hair PRP prices'),
}


def _page(B, url, title, desc, body, crumbs, ld=None):
    assert len(title) <= 65, (url, len(title), title)
    assert len(desc) <= 160, (url, len(desc), desc)
    B.page(url, title, desc, body, ld=ld, crumbs=crumbs)
    return url


def build_section(k):
    import build_en as B
    h1, cnt, mn, img = head_en(k)
    vis = f'<figure><img src="/packages/img/{img}.webp"></figure>' if img else B.visual(icon='ear')
    tab = f'<span class="chip">{B.ic("check")}Instalments available with Tabby and Tamara</span>'
    body = B.page_head(h1, f'{cnt} · starting from {mn} SAR', chips=VAT_CHIP + tab, vis=vis, kick='Packages & prices', btns=False)
    body += (f'<nav class="pktabs" aria-label="Package sections"><div class="wrap"><div class="in">{tabs_en(k)}</div></div></nav>'
             f'<section class="sec pkm"><div class="wrap">{main_en(k)}'
             f'<p class="vat" style="margin-top:18px">Prices exclude <bdi class="n" dir="ltr">15%</bdi> VAT</p></div></section>') + B.booking()
    title, what = SEO[k]
    codes = ', with the code of each' if re.search(r'كود \d+', _src(k)) else ''
    desc = f'Approved {what} at Al Shifa Medical Complex in Yanbu: {cnt} from {mn} SAR{codes}. Prices exclude 15% VAT.'
    return _page(B, f'/en/packages/{k}/', title, desc, body,
                 [('/en/', 'Home'), ('/en/packages/', 'Packages & prices'), (f'/en/packages/{k}/', h1)])


def build_hub():
    import build
    import build_en as B
    hub = B.page_head('Al Shifa packages', 'Choose a department to see the approved packages and prices with the code of each package, and book on WhatsApp.',
                      chips=VAT_CHIP, vis=B.visual('lab'), kick='Packages & prices', btns=False)
    hub += f'<section class="sec"><div class="wrap">{pkg_grid(list(build.PKG))}</div></section>' + B.booking()
    return _page(B, '/en/packages/', 'Packages and Prices – Al Shifa Medical Complex, Yanbu',
                 'Package prices at Al Shifa Medical Complex in Yanbu: lab tests, obstetrics and gynaecology, eyes, ENT, dental, laser, fillers, Botox and skin glow.',
                 hub, [('/en/', 'Home'), ('/en/packages/', 'Packages & prices')])


def offers_body():
    """English twin of build_v2.offers(): every package card with an offer badge, from the same sources."""
    import build, build_v2 as v2, en
    import build_en as B
    E = B.E
    secs = [(k, pkg_title(k), v2.read_offers(k)) for k in v2.OFFER_SECS if k in build.PKG]
    secs = [x for x in secs if x[2]]
    total = sum(len(x[2]) for x in secs)
    tabs = ''.join(f'<li><a href="#of-{k}">{E(t)} <span class="n">{len(it)}</span></a></li>' for k, t, it in secs)
    blocks = ''
    for k, t, it in secs:
        cards = ''
        for o in it:
            name = tr(o['name'])
            badge = tr(o['badge']) if o['badge'] else ''
            msg = f'Hello, I would like to book the offer “{name}”' + (f' (code {o["code"]})' if o['code'] else '') + ' at Al Shifa Medical Complex.'
            hot = ' hot' if o['badge'].startswith('وفّر') else ''
            cards += (f'<article class="of"><div class="of-h">{f"<span class=\"of-b{hot}\">{E(badge)}</span>" if badge else ""}'
                      f'{f"<span class=\"of-c n\">Code {E(o['code'])}</span>" if o["code"] else ""}</div>'
                      f'<h3>{E(name)}</h3>{f"<p>{E(tr(o['inc']))}</p>" if o["inc"] else ""}'
                      f'<div class="of-f"><b class="of-p"><span class="n">{E(o["price"])}</span> {sar()}</b>'
                      f'<a class="of-w" href="{_wa(msg)}" target="_blank" rel="noopener" data-ch="whatsapp" data-sec="v2_offers">{B.WA_ICON} Book this offer</a></div></article>')
        blocks += (f'<section class="ofs" id="of-{k}" aria-labelledby="of-{k}-h"><div class="ofs-h"><h2 id="of-{k}-h" class="tt sm">{E(t)}</h2>'
                   f'<a class="lk" href="/en/packages/{k}/">Details and terms {B.v2_arrow()}</a></div><div class="of-g">{cards}</div></section>')
    more = ''
    for u, t, d in v2.LISTS:
        k = u.strip('/').split('/')[-1]
        if t is None:
            if k not in build.PKG:
                continue
            t, d = build.PKG[k][0], 'قائمة الأسعار المعتمدة'
        more += f'<a class="of-l" href="/en{u}"><b>{E(tr(t))}</b><small>{E(tr(d))}</small>{B.v2_arrow()}</a>'
    body = f'''<section class="oh"><div class="oh-p"><span class="oh-k">Offers</span>
<h1>Offers at <em>Al Shifa</em></h1>
<p class="sub">{total} offers on lab tests, obstetrics and gynaecology, dental, eye and ENT care, at the approved price with the code of each offer. Book any offer directly on WhatsApp, and instalments are available through Tabby and Tamara.</p>
<ul class="of-t">{tabs}</ul></div></section>
<div class="wrap">{blocks}
<section class="ofs" aria-labelledby="of-more-h"><div class="ofs-h"><h2 id="of-more-h" class="tt sm">Other price lists</h2></div><div class="of-ls">{more}</div></section>
<p class="of-n">{E(en.FAQ_VAT[1])}</p></div>
{B.v2_cta()}'''
    return body, total


def build_offers():
    import build_en as B
    body, total = offers_body()
    return _page(B, '/en/offers/', 'Offers | Al Shifa Medical Complex – Yanbu',
                 f'{total} offers at Al Shifa Medical Complex in Yanbu on lab tests, obstetrics and gynaecology, dental, eyes and ENT, at the approved price.',
                 f'<div class="v2k">{body}</div>', None,  # like the Arabic /offers/: no visible breadcrumb, BreadcrumbList in JSON-LD
                 ld=[{'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': B.SITE + u}
                                                                     for i, (u, n) in enumerate([('/en/', 'Home'), ('/en/offers/', 'Offers')])]}])


def build():
    import build
    urls = [build_hub()]
    urls += [build_section(k) for k in build.PKG]
    urls.append(build_offers())
    return urls


if __name__ == '__main__':
    print(build())
