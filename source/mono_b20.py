# Batch 20 – Infections: antifungals
EN = r"""
@fluconazole
frm: Capsules 50, 150, 200 mg; suspension 50 mg/5 mL; infusion 2 mg/mL (Diflucan)
moa: Triazole: inhibits fungal CYP51 (lanosterol 14α-demethylase) → ↓ ergosterol synthesis → fungistatic against Candida (not C. krusei; reduced C. glabrata) and Cryptococcus; no mould activity.
ind: Vaginal candidiasis; Oropharyngeal and oesophageal candidiasis; Candidaemia (step-down or in stable patients with susceptible species); Cryptococcal meningitis (consolidation and maintenance); Antifungal prophylaxis (stem-cell transplant, ICU high-risk); Candida UTI
dose: Vaginal thrush: 150 mg single dose (recurrent: 150 mg every 72 hours × 3, then weekly for 6 months) | Oropharyngeal: 50–100 mg daily for 7–14 days | Oesophageal: 200–400 mg daily for 14–21 days | Candidaemia: 800 mg loading then 400 mg daily (6 mg/kg) for 14 days after clearance | Cryptococcal consolidation: 400–800 mg daily for 8 weeks, then 200 mg maintenance | Renal (CrCl ≤50): halve the dose after loading
max: 800 mg/day (higher in cryptococcal regimens)
tox: Hallucinations and paranoid behaviour (high doses); QT prolongation; hepatotoxicity.
anti: No antidote. Supportive; haemodialysis removes ~50%.
ade: Nausea; Abdominal pain; Headache; Rash; Raised liver enzymes
sade: Hepatotoxicity (rarely fatal); QT prolongation and torsades; Exfoliative skin reactions; Adrenal insufficiency (rare); Alopecia (long-term high dose)
ci: With QT-prolonging CYP3A4 substrates (cisapride, pimozide, quinidine, erythromycin); Hypersensitivity to azoles
prec: Hepatic impairment; Renal impairment; QT risk factors; Many interactions (moderate CYP3A4, strong CYP2C9/2C19 inhibitor)
preg: Avoid high doses and long courses (malformations); single 150 mg dose — prefer topical in pregnancy. Compatible with breastfeeding.
mon: LFTs with long courses; ECG if risk factors; renal function
ix: Warfarin — markedly increased INR (CYP2C9); Phenytoin — raised levels; Sulfonylureas — hypoglycaemia; Simvastatin, atorvastatin — myopathy; Tacrolimus, ciclosporin — raised levels; QT-prolonging drugs — torsades; Clopidogrel — reduced activation (CYP2C19); Rifampicin — reduced fluconazole
pearl: One fluconazole capsule can push a warfarin patient's INR sky-high — check INR within a few days.

@voriconazole
frm: Tablets 50, 200 mg; suspension 40 mg/mL; powder for infusion 200 mg (Vfend)
moa: Triazole: inhibits fungal CYP51 → ↓ ergosterol; fungicidal against Aspergillus; broad activity including Candida (fluconazole-resistant), Fusarium, Scedosporium; no activity against Mucorales.
ind: Invasive aspergillosis (first-line); Candidaemia and invasive candidiasis (fluconazole-resistant species, step-down); Serious Fusarium and Scedosporium infections; Antifungal prophylaxis in high-risk haematology patients
dose: IV: 6 mg/kg every 12 hours for 2 doses, then 4 mg/kg every 12 hours | Oral: 400 mg every 12 hours for 2 doses, then 200 mg every 12 hours (≥40 kg) on an empty stomach | Levels: trough 1–5.5 mg/L (check after 5 days) | Hepatic impairment (Child–Pugh A/B): same loading, halve maintenance | Renal (CrCl <50): oral preferred (IV vehicle SBECD accumulates)
max: 300 mg twice daily orally (with levels); IV per weight and levels
tox: Visual disturbances, hallucinations, encephalopathy, hepatotoxicity, QT prolongation.
anti: No antidote. Supportive; haemodialysis removes the IV vehicle (SBECD), not much voriconazole.
ade: Visual disturbance (blurred, altered colour, photopsia — ~30%, transient); Photosensitivity rash; Raised liver enzymes; Nausea; Hallucinations; Peripheral oedema
sade: Hepatotoxicity; QT prolongation and torsades; Squamous cell carcinoma and melanoma with long-term photosensitivity; Periostitis and fluorosis (long-term); Neurotoxicity at high levels; SJS/TEN
ci: With rifampicin, carbamazepine, long-acting barbiturates, efavirenz (standard dose), ritonavir (high dose), sirolimus, ergot alkaloids, St John's wort, pimozide, quinidine
prec: Therapeutic drug monitoring (CYP2C19 polymorphism); Sun protection and skin checks; Hepatic impairment; QT risk; Driving (visual effects)
preg: Avoid (teratogenic in animals) unless benefit clearly outweighs risk. Avoid in breastfeeding.
mon: Trough levels, LFTs weekly at start, renal function (IV), ECG, electrolytes, visual and skin effects
ix: CYP3A4 substrates — markedly raised levels (tacrolimus — reduce by two-thirds, ciclosporin — halve, sirolimus — contraindicated); Statins, benzodiazepines (midazolam), opioids, vinca alkaloids — toxicity; Warfarin — increased INR; Omeprazole — raised levels of both; Rifampicin, phenytoin, carbamazepine — markedly reduced voriconazole
pearl: Warn patients that voriconazole can briefly change colour vision and cause sunburn — both are expected, but skin needs strict sun protection.

@isavuconazole
frm: Capsules 100 mg (as isavuconazonium sulfate 186 mg); powder for infusion 200 mg (Cresemba)
moa: Triazole (prodrug isavuconazonium → isavuconazole): inhibits fungal CYP51 → ↓ ergosterol; active against Aspergillus and Mucorales; long half-life.
ind: Invasive aspergillosis; Mucormycosis (when amphotericin B is inappropriate, or step-down); Antifungal prophylaxis (off-label)
dose: Loading: 200 mg (as isavuconazole) every 8 hours for 6 doses (48 hours), orally or IV | Maintenance: 200 mg once daily starting 12–24 hours after the last loading dose | Oral and IV doses are equivalent; capsules with or without food | No renal adjustment; caution in severe hepatic impairment
max: 200 mg/day maintenance
tox: Limited data — headache, dizziness, QT shortening, GI upset.
anti: No antidote. Supportive care.
ade: Nausea and vomiting; Diarrhoea; Raised liver enzymes; Headache; Hypokalaemia; Peripheral oedema
sade: Hepatotoxicity; Infusion reactions (hypotension, dyspnoea, chills); QT shortening; Severe skin reactions
ci: Familial short QT syndrome; With strong CYP3A4 inducers (rifampicin, carbamazepine, phenytoin, St John's wort) or strong inhibitors (ketoconazole, high-dose ritonavir); Hypersensitivity to azoles
prec: Hepatic impairment; Fewer interactions than voriconazole but still a moderate CYP3A4 inhibitor; In-line filter for IV infusion
preg: Avoid unless essential. Avoid in breastfeeding.
mon: LFTs, ECG if needed, electrolytes
ix: Tacrolimus, ciclosporin, sirolimus — raised levels (monitor); Digoxin — raised levels; Mycophenolate — raised levels; Strong CYP3A4 inducers — contraindicated; Atorvastatin — monitor
pearl: Isavuconazole covers Mucorales and shortens rather than prolongs QT — a useful option when voriconazole is unsuitable.

@amphotericin-b-liposomal
frm: Powder for infusion 50 mg (AmBisome)
moa: Polyene: binds ergosterol in fungal cell membranes → pores → leakage of ions and cell death (fungicidal); liposomal form reduces nephrotoxicity and infusion reactions.
ind: Mucormycosis (first-line); Cryptococcal meningitis (induction, with flucytosine); Invasive aspergillosis and candidiasis (alternative or refractory); Empirical therapy in persistent febrile neutropenia; Visceral leishmaniasis; Histoplasmosis and other endemic mycoses (severe)
dose: Invasive fungal infection: 3 mg/kg IV once daily | Mucormycosis: 5–10 mg/kg/day | Cryptococcal meningitis: 3–4 mg/kg/day with flucytosine (or single 10 mg/kg dose in some HIV regimens) | Febrile neutropenia: 3 mg/kg/day | Visceral leishmaniasis: 3 mg/kg on days 1–5, 14 and 21 | Test dose: 1 mg over 10 minutes before first infusion | Infusion: over 30–60 minutes; in glucose 5% only (never saline)
max: 10 mg/kg/day
tox: Nephrotoxicity, hypokalaemia, hypomagnesaemia, arrhythmias, cardiac arrest (mainly conventional amphotericin overdose — do not confuse products).
anti: No antidote. Supportive; electrolyte replacement; not dialysable.
ade: Infusion reactions (fever, chills, rigors); Hypokalaemia and hypomagnesaemia; Raised creatinine; Nausea; Back or chest pain during infusion (liposome reaction)
sade: Nephrotoxicity (less than conventional); Severe hypokalaemia and arrhythmias; Anaphylaxis; Anaemia
ci: Hypersensitivity to amphotericin or excipients (unless benefit outweighs risk)
prec: Never mix up liposomal (3–5 mg/kg) with conventional amphotericin (max 1–1.5 mg/kg) — fatal overdose; Pre-hydrate with saline (before or after, not in the same line); Premedicate for infusion reactions; Other nephrotoxins
preg: Use if needed (preferred antifungal for serious infection in pregnancy). Limited data in breastfeeding.
mon: Creatinine, K⁺, Mg²⁺ daily initially; FBC; LFTs
ix: Aminoglycosides, ciclosporin, tacrolimus, vancomycin, foscarnet — nephrotoxicity; Corticosteroids and diuretics — hypokalaemia; Digoxin — toxicity with hypokalaemia; Neuromuscular blockers — enhanced by hypokalaemia; Flucytosine — synergy but more toxicity (monitor levels)
pearl: Liposomal and conventional amphotericin have very different doses — a mix-up can kill, so prescribe by brand and mg/kg.

@anidulafungin
frm: Powder for infusion 100 mg (Ecalta, Eraxis)
moa: Echinocandin: inhibits β-(1,3)-D-glucan synthase → disrupts fungal cell-wall synthesis; fungicidal against Candida (including azole-resistant), fungistatic against Aspergillus; degraded chemically in plasma (no hepatic metabolism).
ind: Candidaemia and invasive candidiasis (first-line in critically ill or unstable patients); Oesophageal candidiasis
dose: Candidaemia: 200 mg IV loading on day 1, then 100 mg once daily | Duration: at least 14 days after the last positive blood culture and resolution of symptoms; step down to fluconazole after 5–7 days if stable and susceptible | Infusion rate: ≤1.1 mg/min (≈ 3 hours for 200 mg) to avoid histamine reactions | No renal or hepatic adjustment
max: 200 mg/day
tox: Limited data — histamine-mediated reactions with fast infusion; hepatotoxicity.
anti: No antidote. Supportive care; not dialysable.
ade: Diarrhoea; Nausea; Hypokalaemia; Raised liver enzymes; Headache
sade: Infusion reactions (flushing, rash, hypotension, bronchospasm — rate-related); Hepatotoxicity; Anaphylaxis
ci: Hypersensitivity to echinocandins; Hereditary fructose intolerance (some formulations contain fructose)
prec: Infuse slowly; Liver disease (monitor); Poor CNS, eye and urine penetration (not for endophthalmitis, meningitis or Candida UTI)
preg: Avoid unless needed. Avoid in breastfeeding.
mon: LFTs, blood cultures, potassium
ix: Few significant interactions (not CYP metabolised); Ciclosporin — slight increase in anidulafungin
pearl: Echinocandins don't reach the eye, brain or urine well — choose another agent for Candida endophthalmitis, meningitis or UTI.

@micafungin
frm: Powder for infusion 50 mg, 100 mg (Mycamine)
moa: Echinocandin: inhibits β-(1,3)-D-glucan synthase → fungicidal against Candida, fungistatic against Aspergillus.
ind: Candidaemia and invasive candidiasis; Oesophageal candidiasis; Prophylaxis of Candida infection in stem-cell transplant recipients and neutropenic patients
dose: Candidaemia: 100 mg IV once daily (≥40 kg; 2 mg/kg if <40 kg) | Oesophageal candidiasis: 150 mg once daily | Prophylaxis: 50 mg once daily | Infusion: over 1 hour | No loading dose; no renal or hepatic adjustment
max: 200 mg/day (some up to 300 mg)
tox: Limited data.
anti: No antidote. Supportive care.
ade: Nausea; Phlebitis; Raised liver enzymes; Hypokalaemia; Rash
sade: Hepatotoxicity; Haemolysis and haemolytic anaemia; Renal impairment; Anaphylaxis and histamine-type reactions
ci: Hypersensitivity to echinocandins
prec: Hepatic tumours reported in rats with long-term use — weigh benefit for long courses; Monitor liver function
preg: Avoid unless needed. Avoid in breastfeeding.
mon: LFTs, renal function, FBC (haemolysis)
ix: Sirolimus, nifedipine, itraconazole — raised levels of these drugs (monitor)
pearl: Micafungin needs no loading dose — unlike caspofungin and anidulafungin.

@caspofungin
frm: Powder for infusion 50 mg, 70 mg (Cancidas)
moa: Echinocandin: inhibits β-(1,3)-D-glucan synthase → fungicidal against Candida, fungistatic against Aspergillus.
ind: Candidaemia and invasive candidiasis; Invasive aspergillosis (refractory or intolerant to other therapy); Empirical therapy in febrile neutropenia; Oesophageal candidiasis
dose: Adult: 70 mg IV loading on day 1, then 50 mg once daily (70 mg daily if >80 kg) | Moderate hepatic impairment (Child–Pugh B): 70 mg loading, then 35 mg daily | With enzyme inducers (rifampicin, carbamazepine, phenytoin): 70 mg daily | Child: 70 mg/m² day 1, then 50 mg/m² daily (max 70 mg) | Infusion: over 1 hour
max: 70 mg/day
tox: Limited data.
anti: No antidote. Supportive; not dialysable.
ade: Fever; Phlebitis; Raised liver enzymes; Hypokalaemia; Rash; Headache
sade: Hepatotoxicity (more with ciclosporin); Histamine-type infusion reactions; Anaphylaxis; Severe skin reactions
ci: Hypersensitivity to echinocandins
prec: Hepatic impairment (dose reduction); Ciclosporin co-administration — monitor LFTs
preg: Avoid unless needed. Avoid in breastfeeding.
mon: LFTs, potassium, blood cultures
ix: Ciclosporin — raised caspofungin and transaminases; Tacrolimus — reduced tacrolimus levels (~20%); Rifampicin, carbamazepine, phenytoin, efavirenz, dexamethasone — reduced caspofungin (increase to 70 mg daily)
pearl: Caspofungin on rifampicin or other inducers needs 70 mg daily, not 50 mg.

@miconazole
frm: Cream 2%; oral gel 20 mg/g (Daktarin); vaginal cream 2% and pessaries 100, 200, 1200 mg; powder; with hydrocortisone (Daktacort)
moa: Imidazole: inhibits fungal CYP51 (↓ ergosterol) → fungistatic (fungicidal at high local concentrations); also some Gram-positive antibacterial activity.
ind: Oral candidiasis (gel) and angular cheilitis; Dermatophyte skin infections (tinea corporis, cruris, pedis) and cutaneous candidiasis; Vaginal candidiasis; Napkin dermatitis with Candida (with hydrocortisone)
dose: Oral gel adult: 2.5 mL (½ spoon) four times daily after food, kept in the mouth as long as possible, for 7 days after symptoms clear | Infant ≥4 months: 1.25 mL four times daily, applied in small portions (choking risk — not for <4 months) | Skin: apply twice daily, continue 10 days after clearance (2–6 weeks for tinea) | Vaginal: 200 mg pessary nightly for 3 nights, 100 mg for 7 nights, or 1,200 mg once
max: Oral gel 10 mL/day (adults)
tox: Systemic absorption from oral gel can cause significant drug interactions.
anti: Not needed.
ade: Local irritation and burning; Nausea (oral gel); Rash
sade: Choking in infants (oral gel); Serious interactions from oral gel (warfarin, sulfonylureas); Allergic contact dermatitis
ci: Oral gel: infants <4 months or with impaired swallowing; Oral gel with warfarin, CYP3A4 substrates with QT risk (pimozide, quinidine), simvastatin, lovastatin, triazolam, ergot alkaloids; Hypersensitivity to imidazoles
prec: Oral gel is absorbed — check interactions; Vaginal products may damage latex condoms and diaphragms; Hepatic impairment (oral gel)
preg: Topical and vaginal use acceptable (prefer 7-day vaginal course). Compatible with breastfeeding (clean nipple before feeding if used there).
mon: INR within days if oral gel is used with warfarin (better to avoid)
ix: Warfarin — major INR rise with oral gel (bleeding deaths reported) — contraindicated; Sulfonylureas — hypoglycaemia; Simvastatin and lovastatin — rhabdomyolysis; Phenytoin — raised levels; Tacrolimus and ciclosporin — raised levels
pearl: Daktarin oral gel is systemically absorbed — it has caused fatal bleeding with warfarin, so ask about anticoagulants before selling it.
"""

AR = r"""
@fluconazole
frm: كبسولات 50، 150، 200 ملغ؛ معلق 50 ملغ/5 مل؛ تسريب 2 ملغ/مل (Diflucan)
moa: تريازول: بيثبط إنزيم CYP51 الفطري (لانوستيرول 14α-ديميثيلاز)، فبيقل تصنيع الإرغوستيرول، فبيوقف نمو المبيضات (مش C. krusei؛ وأقل ضد C. glabrata) والمستخفيات؛ وما إله فعالية ضد العفن.
ind: الفطريات المهبلية; فطريات الفم والبلعوم والمريء; المبيضات بالدم (تحويل أو بالمرضى المستقرين مع أنواع حساسة); التهاب السحايا بالمستخفيات (التثبيت والمداومة); الوقاية من الفطريات (زراعة الخلايا الجذعية، العناية الحثيثة عالية الخطورة); التهاب المسالك البولية بالمبيضات
dose: الفطريات المهبلية: 150 ملغ جرعة وحدة (المتكررة: 150 ملغ كل 72 ساعة × 3، ثم أسبوعياً لمدة 6 شهور) | الفم والبلعوم: 50–100 ملغ يومياً لمدة 7–14 يوم | المريء: 200–400 ملغ يومياً لمدة 14–21 يوم | المبيضات بالدم: 800 ملغ تحميل ثم 400 ملغ يومياً (6 ملغ/كغ) لمدة 14 يوم بعد تنظيف الدم | تثبيت المستخفيات: 400–800 ملغ يومياً لمدة 8 أسابيع، ثم 200 ملغ مداومة | الكلى (CrCl 50 أو أقل): نص الجرعة بعد التحميل
max: 800 ملغ يومياً (أعلى بأنظمة المستخفيات)
tox: هلوسات وسلوك ارتيابي (الجرعات العالية)؛ إطالة QT؛ وسمية كبدية.
anti: لا يوجد ترياق. علاج داعم؛ والغسيل الكلوي بيشيل حوالي 50%.
ade: غثيان; ألم بطن; صداع; طفح جلدي; ارتفاع إنزيمات الكبد
sade: سمية كبدية (نادراً قاتلة); إطالة QT وتورساد; تفاعلات جلدية تقشرية; قصور الكظر (نادر); تساقط الشعر (جرعات عالية طويلة)
ci: مع أدوية CYP3A4 اللي بتطوّل QT (سيسابرايد، بيموزايد، كينيدين، إريثرومايسين); فرط الحساسية للآزولات
prec: القصور الكبدي; القصور الكلوي; عوامل خطر QT; تداخلات كثيرة (مثبط متوسط لـ CYP3A4 وقوي لـ CYP2C9/2C19)
preg: تجنب الجرعات العالية والكورسات الطويلة (تشوهات)؛ وجرعة 150 ملغ الوحدة، والموضعي أفضل بالحمل. مسموح بالرضاعة.
mon: وظائف الكبد مع الكورسات الطويلة؛ والتخطيط إذا في عوامل خطر؛ ووظائف الكلى
ix: الوارفارين: ارتفاع كبير بالـ INR (CYP2C9); الفينيتوين: يرتفع مستواه; السلفونيل يوريا: هبوط سكر; السيمفاستاتين والأتورفاستاتين: اعتلال عضلي; التاكروليمس والسيكلوسبورين: يرتفع مستواهم; الأدوية اللي بتطوّل QT: تورساد; الكلوبيدوغريل: يقل تنشيطه (CYP2C19); الريفامبيسين: ينزل الفلوكونازول
pearl: كبسولة فلوكونازول وحدة ممكن ترفع INR مريض الوارفارين كثير، فافحص الـ INR خلال كم يوم.

@voriconazole
frm: أقراص 50، 200 ملغ؛ معلق 40 ملغ/مل؛ مسحوق للتسريب 200 ملغ (Vfend)
moa: تريازول: بيثبط CYP51 الفطري فبيقل الإرغوستيرول؛ قاتل للرشاشيات؛ طيفه واسع بما فيه المبيضات (المقاومة للفلوكونازول) والمغزلاوية والسيدوسبوريوم؛ وما إله فعالية ضد العفنيات (Mucorales).
ind: داء الرشاشيات الغازي (الخط الأول); المبيضات بالدم والغازية (الأنواع المقاومة للفلوكونازول، التحويل); التهابات المغزلاوية والسيدوسبوريوم الخطيرة; الوقاية من الفطريات لمرضى أمراض الدم عاليي الخطورة
dose: وريدي: 6 ملغ/كغ كل 12 ساعة لجرعتين، ثم 4 ملغ/كغ كل 12 ساعة | فموي: 400 ملغ كل 12 ساعة لجرعتين، ثم 200 ملغ كل 12 ساعة (40 كغ وفوق) على معدة فاضية | المستويات: القاع 1–5.5 ملغ/لتر (افحص بعد 5 أيام) | القصور الكبدي (تشايلد بيو A/B): نفس التحميل، ونص المداومة | الكلى (CrCl أقل من 50): الفموي أفضل (مادة SBECD الحاملة بالوريدي بتتراكم)
max: 300 ملغ مرتين يومياً فموي (مع المستويات)؛ والوريدي حسب الوزن والمستويات
tox: اضطرابات بصرية، هلوسات، اعتلال دماغي، سمية كبدية، وإطالة QT.
anti: لا يوجد ترياق. علاج داعم؛ والغسيل الكلوي بيشيل المادة الحاملة (SBECD)، ومش كثير فوريكونازول.
ade: اضطراب الرؤية (تشوش، تغير الألوان، ومضات، حوالي 30%، مؤقت); طفح من التحسس للشمس; ارتفاع إنزيمات الكبد; غثيان; هلوسات; وذمة طرفية
sade: سمية كبدية; إطالة QT وتورساد; سرطان الخلايا الحرشفية والميلانوما مع التحسس للشمس الطويل; التهاب السمحاق والتسمم بالفلور (الاستعمال الطويل); سمية عصبية بالمستويات العالية; SJS/TEN
ci: مع الريفامبيسين والكاربامازيبين والباربيتورات طويلة المفعول والإيفافيرينز (الجرعة المعيارية) والريتونافير (جرعة عالية) والسيروليمس وقلويدات الإرغوت ونبتة سانت جون والبيموزايد والكينيدين
prec: مراقبة مستوى الدواء (تعدد أشكال CYP2C19); الحماية من الشمس وفحص الجلد; القصور الكبدي; خطر QT; السواقة (التأثيرات البصرية)
preg: يُتجنب (مشوه للأجنة عند الحيوانات) إلا إذا الفائدة أكبر بوضوح. يُتجنب بالرضاعة.
mon: مستويات القاع، ووظائف الكبد أسبوعياً بالبداية، ووظائف الكلى (الوريدي)، والتخطيط، والأملاح، والتأثيرات البصرية والجلدية
ix: أدوية CYP3A4: يرتفع مستواها كثير (التاكروليمس: خفّض للثلث؛ السيكلوسبورين: نص الجرعة؛ السيروليمس: ممنوع); الستاتينات والبنزوديازيبينات (الميدازولام) والأفيونات وقلويدات الفينكا: سمية; الوارفارين: ارتفاع INR; الأوميبرازول: يرتفع مستوى الاثنين; الريفامبيسين والفينيتوين والكاربامازيبين: نزول كبير بالفوريكونازول
pearl: نبّه المرضى إن الفوريكونازول ممكن يغير رؤية الألوان لفترة قصيرة ويعمل حروق شمس، والاثنين متوقعين، بس الجلد بده حماية صارمة من الشمس.

@isavuconazole
frm: كبسولات 100 ملغ (إيزافوكونازونيوم سلفات 186 ملغ)؛ مسحوق للتسريب 200 ملغ (Cresemba)
moa: تريازول (دواء أولي إيزافوكونازونيوم بيتحول لإيزافوكونازول): بيثبط CYP51 الفطري فبيقل الإرغوستيرول؛ فعال ضد الرشاشيات والعفنيات (Mucorales)؛ وعمره النصفي طويل.
ind: داء الرشاشيات الغازي; داء الفطريات العفنية (لما الأمفوتيريسين ب مش مناسب، أو للتحويل); الوقاية من الفطريات (خارج النشرة)
dose: التحميل: 200 ملغ (إيزافوكونازول) كل 8 ساعات لـ 6 جرعات (48 ساعة)، فموي أو وريدي | المداومة: 200 ملغ مرة يومياً ابتداءً من 12–24 ساعة بعد آخر جرعة تحميل | الجرعات الفموية والوريدية متساوية؛ والكبسولات مع أو بدون أكل | ما في تعديل كلوي؛ وبحذر بالقصور الكبدي الشديد
max: 200 ملغ يومياً مداومة
tox: المعلومات محدودة: صداع، دوخة، قصر QT، واضطراب هضمي.
anti: لا يوجد ترياق. علاج داعم.
ade: غثيان وتقيؤ; إسهال; ارتفاع إنزيمات الكبد; صداع; نقص البوتاسيوم; وذمة طرفية
sade: سمية كبدية; تفاعلات التسريب (هبوط ضغط، ضيق نفس، رجفة); قصر QT; تفاعلات جلدية شديدة
ci: متلازمة QT القصير العائلية; مع المحفزات القوية لـ CYP3A4 (ريفامبيسين، كاربامازيبين، فينيتوين، نبتة سانت جون) أو المثبطات القوية (كيتوكونازول، ريتونافير بجرعة عالية); فرط الحساسية للآزولات
prec: القصور الكبدي; تداخلاته أقل من الفوريكونازول بس لسا مثبط متوسط لـ CYP3A4; فلتر على الخط للتسريب الوريدي
preg: يُتجنب إلا إذا ضروري. يُتجنب بالرضاعة.
mon: وظائف الكبد، والتخطيط إذا لزم، والأملاح
ix: التاكروليمس والسيكلوسبورين والسيروليمس: يرتفع مستواهم (راقب); الديجوكسين: يرتفع مستواه; الميكوفينولات: يرتفع مستواه; المحفزات القوية لـ CYP3A4: ممنوع الجمع; الأتورفاستاتين: راقب
pearl: الإيزافوكونازول بيغطي العفنيات وبيقصّر QT بدل ما يطوّله، فخيار مفيد لما الفوريكونازول مش مناسب.

@amphotericin-b-liposomal
frm: مسحوق للتسريب 50 ملغ (AmBisome)
moa: بوليين: بيرتبط بالإرغوستيرول بأغشية خلايا الفطريات فبيعمل ثقوب، فبيصير تسرب أيونات وموت الخلية (قاتل للفطريات)؛ والشكل الليبوزومي بيقلل السمية الكلوية وتفاعلات التسريب.
ind: داء الفطريات العفنية (الخط الأول); التهاب السحايا بالمستخفيات (العلاج الأولي، مع الفلوسيتوزين); داء الرشاشيات والمبيضات الغازي (بديل أو مقاوم); العلاج التجريبي بالحمى المستمرة مع نقص العدلات; اللشمانيا الحشوية; داء النوسجات والفطريات المستوطنة الثانية (الشديدة)
dose: الالتهاب الفطري الغازي: 3 ملغ/كغ وريدي مرة يومياً | الفطريات العفنية: 5–10 ملغ/كغ يومياً | التهاب السحايا بالمستخفيات: 3–4 ملغ/كغ يومياً مع الفلوسيتوزين (أو جرعة وحدة 10 ملغ/كغ ببعض أنظمة الـ HIV) | الحمى مع نقص العدلات: 3 ملغ/كغ يومياً | اللشمانيا الحشوية: 3 ملغ/كغ بالأيام 1–5 و14 و21 | جرعة اختبار: 1 ملغ خلال 10 دقائق قبل أول تسريب | التسريب: خلال 30–60 دقيقة؛ وبغلوكوز 5% بس (أبداً مش ملحي)
max: 10 ملغ/كغ يومياً
tox: سمية كلوية، نقص بوتاسيوم، نقص مغنيسيوم، اضطراب نظم، وتوقف قلب (غالباً جرعة زايدة من الأمفوتيريسين التقليدي، فلا تخلط بين المستحضرات).
anti: لا يوجد ترياق. علاج داعم؛ تعويض الأملاح؛ وما بينسحب بالغسيل.
ade: تفاعلات التسريب (حرارة، قشعريرة، رجفة); نقص البوتاسيوم والمغنيسيوم; ارتفاع الكرياتينين; غثيان; ألم ظهر أو صدر خلال التسريب (تفاعل الليبوزوم)
sade: سمية كلوية (أقل من التقليدي); نقص بوتاسيوم شديد واضطراب نظم; صدمة تأقية; فقر دم
ci: فرط الحساسية للأمفوتيريسين أو المواد المضافة (إلا إذا الفائدة أكبر من الخطر)
prec: أبداً ما تخلط بين الليبوزومي (3–5 ملغ/كغ) والأمفوتيريسين التقليدي (بحد أقصى 1–1.5 ملغ/كغ)، جرعة زايدة قاتلة; إماهة مسبقة بالملحي (قبل أو بعد، مش بنفس الخط); أدوية مسبقة لتفاعلات التسريب; الأدوية الثانية السامة للكلى
preg: يُستعمل إذا لزم (مضاد الفطريات المفضل للالتهابات الخطيرة بالحمل). معلومات محدودة بالرضاعة.
mon: الكرياتينين والبوتاسيوم والمغنيسيوم يومياً بالبداية؛ وتعداد الدم؛ ووظائف الكبد
ix: الأمينوغليكوزيدات والسيكلوسبورين والتاكروليمس والفانكومايسين والفوسكارنيت: سمية كلوية; الكورتيزونات والمدرات: نقص بوتاسيوم; الديجوكسين: سمية مع نقص البوتاسيوم; مرخيات العضلات العصبية: تأثير أقوى مع نقص البوتاسيوم; الفلوسيتوزين: تآزر بس سمية أكثر (راقب المستويات)
pearl: الأمفوتيريسين الليبوزومي والتقليدي جرعاتهم مختلفة كثير، والخلط ممكن يقتل، فاكتب الماركة والملغ/كغ.

@anidulafungin
frm: مسحوق للتسريب 100 ملغ (Ecalta، Eraxis)
moa: إكينوكاندين: بيثبط إنزيم β-(1,3)-D-غلوكان سينثاز فبيخرب تصنيع جدار الخلية الفطرية؛ قاتل للمبيضات (بما فيها المقاومة للآزولات)، وموقف لنمو الرشاشيات؛ وبيتكسر كيميائياً بالبلازما (ما بيتكسر بالكبد).
ind: المبيضات بالدم والغازية (الخط الأول بالمرضى الحرجين أو غير المستقرين); فطريات المريء
dose: المبيضات بالدم: 200 ملغ وريدي تحميل باليوم الأول، ثم 100 ملغ مرة يومياً | المدة: 14 يوم على الأقل بعد آخر زراعة دم إيجابية وزوال الأعراض؛ والتحويل للفلوكونازول بعد 5–7 أيام إذا مستقر وحساس | سرعة التسريب: 1.1 ملغ بالدقيقة أو أقل (حوالي 3 ساعات لـ 200 ملغ) لتجنب تفاعلات الهيستامين | ما في تعديل كلوي أو كبدي
max: 200 ملغ يومياً
tox: المعلومات محدودة؛ تفاعلات الهيستامين مع التسريب السريع؛ وسمية كبدية.
anti: لا يوجد ترياق. علاج داعم؛ وما بينسحب بالغسيل.
ade: إسهال; غثيان; نقص البوتاسيوم; ارتفاع إنزيمات الكبد; صداع
sade: تفاعلات التسريب (احمرار، طفح، هبوط ضغط، تشنج قصبات، مرتبطة بالسرعة); سمية كبدية; صدمة تأقية
ci: فرط الحساسية للإكينوكاندينات; عدم تحمل الفركتوز الوراثي (بعض المستحضرات فيها فركتوز)
prec: سرّب ببطء; أمراض الكبد (راقب); اختراقه ضعيف للجهاز العصبي والعين والبول (مش لالتهاب باطن العين أو السحايا أو المسالك بالمبيضات)
preg: يُتجنب إلا إذا لزم. يُتجنب بالرضاعة.
mon: وظائف الكبد وزراعات الدم والبوتاسيوم
ix: تداخلات مهمة قليلة (ما بيتكسر بـ CYP); السيكلوسبورين: زيادة بسيطة بالأنيدولافنجين
pearl: الإكينوكاندينات ما بتوصل منيح للعين والدماغ والبول، فاختار دوا ثاني لالتهاب باطن العين أو السحايا أو المسالك بالمبيضات.

@micafungin
frm: مسحوق للتسريب 50 ملغ، 100 ملغ (Mycamine)
moa: إكينوكاندين: بيثبط β-(1,3)-D-غلوكان سينثاز، فبيقتل المبيضات وبيوقف نمو الرشاشيات.
ind: المبيضات بالدم والغازية; فطريات المريء; الوقاية من المبيضات بمرضى زراعة الخلايا الجذعية ونقص العدلات
dose: المبيضات بالدم: 100 ملغ وريدي مرة يومياً (40 كغ وفوق؛ 2 ملغ/كغ إذا أقل من 40 كغ) | فطريات المريء: 150 ملغ مرة يومياً | الوقاية: 50 ملغ مرة يومياً | التسريب: خلال ساعة | ما في جرعة تحميل؛ وما في تعديل كلوي أو كبدي
max: 200 ملغ يومياً (عند البعض لحد 300 ملغ)
tox: المعلومات محدودة.
anti: لا يوجد ترياق. علاج داعم.
ade: غثيان; التهاب الوريد; ارتفاع إنزيمات الكبد; نقص البوتاسيوم; طفح جلدي
sade: سمية كبدية; انحلال الدم وفقر دم انحلالي; قصور كلوي; صدمة تأقية وتفاعلات شبيهة بالهيستامين
ci: فرط الحساسية للإكينوكاندينات
prec: انذكرت أورام كبدية عند الجرذان مع الاستعمال الطويل، فوازن الفائدة بالكورسات الطويلة; راقب وظائف الكبد
preg: يُتجنب إلا إذا لزم. يُتجنب بالرضاعة.
mon: وظائف الكبد والكلى وتعداد الدم (الانحلال)
ix: السيروليمس والنيفيديبين والإيتراكونازول: يرتفع مستواهم (راقب)
pearl: الميكافنجين ما بيحتاج جرعة تحميل، عكس الكاسبوفنجين والأنيدولافنجين.

@caspofungin
frm: مسحوق للتسريب 50 ملغ، 70 ملغ (Cancidas)
moa: إكينوكاندين: بيثبط β-(1,3)-D-غلوكان سينثاز، فبيقتل المبيضات وبيوقف نمو الرشاشيات.
ind: المبيضات بالدم والغازية; داء الرشاشيات الغازي (المقاوم أو عدم تحمل علاج ثاني); العلاج التجريبي بالحمى مع نقص العدلات; فطريات المريء
dose: البالغين: 70 ملغ وريدي تحميل باليوم الأول، ثم 50 ملغ مرة يومياً (70 ملغ يومياً إذا الوزن فوق 80 كغ) | القصور الكبدي المتوسط (تشايلد بيو B): 70 ملغ تحميل، ثم 35 ملغ يومياً | مع المحفزات الإنزيمية (ريفامبيسين، كاربامازيبين، فينيتوين): 70 ملغ يومياً | الأطفال: 70 ملغ/م² اليوم الأول، ثم 50 ملغ/م² يومياً (بحد أقصى 70 ملغ) | التسريب: خلال ساعة
max: 70 ملغ يومياً
tox: المعلومات محدودة.
anti: لا يوجد ترياق. علاج داعم؛ وما بينسحب بالغسيل.
ade: حرارة; التهاب الوريد; ارتفاع إنزيمات الكبد; نقص البوتاسيوم; طفح جلدي; صداع
sade: سمية كبدية (أكثر مع السيكلوسبورين); تفاعلات تسريب شبيهة بالهيستامين; صدمة تأقية; تفاعلات جلدية شديدة
ci: فرط الحساسية للإكينوكاندينات
prec: القصور الكبدي (تخفيض الجرعة); الإعطاء مع السيكلوسبورين: راقب وظائف الكبد
preg: يُتجنب إلا إذا لزم. يُتجنب بالرضاعة.
mon: وظائف الكبد والبوتاسيوم وزراعات الدم
ix: السيكلوسبورين: يرتفع الكاسبوفنجين والترانساميناز; التاكروليمس: ينزل مستوى التاكروليمس (حوالي 20%); الريفامبيسين والكاربامازيبين والفينيتوين والإيفافيرينز والديكساميثازون: ينزل الكاسبوفنجين (زيد لـ 70 ملغ يومياً)
pearl: الكاسبوفنجين مع الريفامبيسين أو المحفزات الثانية بده 70 ملغ يومياً، مش 50 ملغ.

@miconazole
frm: كريم 2%؛ جل فموي 20 ملغ/غ (Daktarin)؛ كريم مهبلي 2% وتحاميل مهبلية 100، 200، 1200 ملغ؛ بودرة؛ ومع الهيدروكورتيزون (Daktacort)
moa: إيميدازول: بيثبط CYP51 الفطري (يقل الإرغوستيرول)، فبيوقف نمو الفطريات (وبيقتلها بالتراكيز الموضعية العالية)؛ وإله شوية فعالية مضادة لإيجابية الغرام.
ind: فطريات الفم (الجل) والتهاب زاوية الفم; الالتهابات الفطرية الجلدية (سعفة الجسم والفخذ والقدم) والمبيضات الجلدية; الفطريات المهبلية; التهاب جلد الحفاض مع المبيضات (مع الهيدروكورتيزون)
dose: الجل الفموي للبالغين: 2.5 مل (نص معلقة) 4 مرات يومياً بعد الأكل، ويضل بالفم أطول وقت ممكن، لمدة 7 أيام بعد ما تروح الأعراض | الرضع من 4 شهور: 1.25 مل 4 مرات يومياً، بكميات صغيرة (خطر الشرقة، ومش تحت 4 شهور) | الجلد: يُدهن مرتين يومياً، ويستمر 10 أيام بعد الشفاء (2–6 أسابيع للسعفة) | المهبلي: تحميلة 200 ملغ كل ليلة لـ 3 ليالي، أو 100 ملغ لـ 7 ليالي، أو 1,200 ملغ مرة وحدة
max: الجل الفموي 10 مل يومياً (البالغين)
tox: الامتصاص الجهازي من الجل الفموي ممكن يعمل تداخلات دوائية مهمة.
anti: ما في حاجة.
ade: تهيج وحرقة موضعية; غثيان (الجل الفموي); طفح جلدي
sade: الشرقة عند الرضع (الجل الفموي); تداخلات خطيرة من الجل الفموي (الوارفارين، السلفونيل يوريا); التهاب جلد تماسي تحسسي
ci: الجل الفموي: الرضع تحت 4 شهور أو مع صعوبة البلع; الجل الفموي مع الوارفارين وأدوية CYP3A4 اللي بتطوّل QT (بيموزايد، كينيدين) والسيمفاستاتين واللوفاستاتين والتريازولام وقلويدات الإرغوت; فرط الحساسية للإيميدازولات
prec: الجل الفموي بينمتص، فافحص التداخلات; المستحضرات المهبلية ممكن تأذي الواقي اللاتكس والحجاب; القصور الكبدي (الجل الفموي)
preg: الاستعمال الموضعي والمهبلي مقبول (الأفضل كورس مهبلي 7 أيام). مسموح بالرضاعة (نظّف الحلمة قبل الرضاعة إذا انحط عليها).
mon: الـ INR خلال أيام إذا انستعمل الجل الفموي مع الوارفارين (والأحسن تجنبه)
ix: الوارفارين: ارتفاع كبير بالـ INR مع الجل الفموي (انذكرت وفيات من النزيف)، ممنوع الجمع; السلفونيل يوريا: هبوط سكر; السيمفاستاتين واللوفاستاتين: انحلال عضلات; الفينيتوين: يرتفع مستواه; التاكروليمس والسيكلوسبورين: يرتفع مستواهم
pearl: جل الدكتارين الفموي بينمتص للجسم، وسبب نزيف قاتل مع الوارفارين، فاسأل عن مميعات الدم قبل ما تبيعه.
"""
