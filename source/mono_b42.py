# Batch 42 – naloxone, lithium, ivermectin, cisplatin, dexmedetomidine, remifentanil, atomoxetine, medroxyprogesterone, dutasteride, eplerenone, lercanidipine, ketorolac, pethidine, lidocaine+adrenaline, lincomycin, calcium folinate
EN = r"""
@naloxone
frm: Injection 0.4 mg/mL, 1 mg/mL; nasal spray 4 mg (Narcan)
moa: Competitive antagonist at opioid receptors (affinity μ > κ, δ) without agonist activity → displaces the agonist and reverses respiratory depression, sedation and miosis within 1–2 minutes IV. Its half-life (30–80 minutes) is shorter than that of most opioids, hence the risk of renarcotisation. Extensive first-pass metabolism, so oral bioavailability is negligible.
ind: Opioid overdose with slow or absent breathing; Reversing opioid effect after anaesthesia; Suspected opioid cause in an unconscious patient
dose: Overdose, adults: 0.4–2 mg IV, repeat every 2–3 minutes; no response after 10 mg — look for another cause | Opioid-dependent patient: start with 0.04–0.1 mg and increase, to avoid sudden withdrawal | After anaesthesia: 0.1–0.2 mg IV every 2–3 minutes until breathing is adequate | Children, overdose: 0.01 mg/kg IV, then 0.1 mg/kg if no response | Infusion: 2 mg in 500 mL (4 mcg/mL), rate by response | Nasal: 1 spray (4 mg) in one nostril, repeat every 2–3 minutes in the other nostril
max: Question the diagnosis if there is no response after 10 mg in total
tox: Little toxicity by itself; sudden reversal causes withdrawal, high blood pressure and arrhythmia.
anti: No antidote needed. Supportive care.
ade: Nausea and vomiting; Sweating; Tremor; Fast heart rate; Return of pain
sade: Acute opioid withdrawal; Pulmonary oedema; Arrhythmia and cardiac arrest (rapid reversal after surgery); Seizures; Return of respiratory depression when it wears off
ci: Hypersensitivity
prec: Watch the patient for hours — it lasts 30–90 minutes, less than many opioids; Heart disease; Opioid dependence, including newborns of dependent mothers; Buprenorphine needs higher doses; Support breathing first, naloxone second
preg: Give when needed for a life-threatening overdose. Compatible with breastfeeding.
mon: Breathing rate, oxygen saturation, level of consciousness, BP and ECG, for at least 2 hours after the last dose
ix: Opioids — effect reversed; Buprenorphine and tramadol — only partial reversal
pearl: Titrate to respiratory rate and oxygenation, not to full arousal: 0.04–0.1 mg increments in opioid-dependent patients avoid precipitated withdrawal. Observe for renarcotisation, especially with long-acting opioids.

@lithium
frm: Lithium carbonate tablets and capsules 300 mg; prolonged-release 400 mg, 450 mg (Priadel, Camcolit)
moa: Monovalent cation, mechanism not fully established: inhibits inositol monophosphatase (inositol depletion → ↓ Gq/phosphoinositide signalling) and glycogen synthase kinase-3β, with ↓ dopaminergic and glutamatergic and ↑ GABAergic transmission. Not metabolised; reabsorbed with sodium in the proximal tubule, so sodium or volume depletion raises its level.
ind: Acute mania; Long-term prevention in bipolar disorder; Add-on in resistant depression (off-label)
dose: Adults, start: 300 mg three times daily, then adjust by blood level | Acute mania: aim for 0.8–1.2 mmol/L | Maintenance: aim for 0.6–1 mmol/L | Elderly or eGFR 30–89: start low and go up slowly | eGFR <30: avoid | Blood sample: 12 hours after the last dose, first level after 3–7 days
max: Set by the blood level, not the dose; toxicity starts at about 1.5 mmol/L
tox: Coarse tremor, vomiting, diarrhoea, unsteady gait, slurred speech, confusion, seizures, coma.
anti: No antidote. Stop it, give IV saline, whole-bowel irrigation for prolonged-release tablets; haemodialysis for severe toxicity. Activated charcoal does not bind it.
ade: Fine hand tremor; Thirst and passing much urine; Weight gain; Nausea and loose stools; Metallic taste; Acne or psoriasis worsening
sade: Lithium toxicity (boxed warning); Nephrogenic diabetes insipidus and chronic kidney disease; Hypothyroidism; High calcium from hyperparathyroidism; Bradycardia and sinus-node disease; Serotonin syndrome
ci: Severe renal impairment; Severe heart disease or Brugada syndrome; Severe dehydration or low sodium; Untreated hypothyroidism; Hypersensitivity
prec: Keep salt and fluid intake steady; Stop during vomiting, diarrhoea or fever and call the doctor; Do not switch brands without a new level; Elderly; Before surgery — tell the anaesthetist
preg: Raises the risk of heart defects in the first trimester; specialist decision. Usually avoid breastfeeding.
mon: Level weekly until stable then every 3–6 months; creatinine, TSH, calcium and weight every 6 months; ECG over 40 years
ix: ACE inhibitors, ARBs and thiazides — toxic levels; NSAIDs — toxic levels, paracetamol is safer; SSRIs and triptans — serotonin syndrome; Antipsychotics — neurotoxicity; Theophylline and high salt intake — lower the level
pearl: Three factors precipitate toxicity: volume depletion, abrupt sodium restriction, and drugs that reduce lithium clearance (NSAIDs, thiazides, ACE inhibitors, ARBs). Take the level 12 hours after the last dose.

@ivermectin
frm: Tablets 3 mg, 6 mg (Stromectol); cream 1% (Soolantra); lotion 0.5%
moa: Macrocyclic lactone: binds glutamate-gated chloride channels in invertebrate nerve and muscle cells → ↑ Cl⁻ permeability → hyperpolarisation → paralysis and death of the parasite. Selective toxicity: mammals lack these channels, and P-glycoprotein limits entry into the CNS.
ind: Scabies, including crusted scabies; Strongyloidiasis; River blindness (onchocerciasis); Head lice not responding to other treatment; Rosacea (cream)
dose: Scabies: 200 mcg/kg once, repeat after 7–14 days | Crusted scabies: 200 mcg/kg on days 1, 2, 8, 9 and 15, with permethrin cream (add days 22 and 29 if severe) | Strongyloidiasis: 200 mcg/kg once (1–2 days) | River blindness: 150 mcg/kg once, repeat every 3–12 months | Rosacea: thin layer of cream once daily | Administration: with food for scabies; on an empty stomach for strongyloidiasis | Under 15 kg: not recommended by mouth
max: Usually 200 mcg/kg per dose (400 mcg/kg in special regimens)
tox: Vomiting, drowsiness, unsteady gait, wide pupils, low blood pressure, coma.
anti: No antidote. Supportive care; activated charcoal early.
ade: Dizziness; Nausea and diarrhoea; Itching, often worse for a few days as mites die; Fatigue; Headache
sade: Mazzotti reaction in river blindness — fever, rash, swollen glands, low BP; Encephalopathy with heavy Loa loa infection; Severe skin reactions (rare); Hepatitis (rare)
ci: Hypersensitivity
prec: Treat all household contacts on the same day; Wash clothes and bedding at 60 °C or seal them for 3 days; Travel to Loa loa areas — test first; Severe asthma; Immunosuppression — repeated courses
preg: Avoid in pregnancy; permethrin is preferred for scabies. Breastfeeding: low levels, preferably after the baby is one week old.
mon: Skin check after 2–4 weeks, stool tests in strongyloidiasis
ix: Warfarin — INR may rise; Strong P-glycoprotein or CYP3A4 inhibitors — higher level; Alcohol — more side effects
pearl: Itching can last 2–4 weeks after a successful scabies treatment: it is not a reason for extra tablets.

@cisplatin
frm: Injection 1 mg/mL (10 mg, 50 mg, 100 mg vials)
moa: Platinum coordination compound: aquated inside the cell, then forms covalent cross-links at N7 of guanine (mainly 1,2-intrastrand) → blocks replication and transcription → apoptosis. Cell-cycle non-specific. Uptake into proximal tubular cells (OCT2) explains its nephrotoxicity.
ind: Testicular and ovarian cancer; Bladder cancer; Lung cancer; Head and neck and cervical cancer, with radiotherapy; Stomach and oesophageal cancer
dose: Typical (IV): 50–100 mg/m² once every 3–4 weeks, or 20 mg/m² daily for 5 days, by protocol | With radiotherapy: 40 mg/m² weekly, or 100 mg/m² every 3 weeks | Hydration: 1–2 litres of saline before and after, with potassium and magnesium | CrCl 45–59: reduce, for example to 75% | CrCl <45: avoid, consider carboplatin | Vomiting prevention: 5-HT3 blocker + NK1 blocker + dexamethasone (with or without olanzapine)
max: Doses above 100 mg/m² per cycle need a double check with the prescriber
tox: Kidney failure, deafness, severe vomiting, marrow suppression, neuropathy.
anti: No proven antidote. Vigorous hydration; sodium thiosulfate; plasma exchange (dialysis removes little after the first hours).
ade: Severe nausea and vomiting, early and delayed; Ringing in the ears; Tingling in hands and feet; Low magnesium and potassium; Tiredness; Low blood counts
sade: Kidney injury; Permanent hearing loss; Peripheral neuropathy; Marrow suppression; Anaphylaxis; Blood clots
ci: Severe renal impairment; Pre-existing hearing loss; Allergy to platinum compounds; Severe marrow suppression; Breastfeeding
prec: Do not confuse with carboplatin — doses are very different; Never use aluminium needles or sets; Keep urine output above 100 mL/hour; Hearing test before starting; High-alert cytotoxic handling
preg: Contraindicated unless life-saving; contraception during treatment and after it (women 14 months, men 11 months). Do not breastfeed.
mon: Creatinine, magnesium, potassium and CBC before each cycle; hearing; weight and urine output
ix: Aminoglycosides, amphotericin B, NSAIDs and contrast — kidney injury; Loop diuretics — hearing loss; Phenytoin — lower phenytoin level; Paclitaxel — give paclitaxel first; Live vaccines — avoid
pearl: The kidneys lose magnesium for weeks after cisplatin. Low potassium that will not correct? Replace the magnesium first.

@dexmedetomidine
frm: Concentrate 200 mcg/2 mL; ready-to-use 4 mcg/mL (Precedex)
moa: Highly selective α2-adrenoceptor agonist: α2A activation in the locus coeruleus → ↓ noradrenaline release → sedation resembling non-REM sleep, with spinal analgesia and an opioid-sparing effect. Central sympatholysis causes bradycardia and hypotension; a rapid bolus causes transient hypertension through peripheral α2B vasoconstriction. Minimal respiratory depression.
ind: Sedation of ventilated patients in ICU; Sedation for procedures and surgery without intubation; Reducing agitation during ventilator weaning
dose: ICU, loading (often skipped): 1 mcg/kg over 10 minutes | ICU, maintenance: 0.2–0.7 mcg/kg/hour, adjusted to the RASS target | Procedures: 1 mcg/kg over 10 minutes, then 0.2–1 mcg/kg/hour | Over 65 years: loading 0.5 mcg/kg over 10 minutes and a lower infusion | Hepatic impairment: reduce the dose | Dilution: 200 mcg in 50 mL saline = 4 mcg/mL
max: 0.7 mcg/kg/hour for up to 24 hours on the label; ICU protocols go up to 1.4–1.5 mcg/kg/hour
tox: Marked bradycardia, low blood pressure, deep sedation, heart block.
anti: No antidote. Stop or slow the infusion, IV fluids, atropine or glycopyrrolate, vasopressor if needed.
ade: Low blood pressure; Slow heart rate; Dry mouth; Nausea; Short rise in BP during loading
sade: Severe bradycardia and sinus arrest; Severe hypotension; Withdrawal agitation and hypertension after long infusions; High fever (rare)
ci: Hypersensitivity; Advanced heart block without a pacemaker (EU); Uncontrolled hypotension (EU)
prec: Never as a bolus push; Low blood volume, diabetes, elderly; Severe left ventricular dysfunction; Not enough alone for deep sedation or with paralysing drugs; Reduce gradually after more than 24 hours
preg: Only if clearly needed. Breastfeeding: small amounts pass; may pump and discard for 24 hours.
mon: Heart rate, BP, oxygen saturation, RASS score, ECG
ix: Propofol, midazolam and opioids — deeper sedation, lower their dose; Beta-blockers and digoxin — bradycardia; Vasodilators — hypotension
pearl: The patient can be woken, follow a command and fall back to sleep: useful when you need a neurological check.

@remifentanil
frm: Powder for injection 1 mg, 2 mg, 5 mg (Ultiva)
moa: Selective μ-opioid agonist with an ester linkage hydrolysed by non-specific plasma and tissue esterases → half-life 3–10 minutes and a context-sensitive half-time of about 3–4 minutes whatever the infusion duration, independent of hepatic and renal function. Analgesia ends within minutes of stopping, so longer-acting analgesia must be established beforehand.
ind: Pain control during general anaesthesia; Analgesia and sedation in ventilated ICU patients (short term); Awake intubation and short painful procedures (expert use)
dose: Anaesthesia, induction: 0.5–1 mcg/kg/min | Anaesthesia, maintenance: 0.05–2 mcg/kg/min (usually 0.1–0.3) | ICU: start 0.1 mcg/kg/min, range 0.01–0.3 | Elderly: half the starting dose | Obesity: dose on ideal body weight | Renal or hepatic impairment: no change, but watch breathing
max: Titrate to effect; ICU use up to 3 days
tox: Breathing stops, rigid chest, bradycardia, hypotension.
anti: Stop the infusion — effect ends within 5–10 minutes. Ventilate; naloxone if needed; muscle relaxant for chest rigidity.
ade: Low blood pressure; Slow heart rate; Nausea; Itching; Shivering after surgery
sade: Respiratory arrest; Chest-wall rigidity with fast doses; Severe bradycardia; Sudden severe pain after stopping (hyperalgesia)
ci: Epidural or intrathecal use — contains glycine; Hypersensitivity to fentanyl drugs; As the only drug for induction of anaesthesia
prec: Only where intubation and ventilation are ready; Start another painkiller before stopping it; Flush the line after stopping — the dead space holds a dose; Never as a bolus on the ward; High-alert — label the rate in mcg/kg/min
preg: Only if clearly needed; newborn breathing depression near delivery. Breastfeeding: wait 24 hours.
mon: Continuous ECG, BP, oxygen saturation, CO₂, sedation
ix: Propofol, benzodiazepines and volatile anaesthetics — much deeper effect, lower the doses; Beta-blockers — bradycardia; MAO inhibitors — avoid
pearl: No residual analgesia: the effect ends 5–10 minutes after stopping. Start a longer-acting opioid and multimodal analgesia before the end of surgery, and remember that high doses can cause opioid-induced hyperalgesia.

@atomoxetine
frm: Capsules 10, 18, 25, 40, 60, 80, 100 mg (Strattera)
moa: Selective inhibitor of the presynaptic noradrenaline transporter (NET) → ↑ noradrenaline, and ↑ dopamine in the prefrontal cortex (where NET also clears dopamine) → better attention and impulse control. Does not raise dopamine in the nucleus accumbens, hence non-stimulant with low abuse potential. CYP2D6 substrate: exposure is about 10-fold higher in poor metabolisers.
ind: ADHD in children from 6 years, adolescents and adults; ADHD when stimulants are unsuitable — tics, substance misuse, anxiety
dose: Up to 70 kg: start 0.5 mg/kg daily, after at least 3 days raise to about 1.2 mg/kg daily | Over 70 kg and adults: start 40 mg daily, after at least 3 days raise to 80 mg | After 2–4 weeks if needed: up to 100 mg daily | Administration: once in the morning, or divided morning and late afternoon; swallow whole | Moderate hepatic impairment: 50% of the dose; severe — 25% | With strong CYP2D6 inhibitors: stay on the starting dose for 4 weeks before raising
max: 1.4 mg/kg/day or 100 mg/day, whichever is less
tox: Sleepiness, agitation, fast heart rate, tremor, seizures.
anti: No antidote. Supportive care, ECG monitoring; activated charcoal early.
ade: Less appetite, stomach pain, nausea; Sleepiness or insomnia; Dry mouth; Higher pulse and BP; Difficulty passing urine, sexual problems (adults); Irritability
sade: Suicidal thoughts in children and adolescents (boxed warning); Severe liver injury; Serious heart events with structural heart disease; Psychosis or mania; Priapism; Angioedema
ci: MAO inhibitor within 14 days; Narrow-angle glaucoma; Phaeochromocytoma; Severe heart or vascular disease; Hypersensitivity
prec: Heart history and BP before starting; Watch mood in the first months and after a dose change; Growth in children; Do not open the capsule — irritates the eyes; Bipolar disorder
preg: Only if benefit outweighs risk. Breastfeeding: not enough data, avoid if possible.
mon: Pulse, BP, weight and height, mood, liver function if symptoms
ix: Fluoxetine, paroxetine and bupropion (CYP2D6) — higher level; MAO inhibitors — contraindicated; Salbutamol (IV or high dose) — faster heart rate; QT-prolonging drugs — caution; Pseudoephedrine — higher BP
pearl: Prepare the family: it needs 4–6 weeks to show its full effect. Many stop it too early because they expect it to work like a stimulant.

@medroxyprogesterone
frm: Injection 150 mg/mL IM (Depo-Provera), 104 mg SC; tablets 2.5, 5, 10 mg (Provera)
moa: 17α-hydroxyprogesterone derivative, progesterone-receptor agonist. Depot injection: suppresses gonadotrophins (mid-cycle LH surge) → anovulation, thick cervical mucus and endometrial atrophy; the resulting fall in oestradiol explains the loss of bone mineral density. Oral: converts proliferative endometrium to secretory → withdrawal bleeding, and opposes oestrogen in HRT.
ind: Contraception for 3 months; Absent or irregular periods; Protecting the uterus during oestrogen therapy; Endometriosis pain; Heavy bleeding
dose: Contraception: 150 mg deep IM every 12–13 weeks | Start: first 5 days of the period (or any day with 7 days of condoms) | Late injection (more than 13–15 weeks): exclude pregnancy, condoms for 7 days | Absent periods: 5–10 mg daily for 5–10 days | With oestrogen: 5–10 mg daily for 12–14 days each month, or 2.5 mg daily | Endometriosis: 10 mg three times daily for 90 days, or the injection
max: One 150 mg injection every 12 weeks
tox: Nausea, bleeding, fluid retention.
anti: No antidote. Supportive care.
ade: Irregular bleeding, then no periods; Weight gain; Headache; Mood changes; Breast tenderness; Acne
sade: Loss of bone density (boxed warning); Delayed return of fertility, about 10 months; Blood clots; Slight rise in breast cancer risk; Meningioma with long use; Anaphylaxis (rare)
ci: Current or past breast cancer; Unexplained vaginal bleeding; Active clot, stroke or heart attack; Severe liver disease; Pregnancy; Hypersensitivity
prec: More than 2 years of use — weigh against bone loss; Calcium, vitamin D and exercise; Depression; Diabetes; Adolescents and women with bone risk factors
preg: Not for use in pregnancy. Compatible with breastfeeding, preferably from 6 weeks after birth.
mon: Injection dates, weight, BP, bone risk, mood
ix: Rifampicin and carbamazepine — tablets less effective, the injection is little affected; Ulipristal — wait 5 days; Aminoglutethimide — lower level
pearl: Tell her on day one: the periods will change and often stop, and that is expected, not harmful.

@dutasteride
frm: Capsules 0.5 mg (Avodart); with tamsulosin 0.5/0.4 mg (Duodart, Combodart)
moa: Dual inhibitor of 5α-reductase types 1 and 2 (finasteride: mainly type 2) → ↓ conversion of testosterone to dihydrotestosterone (serum DHT falls by >90%) → ↓ prostate volume over months, lower risk of acute retention and surgery, and PSA reduced by about 50%. Half-life ~5 weeks at steady state; CYP3A4 substrate.
ind: Benign prostatic hyperplasia with an enlarged prostate; With tamsulosin for moderate to severe symptoms; Male-pattern hair loss (off-label in most countries)
dose: Adults: 0.5 mg once daily, with or without food | With tamsulosin: 0.5/0.4 mg once daily, 30 minutes after the same meal | Expected benefit: 3–6 months | Renal impairment: no change | Severe hepatic impairment: do not use
max: 0.5 mg/day
tox: Doses up to 40 mg daily for a week caused no serious harm.
anti: No antidote. Supportive care.
ade: Lower sexual desire; Erectile dysfunction; Ejaculation problems; Breast enlargement or tenderness
sade: High-grade prostate cancer reported (uncertain); Depression; Heart failure signal with an α-blocker; Severe allergic reaction (rare)
ci: Women and children; Severe hepatic impairment; Hypersensitivity to 5α-reductase inhibitors
prec: PSA falls by about 50% within 3–6 months — double the reading to compare; Pregnant women must not touch leaking capsules; No blood donation until 6 months after stopping; Breast lump or discharge — see a doctor; Swallow whole — irritates the mouth
preg: Contraindicated — harms a male fetus. Men: use a condom if the partner is or may be pregnant.
mon: Urinary symptoms, PSA at 6 months then yearly, prostate exam
ix: Ritonavir, ketoconazole and verapamil — higher level; α-blockers — additive low BP in the combination
pearl: Write "×2" next to every PSA of a man on dutasteride: a normal-looking number may not be normal.

@eplerenone
frm: Tablets 25 mg, 50 mg (Inspra)
moa: Selective mineralocorticoid-receptor antagonist: competes with aldosterone in the distal nephron, myocardium and vessels → natriuresis, potassium retention and less myocardial fibrosis. Low affinity for androgen and progesterone receptors, so gynaecomastia is less frequent than with spironolactone. CYP3A4 substrate.
ind: Heart failure after a heart attack (LVEF ≤40%); Chronic heart failure, NYHA II (LVEF ≤35%); Hypertension; Replacing spironolactone when it causes breast enlargement
dose: Heart failure: 25 mg once daily, raise to 50 mg within 4 weeks if potassium <5 mmol/L | Hypertension: 50 mg once daily, max 50 mg twice daily | CrCl 30–59: start 25 mg every other day (heart failure) | CrCl <30: do not use | Potassium 5.5–5.9: halve the dose; ≥6 — stop | With moderate CYP3A4 inhibitors: max 25 mg daily
max: 50 mg/day in heart failure; 100 mg/day in hypertension
tox: High potassium, low blood pressure.
anti: No antidote. Treat high potassium: calcium gluconate, insulin with dextrose, binders; not dialysable.
ade: High potassium; Dizziness; Diarrhoea; Cough; Higher creatinine
sade: Dangerous high potassium with arrhythmia; Kidney injury; Severe hypotension; Angioedema (rare)
ci: Potassium >5 mmol/L at the start (US label >5.5); CrCl <30 mL/min; Strong CYP3A4 inhibitors — ketoconazole, itraconazole, clarithromycin, ritonavir; Potassium supplements or other potassium-sparing diuretics; Severe hepatic impairment; For hypertension — type 2 diabetes with microalbuminuria, or CrCl <50 mL/min
prec: Elderly, diabetes, kidney disease; No salt substitutes with potassium; Stop during vomiting or diarrhoea
preg: Only if clearly needed (limited data). Breastfeeding: not known, avoid or choose another drug.
mon: Potassium and creatinine before, at 3–7 days, at 1 month, then every 3–4 months; BP
ix: ACE inhibitors and ARBs — high potassium; Strong CYP3A4 inhibitors — contraindicated; NSAIDs — kidney injury and high potassium; Co-trimoxazole — high potassium; Lithium — toxicity; Rifampicin and carbamazepine — less effect
pearl: Comparable mortality benefit in post-MI heart failure (EPHESUS) with less gynaecomastia than spironolactone; the hyperkalaemia risk is the same. Check K⁺ at 1 week and 1 month.

@lercanidipine
frm: Tablets 10 mg, 20 mg (Zanidip); with enalapril 10/10, 20/10 mg
moa: Dihydropyridine calcium channel blocker: blocks L-type Ca²⁺ channels in vascular smooth muscle → ↓ peripheral vascular resistance. Highly lipophilic, so it distributes into the cell membrane and has a gradual onset and an effect that outlasts its plasma half-life; less ankle oedema than amlodipine. CYP3A4 substrate with a high first-pass effect.
ind: Mild to moderate hypertension; Hypertension when amlodipine causes ankle swelling
dose: Adults: 10 mg once daily, at least 15 minutes before a meal | Increase: 20 mg once daily after 2 weeks | Elderly, mild to moderate renal or hepatic impairment: start with care | GFR <30 or severe hepatic impairment: do not use
max: 20 mg/day
tox: Marked vasodilation, low BP, fast heart rate; at very high doses slow heart rate.
anti: IV fluids, calcium gluconate, vasopressors; not dialysable. Observe at least 24 hours.
ade: Headache; Flushing; Ankle swelling; Palpitations; Dizziness
sade: Severe hypotension; Angina worsening (rare); Hypersensitivity; Cloudy fluid in peritoneal dialysis
ci: Obstruction of left ventricular outflow; Untreated heart failure; Unstable angina or heart attack within 1 month; Severe renal or hepatic impairment; Strong CYP3A4 inhibitors, ciclosporin, grapefruit; Pregnancy and breastfeeding
prec: Sick sinus syndrome without a pacemaker; Left ventricular dysfunction; Take on an empty stomach — fatty food raises the level fourfold
preg: Not recommended. Avoid in breastfeeding.
mon: BP, pulse, leg swelling
ix: Ketoconazole, itraconazole, erythromycin, ritonavir — contraindicated; Ciclosporin and grapefruit juice — contraindicated; Rifampicin and phenytoin — less effect; Digoxin — watch for toxicity; Simvastatin — take it in the evening and this in the morning; Alcohol — more vasodilation
pearl: The rule is the opposite of many drugs: 15 minutes BEFORE food, every day at the same time.

@ketorolac
frm: Injection 30 mg/mL; tablets 10 mg (Toradol); eye drops 0.4%, 0.5% (Acular)
moa: Arylacetic-type NSAID: potent non-selective COX inhibitor with preference for COX-1 → ↓ prostaglandin synthesis → marked analgesia with an opioid-sparing effect and no action on opioid receptors. The COX-1 preference explains its high GI, renal and bleeding risk and the 5-day limit. Eliminated mainly by the kidney.
ind: Moderate to severe acute pain, short term — after surgery, renal colic; Eye inflammation and pain after cataract surgery (drops); Allergic conjunctivitis itching (drops)
dose: Adults <65, single dose: 30 mg IV or 60 mg IM | Adults <65, repeated: 30 mg IV or IM every 6 hours | ≥65 years, <50 kg or renal impairment: 15 mg every 6 hours | Oral, only after injection: 10 mg every 4–6 hours | Eye drops: 1 drop four times daily | Duration: no more than 5 days for injection and tablets together
max: 120 mg/day by injection (60 mg/day if ≥65 years, <50 kg or renal impairment); 40 mg/day orally
tox: Stomach pain, vomiting, bleeding, kidney failure, drowsiness.
anti: No antidote. Supportive care; activated charcoal early; not dialysable.
ade: Stomach pain, nausea; Headache; Drowsiness, dizziness; Swelling; Pain at the injection site; Drops — stinging
sade: Stomach bleeding and perforation (boxed warning); Bleeding after surgery; Acute kidney injury; Heart attack and stroke; Anaphylaxis, bronchospasm; Severe skin reactions
ci: Active or past ulcer or GI bleeding; Advanced renal impairment or dehydration; High bleeding risk or brain haemorrhage; Before major surgery and around heart bypass surgery; Aspirin or NSAID allergy; With other NSAIDs, aspirin, probenecid or pentoxifylline; Labour and delivery
prec: Correct fluid loss before the dose; Elderly — half the dose; Hypertension and heart failure; Never longer than 5 days; Give IV over at least 15 seconds
preg: Avoid from week 20; contraindicated in the third trimester and labour. Breastfeeding: the US label says do not use it.
mon: Urine output, creatinine, signs of bleeding, BP, day count
ix: Other NSAIDs and aspirin — contraindicated; Anticoagulants and SSRIs — bleeding; Probenecid — contraindicated; ACE inhibitors, ARBs and diuretics — kidney injury; Lithium and methotrexate — toxicity
pearl: Count the days on the chart: day 5 is the last day, injection and tablets together.

@pethidine
frm: Injection 50 mg/mL, 100 mg/2 mL (Meperidine, Demerol)
moa: Phenylpiperidine μ-opioid agonist, about one tenth as potent as parenteral morphine, with antimuscarinic and serotonin-reuptake-inhibiting activity. N-demethylated to norpethidine, a proconvulsant metabolite (half-life 15–30 hours) that accumulates in renal impairment and is not reversed by naloxone.
ind: Severe acute pain when other opioids are unsuitable; Labour pain (where still used); Shivering after anaesthesia
dose: Adults, SC or IM: 25–100 mg every 4 hours (US label 50–150 mg every 3–4 hours) | Adults, slow IV: 25–50 mg | Labour: 50–100 mg IM, repeat once after 1–3 hours | Shivering: 12.5–25 mg IV | Children: 0.5–2 mg/kg IM | Renal or hepatic impairment, elderly: avoid or halve, no repeated doses | Duration: no longer than 48 hours
max: 600 mg in 24 hours, for no more than 48 hours
tox: Slow breathing, coma; norpethidine — tremor, muscle jerks, seizures.
anti: Naloxone reverses breathing depression but not the seizures (may worsen them) — use a benzodiazepine for those.
ade: Nausea and vomiting; Sweating; Dizziness; Dry mouth; Sleepiness; Pain at the injection site
sade: Respiratory depression; Seizures from norpethidine; Serotonin syndrome; Hypotension; Dependence and misuse
ci: MAO inhibitor within 14 days — can be fatal; Severe respiratory depression; Severe renal impairment; Paralytic ileus; Raised pressure in the skull; Hypersensitivity
prec: Not for chronic or cancer pain; Elderly and sickle-cell patients — seizures; High-alert controlled drug; Epilepsy; Biliary pain — no real advantage over morphine
preg: Labour use causes newborn breathing depression, worst when given 1–3 hours before birth. Breastfeeding: avoid repeated doses.
mon: Breathing, sedation, pain, tremor or jerks, total dose in 24 hours
ix: MAO inhibitors, linezolid — contraindicated; SSRIs, SNRIs and tramadol — serotonin syndrome; Benzodiazepines and alcohol — fatal breathing depression; Ritonavir and phenytoin — more norpethidine
pearl: New tremor, myoclonus or agitation after 24–48 hours suggests norpethidine accumulation: stop and rotate to another opioid. Do not give naloxone, which can unmask seizures.

@lidocaine-adrenaline
frm: Injection lidocaine 1% or 2% with adrenaline 1:200,000, 1:100,000 or 1:80,000 (dental cartridges)
moa: Lidocaine (amide local anaesthetic) blocks voltage-gated Na⁺ channels from the axoplasmic side → prevents depolarisation and impulse conduction. Adrenaline produces α1-mediated vasoconstriction → slower systemic absorption, longer block, lower peak plasma level and less bleeding in the field.
ind: Dental anaesthesia; Local infiltration for wounds and minor surgery; Nerve block and epidural
dose: Dental, adults: 1–2 cartridges (1.8 mL, 2% = 36 mg each) as needed | Infiltration: smallest effective volume, by area | Children: max 4.4 mg/kg for dental use (7 mg/kg absolute limit on some labels) | Onset: 2–5 minutes; numbness lasts 2–4 hours or more in soft tissue | Heart disease: limit adrenaline to 0.04 mg (about 2 cartridges of 1:100,000)
max: Lidocaine 7 mg/kg, up to 500 mg, with adrenaline (4.5 mg/kg, up to 300 mg, without it); adrenaline 0.2 mg in healthy adults
tox: Numb tongue, ringing ears, metallic taste, then seizures, low BP, arrhythmia, cardiac arrest.
anti: Stop injecting, oxygen, benzodiazepine for seizures, 20% lipid emulsion 1.5 mL/kg bolus then infusion.
ade: Palpitations, anxiety and tremor from adrenaline; Pain on injection; Headache; Lip or tongue biting while numb
sade: Systemic toxicity; Tissue damage where blood supply is poor; Severe rise in BP; Methaemoglobinaemia (rare); Allergic reaction, including to sulfites
ci: Allergy to amide anaesthetics or sulfites; Severe uncontrolled hypertension, recent heart attack, serious arrhythmia; IV injection; Poor circulation in the area to be injected
prec: Aspirate before injecting and inject slowly; Fingers, toes, nose, ears and penis — traditionally avoided, low concentrations only by experts; Hyperthyroidism; Children — no eating until numbness is gone; Protect from light
preg: May be used when needed. Compatible with breastfeeding.
mon: Talk to the patient during the injection, pulse, BP, total dose
ix: Non-selective beta-blockers (propranolol) — severe hypertension and slow pulse; Tricyclic antidepressants — stronger adrenaline effect; Volatile anaesthetics — arrhythmia; Other local anaesthetics — doses add up; Cimetidine — higher lidocaine level
pearl: A racing heart one minute after a dental injection is usually the adrenaline, not an allergy: write it that way in the file.

@lincomycin
frm: Capsules 500 mg; injection 300 mg/mL (Lincocin)
moa: Lincosamide: binds 23S rRNA of the 50S ribosomal subunit → inhibits peptidyl transfer and protein synthesis (bacteriostatic). Active against Gram-positive cocci and anaerobes; complete cross-resistance with clindamycin and partial with macrolides (MLSB methylation).
ind: Serious infections from staphylococci, streptococci and pneumococci in penicillin-allergic patients; Bone and joint infections; Dental and soft-tissue infections
dose: Oral, adults: 500 mg every 8 hours (every 6 hours if severe), 1 hour before or 2 hours after food | IM, adults: 600 mg every 24 hours (every 12 hours if severe) | IV, adults: 600 mg–1 g every 8–12 hours, diluted and over at least 1 hour per gram | Children >1 month, oral: 30–60 mg/kg daily in 3–4 doses | Children >1 month, injection: 10–20 mg/kg daily | Severe renal impairment: 25–30% of the usual dose
max: IV 8 g/day in life-threatening infection
tox: Diarrhoea, vomiting; cardiac arrest if injected undiluted and fast.
anti: No antidote. Supportive care; not dialysable.
ade: Diarrhoea, nausea; Stomach cramps; Rash, itching; Vaginal thrush; Pain at the injection site
sade: Clostridioides difficile colitis (boxed warning); Anaphylaxis; Severe skin reactions; Cardiac arrest with fast IV injection; Low white cells or platelets
ci: Allergy to lincomycin or clindamycin; Meningitis — does not enter the CSF well; Newborns (benzyl alcohol in the injection)
prec: History of colitis; Severe liver or kidney disease; Never as an undiluted IV push; Not for viral or minor infections; Myasthenia gravis
preg: Only if needed (benzyl alcohol in the injection). Breastfeeding: passes into milk, prefer an alternative or watch the baby for diarrhoea.
mon: Stools, CBC and liver function in long courses, BP during infusion
ix: Kaolin — blocks absorption, separate by 2 hours or more; Neuromuscular blockers — stronger effect; Erythromycin — oppose each other; Oral contraceptives — caution with diarrhoea
pearl: Severe diarrhoea during the course or even weeks after it means stop and test for C. difficile — do not hand out loperamide.

@calcium-folinate
frm: Tablets 15 mg; injection 10 mg/mL (Leucovorin)
moa: Reduced folate (5-formyltetrahydrofolate) that enters the folate cycle without dihydrofolate reductase, bypassing the methotrexate block → restores thymidylate and purine synthesis in normal cells (rescue). With fluorouracil it raises 5,10-methylenetetrahydrofolate, which stabilises the FdUMP–thymidylate synthase complex → ↑ cytotoxicity.
ind: Rescue after high-dose methotrexate; Methotrexate overdose; Colorectal cancer with fluorouracil; Megaloblastic anaemia from folate deficiency; Pyrimethamine or trimethoprim marrow toxicity
dose: Rescue: 15 mg (about 10 mg/m²) every 6 hours, starting 24 hours after the methotrexate infusion begins, until the level is <0.05–0.1 µmol/L | Methotrexate overdose: as soon as possible, dose at least equal to the methotrexate dose | High methotrexate level or kidney injury: 100 mg/m² every 3–6 hours by protocol | With fluorouracil: 20–400 mg/m² IV before it, by protocol | Oral doses above 25 mg: give by injection — absorption is limited
max: IV rate no faster than 160 mg/minute (calcium content)
tox: Very low by itself; may cancel the effect of folate antagonists.
anti: No antidote needed.
ade: Nausea; Diarrhoea and mouth ulcers when used with fluorouracil; Fever (rare)
sade: Severe, even fatal, diarrhoea with fluorouracil in the elderly; Allergic reaction; Seizures in epilepsy patients (rare)
ci: Pernicious anaemia or anaemia from vitamin B12 deficiency alone; Intrathecal injection — can be fatal; Hypersensitivity
prec: Do not delay it after high-dose methotrexate — each hour counts; Never mix in the same line with fluorouracil or bicarbonate; Keep urine alkaline and plentiful during rescue; Epilepsy
preg: May be used when needed. Compatible with breastfeeding.
mon: Methotrexate level and creatinine daily during rescue; CBC, diarrhoea with fluorouracil
ix: Fluorouracil and capecitabine — more toxicity; Phenytoin, phenobarbital and primidone — lower levels, seizures; Co-trimoxazole in HIV pneumonia — treatment failure; Methotrexate — effect reversed
pearl: Folic acid is not a substitute here: methotrexate blocks its activation. In a rescue only folinic acid works.
"""
AR = r"""
@naloxone
frm: حقن 0.4 ملغ/مل، 1 ملغ/مل؛ بخاخ أنف 4 ملغ (Narcan)
moa: مضاد تنافسي لمستقبلات الأفيون (ألفته μ أعلى من κ وδ) بدون فعالية ناهضة، فبيزيح الناهض وبيعكس تثبيط التنفس والتهدئة وتضيق الحدقة خلال 1–2 دقيقة وريدي. عمر نصفه (30–80 دقيقة) أقصر من أغلب الأفيونات، ومن هون خطر رجوع التسمم. استقلاب المرور الأول واسع، فتوافره الحيوي الفموي مهمل.
ind: جرعة أفيونات زائدة مع نفس بطيء أو واقف; عكس تأثير الأفيونات بعد التخدير; مريض فاقد الوعي ومشتبه إنه السبب أفيون
dose: جرعة زائدة، بالغين: 0.4–2 ملغ وريدي، وكرر كل 2–3 دقايق؛ وإذا ما استجاب بعد 10 ملغ دوّر على سبب ثاني | مريض معتمد على الأفيونات: ابدأ 0.04–0.1 ملغ وزيد، حتى ما يصير انسحاب مفاجئ | بعد التخدير: 0.1–0.2 ملغ وريدي كل 2–3 دقايق لحد ما يصير التنفس كافي | أطفال، جرعة زائدة: 0.01 ملغ/كغ وريدي، بعدين 0.1 ملغ/كغ إذا ما استجاب | تسريب: 2 ملغ في 500 مل (4 مكغ/مل)، والسرعة حسب الاستجابة | بخاخ الأنف: بخة وحدة (4 ملغ) بفتحة أنف، وكرر كل 2–3 دقايق بالفتحة الثانية
max: إذا ما في استجابة بعد 10 ملغ بالمجموع، شك بالتشخيص
tox: سميته لحاله قليلة؛ بس العكس المفاجئ بيعمل انسحاب وارتفاع ضغط واضطراب نظم.
anti: ما بيحتاج ترياق. علاج داعم.
ade: غثيان واستفراغ; تعرق; رجفة; تسرع القلب; رجوع الألم
sade: انسحاب أفيوني حاد; وذمة رئة; اضطراب نظم وتوقف قلب (عكس سريع بعد العمليات); تشنجات; رجوع تثبيط التنفس لما يخلص مفعوله
ci: فرط الحساسية
prec: راقب المريض لساعات: مفعوله 30–90 دقيقة، أقصر من كثير أفيونات; أمراض القلب; الاعتماد على الأفيونات، ومنهم مواليد الأمهات المعتمدات; البوبرينورفين بيحتاج جرعات أعلى; ادعم التنفس أول، والنالوكسون ثاني
preg: بينعطى وقت الحاجة لجرعة زائدة بتهدد الحياة. مناسب مع الرضاعة.
mon: عدد مرات التنفس، الأكسجين، مستوى الوعي، الضغط وتخطيط القلب، لساعتين على الأقل بعد آخر جرعة
ix: الأفيونات: بيعكس تأثيرها; البوبرينورفين والترامادول: عكس جزئي بس
pearl: المعايرة حسب معدل التنفس والأكسجة مش الصحو الكامل: زيادات 0.04–0.1 ملغ عند المعتمدين على الأفيون بتجنّب الانسحاب الحاد. راقب رجوع التسمم، خصوصاً مع الأفيونات مديدة المفعول.

@lithium
frm: كربونات الليثيوم أقراص وكبسولات 300 ملغ؛ مديد الإطلاق 400 ملغ، 450 ملغ (Priadel، Camcolit)
moa: كاتيون أحادي التكافؤ، وآليته مش محسومة بالكامل: بيثبط إينوزيتول مونوفوسفاتاز (استنزاف الإينوزيتول، فبتقل إشارات Gq/فوسفوإينوزيتيد) وبيثبط GSK-3β، مع نقل دوباميني وغلوتاماتي أقل ونقل GABA أكثر. ما بيتأيض؛ وبينعاد امتصاصه مع الصوديوم بالنبيب الداني، فنقص الصوديوم أو السوائل بيرفع مستواه.
ind: الهوس الحاد; الوقاية الطويلة باضطراب ثنائي القطب; إضافة بالاكتئاب المقاوم (خارج النشرة)
dose: بالغين، بداية: 300 ملغ ثلاث مرات يومياً، بعدين حسب مستوى الدم | الهوس الحاد: الهدف 0.8–1.2 ملمول/لتر | الاستمرار: الهدف 0.6–1 ملمول/لتر | كبار السن أو eGFR 30–89: ابدأ بجرعة قليلة وزيد ببطء | eGFR <30: تجنّبه | عينة الدم: بعد آخر جرعة بـ 12 ساعة، وأول مستوى بعد 3–7 أيام
max: بيحددها مستوى الدم مش الجرعة؛ والسمية بتبدأ من حوالي 1.5 ملمول/لتر
tox: رجفة خشنة، استفراغ، إسهال، مشية مش ثابتة، كلام ثقيل، تشوش، تشنجات، غيبوبة.
anti: لا يوجد ترياق. وقّفه، اعطي محلول ملحي وريدي، وغسيل أمعاء كامل للأقراص المديدة؛ وغسيل كلى للسمية الشديدة. الفحم النشط ما بيمسكه.
ade: رجفة إيد ناعمة; عطش وكثرة تبول; زيادة وزن; غثيان وإسهال خفيف; طعم معدني; زيادة حب الشباب أو الصدفية
sade: سمية الليثيوم (تحذير صندوقي); سكري كاذب كلوي وقصور كلوي مزمن; قصور الغدة الدرقية; ارتفاع الكالسيوم من نشاط جارات الدرقية; بطء القلب ومرض العقدة الجيبية; متلازمة السيروتونين
ci: قصور كلوي شديد; مرض قلب شديد أو متلازمة بروغادا; جفاف شديد أو نقص صوديوم; قصور درقية مش معالج; فرط الحساسية
prec: خلي الملح والسوائل ثابتين; وقّفه مع الاستفراغ أو الإسهال أو الحرارة واتصل بالطبيب; لا تبدّل الشركة بدون مستوى جديد; كبار السن; قبل العمليات: خبّر طبيب التخدير
preg: بيزيد خطر تشوهات القلب بأول ثلاث شهور؛ والقرار للاختصاصي. وعادة تجنّبه بالرضاعة.
mon: المستوى كل أسبوع لحد ما يثبت، بعدين كل 3–6 شهور؛ الكرياتينين و TSH والكالسيوم والوزن كل 6 شهور؛ تخطيط قلب فوق عمر 40
ix: مثبطات ACE و ARB والثيازيد: مستوى سام; مضادات الالتهاب: مستوى سام، والباراسيتامول أأمن; مضادات SSRI والتريبتان: متلازمة السيروتونين; مضادات الذهان: سمية عصبية; الثيوفيلين وكثرة الملح: بينزّلوا المستوى
pearl: ثلاث عوامل بتحرّض السمّية: نقص السوائل، تقليل الملح المفاجئ، والأدوية اللي بتقلل تصفية الليثيوم (مضادات الالتهاب والثيازيدات ومثبطات ACE وARB). المستوى بينسحب بعد 12 ساعة من آخر جرعة.

@ivermectin
frm: أقراص 3 ملغ، 6 ملغ (Stromectol)؛ كريم 1% (Soolantra)؛ لوشن 0.5%
moa: لاكتون حلقي كبير: بيرتبط بقنوات الكلوريد المبوّبة بالغلوتامات بأعصاب وعضلات اللافقاريات، فبتزيد نفاذية Cl⁻ وبيصير فرط استقطاب وشلل وموت للطفيلي. السمّية الانتقائية: هالقنوات مش موجودة عند الثدييات، وP-glycoprotein بيحد من دخوله للجهاز العصبي المركزي.
ind: الجرب، ومنه الجرب المتقشر; داء الأسطوانيات (Strongyloides); العمى النهري (onchocerciasis); قمل الراس اللي ما استجاب لعلاج ثاني; الوردية (كريم)
dose: الجرب: 200 مكغ/كغ مرة وحدة، وكررها بعد 7–14 يوم | الجرب المتقشر: 200 مكغ/كغ بالأيام 1 و2 و8 و9 و15، مع كريم بيرمثرين (وزيد يوم 22 و29 إذا شديد) | داء الأسطوانيات: 200 مكغ/كغ مرة وحدة (1–2 يوم) | العمى النهري: 150 مكغ/كغ مرة وحدة، وكررها كل 3–12 شهر | الوردية: طبقة رقيقة من الكريم مرة يومياً | طريقة الأخذ: مع الأكل للجرب؛ وعلى معدة فاضية لداء الأسطوانيات | تحت 15 كغ: ما بينصح فيه عن طريق الفم
max: عادة 200 مكغ/كغ للجرعة (400 مكغ/كغ بأنظمة خاصة)
tox: استفراغ، نعاس، مشية مش ثابتة، توسع بؤبؤ، نزول ضغط، غيبوبة.
anti: لا يوجد ترياق. علاج داعم؛ وفحم نشط بكير.
ade: دوخة; غثيان وإسهال; حكة، وكثير بتزيد كم يوم لما يموت العث; تعب; صداع
sade: تفاعل Mazzotti بالعمى النهري: حرارة، طفح، تضخم غدد، نزول ضغط; اعتلال دماغ مع إصابة شديدة بـ Loa loa; تفاعلات جلد شديدة (نادر); التهاب كبد (نادر)
ci: فرط الحساسية
prec: عالج كل اللي بالبيت بنفس اليوم; اغسل الأواعي والشراشف على 60 درجة أو سكّر عليهم بكيس 3 أيام; سفر لمناطق Loa loa: افحص أول; ربو شديد; نقص المناعة: كورسات متكررة
preg: تجنّبه بالحمل؛ والبيرمثرين أفضل للجرب. الرضاعة: كميته بالحليب قليلة، والأفضل بعد ما يصير عمر الطفل أسبوع.
mon: فحص الجلد بعد 2–4 أسابيع، وفحص براز بداء الأسطوانيات
ix: الوارفارين: ممكن يرتفع INR; مثبطات P-glycoprotein أو CYP3A4 القوية: مستوى أعلى; الكحول: أعراض جانبية أكثر
pearl: الحكة ممكن تضل 2–4 أسابيع بعد علاج جرب ناجح: هاد مش سبب لأقراص زيادة.

@cisplatin
frm: حقن 1 ملغ/مل (فيال 10 ملغ، 50 ملغ، 100 ملغ)
moa: مركب بلاتين تناسقي: بينحل فيه الكلوريد وبيحل محله الماء جوا الخلية، وبعدها بيعمل روابط تساهمية متصالبة على N7 بالغوانين (أغلبها ضمن نفس السلسلة)، فبيوقف التضاعف والنسخ وبيحرّض الاستماتة. مش نوعي لطور من دورة الخلية. دخوله لخلايا النبيب الداني عن طريق OCT2 بيفسر سمّيته الكلوية.
ind: سرطان الخصية والمبيض; سرطان المثانة; سرطان الرئة; سرطان الراس والرقبة وعنق الرحم مع الأشعة; سرطان المعدة والمريء
dose: المعتاد (وريدي): 50–100 ملغ/م² مرة كل 3–4 أسابيع، أو 20 ملغ/م² يومياً لـ 5 أيام، حسب البروتوكول | مع الأشعة: 40 ملغ/م² كل أسبوع، أو 100 ملغ/م² كل 3 أسابيع | السوائل: 1–2 لتر محلول ملحي قبل وبعد، مع بوتاسيوم ومغنيسيوم | تصفية 45–59: قلل، مثلاً لـ 75% | تصفية <45: تجنّبه، وفكر بالكاربوبلاتين | منع الاستفراغ: مضاد 5-HT3 + مضاد NK1 + ديكساميثازون (مع أو بدون أولانزابين)
max: أي جرعة فوق 100 ملغ/م² بالدورة لازم تتأكد منها مع الطبيب
tox: فشل كلوي، صمم، استفراغ شديد، تثبيط نقي العظم، اعتلال أعصاب.
anti: لا يوجد ترياق مثبت. سوائل بكثرة؛ ثيوسلفات الصوديوم؛ وفصل بلازما (غسيل الكلى بيشيل قليل بعد أول ساعات).
ade: غثيان واستفراغ شديد، بكير ومتأخر; طنين بالأذن; تنميل بالإيدين والرجلين; نزول المغنيسيوم والبوتاسيوم; تعب; نزول تعداد الدم
sade: أذية كلى; فقدان سمع دائم; اعتلال أعصاب طرفية; تثبيط نقي العظم; صدمة تحسسية; جلطات
ci: قصور كلوي شديد; ضعف سمع من قبل; حساسية من مركبات البلاتين; تثبيط نقي عظم شديد; الرضاعة
prec: لا تخلطه مع الكاربوبلاتين: الجرعات مختلفة كثير; ممنوع إبر أو أجهزة فيها ألمنيوم; خلي البول فوق 100 مل بالساعة; فحص سمع قبل ما تبدأ; دوا عالي الخطورة: تعامل معه كسام للخلايا
preg: ممنوع إلا لإنقاذ الحياة؛ ومنع حمل وقت العلاج وبعده (النساء 14 شهر، الرجال 11 شهر). لا رضاعة.
mon: الكرياتينين والمغنيسيوم والبوتاسيوم و CBC قبل كل دورة؛ السمع؛ الوزن وكمية البول
ix: الأمينوغليكوزيدات والأمفوتيريسين B ومضادات الالتهاب وصبغة الأشعة: أذية كلى; مدرات العروة: ضعف سمع; الفينيتوين: مستواه بينزل; الباكليتاكسيل: اعطي الباكليتاكسيل أول; اللقاحات الحية: تجنّبها
pearl: الكلى بتضل تخسر مغنيسيوم لأسابيع بعد السيسبلاتين. بوتاسيوم نازل ومش راضي يتصلح؟ عوّض المغنيسيوم أول.

@dexmedetomidine
frm: مركز 200 مكغ/2 مل؛ جاهز 4 مكغ/مل (Precedex)
moa: ناهض عالي الانتقائية لمستقبلات α2 الأدرينالية: تنشيط α2A بالموضع الأزرق (locus coeruleus) بيقلل إفراز النورأدرينالين، فبيعطي تهدئة شبيهة بالنوم غير الحالم (non-REM) مع تسكين نخاعي وتقليل للحاجة للأفيونات. تثبيط الودي المركزي بيعمل بطء قلب ونزول ضغط؛ والدفعة السريعة بترفع الضغط مؤقتاً بسبب α2B الطرفية. تثبيط التنفس قليل.
ind: تهدئة مرضى التنفس الصناعي بالعناية; تهدئة للإجراءات والعمليات بدون أنبوب; تقليل الهياج وقت الفطام عن الجهاز
dose: العناية، جرعة تحميل (كثير بينستغنى عنها): 1 مكغ/كغ على 10 دقايق | العناية، استمرار: 0.2–0.7 مكغ/كغ/ساعة، حسب هدف RASS | الإجراءات: 1 مكغ/كغ على 10 دقايق، بعدين 0.2–1 مكغ/كغ/ساعة | فوق 65 سنة: تحميل 0.5 مكغ/كغ على 10 دقايق وتسريب أقل | قصور كبدي: قلل الجرعة | التخفيف: 200 مكغ في 50 مل محلول ملحي = 4 مكغ/مل
max: 0.7 مكغ/كغ/ساعة لحد 24 ساعة حسب النشرة؛ وبروتوكولات العناية بتوصل 1.4–1.5 مكغ/كغ/ساعة
tox: بطء قلب شديد، نزول ضغط، تهدئة عميقة، حصار قلب.
anti: لا يوجد ترياق. وقّف التسريب أو بطّئه، سوائل وريدية، أتروبين أو غليكوبيرولات، ورافع ضغط إذا لزم.
ade: نزول ضغط; بطء القلب; جفاف فم; غثيان; ارتفاع ضغط قصير وقت التحميل
sade: بطء قلب شديد وتوقف العقدة الجيبية; نزول ضغط شديد; هياج انسحاب وارتفاع ضغط بعد التسريب الطويل; حرارة عالية (نادر)
ci: فرط الحساسية; حصار قلب متقدم بدون بطارية (أوروبا); نزول ضغط مش مضبوط (أوروبا)
prec: ممنوع دفعة وريدية سريعة; نقص السوائل، السكري، كبار السن; ضعف شديد بالبطين الأيسر; ما بيكفي لحاله للتهدئة العميقة أو مع مرخيات العضل; قلله بالتدريج إذا أكثر من 24 ساعة
preg: بس إذا في حاجة واضحة. الرضاعة: كميات قليلة بتمر؛ وممكن تسحب الحليب وتكبه لـ 24 ساعة.
mon: النبض، الضغط، الأكسجين، درجة RASS، تخطيط القلب
ix: البروبوفول والميدازولام والأفيونات: تهدئة أعمق، قلل جرعتهم; حاصرات بيتا والديجوكسين: بطء قلب; موسعات الأوعية: نزول ضغط
pearl: المريض بتقدر تصحّيه، بينفذ أمر، وبيرجع ينام: مفيد لما يلزمك فحص عصبي.

@remifentanil
frm: بودرة للحقن 1 ملغ، 2 ملغ، 5 ملغ (Ultiva)
moa: ناهض انتقائي لمستقبل μ فيه رابطة إستر بتحللها إسترازات البلازما والأنسجة غير النوعية، فعمر نصفه 3–10 دقائق والـ context-sensitive half-time حوالي 3–4 دقائق مهما طال التسريب، وبدون اعتماد على الكبد أو الكلى. التسكين بينتهي خلال دقائق من الإيقاف، فلازم مسكّن أطول مفعولاً قبل ما يوقف.
ind: تسكين وقت التخدير العام; تسكين وتهدئة لمرضى التنفس الصناعي بالعناية (فترة قصيرة); تنبيب والمريض صاحي وإجراءات مؤلمة قصيرة (للخبراء)
dose: التخدير، بداية: 0.5–1 مكغ/كغ/دقيقة | التخدير، استمرار: 0.05–2 مكغ/كغ/دقيقة (عادة 0.1–0.3) | العناية: ابدأ 0.1 مكغ/كغ/دقيقة، والمدى 0.01–0.3 | كبار السن: نص جرعة البداية | السمنة: احسب على الوزن المثالي | قصور كلوي أو كبدي: بدون تعديل، بس راقب التنفس
max: عاير حسب التأثير؛ وبالعناية لحد 3 أيام
tox: توقف تنفس، تيبس صدر، بطء قلب، نزول ضغط.
anti: وقّف التسريب: مفعوله بيخلص خلال 5–10 دقايق. ادعم التنفس؛ نالوكسون إذا لزم؛ ومرخي عضل لتيبس الصدر.
ade: نزول ضغط; بطء القلب; غثيان; حكة; رجفة بعد العملية
sade: توقف تنفس; تيبس عضل الصدر مع الجرعات السريعة; بطء قلب شديد; ألم شديد مفاجئ بعد الإيقاف (hyperalgesia)
ci: إعطاؤه فوق الجافية أو داخل القراب: فيه غلايسين; حساسية من عائلة الفنتانيل; دوا وحيد لبداية التخدير
prec: بس بمكان التنبيب والتنفس الصناعي فيه جاهزين; ابدأ مسكن ثاني قبل ما توقفه; اغسل الخط بعد الإيقاف: الفراغ اللي بالخط فيه جرعة; ممنوع دفعة سريعة بالقسم; دوا عالي الخطورة: اكتب السرعة بـ مكغ/كغ/دقيقة
preg: بس إذا في حاجة واضحة؛ وقرب الولادة بيثبط تنفس المولود. الرضاعة: استنى 24 ساعة.
mon: تخطيط قلب مستمر، الضغط، الأكسجين، CO₂، مستوى التهدئة
ix: البروبوفول والبنزوديازيبينات وغازات التخدير: تأثير أعمق بكثير، قلل الجرعات; حاصرات بيتا: بطء قلب; مثبطات MAO: تجنّبها
pearl: ما إله تسكين متبقي: المفعول بينتهي بعد 5–10 دقائق من الإيقاف. ابدأ أفيوني أطول مفعولاً وتسكين متعدد الوسائط قبل نهاية الجراحة، وانتبه لفرط التألم المحرّض بالأفيون مع الجرعات العالية.

@atomoxetine
frm: كبسولات 10، 18، 25، 40، 60، 80، 100 ملغ (Strattera)
moa: مثبط انتقائي لناقل النورأدرينالين قبل المشبكي (NET)، فبيرتفع النورأدرينالين، والدوبامين بالقشرة الجبهية الأمامية (لأن NET هو اللي بيزيل الدوبامين هناك)، فبيتحسن الانتباه وضبط الاندفاع. ما بيرفع الدوبامين بالنواة المتكئة، فهو غير منبّه واحتمال إساءة استعماله قليل. ركيزة لـ CYP2D6: التعرض أعلى بحوالي 10 أضعاف عند بطيئي الأيض.
ind: فرط الحركة ونقص الانتباه (ADHD) للأطفال من 6 سنين والمراهقين والبالغين; ADHD لما المنشطات ما بتناسب: لزمات، إساءة استعمال، قلق
dose: لحد 70 كغ: ابدأ 0.5 ملغ/كغ يومياً، وبعد 3 أيام على الأقل ارفع لحوالي 1.2 ملغ/كغ يومياً | فوق 70 كغ والبالغين: ابدأ 40 ملغ يومياً، وبعد 3 أيام على الأقل ارفع لـ 80 ملغ | بعد 2–4 أسابيع إذا لزم: لحد 100 ملغ يومياً | طريقة الأخذ: مرة الصبح، أو مقسومة الصبح وآخر العصر؛ وابلعها كاملة | قصور كبدي متوسط: 50% من الجرعة؛ شديد: 25% | مع مثبطات CYP2D6 القوية: ضل على جرعة البداية 4 أسابيع قبل ما ترفع
max: 1.4 ملغ/كغ يومياً أو 100 ملغ يومياً، الأقل فيهم
tox: نعاس، هياج، تسرع قلب، رجفة، تشنجات.
anti: لا يوجد ترياق. علاج داعم ومراقبة تخطيط القلب؛ وفحم نشط بكير.
ade: قلة شهية، ألم بطن، غثيان; نعاس أو أرق; جفاف فم; زيادة النبض والضغط; صعوبة تبول ومشاكل جنسية (البالغين); عصبية
sade: أفكار انتحارية عند الأطفال والمراهقين (تحذير صندوقي); أذية كبد شديدة; مشاكل قلب خطيرة إذا في عيب بتركيب القلب; ذهان أو هوس; انتصاب مؤلم مستمر; وذمة وعائية
ci: مثبط MAO خلال 14 يوم; جلوكوما ضيقة الزاوية; ورم القواتم; مرض قلب أو أوعية شديد; فرط الحساسية
prec: اسأل عن تاريخ القلب وقيس الضغط قبل ما تبدأ; راقب المزاج بأول شهور وبعد تغيير الجرعة; النمو عند الأطفال; لا تفتح الكبسولة: بتهيّج العيون; ثنائي القطب
preg: بس إذا الفائدة أكبر من الخطر. الرضاعة: معلومات قليلة، تجنّبه إذا ممكن.
mon: النبض، الضغط، الوزن والطول، المزاج، وظائف الكبد إذا في أعراض
ix: الفلوكسيتين والباروكسيتين والبوبروبيون (CYP2D6): مستوى أعلى; مثبطات MAO: ممنوع; السالبوتامول (وريدي أو جرعة عالية): تسرع قلب أكثر; أدوية بتطوّل QT: بحذر; السودوإيفيدرين: ضغط أعلى
pearl: جهّز الأهل: بيحتاج 4–6 أسابيع ليعطي كل مفعوله. كثير بيوقفوه بكير لأنهم متوقعين يشتغل متل المنشطات.

@medroxyprogesterone
frm: حقن 150 ملغ/مل عضل (Depo-Provera)، 104 ملغ تحت الجلد؛ أقراص 2.5، 5، 10 ملغ (Provera)
moa: مشتق من 17α-هيدروكسي بروجستيرون، ناهض لمستقبل البروجستيرون. الإبرة المديدة: بتثبط موجهات الغدد التناسلية (موجة LH)، فبتتوقف الإباضة وبيثخن مخاط عنق الرحم وبتضمر البطانة؛ ونزول الإستراديول الناتج بيفسر فقدان كثافة العظم. الفموي: بيحوّل البطانة من تكاثرية لإفرازية وبيصير نزف انسحابي، وبيوازن الإستروجين بالعلاج الهرموني البديل.
ind: منع حمل لـ 3 شهور; انقطاع الدورة أو عدم انتظامها; حماية الرحم مع علاج الإستروجين; ألم بطانة الرحم المهاجرة; النزيف الغزير
dose: منع الحمل: 150 ملغ عضل عميق كل 12–13 أسبوع | البداية: أول 5 أيام من الدورة (أو أي يوم مع واقي 7 أيام) | إبرة متأخرة (أكثر من 13–15 أسبوع): استبعد الحمل، وواقي 7 أيام | انقطاع الدورة: 5–10 ملغ يومياً لـ 5–10 أيام | مع الإستروجين: 5–10 ملغ يومياً لـ 12–14 يوم كل شهر، أو 2.5 ملغ يومياً | بطانة الرحم المهاجرة: 10 ملغ ثلاث مرات يومياً لـ 90 يوم، أو الإبرة
max: إبرة 150 ملغ وحدة كل 12 أسبوع
tox: غثيان، نزيف، احتباس سوائل.
anti: لا يوجد ترياق. علاج داعم.
ade: نزيف مش منتظم، بعدين بتنقطع الدورة; زيادة وزن; صداع; تغير مزاج; ألم بالثدي; حب شباب
sade: نقص كثافة العظم (تحذير صندوقي); تأخر رجوع الخصوبة، حوالي 10 شهور; جلطات; زيادة بسيطة بخطر سرطان الثدي; ورم سحائي مع الاستعمال الطويل; صدمة تحسسية (نادر)
ci: سرطان ثدي حالي أو سابق; نزيف مهبلي بدون تفسير; جلطة أو سكتة أو احتشاء حالي; مرض كبد شديد; الحمل; فرط الحساسية
prec: أكثر من سنتين استعمال: وازن مع نقص العظم; كالسيوم وفيتامين D ورياضة; الاكتئاب; السكري; المراهقات واللي عندهم عوامل خطر للعظم
preg: ما بينستعمل بالحمل. مناسب مع الرضاعة، والأفضل بعد 6 أسابيع من الولادة.
mon: مواعيد الإبر، الوزن، الضغط، خطر العظم، المزاج
ix: الريفامبيسين والكاربامازيبين: الأقراص بتضعف، والإبرة بتتأثر قليل; اليوليبريستال: استني 5 أيام; الأمينوغلوتيثيميد: مستوى أقل
pearl: احكيلها من أول يوم: الدورة رح تتغير وكثير بتنقطع، وهاد متوقع ومش مضر.

@dutasteride
frm: كبسولات 0.5 ملغ (Avodart)؛ مع تامسولوسين 0.5/0.4 ملغ (Duodart، Combodart)
moa: مثبط مزدوج لإنزيم 5α-ريدكتاز النوع 1 و2 (الفيناسترايد أساساً النوع 2)، فبيقل تحويل التستوستيرون لديهيدروتستوستيرون (DHT بالدم بينزل أكثر من 90%)، وبيصغر حجم البروستات خلال شهور وبيقل خطر الاحتباس الحاد والجراحة، والـ PSA بينزل حوالي 50%. عمر النصف حوالي 5 أسابيع؛ ركيزة لـ CYP3A4.
ind: تضخم البروستات الحميد مع بروستات كبيرة; مع التامسولوسين للأعراض المتوسطة والشديدة; الصلع الذكوري (خارج النشرة بأغلب الدول)
dose: بالغين: 0.5 ملغ مرة يومياً، مع الأكل أو بدونه | مع التامسولوسين: 0.5/0.4 ملغ مرة يومياً، بعد نفس الوجبة بـ 30 دقيقة | متى بيبين التحسن: 3–6 شهور | قصور كلوي: بدون تعديل | قصور كبدي شديد: لا تستعمله
max: 0.5 ملغ يومياً
tox: جرعات لحد 40 ملغ يومياً لأسبوع ما عملت ضرر كبير.
anti: لا يوجد ترياق. علاج داعم.
ade: قلة الرغبة الجنسية; ضعف انتصاب; مشاكل قذف; كبر أو ألم بالثدي
sade: سرطان بروستات عالي الدرجة (مش مؤكد); اكتئاب; إشارة لقصور قلب مع حاصر α; حساسية شديدة (نادر)
ci: النساء والأطفال; قصور كبدي شديد; حساسية من مثبطات 5α-reductase
prec: الـ PSA بينزل حوالي 50% خلال 3–6 شهور: اضرب النتيجة بـ 2 للمقارنة; الحامل ممنوع تلمس كبسولة مسرّبة; ممنوع التبرع بالدم لحد 6 شهور بعد الإيقاف; كتلة أو إفراز من الثدي: راجع الطبيب; ابلعها كاملة: بتهيّج الفم
preg: ممنوع: بيضر الجنين الذكر. الرجال: استعمل واقي إذا الزوجة حامل أو ممكن تكون حامل.
mon: أعراض التبول، PSA بعد 6 شهور بعدين كل سنة، فحص البروستات
ix: الريتونافير والكيتوكونازول والفيراباميل: مستوى أعلى; حاصرات α: نزول ضغط إضافي مع التركيبة
pearl: اكتب «×2» جنب كل PSA لرجل بيوخذ دوتاستيرايد: الرقم اللي شكله طبيعي ممكن ما يكون طبيعي.

@eplerenone
frm: أقراص 25 ملغ، 50 ملغ (Inspra)
moa: مضاد انتقائي لمستقبلات القشرانيات المعدنية: بينافس الألدوستيرون بالنفرون البعيد وعضلة القلب والأوعية، فبيزيد طرح الصوديوم وبيحتبس البوتاسيوم وبيقل تليّف القلب. ألفته لمستقبلات الأندروجين والبروجستيرون قليلة، فالتثدي أقل من السبيرونولاكتون. ركيزة لـ CYP3A4.
ind: قصور قلب بعد احتشاء (LVEF ≤40%); قصور قلب مزمن، NYHA II (LVEF ≤35%); ارتفاع الضغط; بديل السبيرونولاكتون إذا عمل كبر بالثدي
dose: قصور القلب: 25 ملغ مرة يومياً، وارفع لـ 50 ملغ خلال 4 أسابيع إذا البوتاسيوم <5 ملمول/لتر | الضغط: 50 ملغ مرة يومياً، لحد 50 ملغ مرتين يومياً | تصفية 30–59: ابدأ 25 ملغ يوم بعد يوم (قصور القلب) | تصفية <30: لا تستعمله | بوتاسيوم 5.5–5.9: نزّل الجرعة للنص؛ و6 أو أكثر: وقّفه | مع مثبطات CYP3A4 المتوسطة: لحد 25 ملغ يومياً
max: 50 ملغ يومياً بقصور القلب؛ 100 ملغ يومياً بالضغط
tox: ارتفاع بوتاسيوم، نزول ضغط.
anti: لا يوجد ترياق. عالج ارتفاع البوتاسيوم: غلوكونات الكالسيوم، إنسولين مع دكستروز، ورابطات البوتاسيوم؛ وما بينشال بغسيل الكلى.
ade: ارتفاع البوتاسيوم; دوخة; إسهال; سعال; ارتفاع الكرياتينين
sade: ارتفاع بوتاسيوم خطير مع اضطراب نظم; أذية كلى; نزول ضغط شديد; وذمة وعائية (نادر)
ci: بوتاسيوم >5 ملمول/لتر بالبداية (النشرة الأمريكية >5.5); تصفية <30 مل/دقيقة; مثبطات CYP3A4 القوية: كيتوكونازول، إيتراكونازول، كلاريثروميسين، ريتونافير; مكملات بوتاسيوم أو مدر ثاني حافظ للبوتاسيوم; قصور كبدي شديد; للضغط: سكري نوع ثاني مع بيلة ألبومين دقيقة، أو تصفية <50 مل/دقيقة
prec: كبار السن، السكري، مرض الكلى; ممنوع بدائل الملح اللي فيها بوتاسيوم; وقّفه مؤقتاً مع الاستفراغ أو الإسهال
preg: بس إذا في حاجة واضحة (معلومات قليلة). الرضاعة: مش معروف، تجنّبه أو اختار دوا ثاني.
mon: البوتاسيوم والكرياتينين قبل، وبعد 3–7 أيام، وبعد شهر، بعدين كل 3–4 شهور؛ الضغط
ix: مثبطات ACE و ARB: ارتفاع بوتاسيوم; مثبطات CYP3A4 القوية: ممنوع; مضادات الالتهاب: أذية كلى وارتفاع بوتاسيوم; الكوتريموكسازول: ارتفاع بوتاسيوم; الليثيوم: سمية; الريفامبيسين والكاربامازيبين: تأثير أقل
pearl: فائدة على الوفيات بقصور القلب بعد الاحتشاء (EPHESUS) مع تثدي أقل من السبيرونولاكتون؛ وخطر فرط البوتاسيوم نفسه. افحص K⁺ بعد أسبوع وبعد شهر.

@lercanidipine
frm: أقراص 10 ملغ، 20 ملغ (Zanidip)؛ مع إنالابريل 10/10، 20/10 ملغ
moa: حاصر قنوات كالسيوم من الديهيدروبيريدينات: بيحصر قنوات Ca²⁺ من نوع L بالعضلات الملساء الوعائية، فبتقل المقاومة الوعائية الطرفية. ذائبيته العالية بالدهون بتخليه يتوزع بغشاء الخلية، فبدايته تدريجية ومفعوله أطول من عمر نصفه بالبلازما؛ ووذمة الكاحل أقل من الأملوديبين. ركيزة لـ CYP3A4 مع مرور أول عالي.
ind: ارتفاع الضغط الخفيف والمتوسط; ارتفاع الضغط لما الأملوديبين يعمل تورم رجلين
dose: بالغين: 10 ملغ مرة يومياً، قبل الأكل بـ 15 دقيقة على الأقل | الزيادة: 20 ملغ مرة يومياً بعد أسبوعين | كبار السن، قصور كلوي أو كبدي خفيف لمتوسط: ابدأ بحذر | GFR <30 أو قصور كبدي شديد: لا تستعمله
max: 20 ملغ يومياً
tox: توسع أوعية شديد، نزول ضغط، تسرع قلب؛ ومع جرعات عالية كثير بطء قلب.
anti: سوائل وريدية، غلوكونات الكالسيوم، رافعات ضغط؛ وما بينشال بغسيل الكلى. راقب 24 ساعة على الأقل.
ade: صداع; احمرار وسخونة بالوجه; تورم الكاحل; خفقان; دوخة
sade: نزول ضغط شديد; زيادة الذبحة (نادر); فرط حساسية; سائل غسيل بريتوني عكر
ci: انسداد مخرج البطين الأيسر; قصور قلب مش معالج; ذبحة غير مستقرة أو احتشاء خلال شهر; قصور كلوي أو كبدي شديد; مثبطات CYP3A4 القوية والسيكلوسبورين والجريب فروت; الحمل والرضاعة
prec: مرض العقدة الجيبية بدون بطارية; ضعف البطين الأيسر; خذه على معدة فاضية: الأكل الدسم بيرفع المستوى أربع أضعاف
preg: ما بينصح فيه. تجنّبه بالرضاعة.
mon: الضغط، النبض، تورم الرجلين
ix: الكيتوكونازول والإيتراكونازول والإريثروميسين والريتونافير: ممنوع; السيكلوسبورين وعصير الجريب فروت: ممنوع; الريفامبيسين والفينيتوين: تأثير أقل; الديجوكسين: راقب السمية; السيمفاستاتين: خذه المسا وهاد الصبح; الكحول: توسع أوعية أكثر
pearl: القاعدة عكس أدوية كثيرة: قبل الأكل بـ 15 دقيقة، كل يوم بنفس الوقت.

@ketorolac
frm: حقن 30 ملغ/مل؛ أقراص 10 ملغ (Toradol)؛ قطرة عين 0.4%، 0.5% (Acular)
moa: مضاد التهاب من زمرة حمض الأريل أسيتيك: مثبط قوي غير انتقائي لـ COX مع تفضيل لـ COX-1، فبيقل تصنيع البروستاغلاندينات وبيعطي تسكين قوي بيقلل الحاجة للأفيونات بدون تأثير على مستقبلاتها. تفضيله لـ COX-1 بيفسر خطره العالي على المعدة والكلى والنزف وحد الـ 5 أيام. بينطرح أساساً عن طريق الكلى.
ind: ألم حاد متوسط لشديد لفترة قصيرة: بعد العمليات والمغص الكلوي; التهاب وألم العين بعد عملية المي البيضا (قطرة); حكة حساسية العين (قطرة)
dose: بالغين <65، جرعة وحدة: 30 ملغ وريدي أو 60 ملغ عضل | بالغين <65، متكرر: 30 ملغ وريدي أو عضل كل 6 ساعات | ≥65 سنة أو <50 كغ أو قصور كلوي: 15 ملغ كل 6 ساعات | فموي، بس بعد الحقن: 10 ملغ كل 4–6 ساعات | قطرة العين: نقطة أربع مرات يومياً | المدة: مش أكثر من 5 أيام للحقن والأقراص مع بعض
max: 120 ملغ يومياً حقن (60 ملغ يومياً إذا ≥65 سنة أو <50 كغ أو قصور كلوي)؛ 40 ملغ يومياً فموي
tox: ألم معدة، استفراغ، نزيف، فشل كلوي، نعاس.
anti: لا يوجد ترياق. علاج داعم؛ وفحم نشط بكير؛ وما بينشال بغسيل الكلى.
ade: ألم معدة وغثيان; صداع; نعاس ودوخة; تورم; ألم مكان الإبرة; القطرة: حرقة
sade: نزيف وثقب بالمعدة (تحذير صندوقي); نزيف بعد العمليات; أذية كلى حادة; احتشاء وسكتة; صدمة تحسسية وتشنج قصبات; تفاعلات جلد شديدة
ci: قرحة أو نزيف هضمي حالي أو سابق; قصور كلوي متقدم أو جفاف; خطر نزيف عالي أو نزيف دماغ; قبل العمليات الكبيرة وحوالين عملية شرايين القلب; حساسية من الأسبرين أو مضادات الالتهاب; مع مضاد التهاب ثاني أو أسبرين أو بروبينيسيد أو بنتوكسيفيلين; المخاض والولادة
prec: صلّح نقص السوائل قبل الجرعة; كبار السن: نص الجرعة; ارتفاع الضغط وقصور القلب; ممنوع أكثر من 5 أيام; اعطي الوريدي على 15 ثانية على الأقل
preg: تجنّبه من الأسبوع 20؛ وممنوع بآخر ثلاث شهور والمخاض. الرضاعة: النشرة الأمريكية بتقول ممنوع.
mon: كمية البول، الكرياتينين، علامات النزيف، الضغط، عدد الأيام
ix: مضادات التهاب ثانية والأسبرين: ممنوع; مميعات الدم و SSRI: نزيف; البروبينيسيد: ممنوع; مثبطات ACE و ARB والمدرات: أذية كلى; الليثيوم والميثوتريكسات: سمية
pearl: عدّ الأيام على الملف: يوم 5 هو آخر يوم، الحقن والأقراص مع بعض.

@pethidine
frm: حقن 50 ملغ/مل، 100 ملغ/2 مل (Meperidine، Demerol)
moa: ناهض لمستقبل μ من الفينيل بيبيريدينات، قوته حوالي عُشر المورفين بالحقن، مع فعالية مضادة للمسكارين ومثبطة لاسترداد السيروتونين. بيتحول لنوربيثيدين، مستقلب محرّض للاختلاج (عمر نصفه 15–30 ساعة) بيتراكم بالقصور الكلوي وما بيعكسه النالوكسون.
ind: ألم حاد شديد لما باقي الأفيونات ما بتناسب; ألم الولادة (بالأماكن اللي لسا بتستعمله); الرجفة بعد التخدير
dose: بالغين، تحت الجلد أو عضل: 25–100 ملغ كل 4 ساعات (النشرة الأمريكية 50–150 ملغ كل 3–4 ساعات) | بالغين، وريدي بطيء: 25–50 ملغ | الولادة: 50–100 ملغ عضل، وكرر مرة بعد 1–3 ساعات | الرجفة: 12.5–25 ملغ وريدي | أطفال: 0.5–2 ملغ/كغ عضل | قصور كلوي أو كبدي وكبار السن: تجنّبه أو نص الجرعة، وبدون تكرار | المدة: مش أكثر من 48 ساعة
max: 600 ملغ بـ 24 ساعة، ولمدة 48 ساعة بالكثير
tox: نفس بطيء وغيبوبة؛ والنوربيثيدين: رجفة ونفضات عضل وتشنجات.
anti: النالوكسون بيعكس تثبيط التنفس بس مش التشنجات (وممكن يزيدها)، فاستعمل بنزوديازيبين إلها.
ade: غثيان واستفراغ; تعرق; دوخة; جفاف فم; نعاس; ألم مكان الإبرة
sade: تثبيط تنفس; تشنجات من النوربيثيدين; متلازمة السيروتونين; نزول ضغط; اعتماد وإساءة استعمال
ci: مثبط MAO خلال 14 يوم: ممكن يقتل; تثبيط تنفس شديد; قصور كلوي شديد; علوص شللي; ارتفاع ضغط الدماغ; فرط الحساسية
prec: مش للألم المزمن ولا ألم السرطان; كبار السن ومرضى المنجلي: تشنجات; دوا مراقب وعالي الخطورة; الصرع; ألم المرارة: ما إله أفضلية حقيقية على المورفين
preg: بالولادة بيثبط تنفس المولود، وأسوأ إشي إذا انعطى قبل الولادة بـ 1–3 ساعات. الرضاعة: تجنّب الجرعات المتكررة.
mon: التنفس، التهدئة، الألم، الرجفة أو النفضات، مجموع الجرعة بـ 24 ساعة
ix: مثبطات MAO واللينزوليد: ممنوع; مضادات SSRI و SNRI والترامادول: متلازمة السيروتونين; البنزوديازيبينات والكحول: تثبيط تنفس قاتل; الريتونافير والفينيتوين: نوربيثيدين أكثر
pearl: رعاش أو رمع عضلي أو هياج جديد بعد 24–48 ساعة بيدل على تراكم النوربيثيدين: وقّفه وحوّل لأفيوني ثاني. لا تعطي نالوكسون لأنه ممكن يكشف الاختلاج.

@lidocaine-adrenaline
frm: حقن ليدوكايين 1% أو 2% مع أدرينالين 1:200,000، 1:100,000 أو 1:80,000 (أمبولات أسنان)
moa: الليدوكايين (مخدر موضعي أميدي) بيحصر قنوات Na⁺ المعتمدة على الجهد من الجهة الداخلية للمحوار، فبيمنع زوال الاستقطاب ونقل السيالة. الأدرينالين بيقبض الأوعية عن طريق α1، فبيبطئ الامتصاص الجهازي وبيطوّل الإحصار وبينزّل ذروة التركيز بالبلازما وبيقلل النزف بساحة العمل.
ind: تخدير الأسنان; تخدير موضعي للجروح والعمليات الصغيرة; حصار الأعصاب وفوق الجافية
dose: الأسنان، بالغين: 1–2 أمبولة (1.8 مل، 2% = 36 ملغ للوحدة) حسب الحاجة | تخدير موضعي: أقل حجم بيكفي، حسب المنطقة | أطفال: لحد 4.4 ملغ/كغ للأسنان (7 ملغ/كغ أقصى حد ببعض النشرات) | بداية المفعول: 2–5 دقايق؛ والخدر بيضل 2–4 ساعات أو أكثر بالأنسجة الطرية | مرض القلب: خلي الأدرينالين لحد 0.04 ملغ (حوالي أمبولتين 1:100,000)
max: ليدوكايين 7 ملغ/كغ لحد 500 ملغ مع الأدرينالين (4.5 ملغ/كغ لحد 300 ملغ بدونه)؛ أدرينالين 0.2 ملغ للبالغ السليم
tox: خدر لسان، طنين، طعم معدني، بعدين تشنجات ونزول ضغط واضطراب نظم وتوقف قلب.
anti: وقّف الحقن، أكسجين، بنزوديازيبين للتشنجات، مستحلب دهني 20% بجرعة 1.5 مل/كغ دفعة بعدين تسريب.
ade: خفقان وتوتر ورجفة من الأدرينالين; ألم وقت الحقن; صداع; عض الشفة أو اللسان وقت الخدر
sade: سمية جهازية; تلف أنسجة إذا التروية ضعيفة; ارتفاع ضغط شديد; ميتهيموغلوبين (نادر); حساسية، ومنها للسلفيت
ci: حساسية من مخدرات الأميد أو السلفيت; ضغط شديد مش مضبوط أو احتشاء قريب أو اضطراب نظم خطير; الحقن بالوريد; تروية ضعيفة بمكان الحقن
prec: اسحب قبل ما تحقن واحقن ببطء; الأصابع والأنف والأذن والقضيب: تقليدياً بنتجنبها، وتراكيز قليلة بس للخبراء; نشاط الدرقية; الأطفال: بدون أكل لحد ما يروح الخدر; احفظه بعيد عن الضو
preg: ممكن وقت الحاجة. مناسب مع الرضاعة.
mon: احكي مع المريض وقت الحقن، النبض، الضغط، مجموع الجرعة
ix: حاصرات بيتا غير الانتقائية (بروبرانولول): ضغط عالي شديد ونبض بطيء; مضادات الاكتئاب ثلاثية الحلقات: تأثير أدرينالين أقوى; غازات التخدير: اضطراب نظم; مخدرات موضعية ثانية: الجرعات بتنجمع; السيميتيدين: مستوى ليدوكايين أعلى
pearl: قلب بيدق بسرعة بعد إبرة الأسنان بدقيقة غالباً من الأدرينالين مش حساسية: اكتبها هيك بالملف.

@lincomycin
frm: كبسولات 500 ملغ؛ حقن 300 ملغ/مل (Lincocin)
moa: من اللينكوزاميدات: بيرتبط بـ 23S rRNA بالوحدة 50S، فبيثبط نقل الببتيديل وتصنيع البروتين (كابح لنمو البكتيريا). فعال على المكورات إيجابية الغرام واللاهوائيات؛ مقاومة متصالبة كاملة مع الكليندامايسين وجزئية مع الماكروليدات (مثيلة MLSB).
ind: التهابات شديدة من العنقوديات والعقديات والمكورات الرئوية عند اللي عندهم حساسية بنسلين; التهابات العظم والمفاصل; التهابات الأسنان والأنسجة الطرية
dose: فموي، بالغين: 500 ملغ كل 8 ساعات (كل 6 ساعات إذا شديد)، قبل الأكل بساعة أو بعده بساعتين | عضل، بالغين: 600 ملغ كل 24 ساعة (كل 12 ساعة إذا شديد) | وريدي، بالغين: 600 ملغ–1 غ كل 8–12 ساعة، مخفف وعلى ساعة على الأقل لكل غرام | أطفال >شهر، فموي: 30–60 ملغ/كغ يومياً على 3–4 جرعات | أطفال >شهر، حقن: 10–20 ملغ/كغ يومياً | قصور كلوي شديد: 25–30% من الجرعة المعتادة
max: وريدي 8 غ يومياً بالالتهاب اللي بيهدد الحياة
tox: إسهال، استفراغ؛ وتوقف قلب إذا انحقن بسرعة وبدون تخفيف.
anti: لا يوجد ترياق. علاج داعم؛ وما بينشال بغسيل الكلى.
ade: إسهال وغثيان; مغص; طفح وحكة; فطريات مهبلية; ألم مكان الإبرة
sade: التهاب قولون من Clostridioides difficile (تحذير صندوقي); صدمة تحسسية; تفاعلات جلد شديدة; توقف قلب مع الحقن الوريدي السريع; نزول كريات الدم البيضا أو الصفائح
ci: حساسية من اللينكومايسين أو الكليندامايسين; التهاب السحايا: ما بيدخل السائل الشوكي منيح; حديثي الولادة (فيه benzyl alcohol بالحقن)
prec: التهاب قولون سابق; مرض كبد أو كلى شديد; ممنوع دفعة وريدية بدون تخفيف; مش للالتهابات الفيروسية أو البسيطة; الوهن العضلي
preg: بس إذا لازم (فيه benzyl alcohol بالحقن). الرضاعة: بيمر بالحليب، والأفضل بديل أو راقب الطفل من الإسهال.
mon: البراز، CBC ووظائف الكبد بالكورسات الطويلة، الضغط وقت التسريب
ix: الكاولين: بيمنع الامتصاص، افصل ساعتين أو أكثر; مرخيات العضل: تأثير أقوى; الإريثروميسين: بيعاكسوا بعض; حبوب منع الحمل: انتبه مع الإسهال
pearl: إسهال شديد وقت الكورس أو حتى بعده بأسابيع يعني وقّف وافحص C. difficile، ولا تصرف لوبيرامايد.

@calcium-folinate
frm: أقراص 15 ملغ؛ حقن 10 ملغ/مل (Leucovorin)
moa: فولات مختزل (5-فورميل تتراهيدروفولات) بيدخل دورة الفولات بدون حاجة لإنزيم DHFR، فبيتجاوز إحصار الميثوتركسات وبيرجّع تصنيع الثايميديلات والبيورينات بالخلايا الطبيعية (إنقاذ). مع الفلورويوراسيل بيرفع 5,10-ميثيلين تتراهيدروفولات اللي بيثبّت معقد FdUMP مع thymidylate synthase، فبتزيد السمّية الخلوية.
ind: إنقاذ بعد جرعة ميثوتريكسات عالية; جرعة ميثوتريكسات زائدة; سرطان القولون والمستقيم مع الفلورويوراسيل; فقر دم ضخم الأرومات من نقص الفولات; سمية نقي العظم من البيريميثامين أو التريميثوبريم
dose: الإنقاذ: 15 ملغ (حوالي 10 ملغ/م²) كل 6 ساعات، وابدأ بعد 24 ساعة من بداية تسريب الميثوتريكسات، لحد ما يصير المستوى <0.05–0.1 ميكرومول/لتر | جرعة ميثوتريكسات زائدة: بأسرع وقت، وجرعته على الأقل قد جرعة الميثوتريكسات | مستوى ميثوتريكسات عالي أو أذية كلى: 100 ملغ/م² كل 3–6 ساعات حسب البروتوكول | مع الفلورويوراسيل: 20–400 ملغ/م² وريدي قبله، حسب البروتوكول | جرعات فموية فوق 25 ملغ: اعطيها حقن لأنه الامتصاص محدود
max: سرعة الوريدي مش أكثر من 160 ملغ بالدقيقة (لأنه فيه كالسيوم)
tox: قليلة كثير لحاله؛ وممكن يلغي تأثير مضادات الفولات.
anti: ما بيحتاج ترياق.
ade: غثيان; إسهال وتقرح فم مع الفلورويوراسيل; حرارة (نادر)
sade: إسهال شديد وممكن قاتل مع الفلورويوراسيل عند كبار السن; تفاعل تحسسي; تشنجات عند مرضى الصرع (نادر)
ci: فقر الدم الخبيث أو فقر دم من نقص B12 لحاله; الحقن داخل القراب: ممكن يقتل; فرط الحساسية
prec: لا تأخره بعد جرعة ميثوتريكسات عالية: كل ساعة بتفرق; لا تخلطه بنفس الخط مع الفلورويوراسيل أو البيكربونات; خلي البول قلوي وكثير وقت الإنقاذ; الصرع
preg: ممكن وقت الحاجة. مناسب مع الرضاعة.
mon: مستوى الميثوتريكسات والكرياتينين كل يوم وقت الإنقاذ؛ CBC والإسهال مع الفلورويوراسيل
ix: الفلورويوراسيل والكابسيتابين: سمية أكثر; الفينيتوين والفينوباربيتال والبريميدون: مستواهم بينزل وبتصير تشنجات; الكوتريموكسازول بذات رئة HIV: فشل العلاج; الميثوتريكسات: بينعكس تأثيره
pearl: حمض الفوليك مش بديل هون: الميثوتريكسات بيمنع تفعيله. وبالإنقاذ بس حمض الفولينيك اللي بيشتغل.
"""
