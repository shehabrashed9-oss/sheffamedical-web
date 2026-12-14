# -*- coding: utf-8 -*-
"""Privacy policy text (approved text from TASK-PRIVACY.md, section 4, Dec 2026). Copy it word for word:
any change to the wording needs a new version number and date. build.py renders /privacy/, build_en.py /en/privacy/.
Each section: (heading, 'p' for one paragraph or 'ul' for a list, text or list of items)."""

AR = dict(
    title='سياسة الخصوصية',
    lead='مجمع الشفاء الكامل الطبي العام — sheffamedical.com',
    version='الإصدار 1.0 · تاريخ الإصدار: ديسمبر 2026',
    sections=[
        ('مقدمة', 'p', 'يلتزم مجمع الشفاء الكامل الطبي العام في ينبع بحماية البيانات الشخصية لزوار موقعه الإلكتروني ومراجعيه، وفقاً لنظام حماية البيانات الشخصية في المملكة العربية السعودية ولوائحه التنفيذية، وتحت إشراف الهيئة السعودية للبيانات والذكاء الاصطناعي (سدايا). توضّح هذه السياسة البيانات التي نجمعها عبر الموقع، وأغراض جمعها، وطريقة التعامل معها، وحقوقكم تجاهها.'),
        ('1. بيانات التواصل وسجل التحديث', 'ul', [
            'الجهة المسؤولة عن البيانات: مجمع الشفاء الكامل الطبي العام، شارع عمر بن الخطاب، ينبع، المملكة العربية السعودية.',
            'مسؤول الخصوصية: privacy@sheffamedical.com',
            'الهاتف: 014 322 5499',
            'الإصدار الحالي 1.0، ويُعلَن عن أي تحديث جوهري عبر هذه الصفحة مع تعديل رقم الإصدار وتاريخه.']),
        ('2. البيانات الشخصية التي نجمعها', 'ul', [
            'عند طلب موعد: الاسم، ورقم الجوال، والقسم أو الطبيب المطلوب، والتاريخ والفترة المفضّلة، وطريقة الدفع، وما يكتبه الزائر في خانة الملاحظات.',
            'عند إرسال اقتراح أو شكوى: الاسم (اختياري)، والقسم المعني، ونص الرسالة.',
            'البيانات التقنية: عنوان IP، ونوع الجهاز والمتصفح، والصفحات التي تمت زيارتها، وذلك عبر أدوات القياس بعد موافقة الزائر.',
            'قد تتضمن خانة الملاحظات معلومات صحية، وهي من البيانات الحساسة. لذلك نطلب موافقتكم الصريحة قبل الإرسال.']),
        ('3. طرق جمع البيانات وأغراضها', 'ul', [
            'تُجمع البيانات مباشرة من الزائر عند تعبئة نماذج الموقع، وتُنقل إلى تطبيق واتساب على جهازه، ولا تُرسل إلا عندما يضغط زر الإرسال بنفسه.',
            'تُجرى حسابات الأدوات الصحية في الموقع (مثل حاسبة الحمل ومؤشر كتلة الجسم) داخل متصفح الزائر، ولا تُرسل إلى المجمع ولا تُحفظ لديه.',
            'أغراض الاستخدام: ترتيب المواعيد وتأكيدها، والتواصل مع المراجع، والرد على الاستفسارات والشكاوى، وقياس أداء الموقع والحملات وتحسين الخدمات.',
            'الأساس النظامي: موافقة صاحب البيانات، وتقديم الخدمة الصحية المطلوبة، والالتزامات النظامية.',
            'عند حجز موعد لطفل أو لشخص تحت الولاية، يقدّم الوليّ أو الوصي البيانات وموافقتها.']),
        ('4. معالجة البيانات وحمايتها', 'ul', [
            'لا يحفظ الموقع بيانات النماذج على خوادمه.',
            'يعمل الموقع عبر اتصال مشفّر (HTTPS) وطبقة حماية من Cloudflare، مع تقييد الوصول الإداري وتحديث أنظمة الحماية بانتظام.',
            'يقتصر الاطلاع على بيانات المراجعين على الموظفين المختصين بقدر ما تتطلبه مهامهم.']),
        ('5. مشاركة البيانات', 'ul', [
            'لا يبيع المجمع البيانات الشخصية ولا يؤجرها.',
            'تُشارك البيانات عند الحاجة فقط مع مقدمي الخدمات التقنية الذين يعمل الموقع من خلالهم (الاستضافة وCloudflare وواتساب)، ومع شركات التأمين لمن يختار الدفع بالتأمين، ومع الجهات الحكومية المختصة عندما يقتضي النظام ذلك.',
            'قد يعالج بعض مقدمي الخدمات التقنية البيانات خارج المملكة، ويحرص المجمع على أن يتم ذلك وفق الضوابط النظامية لنقل البيانات.']),
        ('6. ملفات تعريف الارتباط وأدوات القياس', 'ul', [
            'ملفات أساسية: تحفظ إعدادات العرض، مثل الوضع الليلي، ولا تحتاج إلى موافقة.',
            'أدوات القياس والإعلان: من Google وMeta وTikTok وSnapchat، ولا تُفعّل إلا بعد موافقة الزائر من نافذة الموافقة، ويمكن تغيير الاختيار في أي وقت من رابط «إعدادات الخصوصية» أسفل الموقع.']),
        ('7. حفظ البيانات ومدة الاحتفاظ وإتلافها', 'ul', [
            'تُحفظ بيانات طلبات المواعيد والرسائل طوال المدة اللازمة لتحقيق الغرض منها، أو المدة التي تفرضها الأنظمة، ثم تُتلف بطريقة آمنة.',
            'يخضع الملف الطبي للمراجع، بعد زيارته للمجمع، لمدد الحفظ التي تحددها الأنظمة الصحية، ولا يُحذف قبلها حتى عند طلب الحذف.']),
        ('8. حقوق صاحب البيانات', 'ul', [
            'العلم بكيفية جمع بياناته ومعالجتها.',
            'الوصول إلى بياناته والحصول على نسخة منها.',
            'تصحيح بياناته وتحديثها.',
            'طلب إتلاف بياناته متى انتفت الحاجة إليها، مع مراعاة ما تفرضه الأنظمة.',
            'سحب موافقته في أي وقت، دون أن يؤثر ذلك على ما تم قبل السحب.',
            'تُقدَّم الطلبات مجاناً عبر privacy@sheffamedical.com، ويُرد عليها خلال 30 يوماً.']),
        ('9. الشكاوى والاعتراضات', 'p', 'تُرسل الشكوى إلى مسؤول الخصوصية، ويُشعَر مقدّمها باستلامها خلال 5 أيام عمل، وتُعالج خلال 30 يوماً. وإن لم تُحل، فلصاحب البيانات الحق في رفع شكواه إلى الهيئة السعودية للبيانات والذكاء الاصطناعي.'),
        ('10. الاطلاع على السياسة', 'p', 'هذه السياسة متاحة دائماً عبر رابط «سياسة الخصوصية» أسفل كل صفحة في الموقع، وبجوار نماذج الحجز، ويمكن طلب نسخة منها من مكتب الاستقبال في المجمع.'),
    ])

EN = dict(
    title='Privacy Policy',
    lead='Al Shefaa Alkamel General Medical Clinics — sheffamedical.com',
    version='Version 1.0 · Issued: December 2026',
    sections=[
        ('Introduction', 'p', 'Al Shefaa Alkamel General Medical Clinics in Yanbu is committed to protecting the personal data of its website visitors and patients, in accordance with the Personal Data Protection Law of the Kingdom of Saudi Arabia and its Implementing Regulations, under the supervision of the Saudi Data & AI Authority (SDAIA). This policy explains what data we collect through the website, why we collect it, how we handle it, and your rights regarding it.'),
        ('1. Contact Details and Update Record', 'ul', [
            'Data controller: Al Shefaa Alkamel General Medical Clinics, Omar Bin Al Khattab Street, Yanbu, Kingdom of Saudi Arabia.',
            'Privacy officer: privacy@sheffamedical.com',
            'Phone: 014 322 5499',
            'Current version: 1.0. Any material update will be announced on this page, with a new version number and date.']),
        ('2. Personal Data We Collect', 'ul', [
            'Appointment requests: name, mobile number, requested department or doctor, preferred date and time, payment method, and any notes the visitor writes.',
            'Suggestions and complaints: name (optional), the relevant department, and the message text.',
            "Technical data: IP address, device and browser type, and pages visited, collected through measurement tools only after the visitor's consent.",
            'The notes field may contain health information, which is sensitive data. We therefore ask for your explicit consent before sending.']),
        ('3. How and Why We Collect Data', 'ul', [
            "Data is collected directly from the visitor through the website's forms and passed to the WhatsApp application on the visitor's device. It is sent only when the visitor presses the send button.",
            "The website's health tools (such as the pregnancy calculator and BMI calculator) run inside the visitor's browser; their results are not sent to or stored by the complex.",
            'Purposes: arranging and confirming appointments, contacting patients, responding to enquiries and complaints, and measuring website and campaign performance to improve our services.',
            "Legal basis: the data subject's consent, the provision of the requested healthcare service, and legal obligations.",
            'When booking for a child or a person under guardianship, the guardian provides the data and the consent.']),
        ('4. Data Processing and Protection', 'ul', [
            'The website does not store form data on its servers.',
            'The website runs over an encrypted connection (HTTPS) with Cloudflare protection, restricted administrative access, and regularly updated security controls.',
            'Access to patient data is limited to authorised staff, as far as their duties require.']),
        ('5. Data Sharing', 'ul', [
            'The complex does not sell or rent personal data.',
            'Data is shared only when needed with the technical service providers the website runs on (hosting, Cloudflare and WhatsApp), with insurance companies for patients who choose to pay through insurance, and with competent government authorities when required by law.',
            'Some technical service providers may process data outside the Kingdom; the complex ensures this takes place in line with the legal requirements for data transfers.']),
        ('6. Cookies and Measurement Tools', 'ul', [
            'Essential cookies store display settings, such as dark mode, and do not require consent.',
            'Measurement and advertising tools from Google, Meta, TikTok and Snapchat are activated only after the visitor gives consent through the consent window. You can change your choice at any time from the «Privacy settings» link at the bottom of the website.']),
        ('7. Storage, Retention and Destruction', 'ul', [
            'Appointment request and message data is kept for as long as needed to fulfil its purpose, or for the period required by law, and is then securely destroyed.',
            'Once a patient has visited the complex, their medical record is subject to the retention periods set by health regulations and cannot be deleted before then, even on request.']),
        ('8. Your Rights', 'ul', [
            'To be informed of how your data is collected and processed.',
            'To access your data and obtain a copy of it.',
            'To correct and update your data.',
            'To request the destruction of your data once it is no longer needed, subject to legal requirements.',
            'To withdraw your consent at any time, without affecting processing carried out before withdrawal.',
            'Requests are free of charge via privacy@sheffamedical.com and will be answered within 30 days.']),
        ('9. Complaints and Objections', 'p', 'Complaints should be sent to the privacy officer. Receipt will be acknowledged within 5 working days, and the complaint will be handled within 30 days. If it is not resolved, you have the right to file a complaint with the Saudi Data & AI Authority (SDAIA).'),
        ('10. Access to This Policy', 'p', "This policy is always available through the «Privacy Policy» link at the bottom of every page and next to the booking forms. A copy can also be requested from the complex's reception desk."),
    ])

MAIL = 'privacy@sheffamedical.com'


def prose(t):
    """The policy body as .prose HTML (escaped; the privacy e-mail becomes a mailto link, the text stays the same)."""
    import html
    E = html.escape

    def x(s):
        return E(s).replace(MAIL, f'<a href="mailto:{MAIL}">{MAIL}</a>')
    out = [f'<p><b>{E(t["version"])}</b></p>']
    for h, kind, body in t['sections']:
        out.append(f'<h2>{E(h)}</h2>')
        out.append(f'<p>{x(body)}</p>' if kind == 'p' else '<ul>' + ''.join(f'<li>{x(i)}</li>' for i in body) + '</ul>')
    return '\n'.join(out)


# ---- consent banner and the booking consent line (TASK-PRIVACY 3.3 / 3.4) ----
BANNER = {
    'ar': dict(text='نستخدم ملفات تعريف الارتباط لتحسين تجربتك وقياس أداء الموقع. يمكنك القبول أو الرفض، وتغيير اختيارك في أي وقت.',
               ok='قبول', no='رفض', pol='سياسة الخصوصية', url='/privacy/', label='الموافقة على ملفات تعريف الارتباط'),
    'en': dict(text='We use cookies to improve your experience and measure website performance. You can accept or reject them, and change your choice at any time.',
               ok='Accept', no='Reject', pol='Privacy Policy', url='/en/privacy/', label='Cookie consent'),
}


def banner(lang):
    b = BANNER[lang]
    return (f'<div class="ck" id="ck" role="dialog" aria-live="polite" aria-label="{b["label"]}" hidden><p>{b["text"]}</p>'
            f'<div class="ck-b"><button type="button" class="ck-y" data-ck="granted">{b["ok"]}</button>'
            f'<button type="button" class="ck-n" data-ck="denied">{b["no"]}</button>'
            f'<a class="ck-p" href="{b["url"]}">{b["pol"]}</a></div></div>')


def footer_links(lang):
    """«سياسة الخصوصية» link + «إعدادات الخصوصية» button for the footer bottom line."""
    if lang == 'en':
        return '<span class="fo-pv"><a href="/en/privacy/">Privacy Policy</a><button type="button" data-ck-open>Privacy settings</button></span>'
    return '<span class="fo-pv"><a href="/privacy/">سياسة الخصوصية</a><button type="button" data-ck-open>إعدادات الخصوصية</button></span>'


AGREE = {
    'ar': ('أوافق على استخدام بياناتي لغرض ترتيب موعدي وفق <a href="/privacy/" target="_blank">سياسة الخصوصية</a>.',
           'ضع علامة على الموافقة لإرسال الطلب.'),
    'en': ('I agree to the use of my data to arrange my appointment in accordance with the <a href="/en/privacy/" target="_blank">Privacy Policy</a>.',
           'Please tick the consent box to send your request.'),
}


def agree(lang, idp):
    """Required consent checkbox placed just before a booking form's send button. JS blocks WhatsApp until it is ticked."""
    t, _ = AGREE[lang]
    return f'<label class="agr" for="{idp}-ok"><input type="checkbox" id="{idp}-ok" name="consent" value="yes" required data-agree><span>{t}</span></label>'


def agree_msg(lang):
    return AGREE[lang][1]
