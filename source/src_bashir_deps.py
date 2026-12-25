# Al-Bashir Hospital – medicines stocked by department (from the ward inventory sheets, Dec 2026)
# The original internal-medicine ward list stays in src_bashir.py (department "im"); the IM clinics list is merged into it
# (lines below marked "im"), and items the ward list already has are dropped at build time.
# dep|section|label (as on the sheet, spelling corrected)|generic id ("-" = not a medicine / not identified)|form|note ("EN§AR")
DEPS = [
    ('im', 'Internal medicine (ward & clinics)', 'الباطني (القسم والعيادات)'),
    ('icu', 'Intensive care (ICU)', 'العناية المركزة'),
    ('er', 'Emergency', 'الطوارئ'),
    ('gyn', 'Obstetrics & gynaecology', 'النسائية والتوليد'),
    ('ped', 'Paediatrics', 'الأطفال'),
    ('surg', 'Surgery', 'الجراحة'),
]

BASHIR2 = r"""
icu|tab|Alfacalcidol 0.25 mcg|alfacalcidol|cap|
icu|tab|Alfacalcidol 1 mcg|alfacalcidol|cap|
icu|tab|Allopurinol 100 mg|allopurinol|tab|
icu|tab|Amiodarone 200 mg|amiodarone|tab|
icu|tab|Amlodipine 5 mg|amlodipine|tab|
icu|tab|Aspirin|aspirin|tab|
icu|tab|Atorvastatin 20 mg|atorvastatin|tab|
icu|tab|Azithromycin|azithromycin|tab|
icu|tab|Betahistine|betahistine|tab|
icu|tab|Bisacodyl|bisacodyl|tab|
icu|tab|Bisoprolol|bisoprolol|tab|
icu|tab|Bromazepam 3 mg|bromazepam|tab|
icu|tab|Calcium carbonate|calcium-carbonate|tab|
icu|tab|Candesartan 16 mg|candesartan|tab|
icu|tab|Carbamazepine 200 mg|carbamazepine|tab|
icu|tab|Carbimazole 5 mg|carbimazole|tab|
icu|tab|Carvedilol 6.25 mg|carvedilol|tab|
icu|tab|Ciprofloxacin|ciprofloxacin|tab|
icu|tab|Clopidogrel 75 mg|clopidogrel|tab|
icu|tab|Colchicine|colchicine|tab|
icu|tab|Ciclosporin 25 mg|cyclosporine|cap|
icu|tab|Ciclosporin 50 mg|cyclosporine|cap|
icu|tab|Ciclosporin 100 mg|cyclosporine|cap|
icu|tab|Desmopressin 60 mcg|desmopressin|tab|
icu|tab|Digoxin 0.25 mg|digoxin|tab|
icu|tab|Diltiazem 90 mg|diltiazem|tab|
icu|tab|Doxycycline|doxycycline|cap|
icu|tab|Enalapril 5 mg|enalapril|tab|
icu|tab|Famotidine 40 mg|famotidine|tab|
icu|tab|Fenofibrate 200 mg|fenofibrate|cap|
icu|tab|Ferrous gluconate|ferrous-gluconate|tab|
icu|tab|Fluconazole 150 mg|fluconazole|cap|
icu|tab|Folic acid 5 mg|folic-acid|tab|
icu|tab|Gabapentin|gabapentin|cap|
icu|tab|Valsartan / Hydrochlorothiazide|valsartan-hctz|tab|
icu|tab|Indapamide 1.5 mg|indapamide|tab|
icu|tab|Isosorbide 20 mg|isosorbide-mononitrate|tab|Written "Isosorbide 20" – assumed mononitrate (ISMN); confirm§مكتوب "Isosorbide 20"، وافترضت أنه أحادي النترات (ISMN)؛ يحتاج تأكيد
icu|tab|Lansoprazole 30 mg|lansoprazole|cap|
icu|tab|Levetiracetam 500 mg|levetiracetam|tab|
icu|tab|Levofloxacin 500 mg|levofloxacin|tab|
icu|tab|Levothyroxine 50 mcg|levothyroxine|tab|
icu|tab|Levodopa / Carbidopa|carbidopa-levodopa|tab|
icu|tab|Methyldopa|methyldopa|tab|
icu|tab|Metoprolol|metoprolol|tab|
icu|tab|Metronidazole|metronidazole|tab|
icu|tab|Moxonidine 0.4 mg|moxonidine|tab|
icu|tab|Mycophenolic acid 360 mg|mycophenolic-acid|tab|
icu|tab|Mycophenolate 500 mg|mycophenolate-mofetil|tab|Written "Mycophenolic 500 mg" – 500 mg tablets are mycophenolate mofetil; confirm§مكتوب "Mycophenolic 500 mg"، وأقراص 500 ملغ هي ميكوفينولات موفيتيل؛ يحتاج تأكيد
icu|tab|Nifedipine|nifedipine|tab|
icu|tab|Nimodipine 30 mg|nimodipine|tab|
icu|tab|Prednisolone 5 mg|prednisolone|tab|
icu|tab|Propranolol 10 mg|propranolol|tab|
icu|tab|Rivaroxaban 10 mg|rivaroxaban|tab|
icu|tab|Rivaroxaban 15 mg|rivaroxaban|tab|
icu|tab|Rivaroxaban 20 mg|rivaroxaban|tab|
icu|tab|Sacubitril / Valsartan 50 mg|sacubitril-valsartan|tab|
icu|tab|Simethicone|simethicone|tab|
icu|tab|Sodium valproate 500 mg|valproate|tab|
icu|tab|Sodium bicarbonate|sodium-bicarbonate|tab|
icu|tab|Spironolactone 25 mg|spironolactone|tab|
icu|tab|Sulfamethoxazole / Trimethoprim|co-trimoxazole|tab|
icu|tab|Tacrolimus 1 mg|tacrolimus|cap|
icu|tab|Tacrolimus 3 mg|tacrolimus|cap|
icu|tab|Tamsulosin 0.4 mg|tamsulosin|cap|
icu|tab|Trimetazidine 35 mg|trimetazidine|tab|
icu|tab|Valganciclovir 450 mg|valganciclovir|tab|
icu|tab|Valsartan 160 mg|valsartan|tab|
icu|tab|Vitamin B complex|vitamin-b-complex|tab|
icu|tab|Voriconazole 200 mg|voriconazole|tab|
icu|tab|Warfarin 5 mg|warfarin|tab|
icu|tab|Pyridostigmine|pyridostigmine|tab|
icu|tab|Azathioprine|azathioprine|tab|
icu|tab|Ticagrelor 90 mg|ticagrelor|tab|
icu|tab|Hepa-Merz sachets (L-ornithine L-aspartate)|lola|sach|
icu|tab|Hydroxyurea|hydroxyurea|cap|
icu|tab|Doxazosin 4 mg|doxazosin|tab|
icu|inj|Acyclovir|acyclovir|inj|
icu|inj|Acetylcysteine|acetylcysteine|inj|
icu|inj|Adenosine|adenosine|inj|
icu|inj|Albumin|albumin|inj|
icu|inj|Amikacin|amikacin|inj|
icu|inj|Amino acids 10%|amino-acids|fluid|
icu|inj|Aminophylline|aminophylline|inj|
icu|inj|Amiodarone|amiodarone|inj|
icu|inj|Amphotericin B|amphotericin-b|inj|
icu|inj|Anidulafungin|anidulafungin|inj|
icu|inj|Snake antivenom|snake-antivenom|inj|
icu|inj|Atracurium|atracurium|inj|
icu|inj|Atropine|atropine|inj|
icu|inj|Ceftazidime / Avibactam|ceftazidime-avibactam|inj|
icu|inj|Bemiparin 3500 IU|bemiparin|inj|
icu|inj|Bemiparin 10000 IU|bemiparin|inj|
icu|inj|Calcium gluconate|calcium-gluconate|inj|
icu|inj|Caspofungin|caspofungin|inj|
icu|inj|Cefepime 1 g|cefepime|inj|
icu|inj|Ceftazidime|ceftazidime|inj|
icu|inj|Ceftolozane / Tazobactam|ceftolozane-tazobactam|inj|
icu|inj|Ceftriaxone|ceftriaxone|inj|
icu|inj|Chlorpheniramine|chlorpheniramine|inj|
icu|inj|Imipenem / Cilastatin|imipenem-cilastatin|inj|
icu|inj|Cisatracurium|cisatracurium|inj|
icu|inj|Colomycin 1 million IU (Colistimethate)|colistimethate|inj|
icu|inj|Darbepoetin alfa|darbepoetin|inj|
icu|inj|Dexamethasone|dexamethasone|inj|
icu|inj|Diclofenac|diclofenac|inj|
icu|inj|Diazepam|diazepam|inj|
icu|inj|Digoxin|digoxin|inj|
icu|inj|Dobutamine|dobutamine|inj|
icu|inj|Dopamine|dopamine|inj|
icu|inj|Enoxaparin 4000 IU|enoxaparin|inj|
icu|inj|Enoxaparin 6000 IU|enoxaparin|inj|
icu|inj|Enoxaparin 8000 IU|enoxaparin|inj|
icu|inj|Epinephrine (adrenaline)|adrenaline|inj|
icu|inj|Epoetin alfa 4000 IU|epoetin-alfa|inj|
icu|inj|Ertapenem|ertapenem|inj|
icu|inj|Esmolol|esmolol|inj|
icu|inj|Factor VIIa|factor-viia|inj|
icu|inj|Filgrastim|filgrastim|inj|
icu|inj|Fluconazole|fluconazole|inj|
icu|inj|Furosemide|furosemide|inj|
icu|inj|Gentamicin|gentamicin|inj|
icu|inj|Haloperidol 5 mg|haloperidol|inj|
icu|inj|Heparin 5000 IU|heparin|inj|
icu|inj|Hydralazine|hydralazine|inj|
icu|inj|Hydrocortisone|hydrocortisone|inj|
icu|inj|IVIG 10 g|ivig|inj|
icu|inj|IVIG 5 g|ivig|inj|
icu|inj|Tresiba (insulin degludec)|insulin-degludec|inj|
icu|inj|Mixtard (isophane / regular insulin)|insulin-nph-regular|inj|
icu|inj|Toujeo (insulin glargine 300 units/mL)|insulin-glargine|inj|
icu|inj|Actrapid (regular insulin)|insulin-regular|inj|
icu|inj|Intralipid (lipid emulsion)|lipid-emulsion|fluid|
icu|inj|Iron dextran|iron-dextran|inj|
icu|inj|Isavuconazole|isavuconazole|inj|
icu|inj|Labetalol|labetalol|inj|
icu|inj|Levetiracetam|levetiracetam|inj|
icu|inj|Levofloxacin|levofloxacin|inj|
icu|inj|Lidocaine|lidocaine|inj|
icu|inj|Linezolid|linezolid|inj|
icu|inj|Hepa-Merz (L-ornithine L-aspartate)|lola|inj|
icu|inj|Magnesium sulfate|magnesium-sulfate|inj|
icu|inj|Mannitol|mannitol|fluid|
icu|inj|Meropenem 1 g|meropenem|inj|
icu|inj|Meropenem 500 mg|meropenem|inj|Written "Meropenem 500gm" in the source list – the vial is 500 mg§مكتوب "Meropenem 500gm" بالقائمة، والفيال 500 ملغ
icu|inj|Methylprednisolone 500 mg|methylprednisolone|inj|
icu|inj|Metoclopramide|metoclopramide|inj|
icu|inj|Metoprolol|metoprolol|inj|
icu|inj|Metronidazole|metronidazole|inj|
icu|inj|Midazolam|midazolam|inj|
icu|inj|Micafungin|micafungin|inj|
icu|inj|Nitroglycerin|nitroglycerin|inj|
icu|inj|Norepinephrine|norepinephrine|inj|
icu|inj|Octreotide 0.1 mg|octreotide|inj|Written "0.1mcg" in the source list – the ampoule is 0.1 mg (100 mcg)§مكتوب "0.1mcg" بالقائمة، والأمبولة 0.1 ملغ (100 ميكروغرام)
icu|inj|Omeprazole|omeprazole|inj|
icu|inj|Ondansetron|ondansetron|inj|
icu|inj|Paracetamol|paracetamol|inj|
icu|inj|Phenobarbital|phenobarbital|inj|
icu|inj|Phenytoin|phenytoin|inj|
icu|inj|Phytonadione (vitamin K) 2 mg|phytonadione|inj|
icu|inj|Phytonadione (vitamin K) 10 mg|phytonadione|inj|
icu|inj|Piperacillin / Tazobactam|piperacillin-tazobactam|inj|
icu|inj|Potassium chloride 13.4%|potassium-chloride|inj|Concentrated potassium chloride – high-alert, always dilute§كلوريد البوتاسيوم المركز، دواء عالي الخطورة، لازم يتخفف دايماً
icu|inj|Propofol|propofol|inj|
icu|inj|Sodium bicarbonate|sodium-bicarbonate|inj|
icu|inj|Sodium valproate|valproate|inj|
icu|inj|Streptokinase|streptokinase|inj|
icu|inj|Teicoplanin|teicoplanin|inj|
icu|inj|Thiopental|thiopental|inj|
icu|inj|Tigecycline|tigecycline|inj|
icu|inj|Tinzaparin 4500 IU|tinzaparin|inj|
icu|inj|Tinzaparin 10000 IU|tinzaparin|inj|
icu|inj|Tinzaparin 20000 IU|tinzaparin|inj|
icu|inj|Tranexamic acid|tranexamic-acid|inj|
icu|inj|Vancomycin|vancomycin|inj|
icu|inj|Vitamin B12|vitamin-b12|inj|
icu|inj|Vitamin B complex|vitamin-b-complex|inj|
icu|inj|Tirofiban|tirofiban|inj|
icu|inj|Rocuronium|rocuronium|inj|
icu|inj|Ketamine|ketamine|inj|
icu|misc|Budesonide nebuliser|budesonide|inh|
icu|misc|Chloramphenicol eye ointment|chloramphenicol|eye|
icu|misc|Fucidin (fusidic acid)|fusidic-acid|top|
icu|misc|Ipratropium / Salbutamol nebuliser|ipratropium-salbutamol|inh|
icu|misc|Lactulose syrup|lactulose|syr|
icu|misc|Lidocaine gel|lidocaine|top|
icu|misc|Miconazole oral gel|miconazole|top|
icu|misc|Potassium gluconate syrup|potassium-gluconate|syr|
icu|misc|Salbutamol nebuliser solution|salbutamol|inh|
icu|misc|Silverin cream (silver sulfadiazine)|silver-sulfadiazine|top|
icu|misc|Hypertonic saline 3%|sodium-chloride|fluid|Hypertonic saline – high-alert§محلول ملحي عالي التركيز، دواء عالي الخطورة
icu|misc|Phosphate enema|sodium-phosphate-enema|other|
icu|misc|Glycerin suppositories|glycerol|supp|
icu|misc|Fortrans (macrogol)|macrogol|sach|
icu|misc|NovoFine pen needles|-|other|Medical supply§مستلزم طبي
icu|misc|Dialysis solution|-|other|Dialysis fluid – not listed as a medicine§محلول غسيل كلوي، مش مدرج كدواء
icu|misc|Bactazon ointment (nitrofurazone)|nitrofurazone|top|
gyn|tab|Amoxicillin capsules|amoxicillin|cap|
gyn|tab|Ampicillin capsules|ampicillin|cap|
gyn|tab|Amoclan (amoxicillin / clavulanate)|amoxicillin-clavulanate|tab|
gyn|tab|Allerfin (chlorpheniramine)|chlorpheniramine|tab|
gyn|tab|Aldomet (methyldopa)|methyldopa|tab|
gyn|tab|Adalat (nifedipine)|nifedipine|tab|
gyn|tab|Aspirin|aspirin|tab|
gyn|tab|Angiotec 10 mg (enalapril)|enalapril|tab|
gyn|tab|Aminor (norethisterone)|norethisterone|tab|
gyn|tab|Brufen (ibuprofen)|ibuprofen|tab|
gyn|tab|Ciprofloxacin|ciprofloxacin|tab|
gyn|tab|Cephalexin|cephalexin|cap|
gyn|tab|Concor 5 mg (bisoprolol)|bisoprolol|tab|
gyn|tab|Cytotec 200 mcg (misoprostol)|misoprostol|tab|
gyn|tab|Calcium 500 mg|calcium-carbonate|tab|
gyn|tab|Diovan 160 mg (valsartan)|valsartan|tab|
gyn|tab|Doxydar 100 mg (doxycycline)|doxycycline|cap|
gyn|tab|Dalacin 150 mg (clindamycin)|clindamycin|cap|
gyn|tab|Dostinex 0.5 mg (cabergoline)|cabergoline|tab|
gyn|tab|Duphaston 10 mg (dydrogesterone)|dydrogesterone|tab|
gyn|tab|Co-Diovan 160/12.5 mg (valsartan / hydrochlorothiazide)|valsartan-hctz|tab|
gyn|tab|Diclogesic (diclofenac)|diclofenac|tab|
gyn|tab|Famodar 40 mg (famotidine)|famotidine|tab|
gyn|tab|Flagyl (metronidazole)|metronidazole|tab|
gyn|tab|Ferrous gluconate|ferrous-gluconate|tab|
gyn|tab|Folic acid 5 mg|folic-acid|tab|
gyn|tab|Glucophage 850 mg (metformin)|metformin|tab|
gyn|tab|Hypoten 50 mg (atenolol)|atenolol|tab|
gyn|tab|Inderal (propranolol)|propranolol|tab|
gyn|tab|Klacid (clarithromycin)|clarithromycin|tab|
gyn|tab|Keppra (levetiracetam)|levetiracetam|tab|
gyn|tab|Lasix (furosemide)|furosemide|tab|
gyn|tab|Lansoprazole capsules|lansoprazole|cap|
gyn|tab|Norvasc (amlodipine)|amlodipine|tab|
gyn|tab|Omeprazole|omeprazole|cap|
gyn|tab|Prednisolone|prednisolone|tab|
gyn|tab|Revanin (paracetamol)|paracetamol|tab|
gyn|tab|Panda (paracetamol)|paracetamol|tab|
gyn|tab|Thyroxine 100 mcg|levothyroxine|tab|
gyn|tab|Thyroxine 50 mcg|levothyroxine|tab|
gyn|tab|Tamiflu 75 mg (oseltamivir)|oseltamivir|cap|
gyn|tab|Tavanic 500 mg (levofloxacin)|levofloxacin|tab|
gyn|tab|Vesicare 5 mg (solifenacin)|solifenacin|tab|
gyn|tab|Warfarin 5 mg|warfarin|tab|
gyn|tab|Zinnat 500 mg (cefuroxime)|cefuroxime|tab|
gyn|tab|Zomax (azithromycin)|azithromycin|cap|
gyn|tab|Vitamin K oral|phytonadione|other|
gyn|inj|Adrenaline|adrenaline|inj|
gyn|inj|Allerfin (chlorpheniramine)|chlorpheniramine|inj|
gyn|inj|Amikacin|amikacin|inj|
gyn|inj|Aminophylline|aminophylline|inj|
gyn|inj|Ampicillin vial|ampicillin|inj|
gyn|inj|Anti-D immunoglobulin|anti-d-ig|inj|
gyn|inj|Atropine|atropine|inj|
gyn|inj|Adenosine|adenosine|inj|
gyn|inj|Buscopan (hyoscine butylbromide)|hyoscine-butylbromide|inj|
gyn|inj|Cefazolin 1 g|cefazolin|inj|
gyn|inj|Calcium gluconate|calcium-gluconate|inj|
gyn|inj|Claforan (cefotaxime)|cefotaxime|inj|
gyn|inj|Cordarone (amiodarone)|amiodarone|inj|
gyn|inj|Clexane 4000 IU pre-filled syringe (enoxaparin)|enoxaparin|inj|
gyn|inj|Cosmofer (iron dextran)|iron-dextran|inj|
gyn|inj|Dexamethasone|dexamethasone|inj|
gyn|inj|Digoxin|digoxin|inj|
gyn|inj|Dopamine|dopamine|inj|
gyn|inj|Hibor 3500 IU (bemiparin)|bemiparin|inj|
gyn|inj|Decapeptyl 3.75 mg (triptorelin)|triptorelin|inj|
gyn|inj|Diprivan (propofol)|propofol|inj|
gyn|inj|IVIG 10 g|ivig|inj|
gyn|inj|IVIG 5 g|ivig|inj|
gyn|inj|Innohep 10,000 IU vial (tinzaparin)|tinzaparin|inj|
gyn|inj|Innohep 4500 IU pre-filled syringe (tinzaparin)|tinzaparin|inj|
gyn|inj|Ketamine|ketamine|inj|
gyn|inj|Potassium chloride|potassium-chloride|inj|Concentrated potassium chloride – high-alert, always dilute§كلوريد البوتاسيوم المركز، دواء عالي الخطورة، لازم يتخفف دايماً
gyn|inj|Lasix (furosemide)|furosemide|inj|
gyn|inj|Magnesium sulfate|magnesium-sulfate|inj|
gyn|inj|Nimbex (cisatracurium)|cisatracurium|inj|
gyn|inj|Perfalgan (paracetamol IV)|paracetamol|inj|
gyn|inj|Scoline (suxamethonium)|suxamethonium|inj|
gyn|inj|Syntocinon (oxytocin)|oxytocin|inj|
gyn|inj|Primolut Depot (hydroxyprogesterone caproate)|hydroxyprogesterone|inj|
gyn|inj|Plasil (metoclopramide)|metoclopramide|inj|
gyn|inj|Tienam (imipenem / cilastatin)|imipenem-cilastatin|inj|
gyn|inj|Tracrium (atracurium)|atracurium|inj|
gyn|inj|Vancomycin|vancomycin|inj|
gyn|inj|Pregnyl 5000 IU (hCG)|hcg|inj|
gyn|inj|Voltaren (diclofenac)|diclofenac|inj|
gyn|inj|Noradrenaline (norepinephrine)|norepinephrine|inj|
gyn|inj|Teicoplanin 200 mg|teicoplanin|inj|
gyn|inj|Tresiba pen (insulin degludec)|insulin-degludec|inj|
gyn|inj|Zofran (ondansetron)|ondansetron|inj|
gyn|inj|Xylocaine 2% (lidocaine)|lidocaine|inj|
gyn|inj|Labetalol|labetalol|inj|
gyn|inj|Dormicum (midazolam)|midazolam|inj|
gyn|inj|Ephedrine|ephedrine|inj|
gyn|inj|Esmeron (rocuronium)|rocuronium|inj|
gyn|inj|Factor VIIa|factor-viia|inj|
gyn|inj|Flagyl IV (metronidazole)|metronidazole|inj|
gyn|inj|Fortum 1 g (ceftazidime)|ceftazidime|inj|
gyn|inj|Gentamicin|gentamicin|inj|
gyn|inj|Heparin 25,000 IU|heparin|inj|
gyn|inj|Human albumin|albumin|inj|
gyn|inj|Hydralazine|hydralazine|inj|
gyn|inj|Hydrocortisone|hydrocortisone|inj|
gyn|inj|Hepatitis B vaccine|hbv-vaccine|inj|
gyn|inj|Marcaine (bupivacaine)|bupivacaine|inj|
gyn|inj|Heavy Marcaine (hyperbaric bupivacaine)|bupivacaine|inj|
gyn|inj|Halothane|halothane|inh|
gyn|inj|Sevoflurane|sevoflurane|inh|
gyn|inj|Mixtard (isophane / regular insulin)|insulin-nph-regular|inj|
gyn|inj|Regular insulin (plain)|insulin-regular|inj|
gyn|inj|Invanz (ertapenem)|ertapenem|inj|
gyn|inj|Tigecycline 50 mg|tigecycline|inj|
gyn|inj|Methergin (methylergometrine)|ergometrine|inj|
gyn|inj|Methotrexate 50 mg|methotrexate|inj|
gyn|inj|Methylprednisolone 500 mg|methylprednisolone|inj|
gyn|inj|Meropenem vial|meropenem|inj|
gyn|inj|Metoprolol|metoprolol|inj|
gyn|inj|Nitrocine (nitroglycerin)|nitroglycerin|inj|
gyn|inj|Prostigmin (neostigmine)|neostigmine|inj|
gyn|inj|Colistin vial (colistimethate)|colistimethate|inj|
gyn|inj|Pabal (carbetocin)|carbetocin|inj|
gyn|inj|Pridone injection|-|inj|Written "Pridone inj" – not identified; please confirm the product§مكتوب "Pridone inj"، ما قدرت أحدده؛ يحتاج تأكيد اسم المستحضر
gyn|inj|Tazocin (piperacillin / tazobactam)|piperacillin-tazobactam|inj|
gyn|inj|Tavanic IV (levofloxacin)|levofloxacin|inj|
gyn|inj|Tranexamic acid|tranexamic-acid|inj|
gyn|inj|Valium (diazepam)|diazepam|inj|
gyn|inj|Vitamin K|phytonadione|inj|
gyn|inj|Sodium bicarbonate|sodium-bicarbonate|inj|
gyn|inj|Omeprazole IV|omeprazole|inj|
gyn|inj|Zinacef 750 mg (cefuroxime)|cefuroxime|inj|
gyn|inj|Zinacef 1.5 g (cefuroxime)|cefuroxime|inj|
gyn|inj|Menopur 75 IU (menotrophin)|menotrophin|inj|
gyn|inj|Rocephin 1 g (ceftriaxone)|ceftriaxone|inj|
gyn|inj|Vitamin B complex|vitamin-b-complex|inj|
gyn|misc|Prostin E2 vaginal (dinoprostone)|dinoprostone|supp|
gyn|misc|Propess vaginal insert (dinoprostone)|dinoprostone|supp|
gyn|misc|Diclogesic 100 mg suppositories (diclofenac)|diclofenac|supp|
gyn|misc|Cyclogest 400 mg pessaries (progesterone)|progesterone|supp|
gyn|misc|Utrogestan 200 mg (progesterone)|progesterone|cap|
gyn|misc|Glycerin suppositories|glycerol|supp|
gyn|misc|Ramlac syrup (lactulose)|lactulose|syr|
gyn|misc|Sopa-K syrup (potassium gluconate)|potassium-gluconate|syr|
gyn|misc|Mycoheal cream (miconazole)|miconazole|top|
gyn|misc|Mycoheal vaginal ovules (miconazole)|miconazole|supp|
gyn|misc|Betaval cream (betamethasone)|betamethasone|top|
gyn|misc|Fucidin cream (fusidic acid)|fusidic-acid|top|
gyn|misc|MEBO ointment|b-sitosterol|top|
gyn|misc|Contractubex gel|contractubex|top|
gyn|misc|Xylocaine gel (lidocaine)|lidocaine|top|
gyn|misc|Xylocaine spray (lidocaine)|lidocaine|top|
gyn|misc|Phosphate enema|sodium-phosphate-enema|other|
gyn|misc|Combivent nebuliser (ipratropium / salbutamol)|ipratropium-salbutamol|inh|
gyn|misc|Pulmicort nebuliser (budesonide)|budesonide|inh|
gyn|misc|Ventolin inhaler (salbutamol)|salbutamol|inh|
gyn|misc|Ventolin nebuliser solution (salbutamol)|salbutamol|inh|
gyn|misc|Ringer's lactate|ringer-lactate|fluid|
gyn|misc|Normal saline 0.9%|sodium-chloride|fluid|
gyn|misc|Dextrose 5% (G/W)|dextrose|fluid|
ped|tab|Adalat 20 mg (nifedipine)|nifedipine|tab|
ped|tab|Aldactone 25 mg (spironolactone)|spironolactone|tab|
ped|tab|Allerfin (chlorpheniramine)|chlorpheniramine|tab|
ped|tab|Amoclan 375 mg (amoxicillin / clavulanate)|amoxicillin-clavulanate|tab|
ped|tab|Amoclan 625 mg (amoxicillin / clavulanate)|amoxicillin-clavulanate|tab|
ped|tab|Amoxil 500 mg (amoxicillin)|amoxicillin|cap|
ped|tab|Angiotec 5 mg (enalapril)|enalapril|tab|
ped|tab|Angiotec 10 mg (enalapril)|enalapril|tab|
ped|tab|Baby aspirin 100 mg|aspirin|tab|
ped|tab|Balkatrin (co-trimoxazole)|co-trimoxazole|tab|
ped|tab|Brufen 400 mg (ibuprofen)|ibuprofen|tab|
ped|tab|Bufferin (buffered aspirin)|aspirin|tab|
ped|tab|Calcium carbonate|calcium-carbonate|tab|
ped|tab|Capoten 25 mg (captopril)|captopril|tab|
ped|tab|Capoten 50 mg (captopril)|captopril|tab|
ped|tab|Cephadar 500 mg (cephalexin)|cephalexin|cap|
ped|tab|Colchicine|colchicine|tab|
ped|tab|Convulex 150 mg (valproate)|valproate|cap|
ped|tab|Convulex 200 mg (valproate)|valproate|cap|
ped|tab|Convulex 300 mg (valproate)|valproate|cap|
ped|tab|Convulex 500 mg (valproate)|valproate|cap|
ped|tab|Depakine Chrono (valproate)|valproate|tab|
ped|tab|Creon (pancrelipase)|pancrelipase|cap|
ped|tab|Digoxin|digoxin|tab|
ped|tab|Dilatrend 6.25 mg (carvedilol)|carvedilol|tab|
ped|tab|Ditropan (oxybutynin)|oxybutynin|tab|
ped|tab|Famodar 40 mg (famotidine)|famotidine|tab|
ped|tab|Flagyl 250 mg (metronidazole)|metronidazole|tab|
ped|tab|Flagyl 500 mg (metronidazole)|metronidazole|tab|
ped|tab|Folic acid|folic-acid|tab|
ped|tab|Hydrocortisone tablets|hydrocortisone|tab|Written "H. Contison 250 mg" in the source list – verify the strength§مكتوب "H. Contison 250 mg" بالقائمة، تأكد من التركيز
ped|tab|Inderal 10 mg (propranolol)|propranolol|tab|
ped|tab|Inderal 40 mg (propranolol)|propranolol|tab|
ped|tab|Iron tablets|ferrous-sulfate|tab|
ped|tab|Keppra 250 mg (levetiracetam)|levetiracetam|tab|
ped|tab|Keppra 500 mg (levetiracetam)|levetiracetam|tab|
ped|tab|Lamictal 25 mg (lamotrigine)|lamotrigine|tab|
ped|tab|Lamictal 50 mg (lamotrigine)|lamotrigine|tab|
ped|tab|Lansoprazole 30 mg|lansoprazole|cap|
ped|tab|Lasix (furosemide)|furosemide|tab|
ped|tab|Luminal 30 mg (phenobarbital)|phenobarbital|tab|
ped|tab|Luminal 60 mg (phenobarbital)|phenobarbital|tab|
ped|tab|Minirin 60 mcg (desmopressin)|desmopressin|tab|
ped|tab|Minirin 120 mcg (desmopressin)|desmopressin|tab|
ped|tab|Modrex 25 mg (hydrochlorothiazide)|hydrochlorothiazide|tab|
ped|tab|Sodium bicarbonate|sodium-bicarbonate|tab|
ped|tab|Omeprazole 20 mg|omeprazole|cap|
ped|tab|One-Alpha 0.25 mcg (alfacalcidol)|alfacalcidol|cap|
ped|tab|One-Alpha 1 mcg (alfacalcidol)|alfacalcidol|cap|
ped|tab|Prednisolone 5 mg|prednisolone|tab|
ped|tab|Revanin (paracetamol)|paracetamol|tab|
ped|tab|Risperdal 1 mg (risperidone)|risperidone|tab|
ped|tab|Rivotril 0.5 mg (clonazepam)|clonazepam|tab|
ped|tab|Rivotril 2 mg (clonazepam)|clonazepam|tab|
ped|tab|Rifampicin 300 mg|rifampicin|cap|
ped|tab|Myfortic 360 mg (mycophenolic acid)|mycophenolic-acid|tab|
ped|tab|CellCept 500 mg (mycophenolate mofetil)|mycophenolate-mofetil|tab|
ped|tab|Sabril 500 mg (vigabatrin)|vigabatrin|tab|
ped|tab|Tegretol 200 mg (carbamazepine)|carbamazepine|tab|
ped|tab|Tegretol 400 mg (carbamazepine)|carbamazepine|tab|
ped|tab|Thyroxine 50 mcg|levothyroxine|tab|
ped|tab|Tofranil 10 mg (imipramine)|imipramine|tab|
ped|tab|Tofranil 25 mg (imipramine)|imipramine|tab|
ped|tab|Topamax 25 mg (topiramate)|topiramate|tab|
ped|tab|Topamax 50 mg (topiramate)|topiramate|tab|
ped|tab|Zomax 250 mg (azithromycin)|azithromycin|cap|
ped|tab|Vesicare 5 mg (solifenacin)|solifenacin|tab|
ped|tab|Doxydar 100 mg (doxycycline)|doxycycline|cap|
ped|tab|Fycompa 2 mg (perampanel)|perampanel|tab|
ped|tab|Fycompa 4 mg (perampanel)|perampanel|tab|
ped|tab|Fycompa 6 mg (perampanel)|perampanel|tab|
ped|tab|Fycompa 8 mg (perampanel)|perampanel|tab|
ped|tab|Epanutin 100 mg (phenytoin)|phenytoin|cap|
ped|tab|Diamox 250 mg (acetazolamide)|acetazolamide|tab|
ped|tab|Diovan 160 mg (valsartan)|valsartan|tab|
ped|tab|Methotrexate 2.5 mg|methotrexate|tab|Written "Methotrexat 250" in the source list – oral tablets are 2.5 mg; confirm§مكتوب "Methotrexat 250" بالقائمة، والأقراص 2.5 ملغ؛ يحتاج تأكيد
ped|tab|Diflucan 150 mg (fluconazole)|fluconazole|cap|
ped|tab|Carbimazole|carbimazole|tab|
ped|tab|Amlodipine 5 mg|amlodipine|tab|
ped|tab|Imuran 50 mg (azathioprine)|azathioprine|tab|
ped|tab|Hydroxychloroquine 200 mg|hydroxychloroquine|tab|
ped|tab|Floratil 200 mg (Saccharomyces boulardii)|saccharomyces|cap|
ped|tab|Zovirax 200 mg (acyclovir)|acyclovir|tab|
ped|tab|Zovirax 400 mg (acyclovir)|acyclovir|tab|
ped|tab|Prograf 1 mg (tacrolimus)|tacrolimus|cap|
ped|tab|Rapamune (sirolimus)|sirolimus|tab|
ped|tab|Tranexamic acid|tranexamic-acid|tab|
ped|tab|Bactlotan|-|tab|Written "Bactlotan" – not identified (possibly baclofen); please confirm§مكتوب "Bactlotan"، ما قدرت أحدده (ممكن يكون باكلوفين)؛ يحتاج تأكيد
ped|tab|Neoral 25 mg (ciclosporin)|cyclosporine|cap|
ped|tab|Neoral 50 mg (ciclosporin)|cyclosporine|cap|
ped|tab|Zyloric 100 mg (allopurinol)|allopurinol|tab|
ped|tab|Lacosamide 50 mg|lacosamide|tab|
ped|tab|Lacosamide 100 mg|lacosamide|tab|
ped|tab|Glucophage 850 mg (metformin)|metformin|tab|
ped|tab|Entecavir|entecavir|tab|
ped|tab|Buscopan (hyoscine butylbromide)|hyoscine-butylbromide|tab|
ped|tab|Valcyte (valganciclovir)|valganciclovir|tab|Written "Vagacute (Valganciclovir)" in the source list§مكتوب "Vagacute (Valganciclovir)" بالقائمة
ped|tab|Revolade 25 mg (eltrombopag)|eltrombopag|tab|
ped|tab|Cardura 4 mg (doxazosin)|doxazosin|tab|
ped|tab|Detrusitol 2 mg (tolterodine)|tolterodine|tab|
ped|tab|Veron 200 mg (voriconazole)|voriconazole|tab|
ped|tab|Entresto 50 mg (sacubitril / valsartan)|sacubitril-valsartan|tab|
ped|tab|Tofacitinib 5 mg|tofacitinib|tab|
ped|misc|Allerfin 5 syrup (chlorpheniramine)|chlorpheniramine|syr|
ped|misc|Amoclan 156 mg suspension (amoxicillin / clavulanate)|amoxicillin-clavulanate|syr|
ped|misc|Amoclan 312 mg suspension (amoxicillin / clavulanate)|amoxicillin-clavulanate|syr|
ped|misc|Amoclan 400 mg suspension (amoxicillin / clavulanate)|amoxicillin-clavulanate|syr|
ped|misc|Balkatrin syrup (co-trimoxazole)|co-trimoxazole|syr|
ped|misc|Brufen syrup (ibuprofen)|ibuprofen|syr|
ped|misc|Cephadar suspension (cephalexin)|cephalexin|syr|
ped|misc|Convulex syrup (valproate)|valproate|syr|
ped|misc|Digoxin syrup|digoxin|syr|
ped|misc|Erythromil suspension (erythromycin)|erythromycin|syr|
ped|misc|Flagyl syrup (metronidazole)|metronidazole|syr|
ped|misc|Iron drops|ferrous-sulfate|syr|
ped|misc|Iron syrup|ferrous-sulfate|syr|
ped|misc|Potassium chloride syrup|potassium-chloride|syr|
ped|misc|Keppra syrup (levetiracetam)|levetiracetam|syr|
ped|misc|Lacosamide syrup|lacosamide|syr|
ped|misc|Lactulose syrup|lactulose|syr|
ped|misc|Megavit drops (multivitamin)|multivitamin|syr|Written "Megavit drops" – assumed a multivitamin drop; confirm§مكتوب "Megavit drops"، وافترضت إنها نقط فيتامينات متعددة؛ يحتاج تأكيد
ped|misc|Nocuf syrup (JOSWE cough syrup)|cough-mixture|syr|Nocuf (JOSWE): guaifenesin + pseudoephedrine + dextromethorphan§Nocuf (الأردنية السويدية): غوايفينيسين + سودوإيفيدرين + ديكستروميثورفان
ped|misc|One-Alpha drops (alfacalcidol)|alfacalcidol|syr|
ped|misc|Penamox suspension (amoxicillin)|amoxicillin|syr|
ped|misc|Revanin 125 syrup (paracetamol)|paracetamol|syr|
ped|misc|Revanin 250 syrup (paracetamol)|paracetamol|syr|
ped|misc|Rivotril drops (clonazepam)|clonazepam|syr|
ped|misc|Suprax suspension 60 mL (cefixime)|cefixime|syr|
ped|misc|Tegretol syrup (carbamazepine)|carbamazepine|syr|
ped|misc|Vermox syrup (mebendazole)|mebendazole|syr|
ped|misc|Vetonix syrup|-|syr|Written "Vetonix syr" – not identified; please confirm§مكتوب "Vetonix syr"، ما قدرت أحدده؛ يحتاج تأكيد
ped|misc|Zinnat suspension (cefuroxime)|cefuroxime|syr|
ped|misc|Zomax suspension (azithromycin)|azithromycin|syr|
ped|misc|Zyrtec syrup (cetirizine)|cetirizine|syr|
ped|misc|Loratan syrup (loratadine)|loratadine|syr|
ped|misc|Prednisolone syrup|prednisolone|syr|
ped|misc|Neoral oral solution (ciclosporin)|cyclosporine|syr|
ped|misc|Nexium 10 mg sachets (esomeprazole)|esomeprazole|sach|
ped|misc|Floratil sachets (Saccharomyces boulardii)|saccharomyces|sach|
ped|misc|Diclogesic 12.5 mg suppositories (diclofenac)|diclofenac|supp|
ped|misc|Revanin 125 suppositories (paracetamol)|paracetamol|supp|
ped|misc|Revanin 250 suppositories (paracetamol)|paracetamol|supp|
ped|misc|Betaval cream (betamethasone)|betamethasone|top|
ped|misc|Mycoheal oral gel (miconazole)|miconazole|top|
ped|misc|Mycoheal cream (miconazole)|miconazole|top|
ped|misc|Phenicol eye ointment (chloramphenicol)|chloramphenicol|eye|
ped|misc|MEBO cream|b-sitosterol|top|
ped|misc|Solcoseryl dental gel|calf-blood-dialysate|top|
ped|misc|Zovirax cream (acyclovir)|acyclovir|top|
ped|misc|Fucidin cream (fusidic acid)|fusidic-acid|top|
ped|misc|Flixotide 50 mcg inhaler (fluticasone)|fluticasone|inh|
ped|misc|Flixotide 125 mcg inhaler (fluticasone)|fluticasone|inh|
ped|misc|Flixotide 100 Diskus (fluticasone)|fluticasone|inh|
ped|misc|Seretide 100 Diskus (fluticasone / salmeterol)|fluticasone-salmeterol|inh|
ped|misc|Symbicort inhaler (budesonide / formoterol)|budesonide-formoterol|inh|
ped|misc|Ventolin inhaler (salbutamol)|salbutamol|inh|
ped|misc|Clenil inhaler (beclomethasone)|beclomethasone|inh|
ped|misc|Atrovent inhaler (ipratropium)|ipratropium|inh|
ped|misc|Ventolin nebuliser solution (salbutamol)|salbutamol|inh|
ped|misc|Pulmicort nebuliser (budesonide)|budesonide|inh|
ped|misc|Sodium chloride 7% nebuliser|sodium-chloride|inh|Hypertonic saline – high-alert§محلول ملحي عالي التركيز، دواء عالي الخطورة
ped|misc|Tobramycin inhalation|tobramycin|inh|
ped|misc|Dornase alfa (Pulmozyme)|dornase-alfa|inh|
ped|misc|Flixonase nasal spray (fluticasone)|fluticasone|nas|
ped|misc|Vibrocil nasal spray (dimetindene / phenylephrine)|dimetindene-phenylephrine|nas|
ped|misc|Rhinocort nasal spray (budesonide)|budesonide-nasal|nas|
ped|misc|Beconase nasal spray (beclomethasone)|beclomethasone-nasal|nas|
ped|misc|Neocate infant formula|-|other|Medical nutrition (infant formula)§حليب علاجي للرضّع
ped|misc|Neocate Junior|-|other|Medical nutrition (formula)§حليب علاجي
ped|misc|PediaSure|-|other|Medical nutrition (formula)§حليب علاجي
ped|misc|Primilac CMA|-|other|Medical nutrition (infant formula)§حليب علاجي للرضّع
ped|misc|Primilac AC|-|other|Medical nutrition (infant formula)§حليب علاجي للرضّع
ped|misc|Syringes|-|other|Medical supply§مستلزم طبي
ped|misc|Glucose test strips|-|other|Medical supply§مستلزم طبي
ped|misc|Glucometer needles (lancets)|-|other|Medical supply§مستلزم طبي
ped|misc|Glucometer|-|other|Medical supply§مستلزم طبي
ped|inj|L.A.P 1.2 (benzathine penicillin 1.2 MU)|benzathine-penicillin|inj|
ped|inj|Decapeptyl 3.75 mg (triptorelin)|triptorelin|inj|
ped|inj|Sandostatin (octreotide)|octreotide|inj|
ped|inj|Growth hormone (somatropin)|somatropin|inj|
ped|inj|Growth hormone pen (somatropin)|somatropin|inj|
ped|inj|Growth hormone 10 IU (somatropin)|somatropin|inj|
ped|inj|Insulin Penfill|insulin-human|inj|
ped|inj|Insulin vial|insulin-human|inj|
ped|inj|NovoMix (insulin aspart 30)|insulin-aspart-30|inj|
ped|inj|Levemir (insulin detemir)|insulin-detemir|inj|
ped|inj|Actrapid vial (regular insulin)|insulin-regular|inj|
ped|inj|NovoRapid (insulin aspart)|insulin-aspart|inj|
ped|inj|Apidra (insulin glulisine)|insulin-glulisine|inj|
ped|inj|Tresiba (insulin degludec)|insulin-degludec|inj|
ped|inj|Toujeo 300 units/mL (insulin glargine)|insulin-glargine|inj|Written "Toujeu 300 mg" in the source list – the product strength is 300 units/mL§مكتوب "Toujeu 300 mg" بالقائمة، والتركيز الصحيح 300 وحدة/مل
ped|inj|Anakinra 100 mg|anakinra|inj|
ped|inj|Clexane 4000 IU (enoxaparin)|enoxaparin|inj|
ped|inj|Clexane 8000 IU (enoxaparin)|enoxaparin|inj|
ped|inj|Influenza vaccine|influenza-vaccine|inj|
ped|inj|Gonadotropin 5000 IU (hCG)|hcg|inj|
ped|inj|Aranesp 10 mcg (darbepoetin)|darbepoetin|inj|Written "Aranesep 10gm" in the source list – syringes are in micrograms§مكتوب "Aranesep 10gm" بالقائمة، والحقن بالميكروغرام
ped|inj|Aranesp 30 mcg (darbepoetin)|darbepoetin|inj|
ped|inj|Eprex 4000 IU (epoetin alfa)|epoetin-alfa|inj|Written "Eperex 400" in the source list – verify the strength§مكتوب "Eperex 400" بالقائمة، تأكد من التركيز
im|tab|Saroten 50 mg (amitriptyline)|amitriptyline|tab|
im|tab|Procoralan (ivabradine)|ivabradine|tab|
im|tab|Amaryl 2 mg (glimepiride)|glimepiride|tab|
im|tab|Amaryl 4 mg (glimepiride)|glimepiride|tab|
im|tab|Flagyl (metronidazole)|metronidazole|tab|
im|tab|Co-Diovan (valsartan / hydrochlorothiazide)|valsartan-hctz|tab|
im|tab|Tavanic 500 mg (levofloxacin)|levofloxacin|tab|
im|tab|Cardura 4 mg (doxazosin)|doxazosin|tab|
im|tab|Revolade 25 mg (eltrombopag)|eltrombopag|tab|
im|tab|Pradaxa 110 mg (dabigatran)|dabigatran|cap|
im|tab|Pradaxa 150 mg (dabigatran)|dabigatran|cap|
im|tab|Imuran 50 mg (azathioprine)|azathioprine|tab|
im|tab|Artamin 250 mg (penicillamine)|penicillamine|cap|
im|tab|Ursa 250 mg (ursodeoxycholic acid)|ursodeoxycholic-acid|cap|
im|tab|Brilinta 90 mg (ticagrelor)|ticagrelor|tab|
im|tab|Nebilet 5 mg (nebivolol)|nebivolol|tab|
im|tab|Concor 5 mg (bisoprolol)|bisoprolol|tab|
im|tab|Concor 10 mg (bisoprolol)|bisoprolol|tab|
im|tab|Vastarel MR (trimetazidine)|trimetazidine|tab|
im|tab|Lowvasc 5 mg (amlodipine)|amlodipine|tab|
im|tab|Dostinex (cabergoline)|cabergoline|tab|
im|tab|Glucophage 850 mg (metformin)|metformin|tab|
im|tab|Decadron 0.5 mg (dexamethasone)|dexamethasone|tab|
im|tab|Hydrocortisone 20 mg|hydrocortisone|tab|
im|tab|Diamicron MR (gliclazide)|gliclazide|tab|
im|tab|Prednisolone 5 mg|prednisolone|tab|
im|tab|Neo-Mercazole 5 mg (carbimazole)|carbimazole|tab|
im|tab|Thyroxine 50 mcg|levothyroxine|tab|
im|tab|Thyroxine 100 mcg|levothyroxine|tab|
im|tab|Florinef 0.1 mg (fludrocortisone)|fludrocortisone|tab|
im|tab|Lansoprazole|lansoprazole|cap|
im|tab|Famodar 40 mg (famotidine)|famotidine|tab|
im|tab|Buscopan (hyoscine butylbromide)|hyoscine-butylbromide|tab|
im|tab|Librax (chlordiazepoxide / clidinium)|chlordiazepoxide-clidinium|cap|
im|tab|Duspatalin 135 mg (mebeverine)|mebeverine|tab|
im|tab|Motilium 10 mg (domperidone)|domperidone|tab|
im|tab|Dulcolax (bisacodyl)|bisacodyl|tab|
im|tab|Creon (pancrelipase)|pancrelipase|cap|
im|tab|Nexium 40 mg (esomeprazole)|esomeprazole|tab|
im|tab|Deflat (simethicone)|simethicone|tab|
im|tab|One-Alpha 1 mcg (alfacalcidol)|alfacalcidol|cap|
im|tab|Folic acid|folic-acid|tab|
im|tab|Lipitor 40 mg (atorvastatin)|atorvastatin|tab|
im|tab|Vitamin B complex|vitamin-b-complex|tab|
im|tab|Ferrous gluconate|ferrous-gluconate|tab|
im|tab|Sodium bicarbonate|sodium-bicarbonate|tab|
im|tab|Vitamin D 50,000 IU (cholecalciferol)|cholecalciferol|cap|
im|tab|Calcium carbonate 500 mg|calcium-carbonate|tab|
im|tab|Asacol 800 mg (mesalazine)|mesalazine|tab|
im|tab|Pentasa 1 g tablets (mesalazine)|mesalazine|tab|
im|tab|Hepa-Merz (L-ornithine L-aspartate)|lola|sach|
im|tab|Blopress 16 mg (candesartan)|candesartan|tab|
im|tab|Plavix 75 mg (clopidogrel)|clopidogrel|tab|
im|tab|Fosamax 70 mg (alendronate)|alendronate|tab|
im|tab|Ranexa 375 mg (ranolazine)|ranolazine|tab|
im|tab|Ranexa 500 mg (ranolazine)|ranolazine|tab|
im|tab|Xeljanz (tofacitinib)|tofacitinib|tab|
im|tab|Xarelto 10 mg (rivaroxaban)|rivaroxaban|tab|
im|tab|Xarelto 15 mg (rivaroxaban)|rivaroxaban|tab|
im|tab|Xarelto 20 mg (rivaroxaban)|rivaroxaban|tab|
im|tab|Divinus 10 mg (dapagliflozin)|dapagliflozin|tab|
im|tab|Jardiance 10 mg (empagliflozin)|empagliflozin|tab|
im|tab|Jardiance 25 mg (empagliflozin)|empagliflozin|tab|
im|tab|Floratil (Saccharomyces boulardii)|saccharomyces|cap|
im|tab|Dilatrend 6.25 mg (carvedilol)|carvedilol|tab|
im|tab|Dilatrend 25 mg (carvedilol)|carvedilol|tab|
im|tab|Hypoten 50 mg (atenolol)|atenolol|tab|
im|tab|Lopressor 100 mg (metoprolol)|metoprolol|tab|
im|tab|Inderal 10 mg (propranolol)|propranolol|tab|
im|tab|Inderal 40 mg (propranolol)|propranolol|tab|
im|tab|Dilzem 60 mg (diltiazem)|diltiazem|tab|
im|tab|Dilzem 90 mg (diltiazem)|diltiazem|tab|
im|tab|Persantin 75 mg (dipyridamole)|dipyridamole|tab|
im|tab|Isordil 5 mg (isosorbide dinitrate)|isosorbide-dinitrate|tab|
im|tab|Isoket 20 mg (isosorbide dinitrate)|isosorbide-dinitrate|tab|
im|tab|Isoket 40 mg (isosorbide dinitrate)|isosorbide-dinitrate|tab|
im|tab|Adalat 20 mg (nifedipine)|nifedipine|tab|
im|tab|Cynt 0.4 mg (moxonidine)|moxonidine|tab|
im|tab|Isoptin 240 mg (verapamil)|verapamil|tab|
im|tab|Cordarone 200 mg (amiodarone)|amiodarone|tab|
im|tab|Minirin 60 mcg (desmopressin)|desmopressin|tab|
im|tab|Minirin 120 mcg (desmopressin)|desmopressin|tab|
im|tab|Amoxil 500 mg (amoxicillin)|amoxicillin|cap|
im|tab|Doxydar 100 mg (doxycycline)|doxycycline|cap|
im|tab|Zinnat 500 mg (cefuroxime)|cefuroxime|tab|
im|tab|Klacid 500 mg (clarithromycin)|clarithromycin|tab|
im|tab|Salazopyrin 500 mg (sulfasalazine)|sulfasalazine|tab|
im|tab|Balkatrin (co-trimoxazole)|co-trimoxazole|tab|
im|tab|Advaquenil 200 mg (hydroxychloroquine)|hydroxychloroquine|tab|
im|tab|Myogesic (orphenadrine / paracetamol)|orphenadrine-paracetamol|tab|
im|tab|Hydroxyurea|hydroxyurea|cap|
im|tab|Brufen 400 mg (ibuprofen)|ibuprofen|tab|
im|tab|Methotrexate 2.5 mg|methotrexate|tab|
im|tab|Diclogesic (diclofenac)|diclofenac|tab|
im|tab|Zyloric 100 mg (allopurinol)|allopurinol|tab|
im|tab|Zyloric 300 mg (allopurinol)|allopurinol|tab|
im|tab|Colchicine|colchicine|tab|
im|tab|Baby aspirin|aspirin|tab|
im|tab|Revanin (paracetamol)|paracetamol|tab|
im|tab|Tegretol 200 mg (carbamazepine)|carbamazepine|tab|
im|tab|Neurontin 300 mg (gabapentin)|gabapentin|cap|
im|tab|Galvus 50 mg (vildagliptin)|vildagliptin|tab|
im|tab|Trajenta 5 mg (linagliptin)|linagliptin|tab|
im|tab|Entresto 50 mg (sacubitril / valsartan)|sacubitril-valsartan|tab|
im|tab|Entresto 100 mg (sacubitril / valsartan)|sacubitril-valsartan|tab|
im|tab|Entresto 200 mg (sacubitril / valsartan)|sacubitril-valsartan|tab|
im|tab|Warfarin 5 mg|warfarin|tab|
im|tab|Trigless 200 mg (fenofibrate)|fenofibrate|cap|
im|tab|Lescol XL (fluvastatin)|fluvastatin|tab|
im|tab|Digoxin 0.25 mg|digoxin|tab|
im|tab|Angiotec 5 mg (enalapril)|enalapril|tab|
im|tab|Angiotec 10 mg (enalapril)|enalapril|tab|
im|tab|Angiotec 20 mg (enalapril)|enalapril|tab|
im|tab|Aldomet 250 mg (methyldopa)|methyldopa|tab|
im|tab|Diovan 160 mg (valsartan)|valsartan|tab|
im|tab|Lasix 40 mg (furosemide)|furosemide|tab|
im|tab|Aldactone 25 mg (spironolactone)|spironolactone|tab|
im|tab|Aldactone 50 mg (spironolactone)|spironolactone|tab|
im|tab|Modrex 25 mg (hydrochlorothiazide)|hydrochlorothiazide|tab|
im|tab|Stugeron 75 mg (cinnarizine)|cinnarizine|tab|
im|inj|Clexane 4000 IU (enoxaparin)|enoxaparin|inj|
im|inj|Clexane 6000 IU (enoxaparin)|enoxaparin|inj|
im|inj|Clexane 8000 IU (enoxaparin)|enoxaparin|inj|
im|inj|Innohep 10,000 IU (tinzaparin)|tinzaparin|inj|
im|inj|Innohep 14,000 IU (tinzaparin)|tinzaparin|inj|
im|inj|Sustanon 250 (testosterone esters)|testosterone-testosterone-phenylpropionate-testosterone-deca|inj|
im|inj|Depo-Medrol (methylprednisolone acetate)|methylprednisolone|inj|
im|inj|Vitamin B12 injection|vitamin-b12|inj|
im|inj|Somatuline 120 mg (lanreotide)|lanreotide|inj|
im|inj|Sandostatin LAR 20 mg (octreotide)|octreotide|inj|
im|misc|Potassium chloride syrup|potassium-chloride|syr|
im|misc|Lactulose syrup|lactulose|syr|
im|misc|Daktarin oral gel (miconazole)|miconazole|top|
im|misc|Diclogesic gel (diclofenac)|diclofenac|top|
im|misc|Pentasa enema (mesalazine)|mesalazine|other|
im|misc|Pentasa suppositories (mesalazine)|mesalazine|supp|
im|misc|Asacol suppositories (mesalazine)|mesalazine|supp|
im|misc|Fortrans sachets (macrogol)|macrogol|sach|
im|misc|Ensure|-|other|Medical nutrition (formula)§حليب علاجي
im|misc|Glucerna|-|other|Medical nutrition for diabetics (formula)§حليب علاجي لمرضى السكري
er|inj|Adrenaline|adrenaline|inj|
er|inj|Allerfin (chlorpheniramine)|chlorpheniramine|inj|
er|inj|Aminophylline|aminophylline|inj|
er|inj|Amikacin|amikacin|inj|
er|inj|Ampicillin|ampicillin|inj|
er|inj|Amino acids 5%|amino-acids|fluid|
er|inj|Amino acids 10%|amino-acids|fluid|
er|inj|Anti-snake venom|snake-antivenom|inj|
er|inj|Anti-scorpion venom|scorpion-antivenom|inj|
er|inj|Anti-tetanus|tetanus-ig|inj|Written "Anti-toxoid" – assumed tetanus immunoglobulin; confirm§مكتوب "Anti-toxoid"، وافترضت إنه غلوبولين الكزاز المناعي؛ يحتاج تأكيد
er|inj|Adenosine|adenosine|inj|
er|inj|Atropine|atropine|inj|
er|inj|Apresoline (hydralazine)|hydralazine|inj|
er|inj|Anexate (flumazenil)|flumazenil|inj|
er|inj|Buscopan (hyoscine butylbromide)|hyoscine-butylbromide|inj|
er|inj|Calcium gluconate|calcium-gluconate|inj|
er|inj|Claforan (cefotaxime)|cefotaxime|inj|
er|inj|Cordarone (amiodarone)|amiodarone|inj|
er|inj|Clexane 40 mg (enoxaparin)|enoxaparin|inj|
er|inj|Clexane 60 mg (enoxaparin)|enoxaparin|inj|
er|inj|Clexane 80 mg (enoxaparin)|enoxaparin|inj|
er|inj|Cefazolin|cefazolin|inj|
er|inj|Colistin (colistimethate)|colistimethate|inj|
er|inj|Decadron (dexamethasone)|dexamethasone|inj|
er|inj|Desflurane|desflurane|inh|
er|inj|Dopamine|dopamine|inj|
er|inj|Depakine IV (valproate)|valproate|inj|
er|inj|Dobutrex (dobutamine)|dobutamine|inj|
er|inj|Digoxin|digoxin|inj|
er|inj|Dormicum (midazolam)|midazolam|inj|
er|inj|Distilled water|sterile-water|inj|Large-volume sterile water is hypotonic – never infuse directly (haemolysis)§الماء المعقم بحجم كبير ناقص التوتر، لا يُسرّب مباشرة أبداً (يسبب انحلال الدم)
er|inj|Diprivan (propofol)|propofol|inj|
er|inj|Diflucan IV (fluconazole)|fluconazole|inj|
er|inj|Ecalta (anidulafungin)|anidulafungin|inj|
er|inj|Ephedrine|ephedrine|inj|
er|inj|Epanutin (phenytoin)|phenytoin|inj|
er|inj|Eprex (epoetin alfa)|epoetin-alfa|inj|
er|inj|Esmeron (rocuronium)|rocuronium|inj|
er|inj|Esmolol|esmolol|inj|
er|inj|Flagyl IV (metronidazole)|metronidazole|inj|
er|inj|Factor VIIa|factor-viia|inj|
er|inj|Factor VIII|factor-viii|inj|
er|inj|Factor IX|factor-ix|inj|
er|inj|Fortum (ceftazidime)|ceftazidime|inj|
er|inj|Gentamicin|gentamicin|inj|
er|inj|Glucagon|glucagon|inj|
er|inj|Glycine irrigation bag|glycine-irrigation|fluid|
er|inj|Heparin|heparin|inj|
er|inj|Hibor (bemiparin)|bemiparin|inj|
er|inj|Hydrocortisone|hydrocortisone|inj|
er|inj|Human albumin|albumin|inj|
er|inj|Haldol (haloperidol)|haloperidol|inj|
er|inj|Heavy Marcaine (hyperbaric bupivacaine)|bupivacaine|inj|
er|inj|Marcaine (bupivacaine)|bupivacaine|inj|
er|inj|Regular insulin|insulin-regular|inj|
er|inj|Mixed insulin (Mixtard)|insulin-nph-regular|inj|
er|inj|IVIG 5 g|ivig|inj|
er|inj|Intralipid (lipid emulsion)|lipid-emulsion|fluid|
er|inj|Isoflurane|isoflurane|inh|
er|inj|Sevoflurane|sevoflurane|inh|
er|inj|Innohep 4500 IU (tinzaparin)|tinzaparin|inj|
er|inj|Innohep 10,000 IU (tinzaparin)|tinzaparin|inj|
er|inj|Innohep 20,000 IU (tinzaparin)|tinzaparin|inj|
er|inj|Invanz (ertapenem)|ertapenem|inj|
er|inj|Potassium chloride|potassium-chloride|inj|Concentrated potassium chloride – high-alert, always dilute§كلوريد البوتاسيوم المركز، دواء عالي الخطورة، لازم يتخفف دايماً
er|inj|Keppra IV (levetiracetam)|levetiracetam|inj|
er|inj|Ketamine|ketamine|inj|
er|inj|Labetalol|labetalol|inj|
er|inj|Lasix (furosemide)|furosemide|inj|
er|inj|Linezolid|linezolid|inj|
er|inj|Luminal (phenobarbital)|phenobarbital|inj|
er|inj|Meropenem 500 mg|meropenem|inj|
er|inj|Meropenem 1 g|meropenem|inj|
er|inj|Mannitol|mannitol|fluid|
er|inj|Medrolon 500 mg (methylprednisolone)|methylprednisolone|inj|
er|inj|Magnesium sulfate|magnesium-sulfate|inj|
er|inj|Maxipime (cefepime)|cefepime|inj|
er|inj|Metoprolol|metoprolol|inj|
er|inj|Nitrocine (nitroglycerin)|nitroglycerin|inj|
er|inj|Nimbex (cisatracurium)|cisatracurium|inj|
er|inj|Noradrenaline (norepinephrine)|norepinephrine|inj|
er|inj|Omeprazole IV|omeprazole|inj|
er|inj|Pneumovax (pneumococcal vaccine)|pneumococcal-vaccine|inj|
er|inj|Penicillin G|penicillin-g|inj|
er|inj|Pentothal (thiopental)|thiopental|inj|
er|inj|Plasil (metoclopramide)|metoclopramide|inj|
er|inj|Protamine sulfate|protamine|inj|
er|inj|Prostaphlin (oxacillin)|oxacillin|inj|Written "Prostaphyline" in the source list – oxacillin; confirm availability§مكتوب "Prostaphyline" بالقائمة، وهو أوكساسيلين؛ يحتاج تأكيد التوفر
er|inj|Prostigmine (neostigmine)|neostigmine|inj|
er|inj|Perfalgan (paracetamol IV)|paracetamol|inj|
er|inj|Rocephin (ceftriaxone)|ceftriaxone|inj|
er|inj|Sodium bicarbonate|sodium-bicarbonate|inj|
er|inj|Sandostatin (octreotide)|octreotide|inj|
er|inj|Scoline (suxamethonium)|suxamethonium|inj|
er|inj|Bridion (sugammadex)|sugammadex|inj|
er|inj|Tracrium (atracurium)|atracurium|inj|
er|inj|Targocid (teicoplanin)|teicoplanin|inj|
er|inj|Tavanic IV (levofloxacin)|levofloxacin|inj|
er|inj|Tienam (imipenem / cilastatin)|imipenem-cilastatin|inj|
er|inj|Tranexamic acid|tranexamic-acid|inj|
er|inj|Tygacil (tigecycline)|tigecycline|inj|
er|inj|Tazocin (piperacillin / tazobactam)|piperacillin-tazobactam|inj|
er|inj|Vitamin B complex|vitamin-b-complex|inj|
er|inj|Vitamin K|phytonadione|inj|
er|inj|Voltaren (diclofenac)|diclofenac|inj|
er|inj|Vitamin B12|vitamin-b12|inj|
er|inj|Vancomycin|vancomycin|inj|
er|inj|Valium (diazepam)|diazepam|inj|
er|inj|Zinacef 750 mg (cefuroxime)|cefuroxime|inj|
er|inj|Zinacef 1.5 g (cefuroxime)|cefuroxime|inj|
er|inj|Zovirax IV (acyclovir)|acyclovir|inj|
er|inj|Zofran (ondansetron)|ondansetron|inj|
er|inj|Zavicefta (ceftazidime / avibactam)|ceftazidime-avibactam|inj|
er|inj|Xylocaine 1% (lidocaine)|lidocaine|inj|
er|inj|Xylocaine 2% (lidocaine)|lidocaine|inj|
er|tab|Adalat 20 mg (nifedipine)|nifedipine|tab|
er|tab|Aldactone (spironolactone)|spironolactone|tab|
er|tab|Aldomet (methyldopa)|methyldopa|tab|
er|tab|Aspirin 325 mg|aspirin|tab|
er|tab|Baby aspirin|aspirin|tab|
er|tab|Amoclan 625 mg (amoxicillin / clavulanate)|amoxicillin-clavulanate|tab|
er|tab|Vitamin B complex|vitamin-b-complex|tab|
er|tab|Brufen (ibuprofen)|ibuprofen|tab|
er|tab|Blopress (candesartan)|candesartan|tab|
er|tab|Balkatrin (co-trimoxazole)|co-trimoxazole|tab|
er|tab|Calcium|calcium-carbonate|tab|
er|tab|Capoten 25 mg (captopril)|captopril|tab|
er|tab|Capoten 50 mg (captopril)|captopril|tab|
er|tab|Ciprodar (ciprofloxacin)|ciprofloxacin|tab|
er|tab|Concor (bisoprolol)|bisoprolol|tab|
er|tab|Convulex (valproate)|valproate|cap|
er|tab|Cordarone (amiodarone)|amiodarone|tab|
er|tab|Dalacin (clindamycin)|clindamycin|cap|
er|tab|Dilzem (diltiazem)|diltiazem|tab|
er|tab|Diclogesic (diclofenac)|diclofenac|tab|
er|tab|Digoxin|digoxin|tab|
er|tab|Diflucan (fluconazole)|fluconazole|cap|
er|tab|Dilatrend (carvedilol)|carvedilol|tab|
er|tab|Doxydar (doxycycline)|doxycycline|cap|
er|tab|Diovan (valsartan)|valsartan|tab|
er|tab|Co-Diovan (valsartan / hydrochlorothiazide)|valsartan-hctz|tab|
er|tab|Entresto (sacubitril / valsartan)|sacubitril-valsartan|tab|
er|tab|Epanutin (phenytoin)|phenytoin|cap|
er|tab|Famodar (famotidine)|famotidine|tab|
er|tab|Ferrous gluconate|ferrous-gluconate|tab|
er|tab|Flagyl (metronidazole)|metronidazole|tab|
er|tab|Fludrocortisone|fludrocortisone|tab|
er|tab|Folic acid|folic-acid|tab|
er|tab|Glucophage (metformin)|metformin|tab|
er|tab|Hypoten (atenolol)|atenolol|tab|
er|tab|Inderal 10 mg (propranolol)|propranolol|tab|
er|tab|Inderal 40 mg (propranolol)|propranolol|tab|
er|tab|Isoptin 240 mg (verapamil)|verapamil|tab|
er|tab|Isordil 5 mg (isosorbide dinitrate)|isosorbide-dinitrate|tab|
er|tab|Isoket (isosorbide dinitrate)|isosorbide-dinitrate|tab|
er|tab|Klacid (clarithromycin)|clarithromycin|tab|
er|tab|Keppra (levetiracetam)|levetiracetam|tab|
er|tab|Lansoprazole|lansoprazole|cap|
er|tab|Lasix (furosemide)|furosemide|tab|
er|tab|Lipitor 20 mg (atorvastatin)|atorvastatin|tab|
er|tab|Lipitor 40 mg (atorvastatin)|atorvastatin|tab|
er|tab|Lopressor (metoprolol)|metoprolol|tab|
er|tab|Minirin (desmopressin)|desmopressin|tab|
er|tab|Modrex 25 mg (hydrochlorothiazide)|hydrochlorothiazide|tab|
er|tab|Natrilix (indapamide)|indapamide|tab|
er|tab|Norvasc (amlodipine)|amlodipine|tab|
er|tab|Nebilet (nebivolol)|nebivolol|tab|Written "Niblet" in the source list§مكتوب "Niblet" بالقائمة
er|tab|Nimodipine|nimodipine|tab|
er|tab|One-Alpha (alfacalcidol)|alfacalcidol|cap|
er|tab|Omnic (tamsulosin)|tamsulosin|cap|
er|tab|Omeprazole|omeprazole|cap|
er|tab|Pradaxa (dabigatran)|dabigatran|cap|
er|tab|Plavix (clopidogrel)|clopidogrel|tab|
er|tab|Prednisolone|prednisolone|tab|
er|tab|Physiotens (moxonidine)|moxonidine|tab|
er|tab|Renitec 10 mg (enalapril)|enalapril|tab|
er|tab|Renitec 20 mg (enalapril)|enalapril|tab|
er|tab|Revanin (paracetamol)|paracetamol|tab|
er|tab|Tavanic (levofloxacin)|levofloxacin|tab|
er|tab|Tegretol 200 mg (carbamazepine)|carbamazepine|tab|
er|tab|Tegretol 400 mg (carbamazepine)|carbamazepine|tab|
er|tab|Thyroxine|levothyroxine|tab|
er|tab|Warfarin|warfarin|tab|
er|tab|Zinnat (cefuroxime)|cefuroxime|tab|
er|tab|Zomax (azithromycin)|azithromycin|cap|
er|tab|Xarelto (rivaroxaban)|rivaroxaban|tab|
er|misc|Amoclan 156 mg suspension (amoxicillin / clavulanate)|amoxicillin-clavulanate|syr|
er|misc|Amoclan 312 mg suspension (amoxicillin / clavulanate)|amoxicillin-clavulanate|syr|
er|misc|Amoclan 457 mg suspension (amoxicillin / clavulanate)|amoxicillin-clavulanate|syr|
er|misc|Brufen syrup (ibuprofen)|ibuprofen|syr|
er|misc|Duphalac (lactulose)|lactulose|syr|
er|misc|Revanin 125 syrup (paracetamol)|paracetamol|syr|
er|misc|Revanin 250 syrup (paracetamol)|paracetamol|syr|
er|misc|Sopa-K syrup (potassium gluconate)|potassium-gluconate|syr|
er|misc|Bactazon (nitrofurazone)|nitrofurazone|top|
er|misc|Contractubex gel|contractubex|top|
er|misc|Daktarin oral gel (miconazole)|miconazole|top|
er|misc|Dermazine (silver sulfadiazine)|silver-sulfadiazine|top|
er|misc|Fucidin (fusidic acid)|fusidic-acid|top|
er|misc|MEBO ointment|b-sitosterol|top|
er|misc|Xylocaine gel (lidocaine)|lidocaine|top|
er|misc|Xylocaine spray (lidocaine)|lidocaine|top|
er|misc|Votrex 12.5 mg suppositories (diclofenac)|diclofenac|supp|
er|misc|Revanin 125 suppositories (paracetamol)|paracetamol|supp|
er|misc|Revanin 250 suppositories (paracetamol)|paracetamol|supp|
er|misc|Glycerin suppositories|glycerol|supp|
er|misc|Phosphate enema|sodium-phosphate-enema|other|
er|misc|Eye ointment (chloramphenicol)|chloramphenicol|eye|Written "Eye oint" – assumed chloramphenicol eye ointment; confirm§مكتوب "Eye oint"، وافترضت إنه مرهم كلورامفينيكول للعين؛ يحتاج تأكيد
er|misc|Pentolate eye drops (cyclopentolate)|cyclopentolate|eye|
er|misc|Ventolin inhaler (salbutamol)|salbutamol|inh|
er|misc|Ventolin nebuliser solution (salbutamol)|salbutamol|inh|
er|misc|Pulmicort nebuliser (budesonide)|budesonide|inh|
er|misc|Combivent nebuliser (ipratropium / salbutamol)|ipratropium-salbutamol|inh|
er|misc|Dextrose 5% (G/W)|dextrose|fluid|
er|misc|Dextrose 10% (G/W)|dextrose|fluid|
er|misc|Dextrose 25% (G/W)|dextrose|fluid|Hypertonic dextrose (≥20%) – high-alert§دكستروز عالي التركيز (≥20%)، دواء عالي الخطورة
er|misc|Dextrose / saline (G/S)|dextrose-saline|fluid|
er|misc|Dextrose / saline 0.18%|dextrose-saline|fluid|
er|misc|Dextrose / saline 0.45%|dextrose-saline|fluid|
er|misc|Hypertonic saline 3%|sodium-chloride|fluid|Hypertonic saline – high-alert§محلول ملحي عالي التركيز، دواء عالي الخطورة
er|misc|Normal saline 0.9%|sodium-chloride|fluid|
er|misc|Ringer's lactate|ringer-lactate|fluid|
er|misc|Novocin|-|other|Written "Novocin" – not identified; please confirm§مكتوب "Novocin"، ما قدرت أحدده؛ يحتاج تأكيد
surg|inj|Acetylcysteine|acetylcysteine|inj|
surg|inj|Adenosine|adenosine|inj|
surg|inj|Albumin|albumin|inj|
surg|inj|Amikacin|amikacin|inj|
surg|inj|Amino acid|amino-acids|inj|
surg|inj|Aminophylline|aminophylline|inj|
surg|inj|Amiodarone (Cordarone)|amiodarone|inj|
surg|inj|Amphotericin B|amphotericin-b|inj|
surg|inj|Ampicillin 1 g|ampicillin|inj|
surg|inj|Ampicillin 500 mg|ampicillin|inj|
surg|inj|Anidulafungin (Ecalta)|anidulafungin|inj|
surg|inj|Atracurium|atracurium|inj|
surg|inj|Atropine|atropine|inj|
surg|inj|Bemiparin (Hibor)|bemiparin|inj|
surg|inj|Bleomycin|bleomycin|inj|
surg|inj|Botox 100 units (onabotulinumtoxinA)|botulinum-toxin|inj|Written "100 mg" on the sheet – the vial is 100 UNITS. Botox and Dysport units are not interchangeable§مكتوب "100 mg" بالكشف، والصحيح 100 وحدة. ووحدات Botox مش متل وحدات Dysport، ما بصير تبدّل وحدة بوحدة
surg|inj|Dysport 500 units (abobotulinumtoxinA)|botulinum-toxin|inj|Written "Botox 500 mg (Dysport)" on the sheet – the vial is 500 UNITS of Dysport. Units are not interchangeable with Botox§مكتوب "Botox 500 mg (Dysport)" بالكشف، والصحيح 500 وحدة Dysport. وحداته مش متل وحدات Botox
surg|inj|Bupivacaine (Mercaine)|bupivacaine|inj|
surg|inj|Calcium gluconate|calcium-gluconate|inj|
surg|inj|Caspofungin|caspofungin|inj|
surg|inj|Cefazolin|cefazolin|inj|
surg|inj|Cefepime (Maxipime)|cefepime|inj|
surg|inj|Cefotaxime (Claforan)|cefotaxime|inj|
surg|inj|Ceftazidime (Fortum)|ceftazidime|inj|
surg|inj|Ceftazidime-avibactam (Zavicefta)|ceftazidime-avibactam|inj|
surg|inj|Ceftizoxime (Cefizox)|ceftizoxime|inj|
surg|inj|Ceftolozane-tazobactam (Zerbaxa)|ceftolozane-tazobactam|inj|
surg|inj|Ceftriaxone (Rocephin)|ceftriaxone|inj|
surg|inj|Cefuroxime (Zinacef)|cefuroxime|inj|
surg|inj|Chlorpheniramine (Allerfin)|chlorpheniramine|inj|
surg|inj|Ciprofloxacin|ciprofloxacin|inj|
surg|inj|Cisatracurium (Nimbex)|cisatracurium|inj|
surg|inj|Cloxacillin|cloxacillin|inj|
surg|inj|Colistin (Colomycin)|colistimethate|inj|
surg|inj|Cyclophosphamide|cyclophosphamide|inj|
surg|inj|Insulin glargine 300 units/mL (Toujeo)|insulin-glargine|inj|Written "Degludec insulin (Toujeo)" on the sheet – Toujeo is insulin glargine 300 units/mL; degludec is Tresiba. Check the pen label§مكتوب بالكشف "Degludec insulin (Toujeo)"، بس Toujeo هو غلارجين 300 وحدة/مل، والـ degludec اسمه Tresiba. تأكد من اسم القلم
surg|inj|Desflurane|desflurane|inh|
surg|inj|Dexamethasone (Decadron)|dexamethasone|inj|
surg|inj|Diazepam (Valium)|diazepam|inj|
surg|inj|Diclofenac (Votrex)|diclofenac|inj|
surg|inj|Digoxin|digoxin|inj|
surg|inj|Distilled water|sterile-water|inj|Large-volume sterile water is hypotonic – never infuse directly (haemolysis)§الماء المعقم بحجم كبير ناقص التوتر، لا يُسرّب مباشرة أبداً (يسبب انحلال الدم)
surg|inj|Dobutamine|dobutamine|inj|
surg|inj|Dopamine|dopamine|inj|
surg|inj|Doxorubicin (Adriamycin)|doxorubicin|inj|
surg|inj|Enoxaparin 40 mg (Clexane)|enoxaparin|inj|
surg|inj|Enoxaparin 60 mg (Clexane)|enoxaparin|inj|
surg|inj|Enoxaparin 80 mg (Clexane)|enoxaparin|inj|
surg|inj|Ephedrine|ephedrine|inj|
surg|inj|Epinephrine (Adrenaline)|adrenaline|inj|
surg|inj|Ertapenem (Invanz)|ertapenem|inj|
surg|inj|Esmolol|esmolol|inj|
surg|inj|Factor VIIa|factor-viia|inj|
surg|inj|Factor VIII|factor-viii|inj|
surg|inj|Filgrastim (Neupogen)|filgrastim|inj|
surg|inj|Fluconazole (Diflucan)|fluconazole|inj|
surg|inj|Flumazenil (Anexate)|flumazenil|inj|
surg|inj|Furosemide (Lasix)|furosemide|inj|
surg|inj|Gentamicin|gentamicin|inj|
surg|inj|Hydrocortisone|hydrocortisone|inj|
surg|inj|Prothrombin complex (Octaplex)|pcc|inj|
surg|inj|Haloperidol (Haldol)|haloperidol|inj|
surg|inj|Halothane|halothane|inh|
surg|inj|Heparin vial|heparin|inj|
surg|inj|Hydralazine (Apresoline)|hydralazine|inj|
surg|inj|Hyoscine butylbromide (Buscopan)|hyoscine-butylbromide|inj|Written "Hyoscyamine (Buscopan)" on the sheet – Buscopan is hyoscine butylbromide, a different drug§مكتوب "Hyoscyamine (Buscopan)" بالكشف، وBuscopan هو hyoscine butylbromide، وهاد دوا تاني
surg|inj|Ifosfamide|ifosfamide|inj|
surg|inj|Imipenem-cilastatin (Tienam)|imipenem-cilastatin|inj|
surg|inj|Immunoglobulin 2.5 g|ivig|inj|
surg|inj|Immunoglobulin 5 g|ivig|inj|
surg|inj|Immunoglobulin 10 g|ivig|inj|
surg|inj|Intralipid|lipid-emulsion|inj|
surg|inj|Isoflurane|isoflurane|inh|
surg|inj|Potassium chloride (KCl)|potassium-chloride|inj|Concentrated potassium chloride – high-alert, always dilute§كلوريد البوتاسيوم المركز، دواء عالي الخطورة، لازم يتخفف دايماً
surg|inj|Ketamine|ketamine|inj|
surg|inj|Labetalol|labetalol|inj|
surg|inj|Levetiracetam (Keppra)|levetiracetam|inj|
surg|inj|Levofloxacin (Tavanic)|levofloxacin|inj|
surg|inj|Lidocaine (Xylocaine)|lidocaine|inj|
surg|inj|Linezolid|linezolid|inj|
surg|inj|Mannitol|mannitol|inj|
surg|inj|Meropenem|meropenem|inj|
surg|inj|Methylprednisolone 40 mg|methylprednisolone|inj|
surg|inj|Methylprednisolone 500 mg|methylprednisolone|inj|
surg|inj|Metoclopramide (Plasil)|metoclopramide|inj|
surg|inj|Metoprolol|metoprolol|inj|
surg|inj|Metronidazole (Flagyl)|metronidazole|inj|
surg|inj|Magnesium sulfate|magnesium-sulfate|inj|
surg|inj|Midazolam (Dormicum)|midazolam|inj|
surg|inj|Mixtard (isophane / regular insulin)|insulin-nph-regular|inj|
surg|inj|Sodium bicarbonate (NaHCO3)|sodium-bicarbonate|inj|
surg|inj|Neostigmine|neostigmine|inj|
surg|inj|Nitroglycerin (Nitrocin)|nitroglycerin|inj|
surg|inj|Noradrenaline|norepinephrine|inj|
surg|inj|Octreotide (Sandostatin)|octreotide|inj|
surg|inj|Omeprazole|omeprazole|inj|
surg|inj|Ondansetron (Zofran)|ondansetron|inj|
surg|inj|Paracetamol (Perfalgan)|paracetamol|inj|
surg|inj|Phenobarbitone (Luminal)|phenobarbital|inj|
surg|inj|Phenytoin (Epanutin)|phenytoin|inj|
surg|inj|Piperacillin-tazobactam (Tazocin)|piperacillin-tazobactam|inj|
surg|inj|Pneumococcal vaccine|pneumococcal-vaccine|inj|
surg|inj|Propofol (Diprivan)|propofol|inj|
surg|inj|Prostaglandin (product not specified)|-|inj|The sheet only says "Prostaglandin" – could be alprostadil (E1) or dinoprostone (E2); confirm§الكشف كاتب "Prostaglandin" بس، ممكن يكون alprostadil (E1) أو dinoprostone (E2)؛ يحتاج تأكيد
surg|inj|Protamine sulphate|protamine|inj|
surg|inj|Regular insulin|insulin-regular|inj|
surg|inj|Rocuronium (Esmeron)|rocuronium|inj|
surg|inj|Sevoflurane|sevoflurane|inh|
surg|inj|Starch (HES)|hes|inj|
surg|inj|Sugammadex (Bridion)|sugammadex|inj|
surg|inj|Suxamethonium (Scoline)|suxamethonium|inj|
surg|inj|Teicoplanin (Targocid)|teicoplanin|inj|
surg|inj|Thiopental (Pentothal)|thiopental|inj|
surg|inj|Tigecycline|tigecycline|inj|
surg|inj|Tinzaparin 14,000 IU pre-filled syringe|tinzaparin|inj|
surg|inj|Tinzaparin 4500 IU pre-filled syringe (Innohep)|tinzaparin|inj|
surg|inj|Tinzaparin vial|tinzaparin|inj|
surg|inj|Tranexamic acid|tranexamic-acid|inj|
surg|inj|Valproic acid (Depakine)|valproate|inj|
surg|inj|Vancomycin|vancomycin|inj|
surg|inj|Vitamin B complex|vitamin-b-complex|inj|
surg|inj|Vitamin B12|vitamin-b12|inj|
surg|inj|Vitamin K|phytonadione|inj|
surg|inj|Zoledronic acid (Zometa)|zoledronic-acid|inj|
surg|inj|Acyclovir (Zovirax)|acyclovir|inj|
surg|inj|Insulin glargine|insulin-glargine|inj|
surg|tab|Acetazolamide (Diamox)|acetazolamide|tab|
surg|tab|Aspirin (written "Acetyl-cysteine")|aspirin|tab|Written "Acetyl-cysteine (Aspirin)" on the sheet – assumed aspirin (acetylsalicylic acid) from the brand; confirm§مكتوب "Acetyl-cysteine (Aspirin)" بالكشف، وافترضت إنه أسبرين (acetylsalicylic acid) من الاسم التجاري؛ يحتاج تأكيد
surg|tab|Acyclovir (Zovirax)|acyclovir|tab|
surg|tab|Alfacalcidol 0.25 mcg / 1 mcg (One-Alpha)|alfacalcidol|cap|
surg|tab|Alfuzosin (Xatral)|alfuzosin|tab|
surg|tab|Allopurinol (Zyloric)|allopurinol|tab|
surg|tab|Amiodarone (Cordarone)|amiodarone|tab|
surg|tab|Amitriptyline 25 mg / 50 mg|amitriptyline|tab|
surg|tab|Amlodipine (Norvasc)|amlodipine|tab|
surg|tab|Amoxicillin (Ultramox)|amoxicillin|cap|
surg|tab|Amoxicillin-clavulanate (Amoclan)|amoxicillin-clavulanate|tab|
surg|tab|Amantadine|amantadine|tab|
surg|tab|Amylase+lipase+protease (Creon)|amylase-lipase-protease|cap|
surg|tab|Atorvastatin|atorvastatin|tab|Written "Atorvastatin (Zocor)" on the sheet – Zocor is simvastatin; check the box§مكتوب "Atorvastatin (Zocor)" بالكشف، وZocor هو simvastatin؛ تأكد من العلبة
surg|tab|Azithromycin (Zomax)|azithromycin|tab|
surg|tab|Betahistine (Betaserc)|betahistine|tab|
surg|tab|Bisacodyl (Dulcolax)|bisacodyl|tab|
surg|tab|Bisoprolol 5 mg / 10 mg (Concor)|bisoprolol|tab|
surg|tab|Bromazepam (Lexotanil)|bromazepam|tab|
surg|tab|Calcium carbonate|calcium-carbonate|tab|
surg|tab|Candesartan (Blopress)|candesartan|tab|
surg|tab|Carbamazepine 200 mg / 400 mg (Tegretol)|carbamazepine|tab|
surg|tab|Carbimazole (Neomercazole)|carbimazole|tab|
surg|tab|Carvedilol 6.25 mg / 25 mg (Dilatrend)|carvedilol|tab|
surg|tab|Cefuroxime (Zinnat)|cefuroxime|tab|
surg|tab|Cephalexin (Ultrasporin)|cephalexin|cap|
surg|tab|Chlordiazepoxide+clidinium (Poxidium)|chlordiazepoxide-clidinium|cap|
surg|tab|Chlorpheniramine (Allerfin)|chlorpheniramine|tab|
surg|tab|Ciprofloxacin|ciprofloxacin|tab|
surg|tab|Clarithromycin (Klacid)|clarithromycin|tab|
surg|tab|Clindamycin (Dalacin)|clindamycin|cap|
surg|tab|Clopidogrel (Plavix)|clopidogrel|tab|
surg|tab|Dabigatran (Pradaxa)|dabigatran|cap|
surg|tab|Desmopressin (Minirin)|desmopressin|tab|
surg|tab|Dexamethasone (Decadron)|dexamethasone|tab|
surg|tab|Diclofenac (Diclogesic)|diclofenac|tab|
surg|tab|Digoxin|digoxin|tab|
surg|tab|Doxycycline|doxycycline|cap|
surg|tab|Enalapril (Renitec)|enalapril|tab|
surg|tab|Famotidine|famotidine|tab|
surg|tab|Ferrous gluconate|ferrous-gluconate|tab|
surg|tab|Finasteride (Prostacare)|finasteride|tab|
surg|tab|Fluconazole (Diflucan)|fluconazole|cap|
surg|tab|Folic acid|folic-acid|tab|
surg|tab|Furosemide (Lasix)|furosemide|tab|
surg|tab|Gabapentin|gabapentin|cap|
surg|tab|Hydrochlorothiazide|hydrochlorothiazide|tab|
surg|tab|Hyoscine butylbromide (Buscopan)|hyoscine-butylbromide|tab|
surg|tab|Ibuprofen (Brufen)|ibuprofen|tab|
surg|tab|Indapamide (Natrilix)|indapamide|tab|
surg|tab|Isavuconazole (Cresemba)|isavuconazole|cap|
surg|tab|Isosorbide dinitrate|isosorbide-dinitrate|tab|
surg|tab|Lansoprazole|lansoprazole|cap|
surg|tab|Levetiracetam (Keppra)|levetiracetam|tab|
surg|tab|Levofloxacin (Tavanic)|levofloxacin|tab|
surg|tab|Levothyroxine 50 mcg / 100 mcg|levothyroxine|tab|
surg|tab|Linezolid|linezolid|tab|
surg|tab|Metronidazole (Flagyl)|metronidazole|tab|
surg|tab|Metformin (Glucophage)|metformin|tab|
surg|tab|Methyldopa (Aldomet)|methyldopa|tab|
surg|tab|Metoclopramide (Plasil)|metoclopramide|tab|
surg|tab|Metoprolol (Betaloc)|metoprolol|tab|
surg|tab|Mirabegron (Betmiga)|mirabegron|tab|
surg|tab|Moxonidine (Cynt)|moxonidine|tab|
surg|tab|Valproate (Depakine)|valproate|tab|
surg|tab|Nifedipine (Adalat)|nifedipine|tab|
surg|tab|Nimodipine|nimodipine|cap|
surg|tab|Orphenadrine+paracetamol (Myogesic)|orphenadrine-paracetamol|tab|
surg|tab|Paracetamol (Revanin)|paracetamol|tab|
surg|tab|Phenobarbital (Luminal)|phenobarbital|tab|
surg|tab|Phenytoin (Epanutin)|phenytoin|cap|
surg|tab|Prednisolone|prednisolone|tab|
surg|tab|Propranolol 10 mg / 40 mg (Inderal)|propranolol|tab|
surg|tab|Rifampicin|rifampicin|cap|
surg|tab|Rivaroxaban 15 mg (Xarelto)|rivaroxaban|tab|
surg|tab|Rivaroxaban 20 mg (Xarelto)|rivaroxaban|tab|
surg|tab|Solifenacin (Vesicare)|solifenacin|tab|
surg|tab|Spironolactone (Aldactone)|spironolactone|tab|
surg|tab|Tamsulosin (Omnic)|tamsulosin|cap|
surg|tab|Trimetazidine (Vastarel)|trimetazidine|tab|
surg|tab|Trimethoprim+sulfa (Balkatrin)|co-trimoxazole|tab|
surg|tab|Valsartan (Diovan)|valsartan|tab|
surg|tab|Valsartan+HCT (Co-Diovan)|valsartan-hctz|tab|
surg|tab|Valsartan+sacubitril (Entresto)|sacubitril-valsartan|tab|
surg|tab|Vitamin B complex|vitamin-b-complex|tab|
surg|tab|Vitamin D|cholecalciferol|tab|
surg|tab|Warfarin|warfarin|tab|
surg|tab|Voriconazole|voriconazole|tab|
"""
