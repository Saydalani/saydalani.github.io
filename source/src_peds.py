# Paediatric dose calculator data (Saydalani)
# Values follow standard paediatric references (BNF for Children / product labels).
# Doses are in mg unless a band text says otherwise. "c" = mg per mL (liquids) or per unit (tablet, suppository, capsule).
# Modes:
#   dose : k mg/kg per dose (lo = lower end), n doses/day, mx max mg/dose, mxdk max mg/kg/day, mxd max mg/day
#   day  : k mg/kg/day (lo = lower end) divided into div doses, mx max mg/dose, mxd max mg/day
#   band : fixed doses by age (months) and/or weight (kg); a band may carry k (mg/kg) instead of mg
#   mlkg : k mL/kg (fluids)

def F(en, ar, c, u="ml"):
    return {"en": en, "ar": ar, "c": c, "u": u}

def B(a0=0, a1=1200, w0=0, w1=500, mg=None, k=None, en="", ar=""):
    return {"a0": a0, "a1": a1, "w0": w0, "w1": w1, "mg": mg, "k": k, "en": en, "ar": ar}

CAT = {
    "fever": ("Fever and pain", "الحرارة والألم"),
    "abx": ("Antibiotics and antimicrobials", "المضادات الحيوية والميكروبية"),
    "allergy": ("Allergy and respiratory", "الحساسية والتنفس"),
    "gi": ("Stomach, gut and worms", "المعدة والأمعاء والديدان"),
    "supp": ("Fluids and supplements", "السوائل والمكملات"),
    "er": ("Emergency and hospital", "الطوارئ والمستشفى"),
}

PEDS = [
# ---------------------------------------------------------------- fever and pain
{"id": "paracetamol", "g": "paracetamol", "cat": "fever", "en": "Paracetamol", "ar": "باراسيتامول", "minAge": 1,
 "regs": [
   {"en": "Oral or rectal – fever / pain", "ar": "فموي أو شرجي – حرارة / ألم", "mode": "dose", "k": 15, "lo": 10, "n": 4,
    "fq": ("every 4–6 hours, no more than 4 doses in 24 hours", "كل 4–6 ساعات، وما يزيد عن 4 جرعات خلال 24 ساعة"),
    "mx": 1000, "mxdk": 60, "mxd": 4000, "fs": [0, 1, 2, 3, 4, 5]},
   {"en": "IV infusion – weight ≤10 kg", "ar": "تسريب وريدي – وزن 10 كغ أو أقل", "mode": "dose", "k": 7.5, "n": 4, "w1": 10,
    "fq": ("every 6 hours", "كل 6 ساعات"), "mxdk": 30, "fs": [6]},
   {"en": "IV infusion – weight 10–50 kg", "ar": "تسريب وريدي – وزن 10–50 كغ", "mode": "dose", "k": 15, "n": 4, "w0": 10, "w1": 50,
    "fq": ("every 6 hours (at least 4 hours apart)", "كل 6 ساعات (4 ساعات على الأقل بين الجرعات)"), "mxdk": 60, "fs": [6]},
 ],
 "forms": [F("Drops 100 mg/mL", "نقط 100 ملغ/مل", 100), F("Syrup 120 mg/5 mL", "شراب 120 ملغ/5 مل", 24), F("Syrup 250 mg/5 mL", "شراب 250 ملغ/5 مل", 50),
           F("Suppository 125 mg", "تحميلة 125 ملغ", 125, "supp"), F("Suppository 250 mg", "تحميلة 250 ملغ", 250, "supp"), F("Tablet 500 mg", "حبة 500 ملغ", 500, "tab"),
           F("IV infusion 10 mg/mL", "تسريب وريدي 10 ملغ/مل", 10)],
 "note": ("Check every other product the child takes for paracetamol (cold and flu mixtures). Under 1 month: specialist dosing.",
          "تأكد إن الطفل ما بياخذ باراسيتامول بدواء ثاني (أدوية الرشح). تحت عمر شهر: جرعات اختصاصي.")},

{"id": "ibuprofen", "g": "ibuprofen", "cat": "fever", "en": "Ibuprofen", "ar": "إيبوبروفين", "minAge": 3, "minWt": 5,
 "regs": [
   {"en": "Fever / pain", "ar": "حرارة / ألم", "mode": "dose", "k": 10, "lo": 5, "n": 3,
    "fq": ("every 6–8 hours with food", "كل 6–8 ساعات مع الأكل"), "mx": 400, "mxdk": 30, "mxd": 2400},
 ],
 "forms": [F("Suspension 100 mg/5 mL", "معلق 100 ملغ/5 مل", 20), F("Suspension 200 mg/5 mL (forte)", "معلق 200 ملغ/5 مل (فورت)", 40),
           F("Tablet 200 mg", "حبة 200 ملغ", 200, "tab"), F("Tablet 400 mg", "حبة 400 ملغ", 400, "tab")],
 "note": ("Avoid in dehydration (vomiting, diarrhoea), chickenpox and kidney disease; caution in asthma.",
          "يُتجنب بالجفاف (تقيؤ، إسهال) وجدري الماء وأمراض الكلى؛ وبحذر مع الربو.")},

# ---------------------------------------------------------------- antimicrobials
{"id": "amoxicillin", "g": "amoxicillin", "cat": "abx", "en": "Amoxicillin", "ar": "أموكسيسيلين", "minAge": 1,
 "regs": [
   {"en": "Standard dose", "ar": "الجرعة المعتادة", "mode": "day", "k": 50, "lo": 40, "div": 3,
    "fq": ("divided every 8 hours", "مقسمة كل 8 ساعات"), "mx": 500, "mxd": 1500},
   {"en": "High dose – otitis media, pneumonia", "ar": "جرعة عالية – التهاب الأذن الوسطى، ذات الرئة", "mode": "day", "k": 90, "lo": 80, "div": 2,
    "fq": ("divided every 12 hours", "مقسمة كل 12 ساعة"), "mx": 2000, "mxd": 4000},
 ],
 "forms": [F("Suspension 125 mg/5 mL", "معلق 125 ملغ/5 مل", 25), F("Suspension 250 mg/5 mL", "معلق 250 ملغ/5 مل", 50),
           F("Capsule 250 mg", "كبسولة 250 ملغ", 250, "cap"), F("Capsule 500 mg", "كبسولة 500 ملغ", 500, "cap")],
 "note": ("Ask about penicillin allergy. A rash during glandular fever is common and usually not true allergy.",
          "اسأل عن حساسية البنسلين. الطفح مع الحمى الغدية شائع وغالباً مش حساسية حقيقية.")},

{"id": "amoxicillin-clavulanate", "g": "amoxicillin-clavulanate", "cat": "abx", "en": "Amoxicillin + clavulanate", "ar": "أموكسيسيلين + كلافولانات", "minAge": 2,
 "unit": ("mg amoxicillin", "ملغ أموكسيسيلين"),
 "regs": [
   {"en": "4:1 suspensions (156 or 312 mg/5 mL) – three times daily", "ar": "معلق 4:1 (156 أو 312 ملغ/5 مل) – 3 مرات يومياً", "mode": "day", "k": 40, "lo": 20, "div": 3,
    "fq": ("divided every 8 hours", "مقسمة كل 8 ساعات"), "mx": 500, "fs": [0, 1]},
   {"en": "7:1 suspensions (228 or 457 mg/5 mL) – twice daily", "ar": "معلق 7:1 (228 أو 457 ملغ/5 مل) – مرتين يومياً", "mode": "day", "k": 45, "lo": 25, "div": 2,
    "fq": ("divided every 12 hours", "مقسمة كل 12 ساعة"), "mx": 875, "fs": [2, 3]},
   {"en": "ES-600 (14:1) – high dose, otitis media", "ar": "ES-600 (14:1) – جرعة عالية، التهاب الأذن", "mode": "day", "k": 90, "div": 2, "w1": 40,
    "fq": ("divided every 12 hours for 10 days", "مقسمة كل 12 ساعة لمدة 10 أيام"), "mx": 2000, "fs": [4]},
 ],
 "forms": [F("156 mg/5 mL (amoxicillin 125 mg/5 mL)", "156 ملغ/5 مل (أموكسيسيلين 125 ملغ/5 مل)", 25), F("312 mg/5 mL (amoxicillin 250 mg/5 mL)", "312 ملغ/5 مل (أموكسيسيلين 250 ملغ/5 مل)", 50),
           F("228 mg/5 mL (amoxicillin 200 mg/5 mL)", "228 ملغ/5 مل (أموكسيسيلين 200 ملغ/5 مل)", 40), F("457 mg/5 mL (amoxicillin 400 mg/5 mL)", "457 ملغ/5 مل (أموكسيسيلين 400 ملغ/5 مل)", 80),
           F("ES-600 (amoxicillin 600 mg/5 mL)", "ES-600 (أموكسيسيلين 600 ملغ/5 مل)", 120)],
 "note": ("Doses are for the amoxicillin part. Never swap between 4:1, 7:1 and ES suspensions mL for mL — the clavulanate content differs.",
          "الجرعة محسوبة على الأموكسيسيلين. أبداً ما تبدّل بين معلقات 4:1 و7:1 وES مل بمل، لأن كمية الكلافولانات مختلفة.")},

{"id": "azithromycin", "g": "azithromycin", "cat": "abx", "en": "Azithromycin", "ar": "أزيثرومايسين", "minAge": 6,
 "regs": [
   {"en": "Most infections – 3-day course", "ar": "معظم الالتهابات – كورس 3 أيام", "mode": "dose", "k": 10, "n": 1,
    "fq": ("once daily for 3 days", "مرة يومياً لمدة 3 أيام"), "mx": 500},
   {"en": "Streptococcal pharyngitis – 5-day course", "ar": "التهاب البلعوم العقدي – كورس 5 أيام", "mode": "dose", "k": 12, "n": 1,
    "fq": ("once daily for 5 days", "مرة يومياً لمدة 5 أيام"), "mx": 500},
 ],
 "forms": [F("Suspension 200 mg/5 mL", "معلق 200 ملغ/5 مل", 40), F("Suspension 100 mg/5 mL", "معلق 100 ملغ/5 مل", 20), F("Tablet 250 mg", "حبة 250 ملغ", 250, "tab")],
 "note": ("Give the course once daily; a total of 3 days is enough for most infections.",
          "الكورس مرة يومياً، و3 أيام بتكفي لمعظم الالتهابات.")},

{"id": "cefuroxime", "g": "cefuroxime", "cat": "abx", "en": "Cefuroxime (oral)", "ar": "سيفوروكسيم (فموي)", "minAge": 3,
 "regs": [
   {"en": "Otitis media, sinusitis, most infections", "ar": "التهاب الأذن والجيوب ومعظم الالتهابات", "mode": "dose", "k": 15, "n": 2,
    "fq": ("twice daily after food", "مرتين يومياً بعد الأكل"), "mx": 250},
   {"en": "Pharyngitis / tonsillitis", "ar": "التهاب البلعوم واللوزتين", "mode": "dose", "k": 10, "n": 2,
    "fq": ("twice daily after food", "مرتين يومياً بعد الأكل"), "mx": 125},
 ],
 "forms": [F("Suspension 125 mg/5 mL", "معلق 125 ملغ/5 مل", 25), F("Suspension 250 mg/5 mL", "معلق 250 ملغ/5 مل", 50), F("Tablet 250 mg", "حبة 250 ملغ", 250, "tab")],
 "note": ("Must be taken with food for absorption.", "لازم ينوخذ مع الأكل عشان ينمتص.")},

{"id": "cefixime", "g": "cefixime", "cat": "abx", "en": "Cefixime", "ar": "سيفيكسيم", "minAge": 6,
 "regs": [
   {"en": "Usual dose", "ar": "الجرعة المعتادة", "mode": "day", "k": 8, "div": 1,
    "fq": ("once daily (or split into 2 doses)", "مرة يومياً (أو مقسمة على جرعتين)"), "mx": 400, "mxd": 400},
 ],
 "forms": [F("Suspension 100 mg/5 mL", "معلق 100 ملغ/5 مل", 20), F("Capsule 400 mg", "كبسولة 400 ملغ", 400, "cap")],
 "note": ("Children over 45–50 kg take the adult dose (400 mg daily).", "الأطفال فوق 45–50 كغ بياخذوا جرعة البالغين (400 ملغ يومياً).")},

{"id": "cephalexin", "g": "cephalexin", "cat": "abx", "en": "Cephalexin", "ar": "سيفاليكسين", "minAge": 1,
 "regs": [
   {"en": "Usual dose", "ar": "الجرعة المعتادة", "mode": "day", "k": 50, "lo": 25, "div": 4,
    "fq": ("divided every 6 hours", "مقسمة كل 6 ساعات"), "mx": 1000, "mxd": 4000},
 ],
 "forms": [F("Suspension 125 mg/5 mL", "معلق 125 ملغ/5 مل", 25), F("Suspension 250 mg/5 mL", "معلق 250 ملغ/5 مل", 50), F("Capsule 500 mg", "كبسولة 500 ملغ", 500, "cap")],
 "note": ("Skin infections and pharyngitis may be given twice daily (same total daily dose).", "التهابات الجلد والبلعوم ممكن تنعطى مرتين يومياً (بنفس المجموع اليومي).")},

{"id": "clarithromycin", "g": "clarithromycin", "cat": "abx", "en": "Clarithromycin", "ar": "كلاريثرومايسين", "minAge": 6,
 "regs": [
   {"en": "Usual dose", "ar": "الجرعة المعتادة", "mode": "dose", "k": 7.5, "n": 2,
    "fq": ("twice daily", "مرتين يومياً"), "mx": 500},
 ],
 "forms": [F("Suspension 125 mg/5 mL", "معلق 125 ملغ/5 مل", 25), F("Suspension 250 mg/5 mL", "معلق 250 ملغ/5 مل", 50), F("Tablet 250 mg", "حبة 250 ملغ", 250, "tab")],
 "note": ("Many interactions (CYP3A4) — check all other medicines.", "تداخلات كثيرة (CYP3A4)، فافحص كل الأدوية الثانية.")},

{"id": "metronidazole", "g": "metronidazole", "cat": "abx", "en": "Metronidazole", "ar": "ميترونيدازول", "minAge": 1,
 "regs": [
   {"en": "Anaerobic infection, giardiasis", "ar": "الالتهابات اللاهوائية، الجيارديا", "mode": "dose", "k": 7.5, "n": 3,
    "fq": ("every 8 hours", "كل 8 ساعات"), "mx": 400},
   {"en": "Amoebiasis", "ar": "الزحار الأميبي", "mode": "dose", "k": 15, "lo": 10, "n": 3,
    "fq": ("every 8 hours for 5–10 days", "كل 8 ساعات لمدة 5–10 أيام"), "mx": 800},
 ],
 "forms": [F("Suspension 200 mg/5 mL (as benzoate)", "معلق 200 ملغ/5 مل (بنزوات)", 40), F("Tablet 250 mg", "حبة 250 ملغ", 250, "tab")],
 "note": ("Metallic taste is common. Shake the suspension well.", "الطعم المعدني شائع. رجّ المعلق منيح.")},

{"id": "co-trimoxazole", "g": "co-trimoxazole", "cat": "abx", "en": "Co-trimoxazole", "ar": "كوتريموكسازول", "minAge": 1.5,
 "unit": ("mg trimethoprim", "ملغ تريميثوبريم"),
 "regs": [
   {"en": "UTI and most infections", "ar": "التهاب المسالك ومعظم الالتهابات", "mode": "dose", "k": 4, "n": 2,
    "fq": ("every 12 hours", "كل 12 ساعة"), "mx": 160},
 ],
 "forms": [F("Suspension 240 mg/5 mL (trimethoprim 40 mg/5 mL)", "معلق 240 ملغ/5 مل (تريميثوبريم 40 ملغ/5 مل)", 8), F("Tablet 480 mg (trimethoprim 80 mg)", "حبة 480 ملغ (تريميثوبريم 80 ملغ)", 80, "tab")],
 "note": ("Dose calculated as trimethoprim (sulfamethoxazole is 5 times more). Not under 6 weeks.", "الجرعة محسوبة كتريميثوبريم (والسلفاميثوكسازول 5 أضعاف). مش تحت 6 أسابيع.")},

{"id": "acyclovir", "g": "acyclovir", "cat": "abx", "en": "Acyclovir (oral)", "ar": "أسيكلوفير (فموي)", "minAge": 3,
 "regs": [
   {"en": "Chickenpox (start within 24 h of rash)", "ar": "جدري الماء (خلال 24 ساعة من الطفح)", "mode": "dose", "k": 20, "n": 4,
    "fq": ("4 times daily for 5 days", "4 مرات يومياً لمدة 5 أيام"), "mx": 800},
   {"en": "Herpes gingivostomatitis", "ar": "التهاب الفم واللثة الهربسي", "mode": "dose", "k": 15, "n": 5,
    "fq": ("5 times daily for 7 days", "5 مرات يومياً لمدة 7 أيام"), "mx": 200},
 ],
 "forms": [F("Suspension 200 mg/5 mL", "معلق 200 ملغ/5 مل", 40), F("Tablet 200 mg", "حبة 200 ملغ", 200, "tab"), F("Tablet 400 mg", "حبة 400 ملغ", 400, "tab"), F("Tablet 800 mg", "حبة 800 ملغ", 800, "tab")],
 "note": ("Keep the child well hydrated.", "خلّي الطفل يشرب سوائل كفاية.")},

{"id": "fluconazole", "g": "fluconazole", "cat": "abx", "en": "Fluconazole", "ar": "فلوكونازول", "minAge": 1,
 "regs": [
   {"en": "Oral/oesophageal thrush – day 1", "ar": "فطريات الفم/المريء – اليوم الأول", "mode": "dose", "k": 6, "n": 1,
    "fq": ("once on day 1", "مرة وحدة باليوم الأول"), "mx": 200},
   {"en": "Oral/oesophageal thrush – following days", "ar": "فطريات الفم/المريء – الأيام التالية", "mode": "dose", "k": 3, "n": 1,
    "fq": ("once daily for 7–14 days", "مرة يومياً لمدة 7–14 يوم"), "mx": 100},
 ],
 "forms": [F("Suspension 50 mg/5 mL", "معلق 50 ملغ/5 مل", 10), F("Capsule 50 mg", "كبسولة 50 ملغ", 50, "cap"), F("Capsule 150 mg", "كبسولة 150 ملغ", 150, "cap")],
 "note": ("Check interactions (warfarin, QT drugs).", "افحص التداخلات (الوارفارين، أدوية QT).")},

{"id": "nystatin", "g": "nystatin", "cat": "abx", "en": "Nystatin oral suspension", "ar": "نيستاتين معلق فموي", "minAge": 0,
 "regs": [
   {"en": "Oral thrush", "ar": "فطريات الفم", "mode": "band", "bands": [
     B(0, 1200, en="1 mL (100,000 units) four times daily after feeds, for 7 days and 48 hours after cure",
       ar="1 مل (100,000 وحدة) 4 مرات يومياً بعد الرضعات، لمدة 7 أيام و48 ساعة بعد الشفاء")]},
 ],
 "forms": [], "note": ("Drop half on each side of the mouth; treat the mother's nipples too if breastfeeding.", "نقّط نص الجرعة على كل جهة بالفم؛ وعالج حلمة الأم كمان إذا رضاعة طبيعية.")},

# ---------------------------------------------------------------- allergy and respiratory
{"id": "cetirizine", "g": "cetirizine", "cat": "allergy", "en": "Cetirizine", "ar": "سيتيريزين", "minAge": 12,
 "regs": [
   {"en": "Allergy, urticaria", "ar": "الحساسية والشرى", "mode": "band", "bands": [
     B(12, 24, k=0.25, en="0.25 mg/kg twice daily", ar="0.25 ملغ/كغ مرتين يومياً"),
     B(24, 72, mg=2.5, en="2.5 mg twice daily", ar="2.5 ملغ مرتين يومياً"),
     B(72, 144, mg=5, en="5 mg twice daily (or 10 mg once daily)", ar="5 ملغ مرتين يومياً (أو 10 ملغ مرة يومياً)"),
     B(144, 1200, mg=10, en="10 mg once daily", ar="10 ملغ مرة يومياً")]},
 ],
 "forms": [F("Syrup 5 mg/5 mL", "شراب 5 ملغ/5 مل", 1), F("Drops 10 mg/mL", "نقط 10 ملغ/مل", 10), F("Tablet 10 mg", "حبة 10 ملغ", 10, "tab")],
 "note": ("May cause drowsiness in some children.", "ممكن يسبب نعاس عند بعض الأطفال.")},

{"id": "loratadine", "g": "loratadine", "cat": "allergy", "en": "Loratadine", "ar": "لوراتادين", "minAge": 24,
 "regs": [
   {"en": "Allergy, urticaria", "ar": "الحساسية والشرى", "mode": "band", "bands": [
     B(24, 144, 0, 30, mg=5, en="5 mg once daily", ar="5 ملغ مرة يومياً"),
     B(24, 144, 30, 500, mg=10, en="10 mg once daily", ar="10 ملغ مرة يومياً"),
     B(144, 1200, mg=10, en="10 mg once daily", ar="10 ملغ مرة يومياً")]},
 ],
 "forms": [F("Syrup 5 mg/5 mL", "شراب 5 ملغ/5 مل", 1), F("Tablet 10 mg", "حبة 10 ملغ", 10, "tab")],
 "note": ("Non-sedating; weight decides the dose between 2 and 12 years.", "ما بينوّم؛ والوزن بيحدد الجرعة بين عمر سنتين و12 سنة.")},

{"id": "chlorpheniramine", "g": "chlorpheniramine", "cat": "allergy", "en": "Chlorpheniramine", "ar": "كلورفينيرامين", "minAge": 12,
 "regs": [
   {"en": "Allergy", "ar": "الحساسية", "mode": "band", "bands": [
     B(12, 24, mg=1, en="1 mg twice daily", ar="1 ملغ مرتين يومياً"),
     B(24, 72, mg=1, en="1 mg every 4–6 hours (max 6 mg/day)", ar="1 ملغ كل 4–6 ساعات (بحد أقصى 6 ملغ يومياً)"),
     B(72, 144, mg=2, en="2 mg every 4–6 hours (max 12 mg/day)", ar="2 ملغ كل 4–6 ساعات (بحد أقصى 12 ملغ يومياً)"),
     B(144, 1200, mg=4, en="4 mg every 4–6 hours (max 24 mg/day)", ar="4 ملغ كل 4–6 ساعات (بحد أقصى 24 ملغ يومياً)")]},
 ],
 "forms": [F("Syrup 2 mg/5 mL", "شراب 2 ملغ/5 مل", 0.4), F("Tablet 4 mg", "حبة 4 ملغ", 4, "tab")],
 "note": ("Sedating; can cause excitation in young children. Not under 1 year.", "منوم، وممكن يعمل هياج عند الصغار. مش تحت سنة.")},

{"id": "montelukast", "g": "montelukast", "cat": "allergy", "en": "Montelukast", "ar": "مونتيلوكاست", "minAge": 6,
 "regs": [
   {"en": "Asthma prevention, allergic rhinitis", "ar": "الوقاية من الربو، التهاب الأنف التحسسي", "mode": "band", "bands": [
     B(6, 72, mg=4, en="4 mg (granules or chewable) once daily in the evening", ar="4 ملغ (حبيبات أو حبة مضغ) مرة يومياً بالمسا"),
     B(72, 180, mg=5, en="5 mg chewable once daily in the evening", ar="5 ملغ حبة مضغ مرة يومياً بالمسا"),
     B(180, 1200, mg=10, en="10 mg once daily in the evening", ar="10 ملغ مرة يومياً بالمسا")]},
 ],
 "forms": [],
 "note": ("Tell parents to report nightmares, mood or behaviour changes.", "نبّه الأهل يبلغوا عن الكوابيس أو تغير المزاج أو السلوك.")},

{"id": "prednisolone", "g": "prednisolone", "cat": "allergy", "en": "Prednisolone", "ar": "بريدنيزولون", "minAge": 1,
 "regs": [
   {"en": "Asthma exacerbation", "ar": "نوبة ربو", "mode": "dose", "k": 2, "lo": 1, "n": 1,
    "fq": ("once daily in the morning for 3 days", "مرة يومياً الصبح لمدة 3 أيام"), "mx": 40},
   {"en": "Croup", "ar": "الخانوق", "mode": "dose", "k": 1, "n": 1,
    "fq": ("single dose", "جرعة وحدة"), "mx": 40},
 ],
 "forms": [F("Oral solution 5 mg/5 mL", "محلول فموي 5 ملغ/5 مل", 1), F("Oral solution 15 mg/5 mL", "محلول فموي 15 ملغ/5 مل", 3), F("Tablet 5 mg", "حبة 5 ملغ", 5, "tab")],
 "note": ("Give with food in the morning. Short courses do not need tapering.", "مع الأكل الصبح. الكورسات القصيرة ما بدها تنزيل تدريجي.")},

{"id": "dexamethasone", "g": "dexamethasone", "cat": "allergy", "en": "Dexamethasone (croup)", "ar": "ديكساميثازون (الخانوق)", "minAge": 1,
 "regs": [
   {"en": "Croup", "ar": "الخانوق", "mode": "dose", "k": 0.15, "n": 1,
    "fq": ("single dose by mouth (may repeat after 12 hours)", "جرعة وحدة فموي (ممكن تتكرر بعد 12 ساعة)"), "mx": 10},
 ],
 "forms": [F("Tablet 0.5 mg", "حبة 0.5 ملغ", 0.5, "tab"), F("Injection 4 mg/mL (can be given by mouth)", "حقن 4 ملغ/مل (ممكن ينعطى فموي)", 4)],
 "note": ("Severe croup protocols may use up to 0.6 mg/kg — follow the hospital protocol.", "بروتوكولات الخانوق الشديد ممكن تستعمل لحد 0.6 ملغ/كغ، فالتزم ببروتوكول المستشفى.")},

{"id": "salbutamol", "g": "salbutamol", "cat": "allergy", "en": "Salbutamol (nebulised)", "ar": "سالبيوتامول (رذاذ)", "minAge": 1,
 "regs": [
   {"en": "Acute wheeze / asthma", "ar": "أزيز أو نوبة ربو حادة", "mode": "band", "bands": [
     B(1, 60, en="2.5 mg nebulised; repeat every 20–30 minutes if needed", ar="2.5 ملغ رذاذ، وتتكرر كل 20–30 دقيقة إذا لزم"),
     B(60, 144, en="2.5–5 mg nebulised; repeat every 20–30 minutes if needed", ar="2.5–5 ملغ رذاذ، وتتكرر كل 20–30 دقيقة إذا لزم"),
     B(144, 1200, en="5 mg nebulised; repeat every 20–30 minutes if needed", ar="5 ملغ رذاذ، وتتكرر كل 20–30 دقيقة إذا لزم")]},
 ],
 "forms": [],
 "note": ("A spacer with an inhaler (2–10 puffs) works as well as a nebuliser in mild–moderate attacks.", "البخاخ مع حجرة الاستنشاق (2–10 بخات) بيشتغل زي الرذاذ بالنوبة الخفيفة والمتوسطة.")},

# ---------------------------------------------------------------- GI and worms
{"id": "ondansetron", "g": "ondansetron", "cat": "gi", "en": "Ondansetron (gastroenteritis)", "ar": "أوندانسيترون (التهاب المعدة والأمعاء)", "minAge": 6,
 "regs": [
   {"en": "Vomiting with gastroenteritis", "ar": "تقيؤ مع التهاب المعدة والأمعاء", "mode": "band", "bands": [
     B(6, 1200, 8, 15, mg=2, en="2 mg single dose", ar="2 ملغ جرعة وحدة"),
     B(6, 1200, 15, 30, mg=4, en="4 mg single dose", ar="4 ملغ جرعة وحدة"),
     B(6, 1200, 30, 500, mg=8, en="8 mg single dose", ar="8 ملغ جرعة وحدة")]},
 ],
 "forms": [F("Syrup 4 mg/5 mL", "شراب 4 ملغ/5 مل", 0.8), F("Orodispersible tablet 4 mg", "حبة بتذوب بالفم 4 ملغ", 4, "tab")],
 "note": ("Under 8 kg: specialist advice. Start oral rehydration 15–30 minutes after the dose.", "تحت 8 كغ: رأي اختصاصي. ابدأ محلول الإماهة بعد الجرعة بـ 15–30 دقيقة.")},

{"id": "ors", "g": "ors", "cat": "supp", "en": "Oral rehydration solution (ORS)", "ar": "محلول الإماهة الفموي", "minAge": 0,
 "regs": [
   {"en": "Plan B – some dehydration", "ar": "الخطة B – جفاف بسيط إلى متوسط", "mode": "mlkg", "k": 75,
    "fq": ("over 4 hours, in small frequent sips", "خلال 4 ساعات، رشفات صغيرة ومتكررة")},
   {"en": "Plan A – after each loose stool (no dehydration)", "ar": "الخطة A – بعد كل خروج سائل (بدون جفاف)", "mode": "band", "bands": [
     B(0, 24, en="50–100 mL after each loose stool", ar="50–100 مل بعد كل خروج سائل"),
     B(24, 120, en="100–200 mL after each loose stool", ar="100–200 مل بعد كل خروج سائل"),
     B(120, 1200, en="as much as wanted after each loose stool", ar="قد ما بده بعد كل خروج سائل")]},
 ],
 "forms": [],
 "note": ("Severe dehydration (lethargy, no urine, sunken eyes) needs hospital IV fluids. Add zinc for 10–14 days.", "الجفاف الشديد (خمول، ما في بول، عيون غايرة) بده سوائل وريدية بالمستشفى. وضيف زنك لمدة 10–14 يوم.")},

{"id": "zinc", "g": "zinc", "cat": "supp", "en": "Zinc (diarrhoea)", "ar": "زنك (الإسهال)", "minAge": 0,
 "regs": [
   {"en": "Acute diarrhoea", "ar": "الإسهال الحاد", "mode": "band", "bands": [
     B(0, 6, mg=10, en="10 mg once daily for 10–14 days", ar="10 ملغ مرة يومياً لمدة 10–14 يوم"),
     B(6, 1200, mg=20, en="20 mg once daily for 10–14 days", ar="20 ملغ مرة يومياً لمدة 10–14 يوم")]},
 ],
 "forms": [F("Dispersible tablet 20 mg", "حبة قابلة للتفريق 20 ملغ", 20, "tab")],
 "note": ("Dissolve the tablet in a little water or breast milk.", "ذوّب الحبة بشوية مي أو حليب الأم.")},

{"id": "simethicone", "g": "simethicone", "cat": "gi", "en": "Simethicone", "ar": "سيميثيكون", "minAge": 0,
 "regs": [
   {"en": "Wind, colic", "ar": "الغازات والمغص", "mode": "band", "bands": [
     B(0, 24, mg=20, en="20 mg (0.5 mL of 40 mg/mL) with or after feeds, up to 6 times daily", ar="20 ملغ (0.5 مل من 40 ملغ/مل) مع أو بعد الرضعة، لحد 6 مرات يومياً"),
     B(24, 144, mg=40, en="40 mg four times daily", ar="40 ملغ 4 مرات يومياً"),
     B(144, 1200, mg=80, en="40–125 mg four times daily after meals", ar="40–125 ملغ 4 مرات يومياً بعد الأكل")]},
 ],
 "forms": [F("Drops 40 mg/mL", "نقط 40 ملغ/مل", 40), F("Chewable tablet 40 mg", "حبة مضغ 40 ملغ", 40, "tab")],
 "note": ("Not absorbed; safe with other medicines.", "ما بينمتص؛ وآمن مع الأدوية الثانية.")},

{"id": "lactulose", "g": "lactulose", "cat": "gi", "en": "Lactulose", "ar": "لاكتولوز", "minAge": 1,
 "regs": [
   {"en": "Constipation", "ar": "الإمساك", "mode": "band", "bands": [
     B(1, 12, en="2.5 mL twice daily, adjusted to response", ar="2.5 مل مرتين يومياً، والتعديل حسب الاستجابة"),
     B(12, 60, en="2.5–10 mL daily in 1–2 doses", ar="2.5–10 مل يومياً على 1–2 جرعة"),
     B(60, 216, en="5–20 mL daily in 1–2 doses", ar="5–20 مل يومياً على 1–2 جرعة")]},
 ],
 "forms": [],
 "note": ("Takes up to 48 hours to work; gas is common at the start.", "بياخذ لحد 48 ساعة ليشتغل، والغازات شائعة بالبداية.")},

{"id": "mebendazole", "g": "mebendazole", "cat": "gi", "en": "Mebendazole", "ar": "ميبيندازول", "minAge": 24,
 "regs": [
   {"en": "Threadworm (pinworm)", "ar": "الديدان الدبوسية", "mode": "band", "bands": [
     B(24, 1200, mg=100, en="100 mg single dose; repeat after 2 weeks; treat the whole household", ar="100 ملغ جرعة وحدة؛ وتتكرر بعد أسبوعين؛ وعالج كل البيت")]},
   {"en": "Roundworm, whipworm, hookworm", "ar": "الديدان الأسطوانية والسوطية والخطافية", "mode": "band", "bands": [
     B(24, 1200, mg=100, en="100 mg twice daily for 3 days", ar="100 ملغ مرتين يومياً لمدة 3 أيام")]},
 ],
 "forms": [F("Suspension 100 mg/5 mL", "معلق 100 ملغ/5 مل", 20), F("Chewable tablet 100 mg", "حبة مضغ 100 ملغ", 100, "tab")],
 "note": ("Hygiene (short nails, hand washing, washing bedding) prevents reinfection.", "النظافة (قص الأظافر، غسل الإيدين، غسل الفرشات) بتمنع رجوع العدوى.")},

{"id": "albendazole", "g": "albendazole", "cat": "gi", "en": "Albendazole", "ar": "ألبيندازول", "minAge": 12,
 "regs": [
   {"en": "Intestinal worms", "ar": "ديدان الأمعاء", "mode": "band", "bands": [
     B(12, 24, mg=200, en="200 mg single dose", ar="200 ملغ جرعة وحدة"),
     B(24, 1200, mg=400, en="400 mg single dose", ar="400 ملغ جرعة وحدة")]},
 ],
 "forms": [F("Suspension 200 mg/5 mL", "معلق 200 ملغ/5 مل", 40), F("Tablet 400 mg", "حبة 400 ملغ", 400, "tab")],
 "note": ("Threadworm: repeat after 2 weeks.", "الديدان الدبوسية: كرّر بعد أسبوعين.")},

# ---------------------------------------------------------------- emergency / hospital
{"id": "adrenaline", "g": "adrenaline", "cat": "er", "en": "Adrenaline IM (anaphylaxis)", "ar": "أدرينالين عضل (الصدمة التأقية)", "minAge": 0,
 "regs": [
   {"en": "Anaphylaxis – 1 mg/mL (1:1000) IM, outer thigh", "ar": "الصدمة التأقية – 1 ملغ/مل (1:1000) عضل، الفخذ الخارجي", "mode": "dose", "k": 0.01, "n": 1,
    "fq": ("repeat after 5 minutes if no improvement", "تتكرر بعد 5 دقائق إذا ما في تحسن"), "mx": 0.5},
 ],
 "forms": [F("Ampoule 1 mg/mL (1:1000)", "أمبولة 1 ملغ/مل (1:1000)", 1)],
 "note": ("Age guide: under 6 years 0.15 mg; 6–12 years 0.3 mg; over 12 years 0.5 mg. Never give 1:1000 IV.",
          "دليل العمر: تحت 6 سنين 0.15 ملغ؛ 6–12 سنة 0.3 ملغ؛ فوق 12 سنة 0.5 ملغ. أبداً ما ينعطى تركيز 1:1000 وريدي.")},

{"id": "midazolam", "g": "midazolam", "cat": "er", "en": "Midazolam (seizures)", "ar": "ميدازولام (التشنجات)", "minAge": 3,
 "regs": [
   {"en": "Buccal – prolonged seizure", "ar": "بالخد – تشنج طويل", "mode": "band", "bands": [
     B(3, 12, mg=2.5, en="2.5 mg buccal", ar="2.5 ملغ بالخد"),
     B(12, 60, mg=5, en="5 mg buccal", ar="5 ملغ بالخد"),
     B(60, 120, mg=7.5, en="7.5 mg buccal", ar="7.5 ملغ بالخد"),
     B(120, 1200, mg=10, en="10 mg buccal", ar="10 ملغ بالخد")]},
   {"en": "IM – prolonged seizure", "ar": "عضل – تشنج طويل", "mode": "dose", "k": 0.2, "n": 1,
    "fq": ("single dose; may repeat once after 10 minutes", "جرعة وحدة؛ ممكن تتكرر مرة بعد 10 دقائق"), "mx": 10},
 ],
 "forms": [F("Injection 5 mg/mL", "حقن 5 ملغ/مل", 5)],
 "note": ("Monitor breathing; have bag-valve-mask ready.", "راقب التنفس، وخلّي الأمبو جاهز.")},

{"id": "diazepam", "g": "diazepam", "cat": "er", "en": "Diazepam (seizures)", "ar": "ديازيبام (التشنجات)", "minAge": 1,
 "regs": [
   {"en": "Rectal", "ar": "شرجي", "mode": "band", "bands": [
     B(1, 24, mg=5, en="5 mg rectally", ar="5 ملغ شرجي"),
     B(24, 144, mg=7.5, en="5–10 mg rectally", ar="5–10 ملغ شرجي"),
     B(144, 1200, mg=10, en="10–20 mg rectally", ar="10–20 ملغ شرجي")]},
   {"en": "IV (slowly)", "ar": "وريدي (ببطء)", "mode": "dose", "k": 0.3, "lo": 0.1, "n": 1,
    "fq": ("over 3–5 minutes; may repeat once after 10 minutes", "خلال 3–5 دقائق؛ ممكن تتكرر مرة بعد 10 دقائق"), "mx": 10},
 ],
 "forms": [F("Injection 5 mg/mL", "حقن 5 ملغ/مل", 5), F("Rectal tube 5 mg", "أنبوب شرجي 5 ملغ", 5, "supp"), F("Rectal tube 10 mg", "أنبوب شرجي 10 ملغ", 10, "supp")],
 "note": ("Monitor breathing; respiratory depression is more likely after repeated doses.", "راقب التنفس؛ وتثبيط التنفس أكثر بعد تكرار الجرعات.")},

{"id": "dextrose", "g": "dextrose", "cat": "er", "en": "Glucose 10% (hypoglycaemia)", "ar": "غلوكوز 10% (هبوط السكر)", "minAge": 0,
 "regs": [
   {"en": "IV bolus", "ar": "دفعة وريدية", "mode": "mlkg", "k": 2,
    "fq": ("of glucose 10% (0.2 g/kg) IV, then recheck glucose", "من غلوكوز 10% (0.2 غ/كغ) وريدي، وبعدين أعد فحص السكر")},
 ],
 "forms": [], "note": ("Avoid 50% glucose in children (vein damage).", "تجنب غلوكوز 50% عند الأطفال (أذى الأوردة).")},

{"id": "ceftriaxone", "g": "ceftriaxone", "cat": "er", "en": "Ceftriaxone (IV/IM)", "ar": "سيفترياكسون (وريدي/عضل)", "minAge": 1,
 "regs": [
   {"en": "Serious infections", "ar": "الالتهابات الخطيرة", "mode": "dose", "k": 80, "lo": 50, "n": 1,
    "fq": ("once daily", "مرة يومياً"), "mx": 4000},
   {"en": "Meningitis", "ar": "التهاب السحايا", "mode": "dose", "k": 100, "lo": 80, "n": 1,
    "fq": ("once daily", "مرة يومياً"), "mx": 4000},
 ],
 "forms": [],
 "note": ("Do not give with calcium-containing IV fluids in the same line; avoid in jaundiced neonates.", "لا تعطيه مع سوائل وريدية فيها كالسيوم بنفس الخط؛ ويُتجنب عند المواليد المصابين باليرقان.")},

{"id": "ampicillin", "g": "ampicillin", "cat": "er", "en": "Ampicillin (IV)", "ar": "أمبيسيلين (وريدي)", "minAge": 1,
 "regs": [
   {"en": "Usual dose", "ar": "الجرعة المعتادة", "mode": "dose", "k": 50, "lo": 25, "n": 4,
    "fq": ("every 6 hours", "كل 6 ساعات"), "mx": 2000},
   {"en": "Meningitis", "ar": "التهاب السحايا", "mode": "dose", "k": 100, "n": 4,
    "fq": ("every 6 hours", "كل 6 ساعات"), "mx": 2000},
 ],
 "forms": [], "note": ("Neonates: dosing interval depends on age — follow neonatal protocol.", "المواليد: الفترة بين الجرعات حسب العمر، فالتزم ببروتوكول حديثي الولادة.")},

{"id": "gentamicin", "g": "gentamicin", "cat": "er", "en": "Gentamicin (IV, once daily)", "ar": "جنتامايسين (وريدي، مرة يومياً)", "minAge": 1,
 "regs": [
   {"en": "Once-daily dosing", "ar": "مرة يومياً", "mode": "dose", "k": 7, "n": 1,
    "fq": ("once daily; adjust by trough level (<1 mg/L)", "مرة يومياً؛ والتعديل حسب مستوى القاع (أقل من 1 ملغ/لتر)")},
 ],
 "forms": [F("Injection 40 mg/mL", "حقن 40 ملغ/مل", 40), F("Injection 10 mg/mL (paediatric)", "حقن 10 ملغ/مل (أطفال)", 10)],
 "note": ("Check kidney function and levels; avoid with other nephrotoxic drugs.", "افحص الكلى والمستويات، وتجنبه مع الأدوية الثانية السامة للكلى.")},
]
