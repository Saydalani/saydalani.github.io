# Batch 35 – Al-Bashir: halothane, isoflurane, desflurane, glucagon, protamine, factor VIII, factor IX, scorpion antivenom, tetanus IG, oxacillin, cyclopentolate
EN = r"""
@halothane
frm: Volatile liquid for inhalation 250 mL (Fluothane) — via a calibrated halothane vaporiser; now largely replaced by sevoflurane
moa: Halogenated hydrocarbon inhalational anaesthetic: enhances GABA-A and glycine receptor function and depresses excitatory transmission → unconsciousness; potent (MAC ~0.75%), non-irritant, but sensitises the myocardium to catecholamines.
ind: Induction and maintenance of general anaesthesia (where newer agents are unavailable); Inhalational induction in children (historically)
dose: Induction: 0.5% increasing gradually to 2–4% inspired in oxygen or oxygen/nitrous oxide | Maintenance: 0.5–1.5% inspired, titrated to depth | Children: similar concentrations (MAC ~0.9–1.2% in infants) | Elderly: lower concentrations
max: Titrated to effect; avoid repeated exposure within 3 months
tox: Profound hypotension, bradycardia, arrhythmias, respiratory depression, cardiac arrest.
anti: No antidote. Stop the agent, ventilate with 100% oxygen, support circulation (atropine for bradycardia).
ade: Hypotension; Bradycardia; Arrhythmias (ventricular extrasystoles); Shivering; Nausea and vomiting
sade: Halothane hepatitis — fulminant hepatic necrosis (1 in 35,000, higher with repeat exposure); Malignant hyperthermia; Ventricular arrhythmias with adrenaline or hypercarbia; Raised intracranial pressure; Uterine relaxation and postpartum haemorrhage
ci: Previous halothane exposure within 3 months; Unexplained jaundice or fever after previous halothane; Susceptibility to malignant hyperthermia; Raised intracranial pressure (relative); Phaeochromocytoma
prec: Adrenaline infiltration — limit dose (arrhythmias); Obstetric anaesthesia (uterine atony); Liver disease; Obese middle-aged women (higher hepatitis risk); Theophylline and aminophylline
preg: Avoid in obstetric anaesthesia (uterine relaxation and bleeding). Breastfeeding can resume once the mother is awake.
mon: End-tidal concentration, BP, ECG (arrhythmias), SpO₂, end-tidal CO₂, temperature; LFTs if postoperative fever or jaundice
ix: Adrenaline, aminophylline, theophylline — ventricular arrhythmias; Suxamethonium — malignant hyperthermia trigger; Non-depolarising muscle relaxants — enhanced block; Beta-blockers, calcium-channel blockers — additive cardiac depression; Oxytocin — reduced effect
pearl: Halothane plus adrenaline is a classic arrhythmia combination — keep local adrenaline doses low under halothane.

@isoflurane
frm: Volatile liquid for inhalation 100 mL, 250 mL (Forane, AErrane) — via a calibrated vaporiser
moa: Halogenated ether inhalational anaesthetic: enhances GABA-A and glycine receptors, inhibits NMDA receptors → unconsciousness and immobility; MAC ~1.15%; pungent, so less suitable for gas induction; good cardiovascular stability with vasodilation.
ind: Maintenance of general anaesthesia (adults and children); Induction (less common because of airway irritation); Sedation of ventilated ICU patients (with special devices, off-label in some regions)
dose: Induction: start 0.5%, increase to 1.5–3% inspired (with oxygen ± nitrous oxide) over 7–10 minutes | Maintenance: 1–2.5% inspired with oxygen (lower with nitrous oxide or opioids) | Elderly: lower concentrations (MAC falls with age) | ICU sedation (device-delivered): 0.2–0.8% end-tidal
max: Titrated to effect
tox: Excess depth: hypotension, respiratory depression, cardiac arrest.
anti: No antidote. Stop the agent, ventilate with 100% oxygen, support circulation.
ade: Hypotension (vasodilation); Tachycardia; Cough, breath-holding and laryngospasm at induction; Nausea and vomiting; Shivering
sade: Malignant hyperthermia; Hyperkalaemia in myopathies; Carbon monoxide production with dry CO₂ absorbent; Hepatitis (very rare); QT prolongation
ci: Susceptibility to malignant hyperthermia; Hypersensitivity to halogenated anaesthetics; History of unexplained hepatitis after a halogenated anaesthetic
prec: Raised intracranial pressure (vasodilation — hyperventilate); Coronary artery disease (tachycardia); Neuromuscular disease; Obstetric anaesthesia (uterine relaxation)
preg: Used for caesarean at low concentrations (uterine relaxation at higher doses). Breastfeeding can resume once the mother is awake.
mon: End-tidal concentration, BP, heart rate, ECG, SpO₂, end-tidal CO₂, temperature
ix: Opioids, benzodiazepines, nitrous oxide — lower MAC needed; Non-depolarising muscle relaxants — enhanced block; Suxamethonium — malignant hyperthermia; Adrenaline — fewer arrhythmias than halothane; Beta-agonists — tachycardia
pearl: Isoflurane is too pungent for smooth gas induction — induce with IV or sevoflurane, then maintain with isoflurane.

@desflurane
frm: Volatile liquid for inhalation 240 mL (Suprane) — requires a special heated, pressurised vaporiser (Tec 6)
moa: Fluorinated ether inhalational anaesthetic with the lowest blood solubility → fastest induction and recovery; MAC ~6% in adults; pungent airway irritant.
ind: Maintenance of general anaesthesia in adults (especially obese patients and day surgery for fast recovery); Maintenance in intubated children
dose: Maintenance: 2.5–8.5% inspired with or without nitrous oxide (MAC ~6% at 40 years, falls with age) | Not for inhalational induction (airway irritation) | Avoid rapid increases above 1 MAC (sympathetic surge) | Fresh gas flow can be low (very little metabolism)
max: Titrated to effect
tox: Excess depth: hypotension, respiratory depression; rapid concentration increases → tachycardia and hypertension.
anti: No antidote. Stop the agent, ventilate with 100% oxygen, support circulation.
ade: Cough, breath-holding, laryngospasm (especially by mask); Tachycardia and hypertension with rapid increases; Nausea and vomiting; Hypotension; Increased salivation
sade: Malignant hyperthermia; Laryngospasm and bronchospasm (children with airway disease); Carbon monoxide with dry CO₂ absorbent; Hyperkalaemia in myopathies; QT prolongation
ci: Inhalational induction in children; Susceptibility to malignant hyperthermia; Hypersensitivity to halogenated anaesthetics; Coronary artery disease where tachycardia is dangerous (avoid as sole agent)
prec: Asthma and reactive airways (avoid); Raised intracranial pressure; High global-warming potential (environmental — many hospitals are phasing it out); Requires a specific vaporiser
preg: Limited obstetric data; use as for other volatile agents. Breastfeeding can resume once the mother is awake.
mon: End-tidal concentration, BP, heart rate, ECG, SpO₂, end-tidal CO₂, temperature
ix: Opioids — attenuate sympathetic surge and reduce MAC; Non-depolarising muscle relaxants — enhanced block; Suxamethonium — malignant hyperthermia; Beta-blockers — blunt tachycardia
pearl: Desflurane boils near room temperature — it needs its own heated vaporiser and must never go into another agent's vaporiser.

@glucagon
frm: Powder for injection 1 mg with diluent (GlucaGen HypoKit, Glucagon Emergency Kit); nasal powder 3 mg (Baqsimi); pre-filled pen 0.5 mg, 1 mg (Gvoke)
moa: Pancreatic hormone: stimulates hepatic glycogenolysis and gluconeogenesis via glucagon receptors and cAMP → raises blood glucose within 10–15 minutes; also positive inotropic/chronotropic effect (cAMP independent of beta receptors) and relaxes GI smooth muscle.
ind: Severe hypoglycaemia when oral glucose isn't possible and IV access is unavailable; Beta-blocker or calcium-channel blocker overdose (off-label); Diagnostic aid — GI tract relaxation for radiology or endoscopy; Anaphylaxis refractory to adrenaline in patients on beta-blockers (off-label)
dose: Hypoglycaemia: adults and children ≥25 kg (or ≥6–8 years) 1 mg SC/IM/IV; children <25 kg 0.5 mg (0.02–0.03 mg/kg) | Nasal: 3 mg into one nostril (age ≥4 years) | Repeat after 15 minutes if no response, and give oral carbohydrate once awake | Beta-blocker overdose: 5–10 mg IV over 1–2 minutes, then infusion 1–5 mg/hour (2–10 mg/hour) titrated to response | Diagnostic: 0.2–2 mg IV or IM before the procedure
max: Hypoglycaemia: 1 mg per dose (repeat once); overdose infusions up to 10 mg/hour
tox: Nausea, vomiting, hypokalaemia, hyperglycaemia.
anti: No antidote. Antiemetic; correct potassium; protect the airway (vomiting).
ade: Nausea and vomiting (common, especially with high doses); Headache; Transient tachycardia; Hypokalaemia; Nasal irritation and watery eyes (nasal form)
sade: Rebound hypoglycaemia (glycogen depletion); Hypertensive crisis in phaeochromocytoma; Hyperglycaemia in insulinoma followed by hypoglycaemia; Hypersensitivity
ci: Phaeochromocytoma; Insulinoma (rebound hypoglycaemia); Hypersensitivity
prec: Ineffective when liver glycogen is depleted — starvation, chronic hypoglycaemia, adrenal insufficiency, alcohol-induced hypoglycaemia (use IV glucose); Sulfonylurea hypoglycaemia — may recur (needs glucose and observation); Place the patient in the recovery position (vomiting); Teach family members how to use the kit
preg: Acceptable for severe hypoglycaemia in pregnancy. Compatible with breastfeeding.
mon: Blood glucose at 10–15 minutes and repeatedly afterwards, level of consciousness, potassium (high doses), heart rate and BP (overdose use)
ix: Beta-blockers — glucagon is used therapeutically in overdose; Warfarin — enhanced anticoagulant effect with repeated doses; Indometacin — may blunt the glucose response; Anticholinergics — increased GI effects
pearl: Glucagon only works if the liver has glycogen — it fails in starvation and alcohol-induced hypoglycaemia, where IV glucose is needed.

@protamine
frm: Injection 10 mg/mL (protamine sulfate) 5 mL, 25 mL
moa: Strongly basic protein from fish sperm: binds strongly acidic heparin to form a stable inactive complex → reverses anticoagulation within 5 minutes; only partially neutralises low-molecular-weight heparin anti-Xa activity (~60%).
ind: Reversal of unfractionated heparin (after cardiopulmonary bypass, overdose, bleeding); Partial reversal of low-molecular-weight heparin (enoxaparin, dalteparin) in bleeding
dose: IV heparin given within 15 minutes: 1 mg per 100 IU of heparin | Heparin given 30–60 minutes earlier: 0.5–0.75 mg per 100 IU; after 2 hours: 0.25–0.375 mg per 100 IU | Heparin infusion: neutralise heparin given in the last 2–3 hours | Enoxaparin within 8 hours: 1 mg per 1 mg enoxaparin (second dose 0.5 mg per 1 mg if bleeding continues) | Give slowly IV over 10 minutes (max rate 5 mg/min)
max: 50 mg per single dose (excess protamine itself acts as an anticoagulant)
tox: Excess: paradoxical anticoagulation and bleeding; rapid injection: hypotension, bradycardia, pulmonary hypertension, anaphylactoid reactions.
anti: No antidote. Stop; vasopressors and adrenaline for anaphylaxis; supportive care.
ade: Hypotension and bradycardia (rapid injection); Flushing and warmth; Nausea and vomiting; Dyspnoea; Back pain
sade: Anaphylaxis and anaphylactoid reactions; Catastrophic pulmonary vasoconstriction and right heart failure; Non-cardiogenic pulmonary oedema; Rebound heparin effect and bleeding (hours later); Paradoxical bleeding with overdose
ci: Hypersensitivity to protamine
prec: Higher allergy risk — previous protamine exposure (protamine insulins such as NPH), fish allergy, vasectomy or infertile men, previous reactions; Inject slowly; Have resuscitation available; Heparin rebound after cardiac surgery — monitor aPTT or ACT for several hours
preg: Use if needed (limited data). Compatible with breastfeeding.
mon: aPTT or activated clotting time 5–15 minutes after the dose and again at 2–8 hours, BP, heart rate, signs of bleeding, anti-Xa for LMWH
ix: Heparin — neutralised (intended effect); Enoxaparin — partial reversal only; Protamine-containing insulins (NPH) — prior sensitisation
pearl: Calculate protamine from the heparin given in the last 2–3 hours, not the total — and inject it slowly over 10 minutes.

@factor-viii
frm: Powder for injection 250, 500, 1000, 1500, 2000, 3000 IU — recombinant (Advate, Kovaltry, NovoEight), extended half-life (Elocta, Adynovate), plasma-derived (Octanate, Haemoctin); with von Willebrand factor (Haemate P, Wilate)
moa: Replaces deficient clotting factor VIII, the cofactor for factor IXa in activating factor X (intrinsic tenase) → restores thrombin generation and haemostasis in haemophilia A.
ind: Treatment and prevention of bleeding in haemophilia A; Perioperative cover in haemophilia A; Regular prophylaxis in severe haemophilia A; Von Willebrand disease (products containing von Willebrand factor)
dose: Formula: IU required = body weight (kg) × desired rise in factor VIII (%) × 0.5 | Early joint or muscle bleed: raise to 30–60% (15–30 IU/kg), repeat every 12–24 hours until resolved | Life-threatening bleed (head, throat) or major surgery: raise to 80–100% (40–50 IU/kg), then every 8–12 hours | Prophylaxis (severe): 20–40 IU/kg every 2–3 days (extended half-life products: every 3–5 days) | Inject slowly IV (max rate per product, ~10 mL/min)
max: Per bleeding severity and measured factor levels
tox: Thrombosis (rare, high doses).
anti: No antidote. Supportive care.
ade: Headache; Injection-site reactions; Fever; Dizziness; Rash and itching
sade: Inhibitor development (neutralising antibodies — ~30% of severe haemophilia A patients, mainly early); Anaphylaxis; Thromboembolic events (rare); Haemolysis with high-dose plasma products in blood group A, B or AB
ci: Hypersensitivity to the product, or to mouse or hamster proteins (recombinant products)
prec: Inhibitors — suspect if bleeding doesn't respond, and test inhibitors (Bethesda assay); Head injury in haemophilia — give factor first, then image; Avoid IM injections, aspirin and NSAIDs; Home treatment — training and diary
preg: Use when needed (haemophilia carriers may have low levels during delivery). Compatible with breastfeeding.
mon: Factor VIII levels (peak and trough) in surgery and severe bleeds, inhibitor screening regularly, clinical response, bleeding diary
ix: No significant drug interactions; Emicizumab — falsely normal aPTT and one-stage factor VIII assay (use chromogenic assay)
pearl: In haemophilia, any head injury gets factor VIII first and the CT scan second — never wait for imaging.

@factor-ix
frm: Powder for injection 250, 500, 1000, 2000, 3000 IU — recombinant (BeneFIX, Rixubis), extended half-life (Alprolix, Idelvion, Refixia), plasma-derived (Octanine F, Immunine)
moa: Replaces deficient clotting factor IX, which when activated (IXa) with factor VIII activates factor X → restores thrombin generation in haemophilia B (Christmas disease).
ind: Treatment and prevention of bleeding in haemophilia B; Perioperative cover; Regular prophylaxis in severe haemophilia B
dose: Formula (plasma-derived): IU required = body weight (kg) × desired rise (%) × 1 | Recombinant BeneFIX: needs more — adults about ×1.3, children ×1.4 (lower recovery) | Joint or muscle bleed: raise to 40–60%, repeat every 24 hours (longer interval for EHL products) | Life-threatening bleed or major surgery: raise to 60–100%, then every 8–24 hours | Prophylaxis: 25–40 IU/kg twice weekly (EHL products: every 7–14 days) | Inject slowly IV
max: Per bleeding severity and measured levels
tox: Thrombosis (more with older plasma-derived complex concentrates).
anti: No antidote. Supportive care.
ade: Headache; Nausea; Injection-site reactions; Dizziness; Altered taste
sade: Inhibitor development (less common than in haemophilia A, ~3–5%) often with severe allergic reactions; Anaphylaxis; Nephrotic syndrome during immune tolerance induction; Thromboembolism and DIC (prothrombin complex products)
ci: Hypersensitivity to the product or to hamster proteins (recombinant); DIC (plasma-derived complex concentrates)
prec: First 10–20 doses given where anaphylaxis can be treated (allergic inhibitors); Liver disease, surgery, neonates — thrombosis risk with plasma-derived concentrates; Head injury — give factor first; Avoid IM injections, aspirin and NSAIDs
preg: Use when needed. Compatible with breastfeeding.
mon: Factor IX levels (peak and trough), inhibitor screening, signs of allergy, bleeding diary
ix: Antifibrinolytics (tranexamic acid) — may be used together for mucosal bleeding (thrombosis risk with prothrombin complex concentrates); No significant other drug interactions
pearl: Haemophilia B patients developing an inhibitor often react with anaphylaxis — first doses should be given in clinic, not at home.

@scorpion-antivenom
frm: Polyvalent scorpion antivenom (equine F(ab')2), ampoules 5 mL or 10 mL — regional products covering Leiurus quinquestriatus (yellow scorpion), Androctonus and Buthus species
moa: Purified equine antibody fragments that bind and neutralise circulating scorpion neurotoxins (which keep sodium channels open → massive autonomic catecholamine and acetylcholine release); most effective when given early.
ind: Systemic scorpion envenoming: excessive sweating, vomiting, hypersalivation, priapism, tachycardia or bradycardia, hypertension, agitation; Severe envenoming: pulmonary oedema, shock, myocarditis, convulsions, coma (especially in children)
dose: Grade II–III envenoming: 1–2 ampoules (per product leaflet) IV, diluted in 50–100 mL saline over 15–30 minutes, or slow direct IV | Children: same dose as adults (not weight-based) | Repeat after 1–2 hours if systemic signs persist | Local pain only (grade I): analgesia and observation, antivenom usually not needed | Adjuncts: prazosin for hypertension and autonomic storm; supportive ICU care for pulmonary oedema
max: Titrated to clinical response (usually ≤3–4 ampoules)
tox: Anaphylaxis and serum sickness (not dose toxicity).
anti: Adrenaline IM for anaphylaxis; antihistamine and corticosteroid for serum sickness.
ade: Fever and rigors; Urticaria and itching; Nausea; Headache
sade: Anaphylaxis; Serum sickness (1–2 weeks later); Bronchospasm and hypotension
ci: No absolute contraindication in severe envenoming; Not needed for local pain only
prec: Children and elderly — higher risk of severe envenoming, observe at least 6–12 hours; Prior equine serum exposure or atopy — have adrenaline ready; Avoid opioids and sedatives that mask neurological signs (unless intubated); Do not incise or apply ice to the sting
preg: Give if indicated (maternal envenoming risks the fetus). Compatible with breastfeeding.
mon: Heart rate, BP, respiratory rate, SpO₂, signs of pulmonary oedema, ECG and troponin (myocarditis), glucose, consciousness
ix: No significant interactions; Prazosin — used together for autonomic storm
pearl: In children stung by a scorpion, vomiting, sweating and drooling are early signs of systemic envenoming — act before pulmonary oedema develops.

@tetanus-ig
frm: Human tetanus immunoglobulin, injection 250 IU, 500 IU (Tetagam P, HyperTET, Igantet)
moa: Human IgG antibodies against tetanus toxin: neutralise circulating (unbound) toxin, providing immediate passive immunity for 3–4 weeks; cannot reverse toxin already bound to nerves.
ind: Prophylaxis after tetanus-prone wounds in patients with uncertain, incomplete (<3 doses) or unknown vaccination, or immunosuppression; Treatment of clinical tetanus
dose: Prophylaxis: 250 IU IM (500 IU if the wound is heavily contaminated, older than 24 hours, or the patient weighs >90 kg or has burns) | Give at a different site from the tetanus vaccine, with separate syringes | Treatment of tetanus: 3000–6000 IU IM (or 5000–10,000 IU IV for IV-licensed products), with wound debridement, metronidazole and supportive ICU care | Also start or complete tetanus vaccination (tetanus itself doesn't give immunity)
max: Per indication
tox: Not toxic; hypersensitivity only.
anti: Adrenaline for anaphylaxis.
ade: Pain and tenderness at the injection site; Mild fever; Headache; Rash
sade: Anaphylaxis (rare, IgA deficiency); Thromboembolism (IV immunoglobulin, rare)
ci: Hypersensitivity to human immunoglobulins; IM injection in severe thrombocytopenia or bleeding disorders (choose another route if available)
prec: IgA deficiency with anti-IgA antibodies; Live vaccines (MMR, varicella) — delay by 3 months; Clean minor wounds in fully vaccinated patients don't need it
preg: Give if indicated (prevents maternal and neonatal tetanus). Compatible with breastfeeding.
mon: Wound care, vaccination status recorded and completed, signs of tetanus (trismus, spasms)
ix: Live attenuated vaccines (MMR, varicella) — reduced response (delay 3 months); Tetanus vaccine — give at a separate site, does not interfere significantly
pearl: Tetanus immunoglobulin gives protection now, the vaccine gives protection later — tetanus-prone wounds in unvaccinated patients need both, in different arms.

@oxacillin
frm: Powder for injection 500 mg, 1 g, 2 g (Bactocill, Prostaphlin)
moa: Penicillinase-resistant (anti-staphylococcal) penicillin: bulky side chain protects it from staphylococcal beta-lactamase; inhibits cell-wall synthesis (bactericidal); active against MSSA and streptococci, not MRSA or Gram-negatives.
ind: Infections caused by penicillinase-producing, methicillin-sensitive Staphylococcus aureus (MSSA): bacteraemia and endocarditis; Osteomyelitis and septic arthritis; Skin and soft-tissue infections; MSSA pneumonia and meningitis
dose: Adults: 1–2 g IV every 4–6 hours (endocarditis, meningitis: 2 g every 4 hours) | Children: 100–200 mg/kg/day IV divided every 4–6 hours (max 12 g/day) | Neonates: 25–50 mg/kg every 6–12 hours depending on age | Give IV over 10 minutes (direct) or by infusion over 15–30 minutes | No renal dose adjustment usually needed (hepatic and renal excretion)
max: 12 g/day
tox: Seizures at very high levels; interstitial nephritis.
anti: No antidote. Supportive care.
ade: Phlebitis at the infusion site; Rash; Diarrhoea; Nausea; Fever
sade: Hepatotoxicity (raised transaminases, more common than with nafcillin); Neutropenia (courses >2 weeks); Acute interstitial nephritis; Anaphylaxis; Clostridioides difficile colitis
ci: Penicillin allergy
prec: Cephalosporin allergy (cross-reactivity); Prolonged courses — weekly FBC and LFTs; Neonates (immature clearance); Sodium load in heart failure
preg: Acceptable (penicillin). Compatible with breastfeeding.
mon: FBC and LFTs weekly for long courses, renal function, rash, clinical response and blood cultures
ix: Probenecid — raised levels; Methotrexate — reduced clearance; Warfarin — may reduce INR (nafcillin more); Tetracyclines — antagonism; Aminoglycosides — synergy (do not mix in the same bag)
pearl: For MSSA bacteraemia, an anti-staphylococcal penicillin like oxacillin beats vancomycin — switch once sensitivities are back.

@cyclopentolate
frm: Eye drops 0.5%, 1% (Cyclogyl, Mydrilate); combined with phenylephrine for neonates (Cyclomydril)
moa: Antimuscarinic: blocks the iris sphincter and ciliary muscle → pupil dilation (mydriasis) and paralysis of accommodation (cycloplegia); onset 30–60 minutes, lasts up to 24 hours.
ind: Cycloplegic refraction (especially in children); Dilated fundus examination; Uveitis and iritis (pain relief and prevention of posterior synechiae)
dose: Refraction (adults): 1 drop of 1%, repeat after 5–10 minutes if needed; examine after 30–60 minutes | Children: 1 drop of 1% (0.5% in infants and dark irides may need repeat), repeated once after 5 minutes | Neonates and infants <3 months: 0.5% or the cyclopentolate 0.2%/phenylephrine 1% combination — 1 drop, max 2 doses | Uveitis: 1 drop 0.5–1% two to four times daily | Press on the inner corner of the eye for 1–2 minutes after instilling (reduces systemic absorption)
max: Children: 2–3 drops per eye per examination; avoid repeated doses in infants
tox: Systemic anticholinergic toxicity (especially children): flushing, fever, tachycardia, ataxia, hallucinations, seizures.
anti: Supportive care; physostigmine for severe central anticholinergic toxicity (specialist).
ade: Stinging on instillation; Blurred vision and light sensitivity (hours to a day); Raised intraocular pressure; Local irritation
sade: Acute angle-closure glaucoma; CNS toxicity in children — hallucinations, ataxia, disorientation, seizures; Feeding intolerance and necrotising enterocolitis in preterm infants; Tachycardia and fever
ci: Narrow-angle or angle-closure glaucoma (untreated); Hypersensitivity
prec: Infants, children with Down syndrome, cerebral palsy or brain injury — more sensitive to CNS effects; Preterm infants — withhold feeds for 4 hours after; Elderly with shallow anterior chamber; Do not drive until vision returns (bring sunglasses)
preg: Use if needed (minimal absorption with nasolacrimal occlusion). Compatible with breastfeeding.
mon: Intraocular pressure in at-risk eyes, behaviour and heart rate in children for 30–60 minutes, feeding in preterm infants
ix: Other anticholinergics — additive systemic effects; Pilocarpine and miotics — opposing effects; Potassium chloride tablets — theoretical GI risk with systemic absorption
pearl: After cyclopentolate drops, press the inner corner of the eye for 1–2 minutes — it stops the drug draining into the nose and reaching a child's brain.
"""

AR = r"""
@halothane
frm: سائل متطاير للاستنشاق 250 مل (Fluothane)؛ عبر مبخّر هالوثان معاير؛ وحالياً انستبدل غالباً بالسيفوفلورين
moa: مخدر استنشاقي من الهيدروكربونات المهلجنة: بيقوي مستقبلات GABA-A والغلايسين وبيثبط النقل المحفّز، فبيصير فقدان وعي؛ قوي (MAC ~0.75%)، ما بيهيّج المجرى التنفسي، بس بيحسّس عضلة القلب للكاتيكولامينات.
ind: بدء واستمرار التخدير العام (لما الغازات الأحدث مش متوفرة); التنويم بالاستنشاق عند الأطفال (تاريخياً)
dose: التنويم: 0.5% وبيزيد بالتدريج لـ 2–4% بالمستنشق مع الأكسجين أو الأكسجين وأكسيد النيتروز | الاستمرار: 0.5–1.5% بالمستنشق، حسب العمق | الأطفال: تراكيز مشابهة (MAC ~0.9–1.2% بالرضّع) | كبار السن: تراكيز أقل
max: حسب المفعول؛ وتجنّب التعرض المتكرر خلال 3 شهور
tox: هبوط ضغط شديد، بطء قلب، اضطرابات نظم، تثبيط تنفس، توقف قلب.
anti: لا يوجد ترياق. وقّف الغاز، هوّي بأكسجين 100%، وادعم الدورة الدموية (أتروبين لبطء القلب).
ade: هبوط ضغط; بطء قلب; اضطرابات نظم (ضربات بطينية إضافية); رجفة; غثيان واستفراغ
sade: التهاب الكبد بالهالوثان: نخر كبدي صاعق (1 من 35,000، وأكثر مع التعرض المتكرر); فرط الحرارة الخبيث; اضطرابات نظم بطينية مع الأدرينالين أو ارتفاع CO₂; ارتفاع الضغط داخل الجمجمة; ارتخاء الرحم ونزيف ما بعد الولادة
ci: تعرض سابق للهالوثان خلال 3 شهور; يرقان أو حرارة غير مفسّرة بعد هالوثان سابق; قابلية لفرط الحرارة الخبيث; ارتفاع الضغط داخل الجمجمة (نسبي); ورم القواتم
prec: حقن الأدرينالين الموضعي: حدّد الجرعة (اضطرابات نظم); تخدير الولادة (ارتخاء الرحم); أمراض الكبد; النساء البدينات بمنتصف العمر (خطر التهاب كبد أعلى); الثيوفيلين والأمينوفيلين
preg: تجنّبه بتخدير الولادة (ارتخاء الرحم ونزيف). الرضاعة بترجع أول ما تصحى الأم.
mon: تركيز الغاز آخر الزفير، والضغط، وتخطيط القلب (اضطرابات النظم)، والأكسجين، وCO₂ آخر الزفير، والحرارة؛ ووظائف الكبد إذا صار حرارة أو يرقان بعد العملية
ix: الأدرينالين والأمينوفيلين والثيوفيلين: اضطرابات نظم بطينية; السكساميثونيوم: محفّز لفرط الحرارة الخبيث; مرخيات العضلات غير المزيلة للاستقطاب: حصار أقوى; حاصرات بيتا وحاصرات الكالسيوم: تثبيط قلبي إضافي; الأوكسيتوسين: مفعول أقل
pearl: الهالوثان مع الأدرينالين مزيج كلاسيكي لاضطراب النظم؛ خلي جرعات الأدرينالين الموضعي قليلة تحت الهالوثان.

@isoflurane
frm: سائل متطاير للاستنشاق 100 مل، 250 مل (Forane، AErrane)؛ عبر مبخّر معاير
moa: مخدر استنشاقي من الإيثرات المهلجنة: بيقوي مستقبلات GABA-A والغلايسين وبيثبط مستقبلات NMDA، فبيصير فقدان وعي وعدم حركة؛ الـ MAC ~1.15%؛ ريحته لاذعة فمش مناسب كثير للتنويم بالغاز؛ واستقرار قلبي منيح مع توسع أوعية.
ind: استمرار التخدير العام (البالغين والأطفال); التنويم (أقل شيوعاً بسبب تهيج المجرى التنفسي); تهدئة مرضى العناية على التنفس الصناعي (بأجهزة خاصة، خارج النشرة ببعض الدول)
dose: التنويم: ابدأ 0.5%، وزِد لـ 1.5–3% بالمستنشق (مع أكسجين ± أكسيد النيتروز) على 7–10 دقائق | الاستمرار: 1–2.5% بالمستنشق مع الأكسجين (أقل مع أكسيد النيتروز أو الأفيونات) | كبار السن: تراكيز أقل (الـ MAC بيقل مع العمر) | تهدئة العناية (عبر جهاز): 0.2–0.8% آخر الزفير
max: حسب المفعول
tox: التخدير الزايد: هبوط ضغط، تثبيط تنفس، توقف قلب.
anti: لا يوجد ترياق. وقّف الغاز، هوّي بأكسجين 100%، وادعم الدورة الدموية.
ade: هبوط ضغط (توسع أوعية); تسرّع قلب; سعال وحبس نفس وتشنج حنجرة بالتنويم; غثيان واستفراغ; رجفة
sade: فرط الحرارة الخبيث; ارتفاع البوتاسيوم باعتلالات العضلات; إنتاج أول أكسيد الكربون مع ماصّ CO₂ ناشف; التهاب كبد (نادر كثير); إطالة QT
ci: قابلية لفرط الحرارة الخبيث; فرط الحساسية للمخدرات المهلجنة; تاريخ التهاب كبد غير مفسّر بعد مخدر مهلجن
prec: ارتفاع الضغط داخل الجمجمة (توسع أوعية، فرط تهوية); مرض الشرايين التاجية (تسرّع قلب); أمراض الأعصاب والعضلات; تخدير الولادة (ارتخاء الرحم)
preg: بينستعمل للقيصرية بتراكيز قليلة (ارتخاء الرحم بالجرعات الأعلى). الرضاعة بترجع أول ما تصحى الأم.
mon: تركيز الغاز آخر الزفير، والضغط، والنبض، وتخطيط القلب، والأكسجين، وCO₂ آخر الزفير، والحرارة
ix: الأفيونات والبنزوديازيبينات وأكسيد النيتروز: بيقل الـ MAC المطلوب; مرخيات العضلات غير المزيلة للاستقطاب: حصار أقوى; السكساميثونيوم: فرط الحرارة الخبيث; الأدرينالين: اضطرابات نظم أقل من الهالوثان; ناهضات بيتا: تسرّع قلب
pearl: الإيزوفلورين لاذع كثير للتنويم بالغاز بسلاسة؛ نوّم بالوريد أو بالسيفوفلورين، وكمّل بالإيزوفلورين.

@desflurane
frm: سائل متطاير للاستنشاق 240 مل (Suprane)؛ بيحتاج مبخّر خاص مسخّن ومضغوط (Tec 6)
moa: مخدر استنشاقي من الإيثرات المفلورة، ذوبانه بالدم أقل إشي، فالتنويم والصحيان أسرع إشي؛ الـ MAC ~6% بالبالغين؛ وبيهيّج المجرى التنفسي بقوة.
ind: استمرار التخدير العام بالبالغين (خصوصاً البدينين وعمليات اليوم الواحد للصحيان السريع); الاستمرار عند الأطفال المنبّبين
dose: الاستمرار: 2.5–8.5% بالمستنشق مع أو بدون أكسيد النيتروز (MAC ~6% بعمر 40، وبيقل مع العمر) | مش للتنويم بالاستنشاق (تهيج المجرى التنفسي) | تجنّب الزيادة السريعة فوق 1 MAC (اندفاع ودي) | تدفق الغاز ممكن يكون قليل (استقلابه قليل كثير)
max: حسب المفعول
tox: التخدير الزايد: هبوط ضغط، تثبيط تنفس؛ والزيادة السريعة بالتركيز: تسرّع قلب وارتفاع ضغط.
anti: لا يوجد ترياق. وقّف الغاز، هوّي بأكسجين 100%، وادعم الدورة الدموية.
ade: سعال وحبس نفس وتشنج حنجرة (خصوصاً بالماسك); تسرّع قلب وارتفاع ضغط مع الزيادة السريعة; غثيان واستفراغ; هبوط ضغط; زيادة اللعاب
sade: فرط الحرارة الخبيث; تشنج حنجرة وقصبات (الأطفال اللي عندهم مشاكل تنفسية); أول أكسيد الكربون مع ماصّ CO₂ ناشف; ارتفاع البوتاسيوم باعتلالات العضلات; إطالة QT
ci: التنويم بالاستنشاق عند الأطفال; قابلية لفرط الحرارة الخبيث; فرط الحساسية للمخدرات المهلجنة; مرض الشرايين التاجية لما التسرّع خطير (تجنّبه كدوا وحيد)
prec: الربو وحساسية المجرى التنفسي (تجنّب); ارتفاع الضغط داخل الجمجمة; تأثيره على الاحتباس الحراري عالي (بيئي، مستشفيات كثير عم توقفه); بيحتاج مبخّر خاص
preg: بيانات توليدية محدودة؛ يُستعمل متل باقي الغازات المتطايرة. الرضاعة بترجع أول ما تصحى الأم.
mon: تركيز الغاز آخر الزفير، والضغط، والنبض، وتخطيط القلب، والأكسجين، وCO₂ آخر الزفير، والحرارة
ix: الأفيونات: بتخفف الاندفاع الودي وبتقلل الـ MAC; مرخيات العضلات غير المزيلة للاستقطاب: حصار أقوى; السكساميثونيوم: فرط الحرارة الخبيث; حاصرات بيتا: بتخفف التسرّع
pearl: الديسفلورين بيغلي قريب من حرارة الغرفة؛ بده مبخّره المسخّن الخاص، وأبداً ما بينحط بمبخّر غاز ثاني.

@glucagon
frm: بودرة للحقن 1 ملغ مع مذيب (GlucaGen HypoKit، Glucagon Emergency Kit)؛ بودرة أنفية 3 ملغ (Baqsimi)؛ قلم جاهز 0.5 ملغ، 1 ملغ (Gvoke)
moa: هرمون من البنكرياس: بيحفّز تكسير الغلايكوجين وتصنيع الجلوكوز بالكبد عبر مستقبلات الغلوكاغون والـ cAMP، فبيرفع السكر خلال 10–15 دقيقة؛ وكمان إله تأثير مقوّي ومسرّع للقلب (عبر cAMP بدون مستقبلات بيتا) وبيرخي عضلات الجهاز الهضمي.
ind: هبوط السكر الشديد لما السكر بالتم مش ممكن والوريد مش متوفر; التسمم بحاصرات بيتا أو حاصرات الكالسيوم (خارج النشرة); مساعد تشخيصي: إرخاء الجهاز الهضمي للأشعة أو التنظير; التأق المقاوم للأدرينالين عند المرضى على حاصرات بيتا (خارج النشرة)
dose: هبوط السكر: البالغين والأطفال ≥25 كغ (أو ≥6–8 سنين) 1 ملغ تحت الجلد/عضلي/وريدي؛ الأطفال أقل من 25 كغ 0.5 ملغ (0.02–0.03 ملغ/كغ) | الأنفي: 3 ملغ بمنخار واحد (عمر ≥4 سنين) | كرر بعد 15 دقيقة إذا ما في استجابة، وأعطِ نشويات بالتم أول ما يصحى | التسمم بحاصرات بيتا: 5–10 ملغ وريدي على 1–2 دقيقة، بعدين تسريب 1–5 ملغ/ساعة (2–10 ملغ/ساعة) حسب الاستجابة | تشخيصي: 0.2–2 ملغ وريدي أو عضلي قبل الإجراء
max: هبوط السكر: 1 ملغ بالجرعة (تتكرر مرة)؛ تسريبات التسمم لحد 10 ملغ/ساعة
tox: غثيان، استفراغ، نقص بوتاسيوم، ارتفاع سكر.
anti: لا يوجد ترياق. مضاد إقياء؛ صحّح البوتاسيوم؛ احمي مجرى التنفس (الاستفراغ).
ade: غثيان واستفراغ (شائع، خصوصاً بالجرعات العالية); صداع; تسرّع قلب مؤقت; نقص بوتاسيوم; تهيج الأنف ودموع (الشكل الأنفي)
sade: هبوط سكر ارتدادي (نفاد الغلايكوجين); أزمة ارتفاع ضغط بورم القواتم; ارتفاع سكر بورم الإنسولين وبعده هبوط; فرط حساسية
ci: ورم القواتم; ورم الإنسولين (هبوط ارتدادي); فرط الحساسية
prec: ما بيشتغل لما غلايكوجين الكبد فاضي: الجوع، هبوط السكر المزمن، قصور الكظر، هبوط السكر من الكحول (استعمل جلوكوز وريدي); هبوط السكر من السلفونيل يوريا: ممكن يرجع (بده جلوكوز ومراقبة); حط المريض بوضعية الإفاقة (استفراغ); علّم أهل البيت يستعملوا الكيت
preg: مقبول لهبوط السكر الشديد بالحمل. مسموح بالرضاعة.
mon: السكر بعد 10–15 دقيقة وبشكل متكرر بعدها، ومستوى الوعي، والبوتاسيوم (الجرعات العالية)، والنبض والضغط (بالتسمم)
ix: حاصرات بيتا: الغلوكاغون بينستعمل علاجياً بالتسمم فيها; الوارفارين: مفعول مضاد التخثر بيزيد مع الجرعات المتكررة; الإندوميثاسين: ممكن يضعف استجابة السكر; مضادات الكولين: تأثيرات هضمية أكثر
pearl: الغلوكاغون بيشتغل بس إذا الكبد فيه غلايكوجين؛ بيفشل بالجوع وهبوط السكر من الكحول، وهون لازم جلوكوز وريدي.

@protamine
frm: حقن 10 ملغ/مل (كبريتات البروتامين) 5 مل، 25 مل
moa: بروتين قاعدي قوي من نطاف السمك: بيرتبط بالهيبارين الحامضي القوي وبيعمل معقد ثابت غير فعال، فبيعكس مضاد التخثر خلال 5 دقائق؛ وبيعادل جزئياً بس نشاط anti-Xa للهيبارين منخفض الوزن الجزيئي (~60%).
ind: عكس الهيبارين غير المجزأ (بعد المجازة القلبية الرئوية، الجرعة الزايدة، النزيف); عكس جزئي للهيبارين منخفض الوزن الجزيئي (إينوكسابارين، دالتيبارين) بالنزيف
dose: هيبارين وريدي انعطى خلال 15 دقيقة: 1 ملغ لكل 100 وحدة هيبارين | هيبارين انعطى قبل 30–60 دقيقة: 0.5–0.75 ملغ لكل 100 وحدة؛ وبعد ساعتين: 0.25–0.375 ملغ لكل 100 وحدة | تسريب هيبارين: عادل الهيبارين اللي انعطى بآخر 2–3 ساعات | إينوكسابارين خلال 8 ساعات: 1 ملغ لكل 1 ملغ إينوكسابارين (جرعة ثانية 0.5 ملغ لكل 1 ملغ إذا النزيف استمر) | ينعطى وريدي ببطء على 10 دقائق (أقصى سرعة 5 ملغ/دقيقة)
max: 50 ملغ بالجرعة الوحدة (البروتامين الزايد بحد ذاته بيشتغل كمضاد تخثر)
tox: الزيادة: مضاد تخثر عكسي ونزيف؛ الحقن السريع: هبوط ضغط، بطء قلب، ارتفاع ضغط رئوي، تفاعلات شبه تأقية.
anti: لا يوجد ترياق. وقّفه؛ رافعات ضغط وأدرينالين للتأق؛ علاج داعم.
ade: هبوط ضغط وبطء قلب (الحقن السريع); احمرار وسخونة; غثيان واستفراغ; ضيق نفس; ألم ظهر
sade: تأق وتفاعلات شبه تأقية; تضيق أوعية رئوية كارثي وفشل القلب الأيمن; وذمة رئوية غير قلبية; رجوع مفعول الهيبارين ونزيف (بعد ساعات); نزيف عكسي مع الجرعة الزايدة
ci: فرط الحساسية للبروتامين
prec: خطر حساسية أعلى: تعرض سابق للبروتامين (إنسولينات فيها بروتامين متل NPH)، حساسية السمك، قطع القناة الدافقة أو الرجال العقيمين، تفاعلات سابقة; احقنه ببطء; خلي أدوات الإنعاش جاهزة; رجوع الهيبارين بعد عمليات القلب: راقب aPTT أو ACT لكذا ساعة
preg: يُستعمل إذا لزم (بيانات محدودة). مسموح بالرضاعة.
mon: aPTT أو زمن التخثر المفعّل بعد 5–15 دقيقة من الجرعة وكمان بعد 2–8 ساعات، والضغط، والنبض، وعلامات النزيف، وanti-Xa للهيبارين منخفض الوزن
ix: الهيبارين: بيتعادل (المفعول المطلوب); الإينوكسابارين: عكس جزئي بس; الإنسولينات اللي فيها بروتامين (NPH): تحسس مسبق
pearl: احسب البروتامين من الهيبارين اللي انعطى بآخر 2–3 ساعات مش المجموع كله؛ واحقنه ببطء على 10 دقائق.

@factor-viii
frm: بودرة للحقن 250، 500، 1000، 1500، 2000، 3000 وحدة: مأشوب (Advate، Kovaltry، NovoEight)، ممتد عمر النصف (Elocta، Adynovate)، مشتق من البلازما (Octanate، Haemoctin)؛ ومع عامل فون ويلبراند (Haemate P، Wilate)
moa: بيعوّض عامل التخثر الثامن الناقص، اللي هو العامل المساعد للعامل التاسع المفعّل بتفعيل العامل العاشر (التيناز الداخلي)، فبيرجّع تكوين الثرومبين والإرقاء بالهيموفيليا A.
ind: علاج والوقاية من النزيف بالهيموفيليا A; التغطية حول العمليات بالهيموفيليا A; الوقاية المنتظمة بالهيموفيليا A الشديدة; داء فون ويلبراند (المستحضرات اللي فيها عامل فون ويلبراند)
dose: المعادلة: الوحدات المطلوبة = الوزن (كغ) × الارتفاع المطلوب بالعامل الثامن (%) × 0.5 | نزيف مفصل أو عضلة مبكر: ارفعه لـ 30–60% (15–30 وحدة/كغ)، وكرر كل 12–24 ساعة لحد ما يخف | نزيف مهدد للحياة (الراس، الحلق) أو عملية كبيرة: ارفعه لـ 80–100% (40–50 وحدة/كغ)، بعدين كل 8–12 ساعة | الوقاية (الشديدة): 20–40 وحدة/كغ كل 2–3 أيام (المستحضرات الممتدة: كل 3–5 أيام) | حقن وريدي ببطء (أقصى سرعة حسب المستحضر، ~10 مل/دقيقة)
max: حسب شدة النزيف ومستويات العامل المقاسة
tox: جلطات (نادرة، جرعات عالية).
anti: لا يوجد ترياق. علاج داعم.
ade: صداع; تفاعلات مكان الحقن; حرارة; دوخة; طفح وحكة
sade: تكوّن مثبطات (أجسام مضادة معادلة: ~30% من مرضى الهيموفيليا A الشديدة، غالباً بالبداية); تأق; جلطات (نادرة); انحلال دم مع جرعات عالية من مستحضرات البلازما بفصائل A أو B أو AB
ci: فرط الحساسية للمستحضر، أو لبروتينات الفأر أو الهامستر (المستحضرات المأشوبة)
prec: المثبطات: اشتبه فيها إذا النزيف ما استجاب، وافحصها (فحص بيثيسدا); إصابة الراس بالهيموفيليا: أعطِ العامل أول، بعدين التصوير; تجنّب الحقن العضلي والأسبرين ومضادات الالتهاب; العلاج بالبيت: تدريب ومفكرة
preg: يُستعمل عند الحاجة (حاملات الهيموفيليا ممكن يكون عندهم مستويات قليلة وقت الولادة). مسموح بالرضاعة.
mon: مستويات العامل الثامن (الذروة والقاع) بالعمليات والنزيف الشديد، وفحص المثبطات بشكل منتظم، والاستجابة السريرية، ومفكرة النزيف
ix: ما في تداخلات دوائية مهمة; الإيميسيزوماب: aPTT وفحص العامل الثامن أحادي المرحلة طبيعيين بالغلط (استعمل الفحص الكروموجيني)
pearl: بالهيموفيليا، أي إصابة بالراس بتاخذ العامل الثامن أول والطبقي ثاني؛ أبداً لا تستنى التصوير.

@factor-ix
frm: بودرة للحقن 250، 500، 1000، 2000، 3000 وحدة: مأشوب (BeneFIX، Rixubis)، ممتد عمر النصف (Alprolix، Idelvion، Refixia)، مشتق من البلازما (Octanine F، Immunine)
moa: بيعوّض عامل التخثر التاسع الناقص، اللي لما يتفعّل (IXa) مع العامل الثامن بيفعّل العامل العاشر، فبيرجّع تكوين الثرومبين بالهيموفيليا B (داء كريسماس).
ind: علاج والوقاية من النزيف بالهيموفيليا B; التغطية حول العمليات; الوقاية المنتظمة بالهيموفيليا B الشديدة
dose: المعادلة (المشتق من البلازما): الوحدات المطلوبة = الوزن (كغ) × الارتفاع المطلوب (%) × 1 | المأشوب BeneFIX: بيحتاج أكثر؛ البالغين تقريباً ×1.3، والأطفال ×1.4 (استرداد أقل) | نزيف مفصل أو عضلة: ارفعه لـ 40–60%، وكرر كل 24 ساعة (فاصل أطول للمستحضرات الممتدة) | نزيف مهدد للحياة أو عملية كبيرة: ارفعه لـ 60–100%، بعدين كل 8–24 ساعة | الوقاية: 25–40 وحدة/كغ مرتين أسبوعياً (الممتدة: كل 7–14 يوم) | حقن وريدي ببطء
max: حسب شدة النزيف والمستويات المقاسة
tox: جلطات (أكثر مع مركّزات المعقد القديمة المشتقة من البلازما).
anti: لا يوجد ترياق. علاج داعم.
ade: صداع; غثيان; تفاعلات مكان الحقن; دوخة; تغير الطعم
sade: تكوّن مثبطات (أقل من الهيموفيليا A، ~3–5%) غالباً مع تفاعلات تحسسية شديدة; تأق; متلازمة كلوية أثناء تحريض التحمل المناعي; جلطات وتخثر منتشر (مستحضرات معقد البروثرومبين)
ci: فرط الحساسية للمستحضر أو لبروتينات الهامستر (المأشوب); التخثر المنتشر داخل الأوعية (مركّزات المعقد المشتقة من البلازما)
prec: أول 10–20 جرعة تنعطى بمكان بيقدر يعالج التأق (المثبطات التحسسية); أمراض الكبد والعمليات وحديثي الولادة: خطر جلطات مع المركّزات المشتقة من البلازما; إصابة الراس: أعطِ العامل أول; تجنّب الحقن العضلي والأسبرين ومضادات الالتهاب
preg: يُستعمل عند الحاجة. مسموح بالرضاعة.
mon: مستويات العامل التاسع (الذروة والقاع)، وفحص المثبطات، وعلامات الحساسية، ومفكرة النزيف
ix: مضادات انحلال الفيبرين (حمض الترانيكساميك): ممكن تنعطى مع بعض لنزيف الأغشية المخاطية (خطر جلطات مع مركّزات معقد البروثرومبين); ما في تداخلات دوائية ثانية مهمة
pearl: مرضى الهيموفيليا B اللي بيطلع عندهم مثبط غالباً بيعملوا تأق؛ أول الجرعات لازم تنعطى بالعيادة، مش بالبيت.

@scorpion-antivenom
frm: مضاد سم العقرب متعدد التكافؤ (أجزاء أجسام مضادة خيلية F(ab')2)، أمبولات 5 مل أو 10 مل؛ مستحضرات إقليمية بتغطي العقرب الأصفر (Leiurus quinquestriatus) وأنواع Androctonus وButhus
moa: أجزاء أجسام مضادة خيلية منقّاة بترتبط بسموم العقرب العصبية بالدم وبتعادلها (السموم بتخلي قنوات الصوديوم مفتوحة، فبيصير إطلاق كبير للكاتيكولامينات والأسيتيل كولين)؛ أفعل إشي لما ينعطى بكير.
ind: التسمم الجهازي بالعقرب: تعرّق زايد، استفراغ، سيلان لعاب، انتصاب مؤلم، تسرّع أو بطء قلب، ارتفاع ضغط، هياج; التسمم الشديد: وذمة رئوية، صدمة، التهاب عضلة القلب، تشنجات، غيبوبة (خصوصاً عند الأطفال)
dose: التسمم درجة II–III: 1–2 أمبولة (حسب النشرة) وريدي، مخففة بـ 50–100 مل محلول ملحي على 15–30 دقيقة، أو وريدي مباشر ببطء | الأطفال: نفس جرعة البالغين (مش حسب الوزن) | كرر بعد 1–2 ساعة إذا العلامات الجهازية مستمرة | ألم موضعي بس (درجة I): مسكن ومراقبة، وغالباً ما بيحتاج مضاد سم | مساعدات: برازوسين لارتفاع الضغط والعاصفة الذاتية؛ وعلاج داعم بالعناية للوذمة الرئوية
max: حسب الاستجابة السريرية (غالباً ≤3–4 أمبولات)
tox: تأق وداء المصل (مش سمية حسب الجرعة).
anti: أدرينالين عضلي للتأق؛ ومضاد هيستامين وكورتيزون لداء المصل.
ade: حرارة وقشعريرة; شرى وحكة; غثيان; صداع
sade: تأق; داء المصل (بعد 1–2 أسبوع); تشنج قصبي وهبوط ضغط
ci: ما في موانع مطلقة بالتسمم الشديد; مش لازم للألم الموضعي بس
prec: الأطفال وكبار السن: خطر تسمم شديد أعلى، راقب 6–12 ساعة على الأقل; تعرض سابق لمصل الخيل أو حساسية: خلي الأدرينالين جاهز; تجنّب الأفيونات والمهدئات اللي بتخبي العلامات العصبية (إلا إذا منبّب); لا تشق ولا تحط ثلج على اللدغة
preg: ينعطى إذا لزم (تسمم الأم خطر على الجنين). مسموح بالرضاعة.
mon: النبض، والضغط، وسرعة التنفس، والأكسجين، وعلامات الوذمة الرئوية، وتخطيط القلب والتروبونين (التهاب العضلة)، والسكر، والوعي
ix: ما في تداخلات مهمة; البرازوسين: بينعطى معه للعاصفة الذاتية
pearl: عند الأطفال الملدوغين من عقرب، الاستفراغ والتعرّق وسيلان اللعاب علامات مبكرة للتسمم الجهازي؛ تصرّف قبل ما تصير الوذمة الرئوية.

@tetanus-ig
frm: غلوبولين مناعي بشري ضد الكزاز، حقن 250 وحدة، 500 وحدة (Tetagam P، HyperTET، Igantet)
moa: أجسام مضادة IgG بشرية ضد سم الكزاز: بتعادل السم بالدم (غير المرتبط)، فبتعطي مناعة سلبية فورية لمدة 3–4 أسابيع؛ وما بتقدر تعكس السم اللي ارتبط بالأعصاب.
ind: الوقاية بعد الجروح المعرضة للكزاز عند المرضى اللي تطعيمهم مش مؤكد أو ناقص (أقل من 3 جرعات) أو مجهول، أو عندهم ضعف مناعة; علاج الكزاز السريري
dose: الوقاية: 250 وحدة عضلي (500 وحدة إذا الجرح ملوث كثير، أو أقدم من 24 ساعة، أو المريض وزنه فوق 90 كغ، أو عنده حروق) | ينعطى بمكان غير مكان مطعوم الكزاز، وبحقن منفصلة | علاج الكزاز: 3000–6000 وحدة عضلي (أو 5000–10,000 وحدة وريدي للمستحضرات المرخصة وريدي)، مع تنظيف الجرح وميترونيدازول وعلاج داعم بالعناية | وكمان ابدأ أو كمّل تطعيم الكزاز (الكزاز نفسه ما بيعطي مناعة)
max: حسب الاستطباب
tox: مش سام؛ فرط حساسية بس.
anti: أدرينالين للتأق.
ade: ألم وإيلام مكان الحقن; حرارة خفيفة; صداع; طفح
sade: تأق (نادر، نقص IgA); جلطات (الغلوبولين الوريدي، نادر)
ci: فرط الحساسية للغلوبولينات المناعية البشرية; الحقن العضلي بنقص الصفائح الشديد أو اضطرابات النزيف (اختار طريق ثاني إذا متوفر)
prec: نقص IgA مع أجسام مضادة لـ IgA; اللقاحات الحية (الحصبة الثلاثي، جدري الماء): أجّلها 3 شهور; الجروح البسيطة النظيفة عند المطعّمين بالكامل ما بتحتاجه
preg: ينعطى إذا لزم (بيمنع كزاز الأم والمولود). مسموح بالرضاعة.
mon: العناية بالجرح، وتسجيل وتكميل حالة التطعيم، وعلامات الكزاز (تشنج الفك، تقلصات)
ix: اللقاحات الحية المضعّفة (الحصبة الثلاثي، جدري الماء): استجابة أقل (أجّلها 3 شهور); مطعوم الكزاز: ينعطى بمكان منفصل، وما بيتداخل بشكل مهم
pearl: الغلوبولين المناعي بيحمي هلأ والمطعوم بيحمي بعدين؛ الجروح المعرضة للكزاز عند غير المطعّمين بدها الاثنين، بإيدين مختلفين.

@oxacillin
frm: بودرة للحقن 500 ملغ، 1 غرام، 2 غرام (Bactocill، Prostaphlin)
moa: بنسلين مقاوم للبنسليناز (مضاد للعنقوديات): سلسلته الجانبية الضخمة بتحميه من بيتا لاكتاماز العنقوديات؛ بيثبط تصنيع جدار الخلية (قاتل للبكتيريا)؛ فعال على العنقوديات الحساسة للميثيسيلين والعقديات، ومش على MRSA أو السالبة غرام.
ind: الالتهابات بالعنقوديات الذهبية المنتجة للبنسليناز والحساسة للميثيسيلين: تجرثم الدم والتهاب الشغاف; التهاب العظم والتهاب المفصل الإنتاني; التهابات الجلد والأنسجة الرخوة; ذات الرئة والتهاب السحايا بالعنقوديات الحساسة
dose: البالغين: 1–2 غرام وريدي كل 4–6 ساعات (التهاب الشغاف والسحايا: 2 غرام كل 4 ساعات) | الأطفال: 100–200 ملغ/كغ يومياً وريدي مقسومة كل 4–6 ساعات (أقصى 12 غرام يومياً) | حديثي الولادة: 25–50 ملغ/كغ كل 6–12 ساعة حسب العمر | ينعطى وريدي على 10 دقائق (مباشر) أو تسريب على 15–30 دقيقة | غالباً ما بيحتاج تعديل كلوي (طرح كبدي وكلوي)
max: 12 غرام يومياً
tox: تشنجات بالمستويات العالية كثير؛ التهاب كلية خلالي.
anti: لا يوجد ترياق. علاج داعم.
ade: التهاب الوريد مكان التسريب; طفح; إسهال; غثيان; حرارة
sade: سمية كبدية (ارتفاع الإنزيمات، أشيع من النافسيلين); نقص العدلات (كورسات أطول من أسبوعين); التهاب الكلية الخلالي الحاد; تأق; التهاب القولون بالمطثية العسيرة
ci: حساسية البنسلين
prec: حساسية السيفالوسبورينات (تفاعل متصالب); الكورسات الطويلة: صورة دم ووظائف كبد أسبوعياً; حديثي الولادة (طرح غير ناضج); حمل الصوديوم بفشل القلب
preg: مقبول (بنسلين). مسموح بالرضاعة.
mon: صورة الدم ووظائف الكبد أسبوعياً بالكورسات الطويلة، ووظائف الكلى، والطفح، والاستجابة السريرية وزراعات الدم
ix: البروبينيسيد: بيرتفع مستواه; الميثوتركسات: طرح أقل; الوارفارين: ممكن ينزّل الـ INR (النافسيلين أكثر); التتراسيكلينات: تضاد; الأمينوغليكوزيدات: تآزر (لا تخلطهم بنفس الكيس)
pearl: لتجرثم الدم بالعنقوديات الحساسة، البنسلين المضاد للعنقوديات متل الأوكساسيلين أحسن من الفانكومايسين؛ حوّل أول ما تطلع الحساسية.

@cyclopentolate
frm: قطرة عيون 0.5%، 1% (Cyclogyl، Mydrilate)؛ مركّب مع فينيليفرين لحديثي الولادة (Cyclomydril)
moa: مضاد مسكاريني: بيحجب العضلة العاصرة للقزحية والعضلة الهدبية، فبيصير توسع بؤبؤ وشلل التكيّف؛ بيبلّش خلال 30–60 دقيقة وبيطوّل لحد 24 ساعة.
ind: فحص النظر مع شلل التكيّف (خصوصاً الأطفال); فحص قاع العين مع توسيع البؤبؤ; التهاب العنبية والقزحية (تخفيف الألم ومنع الالتصاقات الخلفية)
dose: فحص النظر (البالغين): نقطة من 1%، وتتكرر بعد 5–10 دقائق إذا لزم؛ الفحص بعد 30–60 دقيقة | الأطفال: نقطة من 1% (0.5% للرضّع؛ والقزحية الغامقة ممكن تحتاج تكرار)، وتتكرر مرة بعد 5 دقائق | حديثي الولادة والرضّع أقل من 3 شهور: 0.5% أو المركّب سيكلوبنتولات 0.2%/فينيليفرين 1%، نقطة، أقصى جرعتين | التهاب العنبية: نقطة 0.5–1% مرتين لأربع مرات يومياً | اضغط على الزاوية الداخلية للعين 1–2 دقيقة بعد التقطير (بيقلل الامتصاص الجهازي)
max: الأطفال: 2–3 نقط بكل عين بالفحص؛ وتجنّب الجرعات المتكررة بالرضّع
tox: سمية مضادة للكولين جهازية (خصوصاً الأطفال): احمرار، حرارة، تسرّع قلب، ترنح، هلوسات، تشنجات.
anti: علاج داعم؛ وفيزوستيغمين بالسمية المركزية الشديدة (اختصاصي).
ade: لسعة عند التقطير; غباش بالنظر وحساسية للضو (ساعات لليوم); ارتفاع ضغط العين; تهيج موضعي
sade: زَرَق مغلق الزاوية حاد; سمية دماغية عند الأطفال: هلوسات، ترنح، توهان، تشنجات; عدم تحمّل الرضاعة والتهاب الأمعاء الناخر عند الخدّج; تسرّع قلب وحرارة
ci: الزَّرَق ضيق أو مغلق الزاوية (غير معالج); فرط الحساسية
prec: الرضّع والأطفال اللي عندهم متلازمة داون أو شلل دماغي أو إصابة دماغية: أحسس للتأثيرات الدماغية; الخدّج: وقّف الرضاعة 4 ساعات بعدها; كبار السن مع غرفة أمامية ضحلة; لا تسوق لحد ما يرجع النظر (جيب نظارة شمس)
preg: يُستعمل إذا لزم (امتصاص قليل مع الضغط على القناة الدمعية). مسموح بالرضاعة.
mon: ضغط العين بالعيون المعرضة، وسلوك ونبض الأطفال لمدة 30–60 دقيقة، والرضاعة عند الخدّج
ix: مضادات الكولين الثانية: تأثيرات جهازية إضافية; البيلوكاربين ومضيقات البؤبؤ: تأثيرات معاكسة; أقراص كلوريد البوتاسيوم: خطر هضمي نظري مع الامتصاص الجهازي
pearl: بعد قطرة السيكلوبنتولات، اضغط الزاوية الداخلية للعين 1–2 دقيقة؛ بتمنع الدوا ينزل على الأنف ويوصل لدماغ الطفل.
"""
