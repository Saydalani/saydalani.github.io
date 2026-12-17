# Batch 22 – OTC: antihistamines, montelukast, decongestants, cough
EN = r"""
@cetirizine
frm: Tablets 10 mg; oral solution 5 mg/5 mL; oral drops 10 mg/mL (Zyrtec)
moa: Selective peripheral H1-receptor inverse agonist (active metabolite of hydroxyzine); little CNS penetration and no meaningful anticholinergic effect; works within 1 hour and lasts 24 hours.
ind: Allergic rhinitis (seasonal and perennial); Chronic spontaneous urticaria; Allergic conjunctivitis symptoms; Itch from insect bites and allergic skin reactions
dose: Adults and ≥12 years: 10 mg once daily | 6–11 years: 5 mg twice daily (or 10 mg once daily) | 2–5 years: 2.5 mg twice daily | 6–23 months (where licensed): 2.5 mg once daily | Renal: CrCl 30–49 → 5 mg once daily; CrCl 10–29 → 5 mg every other day; CrCl <10 or dialysis → avoid | Chronic urticaria (specialist): up to 4 times the standard dose
max: 10 mg/day (up to 40 mg/day for chronic urticaria under specialist advice)
tox: Drowsiness, restlessness and irritability (children), tachycardia, urinary retention after large overdoses.
anti: No antidote. Supportive care; not removed by dialysis.
ade: Drowsiness (dose-related, more than loratadine); Headache; Dry mouth; Fatigue; Sore throat
sade: Hypersensitivity reactions (rare); Hepatitis (very rare); Seizures (very rare); Severe itch after stopping long-term use (rebound pruritus)
ci: Hypersensitivity to cetirizine or hydroxyzine; End-stage renal disease (CrCl <10 mL/min)
prec: Renal impairment (reduce dose); Epilepsy; Risk of urinary retention (prostatic enlargement, spinal cord lesion); Alcohol and other sedatives; Stop 3 days before allergy skin testing
preg: Large pregnancy data show no increased risk; one of the preferred antihistamines in pregnancy. Passes into milk — occasional use acceptable; watch the infant for drowsiness.
mon: Clinical response and sedation
ix: Alcohol, benzodiazepines, opioids — additive drowsiness; Theophylline (high dose) — slightly reduced cetirizine clearance; Ritonavir — raised cetirizine levels
pearl: If cetirizine makes a patient too sleepy, switch to loratadine or fexofenadine or give it at night, rather than stopping antihistamines altogether.

@levocetirizine
frm: Tablets 5 mg; oral solution 0.5 mg/mL (Xyzal)
moa: The active R-enantiomer of cetirizine: selective peripheral H1 inverse agonist with twice cetirizine's receptor affinity, so 5 mg equals about 10 mg cetirizine.
ind: Allergic rhinitis (seasonal and perennial); Chronic idiopathic urticaria
dose: Adults and ≥12 years: 5 mg once daily | 6–11 years: 5 mg once daily (US label: 2.5 mg) | 2–5 years: 1.25 mg twice daily (2.5 mL of the 0.5 mg/mL solution) | Renal: CrCl 50–79 → 5 mg daily; 30–49 → 5 mg every 2 days; 10–29 → 5 mg every 3 days; <10 or dialysis → contraindicated
max: 5 mg/day (higher only under specialist advice for urticaria)
tox: Drowsiness in adults; agitation and restlessness followed by drowsiness in children.
anti: No antidote. Supportive care; not dialysable.
ade: Drowsiness; Headache; Dry mouth; Fatigue; Pharyngitis (children)
sade: Hypersensitivity and anaphylaxis (rare); Seizures (very rare); Urinary retention; Rebound pruritus after stopping long-term use
ci: Hypersensitivity to levocetirizine, cetirizine or hydroxyzine; CrCl <10 mL/min; Tablets in children under 6 years (use the solution)
prec: Renal impairment; Epilepsy; Risk of urinary retention; Alcohol and sedatives; Stop 3 days before allergy skin testing
preg: Data are reassuring (extrapolated from cetirizine); acceptable when an antihistamine is needed. Passes into milk — use the lowest dose and watch for infant drowsiness.
mon: Clinical response and sedation
ix: Alcohol and CNS depressants — additive drowsiness; Ritonavir — raised levels; Theophylline — slightly reduced clearance
pearl: Levocetirizine 5 mg is equivalent to cetirizine 10 mg — switching between them only helps if the patient simply tolerates one better.

@loratadine
frm: Tablets 10 mg; syrup 5 mg/5 mL (Claritin)
moa: Long-acting peripheral H1 inverse agonist; prodrug converted by CYP3A4 and CYP2D6 to desloratadine; minimal CNS penetration, so non-sedating at usual doses.
ind: Allergic rhinitis; Chronic urticaria; Allergic itch and skin reactions
dose: Adults and ≥12 years: 10 mg once daily | Children 2–12 years over 30 kg: 10 mg once daily | Children 2–12 years 30 kg or less: 5 mg once daily | Severe hepatic impairment: 10 mg every other day (5 mg every other day in children ≤30 kg)
max: 10 mg/day
tox: Drowsiness, tachycardia and headache in overdose (usually mild).
anti: No antidote. Supportive care; activated charcoal if early; not dialysable.
ade: Headache; Fatigue; Dry mouth; Nervousness (children); Drowsiness (uncommon)
sade: Tachycardia and palpitations (rare); Liver dysfunction (rare); Hypersensitivity and anaphylaxis (rare); Seizures (rare)
ci: Hypersensitivity to loratadine or desloratadine
prec: Severe hepatic impairment (reduce frequency); Stop 2–3 days before skin testing; Epilepsy
preg: Large pregnancy data show no increase in malformations — a preferred antihistamine in pregnancy. Low amounts in milk; compatible with breastfeeding.
mon: Clinical response
ix: Ketoconazole, erythromycin, cimetidine — raised loratadine levels (no clinically significant QT effect); Alcohol — minimal additive effect at usual doses
pearl: Loratadine is the go-to non-sedating antihistamine for drivers, pilots and pregnant patients.

@desloratadine
frm: Tablets 5 mg; oral solution 0.5 mg/mL (Aerius)
moa: Active metabolite of loratadine: long-acting selective peripheral H1 inverse agonist; non-sedating; half-life about 27 hours.
ind: Allergic rhinitis; Chronic urticaria
dose: Adults and ≥12 years: 5 mg once daily | 6–11 years: 2.5 mg once daily (5 mL) | 1–5 years: 1.25 mg once daily (2.5 mL) | 6–11 months: 1 mg once daily (2 mL) | Severe renal impairment: use with caution
max: 5 mg/day
tox: Mostly well tolerated; somnolence and tachycardia at high doses.
anti: No antidote. Supportive care; not dialysable.
ade: Headache; Fatigue; Dry mouth; Diarrhoea and fever (infants); Insomnia (children)
sade: Hypersensitivity and anaphylaxis (rare); Tachycardia and palpitations (rare); Seizures (rare); Hepatitis (rare)
ci: Hypersensitivity to desloratadine or loratadine
prec: Severe renal impairment; History of seizures (children); Poor metabolisers have higher levels (no dose change)
preg: Loratadine data are reassuring; acceptable when an antihistamine is needed. Passes into milk — the manufacturer advises against use in breastfeeding; loratadine is preferred.
mon: Clinical response
ix: Alcohol — no meaningful additive effect at usual doses; Erythromycin, ketoconazole — slightly raised levels (not clinically significant)
pearl: Desloratadine has an infant dose from 6 months — useful when parents need a once-daily non-sedating syrup.

@fexofenadine
frm: Tablets 120 mg, 180 mg; paediatric 30 mg (Telfast)
moa: Active metabolite of terfenadine without its cardiac toxicity: selective peripheral H1 antagonist; a P-gp and OATP substrate that does not cross the blood–brain barrier, so it is the least sedating.
ind: Seasonal allergic rhinitis (120 mg); Chronic idiopathic urticaria (180 mg)
dose: Allergic rhinitis (≥12 years): 120 mg once daily | Urticaria (≥12 years): 180 mg once daily | 6–11 years: 30 mg twice daily | Renal impairment: start 60 mg once daily (US label) | Take with water, not fruit juice
max: 180 mg/day
tox: Dizziness, drowsiness and dry mouth in overdose; generally mild.
anti: No antidote. Supportive care; not dialysable.
ade: Headache; Nausea; Dizziness; Drowsiness (rare); Back pain
sade: Hypersensitivity, angioedema and anaphylaxis (rare); Tachycardia (rare); Insomnia and nervousness (rare)
ci: Hypersensitivity to fexofenadine or terfenadine
prec: Renal impairment; Fruit juices (grapefruit, orange, apple) cut absorption by about 30–60%; Separate from aluminium/magnesium antacids
preg: Limited data; loratadine or cetirizine are preferred. Low milk transfer; likely compatible with breastfeeding.
mon: Clinical response
ix: Aluminium/magnesium antacids — reduced absorption (separate by 2 hours); Fruit juices — reduced absorption; Erythromycin, ketoconazole — raised levels (no QT effect); Rifampicin — reduced levels
pearl: Tell patients to swallow fexofenadine with water — orange or grapefruit juice can noticeably weaken it.

@diphenhydramine
frm: Syrup 12.5 mg/5 mL; capsules/tablets 25–50 mg; injection 50 mg/mL; common in cough and night-time combinations (Benadryl)
moa: First-generation ethanolamine H1 antagonist that crosses the blood–brain barrier (sedation); marked antimuscarinic, antiemetic and local anaesthetic effects.
ind: Allergic reactions (rhinitis, urticaria, itch); Adjunct in anaphylaxis after adrenaline; Short-term insomnia (adults); Motion sickness; Cough (in combination products); Acute dystonic reactions
dose: Adults: 25–50 mg every 4–6 hours | Insomnia (adults): 50 mg at bedtime, short term | 6–11 years: 12.5–25 mg every 4–6 hours | 2–5 years: 6.25 mg every 4–6 hours (only on medical advice) | IV/IM (adults): 10–50 mg, up to 100 mg per dose
max: 300 mg/day (adults); 150 mg/day (6–11 years); 37.5 mg/day (2–5 years)
tox: Anticholinergic toxidrome (agitation, hallucinations, dilated pupils, hot dry skin, tachycardia, urinary retention), seizures, QRS widening and arrhythmias.
anti: No specific antidote. Sodium bicarbonate for QRS widening; benzodiazepines for seizures and agitation; physostigmine for severe anticholinergic delirium (specialist).
ade: Drowsiness; Dizziness; Dry mouth; Blurred vision; Constipation; Urinary retention
sade: Paradoxical excitation (children, elderly); Confusion and delirium (elderly); Seizures; Arrhythmias in overdose
ci: Children under 2 years (risk of fatal toxicity); Neonates and premature infants; Breastfeeding; Hypersensitivity
prec: Elderly (Beers list — avoid); Angle-closure glaucoma; Prostatic enlargement or urinary retention; Driving and machinery; Alcohol and other sedatives; Asthma
preg: Older data do not show a major malformation risk; non-sedating antihistamines are preferred. Avoid in breastfeeding (infant sedation, may reduce milk supply).
mon: Sedation and anticholinergic effects in the elderly
ix: Alcohol, benzodiazepines, opioids — additive CNS depression; Other anticholinergics (tricyclics, oxybutynin) — additive antimuscarinic effects; Metoprolol — raised levels (CYP2D6 inhibition); Tramadol, codeine — reduced activation (CYP2D6)
pearl: Diphenhydramine hides in many "night" cold and sleep products — ask elderly patients about them before blaming new confusion on dementia.

@montelukast
frm: Tablets 10 mg; chewable tablets 4 mg, 5 mg; granules 4 mg sachet (Singulair)
moa: Selective cysteinyl-leukotriene (CysLT1) receptor antagonist → less bronchoconstriction, mucus secretion and eosinophilic airway inflammation.
ind: Asthma add-on therapy (mild to moderate persistent asthma); Prevention of exercise-induced bronchoconstriction; Allergic rhinitis (when other treatments are unsuitable); Aspirin-exacerbated respiratory disease (adjunct)
dose: Adults and ≥15 years: 10 mg once daily in the evening | 6–14 years: 5 mg chewable once daily | 2–5 years: 4 mg chewable or granules once daily | 6 months–5 years: 4 mg granules once daily | Exercise-induced: one dose at least 2 hours before exercise (not if already taking it daily)
max: 10 mg/day (adults)
tox: Thirst, somnolence, abdominal pain, vomiting, psychomotor hyperactivity — mostly mild.
anti: No antidote. Supportive care.
ade: Headache; Abdominal pain; Upper respiratory infection; Diarrhoea; Rash
sade: Neuropsychiatric events: agitation, nightmares, depression, suicidal thinking (boxed warning); Eosinophilic granulomatosis with polyangiitis (rare, often during steroid taper); Hepatotoxicity (rare); Hypersensitivity
ci: Hypersensitivity to montelukast
prec: Not for acute asthma attacks; Psychiatric history — weigh benefit and warn families; Phenylketonuria (chewables contain aspartame); Do not stop inhaled steroids abruptly
preg: Data do not show increased malformations; continue if needed for asthma control. Limited breastfeeding data; likely compatible.
mon: Asthma control; mood, sleep and behaviour changes (especially children)
ix: Phenobarbital, rifampicin — reduced levels; Gemfibrozil — raised levels (CYP2C8)
pearl: Ask parents about nightmares, aggression or low mood after starting montelukast — the FDA added a boxed warning and many cases are missed.

@pseudoephedrine
frm: Tablets 60 mg; syrup 30 mg/5 mL; modified-release 120 mg; common in cold combinations with antihistamines or paracetamol (Sudafed)
moa: Sympathomimetic: releases noradrenaline and directly stimulates α (and some β) receptors → vasoconstriction of the nasal mucosa and decongestion.
ind: Nasal and sinus congestion (colds, allergic rhinitis); Eustachian tube congestion (e.g., before flying)
dose: Adults and ≥12 years: 60 mg every 4–6 hours | 6–11 years: 30 mg every 4–6 hours | Modified-release (adults): 120 mg every 12 hours | Limit self-treatment to 7 days
max: 240 mg/day (adults); 120 mg/day (6–11 years)
tox: Hypertension, tachycardia, arrhythmias, agitation, hallucinations, seizures; stroke and MI reported.
anti: No antidote. Benzodiazepines for agitation and seizures; treat severe hypertension (e.g., phentolamine, nitrates); avoid a β-blocker alone.
ade: Insomnia; Nervousness and restlessness; Tachycardia and palpitations; Dry mouth; Headache
sade: Hypertensive crisis; Arrhythmias; Ischaemic colitis; Stroke (rare); PRES and reversible cerebral vasoconstriction (rare); Urinary retention
ci: MAO inhibitor use within 14 days (including linezolid); Severe or uncontrolled hypertension; Severe coronary artery disease; Children under 6 years; Severe renal impairment
prec: Hypertension; Heart disease; Hyperthyroidism; Diabetes; Glaucoma; Prostatic enlargement; Elderly
preg: Avoid in the first trimester (possible link with gastroschisis); topical options are preferred. Reduces milk supply — avoid in breastfeeding.
mon: Blood pressure in hypertensive patients
ix: MAO inhibitors and linezolid — hypertensive crisis; Antihypertensives, β-blockers — reduced effect; Other sympathomimetics, caffeine — additive stimulation; Tricyclic antidepressants — increased pressor effect
pearl: Pseudoephedrine can dry up breast milk — steer breastfeeding mothers to saline or a short topical decongestant course.

@xylometazoline
frm: Nasal spray/drops 0.1% (adults), 0.05% (children) (Otrivin)
moa: Imidazoline α1/α2-adrenergic agonist → vasoconstriction of the nasal mucosa; works within minutes and lasts 8–10 hours.
ind: Nasal congestion from colds, sinusitis or allergic rhinitis; Eustachian tube congestion; Before nasal examination
dose: Adults and ≥12 years (0.1%): 1 spray in each nostril 2–3 times daily | 6–11 years (0.05%): 1 spray in each nostril 1–2 times daily | 2–5 years (0.05% drops): only on medical advice, 1–2 drops in each nostril 1–2 times daily | Maximum duration: 7 days (3–5 days in children)
max: 3 doses in each nostril per day; 7 days
tox: Children who swallow it: CNS depression, bradycardia, hypotension or hypertension, hypothermia, coma.
anti: No antidote. Supportive care; observe children for at least 6 hours.
ade: Nasal burning and dryness; Sneezing; Headache; Nosebleed
sade: Rebound congestion and rhinitis medicamentosa after more than 7 days; Systemic effects in infants (sedation, bradycardia); Hypertension (rare)
ci: Children under 2 years; After trans-sphenoidal surgery or surgery exposing the dura; Dry (atrophic) rhinitis; MAO inhibitor use within 14 days
prec: Hypertension and heart disease; Hyperthyroidism; Diabetes; Glaucoma; Prostatic enlargement
preg: Prefer short use at the lowest dose; avoid in hypertension or pre-eclampsia. Short-term use is compatible with breastfeeding.
mon: Duration of use
ix: MAO inhibitors, tricyclic antidepressants — risk of raised blood pressure
pearl: Teach "7 days maximum" — rebound stuffiness after longer use (rhinitis medicamentosa) keeps patients hooked on the spray.

@oxymetazoline
frm: Nasal spray 0.05%; paediatric drops 0.025% and 0.01% (Afrin, Nasivin)
moa: Imidazoline α-adrenergic agonist → nasal mucosal vasoconstriction; long-acting (up to 12 hours).
ind: Nasal congestion from colds, sinusitis or allergy; Epistaxis (applied on a pledget); Eustachian tube congestion
dose: Adults and ≥6 years (0.05%): 2–3 sprays in each nostril every 10–12 hours | 1–5 years (0.025%): 1–2 drops in each nostril 2–3 times daily | Infants (0.01%): 1 drop in each nostril 2–3 times daily, on medical advice | Maximum duration: 3–7 days
max: 2 doses in 24 hours (adult spray)
tox: In children: CNS depression, bradycardia, hypotension or hypertension, respiratory depression.
anti: No antidote. Supportive care.
ade: Nasal stinging and dryness; Sneezing; Headache
sade: Rebound congestion (rhinitis medicamentosa); Systemic toxicity in young children if swallowed or overused; Hypertension
ci: Atrophic rhinitis; After trans-sphenoidal surgery; MAO inhibitor use within 14 days; Children under 1 year with the adult strength
prec: Hypertension and heart disease; Hyperthyroidism; Diabetes; Prostatic enlargement; Keep adult courses to 3 days if possible
preg: Short use at the lowest dose is acceptable. Compatible with breastfeeding for short courses.
mon: Duration of use
ix: MAO inhibitors, tricyclic antidepressants — increased pressor response
pearl: Match the strength to the child's age — an adult 0.05% spray in a toddler is a common cause of sedation and a slow pulse.

@dextromethorphan
frm: Syrup 7.5–15 mg/5 mL, often combined with antihistamines, decongestants or paracetamol; lozenges
moa: Centrally acting antitussive: NMDA antagonist and σ1 agonist in the medullary cough centre; weak serotonin reuptake inhibitor; no analgesic or opioid-receptor effect at usual doses.
ind: Dry, non-productive cough (short-term relief)
dose: Adults and ≥12 years: 10–20 mg every 4 hours or 30 mg every 6–8 hours | 6–11 years: 5–10 mg every 4 hours or 15 mg every 6–8 hours | Under 6 years: not recommended (cough and cold products)
max: 120 mg/day (adults); 60 mg/day (6–11 years)
tox: Ataxia, nystagmus, agitation, hallucinations, dissociation, tachycardia, serotonin syndrome; respiratory depression in children.
anti: Naloxone may reverse some CNS and respiratory effects; benzodiazepines for agitation; manage serotonin syndrome (cyproheptadine).
ade: Dizziness; Drowsiness; Nausea; Stomach upset
sade: Serotonin syndrome with serotonergic drugs; Misuse for its dissociative effects; Respiratory depression in young children
ci: MAO inhibitor use within 14 days (including linezolid); Children under 6 years (OTC combinations); Productive cough with retained secretions or an asthma attack
prec: Chronic cough (asthma, smoking, ACE-inhibitor cough — treat the cause); Hepatic impairment; Misuse by adolescents; Combination products with paracetamol (count total paracetamol)
preg: No increase in malformations in available data; short use is acceptable. Small amounts in milk; occasional use is compatible.
mon: Response; watch for repeated purchases suggesting misuse
ix: SSRIs, SNRIs, tramadol, linezolid, MAO inhibitors — serotonin syndrome; Fluoxetine, paroxetine, quinidine, bupropion — raised levels (CYP2D6 inhibition); Alcohol and sedatives — additive CNS effects
pearl: Repeated purchases of DXM syrup by a teenager are a red flag — it is one of the most misused OTC products.

@guaifenesin
frm: Syrup 100 mg/5 mL; tablets 200–400 mg; extended-release 600 and 1200 mg (Robitussin, Mucinex)
moa: Expectorant thought to stimulate gastric vagal afferents that reflexly increase airway fluid, making mucus thinner and easier to cough up.
ind: Productive (chesty) cough with thick mucus; Adjunct in acute bronchitis and colds
dose: Adults and ≥12 years: 200–400 mg every 4 hours | Extended-release (adults): 600–1200 mg every 12 hours | 6–11 years: 100–200 mg every 4 hours | Take with plenty of water
max: 2400 mg/day (adults); 1200 mg/day (6–11 years)
tox: Nausea, vomiting, drowsiness; kidney stones with chronic high-dose misuse.
anti: No antidote. Supportive care.
ade: Nausea; Vomiting; Dizziness; Headache; Rash
sade: Kidney stones with chronic excessive use (rare); Hypersensitivity (rare)
ci: Hypersensitivity; Children under 6 years (cough and cold combinations)
prec: Cough lasting over a week, fever or rash — refer; Combination products (check the other ingredients)
preg: Avoid in the first trimester if possible; otherwise acceptable for short use. Compatible with breastfeeding (limited data).
mon: Symptom response
ix: None clinically significant
pearl: Guaifenesin only helps with good hydration — tell patients to drink a full glass of water with each dose.
"""

AR = r"""
@cetirizine
frm: أقراص 10 ملغ؛ محلول فموي 5 ملغ/5 مل؛ نقط فموية 10 ملغ/مل (Zyrtec)
moa: ناهض عكسي انتقائي لمستقبلات H1 الطرفية (المستقلب الفعال للهيدروكسيزين)؛ دخوله للدماغ قليل وما إله تأثير مضاد للكولين يذكر؛ بيشتغل خلال ساعة وبيدوم 24 ساعة.
ind: التهاب الأنف التحسسي (الموسمي والدائم); الشرى المزمن التلقائي; أعراض التهاب الملتحمة التحسسي; الحكة من لدغ الحشرات والتحسس الجلدي
dose: البالغين و≥12 سنة: 10 ملغ مرة يومياً | 6–11 سنة: 5 ملغ مرتين يومياً (أو 10 ملغ مرة يومياً) | 2–5 سنوات: 2.5 ملغ مرتين يومياً | 6–23 شهر (حيث مرخّص): 2.5 ملغ مرة يومياً | الكلى: تصفية 30–49 ← 5 ملغ مرة يومياً؛ 10–29 ← 5 ملغ كل يومين؛ أقل من 10 أو غسيل ← تجنّبه | الشرى المزمن (أخصائي): لحد 4 أضعاف الجرعة العادية
max: 10 ملغ يومياً (لحد 40 ملغ يومياً للشرى المزمن بإشراف أخصائي)
tox: نعاس، وتململ وعصبية (الأطفال)، وتسرّع قلب، واحتباس بول بالجرعات الكبيرة.
anti: لا يوجد ترياق. علاج داعم؛ والغسيل الكلوي ما بيشيله.
ade: نعاس (بيزيد مع الجرعة، أكثر من اللوراتادين); صداع; جفاف الفم; تعب; التهاب الحلق
sade: تفاعلات فرط حساسية (نادرة); التهاب كبد (نادر جداً); تشنجات (نادرة جداً); حكة شديدة بعد إيقاف الاستعمال الطويل (حكة ارتدادية)
ci: فرط الحساسية للسيتيريزين أو الهيدروكسيزين; الفشل الكلوي النهائي (تصفية أقل من 10 مل/دقيقة)
prec: القصور الكلوي (خفّف الجرعة); الصرع; خطر احتباس البول (تضخم البروستات، إصابات الحبل الشوكي); الكحول والمهدئات الثانية; وقّفه 3 أيام قبل فحص الحساسية الجلدي
preg: بيانات الحمل الكبيرة ما بتبيّن زيادة خطر؛ وهو من مضادات الهيستامين المفضلة بالحمل. بيطلع بالحليب، والاستعمال المتقطع مقبول مع مراقبة نعاس الرضيع.
mon: الاستجابة والنعاس
ix: الكحول والبنزوديازيبينات والأفيونات: نعاس إضافي; الثيوفيلين (جرعة عالية): بيقل طرح السيتيريزين شوي; الريتونافير: بيرتفع مستوى السيتيريزين
pearl: إذا السيتيريزين نوّم المريض كثير، حوّله للوراتادين أو الفيكسوفينادين أو خليه ياخذه بالليل، بدل ما يوقف مضادات الهيستامين كلها.

@levocetirizine
frm: أقراص 5 ملغ؛ محلول فموي 0.5 ملغ/مل (Xyzal)
moa: الإيزومير R الفعال من السيتيريزين: ناهض عكسي انتقائي لمستقبلات H1 الطرفية، ألفته للمستقبل ضعف السيتيريزين، فـ 5 ملغ منه بتعادل تقريباً 10 ملغ سيتيريزين.
ind: التهاب الأنف التحسسي (الموسمي والدائم); الشرى المزمن مجهول السبب
dose: البالغين و≥12 سنة: 5 ملغ مرة يومياً | 6–11 سنة: 5 ملغ مرة يومياً (النشرة الأمريكية: 2.5 ملغ) | 2–5 سنوات: 1.25 ملغ مرتين يومياً (2.5 مل من محلول 0.5 ملغ/مل) | الكلى: تصفية 50–79 ← 5 ملغ يومياً؛ 30–49 ← 5 ملغ كل يومين؛ 10–29 ← 5 ملغ كل 3 أيام؛ أقل من 10 أو غسيل ← ممنوع
max: 5 ملغ يومياً (أعلى بس بإشراف أخصائي للشرى)
tox: نعاس عند البالغين؛ وعند الأطفال هيجان وتململ وبعدين نعاس.
anti: لا يوجد ترياق. علاج داعم؛ وما بينشال بالغسيل.
ade: نعاس; صداع; جفاف الفم; تعب; التهاب البلعوم (الأطفال)
sade: فرط حساسية وتأق (نادر); تشنجات (نادرة جداً); احتباس بول; حكة ارتدادية بعد إيقاف الاستعمال الطويل
ci: فرط الحساسية لليفوسيتيريزين أو السيتيريزين أو الهيدروكسيزين; تصفية أقل من 10 مل/دقيقة; الحبوب للأطفال تحت 6 سنوات (استعمل المحلول)
prec: القصور الكلوي; الصرع; خطر احتباس البول; الكحول والمهدئات; وقّفه 3 أيام قبل فحص الحساسية الجلدي
preg: البيانات مطمئنة (مأخوذة من السيتيريزين)؛ مقبول إذا لازم مضاد هيستامين. بيطلع بالحليب، فاستعمل أقل جرعة وراقب نعاس الرضيع.
mon: الاستجابة والنعاس
ix: الكحول ومثبطات الجهاز العصبي: نعاس إضافي; الريتونافير: بيرتفع مستواه; الثيوفيلين: بيقل طرحه شوي
pearl: ليفوسيتيريزين 5 ملغ بيعادل سيتيريزين 10 ملغ، فالتبديل بينهم بيفيد بس إذا المريض بيتحمّل واحد أحسن من الثاني.

@loratadine
frm: أقراص 10 ملغ؛ شراب 5 ملغ/5 مل (Claritin)
moa: ناهض عكسي طويل المفعول لمستقبلات H1 الطرفية؛ دواء أولي بيتحول عن طريق CYP3A4 وCYP2D6 للديسلوراتادين؛ دخوله للدماغ قليل كثير، فما بنوّم بالجرعات العادية.
ind: التهاب الأنف التحسسي; الشرى المزمن; الحكة والتفاعلات الجلدية التحسسية
dose: البالغين و≥12 سنة: 10 ملغ مرة يومياً | الأطفال 2–12 سنة فوق 30 كغ: 10 ملغ مرة يومياً | الأطفال 2–12 سنة 30 كغ أو أقل: 5 ملغ مرة يومياً | القصور الكبدي الشديد: 10 ملغ كل يومين (5 ملغ كل يومين للأطفال ≤30 كغ)
max: 10 ملغ يومياً
tox: نعاس وتسرّع قلب وصداع بالجرعة الزائدة (غالباً خفيفة).
anti: لا يوجد ترياق. علاج داعم؛ وفحم فعال إذا بكير؛ وما بينشال بالغسيل.
ade: صداع; تعب; جفاف الفم; عصبية (الأطفال); نعاس (مش شائع)
sade: تسرّع قلب وخفقان (نادر); اضطراب وظائف الكبد (نادر); فرط حساسية وتأق (نادر); تشنجات (نادرة)
ci: فرط الحساسية للوراتادين أو الديسلوراتادين
prec: القصور الكبدي الشديد (باعد الجرعات); وقّفه 2–3 أيام قبل فحص الحساسية الجلدي; الصرع
preg: بيانات الحمل الكبيرة ما بتبيّن زيادة بالتشوهات، وهو من المفضلين بالحمل. كميته بالحليب قليلة؛ مسموح بالرضاعة.
mon: الاستجابة
ix: الكيتوكونازول والإريثرومايسين والسيميتيدين: بيرتفع مستوى اللوراتادين (بدون تأثير مهم على QT); الكحول: تأثير إضافي بسيط بالجرعات العادية
pearl: اللوراتادين هو الخيار الأول من مضادات الهيستامين اللي ما بتنوّم للسواقين والطيارين والحوامل.

@desloratadine
frm: أقراص 5 ملغ؛ محلول فموي 0.5 ملغ/مل (Aerius)
moa: المستقلب الفعال للوراتادين: ناهض عكسي انتقائي طويل المفعول لمستقبلات H1 الطرفية؛ ما بنوّم؛ عمر النصف حوالي 27 ساعة.
ind: التهاب الأنف التحسسي; الشرى المزمن
dose: البالغين و≥12 سنة: 5 ملغ مرة يومياً | 6–11 سنة: 2.5 ملغ مرة يومياً (5 مل) | 1–5 سنوات: 1.25 ملغ مرة يومياً (2.5 مل) | 6–11 شهر: 1 ملغ مرة يومياً (2 مل) | القصور الكلوي الشديد: بحذر
max: 5 ملغ يومياً
tox: غالباً متحمَّل؛ نعاس وتسرّع قلب بالجرعات العالية.
anti: لا يوجد ترياق. علاج داعم؛ وما بينشال بالغسيل.
ade: صداع; تعب; جفاف الفم; إسهال وحرارة (الرضّع); أرق (الأطفال)
sade: فرط حساسية وتأق (نادر); تسرّع قلب وخفقان (نادر); تشنجات (نادرة); التهاب كبد (نادر)
ci: فرط الحساسية للديسلوراتادين أو اللوراتادين
prec: القصور الكلوي الشديد; تاريخ تشنجات (الأطفال); بطيئي الاستقلاب مستواه عندهم أعلى (بدون تعديل جرعة)
preg: بيانات اللوراتادين مطمئنة؛ مقبول إذا لازم مضاد هيستامين. بيطلع بالحليب، والشركة بتنصح ما ينستعمل بالرضاعة، واللوراتادين أفضل.
mon: الاستجابة
ix: الكحول: ما في تأثير إضافي مهم بالجرعات العادية; الإريثرومايسين والكيتوكونازول: ارتفاع بسيط بالمستوى (مش مهم سريرياً)
pearl: الديسلوراتادين إله جرعة للرضّع من عمر 6 شهور، ومفيد لما الأهل بدهم شراب مرة باليوم وما بنوّم.

@fexofenadine
frm: أقراص 120 ملغ، 180 ملغ؛ أطفال 30 ملغ (Telfast)
moa: المستقلب الفعال للتيرفينادين بدون سميته القلبية: حاصر انتقائي لمستقبلات H1 الطرفية؛ ركيزة لـ P-gp وOATP وما بيقطع الحاجز الدماغي، فهو الأقل تنويماً.
ind: التهاب الأنف التحسسي الموسمي (120 ملغ); الشرى المزمن مجهول السبب (180 ملغ)
dose: التهاب الأنف التحسسي (≥12 سنة): 120 ملغ مرة يومياً | الشرى (≥12 سنة): 180 ملغ مرة يومياً | 6–11 سنة: 30 ملغ مرتين يومياً | القصور الكلوي: ابدأ 60 ملغ مرة يومياً (النشرة الأمريكية) | ينبلع مع مي، مش مع عصير
max: 180 ملغ يومياً
tox: دوخة ونعاس وجفاف فم بالجرعة الزائدة؛ غالباً خفيفة.
anti: لا يوجد ترياق. علاج داعم؛ وما بينشال بالغسيل.
ade: صداع; غثيان; دوخة; نعاس (نادر); ألم ظهر
sade: فرط حساسية ووذمة وعائية وتأق (نادر); تسرّع قلب (نادر); أرق وعصبية (نادر)
ci: فرط الحساسية للفيكسوفينادين أو التيرفينادين
prec: القصور الكلوي; العصائر (الجريب فروت والبرتقال والتفاح) بتقلل الامتصاص حوالي 30–60%; افصله عن مضادات الحموضة اللي فيها ألمنيوم ومغنيسيوم
preg: البيانات محدودة؛ اللوراتادين أو السيتيريزين أفضل. انتقاله للحليب قليل؛ غالباً مسموح بالرضاعة.
mon: الاستجابة
ix: مضادات الحموضة (ألمنيوم/مغنيسيوم): بيقل الامتصاص (افصل ساعتين); العصائر: بيقل الامتصاص; الإريثرومايسين والكيتوكونازول: بيرتفع المستوى (بدون تأثير على QT); الريفامبيسين: بينزل المستوى
pearl: قول للمريض يبلع الفيكسوفينادين مع مي؛ عصير البرتقال أو الجريب فروت ممكن يضعّف مفعوله بشكل واضح.

@diphenhydramine
frm: شراب 12.5 ملغ/5 مل؛ كبسولات/أقراص 25–50 ملغ؛ حقن 50 ملغ/مل؛ موجود بكثير من خلطات السعال والمنتجات الليلية (Benadryl)
moa: حاصر H1 من الجيل الأول (إيثانول أمين) بيقطع الحاجز الدماغي (تنويم)؛ وإله تأثير واضح مضاد للموسكارين ومضاد للإقياء ومخدر موضعي.
ind: التفاعلات التحسسية (الأنف، الشرى، الحكة); مساعد بالتأق بعد الأدرينالين; الأرق قصير المدى (البالغين); دوار الحركة; السعال (ضمن الخلطات); التفاعلات الحادة لخلل التوتر العضلي
dose: البالغين: 25–50 ملغ كل 4–6 ساعات | الأرق (البالغين): 50 ملغ قبل النوم، لفترة قصيرة | 6–11 سنة: 12.5–25 ملغ كل 4–6 ساعات | 2–5 سنوات: 6.25 ملغ كل 4–6 ساعات (بس باستشارة طبية) | وريدي/عضلي (البالغين): 10–50 ملغ، لحد 100 ملغ بالجرعة
max: 300 ملغ يومياً (البالغين)؛ 150 ملغ يومياً (6–11 سنة)؛ 37.5 ملغ يومياً (2–5 سنوات)
tox: متلازمة التسمم المضاد للكولين (هيجان، هلوسات، توسع حدقات، جلد حار وناشف، تسرّع قلب، احتباس بول)، وتشنجات، وتوسع QRS واضطراب نظم.
anti: لا يوجد ترياق خاص. بيكربونات الصوديوم لتوسع QRS؛ وبنزوديازيبينات للتشنجات والهيجان؛ وفيزوستيغمين للهذيان المضاد للكولين الشديد (أخصائي).
ade: نعاس; دوخة; جفاف الفم; غباش بالنظر; إمساك; احتباس بول
sade: هيجان عكسي (الأطفال وكبار السن); تشوش وهذيان (كبار السن); تشنجات; اضطراب نظم بالجرعة الزائدة
ci: الأطفال تحت سنتين (خطر سمية قاتلة); حديثي الولادة والخدّج; الرضاعة الطبيعية; فرط الحساسية
prec: كبار السن (قائمة Beers، تجنّبه); الزَّرَق مغلق الزاوية; تضخم البروستات أو احتباس البول; السواقة والآلات; الكحول والمهدئات الثانية; الربو
preg: البيانات القديمة ما بتبيّن خطر تشوهات كبير؛ ومضادات الهيستامين اللي ما بتنوّم أفضل. تجنّبه بالرضاعة (بنوّم الرضيع وممكن يقلل الحليب).
mon: النعاس والتأثيرات المضادة للكولين عند كبار السن
ix: الكحول والبنزوديازيبينات والأفيونات: تثبيط إضافي للجهاز العصبي; مضادات الكولين الثانية (ثلاثيات الحلقة، أوكسيبيوتينين): تأثير مضاد موسكاريني إضافي; الميتوبرولول: بيرتفع مستواه (تثبيط CYP2D6); الترامادول والكوديين: بيقل تنشيطهم (CYP2D6)
pearl: الديفينهيدرامين مخبّى بكثير من منتجات الرشح والنوم "الليلية"، فاسأل كبار السن عنها قبل ما تحكي إن التشوش الجديد خرف.

@montelukast
frm: أقراص 10 ملغ؛ أقراص للمضغ 4 ملغ، 5 ملغ؛ حبيبات 4 ملغ بالكيس (Singulair)
moa: حاصر انتقائي لمستقبلات الليوكوترين السيستينيلي (CysLT1)، فبيقل تضيّق القصبات وإفراز المخاط والالتهاب الحمضي بالمجاري التنفسية.
ind: علاج مساعد بالربو (الربو المستمر الخفيف للمتوسط); الوقاية من تضيّق القصبات مع الرياضة; التهاب الأنف التحسسي (لما العلاجات الثانية ما بتناسب); مساعد بالمرض التنفسي المتفاقم بالأسبرين
dose: البالغين و≥15 سنة: 10 ملغ مرة يومياً بالمسا | 6–14 سنة: 5 ملغ للمضغ مرة يومياً | 2–5 سنوات: 4 ملغ للمضغ أو حبيبات مرة يومياً | 6 شهور–5 سنوات: 4 ملغ حبيبات مرة يومياً | الربو مع الرياضة: جرعة وحدة قبل الرياضة بساعتين على الأقل (مش إذا أصلاً بياخذه يومياً)
max: 10 ملغ يومياً (البالغين)
tox: عطش ونعاس وألم بطن واستفراغ وفرط حركة، غالباً خفيفة.
anti: لا يوجد ترياق. علاج داعم.
ade: صداع; ألم بطن; التهاب المجاري التنفسية العلوية; إسهال; طفح جلدي
sade: أعراض نفسية عصبية: هيجان، كوابيس، اكتئاب، أفكار انتحارية (تحذير صندوقي); التهاب الأوعية الحبيبي الحمضي مع التهاب الأوعية المتعدد (نادر، غالباً مع تخفيف الكورتيزون); سمية كبدية (نادرة); فرط حساسية
ci: فرط الحساسية للمونتيلوكاست
prec: مش لنوبات الربو الحادة; تاريخ نفسي: وازن الفائدة ونبّه الأهل; بيلة الفينيل كيتون (أقراص المضغ فيها أسبارتام); لا توقف الكورتيزون المستنشق فجأة
preg: البيانات ما بتبيّن زيادة بالتشوهات؛ كمّل فيه إذا لازم للسيطرة على الربو. بيانات الرضاعة محدودة؛ غالباً مسموح.
mon: السيطرة على الربو؛ وتغيرات المزاج والنوم والسلوك (خصوصاً الأطفال)
ix: الفينوباربيتال والريفامبيسين: بينزل مستواه; الجيمفيبروزيل: بيرتفع مستواه (CYP2C8)
pearl: اسأل الأهل عن الكوابيس أو العصبية أو الحزن بعد ما يبلش الطفل بالمونتيلوكاست؛ الـ FDA حطت تحذير صندوقي وكثير حالات بتروح بدون ما ننتبه.

@pseudoephedrine
frm: أقراص 60 ملغ؛ شراب 30 ملغ/5 مل؛ ممتد المفعول 120 ملغ؛ موجود بكثير من خلطات الرشح مع مضادات الهيستامين أو الباراسيتامول (Sudafed)
moa: محاكي ودي: بيطلق النورأدرينالين وبيحفّز مستقبلات ألفا (وشوي بيتا) مباشرة، فبتنقبض أوعية بطانة الأنف وبيخف الاحتقان.
ind: احتقان الأنف والجيوب (الرشح، التهاب الأنف التحسسي); احتقان قناة استاكيوس (مثلاً قبل الطيران)
dose: البالغين و≥12 سنة: 60 ملغ كل 4–6 ساعات | 6–11 سنة: 30 ملغ كل 4–6 ساعات | ممتد المفعول (البالغين): 120 ملغ كل 12 ساعة | العلاج الذاتي ما يزيد عن 7 أيام
max: 240 ملغ يومياً (البالغين)؛ 120 ملغ يومياً (6–11 سنة)
tox: ارتفاع ضغط، وتسرّع قلب، واضطراب نظم، وهيجان، وهلوسات، وتشنجات؛ وانسجلت جلطات دماغية وقلبية.
anti: لا يوجد ترياق. بنزوديازيبينات للهيجان والتشنجات؛ وعالج ارتفاع الضغط الشديد (مثل فينتولامين أو نترات)؛ وتجنب حاصر بيتا لحاله.
ade: أرق; عصبية وتململ; تسرّع قلب وخفقان; جفاف الفم; صداع
sade: نوبة ارتفاع ضغط; اضطراب نظم; التهاب القولون الإقفاري; جلطة دماغية (نادرة); اعتلال الدماغ الخلفي العكوس وتضيق الأوعية الدماغية العكوس (نادر); احتباس بول
ci: استعمال مثبطات MAO خلال 14 يوم (ومنها اللينيزوليد); ارتفاع الضغط الشديد أو غير المضبوط; مرض الشرايين التاجية الشديد; الأطفال تحت 6 سنوات; القصور الكلوي الشديد
prec: ارتفاع الضغط; أمراض القلب; فرط نشاط الغدة الدرقية; السكري; الزَّرَق; تضخم البروستات; كبار السن
preg: تجنّبه بالثلث الأول (احتمال ارتباط بانشقاق جدار البطن)؛ والخيارات الموضعية أفضل. بيقلل الحليب، فتجنّبه بالرضاعة.
mon: الضغط عند مرضى الضغط
ix: مثبطات MAO واللينيزوليد: نوبة ارتفاع ضغط; أدوية الضغط وحاصرات بيتا: بيقل مفعولها; المحاكيات الودية الثانية والكافيين: تحفيز إضافي; مضادات الاكتئاب ثلاثية الحلقة: بيزيد تأثيره الرافع للضغط
pearl: السودوإيفيدرين ممكن ينشّف حليب الأم، فوجّه المرضعات للمحلول الملحي أو مزيل احتقان موضعي لفترة قصيرة.

@xylometazoline
frm: بخاخ/نقط أنف 0.1% (البالغين)، 0.05% (الأطفال) (Otrivin)
moa: ناهض لمستقبلات ألفا1/ألفا2 (إيميدازولين)، فبتنقبض أوعية بطانة الأنف؛ بيشتغل خلال دقايق وبيدوم 8–10 ساعات.
ind: احتقان الأنف من الرشح أو التهاب الجيوب أو التحسس; احتقان قناة استاكيوس; قبل فحص الأنف
dose: البالغين و≥12 سنة (0.1%): بخة بكل فتحة 2–3 مرات يومياً | 6–11 سنة (0.05%): بخة بكل فتحة 1–2 مرة يومياً | 2–5 سنوات (نقط 0.05%): بس باستشارة طبية، 1–2 نقطة بكل فتحة 1–2 مرة يومياً | أقصى مدة: 7 أيام (3–5 أيام للأطفال)
max: 3 مرات بكل فتحة باليوم؛ 7 أيام
tox: الأطفال اللي ببلعوه: تثبيط الجهاز العصبي، وبطء قلب، وهبوط أو ارتفاع ضغط، وانخفاض حرارة، وغيبوبة.
anti: لا يوجد ترياق. علاج داعم؛ وراقب الطفل 6 ساعات على الأقل.
ade: حرقة وجفاف بالأنف; عطس; صداع; رعاف
sade: احتقان ارتدادي والتهاب الأنف الدوائي مع الاستعمال أكثر من 7 أيام; تأثيرات جهازية عند الرضّع (نعاس، بطء قلب); ارتفاع ضغط (نادر)
ci: الأطفال تحت سنتين; بعد جراحة عبر الوتدي أو أي جراحة بتكشف الأم الجافية; التهاب الأنف الضموري (الجاف); استعمال مثبطات MAO خلال 14 يوم
prec: ارتفاع الضغط وأمراض القلب; فرط نشاط الدرقية; السكري; الزَّرَق; تضخم البروستات
preg: الأفضل استعمال قصير بأقل جرعة؛ وتجنّبه مع ارتفاع الضغط أو تسمم الحمل. الاستعمال القصير مسموح بالرضاعة.
mon: مدة الاستعمال
ix: مثبطات MAO ومضادات الاكتئاب ثلاثية الحلقة: خطر ارتفاع الضغط
pearl: علّم المريض "7 أيام كحد أقصى"؛ الاحتقان الارتدادي بعد الاستعمال الطويل (التهاب الأنف الدوائي) بيخليه مدمن عالبخاخ.

@oxymetazoline
frm: بخاخ أنف 0.05%؛ نقط أطفال 0.025% و0.01% (Afrin، Nasivin)
moa: ناهض لمستقبلات ألفا (إيميدازولين)، فبتنقبض أوعية بطانة الأنف؛ طويل المفعول (لحد 12 ساعة).
ind: احتقان الأنف من الرشح أو الجيوب أو التحسس; الرعاف (على قطنة); احتقان قناة استاكيوس
dose: البالغين و≥6 سنوات (0.05%): 2–3 بخات بكل فتحة كل 10–12 ساعة | 1–5 سنوات (0.025%): 1–2 نقطة بكل فتحة 2–3 مرات يومياً | الرضّع (0.01%): نقطة بكل فتحة 2–3 مرات يومياً، باستشارة طبية | أقصى مدة: 3–7 أيام
max: مرتين خلال 24 ساعة (بخاخ البالغين)
tox: عند الأطفال: تثبيط الجهاز العصبي، وبطء قلب، وهبوط أو ارتفاع ضغط، وتثبيط تنفس.
anti: لا يوجد ترياق. علاج داعم.
ade: لسعة وجفاف بالأنف; عطس; صداع
sade: احتقان ارتدادي (التهاب الأنف الدوائي); سمية جهازية عند الأطفال الصغار إذا انبلع أو انستعمل كثير; ارتفاع ضغط
ci: التهاب الأنف الضموري; بعد جراحة عبر الوتدي; استعمال مثبطات MAO خلال 14 يوم; تركيز البالغين للأطفال تحت سنة
prec: ارتفاع الضغط وأمراض القلب; فرط نشاط الدرقية; السكري; تضخم البروستات; خلي كورس البالغين 3 أيام إذا بتقدر
preg: الاستعمال القصير بأقل جرعة مقبول. مسموح بالرضاعة لكورسات قصيرة.
mon: مدة الاستعمال
ix: مثبطات MAO ومضادات الاكتئاب ثلاثية الحلقة: بيزيد ارتفاع الضغط
pearl: اختار التركيز حسب عمر الطفل؛ بخاخ البالغين 0.05% لطفل صغير سبب شائع للنعاس وبطء النبض.

@dextromethorphan
frm: شراب 7.5–15 ملغ/5 مل، غالباً مخلوط مع مضادات هيستامين أو مزيلات احتقان أو باراسيتامول؛ أقراص استحلاب
moa: مثبط سعال مركزي: حاصر لمستقبلات NMDA وناهض σ1 بمركز السعال بالنخاع المستطيل؛ ومثبط ضعيف لإعادة امتصاص السيروتونين؛ وما إله تأثير مسكّن أو أفيوني بالجرعات العادية.
ind: السعال الناشف غير المنتج (تخفيف قصير المدى)
dose: البالغين و≥12 سنة: 10–20 ملغ كل 4 ساعات أو 30 ملغ كل 6–8 ساعات | 6–11 سنة: 5–10 ملغ كل 4 ساعات أو 15 ملغ كل 6–8 ساعات | تحت 6 سنوات: مش منصوح (منتجات الرشح والسعال)
max: 120 ملغ يومياً (البالغين)؛ 60 ملغ يومياً (6–11 سنة)
tox: ترنّح، ورأرأة، وهيجان، وهلوسات، وانفصال عن الواقع، وتسرّع قلب، ومتلازمة سيروتونين؛ وتثبيط تنفس عند الأطفال.
anti: النالوكسون ممكن يعكس بعض تأثيرات الجهاز العصبي والتنفس؛ وبنزوديازيبينات للهيجان؛ وعالج متلازمة السيروتونين (سيبروهيبتادين).
ade: دوخة; نعاس; غثيان; اضطراب معدة
sade: متلازمة سيروتونين مع الأدوية السيروتونينية; إساءة استعمال لتأثيره الانفصالي; تثبيط تنفس عند الأطفال الصغار
ci: استعمال مثبطات MAO خلال 14 يوم (ومنها اللينيزوليد); الأطفال تحت 6 سنوات (خلطات بدون وصفة); السعال المنتج مع احتباس البلغم أو نوبة ربو
prec: السعال المزمن (ربو، تدخين، سعال مثبطات ACE: عالج السبب); القصور الكبدي; إساءة الاستعمال عند المراهقين; الخلطات اللي فيها باراسيتامول (احسب مجموع الباراسيتامول)
preg: البيانات المتوفرة ما بتبيّن زيادة بالتشوهات؛ والاستعمال القصير مقبول. كميات قليلة بالحليب؛ الاستعمال المتقطع مسموح.
mon: الاستجابة؛ وانتبه للشراء المتكرر اللي بيدل على إساءة استعمال
ix: مثبطات SSRI وSNRI والترامادول واللينيزوليد ومثبطات MAO: متلازمة سيروتونين; الفلوكسيتين والباروكسيتين والكينيدين والبوبروبيون: بيرتفع مستواه (تثبيط CYP2D6); الكحول والمهدئات: تأثير إضافي على الجهاز العصبي
pearl: شراء مراهق لشراب DXM بشكل متكرر علامة خطر؛ هو من أكثر الأدوية بدون وصفة اللي بتنساء استعمالها.

@guaifenesin
frm: شراب 100 ملغ/5 مل؛ أقراص 200–400 ملغ؛ ممتد المفعول 600 و1200 ملغ (Robitussin، Mucinex)
moa: طارد للبلغم، بيُعتقد إنه بيحفّز أعصاب المعدة الحسية فبيزيد سوائل المجاري التنفسية انعكاسياً، فبيصير البلغم أخف وأسهل يطلع.
ind: السعال المنتج (البلغمي) مع بلغم ثقيل; مساعد بالتهاب القصبات الحاد والرشح
dose: البالغين و≥12 سنة: 200–400 ملغ كل 4 ساعات | ممتد المفعول (البالغين): 600–1200 ملغ كل 12 ساعة | 6–11 سنة: 100–200 ملغ كل 4 ساعات | ينوخذ مع مي كثير
max: 2400 ملغ يومياً (البالغين)؛ 1200 ملغ يومياً (6–11 سنة)
tox: غثيان واستفراغ ونعاس؛ وحصى كلى مع إساءة الاستعمال المزمنة بجرعات عالية.
anti: لا يوجد ترياق. علاج داعم.
ade: غثيان; استفراغ; دوخة; صداع; طفح جلدي
sade: حصى كلى مع الاستعمال المفرط المزمن (نادر); فرط حساسية (نادر)
ci: فرط الحساسية; الأطفال تحت 6 سنوات (خلطات الرشح والسعال)
prec: سعال أكثر من أسبوع أو حرارة أو طفح: حوّله للطبيب; الخلطات (افحص المكونات الثانية)
preg: تجنّبه بالثلث الأول إذا بتقدر؛ وغير هيك مقبول لفترة قصيرة. مسموح بالرضاعة (بيانات محدودة).
mon: الاستجابة
ix: ما في تداخلات مهمة سريرياً
pearl: الغوايفينيسين بيفيد بس مع شرب مي كفاية، فقول للمريض يشرب كاسة مي كاملة مع كل جرعة.
"""
