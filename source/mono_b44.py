# Batch 44 – oncology: gemcitabine, docetaxel, paclitaxel, carboplatin, oxaliplatin, capecitabine, fluorouracil, irinotecan, vincristine, bortezomib, imatinib, abiraterone, bicalutamide, exemestane, trastuzumab, bevacizumab, rituximab
EN = r"""
@gemcitabine
frm: Powder 200 mg, 1 g vials; solution 38 mg/mL and 100 mg/mL (Gemzar)
moa: Deoxycytidine analogue (prodrug) phosphorylated by deoxycytidine kinase: the diphosphate inhibits ribonucleotide reductase (↓ dNTP pool) and the triphosphate is incorporated into DNA → masked chain termination → apoptosis. S-phase specific; inactivated by cytidine deaminase. Potent radiosensitiser.
ind: Pancreatic cancer; Non-small-cell lung cancer, with cisplatin; Breast cancer, with paclitaxel; Ovarian cancer, with carboplatin; Bladder and biliary cancer
dose: Pancreas: 1,000 mg/m² IV over 30 minutes weekly for 7 weeks then a week off, then 3 weeks out of every 4 | Lung, with cisplatin: 1,250 mg/m² on days 1 and 8 every 21 days, or 1,000 mg/m² on days 1, 8 and 15 every 28 days | Breast: 1,250 mg/m² on days 1 and 8 every 21 days | Ovary: 1,000 mg/m² on days 1 and 8 every 21 days, with carboplatin AUC 4 on day 1 | Before each dose: adjust to neutrophils and platelets that day | Renal or hepatic impairment: with caution, no fixed dose
max: Do not run longer than 60 minutes or more often than weekly outside a protocol — toxicity rises
tox: Marrow suppression, numbness, severe rash.
anti: No antidote. Supportive care, blood counts, transfusion, G-CSF.
ade: Low blood counts; Nausea and vomiting; Flu-like fever on the day of the dose; Liver enzymes rise; Rash; Swelling; Protein or blood in urine
sade: Severe neutropenia and thrombocytopenia; Lung toxicity — pneumonitis, ARDS; Haemolytic uraemic syndrome; Capillary leak syndrome; Posterior reversible encephalopathy; Liver failure; Radiation recall
ci: Hypersensitivity; Breastfeeding
prec: Breathlessness that is new or worse — stop and image the chest; With radiotherapy — severe mucositis; Check the vial concentration, two solutions exist; Refrigerated solution may crystallise; Cytotoxic handling
preg: Avoid. Contraception: women for 6 months after the last dose, men for 3 months. Do not breastfeed during and for one week after.
mon: CBC before every dose, creatinine and liver function, breathing
ix: Radiotherapy — severe tissue toxicity; Warfarin — higher INR; Live vaccines — avoid; Cisplatin and carboplatin — deeper marrow suppression
pearl: Infusion rate is a toxicity determinant: beyond 60 minutes, or more often than weekly, intracellular triphosphate accumulation increases myelosuppression without added efficacy.

@docetaxel
frm: Concentrate 20 mg, 80 mg, 160 mg vials (Taxotere)
moa: Taxane: binds the β-tubulin subunit → promotes assembly and prevents depolymerisation of microtubules → arrest in G2/M and apoptosis. Higher affinity for β-tubulin than paclitaxel. Metabolised by CYP3A4 and excreted in bile, so hepatic impairment raises toxicity.
ind: Breast cancer; Non-small-cell lung cancer; Prostate cancer, with prednisone; Stomach cancer; Head and neck cancer
dose: Usual: 75 mg/m² IV over 1 hour every 3 weeks | Breast, single agent: 60–100 mg/m² every 3 weeks | Prevention of fluid retention: dexamethasone 8 mg twice daily for 3 days, starting the day before | Prostate (with prednisone): dexamethasone 8 mg at 12, 3 and 1 hours before | Bilirubin above normal, or ALT/AST >1.5× with ALP >2.5× normal: do not give | Severe neutropenia or skin reaction: lower the next dose
max: 100 mg/m² per cycle
tox: Marrow suppression, neuropathy, mucositis.
anti: No antidote. G-CSF and supportive care.
ade: Hair loss, sometimes permanent; Low white cells; Swelling and weight gain; Nail changes; Mouth sores; Diarrhoea; Numbness; Watery eyes; Tiredness
sade: Febrile neutropenia and death (boxed warning); Severe hypersensitivity in the first minutes; Severe fluid retention, pleural effusion; Neutropenic enterocolitis; Severe skin reactions; Cystoid macular oedema; Second cancers
ci: Neutrophils <1,500/mm³; Severe hypersensitivity to docetaxel or polysorbate 80; Severe hepatic impairment
prec: Do not confuse with paclitaxel — doses and rates differ; Check liver tests before every cycle; Contains alcohol — driving; Stop the infusion for severe reactions, never rechallenge; Use non-PVC sets
preg: Avoid. Contraception: women for 2 months after the last dose, men for 4 months. Do not breastfeed during and for one week after.
mon: CBC and liver function before each cycle, weight, signs of infection, first infusions closely
ix: Strong CYP3A4 inhibitors (ketoconazole, clarithromycin, ritonavir) — toxic levels; Rifampicin and phenytoin — lower level; Live vaccines — avoid; Anthracyclines — more marrow suppression
pearl: Verify dexamethasone premedication (8 mg twice daily for 3 days, starting the day before) before every infusion: it reduces fluid retention and hypersensitivity. Do not give if bilirubin is above ULN, or transaminases >1.5 × ULN with ALP >2.5 × ULN.

@paclitaxel
frm: Concentrate 6 mg/mL (Taxol); albumin-bound powder 100 mg (Abraxane) — not interchangeable
moa: Taxane: binds β-tubulin on the inner surface of the microtubule → stabilises the polymer against depolymerisation → abnormal mitotic spindle, arrest in G2/M and apoptosis. Metabolised by CYP2C8 (mainly) and CYP3A4. The polyoxyl castor oil vehicle accounts for most hypersensitivity reactions.
ind: Ovarian cancer; Breast cancer; Non-small-cell lung cancer; Kaposi sarcoma; Pancreatic cancer (albumin-bound, with gemcitabine)
dose: Every 3 weeks: 175 mg/m² IV over 3 hours | Weekly: 80 mg/m² IV over 1 hour | Ovary, 24-hour infusion: 135 mg/m² before cisplatin | Before it, conventional form: dexamethasone 20 mg (12 and 6 hours before by mouth, or IV 30 minutes before) + diphenhydramine 50 mg + H2 blocker | Hepatic impairment: lower the dose by bilirubin and enzymes | Albumin-bound: 260 mg/m² every 3 weeks, or 125 mg/m² on days 1, 8 and 15 every 28 days (pancreas)
max: Usually 175 mg/m² every 3 weeks
tox: Marrow suppression, neuropathy, mucositis.
anti: No antidote. Supportive care, G-CSF.
ade: Hair loss; Numbness and tingling; Muscle and joint pain 2–3 days after; Low blood counts; Nausea; Slow heart rate during infusion
sade: Anaphylaxis (boxed warning); Severe neutropenia; Severe neuropathy; Heart block; Tissue injury if it leaks; Pneumonitis
ci: Severe reaction to paclitaxel or to castor-oil polyoxyl (Cremophor); Neutrophils <1,500/mm³ in solid tumours, <1,000 in Kaposi sarcoma
prec: Non-PVC set with an in-line 0.22 micron filter; Watch the first 10–15 minutes at the bedside; Give before cisplatin or carboplatin; Never swap Taxol and Abraxane by name; Diabetes — neuropathy
preg: Avoid; contraception during treatment and for 6 months after (men 3 months). Do not breastfeed.
mon: CBC before each dose, vital signs in the first hour, neuropathy, liver function
ix: Cisplatin given first — more toxicity; Strong CYP2C8 and CYP3A4 inhibitors (gemfibrozil, ketoconazole) — higher level; Rifampicin and carbamazepine — lower level; Doxorubicin — higher doxorubicin level, give doxorubicin first; Live vaccines — avoid
pearl: Order to remember with a platinum: taxane first, platinum second. With doxorubicin it is the reverse: paclitaxel comes last.

@carboplatin
frm: Solution 10 mg/mL (50, 150, 450 mg vials) (Paraplatin)
moa: Platinum(II) compound with a cyclobutane-dicarboxylate leaving group: aquated more slowly than cisplatin, then forms the same intra- and interstrand DNA cross-links → inhibits replication and transcription → apoptosis. Cleared by glomerular filtration, so it is dosed by AUC (Calvert). Less nephro-, neuro- and ototoxic than cisplatin; myelosuppression (thrombocytopenia) is dose-limiting.
ind: Ovarian cancer; Lung cancer; Breast cancer, triple negative; Head and neck cancer; Bladder cancer when cisplatin is unsuitable
dose: Calvert formula: dose in mg = target AUC × (GFR + 25) | Combination, every 3 weeks: AUC 5–6 | Weekly with radiotherapy or paclitaxel: AUC 2 | By surface area, single agent: 360 mg/m² every 4 weeks | CrCl 41–59: 250 mg/m²; CrCl 16–40: 200 mg/m² when dosing by surface area | Infusion: 15–60 minutes, in dextrose 5% or saline
max: Cap GFR at 125 mL/min in the formula — so AUC 6 never exceeds 900 mg
tox: Severe marrow suppression, liver and kidney toxicity at high doses, hearing loss.
anti: No antidote. Transfusion, G-CSF, supportive care.
ade: Low platelets; Low white cells and anaemia; Nausea and vomiting; Tiredness; Low magnesium and sodium; Mild numbness
sade: Bleeding from thrombocytopenia (boxed warning); Anaphylaxis, mostly after the 6th dose or more (boxed warning); Severe infection; Hearing loss; Kidney injury; Haemolytic uraemic syndrome (rare)
ci: Severe allergy to platinum compounds; Severe marrow suppression; Significant bleeding
prec: The dose is in total mg, not mg/m² — read twice; Do not confuse with cisplatin; No aluminium needles or sets; Renal impairment — recalculate with every change in creatinine
preg: Avoid; contraception during treatment and for 6 months after (men 3 months). Do not breastfeed.
mon: CBC weekly (lowest platelets about day 21), creatinine before each cycle, electrolytes
ix: Aminoglycosides — kidneys and hearing; Phenytoin — lower level; Warfarin — higher INR; Paclitaxel — give paclitaxel first; Live vaccines — avoid
pearl: Do the sum yourself: AUC 5 with GFR 75 = 5 × 100 = 500 mg. A result above 900 mg is an alarm.

@oxaliplatin
frm: Solution 5 mg/mL (50, 100, 200 mg vials) (Eloxatin)
moa: Third-generation platinum with a 1,2-diaminocyclohexane (DACH) carrier: forms bulky DNA adducts that are poorly recognised by mismatch-repair proteins → inhibits DNA synthesis, active in cisplatin-resistant cells. Synergistic with fluorouracil (↓ thymidylate synthase expression). Acute cold-triggered neuropathy is attributed to altered voltage-gated Na⁺ channels in peripheral nerves.
ind: Colorectal cancer, advanced or after surgery; Stomach cancer; Pancreatic cancer (FOLFIRINOX)
dose: FOLFOX: 85 mg/m² IV over 2 hours every 2 weeks, with folinic acid then fluorouracil | CAPOX: 130 mg/m² IV over 2 hours every 3 weeks, with capecitabine | CrCl <30: 65 mg/m² | Lasting neuropathy grade 2: 65 mg/m² (advanced) or 75 mg/m² (after surgery) | Dilution: dextrose 5% only, never saline | After surgery: up to 12 cycles (6 months), 3 months for some patients
max: Nerve damage becomes common above about 800 mg/m² in total
tox: Marrow suppression, neuropathy, vomiting, breathing or throat spasm.
anti: No antidote. Supportive care.
ade: Tingling in hands, feet and mouth, brought on by cold; Nausea and vomiting; Diarrhoea; Low blood counts; Tiredness; Liver enzymes rise
sade: Anaphylaxis, at any cycle (boxed warning); Lasting sensory neuropathy; Throat spasm feeling; Lung fibrosis; QT prolongation; Rhabdomyolysis; Encephalopathy (PRES); Liver vein damage
ci: Allergy to platinum compounds; Breastfeeding; Neuropathy with loss of function before the first cycle (EU); Severe renal impairment (EU)
prec: No cold drinks, ice or cold air for 5 days after the dose; Flush the line with dextrose before and after; No alkaline drugs in the same line; Slow the infusion to 6 hours if throat spasm occurs; Low potassium or magnesium — correct first
preg: Avoid. Contraception: women for 9 months after the last dose, men for 6 months. Do not breastfeed during and for 3 months after.
mon: CBC, creatinine and liver function before each cycle, neuropathy, potassium and magnesium, ECG if at risk
ix: Chloride solutions and fluorouracil in the same line — incompatible; QT-prolonging drugs — arrhythmia; Nephrotoxic drugs — more toxicity; Warfarin — higher INR; Live vaccines — avoid
pearl: Never give ice chips to prevent mouth sores on an oxaliplatin day: cold sets off the throat spasm.

@capecitabine
frm: Tablets 150 mg, 500 mg (Xeloda)
moa: Oral fluoropyrimidine prodrug converted in three steps (carboxylesterase, cytidine deaminase, thymidine phosphorylase) to fluorouracil; thymidine phosphorylase activity is higher in tumour tissue → relative tumour selectivity. FdUMP inhibits thymidylate synthase and FUTP is incorporated into RNA. Degraded by DPD: deficiency causes severe toxicity.
ind: Colorectal cancer; Breast cancer; Stomach cancer; With radiotherapy in rectal cancer
dose: Single agent: 1,250 mg/m² twice daily for 14 days, then 7 days off | With oxaliplatin: 1,000 mg/m² twice daily for 14 days every 21 days | With radiotherapy: 825 mg/m² twice daily | CrCl 30–50: 75% of the dose | CrCl <30: avoid | Administration: within 30 minutes after breakfast and dinner, whole with water
max: 2,500 mg/m²/day
tox: Vomiting, diarrhoea, mouth sores, marrow suppression, bleeding.
anti: Uridine triacetate as early as possible, within 96 hours of the last dose.
ade: Hand-foot syndrome — redness, pain, peeling; Diarrhoea; Nausea; Mouth sores; Tiredness; High bilirubin
sade: Severe, even fatal, toxicity with DPD enzyme deficiency; Severe diarrhoea and dehydration; Heart — angina, infarction, arrhythmia; Kidney injury; Severe skin reactions; Low blood counts
ci: Hypersensitivity to capecitabine or fluorouracil; Complete DPD deficiency; Severe renal impairment (EU); With brivudine or within 4 weeks of it
prec: Test for DPD deficiency before starting where possible; Diarrhoea 4 or more extra times a day — stop and call; Heart disease; Tablets are not to be crushed; Elderly over 80
preg: Avoid. Contraception: women for 6 months after the last dose, men for 3 months. Do not breastfeed during and for one week after.
mon: CBC, creatinine, bilirubin each cycle, INR often with warfarin, hands and feet, diarrhoea
ix: Warfarin — serious bleeding, check INR closely; Phenytoin — toxic phenytoin level; Folinic and folic acid — more toxicity; Allopurinol — less effect; Antacids with aluminium or magnesium — separate by 2 hours; PPIs — possibly less effect
pearl: Two weeks on, one week off. Write the start and stop dates on the box: patients who miss the week off end up in hospital.

@fluorouracil
frm: Injection 50 mg/mL; cream 5% (Efudix)
moa: Pyrimidine antimetabolite: FdUMP forms a ternary complex with thymidylate synthase and 5,10-methylenetetrahydrofolate → ↓ dTMP → inhibition of DNA synthesis; FUTP and FdUTP are misincorporated into RNA and DNA. Mainly S-phase active. More than 80% is catabolised by dihydropyrimidine dehydrogenase (DPD).
ind: Colorectal cancer; Stomach, pancreatic and breast cancer; Head and neck cancer, with cisplatin; Actinic keratosis and superficial basal cell cancer (cream)
dose: FOLFOX or FOLFIRI: 400 mg/m² IV bolus, then 2,400–3,000 mg/m² over 46 hours, every 2 weeks | Head and neck: 1,000 mg/m² daily as a 4-day infusion every 3 weeks, by protocol | Actinic keratosis, cream: twice daily for 2–4 weeks | Superficial basal cell, cream: twice daily for 3–6 weeks | Partial DPD deficiency: start with half the dose or less
max: By protocol; check whether the dose is per day or for the whole infusion
tox: Severe diarrhoea, mouth sores, marrow suppression, confusion, heart events.
anti: Uridine triacetate as early as possible, within 96 hours of the end of the infusion.
ade: Mouth sores; Diarrhoea; Nausea; Low white cells; Hand-foot syndrome; Hair thinning; Darker veins and skin; Cream — redness, crusting and pain, expected
sade: Fatal toxicity with complete DPD deficiency (boxed warning); Angina, infarction, arrhythmia; High ammonia encephalopathy; Severe marrow suppression; Severe diarrhoea with dehydration
ci: Complete DPD deficiency; With brivudine or within 4 weeks of it; Severe marrow suppression or serious infection; Pregnancy (cream too); Hypersensitivity
prec: Test DPYD before the first dose unless treatment cannot wait (US label, 2025); Pump errors — a 46-hour dose over 4 hours has killed, double-check the rate in mL/hour; Chest pain — stop and do not restart; Avoid sun with the cream and wash hands after it; Keep the cream away from pets — deadly for dogs and cats; Mouth care from day one
preg: Contraindicated; contraception during treatment and for 3 months after. Do not breastfeed.
mon: CBC before each cycle, mouth, diarrhoea, ECG if chest pain, INR with warfarin
ix: Warfarin — bleeding; Phenytoin — toxic level; Folinic acid — stronger effect and more diarrhoea; Metronidazole and cimetidine — higher level; Live vaccines — avoid
pearl: Severe mucositis, diarrhoea and neutropenia early in the first cycle indicate DPD deficiency until proven otherwise: stop and give uridine triacetate within 96 hours of the last dose. DPYD testing before treatment is recommended in Europe.

@irinotecan
frm: Solution 20 mg/mL (40, 100 mg vials) (Campto, Camptosar)
moa: Camptothecin prodrug hydrolysed by carboxylesterases to SN-38, which stabilises the topoisomerase I–DNA cleavage complex → double-strand breaks when the replication fork collides → S-phase cytotoxicity. SN-38 is glucuronidated by UGT1A1 (the *28 variant increases neutropenia). The early cholinergic syndrome reflects acetylcholinesterase inhibition; late diarrhoea reflects SN-38 in the gut.
ind: Metastatic colorectal cancer; Pancreatic and stomach cancer (off-label or in combination); Small-cell lung cancer (some protocols)
dose: FOLFIRI: 180 mg/m² IV over 90 minutes every 2 weeks | Single agent: 350 mg/m² every 3 weeks, or 125 mg/m² weekly for 4 weeks out of 6 | UGT1A1*28 homozygous: start one level lower | Over 70 years, poor general state or previous pelvic radiotherapy: lower starting dose | Early diarrhoea or cramps: atropine 0.25–1 mg SC or IV | Late diarrhoea (after 24 hours): loperamide 4 mg at once, then 2 mg every 2 hours until 12 hours without diarrhoea
max: 350 mg/m² per dose
tox: Severe neutropenia and diarrhoea.
anti: No antidote. Fluids, loperamide, G-CSF, antibiotics if fever.
ade: Diarrhoea, early and late; Sweating, cramps and watering during the infusion; Nausea and vomiting; Low white cells; Hair loss; Tiredness
sade: Severe late diarrhoea with dehydration (boxed warning); Severe marrow suppression (boxed warning); Neutropenic sepsis; Interstitial lung disease; Blood clots; Anaphylaxis
ci: Hypersensitivity; Bilirubin >3 times normal (EU); Chronic inflammatory bowel disease or bowel obstruction (EU); With St John's wort (EU); Severe marrow failure
prec: The patient must have loperamide at home before the first dose; Do not give loperamide for more than 48 hours without a doctor; High bilirubin; No live vaccines; Lung disease or previous chest radiotherapy
preg: Avoid. Contraception: women for 6 months after the last dose, men for 3 months. Do not breastfeed during and for one week after.
mon: CBC before each dose, bilirubin, stools, hydration
ix: Strong CYP3A4 inhibitors — stop one week before; Phenytoin, carbamazepine, rifampicin, St John's wort — less effect, stop two weeks before; Atazanavir and gemfibrozil (UGT1A1) — toxicity; Laxatives — avoid; Neuromuscular blockers — interaction
pearl: Two diarrhoeas, two treatments: during the infusion it is cholinergic → atropine; two days later it is gut damage → high-dose loperamide.

@vincristine
frm: Injection 1 mg/mL (1 mg, 2 mg vials) (Oncovin)
moa: Vinca alkaloid: binds the vinca domain of β-tubulin → inhibits microtubule polymerisation → no functional mitotic spindle → metaphase arrest (M-phase specific) and apoptosis. Disruption of axonal microtubules explains the dose-limiting neurotoxicity. Metabolised by CYP3A4; excreted in bile.
ind: Acute lymphoblastic leukaemia; Hodgkin and non-Hodgkin lymphoma (CHOP); Wilms tumour, neuroblastoma, rhabdomyosarcoma
dose: Adults: 1.4 mg/m² IV once weekly or per cycle, usually capped at 2 mg | Children >10 kg: 1.5–2 mg/m² IV once weekly | Children ≤10 kg: 0.05 mg/kg once weekly | Bilirubin >3 mg/dL: 50% of the dose | Preparation: in a 25–50 mL minibag, not a syringe, over 5–10 minutes | Renal impairment: no change
max: 2 mg per dose
tox: Severe neuropathy, seizures, paralytic ileus, SIADH, marrow suppression.
anti: No proven antidote. Fluid restriction, anticonvulsant, enemas, folinic acid (limited evidence), exchange transfusion in children.
ade: Constipation; Numbness of fingers and toes; Loss of reflexes; Jaw pain; Hair loss; Foot drop
sade: Death if given into the spine; Tissue death if it leaks from the vein; Paralytic ileus; Seizures; Low sodium (SIADH); Vocal cord paralysis; Bronchospasm with mitomycin
ci: Intrathecal use — fatal; Demyelinating form of Charcot-Marie-Tooth disease; Radiotherapy to fields that include the liver
prec: Label every bag "for IV use only — fatal by other routes"; Keep away from the room where intrathecal drugs are given; Leak — stop, hyaluronidase and warm compress; Start a laxative with the first dose; Neuromuscular disease
preg: Avoid; contraception during treatment and for 6 months after (men 3 months). Do not breastfeed.
mon: Gait and reflexes, bowels, sodium, bilirubin, vein during the injection
ix: Itraconazole, voriconazole, posaconazole — severe neuropathy, avoid; Clarithromycin and ritonavir — higher level; Phenytoin — lower phenytoin and vincristine level; Asparaginase — give vincristine 12–24 hours before it; Mitomycin — bronchospasm
pearl: For intravenous use only; intrathecal administration is fatal. Dispense in a 50 mL minibag, never in a syringe (ISMP/WHO). Cap single doses at 2 mg.

@bortezomib
frm: Powder for injection 1 mg, 3.5 mg (Velcade)
moa: Dipeptidyl boronic acid: reversible inhibitor of the chymotrypsin-like activity (β5 subunit) of the 26S proteasome → accumulation of ubiquitinated proteins, including IκB → ↓ NF-κB signalling, endoplasmic-reticulum stress and apoptosis. Myeloma cells are especially sensitive because of their high immunoglobulin output.
ind: Multiple myeloma; Mantle cell lymphoma
dose: Usual: 1.3 mg/m² SC or IV on days 1, 4, 8 and 11 every 21 days | Weekly schedule: 1.3 mg/m² on days 1, 8, 15 and 22 every 28–35 days | Between doses: at least 72 hours | Moderate or severe hepatic impairment (bilirubin >1.5× normal): 0.7 mg/m² in the first cycle | Neuropathy: reduce to 1 or 0.7 mg/m², or stop, by grade | Renal impairment: no change, give after dialysis
max: 1.3 mg/m² per dose
tox: Sudden low blood pressure and thrombocytopenia — fatal at twice the dose.
anti: No antidote. Fluids, vasopressors, platelets.
ade: Peripheral neuropathy; Low platelets, in a cycle; Diarrhoea or constipation; Tiredness; Nausea; Low BP on standing; Redness at the injection site
sade: Severe painful neuropathy; Herpes zoster coming back; Heart failure; Acute lung disease; PRES; Tumour lysis syndrome; Liver failure; Thrombotic microangiopathy
ci: Hypersensitivity to bortezomib, boron or mannitol; Intrathecal use — fatal
prec: SC concentration is 2.5 mg/mL and IV is 1 mg/mL — label the syringe; Some ready-made solutions are for IV use only — read the leaflet; Prefer SC and weekly — less neuropathy; Give aciclovir to prevent zoster; Dehydration and BP drugs; Diabetes — glucose may change
preg: Avoid. Contraception: women for 7 months after the last dose, men for 4 months. Do not breastfeed during and for 2 months after.
mon: CBC before each dose, neuropathy, BP lying and standing, liver function, glucose
ix: Strong CYP3A4 inhibitors — higher level; Rifampicin and St John's wort — avoid; Green tea and high-dose vitamin C — may cancel its effect; Antihypertensives — low BP; Other neurotoxic drugs — neuropathy
pearl: Platelets fall and recover within each cycle. A count of 60,000 on day 11 that returns by day 21 is expected; numb painful feet are the reason to act.

@imatinib
frm: Tablets 100 mg, 400 mg (Glivec)
moa: Tyrosine kinase inhibitor: occupies the ATP-binding site and stabilises the inactive conformation of BCR-ABL; also inhibits KIT (CD117) and PDGFR → blocks proliferative signalling → apoptosis of Ph-positive leukaemic and GIST cells. CYP3A4 substrate and inhibitor.
ind: Chronic myeloid leukaemia (Ph+); Ph+ acute lymphoblastic leukaemia; Gastrointestinal stromal tumour (GIST, KIT positive); Dermatofibrosarcoma, some eosinophilic diseases
dose: CML, chronic phase: 400 mg once daily | CML, accelerated or blast phase, and Ph+ ALL: 600 mg once daily | GIST: 400 mg once daily (3 years after surgery if high risk) | Children, CML or Ph+ ALL: 340 mg/m² once daily, max 600 mg | Severe hepatic impairment: 25% less | CrCl 20–39: half the starting dose, max 400 mg; CrCl 40–59 — max 600 mg | Administration: with a meal and a large glass of water; may be dissolved in water or apple juice
max: 800 mg/day (400 mg twice daily)
tox: Vomiting, swelling, low blood counts, muscle cramps.
anti: No antidote. Supportive care.
ade: Swelling around the eyes and legs; Nausea; Muscle cramps; Diarrhoea; Rash; Tiredness; Low blood counts
sade: Severe fluid retention, pleural effusion; Liver injury; Heart failure; GI bleeding or perforation; Tumour lysis syndrome; Severe skin reactions; Hepatitis B reactivation; Slower growth in children
ci: Hypersensitivity
prec: Test for hepatitis B before starting; Weigh every day at the start; Heart disease; After thyroid removal — TSH rises; Driving; Do not stop without the haematologist
preg: Avoid; contraception during treatment and for 14 days after. Do not breastfeed during and for one month after.
mon: CBC weekly in the first month, liver function monthly, weight, BCR-ABL by PCR every 3 months, TSH if on levothyroxine
ix: Rifampicin, phenytoin, carbamazepine, St John's wort — less effect; Ketoconazole, clarithromycin, grapefruit — higher level; Warfarin — use heparin instead; Simvastatin and ciclosporin — their level rises; Levothyroxine — needs a higher dose; Paracetamol — limit high doses
pearl: Adherence below 90% markedly lowers the probability of a major molecular response in CML: check refill intervals at each visit and monitor BCR-ABL transcripts every 3 months.

@abiraterone
frm: Tablets 250 mg, 500 mg (Zytiga)
moa: Selective irreversible inhibitor of CYP17A1 (17α-hydroxylase and C17,20-lyase) → blocks androgen synthesis in testes, adrenals and tumour tissue. Lower cortisol raises ACTH → accumulation of mineralocorticoid precursors (hypertension, hypokalaemia, oedema), hence co-administration with prednisone or prednisolone. Food markedly increases exposure.
ind: Metastatic castration-resistant prostate cancer; Metastatic high-risk hormone-sensitive prostate cancer
dose: Usual: 1,000 mg once daily on an empty stomach — 2 hours after food and 1 hour before it | Castration-resistant: with prednisone 5 mg twice daily | Hormone-sensitive: with prednisone 5 mg once daily | Testosterone suppression: continue GnRH analogue unless testes were removed | Moderate hepatic impairment (Child-Pugh B): 250 mg once daily | Severe hepatic impairment: do not use | Renal impairment: no change
max: 1,000 mg/day
tox: Low potassium, arrhythmia, heart failure, liver injury.
anti: No antidote. Stop, monitor potassium, ECG and liver.
ade: High blood pressure; Low potassium; Swelling; Tiredness; Hot flushes; Joint pain; Liver enzymes rise
sade: Liver failure; Heart failure and arrhythmia; Adrenal insufficiency when prednisone stops or in stress; Fractures; Low blood sugar with pioglitazone or repaglinide; Muscle damage (rare)
ci: Pregnancy; Severe hepatic impairment (EU); With radium-223 plus prednisone (EU)
prec: Correct potassium and BP before starting; LVEF <50%, recent heart attack; Never stop prednisone suddenly; Women who are or may be pregnant use gloves to touch the tablets; Some brands are taken differently — read the leaflet
preg: Not for women — harms the fetus. Men: condom and another method during treatment and for 3 weeks after.
mon: ALT and AST every 2 weeks for 3 months then monthly; potassium, BP and swelling monthly; PSA; bone density
ix: Food — raises the level up to 10 times; Rifampicin, phenytoin, carbamazepine — avoid; CYP2D6 drugs such as metoprolol and codeine — level changes; Spironolactone — may stimulate the tumour; Pioglitazone and repaglinide — low glucose
pearl: The empty stomach is a safety rule, not a detail: a fatty meal can raise the level tenfold.

@bicalutamide
frm: Tablets 50 mg, 150 mg (Casodex)
moa: Non-steroidal antiandrogen: competitive antagonist at the androgen receptor (R-enantiomer active) → blocks receptor-mediated transcription and growth of prostate cancer cells. Does not suppress LH, so testosterone rises when used alone (aromatisation → gynaecomastia); combined with an LHRH agonist to cover the initial flare.
ind: Metastatic prostate cancer, with a GnRH analogue; Preventing testosterone flare at the start of a GnRH analogue; Locally advanced prostate cancer (150 mg, some countries)
dose: With a GnRH analogue: 50 mg once daily at the same time each day | Flare prevention: start at least 3 days before the first GnRH injection, for 3–4 weeks | Locally advanced, alone: 150 mg once daily | Renal impairment: no change | Moderate to severe hepatic impairment: with caution
max: 50 mg/day in combination; 150 mg/day alone
tox: Few symptoms; a dangerous single dose is not known.
anti: No antidote. Supportive care; not dialysable.
ade: Hot flushes; Breast enlargement and tenderness; Lower desire and erection problems; Tiredness; Constipation or diarrhoea; Swelling
sade: Liver injury, usually in the first 3–4 months; Interstitial lung disease (rare); Heart failure with a GnRH analogue; QT prolongation; Bone loss; Anaemia
ci: Women and children; Hypersensitivity; Previous liver injury from it
prec: Liver tests before and in the first 4 months; Diabetes — glucose may rise; Dark urine, yellow eyes or stomach pain — stop and check; Avoid strong sun; Lactose content
preg: Contraindicated in women. Men: contraception during treatment and for 130 days after.
mon: Liver function monthly for 4 months then regularly, PSA, glucose, bone density
ix: Warfarin — bleeding, check INR; Midazolam and other CYP3A4 drugs — higher level; Ciclosporin — monitor the level; QT-prolonging drugs — arrhythmia
pearl: PSA rising on it? Stopping bicalutamide alone lowers PSA in some men (antiandrogen withdrawal): the specialist tries this before changing the plan.

@exemestane
frm: Tablets 25 mg (Aromasin)
moa: Steroidal irreversible ("suicide") aromatase inactivator: androstenedione analogue that binds covalently to the active site of CYP19A1 → ↓ peripheral conversion of androgens to oestrogens (circulating oestrogen falls by 85–95% in postmenopausal women). No partial oestrogen-agonist activity. CYP3A4 substrate.
ind: Early breast cancer (ER+) after menopause, after 2–3 years of tamoxifen; Advanced breast cancer after menopause; Before menopause with ovarian suppression (guidelines)
dose: Adults: 25 mg once daily after a meal | Early cancer: continue to complete 5 years of hormone treatment | Advanced cancer: until it progresses | With strong CYP3A4 inducers: 50 mg once daily | Renal or hepatic impairment: no change
max: 25 mg/day (50 mg with strong inducers)
tox: Few symptoms; single doses up to 800 mg were tolerated.
anti: No antidote. Supportive care.
ade: Hot flushes; Joint and muscle pain; Tiredness; Insomnia; Headache; Sweating; Vaginal dryness
sade: Osteoporosis and fractures; Liver injury (rare); Heart events in some studies; Severe allergic reaction (rare); Carpal tunnel syndrome
ci: Women before menopause without ovarian suppression; Pregnancy and breastfeeding; Hypersensitivity
prec: Bone density before starting; Vitamin D and calcium — correct before treatment; Not with oestrogen, including vaginal forms unless the oncologist agrees; Confirm menopause by hormones if in doubt
preg: Contraindicated; contraception for one month after the last dose if pregnancy is possible. Do not breastfeed during and for one month after.
mon: Bone density every 1–2 years, vitamin D, lipids, joint pain
ix: Rifampicin, phenytoin, carbamazepine, St John's wort — less effect; Oestrogens — cancel its effect; Tamoxifen — do not combine
pearl: Joint pain is the main reason women stop. Walking and strength exercise help, and switching to another aromatase inhibitor often works.

@trastuzumab
frm: Powder for infusion 150 mg, 420–440 mg (Herceptin and biosimilars); SC injection 600 mg/5 mL
moa: Humanised IgG1 monoclonal antibody against extracellular domain IV of HER2 (ErbB2) → inhibits ligand-independent HER2 dimerisation and PI3K/AKT signalling, prevents shedding of the extracellular domain and triggers antibody-dependent cellular cytotoxicity (ADCC). HER2 also supports cardiomyocyte survival, which explains the cardiotoxicity.
ind: Breast cancer, HER2 positive, early or metastatic; Stomach cancer, HER2 positive, metastatic
dose: Every 3 weeks, IV: 8 mg/kg over 90 minutes first, then 6 mg/kg over 30–90 minutes | Weekly, IV: 4 mg/kg over 90 minutes first, then 2 mg/kg over 30 minutes | SC: 600 mg fixed dose in the thigh over 2–5 minutes every 3 weeks | Early breast cancer: total one year | Dose late by more than 1 week: give the loading dose again | Dilution: saline only, never dextrose
max: 8 mg/kg (loading dose)
tox: Limited experience; heart effects are the concern.
anti: No antidote. Supportive care.
ade: Fever and chills with the first dose; Headache; Diarrhoea; Nausea; Tiredness; Rash; Low blood counts with chemotherapy
sade: Heart failure and falling LVEF (boxed warning); Severe infusion reactions and lung toxicity (boxed warning); Harm to the fetus — low amniotic fluid (boxed warning); Worse neutropenia with chemotherapy
ci: Severe breathlessness at rest from advanced cancer (EU); Hypersensitivity to trastuzumab or hamster proteins
prec: Never confuse with trastuzumab emtansine (Kadcyla) or deruxtecan (Enhertu) — write the full name and brand; Echo before starting; LVEF drop of 16 points, or 10 points below normal — hold for 4 weeks; Avoid giving together with an anthracycline; Hypertension, coronary disease, elderly
preg: Avoid. Contraception during treatment and for 7 months after the last dose. Breastfeeding: avoid, also for 7 months after.
mon: LVEF before, every 3 months during, and every 6 months for 2 years after; symptoms during the first infusion
ix: Doxorubicin and epirubicin — heart failure, avoid together and for 7 months after; Taxanes — higher level, used together under monitoring; Other cardiotoxic drugs — caution
pearl: Trastuzumab cardiomyopathy (type II) is usually reversible on interruption, unlike anthracycline cardiotoxicity (type I, cumulative dose). Measure LVEF at baseline and every 3 months; hold for a ≥16-point fall, or ≥10 points to below normal.

@bevacizumab
frm: Concentrate 25 mg/mL (100 mg/4 mL, 400 mg/16 mL) (Avastin and biosimilars)
moa: Humanised IgG1 monoclonal antibody that neutralises circulating VEGF-A → prevents activation of VEGFR-1 and VEGFR-2 on endothelium → ↓ tumour angiogenesis and vascular permeability, and better delivery of chemotherapy. VEGF blockade also explains hypertension, proteinuria, bleeding, thrombosis and impaired wound healing.
ind: Metastatic colorectal cancer; Non-small-cell lung cancer, non-squamous; Ovarian and cervical cancer; Glioblastoma, kidney and liver cancer; Wet macular degeneration (injection into the eye, off-label)
dose: Colorectal: 5 mg/kg every 2 weeks or 7.5 mg/kg every 3 weeks (10 mg/kg every 2 weeks with FOLFOX4) | Lung, ovary, cervix, liver: 15 mg/kg every 3 weeks | Platinum-resistant ovary: 10 mg/kg every 2 weeks with weekly paclitaxel, topotecan or liposomal doxorubicin | Glioblastoma, kidney: 10 mg/kg every 2 weeks | Infusion: first 90 minutes, second 60, then 30 | Surgery: stop at least 28 days before, restart at least 28 days after and when the wound has healed | Eye: 1.25 mg in 0.05 mL monthly (specialist)
max: 15 mg/kg every 3 weeks
tox: Severe headache at very high doses.
anti: No antidote. Supportive care.
ade: High blood pressure; Protein in urine; Nosebleeds; Headache; Tiredness; Dry skin; Hoarse voice
sade: Bowel perforation and fistula; Wounds that do not heal; Severe bleeding, including from the lung; Heart attack, stroke, blood clots; PRES; Nephrotic syndrome; Ovarian failure
ci: None on the US label; Hypersensitivity (EU); Pregnancy (EU)
prec: Coughing up blood recently — do not give; Protein in urine 2 g or more in 24 hours — hold; BP above 160/100 — treat first; Dental extraction — jaw osteonecrosis, especially with bisphosphonates; Saline only, never dextrose
preg: Avoid. Contraception during treatment and for 6 months after. Do not breastfeed during and for 6 months after.
mon: BP every 2–3 weeks, urine protein before each dose, bleeding, wounds, stomach pain
ix: Sunitinib — microangiopathic anaemia, avoid; Anthracyclines — heart failure; Anticoagulants — bleeding; Bisphosphonates and denosumab — jaw osteonecrosis
pearl: Acute abdominal pain warrants immediate imaging for gastrointestinal perforation. Withhold for at least 28 days before and after major surgery and until the wound has healed.

@rituximab
frm: Concentrate 10 mg/mL (100 mg/10 mL, 500 mg/50 mL) (MabThera and biosimilars); SC 1,400 mg
moa: Chimeric IgG1 monoclonal antibody against CD20 on pre-B and mature B lymphocytes → depletion by complement-dependent cytotoxicity, ADCC and apoptosis; B cells recover after 6–12 months. Stem cells and plasma cells lack CD20, so immunoglobulin levels are largely preserved at first.
ind: B-cell non-Hodgkin lymphoma; Chronic lymphocytic leukaemia; Rheumatoid arthritis after a TNF blocker fails; Vasculitis with ANCA; Pemphigus vulgaris
dose: Lymphoma: 375 mg/m² IV once per chemotherapy cycle, or weekly for 4 weeks alone | CLL: 375 mg/m² in cycle 1, then 500 mg/m² in cycles 2–6, every 28 days | Rheumatoid arthritis: 1,000 mg IV, repeat after 2 weeks, with methotrexate; next course after 24 weeks (not before 16) | Vasculitis: 375 mg/m² weekly for 4 weeks | Pemphigus vulgaris: 1,000 mg, repeat after 2 weeks, with a steroid that is reduced slowly; then 500 mg every 6 months | Before each dose: paracetamol and antihistamine; add methylprednisolone 100 mg IV in arthritis | First infusion: start 50 mg/hour, raise by 50 every 30 minutes, max 400 mg/hour
max: 400 mg/hour infusion rate
tox: No specific signs known.
anti: No antidote. Stop the infusion, supportive care.
ade: Fever, chills and shivering with the first infusion; Low white cells; Infections; Tiredness; Itching and rash; Low BP during infusion
sade: Severe infusion reaction, within 24 hours (boxed warning); Hepatitis B reactivation with liver failure (boxed warning); Progressive multifocal leukoencephalopathy (boxed warning); Severe skin reactions (boxed warning); Tumour lysis syndrome; Late neutropenia; Low antibodies
ci: Active severe infection; Hypersensitivity to rituximab or mouse proteins; Severe immune deficiency (EU); Severe heart failure when used for non-cancer diseases (EU)
prec: HBsAg and anti-HBc in every patient before the first dose; Hold BP tablets for 12 hours before the infusion; Give vaccines at least 4 weeks before; High tumour load — prevent tumour lysis; Do not swap IV and SC products
preg: Avoid. Contraception during treatment and for 12 months after. Do not breastfeed during and for 6 months after.
mon: Vital signs during the infusion, CBC, hepatitis B during and for 12 months after, antibodies, new neurological signs
ix: Live vaccines — avoid; Other vaccines — weak response; Cisplatin — kidney failure in high tumour load; Antihypertensives — low BP; Other immunosuppressants — infections
pearl: Positive anti-HBc alone is enough to need antiviral prevention: hepatitis B has come back up to 2 years after the last dose.
"""
AR = r"""
@gemcitabine
frm: بودرة فيال 200 ملغ، 1 غ؛ محلول 38 ملغ/مل و100 ملغ/مل (Gemzar)
moa: مشابه للديوكسي سيتيدين (دواء أولي) بيفسفره إنزيم deoxycytidine kinase: ثنائي الفوسفات بيثبط ribonucleotide reductase (فبيقل مخزون dNTP)، وثلاثي الفوسفات بيندمج بالـ DNA وبينهي السلسلة (masked chain termination)، فبتصير استماتة. نوعي لطور S؛ بيعطّله cytidine deaminase. محسّس قوي للأشعة.
ind: سرطان البنكرياس; سرطان الرئة غير صغير الخلايا مع سيسبلاتين; سرطان الثدي مع باكليتاكسيل; سرطان المبيض مع كاربوبلاتين; سرطان المثانة والقنوات الصفراوية
dose: البنكرياس: 1,000 ملغ/م² وريدي على 30 دقيقة كل أسبوع لـ 7 أسابيع وبعدها أسبوع راحة، بعدين 3 أسابيع من كل 4 | الرئة مع سيسبلاتين: 1,250 ملغ/م² يوم 1 و8 كل 21 يوم، أو 1,000 ملغ/م² يوم 1 و8 و15 كل 28 يوم | الثدي: 1,250 ملغ/م² يوم 1 و8 كل 21 يوم | المبيض: 1,000 ملغ/م² يوم 1 و8 كل 21 يوم، مع كاربوبلاتين AUC 4 يوم 1 | قبل كل جرعة: عدّل حسب العدلات والصفائح بنفس اليوم | قصور كلوي أو كبدي: بحذر، وما في جرعة محددة
max: لا تعطيه على أكثر من 60 دقيقة أو أكثر من مرة بالأسبوع برا البروتوكول: السمية بتزيد
tox: تثبيط نقي العظم، تنميل، طفح شديد.
anti: لا يوجد ترياق. علاج داعم، تعداد دم، نقل دم، G-CSF.
ade: نزول تعداد الدم; غثيان واستفراغ; حرارة متل الرشح بيوم الجرعة; ارتفاع إنزيمات الكبد; طفح; تورم; بروتين أو دم بالبول
sade: نزول شديد بالعدلات والصفائح; سمية رئة: التهاب رئوي و ARDS; متلازمة انحلال الدم اليوريمية; متلازمة تسرب الشعيرات; اعتلال الدماغ الخلفي (PRES); فشل كبد; رجوع تفاعل الأشعة على الجلد
ci: فرط الحساسية; الرضاعة
prec: ضيق نفس جديد أو زاد: وقّفه وصوّر الصدر; مع الأشعة: تقرحات شديدة; شوف تركيز الفيال، في محلولين مختلفين; المحلول المخفف بالثلاجة ممكن يتبلور; تعامل معه كسام للخلايا
preg: تجنّبه. منع حمل: النساء 6 شهور بعد آخر جرعة، والرجال 3 شهور. لا رضاعة وقت العلاج ولأسبوع بعده.
mon: CBC قبل كل جرعة، الكرياتينين ووظائف الكبد، التنفس
ix: الأشعة: سمية شديدة للأنسجة; الوارفارين: INR أعلى; اللقاحات الحية: تجنّبها; السيسبلاتين والكاربوبلاتين: تثبيط نقي عظم أعمق
pearl: سرعة التسريب بتحدد السمّية: أكثر من 60 دقيقة، أو أكثر من مرة بالأسبوع، بيتراكم ثلاثي الفوسفات داخل الخلية وبيزيد تثبيط النقي بدون زيادة بالفعالية.

@docetaxel
frm: مركز فيال 20 ملغ، 80 ملغ، 160 ملغ (Taxotere)
moa: تاكسان: بيرتبط بالوحدة β-توبيولين، فبيعزز تجمّع الأنيبيبات الدقيقة وبيمنع تفككها، فبيوقف الانقسام عند G2/M وبيحرّض الاستماتة. ألفته لـ β-توبيولين أعلى من الباكليتاكسيل. بيتأيض بـ CYP3A4 وبينطرح بالصفراء، فالقصور الكبدي بيزيد سمّيته.
ind: سرطان الثدي; سرطان الرئة غير صغير الخلايا; سرطان البروستات مع بريدنيزون; سرطان المعدة; سرطان الراس والرقبة
dose: المعتاد: 75 ملغ/م² وريدي على ساعة كل 3 أسابيع | الثدي، لحاله: 60–100 ملغ/م² كل 3 أسابيع | منع احتباس السوائل: ديكساميثازون 8 ملغ مرتين يومياً لـ 3 أيام، وابدأ قبل بيوم | البروستات (مع بريدنيزون): ديكساميثازون 8 ملغ قبل بـ 12 و3 وساعة وحدة | بيليروبين فوق الطبيعي، أو ALT/AST >1.5× مع ALP >2.5× الطبيعي: لا تعطيه | نزول عدلات شديد أو تفاعل جلد: نزّل الجرعة الجاي
max: 100 ملغ/م² بالدورة
tox: تثبيط نقي العظم، اعتلال أعصاب، تقرح أغشية.
anti: لا يوجد ترياق. G-CSF وعلاج داعم.
ade: تساقط شعر، وأحياناً دائم; نزول كريات الدم البيضا; تورم وزيادة وزن; تغير الأظافر; تقرحات فم; إسهال; تنميل; دموع كثيرة; تعب
sade: حرارة مع نزول عدلات ووفاة (تحذير صندوقي); حساسية شديدة بأول دقايق; احتباس سوائل شديد وانصباب جنبي; التهاب أمعاء مع نزول العدلات; تفاعلات جلد شديدة; وذمة البقعة الصفرا; سرطانات ثانوية
ci: عدلات <1,500/مم³; حساسية شديدة من الدوسيتاكسيل أو polysorbate 80; قصور كبدي شديد
prec: لا تخلطه مع الباكليتاكسيل: الجرعات والسرعة مختلفة; افحص الكبد قبل كل دورة; فيه كحول: السواقة; وقّف التسريب مع التفاعل الشديد ولا ترجع تعطيه أبداً; استعمل أجهزة بدون PVC
preg: تجنّبه. منع حمل: النساء شهرين بعد آخر جرعة، والرجال 4 شهور. لا رضاعة وقت العلاج ولأسبوع بعده.
mon: CBC ووظائف الكبد قبل كل دورة، الوزن، علامات العدوى، ومراقبة قريبة لأول تسريبات
ix: مثبطات CYP3A4 القوية (كيتوكونازول، كلاريثروميسين، ريتونافير): مستوى سام; الريفامبيسين والفينيتوين: مستوى أقل; اللقاحات الحية: تجنّبها; الأنثراسيكلينات: تثبيط نقي عظم أكثر
pearl: تأكد من تحضير الديكساميثازون (8 ملغ مرتين يومياً 3 أيام، بداية من اليوم السابق) قبل كل تسريب: بيقلل احتباس السوائل وفرط الحساسية. ما بينعطى إذا البيليروبين فوق الحد الطبيعي، أو الترانساميناز أكثر من 1.5 ضعف مع ALP أكثر من 2.5 ضعف.

@paclitaxel
frm: مركز 6 ملغ/مل (Taxol)؛ بودرة مرتبطة بالألبومين 100 ملغ (Abraxane)، وما بيتبدلوا ببعض
moa: تاكسان: بيرتبط بـ β-توبيولين على السطح الداخلي للأنيبيب الدقيق وبيثبّته ضد التفكك، فبيصير مغزل انقسامي غير طبيعي وتوقف عند G2/M واستماتة. بيتأيض بـ CYP2C8 (أساساً) وCYP3A4. الحامل polyoxyl castor oil مسؤول عن أغلب تفاعلات فرط الحساسية.
ind: سرطان المبيض; سرطان الثدي; سرطان الرئة غير صغير الخلايا; ساركوما كابوزي; سرطان البنكرياس (المرتبط بالألبومين مع جيمسيتابين)
dose: كل 3 أسابيع: 175 ملغ/م² وريدي على 3 ساعات | أسبوعي: 80 ملغ/م² وريدي على ساعة | المبيض، تسريب 24 ساعة: 135 ملغ/م² قبل السيسبلاتين | قبله، للشكل العادي: ديكساميثازون 20 ملغ (قبل بـ 12 و6 ساعات فموي، أو وريدي قبل بـ 30 دقيقة) + دايفنهيدرامين 50 ملغ + حاصر H2 | قصور كبدي: نزّل الجرعة حسب البيليروبين والإنزيمات | المرتبط بالألبومين: 260 ملغ/م² كل 3 أسابيع، أو 125 ملغ/م² يوم 1 و8 و15 كل 28 يوم (البنكرياس)
max: عادة 175 ملغ/م² كل 3 أسابيع
tox: تثبيط نقي العظم، اعتلال أعصاب، تقرح أغشية.
anti: لا يوجد ترياق. علاج داعم، G-CSF.
ade: تساقط شعر; تنميل ووخز; ألم عضل ومفاصل بعد 2–3 أيام; نزول تعداد الدم; غثيان; بطء قلب وقت التسريب
sade: صدمة تحسسية (تحذير صندوقي); نزول عدلات شديد; اعتلال أعصاب شديد; حصار قلب; أذية أنسجة إذا تسرب; التهاب رئوي
ci: تفاعل شديد من الباكليتاكسيل أو من زيت الخروع polyoxyl (Cremophor); عدلات <1,500/مم³ بالأورام الصلبة، و<1,000 بساركوما كابوزي
prec: جهاز بدون PVC مع فلتر 0.22 ميكرون على الخط; ضل جنب المريض أول 10–15 دقيقة; اعطيه قبل السيسبلاتين أو الكاربوبلاتين; لا تبدّل Taxol و Abraxane لأنه الاسم متشابه; السكري: اعتلال أعصاب
preg: تجنّبه؛ ومنع حمل وقت العلاج و6 شهور بعده (الرجال 3 شهور). لا رضاعة.
mon: CBC قبل كل جرعة، العلامات الحيوية بأول ساعة، اعتلال الأعصاب، وظائف الكبد
ix: السيسبلاتين إذا انعطى أول: سمية أكثر; مثبطات CYP2C8 و CYP3A4 القوية (جيمفبروزيل، كيتوكونازول): مستوى أعلى; الريفامبيسين والكاربامازيبين: مستوى أقل; الدوكسوروبيسين: مستواه بيرتفع، فاعطي الدوكسوروبيسين أول; اللقاحات الحية: تجنّبها
pearl: الترتيب مع البلاتين: التاكسان أول والبلاتين ثاني. ومع الدوكسوروبيسين بالعكس: الباكليتاكسيل آخر إشي.

@carboplatin
frm: محلول 10 ملغ/مل (فيال 50، 150، 450 ملغ) (Paraplatin)
moa: مركب بلاتين ثنائي بمجموعة مغادرة cyclobutane-dicarboxylate: تنشيطه بالماء أبطأ من السيسبلاتين، وبعدها بيعمل نفس الروابط المتصالبة ضمن سلسلة DNA وبين السلسلتين، فبيثبط التضاعف والنسخ وبيحرّض الاستماتة. تصفيته بالترشيح الكبيبي، فجرعته حسب AUC (معادلة Calvert). سمّيته الكلوية والعصبية والسمعية أقل من السيسبلاتين؛ والسمّية المحددة للجرعة تثبيط النقي (نقص الصفيحات).
ind: سرطان المبيض; سرطان الرئة; سرطان الثدي ثلاثي السلبية; سرطان الراس والرقبة; سرطان المثانة إذا السيسبلاتين ما بيناسب
dose: معادلة Calvert: الجرعة بالملغ = AUC المطلوب × (GFR + 25) | مع أدوية ثانية، كل 3 أسابيع: AUC 5–6 | أسبوعي مع الأشعة أو الباكليتاكسيل: AUC 2 | حسب مساحة الجسم، لحاله: 360 ملغ/م² كل 4 أسابيع | تصفية 41–59: 250 ملغ/م²؛ وتصفية 16–40: 200 ملغ/م² إذا بتحسب على مساحة الجسم | التسريب: 15–60 دقيقة، بدكستروز 5% أو محلول ملحي
max: حط GFR لحد 125 مل/دقيقة بالمعادلة، يعني AUC 6 ما بيتعدى 900 ملغ
tox: تثبيط نقي عظم شديد، سمية كبد وكلى بالجرعات العالية، ضعف سمع.
anti: لا يوجد ترياق. نقل دم، G-CSF، علاج داعم.
ade: نزول الصفائح; نزول كريات الدم البيضا وفقر دم; غثيان واستفراغ; تعب; نزول المغنيسيوم والصوديوم; تنميل خفيف
sade: نزيف من نزول الصفائح (تحذير صندوقي); صدمة تحسسية، أغلبها بعد الجرعة السادسة أو أكثر (تحذير صندوقي); عدوى شديدة; ضعف سمع; أذية كلى; متلازمة انحلال الدم اليوريمية (نادر)
ci: حساسية شديدة من مركبات البلاتين; تثبيط نقي عظم شديد; نزيف واضح
prec: الجرعة بالملغ كاملة مش ملغ/م²: اقرأها مرتين; لا تخلطه مع السيسبلاتين; بدون إبر أو أجهزة فيها ألمنيوم; القصور الكلوي: احسب من جديد مع كل تغير بالكرياتينين
preg: تجنّبه؛ ومنع حمل وقت العلاج و6 شهور بعده (الرجال 3 شهور). لا رضاعة.
mon: CBC كل أسبوع (أقل صفائح حوالي يوم 21)، الكرياتينين قبل كل دورة، الأملاح
ix: الأمينوغليكوزيدات: الكلى والسمع; الفينيتوين: مستواه بينزل; الوارفارين: INR أعلى; الباكليتاكسيل: اعطي الباكليتاكسيل أول; اللقاحات الحية: تجنّبها
pearl: احسبها بإيدك: AUC 5 مع GFR 75 = 5 × 100 = 500 ملغ. وأي نتيجة فوق 900 ملغ جرس إنذار.

@oxaliplatin
frm: محلول 5 ملغ/مل (فيال 50، 100، 200 ملغ) (Eloxatin)
moa: بلاتين من الجيل الثالث بحامل 1,2-diaminocyclohexane (DACH): بيكوّن نواتج DNA ضخمة ما بتتعرف عليها بروتينات mismatch repair منيح، فبيثبط تصنيع DNA وبيضل فعال بخلايا مقاومة للسيسبلاتين. تآزر مع الفلورويوراسيل (بيقلل thymidylate synthase). الاعتلال العصبي الحاد المحرّض بالبرد بيُعزى لتغير قنوات Na⁺ بالأعصاب الطرفية.
ind: سرطان القولون والمستقيم، متقدم أو بعد العملية; سرطان المعدة; سرطان البنكرياس (FOLFIRINOX)
dose: FOLFOX: 85 ملغ/م² وريدي على ساعتين كل أسبوعين، مع حمض الفولينيك بعدين فلورويوراسيل | CAPOX: 130 ملغ/م² وريدي على ساعتين كل 3 أسابيع، مع كابسيتابين | تصفية <30: 65 ملغ/م² | اعتلال أعصاب مستمر درجة 2: 65 ملغ/م² (متقدم) أو 75 ملغ/م² (بعد العملية) | التخفيف: دكستروز 5% بس، وممنوع محلول ملحي | بعد العملية: لحد 12 دورة (6 شهور)، و3 شهور لبعض المرضى
max: أذية الأعصاب بتصير شائعة فوق حوالي 800 ملغ/م² بالمجموع
tox: تثبيط نقي العظم، اعتلال أعصاب، استفراغ، تشنج حلق أو صعوبة نفس.
anti: لا يوجد ترياق. علاج داعم.
ade: وخز بالإيدين والرجلين والفم بيزيد مع البرد; غثيان واستفراغ; إسهال; نزول تعداد الدم; تعب; ارتفاع إنزيمات الكبد
sade: صدمة تحسسية بأي دورة (تحذير صندوقي); اعتلال أعصاب حسي دائم; إحساس بتشنج الحلق; تليف رئة; تطويل QT; انحلال عضلات; اعتلال دماغ (PRES); أذية أوردة الكبد
ci: حساسية من مركبات البلاتين; الرضاعة; اعتلال أعصاب مع فقدان وظيفة قبل أول دورة (أوروبا); قصور كلوي شديد (أوروبا)
prec: بدون مشروبات باردة أو ثلج أو هوا بارد 5 أيام بعد الجرعة; اغسل الخط بدكستروز قبل وبعد; بدون أدوية قلوية بنفس الخط; بطّئ التسريب لـ 6 ساعات إذا صار تشنج حلق; نقص بوتاسيوم أو مغنيسيوم: صلّحه أول
preg: تجنّبه. منع حمل: النساء 9 شهور بعد آخر جرعة، والرجال 6 شهور. لا رضاعة وقت العلاج ولـ 3 شهور بعده.
mon: CBC والكرياتينين ووظائف الكبد قبل كل دورة، اعتلال الأعصاب، البوتاسيوم والمغنيسيوم، تخطيط قلب إذا في خطر
ix: المحاليل اللي فيها كلوريد والفلورويوراسيل بنفس الخط: ما بينخلطوا; أدوية بتطوّل QT: اضطراب نظم; أدوية سامة للكلى: سمية أكثر; الوارفارين: INR أعلى; اللقاحات الحية: تجنّبها
pearl: بيوم الأوكساليبلاتين ممنوع تعطي ثلج لمنع تقرح الفم: البرد بيشعّل تشنج الحلق.

@capecitabine
frm: أقراص 150 ملغ، 500 ملغ (Xeloda)
moa: دواء أولي فموي من الفلوروبيريميدينات بيتحول بثلاث خطوات (carboxylesterase ثم cytidine deaminase ثم thymidine phosphorylase) لفلورويوراسيل؛ وفعالية الإنزيم الأخير أعلى بنسيج الورم، فإله انتقائية نسبية. FdUMP بيثبط thymidylate synthase وFUTP بيندمج بالـ RNA. بيتحلل بإنزيم DPD، ونقصه بيعمل سمّية شديدة.
ind: سرطان القولون والمستقيم; سرطان الثدي; سرطان المعدة; مع الأشعة بسرطان المستقيم
dose: لحاله: 1,250 ملغ/م² مرتين يومياً لـ 14 يوم، بعدين 7 أيام راحة | مع أوكساليبلاتين: 1,000 ملغ/م² مرتين يومياً لـ 14 يوم كل 21 يوم | مع الأشعة: 825 ملغ/م² مرتين يومياً | تصفية 30–50: 75% من الجرعة | تصفية <30: تجنّبه | طريقة الأخذ: خلال 30 دقيقة بعد الفطور والعشا، حبة كاملة مع مي
max: 2,500 ملغ/م² يومياً
tox: استفراغ، إسهال، تقرح فم، تثبيط نقي العظم، نزيف.
anti: يوريدين تراي أسيتات بأسرع وقت، خلال 96 ساعة من آخر جرعة.
ade: متلازمة اليد والقدم: احمرار وألم وتقشر; إسهال; غثيان; تقرح فم; تعب; ارتفاع البيليروبين
sade: سمية شديدة وممكن قاتلة مع نقص إنزيم DPD; إسهال شديد وجفاف; القلب: ذبحة واحتشاء واضطراب نظم; أذية كلى; تفاعلات جلد شديدة; نزول تعداد الدم
ci: حساسية من الكابسيتابين أو الفلورويوراسيل; نقص DPD كامل; قصور كلوي شديد (أوروبا); مع البريفودين أو خلال 4 أسابيع منه
prec: افحص نقص DPD قبل ما تبدأ إذا متوفر; إسهال 4 مرات أو أكثر زيادة عن العادي باليوم: وقّفه واتصل; مرض القلب; لا تطحن الأقراص; كبار السن فوق 80
preg: تجنّبه. منع حمل: النساء 6 شهور بعد آخر جرعة، والرجال 3 شهور. لا رضاعة وقت العلاج ولأسبوع بعده.
mon: CBC والكرياتينين والبيليروبين كل دورة، INR بشكل متكرر مع الوارفارين، الإيدين والرجلين، الإسهال
ix: الوارفارين: نزيف خطير، راقب INR عن قرب; الفينيتوين: مستوى سام; حمض الفولينيك والفوليك: سمية أكثر; الألوبيورينول: تأثير أقل; مضادات حموضة فيها ألمنيوم أو مغنيسيوم: افصل ساعتين; مثبطات مضخة البروتون: ممكن تأثير أقل
pearl: أسبوعين علاج وأسبوع راحة. اكتب تاريخ البداية والنهاية على العلبة: اللي بينسى أسبوع الراحة بينتهي بالمستشفى.

@fluorouracil
frm: حقن 50 ملغ/مل؛ كريم 5% (Efudix)
moa: مضاد استقلاب بيريميديني: FdUMP بيكوّن معقد ثلاثي مع thymidylate synthase و5,10-ميثيلين تتراهيدروفولات، فبيقل dTMP وبيتوقف تصنيع DNA؛ وFUTP وFdUTP بيندمجوا غلط بالـ RNA والـ DNA. فعاليته أساساً بطور S. أكثر من 80% بيتحلل بإنزيم DPD.
ind: سرطان القولون والمستقيم; سرطان المعدة والبنكرياس والثدي; سرطان الراس والرقبة مع سيسبلاتين; التقران الشمسي وسرطان الخلايا القاعدية السطحي (كريم)
dose: FOLFOX أو FOLFIRI: 400 ملغ/م² دفعة وريدية، بعدين 2,400–3,000 ملغ/م² على 46 ساعة، كل أسبوعين | الراس والرقبة: 1,000 ملغ/م² يومياً تسريب 4 أيام كل 3 أسابيع، حسب البروتوكول | التقران الشمسي، كريم: مرتين يومياً لـ 2–4 أسابيع | الخلايا القاعدية السطحي، كريم: مرتين يومياً لـ 3–6 أسابيع | نقص DPD جزئي: ابدأ بنص الجرعة أو أقل
max: حسب البروتوكول؛ وتأكد الجرعة لليوم ولا للتسريب كله
tox: إسهال شديد، تقرح فم، تثبيط نقي العظم، تشوش، مشاكل قلب.
anti: يوريدين تراي أسيتات بأسرع وقت، خلال 96 ساعة من نهاية التسريب.
ade: تقرح فم; إسهال; غثيان; نزول كريات الدم البيضا; متلازمة اليد والقدم; خفة الشعر; غمقان الأوردة والجلد; الكريم: احمرار وقشور وألم، وهاد متوقع
sade: سمية قاتلة مع نقص DPD الكامل (تحذير صندوقي); ذبحة واحتشاء واضطراب نظم; اعتلال دماغ من ارتفاع الأمونيا; تثبيط نقي عظم شديد; إسهال شديد مع جفاف
ci: نقص DPD كامل; مع البريفودين أو خلال 4 أسابيع منه; تثبيط نقي عظم شديد أو عدوى خطيرة; الحمل (والكريم كمان); فرط الحساسية
prec: افحص جين DPYD قبل أول جرعة إلا إذا العلاج ما بيستنى (النشرة الأمريكية 2025); أخطاء المضخة: جرعة 46 ساعة انعطت على 4 ساعات وقتلت، تأكد مرتين من السرعة بـ مل/ساعة; ألم صدر: وقّفه ولا ترجعه; ابعد عن الشمس مع الكريم واغسل إيديك بعده; ابعد الكريم عن الحيوانات الأليفة: قاتل للكلاب والقطط; عناية بالفم من أول يوم
preg: ممنوع؛ ومنع حمل وقت العلاج و3 شهور بعده. لا رضاعة.
mon: CBC قبل كل دورة، الفم، الإسهال، تخطيط قلب إذا في ألم صدر، INR مع الوارفارين
ix: الوارفارين: نزيف; الفينيتوين: مستوى سام; حمض الفولينيك: تأثير أقوى وإسهال أكثر; الميترونيدازول والسيميتيدين: مستوى أعلى; اللقاحات الحية: تجنّبها
pearl: التهاب مخاطية شديد وإسهال ونقص عدلات مبكر بالدورة الأولى بيدلوا على نقص DPD لحد ما يثبت العكس: وقّفه وأعطي uridine triacetate خلال 96 ساعة من آخر جرعة. فحص DPYD قبل العلاج موصى فيه بأوروبا.

@irinotecan
frm: محلول 20 ملغ/مل (فيال 40، 100 ملغ) (Campto، Camptosar)
moa: دواء أولي من الكامبتوثيسين بتحلله carboxylesterases لـ SN-38 اللي بيثبّت معقد التوبوإيزوميراز I مع DNA، فبتصير كسور بالسلسلتين لما توصلها شوكة التضاعف (سمّية بطور S). الـ SN-38 بيقترن بـ UGT1A1 (المتغير ‎*28‎ بيزيد نقص العدلات). المتلازمة الكولينية المبكرة سببها تثبيط الأسيتيل كولين إستراز، والإسهال المتأخر من SN-38 بالأمعاء.
ind: سرطان القولون والمستقيم المنتشر; سرطان البنكرياس والمعدة (خارج النشرة أو مع أدوية ثانية); سرطان الرئة صغير الخلايا (بعض البروتوكولات)
dose: FOLFIRI: 180 ملغ/م² وريدي على 90 دقيقة كل أسبوعين | لحاله: 350 ملغ/م² كل 3 أسابيع، أو 125 ملغ/م² كل أسبوع لـ 4 أسابيع من 6 | UGT1A1*28 متماثل: ابدأ بدرجة أقل | فوق 70 سنة أو حالة عامة ضعيفة أو أشعة حوض سابقة: جرعة بداية أقل | إسهال بكير أو مغص: أتروبين 0.25–1 ملغ تحت الجلد أو وريدي | إسهال متأخر (بعد 24 ساعة): لوبيرامايد 4 ملغ فوراً، بعدين 2 ملغ كل ساعتين لحد 12 ساعة بدون إسهال
max: 350 ملغ/م² بالجرعة
tox: نزول عدلات شديد وإسهال شديد.
anti: لا يوجد ترياق. سوائل، لوبيرامايد، G-CSF، ومضاد حيوي إذا في حرارة.
ade: إسهال بكير ومتأخر; تعرق ومغص ودموع وقت التسريب; غثيان واستفراغ; نزول كريات الدم البيضا; تساقط شعر; تعب
sade: إسهال متأخر شديد مع جفاف (تحذير صندوقي); تثبيط نقي عظم شديد (تحذير صندوقي); إنتان مع نزول العدلات; مرض رئة خلالي; جلطات; صدمة تحسسية
ci: فرط الحساسية; بيليروبين >3 أضعاف الطبيعي (أوروبا); التهاب أمعاء مزمن أو انسداد أمعاء (أوروبا); مع عشبة St John's wort (أوروبا); فشل نقي عظم شديد
prec: لازم يكون اللوبيرامايد بالبيت قبل أول جرعة; لا لوبيرامايد أكثر من 48 ساعة بدون طبيب; ارتفاع البيليروبين; بدون لقاحات حية; مرض رئة أو أشعة صدر سابقة
preg: تجنّبه. منع حمل: النساء 6 شهور بعد آخر جرعة، والرجال 3 شهور. لا رضاعة وقت العلاج ولأسبوع بعده.
mon: CBC قبل كل جرعة، البيليروبين، البراز، السوائل
ix: مثبطات CYP3A4 القوية: وقّفها قبل بأسبوع; الفينيتوين والكاربامازيبين والريفامبيسين و St John's wort: تأثير أقل، وقّفهم قبل بأسبوعين; الأتازانافير والجيمفبروزيل (UGT1A1): سمية; الملينات: تجنّبها; مرخيات العضل: تداخل
pearl: إسهالين وعلاجين: اللي وقت التسريب كوليني وعلاجه أتروبين؛ واللي بعد يومين أذية أمعاء وعلاجه لوبيرامايد بجرعة عالية.

@vincristine
frm: حقن 1 ملغ/مل (فيال 1 ملغ، 2 ملغ) (Oncovin)
moa: قلويد الفينكا: بيرتبط بموقع الفينكا على β-توبيولين، فبيثبط بلمرة الأنيبيبات الدقيقة وما بيتكون مغزل انقسامي فعال، فبيوقف الانقسام بالطور الاستوائي (نوعي لطور M) وبيحرّض الاستماتة. تعطيل أنيبيبات المحاور العصبية بيفسر سمّيته العصبية المحددة للجرعة. بيتأيض بـ CYP3A4 وبينطرح بالصفراء.
ind: ابيضاض الدم اللمفاوي الحاد; لمفوما هودجكن وغير هودجكن (CHOP); ورم ويلمز، الورم الأرومي العصبي، الساركوما العضلية المخططة
dose: بالغين: 1.4 ملغ/م² وريدي مرة بالأسبوع أو بالدورة، وعادة لحد 2 ملغ | أطفال >10 كغ: 1.5–2 ملغ/م² وريدي مرة بالأسبوع | أطفال ≤10 كغ: 0.05 ملغ/كغ مرة بالأسبوع | بيليروبين >3 ملغ/دل: 50% من الجرعة | التحضير: بكيس صغير 25–50 مل مش بسرنجة، على 5–10 دقايق | قصور كلوي: بدون تعديل
max: 2 ملغ بالجرعة
tox: اعتلال أعصاب شديد، تشنجات، علوص شللي، SIADH، تثبيط نقي العظم.
anti: لا يوجد ترياق مثبت. تقليل السوائل، مضاد تشنج، حقن شرجية، حمض الفولينيك (دليل محدود)، وتبديل دم عند الأطفال.
ade: إمساك; تنميل أصابع الإيدين والرجلين; اختفاء المنعكسات; ألم فك; تساقط شعر; هبوط القدم
sade: وفاة إذا انعطى بالنخاع الشوكي; موت أنسجة إذا تسرب من الوريد; علوص شللي; تشنجات; نزول الصوديوم (SIADH); شلل الأحبال الصوتية; تشنج قصبات مع الميتومايسين
ci: الحقن داخل القراب: قاتل; النوع المزيل للميالين من مرض Charcot-Marie-Tooth; أشعة على منطقة فيها الكبد
prec: اكتب على كل كيس «وريدي فقط، قاتل بأي طريق ثاني»; ابعده عن الغرفة اللي بتنعطى فيها إبر الظهر; تسرب: وقّف، هيالورونيداز وكمادات دافية; ابدأ ملين مع أول جرعة; مرض عصبي عضلي
preg: تجنّبه؛ ومنع حمل وقت العلاج و6 شهور بعده (الرجال 3 شهور). لا رضاعة.
mon: المشية والمنعكسات، حركة الأمعاء، الصوديوم، البيليروبين، والوريد وقت الحقن
ix: الإيتراكونازول والفوريكونازول والبوساكونازول: اعتلال أعصاب شديد، تجنّبهم; الكلاريثروميسين والريتونافير: مستوى أعلى; الفينيتوين: مستوى الفينيتوين والفينكريستين بينزل; الأسباراجيناز: اعطي الفينكريستين قبله بـ 12–24 ساعة; الميتومايسين: تشنج قصبات
pearl: للوريد فقط؛ الإعطاء داخل القراب قاتل. بينصرف بكيس صغير 50 مل وأبداً مش بسرنجة (ISMP/WHO). الحد الأقصى للجرعة الواحدة 2 ملغ.

@bortezomib
frm: بودرة للحقن 1 ملغ، 3.5 ملغ (Velcade)
moa: ثنائي ببتيد بوروني: مثبط عكوس لفعالية الكيموتريبسين (الوحدة β5) بالبروتيازوم 26S، فبتتراكم البروتينات المقترنة باليوبيكويتين ومنها IκB، وبتقل إشارات NF-κB وبيصير إجهاد بالشبكة الإندوبلازمية واستماتة. خلايا المايلوما حساسة بشكل خاص لأن إنتاجها للغلوبولينات المناعية عالي.
ind: المايلوما المتعددة; لمفوما خلايا المعطف
dose: المعتاد: 1.3 ملغ/م² تحت الجلد أو وريدي يوم 1 و4 و8 و11 كل 21 يوم | أسبوعي: 1.3 ملغ/م² يوم 1 و8 و15 و22 كل 28–35 يوم | بين الجرعات: 72 ساعة على الأقل | قصور كبدي متوسط أو شديد (بيليروبين >1.5× الطبيعي): 0.7 ملغ/م² بأول دورة | اعتلال الأعصاب: نزّل لـ 1 أو 0.7 ملغ/م²، أو وقّف، حسب الدرجة | قصور كلوي: بدون تعديل، واعطيه بعد غسيل الكلى
max: 1.3 ملغ/م² بالجرعة
tox: نزول ضغط مفاجئ ونزول صفائح: ضعف الجرعة ممكن يقتل.
anti: لا يوجد ترياق. سوائل، رافعات ضغط، صفائح.
ade: اعتلال أعصاب طرفية; نزول الصفائح بشكل دوري; إسهال أو إمساك; تعب; غثيان; نزول ضغط عند الوقوف; احمرار مكان الإبرة
sade: اعتلال أعصاب شديد ومؤلم; رجوع الحزام الناري; قصور قلب; مرض رئة حاد; متلازمة PRES; متلازمة انحلال الورم; فشل كبد; اعتلال أوعية دقيقة خثاري
ci: حساسية من البورتيزوميب أو البورون أو المانيتول; الحقن داخل القراب: قاتل
prec: تركيز تحت الجلد 2.5 ملغ/مل والوريدي 1 ملغ/مل: اكتبها على السرنجة; بعض المحاليل الجاهزة وريدي بس: اقرأ النشرة; تحت الجلد وأسبوعي أفضل: اعتلال أعصاب أقل; اعطي أسيكلوفير لمنع الحزام الناري; الجفاف وأدوية الضغط; السكري: السكر ممكن يتغير
preg: تجنّبه. منع حمل: النساء 7 شهور بعد آخر جرعة، والرجال 4 شهور. لا رضاعة وقت العلاج ولشهرين بعده.
mon: CBC قبل كل جرعة، اعتلال الأعصاب، الضغط نايم وواقف، وظائف الكبد، السكر
ix: مثبطات CYP3A4 القوية: مستوى أعلى; الريفامبيسين و St John's wort: تجنّبهم; الشاي الأخضر وفيتامين C بجرعة عالية: ممكن يلغوا مفعوله; أدوية الضغط: نزول ضغط; أدوية ثانية سامة للأعصاب: اعتلال أعصاب
pearl: الصفائح بتنزل وبترجع بكل دورة. 60,000 بيوم 11 وبترجع بيوم 21 إشي متوقع؛ بس رجلين خدرانة وموجوعة هي السبب اللي بيخليك تتصرف.

@imatinib
frm: أقراص 100 ملغ، 400 ملغ (Glivec)
moa: مثبط تيروزين كيناز: بيشغل موقع ارتباط ATP وبيثبّت الشكل غير الفعال لـ BCR-ABL، وبيثبط كمان KIT (CD117) وPDGFR، فبتتوقف إشارات التكاثر وبتموت خلايا ابيضاض الدم إيجابي Ph وخلايا GIST. ركيزة ومثبط لـ CYP3A4.
ind: ابيضاض الدم النقوي المزمن (Ph+); ابيضاض الدم اللمفاوي الحاد Ph+; ورم GIST إيجابي KIT; ساركوما DFSP وبعض أمراض الحمضات
dose: CML، المرحلة المزمنة: 400 ملغ مرة يومياً | CML، المرحلة المتسارعة أو الأرومية، و Ph+ ALL: 600 ملغ مرة يومياً | GIST: 400 ملغ مرة يومياً (3 سنين بعد العملية إذا الخطر عالي) | أطفال، CML أو Ph+ ALL: 340 ملغ/م² مرة يومياً، لحد 600 ملغ | قصور كبدي شديد: أقل بـ 25% | تصفية 20–39: نص جرعة البداية، لحد 400 ملغ؛ وتصفية 40–59 لحد 600 ملغ | طريقة الأخذ: مع وجبة وكاسة مي كبيرة؛ وممكن تتذوب بمي أو عصير تفاح
max: 800 ملغ يومياً (400 ملغ مرتين)
tox: استفراغ، تورم، نزول تعداد الدم، شد عضلي.
anti: لا يوجد ترياق. علاج داعم.
ade: تورم حوالين العيون والرجلين; غثيان; شد عضلي; إسهال; طفح; تعب; نزول تعداد الدم
sade: احتباس سوائل شديد وانصباب جنبي; أذية كبد; قصور قلب; نزيف أو ثقب هضمي; متلازمة انحلال الورم; تفاعلات جلد شديدة; رجوع التهاب الكبد B; بطء نمو عند الأطفال
ci: فرط الحساسية
prec: افحص التهاب الكبد B قبل ما تبدأ; وزن كل يوم بالبداية; مرض القلب; بعد استئصال الدرقية: TSH بيرتفع; السواقة; لا توقفه بدون طبيب الدم
preg: تجنّبه؛ ومنع حمل وقت العلاج و14 يوم بعده. لا رضاعة وقت العلاج ولشهر بعده.
mon: CBC كل أسبوع بأول شهر، وظائف الكبد كل شهر، الوزن، BCR-ABL بفحص PCR كل 3 شهور، TSH إذا بيوخذ ليفوثيروكسين
ix: الريفامبيسين والفينيتوين والكاربامازيبين و St John's wort: تأثير أقل; الكيتوكونازول والكلاريثروميسين والجريب فروت: مستوى أعلى; الوارفارين: استعمل هيبارين بداله; السيمفاستاتين والسيكلوسبورين: مستواهم بيرتفع; الليفوثيروكسين: بيحتاج جرعة أعلى; الباراسيتامول: خفف الجرعات العالية
pearl: التزام أقل من 90% بيقلل كثير احتمال الاستجابة الجزيئية الكبرى بابيضاض الدم النقوي المزمن: راجع مواعيد الصرف كل زيارة، وBCR-ABL كل 3 شهور.

@abiraterone
frm: أقراص 250 ملغ، 500 ملغ (Zytiga)
moa: مثبط انتقائي غير عكوس لـ CYP17A1 ‏(17α-hydroxylase وC17,20-lyase)، فبيمنع تصنيع الأندروجين بالخصية والكظر ونسيج الورم. نقص الكورتيزول بيرفع ACTH وبتتراكم طلائع القشرانيات المعدنية (ضغط عالي، نقص بوتاسيوم، وذمة)، ولهيك بينعطى مع بريدنيزون أو بريدنيزولون. الأكل بيرفع تركيزه كثير.
ind: سرطان بروستات منتشر مقاوم للإخصاء; سرطان بروستات منتشر حساس للهرمون وخطره عالي
dose: المعتاد: 1,000 ملغ مرة يومياً على معدة فاضية: بعد الأكل بساعتين وقبله بساعة | المقاوم للإخصاء: مع بريدنيزون 5 ملغ مرتين يومياً | الحساس للهرمون: مع بريدنيزون 5 ملغ مرة يومياً | تثبيط التستوستيرون: كمّل شبيه GnRH إلا إذا الخصيتين مشالين | قصور كبدي متوسط (Child-Pugh B): 250 ملغ مرة يومياً | قصور كبدي شديد: لا تستعمله | قصور كلوي: بدون تعديل
max: 1,000 ملغ يومياً
tox: نزول بوتاسيوم، اضطراب نظم، قصور قلب، أذية كبد.
anti: لا يوجد ترياق. وقّفه وراقب البوتاسيوم وتخطيط القلب والكبد.
ade: ارتفاع الضغط; نزول البوتاسيوم; تورم; تعب; هبات سخنة; ألم مفاصل; ارتفاع إنزيمات الكبد
sade: فشل كبد; قصور قلب واضطراب نظم; قصور الكظر لما يوقف البريدنيزون أو وقت الشدة; كسور; نزول سكر مع البيوغليتازون أو الريباغلينيد; أذية عضلات (نادر)
ci: الحمل; قصور كبدي شديد (أوروبا); مع راديوم-223 وبريدنيزون (أوروبا)
prec: صلّح البوتاسيوم والضغط قبل ما تبدأ; LVEF <50% أو احتشاء قريب; لا توقف البريدنيزون فجأة أبداً; الحامل أو اللي ممكن تكون حامل بتلبس كفوف إذا بدها تلمس الأقراص; بعض الأنواع طريقة أخذها مختلفة: اقرأ النشرة
preg: مش للنساء: بيضر الجنين. الرجال: واقي ووسيلة ثانية وقت العلاج و3 أسابيع بعده.
mon: ALT و AST كل أسبوعين لـ 3 شهور بعدين كل شهر؛ البوتاسيوم والضغط والتورم كل شهر؛ PSA؛ كثافة العظم
ix: الأكل: بيرفع المستوى لحد 10 أضعاف; الريفامبيسين والفينيتوين والكاربامازيبين: تجنّبهم; أدوية CYP2D6 متل الميتوبرولول والكوديين: مستواها بيتغير; السبيرونولاكتون: ممكن يحفز الورم; البيوغليتازون والريباغلينيد: نزول سكر
pearl: المعدة الفاضية قاعدة أمان مش تفصيل: وجبة دسمة ممكن ترفع المستوى عشر أضعاف.

@bicalutamide
frm: أقراص 50 ملغ، 150 ملغ (Casodex)
moa: مضاد أندروجين غير ستيرويدي: مضاد تنافسي لمستقبل الأندروجين (المتصاوغ R هو الفعال)، فبيمنع النسخ المعتمد على المستقبل ونمو خلايا سرطان البروستات. ما بيثبط LH، فالتستوستيرون بيرتفع إذا انعطى لحاله (وبيتحول لإستروجين: تثدي)؛ وبينعطى مع ناهض LHRH لتغطية التوهج الأولي.
ind: سرطان بروستات منتشر مع شبيه GnRH; منع فورة التستوستيرون ببداية شبيه GnRH; سرطان بروستات متقدم موضعياً (150 ملغ، بعض الدول)
dose: مع شبيه GnRH: 50 ملغ مرة يومياً بنفس الوقت كل يوم | منع الفورة: ابدأ قبل أول إبرة GnRH بـ 3 أيام على الأقل، ولـ 3–4 أسابيع | متقدم موضعياً، لحاله: 150 ملغ مرة يومياً | قصور كلوي: بدون تعديل | قصور كبدي متوسط لشديد: بحذر
max: 50 ملغ يومياً مع دوا ثاني؛ 150 ملغ يومياً لحاله
tox: أعراض قليلة؛ وما في جرعة وحدة خطيرة معروفة.
anti: لا يوجد ترياق. علاج داعم؛ وما بينشال بغسيل الكلى.
ade: هبات سخنة; كبر وألم بالثدي; قلة رغبة وضعف انتصاب; تعب; إمساك أو إسهال; تورم
sade: أذية كبد، عادة بأول 3–4 شهور; مرض رئة خلالي (نادر); قصور قلب مع شبيه GnRH; تطويل QT; نقص عظم; فقر دم
ci: النساء والأطفال; فرط الحساسية; أذية كبد سابقة منه
prec: فحوصات كبد قبل وبأول 4 شهور; السكري: السكر ممكن يرتفع; بول غامق أو صفار عيون أو ألم بطن: وقّفه وافحص; ابعد عن الشمس القوية; فيه لاكتوز
preg: ممنوع للنساء. الرجال: منع حمل وقت العلاج و130 يوم بعده.
mon: وظائف الكبد كل شهر لـ 4 شهور بعدين بانتظام، PSA، السكر، كثافة العظم
ix: الوارفارين: نزيف، راقب INR; الميدازولام وأدوية CYP3A4 ثانية: مستوى أعلى; السيكلوسبورين: راقب المستوى; أدوية بتطوّل QT: اضطراب نظم
pearl: PSA عم يرتفع وهو عليه؟ إيقاف البيكالوتاميد لحاله بينزّل PSA عند بعض الرجال: الاختصاصي بيجربها قبل ما يغير الخطة.

@exemestane
frm: أقراص 25 ملغ (Aromasin)
moa: معطّل ستيرويدي غير عكوس للأروماتاز (suicide inhibitor): مشابه للأندروستينديون بيرتبط تساهمياً بالموقع الفعال لـ CYP19A1، فبيقل التحويل الطرفي للأندروجينات لإستروجينات (الإستروجين بالدم بينزل 85–95% بعد سن اليأس). ما إله فعالية إستروجينية جزئية. ركيزة لـ CYP3A4.
ind: سرطان ثدي مبكر (ER+) بعد انقطاع الدورة، بعد 2–3 سنين تاموكسيفين; سرطان ثدي متقدم بعد انقطاع الدورة; قبل انقطاع الدورة مع تثبيط المبيض (حسب الإرشادات)
dose: بالغين: 25 ملغ مرة يومياً بعد الأكل | السرطان المبكر: كمّل لحد ما يصير مجموع العلاج الهرموني 5 سنين | السرطان المتقدم: لحد ما يتقدم المرض | مع محفزات CYP3A4 القوية: 50 ملغ مرة يومياً | قصور كلوي أو كبدي: بدون تعديل
max: 25 ملغ يومياً (50 ملغ مع المحفزات القوية)
tox: أعراض قليلة؛ وجرعات وحدة لحد 800 ملغ انتحملت.
anti: لا يوجد ترياق. علاج داعم.
ade: هبات سخنة; ألم مفاصل وعضلات; تعب; أرق; صداع; تعرق; جفاف مهبلي
sade: هشاشة عظام وكسور; أذية كبد (نادر); مشاكل قلب ببعض الدراسات; حساسية شديدة (نادر); متلازمة النفق الرسغي
ci: النساء قبل انقطاع الدورة بدون تثبيط المبيض; الحمل والرضاعة; فرط الحساسية
prec: كثافة العظم قبل ما تبدأ; فيتامين D والكالسيوم: صلّح النقص قبل العلاج; مش مع الإستروجين، حتى المهبلي إلا إذا وافق طبيب الأورام; أكّد انقطاع الدورة بالهرمونات إذا في شك
preg: ممنوع؛ ومنع حمل لشهر بعد آخر جرعة إذا الحمل ممكن. لا رضاعة وقت العلاج ولشهر بعده.
mon: كثافة العظم كل 1–2 سنة، فيتامين D، الدهون، ألم المفاصل
ix: الريفامبيسين والفينيتوين والكاربامازيبين و St John's wort: تأثير أقل; الإستروجينات: بتلغي مفعوله; التاموكسيفين: لا تجمعهم
pearl: ألم المفاصل أكثر سبب بيخلي المريضة توقفه. المشي وتمارين القوة بيفيدوا، والتبديل لمثبط أروماتاز ثاني كثير بيزبط.

@trastuzumab
frm: بودرة للتسريب 150 ملغ، 420–440 ملغ (Herceptin والبدائل الحيوية)؛ حقن تحت الجلد 600 ملغ/5 مل
moa: جسم مضاد وحيد النسيلة مؤنسن (IgG1) ضد الجزء الخارجي IV من HER2 ‏(ErbB2)، فبيثبط تثنّي HER2 المستقل عن الربيطة وإشارات PI3K/AKT، وبيمنع انفصال الجزء الخارجي، وبيحرّض السمّية الخلوية المعتمدة على الأجسام المضادة (ADCC). إشارات HER2 ضرورية كمان لخلايا عضلة القلب، وهاد بيفسر السمّية القلبية.
ind: سرطان ثدي إيجابي HER2، مبكر أو منتشر; سرطان معدة منتشر إيجابي HER2
dose: كل 3 أسابيع، وريدي: 8 ملغ/كغ على 90 دقيقة أول مرة، بعدين 6 ملغ/كغ على 30–90 دقيقة | أسبوعي، وريدي: 4 ملغ/كغ على 90 دقيقة أول مرة، بعدين 2 ملغ/كغ على 30 دقيقة | تحت الجلد: 600 ملغ جرعة ثابتة بالفخذ على 2–5 دقايق كل 3 أسابيع | سرطان الثدي المبكر: سنة بالمجموع | جرعة تأخرت أكثر من أسبوع: ارجع اعطي جرعة التحميل | التخفيف: محلول ملحي بس، وممنوع دكستروز
max: 8 ملغ/كغ (جرعة التحميل)
tox: معلومات قليلة؛ والخوف على القلب.
anti: لا يوجد ترياق. علاج داعم.
ade: حرارة وقشعريرة مع أول جرعة; صداع; إسهال; غثيان; تعب; طفح; نزول تعداد الدم مع الكيماوي
sade: قصور قلب ونزول LVEF (تحذير صندوقي); تفاعلات تسريب شديدة وسمية رئة (تحذير صندوقي); ضرر للجنين: قلة السائل الأمنيوسي (تحذير صندوقي); نزول عدلات أشد مع الكيماوي
ci: ضيق نفس شديد وقت الراحة من سرطان متقدم (أوروبا); حساسية من التراستوزوماب أو بروتينات الهامستر
prec: لا تخلطه أبداً مع trastuzumab emtansine (Kadcyla) أو deruxtecan (Enhertu): اكتب الاسم الكامل والتجاري; إيكو قبل ما تبدأ; نزول LVEF بـ 16 نقطة، أو 10 نقاط لتحت الطبيعي: وقّفه 4 أسابيع; تجنّب جمعه مع أنثراسيكلين; ارتفاع الضغط، مرض الشرايين، كبار السن
preg: تجنّبه. منع حمل وقت العلاج و7 شهور بعد آخر جرعة. الرضاعة: تجنّبها، وكمان 7 شهور بعده.
mon: LVEF قبل، وكل 3 شهور وقت العلاج، وكل 6 شهور لسنتين بعده؛ والأعراض وقت أول تسريب
ix: الدوكسوروبيسين والإيبيروبيسين: قصور قلب، تجنّبهم مع بعض و7 شهور بعده; التاكسانات: مستوى أعلى، وبينعطوا مع بعض تحت المراقبة; أدوية ثانية سامة للقلب: بحذر
pearl: اعتلال عضلة القلب من التراستوزوماب (النوع II) عادة عكوس مع الإيقاف، بعكس سمّية الأنثراسيكلين (النوع I، حسب الجرعة التراكمية). LVEF قبل البدء وكل 3 شهور؛ وبيتوقف إذا نزل 16 نقطة أو أكثر، أو 10 نقاط لتحت الطبيعي.

@bevacizumab
frm: مركز 25 ملغ/مل (100 ملغ/4 مل، 400 ملغ/16 مل) (Avastin والبدائل الحيوية)
moa: جسم مضاد وحيد النسيلة مؤنسن (IgG1) بيعادل VEGF-A بالدم، فبيمنع تنشيط VEGFR-1 وVEGFR-2 على البطانة الوعائية، وبتقل تولّد أوعية الورم ونفاذيتها وبيتحسن وصول العلاج الكيميائي. حصر VEGF بيفسر كمان ارتفاع الضغط والبيلة البروتينية والنزف والخثار وضعف التئام الجروح.
ind: سرطان القولون والمستقيم المنتشر; سرطان الرئة غير صغير الخلايا غير الحرشفي; سرطان المبيض وعنق الرحم; ورم الدماغ glioblastoma وسرطان الكلى والكبد; التنكس البقعي الرطب (حقنة بالعين، خارج النشرة)
dose: القولون: 5 ملغ/كغ كل أسبوعين أو 7.5 ملغ/كغ كل 3 أسابيع (10 ملغ/كغ كل أسبوعين مع FOLFOX4) | الرئة والمبيض وعنق الرحم والكبد: 15 ملغ/كغ كل 3 أسابيع | المبيض المقاوم للبلاتين: 10 ملغ/كغ كل أسبوعين مع باكليتاكسيل أسبوعي أو توبوتيكان أو دوكسوروبيسين ليبوزومي | الدماغ والكلى: 10 ملغ/كغ كل أسبوعين | التسريب: أول مرة 90 دقيقة، ثاني مرة 60، بعدين 30 | العمليات: وقّفه قبل بـ 28 يوم على الأقل، ورجّعه بعد 28 يوم على الأقل ولما يلتئم الجرح | العين: 1.25 ملغ في 0.05 مل كل شهر (اختصاصي)
max: 15 ملغ/كغ كل 3 أسابيع
tox: صداع شديد مع الجرعات العالية كثير.
anti: لا يوجد ترياق. علاج داعم.
ade: ارتفاع الضغط; بروتين بالبول; رعاف; صداع; تعب; جفاف جلد; بحة صوت
sade: ثقب أمعاء وناسور; جروح ما بتلتئم; نزيف شديد ومنه من الرئة; احتشاء وسكتة وجلطات; متلازمة PRES; المتلازمة الكلوية; فشل المبيض
ci: ما في موانع بالنشرة الأمريكية; فرط الحساسية (أوروبا); الحمل (أوروبا)
prec: سعال مع دم من قريب: لا تعطيه; بروتين بالبول 2 غ أو أكثر بـ 24 ساعة: وقّفه مؤقتاً; ضغط فوق 160/100: عالجه أول; خلع سن: نخر عظم الفك، خصوصاً مع البايفوسفونات; محلول ملحي بس، وممنوع دكستروز
preg: تجنّبه. منع حمل وقت العلاج و6 شهور بعده. لا رضاعة وقت العلاج ولـ 6 شهور بعده.
mon: الضغط كل 2–3 أسابيع، بروتين البول قبل كل جرعة، النزيف، الجروح، ألم البطن
ix: السونيتينيب: فقر دم من اعتلال الأوعية الدقيقة، تجنّبه; الأنثراسيكلينات: قصور قلب; مميعات الدم: نزيف; البايفوسفونات والدينوسوماب: نخر عظم الفك
pearl: ألم بطن حاد بيحتاج تصوير فوري لاستبعاد انثقاب الأمعاء. بيتوقف 28 يوم على الأقل قبل وبعد الجراحة الكبيرة ولحد ما يلتئم الجرح.

@rituximab
frm: مركز 10 ملغ/مل (100 ملغ/10 مل، 500 ملغ/50 مل) (MabThera والبدائل الحيوية)؛ تحت الجلد 1,400 ملغ
moa: جسم مضاد وحيد النسيلة خيميري (IgG1) ضد CD20 على اللمفاويات البائية (طليعية وناضجة)، فبيستنزفها عن طريق المتممة وADCC والاستماتة؛ وبترجع بعد 6–12 شهر. الخلايا الجذعية والبلازمية ما عليها CD20، فمستوى الغلوبولينات بيضل محفوظ بشكل كبير بالبداية.
ind: لمفوما غير هودجكن من الخلايا البائية; ابيضاض الدم اللمفاوي المزمن; الروماتويد بعد فشل حاصر TNF; التهاب الأوعية مع ANCA; الفقاع الشائع
dose: اللمفوما: 375 ملغ/م² وريدي مرة بكل دورة كيماوي، أو كل أسبوع لـ 4 أسابيع لحاله | CLL: 375 ملغ/م² بأول دورة، بعدين 500 ملغ/م² بالدورات 2–6، كل 28 يوم | الروماتويد: 1,000 ملغ وريدي، وكررها بعد أسبوعين، مع ميثوتريكسات؛ والكورس الجاي بعد 24 أسبوع (مش قبل 16) | التهاب الأوعية: 375 ملغ/م² كل أسبوع لـ 4 أسابيع | الفقاع الشائع: 1,000 ملغ، وكررها بعد أسبوعين، مع كورتيزون بينزل بالتدريج؛ بعدين 500 ملغ كل 6 شهور | قبل كل جرعة: باراسيتامول ومضاد هيستامين؛ وزيد ميثيل بريدنيزولون 100 ملغ وريدي بالروماتويد | أول تسريب: ابدأ 50 ملغ/ساعة، وزيد 50 كل 30 دقيقة، لحد 400 ملغ/ساعة
max: سرعة التسريب 400 ملغ/ساعة
tox: ما في علامات محددة معروفة.
anti: لا يوجد ترياق. وقّف التسريب، علاج داعم.
ade: حرارة وقشعريرة ورجفة مع أول تسريب; نزول كريات الدم البيضا; التهابات; تعب; حكة وطفح; نزول ضغط وقت التسريب
sade: تفاعل تسريب شديد خلال 24 ساعة (تحذير صندوقي); رجوع التهاب الكبد B مع فشل كبد (تحذير صندوقي); اعتلال الدماغ PML (تحذير صندوقي); تفاعلات جلد شديدة (تحذير صندوقي); متلازمة انحلال الورم; نزول عدلات متأخر; نقص الأجسام المضادة
ci: عدوى شديدة نشطة; حساسية من الريتوكسيماب أو بروتينات الفأر; نقص مناعة شديد (أوروبا); قصور قلب شديد إذا الاستعمال لغير السرطان (أوروبا)
prec: HBsAg و anti-HBc لكل مريض قبل أول جرعة; وقّف حبوب الضغط 12 ساعة قبل التسريب; اعطي اللقاحات قبل بـ 4 أسابيع على الأقل; حجم ورم كبير: امنع انحلال الورم; لا تبدّل بين الوريدي وتحت الجلد
preg: تجنّبه. منع حمل وقت العلاج و12 شهر بعده. لا رضاعة وقت العلاج ولـ 6 شهور بعده.
mon: العلامات الحيوية وقت التسريب، CBC، التهاب الكبد B وقت العلاج و12 شهر بعده، الأجسام المضادة، أي أعراض عصبية جديدة
ix: اللقاحات الحية: تجنّبها; اللقاحات الثانية: استجابة ضعيفة; السيسبلاتين: فشل كلوي مع حجم ورم كبير; أدوية الضغط: نزول ضغط; مثبطات مناعة ثانية: التهابات
pearl: anti-HBc إيجابي لحاله بيكفي ليحتاج المريض وقاية بمضاد فيروسي: التهاب الكبد B رجع عند مرضى لحد سنتين بعد آخر جرعة.
"""
