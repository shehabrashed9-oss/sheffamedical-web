# English versions of the patient-education articles in articles.py (same slugs, doctors, read times and structure).
# Built under /en/articles/ by build() below; build_en is imported lazily inside build().
ARTICLES_EN = [
    dict(slug='fever-adults', doc='dr-mahmoud',
         title='Fever in adults: when rest is enough and when to go to A&E',
         desc='A simple guide to fever in adults: when a temperature counts as high, how to look after yourself at home, and which signs mean going to A&E without delay.',
         read=5,
         body='''<p>Fever is not an illness in itself. It is a sign that the immune system is dealing with something inside the body, most often an infection. Most bouts of fever in adults pass safely with rest and fluids, but some of the signs that come with it call for an urgent medical assessment.</p>
<h2>What is a fever and why does it happen?</h2>
<p>Normal body temperature varies from person to person, and it changes during the day and with the way it is measured. Doctors usually consider a reading of <strong>38°C or higher</strong> to mean a fever. You may feel hot, or have chills and shivering, even if the reading is slightly lower than that.</p>
<p>Among its most common causes:</p>
<ul>
<li>Viral infections such as flu and colds.</li>
<li>Bacterial infections, such as urinary tract infections or skin infections.</li>
<li>Stomach and bowel infections (gastroenteritis).</li>
<li>A reaction to some medicines or vaccines.</li>
<li>Less common causes such as autoimmune diseases and some tumours.</li>
</ul>
<h2>Does a temperature always need to be brought down?</h2>
<p>Not necessarily. A raised temperature is part of the way the body fights infection, and a mild fever often needs no medicine if you feel relatively well. The aim of treatment is to ease discomfort and help you rest, sleep and drink fluids, not to reach a particular number on the thermometer. So keep an eye on how you are overall: can you eat and drink? Are you getting better day by day? These questions give you a clearer picture than the reading alone.</p>
<h2>Looking after yourself at home</h2>
<p>If the fever is mild and you feel able to drink fluids and move about, the following simple measures are usually enough:</p>
<ul>
<li><strong>Rest:</strong> take it easy, stay at home as much as possible, and limit contact with other people until the temperature settles.</li>
<li><strong>Fluids:</strong> drink plenty of water; pale, clear urine is a good sign that your body is getting enough.</li>
<li><strong>Gentle cooling:</strong> a lukewarm bath can help, but avoid very cold water.</li>
<li><strong>Fever-reducing medicines:</strong> if the temperature is uncomfortable, there are medicines available without a prescription. Use them according to the instructions on the pack or after asking a pharmacist, especially if you take other medicines or have a long-term condition.</li>
</ul>
<p>A fever caused by a simple infection usually lasts a few days and then gradually starts to improve.</p>
<h2>When to see a doctor</h2>
<p>Book an appointment with a doctor soon in the following cases:</p>
<ul>
<li>The fever lasts more than a few days without improving.</li>
<li>The temperature rises or you get worse despite home care.</li>
<li>The temperature climbs to high levels or is hard to bring down.</li>
<li>Other symptoms appear, such as pain when passing urine, a persistent cough, or ear or throat pain.</li>
</ul>
<h2>When to go to A&amp;E straight away</h2>
<p>Go to the nearest emergency department without waiting if the fever comes with any of the following:</p>
<ul>
<li>A stiff neck or an unusually severe headache.</li>
<li>Marked sensitivity to light.</li>
<li>Confusion, a change in behaviour or speech, or difficulty waking up and severe drowsiness.</li>
<li>A rash of small spots that look like bleeding under the skin.</li>
<li>Difficulty breathing.</li>
<li>Seizures (fits).</li>
<li>Severe abdominal pain or repeated vomiting.</li>
</ul>
<h2>People who need extra caution</h2>
<p>A moderate fever can be more serious for some people, so it is advisable to seek medical advice early if the person with the fever:</p>
<ul>
<li>Has a heart or lung condition.</li>
<li>Is elderly or has memory problems.</li>
<li>Has a weakened immune system because of an illness or a treatment.</li>
</ul>
<p>Remember that a fever is a message from your body, and paying attention to the symptoms that come with it matters more than the temperature reading alone.</p>''',
         sources=[('NHS – High temperature (fever) in adults', 'https://www.nhs.uk/conditions/fever-in-adults/'),
                  ('Cleveland Clinic – Fever', 'https://my.clevelandclinic.org/health/symptoms/10880-fever')]),

    dict(slug='flu-vs-cold', doc='dr-ahmed',
         title='Flu or a cold? Differences, treatment and when to see a doctor',
         desc='How do you tell flu from a cold? Learn the typical symptoms of each, how to look after yourself at home, and the signs that call for a doctor or A&E.',
         read=5,
         body='''<p>Flu and colds are alike in that both are viral infections of the respiratory tract, but they differ in how quickly symptoms appear and how severe they are. Knowing the difference helps you choose the right care and know when you need a doctor.</p>
<h2>What is the difference between flu and a cold?</h2>
<p><strong>A cold</strong> comes on gradually over two or three days, centres on the nose and throat, and most people can carry on with their day almost normally. <strong>Flu</strong>, on the other hand, comes on suddenly within hours, affects the whole body, and can leave you exhausted and unable to do your usual activities.</p>
<ul>
<li><strong>Temperature:</strong> rare or mild with a cold, common with flu.</li>
<li><strong>Body aches and chills:</strong> mild or absent with a cold, clear and sometimes severe with flu.</li>
<li><strong>Tiredness:</strong> slight with a cold, marked with flu.</li>
<li><strong>Sneezing and a blocked nose:</strong> among the main signs of a cold, less prominent with flu.</li>
<li><strong>Headache:</strong> uncommon with a cold, common with flu.</li>
<li><strong>Cough and chest discomfort:</strong> mild to moderate with a cold, possibly severe with flu.</li>
</ul>
<p>Children with flu may have extra symptoms such as ear pain, vomiting and diarrhoea, or being unusually inactive. It is also worth noting that a person with flu is most likely to pass on the infection in the first days of the illness, so staying at home during this time protects family members and colleagues, especially older people and those with long-term conditions.</p>
<h2>Care at home</h2>
<p>In most cases the body recovers on its own, helped by the following steps:</p>
<ul>
<li>Rest and plenty of sleep.</li>
<li>Drinking plenty of fluids to avoid dehydration.</li>
<li>Gargling with warm water and a little salt, or a warm drink with lemon and honey to soothe the throat, but do not give honey to babies under one year old.</li>
<li>Breathing in steam from a warm bath to ease a blocked nose.</li>
<li>Over-the-counter fever and pain medicines can be used after asking a pharmacist, taking care not to combine more than one medicine containing the same ingredient.</li>
</ul>
<p>It is important to know that <strong>antibiotics do not treat viruses</strong>, so they are of no use for colds or flu unless a doctor finds a bacterial infection.</p>
<h2>Prevention and limiting the spread</h2>
<ul>
<li>Wash your hands with soap and water often.</li>
<li>Cover your mouth and nose with a tissue when you cough or sneeze, or use your elbow, and throw tissues away straight away.</li>
<li>Stay at home if you have a temperature or cannot do your usual activities.</li>
<li>Talk to your doctor about the seasonal flu vaccine, especially if you are in a group at higher risk of complications.</li>
</ul>
<h2>When to see a doctor</h2>
<p>Make sure you see a doctor if:</p>
<ul>
<li>You are 65 or older, or you are pregnant or have recently given birth.</li>
<li>You have a long-term condition such as diabetes or heart, lung or kidney disease, or you have a weakened immune system.</li>
<li>The temperature lasts more than three days, or the symptoms have not improved after a week to ten days.</li>
<li>The cough lasts more than three weeks.</li>
<li>The temperature or cough got better and then came back worse.</li>
</ul>
<h2>When to go to A&amp;E straight away</h2>
<ul>
<li>Difficulty breathing or severe breathlessness that stops you finishing sentences.</li>
<li>Persistent pain or pressure in the chest or abdomen.</li>
<li>Persistent dizziness, confusion or difficulty waking up.</li>
<li>Seizures (fits).</li>
<li>Not passing urine, or clear signs of dehydration.</li>
<li>Severe weakness or being unsteady on your feet.</li>
<li>Coughing up blood.</li>
</ul>''',
         sources=[('NHS – Flu', 'https://www.nhs.uk/conditions/flu/'),
                  ('NHS – Common cold', 'https://www.nhs.uk/conditions/common-cold/'),
                  ('CDC – Signs and Symptoms of Flu', 'https://www.cdc.gov/flu/signs-symptoms/index.html')]),

    dict(slug='high-blood-pressure', doc='dr-madiha',
         title='High blood pressure: symptoms, home readings and follow-up',
         desc='High blood pressure often has no symptoms. Learn how to measure it correctly at home, what the readings mean, lifestyle changes, and the signs that need A&E.',
         read=6,
         body='''<p>High blood pressure is one of the most common long-term conditions, and its danger lies in the fact that it can go on for years without the person feeling it. Regular measurement is the only way to detect it early and bring it under control before it affects the heart, brain and kidneys.</p>
<h2>Does high blood pressure have symptoms?</h2>
<p>In most cases <strong>there are no symptoms at all</strong>. Rarely, it causes a headache, blurred vision or chest pain, which is why you cannot rely on how you feel to know your blood pressure. It is advisable to have it measured regularly, especially after the age of forty or if you have risk factors.</p>
<p><strong>Factors that make it more likely:</strong></p>
<ul>
<li>Eating a lot of salt and not enough vegetables and fruit.</li>
<li>Low physical activity and being overweight.</li>
<li>Smoking in all its forms.</li>
<li>Having diabetes.</li>
<li>Getting older and a family history of the condition.</li>
<li>Chronic stress and some medicines.</li>
</ul>
<h2>Why treat blood pressure even if you feel nothing?</h2>
<p>High blood pressure puts constant strain on the walls of the blood vessels, and over time it affects vital organs such as the heart, brain, kidneys and eyes. Left untreated, it raises the risk of heart attacks, stroke, heart failure and kidney disease, and it is also linked to memory problems caused by blood-vessel disease (vascular dementia). So no symptoms does not mean no harm, and controlling your blood pressure is a real investment in your long-term health.</p>
<h2>How to measure your blood pressure at home correctly</h2>
<p>Home measurement gives a more accurate picture of your blood pressure in daily life, provided it is done the right way:</p>
<ul>
<li>Use an automatic monitor with a cuff that goes around your <strong>upper arm</strong>, as wrist and finger monitors are less accurate, and make sure the cuff size fits your arm.</li>
<li>Avoid smoking, stimulants such as coffee, and exercise for half an hour before measuring, and empty your bladder.</li>
<li>Sit quietly for at least five minutes before measuring, with your back supported and your feet on the floor.</li>
<li>Put the cuff directly on your skin, with your arm resting on a flat surface at the level of your heart.</li>
<li>Do not talk or use your phone while measuring.</li>
<li>Take two readings a minute apart, write them down, and try to measure at the same time each day.</li>
<li>Bring the monitor with you to the doctor to check its accuracy and the way you use it.</li>
</ul>
<h2>What do the readings mean?</h2>
<p>A reading is made up of two numbers: the upper (systolic) and the lower (diastolic). A clinic reading of <strong>140/90 or higher</strong>, or a home reading of <strong>135/85 or higher</strong>, usually points to high blood pressure. Because blood pressure changes during the day, the condition is not diagnosed from a single reading but from several readings taken at different times.</p>
<h2>Follow-up and lifestyle changes</h2>
<p>Even a small drop in blood pressure lowers the risk of complications. Among the most important steps:</p>
<ul>
<li>Cutting down on salt in food and watching out for processed foods.</li>
<li>Regular physical activity, such as walking on most days of the week.</li>
<li>Losing excess weight.</li>
<li>Stopping smoking and cutting down on stimulants.</li>
<li>Managing stress and getting enough sleep.</li>
<li>Taking the medicines your doctor prescribes, not stopping them without asking your doctor, and attending follow-up appointments.</li>
</ul>
<h2>When to go to A&amp;E straight away</h2>
<p>If a reading is very high and comes with any of the following symptoms, go to A&amp;E without delay and do not drive yourself:</p>
<ul>
<li>Sudden or persistent chest pain, or pain spreading to the arm, neck, jaw or back.</li>
<li>Sweating, nausea or dizziness with chest pain.</li>
<li>Shortness of breath.</li>
<li>A sudden change in vision.</li>
</ul>
<p>See a doctor soon if you have repeated headaches or blurred vision, or chest pain that comes and goes.</p>''',
         sources=[('NHS – High blood pressure (hypertension)', 'https://www.nhs.uk/conditions/high-blood-pressure-hypertension/'),
                  ('CDC – About High Blood Pressure', 'https://www.cdc.gov/high-blood-pressure/about/index.html'),
                  ('American Heart Association – Monitoring Your Blood Pressure at Home', 'https://www.heart.org/en/health-topics/high-blood-pressure/understanding-blood-pressure-readings/monitoring-your-blood-pressure-at-home')]),

    dict(slug='type-2-diabetes', doc='dr-yahia',
         title='Type 2 diabetes: signs, tests and follow-up',
         desc='Learn the signs of type 2 diabetes, the tests used to diagnose it such as HbA1c and fasting blood sugar, and why regular follow-up helps prevent complications.',
         read=6,
         body='''<p>This form of diabetes is a condition in which the body cannot use insulin efficiently or does not make enough of it, so the level of sugar in the blood rises. It usually develops slowly over years and may go unnoticed, which is why early testing plays a central role.</p>
<h2>Signs that may appear</h2>
<p>There may be no symptoms at first, and when they do appear they are usually gradual. They include:</p>
<ul>
<li>Intense thirst and passing urine often.</li>
<li>Constant hunger and tiredness.</li>
<li>Blurred vision.</li>
<li>Cuts and sores that are slow to heal.</li>
<li>Numbness or tingling in the hands or feet.</li>
<li>Dry skin, or losing weight for no obvious reason.</li>
<li>Repeated fungal infections, or urinary tract infections in women.</li>
</ul>
<h2>Who is most at risk?</h2>
<ul>
<li>People with prediabetes or who are overweight.</li>
<li>People over the age of forty-five.</li>
<li>People who have a parent, brother or sister with diabetes.</li>
<li>People who are not very physically active.</li>
<li>Women who have had gestational diabetes in the past.</li>
<li>People with fatty liver disease.</li>
</ul>
<h2>Tests used for diagnosis</h2>
<p>Diagnosis is based on a simple blood test. The best-known tests are:</p>
<ul>
<li><strong>HbA1c (glycated haemoglobin):</strong> reflects your average blood sugar over the past two or three months. A level of 6.5% or higher points to diabetes, and a level between 5.7% and 6.4% points to prediabetes.</li>
<li><strong>Fasting blood sugar:</strong> measured after fasting overnight; a reading of 126 mg/dL or higher points to diabetes.</li>
<li><strong>Glucose tolerance test:</strong> blood sugar is measured before drinking a sugary solution and two hours after.</li>
<li><strong>Random blood sugar:</strong> taken at any time without fasting, and used especially when there are clear symptoms.</li>
</ul>
<p>If you had a test at a pharmacy or an awareness campaign and the result was high, see a doctor to confirm it, as the test may need to be repeated.</p>
<h2>Follow-up and living with diabetes</h2>
<p>It is a long-term condition that needs ongoing management, but good follow-up greatly reduces complications:</p>
<ul>
<li><strong>Healthy eating:</strong> focus on non-starchy vegetables, lean proteins and complex carbohydrates; a meal plan made with a dietitian helps.</li>
<li><strong>Physical activity:</strong> on a regular basis, after asking your doctor before you start, especially if you use insulin.</li>
<li><strong>Medicines:</strong> your doctor may prescribe tablets, injections or insulin depending on your condition.</li>
<li><strong>Monitoring your blood sugar:</strong> ask your doctor how often to measure it and what your target level is.</li>
<li><strong>Regular check-ups:</strong> checking the eyes, feet, kidneys, teeth and heart, because diabetes can affect them over time.</li>
</ul>
<p>This follow-up matters because high blood sugar over long periods can lead to complications, including:</p>
<ul>
<li>Heart and blood-vessel disease and stroke.</li>
<li>Diabetic retinopathy and vision problems.</li>
<li>Kidney damage.</li>
<li>Nerve damage, especially in the feet, with a risk of ulcers.</li>
<li>Gum and tooth problems.</li>
</ul>
<p>The good news is that prediabetes is a real opportunity, as diabetes can be delayed or prevented by losing weight, eating healthily and moving regularly.</p>
<h2>When to see a doctor</h2>
<ul>
<li>If any of the signs above appear, or you have risk factors even without symptoms, to get tested.</li>
<li>If you have a wound on your foot that does not heal, or a change in its colour.</li>
<li>If you have blurred vision or increasing numbness in your hands or feet.</li>
</ul>
<h2>When to go to A&amp;E straight away</h2>
<ul>
<li>Intense thirst with clear dehydration, passing urine often, and a large, persistent rise in blood sugar readings.</li>
<li>Confusion, severe drowsiness or difficulty waking up.</li>
<li>Chest pain, sudden weakness on one side of the body, or difficulty speaking.</li>
</ul>''',
         sources=[('CDC – About Type 2 Diabetes', 'https://www.cdc.gov/diabetes/about/about-type-2-diabetes.html'),
                  ('CDC – Diabetes Testing', 'https://www.cdc.gov/diabetes/diabetes-testing/index.html'),
                  ('Cleveland Clinic – Type 2 Diabetes', 'https://my.clevelandclinic.org/health/diseases/21501-type-2-diabetes')]),

    dict(slug='fever-children', doc='dr-hesham',
         title='Fever in children: how to measure it and when to worry',
         desc='A guide for parents on fever in children: the right way to measure it by age, how to care for your child at home, and the signs that need a doctor or A&E now.',
         read=6,
         body='''<p>A high temperature in a child is one of the things that worries parents most, even though it is usually a sign that the body is fighting a minor infection. What matters is measuring the temperature correctly, watching the child's general condition, and knowing the signs that cannot wait.</p>
<h2>When does a child have a fever?</h2>
<p>A temperature of <strong>38°C or higher</strong> counts as a fever in children. But the number alone is not enough to judge how serious things are: how active the child is, whether they are eating and drinking, their colour and their breathing matter just as much.</p>
<h2>How to take your child's temperature</h2>
<p>Use a digital thermometer and avoid mercury thermometers. The right method depends on age:</p>
<ul>
<li><strong>Under the arm:</strong> suitable for all ages and easy. Put the tip of the thermometer high in the armpit and hold the child's arm against their body until the thermometer beeps. It is a good method for a quick check but less accurate.</li>
<li><strong>Rectal:</strong> the most accurate for babies, especially under three months, and it needs gentleness and care.</li>
<li><strong>Ear:</strong> usually suitable from six months of age upwards.</li>
<li><strong>Forehead:</strong> can be used at any age, bearing in mind that direct sun or cold air can affect the reading.</li>
<li><strong>Mouth:</strong> usually suitable from four years of age, half an hour after a hot or cold drink.</li>
</ul>
<p>Wait a few minutes before measuring if the child has just come out of the bath or has been wrapped in a heavy blanket, and clean the thermometer before and after each use.</p>
<h2>Caring for your child at home</h2>
<ul>
<li>Keep offering fluids, and carry on breastfeeding as usual.</li>
<li>Offer food if they want it, without forcing them.</li>
<li>Do not pile on blankets or undress them completely, and there is no need to sponge them with cold water.</li>
<li>Check on them regularly, including during the night, and watch for signs of dehydration.</li>
<li>A fever medicine suited to the child's age and weight can be used if they are uncomfortable, after reading the pack or asking a pharmacist or doctor. Do not give aspirin to children.</li>
<li>Do not alternate between two different fever medicines unless a doctor advises you to.</li>
</ul>
<p>If your child is active, playing and drinking well despite the temperature, this is usually a reassuring sign. If they are listless or clearly not themselves, trust your instincts and seek medical advice even if the temperature is not very high.</p>
<h2>When to see a doctor</h2>
<p>Seek medical advice as soon as possible if:</p>
<ul>
<li>Your child is <strong>under three months old</strong> and has a temperature of 38°C or higher.</li>
<li>Your child is between three and six months old and has a temperature of 39°C or higher.</li>
<li>The fever has lasted five days or more.</li>
<li>A rash or other worrying symptoms appear with the temperature.</li>
<li>Your child refuses to eat or is not their usual self and you are worried about them.</li>
<li>There are signs of dehydration, such as fewer wet nappies, sunken eyes, or crying without tears.</li>
<li>The temperature keeps rising to 40°C or higher, or does not come down despite fever medicine.</li>
</ul>
<h2>When to go to A&amp;E straight away</h2>
<p>Go to A&amp;E without delay if you notice any of the following:</p>
<ul>
<li>A stiff neck or severe discomfort with light.</li>
<li>A rash that does not fade when you press a clear glass against it.</li>
<li>A febrile seizure (fit) for the first time.</li>
<li>Skin, lips or tongue that are blue, grey, very pale or blotchy.</li>
<li>Unusually cold hands and feet.</li>
<li>Severe drowsiness and being hard to wake, or severe irritability that will not settle, or confusion.</li>
<li>Difficulty breathing, such as grunting, the skin pulling in between the ribs, or breathing very fast.</li>
<li>Not responding normally, or refusing feeds completely.</li>
</ul>''',
         sources=[('NHS – Fever in children', 'https://www.nhs.uk/conditions/fever-in-children/'),
                  ('HealthyChildren.org (American Academy of Pediatrics) – How to Take a Child\'s Temperature', 'https://www.healthychildren.org/English/health-issues/conditions/fever/Pages/How-to-Take-a-Childs-Temperature.aspx')]),

    dict(slug='pregnancy-follow-up', doc='dr-hadeel',
         title='Pregnancy follow-up: visits and tests at each stage',
         desc='What happens at antenatal visits? A stage-by-stage guide to routine checks, scans and blood tests, and the signs that mean seeing your doctor at once.',
         read=6,
         body='''<p>Regular antenatal follow-up helps make sure the mother is healthy and the baby is growing well, and it picks up any problem early so it can be dealt with in time. The schedule of visits varies from woman to woman depending on her health and her pregnancy, but there is a general framework for what happens at each stage, and your doctor will set the appointments that suit you best.</p>
<h2>The first visit</h2>
<p>It is best to start follow-up early, usually in the first weeks of pregnancy. This visit usually includes:</p>
<ul>
<li>Questions about the date of your last period, previous pregnancies, long-term conditions and medicines.</li>
<li>A talk about lifestyle, nutrition and emotional wellbeing.</li>
<li>Measuring blood pressure and testing urine.</li>
<li>Blood tests including blood group, and others your doctor considers appropriate.</li>
</ul>
<h2>The first trimester: up to about week 14</h2>
<ul>
<li><strong>Dating scan:</strong> usually done between weeks 11 and 14 to confirm the expected due date, check the baby's growth and find out whether it is a twin pregnancy.</li>
<li>An optional screening test for some chromosomal conditions may be offered during this period, and your doctor will explain its benefits and limits.</li>
</ul>
<h2>The second trimester: weeks 14 to 27</h2>
<ul>
<li><strong>Detailed (anomaly) scan:</strong> usually done between weeks 18 and 21 to check how the baby's organs are developing.</li>
<li><strong>Gestational diabetes test:</strong> usually done between weeks 24 and 28, especially for women with risk factors.</li>
<li>From about week 25, the size of the bump is measured to follow the baby's growth, and you are asked about the baby's movements.</li>
</ul>
<h2>The third trimester: week 28 until birth</h2>
<p>Visits become more frequent at this stage and include:</p>
<ul>
<li>A blood test around week 28 to check your general health and iron level.</li>
<li>Follow-up for mothers with a rhesus-negative blood group, who may be offered a preventive treatment if the baby is at risk of blood group incompatibility.</li>
<li>Checking the baby's position from about week 36.</li>
<li>A talk about the signs that labour is starting, your birth plan, and what can be done if the pregnancy goes beyond week 40.</li>
</ul>
<p><strong>Checks repeated at almost every visit, whatever the stage of pregnancy:</strong></p>
<ul>
<li><strong>Blood pressure:</strong> to detect high blood pressure or pre-eclampsia early.</li>
<li><strong>Urine test:</strong> to detect infections and signs of pre-eclampsia.</li>
<li><strong>Questions about your emotional wellbeing:</strong> mental health is an essential part of pregnancy care.</li>
<li>Reviewing and discussing the results of earlier tests.</li>
</ul>
<h2>How to get the most from your follow-up visits</h2>
<p>A follow-up visit is a chance for a conversation, not just a quick check. To get the most out of it:</p>
<ul>
<li>Write down your questions before the appointment so you do not forget anything.</li>
<li>Bring a list of all the medicines and supplements you take, and do not start any new medicine without advice.</li>
<li>Tell your doctor about any long-term conditions or complications in a previous pregnancy, as you may need extra visits or tests.</li>
<li>Talk openly about your mood, sleep and worries; these matter to the care team.</li>
<li>Get to know your baby's usual pattern of movements in the last months, so you notice any change quickly.</li>
</ul>
<h2>When to see your doctor or go to A&amp;E straight away</h2>
<p>Do not wait for your next appointment if any of the following happens:</p>
<ul>
<li>Vaginal bleeding.</li>
<li>Severe or persistent abdominal pain.</li>
<li>A severe headache with blurred vision, or sudden swelling of the face or hands.</li>
<li>Fluid leaking from the vagina.</li>
<li>The baby moving less, or a change in the pattern of movements once they have become regular.</li>
<li>A high temperature, or persistent vomiting that stops you eating and drinking.</li>
</ul>
<p>Keep a record of your appointments and test results, and do not hesitate to ask any question during the visit.</p>''',
         sources=[('NHS – Your antenatal appointments', 'https://www.nhs.uk/pregnancy/your-pregnancy-care/your-antenatal-appointments/'),
                  ('NHS – Antenatal checks and tests', 'https://www.nhs.uk/pregnancy/your-pregnancy-care/antenatal-checks-and-tests/')]),

    dict(slug='dry-eye-screens', doc='dr-zainab',
         title='Dry eyes and screen eye strain',
         desc='Burning, redness or blurring after hours at a screen? Dry eye and screen strain symptoms, tips such as the 20-20-20 rule, and when to see an eye doctor.',
         read=5,
         body='''<p>Screens have become part of our day at work, at school and at leisure, and with them complaints of dry and tired eyes have grown. The good news is that simple changes to your habits and your workspace can ease these symptoms noticeably.</p>
<h2>Why do eyes get tired in front of screens?</h2>
<p>When you concentrate on a screen, <strong>you blink much less</strong>, so the tear film that covers the surface of the eye evaporates and the eye dries out. The eye also works constantly to refocus on digital text, and this is made worse by glare, poor contrast between text and background, the wrong viewing distance and bad lighting.</p>
<h2>Common symptoms</h2>
<ul>
<li>Burning or stinging in the eye, or a feeling that something is in it.</li>
<li>Red eyes.</li>
<li>Blurred vision and difficulty focusing.</li>
<li>Sensitivity to light.</li>
<li>Pain behind the eyes and headache.</li>
<li>Stiffness or pain in the neck, shoulders and back.</li>
</ul>
<p><strong>Who is more prone to dry eye?</strong> The problem is more likely in the following groups:</p>
<ul>
<li>People who spend hours at a time in front of screens.</li>
<li>Contact lens wearers.</li>
<li>Women and older people.</li>
<li>People with some autoimmune diseases.</li>
<li>People with an uncorrected vision problem.</li>
</ul>
<h2>Practical tips to rest your eyes</h2>
<ul>
<li><strong>The 20-20-20 rule:</strong> every 20 minutes, look at something about six metres away for 20 seconds.</li>
<li><strong>Remember to blink:</strong> try to blink consciously and fully while you work.</li>
<li><strong>Position your screen:</strong> keep it about an arm's length away, with the top at eye level or slightly below.</li>
<li><strong>Reduce glare:</strong> avoid placing the screen facing a window or a strong light, and adjust the brightness to match the room lighting.</li>
<li><strong>Enlarge the text:</strong> use a clear font at a comfortable size, with dark text on a light background.</li>
<li><strong>Take longer breaks:</strong> step away from the screen for a few minutes every hour or two.</li>
<li><strong>Mind your surroundings:</strong> avoid air from the air conditioner or a fan blowing straight at your face; a humidifier may help.</li>
<li><strong>General habits:</strong> drink water regularly, sleep well, and wear sunglasses in open and dusty places.</li>
</ul>
<h2>Glasses and night-time use</h2>
<p>If you have a vision problem such as short-sightedness, long-sightedness or astigmatism and do not correct it with suitable glasses or lenses, your eyes will work harder at the screen and the symptoms will increase. Using devices late at night can also affect sleep quality, and lack of sleep in turn makes your eyes more tired the next day. So it is advisable to cut down on screens before bed, to reduce long stretches of continuous use during the day as much as possible, and to split it into short periods with breaks in between.</p>
<p><strong>What about eye drops?</strong> Artificial tear drops can help moisten the eye and ease the symptoms. If they are not enough, an eye doctor may suggest other treatments depending on the cause and severity of the dryness. It is best to ask a doctor before using any drops frequently, especially if you wear contact lenses.</p>
<h2>When to see a doctor</h2>
<ul>
<li>If the symptoms continue or get worse despite following the tips above.</li>
<li>If you notice weaker or changed vision.</li>
<li>If you have not had your eyes tested for a long time, as a regular eye test picks up problems that can add to eye strain.</li>
</ul>
<h2>When to go to A&amp;E straight away</h2>
<ul>
<li>Severe eye pain.</li>
<li>Sudden loss of vision, or seeing sudden flashes or dark spots.</li>
<li>Severe redness with marked sensitivity to light.</li>
<li>An eye injury from a foreign object or a chemical.</li>
</ul>
<p>In any case, it is advisable to have your eyes checked once a year even without any complaint, as finding any problem early makes it easier to deal with.</p>''',
         sources=[('National Eye Institute (NIH) – Dry Eye', 'https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/dry-eye'),
                  ('Cleveland Clinic – Computer Vision Syndrome', 'https://my.clevelandclinic.org/health/diseases/24802-computer-vision-syndrome')]),

    dict(slug='tonsillitis', doc='dr-amin',
         title='Tonsillitis: causes, treatment and when tonsils are removed',
         desc='What causes tonsillitis? How is it treated at home or with antibiotics, and when are tonsils removed? A simple guide, with the signs that need A&E.',
         read=5,
         body='''<p>The tonsils are two small lumps at the back of the throat that help fight germs, but they can sometimes become inflamed, causing a sore throat and difficulty swallowing. Most cases are mild and improve within days, and only a few need special treatment or surgery.</p>
<h2>What causes tonsillitis?</h2>
<ul>
<li><strong>Viruses:</strong> the most common cause, such as cold and flu viruses.</li>
<li><strong>Bacteria:</strong> the best known is streptococcus, which causes what is known as strep throat, and its symptoms are often more severe.</li>
</ul>
<p>The infection spreads through close contact, sharing cups and cutlery, droplets, and contaminated surfaces. School-age children are affected most often.</p>
<p><strong>Symptoms:</strong> symptoms usually come on quickly and vary in severity from person to person. The main ones are:</p>
<ul>
<li>A sore throat and difficulty swallowing.</li>
<li>A high temperature.</li>
<li>Headache and tiredness, and sometimes earache.</li>
<li>Swollen, painful lymph glands in the neck.</li>
<li>White or pus-filled spots on the tonsils.</li>
<li>Bad breath, and sometimes nausea.</li>
</ul>
<h2>How is it diagnosed and treated?</h2>
<p>The doctor examines the throat, ears and nose and feels the neck, and may take a throat swab to tell a bacterial infection from a viral one, because the treatment differs:</p>
<ul>
<li><strong>Viral tonsillitis:</strong> usually gets better on its own within three to four days, and antibiotics do not help.</li>
<li><strong>Bacterial tonsillitis:</strong> needs an antibiotic chosen by the doctor, and it is important to finish the whole course even if the symptoms improve early.</li>
</ul>
<p>In both cases, home care helps ease the pain:</p>
<ul>
<li>Rest, and cold or warm drinks, whichever feels better.</li>
<li>Gargling with warm salty water, for adults and older children.</li>
<li>Over-the-counter painkillers according to the instructions on the pack or after asking a pharmacist, and do not give aspirin to children.</li>
<li>Staying at home while ill, covering your mouth when you cough, and washing your hands.</li>
</ul>
<h2>When is removing the tonsils considered?</h2>
<p>Removing the tonsils (tonsillectomy) is not a routine procedure. It is usually done in specific cases assessed by an ENT doctor, including:</p>
<ul>
<li>Repeated severe tonsillitis that affects daily life, school or work.</li>
<li>Chronic tonsillitis that does not respond to treatment.</li>
<li>Tonsils enlarged enough to cause pauses in breathing during sleep (sleep apnoea).</li>
<li>A recurring abscess around the tonsils.</li>
</ul>
<h2>Possible complications</h2>
<p>Most cases of tonsillitis pass without problems, but neglecting recurrent or bacterial cases can sometimes lead to complications, including:</p>
<ul>
<li>An abscess of pus forming around the tonsil (quinsy).</li>
<li>Pauses in breathing during sleep because of enlarged tonsils.</li>
<li>Tonsil stones.</li>
<li>The infection spreading to the surrounding tissues.</li>
<li>In rare cases, untreated strep throat can lead to rheumatic fever or kidney inflammation.</li>
</ul>
<p>So it is important not to take repeated tonsillitis lightly, and to follow the treatment your doctor sets.</p>
<h2>When to see a doctor</h2>
<ul>
<li>If the symptoms do not improve within a week.</li>
<li>If pus-filled spots appear on the tonsils.</li>
<li>If the pain is so severe that it stops you eating and drinking enough.</li>
<li>If you keep getting throat infections.</li>
</ul>
<h2>When to go to A&amp;E straight away</h2>
<p>The following symptoms may point to an abscess around the tonsils or another serious complication:</p>
<ul>
<li>Severe throat pain that gets worse quickly, especially on one side.</li>
<li>Swelling inside the mouth or throat.</li>
<li>Difficulty speaking, swallowing or opening the mouth.</li>
<li>Difficulty breathing, or drooling because you cannot swallow.</li>
</ul>
<p>In these cases do not drive yourself: ask someone to go with you or call an ambulance, and take a list of the medicines you take with you.</p>''',
         sources=[('NHS – Tonsillitis', 'https://www.nhs.uk/conditions/tonsillitis/'),
                  ('Cleveland Clinic – Tonsillitis', 'https://my.clevelandclinic.org/health/diseases/21146-tonsillitis')]),

    dict(slug='lower-back-pain', doc='dr-magdy',
         title='Lower back pain: causes, treatment and when to worry',
         desc='Most lower back pain is minor and improves with movement and home care. Learn its causes, treatment and prevention, and the warning signs that need A&E.',
         read=6,
         body='''<p>Lower back pain is one of the most common reasons people see a doctor, and the vast majority of cases are not serious and improve within days or weeks. But there are a few warning signs that you should know well, because they need urgent assessment.</p>
<h2>Common causes</h2>
<p>Often there is no clear, specific cause for the pain. Among the best-known causes:</p>
<ul>
<li><strong>Muscle and ligament strain:</strong> from lifting something heavy or a sudden twisting or bending movement; this is the most common cause.</li>
<li><strong>Disc problems:</strong> such as a slipped (herniated) disc or age-related wear, which can press on a nerve and cause pain that spreads down the leg (sciatica).</li>
<li><strong>Changes in the spine:</strong> such as spinal stenosis, curvature or osteoarthritis.</li>
<li><strong>Other causes:</strong> such as kidney stones, fractures from a fall or osteoporosis, and in rare cases infection or tumours.</li>
</ul>
<p>Factors that make it more likely include being overweight, weak abdominal and back muscles, lack of movement, smoking, and physically demanding work.</p>
<h2>Care at home</h2>
<ul>
<li><strong>Stay active:</strong> carry on with your daily activities as much as you can, and avoid long periods in bed, as this can slow recovery.</li>
<li><strong>Compresses:</strong> use cold or warm compresses wrapped in a cloth to ease pain and stiffness.</li>
<li><strong>Gentle movement:</strong> walking, swimming and light stretching exercises can help; stop any exercise that makes the pain worse.</li>
<li><strong>Painkillers:</strong> some over-the-counter painkillers can help, but they do not suit everyone, so ask a pharmacist or doctor first, especially if you have stomach, kidney or heart problems.</li>
</ul>
<h2>How does the doctor deal with it?</h2>
<p>The doctor starts by asking about the nature of the pain and doing a physical examination, and most cases do not need imaging at first. Scans or tests may be requested if a specific cause is suspected. Treatment options, depending on the case, include medicines, physiotherapy to strengthen the muscles and improve flexibility and posture, and in selected cases injections or surgery.</p>
<p>Pinning down the exact cause can take some time, because many conditions cause similar pain. There are also common temporary causes in women, such as pregnancy and period pain. So patience and sticking to the treatment plan and the exercises recommended by the doctor or physiotherapist make a clear difference to recovery.</p>
<h2>Prevention</h2>
<ul>
<li>Keep a healthy weight.</li>
<li>Strengthen your abdominal, back and pelvic muscles with regular exercise.</li>
<li>When lifting things, bend your knees, keep the load close to your body, and avoid twisting while you lift.</li>
<li>Warm up and stretch before sport.</li>
<li>Change position regularly if you sit for long periods.</li>
</ul>
<h2>When to see a doctor</h2>
<ul>
<li>If the pain has not improved after a few weeks of home care.</li>
<li>If the pain stops you doing your daily activities.</li>
<li>If the pain is worse at night or does not improve with rest.</li>
<li>If it comes with unexplained weight loss, or you have a history of cancer or a weakened immune system.</li>
<li>If you notice swelling or a change in the shape of your back.</li>
<li>If you feel feverish or have chills with the pain.</li>
</ul>
<h2>When to go to A&amp;E straight away</h2>
<ul>
<li>Weakness, numbness or tingling in both legs.</li>
<li>Loss of feeling around the genitals or the back passage (anus).</li>
<li>Difficulty passing urine, or loss of control of the bladder or bowels.</li>
<li>Severe pain after an accident or a fall.</li>
<li>Chest pain, severe abdominal pain, or dizziness and fainting with back pain.</li>
</ul>''',
         sources=[('NHS – Back pain', 'https://www.nhs.uk/conditions/back-pain/'),
                  ('Cleveland Clinic – Lower Back Pain', 'https://my.clevelandclinic.org/health/diseases/7936-lower-back-pain')]),

    dict(slug='laser-hair-removal', doc='dr-suhair',
         title='Laser hair removal: preparing for a session and aftercare',
         desc='How to prepare for a laser hair removal session and care for your skin after it: sun, plucking and waxing, expected side effects, and when to see the doctor.',
         read=5,
         body='''<p>Laser hair removal is a common way to reduce the growth of unwanted hair for long periods. How safe the session is and how good the results are depend largely on good preparation beforehand and the right care afterwards.</p>
<h2>How does the laser work?</h2>
<p>The laser targets the pigment in the root of the hair, weakening the follicle's ability to produce new hair. This is why results are usually best when the hair is dark and the skin is light; even so, people with darker skin or lighter hair can be treated with suitable devices and settings and extra care. Because hair grows in cycles, most people need <strong>several sessions</strong> a few weeks apart, and may later need maintenance sessions.</p>
<h2>Before the session: consultation first</h2>
<p>It is important that treatment is preceded by a consultation in which the doctor reviews your medical history, skin type, and the colour and thickness of your hair. Tell the doctor if:</p>
<ul>
<li>You are taking, or have taken, a vitamin A–derived treatment for severe acne.</li>
<li>You use any medicines or supplements, even those available without a prescription.</li>
<li>You are sensitive to light, or have a history of cold sores or raised scars.</li>
</ul>
<p>Do not hesitate to ask about the expected number of sessions, realistic results, and the possible side effects for your skin type.</p>
<h2>Preparing for the session</h2>
<ul>
<li><strong>Avoid sun and tanning:</strong> stay away from natural tanning, sunbeds and self-tanning products, and wait until any tan has completely faded.</li>
<li><strong>Sunscreen every day:</strong> use a broad-spectrum sunscreen with SPF 30 or higher before going out.</li>
<li><strong>No plucking or waxing:</strong> avoid plucking, waxing and hair-removal creams for several weeks before the session, because they remove the root that the laser targets.</li>
<li><strong>Shaving is allowed:</strong> you will usually be asked to shave the area before the session, as shaving leaves the root in place.</li>
<li><strong>Clean skin:</strong> come without make-up, creams or deodorant on the area to be treated.</li>
</ul>
<p><strong>During the session:</strong> the area is cleaned, and a local numbing cream may be used on sensitive areas. Everyone in the room wears special protective glasses. You may feel light stings or warm pricks.</p>
<h2>Care after the session</h2>
<ul>
<li>Redness and mild swelling for a few hours or a few days are normal, and cold compresses help soothe them.</li>
<li>Clean the area gently with soap and water, and avoid rubbing or scratching it.</li>
<li>Avoid sun exposure and sunbeds, and keep using sunscreen every day.</li>
<li>It is best to avoid intense heat and heavy sweating on the first day.</li>
<li>Follow your doctor's instructions on when to start shaving and using skin products again.</li>
</ul>
<h2>Realistic expectations</h2>
<p>Results vary from person to person depending on skin colour, hair colour and thickness, the area treated and hormonal factors. People usually notice a gradual reduction in hair density with each session, not complete removal from the first session, and some hair may come back finer and softer over time. Laser is also a medical procedure that can cause harm if used incorrectly, so make sure it is done under the supervision of a dermatology specialist who knows laser devices and the different skin types.</p>
<h2>When to see a doctor</h2>
<p>Severe side effects are uncommon when laser is done by a trained specialist, but see a doctor if you notice:</p>
<ul>
<li>Blisters, burns or thick crusts.</li>
<li>Pain or redness that gets worse instead of easing after several days.</li>
<li>Signs of infection such as pus, warmth or a fever.</li>
<li>The skin turning lighter or darker.</li>
<li>Cold sores appearing in the treated area.</li>
</ul>''',
         sources=[('American Academy of Dermatology – Laser hair removal: FAQs', 'https://www.aad.org/public/cosmetic/hair-removal/laser-hair-removal-faqs'),
                  ('American Academy of Dermatology – Laser hair removal: Preparation', 'https://www.aad.org/public/cosmetic/hair-removal/laser-hair-removal-preparation'),
                  ('UCSF Health – Laser Hair Removal', 'https://www.ucsfhealth.org/treatments/laser-hair-removal')]),

    dict(slug='tooth-decay', doc='dr-maryam',
         title='Tooth decay: causes, prevention and treatment',
         desc='How does tooth decay start? Its stages and symptoms, prevention with fluoride and less sugar, treatment from fillings to root canals, and when to see a dentist.',
         read=5,
         body='''<p>Tooth decay is one of the most widespread health problems in adults and children, and at the same time one of the easiest to prevent. Understanding how it happens helps you protect your teeth and catch the problem before it reaches the painful stages.</p>
<h2>How does tooth decay happen?</h2>
<p>Bacteria living in the mouth mix with food remains to form a sticky layer called <strong>plaque</strong>. These bacteria turn sugars and starches into acids that gradually attack the tooth enamel, and over time a hole (cavity) forms in the tooth. Decay is more likely with:</p>
<ul>
<li>Frequent sugary foods, sweetened drinks and snacks between meals, including juices and honey.</li>
<li>Not brushing your teeth regularly.</li>
<li>Too little exposure to fluoride.</li>
<li>A dry mouth.</li>
</ul>
<h2>Stages and symptoms of tooth decay</h2>
<p>Decay may cause no symptoms at first, then it goes through a series of stages:</p>
<ul>
<li><strong>White spots:</strong> chalky spots showing that the enamel is losing minerals; at this stage decay can be stopped.</li>
<li><strong>Enamel decay:</strong> the spots may turn brown and a cavity starts to appear.</li>
<li><strong>Decay reaching the dentine:</strong> the tooth becomes sensitive to cold, hot and sweet things.</li>
<li><strong>Decay reaching the nerve:</strong> clear pain appears, and the gum around the tooth may swell.</li>
<li><strong>Abscess:</strong> an infection in which pus collects at the root of the tooth, with pain and swelling that may spread to the face and jaw.</li>
</ul>
<h2>Prevention</h2>
<ul>
<li>Brush your teeth twice a day with a toothpaste containing <strong>fluoride</strong>, and spit out the toothpaste after brushing without rinsing much with water.</li>
<li>Clean between your teeth every day with floss or an interdental brush.</li>
<li>Cut down on sugar, and make water your main drink.</li>
<li>Avoid smoking.</li>
<li>See your dentist regularly for check-ups and cleaning.</li>
<li>Ask your dentist about fissure sealants and fluoride varnish, especially for children.</li>
</ul>
<h2>Treatment options</h2>
<p>Treatment depends on how far the decay has progressed:</p>
<ul>
<li><strong>Early decay:</strong> fluoride varnish or special products prescribed by the dentist may be enough to help the enamel regain minerals.</li>
<li><strong>Filling:</strong> the decayed part is removed and the space is filled with a suitable filling material.</li>
<li><strong>Root canal treatment:</strong> when decay reaches the pulp of the tooth, the inflamed nerve is cleaned out and filled, and the tooth may then need a crown.</li>
<li><strong>Extraction:</strong> when the damage is extensive and the tooth cannot be saved; replacement options can then be discussed.</li>
</ul>
<p>The earlier decay is found, the simpler, cheaper and less painful the treatment.</p>
<p><strong>Children's teeth need special care.</strong> Children are more prone to decay, especially with lots of sweets, juices and snacks. Help your child brush twice a day with a fluoride toothpaste in an amount suited to their age, and supervise them until they can brush well on their own. Choose sugar-free medicines when available, and try to keep sweets to mealtimes rather than throughout the day. Regular dental visits help spot early white spots and apply sealants to the chewing surfaces or fluoride varnish when needed.</p>
<h2>When to see a dentist</h2>
<ul>
<li>If you have toothache, or a sharp pain when eating or drinking something hot, cold or sweet.</li>
<li>If you notice white, brown or black spots on your teeth.</li>
<li>If your gums are swollen, bleeding or sore.</li>
<li>If you have a persistent bad smell or taste in your mouth.</li>
</ul>
<h2>When do you need urgent care?</h2>
<ul>
<li>Swelling of the face, jaw or neck.</li>
<li>Severe toothache with a fever.</li>
<li>Difficulty swallowing, breathing or opening your mouth.</li>
</ul>
<p>A neglected dental infection can sometimes spread around the mouth and neck, so do not put off treatment.</p>''',
         sources=[('NHS – Tooth decay', 'https://www.nhs.uk/conditions/tooth-decay/'),
                  ('Cleveland Clinic – Cavities (Tooth Decay)', 'https://my.clevelandclinic.org/health/diseases/10946-cavities'),
                  ('WHO – Oral health fact sheet', 'https://www.who.int/news-room/fact-sheets/detail/oral-health')]),
]

BY_SLUG = {a['slug']: a for a in ARTICLES_EN}
NOTE = 'General health information that does not replace an examination or a consultation with a doctor. In an emergency, go to the nearest emergency department straight away.'


def _bits(a):
    """English department name and doctor data for one article."""
    import build_en as B
    d = B.DOC[a['doc']]
    return d, B.D[d['dept']]['name'], B.DE[a['doc']]


def art_card(a):
    """English equivalent of build.art_card (one item of ARTICLES_EN)."""
    import build_en as B
    _, dep, e = _bits(a)
    return (f'<a class="card art" href="/en/articles/{a["slug"]}/"><span class="kick">{B.E(dep)}</span>'
            f'<b>{B.E(a["title"])}</b><p>{B.E(a["desc"])}</p><span class="mt">{B.ic("clock")}<bdi class="n">{a["read"]}</bdi> min read · {B.E(e["short"])}</span></a>')


def art_list(items):
    """English equivalent of build.art_list: numbered <li> items."""
    import build_en as B
    out = ''
    for i, a in enumerate(items):
        _, dep, _e = _bits(a)
        out += (f'<li><a href="/en/articles/{a["slug"]}/"><span class="no n">{i + 1:02d}</span><span><b>{B.E(a["title"])}</b>'
                f'<small>{B.E(dep)} · <bdi class="n">{a["read"]}</bdi> min read</small></span></a></li>')
    return out


def build():
    """Write /en/articles/ and /en/articles/<slug>/ (same structure as build.build_articles). Returns the URLs written."""
    import build_en as B
    urls = []
    if not ARTICLES_EN:
        return urls
    body = B.page_head('Medical articles', 'Simple health-awareness articles written by the complex\'s doctors in their specialties.',
                       chips=f'<span class="chip">{B.ic("file")}<bdi class="n">{len(ARTICLES_EN)}</bdi> articles</span>', vis=B.visual(icon='file'))
    body += f'<section class="sec" style="padding-top:6px"><div class="wrap"><div class="grid arts">{"".join(art_card(a) for a in ARTICLES_EN)}</div></div></section>'
    B.page('/en/articles/', 'Medical articles | Al Shifa Medical Complex – Yanbu',
           'Health articles on general practice, internal medicine, children, women\'s health, eyes, ENT, bones, skin and teeth from Al Shifa Medical Complex in Yanbu.',
           body, crumbs=[('/en/', 'Home'), ('/en/articles/', 'Medical articles')])
    urls.append('/en/articles/')
    for a in ARTICLES_EN:
        d, dep, _e = _bits(a)
        url = f'/en/articles/{a["slug"]}/'
        body = B.page_head(a['title'], a['desc'], kick=dep, chips=f'<span class="chip">{B.ic("clock")}<bdi class="n">{a["read"]}</bdi> min read</span>', vis=B.visual(icon='file'))
        rel = [x for x in ARTICLES_EN if x['slug'] != a['slug']][:3]
        body += f'''<section class="sec" style="padding-top:10px"><div class="wrap"><div class="artw">
<article class="card prose">{a["body"]}
<p class="note">{NOTE}</p></article>
<aside class="art-doc"><span class="kick">For a consultation in {B.E(dep)}</span>{B.doc_card(d)}</aside></div></div></section>
<section class="sec"><div class="wrap">{B.sec_head("Medical articles", "More articles", "", ("/en/articles/", "All articles"))}<div class="grid arts">{"".join(art_card(x) for x in rel)}</div></div></section>'''
        ld = [{'@type': 'MedicalWebPage', 'headline': a['title'], 'description': a['desc'], 'inLanguage': 'en', 'url': f'{B.SITE}{url}',
               'publisher': {'@id': B.ORG_ID}, 'about': dep}]
        title = f'{a["title"]} | Al Shifa Yanbu'
        if len(title) > 65:
            title = a['title']
        B.page(url, title, a['desc'], body + B.booking(pre=d['dept'], pre_doc=a['doc']), ld=ld,
               crumbs=[('/en/', 'Home'), ('/en/articles/', 'Medical articles'), (url, a['title'])])
        urls.append(url)
    return urls
