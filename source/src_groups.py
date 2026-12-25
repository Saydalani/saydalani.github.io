# Therapeutic groups -> pharmacological sub-groups (what the medicine acts on). Used by Browse, the Al-Bashir lists and the logbook.
# "@group|EN|AR" opens a group; "sub|EN|AR|ATC prefixes" is a sub-group (order here = order on screen). The longest matching ATC prefix wins.
import re
TREE = r"""
@htn|Blood pressure medicines|أدوية الضغط
acei|ACE inhibitors (–pril)|مثبطات الإنزيم المحوّل ACE (–pril)|C09AA
arb|Angiotensin receptor blockers (–sartan)|حاصرات مستقبل الأنجيوتنسين ARB (–sartan)|C09CA
arni|Neprilysin inhibitor + ARB (ARNI)|مثبط النيبريليسين + ARB (ARNI)|C09DX04
ccbd|Calcium channel blockers – dihydropyridines (–dipine)|حاصرات الكالسيوم، مجموعة –dipine (على الأوعية)|C08CA
rasc|Fixed combinations for blood pressure|تركيبات الضغط (دوائين أو أكثر)|C09B,C09D,C08G,C07B,C07C,C07F,C02L,C10BX
a1htn|α1-blockers|حاصرات مستقبل ألفا α1|C02CA
a2cen|Central α2 / imidazoline agonists|محفزات مستقبل α2 المركزية|C02AB,C02AC,C02AA
vasod|Direct vasodilators|موسعات الأوعية المباشرة|C02DB,C02DC,C02DD,C02DA
pah|Pulmonary hypertension medicines|أدوية ارتفاع ضغط الرئة|C02KX,B01AC27,B01AC11,C02K
@heart|Heart medicines acting on β / α receptors|أدوية القلب على مستقبلات بيتا وألفا
bb1|β1-selective blockers (cardioselective)|حاصرات β1 الانتقائية (على القلب بشكل أساسي)|C07AB
bb12|Non-selective blockers (β1 + β2)|حاصرات β1 + β2 (غير انتقائية)|C07AA
bba|β + α1 blockers|حاصرات β + α1|C07AG
b1ag|β1 agonists – inotropes|محفزات β1 (بتقوّي ضربة القلب)|C01CA07,C01CX,C01CE,C01CA02
abag|α / β agonists – vasopressors|محفزات α و β (رافعات الضغط والإنعاش)|C01CA,R03CA02
@angina|Angina, heart failure and rhythm|الذبحة وفشل القلب واضطراب النظم
nitr|Nitrates|النترات|C01DA
antian|Other antianginals (ivabradine, ranolazine, trimetazidine)|أدوية ذبحة ثانية (إيفابرادين، رانولازين، تريميتازيدين)|C01EB15,C01EB17,C01EB18
glyc|Cardiac glycosides|غليكوزيدات القلب (ديجوكسين)|C01AA
ccbn|Calcium channel blockers acting on the heart|حاصرات الكالسيوم على القلب (فيراباميل، ديلتيازيم)|C08D
aarr|Antiarrhythmics|مضادات اضطراب النظم|C01B,C01EB10
hfoth|Other heart-failure and heart medicines|أدوية قلب ثانية|C01EB,C01DX22,C01EB24
@diur|Diuretics|المدرات
loop|Loop diuretics|مدرات العروة (فيوروسيميد)|C03C
thia|Thiazide and thiazide-like diuretics|الثيازيدات وشبيهاتها|C03A,C03B
ksp|Potassium-sparing / aldosterone antagonists|الحافظة للبوتاسيوم وحاصرات الألدوستيرون|C03D,C03E
osmd|Osmotic diuretics and carbonic anhydrase inhibitors|المدرات الأسموزية ومثبطات الأنهيدراز الكربونية|B05BC01,B05CX04,S01EC01
vapt|Vasopressin antagonists|حاصرات الفازوبريسين|C03X
@lipid|Cholesterol and lipids|أدوية الكوليسترول والدهون
stat|Statins|الستاتينات|C10AA
fibr|Fibrates|الفايبرات|C10AB
lipo|Other lipid-lowering medicines|خافضات دهون ثانية (إيزيتيمايب، PCSK9…)|C10AX,C10AC,C10AD
lipc|Lipid-lowering combinations|تركيبات خافضات الدهون|C10BA,C10B
@clot|Blood thinners (anticoagulants and antiplatelets)|مميعات الدم ومضادات التجلط
ufh|Heparin (UFH)|الهيبارين العادي|B01AB01
lmwh|Low-molecular-weight heparins|الهيبارينات منخفضة الوزن (LMWH)|B01AB
vka|Vitamin K antagonists|مضادات فيتامين K (وارفارين)|B01AA
doac|Direct oral anticoagulants (DOACs)|المميعات الفموية المباشرة (DOAC)|B01AE,B01AF,B01AX06
antic|Other anticoagulants|مميعات ثانية|B01AX
p2y|Antiplatelets – P2Y12 inhibitors|مضادات الصفائح – مثبطات P2Y12|B01AC04,B01AC05,B01AC22,B01AC24
apl|Antiplatelets – aspirin and others|مضادات الصفائح – أسبرين وغيره|B01AC
lysis|Clot busters (fibrinolytics)|مذيبات الجلطة|B01AD
@bleed|Bleeding and clotting factors|النزيف وعوامل التخثر
afib|Antifibrinolytics and haemostatics|موقفات النزيف|B02A,B02BX01,B02BC
vitk|Vitamin K|فيتامين K|B02BA
cfac|Clotting factors|عوامل التخثر|B02BD,B02BX06
tpo|Platelet-raising medicines|رافعات الصفائح|B02BX05,B02BX04,B02BX
@anaem|Anaemia and blood cells|فقر الدم وخلايا الدم
iro|Oral iron|الحديد الفموي|B03AA,B03AB,B03AD,B03AE
iri|Injectable iron|الحديد الوريدي|B03AC
b12f|Vitamin B12 and folic acid|فيتامين B12 وحمض الفوليك|B03B
esa|Erythropoietins|محفزات الكريات الحمر (EPO)|B03XA
gcsf|White-cell boosters (G-CSF)|محفزات الكريات البيض (G-CSF)|L03AA
chel|Iron chelators|خالبات الحديد|V03AC
bloth|Other blood medicines|أدوية دم ثانية|B06A
@dm|Diabetes medicines|أدوية السكري
insr|Insulin – rapid and short acting|إنسولين سريع وقصير المفعول|A10AB
insb|Insulin – basal (intermediate and long)|إنسولين قاعدي (متوسط وطويل)|A10AC,A10AE
insm|Insulin – premixed|إنسولين مخلوط|A10AD
bigu|Biguanides (metformin)|الميتفورمين|A10BA
su|Sulfonylureas and glinides|السلفونيل يوريا والغلينيدات|A10BB,A10BX02
dpp|DPP-4 inhibitors (–gliptin)|مثبطات DPP-4 (–gliptin)|A10BH
sglt|SGLT2 inhibitors (–gliflozin)|مثبطات SGLT2 (–gliflozin)|A10BK
glp|GLP-1 agonists|محفزات GLP-1|A10BJ,A10BX
tzd|Glitazones|الغليتازونات|A10BG
dmc|Diabetes combinations|تركيبات السكري|A10BD
hypog|For low blood sugar|لهبوط السكر|H04A
@horm|Thyroid, steroids and other hormones|الغدة والكورتيزون والهرمونات
thy|Thyroid hormone|هرمون الغدة|H03A
athy|Antithyroid medicines|مضادات نشاط الغدة|H03B
cort|Systemic corticosteroids|الكورتيزون الجهازي|H02
pit|Pituitary and hypothalamic hormones|هرمونات الغدة النخامية|H01A,H01B,H01C
prol|Prolactin inhibitors|خافضات البرولاكتين|G02CB,N04BC01
andr|Male hormones|هرمونات ذكرية|G03B,A14A
@bone|Bone, calcium and vitamin D|العظم والكالسيوم وفيتامين D
bisp|Bisphosphonates|البايفوسفونيت|M05BA,M05BB
bono|Other bone medicines|أدوية عظم ثانية|M05BX,H05AA,H05BA,M05,G03XC
vitd|Vitamin D and analogues|فيتامين D ومشتقاته|A11CC
cals|Calcium|الكالسيوم|A12A
parat|Parathyroid and phosphate control|جارات الدرقية والفوسفات|H05B,V03AE
@women|Women's health|أدوية النسائية
ocp|Contraceptives|موانع الحمل|G03AA,G03AB,G03AC,G02BB,G03AD,G02BA,G03AX
prog|Progestogens|البروجستيرون ومشتقاته|G03D
estr|Oestrogens and HRT|الإستروجين والهرمونات البديلة|G03C,G03F
fert|Fertility medicines|أدوية الخصوبة|G03G,H01CA,H01CC
uter|Uterotonics (labour, bleeding)|محفزات الرحم (الولادة والنزيف)|G02A,H01BB,G02AD
toco|Tocolytics (stop contractions)|موقفات الطلق|G02CA,G02CX01
vag|Vaginal anti-infectives|مضادات العدوى المهبلية|G01
gyno|Other women's health|نسائية ثانية|G02CX,G03XA,G03XB,G02CC,G03HB,G03H
@uro|Urinary tract and prostate|المسالك والبروستات
a1uro|α1-blockers for the prostate|حاصرات α1 للبروستات|G04CA
ari|5α-reductase inhibitors|مثبطات 5α-ريدكتيز|G04CB
oab|Overactive bladder – antimuscarinics (M3)|المثانة النشطة – حاصرات M3|G04BD
b3ag|Overactive bladder – β3 agonist|المثانة النشطة – محفز β3|G04BD12
pde5|Erectile dysfunction (PDE5 inhibitors and others)|الضعف الجنسي (مثبطات PDE5 وغيرها)|G04BE,G04BX14
uroo|Other urinary medicines|أدوية مسالك ثانية|G04B,G04CX,B05CX,G04
@resp|Asthma and COPD|الربو والانسداد الرئوي
saba|β2 agonists – short acting (SABA)|محفزات β2 قصيرة المفعول (SABA)|R03AC02,R03AC03,R03CC,R03AC04
laba|β2 agonists – long acting (LABA)|محفزات β2 طويلة المفعول (LABA)|R03AC
sama|Inhaled muscarinic blockers (SAMA / LAMA)|حاصرات المسكارين الاستنشاقية (SAMA / LAMA)|R03BB
sabc|Combined bronchodilators (β2 + antimuscarinic)|موسعات قصبات مركّبة (β2 + حاصر مسكارين)|R03AL
ics|Inhaled corticosteroids|الكورتيزون الاستنشاقي|R03BA
icsl|Inhaled corticosteroid + LABA|كورتيزون استنشاقي + LABA|R03AK
xant|Xanthines|الزانثينات (ثيوفيلين)|R03DA
ltra|Leukotriene blockers|حاصرات اللوكوترين|R03DC
rbio|Other asthma medicines|أدوية ربو ثانية (بيولوجية وغيرها)|R03DX,R03BC,R07
@cough|Cough, cold and nose|السعلة والرشح والأنف
muco|Mucolytics and expectorants|مذيبات البلغم والمقشعات|R05C
antit|Cough suppressants|مهدئات السعلة|R05D,R05F
cold|Cold combinations|تركيبات الرشح|R05X,R01BA
nstd|Nasal steroids|بخاخات الأنف الكورتيزونية|R01AD
ndec|Nasal decongestants and others|مزيلات الاحتقان وأدوية أنف ثانية|R01AA,R01AB,R01AX,R01AC,R01A
thro|Throat and mouth|الحلق والفم|R02,A01
@alle|Allergy medicines|أدوية الحساسية
h1a|H1 antihistamines – first generation (sedating)|مضادات الهيستامين H1، الجيل الأول (بتنعّس)|R06AA,R06AB,R06AD,R06AE03,R06AE05,R06AE09,R06AX02,R06AX07,R06AX17,N05BB
h1b|H1 antihistamines – second generation|مضادات الهيستامين H1، الجيل الثاني (تنعيس أقل)|R06AE,R06AX
@acid|Stomach acid and ulcer|الحموضة والقرحة
ppi|Proton pump inhibitors (–prazole)|مثبطات مضخة البروتون (–prazole)|A02BC
h2|H2 blockers|حاصرات H2|A02BA
anta|Antacids and alginates|مضادات الحموضة|A02A,A02BX13
muc|Mucosal protectants and prostaglandins|حاميات المعدة|A02BB,A02BX,A02BD
@gut|Nausea, spasm and gut movement|الغثيان والمغص وحركة الأمعاء
d2|D2 blockers (prokinetic)|حاصرات D2 (محركات المعدة)|A03FA
ht3|5-HT3 and NK1 blockers|حاصرات 5-HT3 و NK1|A04A
spas|Antispasmodics|مضادات التقلص والمغص|A03A,A03B,A03C,A03D,A03E
gas|Gas and bloating|الغازات والنفخة|A03AX13,A02AF
@bowel|Constipation, diarrhoea and bowel|الإمساك والإسهال والأمعاء
laxo|Osmotic and bulk laxatives|ملينات أسموزية وكتلية|A06AD,A06AC,A06AG,A06AX01
laxs|Stimulant and other laxatives|ملينات محفزة وغيرها|A06A
diar|Diarrhoea and probiotics|الإسهال والبروبيوتيك|A07B,A07C,A07D,A07F,A07X
gutab|Gut-acting anti-infectives|مضادات عدوى الأمعاء|A07A
ibd|Bowel inflammation (5-ASA)|التهاب الأمعاء (5-ASA)|A07E
haem|Haemorrhoids and veins|البواسير والأوردة|C05
@liver|Liver, bile and pancreas|الكبد والمرارة والبنكرياس
bile|Bile acids and liver support|أحماض الصفراء وداعمات الكبد|A05
panc|Pancreatic and digestive enzymes|إنزيمات البنكرياس والهضم|A09
weig|Weight-loss medicines|أدوية تخفيف الوزن|A08
meta|Inherited metabolic diseases|أمراض الاستقلاب الوراثية|A16
@pain|Pain, fever and inflammation|الألم والحرارة والالتهاب
para|Paracetamol and combinations|الباراسيتامول وتركيباته|N02BE,N02BG,N02BB
sali|Salicylates|الساليسيلات|N02BA
nsai|NSAIDs – non-selective (COX-1 + COX-2)|مضادات الالتهاب غير الانتقائية (COX-1 + COX-2)|M01A
cox2|NSAIDs – COX-2 selective (–coxib)|مضادات الالتهاب الانتقائية COX-2 (–coxib)|M01AH
opio|Opioids (μ receptor)|الأفيونات (مستقبل μ)|N02A,N07BC,R05DA04
topn|Topical pain relief|مسكنات موضعية|M02
migr|Migraine|الشقيقة|N02C
relx|Muscle relaxants (spasm)|مرخيات العضلات (للتشنج)|M03B,M03C
gout|Gout|النقرس|M04
joint|Joint supplements and others|مكملات المفاصل وغيرها|M09,M01B
@immu|Rheumatoid, immune and transplant|الروماتيزم والمناعة والزراعة
dmar|Conventional DMARDs|معدلات المرض التقليدية (DMARDs)|M01C,L04AX03,P01BA02
tnf|TNF-α blockers|حاصرات TNF-α|L04AB
il|Interleukin blockers|حاصرات الإنترلوكين|L04AC
jak|JAK inhibitors|مثبطات JAK|L04AA29,L04AF,L04AA37,L04AA44,L04AA45,D11AH08
cni|Calcineurin and mTOR inhibitors|مثبطات الكالسينيورين و mTOR|L04AD,L04AA10,L04AA18,L04AA05,L04AA01
immo|Other immunosuppressants|مثبطات مناعة ثانية|L04A
ifn|Interferons and immune stimulants|الإنترفيرون ومنشطات المناعة|L03AB,L03AX
@neuro|Epilepsy, Parkinson and nerves|الصرع والباركنسون والأعصاب
aena|Epilepsy – sodium channel blockers|الصرع – حاصرات قنوات الصوديوم|N03AF,N03AB,N03AX09,N03AX18
aeg|Epilepsy – GABA and barbiturates|الصرع – عن طريق GABA والباربيتورات|N03AA,N03AE,N03AG
aeo|Epilepsy – other mechanisms|الصرع – آليات ثانية|N03A
gabp|Gabapentinoids (nerve pain)|الغابابنتين والبريغابالين (ألم الأعصاب)|N03AX12,N03AX16,N02BF
park|Parkinson's disease|الباركنسون|N04
alz|Dementia|الخرف|N06D
msc|Multiple sclerosis|التصلب اللويحي|L03AB07,L03AB08,L03AX13,L04AA27,L04AA23,L04AA31,L04AA36,L04AA38,L04AA42,L04AA52,N07XX07,N07XX09,L04AE,L04AK02,L04AG
myas|Cholinesterase inhibitors (myasthenia, reversal)|مثبطات الكولين استيريز (الوهن العضلي وعكس الارتخاء)|N07AA
vert|Vertigo|الدوخة|N07C
addi|Smoking and addiction|التدخين والإدمان|N07B
nboo|Nerve tonics and others|مقويات أعصاب وغيرها|N06B,N07X,C04
@psych|Mental health and sleep|النفسية والنوم
benz|Benzodiazepines (anxiety, seizures)|البنزوديازيبينات (القلق والتشنج)|N05BA
hypn|Sleep medicines|المنومات|N05C
ssri|SSRI / SNRI antidepressants|مضادات اكتئاب SSRI / SNRI|N06AB,N06AX16,N06AX21,N06AX23
tca|Tricyclic antidepressants|مضادات اكتئاب ثلاثية الحلقات|N06AA,N06CA
ado|Other antidepressants|مضادات اكتئاب ثانية|N06A,N06C
apt|Antipsychotics – typical (D2)|مضادات ذهان تقليدية (D2)|N05AA,N05AB,N05AC,N05AD,N05AF,N05AL
apa|Antipsychotics – atypical (D2 + 5-HT2)|مضادات ذهان غير تقليدية (D2 + 5-HT2)|N05AE,N05AH,N05AX
mood|Mood stabilisers|مثبتات المزاج|N05AN
adhd|ADHD medicines|فرط الحركة ونقص الانتباه|N06BA
anxo|Other anxiety medicines|أدوية قلق ثانية|N05B,N05
@anaes|Anaesthesia and theatre|التخدير والعمليات
gash|Inhaled anaesthetics|غازات التخدير|N01AB,N01AX13
iva|IV anaesthetics and sedation|التخدير والتهدئة الوريدية|N01A,N05CD08,N05CM18
loca|Local anaesthetics|المخدر الموضعي|N01B,D04AB
nmbn|Muscle relaxants – non-depolarising|مرخيات العمليات – غير مزيلة للاستقطاب|M03AC
nmbd|Muscle relaxants – depolarising|مرخيات العمليات – مزيلة للاستقطاب|M03AB
nmbr|Reversal agents|عكس الارتخاء والتهدئة|V03AB35,V03AB25
botx|Botulinum toxin and dantrolene|سم البوتولينوم والدانترولين|M03AX,M03CA
@abx|Antibiotics|المضادات الحيوية
penn|Penicillins|البنسلينات|J01CA,J01CE,J01CF,J01CG
pbli|Penicillin + β-lactamase inhibitor|بنسلين + مثبط بيتا-لاكتاميز|J01CR
cep1|Cephalosporins – 1st generation|سيفالوسبورينات – الجيل الأول|J01DB
cep2|Cephalosporins – 2nd generation|سيفالوسبورينات – الجيل الثاني|J01DC
cep3|Cephalosporins – 3rd generation|سيفالوسبورينات – الجيل الثالث|J01DD
cep4|Cephalosporins – 4th / 5th generation and + inhibitor|سيفالوسبورينات – الجيل الرابع والخامس ومع مثبط|J01DE,J01DI,J01DD52
carb|Carbapenems and monobactams|الكاربابينيمات والمونوباكتام|J01DH,J01DF
amgl|Aminoglycosides|الأمينوغليكوزيدات|J01G
macr|Macrolides and clindamycin|الماكروليدات والكليندامايسين|J01F
tetr|Tetracyclines|التتراسيكلينات|J01A
quin|Fluoroquinolones|الفلوروكينولونات|J01M
glyp|Glycopeptides and other MRSA agents|الغليكوببتيدات وأدوية MRSA|J01XA,J01XX08,J01XX09
nitz|Nitroimidazoles|النيتروإيميدازول (مترونيدازول)|J01XD,P01AB
sulf|Sulfonamides|السلفوناميدات|J01E
abxo|Other antibiotics|مضادات حيوية ثانية|J01X,J01R,J01B,J01
tbx|Tuberculosis|أدوية السل|J04
@afun|Antifungals|مضادات الفطريات
azol|Azoles|الآزولات|J02AB,J02AC
echi|Echinocandins|الإيكينوكاندين|J02AX
poly|Polyenes|البوليينات|J02AA,A07AA02
tfun|Skin antifungals|مضادات فطريات جلدية|D01
@avir|Antivirals|مضادات الفيروسات
herp|Herpes and CMV|الهربس و CMV|J05AB,J05AX18,J05AD
hbvx|Hepatitis B and HIV|التهاب الكبد B و HIV|J05AF,J05AE,J05AG,J05AR,J05AJ
hcvx|Hepatitis C|التهاب الكبد C|J05AP,J05AX
fluv|Influenza and COVID-19|الإنفلونزا وكوفيد|J05AH,J05AE30,J05AB16,J05AX27,J05AX25
@apar|Antiparasitics|مضادات الطفيليات
mala|Malaria|الملاريا|P01B
worm|Worms|الديدان|P02
scab|Scabies and lice|الجرب والقمل|P03
para2|Other antiparasitics|مضادات طفيليات ثانية|P01A,P01C
@onco|Cancer medicines|أدوية السرطان
alky|Alkylating and platinum agents|المؤلكلات والبلاتين|L01AA,L01AB,L01AC,L01AD,L01AX,L01XA
amet|Antimetabolites|مضادات الأيض|L01B
plan|Plant-based (taxanes, vincas, topoisomerase)|نباتية المصدر (تاكسان، فينكا، توبوإيزوميراز)|L01C,L01XX17,L01XX19
anth|Cytotoxic antibiotics (anthracyclines…)|المضادات السامة للخلايا (أنثراسيكلين…)|L01D
tki|Targeted tablets (kinase inhibitors)|العلاج الموجه الفموي (مثبطات الكيناز)|L01E,L01XE,L01XK
mabs|Monoclonal antibodies|الأجسام المضادة|L01F,L01XC
onho|Hormonal therapy for cancer|العلاج الهرموني للسرطان|L02
onco2|Other cancer medicines|أدوية سرطان ثانية|L01X,L01
supo|Supportive (folinic acid, mesna)|داعمة للكيماوي (فولينيك، ميسنا)|V03AF
@fluid|Fluids, electrolytes and nutrition|المحاليل والأملاح والتغذية
ivfl|IV fluids|المحاليل الوريدية|B05BB,B05CB,B05XA15,B05CX01
colo|Plasma and colloids|البلازما وموسعاتها|B05AA
pnut|Parenteral nutrition|التغذية الوريدية|B05BA
kpot|Potassium|البوتاسيوم|A12B
mgel|Magnesium, phosphate, bicarbonate and others|المغنيسيوم والفوسفات والبيكربونات وغيرها|A12C,B05X
dilu|Diluents and rinses|المذيبات|V07A
@vita|Vitamins and supplements|الفيتامينات والمكملات
vitb|Vitamins B and C|فيتامينات B و C|A11D,A11E,A11G,A11H
mvit|Multivitamins|الفيتامينات المتعددة|A11A,A11B,A11J,A13
vita2|Vitamin A and others|فيتامين A وغيره|A11C
herb|Herbal and food supplements|أعشاب ومكملات|V06
@derm|Skin|الجلدية
dste|Topical corticosteroids|الكورتيزون الموضعي|D07
dabx|Topical antibacterials and antivirals|مضادات جرثومية وفيروسية موضعية|D06,D08,D09
acne|Acne|حب الشباب|D10
psor|Psoriasis|الصدفية|D05
woun|Wounds, burns and barrier|الجروح والحروق والمرطبات|D03,D02
dermo|Other skin medicines|جلدية ثانية|D11,D04
@eye|Eye and ear|العيون والأذن
glpg|Glaucoma – prostaglandins (–prost)|الجلوكوما – البروستاغلاندينات (–prost)|S01EE
glbb|Glaucoma – β-blockers and others|الجلوكوما – حاصرات بيتا وغيرها|S01ED,S01EA,S01EB,S01EC,S01EX
eabx|Eye anti-infectives|مضادات عدوى العين|S01A
este|Eye steroids and anti-inflammatories|كورتيزون ومضادات التهاب العين|S01B,S01C
ealg|Eye allergy and redness|حساسية واحمرار العين|S01G
emyd|Pupil dilators|موسعات البؤبؤ|S01F
edry|Dry eye and other eye products|جفاف العين وغيره|S01X,S01H,S01J,S01K,S01
eret|Retina injections (anti-VEGF)|حقن الشبكية (anti-VEGF)|S01L
ear|Ear drops|قطرات الأذن|S02,S03
@vacc|Vaccines and immunoglobulins|المطاعيم والأجسام المناعية
vac|Vaccines|المطاعيم|J07
igs|Immunoglobulins|الغلوبولينات المناعية|J06B
aven|Antivenoms and antitoxins|أمصال السموم|J06A
@antd|Antidotes and diagnostics|الترياقات والتشخيص
antx|Antidotes|الترياقات|V03AB
cont|Contrast and diagnostics|الصبغات والتشخيص|V08,V04,S01JA
@oth|Not classified yet|لسا مش مصنّف
other|Other products|منتجات ثانية|
"""
# generic id -> sub-group where the first ATC code is missing, shared or misleading
OVR = """
imiglucerase meta|aprepitant ht3|amoxicillin-flucloxacillin penn|diazepam-clidinium spas|paracetamol-propyphenazone-caffeine para|chloramphenicol-dexamethasone-tetrahydrozoline este|calcium-chloride cals|euphorbia-prostrata haem
isosorbide-mononitrate nitr|rhze tbx|zinc mgel|paromomycin gutab|hbv-vaccine vac|remdesivir fluv|potassium-gluconate kpot|beta-sitosterol woun|b-sitosterol woun|sterile-water dilu|lipid-emulsion pnut|phenobarbital aeg|anakinra il|dornase-alfa muco|oxacillin penn
tamsulosin a1uro|alfuzosin a1uro|silodosin a1uro|doxazosin a1htn|terazosin a1htn|aspirin apl|acetazolamide osmd|mannitol osmd|dextrose ivfl|calcium-gluconate cals|calcium-carbonate cals|hyoscine-butylbromide spas|atropine antx|hydralazine vasod|ephedrine abag|adrenaline abag|isoprenaline b1ag|dopamine abag|labetalol bba|carvedilol bba|sotalol bb12|nebivolol bb1
insulin-aspart insr|insulin-nph-regular insm|insulin-nph insb|insulin-human insr|insulin-aspart-insulin-degludec insm|insulin-human-insulin-isophane insm|gliclazide su|empagliflozin sglt|dapagliflozin sglt|ertugliflozin sglt|liraglutide-insulin-degludec insm
betamethasone-systemic cort|betamethasone-eye este|beclomethasone-nasal nstd|budesonide-nasal nstd|budesonide-oral ibd|ciprofloxacin-eye eabx|ciclosporin-eye edry|prednisolone-eye este|diclofenac-eye este|indomethacin-eye este|clotrimazole-ear ear|hyaluronate-bladder uroo
prednisolone cort|dexamethasone cort|betamethasone dste|hydrocortisone cort|methylprednisolone cort|triamcinolone cort|budesonide ics|beclomethasone ics|fluticasone ics|mometasone dste|cabergoline prol|bromocriptine prol
glycerol laxo|simethicone gas|sodium-bicarbonate mgel|magnesium-sulfate mgel|potassium-chloride kpot|nitroglycerin nitr|heparin ufh|tranexamic-acid afib|calf-blood-dialysate woun|silver-sulfadiazine woun|mupirocin dabx|fusidic-acid dabx|nitrofurazone dabx|contractubex dermo|povidone-iodine dabx|chlorhexidine dabx
methotrexate dmar|hydroxychloroquine dmar|sulfasalazine ibd|azathioprine immo|mycophenolate-mofetil immo|mycophenolic-acid immo|cyclosporine cni|tacrolimus cni|sirolimus cni|everolimus cni|leflunomide dmar|penicillamine dmar|tofacitinib jak|baricitinib jak|upadacitinib jak|rituximab mabs|hydroxyurea amet|atg immo|basiliximab immo
lidocaine loca|midazolam iva|dexmedetomidine iva|ketamine iva|neostigmine nmbr|sugammadex nmbr|flumazenil nmbr|nitrous-oxide gash|botulinum-toxin botx|dantrolene botx
amantadine park|gabapentin gabp|pregabalin gabp|topiramate aeo|vigabatrin aeg|chlordiazepoxide-clidinium spas|valproate aeg|valproic-acid-valproate aeg|orphenadrine-paracetamol relx|orphenadrine relx|botulinum-toxin botx|nimodipine ccbd|dipyridamole apl|cilostazol apl|triptorelin gyno|octreotide pit|lanreotide pit|somatostatin pit|terlipressin pit|desmopressin pit
metronidazole nitz|tinidazole nitz|clindamycin macr|colistimethate abxo|nystatin poly|miconazole tfun|clotrimazole tfun|ketoconazole tfun|terbinafine tfun|ofloxacin quin|ciprofloxacin quin|gentamicin amgl|tobramycin amgl|erythromycin macr|chloramphenicol eabx|ceftazidime-avibactam cep4|penicillin-g penn|valganciclovir herp|acyclovir herp|chlorpheniramine h1a|cinnarizine vert|loratadine h1b|cetirizine h1b|dimenhydrinate vert|ketotifen h1b|cyproheptadine h1a|promethazine h1a
progesterone prog|dydrogesterone prog|norethisterone prog|hydroxyprogesterone prog|testosterone-testosterone-phenylpropionate-testosterone-deca andr|dinoprostone uter|misoprostol muc|glycine-irrigation uroo|finasteride ari|dutasteride ari|mirabegron b3ag|trospium oab
lactulose laxo|macrogol laxo|mesalazine ibd|saccharomyces diar|gpd-syrup cold|cough-mixture antit|salbutamol saba|terbutaline saba|ipratropium-fenoterol sabc|ipratropium-salbutamol sabc|budesonide-formoterol icsl|fluticasone-salmeterol icsl|formoterol laba|acetylcysteine muco|carbocisteine muco|dimetindene-phenylephrine ndec|xylometazoline ndec|oxymetazoline ndec
vitamin-b12 b12f|folic-acid b12f|vitamin-b-complex vitb|ascorbic-acid vitb|multivitamin mvit|multivitamin-minerals mvit|cholecalciferol vitd|vitamin-a vita2|deferoxamine chel|deferasirox chel|deferiprone chel|trimetazidine antian|ivabradine antian|ranolazine antian|adenosine aarr|amiodarone aarr|esmolol bb1|fludrocortisone cort|glucagon hypog|factor-ix cfac|pcc cfac|protamine antx|cinacalcet parat|sevelamer parat|diclofenac nsai|ibuprofen nsai|indomethacin nsai|paracetamol para|cyclopentolate emyd|omega-3 herb|potassium-citrate uroo|sodium-hyaluronate-eye edry|cyanocobalamin-pyridoxine-thiamine vitb|pseudoephedrine ndec|dextromethorphan antit|guaifenesin muco|permethrin scab|codeine opio|morphine opio|melatonin hypn|nicotine addi|ors mgel|lipid-emulsion pnut|cardioplegia-solution mgel|alteplase lysis|natalizumab msc|fingolimod msc|ocrelizumab msc|teriflunomide msc|interferon-beta msc|dimethyl-fumarate msc|ofatumumab msc|siponimod msc|fampridine msc|glatiramer msc|ozanimod msc|alemtuzumab mabs|ibandronic-acid bisp|clodronic-acid bisp
cefazolin cep1|piperacillin-tazobactam pbli|levocetirizine h1b|semaglutide glp|tirzepatide glp|diphenhydramine h1a|piroxicam nsai|ketoprofen nsai|niclosamide worm|trypan-blue cont|cyanide-antidote-kit antx|encorafenib tki|budesonide-formoterol-glycopyrronium icsl|silymarin bile|leucovorin supo|udenafil pde5|ritonavir-nirmatrelvir fluv|amivantamab mabs|dacomitinib tki|tremelimumab mabs|toripalimab mabs|hydrochlorothiazide-nebivolol rasc|bismuth-subsalicylate diar|saccharomyces-cerevisiae diar|ecoli-strain-nissle diar|paracetamol-prifinium spas|teprenone muc|amino-acid-combination pnut|uridine-cytidine nboo|chloride-lactate ivfl|salicylic-acid-fluorouracil-dimethyl-sulfoxide dermo|calamine-camphor-menthol-zinc-oxide dermo|calamine-phenol-zinc-oxide dermo|b-sitosterol-zinc-oxide woun|benzalconium-chloride dabx|nonoxynol ocp|glucosamine-chondroitin joint|lysate-of-bacteria ifn|effervescent-granules-contrast cont|bicarbonate-citric-acid-tartaric-acid-trisodium uroo|bicarbonate-citric-acid-tartaric-acid uroo|bicarbonate-citric-acid-carbonate uroo|stearic-acid-sulfat-tobramycin eabx
chlorthalidone-azilsartan rasc|testosterone-undecanoate andr|dextran colo|insulin-lispro-mix insm|beclomethasone-formoterol icsl|beclomethasone-formoterol-m icsl|indacaterol-glycopyrronium sabc|mometasone-indacaterol-glycopyrronium icsl|meclozine-pyridoxine vert|cefoxitin cep2|methoxyflurane gash|polystyrene-sulphonate mgel|quinine mala|risdiplam nboo|cytidine-5-monophosphate-uridine nboo|digestive-enzymes-methixene panc|phenoxy-benzamine a1htn|cabazitaxel-solvent-free plan|tiapride apt|vericiguat hfoth|desloratadine-montelukast h1b|gas-gangrene-antitoxin aven|bcg-vaccine vac|cladribine amet|lenalidomide onco2|thalidomide onco2|pirfenidone rbio|pumpkin-sead-dry-extract uroo|khellin-piperazine-hexamine uroo|ammonium-chloride-carbinoxamine-ephedrine cold|ammonium-chloride-carbinoxamine-ephedrine-sodium-citrate cold|folium-sennae-extractum-rhei-carbo-ligni-purified-sulfur laxs|hydrocortisone-iodochloro-hydroxyquin dste|diethylamine-salicylate topn|streptomycin tbx|kanamycin amgl|olmesartan-rosuvastatin lipc|amlodipine-rosuvastatin lipc|amlodipine-atorvastatin lipc|fentanyl opio|remifentanil opio|esketamine ado|aluminium-hydroxide-peppermint-oil-trisilcate anta|hydroxide-liquid-paraffin laxo|milrinone hfoth|levosimendan hfoth|clonazepam aeg|chlordiazepoxide-amitriptyline tca|montelukast ltra
"""
# fallback on the class text when there is no usable ATC code
RX = [(r'vaccine', 'vac'), (r'statin\b.*ezet|ezet.*statin', 'lipc'), (r'antihistamine.*decongest|decongest|cold', 'cold'), (r'cough|antitussive', 'antit'), (r'expectorant|mucoly', 'muco'),
      (r'local ana?esthetic', 'loca'), (r'corticosteroid', 'dste'), (r'antifungal', 'tfun'), (r'NSAID', 'nsai'), (r'antibiotic|antibacterial', 'abxo'), (r'antiviral', 'hcvx'),
      (r'vitamin', 'mvit'), (r'herbal|extract', 'herb'), (r'eye|ophthalm', 'edry'), (r'dermat|skin|topical', 'dermo'), (r'monoclonal', 'mabs'), (r'kinase', 'tki'), (r'laxative', 'laxs'),
      (r'contracept', 'ocp'), (r'diabet', 'dmc'), (r'hypertens', 'rasc')]

def build(gens):
    groups, subs, pref = [], [], []
    for l in TREE.strip().split('\n'):
        if l.startswith('@'):
            i, en, ar = l[1:].split('|'); groups.append([i, en, ar]); continue
        i, en, ar, codes = l.split('|')
        subs.append([i, groups[-1][0], en, ar])
        pref += [(c.strip(), i) for c in codes.split(',') if c.strip()]
    ids = [s[0] for s in subs]
    assert len(ids) == len(set(ids)) and len(groups) == len({g[0] for g in groups}), 'duplicate group id'
    assert len(pref) == len({p for p, _ in pref}), [p for p, _ in pref if sum(q == p for q, _ in pref) > 1]
    pref.sort(key=lambda x: -len(x[0]))
    ovr = dict(x.split() for l in OVR.strip().split('\n') for x in l.split('|'))
    bad = [k for k, v in ovr.items() if v not in ids]; assert not bad, bad
    out, how = {}, {}
    for g in gens:
        s = ovr.get(g['id'])
        if not s:
            for a in g.get('atc') or []:
                s = next((i for p, i in pref if a.startswith(p)), None)
                if s: break
        if not s:
            s = next((i for r, i in RX if re.search(r, g['c'] + ' ' + g['n'], re.I)), 'other')
        out[g['id']] = ids.index(s)
    used = set(out.values())
    return dict(g=groups, s=subs, m=out), [ids[i] for i in range(len(ids)) if i not in used]
