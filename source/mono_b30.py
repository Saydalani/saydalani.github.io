# Batch 30 – Al-Bashir ICU/anaesthesia: desmopressin, IVIG, phenobarbital, neuromuscular blockers and reversal, thiopental, bupivacaine, esmolol, epoetin alfa
EN = r"""
@desmopressin
frm: Tablets 0.1, 0.2 mg; oral lyophilisate (melt) 60, 120, 240 mcg; nasal spray 10 mcg/dose; injection 4 mcg/mL (Minirin, Nocdurna, DDAVP)
moa: Synthetic vasopressin analogue: selective V2-receptor agonist → more aquaporin-2 water channels in collecting ducts (antidiuresis); IV it also releases factor VIII and von Willebrand factor from endothelium; almost no V1 (pressor) effect.
ind: Central (cranial) diabetes insipidus; Primary nocturnal enuresis (≥5 years); Nocturia due to nocturnal polyuria (adults); Mild haemophilia A and type 1 von Willebrand disease (IV, before procedures or bleeding); Renal concentration test
dose: Diabetes insipidus (oral): 0.1 mg three times daily, usual 0.1–0.4 mg/day in divided doses (melt: 60 mcg three times daily, 120–720 mcg/day) | Diabetes insipidus (injection): 1–4 mcg IV/SC once daily (children 0.4 mcg) | Enuresis: 0.2 mg tablet (or 120 mcg melt) at bedtime, up to 0.4 mg (240 mcg) — no fluids from 1 hour before to 8 hours after | Haemophilia A / vWD: 0.3 mcg/kg IV in 50 mL saline over 15–30 minutes; may repeat after 12–24 h (tachyphylaxis after 3–4 doses) | Nocturia (Nocdurna): women 25 mcg, men 50 mcg sublingually 1 hour before bedtime
max: 1.2 mg/day oral tablets (DI); 0.4 mg (240 mcg melt) for enuresis
tox: Water intoxication: hyponatraemia, headache, vomiting, confusion, seizures, coma.
anti: No antidote. Stop desmopressin, restrict fluids; hypertonic saline (3%) for seizures or severe symptomatic hyponatraemia; correct sodium slowly.
ade: Headache; Abdominal pain and nausea; Nasal congestion (spray); Facial flushing (IV); Fluid retention and weight gain
sade: Hyponatraemia and seizures (especially elderly and children with high fluid intake); Thrombosis (IV, rare); Hypotension with tachycardia (fast IV); Allergic reactions
ci: Habitual or psychogenic polydipsia; Heart failure or other conditions needing diuretics; Known hyponatraemia or SIADH; Moderate–severe renal impairment (CrCl <50 mL/min) for enuresis/nocturia; Type 2B von Willebrand disease (IV)
prec: Restrict fluids around doses (enuresis, nocturia); Pause during vomiting, diarrhoea, fever or heat exposure; Age ≥65 years — check sodium before and soon after starting; Epilepsy; Cystic fibrosis; Hypertension and coronary disease (IV)
preg: Used in diabetes insipidus during pregnancy (little oxytocic effect). Small amounts in milk — compatible with breastfeeding.
mon: Serum sodium (baseline, within 1 week and 1 month in elderly), fluid balance and weight, urine output; factor VIII/vWF levels for bleeding indications
ix: Thiazides, SSRIs, tricyclics, carbamazepine, chlorpromazine, NSAIDs — raise hyponatraemia risk; Loperamide — increased desmopressin absorption; Lithium, demeclocycline — reduced antidiuretic effect
pearl: For bedwetting, the fluid rule is the safety rule — no drinks from 1 hour before to 8 hours after the dose.

@ivig
frm: Infusion 5 g, 10 g, 20 g vials (5% or 10% solution) (Octagam, Privigen, Kiovig, Intratect)
moa: Pooled human IgG from thousands of donors: replaces missing antibodies (replacement dose) and, at high dose, modulates immunity — Fc-receptor blockade on macrophages, neutralisation of autoantibodies by anti-idiotypes, complement inhibition and cytokine changes.
ind: Primary immunodeficiency (replacement); Immune thrombocytopenia (ITP) with bleeding or before surgery; Kawasaki disease; Guillain–Barré syndrome and CIDP; Myasthenic crisis; Secondary hypogammaglobulinaemia (CLL, myeloma) with infections; Multifocal motor neuropathy
dose: Replacement (immunodeficiency): 0.4–0.8 g/kg every 3–4 weeks, adjusted to trough IgG | ITP: 1 g/kg on day 1 (repeat day 2–3 if needed) or 0.4 g/kg/day for 5 days | Kawasaki disease: 2 g/kg as a single infusion over 10–12 hours with aspirin | Guillain–Barré / myasthenic crisis: 0.4 g/kg/day for 5 days (total 2 g/kg) | Infusion: start slowly (about 0.5–1 mL/kg/h) and increase every 30 minutes as tolerated; dose on ideal or adjusted body weight in obesity
max: 2 g/kg per treatment course
tox: Volume overload, hyperviscosity, thrombosis, acute kidney injury.
anti: No antidote. Stop or slow the infusion; supportive care (diuretics for overload, treat anaphylaxis with adrenaline).
ade: Headache; Fever and chills; Flushing; Muscle and back pain; Nausea; Fatigue
sade: Thrombosis — MI, stroke, VTE (boxed warning); Acute kidney injury, mainly sucrose-containing products (boxed warning); Anaphylaxis (IgA-deficient patients with anti-IgA antibodies); Aseptic meningitis; Haemolytic anaemia; Transfusion-related acute lung injury (TRALI)
ci: Hypersensitivity to human immunoglobulin; IgA deficiency with anti-IgA antibodies and a previous reaction; Product-specific: hyperprolinaemia (proline-stabilised), hereditary fructose intolerance (sorbitol)
prec: Hydrate before infusion; Use the lowest practical rate in thrombosis or renal risk (elderly, diabetes, sepsis, hyperviscosity, oestrogens); Products are not interchangeable — record brand and batch; Premedication (paracetamol, antihistamine) for previous infusion reactions; Pseudohyponatraemia and false-positive serology after infusion
preg: Used when indicated (crosses the placenta mainly in the third trimester). Compatible with breastfeeding.
mon: Vital signs during infusion, renal function and urine output, haemoglobin (haemolysis), signs of thrombosis, trough IgG (replacement)
ix: Live attenuated vaccines (MMR, varicella) — reduced response, delay 3 months (up to 11 months after 2 g/kg); Loop diuretics — avoid in volume depletion (renal risk); Serological tests — passive antibodies cause false positives
pearl: Most IVIG reactions are rate-related — start slow, step up every 30 minutes, and slow down at the first headache or chills.

@phenobarbital
frm: Tablets 15, 30, 60, 100 mg; elixir 15 mg/5 mL; injection 200 mg/mL, 100 mg/mL (Luminal, Gardenal)
moa: Long-acting barbiturate: prolongs GABA-A chloride-channel opening (and at high doses opens it directly) and reduces glutamate effects; half-life 75–120 hours in adults; potent hepatic enzyme inducer.
ind: Generalised tonic–clonic and focal seizures; Status epilepticus (when benzodiazepines and second-line drugs fail); Neonatal seizures (first line); Alcohol withdrawal (some protocols)
dose: Epilepsy (adults): 60–180 mg once daily at night | Children (epilepsy): 1–1.5 mg/kg twice daily, increased to 2.5–4 mg/kg/day | Status epilepticus: 15–20 mg/kg IV (dilute 1:10) at no more than 100 mg/min (UK: 10 mg/kg, max 1 g) | Neonatal seizures: 20 mg/kg IV loading (extra 10 mg/kg if needed), then 2.5–5 mg/kg once daily | Target plasma level 15–40 mg/L; steady state takes 2–3 weeks
max: 180 mg/day orally in adults; 1 g as a single IV loading dose
tox: Drowsiness to deep coma, respiratory depression, hypotension, hypothermia, skin bullae; prolonged because of the long half-life.
anti: No antidote. Airway and ventilation; multiple-dose activated charcoal; urinary alkalinisation; haemodialysis in severe cases.
ade: Drowsiness and lethargy; Ataxia and dizziness; Cognitive and memory slowing; Paradoxical hyperactivity and irritability in children and the elderly; Depression
sade: Respiratory depression and hypotension (IV); Stevens–Johnson syndrome, TEN, DRESS; Dependence with withdrawal seizures if stopped abruptly; Megaloblastic anaemia (folate deficiency); Osteomalacia (vitamin D deficiency); Suicidal thoughts
ci: Acute intermittent porphyria; Severe respiratory depression; Severe hepatic impairment; Hypersensitivity to barbiturates
prec: Never stop suddenly (taper over weeks); Elderly (falls, confusion); Children (behaviour and learning effects); Depression; Renal and hepatic impairment; IV: give slowly with resuscitation equipment
preg: Teratogenic (cardiac defects, cleft lip/palate); neonatal withdrawal and vitamin K–deficiency bleeding — give the newborn vitamin K; continue only if the best option, with folic acid 5 mg. Passes into milk — watch the infant for sedation.
mon: Plasma levels, seizure control, sedation, respiratory rate and BP during IV loading, LFTs, folate, vitamin D and bone health in long-term use
ix: Potent enzyme inducer — lowers warfarin, DOACs, oral contraceptives (failure), corticosteroids, ciclosporin, tacrolimus, many antiretrovirals and other antiepileptics; Valproate — raises phenobarbital levels; Alcohol, opioids, benzodiazepines — additive respiratory depression; Phenytoin — unpredictable changes in both levels
pearl: Phenobarbital makes the pill fail — women on it need a copper IUD, an injectable or a levonorgestrel IUS.

@cisatracurium
frm: Injection 2 mg/mL (5, 10 mL), 5 mg/mL (30 mL) (Nimbex)
moa: Non-depolarising (benzylisoquinolinium) neuromuscular blocker: competitive antagonist at nicotinic receptors of the motor end-plate; broken down by Hofmann elimination (pH and temperature dependent), so independent of kidney and liver; little histamine release.
ind: Facilitation of tracheal intubation; Skeletal muscle relaxation during surgery; Mechanical ventilation in ICU (e.g., early severe ARDS)
dose: Intubation: 0.15 mg/kg IV (good conditions in ~2 minutes, clinical duration ~55 minutes) | Maintenance (surgery): 0.03 mg/kg boluses or infusion 1–2 mcg/kg/min (0.06–0.12 mg/kg/h) | ICU infusion: about 3 mcg/kg/min (range 0.5–10), titrated to train-of-four | Children 1 month–12 years: 0.1–0.15 mg/kg IV | No dose change for renal or hepatic failure
max: No fixed maximum; titrate to train-of-four (aim 1–2 twitches in ICU)
tox: Prolonged paralysis and apnoea.
anti: Neostigmine 0.05 mg/kg with glycopyrronium or atropine once spontaneous recovery has started; ventilate until recovered (sugammadex does not reverse cisatracurium).
ade: Bradycardia; Hypotension; Flushing and rash (rare); Bronchospasm (rare)
sade: Anaphylaxis; Prolonged weakness and ICU-acquired myopathy (long infusions, especially with corticosteroids); Awareness under paralysis if sedation is inadequate; Laudanosine accumulation (seizure risk, theoretical with very long infusions)
ci: Hypersensitivity to cisatracurium, atracurium or benzenesulfonic acid; Use without facilities for intubation and ventilation
prec: No sedative or analgesic effect — always give adequate sedation; Myasthenia gravis and neuromuscular disease (very sensitive); Burns (resistance); Acid–base and electrolyte disturbances, hypothermia; Store refrigerated
preg: Use if needed (does not cross the placenta in significant amounts). Short exposure — breastfeeding can continue after recovery.
mon: Train-of-four (peripheral nerve stimulator), ventilation and oxygenation, depth of sedation, temperature
ix: Volatile anaesthetics, aminoglycosides, polymyxins, clindamycin, magnesium, lithium — potentiate block; Chronic phenytoin or carbamazepine — resistance (higher doses needed); Neostigmine — reversal
pearl: Hofmann elimination makes cisatracurium the paralytic of choice in kidney or liver failure.

@rocuronium
frm: Injection 10 mg/mL (5 mL, 10 mL vials) (Esmeron, Zemuron)
moa: Aminosteroid non-depolarising neuromuscular blocker with rapid onset; competitive antagonist at nicotinic end-plate receptors; cleared mainly by the liver (biliary) — reversed by sugammadex encapsulation.
ind: Routine and rapid-sequence tracheal intubation; Skeletal muscle relaxation during surgery; Facilitation of mechanical ventilation in ICU
dose: Intubation: 0.6 mg/kg IV (good conditions in 60–90 seconds, duration ~30–40 minutes) | Rapid-sequence induction: 1–1.2 mg/kg IV (conditions in ~60 seconds) | Maintenance: 0.15 mg/kg boluses or infusion 0.3–0.6 mg/kg/h | Children: same mg/kg as adults (shorter onset in infants) | Obesity: dose on ideal body weight; hepatic impairment or elderly — longer duration
max: 1.2 mg/kg for intubation; titrate infusions to train-of-four
tox: Prolonged paralysis and apnoea.
anti: Sugammadex — 2 mg/kg (2 twitches), 4 mg/kg (deep block, 1–2 post-tetanic counts), 16 mg/kg for immediate reversal after 1.2 mg/kg; or neostigmine with glycopyrronium once recovery has started.
ade: Pain on injection; Mild tachycardia; Hypotension; Rash
sade: Anaphylaxis (one of the higher rates among muscle relaxants); Prolonged block in hepatic or biliary disease; ICU-acquired myopathy with long infusions and corticosteroids; Awareness if sedation is inadequate
ci: Hypersensitivity to rocuronium or bromide; Use without facilities for airway management and ventilation
prec: No sedative or analgesic effect; Hepatic and biliary disease; Myasthenia gravis; Hypothermia, acidosis, hypokalaemia (prolong block); Burns (resistance); Store refrigerated (or 12 weeks at room temperature)
preg: Used for caesarean section (little placental transfer). Compatible with breastfeeding after recovery.
mon: Train-of-four, ventilation and oxygenation, sedation depth, haemodynamics
ix: Volatile anaesthetics, aminoglycosides, magnesium, polymyxins, lithium — potentiate; Corticosteroids (long term) — myopathy; Phenytoin, carbamazepine (chronic) — resistance; Sugammadex — encapsulation and reversal
pearl: Rocuronium 1.2 mg/kg with sugammadex available is the standard alternative when suxamethonium is contraindicated.

@suxamethonium
frm: Injection 50 mg/mL (2 mL ampoule = 100 mg) (Scoline, Anectine; succinylcholine)
moa: Depolarising neuromuscular blocker: binds nicotinic end-plate receptors and causes persistent depolarisation (fasciculations, then flaccid paralysis); broken down in plasma by pseudocholinesterase, so onset 30–60 seconds and duration 5–10 minutes.
ind: Rapid-sequence intubation; Short procedures needing brief paralysis (e.g., laryngospasm, ECT)
dose: Adults: 1–1.5 mg/kg IV | Children: 2 mg/kg IV (infants up to 2–3 mg/kg) — consider atropine pretreatment | IM (no IV access): 3–4 mg/kg, max 150 mg | Laryngospasm: 0.1–0.5 mg/kg IV (or 4 mg/kg IM) | Avoid repeated doses (bradycardia, phase II block)
max: 150 mg as a single dose
tox: Prolonged apnoea (pseudocholinesterase deficiency, phase II block).
anti: No reversal agent — ventilate and sedate until recovery; neostigmine is not used (can deepen phase I block); fresh frozen plasma or cholinesterase in prolonged apnoea (specialist).
ade: Fasciculations; Postoperative muscle pain; Raised intraocular, intragastric and intracranial pressure; Bradycardia (children, repeat doses); Increased salivation
sade: Malignant hyperthermia (with volatile agents — treat with dantrolene); Life-threatening hyperkalaemia and cardiac arrest (burns, crush injury, denervation, myopathies, prolonged immobilisation); Masseter spasm; Anaphylaxis (common cause in anaesthesia); Prolonged apnoea
ci: Personal or family history of malignant hyperthermia; Hyperkalaemia; Burns, major trauma or crush injury after 24–72 hours; Denervation (spinal cord injury, stroke) and muscular dystrophies; Prolonged immobilisation
prec: Pseudocholinesterase deficiency (genetic, liver disease, pregnancy, organophosphates); Penetrating eye injury; Children (risk of hyperkalaemic arrest in undiagnosed myopathy); Store in the refrigerator
preg: Used routinely for caesarean intubation (pseudocholinesterase lower in pregnancy). Breastfeeding can continue after recovery.
mon: Ventilation, ECG, potassium in at-risk patients, end-tidal CO2 and temperature (malignant hyperthermia)
ix: Neostigmine, organophosphates, metoclopramide, ester local anaesthetics — prolonged block; Digoxin — arrhythmias; Volatile anaesthetics — malignant hyperthermia trigger; Aminoglycosides, magnesium — prolonged block
pearl: Scoline lives in the fridge — and is never given to a burns patient after the first day.

@neostigmine
frm: Injection 0.5 mg/mL, 2.5 mg/mL; tablets 15 mg (Prostigmin)
moa: Reversible acetylcholinesterase inhibitor (quaternary, does not cross the blood–brain barrier) → more acetylcholine at the neuromuscular junction and muscarinic sites.
ind: Reversal of non-depolarising neuromuscular block; Myasthenia gravis; Acute colonic pseudo-obstruction (Ogilvie syndrome); Postoperative urinary retention or ileus (rarely)
dose: Reversal: 0.05 mg/kg IV (usual 2.5 mg, max 5 mg) with glycopyrronium 0.01 mg/kg or atropine 0.02 mg/kg, once at least 2 train-of-four twitches are present | Myasthenia gravis (oral): 15–30 mg every 4–6 hours, adjusted to response | Myasthenia gravis (injection): 0.5–2.5 mg IM/SC as needed | Ogilvie syndrome: 2 mg IV over 3–5 minutes with cardiac monitoring and atropine ready
max: 5 mg IV for reversal; 375 mg/day orally (myasthenia)
tox: Cholinergic crisis: salivation, sweating, bronchospasm, bradycardia, vomiting, diarrhoea, muscle weakness and paralysis.
anti: Atropine IV (1–2 mg, repeat) for muscarinic effects; ventilatory support.
ade: Bradycardia; Salivation and sweating; Nausea and abdominal cramps; Diarrhoea; Increased bronchial secretions
sade: Severe bradycardia, heart block or asystole (if given without an antimuscarinic); Bronchospasm; Cholinergic crisis in myasthenia (overdose); Incomplete reversal of deep block (ceiling effect)
ci: Mechanical intestinal or urinary obstruction; Peritonitis; Hypersensitivity
prec: Always give with glycopyrronium or atropine for reversal; Asthma and COPD; Bradycardia, recent MI, arrhythmias; Epilepsy and parkinsonism; Recent bowel anastomosis
preg: May be used for myasthenia; IV doses may cause uterine contractions near term. Compatible with breastfeeding (watch the infant).
mon: Heart rate and ECG, train-of-four, respiratory function, myasthenia symptoms
ix: Suxamethonium — prolongs its block; Aminoglycosides, antimuscarinics — antagonise effect; Beta-blockers — additive bradycardia
pearl: Neostigmine has a ceiling — it cannot reverse a deep block; wait for at least two twitches.

@sugammadex
frm: Injection 100 mg/mL (2 mL, 5 mL vials) (Bridion)
moa: Modified gamma-cyclodextrin that encapsulates rocuronium (and vecuronium) molecules in plasma, creating a concentration gradient that pulls the drug off the neuromuscular junction; the complex is excreted by the kidney.
ind: Reversal of neuromuscular block induced by rocuronium or vecuronium (routine and immediate reversal)
dose: Moderate block (2 twitches on train-of-four): 2 mg/kg IV bolus | Deep block (1–2 post-tetanic counts): 4 mg/kg IV | Immediate reversal (3 minutes after rocuronium 1.2 mg/kg): 16 mg/kg IV | Children 2–17 years: 2 mg/kg for routine reversal | Use actual body weight; CrCl <30 mL/min not recommended
max: 16 mg/kg
tox: Well tolerated even at high doses; supportive care.
anti: No antidote needed; supportive care.
ade: Nausea and vomiting; Headache; Taste disturbance; Cough; Procedural hypotension
sade: Anaphylaxis and hypersensitivity; Marked bradycardia and cardiac arrest (rare); Recurrence of block with inadequate dose; Transient prolongation of aPTT/PT (bleeding with anticoagulants); Bronchospasm
ci: Hypersensitivity to sugammadex
prec: Re-paralysis within 24 hours needs a higher rocuronium dose or a non-steroidal blocker; Hormonal contraceptives — counts as a missed pill (backup for 7 days); Severe renal impairment; Patients on anticoagulants (bleeding monitoring)
preg: Limited data; use if needed. Considered compatible with breastfeeding.
mon: Train-of-four until full recovery, heart rate, ventilation, bleeding in anticoagulated patients
ix: Hormonal contraceptives (pill, implant, ring) — reduced effect; Toremifene, flucloxacillin, fusidic acid — may displace rocuronium and delay reversal; Rocuronium/vecuronium re-dosing — reduced effect within 24 hours
pearl: Tell every woman on hormonal contraception that sugammadex counts as a missed pill — use condoms for the next 7 days.

@thiopental
frm: Powder for injection 500 mg, 1 g vials (reconstituted to 25 mg/mL = 2.5%) (Pentothal)
moa: Ultra-short-acting barbiturate: enhances and directly activates GABA-A chloride channels; rapid loss of consciousness within one arm–brain circulation, with recovery due to redistribution (not metabolism) — accumulates with repeated doses; lowers cerebral metabolic rate and ICP.
ind: Induction of general anaesthesia; Refractory status epilepticus; Reduction of raised intracranial pressure (barbiturate coma)
dose: Induction (adults): 3–5 mg/kg IV of 2.5% solution over 10–15 seconds, titrated (elderly, shock: lower doses) | Children: 5–8 mg/kg IV (neonates 3–4 mg/kg) | Refractory status epilepticus: 3–5 mg/kg IV bolus, then 3–5 mg/kg/h infusion titrated to EEG burst suppression (ICU) | Raised ICP: 1.5–3.5 mg/kg bolus, repeat as needed
max: 500 mg for an induction dose (higher only with infusion in ICU)
tox: Apnoea, profound hypotension, prolonged coma (accumulation), hypothermia.
anti: No antidote. Airway, ventilation, fluids and vasopressors; supportive care.
ade: Hypotension; Apnoea; Cough, hiccups and laryngospasm; Bronchospasm (asthmatics)
sade: Intra-arterial injection — severe pain, arterial spasm, gangrene (emergency); Extravasation necrosis (pH ~10.5); Anaphylaxis; Acute porphyria crisis; Prolonged sedation after infusion
ci: Acute porphyria; No facilities to manage the airway; Status asthmaticus; Hypersensitivity to barbiturates
prec: Hypovolaemia, severe cardiac disease, myasthenia; Asthma; Hepatic and renal impairment; Elderly — smaller doses; Check IV line patency before injecting
preg: Crosses the placenta (neonatal depression); used for caesarean induction. Compatible with breastfeeding after recovery.
mon: Airway, ventilation, BP and ECG; EEG and levels during infusions; injection site
ix: Opioids, benzodiazepines, alcohol, other anaesthetics — additive depression; Acidic drugs (suxamethonium, vecuronium, some antibiotics) — precipitate in the same line; Antihypertensives — hypotension
pearl: Pain in the hand during thiopental injection may mean intra-arterial injection — stop immediately and leave the cannula in.

@bupivacaine
frm: Injection 0.25%, 0.5% (± adrenaline 1:200,000); heavy (hyperbaric) 0.5% in glucose 8% for spinal use (Marcaine, Heavy Marcaine)
moa: Long-acting amide local anaesthetic: blocks voltage-gated sodium channels in nerve membranes; highly lipid-soluble and protein-bound — long duration but more cardiotoxic than lidocaine.
ind: Local infiltration and peripheral nerve blocks; Epidural anaesthesia and labour analgesia; Spinal (intrathecal) anaesthesia — heavy 0.5%; Postoperative wound infiltration
dose: Infiltration / nerve block: 0.25–0.5%, max 2 mg/kg (150 mg) per dose | Spinal (heavy 0.5%): 2–4 mL (10–20 mg) intrathecally | Labour epidural: 0.0625–0.1% (often with fentanyl) by infusion or boluses | Surgical epidural: 0.5%, 10–20 mL in increments | Inject slowly in increments with frequent aspiration
max: 2 mg/kg (150 mg) per single dose; 400 mg in 24 hours
tox: Local anaesthetic systemic toxicity (LAST): perioral numbness, tinnitus, agitation, seizures, then arrhythmias, cardiovascular collapse — often resistant to resuscitation.
anti: Lipid emulsion 20%: 1.5 mL/kg IV bolus over 1 minute, then 15 mL/kg/h (repeat bolus up to twice, max 12 mL/kg); benzodiazepines for seizures; modified ACLS (small adrenaline doses).
ade: Hypotension (spinal/epidural); Bradycardia; Nausea and vomiting; Urinary retention; Back pain and shivering
sade: Local anaesthetic systemic toxicity; High or total spinal block; Spinal/epidural haematoma (with anticoagulants); Chondrolysis (intra-articular infusion); Methaemoglobinaemia (rare)
ci: Intravenous regional anaesthesia (Bier block); 0.75% concentration in obstetric epidurals; Hypersensitivity to amide local anaesthetics; Neuraxial: raised ICP, coagulopathy, infection at the injection site
prec: Aspirate before and during injection, give in increments; Cardiac disease, heart block; Hepatic impairment; Anticoagulants and antiplatelets (neuraxial timing rules); Elderly and debilitated; Keep resuscitation equipment and lipid emulsion available
preg: Widely used for labour and caesarean (0.75% contraindicated in obstetrics). Compatible with breastfeeding.
mon: ECG, BP, oxygen saturation, neurological signs of toxicity, level and spread of block
ix: Other local anaesthetics — additive toxicity (count total dose); Amiodarone and other antiarrhythmics — cardiotoxicity; Beta-blockers, CYP3A4/1A2 inhibitors — reduced clearance; Anticoagulants — neuraxial haematoma
pearl: Count every milligram of local anaesthetic given by every route — the toxic dose is cumulative.

@esmolol
frm: Injection 10 mg/mL (10 mL vial), premixed 2500 mg/250 mL (Brevibloc)
moa: Ultra-short-acting cardioselective (β1) beta-blocker: slows the sinus rate and AV-node conduction; hydrolysed by red-cell esterases — half-life about 9 minutes, effect gone 10–20 minutes after stopping.
ind: Rapid ventricular rate control in atrial fibrillation/flutter and other SVTs; Perioperative tachycardia and hypertension; Acute aortic dissection (heart-rate control, before a vasodilator); Thyrotoxic crisis (rate control)
dose: SVT / rate control: 500 mcg/kg IV over 1 minute, then 50 mcg/kg/min; if needed repeat the load and increase by 50 mcg/kg/min every 4 minutes | Perioperative (immediate control): 1 mg/kg IV over 30 seconds, then 150 mcg/kg/min, titrate | Aortic dissection: titrate to heart rate <60/min before starting vasodilators | Concentrations >10 mg/mL via a central line
max: 300 mcg/kg/min (200 mcg/kg/min usually enough for SVT)
tox: Hypotension, bradycardia, heart block, cardiogenic shock; bronchospasm.
anti: Stop the infusion (short half-life); atropine for bradycardia; glucagon, inotropes or pacing for severe cases.
ade: Hypotension (very common); Dizziness and somnolence; Nausea; Sweating; Infusion-site reactions
sade: Severe bradycardia and asystole; Bronchospasm; Acute heart failure; Extravasation necrosis (concentrated solution)
ci: Severe sinus bradycardia, heart block above first degree, sick sinus syndrome (without pacemaker); Cardiogenic shock and decompensated heart failure; Pulmonary hypertension; IV verapamil or diltiazem in the preceding hours; Hypersensitivity
prec: Asthma and COPD; Hypovolaemia; Diabetes (masks hypoglycaemia); Peripheral vascular disease; Renal impairment (accumulation of the acid metabolite with long infusions)
preg: Fetal bradycardia reported; use only if clearly needed. Very short half-life — breastfeeding acceptable after stopping.
mon: Continuous ECG, blood pressure and heart rate; infusion site; respiratory status
ix: IV verapamil, diltiazem — contraindicated together (asystole); Digoxin, amiodarone — additive bradycardia; Other antihypertensives — hypotension; Morphine — raised esmolol levels; Suxamethonium — slightly prolonged block
pearl: Esmolol's 9-minute half-life makes it the "test dose" beta-blocker — if the patient can't tolerate it, the effect wears off quickly.

@epoetin-alfa
frm: Pre-filled syringes 1000–40,000 IU (Eprex, Binocrit)
moa: Recombinant human erythropoietin: stimulates proliferation and differentiation of red-cell precursors in bone marrow → reticulocytosis in about 1 week and rising Hb over 2–6 weeks.
ind: Anaemia of chronic kidney disease (dialysis and non-dialysis); Anaemia from chemotherapy in non-myeloid cancers; Anaemia in HIV patients on zidovudine; Reduction of transfusion in elective orthopaedic surgery
dose: CKD (start): 50 IU/kg three times weekly IV/SC (or SC once weekly), adjust by about 25% at most every 4 weeks; target Hb 10–12 g/dL | Chemotherapy: 150 IU/kg SC three times weekly or 450 IU/kg (e.g., 40,000 IU) once weekly, while on chemotherapy | Surgery: 600 IU/kg SC weekly for 3 weeks before and on the day of surgery (with thromboprophylaxis) | Reduce the dose if Hb rises >1–2 g/dL in 4 weeks or exceeds 12 g/dL
max: Do not aim for Hb above 12 g/dL; stop in chemotherapy if no response after 8 weeks
tox: Polycythaemia, hypertension, thrombosis.
anti: No antidote. Withhold; phlebotomy if Hb very high; treat hypertension.
ade: Hypertension; Headache; Flu-like symptoms and arthralgia; Injection-site pain; Dizziness
sade: Thrombosis — stroke, MI, VTE, dialysis-access clotting; Pure red cell aplasia (anti-erythropoietin antibodies); Seizures; Hypertensive encephalopathy; Increased mortality and tumour progression with Hb targets >12 g/dL (boxed warning)
ci: Uncontrolled hypertension; Pure red cell aplasia after any erythropoietin; Surgical patients who cannot receive thromboprophylaxis; Hypersensitivity
prec: Correct iron deficiency first (ferritin >100 ng/mL, TSAT >20%) — give IV iron in dialysis; Epilepsy; Cancer — lowest dose to avoid transfusion; Ischaemic heart disease and stroke history
preg: Limited data; use if clearly needed. Not expected to pass into milk in meaningful amounts.
mon: Hb every 1–2 weeks after starting or dose change, then monthly; BP; iron status (ferritin, TSAT) every 3 months; reticulocytes if no response
ix: ACE inhibitors, ARBs — may blunt the response; Ciclosporin — levels may change as haematocrit rises; Iron — needed for response
pearl: Poor response to epoetin is usually iron deficiency — check ferritin and transferrin saturation before raising the dose.
"""

AR = r"""
@desmopressin
frm: أقراص 0.1، 0.2 ملغ؛ أقراص بتذوب تحت اللسان 60، 120، 240 ميكروغرام؛ بخاخ أنف 10 ميكروغرام/بخة؛ حقن 4 ميكروغرام/مل (Minirin، Nocdurna، DDAVP)
moa: نظير صناعي للفازوبريسين: ناهض انتقائي لمستقبلات V2، فبتزيد قنوات المي (أكوابورين-2) بالأنابيب الجامعة (تقليل البول)؛ ووريدياً بيحرر العامل الثامن وعامل فون ويلبراند من بطانة الأوعية؛ وتقريباً ما إله تأثير على V1 (ما بيرفع الضغط).
ind: السكري الكاذب المركزي; سلس البول الليلي الأولي (≥5 سنوات); التبول الليلي بسبب كثرة البول بالليل (البالغين); الهيموفيليا A الخفيفة وداء فون ويلبراند نوع 1 (وريدي، قبل الإجراءات أو مع النزيف); فحص قدرة الكلى على التركيز
dose: السكري الكاذب (فموي): 0.1 ملغ 3 مرات يومياً، والعادي 0.1–0.4 ملغ يومياً مقسمة (الذائب: 60 ميكروغرام 3 مرات يومياً، 120–720 ميكروغرام يومياً) | السكري الكاذب (حقن): 1–4 ميكروغرام وريدي/تحت الجلد مرة يومياً (الأطفال 0.4 ميكروغرام) | سلس البول الليلي: قرص 0.2 ملغ (أو ذائب 120 ميكروغرام) قبل النوم، لحد 0.4 ملغ (240 ميكروغرام)؛ وما في شرب من ساعة قبل لـ 8 ساعات بعد | الهيموفيليا A/فون ويلبراند: 0.3 ميكروغرام/كغ وريدي بـ 50 مل محلول ملحي على 15–30 دقيقة؛ ممكن تتكرر بعد 12–24 ساعة (بيقل مفعوله بعد 3–4 جرعات) | التبول الليلي (Nocdurna): النساء 25 ميكروغرام، الرجال 50 ميكروغرام تحت اللسان قبل النوم بساعة
max: 1.2 ملغ يومياً أقراص فموية (السكري الكاذب)؛ 0.4 ملغ (240 ميكروغرام ذائب) لسلس البول
tox: تسمم بالمي: نقص صوديوم، صداع، استفراغ، تشوش، تشنجات، غيبوبة.
anti: لا يوجد ترياق. وقّف الدواء وقلّل السوائل؛ ومحلول ملحي عالي التركيز (3%) للتشنجات أو نقص الصوديوم الشديد مع أعراض؛ وصحّح الصوديوم ببطء.
ade: صداع; ألم بطن وغثيان; احتقان أنف (البخاخ); احمرار الوجه (الوريدي); احتباس سوائل وزيادة وزن
sade: نقص الصوديوم وتشنجات (خصوصاً كبار السن والأطفال اللي بيشربوا كثير); جلطات (الوريدي، نادر); هبوط ضغط مع تسرّع قلب (الوريدي السريع); تفاعلات تحسسية
ci: العطش المفرط العادي أو النفسي; فشل القلب أو حالات بدها مدرات; نقص صوديوم معروف أو SIADH; القصور الكلوي المتوسط للشديد (تصفية أقل من 50) لسلس البول والتبول الليلي; داء فون ويلبراند نوع 2B (الوريدي)
prec: قلّل السوائل حول الجرعة (سلس البول، التبول الليلي); وقّفه مؤقتاً مع الاستفراغ أو الإسهال أو الحرارة أو الحر; العمر ≥65: افحص الصوديوم قبل البدء وبعده بفترة قصيرة; الصرع; التليف الكيسي; ارتفاع الضغط وأمراض الشرايين التاجية (الوريدي)
preg: بينستعمل للسكري الكاذب أثناء الحمل (تأثيره على الرحم قليل). كميات قليلة بالحليب، فمسموح بالرضاعة.
mon: الصوديوم (بالبداية، وخلال أسبوع وشهر عند كبار السن)، وتوازن السوائل والوزن، وكمية البول؛ ومستويات العامل الثامن/فون ويلبراند لاستعمالات النزيف
ix: الثيازيدات والـ SSRI وثلاثيات الحلقة والكاربامازيبين والكلوربرومازين ومضادات الالتهاب: بيزيد خطر نقص الصوديوم; اللوبيراميد: بيزيد امتصاص الديسموبريسين; الليثيوم والديميكلوسيكلين: بيقل مفعوله المضاد لإدرار البول
pearl: بسلس البول الليلي، قاعدة الشرب هي قاعدة الأمان: ما في شرب من ساعة قبل الجرعة لـ 8 ساعات بعدها.

@ivig
frm: محلول تسريب 5، 10، 20 غرام (5% أو 10%) (Octagam، Privigen، Kiovig، Intratect)
moa: غلوبولين مناعي IgG مجمّع من آلاف المتبرعين: بيعوّض الأجسام المضادة الناقصة (جرعة التعويض)، وبالجرعات العالية بيعدّل المناعة: بيحصر مستقبلات Fc بالبلاعم، وبيعادل الأجسام المضادة الذاتية، وبيثبط المتممة، وبيغيّر السيتوكينات.
ind: نقص المناعة الأولي (تعويض); نقص الصفائح المناعي (ITP) مع نزيف أو قبل عملية; داء كاواساكي; متلازمة غيلان باريه والاعتلال العصبي المزيل للميالين المزمن (CIDP); نوبة الوهن العضلي الوبيل; نقص الغلوبولين الثانوي (ابيضاض الدم الليمفاوي المزمن، الورم النقوي) مع التهابات; الاعتلال العصبي الحركي متعدد البؤر
dose: التعويض (نقص المناعة): 0.4–0.8 غرام/كغ كل 3–4 أسابيع، حسب مستوى IgG قبل الجرعة | نقص الصفائح المناعي: 1 غرام/كغ باليوم الأول (وتتكرر باليوم 2–3 إذا لزم) أو 0.4 غرام/كغ يومياً لمدة 5 أيام | داء كاواساكي: 2 غرام/كغ جرعة وحدة على 10–12 ساعة مع الأسبرين | غيلان باريه/نوبة الوهن العضلي: 0.4 غرام/كغ يومياً لمدة 5 أيام (المجموع 2 غرام/كغ) | التسريب: ابدأ ببطء (حوالي 0.5–1 مل/كغ/ساعة) وزِد كل 30 دقيقة حسب التحمل؛ وبالسمنة الجرعة حسب الوزن المثالي أو المعدّل
max: 2 غرام/كغ لكل كورس علاج
tox: زيادة حجم السوائل، لزوجة دم عالية، جلطات، أذية كلوية حادة.
anti: لا يوجد ترياق. وقّف أو بطّئ التسريب؛ وعلاج داعم (مدرات لزيادة السوائل، أدرينالين للتأق).
ade: صداع; حرارة وقشعريرة; احمرار; آلام عضلات وظهر; غثيان; تعب
sade: جلطات: جلطة قلبية ودماغية وجلطات وريدية (تحذير صندوقي); أذية كلوية حادة، غالباً مع المستحضرات اللي فيها سكروز (تحذير صندوقي); تأق (نقص IgA مع أجسام مضادة لـ IgA); التهاب سحايا عقيم; فقر دم انحلالي; أذية رئوية حادة مرتبطة بنقل الدم (TRALI)
ci: فرط الحساسية للغلوبولين المناعي البشري; نقص IgA مع أجسام مضادة لـ IgA وتفاعل سابق; حسب المستحضر: فرط البرولين بالدم (المثبّت بالبرولين)، عدم تحمل الفركتوز الوراثي (السوربيتول)
prec: رطّب المريض قبل التسريب; أبطأ سرعة ممكنة مع خطر الجلطات أو الكلى (كبار السن، السكري، الإنتان، لزوجة الدم، الإستروجين); المستحضرات مش بديل لبعض، سجّل الاسم ورقم التشغيلة; أدوية قبل التسريب (باراسيتامول، مضاد هيستامين) إذا صار تفاعل سابق; نقص صوديوم كاذب وفحوصات مصلية إيجابية كاذبة بعد التسريب
preg: بينستعمل إذا لزم (بيعبر المشيمة غالباً بالثلث الأخير). مسموح بالرضاعة.
mon: العلامات الحيوية أثناء التسريب، ووظائف الكلى وكمية البول، والهيموغلوبين (انحلال الدم)، وعلامات الجلطات، ومستوى IgG قبل الجرعة (التعويض)
ix: اللقاحات الحية المضعفة (الحصبة، جدري الماء): بتقل الاستجابة، أجّلها 3 شهور (لحد 11 شهر بعد 2 غرام/كغ); المدرات العروية: تجنّبها مع نقص السوائل (خطر على الكلى); الفحوصات المصلية: الأجسام المضادة المنقولة بتعطي نتائج إيجابية كاذبة
pearl: معظم تفاعلات الـ IVIG مرتبطة بالسرعة؛ ابدأ ببطء، وزِد كل 30 دقيقة، وبطّئ مع أول صداع أو قشعريرة.

@phenobarbital
frm: أقراص 15، 30، 60، 100 ملغ؛ إكسير 15 ملغ/5 مل؛ حقن 200 ملغ/مل، 100 ملغ/مل (Luminal، Gardenal)
moa: باربيتورات طويل المفعول: بيطوّل فتح قناة الكلورايد بمستقبل GABA-A (وبالجرعات العالية بيفتحها مباشرة) وبيقلل تأثير الغلوتامات؛ عمر نصفه 75–120 ساعة بالبالغين؛ ومحفّز قوي لإنزيمات الكبد.
ind: نوبات الصرع المعممة التوترية الرمعية والبؤرية; الحالة الصرعية (لما البنزوديازيبينات وأدوية الخط الثاني تفشل); تشنجات حديثي الولادة (خط أول); انسحاب الكحول (ببعض البروتوكولات)
dose: الصرع (البالغين): 60–180 ملغ مرة يومياً بالليل | الأطفال (الصرع): 1–1.5 ملغ/كغ مرتين يومياً، وتزيد لـ 2.5–4 ملغ/كغ يومياً | الحالة الصرعية: 15–20 ملغ/كغ وريدي (مخفف 1:10) بسرعة لا تتعدى 100 ملغ/دقيقة (بريطانيا: 10 ملغ/كغ، أقصى 1 غرام) | تشنجات حديثي الولادة: 20 ملغ/كغ وريدي تحميل (و10 ملغ/كغ زيادة إذا لزم)، بعدين 2.5–5 ملغ/كغ مرة يومياً | المستوى المطلوب 15–40 ملغ/لتر؛ والثبات بياخذ 2–3 أسابيع
max: 180 ملغ يومياً فموي للبالغين؛ 1 غرام كجرعة تحميل وريدية وحدة
tox: من نعاس لغيبوبة عميقة، تثبيط تنفس، هبوط ضغط، انخفاض حرارة، فقاعات جلدية؛ وبتطول بسبب عمر النصف الطويل.
anti: لا يوجد ترياق. مجرى الهواء والتنفس؛ وفحم فعال متكرر؛ وقلونة البول؛ وغسيل كلوي بالحالات الشديدة.
ade: نعاس وخمول; ترنّح ودوخة; بطء التفكير والذاكرة; فرط نشاط وعصبية عكسية عند الأطفال وكبار السن; اكتئاب
sade: تثبيط تنفس وهبوط ضغط (الوريدي); متلازمة ستيفنز جونسون وTEN وDRESS; اعتماد مع تشنجات انسحابية إذا توقف فجأة; فقر دم ضخم الأرومات (نقص الفولات); تلين العظام (نقص فيتامين د); أفكار انتحارية
ci: البورفيريا الحادة المتقطعة; تثبيط تنفس شديد; القصور الكبدي الشديد; فرط الحساسية للباربيتورات
prec: لا توقفه فجأة أبداً (خفّفه على أسابيع); كبار السن (سقوط، تشوش); الأطفال (تأثير على السلوك والتعلم); الاكتئاب; القصور الكلوي والكبدي; الوريدي: ببطء ومع تجهيزات الإنعاش
preg: مشوّه للأجنة (تشوهات قلبية، شفة وحلق مشقوق)؛ وانسحاب ونزيف نقص فيتامين K عند المولود، فأعطِ المولود فيتامين K؛ يكمل بس إذا هو الخيار الأفضل، مع حمض الفوليك 5 ملغ. بيطلع بالحليب، فراقب نعاس الرضيع.
mon: مستوى الدواء، وضبط النوبات، والنعاس، وسرعة التنفس والضغط أثناء التحميل الوريدي، ووظائف الكبد، والفولات وفيتامين د وصحة العظام مع الاستعمال الطويل
ix: محفّز إنزيمات قوي: بينزّل الوارفارين ومضادات التخثر الحديثة وحبوب منع الحمل (فشل) والكورتيزون والسيكلوسبورين والتاكروليموس وكثير من أدوية الإيدز ومضادات الصرع الثانية; الفالبروات: بيرفع مستوى الفينوباربيتال; الكحول والأفيونات والبنزوديازيبينات: تثبيط تنفس إضافي; الفينيتوين: تغيرات مش متوقعة بمستوى الاثنين
pearl: الفينوباربيتال بيفشّل حبوب منع الحمل؛ السيدة اللي عليه بدها لولب نحاسي أو حقنة أو لولب هرموني.

@cisatracurium
frm: حقن 2 ملغ/مل (5، 10 مل)، 5 ملغ/مل (30 مل) (Nimbex)
moa: مرخي عضلات غير مزيل للاستقطاب (بنزيل أيزوكوينولين): حاصر تنافسي لمستقبلات النيكوتين بالصفيحة الحركية؛ بيتكسّر بتفكك هوفمان (حسب الـ pH والحرارة)، فما بيعتمد على الكلى والكبد؛ وإفرازه للهيستامين قليل.
ind: تسهيل التنبيب الرغامي; إرخاء العضلات أثناء العمليات; التنفس الاصطناعي بالعناية المركزة (مثل متلازمة الضائقة التنفسية الحادة الشديدة المبكرة)
dose: التنبيب: 0.15 ملغ/كغ وريدي (ظروف منيحة خلال ~دقيقتين، ومدة سريرية ~55 دقيقة) | الاستمرار (العمليات): 0.03 ملغ/كغ دفعات أو تسريب 1–2 ميكروغرام/كغ/دقيقة (0.06–0.12 ملغ/كغ/ساعة) | تسريب العناية المركزة: حوالي 3 ميكروغرام/كغ/دقيقة (المدى 0.5–10)، يتعدل حسب TOF | الأطفال من شهر لـ 12 سنة: 0.1–0.15 ملغ/كغ وريدي | بدون تعديل بالفشل الكلوي أو الكبدي
max: ما في حد أقصى ثابت؛ يتعدل حسب TOF (الهدف 1–2 نبضة بالعناية المركزة)
tox: شلل مطوّل وتوقف تنفس.
anti: نيوستيغمين 0.05 ملغ/كغ مع غلايكوبيرونيوم أو أتروبين لما يبلّش التعافي التلقائي؛ وتنفس اصطناعي لحد التعافي (السوغاماديكس ما بيعكس السيساتراكوريوم).
ade: بطء قلب; هبوط ضغط; احمرار وطفح (نادر); تشنج قصبي (نادر)
sade: تأق; ضعف مطوّل واعتلال عضلي مكتسب بالعناية المركزة (تسريب طويل، خصوصاً مع الكورتيزون); وعي أثناء الشلل إذا التهدئة مش كافية; تراكم اللودانوسين (خطر تشنجات، نظري مع التسريب الطويل كثير)
ci: فرط الحساسية للسيساتراكوريوم أو الأتراكوريوم أو حمض البنزين سلفونيك; الاستعمال بدون تجهيزات للتنبيب والتنفس الاصطناعي
prec: ما إله تأثير مهدئ أو مسكن، فدايماً لازم تهدئة كافية; الوهن العضلي الوبيل وأمراض الأعصاب والعضلات (حساسية عالية كثير); الحروق (مقاومة); اضطرابات الحموضة والأملاح وانخفاض الحرارة; يحفظ بالثلاجة
preg: يُستعمل إذا لزم (ما بيعبر المشيمة بكميات مهمة). التعرض قصير، فالرضاعة بتكمل بعد التعافي.
mon: TOF (منبه العصب الطرفي)، والتنفس والأكسجة، وعمق التهدئة، والحرارة
ix: المخدرات المتطايرة والأمينوغليكوزيدات والبوليميكسينات والكليندامايسين والمغنيسيوم والليثيوم: بيقووا الحصر; الفينيتوين أو الكاربامازيبين (مزمن): مقاومة (بده جرعات أعلى); النيوستيغمين: عكس الحصر
pearl: تفكك هوفمان بيخلي السيساتراكوريوم مرخي العضلات المفضل بالفشل الكلوي أو الكبدي.

@rocuronium
frm: حقن 10 ملغ/مل (فيال 5، 10 مل) (Esmeron، Zemuron)
moa: مرخي عضلات غير مزيل للاستقطاب من الستيرويدات الأمينية، سريع البداية؛ حاصر تنافسي لمستقبلات النيكوتين بالصفيحة؛ بيطلع غالباً عن طريق الكبد (الصفرا)، وبينعكس بتغليفه بالسوغاماديكس.
ind: التنبيب العادي والسريع (RSI); إرخاء العضلات أثناء العمليات; تسهيل التنفس الاصطناعي بالعناية المركزة
dose: التنبيب: 0.6 ملغ/كغ وريدي (ظروف منيحة خلال 60–90 ثانية، ومدة ~30–40 دقيقة) | التنبيب السريع: 1–1.2 ملغ/كغ وريدي (ظروف خلال ~60 ثانية) | الاستمرار: 0.15 ملغ/كغ دفعات أو تسريب 0.3–0.6 ملغ/كغ/ساعة | الأطفال: نفس الملغ/كغ متل البالغين (بداية أسرع عند الرضّع) | السمنة: الجرعة حسب الوزن المثالي؛ القصور الكبدي أو كبار السن: مدة أطول
max: 1.2 ملغ/كغ للتنبيب؛ والتسريب يتعدل حسب TOF
tox: شلل مطوّل وتوقف تنفس.
anti: سوغاماديكس: 2 ملغ/كغ (نبضتين)، 4 ملغ/كغ (حصر عميق، 1–2 عدّ بعد التكزز)، 16 ملغ/كغ للعكس الفوري بعد 1.2 ملغ/كغ؛ أو نيوستيغمين مع غلايكوبيرونيوم لما يبلّش التعافي.
ade: ألم مكان الحقن; تسرّع قلب خفيف; هبوط ضغط; طفح
sade: تأق (من أعلى النسب بين مرخيات العضلات); حصر مطوّل بأمراض الكبد أو الصفرا; اعتلال عضلي مكتسب بالعناية المركزة مع التسريب الطويل والكورتيزون; وعي أثناء الشلل إذا التهدئة مش كافية
ci: فرط الحساسية للروكورونيوم أو البروميد; الاستعمال بدون تجهيزات لمجرى الهواء والتنفس الاصطناعي
prec: ما إله تأثير مهدئ أو مسكن; أمراض الكبد والصفرا; الوهن العضلي الوبيل; انخفاض الحرارة والحماض ونقص البوتاسيوم (بيطوّلوا الحصر); الحروق (مقاومة); يحفظ بالثلاجة (أو 12 أسبوع بحرارة الغرفة)
preg: بينستعمل بالقيصرية (عبوره للمشيمة قليل). مسموح بالرضاعة بعد التعافي.
mon: TOF، والتنفس والأكسجة، وعمق التهدئة، والدورة الدموية
ix: المخدرات المتطايرة والأمينوغليكوزيدات والمغنيسيوم والبوليميكسينات والليثيوم: بيقووا الحصر; الكورتيزون (طويل): اعتلال عضلي; الفينيتوين والكاربامازيبين (مزمن): مقاومة; السوغاماديكس: تغليف وعكس الحصر
pearl: الروكورونيوم 1.2 ملغ/كغ مع توفر السوغاماديكس هو البديل المعتمد لما السكسينيل كولين ممنوع.

@suxamethonium
frm: حقن 50 ملغ/مل (أمبولة 2 مل = 100 ملغ) (Scoline، Anectine؛ سكسينيل كولين)
moa: مرخي عضلات مزيل للاستقطاب: بيرتبط بمستقبلات النيكوتين بالصفيحة وبيعمل إزالة استقطاب مستمرة (رجفان عضلي، بعدين شلل رخو)؛ بيتكسّر بالبلازما بالكولين إستيراز الكاذب، فبيبلّش خلال 30–60 ثانية ومدته 5–10 دقائق.
ind: التنبيب السريع (RSI); إجراءات قصيرة بدها شلل قصير (مثل تشنج الحنجرة، العلاج بالصدمة الكهربائية)
dose: البالغين: 1–1.5 ملغ/كغ وريدي | الأطفال: 2 ملغ/كغ وريدي (الرضّع لحد 2–3 ملغ/كغ)، وفكّر بأتروبين قبله | عضلي (بدون وريد): 3–4 ملغ/كغ، أقصى 150 ملغ | تشنج الحنجرة: 0.1–0.5 ملغ/كغ وريدي (أو 4 ملغ/كغ عضلي) | تجنّب تكرار الجرعات (بطء قلب، حصر من الطور الثاني)
max: 150 ملغ كجرعة وحدة
tox: توقف تنفس مطوّل (نقص الكولين إستيراز الكاذب، حصر الطور الثاني).
anti: ما في عاكس؛ تنفس اصطناعي وتهدئة لحد التعافي؛ والنيوستيغمين ما بينستعمل (ممكن يعمّق حصر الطور الأول)؛ وبلازما طازجة مجمدة أو كولين إستيراز بتوقف التنفس المطوّل (أخصائي).
ade: رجفان عضلي; ألم عضلات بعد العملية; ارتفاع ضغط العين والمعدة والجمجمة; بطء قلب (الأطفال، الجرعات المتكررة); زيادة اللعاب
sade: فرط الحرارة الخبيث (مع المخدرات المتطايرة، والعلاج دانترولين); ارتفاع بوتاسيوم مهدد للحياة وتوقف قلب (الحروق، إصابات السحق، فقدان التعصيب، اعتلالات العضلات، عدم الحركة الطويل); تشنج العضلة الماضغة; تأق (سبب شائع بالتخدير); توقف تنفس مطوّل
ci: تاريخ شخصي أو عائلي لفرط الحرارة الخبيث; ارتفاع البوتاسيوم; الحروق أو الإصابات الكبيرة أو السحق بعد 24–72 ساعة; فقدان التعصيب (إصابة الحبل الشوكي، الجلطة الدماغية) وضمور العضلات الوراثي; عدم الحركة الطويل
prec: نقص الكولين إستيراز الكاذب (وراثي، أمراض كبد، حمل، مبيدات فوسفورية); إصابة العين النافذة; الأطفال (خطر توقف قلب من ارتفاع البوتاسيوم باعتلال عضلي مش مشخّص); يحفظ بالثلاجة
preg: بينستعمل روتينياً لتنبيب القيصرية (الكولين إستيراز الكاذب أقل بالحمل). الرضاعة بتكمل بعد التعافي.
mon: التنفس، وتخطيط القلب، والبوتاسيوم عند اللي عندهم خطورة، وثاني أكسيد الكربون بالزفير والحرارة (فرط الحرارة الخبيث)
ix: النيوستيغمين والمبيدات الفوسفورية والميتوكلوبراميد ومخدرات الإستر الموضعية: حصر أطول; الديجوكسين: اضطراب نظم; المخدرات المتطايرة: محرّض لفرط الحرارة الخبيث; الأمينوغليكوزيدات والمغنيسيوم: حصر أطول
pearl: السكولين مكانه بالثلاجة، وما بينعطى لمريض حروق بعد أول يوم أبداً.

@neostigmine
frm: حقن 0.5 ملغ/مل، 2.5 ملغ/مل؛ أقراص 15 ملغ (Prostigmin)
moa: مثبط عكوس لإنزيم أسيتيل كولين إستيراز (رباعي، ما بيعبر حاجز الدماغ)، فبيزيد الأسيتيل كولين بالموصل العصبي العضلي والمستقبلات الموسكارينية.
ind: عكس الحصر العصبي العضلي غير المزيل للاستقطاب; الوهن العضلي الوبيل; الانسداد الكاذب الحاد بالقولون (متلازمة أوجيلفي); احتباس البول أو شلل الأمعاء بعد العمليات (نادراً)
dose: عكس الحصر: 0.05 ملغ/كغ وريدي (العادي 2.5 ملغ، أقصى 5 ملغ) مع غلايكوبيرونيوم 0.01 ملغ/كغ أو أتروبين 0.02 ملغ/كغ، لما يكون في على الأقل نبضتين بـ TOF | الوهن العضلي (فموي): 15–30 ملغ كل 4–6 ساعات حسب الاستجابة | الوهن العضلي (حقن): 0.5–2.5 ملغ عضلي/تحت الجلد حسب الحاجة | متلازمة أوجيلفي: 2 ملغ وريدي على 3–5 دقائق مع مراقبة القلب والأتروبين جاهز
max: 5 ملغ وريدي لعكس الحصر؛ 375 ملغ يومياً فموي (الوهن العضلي)
tox: أزمة كولينية: لعاب، تعرّق، تشنج قصبي، بطء قلب، استفراغ، إسهال، ضعف عضلات وشلل.
anti: أتروبين وريدي (1–2 ملغ وتتكرر) للتأثيرات الموسكارينية؛ ودعم التنفس.
ade: بطء قلب; لعاب وتعرّق; غثيان ومغص; إسهال; زيادة الإفرازات القصبية
sade: بطء قلب شديد أو إحصار قلبي أو توقف قلب (إذا انعطى بدون مضاد موسكاريني); تشنج قصبي; أزمة كولينية بالوهن العضلي (جرعة زايدة); عكس غير كامل للحصر العميق (سقف تأثير)
ci: انسداد ميكانيكي بالأمعاء أو المسالك البولية; التهاب الصفاق; فرط الحساسية
prec: دايماً مع غلايكوبيرونيوم أو أتروبين بعكس الحصر; الربو والانسداد الرئوي المزمن; بطء القلب والجلطة الحديثة واضطراب النظم; الصرع والباركنسون; مفاغرة أمعاء حديثة
preg: ممكن يُستعمل للوهن العضلي؛ والجرعات الوريدية ممكن تعمل انقباضات رحم قرب الولادة. مسموح بالرضاعة (راقب الرضيع).
mon: النبض وتخطيط القلب، وTOF، ووظيفة التنفس، وأعراض الوهن العضلي
ix: السكسينيل كولين: بيطوّل حصره; الأمينوغليكوزيدات ومضادات الموسكارين: بتعاكس مفعوله; حاصرات بيتا: بطء قلب إضافي
pearl: النيوستيغمين إله سقف، وما بيقدر يعكس الحصر العميق؛ استنى نبضتين على الأقل.

@sugammadex
frm: حقن 100 ملغ/مل (فيال 2 مل، 5 مل) (Bridion)
moa: غاما سيكلودكسترين معدّل بيغلّف جزيئات الروكورونيوم (والفيكورونيوم) بالبلازما، فبيعمل فرق تركيز بيسحب الدواء من الموصل العصبي العضلي؛ والمعقد بيطلع عن طريق الكلى.
ind: عكس الحصر العصبي العضلي من الروكورونيوم أو الفيكورونيوم (عكس روتيني وفوري)
dose: حصر متوسط (نبضتين بـ TOF): 2 ملغ/كغ وريدي دفعة | حصر عميق (1–2 عدّ بعد التكزز): 4 ملغ/كغ وريدي | عكس فوري (بعد 3 دقائق من روكورونيوم 1.2 ملغ/كغ): 16 ملغ/كغ وريدي | الأطفال 2–17 سنة: 2 ملغ/كغ للعكس الروتيني | حسب الوزن الفعلي؛ وتصفية أقل من 30 مش منصوح
max: 16 ملغ/كغ
tox: متحمَّل منيح حتى بجرعات عالية؛ علاج داعم.
anti: ما بده ترياق؛ علاج داعم.
ade: غثيان واستفراغ; صداع; تغير بالطعم; سعال; هبوط ضغط أثناء الإجراء
sade: تأق وفرط حساسية; بطء قلب شديد وتوقف قلب (نادر); رجوع الحصر إذا الجرعة مش كافية; إطالة مؤقتة لـ aPTT/PT (نزيف مع مضادات التخثر); تشنج قصبي
ci: فرط الحساسية للسوغاماديكس
prec: إعادة الشلل خلال 24 ساعة بدها جرعة روكورونيوم أعلى أو مرخي غير ستيرويدي; موانع الحمل الهرمونية: بيعتبر متل نسيان حبة (وسيلة إضافية 7 أيام); القصور الكلوي الشديد; المرضى على مضادات تخثر (مراقبة النزيف)
preg: البيانات محدودة؛ يُستعمل إذا لزم. يعتبر مسموح بالرضاعة.
mon: TOF لحد التعافي الكامل، والنبض، والتنفس، والنزيف عند المرضى على مضادات تخثر
ix: موانع الحمل الهرمونية (حبوب، غرسة، حلقة): بيقل مفعولها; التوريميفين والفلوكلوكساسيلين وحمض الفوسيديك: ممكن يزيحوا الروكورونيوم ويأخروا العكس; إعادة الروكورونيوم/الفيكورونيوم: مفعول أقل خلال 24 ساعة
pearl: قول لكل سيدة على مانع حمل هرموني إن السوغاماديكس متل نسيان حبة؛ تستعمل واقي لـ 7 أيام الجاية.

@thiopental
frm: بودرة للحقن 500 ملغ، 1 غرام (تُحضّر 25 ملغ/مل = 2.5%) (Pentothal)
moa: باربيتورات قصير المفعول جداً: بيقوّي وبيفعّل مباشرة قنوات الكلورايد بـ GABA-A؛ فقدان وعي سريع خلال دورة دموية وحدة من الذراع للدماغ، والصحوة بسبب إعادة التوزيع (مش الاستقلاب)، فبيتراكم مع تكرار الجرعات؛ وبيقلل استهلاك الدماغ وضغط الجمجمة.
ind: بدء التخدير العام; الحالة الصرعية المقاومة; تخفيض ضغط الجمجمة المرتفع (غيبوبة الباربيتورات)
dose: البدء (البالغين): 3–5 ملغ/كغ وريدي من محلول 2.5% على 10–15 ثانية، وتتعدل (كبار السن والصدمة: جرعات أقل) | الأطفال: 5–8 ملغ/كغ وريدي (حديثي الولادة 3–4 ملغ/كغ) | الحالة الصرعية المقاومة: 3–5 ملغ/كغ وريدي دفعة، بعدين تسريب 3–5 ملغ/كغ/ساعة يتعدل لكبت الانفجار بتخطيط الدماغ (العناية المركزة) | ضغط الجمجمة المرتفع: 1.5–3.5 ملغ/كغ دفعة، وتتكرر حسب الحاجة
max: 500 ملغ لجرعة البدء (أعلى بس مع التسريب بالعناية المركزة)
tox: توقف تنفس، هبوط ضغط شديد، غيبوبة مطوّلة (تراكم)، انخفاض حرارة.
anti: لا يوجد ترياق. مجرى الهواء والتنفس والسوائل ورافعات الضغط؛ وعلاج داعم.
ade: هبوط ضغط; توقف تنفس; سعال وفواق وتشنج حنجرة; تشنج قصبي (مرضى الربو)
sade: الحقن داخل الشريان: ألم شديد وتشنج شرياني وغرغرينا (طوارئ); تنخر عند التسرب خارج الوريد (pH ~10.5); تأق; نوبة بورفيريا حادة; تهدئة مطوّلة بعد التسريب
ci: البورفيريا الحادة; ما في تجهيزات لمجرى الهواء; الحالة الربوية; فرط الحساسية للباربيتورات
prec: نقص السوائل وأمراض القلب الشديدة والوهن العضلي; الربو; القصور الكبدي والكلوي; كبار السن: جرعات أقل; تأكد إن الوريد سالك قبل الحقن
preg: بيعبر المشيمة (تثبيط المولود)؛ وبينستعمل لبدء تخدير القيصرية. مسموح بالرضاعة بعد التعافي.
mon: مجرى الهواء والتنفس والضغط وتخطيط القلب؛ وتخطيط الدماغ والمستويات أثناء التسريب؛ ومكان الحقن
ix: الأفيونات والبنزوديازيبينات والكحول والمخدرات الثانية: تثبيط إضافي; الأدوية الحامضية (السكسينيل كولين، الفيكورونيوم، بعض المضادات الحيوية): بتترسب بنفس الخط; أدوية الضغط: هبوط ضغط
pearl: ألم باليد أثناء حقن الثيوبنتال ممكن يعني حقن داخل الشريان؛ وقّف فوراً وخلي الكانيولا مكانها.

@bupivacaine
frm: حقن 0.25%، 0.5% (مع أو بدون أدرينالين 1:200,000)؛ الثقيل 0.5% بغلوكوز 8% للتخدير النخاعي (Marcaine، Heavy Marcaine)
moa: مخدر موضعي أميدي طويل المفعول: بيحصر قنوات الصوديوم الفولتية بأغشية الأعصاب؛ ذواب بالدهون ومرتبط بالبروتين كثير، فمدته طويلة بس سميته على القلب أكثر من الليدوكايين.
ind: الحقن الموضعي وحصر الأعصاب الطرفية; التخدير فوق الجافية وتسكين الولادة; التخدير النخاعي (داخل القراب): الثقيل 0.5%; حقن الجرح بعد العملية
dose: الحقن الموضعي/حصر الأعصاب: 0.25–0.5%، أقصى 2 ملغ/كغ (150 ملغ) بالجرعة | النخاعي (الثقيل 0.5%): 2–4 مل (10–20 ملغ) داخل القراب | تسكين الولادة فوق الجافية: 0.0625–0.1% (غالباً مع الفنتانيل) تسريب أو دفعات | التخدير الجراحي فوق الجافية: 0.5%، 10–20 مل على دفعات | احقن ببطء على دفعات مع السحب المتكرر
max: 2 ملغ/كغ (150 ملغ) للجرعة الوحدة؛ 400 ملغ خلال 24 ساعة
tox: سمية المخدر الموضعي الجهازية (LAST): خدر حول الفم، طنين، هيجان، تشنجات، بعدين اضطراب نظم وانهيار قلبي وعائي، وغالباً مقاوم للإنعاش.
anti: مستحلب دهني 20%: 1.5 مل/كغ وريدي دفعة على دقيقة، بعدين 15 مل/كغ/ساعة (تتكرر الدفعة لحد مرتين، أقصى 12 مل/كغ)؛ وبنزوديازيبينات للتشنجات؛ وإنعاش متقدم معدّل (جرعات أدرينالين صغيرة).
ade: هبوط ضغط (النخاعي/فوق الجافية); بطء قلب; غثيان واستفراغ; احتباس بول; ألم ظهر ورجفة
sade: سمية المخدر الموضعي الجهازية; حصر نخاعي عالي أو كامل; ورم دموي شوكي/فوق الجافية (مع مضادات التخثر); تحلل الغضروف (التسريب داخل المفصل); ميتهيموغلوبين الدم (نادر)
ci: التخدير الوريدي الموضعي (حصر بير); تركيز 0.75% بفوق الجافية للولادة; فرط الحساسية للمخدرات الموضعية الأميدية; النخاعي: ارتفاع ضغط الجمجمة، اضطراب التخثر، التهاب بمكان الحقن
prec: اسحب قبل وأثناء الحقن، وأعطِ على دفعات; أمراض القلب والإحصار القلبي; القصور الكبدي; مضادات التخثر والصفائح (قواعد التوقيت للنخاعي); كبار السن والضعفاء; خلي تجهيزات الإنعاش والمستحلب الدهني جاهزين
preg: بينستعمل كثير للولادة والقيصرية (0.75% ممنوع بالتوليد). مسموح بالرضاعة.
mon: تخطيط القلب، والضغط، وتشبع الأكسجين، والعلامات العصبية للسمية، ومستوى وانتشار الحصر
ix: المخدرات الموضعية الثانية: سمية إضافية (عدّ الجرعة الكلية); الأميودارون ومضادات اضطراب النظم الثانية: سمية قلبية; حاصرات بيتا ومثبطات CYP3A4/1A2: بيقل طرحه; مضادات التخثر: ورم دموي نخاعي
pearl: عدّ كل ملغ مخدر موضعي انعطى من كل الطرق؛ الجرعة السامة تراكمية.

@esmolol
frm: حقن 10 ملغ/مل (فيال 10 مل)، جاهز 2500 ملغ/250 مل (Brevibloc)
moa: حاصر بيتا انتقائي (β1) قصير المفعول جداً: بيبطّئ نبض الجيب والتوصيل بالعقدة الأذينية البطينية؛ بيتحلل بإستيرازات كريات الدم الحمراء، فعمر نصفه حوالي 9 دقائق، ومفعوله بيروح بعد 10–20 دقيقة من الإيقاف.
ind: ضبط سريع لسرعة البطين بالرجفان/الرفرفة الأذينية وتسرّع القلب فوق البطيني الثاني; تسرّع القلب وارتفاع الضغط حول العمليات; تسلخ الأبهر الحاد (ضبط النبض قبل موسّع الأوعية); العاصفة الدرقية (ضبط النبض)
dose: تسرّع فوق البطيني/ضبط السرعة: 500 ميكروغرام/كغ وريدي على دقيقة، بعدين 50 ميكروغرام/كغ/دقيقة؛ وإذا لزم كرر التحميل وزِد 50 ميكروغرام/كغ/دقيقة كل 4 دقائق | حول العمليات (ضبط فوري): 1 ملغ/كغ وريدي على 30 ثانية، بعدين 150 ميكروغرام/كغ/دقيقة ويتعدل | تسلخ الأبهر: يتعدل لنبض أقل من 60 قبل بدء موسّعات الأوعية | التراكيز فوق 10 ملغ/مل عن طريق خط مركزي
max: 300 ميكروغرام/كغ/دقيقة (غالباً 200 بتكفي لتسرّع القلب فوق البطيني)
tox: هبوط ضغط، بطء قلب، إحصار قلبي، صدمة قلبية؛ وتشنج قصبي.
anti: وقّف التسريب (عمر نصفه قصير)؛ أتروبين لبطء القلب؛ وغلوكاغون أو مقويات قلب أو منظم نبض بالحالات الشديدة.
ade: هبوط ضغط (شائع كثير); دوخة ونعاس; غثيان; تعرّق; تفاعلات مكان التسريب
sade: بطء قلب شديد وتوقف قلب; تشنج قصبي; فشل قلب حاد; تنخر عند التسرب (المحلول المركز)
ci: بطء جيبي شديد، إحصار قلبي أعلى من الدرجة الأولى، متلازمة العقدة الجيبية المريضة (بدون منظم نبض); الصدمة القلبية وفشل القلب غير المعاوض; ارتفاع ضغط الشريان الرئوي; فيراباميل أو ديلتيازيم وريدي بالساعات اللي قبل; فرط الحساسية
prec: الربو والانسداد الرئوي المزمن; نقص السوائل; السكري (بيخفي هبوط السكر); أمراض الأوعية الطرفية; القصور الكلوي (تراكم المستقلب الحامضي مع التسريب الطويل)
preg: تبلّغ عن بطء قلب الجنين؛ يُستعمل بس إذا لزم بوضوح. عمر نصفه قصير كثير، فالرضاعة مقبولة بعد الإيقاف.
mon: تخطيط قلب مستمر، والضغط والنبض، ومكان التسريب، والحالة التنفسية
ix: الفيراباميل والديلتيازيم الوريدي: ممنوع سوا (توقف قلب); الديجوكسين والأميودارون: بطء قلب إضافي; أدوية الضغط الثانية: هبوط ضغط; المورفين: بيرفع مستوى الإسمولول; السكسينيل كولين: حصر أطول شوي
pearl: عمر نصف الإسمولول (9 دقائق) بيخليه حاصر بيتا "التجربة"؛ إذا المريض ما تحمّله، مفعوله بيروح بسرعة.

@epoetin-alfa
frm: حقن جاهزة 1000–40,000 وحدة (Eprex، Binocrit)
moa: إريثروبويتين بشري مأشوب: بيحفّز تكاثر وتمايز سلائف كريات الدم الحمراء بنخاع العظم، فبترتفع الشبكيات خلال أسبوع والهيموغلوبين خلال 2–6 أسابيع.
ind: فقر الدم بمرض الكلى المزمن (غسيل أو بدون); فقر الدم من العلاج الكيماوي بالسرطانات غير النخاعية; فقر الدم عند مرضى الإيدز على الزيدوفودين; تقليل نقل الدم بعمليات العظام المخططة
dose: الكلى (البداية): 50 وحدة/كغ 3 مرات أسبوعياً وريدي/تحت الجلد (أو تحت الجلد مرة أسبوعياً)، وتتعدل حوالي 25% كحد أقصى كل 4 أسابيع؛ والهدف هيموغلوبين 10–12 غ/دسل | العلاج الكيماوي: 150 وحدة/كغ تحت الجلد 3 مرات أسبوعياً أو 450 وحدة/كغ (مثلاً 40,000 وحدة) مرة أسبوعياً، أثناء الكيماوي | العمليات: 600 وحدة/كغ تحت الجلد أسبوعياً لمدة 3 أسابيع قبل ويوم العملية (مع وقاية من الجلطات) | خفّف الجرعة إذا الهيموغلوبين ارتفع أكثر من 1–2 غ/دسل خلال 4 أسابيع أو تعدى 12 غ/دسل
max: لا تستهدف هيموغلوبين فوق 12 غ/دسل؛ وقّفه بالكيماوي إذا ما في استجابة بعد 8 أسابيع
tox: كثرة الكريات الحمراء، ارتفاع ضغط، جلطات.
anti: لا يوجد ترياق. وقّفه مؤقتاً؛ وفصد دم إذا الهيموغلوبين عالي كثير؛ وعالج الضغط.
ade: ارتفاع الضغط; صداع; أعراض شبيهة بالإنفلونزا وألم مفاصل; ألم مكان الحقن; دوخة
sade: جلطات: دماغية وقلبية ووريدية وتجلط وصلة الغسيل; عدم تنسج الكريات الحمراء الصرف (أجسام مضادة للإريثروبويتين); تشنجات; اعتلال دماغي من ارتفاع الضغط; زيادة الوفيات وتطور الأورام مع استهداف هيموغلوبين فوق 12 غ/دسل (تحذير صندوقي)
ci: ارتفاع ضغط غير مضبوط; عدم تنسج الكريات الحمراء الصرف بعد أي إريثروبويتين; مرضى العمليات اللي ما بيقدروا ياخذوا وقاية من الجلطات; فرط الحساسية
prec: صحّح نقص الحديد أول (فيريتين فوق 100، تشبع الترانسفيرين فوق 20%)، وحديد وريدي بالغسيل; الصرع; السرطان: أقل جرعة لتجنب نقل الدم; تاريخ مرض قلب إقفاري أو جلطة دماغية
preg: البيانات محدودة؛ يُستعمل إذا لزم بوضوح. مش متوقع يطلع بالحليب بكميات مهمة.
mon: الهيموغلوبين كل 1–2 أسبوع بعد البدء أو تغيير الجرعة، بعدين شهرياً؛ والضغط؛ وحالة الحديد (فيريتين، تشبع الترانسفيرين) كل 3 شهور؛ والشبكيات إذا ما في استجابة
ix: مثبطات ACE وحاصرات ARB: ممكن تضعّف الاستجابة; السيكلوسبورين: مستواه ممكن يتغير لما يرتفع الهيماتوكريت; الحديد: لازم للاستجابة
pearl: ضعف الاستجابة للإريثروبويتين غالباً سببه نقص الحديد؛ افحص الفيريتين وتشبع الترانسفيرين قبل ما ترفع الجرعة.
"""
