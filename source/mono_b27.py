# Batch 27 – cardiovascular, apixaban, meloxicam, alendronate, PDE5 inhibitors, hydroxychloroquine, isotretinoin, urology
EN = r"""
@simvastatin
frm: Tablets 10, 20, 40, 80 mg; with ezetimibe 10/20, 10/40 mg (Zocor, Inegy)
moa: HMG-CoA reductase inhibitor (lipophilic prodrug, CYP3A4 substrate) → lower hepatic cholesterol synthesis and more LDL receptors; LDL-C falls by 30–40% at 20–40 mg; short half-life, so best taken in the evening.
ind: Primary hypercholesterolaemia and mixed dyslipidaemia; Prevention of cardiovascular events; Familial hypercholesterolaemia (children ≥10 years)
dose: Usual: 20–40 mg once daily in the evening | High risk: 40 mg once daily | Children 10–17 years (FH): 10 mg, up to 40 mg | With amlodipine, diltiazem, ranolazine: max 20 mg | With verapamil, amiodarone, dronedarone: max 10 mg (or avoid) | 80 mg only for patients already on it for >12 months without myopathy
max: 40 mg/day for new patients (80 mg only in long-term users without muscle problems)
tox: No specific overdose syndrome; supportive care.
anti: No antidote. Supportive care.
ade: Myalgia; Headache; Constipation and abdominal pain; Nausea; Raised liver enzymes
sade: Myopathy and rhabdomyolysis (dose- and interaction-related); Hepatitis (rare); New-onset diabetes (small increase); Immune-mediated necrotising myopathy (rare)
ci: Active liver disease; Pregnancy and breastfeeding; Strong CYP3A4 inhibitors (itraconazole, ketoconazole, clarithromycin, HIV protease inhibitors); Gemfibrozil, ciclosporin, danazol
prec: Grapefruit juice (large amounts); Hypothyroidism; Renal impairment (start 5 mg if severe); Alcohol excess; Age over 65; Report unexplained muscle pain
preg: Contraindicated in pregnancy. Avoid in breastfeeding.
mon: Lipids at 4–12 weeks then yearly; ALT at baseline; CK if muscle symptoms
ix: Clarithromycin, itraconazole, ketoconazole, ritonavir — contraindicated (rhabdomyolysis); Gemfibrozil, ciclosporin — contraindicated; Amlodipine, diltiazem, ranolazine — max 20 mg; Verapamil, amiodarone — max 10 mg; Warfarin — slight INR rise; Grapefruit juice — raised levels
pearl: Simvastatin is the statin with the most CYP3A4 traps — check for clarithromycin, azoles and amiodarone before every refill.

@lisinopril
frm: Tablets 2.5, 5, 10, 20 mg; with hydrochlorothiazide 10/12.5, 20/12.5 mg (Zestril, Prinivil)
moa: ACE inhibitor (active drug, not a prodrug; renally excreted unchanged) → less angiotensin II and aldosterone, more bradykinin → vasodilation, reduced preload and afterload, renal protection in proteinuria.
ind: Hypertension; Heart failure; Acute myocardial infarction (within 24 hours, haemodynamically stable); Diabetic nephropathy
dose: Hypertension: 10 mg once daily (2.5–5 mg with diuretics or renal impairment), usual 20–40 mg | Heart failure: 2.5–5 mg once daily, titrate to 20–35 mg | After MI: 5 mg within 24 h, 5 mg after 24 h, 10 mg after 48 h, then 10 mg daily | Children ≥6 years: 0.07 mg/kg once daily (max 5 mg to start) | Renal: CrCl 10–30 → start 2.5–5 mg; <10 or dialysis → 2.5 mg
max: 80 mg/day (40 mg/day usual)
tox: Hypotension, bradycardia, electrolyte disturbance, renal failure.
anti: No antidote. IV saline; haemodialysis removes lisinopril.
ade: Dry cough; Dizziness; Hyperkalaemia; Headache; Raised creatinine
sade: Angioedema (higher risk in Black patients and with sacubitril or gliptins); Acute kidney injury; Severe hyperkalaemia; Neutropenia (rare); Fetal toxicity
ci: History of angioedema; With sacubitril/valsartan (36-hour gap); Pregnancy; With aliskiren in diabetes or renal impairment; Bilateral renal artery stenosis (relative)
prec: Volume depletion — start low; Renal impairment; Hyperkalaemia risk; Aortic stenosis; Sick-day rules — pause during vomiting or diarrhoea
preg: Contraindicated (2nd and 3rd trimester fetotoxicity); switch before conception. Prefer enalapril or captopril in breastfeeding.
mon: Blood pressure, creatinine and potassium at baseline and 1–2 weeks after starting or each dose change
ix: Potassium supplements, spironolactone, amiloride, trimethoprim — hyperkalaemia; NSAIDs — reduced effect and AKI; Lithium — toxicity; Sacubitril/valsartan, aliskiren — contraindicated combinations; Gliptins, mTOR inhibitors — angioedema
pearl: The ACE-inhibitor cough is dry and can start months later — switching to an ARB fixes it.

@perindopril
frm: Tablets: perindopril arginine 2.5, 5, 10 mg (or erbumine 2, 4, 8 mg); with indapamide or amlodipine (Coversyl, Coveram)
moa: ACE inhibitor prodrug converted in the liver to perindoprilat → less angiotensin II and aldosterone, more bradykinin; long duration allows once-daily dosing.
ind: Hypertension; Stable coronary artery disease (reduces cardiovascular events); Heart failure; Stroke prevention (with indapamide)
dose: Hypertension (arginine): 5 mg once daily in the morning, up to 10 mg | Stable CAD: 5 mg for 2 weeks, then 10 mg | Heart failure: 2.5 mg once daily, up to 5 mg | Elderly: start 2.5 mg | Renal: CrCl 30–60 → 2.5 mg daily; 15–30 → 2.5 mg every other day | Erbumine equivalent: 4 mg erbumine ≈ 5 mg arginine
max: 10 mg/day (arginine) or 8 mg/day (erbumine)
tox: Hypotension, bradycardia, renal failure, electrolyte disturbance.
anti: No antidote. IV saline; dialysable.
ade: Dry cough; Dizziness; Headache; Hyperkalaemia; Fatigue
sade: Angioedema; Acute kidney injury; Severe hyperkalaemia; Fetal toxicity
ci: History of angioedema; With sacubitril/valsartan; Pregnancy; With aliskiren in diabetes or renal impairment
prec: Volume depletion; Renal impairment; Hyperkalaemia risk; Aortic stenosis; Sick-day rules
preg: Contraindicated; switch before conception. Limited breastfeeding data — enalapril preferred.
mon: Blood pressure, creatinine and potassium at baseline and after dose changes
ix: Potassium supplements, spironolactone, amiloride — hyperkalaemia; NSAIDs — reduced effect and AKI; Lithium — toxicity; Sacubitril/valsartan, aliskiren — contraindicated; Gold injections — nitritoid reactions
pearl: Check the salt on the box — 4 mg erbumine and 5 mg arginine are the same dose, not a dose change.

@apixaban
frm: Tablets 2.5 mg, 5 mg (Eliquis)
moa: Direct, reversible factor Xa inhibitor → less thrombin generation; works within 3–4 hours, half-life about 12 hours; ~27% renal clearance; CYP3A4 and P-gp substrate.
ind: Stroke prevention in non-valvular atrial fibrillation; Treatment of DVT and pulmonary embolism; Prevention of recurrent DVT/PE; DVT prophylaxis after hip or knee replacement
dose: AF: 5 mg twice daily; 2.5 mg twice daily if ≥2 of: age ≥80, weight ≤60 kg, creatinine ≥133 µmol/L (1.5 mg/dL) | DVT/PE treatment: 10 mg twice daily for 7 days, then 5 mg twice daily | After 6 months: 2.5 mg twice daily for long-term prevention | Hip/knee replacement: 2.5 mg twice daily (35 days hip, 10–14 days knee) | CrCl 15–29: use with caution (AF: 2.5 mg twice daily); <15: not recommended
max: 20 mg/day (first week of DVT/PE treatment)
tox: Bleeding.
anti: Andexanet alfa; if unavailable, prothrombin complex concentrate (4-factor PCC); activated charcoal if within a few hours.
ade: Bleeding (bruising, nosebleeds, gum bleeding); Anaemia; Nausea; Rash
sade: Major bleeding (GI, intracranial); Spinal/epidural haematoma with neuraxial anaesthesia; Thrombosis after early discontinuation
ci: Active significant bleeding; Mechanical heart valves; Severe hepatic impairment with coagulopathy; With other anticoagulants (except when switching)
prec: Renal impairment; Low weight and elderly (check dose criteria); Antiphospholipid syndrome (triple positive — avoid); Surgery — stop 24–48 h before (longer if high bleeding risk); Missed dose — take as soon as remembered the same day
preg: Avoid in pregnancy (LMWH preferred). Avoid in breastfeeding.
mon: Renal function and Hb at least yearly (more often if CrCl <60 or elderly); signs of bleeding; adherence
ix: Other anticoagulants, antiplatelets, NSAIDs, SSRIs — bleeding; Strong CYP3A4 and P-gp inhibitors (ketoconazole, itraconazole, ritonavir) — avoid; Rifampicin, carbamazepine, phenytoin, St John's wort — reduced effect (avoid)
pearl: Apixaban's dose-reduction rule needs two of three criteria (age ≥80, weight ≤60 kg, creatinine ≥1.5 mg/dL) — under-dosing is a common error.

@meloxicam
frm: Tablets 7.5, 15 mg; injection 15 mg/1.5 mL; suppositories (Mobic)
moa: NSAID (oxicam) with preferential COX-2 inhibition at low doses → less GI toxicity than non-selective NSAIDs at 7.5 mg; long half-life (~20 hours) allows once-daily dosing.
ind: Osteoarthritis; Rheumatoid arthritis; Ankylosing spondylitis; Juvenile idiopathic arthritis (≥2 years, US)
dose: Osteoarthritis: 7.5 mg once daily, up to 15 mg | Rheumatoid arthritis / ankylosing spondylitis: 15 mg once daily (7.5 mg in the elderly or high GI risk) | Juvenile arthritis: 0.125 mg/kg once daily, max 7.5 mg | Haemodialysis: max 7.5 mg | Take with food
max: 15 mg/day
tox: Nausea, epigastric pain, drowsiness; GI bleeding, renal failure, hypertension, seizures with large overdoses.
anti: No antidote. Supportive care; cholestyramine speeds elimination.
ade: Dyspepsia; Abdominal pain; Diarrhoea; Oedema; Dizziness
sade: GI ulceration and bleeding; Cardiovascular thrombotic events; Acute kidney injury; Hypertension and heart failure worsening; SJS/TEN and DRESS
ci: Active peptic ulcer or GI bleeding; Severe heart failure; Severe hepatic or renal impairment (non-dialysis); Third trimester of pregnancy; After CABG; NSAID-induced asthma or urticaria
prec: Elderly; Cardiovascular disease; Renal impairment and dehydration; With anticoagulants, steroids, SSRIs; Gastroprotection in high-risk patients
preg: Avoid, especially from 20 weeks and in the third trimester. Little data in breastfeeding — ibuprofen preferred.
mon: Blood pressure, renal function, Hb, GI symptoms in long-term use
ix: Warfarin, DOACs — bleeding; ACE inhibitors, ARBs, diuretics — reduced effect and AKI; Lithium, methotrexate — raised levels; SSRIs, corticosteroids — GI bleeding; Low-dose aspirin — more GI bleeding
pearl: Meloxicam's COX-2 preference fades at 15 mg — the stomach advantage is mainly at 7.5 mg.

@alendronate
frm: Tablets 10 mg (daily), 70 mg (weekly); with colecalciferol 70 mg/2800 or 5600 IU (Fosamax, Fosavance)
moa: Nitrogen-containing bisphosphonate: binds bone hydroxyapatite and inhibits farnesyl pyrophosphate synthase in osteoclasts → less bone resorption, higher bone density, fewer fractures.
ind: Postmenopausal osteoporosis (treatment and prevention); Osteoporosis in men; Glucocorticoid-induced osteoporosis; Paget's disease of bone
dose: Osteoporosis: 70 mg once weekly (or 10 mg daily) | Glucocorticoid-induced: 5–10 mg daily (or 70 mg weekly) | Paget's disease: 40 mg daily for 6 months | How to take: on waking, with a full glass of plain water, at least 30 minutes before food, drink or other medicines, stay upright for 30 minutes | Review need after 5 years (drug holiday if low risk)
max: 70 mg/week (40 mg/day for Paget's)
tox: Hypocalcaemia, upper GI irritation, oesophageal ulceration.
anti: No antidote. Give milk or antacids to bind the drug; do not induce vomiting; keep upright.
ade: Dyspepsia and heartburn; Abdominal pain; Musculoskeletal pain; Constipation or diarrhoea; Headache
sade: Oesophagitis and oesophageal ulcers; Osteonecrosis of the jaw; Atypical femoral fractures (long-term); Hypocalcaemia; Severe bone, joint or muscle pain; Ocular inflammation (uveitis, scleritis)
ci: Oesophageal abnormalities (stricture, achalasia); Inability to stand or sit upright for 30 minutes; Hypocalcaemia; CrCl <35 mL/min
prec: Correct calcium and vitamin D first; Dental check before starting (invasive dental work, poor oral hygiene); Upper GI disease; Thigh or groin pain — investigate for atypical fracture
preg: Avoid in pregnancy and breastfeeding (stays in bone for years; stop before planned pregnancy).
mon: Calcium and vitamin D, renal function, bone density every 2–3 years, dental health
ix: Calcium, iron, antacids, magnesium, food, coffee, juice — reduced absorption (wait 30 minutes); NSAIDs — more GI irritation; Aminoglycosides, IV loop diuretics — hypocalcaemia
pearl: Alendronate taken with tea or with breakfast barely works — plain water, empty stomach, upright for 30 minutes.

@sildenafil
frm: Tablets 25, 50, 100 mg (erectile dysfunction); 20 mg tablets and injection (pulmonary arterial hypertension); orodispersible films (Viagra, Revatio)
moa: Selective phosphodiesterase-5 inhibitor → more cGMP in penile corpus cavernosum and pulmonary vascular smooth muscle → vasodilation (needs sexual stimulation for erection); CYP3A4 substrate.
ind: Erectile dysfunction; Pulmonary arterial hypertension (adults and children)
dose: Erectile dysfunction: 50 mg about 1 hour before sexual activity (25–100 mg), once daily at most | Over 65, hepatic impairment, CrCl <30 or with CYP3A4 inhibitors: start 25 mg | PAH (adults): 20 mg three times daily | PAH children 1–17 years: ≤20 kg 10 mg three times daily; >20 kg 20 mg three times daily
max: 100 mg/day for erectile dysfunction; 80 mg three times daily for PAH (specialist)
tox: Headache, flushing, hypotension, visual disturbance, priapism.
anti: No antidote. Supportive care; not dialysable.
ade: Headache; Flushing; Dyspepsia; Nasal congestion; Blue-tinged or blurred vision; Dizziness
sade: Severe hypotension with nitrates; Priapism (>4 hours — emergency); Sudden vision loss (NAION); Sudden hearing loss; Myocardial infarction in high-risk patients
ci: Nitrates or nitric-oxide donors (including amyl nitrite "poppers"); Riociguat; Recent stroke or MI, severe hypotension, unstable angina (where sexual activity is inadvisable); Hereditary retinal disorders (retinitis pigmentosa); Previous NAION
prec: Cardiovascular disease — assess fitness for sexual activity; Alpha-blockers — start low and separate dosing; Anatomical penile deformity or conditions predisposing to priapism (sickle cell, myeloma, leukaemia); Bleeding disorders or active ulcer
preg: Not indicated for women for ED; for PAH in pregnancy, specialist use only. Low milk levels.
mon: Blood pressure; for PAH: exercise capacity and symptoms
ix: Nitrates (isosorbide, glyceryl trinitrate) — contraindicated, severe hypotension; Riociguat — contraindicated; Alpha-blockers (doxazosin, tamsulosin) — postural hypotension; Ritonavir, ketoconazole, clarithromycin — much higher levels (max 25 mg/48 h with ritonavir); Grapefruit juice — raised levels
pearl: Always ask about nitrate use (including "as-needed" GTN spray) before dispensing sildenafil — the combination can be fatal.

@tadalafil
frm: Tablets 2.5, 5, 10, 20 mg; 20 mg for pulmonary hypertension (Cialis, Adcirca)
moa: Long-acting selective PDE5 inhibitor (half-life ~17.5 hours, effect up to 36 hours) → cGMP-mediated smooth-muscle relaxation in the penis, prostate/bladder neck and pulmonary vessels.
ind: Erectile dysfunction; Lower urinary tract symptoms of benign prostatic hyperplasia; Pulmonary arterial hypertension
dose: ED on demand: 10 mg at least 30 minutes before sexual activity (5–20 mg), not more than once daily | ED daily: 2.5–5 mg once daily | BPH (with or without ED): 5 mg once daily | PAH: 40 mg once daily | CrCl 30–50: on-demand max 10 mg/48 h; CrCl <30: max 5 mg (on demand), daily dosing not recommended
max: 20 mg/day for ED; 40 mg/day for PAH
tox: Headache, back pain, hypotension, priapism.
anti: No antidote. Supportive care.
ade: Headache; Back pain and myalgia; Dyspepsia; Flushing; Nasal congestion
sade: Severe hypotension with nitrates; Priapism; Sudden vision loss (NAION); Sudden hearing loss
ci: Nitrates within 48 hours; Riociguat; Recent MI or stroke, unstable angina, severe hypotension; Previous NAION
prec: Cardiovascular disease; Alpha-blockers (not recommended with tadalafil for BPH); Renal and hepatic impairment; Conditions predisposing to priapism
preg: Not indicated for ED in women; PAH in pregnancy — specialist only.
mon: Blood pressure; urinary symptoms (BPH)
ix: Nitrates — contraindicated (wait 48 hours after tadalafil); Riociguat — contraindicated; Alpha-blockers — hypotension; Ritonavir, ketoconazole, itraconazole — raised levels (max 10 mg/72 h on demand); Rifampicin — reduced effect
pearl: Tadalafil lasts up to 36 hours — a patient with chest pain who took it in the last 48 hours must not be given nitrates.

@hydroxychloroquine
frm: Tablets 200 mg (Plaquenil)
moa: Antimalarial and immunomodulator: accumulates in lysosomes, raises their pH and dampens antigen presentation and Toll-like receptor signalling; very long half-life (~40 days).
ind: Rheumatoid arthritis (often in combination); Systemic and discoid lupus erythematosus; Sjögren's syndrome and other connective-tissue disease (off-label); Malaria prophylaxis and treatment (chloroquine-sensitive areas)
dose: Rheumatoid arthritis / lupus: 200–400 mg daily, not exceeding 5 mg/kg/day of actual body weight | Malaria prophylaxis: 400 mg once weekly, starting 2 weeks before travel and continuing 4 weeks after | Malaria treatment: 800 mg, then 400 mg at 6, 24 and 48 hours | Take with food or milk | Renal impairment: reduce dose
max: 400 mg/day for rheumatology (≤5 mg/kg/day)
tox: Rapid and dangerous in overdose: QRS and QT prolongation, arrhythmias, hypokalaemia, seizures, cardiovascular collapse within hours.
anti: No specific antidote. Early high-dose diazepam, adrenaline, potassium correction, mechanical ventilation (specialist protocol).
ade: Nausea and abdominal discomfort; Diarrhoea; Headache; Skin rash and pigmentation; Dizziness
sade: Retinopathy (dose- and duration-related, irreversible); QT prolongation and cardiomyopathy; Hypoglycaemia; Severe skin reactions (SJS/TEN, DRESS, AGEP); Neuropsychiatric effects; Haemolysis in G6PD deficiency
ci: Pre-existing maculopathy; Hypersensitivity to 4-aminoquinolines; Children's accidental ingestion risk — keep out of reach (tiny overdoses can be fatal)
prec: Eye examination at baseline, then yearly after 5 years (earlier if high risk); QT-prolonging drugs and cardiac disease; Diabetes (hypoglycaemia); G6PD deficiency; Psoriasis (may worsen); Renal and hepatic impairment
preg: Generally continued in lupus during pregnancy (benefit outweighs risk). Compatible with breastfeeding.
mon: Eye screening (OCT, visual fields); ECG if cardiac risk; blood glucose in diabetics; CBC and LFTs periodically
ix: Other QT-prolonging drugs (azithromycin, antipsychotics) — torsades; Insulin, sulfonylureas — hypoglycaemia; Antacids — reduced absorption (separate by 4 hours); Digoxin — raised levels; Ciclosporin — raised levels
pearl: The retinal toxicity depends on dose per kg — keep below 5 mg/kg/day of real body weight and make sure the yearly eye check happens.

@isotretinoin
frm: Capsules 10, 20, 40 mg (Roaccutane, Claravis); topical gel 0.05% (with erythromycin: Isotrexin)
moa: Oral retinoid (13-cis-retinoic acid): shrinks sebaceous glands and reduces sebum by up to 90%, normalises follicular keratinisation, and reduces Cutibacterium acnes and inflammation.
ind: Severe nodular or cystic acne; Acne resistant to adequate antibiotic and topical therapy; Acne with scarring or severe psychological distress
dose: 0.5 mg/kg/day in 1–2 doses with food, increase to 1 mg/kg/day if tolerated | Course: continue until cumulative dose of 120–150 mg/kg (usually 16–24 weeks) | Low-dose regimens: 0.25–0.4 mg/kg/day for better tolerance | Severe renal impairment: start 10 mg/day
max: 1 mg/kg/day (occasionally 2 mg/kg/day in very severe disease)
tox: Headache, vomiting, dryness of skin and lips, abdominal pain; teratogenic even in a single dose.
anti: No antidote. Supportive care; pregnancy test if the patient is a woman.
ade: Dry lips (cheilitis) and dry skin; Dry eyes and nose, nosebleeds; Muscle and joint pain; Raised triglycerides and liver enzymes; Photosensitivity; Initial acne flare
sade: Severe birth defects (absolutely teratogenic); Depression, mood changes and suicidal thoughts; Benign intracranial hypertension (headache, vision changes); Pancreatitis with very high triglycerides; Inflammatory bowel disease (association); Night-vision loss
ci: Pregnancy and breastfeeding; Women of childbearing potential not on effective contraception (pregnancy prevention programme); With tetracyclines (intracranial hypertension); Hypervitaminosis A; Hepatic impairment; Severe hyperlipidaemia
prec: Two effective contraceptive methods from 1 month before to 1 month after treatment, with monthly pregnancy tests; Mental-health history — monitor mood; No blood donation during and 1 month after; Avoid waxing, laser and dermabrasion for 6 months; Contact lenses (dry eyes)
preg: Contraindicated — very high risk of severe malformations. Contraindicated in breastfeeding.
mon: Pregnancy test before, monthly and 1 month after; fasting lipids and LFTs at baseline and after 1 month; mood at every visit
ix: Tetracyclines (doxycycline, minocycline) — intracranial hypertension (contraindicated); Vitamin A supplements — toxicity; Progestogen-only "mini-pill" — not reliable contraception alone; St John's wort — contraceptive failure; Alcohol — raised triglycerides
pearl: In Jordan as elsewhere, isotretinoin for a woman means a negative pregnancy test every month — no test, no refill.

@finasteride
frm: Tablets 5 mg (Proscar, BPH); 1 mg (Propecia, hair loss)
moa: Selective type-II 5α-reductase inhibitor → less conversion of testosterone to dihydrotestosterone (DHT falls ~70%) → prostate shrinks by ~20–30% over 6–12 months; reduces DHT-driven hair-follicle miniaturisation.
ind: Benign prostatic hyperplasia with enlarged prostate (alone or with an alpha-blocker); Male-pattern hair loss (1 mg)
dose: BPH: 5 mg once daily (benefit after 3–6 months; continue long term) | Male-pattern baldness: 1 mg once daily (effect after 3–6 months; lost within a year of stopping) | No adjustment in renal impairment or the elderly
max: 5 mg/day
tox: Well tolerated in overdose.
anti: No antidote. Supportive care.
ade: Reduced libido; Erectile dysfunction; Reduced ejaculate volume; Breast tenderness or enlargement; Rash
sade: Depression and suicidal thoughts (reported); Persistent sexual dysfunction after stopping (reported); Male breast cancer (rare reports); Possible increase in high-grade prostate cancer detection
ci: Women and children; Pregnancy (women should not handle crushed or broken tablets)
prec: PSA falls by ~50% — double the measured PSA when screening; Exclude prostate cancer before treatment; Hepatic impairment; Obstructive uropathy needs urological assessment
preg: Contraindicated — can feminise a male fetus; pregnant women must not handle broken tablets (semen exposure is not considered a risk).
mon: Symptoms (IPSS), PSA (interpreted as ×2), mood and sexual function
ix: No clinically significant interactions
pearl: On finasteride, a PSA result should be doubled before comparing with normal ranges — otherwise prostate cancer can be missed.

@solifenacin
frm: Tablets 5 mg, 10 mg; with tamsulosin 6/0.4 mg (Vesicare, Vesomni)
moa: Competitive muscarinic antagonist, relatively selective for M3 receptors in the bladder detrusor → less involuntary contraction, more bladder capacity; long half-life (45–68 hours), CYP3A4 substrate.
ind: Overactive bladder with urgency, frequency or urge incontinence; Neurogenic detrusor overactivity in children ≥2 years (suspension, some countries)
dose: Adults: 5 mg once daily, increase to 10 mg if needed | CrCl <30 or moderate hepatic impairment: max 5 mg | With strong CYP3A4 inhibitors (ketoconazole): max 5 mg | Swallow whole, with or without food
max: 10 mg/day
tox: Severe anticholinergic effects: agitation, hallucinations, tachycardia, urinary retention, mydriasis; QT prolongation.
anti: No specific antidote. Activated charcoal; supportive care; physostigmine for severe anticholinergic delirium (specialist).
ade: Dry mouth; Constipation; Blurred vision; Dyspepsia; Urinary tract infection
sade: Urinary retention; QT prolongation (high doses); Cognitive impairment in the elderly; Angioedema; Heat stroke (reduced sweating)
ci: Urinary retention; Severe GI conditions (toxic megacolon, gastric retention); Myasthenia gravis; Uncontrolled angle-closure glaucoma; Haemodialysis; Severe hepatic impairment
prec: Bladder outlet obstruction; Elderly — anticholinergic burden and cognition; Known QT prolongation; Renal and hepatic impairment; Hiatus hernia, reflux
preg: Avoid (limited data). Avoid in breastfeeding.
mon: Symptoms, post-void residual if retention risk, cognition in the elderly, bowel habit
ix: Strong CYP3A4 inhibitors (ketoconazole, itraconazole, ritonavir) — raised levels (max 5 mg); Other anticholinergics — additive effects; QT-prolonging drugs — additive risk; Acetylcholinesterase inhibitors (donepezil) — opposing effects
pearl: Anticholinergic bladder drugs and dementia medicines cancel each other out — check the elderly patient's list before adding solifenacin.
"""

AR = r"""
@simvastatin
frm: أقراص 10، 20، 40، 80 ملغ؛ مع إيزيتيمايب 10/20، 10/40 ملغ (Zocor، Inegy)
moa: مثبط لإنزيم HMG-CoA ريدكتاز (دواء أولي محب للدهون، ركيزة لـ CYP3A4)، فبيقل تصنيع الكوليسترول بالكبد وبتزيد مستقبلات LDL؛ الكوليسترول الضار بينزل 30–40% على 20–40 ملغ؛ عمر نصفه قصير، فأفضل بالمسا.
ind: ارتفاع الكوليسترول الأولي واضطراب الدهون المختلط; الوقاية من الأحداث القلبية الوعائية; فرط الكوليسترول العائلي (الأطفال ≥10 سنوات)
dose: العادي: 20–40 ملغ مرة يومياً بالمسا | الخطورة العالية: 40 ملغ مرة يومياً | الأطفال 10–17 سنة (العائلي): 10 ملغ، لحد 40 ملغ | مع الأملوديبين أو الديلتيازيم أو الرانولازين: أقصى 20 ملغ | مع الفيراباميل أو الأميودارون أو الدرونيدارون: أقصى 10 ملغ (أو تجنّبه) | 80 ملغ بس للي عليها من أكثر من 12 شهر بدون اعتلال عضلي
max: 40 ملغ يومياً للمرضى الجدد (80 ملغ بس للمستعملين القدامى بدون مشاكل عضلية)
tox: ما في متلازمة خاصة بالجرعة الزائدة؛ علاج داعم.
anti: لا يوجد ترياق. علاج داعم.
ade: آلام عضلات; صداع; إمساك وألم بطن; غثيان; ارتفاع إنزيمات الكبد
sade: اعتلال عضلي وانحلال عضلات (مرتبط بالجرعة والتداخلات); التهاب كبد (نادر); سكري جديد (زيادة بسيطة); اعتلال عضلي نخري مناعي (نادر)
ci: مرض كبد نشط; الحمل والرضاعة; مثبطات CYP3A4 القوية (إيتراكونازول، كيتوكونازول، كلاريثرومايسين، مثبطات بروتياز HIV); الجيمفيبروزيل والسيكلوسبورين والدانازول
prec: عصير الجريب فروت (كميات كبيرة); قصور الدرقية; القصور الكلوي (ابدأ 5 ملغ إذا شديد); الإفراط بالكحول; العمر فوق 65; بلّغ عن أي ألم عضلي غير مفسّر
preg: ممنوع بالحمل. تجنّبه بالرضاعة.
mon: الدهون بعد 4–12 أسبوع وبعدين سنوياً؛ والـ ALT بالبداية؛ والـ CK إذا في أعراض عضلية
ix: الكلاريثرومايسين والإيتراكونازول والكيتوكونازول والريتونافير: ممنوع (انحلال عضلات); الجيمفيبروزيل والسيكلوسبورين: ممنوع; الأملوديبين والديلتيازيم والرانولازين: أقصى 20 ملغ; الفيراباميل والأميودارون: أقصى 10 ملغ; الوارفارين: ارتفاع بسيط بالـ INR; عصير الجريب فروت: بيرتفع المستوى
pearl: السيمفاستاتين هو الستاتين اللي فيه أكثر فخاخ CYP3A4؛ افحص الكلاريثرومايسين والأزولات والأميودارون قبل كل صرف.

@lisinopril
frm: أقراص 2.5، 5، 10، 20 ملغ؛ مع هيدروكلوروثيازايد 10/12.5، 20/12.5 ملغ (Zestril، Prinivil)
moa: مثبط ACE (دواء فعال مش أولي، وبيطلع من الكلى بدون تغيير)، فبيقل الأنجيوتنسين II والألدوستيرون وبيزيد البراديكينين، فبتتوسع الأوعية وبيقل الحمل القبلي والبعدي، وبيحمي الكلى مع البروتين بالبول.
ind: ارتفاع الضغط; فشل القلب; الجلطة القلبية الحادة (خلال 24 ساعة ومستقر); اعتلال الكلية السكري
dose: الضغط: 10 ملغ مرة يومياً (2.5–5 ملغ مع المدرات أو القصور الكلوي)، والعادي 20–40 ملغ | فشل القلب: 2.5–5 ملغ مرة يومياً، ويتعدل لـ 20–35 ملغ | بعد الجلطة: 5 ملغ خلال 24 ساعة، و5 ملغ بعد 24 ساعة، و10 ملغ بعد 48 ساعة، بعدين 10 ملغ يومياً | الأطفال ≥6 سنوات: 0.07 ملغ/كغ مرة يومياً (أقصى 5 ملغ بالبداية) | الكلى: تصفية 10–30 ← ابدأ 2.5–5 ملغ؛ أقل من 10 أو غسيل ← 2.5 ملغ
max: 80 ملغ يومياً (العادي 40 ملغ يومياً)
tox: هبوط ضغط، بطء قلب، اضطراب أملاح، فشل كلوي.
anti: لا يوجد ترياق. محلول ملحي وريدي؛ والغسيل الكلوي بيشيله.
ade: سعال ناشف; دوخة; ارتفاع البوتاسيوم; صداع; ارتفاع الكرياتينين
sade: وذمة وعائية (أعلى عند ذوي البشرة السمراء ومع الساكوبيتريل أو الغليبتينات); أذية كلوية حادة; ارتفاع بوتاسيوم شديد; نقص العدلات (نادر); سمية للجنين
ci: تاريخ وذمة وعائية; مع الساكوبيتريل/فالسارتان (فاصل 36 ساعة); الحمل; مع الأليسكيرين عند مرضى السكري أو القصور الكلوي; تضيق شرايين الكلى بالجهتين (نسبي)
prec: نقص السوائل: ابدأ بجرعة قليلة; القصور الكلوي; خطر ارتفاع البوتاسيوم; تضيق الصمام الأبهري; قواعد أيام المرض: وقّفه مؤقتاً مع الاستفراغ أو الإسهال
preg: ممنوع (سمية للجنين بالثلث الثاني والثالث)؛ بدّله قبل الحمل. الإنالابريل أو الكابتوبريل أفضل بالرضاعة.
mon: الضغط والكرياتينين والبوتاسيوم بالبداية وبعد 1–2 أسبوع من البدء أو أي تغيير جرعة
ix: مكملات البوتاسيوم والسبيرونولاكتون والأميلورايد والتريميثوبريم: ارتفاع البوتاسيوم; مضادات الالتهاب: بيقل مفعوله وأذية كلوية; الليثيوم: سمية; الساكوبيتريل/فالسارتان والأليسكيرين: تركيبات ممنوعة; الغليبتينات ومثبطات mTOR: وذمة وعائية
pearl: سعال مثبطات ACE ناشف وممكن يبلّش بعد شهور؛ التحويل لحاصر ARB بيحلّه.

@perindopril
frm: أقراص: بيريندوبريل أرجينين 2.5، 5، 10 ملغ (أو إربيومين 2، 4، 8 ملغ)؛ مع إنداباميد أو أملوديبين (Coversyl، Coveram)
moa: مثبط ACE (دواء أولي بيتحول بالكبد لبيريندوبريلات)، فبيقل الأنجيوتنسين II والألدوستيرون وبيزيد البراديكينين؛ مفعوله طويل فبينوخذ مرة باليوم.
ind: ارتفاع الضغط; مرض الشرايين التاجية المستقر (بيقلل الأحداث القلبية); فشل القلب; الوقاية من الجلطة الدماغية (مع الإنداباميد)
dose: الضغط (أرجينين): 5 ملغ مرة يومياً الصبح، لحد 10 ملغ | الشرايين التاجية المستقر: 5 ملغ لمدة أسبوعين، بعدين 10 ملغ | فشل القلب: 2.5 ملغ مرة يومياً، لحد 5 ملغ | كبار السن: ابدأ 2.5 ملغ | الكلى: تصفية 30–60 ← 2.5 ملغ يومياً؛ 15–30 ← 2.5 ملغ كل يومين | المعادل: 4 ملغ إربيومين ≈ 5 ملغ أرجينين
max: 10 ملغ يومياً (أرجينين) أو 8 ملغ يومياً (إربيومين)
tox: هبوط ضغط، بطء قلب، فشل كلوي، اضطراب أملاح.
anti: لا يوجد ترياق. محلول ملحي وريدي؛ وبينشال بالغسيل.
ade: سعال ناشف; دوخة; صداع; ارتفاع البوتاسيوم; تعب
sade: وذمة وعائية; أذية كلوية حادة; ارتفاع بوتاسيوم شديد; سمية للجنين
ci: تاريخ وذمة وعائية; مع الساكوبيتريل/فالسارتان; الحمل; مع الأليسكيرين عند مرضى السكري أو القصور الكلوي
prec: نقص السوائل; القصور الكلوي; خطر ارتفاع البوتاسيوم; تضيق الصمام الأبهري; قواعد أيام المرض
preg: ممنوع؛ بدّله قبل الحمل. بيانات الرضاعة محدودة، والإنالابريل أفضل.
mon: الضغط والكرياتينين والبوتاسيوم بالبداية وبعد تغيير الجرعة
ix: مكملات البوتاسيوم والسبيرونولاكتون والأميلورايد: ارتفاع البوتاسيوم; مضادات الالتهاب: بيقل مفعوله وأذية كلوية; الليثيوم: سمية; الساكوبيتريل/فالسارتان والأليسكيرين: ممنوع; حقن الذهب: تفاعلات شبيهة بالنتريت
pearl: انتبه لنوع الملح على العلبة؛ 4 ملغ إربيومين و5 ملغ أرجينين نفس الجرعة، مش تغيير جرعة.

@apixaban
frm: أقراص 2.5 ملغ، 5 ملغ (Eliquis)
moa: مثبط مباشر وعكوس للعامل Xa، فبيقل تكوين الثرومبين؛ بيشتغل خلال 3–4 ساعات، وعمر نصفه حوالي 12 ساعة؛ حوالي 27% بيطلع من الكلى؛ ركيزة لـ CYP3A4 وP-gp.
ind: الوقاية من الجلطة الدماغية بالرجفان الأذيني غير الصمامي; علاج الجلطات الوريدية العميقة والانصمام الرئوي; الوقاية من تكرار الجلطات الوريدية; الوقاية من الجلطات بعد تبديل مفصل الورك أو الركبة
dose: الرجفان الأذيني: 5 ملغ مرتين يومياً؛ و2.5 ملغ مرتين يومياً إذا في 2 أو أكثر من: العمر ≥80، الوزن ≤60 كغ، الكرياتينين ≥133 ميكرومول/لتر (1.5 ملغ/دسل) | علاج الجلطات الوريدية: 10 ملغ مرتين يومياً لمدة 7 أيام، بعدين 5 ملغ مرتين يومياً | بعد 6 شهور: 2.5 ملغ مرتين يومياً للوقاية الطويلة | تبديل الورك/الركبة: 2.5 ملغ مرتين يومياً (35 يوم للورك، 10–14 يوم للركبة) | تصفية 15–29: بحذر (الرجفان: 2.5 ملغ مرتين يومياً)؛ أقل من 15: مش منصوح
max: 20 ملغ يومياً (أول أسبوع بعلاج الجلطات)
tox: نزيف.
anti: أنديكسانيت ألفا؛ وإذا مش متوفر، مركّز معقد البروثرومبين (4 عوامل)؛ وفحم فعال إذا خلال كم ساعة.
ade: نزيف (كدمات، رعاف، نزيف لثة); فقر دم; غثيان; طفح جلدي
sade: نزيف كبير (هضمي، دماغي); ورم دموي شوكي مع التخدير النخاعي; جلطات بعد الإيقاف المبكر
ci: نزيف نشط مهم; صمامات قلب ميكانيكية; قصور كبدي شديد مع اضطراب تخثر; مع مضادات تخثر ثانية (إلا وقت التحويل)
prec: القصور الكلوي; الوزن القليل وكبار السن (افحص معايير الجرعة); متلازمة أضداد الفوسفوليبيد (الإيجابية الثلاثية: تجنّبه); العمليات: وقّفه 24–48 ساعة قبل (أكثر إذا خطر النزيف عالي); نسيان جرعة: ياخذها أول ما يتذكر بنفس اليوم
preg: تجنّبه بالحمل (الهيبارين منخفض الوزن أفضل). تجنّبه بالرضاعة.
mon: وظائف الكلى والهيموغلوبين على الأقل سنوياً (أكثر إذا التصفية أقل من 60 أو كبار السن)؛ وعلامات النزيف؛ والالتزام
ix: مضادات التخثر والصفائح الثانية ومضادات الالتهاب والـ SSRI: نزيف; مثبطات CYP3A4 وP-gp القوية (كيتوكونازول، إيتراكونازول، ريتونافير): تجنّبهم; الريفامبيسين والكاربامازيبين والفينيتوين وعشبة سانت جون: بيقل المفعول (تجنّبهم)
pearl: قاعدة تخفيف جرعة الأبيكسابان بدها 2 من 3 معايير (العمر ≥80، الوزن ≤60 كغ، الكرياتينين ≥1.5 ملغ/دسل)؛ تقليل الجرعة بدون سبب غلط شائع.

@meloxicam
frm: أقراص 7.5، 15 ملغ؛ حقن 15 ملغ/1.5 مل؛ تحاميل (Mobic)
moa: مضاد التهاب غير ستيرويدي (أوكسيكام) بيفضّل تثبيط COX-2 بالجرعات القليلة، فسميته على المعدة أقل من غير الانتقائية على 7.5 ملغ؛ عمر نصفه طويل (~20 ساعة) فبينوخذ مرة باليوم.
ind: الفصال العظمي; التهاب المفاصل الروماتويدي; التهاب الفقار المقسّط; التهاب المفاصل اليفعي (≥سنتين، أمريكا)
dose: الفصال العظمي: 7.5 ملغ مرة يومياً، لحد 15 ملغ | الروماتويد والفقار المقسّط: 15 ملغ مرة يومياً (7.5 ملغ لكبار السن أو خطر المعدة العالي) | التهاب المفاصل اليفعي: 0.125 ملغ/كغ مرة يومياً، أقصى 7.5 ملغ | الغسيل الكلوي: أقصى 7.5 ملغ | ينوخذ مع الأكل
max: 15 ملغ يومياً
tox: غثيان، ألم بأعلى البطن، نعاس؛ ومع الجرعات الكبيرة: نزيف هضمي، فشل كلوي، ارتفاع ضغط، تشنجات.
anti: لا يوجد ترياق. علاج داعم؛ والكوليسترامين بيسرّع طرحه.
ade: عسر هضم; ألم بطن; إسهال; وذمة; دوخة
sade: تقرح ونزيف هضمي; أحداث تخثرية قلبية وعائية; أذية كلوية حادة; ارتفاع ضغط وتفاقم فشل القلب; SJS/TEN وDRESS
ci: قرحة نشطة أو نزيف هضمي; فشل القلب الشديد; القصور الكبدي أو الكلوي الشديد (بدون غسيل); الثلث الأخير من الحمل; بعد عملية القلب المفتوح; ربو أو شرى بتحرّضه مضادات الالتهاب
prec: كبار السن; أمراض القلب; القصور الكلوي والجفاف; مع مضادات التخثر والكورتيزون والـ SSRI; حماية المعدة للمرضى عاليي الخطورة
preg: تجنّبه، خصوصاً من الأسبوع 20 وبالثلث الأخير. بيانات الرضاعة قليلة، والإيبوبروفين أفضل.
mon: الضغط ووظائف الكلى والهيموغلوبين وأعراض المعدة مع الاستعمال الطويل
ix: الوارفارين ومضادات التخثر الحديثة: نزيف; مثبطات ACE وحاصرات ARB والمدرات: بيقل مفعولهم وأذية كلوية; الليثيوم والميثوتريكسات: بيرتفع مستواهم; SSRI والكورتيزون: نزيف هضمي; الأسبرين بجرعة قليلة: نزيف هضمي أكثر
pearl: تفضيل الميلوكسيكام لـ COX-2 بيروح على 15 ملغ؛ ميزة المعدة غالباً على 7.5 ملغ.

@alendronate
frm: أقراص 10 ملغ (يومي)، 70 ملغ (أسبوعي)؛ مع كوليكالسيفيرول 70 ملغ/2800 أو 5600 وحدة (Fosamax، Fosavance)
moa: بايفوسفونيت نيتروجيني: بيرتبط بهيدروكسي أباتيت العظم وبيثبط إنزيم فارنيسيل بيروفوسفات سينثيز بالخلايا الكاسرة، فبيقل ارتشاف العظم وبتزيد الكثافة وبتقل الكسور.
ind: هشاشة العظام بعد سن اليأس (علاج ووقاية); هشاشة العظام عند الرجال; الهشاشة بسبب الكورتيزون; داء باجيت العظمي
dose: الهشاشة: 70 ملغ مرة أسبوعياً (أو 10 ملغ يومياً) | الهشاشة بسبب الكورتيزون: 5–10 ملغ يومياً (أو 70 ملغ أسبوعياً) | داء باجيت: 40 ملغ يومياً لمدة 6 شهور | طريقة الأخذ: أول ما يصحى، مع كاسة مي عادية كاملة، قبل الأكل أو الشرب أو الأدوية بـ 30 دقيقة على الأقل، ويضل واقف أو قاعد 30 دقيقة | راجع الحاجة بعد 5 سنين (استراحة دوائية إذا الخطورة قليلة)
max: 70 ملغ أسبوعياً (40 ملغ يومياً لداء باجيت)
tox: نقص كالسيوم، تهيج بأعلى الجهاز الهضمي، تقرح المريء.
anti: لا يوجد ترياق. أعطِ حليب أو مضاد حموضة ليربط الدواء؛ لا تحرّض الاستفراغ؛ وخليه قاعد.
ade: عسر هضم وحرقة; ألم بطن; آلام عضلات وعظام; إمساك أو إسهال; صداع
sade: التهاب وتقرح المريء; تنخر عظم الفك; كسور فخذ غير نمطية (استعمال طويل); نقص الكالسيوم; ألم شديد بالعظام أو المفاصل أو العضلات; التهاب بالعين (العنبية، الصلبة)
ci: تشوهات المريء (تضيق، تعذر الارتخاء); عدم القدرة على الوقوف أو القعود 30 دقيقة; نقص الكالسيوم; تصفية أقل من 35 مل/دقيقة
prec: صحّح الكالسيوم وفيتامين د أول; فحص أسنان قبل البدء (أعمال أسنان جراحية، نظافة فم ضعيفة); أمراض أعلى الجهاز الهضمي; ألم بالفخذ أو الأربية: افحص لكسر غير نمطي
preg: تجنّبه بالحمل والرضاعة (بيضل بالعظم سنين؛ وقّفه قبل الحمل المخطط).
mon: الكالسيوم وفيتامين د، ووظائف الكلى، وكثافة العظم كل 2–3 سنين، وصحة الأسنان
ix: الكالسيوم والحديد ومضادات الحموضة والمغنيسيوم والأكل والقهوة والعصير: بيقل الامتصاص (استنى 30 دقيقة); مضادات الالتهاب: تهيج معدة أكثر; الأمينوغليكوزيدات والمدرات العروية الوريدية: نقص كالسيوم
pearl: الأليندرونات إذا انوخذ مع الشاي أو الفطور بالكاد بيشتغل؛ مي عادية، معدة فاضية، وقاعد 30 دقيقة.

@sildenafil
frm: أقراص 25، 50، 100 ملغ (الضعف الجنسي)؛ أقراص 20 ملغ وحقن (ارتفاع ضغط الشريان الرئوي)؛ أفلام بتذوب بالفم (Viagra، Revatio)
moa: مثبط انتقائي لإنزيم PDE5، فبيزيد cGMP بالجسم الكهفي وبعضلات أوعية الرئة الملساء فبتتوسع الأوعية (الانتصاب بده إثارة جنسية)؛ ركيزة لـ CYP3A4.
ind: الضعف الجنسي (ضعف الانتصاب); ارتفاع ضغط الشريان الرئوي (البالغين والأطفال)
dose: الضعف الجنسي: 50 ملغ قبل النشاط الجنسي بساعة تقريباً (25–100 ملغ)، ومرة باليوم كحد أقصى | فوق 65 أو القصور الكبدي أو تصفية أقل من 30 أو مع مثبطات CYP3A4: ابدأ 25 ملغ | ارتفاع ضغط الشريان الرئوي (البالغين): 20 ملغ 3 مرات يومياً | ارتفاع ضغط الشريان الرئوي عند الأطفال 1–17 سنة: ≤20 كغ 10 ملغ 3 مرات يومياً؛ فوق 20 كغ 20 ملغ 3 مرات يومياً
max: 100 ملغ يومياً للضعف الجنسي؛ 80 ملغ 3 مرات يومياً لارتفاع ضغط الشريان الرئوي (أخصائي)
tox: صداع، احمرار، هبوط ضغط، اضطراب بالنظر، انتصاب مستمر.
anti: لا يوجد ترياق. علاج داعم؛ وما بينشال بالغسيل.
ade: صداع; احمرار الوجه; عسر هضم; احتقان أنف; نظر مائل للأزرق أو غباش; دوخة
sade: هبوط ضغط شديد مع النترات; انتصاب مستمر مؤلم (أكثر من 4 ساعات: طوارئ); فقدان نظر فجائي (NAION); فقدان سمع فجائي; جلطة قلبية عند عاليي الخطورة
ci: النترات أو مانحات أكسيد النيتريك (ومنها نتريت الأميل "البوبرز"); الريوسيغوات; جلطة دماغية أو قلبية حديثة، هبوط ضغط شديد، ذبحة غير مستقرة (لما النشاط الجنسي مش منصوح); أمراض الشبكية الوراثية (التهاب الشبكية الصباغي); تاريخ NAION
prec: أمراض القلب: قيّم القدرة على النشاط الجنسي; حاصرات ألفا: ابدأ بجرعة قليلة وباعد بين الجرعات; تشوه تشريحي بالقضيب أو حالات بتهيّئ للانتصاب المستمر (فقر الدم المنجلي، الورم النقوي، ابيضاض الدم); اضطرابات النزيف أو قرحة نشطة
preg: مش مخصص للنساء للضعف الجنسي؛ ولارتفاع ضغط الشريان الرئوي بالحمل بس بإشراف أخصائي. مستواه بالحليب قليل.
mon: الضغط؛ ولارتفاع ضغط الشريان الرئوي: القدرة على الجهد والأعراض
ix: النترات (إيزوسوربيد، نتروغليسرين): ممنوع، هبوط ضغط شديد; الريوسيغوات: ممنوع; حاصرات ألفا (دوكسازوسين، تامسولوسين): هبوط ضغط وضعي; الريتونافير والكيتوكونازول والكلاريثرومايسين: مستواه بيرتفع كثير (أقصى 25 ملغ كل 48 ساعة مع الريتونافير); عصير الجريب فروت: بيرتفع المستوى
pearl: دايماً اسأل عن النترات (ومنها بخاخ النتروغليسرين عند اللزوم) قبل صرف السيلدينافيل؛ التركيبة ممكن تكون قاتلة.

@tadalafil
frm: أقراص 2.5، 5، 10، 20 ملغ؛ 20 ملغ لارتفاع ضغط الشريان الرئوي (Cialis، Adcirca)
moa: مثبط انتقائي طويل المفعول لـ PDE5 (عمر نصفه ~17.5 ساعة، ومفعوله لحد 36 ساعة)، فبيرخي العضلات الملساء عن طريق cGMP بالقضيب والبروستات وعنق المثانة وأوعية الرئة.
ind: الضعف الجنسي; أعراض المسالك البولية السفلية من تضخم البروستات الحميد; ارتفاع ضغط الشريان الرئوي
dose: الضعف الجنسي عند اللزوم: 10 ملغ قبل النشاط الجنسي بـ 30 دقيقة على الأقل (5–20 ملغ)، ومش أكثر من مرة باليوم | الضعف الجنسي يومي: 2.5–5 ملغ مرة يومياً | تضخم البروستات (مع أو بدون ضعف جنسي): 5 ملغ مرة يومياً | ارتفاع ضغط الشريان الرئوي: 40 ملغ مرة يومياً | تصفية 30–50: عند اللزوم أقصى 10 ملغ كل 48 ساعة؛ تصفية أقل من 30: أقصى 5 ملغ (عند اللزوم)، واليومي مش منصوح
max: 20 ملغ يومياً للضعف الجنسي؛ 40 ملغ يومياً لارتفاع ضغط الشريان الرئوي
tox: صداع، ألم ظهر، هبوط ضغط، انتصاب مستمر.
anti: لا يوجد ترياق. علاج داعم.
ade: صداع; ألم ظهر وعضلات; عسر هضم; احمرار; احتقان أنف
sade: هبوط ضغط شديد مع النترات; انتصاب مستمر; فقدان نظر فجائي (NAION); فقدان سمع فجائي
ci: النترات خلال 48 ساعة; الريوسيغوات; جلطة قلبية أو دماغية حديثة، ذبحة غير مستقرة، هبوط ضغط شديد; تاريخ NAION
prec: أمراض القلب; حاصرات ألفا (مش منصوح مع التادالافيل لتضخم البروستات); القصور الكلوي والكبدي; حالات بتهيّئ للانتصاب المستمر
preg: مش مخصص للنساء للضعف الجنسي؛ ولارتفاع ضغط الشريان الرئوي بالحمل بس بإشراف أخصائي.
mon: الضغط؛ وأعراض البول (تضخم البروستات)
ix: النترات: ممنوع (استنى 48 ساعة بعد التادالافيل); الريوسيغوات: ممنوع; حاصرات ألفا: هبوط ضغط; الريتونافير والكيتوكونازول والإيتراكونازول: بيرتفع المستوى (أقصى 10 ملغ كل 72 ساعة عند اللزوم); الريفامبيسين: بيقل المفعول
pearl: التادالافيل بيدوم لحد 36 ساعة؛ مريض عنده ألم صدر وأخذه خلال آخر 48 ساعة ممنوع ياخذ نترات.

@hydroxychloroquine
frm: أقراص 200 ملغ (Plaquenil)
moa: مضاد ملاريا ومعدّل للمناعة: بيتجمع بالليزوزومات وبيرفع الـ pH تبعها وبيخفف تقديم المستضدات وإشارات مستقبلات Toll؛ عمر نصفه طويل كثير (~40 يوم).
ind: التهاب المفاصل الروماتويدي (غالباً مع أدوية ثانية); الذئبة الحمراء الجهازية والقرصية; متلازمة شوغرن وأمراض النسيج الضام الثانية (خارج النشرة); الوقاية من الملاريا وعلاجها (المناطق الحساسة للكلوروكين)
dose: الروماتويد والذئبة: 200–400 ملغ يومياً، وما يتعدى 5 ملغ/كغ يومياً من الوزن الحقيقي | الوقاية من الملاريا: 400 ملغ مرة أسبوعياً، تبلّش قبل السفر بأسبوعين وتكمل 4 أسابيع بعد | علاج الملاريا: 800 ملغ، بعدين 400 ملغ بعد 6 و24 و48 ساعة | ينوخذ مع الأكل أو الحليب | القصور الكلوي: خفّف الجرعة
max: 400 ملغ يومياً بالروماتيزم (≤5 ملغ/كغ يومياً)
tox: سريع وخطير بالجرعة الزائدة: إطالة QRS وQT، اضطراب نظم، نقص بوتاسيوم، تشنجات، انهيار قلبي وعائي خلال ساعات.
anti: لا يوجد ترياق خاص. ديازيبام بجرعة عالية بكير، وأدرينالين، وتصحيح البوتاسيوم، وتنفس اصطناعي (بروتوكول أخصائي).
ade: غثيان وانزعاج بطن; إسهال; صداع; طفح وتصبغ جلدي; دوخة
sade: اعتلال الشبكية (مرتبط بالجرعة والمدة، وما بيرجع); إطالة QT واعتلال عضلة القلب; هبوط سكر; تفاعلات جلدية شديدة (SJS/TEN، DRESS، AGEP); تأثيرات عصبية نفسية; انحلال دم عند نقص G6PD
ci: اعتلال بقعة موجود; فرط الحساسية للأمينوكينولينات; خطر البلع العرضي عند الأطفال: خليه بعيد عن متناولهم (جرعات صغيرة ممكن تكون قاتلة)
prec: فحص عيون بالبداية وبعدين سنوياً بعد 5 سنين (أبكر إذا الخطورة عالية); الأدوية اللي بتطوّل QT وأمراض القلب; السكري (هبوط سكر); نقص G6PD; الصدفية (ممكن تسوء); القصور الكلوي والكبدي
preg: غالباً بيكمل بالذئبة أثناء الحمل (الفائدة أكبر من الخطر). مسموح بالرضاعة.
mon: فحص العيون (OCT، الساحة البصرية)؛ وتخطيط قلب إذا في خطورة قلبية؛ والسكر عند مرضى السكري؛ وصورة الدم ووظائف الكبد بشكل دوري
ix: الأدوية الثانية اللي بتطوّل QT (أزيثرومايسين، مضادات الذهان): تورساد; الإنسولين والسلفونيل يوريا: هبوط سكر; مضادات الحموضة: بيقل الامتصاص (افصل 4 ساعات); الديجوكسين: بيرتفع مستواه; السيكلوسبورين: بيرتفع مستواه
pearl: سمية الشبكية مرتبطة بالجرعة لكل كيلو؛ خليها تحت 5 ملغ/كغ يومياً من الوزن الحقيقي وتأكد إن فحص العيون السنوي صار.

@isotretinoin
frm: كبسولات 10، 20، 40 ملغ (Roaccutane، Claravis)؛ جل موضعي 0.05% (مع إريثرومايسين: Isotrexin)
moa: ريتينويد فموي (حمض 13-سيس ريتينويك): بيصغّر الغدد الدهنية وبيقلل الدهون لحد 90%، وبيعدّل تقرّن بصيلات الشعر، وبيقلل بكتيريا Cutibacterium acnes والالتهاب.
ind: حب الشباب العقدي أو الكيسي الشديد; حب الشباب المقاوم للمضادات الحيوية والعلاج الموضعي الكافي; حب الشباب مع ندبات أو ضيق نفسي شديد
dose: 0.5 ملغ/كغ يومياً على جرعة أو جرعتين مع الأكل، وترتفع لـ 1 ملغ/كغ يومياً إذا تحمّلها | الكورس: لحد ما توصل الجرعة التراكمية 120–150 ملغ/كغ (غالباً 16–24 أسبوع) | أنظمة الجرعة القليلة: 0.25–0.4 ملغ/كغ يومياً لتحمّل أحسن | القصور الكلوي الشديد: ابدأ 10 ملغ يومياً
max: 1 ملغ/كغ يومياً (أحياناً 2 ملغ/كغ يومياً بالحالات الشديدة كثير)
tox: صداع، استفراغ، جفاف الجلد والشفايف، ألم بطن؛ ومشوّه للأجنة حتى بجرعة وحدة.
anti: لا يوجد ترياق. علاج داعم؛ وفحص حمل إذا المريضة امرأة.
ade: جفاف الشفايف (التهاب الشفة) وجفاف الجلد; جفاف العيون والأنف ورعاف; آلام عضلات ومفاصل; ارتفاع الدهون الثلاثية وإنزيمات الكبد; حساسية للشمس; هيجان حب الشباب بالبداية
sade: تشوهات خلقية شديدة (مشوّه للأجنة بشكل مطلق); اكتئاب وتغيرات مزاج وأفكار انتحارية; ارتفاع الضغط داخل الجمجمة الحميد (صداع، تغير نظر); التهاب بنكرياس مع دهون ثلاثية عالية كثير; مرض الأمعاء الالتهابي (ارتباط); ضعف الرؤية الليلية
ci: الحمل والرضاعة; النساء بسن الإنجاب بدون منع حمل فعال (برنامج منع الحمل); مع التتراسيكلينات (ارتفاع الضغط داخل الجمجمة); زيادة فيتامين A; القصور الكبدي; ارتفاع الدهون الشديد
prec: طريقتين فعالتين لمنع الحمل من شهر قبل العلاج لشهر بعده، مع فحص حمل شهري; تاريخ نفسي: راقب المزاج; لا تبرع بالدم أثناء العلاج وشهر بعده; تجنب الشمع والليزر والتقشير لـ 6 شهور; العدسات اللاصقة (جفاف العيون)
preg: ممنوع؛ خطر عالي كثير لتشوهات شديدة. ممنوع بالرضاعة.
mon: فحص حمل قبل وشهرياً وشهر بعد؛ والدهون الصايمة ووظائف الكبد بالبداية وبعد شهر؛ والمزاج بكل زيارة
ix: التتراسيكلينات (دوكسيسايكلين، مينوسيكلين): ارتفاع الضغط داخل الجمجمة (ممنوع); مكملات فيتامين A: سمية; حبوب البروجستيرون لحالها: مش منع حمل موثوق لحالها; عشبة سانت جون: فشل منع الحمل; الكحول: ارتفاع الدهون الثلاثية
pearl: الإيزوتريتينوين للمرأة يعني فحص حمل سلبي كل شهر؛ بدون فحص ما في صرف.

@finasteride
frm: أقراص 5 ملغ (Proscar، للبروستات)؛ 1 ملغ (Propecia، لتساقط الشعر)
moa: مثبط انتقائي لإنزيم 5-ألفا ريدكتاز نوع II، فبيقل تحويل التستوستيرون لديهيدروتستوستيرون (DHT بينزل ~70%)، فبتصغر البروستات ~20–30% خلال 6–12 شهر؛ وبيخفف ضمور بصيلات الشعر المعتمد على DHT.
ind: تضخم البروستات الحميد مع بروستات كبيرة (لحاله أو مع حاصر ألفا); الصلع الوراثي عند الرجال (1 ملغ)
dose: تضخم البروستات: 5 ملغ مرة يومياً (الفائدة بعد 3–6 شهور؛ ويكمل لفترة طويلة) | الصلع الوراثي: 1 ملغ مرة يومياً (المفعول بعد 3–6 شهور؛ وبيروح خلال سنة من الإيقاف) | ما في تعديل بالقصور الكلوي أو لكبار السن
max: 5 ملغ يومياً
tox: الجرعة الزائدة متحمَّلة منيح.
anti: لا يوجد ترياق. علاج داعم.
ade: قلة الرغبة الجنسية; ضعف انتصاب; قلة كمية السائل المنوي; ألم أو تضخم بالثدي; طفح جلدي
sade: اكتئاب وأفكار انتحارية (مبلّغ عنها); ضعف جنسي مستمر بعد الإيقاف (مبلّغ عنه); سرطان الثدي عند الرجال (تقارير نادرة); احتمال زيادة اكتشاف سرطان البروستات عالي الدرجة
ci: النساء والأطفال; الحمل (المرأة ما لازم تلمس الأقراص المكسورة أو المطحونة)
prec: الـ PSA بينزل ~50%، فضاعف القيمة المقاسة عند الفحص; استبعد سرطان البروستات قبل العلاج; القصور الكبدي; انسداد مجرى البول بده تقييم مسالك
preg: ممنوع؛ ممكن يأنّث الجنين الذكر؛ والحامل ما لازم تلمس الأقراص المكسورة (التعرض عن طريق السائل المنوي مش خطر).
mon: الأعراض (IPSS)، والـ PSA (يتفسر ×2)، والمزاج والوظيفة الجنسية
ix: ما في تداخلات مهمة سريرياً
pearl: مع الفيناستيرايد، نتيجة الـ PSA لازم تتضاعف قبل ما تنقارن بالطبيعي؛ وإلا ممكن يفوتنا سرطان البروستات.

@solifenacin
frm: أقراص 5 ملغ، 10 ملغ؛ مع تامسولوسين 6/0.4 ملغ (Vesicare، Vesomni)
moa: حاصر تنافسي للموسكارين، انتقائي نسبياً لمستقبلات M3 بعضلة المثانة، فبتقل الانقباضات اللاإرادية وبتزيد سعة المثانة؛ عمر نصفه طويل (45–68 ساعة)، ركيزة لـ CYP3A4.
ind: فرط نشاط المثانة مع إلحاح أو تكرار أو سلس إلحاحي; فرط نشاط المثانة العصبي عند الأطفال ≥سنتين (معلق، ببعض الدول)
dose: البالغين: 5 ملغ مرة يومياً، ترتفع لـ 10 ملغ إذا لزم | تصفية أقل من 30 أو قصور كبدي متوسط: أقصى 5 ملغ | مع مثبطات CYP3A4 القوية (كيتوكونازول): أقصى 5 ملغ | ينبلع كامل، مع أو بدون أكل
max: 10 ملغ يومياً
tox: تأثيرات مضادة للكولين شديدة: هيجان، هلوسات، تسرّع قلب، احتباس بول، توسع حدقات؛ وإطالة QT.
anti: لا يوجد ترياق خاص. فحم فعال؛ وعلاج داعم؛ وفيزوستيغمين للهذيان المضاد للكولين الشديد (أخصائي).
ade: جفاف الفم; إمساك; غباش بالنظر; عسر هضم; التهاب المسالك البولية
sade: احتباس بول; إطالة QT (جرعات عالية); ضعف إدراك عند كبار السن; وذمة وعائية; ضربة حر (قلة التعرق)
ci: احتباس البول; حالات هضمية شديدة (تضخم القولون السمي، احتباس المعدة); الوهن العضلي الوبيل; الزَّرَق مغلق الزاوية غير المضبوط; الغسيل الكلوي; القصور الكبدي الشديد
prec: انسداد مخرج المثانة; كبار السن: عبء مضاد الكولين والإدراك; إطالة QT معروفة; القصور الكلوي والكبدي; فتق الحجاب والارتجاع
preg: تجنّبه (بيانات محدودة). تجنّبه بالرضاعة.
mon: الأعراض، والبول المتبقي بعد التبول إذا في خطر احتباس، والإدراك عند كبار السن، وحركة الأمعاء
ix: مثبطات CYP3A4 القوية (كيتوكونازول، إيتراكونازول، ريتونافير): بيرتفع المستوى (أقصى 5 ملغ); مضادات الكولين الثانية: تأثير إضافي; الأدوية اللي بتطوّل QT: خطر إضافي; مثبطات الكولين إستيراز (دونيبيزيل): تأثير معاكس
pearl: أدوية المثانة المضادة للكولين وأدوية الخرف بتلغي بعض؛ افحص قائمة أدوية كبير السن قبل ما تضيف السوليفيناسين.
"""
