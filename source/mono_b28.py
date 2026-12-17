# Batch 28 – coxibs and oxicams, oral cephalosporins, moxifloxacin, ARBs, ramipril
EN = r"""
@etoricoxib
frm: Tablets 30, 60, 90, 120 mg (Arcoxia, Etorix); not marketed in the US
moa: Highly selective COX-2 inhibitor → less prostaglandin-mediated pain and inflammation with less gastric COX-1 inhibition than non-selective NSAIDs; long half-life (~22 hours) allows once-daily dosing.
ind: Osteoarthritis; Rheumatoid arthritis; Ankylosing spondylitis; Acute gouty arthritis; Short-term pain after dental surgery
dose: Osteoarthritis: 30 mg once daily, up to 60 mg | Rheumatoid arthritis / ankylosing spondylitis: 60 mg once daily, up to 90 mg | Acute gout: 120 mg once daily, max 8 days | Dental surgery pain: 90 mg once daily, max 3 days | Hepatic impairment: mild max 60 mg daily; moderate max 30 mg daily
max: 120 mg/day (acute gout only, ≤8 days); 90 mg/day for chronic use
tox: Nausea, epigastric pain, drowsiness; renal failure and GI bleeding with large overdoses.
anti: No antidote. Supportive care; not removed by haemodialysis.
ade: Oedema and fluid retention; Raised blood pressure; Dyspepsia and abdominal pain; Dizziness and headache; Raised liver enzymes
sade: Myocardial infarction and stroke; Hypertension (more than other NSAIDs); Heart failure worsening; Acute kidney injury; GI ulceration and bleeding (less than non-selective NSAIDs); Severe skin reactions
ci: Ischaemic heart disease, peripheral arterial or cerebrovascular disease; Heart failure (NYHA II–IV); Uncontrolled hypertension (persistently above 140/90); CrCl <30 mL/min; Active peptic ulcer or GI bleeding; Inflammatory bowel disease; Pregnancy and breastfeeding; Children under 16
prec: Check blood pressure before and 2 weeks after starting; Cardiovascular risk factors (diabetes, smoking, hyperlipidaemia); Dehydration and renal impairment; Elderly; Lowest effective dose for the shortest time
preg: Contraindicated in pregnancy and breastfeeding.
mon: Blood pressure (especially in the first 2 weeks), renal function, oedema
ix: ACE inhibitors, ARBs, diuretics — reduced antihypertensive effect and AKI risk; Warfarin — INR rise; Lithium, methotrexate — raised levels; Low-dose aspirin — loses its GI advantage; Rifampicin — reduced levels; Ethinylestradiol — raised oestrogen exposure
pearl: Etoricoxib raises blood pressure more than most NSAIDs — check BP within 2 weeks and never give it to an uncontrolled hypertensive.

@cefaclor
frm: Capsules 250, 500 mg; suspension 125, 250 mg/5 mL; modified-release tablets 375, 500, 750 mg (Ceclor, Distaclor)
moa: Second-generation oral cephalosporin: binds penicillin-binding proteins and blocks cell-wall cross-linking (bactericidal); some activity against H. influenzae and M. catarrhalis, weak against beta-lactamase producers.
ind: Acute otitis media; Upper and lower respiratory tract infections; Pharyngitis and tonsillitis; Uncomplicated urinary tract infections; Skin and soft-tissue infections
dose: Adults: 250–500 mg every 8 hours | Modified-release tablets: 375–750 mg every 12 hours with food | Children >1 month: 20 mg/kg/day in 3 divided doses | Otitis media and severe infections (children): 40 mg/kg/day in 3 divided doses | Renal impairment: usually no change
max: 4 g/day (adults); 1 g/day (children)
tox: Nausea, vomiting, diarrhoea; seizures rarely with very high levels.
anti: No antidote. Supportive care; haemodialysis removes cefaclor.
ade: Diarrhoea; Nausea; Skin rash and itching; Vaginal candidiasis; Raised eosinophils
sade: Serum sickness-like reaction (rash, joint pain, fever — mainly in children, after a few days); Anaphylaxis; Clostridioides difficile colitis; Stevens–Johnson syndrome (rare); Positive Coombs test or haemolysis
ci: Cephalosporin allergy; Serious immediate (anaphylactic) reaction to penicillin
prec: Penicillin allergy — small cross-reactivity risk; History of colitis; Renal impairment with long courses; Shake suspension well and keep refrigerated (14 days)
preg: Considered safe in pregnancy. Compatible with breastfeeding.
mon: Clinical response, diarrhoea, rash or joint pain
ix: Warfarin — INR rise; Probenecid — raised levels; Antacids (aluminium/magnesium) — reduced absorption of MR tablets within 1 hour; Live typhoid vaccine — reduced response
pearl: A child with rash, fever and painful joints a week into cefaclor likely has serum-sickness — stop it and avoid cefaclor in future.

@cefdinir
frm: Capsules 300 mg; suspension 125, 250 mg/5 mL (Omnicef, Cefdin)
moa: Third-generation oral cephalosporin: inhibits cell-wall synthesis (bactericidal); stable against many beta-lactamases; good cover of S. pneumoniae (penicillin-sensitive), H. influenzae, M. catarrhalis and S. pyogenes.
ind: Acute otitis media; Acute sinusitis; Pharyngitis and tonsillitis; Community-acquired pneumonia and acute exacerbation of chronic bronchitis; Uncomplicated skin infections
dose: Adults and ≥13 years: 300 mg every 12 hours or 600 mg once daily (twice daily for pneumonia and skin infections) | Children 6 months–12 years: 7 mg/kg every 12 hours or 14 mg/kg once daily | Duration: 5–10 days (10 days for pharyngitis and skin) | CrCl <30: 300 mg once daily (children 7 mg/kg once daily)
max: 600 mg/day
tox: Nausea, vomiting, abdominal pain, diarrhoea.
anti: No antidote. Supportive care; haemodialysis removes cefdinir.
ade: Diarrhoea; Nausea; Headache; Vaginal candidiasis; Red or brick-coloured stools with iron
sade: Clostridioides difficile colitis; Anaphylaxis; Severe skin reactions (rare); Haemolytic anaemia (rare)
ci: Cephalosporin allergy; Anaphylaxis to penicillin
prec: Penicillin allergy; Iron supplements and iron-fortified formula — separate and expect red stools; Renal impairment; History of colitis
preg: Considered safe in pregnancy. Not detected in breast milk in studies — compatible.
mon: Clinical response, diarrhoea
ix: Iron supplements — absorption falls by about 80% (give cefdinir 2 hours before iron); Aluminium/magnesium antacids — reduced absorption (separate by 2 hours); Probenecid — raised levels
pearl: Warn parents that cefdinir with iron-fortified milk can turn stools red — it's harmless, not blood.

@cefadroxil
frm: Capsules 500 mg; tablets 1 g; suspension 125, 250, 500 mg/5 mL (Duricef, Biodroxil)
moa: First-generation cephalosporin: bactericidal cell-wall inhibitor; strong against streptococci and methicillin-sensitive staphylococci, limited Gram-negative activity; long half-life allows once- or twice-daily dosing.
ind: Streptococcal pharyngitis and tonsillitis; Skin and soft-tissue infections; Uncomplicated urinary tract infections; Bone and joint infections (step-down)
dose: Adults: 1–2 g/day in 1–2 doses | Pharyngitis (adults): 1 g once daily for 10 days | Children: 30 mg/kg/day in 2 divided doses (once daily for pharyngitis or impetigo) | Renal: CrCl 25–50 → 1 g then 500 mg every 12 h; 10–25 → every 24 h; <10 → every 36 h
max: 4 g/day (adults); 2 g/day (children)
tox: Nausea, vomiting, diarrhoea; seizures with very high levels in renal failure.
anti: No antidote. Supportive care; haemodialysis removes cefadroxil.
ade: Diarrhoea; Nausea; Rash; Vaginal candidiasis; Abdominal pain
sade: Anaphylaxis; Clostridioides difficile colitis; Stevens–Johnson syndrome (rare); Raised liver enzymes
ci: Cephalosporin allergy; Anaphylaxis to penicillin
prec: Penicillin allergy; Renal impairment — adjust; History of colitis; Complete the full 10-day course for strep throat
preg: Considered safe in pregnancy. Compatible with breastfeeding.
mon: Clinical response, renal function in long courses
ix: Probenecid — raised levels; Warfarin — INR rise; Live typhoid vaccine — reduced response
pearl: Cefadroxil once daily for 10 days is an easy alternative to penicillin for strep throat in non-anaphylactic penicillin allergy.

@cefpodoxime
frm: Tablets 100, 200 mg; suspension 40 mg/5 mL or 50, 100 mg/5 mL (Orelox, Vantin)
moa: Third-generation oral cephalosporin (prodrug cefpodoxime proxetil): bactericidal cell-wall inhibitor; broader Gram-negative cover and beta-lactamase stability than older oral agents.
ind: Pharyngitis and tonsillitis; Acute sinusitis and otitis media; Community-acquired pneumonia and acute bronchitis exacerbations; Uncomplicated urinary tract infections; Uncomplicated gonorrhoea (single dose)
dose: Pharyngitis / UTI: 100 mg every 12 hours | Sinusitis / pneumonia / skin: 200 mg every 12 hours | Gonorrhoea: 200 mg single dose | Children: 5 mg/kg every 12 hours (max 200 mg per dose) | CrCl <30: every 24 hours; take tablets with food
max: 800 mg/day (skin infections); 400 mg/day in children
tox: Nausea, vomiting, diarrhoea, abdominal pain.
anti: No antidote. Supportive care; partly removed by haemodialysis.
ade: Diarrhoea; Nausea; Headache; Rash; Vaginal candidiasis
sade: Clostridioides difficile colitis; Anaphylaxis; Severe skin reactions (rare); Raised liver enzymes
ci: Cephalosporin allergy; Anaphylaxis to penicillin
prec: Penicillin allergy; Renal impairment; Antacids and acid-suppressants reduce absorption; History of colitis
preg: Considered safe in pregnancy. Small amounts in milk — compatible.
mon: Clinical response, diarrhoea
ix: Antacids, H2-blockers, PPIs — absorption falls by 30–40% (give 2 hours apart, with food); Probenecid — raised levels; Warfarin — INR rise
pearl: Cefpodoxime tablets need an acidic stomach and food — a patient on omeprazole absorbs noticeably less.

@moxifloxacin
frm: Tablets 400 mg; IV infusion 400 mg/250 mL; eye drops 0.5% (Avelox, Vigamox, Moxiflox)
moa: Fourth-generation fluoroquinolone: inhibits DNA gyrase and topoisomerase IV (bactericidal); strong against S. pneumoniae, atypicals and anaerobes; weak against Pseudomonas; mainly hepatic clearance, so no renal dose change.
ind: Community-acquired pneumonia (when other antibiotics are unsuitable); Acute bacterial sinusitis and bronchitis exacerbations (second line); Complicated skin and intra-abdominal infections; Pelvic inflammatory disease; Bacterial conjunctivitis (eye drops); Drug-resistant tuberculosis (specialist)
dose: Adults: 400 mg once daily (oral or IV) | Sinusitis: 7 days; bronchitis exacerbation: 5–10 days | Pneumonia: 7–14 days | Eye drops: 1 drop 3 times daily for 7 days (from 1 month of age) | No adjustment in renal impairment or for weight
max: 400 mg/day
tox: Dizziness, confusion, seizures, QT prolongation and arrhythmias, hypoglycaemia.
anti: No antidote. ECG monitoring; activated charcoal early; supportive care.
ade: Nausea and diarrhoea; Dizziness; Headache; Taste disturbance; Raised liver enzymes
sade: QT prolongation and torsades; Tendinitis and tendon rupture; Peripheral neuropathy; Aortic aneurysm and dissection; Severe hypo- or hyperglycaemia; Hepatotoxicity; Psychiatric effects and seizures; Clostridioides difficile colitis; Myasthenia gravis exacerbation
ci: Under 18 years (oral/IV); Pregnancy and breastfeeding; Known QT prolongation, low potassium, significant bradycardia or heart failure with low EF; Severe hepatic impairment (Child-Pugh C or transaminases >5× ULN); Previous fluoroquinolone tendon disorder
prec: Reserve for when first-line antibiotics are unsuitable; Elderly, steroids, transplant — tendon rupture; Diabetes — glucose swings; Epilepsy; Aortic aneurysm risk; Avoid sun exposure
preg: Contraindicated in pregnancy and breastfeeding (oral and IV); eye drops acceptable.
mon: ECG in cardiac risk, glucose in diabetics, tendon pain, LFTs
ix: Other QT-prolonging drugs (macrolides, antipsychotics, citalopram, amiodarone) — torsades; Antacids, iron, zinc, calcium, sucralfate — reduced absorption (take moxifloxacin 4 h before or 8 h after); Corticosteroids — tendon rupture; Antidiabetics — dysglycaemia; Warfarin — INR rise
pearl: Moxifloxacin is the fluoroquinolone that doesn't need a renal dose change — but it's the strongest QT offender of the group.

@irbesartan
frm: Tablets 75, 150, 300 mg; with hydrochlorothiazide 150/12.5, 300/12.5, 300/25 mg (Aprovel, CoAprovel, Avapro)
moa: Angiotensin II receptor blocker (AT1): blocks vasoconstriction and aldosterone release without raising bradykinin (no ACE-inhibitor cough); reduces proteinuria.
ind: Hypertension; Diabetic nephropathy in type 2 diabetes with hypertension
dose: Hypertension: 150 mg once daily, up to 300 mg | Haemodialysis or age >75 years: start 75 mg | Diabetic nephropathy: 150 mg once daily, target 300 mg | Volume depletion: correct first or start 75 mg
max: 300 mg/day
tox: Hypotension, tachycardia or bradycardia.
anti: No antidote. IV saline; not dialysable.
ade: Dizziness; Hyperkalaemia; Fatigue; Orthostatic hypotension; Musculoskeletal pain
sade: Acute kidney injury (especially with renal artery stenosis or dehydration); Severe hyperkalaemia; Angioedema (rare); Fetal toxicity
ci: Pregnancy (2nd and 3rd trimester); With aliskiren in diabetes or eGFR <60; Severe hepatic impairment (some labels)
prec: Volume depletion; Renal artery stenosis; Hyperkalaemia risk; Aortic or mitral stenosis; Sick-day rules — pause during vomiting or diarrhoea
preg: Contraindicated (fetotoxic); switch before conception. Not recommended in breastfeeding (no data).
mon: Blood pressure, creatinine and potassium at baseline and 1–2 weeks after starting or dose change
ix: Potassium supplements, spironolactone, amiloride, trimethoprim — hyperkalaemia; NSAIDs — reduced effect and AKI; Lithium — toxicity; ACE inhibitors, aliskiren — dual RAAS blockade (avoid)
pearl: ARBs are the switch for an ACE-inhibitor cough — but not for ACE-inhibitor angioedema without specialist advice.

@olmesartan
frm: Tablets 10, 20, 40 mg; with hydrochlorothiazide or amlodipine (Olmetec, Benicar, Sevikar)
moa: Angiotensin II receptor blocker (prodrug olmesartan medoxomil, activated in the gut wall); potent, long-acting AT1 blockade with dual renal and hepatic clearance.
ind: Hypertension (adults and children ≥6 years)
dose: Adults: 20 mg once daily, up to 40 mg after 2 weeks | Elderly or volume depletion: start 10 mg | Children 6–16 years: 20–<35 kg 10 mg once daily (max 20 mg); ≥35 kg 20 mg once daily (max 40 mg) | Moderate renal impairment: max 20 mg; CrCl <20 not recommended
max: 40 mg/day
tox: Hypotension, tachycardia or bradycardia.
anti: No antidote. IV saline; not dialysable.
ade: Dizziness; Headache; Hyperkalaemia; Fatigue; Back pain
sade: Sprue-like enteropathy (severe chronic diarrhoea and weight loss, months to years after starting); Acute kidney injury; Severe hyperkalaemia; Fetal toxicity
ci: Pregnancy (2nd and 3rd trimester); Biliary obstruction; With aliskiren in diabetes or eGFR <60
prec: Unexplained chronic diarrhoea — consider olmesartan enteropathy and stop it; Volume depletion; Renal artery stenosis; Hyperkalaemia risk
preg: Contraindicated (fetotoxic); switch before conception. Not recommended in breastfeeding.
mon: Blood pressure, creatinine, potassium; bowel habit in long-term use
ix: Potassium-sparing diuretics, potassium supplements — hyperkalaemia; NSAIDs — reduced effect and AKI; Lithium — toxicity; Colesevelam — reduced absorption (give olmesartan 4 hours before); ACE inhibitors, aliskiren — dual RAAS blockade
pearl: Chronic diarrhoea and weight loss in a patient on olmesartan can be a drug enteropathy that mimics coeliac disease — it resolves after stopping.

@telmisartan
frm: Tablets 20, 40, 80 mg; with hydrochlorothiazide or amlodipine (Micardis, Micardis Plus, Twynsta)
moa: Angiotensin II receptor blocker with the longest half-life of the class (~24 hours) and partial PPAR-γ activity; cleared almost entirely in bile.
ind: Hypertension; Cardiovascular risk reduction in patients ≥55 years with atherosclerotic disease or diabetes with organ damage
dose: Hypertension: 40 mg once daily (20 mg may suffice), up to 80 mg | Cardiovascular prevention: 80 mg once daily | Mild-to-moderate hepatic impairment: max 40 mg | Renal impairment: no adjustment (not removed by dialysis)
max: 80 mg/day
tox: Hypotension, tachycardia or bradycardia, dizziness.
anti: No antidote. IV saline; not dialysable.
ade: Dizziness; Back pain; Hyperkalaemia; Diarrhoea; Upper respiratory symptoms
sade: Acute kidney injury; Severe hyperkalaemia; Angioedema (rare); Fetal toxicity
ci: Pregnancy (2nd and 3rd trimester); Biliary obstruction or severe hepatic impairment; With aliskiren in diabetes or eGFR <60; Hereditary fructose intolerance (combination tablets with sorbitol)
prec: Hepatic impairment; Volume depletion; Renal artery stenosis; Hyperkalaemia risk
preg: Contraindicated (fetotoxic); switch before conception. Not recommended in breastfeeding.
mon: Blood pressure, creatinine and potassium after starting or dose change
ix: Digoxin — raised levels (monitor); Potassium-sparing diuretics, potassium supplements — hyperkalaemia; NSAIDs — reduced effect and AKI; Lithium — toxicity; ACE inhibitors, aliskiren — dual RAAS blockade
pearl: Telmisartan's 24-hour half-life covers the early-morning blood-pressure surge even if a dose is taken late.

@ramipril
frm: Capsules or tablets 1.25, 2.5, 5, 10 mg; with hydrochlorothiazide or amlodipine (Tritace, Triatec)
moa: ACE inhibitor prodrug converted in the liver to ramiprilat → less angiotensin II and aldosterone, more bradykinin; tissue-ACE binding with proven cardiovascular event reduction (HOPE trial).
ind: Hypertension; Cardiovascular prevention in high-risk patients; Heart failure after myocardial infarction; Heart failure; Diabetic and non-diabetic nephropathy
dose: Hypertension: 2.5 mg once daily, increase every 2–4 weeks to max 10 mg | Cardiovascular prevention: 2.5 mg once daily for 1 week, 5 mg for 3 weeks, then 10 mg | After MI with heart failure: 2.5 mg twice daily (from 48 h after MI), target 5 mg twice daily | Heart failure: 1.25 mg once daily, increase slowly to 10 mg/day | Renal: CrCl 30–60 max 5 mg; <30 start 1.25 mg, max 5 mg
max: 10 mg/day
tox: Hypotension, bradycardia, renal failure, electrolyte disturbance.
anti: No antidote. IV saline; ramiprilat is poorly dialysable.
ade: Dry cough; Dizziness; Headache; Hyperkalaemia; Fatigue
sade: Angioedema; Acute kidney injury; Severe hyperkalaemia; Neutropenia (rare); Fetal toxicity
ci: History of angioedema; With sacubitril/valsartan (36-hour gap); Pregnancy; With aliskiren in diabetes or eGFR <60; Bilateral renal artery stenosis; Haemodynamically unstable patients
prec: Volume depletion or high-dose diuretics — first-dose hypotension; Renal impairment; Hyperkalaemia risk; Aortic stenosis; Sick-day rules
preg: Contraindicated (fetotoxic); switch before conception. Enalapril or captopril preferred in breastfeeding.
mon: Blood pressure, creatinine and potassium at baseline and 1–2 weeks after starting or dose change
ix: Potassium supplements, spironolactone, amiloride, trimethoprim — hyperkalaemia; NSAIDs — reduced effect and AKI; Lithium — toxicity; Sacubitril/valsartan, aliskiren — contraindicated combinations; Gliptins, mTOR inhibitors — angioedema
pearl: Ramipril capsules can be opened and mixed with water or apple juice for patients who can't swallow them.

@piroxicam
frm: Capsules 10, 20 mg; dispersible tablets 20 mg; suppositories 20 mg; gel 0.5%; eye drops 0.1% (Feldene, Brexin, Piroftal)
moa: Non-selective NSAID (oxicam) inhibiting COX-1 and COX-2; very long half-life (~50 hours), so steady state takes 7–12 days.
ind: Symptomatic relief of osteoarthritis, rheumatoid arthritis and ankylosing spondylitis (when other NSAIDs are unsuitable); Local musculoskeletal pain (gel); Post-operative eye inflammation (eye drops)
dose: Oral or rectal: 20 mg once daily (some patients 10 mg) — not first-line, review after 14 days | Elderly: 10 mg once daily or avoid | Gel: apply 3–4 times daily to the painful area | Eye drops: 1 drop 3–4 times daily | Take with food; give with a PPI if GI risk
max: 20 mg/day
tox: Nausea, epigastric pain, drowsiness; GI bleeding, renal failure and seizures in large overdoses; long half-life prolongs toxicity.
anti: No antidote. Supportive care; repeated activated charcoal may speed elimination.
ade: Dyspepsia and epigastric pain; Nausea; Oedema; Dizziness; Rash
sade: GI ulceration and bleeding (higher risk than most NSAIDs); Serious skin reactions (SJS/TEN, fixed drug eruption); Cardiovascular thrombotic events; Acute kidney injury; Photosensitivity
ci: History of GI ulcer, bleeding or perforation; Previous serious skin reaction to any drug; Severe heart failure; Severe hepatic or renal impairment; Third trimester of pregnancy; NSAID-induced asthma; With other NSAIDs or anticoagulants
prec: Elderly — avoid if possible; Use only when other NSAIDs fail, with gastroprotection; Cardiovascular disease and hypertension; Renal impairment and dehydration
preg: Avoid, especially from 20 weeks and in the third trimester. Low milk levels — ibuprofen preferred in breastfeeding.
mon: GI symptoms, blood pressure, renal function, skin reactions
ix: Warfarin, DOACs, antiplatelets — bleeding; SSRIs, corticosteroids — GI bleeding; ACE inhibitors, ARBs, diuretics — reduced effect and AKI; Lithium, methotrexate — raised levels; Other NSAIDs — contraindicated
pearl: European regulators restricted oral piroxicam to second-line use because of GI bleeding and skin reactions — the gel and eye drops don't carry that risk.

@lornoxicam
frm: Tablets 4, 8 mg; rapid-release 8 mg; injection 8 mg vial (Xefo)
moa: Non-selective NSAID (oxicam) with balanced COX-1/COX-2 inhibition; unlike other oxicams, short half-life (3–5 hours) so it suits acute pain.
ind: Acute mild to moderate pain (post-operative, dental, musculoskeletal); Osteoarthritis and rheumatoid arthritis; Acute low back pain
dose: Acute pain (oral): 8–16 mg/day in 2–3 doses (first day up to 24 mg) | Osteoarthritis / rheumatoid arthritis: 12 mg/day in 2–3 doses, max 16 mg | Injection (IV/IM): 8 mg, a further 8 mg may be given; max 24 mg on day 1, then 8 mg twice daily | Elderly >65 or mild-moderate renal impairment: max 12 mg/day
max: 16 mg/day (24 mg on the first day of acute pain)
tox: Nausea, vomiting, epigastric pain; GI bleeding, renal failure, convulsions in large overdoses.
anti: No antidote. Supportive care; activated charcoal; cholestyramine may help.
ade: Dyspepsia and abdominal pain; Nausea; Dizziness; Headache; Diarrhoea
sade: GI ulceration and bleeding; Cardiovascular thrombotic events; Acute kidney injury; Severe skin reactions (rare); Thrombocytopenia (rare)
ci: Active GI ulcer or bleeding, or recurrent history; Severe heart failure; Severe hepatic impairment; Serum creatinine >700 µmol/L or severe renal impairment; Third trimester of pregnancy; NSAID-induced asthma; Bleeding disorders
prec: Elderly; Cardiovascular disease and hypertension; Renal impairment and dehydration; With anticoagulants, steroids, SSRIs; Gastroprotection in high-risk patients
preg: Avoid, especially from 20 weeks and in the third trimester. Avoid in breastfeeding (no data).
mon: GI symptoms, renal function, blood pressure in longer use
ix: Warfarin, DOACs — bleeding; Cimetidine — raised levels; ACE inhibitors, ARBs, diuretics — reduced effect and AKI; Lithium, methotrexate — raised levels; SSRIs, corticosteroids — GI bleeding
pearl: Lornoxicam is the short-acting oxicam — useful for acute pain where piroxicam's 50-hour half-life would be a drawback.
"""

AR = r"""
@etoricoxib
frm: أقراص 30، 60، 90، 120 ملغ (Arcoxia، Etorix)؛ مش مسوّق بأمريكا
moa: مثبط انتقائي جداً لـ COX-2، فبيقل الألم والالتهاب اللي بتعمله البروستاغلاندينات، مع تثبيط أقل لـ COX-1 بالمعدة من مضادات الالتهاب غير الانتقائية؛ عمر نصفه طويل (~22 ساعة) فبينوخذ مرة باليوم.
ind: الفصال العظمي; التهاب المفاصل الروماتويدي; التهاب الفقار المقسّط; نوبة النقرس الحادة; ألم قصير المدى بعد عمليات الأسنان
dose: الفصال العظمي: 30 ملغ مرة يومياً، لحد 60 ملغ | الروماتويد والفقار المقسّط: 60 ملغ مرة يومياً، لحد 90 ملغ | النقرس الحاد: 120 ملغ مرة يومياً، أقصى 8 أيام | ألم عمليات الأسنان: 90 ملغ مرة يومياً، أقصى 3 أيام | القصور الكبدي: الخفيف أقصى 60 ملغ يومياً؛ المتوسط أقصى 30 ملغ يومياً
max: 120 ملغ يومياً (للنقرس الحاد بس، ≤8 أيام)؛ 90 ملغ يومياً للاستعمال المزمن
tox: غثيان، ألم بأعلى البطن، نعاس؛ وفشل كلوي ونزيف هضمي بالجرعات الكبيرة.
anti: لا يوجد ترياق. علاج داعم؛ وما بينشال بالغسيل الكلوي.
ade: وذمة واحتباس سوائل; ارتفاع الضغط; عسر هضم وألم بطن; دوخة وصداع; ارتفاع إنزيمات الكبد
sade: جلطة قلبية ودماغية; ارتفاع الضغط (أكثر من باقي مضادات الالتهاب); تفاقم فشل القلب; أذية كلوية حادة; تقرح ونزيف هضمي (أقل من غير الانتقائية); تفاعلات جلدية شديدة
ci: مرض قلب إقفاري أو مرض شرايين طرفية أو دماغية; فشل القلب (NYHA II–IV); ضغط غير مضبوط (فوق 140/90 بشكل مستمر); تصفية أقل من 30 مل/دقيقة; قرحة نشطة أو نزيف هضمي; مرض الأمعاء الالتهابي; الحمل والرضاعة; الأطفال تحت 16 سنة
prec: افحص الضغط قبل البدء وبعد أسبوعين; عوامل الخطورة القلبية (سكري، تدخين، دهون); الجفاف والقصور الكلوي; كبار السن; أقل جرعة فعالة لأقصر مدة
preg: ممنوع بالحمل والرضاعة.
mon: الضغط (خصوصاً أول أسبوعين)، ووظائف الكلى، والوذمة
ix: مثبطات ACE وحاصرات ARB والمدرات: بيقل مفعولهم الخافض للضغط وخطر أذية كلوية; الوارفارين: ارتفاع INR; الليثيوم والميثوتريكسات: بيرتفع مستواهم; الأسبرين بجرعة قليلة: بتروح ميزته على المعدة; الريفامبيسين: بينزل مستواه; الإيثينيل إستراديول: بيزيد التعرض للإستروجين
pearl: الإيتوريكوكسيب بيرفع الضغط أكثر من معظم مضادات الالتهاب؛ افحص الضغط خلال أسبوعين وما تعطيه أبداً لمريض ضغطه مش مضبوط.

@cefaclor
frm: كبسولات 250، 500 ملغ؛ معلق 125، 250 ملغ/5 مل؛ أقراص معدّلة الإطلاق 375، 500، 750 ملغ (Ceclor، Distaclor)
moa: سيفالوسبورين فموي من الجيل الثاني: بيرتبط بالبروتينات الرابطة للبنسلين وبيمنع ترابط جدار الخلية (قاتل للبكتيريا)؛ إله فعالية على H. influenzae وM. catarrhalis، وضعيف على المنتجة لبيتا لاكتاماز.
ind: التهاب الأذن الوسطى الحاد; التهابات الجهاز التنفسي العلوي والسفلي; التهاب البلعوم واللوزتين; التهابات المسالك البولية غير المعقدة; التهابات الجلد والأنسجة الرخوة
dose: البالغين: 250–500 ملغ كل 8 ساعات | الأقراص معدّلة الإطلاق: 375–750 ملغ كل 12 ساعة مع الأكل | الأطفال فوق شهر: 20 ملغ/كغ يومياً على 3 جرعات | التهاب الأذن والالتهابات الشديدة (الأطفال): 40 ملغ/كغ يومياً على 3 جرعات | القصور الكلوي: غالباً بدون تغيير
max: 4 غرام يومياً (البالغين)؛ 1 غرام يومياً (الأطفال)
tox: غثيان، استفراغ، إسهال؛ ونادراً تشنجات مع المستويات العالية كثير.
anti: لا يوجد ترياق. علاج داعم؛ والغسيل الكلوي بيشيله.
ade: إسهال; غثيان; طفح وحكة; التهاب مهبلي فطري; ارتفاع الحمضات
sade: تفاعل شبيه بداء المصل (طفح، ألم مفاصل، حرارة، غالباً عند الأطفال بعد كم يوم); تأق; التهاب القولون بالمطثية العسيرة; متلازمة ستيفنز جونسون (نادرة); اختبار كومبس إيجابي أو انحلال دم
ci: حساسية للسيفالوسبورينات; تفاعل فوري خطير (تأق) للبنسلين
prec: حساسية البنسلين: خطر تصالب بسيط; تاريخ التهاب قولون; القصور الكلوي مع الكورسات الطويلة; رجّ المعلق منيح وخليه بالثلاجة (14 يوم)
preg: يعتبر آمن بالحمل. مسموح بالرضاعة.
mon: الاستجابة السريرية، والإسهال، والطفح أو ألم المفاصل
ix: الوارفارين: ارتفاع INR; البروبينيسيد: بيرتفع مستواه; مضادات الحموضة (ألمنيوم/مغنيسيوم): بيقل امتصاص الأقراص المعدّلة خلال ساعة; لقاح التيفوئيد الحي: بتقل الاستجابة
pearl: طفل عنده طفح وحرارة ومفاصل بتوجعه بعد أسبوع من السيفاكلور غالباً عنده داء المصل؛ وقّفه وتجنّب السيفاكلور بعدين.

@cefdinir
frm: كبسولات 300 ملغ؛ معلق 125، 250 ملغ/5 مل (Omnicef، Cefdin)
moa: سيفالوسبورين فموي من الجيل الثالث: بيثبط تصنيع جدار الخلية (قاتل للبكتيريا)؛ ثابت أمام كثير من إنزيمات بيتا لاكتاماز؛ بيغطي منيح S. pneumoniae (الحساسة للبنسلين) وH. influenzae وM. catarrhalis وS. pyogenes.
ind: التهاب الأذن الوسطى الحاد; التهاب الجيوب الحاد; التهاب البلعوم واللوزتين; ذات الرئة المكتسبة من المجتمع وتفاقم التهاب القصبات المزمن; التهابات الجلد غير المعقدة
dose: البالغين و≥13 سنة: 300 ملغ كل 12 ساعة أو 600 ملغ مرة يومياً (مرتين باليوم لذات الرئة والجلد) | الأطفال 6 شهور–12 سنة: 7 ملغ/كغ كل 12 ساعة أو 14 ملغ/كغ مرة يومياً | المدة: 5–10 أيام (10 أيام للبلعوم والجلد) | تصفية أقل من 30: 300 ملغ مرة يومياً (الأطفال 7 ملغ/كغ مرة يومياً)
max: 600 ملغ يومياً
tox: غثيان، استفراغ، ألم بطن، إسهال.
anti: لا يوجد ترياق. علاج داعم؛ والغسيل الكلوي بيشيله.
ade: إسهال; غثيان; صداع; التهاب مهبلي فطري; براز أحمر أو لون الطوب مع الحديد
sade: التهاب القولون بالمطثية العسيرة; تأق; تفاعلات جلدية شديدة (نادرة); فقر دم انحلالي (نادر)
ci: حساسية للسيفالوسبورينات; تأق للبنسلين
prec: حساسية البنسلين; مكملات الحديد والحليب المدعّم بالحديد: افصل بينهم وتوقّع براز أحمر; القصور الكلوي; تاريخ التهاب قولون
preg: يعتبر آمن بالحمل. ما انكشف بحليب الأم بالدراسات، فمسموح.
mon: الاستجابة السريرية، والإسهال
ix: مكملات الحديد: الامتصاص بينزل حوالي 80% (أعطِ السيفدينير قبل الحديد بساعتين); مضادات الحموضة (ألمنيوم/مغنيسيوم): بيقل الامتصاص (افصل ساعتين); البروبينيسيد: بيرتفع مستواه
pearl: نبّه الأهل إن السيفدينير مع الحليب المدعّم بالحديد ممكن يخلي البراز أحمر؛ هاد مش دم وما بيضر.

@cefadroxil
frm: كبسولات 500 ملغ؛ أقراص 1 غرام؛ معلق 125، 250، 500 ملغ/5 مل (Duricef، Biodroxil)
moa: سيفالوسبورين من الجيل الأول: بيثبط جدار الخلية وقاتل للبكتيريا؛ قوي على العقديات والعنقوديات الحساسة للميثيسيلين، وتغطيته للسالبة غرام محدودة؛ عمر نصفه طويل فبينوخذ مرة أو مرتين باليوم.
ind: التهاب البلعوم واللوزتين بالعقديات; التهابات الجلد والأنسجة الرخوة; التهابات المسالك البولية غير المعقدة; التهابات العظام والمفاصل (بعد الوريدي)
dose: البالغين: 1–2 غرام يومياً على جرعة أو جرعتين | التهاب البلعوم (البالغين): 1 غرام مرة يومياً لمدة 10 أيام | الأطفال: 30 ملغ/كغ يومياً على جرعتين (مرة يومياً للبلعوم أو القوباء) | الكلى: تصفية 25–50 ← 1 غرام بعدين 500 ملغ كل 12 ساعة؛ 10–25 ← كل 24 ساعة؛ أقل من 10 ← كل 36 ساعة
max: 4 غرام يومياً (البالغين)؛ 2 غرام يومياً (الأطفال)
tox: غثيان، استفراغ، إسهال؛ وتشنجات مع المستويات العالية كثير بالفشل الكلوي.
anti: لا يوجد ترياق. علاج داعم؛ والغسيل الكلوي بيشيله.
ade: إسهال; غثيان; طفح; التهاب مهبلي فطري; ألم بطن
sade: تأق; التهاب القولون بالمطثية العسيرة; متلازمة ستيفنز جونسون (نادرة); ارتفاع إنزيمات الكبد
ci: حساسية للسيفالوسبورينات; تأق للبنسلين
prec: حساسية البنسلين; القصور الكلوي: عدّل الجرعة; تاريخ التهاب قولون; كمّل كورس الـ 10 أيام كامل لالتهاب الحلق بالعقديات
preg: يعتبر آمن بالحمل. مسموح بالرضاعة.
mon: الاستجابة السريرية، ووظائف الكلى بالكورسات الطويلة
ix: البروبينيسيد: بيرتفع مستواه; الوارفارين: ارتفاع INR; لقاح التيفوئيد الحي: بتقل الاستجابة
pearl: السيفادروكسيل مرة يومياً لمدة 10 أيام بديل سهل للبنسلين بالتهاب الحلق بالعقديات، إذا حساسية البنسلين مش تأق.

@cefpodoxime
frm: أقراص 100، 200 ملغ؛ معلق 40 ملغ/5 مل أو 50، 100 ملغ/5 مل (Orelox، Vantin)
moa: سيفالوسبورين فموي من الجيل الثالث (دواء أولي سيفبودوكسيم بروكسيتيل): بيثبط جدار الخلية وقاتل للبكتيريا؛ تغطيته للسالبة غرام أوسع وثباته أمام بيتا لاكتاماز أحسن من الأدوية الفموية الأقدم.
ind: التهاب البلعوم واللوزتين; التهاب الجيوب والأذن الوسطى الحاد; ذات الرئة المكتسبة من المجتمع وتفاقم التهاب القصبات; التهابات المسالك البولية غير المعقدة; السيلان غير المعقد (جرعة وحدة)
dose: البلعوم والمسالك البولية: 100 ملغ كل 12 ساعة | الجيوب وذات الرئة والجلد: 200 ملغ كل 12 ساعة | السيلان: 200 ملغ جرعة وحدة | الأطفال: 5 ملغ/كغ كل 12 ساعة (أقصى 200 ملغ بالجرعة) | تصفية أقل من 30: كل 24 ساعة؛ والأقراص تنوخذ مع الأكل
max: 800 ملغ يومياً (التهابات الجلد)؛ 400 ملغ يومياً للأطفال
tox: غثيان، استفراغ، إسهال، ألم بطن.
anti: لا يوجد ترياق. علاج داعم؛ والغسيل الكلوي بيشيل جزء منه.
ade: إسهال; غثيان; صداع; طفح; التهاب مهبلي فطري
sade: التهاب القولون بالمطثية العسيرة; تأق; تفاعلات جلدية شديدة (نادرة); ارتفاع إنزيمات الكبد
ci: حساسية للسيفالوسبورينات; تأق للبنسلين
prec: حساسية البنسلين; القصور الكلوي; مضادات الحموضة ومثبطات الحمض بتقلل الامتصاص; تاريخ التهاب قولون
preg: يعتبر آمن بالحمل. كميات قليلة بالحليب، فمسموح.
mon: الاستجابة السريرية، والإسهال
ix: مضادات الحموضة وحاصرات H2 ومثبطات مضخة البروتون: الامتصاص بينزل 30–40% (افصل ساعتين؛ وخذه مع الأكل); البروبينيسيد: بيرتفع مستواه; الوارفارين: ارتفاع INR
pearl: أقراص السيفبودوكسيم بدها معدة حامضية وأكل؛ المريض اللي على أوميبرازول بيمتص منها أقل بشكل واضح.

@moxifloxacin
frm: أقراص 400 ملغ؛ محلول وريدي 400 ملغ/250 مل؛ قطرة عيون 0.5% (Avelox، Vigamox، Moxiflox)
moa: فلوروكينولون من الجيل الرابع: بيثبط إنزيم DNA gyrase وتوبوأيزوميراز IV (قاتل للبكتيريا)؛ قوي على S. pneumoniae واللانمطية واللاهوائية؛ ضعيف على الزائفة؛ بيطلع غالباً عن طريق الكبد، فما في تعديل جرعة للكلى.
ind: ذات الرئة المكتسبة من المجتمع (لما المضادات الثانية ما بتناسب); التهاب الجيوب الحاد وتفاقم التهاب القصبات (خط ثاني); التهابات الجلد والبطن المعقدة; التهاب الحوض; التهاب الملتحمة البكتيري (قطرة); السل المقاوم (أخصائي)
dose: البالغين: 400 ملغ مرة يومياً (فموي أو وريدي) | الجيوب: 7 أيام؛ تفاقم القصبات: 5–10 أيام | ذات الرئة: 7–14 يوم | قطرة العيون: نقطة 3 مرات يومياً لمدة 7 أيام (من عمر شهر) | بدون تعديل بالقصور الكلوي أو حسب الوزن
max: 400 ملغ يومياً
tox: دوخة، تشوش، تشنجات، إطالة QT واضطراب نظم، هبوط سكر.
anti: لا يوجد ترياق. مراقبة تخطيط القلب؛ وفحم فعال بكير؛ وعلاج داعم.
ade: غثيان وإسهال; دوخة; صداع; تغير بالطعم; ارتفاع إنزيمات الكبد
sade: إطالة QT وتورساد; التهاب وتمزق الأوتار; اعتلال أعصاب طرفي; تمدد وتسلخ الأبهر; هبوط أو ارتفاع سكر شديد; سمية كبدية; تأثيرات نفسية وتشنجات; التهاب القولون بالمطثية العسيرة; تفاقم الوهن العضلي الوبيل
ci: تحت 18 سنة (فموي/وريدي); الحمل والرضاعة; إطالة QT معروفة، نقص بوتاسيوم، بطء قلب واضح أو فشل قلب مع ضعف القذف; القصور الكبدي الشديد (Child-Pugh C أو الإنزيمات أكثر من 5 أضعاف); اضطراب أوتار سابق من الفلوروكينولونات
prec: خليه لما المضادات الأولى ما بتناسب; كبار السن والكورتيزون وزراعة الأعضاء: تمزق الأوتار; السكري: تقلبات السكر; الصرع; خطر تمدد الأبهر; تجنب الشمس
preg: ممنوع بالحمل والرضاعة (فموي ووريدي)؛ والقطرة مقبولة.
mon: تخطيط القلب إذا في خطورة قلبية، والسكر عند مرضى السكري، وألم الأوتار، ووظائف الكبد
ix: الأدوية الثانية اللي بتطوّل QT (الماكروليدات، مضادات الذهان، السيتالوبرام، الأميودارون): تورساد; مضادات الحموضة والحديد والزنك والكالسيوم والسكرالفات: بيقل الامتصاص (خذ الموكسيفلوكساسين قبلهم بـ 4 ساعات أو بعدهم بـ 8); الكورتيزون: تمزق الأوتار; أدوية السكري: اضطراب السكر; الوارفارين: ارتفاع INR
pearl: الموكسيفلوكساسين هو الفلوروكينولون اللي ما بده تعديل للكلى، بس هو الأقوى بالمجموعة بإطالة QT.

@irbesartan
frm: أقراص 75، 150، 300 ملغ؛ مع هيدروكلوروثيازايد 150/12.5، 300/12.5، 300/25 ملغ (Aprovel، CoAprovel، Avapro)
moa: حاصر مستقبلات الأنجيوتنسين II (AT1): بيمنع تضيق الأوعية وإفراز الألدوستيرون بدون ما يرفع البراديكينين (ما بيعمل سعال مثبطات ACE)؛ وبيقلل البروتين بالبول.
ind: ارتفاع الضغط; اعتلال الكلية السكري بالسكري النوع الثاني مع ارتفاع الضغط
dose: الضغط: 150 ملغ مرة يومياً، لحد 300 ملغ | الغسيل الكلوي أو العمر فوق 75: ابدأ 75 ملغ | اعتلال الكلية السكري: 150 ملغ مرة يومياً، والهدف 300 ملغ | نقص السوائل: صحّحه أول أو ابدأ 75 ملغ
max: 300 ملغ يومياً
tox: هبوط ضغط، تسرّع أو بطء قلب.
anti: لا يوجد ترياق. محلول ملحي وريدي؛ وما بينشال بالغسيل.
ade: دوخة; ارتفاع البوتاسيوم; تعب; هبوط ضغط وضعي; آلام عضلات وعظام
sade: أذية كلوية حادة (خصوصاً مع تضيق شريان الكلية أو الجفاف); ارتفاع بوتاسيوم شديد; وذمة وعائية (نادرة); سمية للجنين
ci: الحمل (الثلث الثاني والثالث); مع الأليسكيرين عند مرضى السكري أو تصفية أقل من 60; القصور الكبدي الشديد (ببعض النشرات)
prec: نقص السوائل; تضيق شريان الكلية; خطر ارتفاع البوتاسيوم; تضيق الصمام الأبهري أو التاجي; قواعد أيام المرض: وقّفه مؤقتاً مع الاستفراغ أو الإسهال
preg: ممنوع (سام للجنين)؛ بدّله قبل الحمل. مش منصوح بالرضاعة (ما في بيانات).
mon: الضغط والكرياتينين والبوتاسيوم بالبداية وبعد 1–2 أسبوع من البدء أو تغيير الجرعة
ix: مكملات البوتاسيوم والسبيرونولاكتون والأميلورايد والتريميثوبريم: ارتفاع البوتاسيوم; مضادات الالتهاب: بيقل مفعوله وأذية كلوية; الليثيوم: سمية; مثبطات ACE والأليسكيرين: حصر مزدوج لنظام الرينين (تجنّبه)
pearl: حاصرات ARB هي البديل لسعال مثبطات ACE، بس مش للوذمة الوعائية من مثبطات ACE بدون رأي أخصائي.

@olmesartan
frm: أقراص 10، 20، 40 ملغ؛ مع هيدروكلوروثيازايد أو أملوديبين (Olmetec، Benicar، Sevikar)
moa: حاصر مستقبلات الأنجيوتنسين II (دواء أولي أولميسارتان ميدوكسوميل بيتنشط بجدار الأمعاء)؛ حصر قوي وطويل لـ AT1، وبيطلع عن طريق الكلى والكبد.
ind: ارتفاع الضغط (البالغين والأطفال ≥6 سنوات)
dose: البالغين: 20 ملغ مرة يومياً، لحد 40 ملغ بعد أسبوعين | كبار السن أو نقص السوائل: ابدأ 10 ملغ | الأطفال 6–16 سنة: من 20 لأقل من 35 كغ 10 ملغ مرة يومياً (أقصى 20 ملغ)؛ ≥35 كغ 20 ملغ مرة يومياً (أقصى 40 ملغ) | القصور الكلوي المتوسط: أقصى 20 ملغ؛ تصفية أقل من 20 مش منصوح
max: 40 ملغ يومياً
tox: هبوط ضغط، تسرّع أو بطء قلب.
anti: لا يوجد ترياق. محلول ملحي وريدي؛ وما بينشال بالغسيل.
ade: دوخة; صداع; ارتفاع البوتاسيوم; تعب; ألم ظهر
sade: اعتلال معوي شبيه بالسيلياك (إسهال مزمن شديد ونزول وزن، بعد شهور لسنين من البدء); أذية كلوية حادة; ارتفاع بوتاسيوم شديد; سمية للجنين
ci: الحمل (الثلث الثاني والثالث); انسداد القنوات الصفراوية; مع الأليسكيرين عند مرضى السكري أو تصفية أقل من 60
prec: إسهال مزمن بدون سبب: فكّر باعتلال الأولميسارتان ووقّفه; نقص السوائل; تضيق شريان الكلية; خطر ارتفاع البوتاسيوم
preg: ممنوع (سام للجنين)؛ بدّله قبل الحمل. مش منصوح بالرضاعة.
mon: الضغط والكرياتينين والبوتاسيوم؛ وحركة الأمعاء مع الاستعمال الطويل
ix: المدرات الحافظة للبوتاسيوم ومكملات البوتاسيوم: ارتفاع البوتاسيوم; مضادات الالتهاب: بيقل مفعوله وأذية كلوية; الليثيوم: سمية; الكوليسيفيلام: بيقل الامتصاص (خذ الأولميسارتان قبله بـ 4 ساعات); مثبطات ACE والأليسكيرين: حصر مزدوج لنظام الرينين
pearl: إسهال مزمن ونزول وزن عند مريض على أولميسارتان ممكن يكون اعتلال معوي من الدواء بيشبه السيلياك، وبيروح بعد الإيقاف.

@telmisartan
frm: أقراص 20، 40، 80 ملغ؛ مع هيدروكلوروثيازايد أو أملوديبين (Micardis، Micardis Plus، Twynsta)
moa: حاصر مستقبلات الأنجيوتنسين II، أطول عمر نصف بالمجموعة (~24 ساعة)، ومع نشاط جزئي على PPAR-γ؛ بيطلع تقريباً كله عن طريق الصفرا.
ind: ارتفاع الضغط; تقليل الخطورة القلبية عند المرضى ≥55 سنة مع تصلب شرايين أو سكري مع أذية أعضاء
dose: الضغط: 40 ملغ مرة يومياً (أحياناً 20 ملغ بتكفي)، لحد 80 ملغ | الوقاية القلبية: 80 ملغ مرة يومياً | القصور الكبدي الخفيف للمتوسط: أقصى 40 ملغ | القصور الكلوي: بدون تعديل (وما بينشال بالغسيل)
max: 80 ملغ يومياً
tox: هبوط ضغط، تسرّع أو بطء قلب، دوخة.
anti: لا يوجد ترياق. محلول ملحي وريدي؛ وما بينشال بالغسيل.
ade: دوخة; ألم ظهر; ارتفاع البوتاسيوم; إسهال; أعراض تنفسية علوية
sade: أذية كلوية حادة; ارتفاع بوتاسيوم شديد; وذمة وعائية (نادرة); سمية للجنين
ci: الحمل (الثلث الثاني والثالث); انسداد القنوات الصفراوية أو القصور الكبدي الشديد; مع الأليسكيرين عند مرضى السكري أو تصفية أقل من 60; عدم تحمل الفركتوز الوراثي (الأقراص المركبة فيها سوربيتول)
prec: القصور الكبدي; نقص السوائل; تضيق شريان الكلية; خطر ارتفاع البوتاسيوم
preg: ممنوع (سام للجنين)؛ بدّله قبل الحمل. مش منصوح بالرضاعة.
mon: الضغط والكرياتينين والبوتاسيوم بعد البدء أو تغيير الجرعة
ix: الديجوكسين: بيرتفع مستواه (راقب); المدرات الحافظة للبوتاسيوم ومكملات البوتاسيوم: ارتفاع البوتاسيوم; مضادات الالتهاب: بيقل مفعوله وأذية كلوية; الليثيوم: سمية; مثبطات ACE والأليسكيرين: حصر مزدوج لنظام الرينين
pearl: عمر نصف التلميسارتان (24 ساعة) بيغطي ارتفاع الضغط الصباحي حتى لو المريض أخّر الجرعة.

@ramipril
frm: كبسولات أو أقراص 1.25، 2.5، 5، 10 ملغ؛ مع هيدروكلوروثيازايد أو أملوديبين (Tritace، Triatec)
moa: مثبط ACE (دواء أولي بيتحول بالكبد لراميبريلات)، فبيقل الأنجيوتنسين II والألدوستيرون وبيزيد البراديكينين؛ بيرتبط بـ ACE بالأنسجة، ومثبت إنه بيقلل الأحداث القلبية (دراسة HOPE).
ind: ارتفاع الضغط; الوقاية القلبية عند عاليي الخطورة; فشل القلب بعد الجلطة القلبية; فشل القلب; اعتلال الكلية السكري وغير السكري
dose: الضغط: 2.5 ملغ مرة يومياً، تزيد كل 2–4 أسابيع لأقصى 10 ملغ | الوقاية القلبية: 2.5 ملغ مرة يومياً أسبوع، و5 ملغ 3 أسابيع، بعدين 10 ملغ | بعد الجلطة مع فشل قلب: 2.5 ملغ مرتين يومياً (بعد 48 ساعة من الجلطة)، والهدف 5 ملغ مرتين يومياً | فشل القلب: 1.25 ملغ مرة يومياً وتزيد ببطء لـ 10 ملغ يومياً | الكلى: تصفية 30–60 أقصى 5 ملغ؛ أقل من 30 ابدأ 1.25 ملغ وأقصى 5 ملغ
max: 10 ملغ يومياً
tox: هبوط ضغط، بطء قلب، فشل كلوي، اضطراب أملاح.
anti: لا يوجد ترياق. محلول ملحي وريدي؛ والراميبريلات بالكاد بينشال بالغسيل.
ade: سعال ناشف; دوخة; صداع; ارتفاع البوتاسيوم; تعب
sade: وذمة وعائية; أذية كلوية حادة; ارتفاع بوتاسيوم شديد; نقص العدلات (نادر); سمية للجنين
ci: تاريخ وذمة وعائية; مع الساكوبيتريل/فالسارتان (فاصل 36 ساعة); الحمل; مع الأليسكيرين عند مرضى السكري أو تصفية أقل من 60; تضيق شرايين الكلى بالجهتين; المرضى غير المستقرين دورانياً
prec: نقص السوائل أو جرعات مدرات عالية: هبوط ضغط مع أول جرعة; القصور الكلوي; خطر ارتفاع البوتاسيوم; تضيق الصمام الأبهري; قواعد أيام المرض
preg: ممنوع (سام للجنين)؛ بدّله قبل الحمل. الإنالابريل أو الكابتوبريل أفضل بالرضاعة.
mon: الضغط والكرياتينين والبوتاسيوم بالبداية وبعد 1–2 أسبوع من البدء أو تغيير الجرعة
ix: مكملات البوتاسيوم والسبيرونولاكتون والأميلورايد والتريميثوبريم: ارتفاع البوتاسيوم; مضادات الالتهاب: بيقل مفعوله وأذية كلوية; الليثيوم: سمية; الساكوبيتريل/فالسارتان والأليسكيرين: تركيبات ممنوعة; الغليبتينات ومثبطات mTOR: وذمة وعائية
pearl: كبسولات الراميبريل بتنفتح وبتنخلط مع مي أو عصير تفاح للمرضى اللي ما بيقدروا يبلعوها.

@piroxicam
frm: كبسولات 10، 20 ملغ؛ أقراص قابلة للتذويب 20 ملغ؛ تحاميل 20 ملغ؛ جل 0.5%؛ قطرة عيون 0.1% (Feldene، Brexin، Piroftal)
moa: مضاد التهاب غير ستيرويدي غير انتقائي (أوكسيكام) بيثبط COX-1 وCOX-2؛ عمر نصفه طويل كثير (~50 ساعة)، فالثبات بياخذ 7–12 يوم.
ind: تخفيف أعراض الفصال العظمي والروماتويد والتهاب الفقار المقسّط (لما مضادات الالتهاب الثانية ما بتناسب); ألم عضلي هيكلي موضعي (جل); التهاب العين بعد العمليات (قطرة)
dose: فموي أو شرجي: 20 ملغ مرة يومياً (بعض المرضى 10 ملغ)؛ مش خط أول، وراجع بعد 14 يوم | كبار السن: 10 ملغ مرة يومياً أو تجنّبه | الجل: 3–4 مرات يومياً على مكان الألم | قطرة العيون: نقطة 3–4 مرات يومياً | ينوخذ مع الأكل؛ ومع مثبط مضخة بروتون إذا في خطر على المعدة
max: 20 ملغ يومياً
tox: غثيان، ألم بأعلى البطن، نعاس؛ ونزيف هضمي وفشل كلوي وتشنجات بالجرعات الكبيرة؛ وعمر النصف الطويل بيطوّل السمية.
anti: لا يوجد ترياق. علاج داعم؛ والفحم الفعال المتكرر ممكن يسرّع الطرح.
ade: عسر هضم وألم بأعلى البطن; غثيان; وذمة; دوخة; طفح
sade: تقرح ونزيف هضمي (خطر أعلى من معظم مضادات الالتهاب); تفاعلات جلدية خطيرة (SJS/TEN، الطفح الدوائي الثابت); أحداث تخثرية قلبية وعائية; أذية كلوية حادة; حساسية للشمس
ci: تاريخ قرحة أو نزيف أو انثقاب هضمي; تفاعل جلدي خطير سابق لأي دواء; فشل القلب الشديد; القصور الكبدي أو الكلوي الشديد; الثلث الأخير من الحمل; ربو بتحرّضه مضادات الالتهاب; مع مضادات الالتهاب الثانية أو مضادات التخثر
prec: كبار السن: تجنّبه إذا ممكن; استعمله بس لما مضادات الالتهاب الثانية تفشل، ومع حماية للمعدة; أمراض القلب وارتفاع الضغط; القصور الكلوي والجفاف
preg: تجنّبه، خصوصاً من الأسبوع 20 وبالثلث الأخير. مستواه بالحليب قليل، والإيبوبروفين أفضل بالرضاعة.
mon: أعراض المعدة، والضغط، ووظائف الكلى، والتفاعلات الجلدية
ix: الوارفارين ومضادات التخثر الحديثة ومضادات الصفائح: نزيف; SSRI والكورتيزون: نزيف هضمي; مثبطات ACE وحاصرات ARB والمدرات: بيقل مفعولهم وأذية كلوية; الليثيوم والميثوتريكسات: بيرتفع مستواهم; مضادات الالتهاب الثانية: ممنوع
pearl: الجهات الأوروبية حصرت البيروكسيكام الفموي كخط ثاني بسبب النزيف الهضمي والتفاعلات الجلدية؛ الجل والقطرة ما فيهم هالخطر.

@lornoxicam
frm: أقراص 4، 8 ملغ؛ سريع الإطلاق 8 ملغ؛ حقن 8 ملغ فيال (Xefo)
moa: مضاد التهاب غير ستيرويدي غير انتقائي (أوكسيكام) بيثبط COX-1 وCOX-2 بشكل متوازن؛ وعكس باقي الأوكسيكامات عمر نصفه قصير (3–5 ساعات)، فبيناسب الألم الحاد.
ind: الألم الحاد الخفيف للمتوسط (بعد العمليات، الأسنان، العضلات والعظام); الفصال العظمي والتهاب المفاصل الروماتويدي; ألم أسفل الظهر الحاد
dose: الألم الحاد (فموي): 8–16 ملغ يومياً على 2–3 جرعات (باليوم الأول لحد 24 ملغ) | الفصال والروماتويد: 12 ملغ يومياً على 2–3 جرعات، أقصى 16 ملغ | الحقن (وريدي/عضلي): 8 ملغ، وممكن 8 ملغ كمان؛ أقصى 24 ملغ باليوم الأول، بعدين 8 ملغ مرتين يومياً | كبار السن فوق 65 أو القصور الكلوي الخفيف للمتوسط: أقصى 12 ملغ يومياً
max: 16 ملغ يومياً (24 ملغ باليوم الأول للألم الحاد)
tox: غثيان، استفراغ، ألم بأعلى البطن؛ ونزيف هضمي وفشل كلوي وتشنجات بالجرعات الكبيرة.
anti: لا يوجد ترياق. علاج داعم؛ وفحم فعال؛ والكوليسترامين ممكن يساعد.
ade: عسر هضم وألم بطن; غثيان; دوخة; صداع; إسهال
sade: تقرح ونزيف هضمي; أحداث تخثرية قلبية وعائية; أذية كلوية حادة; تفاعلات جلدية شديدة (نادرة); نقص الصفائح (نادر)
ci: قرحة أو نزيف هضمي نشط، أو متكرر بالتاريخ; فشل القلب الشديد; القصور الكبدي الشديد; كرياتينين فوق 700 ميكرومول/لتر أو قصور كلوي شديد; الثلث الأخير من الحمل; ربو بتحرّضه مضادات الالتهاب; اضطرابات النزيف
prec: كبار السن; أمراض القلب وارتفاع الضغط; القصور الكلوي والجفاف; مع مضادات التخثر والكورتيزون والـ SSRI; حماية المعدة للمرضى عاليي الخطورة
preg: تجنّبه، خصوصاً من الأسبوع 20 وبالثلث الأخير. تجنّبه بالرضاعة (ما في بيانات).
mon: أعراض المعدة، ووظائف الكلى، والضغط مع الاستعمال الأطول
ix: الوارفارين ومضادات التخثر الحديثة: نزيف; السيميتيدين: بيرتفع مستواه; مثبطات ACE وحاصرات ARB والمدرات: بيقل مفعولهم وأذية كلوية; الليثيوم والميثوتريكسات: بيرتفع مستواهم; SSRI والكورتيزون: نزيف هضمي
pearl: اللورنوكسيكام هو الأوكسيكام قصير المفعول؛ مفيد للألم الحاد لما عمر نصف البيروكسيكام (50 ساعة) بيكون عيب.
"""
