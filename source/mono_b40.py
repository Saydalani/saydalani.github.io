# Batch 40 – community: metformin combinations (vilda-, sita-, linagliptin, dapagliflozin, glimepiride), candesartan+HCTZ, amlodipine+olmesartan, olmesartan+HCTZ, letrozole, anastrozole, tamoxifen, ketotifen, olopatadine, adapalene, hydroquinone, ketoconazole
EN = r"""
@vildagliptin-metformin
frm: Tablets 50/500 mg, 50/850 mg, 50/1000 mg (Galvus Met, Eucreas)
moa: Vildagliptin inhibits DPP-4 → more GLP-1 and GIP → glucose-dependent insulin release; metformin lowers hepatic glucose output and improves insulin sensitivity.
ind: Type 2 diabetes not controlled on metformin alone; Patients already taking both drugs separately; Add-on to a sulfonylurea or insulin
dose: Adults: 1 tablet twice daily, morning and evening, with or just after food | Starting strength: match the current metformin dose | With a sulfonylurea: consider a lower sulfonylurea dose | eGFR 30–59: metformin max 1000–2000 mg daily and vildagliptin 50 mg once daily if CrCl <50 (use separate tablets) | eGFR <30: do not use | Liver: do not use if ALT or AST >2.5 times normal
max: Vildagliptin 100 mg/day and metformin 2000 mg/day
tox: Metformin overdose → lactic acidosis; vildagliptin overdose → muscle pain, swelling, raised enzymes.
anti: No antidote. Haemodialysis removes metformin and corrects lactic acidosis.
ade: Nausea, diarrhoea, abdominal pain; Loss of appetite, metallic taste; Dizziness, headache; Tremor; Low vitamin B12 with long use
sade: Lactic acidosis; Hepatitis (rare); Acute pancreatitis; Bullous pemphigoid; Severe joint pain; Angioedema, mainly with ACE inhibitors
ci: eGFR <30 mL/min; Acute conditions that threaten the kidneys — dehydration, severe infection, shock; Acute or unstable heart failure, recent heart attack; Hepatic impairment; Metabolic acidosis or ketoacidosis; Alcohol abuse; Type 1 diabetes
prec: Liver function before starting, every 3 months in the first year, then periodically; Stop for iodinated contrast and before major surgery, restart after 48 hours if renal function is stable; Previous pancreatitis; Elderly — check renal function more often
preg: Not recommended; switch to insulin or metformin alone as advised. Avoid in breastfeeding.
mon: HbA1c, eGFR at least yearly, liver enzymes, vitamin B12
ix: Iodinated contrast — stop metformin; Alcohol — lactic acidosis; ACE inhibitors — angioedema; Sulfonylureas and insulin — hypoglycaemia; Corticosteroids and thiazides — raise glucose; NSAIDs — harm kidney function
pearl: Liver tests before the first tablet are part of the vildagliptin label — the other gliptins do not require them.

@sitagliptin-metformin
frm: Tablets 50/500 mg, 50/850 mg, 50/1000 mg; extended release 50/500, 50/1000, 100/1000 mg (Janumet, Janumet XR)
moa: Sitagliptin inhibits DPP-4 → more incretins → glucose-dependent insulin release and less glucagon; metformin reduces hepatic glucose output.
ind: Type 2 diabetes with diet and exercise; Replacing the two separate tablets; Add-on to a sulfonylurea, pioglitazone or insulin
dose: Adults: 1 tablet twice daily with meals | Extended release: once daily with the evening meal, swallowed whole | eGFR 30–44: sitagliptin max 50 mg daily and metformin max 1000 mg daily | eGFR 30–45, not yet on treatment: starting is not recommended | eGFR <30: do not use
max: Sitagliptin 100 mg/day and metformin 2000 mg/day
tox: Lactic acidosis from metformin overdose.
anti: No antidote. Haemodialysis for metformin and lactic acidosis.
ade: Nausea, diarrhoea, bloating; Headache; Upper respiratory infection; Metallic taste; Low vitamin B12 with long use
sade: Lactic acidosis (boxed warning); Acute pancreatitis; Heart failure (caution); Severe joint pain; Bullous pemphigoid; Angioedema, Stevens-Johnson syndrome
ci: eGFR <30 mL/min; Metabolic acidosis including ketoacidosis; Serious hypersensitivity to sitagliptin or metformin; Acute or unstable heart failure, shock
prec: Stop at the time of iodinated contrast if eGFR 30–60, liver disease, alcoholism or heart failure; Stop before major surgery or during dehydration; Previous pancreatitis; With insulin or a sulfonylurea — lower their dose
preg: Limited data; insulin is preferred. Avoid in breastfeeding.
mon: HbA1c, eGFR at least yearly, vitamin B12 every 2–3 years, signs of pancreatitis
ix: Iodinated contrast — stop metformin; Alcohol — lactic acidosis; Sulfonylureas and insulin — hypoglycaemia; Digoxin — small rise; Topiramate and acetazolamide — acidosis; ACE inhibitors — angioedema
pearl: Persistent severe abdominal pain spreading to the back = stop the tablet and check for pancreatitis.

@linagliptin-metformin
frm: Tablets 2.5/500 mg, 2.5/850 mg, 2.5/1000 mg (Jentadueto)
moa: Linagliptin inhibits DPP-4 (mostly excreted in bile) → more incretins; metformin lowers hepatic glucose output and improves insulin sensitivity.
ind: Type 2 diabetes with diet and exercise; Replacing the two separate tablets; Add-on to a sulfonylurea, insulin or SGLT2 inhibitor
dose: Adults: 1 tablet twice daily with meals | Starting: 2.5 mg linagliptin with the current metformin dose, twice daily | eGFR 30–44: metformin max 1000 mg daily; no change needed for linagliptin | eGFR <30: do not use (linagliptin alone is allowed)
max: Linagliptin 5 mg/day and metformin 2000 mg/day
tox: Lactic acidosis from metformin overdose.
anti: No antidote. Haemodialysis removes metformin, not linagliptin.
ade: Diarrhoea, nausea; Nasopharyngitis; Reduced appetite; Itching; Low vitamin B12 with long use
sade: Lactic acidosis (boxed warning); Acute pancreatitis; Bullous pemphigoid; Severe joint pain; Angioedema, urticaria
ci: eGFR <30 mL/min; Acute or chronic metabolic acidosis; Hypersensitivity to linagliptin or metformin; Acute conditions affecting the kidneys, shock
prec: Stop for iodinated contrast and before major surgery; Previous pancreatitis; With a sulfonylurea or insulin — hypoglycaemia; Alcohol; Hepatic impairment — avoid
preg: Limited data; insulin is preferred. Avoid in breastfeeding.
mon: HbA1c, eGFR at least yearly, vitamin B12
ix: Rifampicin, carbamazepine and phenytoin — less linagliptin effect; Iodinated contrast — stop metformin; Alcohol — lactic acidosis; Insulin and sulfonylureas — hypoglycaemia; Cimetidine — higher metformin level
pearl: In this combination it is metformin, not linagliptin, that sets the kidney limit.

@dapagliflozin-metformin
frm: Tablets 5/850 mg, 5/1000 mg (Xigduo); extended release 5/500, 5/1000, 10/500, 10/1000 mg (Xigduo XR)
moa: Dapagliflozin inhibits SGLT2 in the kidney → glucose lost in urine, with mild diuresis and weight loss; metformin lowers hepatic glucose output.
ind: Type 2 diabetes with diet and exercise; Type 2 diabetes with heart failure or chronic kidney disease (dapagliflozin benefit); Replacing the two separate tablets
dose: Immediate release: 1 tablet twice daily with meals | Extended release: once daily in the morning with food, swallowed whole | eGFR 30–44: starting is not recommended; if already on it, reassess (metformin max 1000 mg daily, dapagliflozin barely lowers glucose) | eGFR <30: do not use | Surgery: stop at least 3 days before
max: Dapagliflozin 10 mg/day and metformin 2000 mg/day
tox: Lactic acidosis (metformin); dehydration and low BP (dapagliflozin).
anti: No antidote. Fluids; haemodialysis for metformin.
ade: Genital thrush; Urinary tract infection; More urination; Diarrhoea, nausea; Back pain
sade: Ketoacidosis, even with near-normal glucose; Lactic acidosis (boxed warning); Fournier gangrene; Severe urinary infection; Volume depletion and kidney injury
ci: eGFR <30 mL/min or dialysis; Metabolic acidosis or ketoacidosis; Type 1 diabetes; Hypersensitivity
prec: Sick-day rule — stop during vomiting, diarrhoea or fasting; Elderly and patients on loop diuretics — dehydration; Stop for iodinated contrast; Genital hygiene; Lower the dose of insulin or sulfonylurea
preg: Not recommended, especially in the 2nd and 3rd trimesters. Avoid in breastfeeding.
mon: HbA1c, eGFR, blood pressure, ketones if unwell, vitamin B12
ix: Diuretics — dehydration; Insulin and sulfonylureas — hypoglycaemia; Iodinated contrast — stop metformin; Alcohol — lactic acidosis and ketoacidosis; Lithium — level may fall
pearl: Nausea, vomiting and fast breathing in a patient on a gliflozin need a ketone test even if the glucose reads 180.

@glimepiride-metformin
frm: Tablets 1/250 mg, 2/500 mg (Amaryl M); 2/500 mg sustained release (Amaryl M SR)
moa: Glimepiride closes KATP channels in β-cells → insulin release; metformin lowers hepatic glucose output and improves insulin sensitivity.
ind: Type 2 diabetes not controlled on metformin or a sulfonylurea alone; Replacing the two separate tablets
dose: Adults: start with the lowest effective dose, once or twice daily with meals | Adjust: every 1–2 weeks by glucose readings | Missed meal: skip the dose | eGFR 30–44: do not start; metformin max 1000 mg daily if already on it | eGFR <30: do not use
max: Glimepiride 8 mg/day and metformin 2000 mg/day
tox: Severe prolonged hypoglycaemia (glimepiride); lactic acidosis (metformin).
anti: Oral sugar if awake, IV dextrose if not; octreotide for repeated hypoglycaemia; haemodialysis for metformin. Observe at least 24 hours.
ade: Hypoglycaemia; Weight gain; Nausea, diarrhoea; Dizziness; Low vitamin B12 with long use
sade: Severe hypoglycaemia; Lactic acidosis; Haemolytic anaemia in G6PD deficiency; Liver injury; Low blood counts (rare)
ci: Type 1 diabetes and ketoacidosis; eGFR <30 mL/min; Severe hepatic impairment; Allergy to sulfonylureas or sulfonamides (severe); Acute heart failure, shock; Pregnancy
prec: Elderly, irregular meals, alcohol — hypoglycaemia; G6PD deficiency; Stop for iodinated contrast and before major surgery; Driving
preg: Contraindicated; use insulin. Avoid in breastfeeding.
mon: Glucose, HbA1c, eGFR, vitamin B12, signs of hypoglycaemia
ix: Fluconazole, clarithromycin and co-trimoxazole — hypoglycaemia; Beta-blockers — hide hypoglycaemia signs; Rifampicin — less effect; Alcohol — hypoglycaemia and lactic acidosis; Corticosteroids and thiazides — raise glucose
pearl: Teach the 15-15 rule before the first dose: 15 g of fast sugar, recheck after 15 minutes.

@candesartan-hctz
frm: Tablets 8/12.5 mg, 16/12.5 mg, 32/12.5 mg, 32/25 mg (Blopress Plus, Atacand Plus)
moa: Candesartan blocks AT1 receptors (vasodilation, less aldosterone); hydrochlorothiazide blocks NaCl reabsorption in the distal tubule. Potassium effects partly cancel out.
ind: Hypertension not controlled on one drug; Replacing the two separate tablets
dose: Adults: 1 tablet once daily, any time, with or without food | Adjust: after 4 weeks | CrCl 30–80: start candesartan low and titrate separately first | CrCl <30: do not use | Mild or moderate hepatic impairment: start candesartan 4 mg separately
max: Candesartan 32 mg/day and hydrochlorothiazide 25 mg/day
tox: Low blood pressure, dizziness, electrolyte loss.
anti: No antidote. Lie flat, IV saline, correct electrolytes; candesartan is not dialysable.
ade: Dizziness; Headache; Respiratory infection; Higher uric acid and glucose; More urination
sade: Angioedema; Acute kidney injury; High or low potassium; Low sodium; Acute myopia and angle-closure glaucoma (HCTZ); Non-melanoma skin cancer with long HCTZ use; Severe skin reactions
ci: Pregnancy, 2nd and 3rd trimesters; CrCl <30 mL/min or anuria; Severe hepatic impairment or cholestasis; Aliskiren in diabetes or eGFR <60; Sulfonamide allergy (severe); Refractory low potassium or high calcium; Gout
prec: Volume depletion — correct first; Bilateral renal artery stenosis; Diabetes — glucose may rise; Sun protection; Systemic lupus
preg: Contraindicated — stop as soon as pregnancy is known. Avoid in breastfeeding.
mon: BP, creatinine and potassium after 1–2 weeks, sodium, uric acid, glucose
ix: Potassium supplements and spironolactone — high potassium; NSAIDs — kidney injury and less effect; Lithium — toxicity; ACE inhibitors and aliskiren — avoid; Digoxin — toxicity if potassium is low; Antidiabetics — may need a higher dose
pearl: A new non-healing skin spot in a long-term HCTZ user deserves a skin check.

@amlodipine-olmesartan
frm: Tablets 5/20 mg, 5/40 mg, 10/20 mg, 10/40 mg (Sevikar, Azor)
moa: Amlodipine relaxes arteries by blocking L-type calcium channels; olmesartan blocks AT1 receptors. Olmesartan also reduces the ankle swelling caused by amlodipine.
ind: Hypertension not controlled on one of the two drugs; Replacing the two separate tablets
dose: Adults: 1 tablet once daily, with or without food | Adjust: after 1–2 weeks | CrCl 20–60: olmesartan max 20 mg daily | CrCl <20: not recommended | Moderate hepatic impairment: olmesartan max 20 mg; severe — do not use
max: Amlodipine 10 mg/day and olmesartan 40 mg/day
tox: Marked vasodilation, low blood pressure, fast heart rate.
anti: IV fluids, calcium gluconate, vasopressors; high-dose insulin for severe amlodipine poisoning (specialist). Not dialysable.
ade: Ankle swelling; Dizziness; Headache; Flushing; Palpitations
sade: Angioedema; Severe hypotension; Acute kidney injury; High potassium; Sprue-like enteropathy (olmesartan) — chronic diarrhoea and weight loss
ci: Pregnancy, 2nd and 3rd trimesters; Severe hepatic impairment or biliary obstruction; Shock, severe aortic stenosis; Aliskiren in diabetes or eGFR <60; Hypersensitivity to dihydropyridines or ARBs
prec: Volume depletion; Renal artery stenosis; Heart failure; Hepatic impairment; Chronic diarrhoea — stop olmesartan
preg: Contraindicated — stop as soon as pregnancy is known. Avoid in breastfeeding.
mon: BP, creatinine, potassium, leg swelling, weight and stools
ix: Simvastatin — max 20 mg with amlodipine; Strong CYP3A4 inhibitors — more amlodipine; Potassium supplements and spironolactone — high potassium; NSAIDs — kidney injury; Lithium — toxicity; Colesevelam — take olmesartan 4 hours before
pearl: Unexplained chronic diarrhoea on olmesartan, even after years, can be the drug — switch to another ARB.

@hydrochlorothiazide-olmesartan
frm: Tablets 20/12.5 mg, 20/25 mg, 40/12.5 mg, 40/25 mg (Olmetec Plus, Benicar HCT)
moa: Olmesartan blocks AT1 receptors; hydrochlorothiazide increases sodium and water loss in the distal tubule → additive BP lowering.
ind: Hypertension not controlled on olmesartan or a thiazide alone; Replacing the two separate tablets
dose: Adults: 1 tablet once daily, with or without food | Adjust: after 2–4 weeks | CrCl 30–60: olmesartan max 20 mg daily | CrCl <30: do not use | Elderly: check volume status first
max: Olmesartan 40 mg/day and hydrochlorothiazide 25 mg/day
tox: Low blood pressure, dehydration, low sodium and potassium.
anti: No antidote. Lie flat, IV saline, correct electrolytes.
ade: Dizziness; Headache; Fatigue; Higher uric acid and lipids; Nausea
sade: Angioedema; Acute kidney injury; Low sodium; High or low potassium; Sprue-like enteropathy (olmesartan); Acute myopia and angle-closure glaucoma (HCTZ); Non-melanoma skin cancer with long HCTZ use
ci: Pregnancy, 2nd and 3rd trimesters; CrCl <30 mL/min or anuria; Severe hepatic impairment or biliary obstruction; Aliskiren in diabetes or eGFR <60; Severe sulfonamide allergy; Refractory low potassium, low sodium or high calcium
prec: Volume depletion; Renal artery stenosis; Gout and diabetes; Sun protection; Chronic diarrhoea — stop
preg: Contraindicated — stop as soon as pregnancy is known. Avoid in breastfeeding.
mon: BP, creatinine, potassium, sodium, uric acid, glucose
ix: Potassium supplements and spironolactone — high potassium; NSAIDs — kidney injury and less effect; Lithium — toxicity; Digoxin — toxicity if potassium is low; Colestyramine — less HCTZ absorption; ACE inhibitors — avoid
pearl: Take it in the morning so the diuretic does not wake the patient at night.

@letrozole
frm: Tablets 2.5 mg (Femara)
moa: Non-steroidal aromatase inhibitor: blocks conversion of androgens to oestrogen → oestrogen falls by more than 95% after menopause; in ovulation induction the drop raises FSH.
ind: Hormone receptor-positive breast cancer after menopause (early or advanced); Extended treatment after tamoxifen; Ovulation induction in polycystic ovary syndrome (off-label, first choice in guidelines)
dose: Breast cancer: 2.5 mg once daily, with or without food, usually 5 years | Ovulation induction (off-label): 2.5 mg daily for 5 days starting on day 3–5 of the cycle; may rise to 5 then 7.5 mg | Severe hepatic impairment (cirrhosis): 2.5 mg every other day | Renal impairment (CrCl ≥10): no change
max: 2.5 mg/day in cancer; 7.5 mg/day for 5 days in ovulation induction
tox: Limited experience; nausea, dizziness.
anti: No antidote. Supportive care.
ade: Hot flushes, sweating; Joint and muscle pain; Fatigue; Headache, dizziness; Raised cholesterol; Nausea
sade: Osteoporosis and fractures; Heart attack and stroke (uncommon); Blood clots (rare); Tendon rupture (rare); Hepatitis (rare)
ci: Pregnancy; Breastfeeding; Women before menopause for cancer treatment (without ovarian suppression); Hypersensitivity
prec: Bone density before starting and every 1–2 years; Calcium and vitamin D; High cholesterol; Driving if dizzy; Confirm menopause before use in cancer
preg: Contraindicated. In ovulation induction it is taken before conception — do a pregnancy test before each cycle. Do not breastfeed.
mon: Bone density, lipids, joint pain, liver function
ix: Tamoxifen — lowers letrozole level, do not combine; Oestrogens and HRT — cancel the effect; Strong CYP3A4 or CYP2A6 inducers — lower level
pearl: Joint pain is the commonest reason women stop it — exercise, simple analgesia or switching to another aromatase inhibitor often keeps them on treatment.

@anastrozole
frm: Tablets 1 mg (Arimidex)
moa: Non-steroidal aromatase inhibitor → lowers oestrogen after menopause, removing the growth signal from hormone-sensitive breast cancer.
ind: Early breast cancer, hormone receptor-positive, after menopause; Advanced breast cancer after menopause; Prevention in high-risk women after menopause
dose: Adults: 1 mg once daily, with or without food, usually 5 years | Renal impairment: no change (caution if severe) | Mild or moderate hepatic impairment: no change
max: 1 mg/day
tox: Single doses up to 60 mg were tolerated.
anti: No antidote. Supportive care; dialysis may help.
ade: Hot flushes; Joint pain and stiffness; Fatigue; Headache; Nausea; Hair thinning; Rash
sade: Osteoporosis and fractures; Ischaemic heart events in women with heart disease; Severe skin reactions (rare); Hepatitis (rare); Carpal tunnel syndrome
ci: Pregnancy; Breastfeeding; Hypersensitivity; Women before menopause without ovarian suppression
prec: Bone density before starting and during treatment; Existing ischaemic heart disease; High cholesterol; Calcium and vitamin D
preg: Contraindicated. Do not breastfeed.
mon: Bone density, lipids, joint symptoms, liver function
ix: Tamoxifen — lowers its level, do not combine; Oestrogens — cancel the effect
pearl: It is not for women who still have periods: aromatase inhibitors alone can stimulate the ovaries.

@tamoxifen
frm: Tablets 10 mg, 20 mg (Nolvadex)
moa: Selective oestrogen receptor modulator: blocks oestrogen in breast tissue but acts like oestrogen in bone and uterus. Activated to endoxifen by CYP2D6.
ind: Hormone receptor-positive breast cancer, women before or after menopause and men; Reducing risk in high-risk women; Ductal carcinoma in situ after surgery; Painful gynaecomastia and infertility (off-label)
dose: Breast cancer: 20 mg once daily for 5–10 years | Advanced disease: 20–40 mg daily (divide doses above 20 mg) | Risk reduction: 20 mg daily for 5 years, or 5 mg daily in selected women | Renal or hepatic impairment: no fixed change; caution in liver disease
max: 40 mg/day
tox: QT prolongation, tremor, unsteady gait, dizziness (very high doses).
anti: No antidote. Supportive care; ECG monitoring.
ade: Hot flushes; Vaginal discharge or dryness; Irregular periods; Nausea; Leg cramps; Mood changes
sade: Endometrial cancer (boxed warning when used for prevention); DVT, pulmonary embolism, stroke; Cataract and retinal changes; Fatty liver, hepatitis; Tumour flare with high calcium in bone metastases
ci: History of DVT or PE (when used for prevention); Warfarin therapy when used for prevention; Pregnancy; Breastfeeding; Hypersensitivity
prec: Any abnormal vaginal bleeding — investigate; Stop before long immobilisation or major surgery as advised; Eye checks; Poor CYP2D6 metabolisers; Hepatic impairment
preg: Contraindicated — non-hormonal contraception during treatment and at least 2–9 months after (per label). Do not breastfeed.
mon: Gynaecological symptoms, signs of clots, liver function, eyes, lipids
ix: Paroxetine, fluoxetine and bupropion — block activation, avoid; Warfarin — bleeding, avoid or monitor closely; Aromatase inhibitors — do not combine; Rifampicin — lower level; QT-prolonging drugs — caution
pearl: For hot flushes or depression on tamoxifen choose venlafaxine or citalopram, not paroxetine or fluoxetine.

@ketotifen
frm: Eye drops 0.025% (Zaditen, Zaditor); tablets 1 mg; syrup 1 mg/5 mL
moa: H1 antihistamine and mast-cell stabiliser: stops itching quickly and prevents histamine release with regular use.
ind: Allergic conjunctivitis (eye drops); Prevention of mild asthma attacks in allergic children (oral, slow onset); Allergic rhinitis, urticaria (oral)
dose: Eye drops, ≥3 years: 1 drop in each affected eye twice daily, 8–12 hours apart | Oral, >3 years and adults: 1 mg twice daily with food; start at night with 0.5–1 mg for a few days | Oral, 6 months–3 years: 0.05 mg/kg twice daily | Prevention of asthma: allow 8–12 weeks for full effect
max: Adults oral 4 mg/day; eye drops 2 drops per eye daily
tox: Drowsiness, confusion, fast heart rate, low BP, seizures (children).
anti: No antidote. Activated charcoal early; supportive care; benzodiazepine for seizures.
ade: Drops — stinging, dry eye, red eye; Oral — drowsiness, dry mouth, increased appetite and weight; Irritability in children
sade: Seizures (oral, rare); Severe skin reactions (rare); Cystitis (rare)
ci: Hypersensitivity; Epilepsy (oral)
prec: Not a rescue medicine for an asthma attack; Do not stop asthma treatment when starting it; Remove contact lenses, wait 10–15 minutes; Oral — driving
preg: Oral: avoid if possible. Eye drops: may be used if needed. Oral: avoid in breastfeeding; drops are acceptable.
mon: Symptom control, sleepiness, weight in children
ix: Alcohol and sedatives — more drowsiness (oral); Oral antidiabetics — low platelets reported with metformin (oral); Other eye drops — leave 5 minutes
pearl: Parents should know the syrup needs weeks to work — it is prevention, not treatment of the attack.

@olopatadine
frm: Eye drops 0.1%, 0.2%, 0.7% (Patanol, Pataday, Opatanol); nasal spray 0.6%
moa: Selective H1 antihistamine and mast-cell stabiliser: relieves itching within minutes and keeps working for hours.
ind: Allergic conjunctivitis — itching, redness, tearing; Allergic rhinitis (nasal spray)
dose: Eye drops 0.1%, ≥3 years: 1 drop in each affected eye twice daily, 6–8 hours apart | Eye drops 0.2% or 0.7%: 1 drop once daily | Nasal spray 0.6%, ≥12 years: 2 sprays in each nostril twice daily | Nasal spray, 6–11 years: 1 spray in each nostril twice daily
max: Eye drops 0.1%: 2 drops per eye daily
tox: Local overdose is unlikely to cause harm.
anti: Rinse the eye with lukewarm water. Supportive care.
ade: Stinging or burning; Dry eye; Headache; Bitter taste; Blurred vision after the drop
sade: Hypersensitivity (rare); Keratitis (rare); Nasal ulcer or septal perforation (spray, rare)
ci: Hypersensitivity
prec: Remove contact lenses and wait 10–15 minutes; Not for contact-lens irritation; Do not wear lenses if the eye is red; Wait for vision to clear before driving
preg: Drops may be used if needed (limited data). Acceptable in breastfeeding with caution.
mon: Symptom relief; refer if pain, light sensitivity or reduced vision
ix: Other eye drops — leave 5 minutes, ointment last; Alcohol and sedatives — drowsiness (nasal spray)
pearl: Itching means allergy; pain, light sensitivity or loss of vision means refer — do not sell another drop.

@adapalene
frm: Gel and cream 0.1%, gel 0.3% (Differin); with benzoyl peroxide (Epiduo)
moa: Third-generation topical retinoid: binds RAR-β/γ → normalises follicular cell turnover, prevents comedones, mild anti-inflammatory effect.
ind: Mild to moderate acne — comedones, papules, pustules; Maintenance after acne clears
dose: Adults and children ≥12 years: thin layer on clean dry skin once daily at bedtime | First 2–4 weeks: every second or third night if irritated | Amount: a pea-sized amount for the whole face, not on single spots | Expected benefit: 8–12 weeks
max: Once daily
tox: Swallowed: like vitamin A excess. On skin: marked redness and peeling.
anti: No antidote. Stop, use a moisturiser.
ade: Dryness; Redness; Peeling; Burning or itching; Early flare of acne in the first weeks
sade: Severe irritant dermatitis; Allergic reaction (rare); Sunburn
ci: Hypersensitivity; Eczema, sunburn or broken skin on the area; Pregnancy (as a precaution)
prec: Daily sunscreen; Avoid eyes, lips, corners of the nose; Stop waxing on treated skin; Use a non-comedogenic moisturiser
preg: Avoid in pregnancy (stop if pregnancy occurs). Breastfeeding: may be used, not on the chest.
mon: Irritation, response after 8–12 weeks
ix: Other peeling products (salicylic acid, sulfur, alcohol toners) — irritation; Other topical or oral retinoids — avoid
pearl: The skin often looks worse before it looks better: tell the patient, or the tube stops at week two.

@hydroquinone
frm: Cream 2%, 4% (Eldoquin, Lustra); with tretinoin and a steroid (Tri-Luma type creams)
moa: Inhibits tyrosinase → less melanin made in the skin; the effect is reversible.
ind: Melasma; Freckles and age spots; Dark marks after acne or inflammation
dose: Adults and ≥12 years: thin layer on dark areas twice daily, morning and bedtime, with sunscreen by day | No response after 2 months: stop | Course: usually up to 3–4 months, then a break | Test first: small area for 24 hours
max: 4% strength without specialist supervision; continuous use no longer than 3–5 months
tox: Swallowed: nausea, seizures, haemolysis (large amounts). Skin: irritation.
anti: No antidote. Medical assessment if swallowed.
ade: Redness, burning; Dryness; Contact dermatitis
sade: Ochronosis — blue-black darkening of the skin with long use; Severe allergic reaction, including to sulfites; Rebound darkening after stopping
ci: Hypersensitivity to hydroquinone or sulfites; Broken, sunburnt or eczematous skin; Children under 12 years
prec: Daily SPF 30–50 sunscreen, otherwise it fails; Avoid eyes, lips and large areas; Do not combine with benzoyl peroxide or peroxide — temporary dark stains; Beware of unlabelled whitening mixtures with strong steroids or mercury
preg: Avoid — high skin absorption (about 35–45%). Avoid in breastfeeding.
mon: Skin colour, irritation, duration of use
ix: Benzoyl peroxide and hydrogen peroxide — staining; Other peeling products — irritation
pearl: Melasma treatment is mostly sunscreen: without it the colour returns whatever the cream.

@ketoconazole
frm: Shampoo 1%, 2%; cream 2% (Nizoral); tablets 200 mg (restricted)
moa: Imidazole antifungal: inhibits ergosterol synthesis in the fungal membrane; also reduces Malassezia on the scalp. Orally it blocks CYP3A4 and cortisol synthesis.
ind: Dandruff and seborrhoeic dermatitis (shampoo, cream); Pityriasis versicolor (shampoo); Ringworm, athlete's foot, skin candidiasis (cream); Cushing's syndrome (oral, specialist)
dose: Shampoo, dandruff: twice weekly for 2–4 weeks, leave 3–5 minutes then rinse; then once every 1–2 weeks | Shampoo, pityriasis versicolor: once daily for up to 5 days | Cream: once or twice daily for 2–4 weeks, longer for the feet (up to 6 weeks) | Oral: only for serious systemic fungal infections when nothing else is suitable
max: Oral 400 mg/day (specialist)
tox: Topical: irritation. Oral: liver injury, adrenal suppression.
anti: No antidote. Supportive care.
ade: Skin burning, itching; Dry or oily hair; Change in hair texture
sade: Oral — severe liver injury, QT prolongation, adrenal suppression (boxed warning); Contact dermatitis
ci: Hypersensitivity; Oral — liver disease; Oral — with simvastatin, domperidone, ergot alkaloids and other CYP3A4 or QT drugs
prec: Avoid the eyes; Oral tablets should not be used for skin or nail infections; Taper a topical steroid when switching to the shampoo
preg: Topical use acceptable on small areas; avoid oral. Topical is compatible with breastfeeding (not on the breast).
mon: Oral: liver function before and weekly, ECG, cortisol
ix: Topical — no important interactions; Oral — statins, warfarin, midazolam, ciclosporin, rivaroxaban rise; Oral — antacids and PPIs reduce absorption
pearl: Most failures with the shampoo are contact time: count 3–5 minutes on the scalp before rinsing.
"""
AR = r"""
@vildagliptin-metformin
frm: أقراص 50/500 ملغ، 50/850 ملغ، 50/1000 ملغ (Galvus Met، Eucreas)
moa: الفيلداغلبتين بيثبط DPP-4، فبيزيد GLP-1 و GIP وبيطلع إنسولين حسب السكر؛ والميتفورمين بيقلل إنتاج السكر من الكبد وبيحسّن حساسية الإنسولين.
ind: السكري نوع 2 اللي مش مضبوط على الميتفورمين لحاله; مريض أصلاً بياخذ الدوائين لحال; إضافة على سلفونيل يوريا أو إنسولين
dose: البالغين: حبة مرتين يومياً، الصبح والمسا، مع الأكل أو بعده مباشرة | قوة البداية: على قد جرعة الميتفورمين الحالية | مع سلفونيل يوريا: فكّر تقلل جرعتها | eGFR 30–59: الميتفورمين الأقصى 1000–2000 ملغ يومياً والفيلداغلبتين 50 ملغ مرة يومياً إذا التصفية <50 (حبوب منفصلة) | eGFR <30: ممنوع | الكبد: ممنوع إذا ALT أو AST أكثر من 2.5 ضعف الطبيعي
max: فيلداغلبتين 100 ملغ يومياً وميتفورمين 2000 ملغ يومياً
tox: زيادة الميتفورمين: حماض لاكتيكي؛ زيادة الفيلداغلبتين: ألم عضل وتورم وارتفاع إنزيمات.
anti: لا يوجد ترياق. الغسيل بيشيل الميتفورمين وبيصلّح الحماض.
ade: غثيان وإسهال وألم بطن; قلة شهية وطعم معدني; دوخة وصداع; رجفة; نقص فيتامين B12 مع الاستعمال الطويل
sade: حماض لاكتيكي; التهاب كبد (نادر); التهاب بنكرياس حاد; فقاع جلدي (bullous pemphigoid); ألم مفاصل شديد; وذمة وعائية، خاصة مع مثبطات ACE
ci: eGFR أقل من 30; حالات حادة بتهدد الكلى: جفاف، التهاب شديد، صدمة; فشل قلب حاد أو غير مستقر، جلطة قلب قريبة; قصور كبدي; حماض استقلابي أو كيتوني; إدمان كحول; السكري نوع 1
prec: وظائف الكبد قبل البدء، وكل 3 شهور بأول سنة، وبعدها بشكل دوري; وقّفه للصبغة اليودية وقبل العمليات الكبيرة، وارجعله بعد 48 ساعة إذا الكلى مستقرة; تاريخ التهاب بنكرياس; كبار السن: افحص الكلى أكثر
preg: ما بينصح فيه؛ التحويل لإنسولين أو ميتفورمين لحاله حسب الطبيب. تجنّبه بالرضاعة.
mon: HbA1c، eGFR مرة بالسنة على الأقل، إنزيمات الكبد، فيتامين B12
ix: الصبغة اليودية: وقّف الميتفورمين; الكحول: حماض لاكتيكي; مثبطات ACE: وذمة وعائية; السلفونيل يوريا والإنسولين: هبوط سكر; الكورتيزون والثيازيدات: بيرفعوا السكر; مضادات الالتهاب: أذية كلى
pearl: فحص الكبد قبل أول حبة جزء من نشرة الفيلداغلبتين؛ باقي الغليبتينات ما بتحتاجه.

@sitagliptin-metformin
frm: أقراص 50/500 ملغ، 50/850 ملغ، 50/1000 ملغ؛ مديد الإطلاق 50/500، 50/1000، 100/1000 ملغ (Janumet، Janumet XR)
moa: السيتاغلبتين بيثبط DPP-4، فبتزيد الإنكريتينات وبيطلع إنسولين حسب السكر وبيقل الغلوكاغون؛ والميتفورمين بيقلل إنتاج السكر من الكبد.
ind: السكري نوع 2 مع الحمية والرياضة; بدل الحبتين المنفصلتين; إضافة على سلفونيل يوريا أو بيوغليتازون أو إنسولين
dose: البالغين: حبة مرتين يومياً مع الأكل | مديد الإطلاق: مرة يومياً مع وجبة المسا، وابلعها كاملة | eGFR 30–44: السيتاغلبتين الأقصى 50 ملغ يومياً والميتفورمين الأقصى 1000 ملغ يومياً | eGFR 30–45 ولسا ما بدأ العلاج: ما بينصح بالبدء | eGFR <30: ممنوع
max: سيتاغلبتين 100 ملغ يومياً وميتفورمين 2000 ملغ يومياً
tox: حماض لاكتيكي من زيادة الميتفورمين.
anti: لا يوجد ترياق. الغسيل للميتفورمين والحماض اللاكتيكي.
ade: غثيان وإسهال ونفخة; صداع; التهاب الجهاز التنفسي العلوي; طعم معدني; نقص فيتامين B12 مع الاستعمال الطويل
sade: حماض لاكتيكي (تحذير صندوقي); التهاب بنكرياس حاد; فشل القلب (حذر); ألم مفاصل شديد; فقاع جلدي (bullous pemphigoid); وذمة وعائية ومتلازمة ستيفنز جونسون
ci: eGFR أقل من 30; حماض استقلابي ومنه الكيتوني; فرط حساسية شديد للسيتاغلبتين أو الميتفورمين; فشل قلب حاد أو غير مستقر، صدمة
prec: وقّفه وقت الصبغة اليودية إذا eGFR 30–60 أو مرض كبد أو كحول أو فشل قلب; وقّفه قبل العمليات الكبيرة أو مع الجفاف; تاريخ التهاب بنكرياس; مع الإنسولين أو السلفونيل يوريا: قلل جرعتهم
preg: المعلومات قليلة؛ والإنسولين أفضل. تجنّبه بالرضاعة.
mon: HbA1c، eGFR مرة بالسنة على الأقل، فيتامين B12 كل 2–3 سنين، علامات التهاب البنكرياس
ix: الصبغة اليودية: وقّف الميتفورمين; الكحول: حماض لاكتيكي; السلفونيل يوريا والإنسولين: هبوط سكر; الديجوكسين: ارتفاع بسيط; التوبيرامات والأسيتازولاميد: حماض; مثبطات ACE: وذمة وعائية
pearl: ألم بطن شديد ومستمر وبيضرب عالظهر: وقّف الحبة وافحص البنكرياس.

@linagliptin-metformin
frm: أقراص 2.5/500 ملغ، 2.5/850 ملغ، 2.5/1000 ملغ (Jentadueto)
moa: الليناغلبتين بيثبط DPP-4 (وأغلبه بيطلع مع العصارة الصفراوية)، فبتزيد الإنكريتينات؛ والميتفورمين بيقلل إنتاج السكر من الكبد وبيحسّن حساسية الإنسولين.
ind: السكري نوع 2 مع الحمية والرياضة; بدل الحبتين المنفصلتين; إضافة على سلفونيل يوريا أو إنسولين أو مثبط SGLT2
dose: البالغين: حبة مرتين يومياً مع الأكل | البداية: 2.5 ملغ ليناغلبتين مع نفس جرعة الميتفورمين الحالية، مرتين يومياً | eGFR 30–44: الميتفورمين الأقصى 1000 ملغ يومياً؛ والليناغلبتين ما بيحتاج تعديل | eGFR <30: ممنوع (الليناغلبتين لحاله مسموح)
max: ليناغلبتين 5 ملغ يومياً وميتفورمين 2000 ملغ يومياً
tox: حماض لاكتيكي من زيادة الميتفورمين.
anti: لا يوجد ترياق. الغسيل بيشيل الميتفورمين، مش الليناغلبتين.
ade: إسهال وغثيان; رشح والتهاب حلق; قلة شهية; حكة; نقص فيتامين B12 مع الاستعمال الطويل
sade: حماض لاكتيكي (تحذير صندوقي); التهاب بنكرياس حاد; فقاع جلدي (bullous pemphigoid); ألم مفاصل شديد; وذمة وعائية وشرى
ci: eGFR أقل من 30; حماض استقلابي حاد أو مزمن; فرط الحساسية لليناغلبتين أو الميتفورمين; حالات حادة بتأثر على الكلى، صدمة
prec: وقّفه للصبغة اليودية وقبل العمليات الكبيرة; تاريخ التهاب بنكرياس; مع السلفونيل يوريا أو الإنسولين: هبوط سكر; الكحول; القصور الكبدي: تجنّبه
preg: المعلومات قليلة؛ والإنسولين أفضل. تجنّبه بالرضاعة.
mon: HbA1c، eGFR مرة بالسنة على الأقل، فيتامين B12
ix: الريفامبيسين والكاربامازيبين والفينيتوين: تأثير الليناغلبتين أقل; الصبغة اليودية: وقّف الميتفورمين; الكحول: حماض لاكتيكي; الإنسولين والسلفونيل يوريا: هبوط سكر; السيميتيدين: مستوى ميتفورمين أعلى
pearl: بهالتركيبة الميتفورمين هو اللي بيحدد حد الكلى، مش الليناغلبتين.

@dapagliflozin-metformin
frm: أقراص 5/850 ملغ، 5/1000 ملغ (Xigduo)؛ مديد الإطلاق 5/500، 5/1000، 10/500، 10/1000 ملغ (Xigduo XR)
moa: الداباغليفلوزين بيثبط SGLT2 بالكلية، فبينزل السكر مع البول ومعه إدرار بسيط ونزول وزن؛ والميتفورمين بيقلل إنتاج السكر من الكبد.
ind: السكري نوع 2 مع الحمية والرياضة; السكري نوع 2 مع فشل قلب أو مرض كلى مزمن (فائدة الداباغليفلوزين); بدل الحبتين المنفصلتين
dose: سريع الإطلاق: حبة مرتين يومياً مع الأكل | مديد الإطلاق: مرة يومياً الصبح مع الأكل، وابلعها كاملة | eGFR 30–44: ما بينصح بالبدء؛ وإذا المريض عليه من قبل، أعد التقييم (الميتفورمين الأقصى 1000 ملغ يومياً، والداباغليفلوزين تقريباً ما بينزّل السكر) | eGFR <30: ممنوع | العمليات: وقّفه قبلها بـ 3 أيام على الأقل
max: داباغليفلوزين 10 ملغ يومياً وميتفورمين 2000 ملغ يومياً
tox: حماض لاكتيكي (الميتفورمين)؛ جفاف ونزول ضغط (الداباغليفلوزين).
anti: لا يوجد ترياق. سوائل؛ وغسيل للميتفورمين.
ade: فطريات بالمنطقة التناسلية; التهاب مسالك; كثرة التبول; إسهال وغثيان; ألم ظهر
sade: حماض كيتوني، حتى والسكر قريب من الطبيعي; حماض لاكتيكي (تحذير صندوقي); غنغرينا فورنييه; التهاب مسالك شديد; جفاف وأذية كلوية
ci: eGFR أقل من 30 أو غسيل; حماض استقلابي أو كيتوني; السكري نوع 1; فرط الحساسية
prec: قاعدة يوم المرض: وقّفه مع الاستفراغ أو الإسهال أو الصيام الطويل; كبار السن واللي على مدرات العروة: جفاف; وقّفه للصبغة اليودية; نظافة المنطقة التناسلية; قلل جرعة الإنسولين أو السلفونيل يوريا
preg: ما بينصح فيه، خاصة بالثلث الثاني والثالث. تجنّبه بالرضاعة.
mon: HbA1c، eGFR، الضغط، الكيتون إذا المريض تعبان، فيتامين B12
ix: المدرات: جفاف; الإنسولين والسلفونيل يوريا: هبوط سكر; الصبغة اليودية: وقّف الميتفورمين; الكحول: حماض لاكتيكي وكيتوني; الليثيوم: ممكن ينزل مستواه
pearl: غثيان واستفراغ ونفس سريع عند مريض على غليفلوزين: افحص الكيتون حتى لو السكر 180.

@glimepiride-metformin
frm: أقراص 1/250 ملغ، 2/500 ملغ (Amaryl M)؛ 2/500 ملغ مديد الإطلاق (Amaryl M SR)
moa: الغليميبيريد بيسكّر قنوات KATP بخلايا بيتا فبيطلع إنسولين؛ والميتفورمين بيقلل إنتاج السكر من الكبد وبيحسّن حساسية الإنسولين.
ind: السكري نوع 2 اللي مش مضبوط على الميتفورمين أو السلفونيل يوريا لحاله; بدل الحبتين المنفصلتين
dose: البالغين: ابدأ بأقل جرعة فعالة، مرة أو مرتين يومياً مع الأكل | التعديل: كل أسبوع أو أسبوعين حسب قراءات السكر | إذا راحت الوجبة: لا تاخذ الجرعة | eGFR 30–44: لا تبدأ فيه؛ وإذا المريض عليه الميتفورمين الأقصى 1000 ملغ يومياً | eGFR <30: ممنوع
max: غليميبيريد 8 ملغ يومياً وميتفورمين 2000 ملغ يومياً
tox: هبوط سكر شديد وطويل (الغليميبيريد)؛ حماض لاكتيكي (الميتفورمين).
anti: سكر بالفم إذا واعي، دكستروز وريدي إذا لأ؛ octreotide لهبوط السكر المتكرر؛ غسيل للميتفورمين. مراقبة 24 ساعة على الأقل.
ade: هبوط سكر; زيادة وزن; غثيان وإسهال; دوخة; نقص فيتامين B12 مع الاستعمال الطويل
sade: هبوط سكر شديد; حماض لاكتيكي; فقر دم انحلالي مع نقص G6PD; أذية كبدية; نزول خلايا الدم (نادر)
ci: السكري نوع 1 والحماض الكيتوني; eGFR أقل من 30; قصور كبدي شديد; حساسية شديدة للسلفونيل يوريا أو السلفوناميدات; فشل قلب حاد، صدمة; الحمل
prec: كبار السن والوجبات غير المنتظمة والكحول: هبوط سكر; نقص G6PD; وقّفه للصبغة اليودية وقبل العمليات الكبيرة; السواقة
preg: ممنوع؛ استعمل الإنسولين. تجنّبه بالرضاعة.
mon: السكر، HbA1c، eGFR، فيتامين B12، علامات هبوط السكر
ix: الفلوكونازول والكلاريثرومايسين والكوتريموكسازول: هبوط سكر; حاصرات بيتا: بتخفي علامات الهبوط; الريفامبيسين: تأثير أقل; الكحول: هبوط سكر وحماض لاكتيكي; الكورتيزون والثيازيدات: بيرفعوا السكر
pearl: علّم المريض قاعدة 15-15 قبل أول جرعة: 15 غرام سكر سريع، وافحص بعد 15 دقيقة.

@candesartan-hctz
frm: أقراص 8/12.5 ملغ، 16/12.5 ملغ، 32/12.5 ملغ، 32/25 ملغ (Blopress Plus، Atacand Plus)
moa: الكانديسارتان بيحصر مستقبل AT1 (توسع أوعية وألدوستيرون أقل)؛ والهيدروكلوروثيازيد بيمنع رجوع NaCl بالنبيب البعيد. وتأثيرهم على البوتاسيوم بيعاكس بعضه.
ind: الضغط اللي مش مضبوط على دوا واحد; بدل الحبتين المنفصلتين
dose: البالغين: حبة مرة يومياً، بأي وقت، مع الأكل أو بدونه | التعديل: بعد 4 أسابيع | تصفية 30–80: ابدأ الكانديسارتان بجرعة قليلة وعدّله لحاله أول | تصفية <30: ممنوع | قصور كبدي خفيف أو متوسط: ابدأ كانديسارتان 4 ملغ لحاله
max: كانديسارتان 32 ملغ يومياً وهيدروكلوروثيازيد 25 ملغ يومياً
tox: نزول ضغط، دوخة، خسارة أملاح.
anti: لا يوجد ترياق. نيّم المريض، محلول ملحي وريدي، صحّح الأملاح؛ الكانديسارتان ما بينشال بالغسيل.
ade: دوخة; صداع; التهاب تنفسي; ارتفاع حمض البول والسكر; كثرة التبول
sade: وذمة وعائية; أذية كلوية حادة; ارتفاع أو نزول البوتاسيوم; نزول الصوديوم; قصر نظر حاد وجلوكوما مغلقة الزاوية (HCTZ); سرطان جلد غير ميلانيني مع استعمال HCTZ الطويل; تفاعلات جلدية شديدة
ci: الحمل، الثلث الثاني والثالث; تصفية <30 أو انقطاع البول; قصور كبدي شديد أو ركود صفراوي; الأليسكيرين مع السكري أو eGFR <60; حساسية سلفوناميد شديدة; نزول بوتاسيوم أو ارتفاع كالسيوم مش عم بيتصلح; النقرس
prec: الجفاف: صلّحه أول; تضيق شرياني الكلى; السكري: ممكن يرتفع السكر; واقي شمس; الذئبة الحمراء
preg: ممنوع، وقّفه أول ما ينعرف الحمل. تجنّبه بالرضاعة.
mon: الضغط، الكرياتينين والبوتاسيوم بعد 1–2 أسبوع، الصوديوم، حمض البول، السكر
ix: مكملات البوتاسيوم والسبيرونولاكتون: ارتفاع بوتاسيوم; مضادات الالتهاب: أذية كلوية وتأثير أقل; الليثيوم: سمية; مثبطات ACE والأليسكيرين: تجنّب; الديجوكسين: سمية إذا نزل البوتاسيوم; أدوية السكري: ممكن تحتاج جرعة أعلى
pearl: أي بقعة جديدة بالجلد ما بتطيب عند مريض على HCTZ من زمان بتستاهل فحص جلدية.

@amlodipine-olmesartan
frm: أقراص 5/20 ملغ، 5/40 ملغ، 10/20 ملغ، 10/40 ملغ (Sevikar، Azor)
moa: الأملوديبين بيرخي الشرايين بحصر قنوات الكالسيوم L؛ والأولميسارتان بيحصر مستقبل AT1، وكمان بيخفف تورم الرجلين اللي بيعمله الأملوديبين.
ind: الضغط اللي مش مضبوط على واحد من الدوائين; بدل الحبتين المنفصلتين
dose: البالغين: حبة مرة يومياً، مع الأكل أو بدونه | التعديل: بعد 1–2 أسبوع | تصفية 20–60: الأولميسارتان الأقصى 20 ملغ يومياً | تصفية <20: ما بينصح فيه | قصور كبدي متوسط: الأولميسارتان الأقصى 20 ملغ؛ والشديد ممنوع
max: أملوديبين 10 ملغ يومياً وأولميسارتان 40 ملغ يومياً
tox: توسع أوعية شديد، نزول ضغط، تسرع القلب.
anti: سوائل وريدية، غلوكونات الكالسيوم، رافعات ضغط؛ إنسولين بجرعة عالية لتسمم الأملوديبين الشديد (اختصاصي). ما بينشال بالغسيل.
ade: تورم الكاحل; دوخة; صداع; احمرار الوجه; خفقان
sade: وذمة وعائية; نزول ضغط شديد; أذية كلوية حادة; ارتفاع البوتاسيوم; اعتلال أمعاء متل السبرو (الأولميسارتان): إسهال مزمن ونزول وزن
ci: الحمل، الثلث الثاني والثالث; قصور كبدي شديد أو انسداد مراري; صدمة، تضيق أبهري شديد; الأليسكيرين مع السكري أو eGFR <60; فرط الحساسية للديهيدروبيريدين أو ARB
prec: الجفاف; تضيق شريان الكلى; فشل القلب; القصور الكبدي; إسهال مزمن: وقّف الأولميسارتان
preg: ممنوع، وقّفه أول ما ينعرف الحمل. تجنّبه بالرضاعة.
mon: الضغط، الكرياتينين، البوتاسيوم، تورم الرجلين، الوزن والبراز
ix: السيمفاستاتين: الأقصى 20 ملغ مع الأملوديبين; مثبطات CYP3A4 القوية: أملوديبين أعلى; مكملات البوتاسيوم والسبيرونولاكتون: ارتفاع بوتاسيوم; مضادات الالتهاب: أذية كلوية; الليثيوم: سمية; colesevelam: خذ الأولميسارتان قبله بـ 4 ساعات
pearl: إسهال مزمن بدون سبب على الأولميسارتان، حتى بعد سنين، ممكن يكون من الدوا: بدّله بـ ARB ثاني.

@hydrochlorothiazide-olmesartan
frm: أقراص 20/12.5 ملغ، 20/25 ملغ، 40/12.5 ملغ، 40/25 ملغ (Olmetec Plus، Benicar HCT)
moa: الأولميسارتان بيحصر مستقبل AT1؛ والهيدروكلوروثيازيد بيزيد خسارة الصوديوم والمي بالنبيب البعيد، فبينزل الضغط أكثر مع بعض.
ind: الضغط اللي مش مضبوط على الأولميسارتان أو الثيازيد لحاله; بدل الحبتين المنفصلتين
dose: البالغين: حبة مرة يومياً، مع الأكل أو بدونه | التعديل: بعد 2–4 أسابيع | تصفية 30–60: الأولميسارتان الأقصى 20 ملغ يومياً | تصفية <30: ممنوع | كبار السن: تأكد أول إنه ما في جفاف
max: أولميسارتان 40 ملغ يومياً وهيدروكلوروثيازيد 25 ملغ يومياً
tox: نزول ضغط، جفاف، نزول الصوديوم والبوتاسيوم.
anti: لا يوجد ترياق. نيّم المريض، محلول ملحي وريدي، صحّح الأملاح.
ade: دوخة; صداع; تعب; ارتفاع حمض البول والدهون; غثيان
sade: وذمة وعائية; أذية كلوية حادة; نزول الصوديوم; ارتفاع أو نزول البوتاسيوم; اعتلال أمعاء متل السبرو (الأولميسارتان); قصر نظر حاد وجلوكوما مغلقة الزاوية (HCTZ); سرطان جلد غير ميلانيني مع استعمال HCTZ الطويل
ci: الحمل، الثلث الثاني والثالث; تصفية <30 أو انقطاع البول; قصور كبدي شديد أو انسداد مراري; الأليسكيرين مع السكري أو eGFR <60; حساسية سلفوناميد شديدة; نزول بوتاسيوم أو صوديوم أو ارتفاع كالسيوم مش عم بيتصلح
prec: الجفاف; تضيق شريان الكلى; النقرس والسكري; واقي شمس; إسهال مزمن: وقّفه
preg: ممنوع، وقّفه أول ما ينعرف الحمل. تجنّبه بالرضاعة.
mon: الضغط، الكرياتينين، البوتاسيوم، الصوديوم، حمض البول، السكر
ix: مكملات البوتاسيوم والسبيرونولاكتون: ارتفاع بوتاسيوم; مضادات الالتهاب: أذية كلوية وتأثير أقل; الليثيوم: سمية; الديجوكسين: سمية إذا نزل البوتاسيوم; الكوليستيرامين: امتصاص HCTZ أقل; مثبطات ACE: تجنّب
pearl: خذه الصبح عشان المدر ما يصحّي المريض بالليل.

@letrozole
frm: أقراص 2.5 ملغ (Femara)
moa: مثبط أروماتاز غير ستيرويدي: بيمنع تحويل الأندروجين لإستروجين، فبينزل الإستروجين أكثر من 95% بعد انقطاع الدورة؛ وبتنشيط الإباضة هالنزول بيرفع FSH.
ind: سرطان الثدي الحساس للهرمونات بعد انقطاع الدورة (مبكر أو متقدم); علاج ممتد بعد التاموكسيفين; تنشيط الإباضة بتكيس المبايض (خارج النشرة، وأول خيار بالإرشادات)
dose: سرطان الثدي: 2.5 ملغ مرة يومياً، مع الأكل أو بدونه، عادة 5 سنين | تنشيط الإباضة (خارج النشرة): 2.5 ملغ يومياً لمدة 5 أيام من اليوم 3–5 بالدورة؛ وممكن ترتفع لـ 5 بعدين 7.5 ملغ | قصور كبدي شديد (تشمع): 2.5 ملغ يوم آه ويوم لأ | قصور كلوي (تصفية ≥10): بدون تعديل
max: 2.5 ملغ يومياً بالسرطان؛ 7.5 ملغ يومياً لـ 5 أيام بتنشيط الإباضة
tox: المعلومات قليلة؛ غثيان ودوخة.
anti: لا يوجد ترياق. علاج داعم.
ade: هبات سخونة وتعرق; ألم مفاصل وعضلات; تعب; صداع ودوخة; ارتفاع الكوليسترول; غثيان
sade: هشاشة عظام وكسور; جلطة قلب ودماغ (قليل); جلطات (نادرة); تمزق وتر (نادر); التهاب كبد (نادر)
ci: الحمل; الرضاعة; النساء قبل انقطاع الدورة بعلاج السرطان (بدون تثبيط المبيض); فرط الحساسية
prec: كثافة العظم قبل البدء وكل 1–2 سنة; كالسيوم وفيتامين D; كوليسترول عالي; السواقة إذا في دوخة; تأكد من انقطاع الدورة قبل استعماله للسرطان
preg: ممنوع. بتنشيط الإباضة بينوخذ قبل الحمل: اعملي فحص حمل قبل كل دورة علاج. ممنوع الرضاعة.
mon: كثافة العظم، الدهون، ألم المفاصل، وظائف الكبد
ix: التاموكسيفين: بينزّل مستوى الليتروزول، لا تجمعهم; الإستروجين والهرمونات البديلة: بتلغي التأثير; محفزات CYP3A4 أو CYP2A6 القوية: مستوى أقل
pearl: ألم المفاصل أكثر سبب بيخلي المريضة توقفه؛ الرياضة ومسكن بسيط أو التبديل لمثبط أروماتاز ثاني غالباً بيخليها تكمل.

@anastrozole
frm: أقراص 1 ملغ (Arimidex)
moa: مثبط أروماتاز غير ستيرويدي: بينزّل الإستروجين بعد انقطاع الدورة، فبتروح إشارة النمو عن سرطان الثدي الحساس للهرمونات.
ind: سرطان الثدي المبكر الحساس للهرمونات بعد انقطاع الدورة; سرطان الثدي المتقدم بعد انقطاع الدورة; الوقاية عند النساء عاليات الخطورة بعد انقطاع الدورة
dose: البالغين: 1 ملغ مرة يومياً، مع الأكل أو بدونه، عادة 5 سنين | قصور كلوي: بدون تعديل (حذر إذا شديد) | قصور كبدي خفيف أو متوسط: بدون تعديل
max: 1 ملغ يومياً
tox: جرعات لحد 60 ملغ مرة وحدة كانت محتملة.
anti: لا يوجد ترياق. علاج داعم؛ والغسيل ممكن يفيد.
ade: هبات سخونة; ألم وتيبس مفاصل; تعب; صداع; غثيان; خفة شعر; طفح
sade: هشاشة عظام وكسور; أحداث نقص تروية قلبية عند مريضات القلب; تفاعلات جلدية شديدة (نادرة); التهاب كبد (نادر); متلازمة النفق الرسغي
ci: الحمل; الرضاعة; فرط الحساسية; النساء قبل انقطاع الدورة بدون تثبيط المبيض
prec: كثافة العظم قبل البدء وأثناء العلاج; مرض شرايين القلب; كوليسترول عالي; كالسيوم وفيتامين D
preg: ممنوع. ممنوع الرضاعة.
mon: كثافة العظم، الدهون، أعراض المفاصل، وظائف الكبد
ix: التاموكسيفين: بينزّل مستواه، لا تجمعهم; الإستروجين: بيلغي التأثير
pearl: مش لوحدة لسا بتيجيها الدورة: مثبطات الأروماتاز لحالها ممكن تنشّط المبيض.

@tamoxifen
frm: أقراص 10 ملغ، 20 ملغ (Nolvadex)
moa: معدّل انتقائي لمستقبل الإستروجين: بيحصره بالثدي، بس بيشتغل متله بالعظم والرحم. بيتنشط لـ endoxifen عن طريق CYP2D6.
ind: سرطان الثدي الحساس للهرمونات، قبل أو بعد انقطاع الدورة وعند الرجال; تقليل الخطر عند النساء عاليات الخطورة; سرطان القنوات الموضعي (DCIS) بعد الجراحة; تثدي الرجال المؤلم والعقم (خارج النشرة)
dose: سرطان الثدي: 20 ملغ مرة يومياً لمدة 5–10 سنين | الحالات المتقدمة: 20–40 ملغ يومياً (قسّم الجرعة فوق 20 ملغ) | تقليل الخطر: 20 ملغ يومياً لمدة 5 سنين، أو 5 ملغ يومياً لحالات مختارة | قصور كلوي أو كبدي: ما في تعديل ثابت؛ وحذر مع أمراض الكبد
max: 40 ملغ يومياً
tox: إطالة QT، رجفة، مشية غير ثابتة، دوخة (جرعات عالية كثير).
anti: لا يوجد ترياق. علاج داعم؛ مراقبة التخطيط.
ade: هبات سخونة; إفرازات أو جفاف مهبلي; عدم انتظام الدورة; غثيان; تشنج بالرجلين; تغير مزاج
sade: سرطان بطانة الرحم (تحذير صندوقي عند استعماله للوقاية); جلطة وريد ورئة ودماغ; مي بيضا وتغيرات بالشبكية; كبد دهني والتهاب كبد; توهج الورم مع ارتفاع كالسيوم عند انتشار العظم
ci: تاريخ جلطة وريد أو رئة (عند استعماله للوقاية); علاج بالوارفارين عند استعماله للوقاية; الحمل; الرضاعة; فرط الحساسية
prec: أي نزيف مهبلي غير طبيعي: لازم ينفحص; وقّفه قبل قلة الحركة الطويلة أو العمليات الكبيرة حسب الطبيب; فحص عيون; ضعيفين استقلاب CYP2D6; القصور الكبدي
preg: ممنوع؛ منع حمل غير هرموني أثناء العلاج و2–9 شهور على الأقل بعده (حسب النشرة). ممنوع الرضاعة.
mon: الأعراض النسائية، علامات الجلطة، وظائف الكبد، العيون، الدهون
ix: الباروكسيتين والفلوكسيتين والبوبروبيون: بيمنعوا تنشيطه، تجنّبهم; الوارفارين: نزيف، تجنّبه أو راقب عن قرب; مثبطات الأروماتاز: لا تجمعهم; الريفامبيسين: مستوى أقل; الأدوية اللي بتطوّل QT: حذر
pearl: لهبات السخونة أو الاكتئاب مع التاموكسيفين اختار فينلافاكسين أو سيتالوبرام، مش باروكسيتين ولا فلوكسيتين.

@ketotifen
frm: قطرة عيون 0.025% (Zaditen، Zaditor)؛ أقراص 1 ملغ؛ شراب 1 ملغ/5 مل
moa: مضاد هيستامين H1 ومثبت للخلايا البدينة: بيوقف الحكة بسرعة، ومع الاستعمال المنتظم بيمنع إفراز الهيستامين.
ind: التهاب الملتحمة التحسسي (القطرة); الوقاية من نوبات الربو الخفيفة عند الأطفال التحسسيين (فموي، ومفعوله بطيء); التهاب الأنف التحسسي والشرى (فموي)
dose: القطرة، ≥3 سنين: نقطة بكل عين مصابة مرتين يومياً، وبينهم 8–12 ساعة | الفموي، >3 سنين والبالغين: 1 ملغ مرتين يومياً مع الأكل؛ وابدأ بالليل بـ 0.5–1 ملغ لكم يوم | الفموي، 6 شهور–3 سنين: 0.05 ملغ/كغ مرتين يومياً | الوقاية من الربو: استنى 8–12 أسبوع للمفعول الكامل
max: البالغين فموي 4 ملغ يومياً؛ والقطرة نقطتين لكل عين باليوم
tox: نعاس، تشوش، تسرع القلب، نزول ضغط، تشنجات (الأطفال).
anti: لا يوجد ترياق. فحم نشط بكير؛ علاج داعم؛ بنزوديازيبين للتشنج.
ade: القطرة: لسعة، جفاف واحمرار العين; الفموي: نعاس، جفاف فم، زيادة شهية ووزن; عصبية عند الأطفال
sade: تشنجات (فموي، نادرة); تفاعلات جلدية شديدة (نادرة); التهاب مثانة (نادر)
ci: فرط الحساسية; الصرع (الفموي)
prec: مش دوا إسعاف لنوبة الربو; لا توقف علاج الربو لما تبدأ فيه; شيل العدسات اللاصقة واستنى 10–15 دقيقة; الفموي: السواقة
preg: الفموي: تجنّبه إذا ممكن. القطرة: ممكن إذا لزم. الفموي: تجنّبه بالرضاعة؛ والقطرة مقبولة.
mon: ضبط الأعراض، النعاس، الوزن عند الأطفال
ix: الكحول والمهدئات: نعاس أكثر (الفموي); أدوية السكري الفموية: انذكر نقص صفائح مع الميتفورمين (الفموي); قطرات عيون ثانية: افصل 5 دقايق
pearl: الأهل لازم يعرفوا إن الشراب بده أسابيع ليشتغل؛ هو وقاية، مش علاج للنوبة.

@olopatadine
frm: قطرة عيون 0.1%، 0.2%، 0.7% (Patanol، Pataday، Opatanol)؛ بخاخ أنف 0.6%
moa: مضاد هيستامين H1 انتقائي ومثبت للخلايا البدينة: بيخفف الحكة بدقايق وبيضل يشتغل ساعات.
ind: التهاب الملتحمة التحسسي: حكة، احمرار، دموع; التهاب الأنف التحسسي (بخاخ الأنف)
dose: قطرة 0.1%، ≥3 سنين: نقطة بكل عين مصابة مرتين يومياً، وبينهم 6–8 ساعات | قطرة 0.2% أو 0.7%: نقطة مرة يومياً | بخاخ أنف 0.6%، ≥12 سنة: بختين بكل فتحة مرتين يومياً | بخاخ أنف، 6–11 سنة: بخة بكل فتحة مرتين يومياً
max: قطرة 0.1%: نقطتين لكل عين باليوم
tox: الجرعة الزايدة الموضعية صعب تعمل ضرر.
anti: اغسل العين بمي فاترة. علاج داعم.
ade: لسعة أو حرقة; جفاف عين; صداع; طعم مر; غباش بعد القطرة
sade: فرط حساسية (نادر); التهاب قرنية (نادر); تقرح أو ثقب حاجز الأنف (البخاخ، نادر)
ci: فرط الحساسية
prec: شيل العدسات اللاصقة واستنى 10–15 دقيقة; مش لتهيج العدسات; لا تلبس العدسات والعين حمرا; استنى يروح الغباش قبل السواقة
preg: القطرة ممكن إذا لزم (المعلومات قليلة). مقبولة بالرضاعة بحذر.
mon: تحسن الأعراض؛ وحوّل للطبيب إذا في ألم أو حساسية للضو أو ضعف نظر
ix: قطرات عيون ثانية: افصل 5 دقايق، والمرهم آخر إشي; الكحول والمهدئات: نعاس (بخاخ الأنف)
pearl: الحكة يعني حساسية؛ الألم أو الانزعاج من الضو أو ضعف النظر يعني تحويل للطبيب، مش قطرة ثانية.

@adapalene
frm: جل وكريم 0.1%، جل 0.3% (Differin)؛ مع بنزويل بيروكسايد (Epiduo)
moa: ريتينويد موضعي جيل ثالث: بيرتبط بـ RAR-β/γ، فبينظّم تجدد خلايا الجريب وبيمنع الرؤوس السودا، ومعه تأثير خفيف مضاد للالتهاب.
ind: حب الشباب الخفيف للمتوسط: رؤوس سودا وبيضا، حبوب، بثور; المحافظة بعد ما يروح الحب
dose: البالغين والأطفال ≥12 سنة: طبقة رقيقة على جلد نظيف وناشف مرة يومياً قبل النوم | أول 2–4 أسابيع: كل ليلتين أو ثلاث إذا في تهيج | الكمية: قد حبة البازيلا لكل الوجه، مش على الحبة لحالها | متى بيبين المفعول: 8–12 أسبوع
max: مرة يومياً
tox: إذا انبلع: متل زيادة فيتامين A. على الجلد: احمرار وتقشير شديد.
anti: لا يوجد ترياق. وقّفه واستعمل مرطب.
ade: جفاف; احمرار; تقشير; حرقة أو حكة; زيادة الحب بأول أسابيع
sade: التهاب جلد تهيجي شديد; تفاعل تحسسي (نادر); حرق شمس
ci: فرط الحساسية; إكزيما أو حرق شمس أو جلد مجروح بالمكان; الحمل (احتياطاً)
prec: واقي شمس كل يوم; تجنّب العيون والشفايف وزوايا الأنف; لا تعمل واكس على الجلد المعالج; استعمل مرطب ما بيسكّر المسام
preg: تجنّبه بالحمل (وقّفه إذا صار حمل). الرضاعة: ممكن، بس مش على الصدر.
mon: التهيج، والاستجابة بعد 8–12 أسبوع
ix: مستحضرات التقشير الثانية (حمض الساليسيليك، الكبريت، تونر بالكحول): تهيج; ريتينويد موضعي أو فموي ثاني: تجنّب
pearl: الجلد غالباً بيبين أسوأ قبل ما يتحسن: احكي للمريض، وإلا بيوقف الأنبوبة بالأسبوع الثاني.

@hydroquinone
frm: كريم 2%، 4% (Eldoquin، Lustra)؛ مع تريتينوين وكورتيزون (متل Tri-Luma)
moa: بيثبط إنزيم التيروزيناز، فبيقل تصنيع الميلانين بالجلد؛ وتأثيره بيرجع بعد الإيقاف.
ind: الكلف; النمش وبقع العمر; البقع الغامقة بعد الحب أو الالتهاب
dose: البالغين و ≥12 سنة: طبقة رقيقة على المناطق الغامقة مرتين يومياً، الصبح وقبل النوم، مع واقي شمس بالنهار | إذا ما في استجابة بعد شهرين: وقّفه | الكورس: عادة لحد 3–4 شهور، بعدين استراحة | جرّبه أول: على منطقة صغيرة لمدة 24 ساعة
max: تركيز 4% بدون إشراف اختصاصي؛ والاستعمال المتواصل مش أكثر من 3–5 شهور
tox: إذا انبلع: غثيان، تشنجات، تكسر دم (كميات كبيرة). الجلد: تهيج.
anti: لا يوجد ترياق. تقييم طبي إذا انبلع.
ade: احمرار وحرقة; جفاف; التهاب جلد تماسي
sade: التمغّر (ochronosis): اسوداد مزرق بالجلد مع الاستعمال الطويل; تفاعل تحسسي شديد، ومنه للكبريتيت; رجوع التصبغ أغمق بعد الإيقاف
ci: فرط الحساسية للهيدروكينون أو الكبريتيت; جلد مجروح أو محروق من الشمس أو فيه إكزيما; الأطفال تحت 12 سنة
prec: واقي شمس SPF 30–50 كل يوم، وبدونه ما بينفع; تجنّب العيون والشفايف والمساحات الكبيرة; لا تستعمله مع بنزويل بيروكسايد أو بيروكسيد: بيعمل بقع غامقة مؤقتة; انتبه من خلطات التبييض بدون نشرة، فيها كورتيزون قوي أو زئبق
preg: تجنّبه، امتصاصه من الجلد عالي (حوالي 35–45%). تجنّبه بالرضاعة.
mon: لون الجلد، التهيج، مدة الاستعمال
ix: بنزويل بيروكسايد وبيروكسيد الهيدروجين: تصبغ; مستحضرات التقشير الثانية: تهيج
pearl: علاج الكلف أغلبه واقي شمس: بدونه اللون بيرجع شو ما كان الكريم.

@ketoconazole
frm: شامبو 1%، 2%؛ كريم 2% (Nizoral)؛ أقراص 200 ملغ (استعمالها محدود)
moa: مضاد فطريات من الإيميدازول: بيثبط تصنيع الإرغوستيرول بغشاء الفطر؛ وبيقلل الملاسيزيا بفروة الراس. بالفم بيثبط CYP3A4 وتصنيع الكورتيزول.
ind: القشرة والتهاب الجلد الدهني (شامبو، كريم); النخالية المبرقشة (شامبو); السعفة وفطريات القدم وكانديدا الجلد (كريم); متلازمة كوشينغ (فموي، اختصاصي)
dose: الشامبو للقشرة: مرتين بالأسبوع لمدة 2–4 أسابيع، اتركه 3–5 دقايق واشطفه؛ بعدين مرة كل أسبوع أو أسبوعين | الشامبو للنخالية المبرقشة: مرة يومياً لحد 5 أيام | الكريم: مرة أو مرتين يومياً لمدة 2–4 أسابيع، والقدم أطول (لحد 6 أسابيع) | الفموي: بس للفطريات الجهازية الخطيرة لما ما في بديل مناسب
max: الفموي 400 ملغ يومياً (اختصاصي)
tox: الموضعي: تهيج. الفموي: أذية كبد وتثبيط الكظر.
anti: لا يوجد ترياق. علاج داعم.
ade: حرقة وحكة بالجلد; شعر ناشف أو دهني; تغير ملمس الشعر
sade: الفموي: أذية كبد شديدة، إطالة QT، تثبيط الكظر (تحذير صندوقي); التهاب جلد تماسي
ci: فرط الحساسية; الفموي: أمراض الكبد; الفموي: مع السيمفاستاتين والدومبيريدون وقلويدات الإرغوت وباقي أدوية CYP3A4 أو QT
prec: تجنّب العيون; الحبوب ما لازم تنستعمل لفطريات الجلد أو الأظافر; خفف الكورتيزون الموضعي تدريجياً لما تحوّل للشامبو
preg: الموضعي مقبول على مساحات صغيرة؛ وتجنّب الفموي. الموضعي مسموح بالرضاعة (مش على الصدر).
mon: الفموي: وظائف الكبد قبل البدء وكل أسبوع، التخطيط، الكورتيزول
ix: الموضعي: ما في تداخلات مهمة; الفموي: بيرتفع الستاتين والوارفارين والميدازولام والسيكلوسبورين والريفاروكسابان; الفموي: مضادات الحموضة ومثبطات المضخة بيقللوا الامتصاص
pearl: أكثر سبب لفشل الشامبو هو وقت التلامس: عدّ 3–5 دقايق على الفروة قبل الشطف.
"""
