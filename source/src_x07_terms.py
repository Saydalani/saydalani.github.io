# Scientific terms for the pharmacist-facing fields (the leaflet for the patient keeps the everyday words).
import re
FIELDS = ('tox', 'anti', 'ade', 'sade', 'ci', 'prec', 'mon', 'ix')
_EN = [
 (r'fast or irregular heart(?:beat)?', 'tachycardia or arrhythmia'), (r'irregular heartbeat', 'arrhythmia'),
 (r'(?:a )?slow heart(?: rate|beat)?', 'bradycardia'), (r'(?:a )?fast heart(?: rate|beat)?', 'tachycardia'),
 (r'high bp crisis', 'hypertensive crisis'), (r'(?:very|severe) high (?:bp|blood pressure)', 'severe hypertension'), (r'(?:very|severe) low (?:bp|blood pressure)', 'severe hypotension'),
 (r'high (?:bp|blood pressure)(?! medic| drug| tablet)', 'hypertension'), (r'low (?:bp|blood pressure)', 'hypotension'),
 (r'low potassium or magnesium', 'hypokalaemia or hypomagnesaemia'), (r'low potassium and magnesium', 'hypokalaemia and hypomagnesaemia'), (r'low magnesium or potassium', 'hypomagnesaemia or hypokalaemia'),
 (r'low sodium or potassium', 'hyponatraemia or hypokalaemia'), (r'low potassium and sodium', 'hypokalaemia and hyponatraemia'), (r'low potassium or sodium', 'hypokalaemia or hyponatraemia'),
 (r'high potassium' + '%N', 'hyperkalaemia'), (r'low potassium' + '%N', 'hypokalaemia'), (r'low sodium' + '%N', 'hyponatraemia'), (r'low magnesium' + '%N', 'hypomagnesaemia'),
 (r'high calcium' + '%N', 'hypercalcaemia'), (r'low calcium' + '%N', 'hypocalcaemia'), (r'high glucose' + '%N', 'hyperglycaemia'), (r'high cholesterol' + '%N', 'hypercholesterolaemia'),
 (r'high prolactin' + '%N', 'hyperprolactinaemia'), (r'high uric acid' + '%N', 'hyperuricaemia'), (r'high triglycerides' + '%N', 'hypertriglyceridaemia'), (r'high magnesium' + '%N', 'hypermagnesaemia'),
 (r'low white cells(?: or|,) platelets', 'leucopenia or thrombocytopenia'), (r'low white cells and platelets', 'leucopenia and thrombocytopenia'), (r'low white (?:blood )?cells' + '%N', 'leucopenia'), (r'low platelets' + '%N', 'thrombocytopenia'), (r'low neutrophils' + '%N', 'neutropenia'),
 (r'heart attack', 'myocardial infarction'), (r'sleepiness', 'somnolence'), (r'wide pupils?', 'mydriasis'), (r'(?:small|pinpoint) pupils?', 'miosis'),
 (r'slow or shallow breathing|slow breathing|breathing suppression|weak breathing', 'respiratory depression'),
 (r'(?<=for )a wide qrs', 'QRS widening'), (r'wide qrs(?! complex)', 'QRS widening'), (r'long qt(?! syndrome)', 'QT prolongation'),
 (r'stomach or bowel bleeding|stomach bleeding', 'gastrointestinal bleeding'), (r'swollen ankles', 'peripheral oedema'), (r'stomach pain|belly pain', 'abdominal pain'),
 (r'low blood counts?', 'cytopenias'), (r'high liver tests|high liver enzymes', 'raised transaminases'), (r'breathing stops', 'apnoea'), (r'muscle jerks', 'myoclonus'),
 (r'low mood', 'depressed mood'), (r'thin(?:ner)? skin', 'skin atrophy'), (r'dizziness on standing', 'orthostatic dizziness'), (r'fainting on standing', 'orthostatic syncope'), (r'fainting', 'syncope'),
 (r'active clot in a vein', 'active venous thromboembolism'), (r'thick blood', 'polycythaemia'), (r'blood clots?', 'thromboembolism'), (r'clots(?= \(|;|$|,|\.)', 'thrombosis'),
 (r'muscle breakdown', 'rhabdomyolysis'), (r'runny nose', 'rhinorrhoea'), (r'weak erections?', 'erectile dysfunction'), (r'less desire', 'reduced libido'), (r'milk secretion', 'galactorrhoea'), (r'missed periods', 'amenorrhoea'),
 (r'thigh-bone fracture', 'femoral fracture'), (r'spine fractures', 'vertebral fractures'), (r'ringing (?:in the )?ears', 'tinnitus'), (r'hives', 'urticaria'),
 (r'liver injury', 'hepatotoxicity'), (r'(?<!acute )kidney injury', 'acute kidney injury'), (r'brain bleeding', 'intracranial haemorrhage'), (r'blue or grey skin', 'cyanosis'), (r'tiredness', 'fatigue'), (r'itching', 'pruritus'), (r'hair loss', 'alopecia'), (r'nosebleeds?', 'epistaxis'), (r'kidney failure', 'renal failure'),
]
_N = r'(?!\s*(?:,\s*(?:low|high)|/|\+|or\b|and (?:magn|pota|sodi|calc|plat)|diet|intake|food|level|dose|salt))'
EN = [(re.compile(r'(?<![\w-])(?:' + a.replace('%N', '') + r')(?![\w-])' + (_N if '%N' in a else ''), re.I), b) for a, b in _EN]
_AR = [
 ('قلب سريع أو مش منتظم', 'تسرع قلب أو عدم انتظامه'), ('قلب سريع|سرعة القلب|سرعة قلب|تسارع القلب|تسارع قلب', 'تسرع قلب'), ('قلب بطيء|بطء بالقلب', 'بطء قلب'),
 ('بؤبؤ متل راس الدبوس', 'تقبض حدقة دبوسي'), ('بؤبؤ صغير', 'تقبض الحدقة'), ('توسع بؤبؤ|توسع البؤبؤ|بؤبؤ متوسع|بؤبؤ واسع', 'توسع الحدقة'),
 ('تنفس بطيء أو سطحي|نفس بطيء|بطء تنفس|بطء بالتنفس|تنفس بطيء', 'تثبيط تنفس'),
 ('جلطة قلب ودماغ', 'احتشاء عضلة القلب وسكتة دماغية'), ('جلطة قلب|جلطات قلب|جلطة قلبية', 'احتشاء عضلة القلب'), ('جلطات شريانية ووريدية', 'خثار شرياني ووريدي'), ('جلطات شريانية', 'خثار شرياني'), ('جلطات دماغية وقلبية', 'سكتة دماغية واحتشاء عضلة القلب'), ('جلطات متناقضة', 'خثار متناقض'), ('جلطات وريدية', 'خثار وريدي'), ('جلطات(?: دم| الدم)?', 'خثار وانصمام'),
 ('حصار قلب|حصار القلب', 'إحصار قلبي'), ('زغللة|تشوش نظر|تشوش النظر', 'تشوش الرؤية'), ('تكسّ?ر عضلات|تكسّ?ر العضلات|تكسّ?ر عضل|تكسّ?ر بالعضل', 'انحلال الربيدات'),
 ('كسل الغدة الكظرية', 'تثبيط الغدة الكظرية'), ('كتاراكت', 'ساد (cataract)'), ('إفراز حليب', 'ثر الحليب'), ('رجفة إيد ناعمة', 'رعاش ناعم باليد'), ('رجفة خشنة', 'رعاش خشن'), ('رجفة', 'رعاش'), ('كحة|سعلة', 'سعال'), ('استفراغ', 'إقياء'),
 ('أذى كبد|أذية كبد|أذية كبدية', 'سمّية كبدية'), ('أذى كلى(?! حاد)|أذية كلى(?! حاد)|أذية كلوية(?! حاد)', 'أذية كلوية حادة'), ('هيجان(?! حب)', 'هياج'), ('وقوع', 'سقوط'),
 ('كالسيوم عالي كثير', 'فرط كالسيوم الدم الشديد'), ('كالسيوم عالي', 'فرط كالسيوم الدم'), ('بوتاسيوم عالي', 'فرط بوتاسيوم الدم'), ('مغنيسيوم عالي', 'فرط مغنيسيوم الدم'), ('كوليسترول عالي', 'فرط كوليسترول الدم'),
 ('نزول كالسيوم شديد', 'نقص كالسيوم الدم الشديد'), ('نزول (?:ال)?كالسيوم|كالسيوم نازل', 'نقص كالسيوم الدم'), ('نزول (?:ال)?صوديوم', 'نقص صوديوم الدم'), ('نزول (?:ال)?بوتاسيوم|بوتاسيوم نازل|البوتاسيوم نازل', 'نقص بوتاسيوم الدم'), ('نزول (?:ال)?مغنيسيوم', 'نقص مغنيسيوم الدم'),
 ('نزول كريات الدم البيضاء?', 'نقص الكريات البيض'), ('نزول خلايا الدم', 'نقص خلايا الدم'), ('نزول عدلات شديد', 'نقص العدلات الشديد'), ('نزول (?:ال)?عدلات', 'نقص العدلات'), ('نزول (?:ال)?صفا?ئح|نزول (?:ال)?صفيحات', 'نقص الصفيحات'), ('نزول تعداد الدم', 'نقص تعداد الدم'),
 ('نزول ضغط شديد', 'هبوط ضغط شديد'), ('نزول ضغط الدم|نزول ضغط|نزول الضغط', 'هبوط ضغط'), ('ضغط عالي كثير', 'ارتفاع ضغط شديد'), ('ضغط عالي', 'ارتفاع ضغط'), ('نزول سكر|نزول السكر', 'هبوط سكر'), ('مزاج نازل', 'مزاج مكتئب'), ('دوا', 'دواء'),
]
L = 'ء-يً-ْٰ'
AR = [(re.compile(f'(?<![{L}])(و?)(?:{a})(?![{L}])'), b) for a, b in _AR]
def en(s):
    for r, b in EN: s = r.sub(lambda m, b=b: b[0].upper() + b[1:] if m.group(0)[0].isupper() else b, s)
    return s
_FIX = [('احتشاء عضلة القلب (حديث|قريب|سابق|حاد)ة', r'احتشاء عضلة القلب \1'), ('احتشاء عضلة القلب ودماغية', 'احتشاء عضلة القلب وسكتة دماغية'), ('خثار وريدي(ة)? أو شريانية', 'خثار وريدي أو شرياني'),
 (f'سمّية كبدية (شديد|سابق|متأخر|خطير|قاتل|نادر)(?![{L}])', r'سمّية كبدية \1ة'), (f'أذية كلوية حادة (شديد|سابق|خطير)(?![{L}])', r'أذية كلوية حادة \1ة'), ('أذية كلوية حادة حادة', 'أذية كلوية حادة'), ('خثار وانصمام وريدية', 'خثار وريدي')]
_FIX = [(re.compile(a), b) for a, b in _FIX]
def ar(s):
    o = s
    for r, b in AR: s = r.sub(lambda m, b=b: m.group(1) + b, s)
    if s != o:
        for r, b in _FIX: s = r.sub(b, s)
    return s
def apply(m, f):
    out = dict(m)
    for k in FIELDS:
        v = m.get(k)
        if v is None: continue
        out[k] = [f(x) for x in v] if isinstance(v, list) else f(v)
    if out.get('ade') != m.get('ade'): out['adl'] = m['ade']      # everyday wording, used in the patient sheet
    return out
