MONO = r"""
@paracetamol
frm: Tablets 500 mg; Syrup/suspension 120 or 250 mg/5 mL; IV infusion 10 mg/mL (1 g/100 mL); Suppositories
moa: Inhibits prostaglandin synthesis mainly in the CNS (COX inhibition at the peroxidase site, which is suppressed by peripheral inflammatory peroxides — hence weak anti-inflammatory action). Antipyresis via the hypothalamic heat-regulating centre; analgesia also involves descending serotonergic pathways and the metabolite AM404 (TRPV1/CB1).
ind: Mild to moderate pain; Fever; Multimodal (opioid-sparing) analgesia, IV perioperatively; First-line analgesic in osteoarthritis and in pregnancy
dose: Adult PO: 500 mg–1 g every 4–6 h | Adult IV (≥50 kg): 1 g every 6 h | Adult IV (<50 kg): 15 mg/kg every 6 h, max 60 mg/kg/day | Risk factors (liver disease, chronic alcohol, malnutrition, <50 kg): max 2–3 g/day | Renal (CrCl ≤30): give every 6–8 h | Paediatric: 10–15 mg/kg every 4–6 h, max 60–75 mg/kg/day (follow product label)
max: 4 g/day in healthy adults (consider 3 g/day for long-term use or with risk factors)
tox: Acute single ingestion ≥150 mg/kg (≈7.5–10 g in adults) can cause hepatotoxicity. Repeated supratherapeutic ingestion: >10 g or >200 mg/kg in 24 h, or >150 mg/kg/day for ≥48 h. Plot a 4–24 h level on the Rumack–Matthew nomogram (acute ingestion with known time only). Toxic metabolite NAPQI depletes glutathione → centrilobular necrosis; liver injury peaks at 72–96 h.
anti: N-acetylcysteine (NAC) — most effective within 8 h of ingestion. Classic IV 21-h regimen: 150 mg/kg over 1 h, then 50 mg/kg over 4 h, then 100 mg/kg over 16 h (shorter SNAP 12-h regimen used in some centres). Activated charcoal if within 1–2 h of a large ingestion.
ade: Generally well tolerated; Nausea; Rash (rare)
sade: Hepatotoxicity (overdose or risk factors); Severe skin reactions — SJS/TEN, AGEP (rare); Thrombocytopenia (rare); Hypotension with rapid IV infusion
ci: Severe hepatic impairment or active liver disease; Hypersensitivity to paracetamol
prec: Chronic alcohol use, malnutrition, low body weight; Chronic liver disease; G6PD deficiency (rare haemolysis); Duplicate therapy — check all combination products (e.g., Norgesic, cold remedies)
preg: Analgesic of choice in pregnancy at the lowest effective dose for the shortest time. Compatible with breastfeeding.
mon: LFTs and paracetamol level after overdose; INR in patients on warfarin taking regular doses
ix: Warfarin — regular use ≥2 g/day for several days can raise INR; Enzyme inducers (carbamazepine, phenytoin, rifampicin) and chronic alcohol — ↑ NAPQI formation; Metoclopramide speeds absorption, while cholestyramine reduces it
pearl: Always ask about hidden paracetamol in combination products (e.g., Orphenadrine/Paracetamol on the Al-Bashir list).

@amlodipine
frm: Tablets 5 mg, 10 mg (also in combinations with valsartan, atorvastatin and others)
moa: Dihydropyridine calcium channel blocker: blocks L-type voltage-gated Ca²⁺ channels, mainly in vascular smooth muscle → arteriolar vasodilation, ↓ peripheral resistance and BP. Relieves angina by ↓ afterload and coronary vasospasm. Very long half-life (30–50 h) gives smooth 24-h control.
ind: Hypertension; Chronic stable angina; Vasospastic (Prinzmetal) angina
dose: Adult: 5 mg once daily; titrate to 10 mg once daily after 1–2 weeks | Elderly, frail or hepatic impairment: start 2.5 mg once daily | Renal: no adjustment (not dialysable) | Paediatric (6–17 y, HTN): 2.5–5 mg once daily
max: 10 mg/day
tox: No defined toxic threshold. Overdose causes profound vasodilatory hypotension with reflex tachycardia; at high doses selectivity is lost → bradycardia, AV block, hyperglycaemia. Effects may be delayed and prolonged. CCBs are dangerous in small ingestions in young children — refer to poison centre.
anti: No specific antidote. IV fluids; IV calcium (calcium gluconate 10% 30–60 mL or calcium chloride 10% 10–20 mL); high-dose insulin euglycaemia therapy (insulin 1 unit/kg bolus, then 0.5–1 unit/kg/h with dextrose, titrated up); vasopressors (norepinephrine); lipid emulsion or methylene blue in refractory shock. Activated charcoal early.
ade: Peripheral (ankle) oedema — dose-related; Flushing; Headache; Dizziness; Palpitations; Fatigue
sade: Hypotension; Gingival hyperplasia; Worsening angina on initiation (rare); Raised liver enzymes (rare)
ci: Severe hypotension; Shock including cardiogenic shock; Severe left ventricular outflow obstruction (e.g., high-grade aortic stenosis); Haemodynamically unstable heart failure after acute MI
prec: Hepatic impairment (prolonged half-life); Heart failure (not first-line, but neutral in HFrEF); Elderly
preg: Limited human data; use only if benefit outweighs risk (nifedipine, labetalol and methyldopa are preferred in pregnancy). Small amounts in breast milk — generally considered acceptable.
mon: BP, heart rate, oedema; LFTs if hepatic disease
ix: CYP3A4 inhibitors (clarithromycin, azole antifungals, diltiazem) ↑ levels → hypotension/oedema; CYP3A4 inducers (rifampicin, carbamazepine, phenytoin) ↓ effect; Simvastatin — limit to 20 mg/day; Tacrolimus/ciclosporin levels may rise
pearl: Amlodipine oedema responds poorly to diuretics; adding an ACE inhibitor or ARB reduces it.

@atorvastatin
frm: Tablets 10, 20, 40, 80 mg (also with amlodipine or ezetimibe)
moa: Competitive inhibitor of HMG-CoA reductase (rate-limiting step of cholesterol synthesis) → ↓ hepatic cholesterol → up-regulation of LDL receptors → ↑ LDL clearance from plasma. Modest TG reduction; pleiotropic anti-inflammatory and plaque-stabilising effects.
ind: Primary hypercholesterolaemia and mixed dyslipidaemia; Primary and secondary prevention of ASCVD (MI, stroke); Familial hypercholesterolaemia; High-intensity therapy after ACS (80 mg)
dose: Adult: 10–80 mg once daily, any time of day | Moderate intensity: 10–20 mg; high intensity: 40–80 mg | Renal: no adjustment | Hepatic: contraindicated in active liver disease | Paediatric (HeFH, ≥10 y): 10–20 mg once daily
max: 80 mg/day
tox: Acute overdose is generally of low toxicity; no defined toxic dose. The main concern is myopathy/rhabdomyolysis with chronic use or interactions.
anti: No specific antidote; supportive care. Not dialysable (highly protein-bound).
ade: Myalgia; Arthralgia; Diarrhoea; Dyspepsia; Nasopharyngitis; Raised transaminases
sade: Myopathy and rhabdomyolysis; Immune-mediated necrotising myopathy (rare); Hepatotoxicity (rare); Small increase in new-onset diabetes; Interstitial lung disease (rare)
ci: Active liver disease or unexplained persistent raised transaminases; Pregnancy and breastfeeding; Hypersensitivity
prec: Myopathy risk factors — age >65, hypothyroidism, renal impairment, heavy alcohol use, interacting drugs; Check CK if muscle symptoms; History of haemorrhagic stroke (high doses)
preg: Avoid in pregnancy and breastfeeding (stop before conception where possible).
mon: Lipid profile 4–12 weeks after starting, then periodically; Baseline ALT; CK if muscle symptoms; HbA1c in at-risk patients
ix: Clarithromycin — max atorvastatin 20 mg or pause statin; Ciclosporin — avoid (or max 10 mg/day per some labels); Voriconazole/itraconazole ↑ myopathy risk; Gemfibrozil ↑ myopathy (fenofibrate preferred); Colchicine — myopathy; Large amounts of grapefruit juice
pearl: Unlike simvastatin, atorvastatin can be taken at any time of day (long half-life and active metabolites).

@bisoprolol
frm: Tablets 1.25, 2.5, 5, 10 mg
moa: Highly β1-selective adrenoceptor blocker without intrinsic sympathomimetic activity → ↓ heart rate, contractility, AV conduction and renin release; ↓ myocardial O₂ demand. In HFrEF, blunts chronic sympathetic over-activation and adverse remodelling.
ind: Hypertension; Stable angina; Heart failure with reduced EF (with ACEi/ARNI, MRA, SGLT2 inhibitor); Rate control in atrial fibrillation
dose: HTN/angina: 5 mg once daily; usual max 10 mg (up to 20 mg) | HFrEF: start 1.25 mg once daily; double every ≥2 weeks as tolerated to target 10 mg once daily | Renal (CrCl <20) or severe hepatic impairment: max 10 mg/day | Do not stop abruptly — taper over 1–2 weeks
max: 20 mg/day (hypertension); 10 mg/day (heart failure)
tox: No defined toxic dose. Overdose → bradycardia, hypotension, AV block, bronchospasm, hypoglycaemia, acute heart failure; seizures/coma in severe cases (more with lipophilic agents such as propranolol).
anti: Glucagon 50–150 mcg/kg (≈3–10 mg) IV bolus, then 1–5 mg/h infusion. Atropine for bradycardia; high-dose insulin euglycaemia therapy; IV calcium; vasopressors/inotropes; cardiac pacing.
ade: Bradycardia; Fatigue; Cold extremities; Dizziness; Headache; GI upset
sade: Severe bradycardia / AV block; Worsening heart failure on initiation; Bronchospasm (less than non-selective agents); Masking of hypoglycaemia symptoms; Rebound angina or MI on abrupt withdrawal
ci: Acute decompensated HF requiring IV inotropes; Cardiogenic shock; 2nd/3rd-degree AV block or sick sinus syndrome without pacemaker; Symptomatic bradycardia or hypotension; Severe asthma or severe COPD; Severe peripheral arterial disease / Raynaud's; Untreated phaeochromocytoma; Metabolic acidosis
prec: Diabetes (masks hypoglycaemia); Asthma/COPD (start low); Psoriasis; Thyrotoxicosis (masks signs); First-degree AV block; Never stop abruptly in coronary disease
preg: May cause fetal growth restriction and neonatal bradycardia/hypoglycaemia; use only if needed (labetalol preferred). Monitor breastfed infants.
mon: Heart rate, BP, signs of heart failure; blood glucose in diabetics
ix: Verapamil/diltiazem (especially IV) → severe bradycardia, AV block, hypotension; Digoxin, amiodarone, ivabradine → additive bradycardia; Clonidine/moxonidine → rebound hypertension on withdrawal (stop the β-blocker first); Insulin/sulfonylureas — masked hypoglycaemia; NSAIDs reduce antihypertensive effect

@furosemide
frm: Tablets 40 mg; Injection 10 mg/mL (20 mg/2 mL)
moa: Loop diuretic: inhibits the Na⁺-K⁺-2Cl⁻ cotransporter (NKCC2) in the thick ascending limb of the loop of Henle → marked natriuresis and diuresis; ↑ excretion of K⁺, Mg²⁺, Ca²⁺ and H⁺. IV furosemide also causes early venodilation (↓ preload) in acute pulmonary oedema.
ind: Oedema due to heart failure, cirrhosis, nephrotic syndrome or renal disease; Acute pulmonary oedema; Hypertension with fluid overload or renal impairment; Hypercalcaemia (after rehydration)
dose: Oedema PO: 20–80 mg once daily, titrated by 20–40 mg; may be given twice daily | Acute HF IV: 20–40 mg slow IV; if already on a loop, give 1–2.5 × the usual oral dose IV | IV rate: ≤4 mg/min (ototoxicity) | Infusion: 5–40 mg/h | Renal impairment: higher doses needed; avoid in anuria | Paediatric: 1–2 mg/kg PO per dose (max 6 mg/kg/day); 1 mg/kg IV
max: Usually up to 600 mg/day orally for resistant oedema (higher only under specialist supervision); IV infusion rate ≤4 mg/min
tox: No defined toxic dose. Overdose → massive diuresis, dehydration, hypovolaemia, hypotension, hypokalaemia, hyponatraemia, hypomagnesaemia, metabolic alkalosis, arrhythmias.
anti: No specific antidote; replace fluids and electrolytes; monitor ECG and potassium.
ade: Hypokalaemia; Hyponatraemia; Hypomagnesaemia; Hypovolaemia / dizziness; Postural hypotension; Hyperuricaemia / gout; Hyperglycaemia
sade: Ototoxicity (tinnitus, deafness — rapid IV, high doses, with aminoglycosides); AKI from volume depletion; Severe electrolyte disturbance → arrhythmias; Pancreatitis; Interstitial nephritis; SJS (rare)
ci: Anuria; Severe hypovolaemia or dehydration; Severe hypokalaemia or hyponatraemia; Hepatic pre-coma/coma
prec: Cirrhosis (risk of encephalopathy and hepatorenal syndrome); Gout; Diabetes; Prostatic hypertrophy (urinary retention); Elderly; Sulfonamide allergy (low cross-reactivity)
preg: Use only if clearly needed (may reduce placental perfusion). May suppress lactation.
mon: K⁺, Na⁺, Mg²⁺, creatinine/urea, fluid balance and daily weight, BP; hearing with high-dose IV
ix: Aminoglycosides, vancomycin → ↑ ototoxicity/nephrotoxicity; Digoxin → toxicity via hypokalaemia; NSAIDs ↓ diuretic effect and ↑ AKI risk; Lithium levels ↑; Corticosteroids, salbutamol, amphotericin → additive hypokalaemia; ACEi/ARB → first-dose hypotension
pearl: Oral bioavailability is variable (~50%): roughly, the IV dose ≈ half the oral dose.

@spironolactone
frm: Tablets 25, 50, 100 mg
moa: Competitive antagonist of the mineralocorticoid (aldosterone) receptor in the distal tubule and collecting duct → ↑ Na⁺ and water excretion, ↓ K⁺ and H⁺ excretion (potassium-sparing). Blocks aldosterone-mediated myocardial fibrosis; has anti-androgenic effects.
ind: Heart failure with reduced EF (NYHA II–IV); Ascites and oedema in cirrhosis; Primary hyperaldosteronism; Resistant hypertension; Nephrotic oedema
dose: HFrEF: 12.5–25 mg once daily; max 50 mg/day | Cirrhotic ascites: 100 mg once daily (with furosemide 40 mg); titrate to max 400 mg/day | Resistant HTN: 25–50 mg/day | Primary hyperaldosteronism: 100–400 mg/day | Renal: avoid in HF if eGFR <30 or K⁺ >5.0 mmol/L | Paediatric: 1–3 mg/kg/day
max: 400 mg/day (ascites, hyperaldosteronism); 50 mg/day in heart failure
tox: Acute overdose is usually mild (drowsiness, confusion, nausea, vomiting, diarrhoea). Hyperkalaemia is the main danger, especially with renal impairment.
anti: No specific antidote; stop drug and treat hyperkalaemia (IV calcium gluconate if ECG changes, insulin–dextrose, nebulised salbutamol, potassium binders, dialysis if refractory).
ade: Hyperkalaemia; Gynaecomastia / breast tenderness; Menstrual irregularity; Dizziness; GI upset
sade: Life-threatening hyperkalaemia; AKI; Hyponatraemia; Metabolic acidosis; SJS (rare)
ci: Hyperkalaemia (K⁺ >5.0 mmol/L); Addison's disease; Anuria or severe renal impairment; Concomitant eplerenone or other potassium-sparing diuretics
prec: Elderly, diabetes, CKD; With ACEi/ARB/ARNI → check K⁺ frequently; Avoid NSAIDs and potassium supplements
preg: Avoid (anti-androgenic effect on the male fetus). Metabolite (canrenone) appears in breast milk in small amounts — generally considered compatible.
mon: K⁺ and creatinine at baseline, at 3 days and 1 week, then monthly for 3 months, then every 3 months (heart failure); BP; Na⁺
ix: ACEi, ARB, ARNI, potassium supplements (KCl, Sopa-K), amiloride, trimethoprim, ciclosporin/tacrolimus, heparin → hyperkalaemia; NSAIDs ↓ effect and ↑ hyperkalaemia/AKI; Digoxin — may ↑ levels and interfere with assays; Lithium ↑ levels

@enalapril
frm: Tablets 5, 10, 20 mg
moa: Prodrug converted to enalaprilat, which inhibits angiotensin-converting enzyme → ↓ angiotensin II (vasoconstriction, aldosterone release) and ↑ bradykinin → vasodilation, ↓ afterload and preload, natriuresis. Lowers intraglomerular pressure (renoprotective in proteinuria).
ind: Hypertension; Heart failure with reduced EF; Asymptomatic LV dysfunction; Proteinuric CKD / diabetic nephropathy
dose: HTN: start 5 mg once daily (2.5 mg if on diuretics or volume-depleted); usual 10–20 mg/day in 1–2 doses | HFrEF: 2.5 mg twice daily; titrate to target 10–20 mg twice daily | Renal (CrCl ≤30): start 2.5 mg/day | Haemodialysis: 2.5 mg on dialysis days | Paediatric (HTN, ≥1 month): 0.08 mg/kg once daily (max 5 mg) initially
max: 40 mg/day
tox: No defined toxic dose. Overdose → hypotension (may be severe), bradycardia, hyperkalaemia, renal failure.
anti: No specific antidote; IV 0.9% saline for hypotension; haemodialysis removes enalaprilat.
ade: Dry cough (bradykinin); Dizziness; First-dose hypotension; Hyperkalaemia; Rise in creatinine; Headache
sade: Angioedema (can occur at any time, higher risk in Black patients); AKI (bilateral renal artery stenosis, volume depletion, NSAIDs); Severe hyperkalaemia; Neutropenia/agranulocytosis (rare); Cholestatic jaundice (rare)
ci: History of ACE inhibitor–associated angioedema or hereditary/idiopathic angioedema; Pregnancy (2nd and 3rd trimesters); Within 36 h of sacubitril/valsartan; Aliskiren in diabetes or eGFR <60
prec: Volume depletion; Renal artery stenosis; Aortic stenosis; Hyperkalaemia risk; A creatinine rise up to 30% after starting is acceptable
preg: Contraindicated — fetotoxic (oligohydramnios, renal failure, skull hypoplasia); stop as soon as pregnancy is detected. Enalapril is compatible with breastfeeding (a preferred ACE inhibitor).
mon: BP, K⁺, creatinine/eGFR at baseline and 1–2 weeks after starting or titrating
ix: Sacubitril/valsartan — contraindicated (angioedema, 36-h washout); Spironolactone, amiloride, KCl, trimethoprim, ARBs → hyperkalaemia; NSAIDs → ↓ effect and AKI ("triple whammy" with diuretics); Lithium ↑ levels; Diuretics → first-dose hypotension

@warfarin
frm: Tablets 1, 3, 5 mg and other strengths (often colour-coded by strength — check the product)
moa: Vitamin K antagonist: inhibits vitamin K epoxide reductase (VKORC1) → ↓ synthesis of active clotting factors II, VII, IX and X and of proteins C and S. Full antithrombotic effect takes 5–7 days (factor II half-life ~60 h); early transient prothrombotic state as protein C falls first.
ind: Treatment and prevention of DVT/PE; Stroke prevention in AF (mandatory option with mechanical valves or moderate–severe mitral stenosis); Mechanical heart valves; LV thrombus; Antiphospholipid syndrome
dose: Initiation: commonly 5 mg once daily (2–5 mg in elderly, liver disease, HF, low weight or interacting drugs); adjust by INR | Target INR: 2.0–3.0 for most indications; 2.5–3.5 for mechanical mitral or high-risk valves | VTE: overlap with heparin/LMWH ≥5 days AND until INR ≥2 for 24 h | Maintenance: individualised (typically 2–10 mg/day), same time each day
max: No fixed maximum — titrated to INR
tox: Toxicity is INR-related bleeding rather than dose-related. A single acute ingestion in a non-anticoagulated person usually causes coagulopathy after 24–48 h. Superwarfarin rodenticides cause prolonged coagulopathy.
anti: Vitamin K1 (phytonadione). INR 4.5–10, no bleeding: hold 1–2 doses ± vitamin K 1–2.5 mg PO. INR >10, no bleeding: vitamin K 2.5–5 mg PO. Major bleeding: stop warfarin + vitamin K 5–10 mg slow IV + 4-factor prothrombin complex concentrate (25–50 units/kg by INR), or FFP if PCC unavailable.
ade: Minor bleeding (gums, nosebleeds, bruising); GI upset
sade: Major bleeding (GI, intracranial); Warfarin-induced skin necrosis (early, protein C deficiency); Purple toe syndrome; Calciphylaxis; Warfarin embryopathy
ci: Active major bleeding or high bleeding risk; Pregnancy (except selected mechanical-valve cases under specialist care); Recent or planned CNS/eye surgery; Severe uncontrolled hypertension; Unsupervised patients with poor adherence or dementia
prec: Many drug and food interactions (keep vitamin K intake consistent); Elderly and falls risk; Hepatic or renal impairment; Changes in thyroid status; CYP2C9/VKORC1 polymorphisms
preg: Contraindicated (teratogenic in weeks 6–12; fetal bleeding) — switch to LMWH. Compatible with breastfeeding.
mon: INR every 2–3 days at initiation until stable, then every 4–12 weeks; re-check INR whenever an interacting drug is started or stopped; CBC; bleeding signs
ix: ↑ INR: amiodarone (reduce dose 30–50%), metronidazole, co-trimoxazole, fluconazole/voriconazole, miconazole oral gel, ciprofloxacin/levofloxacin, clarithromycin, allopurinol, regular paracetamol; ↑ bleeding: aspirin, clopidogrel, ticagrelor, NSAIDs, other anticoagulants; ↓ INR: rifampicin, carbamazepine, phenytoin, vitamin K, enteral feeds
pearl: The amiodarone interaction develops over weeks and persists for months after amiodarone is stopped.

@rivaroxaban
frm: Tablets 2.5, 10, 15, 20 mg
moa: Direct, selective, reversible inhibitor of factor Xa (free, clot-bound and prothrombinase-bound) → ↓ thrombin generation and thrombus formation. Does not need antithrombin.
ind: Stroke prevention in non-valvular AF; Treatment of DVT/PE and prevention of recurrence; VTE prophylaxis after hip/knee replacement; CAD/PAD (2.5 mg twice daily + aspirin)
dose: NVAF: 20 mg once daily with the evening meal; 15 mg once daily if CrCl 15–49 | DVT/PE treatment: 15 mg twice daily with food for 21 days, then 20 mg once daily | Extended VTE prevention (after 6 months): 10 mg once daily (20 mg if high risk) | Hip/knee arthroplasty: 10 mg once daily (hip 5 weeks, knee 2 weeks) | CAD/PAD: 2.5 mg twice daily + aspirin 75–100 mg | Renal: avoid if CrCl <15 | Hepatic: avoid in Child–Pugh B/C or with coagulopathy
max: 30 mg/day during the first 21 days of VTE treatment; otherwise 20 mg/day
tox: Overdose → bleeding. Absorption is saturable above ~50 mg, so plasma levels plateau. Activated charcoal may reduce absorption if given early.
anti: Andexanet alfa (specific factor Xa inhibitor reversal). If unavailable: 4-factor PCC 50 units/kg. Activated charcoal early after ingestion; tranexamic acid as adjunct. Not dialysable (highly protein-bound).
ade: Bleeding (gums, nose, GI, urinary); Anaemia; Dizziness; Nausea; Raised transaminases
sade: Major or intracranial bleeding; Spinal/epidural haematoma with neuraxial anaesthesia; Hepatotoxicity (rare); Thrombotic events after premature discontinuation
ci: Active clinically significant bleeding; Lesions at high bleeding risk; Other anticoagulants (except when switching); Hepatic disease with coagulopathy (Child–Pugh B/C); Pregnancy and breastfeeding; Mechanical heart valves; Triple-positive antiphospholipid syndrome
prec: 15 mg and 20 mg doses must be taken with food; Renal impairment; Elderly or low body weight; Timing around neuraxial anaesthesia; Concomitant antiplatelets/NSAIDs
preg: Contraindicated; avoid in breastfeeding.
mon: CrCl at least yearly (more often if CrCl <60 or elderly); Hb and bleeding signs; baseline LFTs
ix: Strong CYP3A4 + P-gp inhibitors (ketoconazole, itraconazole, voriconazole, posaconazole, ritonavir) → avoid; Clarithromycin, fluconazole → moderate ↑ (caution); Strong inducers (rifampicin, carbamazepine, phenytoin) → avoid; Antiplatelets, NSAIDs, SSRIs → bleeding

@clopidogrel
frm: Tablets 75 mg (300 mg loading tablets in some markets)
moa: Prodrug activated by hepatic CYP2C19 to an active thiol metabolite that irreversibly blocks the platelet P2Y12 ADP receptor → inhibits ADP-mediated GP IIb/IIIa activation and aggregation for the platelet's lifespan (7–10 days).
ind: Acute coronary syndrome (with aspirin — DAPT); After PCI with stenting; Minor ischaemic stroke / high-risk TIA (short DAPT); Peripheral arterial disease; Secondary prevention when aspirin is not tolerated
dose: Maintenance: 75 mg once daily | ACS/PCI loading: 300–600 mg once, then 75 mg daily | Minor stroke/high-risk TIA: 300–600 mg load then 75 mg daily + aspirin for 21 days | Renal/hepatic: no adjustment (caution in severe hepatic disease) | Elective surgery: stop 5 days before when appropriate
max: 75 mg/day maintenance (single loading dose up to 600 mg)
tox: Overdose → prolonged bleeding time and bleeding; no defined toxic dose.
anti: No specific antidote. Platelet transfusion may restore haemostasis in life-threatening bleeding; desmopressin may be considered.
ade: Bleeding and bruising; Dyspepsia; Diarrhoea; Rash
sade: Major or intracranial bleeding; Thrombotic thrombocytopenic purpura (rare); Neutropenia/agranulocytosis (rare); SJS; Cross-hypersensitivity with other thienopyridines
ci: Active pathological bleeding (peptic ulcer, intracranial haemorrhage); Severe hepatic impairment; Hypersensitivity
prec: CYP2C19 poor metabolisers (reduced effect); Surgery or recent trauma; Concomitant anticoagulants/NSAIDs (consider PPI — pantoprazole preferred)
preg: Use only if clearly needed (limited data). Avoid in breastfeeding where possible.
mon: CBC; bleeding signs; features of TTP
ix: Omeprazole/esomeprazole (CYP2C19 inhibition) ↓ activation — avoid, pantoprazole preferred; Fluconazole/voriconazole ↓ effect; Anticoagulants, NSAIDs, SSRIs ↑ bleeding; Opioids (morphine) delay absorption; Repaglinide levels ↑ (CYP2C8) — avoid

@aspirin
frm: Tablets 75/81/100 mg (enteric-coated or buffered); 300–500 mg analgesic tablets
moa: Irreversibly acetylates COX-1 (and COX-2) → ↓ platelet thromboxane A2 for the platelet's lifespan (antiplatelet effect at low dose). Higher doses inhibit prostaglandin synthesis → analgesic, antipyretic and anti-inflammatory effects.
ind: Secondary prevention of MI, ischaemic stroke and TIA; Acute coronary syndrome (loading); After PCI/CABG; Peripheral arterial disease; Pre-eclampsia prevention (low dose); Analgesia/antipyresis (higher doses, now less used)
dose: Antiplatelet: 75–100 mg once daily | ACS loading: 150–300 mg chewed (non-enteric-coated), then 75–100 mg daily | Analgesic: 300–900 mg every 4–6 h; max 4 g/day | Paediatric: avoid under 16 years (Reye's syndrome) except specialist indications (e.g., Kawasaki disease)
max: 4 g/day (analgesic doses)
tox: Salicylate toxicity: <150 mg/kg — mild; 150–300 mg/kg — moderate; >300 mg/kg — severe; >500 mg/kg — potentially lethal. Features: tinnitus, vomiting, hyperventilation (respiratory alkalosis) then metabolic acidosis, hyperthermia, CNS hypoglycaemia, non-cardiogenic pulmonary oedema, coma.
anti: No specific antidote. Activated charcoal (repeat doses for enteric-coated tablets); IV sodium bicarbonate for urinary alkalinisation (target urine pH 7.5–8.5); correct hypokalaemia; give glucose; haemodialysis for severe toxicity (very high level, altered mental status, renal failure, pulmonary oedema, refractory acidosis).
ade: Dyspepsia; GI irritation; Bruising
sade: GI ulceration and bleeding; Haemorrhagic stroke; Bronchospasm (aspirin-exacerbated respiratory disease); Reye's syndrome in children; Salicylism (tinnitus) at high doses; Angioedema
ci: Children <16 years (Reye's syndrome); Active peptic ulcer or GI bleeding; Haemophilia and bleeding disorders; History of aspirin/NSAID-induced asthma or urticaria; Severe hepatic or renal failure; Third trimester at analgesic doses
prec: Asthma; Previous peptic ulcer (add PPI); G6PD deficiency; Uncontrolled hypertension; Surgery; Concomitant anticoagulants
preg: Low dose (75–150 mg) is used to prevent pre-eclampsia. Avoid analgesic doses, especially in the third trimester (premature ductus closure, bleeding). Low dose is acceptable during breastfeeding; avoid high doses.
mon: Signs of GI bleeding, Hb; salicylate levels at high doses
ix: Ibuprofen taken before aspirin may block its antiplatelet effect — give aspirin first (≥30 min before ibuprofen); Anticoagulants, clopidogrel, ticagrelor ↑ bleeding; Ticagrelor — keep aspirin ≤100 mg/day; Methotrexate ↑ toxicity (high-dose aspirin); Corticosteroids ↑ GI ulceration

@digoxin
frm: Tablets 0.0625 mg, 0.25 mg; Injection 0.25 mg/mL (0.5 mg/2 mL)
moa: Inhibits myocardial Na⁺/K⁺-ATPase → ↑ intracellular Na⁺ → ↑ intracellular Ca²⁺ via Na⁺/Ca²⁺ exchange → positive inotropy. Increases vagal tone → slows AV-nodal conduction (ventricular rate control) and sinus rate.
ind: Rate control in atrial fibrillation/flutter (especially with heart failure or sedentary patients); Symptomatic HFrEF despite optimal therapy (reduces hospitalisation)
dose: AF rapid loading: 0.75–1.5 mg in divided doses over 24 h (e.g., 0.5 mg, then 0.25 mg every 6 h) | IV loading: 0.25–0.5 mg, then 0.25 mg every 6 h; total ≤1–1.5 mg | Maintenance: 0.0625–0.25 mg once daily by renal function, age and weight | HF: 0.125–0.25 mg once daily (no loading) | Renal impairment/elderly: 0.0625–0.125 mg daily; monitor levels | Target level (≥6 h post-dose): 0.5–0.9 ng/mL in HF; up to ~1.2–2 ng/mL in AF
max: Individualised by level and renal function; maintenance rarely >0.25 mg/day
tox: Narrow therapeutic index. Toxicity is likely at levels >2 ng/mL, and can occur at lower levels with hypokalaemia, hypomagnesaemia, hypercalcaemia or hypothyroidism. Acute ingestion >10 mg in adults (>4 mg or 0.1 mg/kg in children) can be life-threatening. Features: nausea, vomiting, anorexia, yellow-green vision (xanthopsia), confusion and almost any arrhythmia (bidirectional VT, bigeminy, atrial tachycardia with block, AV block). Acute toxicity causes hyperkalaemia (K⁺ >5 = poor prognosis).
anti: Digoxin-specific antibody fragments (DigiFab). Number of vials = (serum digoxin ng/mL × weight kg) ÷ 100, or (mg ingested × 0.8) ÷ 0.5. Empirical: ~10 vials for acute, 3–6 vials for chronic toxicity. Correct K⁺ and Mg²⁺; atropine for bradycardia; activated charcoal early.
ade: Nausea; Anorexia; Dizziness; Fatigue; Bradycardia
sade: Arrhythmias (bidirectional VT, atrial tachycardia with block); Heart block; Visual disturbance (xanthopsia); Confusion/delirium in the elderly; Gynaecomastia with long-term use
ci: Ventricular fibrillation; 2nd/3rd-degree AV block without pacemaker; WPW syndrome with AF; Digoxin toxicity; Hypertrophic obstructive cardiomyopathy (relative)
prec: Renal impairment (main route of elimination); Elderly; Electrolyte disturbances; Hypothyroidism; Before cardioversion (withhold)
preg: Used in pregnancy when needed (also for fetal arrhythmias). Compatible with breastfeeding.
mon: Digoxin level (≥6 h post-dose), K⁺, Mg²⁺, creatinine; heart rate and ECG; symptoms of toxicity
ix: Amiodarone ↑ digoxin ~70–100% — halve the digoxin dose; Verapamil, diltiazem, clarithromycin, ciclosporin (P-gp) ↑ levels; Loop/thiazide diuretics, amphotericin, corticosteroids → hypokalaemia → toxicity; β-blockers, ivabradine → additive bradycardia; Rifampicin ↓ levels

@amiodarone
frm: Tablets 200 mg; Injection 50 mg/mL (150 mg/3 mL)
moa: Class III antiarrhythmic: blocks K⁺ channels → prolongs action potential duration, refractory period and QT. Also has class I (Na⁺), class II (non-competitive β) and class IV (Ca²⁺) actions; vasodilator. Iodine-rich (37% iodine) and extremely long half-life (40–55 days).
ind: Life-threatening ventricular arrhythmias (VT/VF, including shock-refractory cardiac arrest); AF/flutter — rhythm control and cardioversion, rate control in HF or critically ill patients; Refractory SVT
dose: Cardiac arrest (VF/pulseless VT): 300 mg IV/IO after the 3rd shock, then 150 mg after the 5th | Stable VT/AF IV: 5 mg/kg (≈300 mg) over 20–120 min, then 900 mg over 24 h | Oral loading: 200 mg three times daily for 1 week, then twice daily for 1 week, then 100–200 mg once daily | IV: use 5% dextrose only; central line preferred for concentrations >2 mg/mL (phlebitis) | Renal: no adjustment
max: IV 2.2 g/24 h; oral maintenance at the lowest effective dose (usually ≤200 mg/day for AF)
tox: Acute overdose is rare (slow absorption): bradycardia, AV block, hypotension, QT prolongation/torsades. Chronic toxicity is the major problem (cumulative dose).
anti: No specific antidote; supportive — atropine/pacing for bradycardia, IV magnesium and overdrive pacing for torsades. Not dialysable.
ade: Photosensitivity and blue-grey skin discoloration; Corneal microdeposits; Nausea and constipation; Tremor; Raised LFTs; Bradycardia; Hypo- or hyperthyroidism
sade: Pulmonary toxicity (pneumonitis/fibrosis); Hepatotoxicity; Thyrotoxicosis; QT prolongation and torsades; Optic neuropathy; Peripheral neuropathy; Severe bradycardia/AV block; Hypotension with IV use; Phlebitis (peripheral IV)
ci: Sinus bradycardia or SA/AV block without pacemaker; Sick sinus syndrome; Thyroid dysfunction (relative); Iodine hypersensitivity; Concomitant drugs that cause torsades (check each combination)
prec: Very long half-life → interactions and toxicity persist for months; Baseline and periodic thyroid, liver, lung and eye assessment; Sun protection; Correct K⁺/Mg²⁺ before use
preg: Avoid (fetal thyroid toxicity, bradycardia). Contraindicated in breastfeeding (high milk levels).
mon: ECG (QTc, HR); TFTs and LFTs at baseline then every 6 months; chest X-ray at baseline (PFTs if symptoms); yearly eye exam; K⁺, Mg²⁺
ix: Warfarin ↑ INR — reduce dose 30–50%; Digoxin ↑ — halve dose; Simvastatin (max 20 mg) and other statins — myopathy; QT-prolonging drugs (haloperidol, macrolides, fluoroquinolones, ondansetron, azoles) → torsades; β-blockers, diltiazem, verapamil, ivabradine → bradycardia/AV block; Ciclosporin/tacrolimus ↑ levels; Dabigatran ↑; Sofosbuvir → severe bradycardia (avoid)

@metformin
frm: Tablets 500, 850, 1000 mg; extended-release 500, 750, 1000 mg (also in DPP-4/SGLT2 combinations)
moa: Biguanide: ↓ hepatic gluconeogenesis (mitochondrial effects, AMPK activation), ↑ peripheral insulin sensitivity and glucose uptake, ↓ intestinal glucose absorption, ↑ GLP-1. Does not cause hypoglycaemia on its own; weight-neutral or modest weight loss.
ind: Type 2 diabetes — first line, alone or in combination; Prediabetes in selected high-risk patients; PCOS (insulin resistance, off-label)
dose: IR: start 500 mg once–twice daily (or 850 mg once daily) with meals; increase by 500 mg weekly; usual 1.5–2 g/day in divided doses | XR: 500–2000 mg once daily with the evening meal | eGFR 45–59: continue, review dose | eGFR 30–44: max 1 g/day; do not initiate | eGFR <30: contraindicated | Iodinated contrast: withhold in at-risk patients; restart after 48 h if renal function stable | Paediatric (≥10 y): 500 mg twice daily, max 2 g/day
max: IR 2,550 mg/day (US) or 3,000 mg/day (UK); XR 2,000 mg/day
tox: Hypoglycaemia is uncommon. Large ingestions can cause severe metformin-associated lactic acidosis (MALA) — high lactate with raised anion gap. Risk is higher with renal failure, hypoxia, sepsis and alcohol.
anti: No specific antidote; supportive care. Haemodialysis removes metformin and corrects acidosis — indicated for lactate >20 mmol/L, pH ≤7.0, shock, reduced consciousness or failure of standard therapy.
ade: Diarrhoea; Nausea; Abdominal discomfort; Metallic taste; Anorexia
sade: Lactic acidosis (rare — renal failure, hypoxia, sepsis, contrast); Vitamin B12 deficiency with long-term use (neuropathy, anaemia)
ci: eGFR <30 mL/min/1.73 m²; Acute metabolic acidosis or DKA; Conditions with tissue hypoxia (shock, sepsis, acute HF, respiratory failure, recent MI); Severe hepatic impairment; Alcohol intoxication
prec: Withhold on "sick days" (vomiting, dehydration) and before major surgery; Elderly; Check vitamin B12 periodically; Ramadan fasting — usually safe, redistribute doses to iftar/suhoor
preg: Can be used in pregnancy (type 2 or gestational diabetes) under specialist care. Compatible with breastfeeding.
mon: HbA1c every 3–6 months; eGFR at least yearly (more often if eGFR <60); vitamin B12 periodically
ix: Iodinated contrast → lactic acidosis risk (withhold); Alcohol ↑ lactic acidosis; Topiramate, acetazolamide (carbonic anhydrase inhibitors) ↑ acidosis risk; Corticosteroids, thiazides ↑ glucose; Insulin/sulfonylureas → hypoglycaemia when combined

@insulin-glargine
frm: Lantus 100 units/mL (pen, vial); Toujeo 300 units/mL (pen); biosimilars 100 units/mL
moa: Long-acting basal insulin analogue: soluble at acidic pH, it forms microprecipitates in subcutaneous tissue at neutral pH and is released slowly with a flat, ~24-h profile. Activates the insulin receptor → ↑ glucose uptake in muscle and fat, ↓ hepatic glucose output, ↓ lipolysis and proteolysis.
ind: Type 1 diabetes (basal, with prandial insulin); Type 2 diabetes requiring insulin; Basal-bolus regimens in hospital
dose: Type 2 insulin-naïve: 10 units (or 0.1–0.2 units/kg) once daily at the same time; titrate by 2 units every 3 days to fasting target (e.g., 80–130 mg/dL) | Type 1: basal is about one-third to half of total daily insulin | Hospital basal-bolus: 0.1–0.25 units/kg/day basal depending on risk | Renal/hepatic impairment: lower requirements — titrate carefully | Toujeo 300 units/mL: often needs ~10–18% more units than glargine 100 when switching | Subcutaneous only — never IV; do not mix with other insulins
max: No fixed maximum — titrate to glucose (beware "over-basalisation" >0.5 units/kg/day)
tox: Overdose → severe, prolonged and recurrent hypoglycaemia (may last >24 h with glargine) and hypokalaemia; intentional overdose needs prolonged monitoring.
anti: Glucose. Conscious: 15–20 g fast-acting oral carbohydrate. Unconscious: IV dextrose (25 g = 50 mL of 50% or 250 mL of 10%), or glucagon 1 mg IM/SC if no IV access. Large overdoses: continuous dextrose infusion with frequent glucose checks; monitor and replace potassium.
ade: Hypoglycaemia; Weight gain; Injection-site reactions; Lipohypertrophy
sade: Severe hypoglycaemia; Hypokalaemia; Allergic reactions (rare); Fluid retention when combined with pioglitazone
ci: Hypoglycaemia; Hypersensitivity to insulin glargine; IV administration; Treatment of DKA (use IV regular insulin)
prec: High-alert medication — double-check dose and units, never share pens; Rotate injection sites (lipohypertrophy causes erratic absorption); Renal/hepatic impairment; Changes in meals, exercise or illness; Ramadan — reduce basal dose (commonly 15–30%)
preg: Can be used in pregnancy (detemir/NPH have the most data; glargine is widely used). Compatible with breastfeeding.
mon: Fasting self-monitored glucose, HbA1c, hypoglycaemic episodes; K⁺ in hospital
ix: Sulfonylureas, other insulins, alcohol, ACE inhibitors, fluoroquinolones → hypoglycaemia; β-blockers mask hypoglycaemia symptoms; Corticosteroids, thiazides, atypical antipsychotics, sympathomimetics → hyperglycaemia; Pioglitazone → oedema/heart failure

@gliclazide
frm: Tablets 80 mg (immediate release); MR tablets 30 mg, 60 mg
moa: Second-generation sulfonylurea: binds SUR1 on pancreatic β-cell K-ATP channels → channel closure → depolarisation → Ca²⁺ influx → insulin secretion (requires functioning β-cells).
ind: Type 2 diabetes — alone or with metformin and other agents
dose: MR: start 30 mg once daily with breakfast; increase every 4 weeks (2 weeks if needed) up to 120 mg once daily | IR 80 mg: 40–80 mg daily, up to 320 mg/day (doses >160 mg divided) | Renal: caution with monitoring in mild–moderate impairment; avoid in severe impairment | Elderly: start low (hypoglycaemia risk) | Severe hepatic impairment: contraindicated
max: MR 120 mg/day; IR 320 mg/day
tox: Overdose → prolonged and recurrent hypoglycaemia (even one tablet can cause hypoglycaemia in a child). Admit and observe for at least 24 h (longer for MR tablets).
anti: IV dextrose for hypoglycaemia; octreotide 50–100 mcg SC/IV every 6–12 h (adult) to suppress insulin release and prevent recurrence; frequent glucose monitoring. Avoid relying on glucagon (it can stimulate insulin release).
ade: Hypoglycaemia; Weight gain; GI upset
sade: Severe prolonged hypoglycaemia (elderly, renal impairment, missed meals); Haemolytic anaemia in G6PD deficiency; Hepatitis / cholestatic jaundice (rare); Skin reactions incl. SJS (rare)
ci: Type 1 diabetes; DKA or diabetic pre-coma; Severe renal or hepatic impairment; Pregnancy and breastfeeding (use insulin); Concomitant miconazole (systemic or oral gel); Sulfonylurea/sulfonamide hypersensitivity
prec: Elderly, irregular meals, alcohol; Adrenal or pituitary insufficiency; G6PD deficiency; Ramadan fasting — move the main dose to iftar and reduce dose
preg: Not recommended — switch to insulin. Avoid in breastfeeding.
mon: Blood glucose, HbA1c, hypoglycaemic episodes, renal and hepatic function
ix: Miconazole (including oral gel) → severe hypoglycaemia — contraindicated; Fluconazole, clarithromycin, co-trimoxazole, ACE inhibitors, alcohol → ↑ hypoglycaemia; β-blockers mask hypoglycaemia; Corticosteroids, thiazides ↓ effect

@levothyroxine
frm: Tablets 25, 50, 75, 100, 125, 150 mcg (and others)
moa: Synthetic T4, converted peripherally to active T3. Binds nuclear thyroid hormone receptors → regulates gene transcription; ↑ basal metabolic rate, protein synthesis and sensitivity to catecholamines.
ind: Primary and secondary hypothyroidism; TSH suppression in differentiated thyroid cancer; Selected goitre; Myxoedema coma (IV formulation)
dose: Full replacement (young, healthy): 1.6 mcg/kg/day once daily | Elderly or cardiac disease: start 12.5–25 mcg/day; increase by 12.5–25 mcg every 4–6 weeks | Subclinical hypothyroidism: 25–75 mcg/day | Pregnancy: increase dose by ~25–30% as soon as pregnancy is confirmed | Administration: empty stomach, 30–60 min before breakfast (or at bedtime ≥3 h after food) | Paediatric: weight- and age-based (neonates 10–15 mcg/kg/day)
max: Individualised by TSH (needs >200–300 mcg/day suggest non-adherence, malabsorption or interactions)
tox: Acute overdose is usually well tolerated, especially in children; adults with cardiac disease are at greater risk. Thyrotoxic features (tachycardia, arrhythmia, agitation, hyperthermia, seizures) may be delayed for several days.
anti: No specific antidote. Activated charcoal early; propranolol for adrenergic symptoms; supportive care; cholestyramine may enhance elimination after large ingestions.
ade: (with over-replacement) Palpitations; Tremor; Insomnia; Heat intolerance; Weight loss; Diarrhoea
sade: Atrial fibrillation and angina (elderly / coronary disease); Osteoporosis with chronic over-treatment; Adrenal crisis if started before correcting adrenal insufficiency
ci: Untreated adrenal insufficiency; Untreated thyrotoxicosis; Acute myocardial infarction (relative); Use for weight loss
prec: Cardiovascular disease and elderly (start low, go slow); Diabetes (requirements may change); Brand switching — narrow therapeutic index, recheck TSH
preg: Essential to continue (increase dose). Compatible with breastfeeding.
mon: TSH 6–8 weeks after starting or changing the dose, then every 6–12 months once stable; FT4 in central hypothyroidism
ix: Calcium carbonate, iron salts, antacids, PPIs, sucralfate, cholestyramine, orlistat ↓ absorption — separate by ≥4 h; Enzyme inducers (rifampicin, carbamazepine, phenytoin) ↑ requirements; Warfarin effect ↑ as euthyroidism is restored; Amiodarone alters thyroid function; Oestrogens ↑ requirements

@omeprazole
frm: Capsules 10, 20, 40 mg; IV injection/infusion 40 mg vial
moa: Proton pump inhibitor: a prodrug activated in the acidic parietal cell canaliculus that irreversibly binds H⁺/K⁺-ATPase → >90% reduction of basal and stimulated acid secretion. Acid secretion recovers as new pumps are synthesised.
ind: GERD and erosive oesophagitis; Gastric and duodenal ulcer; H. pylori eradication (with antibiotics); Prevention/treatment of NSAID-associated ulcers; Zollinger–Ellison syndrome; Stress ulcer prophylaxis (selected ICU patients); Upper GI bleeding after endoscopy (IV)
dose: GERD/ulcer: 20–40 mg once daily, 30–60 min before breakfast, for 4–8 weeks | Maintenance: 10–20 mg once daily | H. pylori: 20 mg twice daily with two antibiotics for 14 days | NSAID prophylaxis: 20 mg once daily | Bleeding ulcer IV: 80 mg bolus then 8 mg/h for 72 h (or 40 mg IV twice daily) | Zollinger–Ellison: 60 mg/day, up to 120 mg three times daily | Severe hepatic impairment: max 20 mg/day | Paediatric: 10 mg (10–<20 kg) or 20 mg (≥20 kg) once daily
max: Usually 40 mg/day (Zollinger–Ellison up to 360 mg/day)
tox: Low acute toxicity; very large overdoses have caused only mild symptoms (nausea, drowsiness, tachycardia).
anti: No specific antidote; supportive. Not dialysable.
ade: Headache; Abdominal pain; Diarrhoea; Nausea; Flatulence
sade: C. difficile infection; Hypomagnesaemia (long-term) → arrhythmias; Vitamin B12 deficiency; Fractures (long-term, high dose); Acute interstitial nephritis; Subacute cutaneous lupus; Fundic gland polyps
ci: Hypersensitivity to PPIs; Co-administration with rilpivirine or nelfinavir
prec: Review need for long-term use (deprescribe); Alarm symptoms → endoscopy first (may mask gastric cancer); Osteoporosis; Hypomagnesaemia with diuretics/digoxin
preg: Generally considered safe in pregnancy (most data among PPIs). Compatible with breastfeeding.
mon: Mg²⁺ with long-term use (especially with digoxin or diuretics); vitamin B12; periodic review of the indication
ix: Clopidogrel — ↓ activation (CYP2C19) — avoid, use pantoprazole; High-dose methotrexate ↑ levels; Drugs needing acid for absorption (itraconazole, ketoconazole, iron salts, mycophenolate mofetil) ↓; Citalopram, diazepam, phenytoin ↑ (CYP2C19); Voriconazole ↑ omeprazole — halve omeprazole doses ≥40 mg; Tacrolimus levels may rise

@metoclopramide
frm: Tablets 10 mg; Injection 5 mg/mL (10 mg/2 mL)
moa: Dopamine D2 antagonist (chemoreceptor trigger zone and GI tract) with 5-HT4 agonist and weak 5-HT3 antagonist activity → antiemetic; ↑ lower oesophageal sphincter tone and accelerates gastric emptying (prokinetic).
ind: Nausea and vomiting (post-operative, drug-induced, migraine-associated); Diabetic gastroparesis; Delayed chemotherapy-induced nausea (adjunct); Facilitating small-bowel intubation or radiological exams
dose: Adult: 10 mg up to three times daily PO/IV/IM | IV: give slowly over ≥3 min | Duration: max 5 days for nausea/vomiting (EMA); up to 12 weeks for gastroparesis (US) | Renal: CrCl 15–60 — reduce dose by 50%; CrCl <15 — reduce by 75% | Severe hepatic impairment: reduce by 50% | Paediatric (1–18 y): 0.1–0.15 mg/kg up to three times daily (max 0.5 mg/kg/day); contraindicated under 1 year
max: 30 mg/day (0.5 mg/kg/day); maximum 5 days for nausea/vomiting
tox: Overdose → extrapyramidal reactions (acute dystonia, oculogyric crisis), drowsiness, confusion, hallucinations; rarely cardiorespiratory arrest. Methaemoglobinaemia in neonates.
anti: No specific antidote. Acute dystonia: anticholinergic (biperiden or benztropine) or diphenhydramine IV/IM; benzodiazepines. Methylene blue for methaemoglobinaemia (not in G6PD deficiency).
ade: Drowsiness; Fatigue; Restlessness (akathisia); Diarrhoea; Low mood
sade: Acute dystonic reactions (young adults, children); Tardive dyskinesia (risk ↑ with use >12 weeks and in the elderly, may be irreversible); Neuroleptic malignant syndrome; QT prolongation; Hyperprolactinaemia; Depression; Arrhythmia/hypotension with rapid IV injection
ci: GI haemorrhage, obstruction or perforation; Phaeochromocytoma; Epilepsy; Parkinson's disease; Concomitant levodopa or dopamine agonists; History of tardive dyskinesia; Children <1 year; History of methaemoglobinaemia
prec: Elderly; Renal impairment; QT risk factors; Depression; Use the shortest possible duration
preg: Can be used (large data without increased malformations, e.g., for hyperemesis); avoid near delivery (neonatal EPS). Short-term use is acceptable in breastfeeding.
mon: Extrapyramidal symptoms, mental status, duration of therapy
ix: Levodopa and dopamine agonists — mutual antagonism (contraindicated); Antipsychotics (haloperidol) ↑ EPS/NMS; Serotonergic drugs → serotonin syndrome (rare); CNS depressants → additive sedation; ↓ digoxin absorption, ↑ paracetamol and ciclosporin absorption

@lactulose
frm: Oral solution/syrup 3.3 g/5 mL (≈667 mg/mL)
moa: Non-absorbable synthetic disaccharide. Colonic bacteria ferment it to lactic and acetic acid → osmotic laxative effect and ↓ colonic pH, which converts NH₃ into non-absorbable NH₄⁺ (ion trapping) and alters the flora to reduce ammonia production — the basis of its use in hepatic encephalopathy.
ind: Chronic constipation; Hepatic encephalopathy — treatment and prevention of recurrence
dose: Constipation: 15–30 mL once–twice daily; effect in 24–48 h | Hepatic encephalopathy (acute): 25–45 mL every 1–2 h until a bowel movement, then titrate to 2–3 soft stools/day (usually 30–45 mL two to four times daily) | Retention enema: 300 mL in 700 mL water/saline, retained 30–60 min | Paediatric constipation: 1 month–1 y 2.5 mL twice daily; 1–5 y 2.5–10 mL twice daily; 5–18 y 5–20 mL twice daily
max: Titrated to response (HE target: 2–3 soft stools daily; avoid profuse diarrhoea)
tox: Low systemic toxicity. Overdose → diarrhoea, abdominal cramps, dehydration, hypernatraemia and hypokalaemia.
anti: No antidote; stop the drug and correct fluids and electrolytes.
ade: Flatulence; Bloating; Abdominal cramps; Diarrhoea (dose-related); Nausea; Very sweet taste
sade: Dehydration and electrolyte imbalance (hypernatraemia, hypokalaemia) with excessive dosing — can worsen encephalopathy
ci: Galactosaemia; GI obstruction or perforation
prec: Lactose intolerance (contains lactose/galactose); Diabetes at high (HE) doses; Elderly; Monitor electrolytes with prolonged high doses
preg: Safe in pregnancy and breastfeeding (not absorbed).
mon: Stool frequency (HE target 2–3/day), mental status, Na⁺ and K⁺ with high doses
ix: Other laxatives confound titration in hepatic encephalopathy; Diuretics and corticosteroids ↑ hypokalaemia risk with diarrhoea
pearl: In hepatic encephalopathy, lactulose is often combined with rifaximin; L-ornithine L-aspartate (Hepa-Merz) is another ammonia-lowering option on the Al-Bashir list.

@ceftriaxone
frm: Powder for injection 250 mg, 500 mg, 1 g, 2 g (IV or IM)
moa: Third-generation cephalosporin: binds penicillin-binding proteins → blocks peptidoglycan cross-linking → bactericidal. Long half-life (~8 h) allows once-daily dosing; dual biliary and renal excretion. Good CSF penetration with inflamed meninges.
ind: Community-acquired pneumonia; Bacterial meningitis; Pyelonephritis / complicated UTI; Intra-abdominal infection (with metronidazole); Spontaneous bacterial peritonitis; Gonorrhoea; Skin, bone and joint infections; Typhoid fever; Lyme disease (neurological/cardiac)
dose: Usual adult: 1–2 g IV/IM once daily | Meningitis/CNS: 2 g IV every 12 h | Gonorrhoea: 500 mg IM single dose (1 g if ≥150 kg) | SBP: 2 g IV once daily | Renal: no routine adjustment (max 2 g/day if severe renal AND hepatic impairment) | Paediatric: 50–75 mg/kg/day (meningitis 100 mg/kg/day), max 4 g/day | Administration: IV infusion over 30 min (or slow IV injection over 5 min per local protocol)
max: 4 g/day
tox: Low acute toxicity. Very high doses → encephalopathy/seizures (especially with renal impairment), biliary sludge, immune haemolytic anaemia.
anti: No antidote; supportive care. Not significantly removed by dialysis.
ade: Diarrhoea; Rash; Injection-site pain / phlebitis; Eosinophilia; Raised LFTs
sade: Anaphylaxis; C. difficile colitis; Biliary pseudolithiasis / sludge; Immune haemolytic anaemia; Nephrolithiasis; Encephalopathy (high dose / renal failure); SJS/TEN (rare); Kernicterus in neonates
ci: Severe (anaphylactic) hypersensitivity to cephalosporins or other β-lactams; Hyperbilirubinaemic or premature neonates; Neonates (≤28 days) needing IV calcium-containing solutions
prec: Penicillin allergy (cross-reactivity ~1–2%, avoid after penicillin anaphylaxis unless specialist advice); History of colitis; Prolonged courses → vitamin K deficiency / coagulopathy
preg: Considered safe in pregnancy. Compatible with breastfeeding.
mon: Clinical response and cultures; CBC and LFTs with prolonged therapy; diarrhoea (C. difficile)
ix: Calcium-containing IV solutions (calcium gluconate, Ringer's lactate) → ceftriaxone–calcium precipitate: never in the same line/syringe, contraindicated in neonates, and in adults flush lines between; Warfarin — INR may rise; Aminoglycosides — physically incompatible in the same infusion

@vancomycin
frm: Powder for injection 500 mg, 1 g (IV); oral capsules/solution for C. difficile
moa: Glycopeptide: binds the D-Ala-D-Ala terminus of cell-wall precursors → blocks transglycosylation and peptidoglycan polymerisation → slowly bactericidal against Gram-positive organisms, including MRSA. Oral vancomycin is not absorbed (acts in the gut).
ind: MRSA infections (bacteraemia, endocarditis, pneumonia, skin/soft tissue, bone); Serious Gram-positive infections in β-lactam allergy; Empirical therapy in sepsis/febrile neutropenia (risk-based); Bacterial meningitis (with ceftriaxone); Oral: C. difficile infection
dose: IV loading (serious infection): 20–35 mg/kg actual body weight (max 3 g) | Maintenance: 15–20 mg/kg every 8–12 h (normal renal function), adjusted by levels | Target: AUC/MIC 400–600 (preferred) or trough 10–20 mg/L | Renal: extend interval by CrCl and levels; haemodialysis — load, then dose by levels | Infusion rate: ≤10 mg/min (1 g over ≥60 min) | Oral (C. difficile): 125 mg four times daily for 10 days (500 mg four times daily if fulminant) | Paediatric: 15 mg/kg every 6 h
max: Guided by therapeutic drug monitoring (loading dose max 3 g)
tox: Nephrotoxicity risk ↑ with trough >15–20 mg/L or AUC >600; ototoxicity is rare. Acute overdose: supportive care.
anti: No antidote; supportive. High-flux haemodialysis enhances clearance.
ade: Vancomycin infusion reaction ("red man syndrome" — flushing, pruritus, hypotension, rate-related); Phlebitis; Nausea
sade: Nephrotoxicity (↑ with piperacillin-tazobactam, aminoglycosides, loop diuretics); Ototoxicity; Neutropenia (prolonged therapy); Thrombocytopenia; DRESS; Linear IgA bullous dermatosis; SJS/TEN
ci: Hypersensitivity to vancomycin
prec: Renal impairment; Elderly; Concomitant nephrotoxins; Pre-existing hearing loss; Obesity (dose on actual weight, monitor levels)
preg: Use if needed with level monitoring. Compatible with breastfeeding (poor oral absorption in the infant).
mon: Levels (trough before the 4th dose, or AUC from two levels); creatinine 2–3 times weekly; CBC weekly in prolonged courses; hearing with prolonged/high exposure
ix: Aminoglycosides, piperacillin-tazobactam, amphotericin B, colistin, NSAIDs, loop diuretics, ciclosporin/tacrolimus → ↑ nephrotoxicity (and ototoxicity with aminoglycosides/loop diuretics); Neuromuscular blockers — enhanced effect; Anaesthetic agents ↑ infusion reactions

@meropenem
frm: Powder for injection 500 mg, 1 g
moa: Carbapenem β-lactam: binds PBPs (especially PBP2/3) → inhibits cell-wall synthesis → bactericidal. Stable to most β-lactamases including ESBL and AmpC, but not carbapenemases (KPC, NDM, OXA-48). Broad spectrum including Pseudomonas and anaerobes.
ind: Hospital-acquired / ventilator-associated pneumonia; Complicated intra-abdominal infections; Complicated UTI / pyelonephritis; Bacterial meningitis; Febrile neutropenia; Sepsis with ESBL or MDR Gram-negative risk; Complicated skin and soft tissue infections
dose: Usual: 1 g IV every 8 h | Meningitis, severe or Pseudomonas infection: 2 g IV every 8 h | Extended (3-h) infusion improves target attainment for resistant organisms | Renal: CrCl 26–50 — usual dose every 12 h; 10–25 — half dose every 12 h; <10 — half dose every 24 h; give after haemodialysis | Paediatric (≥3 months): 10–20 mg/kg every 8 h (meningitis 40 mg/kg every 8 h), max 2 g/dose
max: 6 g/day
tox: Generally low toxicity with normal renal function; seizures possible at high levels (lower risk than imipenem), especially with renal impairment or CNS disease.
anti: No antidote; supportive. Haemodialysis removes meropenem; benzodiazepines for seizures.
ade: Diarrhoea; Nausea/vomiting; Headache; Rash; Injection-site inflammation; Raised LFTs
sade: Seizures (CNS disease, renal failure); C. difficile colitis; Anaphylaxis; Thrombocytopenia / neutropenia; DRESS; SJS/TEN; Superinfection (fungi, Stenotrophomonas)
ci: Hypersensitivity to carbapenems; Anaphylaxis to any β-lactam
prec: Seizure disorders / CNS lesions; Renal impairment (adjust dose); Penicillin allergy (cross-reactivity <1%); Antimicrobial stewardship — de-escalate on culture results
preg: Use if clearly needed (no evidence of harm). Small amounts in milk — acceptable.
mon: Renal function; CBC; LFTs; seizures; cultures for de-escalation
ix: Sodium valproate — carbapenems lower valproate levels by 60–100% within 24 h → seizures, avoid the combination (use another antibiotic or antiepileptic); Probenecid ↑ meropenem levels

@piperacillin-tazobactam
frm: Powder for injection 4.5 g (piperacillin 4 g + tazobactam 0.5 g); 2.25 g
moa: Piperacillin (ureido/antipseudomonal penicillin) inhibits PBPs → bactericidal. Tazobactam irreversibly inhibits many β-lactamases (class A, including many — not all — ESBLs), protecting piperacillin. Active against Pseudomonas, Enterobacterales, anaerobes and Enterococcus faecalis.
ind: Hospital-acquired / ventilator-associated pneumonia; Complicated intra-abdominal infection; Complicated UTI / pyelonephritis; Febrile neutropenia; Complicated skin/soft tissue infection (e.g., diabetic foot); Sepsis of unknown source
dose: Usual: 4.5 g IV every 6–8 h | Nosocomial pneumonia / Pseudomonas: 4.5 g every 6 h | Extended infusion: 4.5 g over 4 h every 8 h (after a 30-min loading dose) | Renal (UK SmPC): CrCl 20–40 — max 4.5 g every 8 h; CrCl <20 — max 4.5 g every 12 h | Haemodialysis: max 4.5 g every 12 h + 2.25 g after each session | Paediatric (2–12 y): piperacillin 100 mg/kg (+ tazobactam 12.5 mg/kg) every 8 h, max 4 g/0.5 g per dose
max: 18 g/day (16 g piperacillin + 2 g tazobactam)
tox: Overdose → neuromuscular excitability and seizures (especially renal impairment), electrolyte disturbance (high sodium load), bleeding from platelet dysfunction.
anti: No antidote; supportive. Haemodialysis removes both components; benzodiazepines for seizures.
ade: Diarrhoea; Nausea; Rash; Headache; Insomnia; Phlebitis
sade: Anaphylaxis; C. difficile colitis; AKI (↑ when combined with vancomycin); Hypokalaemia; Thrombocytopenia / neutropenia (prolonged courses); Bleeding (platelet dysfunction); DRESS; SJS/TEN
ci: Hypersensitivity to penicillins or anaphylaxis to any β-lactam; Hypersensitivity to β-lactamase inhibitors
prec: Sodium content (heart failure, hypernatraemia); Hypokalaemia; Renal impairment; Cystic fibrosis (↑ fever/rash); CBC for courses >10–14 days
preg: Considered acceptable when indicated. Low milk levels — acceptable.
mon: Renal function, K⁺ and Na⁺, CBC (long courses), LFTs, bleeding signs
ix: Vancomycin → ↑ AKI risk (monitor creatinine); Methotrexate — ↓ clearance → toxicity; Aminoglycosides — inactivation if mixed in the same bag (give separately); Anticoagulants ↑ bleeding risk; Vecuronium — prolonged block

@ciprofloxacin
frm: Tablets 250, 500, 750 mg; IV infusion 2 mg/mL (200 mg/100 mL, 400 mg/200 mL)
moa: Fluoroquinolone: inhibits bacterial DNA gyrase (topoisomerase II — main target in Gram-negatives) and topoisomerase IV → DNA strand breaks → concentration-dependent bactericidal action.
ind: Complicated UTI / pyelonephritis (where local resistance allows); Prostatitis; Gram-negative infections including Pseudomonas (oral option); Infectious diarrhoea / typhoid; Gram-negative bone and joint infection; Intra-abdominal infection (with metronidazole); Anthrax / plague
dose: Uncomplicated cystitis: 250 mg twice daily for 3 days (only if no alternative) | Complicated UTI / pyelonephritis: 500 mg twice daily for 7 days | Severe / Pseudomonas: 750 mg PO twice daily or 400 mg IV every 8–12 h | Renal: CrCl 30–50 — 250–500 mg every 12 h; CrCl <30 — 250–500 mg every 18–24 h | Paediatric: generally avoided; for selected indications 10–20 mg/kg every 12 h
max: 1.5 g/day orally; 1.2 g/day IV
tox: Overdose → nausea, vomiting, CNS effects (dizziness, confusion, seizures), crystalluria, renal failure, QT prolongation.
anti: No antidote; supportive. Maintain hydration (crystalluria); Mg/Ca antacids early reduce absorption. Only ~10% removed by dialysis.
ade: Nausea; Diarrhoea; Dizziness; Headache; Rash; Photosensitivity
sade: Tendinitis and tendon rupture (age >60, corticosteroids, transplant); Peripheral neuropathy (may be permanent); CNS effects incl. seizures and psychiatric reactions; QT prolongation / torsades; Aortic aneurysm / dissection; Dysglycaemia; Myasthenia gravis exacerbation; C. difficile colitis; Hepatotoxicity
ci: Hypersensitivity to quinolones; Concomitant tizanidine; Previous tendon disorder with a fluoroquinolone
prec: Avoid for mild infections when alternatives exist (EMA/FDA restrictions); Epilepsy; Myasthenia gravis (avoid); QT risk factors; Aneurysm risk; Elderly; Diabetes; Avoid strong sunlight
preg: Generally avoided unless no alternative. Avoid in breastfeeding where possible.
mon: Renal function; glucose in diabetics; ECG if QT risk; tendon pain
ix: Calcium, iron, zinc, Mg/Al antacids, sucralfate → ↓ absorption: give ciprofloxacin 2 h before or 6 h after; Theophylline/aminophylline ↑ levels (CYP1A2) → seizures; Tizanidine — contraindicated; Warfarin ↑ INR; Sulfonylureas/insulin → dysglycaemia; QT-prolonging drugs → torsades; Corticosteroids → tendon rupture; NSAIDs ↑ seizure risk

@enoxaparin
frm: Prefilled syringes 2000, 4000, 6000, 8000, 10000 IU (20–100 mg); 100 mg = 10,000 IU anti-Xa
moa: Low-molecular-weight heparin: binds antithrombin and mainly accelerates inhibition of factor Xa (anti-Xa : anti-IIa ≈ 3.8 : 1) → ↓ thrombin generation. Predictable dose response; renally cleared.
ind: VTE prophylaxis (medical and surgical patients); Treatment of DVT/PE; Unstable angina / NSTEMI; STEMI; VTE in pregnancy and cancer; Bridging anticoagulation
dose: Prophylaxis: 40 mg (4000 IU) SC once daily | DVT/PE treatment: 1 mg/kg SC every 12 h or 1.5 mg/kg once daily | UA/NSTEMI: 1 mg/kg SC every 12 h | STEMI (<75 y): 30 mg IV bolus + 1 mg/kg SC, then every 12 h (max 100 mg for the first two doses) | STEMI (≥75 y): no bolus; 0.75 mg/kg every 12 h (max 75 mg first two doses) | Renal (CrCl <30): prophylaxis 20 mg once daily; treatment 1 mg/kg once daily | Obesity, pregnancy: consider anti-Xa monitoring
max: Weight-based treatment dosing (1 mg/kg every 12 h); capped first doses in STEMI as above
tox: Overdose → haemorrhage; risk is higher with renal impairment, older age and low body weight.
anti: Protamine sulfate (partial reversal, ~60% of anti-Xa): 1 mg protamine per 1 mg enoxaparin if given within 8 h (max 50 mg); 0.5 mg per 1 mg if 8–12 h ago; may not be needed after 12 h. A second dose of 0.5 mg per 1 mg if bleeding continues.
ade: Injection-site bruising/haematoma; Bleeding; Anaemia; Raised transaminases
sade: Major bleeding; Spinal/epidural haematoma with neuraxial anaesthesia; Heparin-induced thrombocytopenia (lower risk than UFH); Hyperkalaemia (aldosterone suppression); Osteoporosis with long-term use
ci: Active major bleeding; HIT within the past 100 days or circulating HIT antibodies; Hypersensitivity to heparin, LMWH or pork products
prec: Renal impairment (accumulation); Low body weight; Elderly; Neuraxial anaesthesia — ≥12 h after prophylactic and ≥24 h after treatment doses; Not interchangeable unit-for-unit with other LMWHs
preg: Anticoagulant of choice in pregnancy (does not cross the placenta). Compatible with breastfeeding.
mon: Platelets at baseline and periodically (days 4–14 if HIT risk); Hb; creatinine; anti-Xa (peak 4 h post-dose; 0.5–1.0 IU/mL for twice-daily treatment) in renal impairment, obesity, pregnancy and children; K⁺ in at-risk patients
ix: Antiplatelets (aspirin, clopidogrel, ticagrelor), NSAIDs, other anticoagulants, SSRIs → bleeding; ACEi/ARB/spironolactone → hyperkalaemia

@heparin
frm: Injection 5,000 IU/mL (25,000 IU/5 mL vial); other concentrations exist — check carefully
moa: Unfractionated heparin binds antithrombin III and greatly accelerates inactivation of thrombin (IIa) and factor Xa (also IXa, XIa, XIIa) → prevents clot propagation. No thrombolytic activity. Short half-life (~1–1.5 h IV) and fully reversible with protamine.
ind: VTE treatment where rapid reversal may be needed (severe renal impairment, high bleeding risk, before procedures/thrombolysis); VTE prophylaxis (SC); ACS and PCI; Cardiopulmonary bypass, dialysis, ECMO; Bridging in AF / cardioversion
dose: VTE treatment IV: 80 units/kg bolus (or 5,000 units), then 18 units/kg/h; adjust to aPTT 1.5–2.5 × control or anti-Xa 0.3–0.7 IU/mL | Prophylaxis SC: 5,000 units every 8–12 h | ACS: 60 units/kg bolus (max 4,000) then 12 units/kg/h (max 1,000 units/h) | SC treatment: 333 units/kg, then 250 units/kg every 12 h | Renal: no adjustment (preferred in severe renal impairment)
max: Titrated to aPTT / anti-Xa
tox: Overdose → bleeding. HIT is immune-mediated, not dose-related.
anti: Protamine sulfate: 1 mg neutralises ~100 units of heparin; base the dose on heparin given in the last ~2–3 h; max 50 mg per dose; give slowly IV (≤5 mg/min) — risk of hypotension and anaphylaxis.
ade: Bleeding; Bruising; Injection-site reactions; Raised transaminases
sade: Major bleeding; Heparin-induced thrombocytopenia (type II: days 5–14, paradoxical thrombosis); Hyperkalaemia (hypoaldosteronism); Osteoporosis with long-term use; Hypersensitivity
ci: Active uncontrolled bleeding; Severe thrombocytopenia; History of HIT with circulating antibodies; Full-dose IV therapy when aPTT monitoring is impossible
prec: High-alert medication — several concentrations exist (e.g., 5,000 vs 25,000 IU/5 mL) → independent double-check; Elderly; Hepatic disease; Neuraxial anaesthesia; Porcine origin
preg: Does not cross the placenta — acceptable in pregnancy (preservative-free preferred). Compatible with breastfeeding.
mon: aPTT or anti-Xa 6 h after starting and after each change, then daily; platelets at baseline and every 2–3 days (days 4–14); Hb; K⁺
ix: Antiplatelets, NSAIDs, warfarin, DOACs, thrombolytics → bleeding; IV nitroglycerin may reduce heparin effect; ACEi/ARB/K⁺-sparing diuretics → hyperkalaemia

@salbutamol
frm: Pressurised inhaler 100 mcg/dose; Nebuliser solution 5 mg/mL and nebules 2.5 mg/2.5 mL, 5 mg/2.5 mL; Tablets/syrup; Injection
moa: Short-acting selective β2-adrenoceptor agonist → ↑ cAMP in airway smooth muscle → bronchodilation within 5 min lasting 4–6 h. Also drives K⁺ into cells (used in hyperkalaemia).
ind: Relief of acute bronchospasm in asthma and COPD; Prevention of exercise-induced bronchospasm; Acute severe asthma / COPD exacerbation (nebulised); Hyperkalaemia (adjunct, nebulised)
dose: Inhaler: 1–2 puffs as needed; regular need >2 times/week means poor control | Acute asthma: 4–10 puffs via spacer every 20 min for 1 h | Nebuliser: 2.5–5 mg every 20 min ×3, then every 1–4 h as needed (continuous 10–15 mg/h in severe cases) | Hyperkalaemia: 10–20 mg nebulised over 10–15 min | Paediatric: 2–10 puffs via spacer; nebuliser 2.5 mg (<5 y) to 5 mg
max: Routine use up to 800 mcg/day (8 puffs); higher doses only in supervised acute care
tox: Overdose → tachycardia, tremor, hypokalaemia, hyperglycaemia, lactic acidosis, agitation, arrhythmias, myocardial ischaemia (elderly).
anti: No specific antidote; supportive. A cardioselective β-blocker may be used cautiously for severe tachyarrhythmia in non-asthmatics. Hypokalaemia is redistributive — avoid over-correction.
ade: Tremor; Tachycardia / palpitations; Headache; Nervousness; Muscle cramps
sade: Hypokalaemia; Arrhythmias; Paradoxical bronchospasm; Lactic acidosis (high-dose nebulised or IV); Myocardial ischaemia
ci: Hypersensitivity; IV/oral use to prevent or delay preterm labour
prec: Cardiovascular disease, arrhythmias; Hyperthyroidism; Diabetes; Hypokalaemia risk (diuretics, steroids, theophylline); Frequent use = poorly controlled asthma (step up inhaled steroid)
preg: Safe to use in pregnancy (asthma control is the priority). Compatible with breastfeeding.
mon: Symptoms / peak flow, heart rate, K⁺ (high doses), glucose
ix: Non-selective β-blockers (propranolol) block the effect and may cause bronchospasm; Loop/thiazide diuretics, corticosteroids, theophylline → hypokalaemia; Digoxin — hypokalaemia ↑ toxicity

@budesonide-formoterol
frm: Turbuhaler 160/4.5 mcg and 80/4.5 mcg per inhalation (Symbicort); inhaler 200/6; inhalation capsules (Foracort Rotacaps) 100/6, 200/6, 400/6 mcg
moa: Budesonide — inhaled glucocorticoid: ↓ airway inflammation (cytokines, eosinophils, mucosal oedema, hyper-responsiveness). Formoterol — long-acting β2-agonist with rapid onset (1–3 min) and 12-h bronchodilation. The fast onset allows use as both maintenance and reliever.
ind: Asthma — maintenance; Asthma — maintenance and reliever therapy (MART); Asthma — as-needed anti-inflammatory reliever in mild asthma; COPD with exacerbation history
dose: Symbicort 160/4.5 asthma maintenance: 1–2 inhalations twice daily | MART: 1 inhalation twice daily (or 2 once daily) + 1 inhalation as needed; max 6 at any one time; total usually ≤8/day (up to 12 temporarily) | As-needed reliever in mild asthma: 1 inhalation as needed | COPD: 2 inhalations twice daily | Rinse mouth after each use | Paediatric (6–11 y): use the 80/4.5 strength
max: 12 inhalations/day (160/4.5), temporarily; regular use ≤8/day
tox: Formoterol overdose → tremor, tachycardia, hypokalaemia, hyperglycaemia, QT prolongation, arrhythmias. Chronic excess budesonide → adrenal suppression.
anti: No antidote; supportive. Cardioselective β-blocker only with extreme caution (bronchospasm); correct K⁺.
ade: Oral candidiasis (thrush); Hoarseness / dysphonia; Throat irritation; Headache; Tremor; Palpitations
sade: Paradoxical bronchospasm; Pneumonia (COPD patients); Adrenal suppression (high doses); Hypokalaemia; Cataract / glaucoma (long-term); Arrhythmias
ci: Hypersensitivity to budesonide, formoterol or lactose (Turbuhaler contains lactose)
prec: Never use a LABA without an inhaled steroid in asthma; Pulmonary TB, fungal infections; Cardiovascular disease; Hyperthyroidism; Diabetes; Hypokalaemia; Check inhaler technique at every visit
preg: Budesonide has the most safety data of inhaled steroids in pregnancy; continuing effective therapy is recommended. Compatible with breastfeeding.
mon: Symptom control, exacerbations, inhaler technique, oral thrush; growth in children
ix: Strong CYP3A4 inhibitors (ritonavir, itraconazole, clarithromycin) ↑ systemic budesonide → Cushing's / adrenal suppression; Non-selective β-blockers antagonise formoterol; QT-prolonging drugs; Diuretics, steroids, theophylline → hypokalaemia

@levetiracetam
frm: Tablets 250, 500, 750, 1000 mg; Oral solution 100 mg/mL; IV concentrate 100 mg/mL (500 mg/5 mL)
moa: Binds synaptic vesicle protein SV2A → modulates neurotransmitter release; also inhibits N-type Ca²⁺ channels and intracellular Ca²⁺ release. Broad-spectrum antiepileptic with minimal drug interactions.
ind: Focal seizures ± secondary generalisation (mono- or adjunctive therapy); Myoclonic seizures (juvenile myoclonic epilepsy); Primary generalised tonic–clonic seizures; Status epilepticus (second-line IV); Seizure prophylaxis after neurosurgery / TBI
dose: Adult: 500 mg twice daily; increase by 500 mg twice daily every 2 weeks; max 1,500 mg twice daily | Status epilepticus: 60 mg/kg IV (max 4,500 mg) over 10–15 min | IV: same dose as oral (1:1), infused over 15 min | Renal: CrCl 50–79 — 500–1,000 mg twice daily; 30–49 — 250–750 mg twice daily; <30 — 250–500 mg twice daily | ESRD on HD: 500–1,000 mg once daily + 250–500 mg after dialysis | Paediatric: 10 mg/kg twice daily, up to 30 mg/kg twice daily
max: 3,000 mg/day (single 4,500 mg loading dose in status epilepticus)
tox: Overdose → somnolence, agitation, aggression, respiratory depression, coma; generally low lethality.
anti: No antidote; supportive. Haemodialysis removes ~50% in 4 h.
ade: Somnolence; Fatigue / asthenia; Dizziness; Headache; Nasopharyngitis; Irritability
sade: Behavioural and psychiatric effects (aggression, depression, psychosis, suicidal ideation); SJS/TEN; DRESS; Pancytopenia (rare); Angioedema
ci: Hypersensitivity to levetiracetam or other pyrrolidone derivatives
prec: Psychiatric history; Avoid abrupt withdrawal (taper); Renal impairment
preg: One of the preferred antiepileptics in pregnancy (low malformation risk); levels fall during pregnancy — monitor. Compatible with breastfeeding (watch for infant sedation).
mon: Seizure frequency, mood and behaviour, renal function
ix: Very few pharmacokinetic interactions; CNS depressants and alcohol → additive sedation; Methotrexate — reduced clearance reported

@midazolam
frm: Injection 1 mg/mL and 5 mg/mL (e.g., 5 mg/5 mL, 15 mg/3 mL); oromucosal solution (other products)
moa: Short-acting benzodiazepine: positive allosteric modulator of GABA-A receptors (↑ frequency of Cl⁻ channel opening) → sedation, anxiolysis, anterograde amnesia, anticonvulsant and muscle-relaxant effects. Water-soluble in the vial, lipophilic at body pH → rapid onset.
ind: Procedural (conscious) sedation; Premedication before anaesthesia; Induction of anaesthesia (adjunct); ICU sedation (infusion); Status epilepticus (IM / buccal / IV); Palliative sedation and agitation
dose: Conscious sedation (adult <60 y): 2–2.5 mg IV over 2 min, then 1 mg increments (total usually ≤5–7.5 mg) | Elderly / debilitated: 0.5–1 mg initially, total ≤3.5 mg | Status epilepticus: 10 mg IM (≥40 kg; 5 mg if 13–40 kg) or buccal 10 mg; IV 0.1–0.2 mg/kg (max 10 mg) per local protocol | ICU sedation: 0.01–0.05 mg/kg load, then 0.02–0.1 mg/kg/h | Premedication: 0.07–0.1 mg/kg IM | Renal, hepatic, heart failure, elderly: reduce dose (active metabolite accumulates in renal failure)
max: Titrate to effect; conscious sedation total typically ≤7.5 mg (adult) and ≤3.5 mg (elderly)
tox: Overdose → drowsiness, ataxia, respiratory depression (especially IV or with opioids/alcohol), hypotension, coma. Pure oral benzodiazepine overdose is rarely fatal; IV use and combined CNS depressants are dangerous.
anti: Airway and ventilation support first. Flumazenil 0.2 mg IV over 15 s, then 0.2 mg every minute up to 1 mg (max 3 mg/h). Caution: may precipitate seizures in chronic benzodiazepine users or after tricyclic co-ingestion; re-sedation can occur (short half-life) — keep monitoring.
ade: Sedation; Amnesia; Hiccups; Nausea; Paradoxical agitation (children, elderly)
sade: Respiratory depression / apnoea; Hypotension (especially with opioids or hypovolaemia); Airway obstruction; Dependence and withdrawal after prolonged infusion; ICU delirium
ci: Acute narrow-angle glaucoma; Severe respiratory failure or acute respiratory depression without ventilatory support; Untreated sleep apnoea (non-ventilated); Hypersensitivity to benzodiazepines; Myasthenia gravis (relative)
prec: High-alert medication — use only where monitoring, resuscitation equipment and flumazenil are available; Elderly; COPD; Hepatic/renal impairment; Obesity; Concomitant opioids; Controlled drug — record keeping
preg: Avoid, especially late pregnancy (neonatal sedation, floppy infant, withdrawal); single doses acceptable when indicated. Short-term use compatible with breastfeeding.
mon: SpO₂, respiratory rate, BP, heart rate, sedation score (e.g., RASS); capnography for deep sedation
ix: Opioids, propofol, alcohol, other CNS depressants → profound respiratory depression; Strong CYP3A4 inhibitors (clarithromycin, voriconazole, fluconazole, diltiazem, verapamil) ↑ levels → prolonged sedation; CYP3A4 inducers (rifampicin, carbamazepine, phenytoin) ↓ effect

@potassium-chloride
frm: Concentrate for infusion 10% (1 g = 13.4 mmol per 10 mL) and 15% (20 mmol per 10 mL) — must be diluted; premixed bags; modified-release tablets 600 mg (8 mmol)
moa: Replaces potassium, the main intracellular cation, essential for resting membrane potential, nerve conduction, cardiac and skeletal muscle contraction, acid–base balance and renal function. Chloride corrects hypochloraemic metabolic alkalosis.
ind: Treatment of hypokalaemia; Prevention of hypokalaemia (diuretics, digoxin, corticosteroids, DKA/insulin therapy); Hypokalaemia with metabolic alkalosis
dose: IV: ALWAYS DILUTE — never give undiluted or as an IV push | Peripheral line: usually ≤40 mmol/L, rate ≤10 mmol/h | Central line (monitored): up to 20 mmol/h; up to 40 mmol/h only in life-threatening hypokalaemia with continuous ECG | Rough guide: 10 mmol raises serum K⁺ by ~0.1 mmol/L (varies with deficit) | Oral: 20–40 mmol/day for prevention; 40–100 mmol/day in divided doses for treatment | Renal impairment: reduce and monitor closely
max: IV: if K⁺ >2.5 mmol/L — ≤10 mmol/h and ≤200 mmol/24 h; if K⁺ <2.0 mmol/L — up to 40 mmol/h and 400 mmol/24 h with ECG monitoring (US labelling)
tox: Hyperkalaemia: peaked T waves, wide QRS, sine-wave pattern, muscle weakness, paralysis, bradycardia, cardiac arrest. Undiluted IV potassium can cause fatal cardiac arrest. Oral overdose is dangerous with renal impairment.
anti: Treat hyperkalaemia: IV calcium gluconate 10% 10–30 mL over 5–10 min for ECG changes (repeat as needed); insulin 10 units regular + 25 g dextrose IV; nebulised salbutamol 10–20 mg; stop potassium; potassium binders; haemodialysis if refractory.
ade: GI irritation, nausea, vomiting (oral); Pain / phlebitis at the peripheral IV site
sade: Hyperkalaemia with arrhythmia / cardiac arrest (rapid or undiluted IV); GI ulceration or stricture (solid oral forms); Tissue necrosis on extravasation
ci: Hyperkalaemia; Severe renal impairment with oliguria (relative); Untreated Addison's disease; Solid oral forms in delayed GI transit
prec: High-alert medication — store concentrated ampoules separately, label and always dilute; Correct hypomagnesaemia (refractory hypokalaemia); Use an infusion pump; ECG monitoring for rates >10 mmol/h
preg: Safe when indicated (physiological replacement).
mon: Serum K⁺ every 2–6 h during IV replacement (depending on rate), Mg²⁺, creatinine, urine output; ECG at high rates
ix: Spironolactone, amiloride, ACEi, ARBs, sacubitril/valsartan, trimethoprim, tacrolimus/ciclosporin, heparin, NSAIDs → hyperkalaemia; Anticholinergics ↑ risk of GI lesions with solid oral KCl
"""
