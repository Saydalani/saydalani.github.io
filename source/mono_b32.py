# Batch 32 – Al-Bashir: sevoflurane, tofacitinib, fludrocortisone, perampanel, fluticasone, ferrous sulfate, lacosamide, somatropin, dinoprostone, imipramine, human insulin, ranolazine
EN = r"""
@sevoflurane
frm: Volatile liquid for inhalation 250 mL bottle (Sevorane, Sevoflurane Baxter) — used via a calibrated vaporiser
moa: Halogenated ether inhalational anaesthetic: enhances GABA-A and glycine receptors and inhibits NMDA and neuronal nicotinic receptors → unconsciousness and immobility; low blood solubility gives fast induction and emergence; non-pungent, so suitable for gas induction.
ind: Induction of general anaesthesia (especially inhalational induction in children); Maintenance of general anaesthesia in adults and children
dose: Induction: up to 8% inspired in oxygen (± nitrous oxide), reduce once asleep | Maintenance: 0.5–3% inspired, titrated to depth (MAC about 2% in adults, 2.5–3.3% in infants and children) | Elderly: lower concentrations (MAC falls with age) | Fresh gas flow: at least 1 L/min (≥2 L/min for long cases) to limit compound A
max: Titrated to effect; MAC-hours at low flow limited by compound A concerns
tox: Excess depth: hypotension, respiratory depression, bradycardia, cardiac arrest.
anti: No antidote. Stop the agent, ventilate with 100% oxygen, support circulation.
ade: Hypotension; Nausea and vomiting; Emergence agitation (children); Cough and breath-holding (less than other agents); Shivering; Bradycardia
sade: Malignant hyperthermia; Hyperkalaemia in myopathies (Duchenne); QT prolongation; Seizure-like activity at high concentrations (children); Hepatitis (very rare); Renal concerns from compound A or fluoride (theoretical)
ci: Known or suspected susceptibility to malignant hyperthermia; Hypersensitivity to halogenated anaesthetics; History of unexplained hepatitis after halogenated anaesthetic
prec: Raised intracranial pressure; Long QT syndrome; Renal impairment; Neuromuscular disease; Desiccated CO₂ absorbent (heat and carbon monoxide); Pregnancy at delivery (uterine relaxation)
preg: Used for caesarean under general anaesthesia (relaxes the uterus — bleeding risk at high doses). Breastfeeding can resume once the mother is awake.
mon: End-tidal agent concentration, BP, ECG, SpO₂, end-tidal CO₂, temperature (malignant hyperthermia), depth monitoring if available
ix: Opioids, benzodiazepines, nitrous oxide — lower MAC needed; Non-depolarising muscle relaxants — enhanced block; Suxamethonium — malignant hyperthermia trigger; QT-prolonging drugs — additive; Adrenaline infiltration — arrhythmias (less than halothane)
pearl: Sevoflurane's sweet smell and no airway irritation make it the agent of choice for gas induction in children — the "mask induction" drug.

@tofacitinib
frm: Tablets 5 mg, 10 mg; extended-release tablets 11 mg (Xeljanz)
moa: Oral JAK inhibitor (mainly JAK1 and JAK3): blocks cytokine signalling through the JAK–STAT pathway (IL-2, IL-6, IL-7, IL-15, IL-21, interferons) → reduced lymphocyte activation and inflammation.
ind: Moderate–severe rheumatoid arthritis (after inadequate response to DMARDs); Psoriatic arthritis; Ankylosing spondylitis; Moderate–severe ulcerative colitis; Polyarticular juvenile idiopathic arthritis
dose: Rheumatoid / psoriatic arthritis, ankylosing spondylitis: 5 mg twice daily (or XR 11 mg once daily), with or without methotrexate | Ulcerative colitis induction: 10 mg twice daily for 8 weeks (up to 16), then 5 mg twice daily | Moderate–severe renal or hepatic impairment, or strong CYP3A4 inhibitors: 5 mg once daily | Do not start if lymphocytes <500, neutrophils <1000 or Hb <9 g/dL
max: 10 mg twice daily (UC induction only); 5 mg twice daily otherwise
tox: Limited data; expect cytopenias and infection.
anti: No antidote. Supportive care.
ade: Upper respiratory tract infections; Headache; Diarrhoea; Nasopharyngitis; Raised cholesterol (LDL and HDL); Raised liver enzymes and CK
sade: Serious infections, including TB reactivation and herpes zoster; Major cardiovascular events (MI, stroke) in older smokers; Venous and pulmonary thromboembolism; Malignancy (lymphoma, lung cancer); Gastrointestinal perforation; Lymphopenia, neutropenia, anaemia; Interstitial lung disease
ci: Active serious infection including active TB; Severe hepatic impairment; Pregnancy and breastfeeding; Absolute lymphocytes <500, neutrophils <1000 or Hb <8–9 g/dL
prec: Age ≥65, smokers, cardiovascular risk factors — use only if no suitable alternative (boxed warning); History of VTE; Diverticulitis; Screen for TB, hepatitis B and C before starting; Avoid live vaccines (vaccinate for zoster beforehand)
preg: Avoid; use contraception during and for 4 weeks after. Avoid breastfeeding (and for 18 hours after the last dose).
mon: Lymphocytes, neutrophils, Hb at baseline, 4–8 weeks, then every 3 months; lipids at 8 weeks; LFTs; TB screening; signs of infection and thrombosis
ix: Strong CYP3A4 inhibitors (ketoconazole), fluconazole — halve the dose; Rifampicin and other strong inducers — loss of effect (avoid); Biologic DMARDs, azathioprine, ciclosporin — avoid (immunosuppression); Live vaccines — avoid
pearl: Check zoster vaccination before tofacitinib — shingles is the infection JAK inhibitors are most known for.

@fludrocortisone
frm: Tablets 0.1 mg (Florinef, Astonin H)
moa: Synthetic corticosteroid with strong mineralocorticoid action: stimulates sodium reabsorption and potassium excretion in the distal tubule → expands plasma volume; minimal glucocorticoid effect at usual doses.
ind: Primary adrenal insufficiency (Addison's disease) with hydrocortisone; Congenital adrenal hyperplasia (salt-wasting); Orthostatic hypotension (off-label, second line); Septic shock adjunct with hydrocortisone (some protocols)
dose: Addison's disease: 50–200 mcg once daily (usual 100 mcg), adjusted by BP, potassium and renin | Salt-wasting CAH (infants): 50–300 mcg/day with salt supplements | Orthostatic hypotension: 100–300 mcg once daily | Septic shock (off-label): 50 mcg once daily via NG tube for 7 days with hydrocortisone
max: 300–400 mcg/day typically
tox: Hypertension, oedema, hypokalaemia, heart failure.
anti: No antidote. Stop or reduce; correct potassium.
ade: Fluid retention and oedema; Hypertension; Hypokalaemia; Headache; Weight gain
sade: Heart failure; Severe hypokalaemia (muscle weakness, arrhythmia); Hypertensive crisis; Glucocorticoid effects at high doses
ci: Systemic fungal infection; Hypersensitivity
prec: Heart failure, hypertension, renal disease, oedema; Hypokalaemia — correct first; Elderly; Do not stop in Addison's disease
preg: Continue in Addison's disease (dose may need adjustment). Compatible with breastfeeding.
mon: BP (lying and standing), potassium and sodium, plasma renin activity (Addison's), weight and oedema
ix: Diuretics (loop, thiazide), amphotericin B — additive hypokalaemia; Digoxin — toxicity with hypokalaemia; Enzyme inducers (rifampicin, phenytoin) — reduced effect; NSAIDs — more fluid retention
pearl: In Addison's disease, a high renin level or salt craving means the fludrocortisone dose is too low.

@perampanel
frm: Tablets 2 mg, 4 mg, 6 mg, 8 mg, 10 mg, 12 mg; oral suspension 0.5 mg/mL (Fycompa)
moa: Selective non-competitive antagonist of the AMPA glutamate receptor on post-synaptic neurons → reduces excitatory neurotransmission; long half-life (~105 hours) allows once-daily bedtime dosing.
ind: Focal seizures with or without secondary generalisation (adjunct or monotherapy, age ≥4 years); Primary generalised tonic-clonic seizures (adjunct, age ≥7–12 years per label)
dose: Start 2 mg once daily at bedtime | Increase by 2 mg/day at intervals of at least 1 week (2 weeks if not on enzyme inducers) | Maintenance: 4–8 mg once daily at bedtime | With enzyme-inducing antiepileptics (carbamazepine, phenytoin, oxcarbazepine): start 4 mg, faster titration | Mild–moderate hepatic impairment: max 8 mg, titrate every 2 weeks
max: 12 mg/day
tox: Confusion, aggression, agitation, dizziness, ataxia, somnolence.
anti: No antidote. Supportive care; long half-life — prolonged observation.
ade: Dizziness; Somnolence; Irritability; Ataxia and falls; Weight gain; Fatigue; Blurred vision
sade: Serious psychiatric reactions — aggression, hostility, homicidal ideation (boxed warning); Suicidal ideation; DRESS; Falls and injuries
ci: Hypersensitivity to perampanel
prec: History of psychiatric illness or aggression — warn family; Elderly (falls); Severe hepatic or renal impairment — not recommended; Alcohol — worsens behavioural effects; Driving until response known
preg: Limited data; use if benefit outweighs risk; reduces efficacy of levonorgestrel contraceptives at 12 mg. Breastfeeding: limited data — weigh benefit.
mon: Seizure frequency, mood and behaviour (especially in the first 6 weeks), weight, falls
ix: Carbamazepine, oxcarbazepine, phenytoin — halve or more perampanel levels; Levonorgestrel contraceptives — reduced efficacy at 12 mg/day; Alcohol and CNS depressants — additive sedation and aggression; Strong CYP3A4 inducers (rifampicin, St John's wort) — reduced levels
pearl: Tell families to watch for anger or aggression in the first weeks of perampanel — it is the drug's most important warning.

@fluticasone
frm: Inhaler (MDI) 50, 125, 250 mcg/dose; Accuhaler/Diskus 100, 250, 500 mcg; nasal spray 50 mcg (propionate) or 27.5 mcg (furoate) per spray (Flixotide, Flixonase, Avamys)
moa: Potent topical corticosteroid: binds glucocorticoid receptors in the airway and nasal mucosa → suppresses inflammatory cytokines, eosinophils and mast cells; very low oral bioavailability (<1%).
ind: Asthma (maintenance, inhaled); COPD (in combination with a LABA); Allergic rhinitis, seasonal and perennial (nasal); Nasal polyps (nasal drops or spray)
dose: Asthma (inhaled propionate): adults 100–500 mcg twice daily according to severity; children 4–16 years 50–100 mcg twice daily (via spacer) | Allergic rhinitis (propionate spray): adults and children ≥12 years 2 sprays per nostril once daily (up to twice), reduce to 1 spray once controlled; children 4–11 years 1 spray per nostril daily | Fluticasone furoate (Avamys): adults 2 sprays per nostril once daily; children 6–11 years 1 spray per nostril | Rinse mouth after each inhaled dose
max: Inhaled 1000 mcg twice daily (adults, specialist); nasal 400 mcg/day
tox: Chronic excess: adrenal suppression, Cushingoid features, growth delay.
anti: No antidote. Reduce the dose gradually.
ade: Oral thrush and hoarseness (inhaled); Cough and throat irritation; Nosebleeds and nasal dryness (spray); Headache; Unpleasant taste or smell
sade: Adrenal suppression (high doses, especially with CYP3A4 inhibitors); Growth slowing in children; Pneumonia in COPD; Cataract and glaucoma; Nasal septal perforation (rare); Paradoxical bronchospasm
ci: Hypersensitivity; Not for acute asthma attacks (not a reliever)
prec: Ritonavir, cobicistat, ketoconazole — systemic steroid effects; Children — monitor height; Untreated infections (TB, fungal, herpes of the eye); Recent nasal surgery or trauma
preg: Inhaled and nasal use acceptable (well-controlled asthma is the priority). Compatible with breastfeeding.
mon: Asthma control and inhaler technique; height in children; oral thrush; eye checks on long-term high doses
ix: Ritonavir, cobicistat — Cushing's syndrome and adrenal suppression (avoid); Ketoconazole, itraconazole, clarithromycin — raised systemic levels; Other corticosteroids — cumulative steroid load
pearl: Inhaled fluticasone works over days, not minutes — the blue reliever stays for attacks, and rinsing the mouth prevents thrush.

@ferrous-sulfate
frm: Tablets 200 mg (65 mg elemental iron); modified-release tablets; oral drops and syrup (e.g., 125 mg/mL = 25 mg iron/mL) (Ferro-Gradumet, Feospan, Fer-In-Sol)
moa: Oral ferrous iron: absorbed in the duodenum (better on an empty stomach and with vitamin C) → replenishes haemoglobin and iron stores (ferritin).
ind: Iron-deficiency anaemia (treatment); Prevention of iron deficiency in pregnancy, preterm infants and other at-risk groups
dose: Adults (treatment): 65 mg elemental iron (one 200 mg tablet) once daily or on alternate days — better tolerated and absorbed than several daily doses | Adults (prevention): 65 mg once daily | Children (treatment): 3 mg/kg elemental iron once daily (max 6 mg/kg/day or 200 mg/day) | Duration: continue 3 months after Hb normalises to refill stores | Take 1 hour before meals with water or orange juice; with food if GI upset
max: 200 mg elemental iron/day (adults)
tox: Children: >20 mg/kg elemental iron toxic, >60 mg/kg potentially fatal — vomiting, bloody diarrhoea, shock, metabolic acidosis, liver failure.
anti: Deferoxamine IV for severe poisoning (serum iron >500 mcg/dL or shock/acidosis); whole-bowel irrigation if tablets seen on X-ray; charcoal does not bind iron.
ade: Black stools (harmless); Constipation; Nausea and epigastric pain; Diarrhoea; Metallic taste; Tooth staining (liquids)
sade: Severe toxicity in accidental overdose in children; Oesophageal ulceration (tablet lodged); Mucosal injury in IBD
ci: Haemochromatosis and iron overload; Anaemia not due to iron deficiency (haemolytic, thalassaemia trait without iron deficiency); Repeated blood transfusions
prec: Keep out of reach of children — leading cause of fatal poisoning in young children; Inflammatory bowel disease, peptic ulcer; Confirm iron deficiency (ferritin) before long-term use; Liquids — dilute and use a straw (teeth staining)
preg: Recommended for treatment and prevention of deficiency. Compatible with breastfeeding.
mon: Hb after 2–4 weeks (expect rise ~1–2 g/dL in 3–4 weeks), ferritin after 3 months, reticulocytes; adherence and GI tolerance
ix: Antacids, PPIs, calcium, tea, coffee, milk — reduce iron absorption (separate by 2 hours); Tetracyclines, fluoroquinolones — mutual chelation (separate 2–4 hours); Levothyroxine — reduced absorption (separate 4 hours); Levodopa, methyldopa, bisphosphonates — reduced absorption; Vitamin C — increases absorption
pearl: Alternate-day iron is absorbed better and causes fewer side effects than taking it twice daily — less is more.

@lacosamide
frm: Tablets 50 mg, 100 mg, 150 mg, 200 mg; syrup 10 mg/mL; injection 10 mg/mL (Vimpat)
moa: Antiepileptic that enhances slow inactivation of voltage-gated sodium channels → stabilises hyperexcitable neuronal membranes without affecting normal firing.
ind: Focal seizures with or without secondary generalisation (monotherapy or adjunct, age ≥2 years per label); Primary generalised tonic-clonic seizures (adjunct); Status epilepticus (off-label, second line IV)
dose: Adults (adjunct): 50 mg twice daily, increase by 50 mg twice daily weekly to 100–200 mg twice daily | Adults (monotherapy): 100 mg twice daily, up to 150–300 mg twice daily | Loading (when needed): 200 mg single dose, then 100 mg twice daily 12 hours later | Children <50 kg: 1 mg/kg twice daily, increase weekly to 3–6 mg/kg twice daily (weight-based) | IV: same dose as oral over 15–60 minutes | Severe renal impairment (CrCl ≤30) or mild–moderate hepatic impairment: max 250 mg/day
max: 400 mg/day adjunct; 600 mg/day monotherapy
tox: Dizziness, nausea, seizures, PR prolongation, AV block, cardiogenic shock.
anti: No antidote. Supportive care; haemodialysis removes about 50%.
ade: Dizziness; Headache; Nausea; Diplopia and blurred vision; Ataxia; Fatigue
sade: PR prolongation and AV block; Atrial fibrillation or flutter; Syncope; Suicidal ideation; DRESS; Hepatitis (rare)
ci: Second- or third-degree AV block; Hypersensitivity to lacosamide or peanut or soya (syrup)
prec: Cardiac conduction problems, severe heart disease, sodium-channel drugs; Elderly (dizziness and falls); Severe renal or hepatic impairment; Withdraw gradually (over ≥1 week)
preg: Limited data; use if needed with folic acid. Breastfeeding: limited data — monitor the infant for sedation.
mon: ECG (PR interval) before and after titration in cardiac disease or with other PR-prolonging drugs; seizure control; mood; dizziness
ix: Other PR-prolonging drugs (carbamazepine, beta-blockers, verapamil, pregabalin) — additive conduction effects; Class I antiarrhythmics — additive sodium-channel block; CNS depressants — additive dizziness
pearl: Lacosamide has few drug interactions but can prolong the PR interval — check an ECG in anyone with heart disease.

@somatropin
frm: Injection (pens and cartridges) 5 mg, 6 mg, 10 mg, 12 mg (15 IU, 18 IU, 30 IU, 36 IU) (Genotropin, Norditropin, Omnitrope, Saizen); once-weekly analogues: somapacitan, somatrogon
moa: Recombinant human growth hormone: stimulates hepatic IGF-1 production → linear bone growth (open epiphyses), protein synthesis, lipolysis and anti-insulin effects.
ind: Growth hormone deficiency in children and adults; Turner syndrome; Prader–Willi syndrome; Chronic kidney disease with growth failure; Short children born small for gestational age; Noonan syndrome and SHOX deficiency (per label)
dose: Children (GHD): 0.025–0.035 mg/kg/day (0.7–1 mg/m²/day) SC at bedtime | Turner syndrome / SGA / CKD: 0.045–0.067 mg/kg/day SC | Prader–Willi: 0.035 mg/kg/day (max 2.7 mg/day) | Adults (GHD): start 0.15–0.3 mg/day, titrate by IGF-1 (usual 0.2–0.5 mg/day) | Rotate injection sites; give at bedtime
max: Per indication; titrate to keep IGF-1 within the age-specific normal range
tox: Long-term excess: acromegaly features, hyperglycaemia, fluid retention.
anti: No antidote. Reduce or stop.
ade: Injection-site reactions and lipoatrophy; Headache; Arthralgia and myalgia; Peripheral oedema (adults); Carpal tunnel syndrome
sade: Benign intracranial hypertension (headache, vision changes, vomiting); Slipped capital femoral epiphysis (limp, hip or knee pain); Worsening scoliosis; Hyperglycaemia and diabetes; Hypothyroidism unmasked; Sleep apnoea and sudden death in obese Prader–Willi patients; Pancreatitis
ci: Active malignancy or tumour activity; Closed epiphyses (for growth promotion); Acute critical illness (after open-heart or abdominal surgery, multiple trauma, respiratory failure); Proliferative or severe non-proliferative diabetic retinopathy; Prader–Willi with severe obesity or severe respiratory impairment
prec: History of cancer (monitor for recurrence); Diabetes; Hypothyroidism and adrenal insufficiency (check and treat); Scoliosis; Prader–Willi — sleep study and weight control first
preg: Usually stopped in pregnancy (placental GH takes over). Breastfeeding: limited data — usually acceptable.
mon: Height velocity every 3–6 months, IGF-1, glucose and HbA1c, thyroid function, bone age, fundoscopy if headache, hip and spine examination
ix: Glucocorticoids — reduce growth response; Insulin and oral antidiabetics — may need dose increase; Oestrogen (oral) — higher GH dose needed; Thyroxine — GH may unmask hypothyroidism; Antiepileptics, ciclosporin (CYP-metabolised) — clearance may increase
pearl: A child on growth hormone who starts limping needs an urgent hip check — slipped capital femoral epiphysis.

@dinoprostone
frm: Vaginal insert 10 mg controlled release over 24 h (Propess); vaginal gel 1 mg, 2 mg; vaginal tablets 3 mg (Prostin E2); endocervical gel 0.5 mg (Prepidil)
moa: Prostaglandin E2: softens, effaces and dilates the cervix (collagen breakdown) and stimulates myometrial contraction → cervical ripening and labour induction.
ind: Cervical ripening and induction of labour at or near term; Termination of pregnancy and management of missed miscarriage or intrauterine fetal death (per local protocols)
dose: Propess insert: one 10 mg insert in the posterior fornix, remove after 24 hours (or earlier at onset of active labour, rupture of membranes, hyperstimulation or fetal distress) | Prostin gel: nulliparous with unfavourable cervix 2 mg, others 1 mg; may repeat 1–2 mg after 6 hours | Vaginal tablet: 3 mg, then 3 mg after 6–8 hours if needed | Allow ≥30 minutes after removing the insert (6 hours after gel or tablet) before starting oxytocin
max: Gel: 4 mg total (nulliparous with unfavourable cervix) or 3 mg (others); tablets 6 mg; one Propess insert
tox: Uterine hyperstimulation (tachysystole, hypertonus), fetal distress, uterine rupture.
anti: Remove the insert or wash out gel; terbutaline 250 mcg SC for hyperstimulation; left lateral position, oxygen, IV fluids.
ade: Uterine hyperstimulation; Abnormal fetal heart rate; Nausea, vomiting and diarrhoea; Fever; Vaginal warmth or irritation; Back pain
sade: Uterine rupture; Fetal distress and hypoxia; Amniotic fluid embolism; Postpartum haemorrhage; Disseminated intravascular coagulation (rare)
ci: Previous caesarean section or major uterine surgery; Malpresentation, cephalopelvic disproportion, placenta praevia; Fetal distress; Unexplained vaginal bleeding; Grand multiparity (≥5 deliveries for some products); Active labour or when oxytocin is running; Ruptured membranes (some products)
prec: Asthma, glaucoma, epilepsy; Multiple pregnancy; Ruptured membranes; Hepatic or renal impairment; Continuous CTG monitoring is required
preg: Used in pregnancy for labour induction only, in hospital with CTG. Not relevant to breastfeeding.
mon: Continuous CTG (fetal heart rate and contractions), Bishop score, maternal vital signs
ix: Oxytocin — hyperstimulation if given together (wait ≥30 minutes after insert removal); NSAIDs — may blunt the effect
pearl: Pull the Propess insert out by its tape as soon as there is hyperstimulation — that is the reason it is a removable insert.

@imipramine
frm: Tablets 10 mg, 25 mg (Tofranil)
moa: Tricyclic antidepressant: inhibits reuptake of noradrenaline and serotonin; also anticholinergic, antihistamine and α1-blocking; in enuresis it increases bladder capacity and alters sleep arousal.
ind: Depression; Nocturnal enuresis in children ≥6 years (when other measures fail); Neuropathic pain (off-label); Panic disorder (off-label)
dose: Depression (adults): 25 mg up to three times daily, increase to 150–200 mg/day (single bedtime dose possible) | Elderly: start 10 mg/day, up to 30–50 mg/day | Enuresis: 6–7 years 25 mg, 8–11 years 25–50 mg, >11 years 50–75 mg — once 1 hour before bed for up to 3 months, then taper | Neuropathic pain: 10–25 mg at night, titrate to 75 mg
max: 300 mg/day (hospitalised adults); 2.5 mg/kg/day for enuresis in children
tox: Overdose highly dangerous: QRS widening, ventricular arrhythmias, hypotension, seizures, coma, anticholinergic syndrome.
anti: Sodium bicarbonate IV for QRS >100 ms, arrhythmias or hypotension; activated charcoal if early; benzodiazepines for seizures; avoid flumazenil and physostigmine.
ade: Dry mouth; Constipation; Blurred vision; Drowsiness; Orthostatic hypotension; Urinary retention; Weight gain; Sweating
sade: Cardiac arrhythmias and QRS or QT prolongation; Seizures; Suicidal thoughts in young people (boxed warning); Serotonin syndrome; Mania; Hyponatraemia; Agranulocytosis (rare)
ci: Recent myocardial infarction; Heart block or arrhythmias; MAO inhibitors within 14 days; Mania; Severe liver disease
prec: Overdose risk — supply limited quantities to at-risk patients; Epilepsy; Glaucoma (angle-closure), prostatic enlargement; Elderly (falls, confusion); Cardiovascular disease — ECG; Enuresis: accidental poisoning in siblings — store safely
preg: Avoid unless benefit outweighs risk (neonatal withdrawal). Compatible with breastfeeding (low levels).
mon: ECG in cardiac disease or high doses, mood and suicidality, BP (standing), anticholinergic effects; plasma levels in some cases
ix: MAO inhibitors, linezolid — serotonin syndrome and hypertensive reactions (contraindicated); SSRIs (fluoxetine, paroxetine) — raised imipramine levels; QT-prolonging drugs — additive; Anticholinergics — additive effects; Alcohol and CNS depressants — sedation; Adrenaline in local anaesthetics — hypertension
pearl: A week's supply of a tricyclic can be lethal — for children on imipramine for bedwetting, lock it away from siblings.

@insulin-human
frm: Regular (soluble) insulin 100 IU/mL vials and pens (Actrapid, Humulin R, Insuman Rapid); NPH (isophane) 100 IU/mL (Insulatard, Humulin N); premixed 30/70 (Mixtard 30, Humulin 70/30)
moa: Recombinant human insulin: binds insulin receptors → glucose uptake into muscle and fat, glycogen synthesis, suppression of hepatic glucose output and lipolysis; also drives potassium into cells. Regular starts in 30 minutes (peak 2–4 h, lasts 6–8 h); NPH starts in 1–2 h (peak 4–8 h, lasts 12–18 h).
ind: Type 1 diabetes; Type 2 diabetes not controlled on other agents; Gestational diabetes; Diabetic ketoacidosis and hyperosmolar state (IV regular); Hyperkalaemia (IV regular with glucose); Perioperative and in-hospital glucose control
dose: Type 2 start (NPH): 10 IU or 0.1–0.2 IU/kg at bedtime, titrate by 2 IU every 3 days to fasting target | Basal–bolus: total 0.5–1 IU/kg/day — about half as NPH (split twice daily) and half as regular before meals | Premixed 30/70: two-thirds of the daily dose before breakfast, one-third before dinner, 30 minutes before meals | DKA: regular insulin IV 0.1 IU/kg/h (fixed rate), add glucose when glucose <250 mg/dL | Hyperkalaemia: 10 IU regular IV with 50 mL of 50% glucose (25 g)
max: No fixed maximum; titrate to glucose targets
tox: Hypoglycaemia (sweating, tremor, confusion, seizures, coma); hypokalaemia.
anti: Oral glucose 15–20 g if conscious; IV glucose (dextrose 10–20%) or glucagon 1 mg IM/SC if not; monitor glucose for hours (long-acting insulins).
ade: Hypoglycaemia; Weight gain; Injection-site reactions; Lipohypertrophy (repeated same-site injection); Oedema at start of therapy
sade: Severe hypoglycaemia with seizures or coma; Hypokalaemia (IV use); Allergic reactions (rare); Worsening retinopathy with rapid glucose lowering
ci: Hypoglycaemia; Hypersensitivity to insulin or excipients
prec: Renal and hepatic impairment (less insulin needed); Elderly and those living alone; Driving — test before driving; Alcohol; Illness — do not stop insulin ("sick day rules"); Only regular insulin can be given IV; Never share pens
preg: Insulin of choice in pregnancy (human insulins well studied). Compatible with breastfeeding.
mon: Self-monitored blood glucose, HbA1c every 3 months, hypoglycaemia episodes, injection sites, potassium during IV use, weight
ix: Beta-blockers — mask hypoglycaemia warning signs; Corticosteroids, thiazides, antipsychotics — raise glucose; Alcohol, sulfonylureas, ACE inhibitors, fluoroquinolones — increased hypoglycaemia risk; Pioglitazone — fluid retention and heart failure
pearl: Roll cloudy NPH or premixed insulin 10 times before injecting — unmixed suspension gives unpredictable doses.

@ranolazine
frm: Extended-release tablets 375 mg, 500 mg, 750 mg, 1000 mg (Ranexa)
moa: Inhibits the late inward sodium current in cardiac myocytes → reduces intracellular sodium and calcium overload, improves diastolic relaxation and reduces oxygen demand — without lowering heart rate or blood pressure.
ind: Chronic stable angina (add-on when symptoms persist on beta-blockers or calcium-channel blockers, or when these are not tolerated)
dose: Start 375 mg twice daily (or 500 mg twice daily) | After 2–4 weeks increase to 500–750 mg twice daily according to response | Swallow whole with or without food | With moderate CYP3A4 inhibitors (diltiazem, verapamil, erythromycin, fluconazole): max 500 mg twice daily | With P-gp inhibitors (ciclosporin): reduce dose as needed
max: 1000 mg twice daily
tox: Dizziness, nausea, vomiting, diplopia, confusion, syncope, QT prolongation, seizures at high levels.
anti: No antidote. Supportive care; ECG monitoring.
ade: Dizziness; Constipation; Nausea; Headache; Weakness
sade: QT prolongation; Acute renal failure (in severe renal impairment); Syncope; Hallucinations and confusion (high levels)
ci: Severe renal impairment (CrCl <30); Liver cirrhosis; Strong CYP3A4 inhibitors (ketoconazole, clarithromycin, ritonavir); Strong CYP3A4 inducers (rifampicin, carbamazepine, phenytoin, St John's wort); Class Ia or III antiarrhythmics other than amiodarone (some labels)
prec: QT prolongation or congenital long QT; Mild–moderate renal impairment — monitor creatinine; Elderly and low body weight; Heart failure (NYHA III–IV)
preg: Avoid (limited data). Avoid in breastfeeding.
mon: ECG (QTc) at baseline and on dose changes, renal function (creatinine) in renal impairment, angina frequency
ix: Strong CYP3A4 inhibitors — contraindicated; Diltiazem, verapamil, erythromycin, fluconazole — limit to 500 mg twice daily; Simvastatin — limit to 20 mg (raised levels); Digoxin — raised levels (monitor); Metformin — limit metformin to 1700 mg/day with ranolazine 1000 mg twice daily; Tacrolimus, ciclosporin, sirolimus — raised levels
pearl: Ranolazine doesn't drop heart rate or BP — useful add-on when angina persists but BP and pulse are already low.
"""

AR = r"""
@sevoflurane
frm: سائل متطاير للاستنشاق قنينة 250 مل (Sevorane، Sevoflurane Baxter)؛ ينعطى بمبخّر معاير
moa: مخدر استنشاقي من مجموعة الإيثرات المهلجنة: بيقوي مستقبلات GABA-A والغلايسين وبيثبط مستقبلات NMDA والنيكوتين العصبية، فبيصير فقدان وعي وعدم حركة؛ ذوبانه بالدم قليل فالتنويم والصحيان سريعين؛ وما بيهيّج مجرى التنفس، فبينفع للتنويم بالغاز.
ind: بدء التخدير العام (خصوصاً التنويم بالاستنشاق عند الأطفال); استمرار التخدير العام بالبالغين والأطفال
dose: التنويم: لحد 8% بالهوا المستنشق مع الأكسجين (± أكسيد النيتروز)، وتخففه أول ما ينام | الاستمرار: 0.5–3% بالمستنشق، حسب العمق (الـ MAC حوالي 2% بالبالغين، و2.5–3.3% بالرضّع والأطفال) | كبار السن: تراكيز أقل (الـ MAC بيقل مع العمر) | تدفق الغاز: لتر/دقيقة على الأقل (≥2 لتر/دقيقة بالعمليات الطويلة) لتقليل المركب A
max: حسب المفعول؛ وساعات الـ MAC على التدفق المنخفض محدودة بسبب المركب A
tox: التخدير الزايد: هبوط ضغط، تثبيط تنفس، بطء قلب، توقف قلب.
anti: لا يوجد ترياق. وقّف الغاز، وهوّي بأكسجين 100%، وادعم الدورة الدموية.
ade: هبوط ضغط; غثيان واستفراغ; هياج عند الصحيان (الأطفال); سعال وحبس نفس (أقل من الغازات الثانية); رجفة; بطء قلب
sade: فرط الحرارة الخبيث; ارتفاع البوتاسيوم باعتلالات العضلات (دوشين); إطالة QT; نشاط يشبه التشنجات بالتراكيز العالية (الأطفال); التهاب كبد (نادر كثير); مخاوف على الكلى من المركب A أو الفلورايد (نظرية)
ci: قابلية معروفة أو مشكوك فيها لفرط الحرارة الخبيث; فرط الحساسية للمخدرات المهلجنة; تاريخ التهاب كبد غير مفسّر بعد مخدر مهلجن
prec: ارتفاع الضغط داخل الجمجمة; متلازمة QT الطويل; القصور الكلوي; أمراض الأعصاب والعضلات; ماصّ CO₂ ناشف (حرارة وأول أكسيد الكربون); الحمل وقت الولادة (ارتخاء الرحم)
preg: بينستعمل للقيصرية تحت التخدير العام (بيرخي الرحم، وخطر نزيف بالجرعات العالية). الرضاعة بترجع أول ما تصحى الأم.
mon: تركيز الغاز آخر الزفير، والضغط، وتخطيط القلب، والأكسجين، وCO₂ آخر الزفير، والحرارة (فرط الحرارة الخبيث)، ومراقبة العمق إذا متوفرة
ix: الأفيونات والبنزوديازيبينات وأكسيد النيتروز: بيقل الـ MAC المطلوب; مرخيات العضلات غير المزيلة للاستقطاب: حصار أقوى; السكساميثونيوم: محفّز لفرط الحرارة الخبيث; الأدوية اللي بتطوّل QT: تأثير إضافي; حقن الأدرينالين الموضعي: اضطرابات نظم (أقل من الهالوثان)
pearl: ريحة السيفوفلورين الحلوة وإنه ما بيهيّج المجرى التنفسي بيخلوه الخيار الأول للتنويم بالغاز عند الأطفال؛ دوا "التنويم بالماسك".

@tofacitinib
frm: أقراص 5 ملغ، 10 ملغ؛ أقراص ممتدة المفعول 11 ملغ (Xeljanz)
moa: مثبط JAK فموي (خصوصاً JAK1 وJAK3): بيحجب إشارات السيتوكينات عبر مسار JAK–STAT (IL-2، IL-6، IL-7، IL-15، IL-21، الإنترفيرونات)، فبيقل تنشيط اللمفاويات والالتهاب.
ind: التهاب المفاصل الروماتويدي المتوسط للشديد (بعد استجابة غير كافية للأدوية المعدلة); التهاب المفاصل الصدفي; التهاب الفقار اللاصق; التهاب القولون التقرحي المتوسط للشديد; التهاب المفاصل اليفعي متعدد المفاصل
dose: الروماتويد والصدفي والفقار اللاصق: 5 ملغ مرتين يومياً (أو الممتد 11 ملغ مرة يومياً)، مع أو بدون ميثوتركسات | التهاب القولون التقرحي (البداية): 10 ملغ مرتين يومياً لمدة 8 أسابيع (لحد 16)، بعدين 5 ملغ مرتين يومياً | القصور الكلوي أو الكبدي المتوسط للشديد، أو مع مثبطات CYP3A4 القوية: 5 ملغ مرة يومياً | لا تبلّش إذا اللمفاويات أقل من 500، أو العدلات أقل من 1000، أو الهيموغلوبين أقل من 9 غ/دسل
max: 10 ملغ مرتين يومياً (بداية علاج القولون فقط)؛ وغير هيك 5 ملغ مرتين يومياً
tox: بيانات محدودة؛ توقّع نقص خلايا الدم والالتهابات.
anti: لا يوجد ترياق. علاج داعم.
ade: التهابات الجهاز التنفسي العلوي; صداع; إسهال; التهاب البلعوم الأنفي; ارتفاع الكوليسترول (LDL وHDL); ارتفاع إنزيمات الكبد والـ CK
sade: التهابات خطيرة، منها تنشيط السل والحزام الناري; أحداث قلبية وعائية كبيرة (جلطة قلب، جلطة دماغ) عند المدخنين الكبار بالعمر; جلطات وريدية ورئوية; أورام (لمفوما، سرطان رئة); انثقاب الجهاز الهضمي; نقص اللمفاويات والعدلات وفقر دم; مرض الرئة الخلالي
ci: التهاب خطير نشط ومنه السل النشط; القصور الكبدي الشديد; الحمل والرضاعة; اللمفاويات أقل من 500 أو العدلات أقل من 1000 أو الهيموغلوبين أقل من 8–9 غ/دسل
prec: العمر ≥65، والمدخنين، وعوامل الخطر القلبية: بس إذا ما في بديل مناسب (تحذير صندوقي); تاريخ جلطات وريدية; التهاب الرتوج; افحص السل والتهاب الكبد B وC قبل البدء; تجنّب اللقاحات الحية (طعّم للحزام الناري قبل)
preg: تجنّبه؛ ومنع حمل خلال العلاج و4 أسابيع بعده. تجنّب الرضاعة (و18 ساعة بعد آخر جرعة).
mon: اللمفاويات والعدلات والهيموغلوبين بالبداية وبعد 4–8 أسابيع، بعدين كل 3 شهور؛ والدهون بعد 8 أسابيع؛ ووظائف الكبد؛ وفحص السل؛ وعلامات الالتهاب والجلطات
ix: مثبطات CYP3A4 القوية (كيتوكونازول) والفلوكونازول: نص الجرعة; الريفامبيسين والمحفّزات القوية الثانية: بيروح المفعول (تجنّب); الأدوية البيولوجية والأزاثيوبرين والسيكلوسبورين: تجنّب (تثبيط مناعة); اللقاحات الحية: تجنّب
pearl: تأكد من مطعوم الحزام الناري قبل التوفاسيتينيب؛ الحزام الناري هو أشهر التهاب مع مثبطات JAK.

@fludrocortisone
frm: أقراص 0.1 ملغ (Florinef، Astonin H)
moa: كورتيكوستيرويد صناعي بتأثير قوي على المعادن: بيحفّز إعادة امتصاص الصوديوم وطرح البوتاسيوم بالأنبوب البعيد، فبيزيد حجم البلازما؛ وتأثيره الجلوكوكورتيكويدي قليل بالجرعات العادية.
ind: قصور الكظر الأولي (داء أديسون) مع الهيدروكورتيزون; تضخم الكظر الخلقي (النوع المضيّع للملح); هبوط الضغط الوضعي (خارج النشرة، خط ثاني); مساعد بالصدمة الإنتانية مع الهيدروكورتيزون (بعض البروتوكولات)
dose: داء أديسون: 50–200 ميكروغرام مرة يومياً (العادي 100 ميكروغرام)، وتتعدل حسب الضغط والبوتاسيوم والرينين | تضخم الكظر المضيّع للملح (الرضّع): 50–300 ميكروغرام يومياً مع ملح إضافي | هبوط الضغط الوضعي: 100–300 ميكروغرام مرة يومياً | الصدمة الإنتانية (خارج النشرة): 50 ميكروغرام مرة يومياً عبر أنبوب أنفي معدي لمدة 7 أيام مع الهيدروكورتيزون
max: غالباً 300–400 ميكروغرام يومياً
tox: ارتفاع ضغط، وذمة، نقص بوتاسيوم، فشل قلب.
anti: لا يوجد ترياق. وقّفه أو خففه؛ وصحّح البوتاسيوم.
ade: احتباس سوائل ووذمة; ارتفاع ضغط; نقص بوتاسيوم; صداع; زيادة وزن
sade: فشل القلب; نقص بوتاسيوم شديد (ضعف عضلات، اضطراب نظم); أزمة ارتفاع ضغط; تأثيرات جلوكوكورتيكويدية بالجرعات العالية
ci: التهاب فطري جهازي; فرط الحساسية
prec: فشل القلب وارتفاع الضغط وأمراض الكلى والوذمة; نقص البوتاسيوم، صحّحه أول; كبار السن; لا توقّفه بداء أديسون
preg: يكمل عليه بداء أديسون (ممكن تحتاج الجرعة تعديل). مسموح بالرضاعة.
mon: الضغط (نايم وواقف)، والبوتاسيوم والصوديوم، ونشاط الرينين (أديسون)، والوزن والوذمة
ix: المدرات (العروية والثيازيدية) والأمفوتيريسين B: نقص بوتاسيوم إضافي; الديجوكسين: سمية مع نقص البوتاسيوم; المحفّزات الإنزيمية (ريفامبيسين، فينيتوين): مفعول أقل; مضادات الالتهاب: احتباس سوائل أكثر
pearl: بداء أديسون، الرينين العالي أو اشتهاء الملح معناه إن جرعة الفلودروكورتيزون قليلة.

@perampanel
frm: أقراص 2، 4، 6، 8، 10، 12 ملغ؛ معلق فموي 0.5 ملغ/مل (Fycompa)
moa: مضاد انتقائي غير تنافسي لمستقبل الغلوتامات AMPA على العصبونات بعد المشبك، فبيقلل النقل العصبي المحفّز؛ عمر نصفه طويل (~105 ساعات) فبينوخذ مرة يومياً قبل النوم.
ind: النوبات البؤرية مع أو بدون تعميم ثانوي (إضافي أو منفرد، عمر ≥4 سنين); النوبات التوترية الرمعية المعممة الأولية (إضافي، عمر ≥7–12 سنة حسب النشرة)
dose: ابدأ 2 ملغ مرة يومياً قبل النوم | زِد 2 ملغ يومياً كل أسبوع على الأقل (كل أسبوعين إذا مش ماخذ محفّزات إنزيمية) | الجرعة المستمرة: 4–8 ملغ مرة يومياً قبل النوم | مع مضادات الصرع المحفّزة للإنزيمات (كاربامازيبين، فينيتوين، أوكسكاربازيبين): ابدأ 4 ملغ، وزيادة أسرع | القصور الكبدي الخفيف للمتوسط: أقصى 8 ملغ، وزيادة كل أسبوعين
max: 12 ملغ يومياً
tox: تشوش، عدوانية، هياج، دوخة، ترنح، نعاس.
anti: لا يوجد ترياق. علاج داعم؛ عمر النصف طويل، فبده مراقبة مطوّلة.
ade: دوخة; نعاس; عصبية; ترنح ووقوع; زيادة وزن; تعب; غباش بالنظر
sade: تفاعلات نفسية خطيرة: عدوانية، عداء، أفكار قتل (تحذير صندوقي); أفكار انتحارية; متلازمة DRESS; الوقوع والإصابات
ci: فرط الحساسية للبيرامبانيل
prec: تاريخ مرض نفسي أو عدوانية: نبّه العيلة; كبار السن (الوقوع); القصور الكبدي أو الكلوي الشديد: مش منصوح فيه; الكحول: بيزيد التأثيرات السلوكية; السواقة لحد ما تعرف الاستجابة
preg: بيانات محدودة؛ يُستعمل إذا الفايدة أكبر من الخطر؛ وبيقلل فعالية حبوب منع الحمل باللفونورجستريل على جرعة 12 ملغ. الرضاعة: بيانات محدودة، وازن الفايدة.
mon: عدد النوبات، والمزاج والسلوك (خصوصاً أول 6 أسابيع)، والوزن، والوقوع
ix: الكاربامازيبين والأوكسكاربازيبين والفينيتوين: بينزلوا مستوى البيرامبانيل للنص أو أكثر; موانع الحمل باللفونورجستريل: فعالية أقل على 12 ملغ يومياً; الكحول ومثبطات الجهاز العصبي: نعاس وعدوانية إضافيين; محفّزات CYP3A4 القوية (ريفامبيسين، عشبة سانت جون): مستوى أقل
pearl: قول للعيلة يراقبوا العصبية أو العدوانية بأول أسابيع البيرامبانيل؛ هذا أهم تحذير للدوا.

@fluticasone
frm: بخاخ استنشاق (MDI) 50، 125، 250 ميكروغرام/بخة؛ أكيوهيلر/ديسكس 100، 250، 500 ميكروغرام؛ بخاخ أنف 50 ميكروغرام (بروبيونات) أو 27.5 ميكروغرام (فيوروات) بالبخة (Flixotide، Flixonase، Avamys)
moa: كورتيكوستيرويد موضعي قوي: بيرتبط بمستقبلات الجلوكوكورتيكويد بالمجرى التنفسي والغشاء المخاطي للأنف، فبيثبط السيتوكينات الالتهابية والحمضات والخلايا البدينة؛ وتوافره الحيوي الفموي قليل كثير (أقل من 1%).
ind: الربو (علاج وقائي، استنشاق); COPD (مع موسع قصبات طويل المفعول); التهاب الأنف التحسسي الموسمي والدائم (أنفي); لحميات الأنف (قطرة أو بخاخ أنف)
dose: الربو (بروبيونات استنشاق): البالغين 100–500 ميكروغرام مرتين يومياً حسب الشدة؛ والأطفال 4–16 سنة 50–100 ميكروغرام مرتين يومياً (مع حجرة استنشاق) | التهاب الأنف التحسسي (بخاخ بروبيونات): البالغين والأطفال ≥12 سنة بختين بكل منخار مرة يومياً (لحد مرتين)، وتنزل لبخة لما ينضبط؛ والأطفال 4–11 سنة بخة بكل منخار يومياً | فلوتيكازون فيوروات (Avamys): البالغين بختين بكل منخار مرة يومياً؛ والأطفال 6–11 سنة بخة بكل منخار | مضمض تمّك بعد كل جرعة استنشاق
max: الاستنشاق 1000 ميكروغرام مرتين يومياً (البالغين، اختصاصي)؛ والأنفي 400 ميكروغرام يومياً
tox: الزيادة المزمنة: تثبيط الكظر، ملامح كوشينغ، تأخر النمو.
anti: لا يوجد ترياق. خفف الجرعة بالتدريج.
ade: فطريات الفم وبحة الصوت (الاستنشاق); سعال وتهيج الحلق; رعاف وجفاف الأنف (البخاخ); صداع; طعم أو ريحة مش منيحة
sade: تثبيط الكظر (الجرعات العالية، خصوصاً مع مثبطات CYP3A4); تباطؤ النمو عند الأطفال; التهاب رئة بالـ COPD; الماء الأبيض والزَّرَق; انثقاب الحاجز الأنفي (نادر); تشنج قصبي عكسي
ci: فرط الحساسية; مش لنوبات الربو الحادة (مش بخاخ إسعاف)
prec: الريتونافير والكوبيسيستات والكيتوكونازول: تأثيرات ستيرويدية جهازية; الأطفال: راقب الطول; الالتهابات غير المعالجة (سل، فطريات، هربس العين); عملية أو إصابة حديثة بالأنف
preg: الاستنشاق والأنفي مقبولين (ضبط الربو هو الأولوية). مسموح بالرضاعة.
mon: ضبط الربو وطريقة استعمال البخاخ؛ والطول عند الأطفال؛ وفطريات الفم؛ وفحص العيون مع الجرعات العالية الطويلة
ix: الريتونافير والكوبيسيستات: متلازمة كوشينغ وتثبيط الكظر (تجنّب); الكيتوكونازول والإيتراكونازول والكلاريثرومايسين: ارتفاع المستوى الجهازي; الكورتيكوستيرويدات الثانية: حمل ستيرويدي تراكمي
pearl: الفلوتيكازون المستنشق بيشتغل خلال أيام مش دقائق؛ البخاخ الأزرق بيضل للنوبات، والمضمضة بتمنع الفطريات.

@ferrous-sulfate
frm: أقراص 200 ملغ (65 ملغ حديد عنصري)؛ أقراص معدلة الإطلاق؛ نقط وشراب (مثلاً 125 ملغ/مل = 25 ملغ حديد/مل) (Ferro-Gradumet، Feospan، Fer-In-Sol)
moa: حديد ثنائي فموي: بينمتص بالاثني عشر (أحسن على معدة فاضية ومع فيتامين C)، فبيعوّض الهيموغلوبين ومخازن الحديد (الفيريتين).
ind: فقر الدم بنقص الحديد (علاج); الوقاية من نقص الحديد بالحمل والخدّج والفئات المعرضة
dose: البالغين (علاج): 65 ملغ حديد عنصري (حبة 200 ملغ) مرة يومياً أو يوم بعد يوم؛ تحمّله وامتصاصه أحسن من كذا جرعة باليوم | البالغين (وقاية): 65 ملغ مرة يومياً | الأطفال (علاج): 3 ملغ/كغ حديد عنصري مرة يومياً (أقصى 6 ملغ/كغ يومياً أو 200 ملغ يومياً) | المدة: يكمل 3 شهور بعد ما يرجع الهيموغلوبين طبيعي ليعبّي المخازن | ينوخذ قبل الأكل بساعة مع مي أو عصير برتقال؛ ومع الأكل إذا عمل تلبك معدة
max: 200 ملغ حديد عنصري يومياً (البالغين)
tox: الأطفال: فوق 20 ملغ/كغ حديد عنصري سام، وفوق 60 ملغ/كغ ممكن يكون قاتل: استفراغ، إسهال دموي، صدمة، حماض استقلابي، فشل كبد.
anti: ديفيروكسامين وريدي بالتسمم الشديد (حديد المصل فوق 500 ميكروغرام/دسل أو صدمة/حماض)؛ وغسيل الأمعاء الكامل إذا الحبوب باينة بالأشعة؛ والفحم ما بيرتبط بالحديد.
ade: براز أسود (غير مؤذي); إمساك; غثيان وألم فم المعدة; إسهال; طعم معدني; تصبغ الأسنان (الأشكال السائلة)
sade: سمية شديدة بالجرعة الزايدة الغلط عند الأطفال; تقرح المريء (حبة علقانة); أذية الغشاء المخاطي بأمراض الأمعاء الالتهابية
ci: داء ترسب الأصبغة الدموية وزيادة الحديد; فقر دم مش من نقص الحديد (انحلالي، حامل ثلاسيميا بدون نقص حديد); نقل دم متكرر
prec: بعيد عن متناول الأطفال: من أهم أسباب التسمم القاتل عند الصغار; أمراض الأمعاء الالتهابية والقرحة الهضمية; أكّد نقص الحديد (فيريتين) قبل الاستعمال الطويل; السوائل: خففها واستعمل شفاطة (تصبغ الأسنان)
preg: منصوح فيه للعلاج والوقاية من النقص. مسموح بالرضاعة.
mon: الهيموغلوبين بعد 2–4 أسابيع (توقّع ارتفاع ~1–2 غ/دسل خلال 3–4 أسابيع)، والفيريتين بعد 3 شهور، والخلايا الشبكية؛ والالتزام وتحمّل المعدة
ix: مضادات الحموضة ومثبطات مضخة البروتون والكالسيوم والشاي والقهوة والحليب: بيقللوا امتصاص الحديد (افصل ساعتين); التتراسيكلينات والفلوروكينولونات: ارتباط متبادل (افصل 2–4 ساعات); الليفوثيروكسين: امتصاص أقل (افصل 4 ساعات); الليفودوبا والميثيل دوبا والبيسفوسفونات: امتصاص أقل; فيتامين C: بيزيد الامتصاص
pearl: الحديد يوم بعد يوم بينمتص أحسن وأعراضه أقل من مرتين باليوم؛ الأقل أحسن هون.

@lacosamide
frm: أقراص 50، 100، 150، 200 ملغ؛ شراب 10 ملغ/مل؛ حقن 10 ملغ/مل (Vimpat)
moa: مضاد صرع بيعزز التعطيل البطيء لقنوات الصوديوم المعتمدة على الفولتية، فبيثبّت أغشية العصبونات المفرطة الاستثارة بدون ما يأثر على النشاط الطبيعي.
ind: النوبات البؤرية مع أو بدون تعميم ثانوي (منفرد أو إضافي، عمر ≥سنتين حسب النشرة); النوبات التوترية الرمعية المعممة الأولية (إضافي); الحالة الصرعية (خارج النشرة، خط ثاني وريدي)
dose: البالغين (إضافي): 50 ملغ مرتين يومياً، وتزيد 50 ملغ مرتين يومياً كل أسبوع لـ 100–200 ملغ مرتين يومياً | البالغين (منفرد): 100 ملغ مرتين يومياً، لحد 150–300 ملغ مرتين يومياً | جرعة تحميل (عند الحاجة): 200 ملغ مرة، بعدين 100 ملغ مرتين يومياً بعد 12 ساعة | الأطفال أقل من 50 كغ: 1 ملغ/كغ مرتين يومياً، وتزيد كل أسبوع لـ 3–6 ملغ/كغ مرتين يومياً (حسب الوزن) | الوريدي: نفس جرعة الفموي على 15–60 دقيقة | القصور الكلوي الشديد (تصفية ≤30) أو الكبدي الخفيف للمتوسط: أقصى 250 ملغ يومياً
max: 400 ملغ يومياً إضافي؛ 600 ملغ يومياً منفرد
tox: دوخة، غثيان، تشنجات، إطالة PR، حصار أذيني بطيني، صدمة قلبية.
anti: لا يوجد ترياق. علاج داعم؛ والغسيل الكلوي بيشيل حوالي 50%.
ade: دوخة; صداع; غثيان; ازدواج وغباش بالنظر; ترنح; تعب
sade: إطالة PR وحصار أذيني بطيني; رجفان أو رفرفة أذينية; إغماء; أفكار انتحارية; متلازمة DRESS; التهاب كبد (نادر)
ci: حصار أذيني بطيني درجة ثانية أو ثالثة; فرط الحساسية للاكوساميد أو للفستق أو الصويا (الشراب)
prec: مشاكل التوصيل القلبي وأمراض القلب الشديدة والأدوية المؤثرة على قنوات الصوديوم; كبار السن (دوخة ووقوع); القصور الكلوي أو الكبدي الشديد; وقّفه بالتدريج (على أسبوع على الأقل)
preg: بيانات محدودة؛ يُستعمل إذا لزم مع حمض الفوليك. الرضاعة: بيانات محدودة، راقب الطفل للنعاس.
mon: تخطيط قلب (فترة PR) قبل وبعد زيادة الجرعة بأمراض القلب أو مع أدوية ثانية بتطوّل PR؛ وضبط النوبات؛ والمزاج؛ والدوخة
ix: الأدوية الثانية اللي بتطوّل PR (كاربامازيبين، حاصرات بيتا، فيراباميل، بريغابالين): تأثير إضافي على التوصيل; مضادات اضطراب النظم من الفئة I: حصار صوديوم إضافي; مثبطات الجهاز العصبي: دوخة إضافية
pearl: اللاكوساميد تداخلاته قليلة بس ممكن يطوّل فترة PR؛ اعمل تخطيط قلب لأي حدا عنده مرض قلب.

@somatropin
frm: حقن (أقلام وخراطيش) 5، 6، 10، 12 ملغ (15، 18، 30، 36 وحدة) (Genotropin، Norditropin، Omnitrope، Saizen)؛ ونظائر أسبوعية: سوماباسيتان، سوماتروغون
moa: هرمون النمو البشري المأشوب: بيحفّز الكبد يفرز IGF-1، فبيصير نمو طولي بالعظام (لما صفائح النمو مفتوحة)، وتصنيع بروتين، وتكسير دهون، وتأثيرات معاكسة للإنسولين.
ind: نقص هرمون النمو عند الأطفال والبالغين; متلازمة تيرنر; متلازمة برادر ويلي; مرض الكلى المزمن مع فشل النمو; الأطفال القصار المولودين صغار بالنسبة لعمر الحمل; متلازمة نونان ونقص SHOX (حسب النشرة)
dose: الأطفال (نقص الهرمون): 0.025–0.035 ملغ/كغ يومياً (0.7–1 ملغ/م² يومياً) تحت الجلد قبل النوم | تيرنر / المولودين صغار / مرض الكلى: 0.045–0.067 ملغ/كغ يومياً تحت الجلد | برادر ويلي: 0.035 ملغ/كغ يومياً (أقصى 2.7 ملغ يومياً) | البالغين (نقص الهرمون): ابدأ 0.15–0.3 ملغ يومياً، وعدّل حسب IGF-1 (العادي 0.2–0.5 ملغ يومياً) | بدّل أماكن الحقن؛ ينعطى قبل النوم
max: حسب الاستطباب؛ ويتعدل ليضل IGF-1 بالمعدل الطبيعي للعمر
tox: الزيادة الطويلة: ملامح ضخامة الأطراف، ارتفاع السكر، احتباس سوائل.
anti: لا يوجد ترياق. خففه أو وقّفه.
ade: تفاعلات مكان الحقن وضمور الدهن; صداع; ألم مفاصل وعضلات; وذمة طرفية (البالغين); متلازمة النفق الرسغي
sade: ارتفاع الضغط داخل الجمجمة الحميد (صداع، تغيرات بالنظر، استفراغ); انزلاق مشاشة رأس الفخذ (عرج، ألم ورك أو ركبة); تفاقم الجنف; ارتفاع السكر والسكري; كشف قصور الدرقية; انقطاع النفس النومي والموت المفاجئ ببرادر ويلي مع السمنة; التهاب البنكرياس
ci: ورم خبيث نشط أو نشاط ورمي; صفائح النمو مسكّرة (لزيادة الطول); مرض حاد حرج (بعد عملية قلب مفتوح أو بطن، إصابات متعددة، فشل تنفسي); اعتلال الشبكية السكري التكاثري أو غير التكاثري الشديد; برادر ويلي مع سمنة شديدة أو ضعف تنفسي شديد
prec: تاريخ سرطان (راقب الرجوع); السكري; قصور الدرقية وقصور الكظر (افحص وعالج); الجنف; برادر ويلي: دراسة نوم وضبط وزن أول
preg: غالباً بيتوقف بالحمل (هرمون النمو المشيمي بياخذ دوره). الرضاعة: بيانات محدودة، غالباً مقبول.
mon: سرعة الطول كل 3–6 شهور، وIGF-1، والسكر والسكر التراكمي، ووظائف الدرقية، وعمر العظم، وفحص قاع العين إذا في صداع، وفحص الورك والعمود الفقري
ix: الكورتيكوستيرويدات: بتقلل الاستجابة للنمو; الإنسولين وأدوية السكري الفموية: ممكن تحتاج زيادة جرعة; الإستروجين (الفموي): بيحتاج جرعة هرمون نمو أعلى; الثيروكسين: هرمون النمو ممكن يكشف قصور الدرقية; مضادات الصرع والسيكلوسبورين (بتستقلب بـ CYP): ممكن يزيد طرحها
pearl: الطفل على هرمون النمو اللي بلّش يعرج بده فحص ورك مستعجل؛ انزلاق مشاشة رأس الفخذ.

@dinoprostone
frm: لبوس مهبلي 10 ملغ بيتحرر على 24 ساعة (Propess)؛ جل مهبلي 1 ملغ، 2 ملغ؛ أقراص مهبلية 3 ملغ (Prostin E2)؛ جل داخل عنق الرحم 0.5 ملغ (Prepidil)
moa: بروستاغلاندين E2: بيطرّي عنق الرحم وبيمحيه وبيوسعه (تكسير الكولاجين) وبيحفّز انقباض عضلة الرحم، فبيجهّز عنق الرحم وبيحرّض الولادة.
ind: تجهيز عنق الرحم وتحريض الولادة بنهاية الحمل أو قريب منها; إنهاء الحمل وعلاج الإجهاض الفائت أو وفاة الجنين داخل الرحم (حسب البروتوكولات المحلية)
dose: لبوس Propess: لبوس 10 ملغ بالرتج الخلفي، وينشال بعد 24 ساعة (أو أبكر مع بداية المخاض الفعال، أو نزول المي، أو فرط التحفيز، أو ضيق الجنين) | جل Prostin: البكرية مع عنق رحم غير مهيأ 2 ملغ، والباقي 1 ملغ؛ وممكن يتكرر 1–2 ملغ بعد 6 ساعات | القرص المهبلي: 3 ملغ، بعدين 3 ملغ بعد 6–8 ساعات إذا لزم | استنى ≥30 دقيقة بعد شيل اللبوس (6 ساعات بعد الجل أو القرص) قبل ما تبلّش الأوكسيتوسين
max: الجل: 4 ملغ مجموع (البكرية مع عنق رحم غير مهيأ) أو 3 ملغ (الباقي)؛ الأقراص 6 ملغ؛ لبوس Propess واحد
tox: فرط تحفيز الرحم (تقلصات متقاربة، توتر زايد)، ضيق الجنين، تمزق الرحم.
anti: شيل اللبوس أو اغسل الجل؛ تيربوتالين 250 ميكروغرام تحت الجلد لفرط التحفيز؛ وضعية على الجنب الشمال، أكسجين، سوائل وريدية.
ade: فرط تحفيز الرحم; نبض جنين غير طبيعي; غثيان واستفراغ وإسهال; حرارة; سخونة أو تهيج مهبلي; ألم ظهر
sade: تمزق الرحم; ضيق الجنين ونقص الأكسجين; صمة السائل الأمنيوسي; نزيف ما بعد الولادة; تخثر منتشر داخل الأوعية (نادر)
ci: قيصرية سابقة أو عملية رحم كبيرة; وضعية غير طبيعية، عدم تناسب رأس الجنين مع الحوض، المشيمة المنزاحة; ضيق الجنين; نزيف مهبلي غير مفسّر; تعدد الولادات الكبير (≥5 ولادات لبعض المستحضرات); مخاض فعال أو مع تسريب أوكسيتوسين; نزول المي (بعض المستحضرات)
prec: الربو والزَّرَق والصرع; الحمل المتعدد; نزول المي; القصور الكبدي أو الكلوي; لازم مراقبة CTG مستمرة
preg: بينستعمل بالحمل لتحريض الولادة بس، بالمستشفى مع CTG. ما إله علاقة بالرضاعة.
mon: CTG مستمر (نبض الجنين والتقلصات)، ونقاط بيشوب، والعلامات الحيوية للأم
ix: الأوكسيتوسين: فرط تحفيز إذا انعطوا مع بعض (استنى ≥30 دقيقة بعد شيل اللبوس); مضادات الالتهاب: ممكن تضعف المفعول
pearl: اسحب لبوس الـ Propess من شريطه أول ما يصير فرط تحفيز؛ عشان هيك هو لبوس بينشال.

@imipramine
frm: أقراص 10 ملغ، 25 ملغ (Tofranil)
moa: مضاد اكتئاب ثلاثي الحلقة: بيثبط إعادة امتصاص النورأدرينالين والسيروتونين؛ وكمان مضاد كوليني ومضاد هيستامين وحاصر ألفا1؛ وبالتبول الليلي بيزيد سعة المثانة وبيغيّر الاستيقاظ من النوم.
ind: الاكتئاب; التبول الليلي عند الأطفال ≥6 سنين (لما الإجراءات الثانية تفشل); ألم الأعصاب (خارج النشرة); اضطراب الهلع (خارج النشرة)
dose: الاكتئاب (البالغين): 25 ملغ لحد 3 مرات يومياً، وتزيد لـ 150–200 ملغ يومياً (ممكن جرعة وحدة قبل النوم) | كبار السن: ابدأ 10 ملغ يومياً، لحد 30–50 ملغ يومياً | التبول الليلي: 6–7 سنين 25 ملغ، 8–11 سنة 25–50 ملغ، فوق 11 سنة 50–75 ملغ؛ مرة قبل النوم بساعة لمدة لحد 3 شهور، بعدين تخفيف تدريجي | ألم الأعصاب: 10–25 ملغ بالليل، وتزيد لـ 75 ملغ
max: 300 ملغ يومياً (البالغين بالمستشفى)؛ 2.5 ملغ/كغ يومياً للتبول الليلي عند الأطفال
tox: الجرعة الزايدة خطيرة كثير: توسع QRS، اضطرابات نظم بطينية، هبوط ضغط، تشنجات، غيبوبة، متلازمة مضاد الكولين.
anti: بيكربونات الصوديوم وريدي إذا QRS فوق 100 ملي ثانية أو في اضطراب نظم أو هبوط ضغط؛ فحم نشط إذا بكير؛ بنزوديازيبينات للتشنجات؛ وتجنّب الفلومازينيل والفيزوستيغمين.
ade: نشفان التم; إمساك; غباش بالنظر; نعاس; هبوط ضغط وضعي; احتباس بول; زيادة وزن; تعرّق
sade: اضطرابات نظم القلب وإطالة QRS أو QT; تشنجات; أفكار انتحارية عند الشباب (تحذير صندوقي); متلازمة السيروتونين; هوس; نقص الصوديوم; ندرة المحببات (نادر)
ci: جلطة قلب حديثة; حصار قلبي أو اضطرابات نظم; مثبطات MAO خلال 14 يوم; الهوس; مرض كبد شديد
prec: خطر الجرعة الزايدة: اصرف كميات محدودة للمعرضين للخطر; الصرع; الزَّرَق (مغلق الزاوية) وتضخم البروستات; كبار السن (وقوع، تشوش); أمراض القلب: تخطيط قلب; التبول الليلي: تسمم الإخوة بالغلط، خزّنه بأمان
preg: تجنّبه إلا إذا الفايدة أكبر من الخطر (أعراض انسحاب عند المولود). مسموح بالرضاعة (مستويات قليلة).
mon: تخطيط قلب بأمراض القلب أو الجرعات العالية، والمزاج والأفكار الانتحارية، والضغط (واقف)، والتأثيرات المضادة للكولين؛ والمستوى بالدم ببعض الحالات
ix: مثبطات MAO واللينيزوليد: متلازمة سيروتونين وارتفاع ضغط (ممنوع); مثبطات السيروتونين (فلوكسيتين، باروكسيتين): بيرفعوا مستوى الإيميبرامين; الأدوية اللي بتطوّل QT: تأثير إضافي; مضادات الكولين: تأثيرات إضافية; الكحول ومثبطات الجهاز العصبي: نعاس; الأدرينالين بالمخدر الموضعي: ارتفاع ضغط
pearl: كمية أسبوع من دوا ثلاثي الحلقة ممكن تكون قاتلة؛ للأطفال اللي على إيميبرامين للتبول الليلي، اقفل عليه بعيد عن إخوته.

@insulin-human
frm: إنسولين عادي (ذوّاب) 100 وحدة/مل فيالات وأقلام (Actrapid، Humulin R، Insuman Rapid)؛ NPH (إيزوفان) 100 وحدة/مل (Insulatard، Humulin N)؛ مخلوط جاهز 30/70 (Mixtard 30، Humulin 70/30)
moa: إنسولين بشري مأشوب: بيرتبط بمستقبلات الإنسولين، فبيدخّل الجلوكوز للعضلات والدهون، وبيصنّع الغلايكوجين، وبيثبط إنتاج الجلوكوز من الكبد وتكسير الدهون؛ وكمان بيدخّل البوتاسيوم للخلايا. العادي بيبلّش خلال 30 دقيقة (ذروة 2–4 ساعات، بيطوّل 6–8 ساعات)؛ والـ NPH بيبلّش خلال 1–2 ساعة (ذروة 4–8 ساعات، بيطوّل 12–18 ساعة).
ind: السكري النوع الأول; السكري النوع الثاني غير المضبوط على الأدوية الثانية; سكري الحمل; الحماض الكيتوني السكري وحالة فرط الأسمولية (العادي وريدي); ارتفاع البوتاسيوم (العادي وريدي مع جلوكوز); ضبط السكر حول العمليات وبالمستشفى
dose: بداية النوع الثاني (NPH): 10 وحدات أو 0.1–0.2 وحدة/كغ قبل النوم، وتزيد وحدتين كل 3 أيام لحد هدف الصايم | قاعدي ووجبات: المجموع 0.5–1 وحدة/كغ يومياً، تقريباً النص NPH (مقسوم مرتين) والنص عادي قبل الوجبات | المخلوط 30/70: ثلثين الجرعة اليومية قبل الفطور وثلث قبل العشا، قبل الأكل بـ 30 دقيقة | الحماض الكيتوني: إنسولين عادي وريدي 0.1 وحدة/كغ/ساعة (سرعة ثابتة)، وضيف جلوكوز لما السكر ينزل تحت 250 ملغ/دسل | ارتفاع البوتاسيوم: 10 وحدات عادي وريدي مع 50 مل جلوكوز 50% (25 غرام)
max: ما في حد أقصى ثابت؛ يتعدل حسب أهداف السكر
tox: هبوط السكر (تعرّق، رجفة، تشوش، تشنجات، غيبوبة)؛ نقص البوتاسيوم.
anti: جلوكوز فموي 15–20 غرام إذا واعي؛ جلوكوز وريدي (دكستروز 10–20%) أو غلوكاغون 1 ملغ عضلي/تحت الجلد إذا مش واعي؛ وراقب السكر لساعات (الإنسولينات الطويلة).
ade: هبوط السكر; زيادة وزن; تفاعلات مكان الحقن; تضخم الدهن (الحقن المتكرر بنفس المكان); وذمة ببداية العلاج
sade: هبوط سكر شديد مع تشنجات أو غيبوبة; نقص البوتاسيوم (الاستعمال الوريدي); تفاعلات تحسسية (نادرة); تفاقم اعتلال الشبكية مع نزول السكر السريع
ci: هبوط السكر; فرط الحساسية للإنسولين أو المواد المضافة
prec: القصور الكلوي والكبدي (بيحتاج إنسولين أقل); كبار السن واللي عايشين لحالهم; السواقة: افحص قبل ما تسوق; الكحول; المرض: لا توقّف الإنسولين ("قواعد أيام المرض"); بس الإنسولين العادي بينعطى وريدي; لا تشارك الأقلام أبداً
preg: الإنسولين هو الخيار الأول بالحمل (الإنسولينات البشرية مدروسة منيح). مسموح بالرضاعة.
mon: فحص السكر الذاتي، والسكر التراكمي كل 3 شهور، ونوبات الهبوط، وأماكن الحقن، والبوتاسيوم أثناء الوريدي، والوزن
ix: حاصرات بيتا: بتخبي علامات الهبوط; الكورتيكوستيرويدات والثيازيدات ومضادات الذهان: بترفع السكر; الكحول والسلفونيل يوريا ومثبطات ACE والفلوروكينولونات: خطر هبوط أعلى; البيوغليتازون: احتباس سوائل وفشل قلب
pearl: دحرج الإنسولين العكر (NPH أو المخلوط) 10 مرات قبل الحقن؛ المعلق المش مخلوط بيعطي جرعات مش متوقعة.

@ranolazine
frm: أقراص ممتدة المفعول 375، 500، 750، 1000 ملغ (Ranexa)
moa: بيثبط تيار الصوديوم الداخلي المتأخر بخلايا القلب، فبيقلل تراكم الصوديوم والكالسيوم جوا الخلية، وبيحسّن الارتخاء الانبساطي وبيقلل حاجة القلب للأكسجين، بدون ما ينزّل النبض أو الضغط.
ind: الذبحة الصدرية المستقرة المزمنة (إضافة لما الأعراض تستمر على حاصرات بيتا أو حاصرات الكالسيوم، أو لما ما بينتحمّلوا)
dose: ابدأ 375 ملغ مرتين يومياً (أو 500 ملغ مرتين يومياً) | بعد 2–4 أسابيع زِد لـ 500–750 ملغ مرتين يومياً حسب الاستجابة | ينبلع كامل مع أو بدون أكل | مع مثبطات CYP3A4 المتوسطة (ديلتيازيم، فيراباميل، إريثرومايسين، فلوكونازول): أقصى 500 ملغ مرتين يومياً | مع مثبطات P-gp (سيكلوسبورين): خفف الجرعة حسب الحاجة
max: 1000 ملغ مرتين يومياً
tox: دوخة، غثيان، استفراغ، ازدواج رؤية، تشوش، إغماء، إطالة QT، تشنجات بالمستويات العالية.
anti: لا يوجد ترياق. علاج داعم؛ ومراقبة تخطيط القلب.
ade: دوخة; إمساك; غثيان; صداع; ضعف
sade: إطالة QT; فشل كلوي حاد (بالقصور الكلوي الشديد); إغماء; هلوسات وتشوش (المستويات العالية)
ci: القصور الكلوي الشديد (تصفية أقل من 30); تشمع الكبد; مثبطات CYP3A4 القوية (كيتوكونازول، كلاريثرومايسين، ريتونافير); محفّزات CYP3A4 القوية (ريفامبيسين، كاربامازيبين، فينيتوين، عشبة سانت جون); مضادات اضطراب النظم من الفئة Ia أو III غير الأميودارون (بعض النشرات)
prec: إطالة QT أو QT الطويل الخلقي; القصور الكلوي الخفيف للمتوسط: راقب الكرياتينين; كبار السن والوزن القليل; فشل القلب (NYHA III–IV)
preg: تجنّبه (بيانات محدودة). تجنّبه بالرضاعة.
mon: تخطيط القلب (QTc) بالبداية ومع تغيير الجرعة، ووظائف الكلى (كرياتينين) بالقصور الكلوي، وتكرار الذبحة
ix: مثبطات CYP3A4 القوية: ممنوع; الديلتيازيم والفيراباميل والإريثرومايسين والفلوكونازول: أقصى 500 ملغ مرتين يومياً; السيمفاستاتين: أقصى 20 ملغ (بيرتفع مستواه); الديجوكسين: بيرتفع مستواه (راقب); الميتفورمين: أقصى 1700 ملغ يومياً مع رانولازين 1000 ملغ مرتين يومياً; التاكروليموس والسيكلوسبورين والسيروليموس: بيرتفع مستواهم
pearl: الرانولازين ما بينزّل النبض ولا الضغط؛ إضافة مفيدة لما الذبحة مستمرة والضغط والنبض أصلاً واطيين.
"""
