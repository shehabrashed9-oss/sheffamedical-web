# -*- coding: utf-8 -*-
"""English content for the /en/ pages. Translated only from content.py and data/services.json
(no new services, prices or claims). Pure data: build.py imports EN_URLS from here, so this
module must never import build.
"""
from content import DEPT_ORDER, DOCTORS, PKG as _PKG, SERVICES as _SERVICES
from articles import ARTICLES as _ARTICLES

NAME = 'Al Shifa Medical Complex'
NAME_AR = 'مجمع الشفاء الكامل الطبي العام'
ADDRESS = 'Omar Ibn Al-Khattab Street, Yanbu'
HOURS = [('Saturday – Thursday', '24 hours'), ('Friday', '4:00 pm – midnight')]
HOURS_SHORT = 'Sat–Thu: 24 hours · Fri: 4:00 pm – midnight'
HOURS_CLINICS = 'Specialist clinics: Saturday – Thursday, morning and evening sessions'

# ---------------------------------------------------------------- general FAQ (from content.py)
FAQ_BOOK = ('How do I book an appointment?',
            'Use the WhatsApp booking buttons on this page, message us on WhatsApp at 054 558 0231, or call 014 322 5499. '
            'Our customer service team will contact you to confirm the appointment.')
FAQ_OPEN = ('Is the complex open 24 hours?',
            'Yes. General practice, emergency, the laboratory and radiology are open 24 hours from Saturday to Thursday, '
            'and on Friday from 4:00 pm to midnight. The specialist clinics are open Saturday to Thursday, in morning and evening sessions.')
FAQ_INS = ('Do you accept medical insurance?',
           'Yes, we accept medical insurance. To check that your insurance company covers the service you need, '
           'contact us by phone or WhatsApp before your visit.')
FAQ_TABBY = ('Can I pay in instalments?', 'Yes, instalments are available through Tabby and Tamara.')
FAQ_WHERE = ('Where is the complex?',
             'On Omar Ibn Al-Khattab Street, Yanbu. You can open the location on Google Maps from the bottom of the page.')
FAQ_VAT = ('Do the listed prices include VAT?', 'No. The package prices shown do not include 15% value added tax (VAT).')


def FAQ_CLINIC(name):
    return (f'When is the {name} open?',
            'Saturday to Thursday, in morning and evening sessions. We recommend contacting us to confirm a suitable time before you come.')


FAQ_NOAPPT_TAIL = 'from Saturday to Thursday, and on Friday from 4:00 pm to midnight.'

# ---------------------------------------------------------------- departments
# name, h1, title, meta, desc, blurb, faq, extra_title (when DEPTS[slug]['extra'] exists)
DEPTS = {
    'general-practice': dict(
        name='General Practice',
        h1='General practitioner in Yanbu, 24 hours Sat–Thu',
        title='General Practitioner in Yanbu, 24 Hours Sat–Thu | Al Shifa Medical Complex',
        meta='General practice for adults and children at Al Shifa Medical Complex in Yanbu, 24 hours Sat–Thu, with nebuliser sessions, ECG, lab tests and X-rays on site.',
        desc='The general practice clinic at Al Shifa Medical Complex in Yanbu sees adults and children 24 hours from Saturday to Thursday for examination, diagnosis and treatment, with nebuliser sessions, ECG, lab tests and X-rays in the same place.',
        blurb='Examination, diagnosis and treatment for adults and children, 24 hours from Saturday to Thursday.',
        faq=[('Do I need an appointment to see a general practitioner?',
              'No. The general practice clinic sees patients without an appointment 24 hours from Saturday to Thursday ' + FAQ_NOAPPT_TAIL),
             ('Does general practice see children?',
              'Yes. Our general practitioners see adults and children, and a child can be referred to the paediatrics clinic when needed.')]),
    'emergency': dict(
        name='Emergency & First Aid',
        h1='Emergency and general practice in Yanbu',
        title='Emergency & General Practice in Yanbu, 24 Hours Sat–Thu | Al Shifa',
        meta='Emergency care in Yanbu 24 hours Sat–Thu and Friday from 4 pm at Al Shifa Medical Complex: wound stitching, abscess drainage, IV fluids, nebuliser and ECG.',
        desc='An emergency service for urgent cases, 24 hours from Saturday to Thursday and on Friday from 4:00 pm to midnight: wound stitching and dressings, abscess drainage, injections and IV fluids, nebuliser sessions, ECG, and blood pressure and blood sugar checks.',
        blurb='Urgent cases, wounds, IV fluids and ECG, 24 hours from Saturday to Thursday.',
        faq=[('Is the emergency department open now?',
              'Emergency and general practice are open 24 hours ' + FAQ_NOAPPT_TAIL),
             ('Which cases does the emergency department see?',
              'Wounds that need stitching or dressing, abscesses, cases that need IV fluids or injections, and breathing difficulty that needs a nebuliser session, '
              'with ECG and blood pressure and blood sugar checks. Critical cases are referred to the nearest hospital after first aid.')]),
    'internal-medicine': dict(
        name='Internal Medicine',
        h1='Internal medicine doctor in Yanbu',
        title='Internal Medicine Doctor in Yanbu – Dr. Yahia Zakaria | Al Shifa Medical Complex',
        meta='The internal medicine clinic at Al Shifa Medical Complex in Yanbu follows up diabetes, blood pressure, thyroid and cholesterol, with lab tests and ultrasound.',
        desc='The internal medicine clinic diagnoses and follows up diabetes, high blood pressure, thyroid conditions, cholesterol, digestive diseases and H. pylori, with lab tests, ultrasound and ECG on site.',
        blurb='Follow-up for diabetes, blood pressure, thyroid and digestive conditions.',
        extra_title='Related lab tests',
        faq=['CLINIC',
             ('Can I have lab tests during the same visit?',
              'Yes. The laboratory is inside the complex and open 24 hours from Saturday to Thursday, so the tests your doctor requests can be done during the same visit.')]),
    'pediatrics': dict(
        name='Paediatrics',
        h1='Paediatrician in Yanbu',
        title='Paediatrician in Yanbu – Mornings, Evenings and 24-Hour Emergency | Al Shifa Medical Complex',
        meta='The paediatrics clinic at Al Shifa Medical Complex in Yanbu examines and follows up children and treats infections and breathing and stomach illnesses.',
        desc='The paediatrics clinic examines and follows up children and treats infections and respiratory and digestive illnesses, with nebuliser sessions, children\'s lab tests and ear piercing.',
        blurb='Check-ups, follow-up and treatment of infections and breathing problems in children.',
        extra_title='Services for children at the complex',
        faq=['CLINIC',
             ('What should I do if my child falls ill at night?',
              'General practice and emergency are open 24 hours from Saturday to Thursday and see children, with nebuliser sessions and lab tests in the same place.')]),
    'obgyn': dict(
        name='Obstetrics & Gynaecology',
        h1='Obstetrics and gynaecology clinic in Yanbu',
        title='Obstetrics & Gynaecology Clinic in Yanbu – Dr. Hadeel Mansour | Al Shifa Medical Complex',
        meta='The obstetrics and gynaecology clinic at Al Shifa Medical Complex in Yanbu: pregnancy follow-up with ultrasound, IUD and implant insertion, and cervical smear.',
        desc='The obstetrics and gynaecology clinic offers pregnancy follow-up with ultrasound, IUD and implant insertion and removal, cryotherapy, cervical smears, and follow-up of hormones and delayed pregnancy.',
        blurb='Pregnancy follow-up with ultrasound, IUDs, and hormone and fertility follow-up.',
        faq=['CLINIC',
             ('Is there pregnancy ultrasound at the clinic?',
              'Yes: early pregnancy ultrasound, second and third trimester ultrasound, and 3D fetal ultrasound.'), 'VAT']),
    'ophthalmology': dict(
        name='Ophthalmology',
        h1='Eye clinic in Yanbu',
        title='Eye Clinic in Yanbu – Dr. Zainab Ibrahim | Al Shifa Medical Complex',
        meta='The eye clinic at Al Shifa Medical Complex in Yanbu: full eye examination, refraction, eye pressure, fundus examination, chalazion removal and contact lenses.',
        desc='The eye clinic offers comprehensive eye examination, refraction, eye pressure measurement, fundus and slit-lamp examination, chalazion removal, foreign body removal and contact lenses.',
        blurb='Comprehensive eye examination, refraction, eye pressure and fundus examination.',
        faq=['CLINIC', 'VAT']),
    'ent': dict(
        name='Ear, Nose & Throat',
        h1='Ear, nose and throat clinic in Yanbu',
        title='ENT Clinic in Yanbu – Hearing Tests and Ear Cleaning | Al Shifa Medical Complex',
        meta='The ENT clinic at Al Shifa Medical Complex in Yanbu: hearing tests, ear cleaning and washing, nosebleed cauterisation, and nasal and throat endoscopy.',
        desc='The ear, nose and throat clinic offers hearing tests and middle ear pressure tests, ear cleaning and washing, ear abscess drainage, foreign body removal, nosebleed cauterisation, and nasal and throat endoscopy.',
        blurb='Hearing tests, ear cleaning and washing, and nasal endoscopy.',
        faq=['CLINIC', 'VAT']),
    'orthopedics': dict(
        name='Orthopaedics',
        h1='Orthopaedic doctor in Yanbu',
        title='Orthopaedic Doctor in Yanbu – Dr. Magdy El-Sayed | Al Shifa Medical Complex',
        meta='The orthopaedic clinic at Al Shifa Medical Complex in Yanbu treats joint pain, back pain and fractures, with joint injections, casts and X-rays on site.',
        desc='The orthopaedic clinic diagnoses and treats joint pain, back pain and fractures, with joint injections, joint fluid aspiration, casts and splinting, and X-rays on site.',
        blurb='Joint and back pain and fractures, joint injections and casts.',
        faq=['CLINIC',
             ('Are X-rays available at the complex?',
              'Yes. The radiology department is inside the complex and open 24 hours from Saturday to Thursday, including X-rays of the bones, joints and spine.')]),
    'dermatology': dict(
        name='Dermatology, Cosmetics & Laser',
        h1='Dermatology, cosmetics and laser clinic in Yanbu',
        title='Dermatology Clinic in Yanbu – Dr. Suhair Safa | Al Shifa Medical Complex',
        meta='Dermatology and laser at Al Shifa Medical Complex in Yanbu: skin conditions, laser hair removal, Botox and fillers, skin glow sessions, peels and hair PRP.',
        desc='The dermatology, cosmetics and laser department offers treatment of skin conditions, laser hair removal for women and men, Botox and fillers, skin glow sessions and peels, carbon laser, hair PRP and cryotherapy.',
        blurb='Skin conditions, laser hair removal, and Botox and fillers.',
        faq=['CLINIC:dermatology clinic', 'TABBY', 'VAT']),
    'dental': dict(
        name='Dental Clinic',
        h1='Dental clinic in Yanbu',
        title='Dental Clinic in Yanbu – Dr. Maryam Abdel-Ghaffar | Al Shifa Medical Complex',
        meta='The dental clinic at Al Shifa Medical Complex in Yanbu: check-ups, cosmetic fillings, root canal treatment, scaling and polishing, extractions and X-rays.',
        desc='The dental clinic offers check-ups, cosmetic fillings, root canal treatment, scaling and polishing, gum treatment, simple and surgical extractions, children\'s dentistry and dental X-rays.',
        blurb='Cosmetic fillings, root canal treatment, cleaning and children\'s teeth.',
        faq=['CLINIC', 'TABBY', 'VAT']),
    'lab': dict(
        name='Laboratory',
        h1='Medical laboratory in Yanbu',
        title='Medical Laboratory in Yanbu – 24 Hours Sat–Thu | Al Shifa Medical Complex',
        meta='The laboratory at Al Shifa Medical Complex in Yanbu is open 24 hours Sat–Thu: blood count, sugar and HbA1c, kidney and liver function, thyroid and vitamins.',
        desc='The laboratory is open 24 hours from Saturday to Thursday: complete blood count, blood sugar and HbA1c, kidney and liver function, lipids, thyroid and hormones, vitamins, pregnancy tests, viruses and cultures.',
        blurb='Blood, sugar, hormone and vitamin tests, 24 hours from Saturday to Thursday.',
        faq=[('Do I need an appointment for lab tests?',
              'No. The laboratory sees patients 24 hours ' + FAQ_NOAPPT_TAIL),
             ('Do some tests need fasting?',
              'Yes. Some tests, such as fasting blood sugar and lipids, need fasting. Contact us before you come and we will tell you the instructions for your test.'), 'VAT']),
    'radiology': dict(
        name='Radiology',
        h1='X-ray and ultrasound in Yanbu',
        title='X-Ray and Ultrasound in Yanbu – 24 Hours Sat–Thu | Al Shifa Medical Complex',
        meta='Radiology at Al Shifa Medical Complex in Yanbu: X-rays of the chest, spine and joints, and ultrasound of the abdomen, pelvis, pregnancy and thyroid gland.',
        desc='The radiology department offers X-rays of the chest, spine, joints, bones and sinuses, and ultrasound of the abdomen, pelvis, pregnancy, thyroid and joints, with vascular Doppler.',
        blurb='X-rays and ultrasound for the abdomen, pregnancy and joints.',
        faq=[('Is the radiology department open 24 hours?',
              'Yes. The radiology department is open 24 hours ' + FAQ_NOAPPT_TAIL)]),
    'labor-checks': dict(
        name='Worker & Licence Medicals',
        h1='Worker and residency medical checks in Yanbu',
        title='Worker and Residency Medical Checks in Yanbu | Al Shifa Medical Complex',
        meta='Medical checks for expatriate workers (residency and municipality), driving licences, delivery drivers and fishing licences at Al Shifa Medical Complex, Yanbu.',
        desc='Medical examinations for expatriate workers (residency and municipality), driving licence medicals, delivery driver checks and fishing licence checks, with the required lab tests in the same place.',
        blurb='Residency and municipality medicals and licence checks.',
        faq=[('Do I need an appointment for a worker medical check?',
              'No. Worker and licence medical checks are available 24 hours ' + FAQ_NOAPPT_TAIL),
             ('Do you have contracts with companies for staff medical checks?',
              'Yes. Contact us at info@sheffamedical.com to arrange medical checks for a group of employees.')]),
}


CLINIC_NAME = {'internal-medicine': 'internal medicine clinic', 'pediatrics': 'paediatrics clinic',
               'obgyn': 'obstetrics and gynaecology clinic', 'ophthalmology': 'eye clinic', 'ent': 'ear, nose and throat clinic',
               'orthopedics': 'orthopaedic clinic', 'dental': 'dental clinic'}


def dept_faq(slug):
    out = []
    for x in DEPTS[slug]['faq']:
        if x == 'CLINIC':
            out.append(FAQ_CLINIC(CLINIC_NAME[slug]))
        elif isinstance(x, str) and x.startswith('CLINIC:'):
            out.append(FAQ_CLINIC(x.split(':', 1)[1]))
        elif x == 'VAT':
            out.append(FAQ_VAT)
        elif x == 'TABBY':
            out.append(FAQ_TABBY)
        else:
            out.append(x)
    return out


# Arabic service-department names (keys of data/services.json) -> English label for cross-department groups
SVC_DEPT = {
    'الطب العام': 'General Practice', 'الطوارئ والإسعافات': 'Emergency', 'الباطنة': 'Internal Medicine', 'الأطفال': 'Paediatrics',
    'النساء والولادة': 'Obstetrics & Gynaecology', 'العيون': 'Ophthalmology', 'الأنف والأذن والحنجرة': 'ENT', 'العظام': 'Orthopaedics',
    'الجلدية والتجميل والليزر': 'Dermatology', 'الأسنان': 'Dental', 'المختبر': 'Laboratory', 'الأشعة': 'Radiology',
    'الفحوصات الطبية للعمالة والرخص': 'Worker & Licence Medicals',
}

GROUPS = {
    'الكشف': 'Consultation', 'فحوصات سريعة': 'Quick checks', 'الإجراءات': 'Procedures', 'الحقن والمحاليل': 'Injections and IV fluids',
    'السونار': 'Ultrasound', 'وسائل منع الحمل': 'Contraception', 'فحوصات العين': 'Eye tests', 'العدسات اللاصقة': 'Contact lenses',
    'السمع': 'Hearing', 'الحقن': 'Injections', 'الجبس والتثبيت': 'Casts and splinting', 'الليزر': 'Laser',
    'البوتوكس والفيلر': 'Botox and fillers', 'النضارة والعناية بالبشرة': 'Skin glow and skincare', 'التقشير': 'Peels',
    'إجراءات جلدية': 'Skin procedures', 'الحشوات وعلاج العصب': 'Fillings and root canal treatment', 'التنظيف واللثة': 'Cleaning and gums',
    'الخلع': 'Extractions', 'أسنان الأطفال': 'Children\'s teeth', 'الأشعة السينية': 'X-rays',
    'الدم': 'Blood', 'السكر': 'Blood sugar (diabetes)', 'الكلى والأملاح': 'Kidneys and electrolytes', 'الكبد والبنكرياس': 'Liver and pancreas',
    'الدهون': 'Lipids (cholesterol)', 'الغدة الدرقية والهرمونات': 'Thyroid and hormones', 'الحمل والخصوبة': 'Pregnancy and fertility',
    'الفيتامينات والمعادن': 'Vitamins and minerals', 'الالتهابات والمناعة': 'Inflammation and immunity', 'الحساسية': 'Allergy',
    'القلب والتجلط': 'Heart and clotting', 'الفيروسات والأمراض المعدية': 'Viruses and infectious diseases',
    'المزارع والميكروبات': 'Cultures and microbiology', 'البول والبراز': 'Urine and stool', 'دلالات الأورام': 'Tumour markers',
    'فحوصات أخرى': 'Other tests', 'أشعة أخرى': 'Other imaging', 'الأشعة بالصبغة': 'Contrast X-rays',
}

# Item translations, in the SAME ORDER as data/services.json (build_en.py checks the counts).
SVC = {
    'الطب العام': {'الكشف': ['General practitioner consultation']},
    'الطوارئ والإسعافات': {
        'فحوصات سريعة': ['ECG (heart tracing)', 'Blood pressure check', 'Blood sugar check (glucometer)'],
        'الإجراءات': ['Nebuliser session', 'Ear piercing', 'Wound dressing', 'Abscess drainage and cleaning', 'Umbilical cord dressing for newborns',
                      'Nose piercing', 'Deep abscess drainage', 'Stitching of a small wound', 'Urinary catheter', 'Stitching of a deep wound',
                      'Compression bandage', 'Stitch removal', 'Foreign body removal', 'Oxygen therapy', 'Ingrown toenail removal', 'Splint',
                      'Diabetic foot dressing', 'Perianal abscess drainage', 'Stitching of a superficial wound', 'Superficial sample (biopsy)',
                      'Removal of a small superficial lump', 'Removal of a small fatty lump', 'Removal of a small breast lump or abscess',
                      'Removal of thrombosed haemorrhoids', 'Circumcision (under 1 year)', 'Circumcision (over 1 year)',
                      'Umbilical cauterisation for newborns', 'Lip piercing', 'Home visit', 'Ambulance'],
        'الحقن والمحاليل': ['Injections and IV fluids'],
    },
    'الباطنة': {'الكشف': ['Internal medicine consultation']},
    'الأطفال': {'الكشف': ['Paediatric consultation']},
    'النساء والولادة': {
        'الكشف': ['Obstetrics and gynaecology consultation'],
        'السونار': ['Early pregnancy ultrasound', 'Pregnancy ultrasound – second trimester', 'Pregnancy ultrasound – third trimester', '3D fetal ultrasound'],
        'وسائل منع الحمل': ['IUD insertion', 'IUD removal', 'Implant removal', 'Implant insertion (Implanon)', 'Removal of an IUD with missing threads',
                            'Vaginal diaphragm fitting'],
        'الإجراءات': ['Cryotherapy (freezing)', 'Cervical smear', 'Chemical cauterisation', 'Endometrial biopsy', 'Cervical polyp removal',
                      'Vaginal polyp removal', 'Bartholin\'s cyst drainage', 'Repair of an old perineal tear'],
    },
    'العيون': {
        'الكشف': ['Eye consultation'],
        'فحوصات العين': ['Eye pressure measurement', 'Computerised refraction', 'Slit-lamp examination', 'Fundus examination',
                          'Comprehensive eye examination', 'Visual acuity test', 'Refraction (with or without dilation)', 'Eye test with pupil dilation',
                          'Colour vision test', 'Squint test', 'Slit-lamp examination with dye', 'Eye angle examination', 'Eye sensitivity test',
                          'Dry eye test (Schirmer)', 'Fundus imaging with dye'],
        'الإجراءات': ['Removal of a small eyelid cyst (chalazion)', 'Eyelid abscess drainage', 'Removal of a foreign body from the cornea',
                      'Removal of more than one chalazion', 'Removal of a large chalazion', 'Eyelid cyst removal', 'Steroid injection for chalazion',
                      'Stye drainage', 'Removal of a foreign body from the conjunctiva', 'Removal of more than one oil cyst', 'Milia removal with a needle',
                      'Removal of ingrown eyelashes with forceps', 'Eyelash removal by electrolysis – one eye', 'Removal of trachoma deposits – one eye',
                      'Removal of trachoma follicles', 'Subconjunctival injection', 'Corneal scraping for a sample', 'Eye wash',
                      'Eye dressing and stitch removal', 'Stitching of a small eyelid wound', 'Stitching of a large eyelid wound', 'Eyelid stitching',
                      'Correction of an out-turned eyelid (ectropion)', 'Correction of an in-turned eyelid (entropion)', 'Pterygium removal',
                      'Biopsy of an eye growth'],
        'العدسات اللاصقة': ['Therapeutic contact lens for corneal ulcer', 'Contact lens cleaning and disinfection', 'Monthly contact lenses (pair)',
                            '3-month contact lenses (pair)', 'Weekly contact lenses (pair)', 'Training in using contact lenses'],
    },
    'الأنف والأذن والحنجرة': {
        'الكشف': ['ENT consultation'],
        'السمع': ['Hearing test', 'Tonometry test', 'Middle ear pressure test', 'Hearing and auditory nerve test'],
        'الإجراءات': ['Ear cleaning by suction', 'Ear wash – both ears', 'Outer ear abscess drainage', 'Removal of a foreign body from the ear, nose or throat',
                      'Nosebleed cauterisation', 'Front nasal packing to stop bleeding', 'Throat (laryngeal) endoscopy', 'Nosebleed cauterisation – both sides',
                      'Nasal endoscopy', 'Ear wash – one ear', 'Suction of nasal secretions', 'Removal of nasal packing', 'Mouth ulcer cauterisation – one side',
                      'Mouth ulcer cauterisation – both sides', 'Tonsil pus suction and painting', 'Removal of a foreign body from the throat',
                      'Ear medication and dressing', 'Ear cleaning and packing – one ear', 'Examination of post-nasal discharge', 'Nasal polyp removal',
                      'Peritonsillar abscess drainage', 'Cryotherapy of the nasal turbinates'],
    },
    'العظام': {
        'الكشف': ['Orthopaedic consultation'],
        'الحقن': ['Local joint injection', 'Local injection in and around the joint', 'Fluid aspiration from a large joint', 'Cyst aspiration and injection',
                  'Fluid aspiration from a medium joint', 'GO-ON joint injection (hyaluronic acid)', 'Joint injection (Arthronex)',
                  'Fluid aspiration from a small joint'],
        'الجبس والتثبيت': ['Fracture cast', 'Joint cast', 'Cast removal', 'Fracture reduction with cast', 'Fracture reduction under local anaesthetic with cast',
                           'Cylinder cast', 'Thumb cast', 'Scaphoid cast', 'Fibreglass scaphoid cast', 'U-shaped splint', 'Collarbone brace',
                           'Figure-of-eight collarbone bandage', 'Neck collar', 'Skin traction', 'Traction on a Thomas splint', 'Clubfoot correction with casts'],
        'الإجراءات': ['Radical ingrown toenail removal', 'Ganglion cyst removal', 'Brittle nail removal'],
    },
    'الجلدية والتجميل والليزر': {
        'الكشف': ['Dermatology consultation'],
        'الليزر': ['Laser hair removal – full body (without back and abdomen)', 'Laser hair removal – full body (with back and abdomen)',
                   'Laser hair removal – face', 'Laser hair removal – bikini', 'Laser hair removal – underarm', 'Beard shaping laser for men',
                   'Carbon laser', 'Laser hair removal – arm or leg', 'Underarm laser for men'],
        'البوتوكس والفيلر': ['Full-face Botox with neck', 'Botox for the forehead and around the eyes', 'Stylage filler 1 ml', 'Botox for excessive sweating',
                             'Nefertiti Botox', 'Filler 1 ml', 'Lip tinting and hydration with hyaluronic acid', 'Lip tinting, lightening and hydration (Inovial)',
                             'Gummy smile Botox', 'Radiesse filler 1 ml', 'Juvederm filler 1 ml', 'Teosyal filler 1 ml',
                             '3 ml filler + Dermapen with hyaluronic acid', '1 ml filler + under-eye brightening session',
                             '1 ml under-eye filler + 3 brightening sessions'],
        'النضارة والعناية بالبشرة': ['Eyebrow lightening', 'Hair PRP session', 'Facial glow with Dermapen and hyaluronic acid', 'Mesotherapy (injection gun)',
                                     'Face mask', 'Facial hair lightening', 'Facial glow, brightening and lifting (Inovial, RRS or Novia)',
                                     'Under-eye or knuckle brightening (Inovial)', 'Glow and treatment of acne and enlarged pores (Oscarlet)',
                                     'Facial glow – "celebrity needle" or Novia', 'Facial glow – Mesobotox', 'Skin glow and tightening (Neofound)',
                                     'Deep facial cleansing', 'Standard facial cleansing', 'Algae facial cleansing + Dermapen glow'],
        'التقشير': ['Face and neck or underarm peel (with follow-up)', 'Back or knee peel (with follow-up)', 'Acid peel – back', 'TCA chemical peel – one area'],
        'إجراءات جلدية': ['Wart cryotherapy – sensitive area', 'Wart cryotherapy', 'Electrocautery'],
    },
    'الأسنان': {
        'الكشف': ['Dental consultation'],
        'الحشوات وعلاج العصب': ['Cosmetic (composite) filling', 'Root canal treatment with filling', 'Standard filling', 'Temporary filling',
                                'Root canal treatment – single canal', 'Amalgam (silver) filling', 'Root canal treatment – multiple canals',
                                'Titanium post with filling', 'Bridge re-cementing'],
        'التنظيف واللثة': ['Scaling (tartar removal)', 'Teeth polishing', 'Gum pocket cleaning', 'Gum treatment'],
        'الخلع': ['Dental abscess drainage', 'Surgical extraction', 'Simple extraction', 'Wisdom tooth extraction', 'Impacted tooth extraction',
                  'Removal of root remnants'],
        'أسنان الأطفال': ['Baby tooth extraction', 'Pulpotomy', 'Pulpectomy'],
        'الأشعة السينية': ['Small dental X-ray', 'Panoramic dental X-ray (OPG)'],
    },
    'المختبر': {
        'الدم': ['Complete blood count (CBC)', 'Blood group', 'Haemoglobin', 'Haematocrit', 'Platelet count', 'Red blood cell count',
                 'White blood cell differential count', 'Total white blood cell count', 'Reticulocytes', 'Sickle cell test', 'G6PD enzyme',
                 'Haemoglobin electrophoresis', 'Protein electrophoresis'],
        'السكر': ['HbA1c (average blood sugar)', 'Random blood sugar', 'Fasting blood sugar', 'Blood sugar 2 hours after eating', 'Glucose tolerance curve',
                  'Insulin level', 'Insulin resistance', 'C-peptide'],
        'الكلى والأملاح': ['Creatinine', 'Uric acid', 'Urea', 'Potassium', 'Sodium', 'Uric acid in urine', 'Chloride', 'Microalbumin in urine',
                           'Calcium in urine', 'Phosphorus in urine'],
        'الكبد والبنكرياس': ['Liver enzyme ALT', 'Liver enzyme AST', 'Albumin', 'Total bilirubin', 'Direct bilirubin', 'Alkaline phosphatase',
                             'Total protein', 'Globulin', 'Albumin to globulin ratio', 'GGT enzyme', 'Amylase enzyme', 'Lipase enzyme'],
        'الدهون': ['Total cholesterol', 'Triglycerides', 'LDL (bad) cholesterol', 'HDL (good) cholesterol'],
        'الغدة الدرقية والهرمونات': ['Thyroid hormone TSH', 'Free T4', 'Free T3', 'Total T4', 'Total T3', 'Parathyroid hormone (PTH)', 'Calcitonin',
                                     'Cortisol', 'ACTH', 'Growth hormone', '17-hydroxyprogesterone'],
        'الحمل والخصوبة': ['Blood pregnancy test', 'Prolactin (milk hormone)', 'Quantitative pregnancy hormone (B-hCG)', 'FSH', 'LH', 'Semen analysis',
                           'Free testosterone', 'Cervical smear', 'Oestradiol (E2)', 'Ovarian reserve hormone (AMH)', 'Total testosterone',
                           'Urine pregnancy test', 'Oestrogen', 'Progesterone (day 21)', 'Semen culture', 'Anti-sperm antibodies', 'Anti-Rh antibodies'],
        'الفيتامينات والمعادن': ['Vitamin D', 'Calcium', 'Iron', 'Iron stores (ferritin)', 'Vitamin B12', 'Magnesium', 'Phosphorus',
                                 'Total iron-binding capacity (TIBC)', 'Folic acid', 'Vitamin B6', 'Zinc'],
        'الالتهابات والمناعة': ['C-reactive protein (CRP)', 'ESR (sedimentation rate)', 'Rheumatoid factor', 'Anti-streptolysin O (ASOT)',
                                'Anti-CCP antibodies (rheumatoid)', 'Antinuclear antibodies (ANA)', 'Immunoglobulin IgA', 'Immunoglobulin IgG',
                                'Immunoglobulin IgM'],
        'الحساسية': ['Total IgE (allergy)', 'Food allergy', 'Respiratory allergy', 'Specific IgE for food and respiratory allergy'],
        'القلب والتجلط': ['Prothrombin time (PT/INR)', 'Bleeding time', 'Clotting time', 'Partial thromboplastin time (PTT)', 'Protein C', 'Protein S',
                          'Cardiac enzyme troponin', 'Cardiac enzyme CK-MB', 'Muscle enzyme CK', 'LDH enzyme'],
        'الفيروسات والأمراض المعدية': ['Hepatitis B (HBsAg)', 'Hepatitis C', 'HIV', 'Syphilis test (RPR)', 'H. pylori (blood)', 'Syphilis test (VDRL)',
                                       'Rubella IgG', 'Typhoid (Widal)', 'H. pylori (stool)', 'Toxoplasma IgG', 'Hepatitis A', 'Brucellosis (Malta fever)',
                                       'H. pylori breath test', 'Syphilis test (TPHA)', 'Rubella IgM', 'Toxoplasma IgM', 'Hepatitis B immunity',
                                       'Hepatitis B Anti-HBc IgG', 'Hepatitis B PCR (quantitative)', 'Hepatitis B PCR (qualitative)',
                                       'Hepatitis C PCR (qualitative)', 'Hepatitis C PCR (quantitative)', 'HIV PCR (quantitative)',
                                       'Cytomegalovirus (CMV) IgG', 'Cytomegalovirus (CMV) IgM', 'Herpes IgG', 'Herpes IgM', 'Epstein-Barr virus IgM',
                                       'Epstein-Barr virus IgG', 'Chlamydia (antibodies)', 'Chlamydia IgM', 'Chlamydia IgG', 'Human papillomavirus (HPV)',
                                       'Rotavirus', 'Malaria test', 'Schistosomiasis (bilharzia)', 'Amoeba', 'Filaria'],
        'المزارع والميكروبات': ['Stool culture', 'Gram stain', 'Urine culture', 'Vaginal culture', 'Ear culture', 'Throat culture', 'Skin culture',
                                'Nasal culture', 'Vaginal culture for gonorrhoea', 'Direct nasal swab examination', 'Eye culture', 'Sputum culture',
                                'Sputum test for tuberculosis', 'Urethral swab culture', 'Blood culture', 'Fungal test (KOH)'],
        'البول والبراز': ['Complete urine analysis', 'Stool analysis', 'Occult blood in stool'],
        'دلالات الأورام': ['Total prostate marker (PSA)', 'Free prostate marker (PSA)', 'Alpha-fetoprotein marker (AFP)', 'CEA marker', 'CA-125 marker',
                           'CA 19-9 marker'],
        'فحوصات أخرى': ['Tissue examination', 'Stone analysis', 'Knee fluid analysis', 'Lactate'],
    },
    'الأشعة': {
        'السونار': ['Abdominal ultrasound', 'Pregnancy ultrasound', 'Pelvic ultrasound', 'Joint and muscle ultrasound', 'Thyroid ultrasound',
                    'Venous and arterial Doppler', 'Scrotal ultrasound', 'Transvaginal ultrasound', 'Neck Doppler', 'Breast ultrasound',
                    'Diagnostic breast ultrasound', 'Soft tissue ultrasound'],
        'الأشعة السينية': ['Chest X-ray (one view)', 'Chest X-ray (two views)', 'Sinus X-ray', 'Lumbosacral spine X-ray', 'Neck (cervical) spine X-ray',
                           'Knee X-ray', 'Upper back (thoracic) spine X-ray', 'Lower back (lumbar) spine X-ray (3 views)', 'Shoulder X-ray', 'Foot X-ray',
                           'Ankle X-ray', 'Wrist X-ray', 'Hand X-ray', 'Hip joint X-ray', 'Knee X-ray (3 views)', 'Sacroiliac joint X-ray', 'Elbow X-ray',
                           'Lower leg X-ray', 'Long bones X-ray (two views)', 'Adenoid X-ray', 'Shoulder and shoulder blade X-ray (3 views)',
                           'Skull X-ray (two views)', 'Nasal bones X-ray', 'Joint X-ray (two views)', 'Long bones X-ray (one view)',
                           'Abdominal X-ray (one view)', 'Urinary tract X-ray', 'Forearm X-ray', 'Thigh X-ray', 'Kneecap X-ray', 'Skull X-ray (one view)',
                           'Eye socket X-ray', 'Jaw X-ray (two views)', 'Lower jaw X-ray (3 views)', 'Abdominal X-ray (two views)'],
        'أشعة أخرى': ['Mammogram', 'Bone density scan'],
        'الأشعة بالصبغة': ['Contrast X-ray of the uterus and tubes', 'Contrast X-ray of the kidneys', 'Barium X-ray of the stomach',
                           'Barium X-ray of the intestines', 'Contrast X-ray of the bladder'],
    },
    'الفحوصات الطبية للعمالة والرخص': {
        'فحوصات سريعة': ['Fishing licence medical check', 'Expatriate worker medical examination – Form 6', 'Expatriate worker medical examination – Form 1',
                         'Expatriate worker medical examination – Form 3', 'Expatriate worker medical examination – Form 2',
                         'Expatriate worker medical examination – Form 4', 'Expatriate worker medical examination – Form 5'],
    },
}

# ---------------------------------------------------------------- doctors
DOCTORS_EN = {
    'dr-mahmoud': dict(name='Dr. Mahmoud Ali Mahmoud Omar', short='Dr. Mahmoud Omar', title='General Practitioner',
        hl=['General practice consultation', 'Nebuliser sessions', 'Fishing licence medical check', 'ECG'],
        bio='A general practitioner at Al Shifa Medical Complex in Yanbu. He sees adults and children for examination, diagnosis and treatment, '
            'and offers nebuliser sessions, ECG and fishing licence medical checks, with lab tests and X-rays requested inside the complex.',
        days='Saturday – Thursday', hours='Morning 9 am – 12 pm · Evening 4 – 9 pm'),
    'dr-ahmed': dict(name='Dr. Ahmed Mohamed Meiad', short='Dr. Ahmed Meiad', title='General Practitioner',
        hl=['General practice consultation', 'Nebuliser sessions', 'Injections and IV fluids', 'ECG'],
        bio='A general practitioner at Al Shifa Medical Complex in Yanbu. He sees general and urgent cases day and night from Saturday to Thursday and on Friday evenings, '
            'and offers examination and diagnosis, nebuliser sessions, injections and IV fluids, and ECG.',
        days='Every day of the week (shifts)', hours='Day and night shifts'),
    'dr-madiha': dict(name='Dr. Madiha El-Sayed Mohamed Abou El-Ela', short='Dr. Madiha Abou El-Ela', title='General Practitioner',
        hl=['General practice consultation', 'Nebuliser sessions', 'Injections and IV fluids', 'ECG'],
        bio='A general practitioner at Al Shifa Medical Complex in Yanbu, part of the 24-hour service from Saturday to Thursday. She sees general and urgent cases for adults and children, '
            'and offers examination, nebuliser sessions, injections and IV fluids, and ECG.',
        days='Every day of the week (shifts)', hours='Day and night shifts'),
    'dr-yahia': dict(name='Dr. Yahia Zakaria Mehrez', short='Dr. Yahia Zakaria', title='Internal Medicine Specialist',
        hl=['Diabetes and blood pressure follow-up', 'Thyroid and cholesterol', 'H. pylori', 'ECG', 'Abdominal ultrasound'],
        bio='An internal medicine specialist who follows up patients with diabetes, high blood pressure, thyroid conditions and cholesterol, '
            'and diagnoses digestive diseases and H. pylori, with ECG, lab tests and ultrasound inside the complex.',
        days='Saturday – Thursday', hours='Morning 9 am – 12 pm · Evening 5 – 10 pm'),
    'dr-hesham': dict(name='Dr. Mohamed Hesham Mohamed El-Deeb', short='Dr. Mohamed Hesham', title='Paediatrics Specialist',
        hl=['Paediatric consultation', 'Nebuliser sessions', 'Children\'s lab tests', 'Ear piercing'],
        bio='A paediatrics specialist who sees children for check-ups and follow-up, and treats infections and respiratory and digestive illnesses, '
            'with nebuliser sessions, children\'s lab tests and ear piercing.',
        days='Saturday – Thursday', hours='Morning 9 am – 12 pm · Evening 5 – 10 pm'),
    'dr-hadeel': dict(name='Dr. Hadeel Ahmed Mansour', short='Dr. Hadeel Mansour', title='Obstetrics and Gynaecology Specialist',
        hl=['Pregnancy follow-up with ultrasound', 'IUD insertion and removal', 'Contraceptive implant', 'Cryotherapy', 'Cervical smear'],
        bio='An obstetrics and gynaecology specialist. She follows up pregnancy with ultrasound from the early weeks, and offers IUD and implant insertion and removal, '
            'cryotherapy, cervical smears, and follow-up of hormones and delayed pregnancy.',
        days='Saturday – Thursday', hours='Morning 9 am – 12 pm · Evening 5 – 10 pm'),
    'dr-zainab': dict(name='Dr. Zainab Ibrahim Helmy', short='Dr. Zainab Ibrahim', title='Ophthalmology Specialist',
        hl=['Comprehensive eye examination', 'Eye pressure', 'Refraction (vision test)', 'Fundus examination', 'Chalazion removal'],
        bio='An ophthalmology specialist. She offers comprehensive eye examinations, refraction, eye pressure measurement, fundus and slit-lamp examination, '
            'chalazion removal, eyelid abscess drainage and removal of foreign bodies from the cornea.',
        days='Saturday – Thursday', hours='Morning 9 am – 12 pm · Evening 5 – 10 pm'),
    'dr-magdy': dict(name='Dr. Magdy El-Sayed El-Maghawry', short='Dr. Magdy El-Sayed', title='Orthopaedics Specialist',
        hl=['Joint injections', 'Joint fluid aspiration', 'Casts and splinting', 'Bone and joint X-rays'],
        bio='An orthopaedics specialist who diagnoses and treats pain in the joints, back and neck, and fractures. He offers joint injections, '
            'joint fluid aspiration, and casts and splinting, with X-rays inside the complex.',
        days='Saturday – Thursday', hours='Morning 9 am – 12 pm · Evening 5 – 10 pm'),
    'dr-suhair': dict(name='Dr. Suhair Ibrahim Safa', short='Dr. Suhair Safa', title='Dermatology Specialist',
        hl=['Dermatology consultation', 'Laser hair removal', 'Botox and fillers', 'Skin glow and peels', 'Cryotherapy'],
        bio='A dermatology specialist who treats skin and hair problems. She offers laser hair removal, Botox and fillers, skin glow and peeling sessions, '
            'carbon laser, hair PRP and cryotherapy.',
        days='Saturday – Thursday', hours='Morning 10 am – 1 pm · Evening 5 – 10 pm'),
    'dr-maryam': dict(name='Dr. Maryam Abdel-Ghaffar Mohamed', short='Dr. Maryam Abdel-Ghaffar', title='Senior Endodontics Specialist', years='10 years',
        hl=['Root canal treatment and filling', 'Root canal retreatment', 'Cosmetic fillings', 'Chronic tooth inflammation', 'Teeth with immature roots', 'Root canals in baby teeth'],
        quals=['PhD in Endodontics and Endodontic Surgery', 'Master of Endodontics'],
        exp=['Lecturer, Endodontics Department and clinics, Faculty of Dentistry, Al-Azhar University', 'Assistant lecturer, Endodontics Department and clinics, Faculty of Dentistry, Al-Azhar University',
             'Teaching assistant, Endodontics Department and clinics, Faculty of Dentistry'],
        bio='A senior dental specialist with a PhD and a master\'s degree in endodontics, who taught in the Endodontics Department at the Faculty of Dentistry, Al-Azhar University. '
            'She offers cosmetic fillings, root canal treatment for all teeth, assessment and retreatment of root canals, care for chronic tooth inflammation, '
            'revitalisation of teeth with immature roots, and root canals in baby teeth.',
        days='Saturday – Thursday', hours='2 pm – 10 pm'),
}

# relative dates of the Google reviews (content.REVIEWS)
REVIEW_WHEN = {'قبل 4 أشهر': '4 months ago', 'قبل 5 أشهر': '5 months ago', 'قبل 9 أشهر': '9 months ago',
               'قبل 11 شهرًا': '11 months ago', 'قبل سنة': 'a year ago'}

# ---------------------------------------------------------------- Arabic paths that have an English page (/en + path)
EN_URLS = (['/', '/about/', '/contact/', '/insurance/', '/faq/', '/departments/', '/doctors/', '/e-services/']
           + [f'/{s}/' for s in DEPT_ORDER]
           + [f'/doctors/{d[0]}/' for d in DOCTORS]
           # every other Arabic page has an English twin too (en_packages, en_services, en_articles, en_pages)
           + ['/offers/', '/packages/', '/articles/', '/tools/', '/corporate/', '/careers/', '/feedback/', '/privacy/']
           + [f'/packages/{k}/' for k in _PKG]
           + [f'/{s}/' for s in _SERVICES]
           + [f'/articles/{a["slug"]}/' for a in _ARTICLES])


# ---------------------------------------------------------------- doctors: updates from each doctor's own form (Dec 2026)
_DOC_EN_UPD = {
    'dr-mahmoud': dict(hl=['Urgent cases', 'Chest pain', 'Asthma attacks', 'High blood pressure', 'Renal colic', 'ECG'], years='46 years',
        quals=['Bachelor of Medicine and Surgery', 'Diploma in Cardiology (1992)'],
        bio='A general practitioner with 46 years of experience and a diploma in cardiology, working at Al Shifa since 1995. He sees urgent cases, chest pain, '
            'asthma attacks, high blood pressure and renal colic, with ECG and lab tests on site.'),
    'dr-madiha': dict(hl=['Urgent cases', 'Respiratory diseases', 'Infectious diseases', 'Chronic disease follow-up', 'Full medical check-up', 'Periodic check-ups'], years='18 years',
        quals=['Diploma in Public Health (Tropical Medicine and Infectious Diseases), Alexandria University', 'Diploma in Hospital Management, Sadat Academy, Tanta University',
               'Diploma in Infection Control in Healthcare Facilities, Tanta University'],
        bio='A general practitioner with 18 years of experience in public health and infection control. She sees general and urgent cases for adults and children in the 24-hour service (Saturday to Thursday), '
            'follows respiratory, infectious and chronic diseases, and offers full and periodic check-ups for early detection.'),
    'dr-yahia': dict(hl=['Diabetes and blood pressure', 'Liver and kidney disease', 'Gastritis and H. pylori', 'Reflux and irritable bowel', 'Anaemia and vitamin deficiency', 'Thyroid and weight'], years='13 years',
        quals=['Bachelor of Medicine and Surgery, Faculty of Medicine, Ain Shams University', 'Master of Internal Medicine, Faculty of Medicine, Ain Shams University'],
        exp=['Intern for one year, El-Demerdash Hospitals, Ain Shams University', 'General practitioner for one year, Egyptian Ministry of Health units',
             'Internal medicine resident, Ahmed Maher Teaching Hospital, Cairo (4 years)', 'Internal medicine specialist, Egyptian Ministry of Health hospitals (2017 – 2024)'],
        courses=['Basic Life Support', 'Advanced Cardiac Life Support', 'Management of poisoning'],
        bio='An internal medicine specialist with 13 years of experience and a master\'s degree in internal medicine from Ain Shams University. He follows chronic conditions such as diabetes, '
            'blood pressure, liver and kidney disease, treats digestive problems such as gastritis, H. pylori, reflux and irritable bowel, as well as anaemia and vitamin deficiency, '
            'and follows thyroid and weight problems, with lab tests and ultrasound on site.'),
    'dr-ahmed': dict(hl=['Urgent cases', 'Wound stitching and sutures', 'Chronic disease follow-up', 'Renal colic', 'Gastroenteritis'], years='over 18 years',
        quals=['Bachelor of Medicine and Surgery (2007)', 'First part of the master\'s degree, Ain Shams University'],
        exp=['ICU resident, Erfan Hospital, Yanbu (about 3 years)', 'General practitioner at Al Shifa Medical Complex for 9 years', 'Company doctor, Fuchs (2020)'],
        courses=['Basic Life Support (BLS)', 'Advanced Life Support (ALS)'],
        bio='A general practitioner with over 18 years of experience, who graduated in medicine and surgery in 2007 and has worked in hospitals and medical centres in Yanbu for 12 years, '
            '9 of them at Al Shifa. He sees urgent cases, stitches wounds, follows chronic diseases, and treats acute renal colic and gastroenteritis.'),
    'dr-hesham': dict(hl=['Growth, weight and height follow-up', 'Newborn and infant follow-up', 'Cough, allergy, asthma and wheezing', 'Food and skin allergy',
                          'Short stature and delayed growth', 'Bedwetting', 'Diarrhoea, constipation and recurrent tummy pain', 'Lab tests and follow-up'], years='over 35 years',
        quals=['MBBCh – Alexandria University (1984)', 'Master of Paediatrics – Alexandria University (1990)', 'British Fellowship in Paediatrics – Royal College, London (2011)'],
        bio='A paediatrics specialist with over 35 years of experience in child health, holding a master\'s degree in paediatrics from Alexandria University and the British Fellowship. '
            'He diagnoses and treats acute and chronic illness in children and follows growth, development and nutrition, with a special focus on chest allergy, asthma, short stature and bedwetting.'),
    'dr-zainab': dict(name='Dr. Zainab Ibrahim Helmy', title='Ophthalmology Specialist', years='since 2004',
        hl=['Children\'s eye tests and squint', 'Computerised eye test', 'Retina checks for diabetes and blood pressure', 'Cataract and glaucoma', 'Allergy, dry eye and eyelid inflammation',
            'Corneal inflammation and foreign bodies', 'Eyelid cyst removal'],
        quals=['Bachelor of Medicine and Surgery, Ain Shams University (2004)', 'Master of Ophthalmology, Ain Shams University (2008)'],
        bio='An ophthalmology specialist with a master\'s degree from Ain Shams University, who worked at the International Eye Hospital and Rod El-Farag Ophthalmic Hospital. She focuses on '
            'children\'s eye tests and squint, cataract and glaucoma follow-up, retina checks for diabetes and blood pressure, and allergy, dry eye and eyelid problems.'),
    'dr-hadeel': dict(years='24 years', member='Member of the Egyptian Fellowship of Obstetrics, Gynaecology and Gynaecological Endoscopic Surgery',
        hl=['Normal and high-risk pregnancy follow-up', 'Gynaecological ultrasound and foetal age', 'IUD insertion and removal', 'Pap smear', 'Ovarian cysts',
            'Menstrual disorders', 'Ovulation tracking and contraception', 'Recurrent vaginal infections', 'Early screening for uterine and breast tumours', 'Gynaecological cosmetic care'],
        quals=['Egyptian Fellowship in Obstetrics, Gynaecology, Endoscopy and Infertility, Kasr Al-Ainy, Cairo', 'Master of Obstetrics, Gynaecology and Infertility', 'Bachelor of Medicine and Surgery'],
        exp=['Consultant obstetrician and gynaecologist in Cairo hospitals', 'Normal and high-risk pregnancy follow-up before and after delivery',
             'Normal and caesarean deliveries, including repeat caesareans', 'Gynaecological surgery, including hysterectomy, fibroids, vaginal repair and ectopic pregnancy',
             'Gynaecological laparoscopy and diagnostic procedures', 'Delayed fertility and ultrasound, including transvaginal scans'],
        courses=['Intensive course in 3D and 4D ultrasound', 'Diploma in hospital management', 'Course in gynaecological laparoscopic surgery'],
        bio='Holder of the Egyptian Fellowship in Obstetrics, Gynaecology, Endoscopy and Infertility, she served as a consultant in Cairo hospitals and has 24 years of experience. '
            'She follows normal and high-risk pregnancies and offers ultrasound, IUD insertion and removal, Pap smears, and care for menstrual disorders and ovarian cysts, '
            'with careful diagnosis and clear communication with her patients.'),
    'dr-magdy': dict(hl=['Knee and joint osteoarthritis', 'Injuries and bone disease', 'Hyaluronic acid injections', 'PRP injections', 'Fracture reduction', 'Minor procedures'], years='40 years',
        quals=['Bachelor of Medicine and Surgery, Ain Shams University (1979)', 'Master of Orthopaedics and Trauma, Cairo University (1987)'],
        bio='An orthopaedic specialist with 40 years of experience and a master\'s degree in orthopaedics and trauma from Cairo University. He treats osteoarthritis, injuries and bone disease '
            'with hyaluronic acid and PRP injections, and offers fracture reduction and minor procedures, with X-ray on site.'),
    'dr-suhair': dict(title='Dermatology and Laser Registrar', years='over 30 years',
        hl=['Laser', 'Filler', 'Collagen stimulators', 'Skin glow', 'Peeling', 'Skin bleaching', 'Cryotherapy', 'Injection gun'],
        quals=['Master of Dermatology and Venereology, Al-Azhar University', 'Diploma in Laser, Cairo University'],
        bio='A dermatologist with a master\'s degree in dermatology from Al-Azhar University and a laser diploma from Cairo University, with over 30 years of experience. She offers laser, '
            'filler, collagen stimulators, skin glow, peeling and bleaching sessions, cryotherapy and gun injections.'),
}
for _k, _v in _DOC_EN_UPD.items():
    DOCTORS_EN[_k].update(_v)
DOCTORS_EN['dr-ghoneimy'] = dict(name='Dr. Mohamed Abdel-Rahman El-Ghoneimy', short='Dr. Mohamed El-Ghoneimy', title='Diagnostic Radiology Registrar', years='25 years',
    hl=['Ultrasound for all body parts', 'Plain X-ray', 'Colour Doppler for veins and arteries', 'Joint and muscle ultrasound', 'Glands and lymph nodes', 'Residency medical X-ray'],
    quals=['Bachelor of Medicine and Surgery, Zagazig University', 'Master of Diagnostic Radiology, Zagazig University'],
    bio='A diagnostic radiology registrar with 25 years of experience and a master\'s degree from Zagazig University, who worked at Al Dar Hospital and Al Hayat National Hospital in Madinah. '
        'He performs ultrasound and plain X-ray for all body parts, colour Doppler, and joint, muscle and gland scans, and writes the radiology reports.',
    days='As per the radiology schedule', hours='Contact us to confirm')
DOCTORS_EN['dr-fathy'] = dict(name='Dr. Fathy Ibrahim Abou El-Fotouh', short='Dr. Fathy Abou El-Fotouh', title='Medical Laboratory Registrar', years='30 years',
    hl=['All types of medical tests', 'Blood diseases', 'Immunology'],
    quals=['Bachelor of Medicine and Surgery, Zagazig University (1991)', 'Master of Clinical Pathology and Medical Laboratories (Haematology and Immunology), Zagazig University (2001)'],
    bio='A medical laboratory registrar with 30 years of experience and a master\'s degree in clinical pathology and medical laboratories (haematology and immunology) from Zagazig University. '
        'He works across all types of medical tests, blood diseases and immunology.',
    days='As per the laboratory schedule', hours='Contact us to confirm')
DOCTORS_EN['dr-diaa'] = dict(name='Dr. Diaa Nabih Abdullah Abdel-Samee', short='Dr. Diaa Nabih', title='ENT Surgery Specialist', years='22 years',
    hl=['Acute and chronic sinusitis', 'Dizziness and loss of balance', 'Snoring and sleep apnoea', 'Hearing loss', 'Loss of smell and taste',
        'Hearing and ear pressure tests', 'Ear washing and suction', 'Nose, ear and throat endoscopy', 'Foreign body removal from the nose and ear', 'Nosebleed cauterisation'],
    quals=['Bachelor of Medicine and Surgery, Cairo University', 'Higher Diploma in Ear, Nose and Throat Surgery'],
    exp=['Cairo University Hospitals', 'General Organisation for Teaching Hospitals, Egypt', '14 years of practice in Saudi Arabia'],
    bio='A specialist in ear, nose, throat, head and neck surgery with 22 years of experience, 14 of them in Saudi Arabia. He holds a Bachelor of Medicine and Surgery from Cairo University '
        'and a higher diploma in ENT surgery, and worked at Cairo University Hospitals and the teaching hospitals in Egypt. He diagnoses and treats acute and chronic sinusitis, '
        'dizziness and loss of balance, snoring and sleep apnoea, and hearing, smell and taste loss, and offers hearing and ear pressure tests, ear washing and suction, '
        'nose, ear and throat endoscopy, and nosebleed cauterisation.',
    days='Saturday – Thursday', hours='Morning 9 am – 12 pm · Evening 5 – 10 pm')
