# Extra pack 01 – common Jordanian community-pharmacy (OTC) medicines, paediatric-calculator
# generics that had no page yet, and a few very common prescription drugs.
# Read by build.py (src_x*.py). Monographs live in mono_b22..b25.py.
# Legal status is an initial classification, to be matched to the JFDA OTC list.

# id|Name|Arabic|Class|systems|forms|legal|flags|aka|parts
GEN = r"""
cefixime|Cefixime|سيفيكسيم|3rd-generation cephalosporin|inf|cap,syr|rx||Suprax|
cephalexin|Cephalexin|سيفالكسين|1st-generation cephalosporin|inf,derm|cap,syr|rx||Cefalexin,Keflex|
nystatin|Nystatin|نيستاتين|Polyene antifungal (non-absorbed)|inf,gi,derm|syr,top|rx||Mycostatin|
cetirizine|Cetirizine|سيتيريزين|Second-generation H1 antihistamine|resp,derm|tab,syr|otc|||
levocetirizine|Levocetirizine|ليفوسيتيريزين|Second-generation H1 antihistamine|resp,derm|tab,syr|otc||Xyzal|
loratadine|Loratadine|لوراتادين|Second-generation H1 antihistamine|resp,derm|tab,syr|otc||Claritine|
desloratadine|Desloratadine|ديسلوراتادين|Second-generation H1 antihistamine|resp,derm|tab,syr|otc||Aerius|
fexofenadine|Fexofenadine|فيكسوفينادين|Second-generation H1 antihistamine|resp,derm|tab|otc||Telfast|
diphenhydramine|Diphenhydramine|ديفينهيدرامين|First-generation H1 antihistamine|resp,cns,derm|syr,cap|otc|cns|Benadryl|
montelukast|Montelukast|مونتيلوكاست|Leukotriene receptor antagonist|resp|tab,sach|rx||Singulair|
pseudoephedrine|Pseudoephedrine|سودوإيفيدرين|Oral nasal decongestant (sympathomimetic)|resp|tab,syr|otc||Sudafed|
xylometazoline|Xylometazoline|زايلوميتازولين|Topical nasal decongestant (α-agonist)|resp|nas|otc||Otrivin|
oxymetazoline|Oxymetazoline|أوكسي ميتازولين|Topical nasal decongestant (α-agonist)|resp|nas|otc||Afrin,Nasivin|
dextromethorphan|Dextromethorphan|ديكستروميثورفان|Antitussive (centrally acting)|resp|syr|otc|sero|DXM|
guaifenesin|Guaifenesin|غوايفينيسين|Expectorant|resp|syr,tab|otc||Guaiphenesin|
ambroxol|Ambroxol|أمبروكسول|Mucolytic|resp|syr,tab|otc||Bromhexine metabolite|
acetylcysteine|Acetylcysteine|أسيتيل سيستئين|Mucolytic / paracetamol antidote|resp,anes|sach,tab,inj|otc||N-acetylcysteine,NAC|
ors|Oral rehydration salts (ORS)|أملاح الإماهة الفموية|Oral rehydration salts (low-osmolarity)|gi,renal|sach|otc||ORS,Rehydration salts|
loperamide|Loperamide|لوبيراميد|Antidiarrhoeal (peripheral μ-opioid agonist)|gi|cap,tab|otc||Imodium|
antacid-almg|Aluminium hydroxide / Magnesium hydroxide|هيدروكسيد الألمنيوم / هيدروكسيد المغنيسيوم|Antacid|gi|syr,tab|otc|chel|Maalox,Antacid,Magnesium hydroxide,Aluminium hydroxide|
alginate|Sodium alginate / Sodium bicarbonate / Calcium carbonate|ألجينات الصوديوم / بيكربونات الصوديوم / كربونات الكالسيوم|Alginate antireflux (raft-forming)|gi|syr,tab|otc|chel|Gaviscon,Alginate|sodium-bicarbonate,calcium-carbonate
pantoprazole|Pantoprazole|بانتوبرازول|Proton pump inhibitor|gi|tab,inj|rx||Pantoprazol|
senna|Senna (sennosides)|سنا (سينوسيدات)|Stimulant laxative|gi|tab|otc|hypok|Sennosides|
macrogol|Macrogol (polyethylene glycol)|ماكروغول (بولي إيثيلين غلايكول)|Osmotic laxative|gi|sach|otc||PEG,Polyethylene glycol,Macrogol 3350,Macrogol 4000|
dimenhydrinate|Dimenhydrinate|ديمينهيدرينات|Antihistamine antiemetic (motion sickness)|gi,cns|tab|otc|cns|Dramamine|
mebendazole|Mebendazole|ميبيندازول|Benzimidazole anthelmintic|inf,gi|tab,syr|otc||Vermox|
albendazole|Albendazole|ألبيندازول|Benzimidazole anthelmintic|inf,gi|tab,syr|otc||Zentel|
naproxen|Naproxen|نابروكسين|NSAID (propionic acid derivative)|msk|tab|otc|bleed,nephro,nsaid|Naprosyn|
mefenamic-acid|Mefenamic acid|حمض الميفيناميك|NSAID (fenamate)|msk|cap,tab,syr|rx|bleed,nephro,nsaid|Ponstan|
celecoxib|Celecoxib|سيليكوكسيب|NSAID (COX-2 selective inhibitor)|msk|cap|rx|nephro,nsaid|Celebrex|
clotrimazole|Clotrimazole|كلوتريمازول|Imidazole antifungal (topical)|derm,inf|top|otc||Canesten|
terbinafine|Terbinafine|تيربينافين|Allylamine antifungal|derm,inf|top,tab|otc||Lamisil|
permethrin|Permethrin|بيرميثرين|Scabicide / pediculicide (pyrethroid)|derm|top|otc|||
benzoyl-peroxide|Benzoyl peroxide|بنزويل بيروكسايد|Topical acne treatment (antibacterial, keratolytic)|derm|top|otc||BPO|
dexpanthenol|Dexpanthenol|ديكسبانثينول|Provitamin B5 emollient|derm|top|otc||Panthenol,Bepanthen|
mupirocin|Mupirocin|موبيروسين|Topical antibacterial (mupirocin)|derm,inf|top|rx||Bactroban|
chlorhexidine|Chlorhexidine|كلورهيكسيدين|Antiseptic (bisbiguanide)|derm,gi|top|otc||Corsodyl|
nicotine|Nicotine (replacement therapy)|النيكوتين (العلاج البديل)|Smoking-cessation aid (nicotine replacement)|cns|top,tab|otc||NRT,Nicorette|
melatonin|Melatonin|ميلاتونين|Melatonin receptor agonist (sleep–wake regulator)|cns|tab|otc|cns|Circadin|
omega-3|Omega-3 fatty acids|أحماض أوميغا 3 الدهنية|Omega-3 fatty acids (triglyceride-lowering)|cvs,nutr|cap|otc||Fish oil,EPA,DHA,Omacor|
potassium-citrate|Potassium citrate|سيترات البوتاسيوم|Urinary alkaliniser|renal,gu|sach,tab|otc|hyperk,ksupp|Uralyt,Potassium sodium hydrogen citrate|
rosuvastatin|Rosuvastatin|روزوفاستاتين|HMG-CoA reductase inhibitor (statin)|cvs|tab|rx||Crestor|
losartan|Losartan|لوسارتان|Angiotensin II receptor blocker (ARB)|cvs,renal|tab|rx|hyperk,raas|Cozaar|
sitagliptin|Sitagliptin|سيتاغليبتين|DPP-4 inhibitor (gliptin)|endo|tab|rx||Januvia|
"""

CLS_AR = {
"1st-generation cephalosporin":"سيفالوسبورين من الجيل الأول",
"Polyene antifungal (non-absorbed)":"مضاد فطريات بوليني (ما بيمتص)",
"Second-generation H1 antihistamine":"مضاد هيستامين H1 من الجيل الثاني",
"Leukotriene receptor antagonist":"مضاد مستقبلات الليوكوترين",
"Oral nasal decongestant (sympathomimetic)":"مزيل احتقان فموي (محاكي ودي)",
"Topical nasal decongestant (α-agonist)":"مزيل احتقان موضعي للأنف (ناهض ألفا)",
"Antitussive (centrally acting)":"مثبط سعال (مركزي)",
"Expectorant":"طارد للبلغم",
"Mucolytic":"مذيب للبلغم",
"Mucolytic / paracetamol antidote":"مذيب للبلغم / ترياق الباراسيتامول",
"Oral rehydration salts (low-osmolarity)":"أملاح إماهة فموية (منخفضة الأسمولية)",
"Antidiarrhoeal (peripheral μ-opioid agonist)":"مضاد إسهال (ناهض أفيوني طرفي)",
"Antacid":"مضاد حموضة",
"Alginate antireflux (raft-forming)":"مضاد ارتجاع بالألجينات (بيشكّل طبقة عائمة)",
"Osmotic laxative":"ملين تناضحي",
"Antihistamine antiemetic (motion sickness)":"مضاد هيستامين لدوار الحركة والإقياء",
"Benzimidazole anthelmintic":"طارد ديدان (بنزيميدازول)",
"NSAID (fenamate)":"مضاد التهاب غير ستيرويدي (NSAID)",
"NSAID (COX-2 selective inhibitor)":"مضاد التهاب غير ستيرويدي انتقائي لـ COX-2",
"Imidazole antifungal (topical)":"مضاد فطريات إيميدازول (موضعي)",
"Allylamine antifungal":"مضاد فطريات (ألايل أمين)",
"Scabicide / pediculicide (pyrethroid)":"علاج الجرب والقمل (بيريثرويد)",
"Topical acne treatment (antibacterial, keratolytic)":"علاج موضعي لحب الشباب (مضاد بكتيريا ومقشّر)",
"Provitamin B5 emollient":"مرطب بروفيتامين B5",
"Topical antibacterial (mupirocin)":"مضاد بكتيريا موضعي (موبيروسين)",
"Antiseptic (bisbiguanide)":"مطهر (بيس-بيغوانيد)",
"Smoking-cessation aid (nicotine replacement)":"مساعد للإقلاع عن التدخين (بديل النيكوتين)",
"Melatonin receptor agonist (sleep–wake regulator)":"ناهض مستقبلات الميلاتونين (منظم النوم)",
"Omega-3 fatty acids (triglyceride-lowering)":"أحماض أوميغا 3 الدهنية (خافضة للدهون الثلاثية)",
"Urinary alkaliniser":"قلوي للبول",
}

# Trade name|entry id|composition|forms|company  (originator / international brands)
PROD = r"""
Suprax|cefixime|Cefixime 200 mg; 100 mg/5 mL|cap,syr|Astellas (made in Jordan by Hikma under licence)
Keflex|cephalexin|Cephalexin 250 / 500 mg; 125–250 mg/5 mL|cap,syr|Eli Lilly (originator)
Mycostatin|nystatin|Nystatin 100,000 units/mL oral suspension|syr|Bristol-Myers Squibb (originator)
Zyrtec|cetirizine|Cetirizine 10 mg; 5 mg/5 mL; 10 mg/mL drops|tab,syr|UCB
Xyzal|levocetirizine|Levocetirizine 5 mg; 2.5 mg/5 mL|tab,syr|UCB
Claritin|loratadine|Loratadine 10 mg; 5 mg/5 mL|tab,syr|Bayer
Aerius|desloratadine|Desloratadine 5 mg; 2.5 mg/5 mL|tab,syr|Organon
Telfast|fexofenadine|Fexofenadine 120 / 180 mg|tab|Sanofi (Opella)
Benadryl|diphenhydramine|Diphenhydramine 12.5 mg/5 mL|syr|Kenvue (Johnson & Johnson)
Singulair|montelukast|Montelukast 10 mg; 4 / 5 mg chewable; 4 mg granules|tab,sach|Organon
Sudafed|pseudoephedrine|Pseudoephedrine 60 mg|tab|Kenvue (Johnson & Johnson)
Otrivin|xylometazoline|Xylometazoline 0.1% (adult) / 0.05% (child)|nas|Haleon
Afrin|oxymetazoline|Oxymetazoline 0.05%|nas|Bayer
Robitussin|guaifenesin|Guaifenesin 100 mg/5 mL|syr|Haleon
Mucosolvan|ambroxol|Ambroxol 30 mg; 15 / 30 mg/5 mL|tab,syr|Sanofi (Opella)
Fluimucil|acetylcysteine|Acetylcysteine 200 / 600 mg|sach,tab|Zambon
Imodium|loperamide|Loperamide 2 mg|cap|Kenvue (Johnson & Johnson)
Maalox|antacid-almg|Aluminium hydroxide + Magnesium hydroxide|syr,tab|Sanofi (Opella)
Gaviscon|alginate|Sodium alginate + Sodium bicarbonate + Calcium carbonate|syr,tab|Reckitt
Controloc|pantoprazole|Pantoprazole 20 / 40 mg; 40 mg IV|tab,inj|Takeda
Senokot|senna|Sennosides 7.5 mg|tab|Reckitt
Forlax|macrogol|Macrogol 4000, 10 g sachet|sach|Ipsen
Movicol|macrogol|Macrogol 3350 13.125 g + electrolytes|sach|Norgine
Dramamine|dimenhydrinate|Dimenhydrinate 50 mg|tab|Prestige Consumer Healthcare
Vermox|mebendazole|Mebendazole 100 / 500 mg; 100 mg/5 mL|tab,syr|Janssen (Johnson & Johnson)
Zentel|albendazole|Albendazole 200 / 400 mg; 200 mg/5 mL|tab,syr|GSK
Naprosyn|naproxen|Naproxen 250 / 500 mg|tab|Syntex (originator)
Ponstan|mefenamic-acid|Mefenamic acid 250 / 500 mg; 50 mg/5 mL|cap,tab,syr|Pfizer
Celebrex|celecoxib|Celecoxib 100 / 200 mg|cap|Pfizer (Viatris)
Canesten|clotrimazole|Clotrimazole 1% cream; 500 mg vaginal tablet|top|Bayer
Lamisil|terbinafine|Terbinafine 1% cream; 250 mg tablets|top,tab|Novartis (originator)
PanOxyl|benzoyl-peroxide|Benzoyl peroxide 2.5–10%|top|GSK (Stiefel)
Bepanthen|dexpanthenol|Dexpanthenol 5% ointment / cream|top|Bayer
Bactroban|mupirocin|Mupirocin 2% ointment / cream|top|GSK
Corsodyl|chlorhexidine|Chlorhexidine gluconate 0.2% mouthwash|top|Haleon
Nicorette|nicotine|Nicotine gum 2 / 4 mg; patch 10–25 mg/16 h|tab,top|Kenvue (Johnson & Johnson)
Circadin|melatonin|Melatonin 2 mg prolonged-release|tab|Neurim
Omacor|omega-3|Omega-3-acid ethyl esters 1 g|cap|BASF (Pronova)
Crestor|rosuvastatin|Rosuvastatin 5 / 10 / 20 / 40 mg|tab|AstraZeneca
Cozaar|losartan|Losartan 50 / 100 mg|tab|Organon
Januvia|sitagliptin|Sitagliptin 25 / 50 / 100 mg|tab|MSD
"""

# product id: strength|form|active ingredients ; next variant ...
VAR = r"""
suprax: 200 mg|Capsules; 100 mg/5 mL|Powder for oral suspension
keflex: 250 mg|Capsules; 500 mg|Capsules; 125 mg/5 mL|Powder for oral suspension; 250 mg/5 mL|Powder for oral suspension
mycostatin: 100,000 units/mL|Oral suspension
zyrtec: 10 mg|Film-coated tablets; 5 mg/5 mL|Oral solution; 10 mg/mL|Oral drops
xyzal: 5 mg|Film-coated tablets; 0.5 mg/mL|Oral solution
claritin: 10 mg|Tablets; 5 mg/5 mL|Syrup
aerius: 5 mg|Film-coated tablets; 0.5 mg/mL|Oral solution
telfast: 120 mg|Film-coated tablets; 180 mg|Film-coated tablets
benadryl: 12.5 mg/5 mL|Syrup
singulair: 10 mg|Film-coated tablets; 5 mg|Chewable tablets; 4 mg|Chewable tablets; 4 mg|Oral granules (sachet)
sudafed: 60 mg|Tablets
otrivin: 0.1%|Nasal spray; 0.05%|Nasal drops (children)
afrin: 0.05%|Nasal spray
robitussin: 100 mg/5 mL|Syrup
mucosolvan: 30 mg|Tablets; 15 mg/5 mL|Syrup; 30 mg/5 mL|Syrup
fluimucil: 200 mg|Granules (sachet); 600 mg|Effervescent tablets
imodium: 2 mg|Capsules
maalox: 225/200 mg per 5 mL|Oral suspension|Aluminium hydroxide 225 mg + Magnesium hydroxide 200 mg per 5 mL; 400/400 mg|Chewable tablets|Aluminium hydroxide 400 mg + Magnesium hydroxide 400 mg
gaviscon: 500/267/160 mg per 10 mL|Oral suspension|Sodium alginate 500 mg + Sodium bicarbonate 267 mg + Calcium carbonate 160 mg per 10 mL; 250/133.5/80 mg|Chewable tablets|Sodium alginate 250 mg + Sodium bicarbonate 133.5 mg + Calcium carbonate 80 mg
controloc: 20 mg|Gastro-resistant tablets; 40 mg|Gastro-resistant tablets; 40 mg|Powder for solution for injection (vial)
senokot: 7.5 mg|Tablets
forlax: 10 g|Powder for oral solution (sachet)
movicol: 13.7 g|Powder for oral solution (sachet)|Macrogol 3350 13.125 g + electrolytes
dramamine: 50 mg|Tablets
vermox: 100 mg|Chewable tablets; 500 mg|Chewable tablets; 100 mg/5 mL|Oral suspension
zentel: 400 mg|Chewable tablets; 200 mg/5 mL|Oral suspension
naprosyn: 250 mg|Tablets; 500 mg|Tablets
ponstan: 250 mg|Capsules; 500 mg|Film-coated tablets; 50 mg/5 mL|Oral suspension
celebrex: 100 mg|Capsules; 200 mg|Capsules
canesten: 1%|Cream; 500 mg|Vaginal tablet
lamisil: 1%|Cream; 250 mg|Tablets
panoxyl: 5%|Gel
bepanthen: 5%|Ointment
bactroban: 2%|Ointment
corsodyl: 0.2%|Mouthwash
nicorette: 2 mg|Medicated chewing gum; 4 mg|Medicated chewing gum; 15 mg/16 h|Transdermal patch
circadin: 2 mg|Prolonged-release tablets
omacor: 1 g|Soft capsules
crestor: 5 mg|Film-coated tablets; 10 mg|Film-coated tablets; 20 mg|Film-coated tablets; 40 mg|Film-coated tablets
cozaar: 50 mg|Film-coated tablets; 100 mg|Film-coated tablets
januvia: 50 mg|Film-coated tablets; 100 mg|Film-coated tablets
"""

# Brands made by Jordanian companies, found in public registration records (mostly the
# Lebanese MoPH register, which lists the Jordanian manufacturer). Shown as "to confirm"
# until matched to JFDA.  Brand|entry id|company|strength^form^code ; ...|source url(s, space-separated)
JOB = r"""
Finallerg|cetirizine|Pharma International Co. (Jordan)|10 mg^Film-coated tablets^tab ; 5 mg/5 mL^Oral solution^syr|https://www.moph.gov.lb/fr/Drugs/view/5247 https://mophweb.intouchmena.com/en/Drugs/view/5392
Layal|levocetirizine|JOSWE Medical (Jordan)|5 mg^Tablets^tab|https://www.pharmacompass.com/actd-ctd-product-list/joswe-medical
Loradad|loratadine|Dar Al Dawa (Jordan)|10 mg^Tablets^tab|https://medicarcp.com/en/products/details/Loradad%20Tablets
Rina|desloratadine|Dar Al Dawa (Jordan)|5 mg^Film-coated tablets^tab|https://www.MoPH.gov.lb/userfiles/files/Drugs/DrugsTechnicalCommittee2018/Decisions8_3_2018.pdf
Exofen|fexofenadine|The United Pharmaceutical Mfg. Co. (Jordan)|120 mg^Film-coated tablets^tab ; 180 mg^Film-coated tablets^tab|https://www.MoPH.gov.lb/userfiles/drugs_technical_committee/Agenda11.10.2012.pdf
Lukast|montelukast|Pharma International Co. (Jordan)|10 mg^Film-coated tablets^tab ; 5 mg^Chewable tablets^tab ; 4 mg^Chewable tablets^tab|https://www.efda.gov.et/wp-content/uploads/2024/02/Montelukast-sodium-5-mg-Chewable-Tablets_LUKAST_PHARMA-INTERNATIONAL-CO.pdf https://www.moph.gov.lb/ar/Drugs/view/5172
Motrinex|montelukast|Dar Al Dawa (Jordan)|10 mg^Film-coated tablets^tab|https://www.moph.gov.lb/ar/Drugs/view/5172
Mixif|cefixime|Dar Al Dawa (Jordan)|100 mg/5 mL^Powder for oral suspension^syr|https://dwaey.com/book.php?id=6846
Ambolar|ambroxol|Dar Al Dawa (Jordan)|15 mg/5 mL^Syrup^syr|https://pharmazone.com/products/ambolar-15mg-5ml-100ml-cherry-strawberry https://dwaey.com/price.php?id=872
Razon|pantoprazole|The Jordanian Pharmaceutical Manufacturing Co. (JPM)|20 mg^Gastro-resistant tablets^tab ; 40 mg^Gastro-resistant tablets^tab|https://moph.gov.lb/en/Drugs/view/68 https://www.moph.gov.lb/en/Drugs/index/3/80448/page:3/sort:Drug.atc/direction:ASC
Pantover|pantoprazole|Jordan River Pharmaceutical Industries|40 mg^Gastro-resistant tablets^tab|https://www.moph.gov.lb/en/Drugs/view/65
Flamex|celecoxib|JOSWE Medical (Jordan)|200 mg^Capsules^cap ; 400 mg^Capsules^cap|https://rafpharmacy.com/Product/Flamex-200mg-Capsules-30s/4774 https://rafpharmacy.com/product/Flamex-400mg-Capsules-30s/2236
Lacine|losartan|The Jordanian Pharmaceutical Manufacturing Co. (JPM)|50 mg^Film-coated tablets^tab|https://www.moph.gov.lb/fr/Drugs/view/1563
Robust|rosuvastatin|Dar Al Dawa (Jordan)|^Tablets^tab|https://medicarcp.com/website/pdf/pils/7796%20-%20en.pdf
Lanzotec|lansoprazole|JOSWE Medical (Jordan)|15 mg^Capsules^cap ; 30 mg^Capsules^cap|https://www.moph.gov.lb/en/Drugs/index/3/80448/page:3/sort:Drug.atc/direction:ASC
Andesart|candesartan|The Jordanian Pharmaceutical Manufacturing Co. (JPM)|16 mg^Tablets^tab|https://moph.gov.lb/ar/Drugs/view/1694
Blopress|candesartan|Arab Pharmaceutical Manufacturing (APM, Jordan) under licence from Takeda|16 mg^Tablets^tab|https://moph.gov.lb/ar/Drugs/view/1694
Amlodar|amlodipine|Dar Al Dawa (Jordan)|5 mg^Capsules^cap|https://moph.gov.lb/en/Drugs/view/1546
Amogine|lamotrigine|Hikma Pharmaceuticals (Jordan)|100 mg^Tablets^tab|https://www.MoPH.gov.lb/userfiles/drugs_technical_committee/Agenda11.10.2012.pdf
Mycoheal|miconazole|Dar Al Dawa (Jordan)|2%^Oral gel^top|https://www.vademecum.es/laboratorio-medicamento-dar+aldawa-sa_6000046_1
"""

# a|b|severity|effect|management
PAIRS = r"""
pseudoephedrine|linezolid|major|Linezolid is a weak MAO inhibitor; with pseudoephedrine it can cause a hypertensive reaction.|Avoid the combination; use saline or a short course of a topical decongestant instead.
rosuvastatin|cyclosporine|ci|Ciclosporin inhibits OATP1B1 and BCRP and raises rosuvastatin exposure about 7-fold → myopathy and rhabdomyolysis.|Contraindicated. Use another lipid-lowering option (e.g., low-dose pravastatin or fluvastatin with monitoring).
rosuvastatin|warfarin|moderate|Rosuvastatin can raise the INR when started or when the dose is increased.|Check the INR at start and after each dose change.
rosuvastatin|antacid-almg|minor|Aluminium/magnesium antacids reduce rosuvastatin absorption by about half.|Give the antacid at least 2 hours after rosuvastatin.
celecoxib|warfarin|moderate|Celecoxib can raise the INR and adds GI bleeding risk.|Avoid if possible; otherwise check the INR closely and add gastroprotection.
celecoxib|fluconazole|moderate|Fluconazole inhibits CYP2C9 and roughly doubles celecoxib levels.|Start celecoxib at the lowest dose (halve it).
fexofenadine|antacid-almg|minor|Aluminium/magnesium antacids reduce fexofenadine absorption.|Separate doses by about 2 hours.
methotrexate|pantoprazole|moderate|PPIs can delay methotrexate clearance, mainly with high-dose methotrexate → toxicity.|Consider stopping the PPI around high-dose methotrexate or use an H2 blocker; monitor levels.
mebendazole|metronidazole|major|Combined use has been linked to Stevens–Johnson syndrome and toxic epidermal necrolysis.|Avoid using them together.
"""

# a|b|effect (Arabic)|management (Arabic) – same pairs and order as PAIRS
PAIRS_AR = r"""
pseudoephedrine|linezolid|اللينيزوليد مثبط ضعيف لإنزيم MAO، ومع السودوإيفيدرين ممكن يعمل ارتفاع حاد بالضغط.|تجنب الجمع؛ استعمل محلول ملحي أو مزيل احتقان موضعي لفترة قصيرة بداله.
rosuvastatin|cyclosporine|السيكلوسبورين بيثبط OATP1B1 وBCRP فبيرفع مستوى الروزوفاستاتين حوالي 7 أضعاف، وهاد بيسبب اعتلال عضلي وانحلال عضلات.|ممنوع الجمع. استعمل بديل لخفض الدهون (مثل برافاستاتين أو فلوفاستاتين بجرعة قليلة مع المراقبة).
rosuvastatin|warfarin|الروزوفاستاتين ممكن يرفع الـ INR لما نبلش فيه أو نرفع جرعته.|افحص الـ INR بالبداية وبعد كل تغيير جرعة.
rosuvastatin|antacid-almg|مضادات الحموضة اللي فيها ألمنيوم ومغنيسيوم بتقلل امتصاص الروزوفاستاتين للنص تقريباً.|خلي مضاد الحموضة بعد الروزوفاستاتين بساعتين على الأقل.
celecoxib|warfarin|السيليكوكسيب ممكن يرفع الـ INR وبيزيد خطر نزيف المعدة.|تجنبه إذا بتقدر؛ وإلا راقب الـ INR عن قرب وأضف حماية للمعدة.
celecoxib|fluconazole|الفلوكونازول بيثبط CYP2C9 فبيضاعف مستوى السيليكوكسيب تقريباً.|ابدأ السيليكوكسيب بأقل جرعة (نص الجرعة).
fexofenadine|antacid-almg|مضادات الحموضة اللي فيها ألمنيوم ومغنيسيوم بتقلل امتصاص الفيكسوفينادين.|افصل بين الجرعتين حوالي ساعتين.
methotrexate|pantoprazole|مثبطات مضخة البروتون ممكن تأخر طرح الميثوتريكسات، خصوصاً بالجرعات العالية، فبتزيد سميته.|فكّر توقف الـ PPI حوالين جرعة الميثوتريكسات العالية أو استعمل حاصر H2؛ وراقب المستويات.
mebendazole|metronidazole|استعمالهم مع بعض انربط بمتلازمة ستيفنز-جونسون وانحلال البشرة السمي.|تجنب استعمالهم مع بعض.
"""
