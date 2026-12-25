# Trade names that a source file had linked to the wrong active ingredient.
# Every row of the two lists carries its own ingredient text; test/brandchk.py compares it with the drug it was linked to.
# id|Name|Arabic|Class|systems|forms|legal|flags|aka|parts
GEN = r"""
strontium-ranelate|Strontium ranelate|سترونتيوم رانيلات|Bone-forming and antiresorptive agent|endo,msk|sach|rx||Protelos|
imiglucerase|Imiglucerase|إيميغلوسيراز|Enzyme replacement (Gaucher disease)|nutr|inj|rx||Cerezyme|
testosterone|Testosterone|تستوستيرون|Androgen|endo|inj,top|rx||testosterone enanthate,testosterone cypionate|
desogestrel|Desogestrel (progestogen-only pill)|ديسوجيستريل (حبة بروجستيرون فقط)|Progestogen-only contraceptive|obs|tab|rx|3a4s|minipill,POP|
aprepitant|Aprepitant|أبريبيتانت|NK1-receptor antagonist antiemetic|gi|cap|rx|3a4s|Emend|
euphorbia-prostrata|Euphorbia prostrata extract|خلاصة الفربيون (Euphorbia prostrata)|Haemorrhoidal preparation (oral)|gi|tab|||Sitcom|
amoxicillin-flucloxacillin|Amoxicillin / Flucloxacillin|أموكسيسيلين / فلوكلوكساسيلين|Aminopenicillin + penicillinase-resistant penicillin|inf|cap,syr|rx||Flumox,co-fluampicil|amoxicillin,flucloxacillin
diazepam-clidinium|Diazepam / Clidinium|ديازيبام / كليدينيوم|Benzodiazepine + anticholinergic antispasmodic|gi|tab|ctrl|ac|Distedon|diazepam
paracetamol-propyphenazone-caffeine|Paracetamol / Propyphenazone / Caffeine|باراسيتامول / بروبيفينازون / كافيين|Analgesic|cns|tab|||Saridon|paracetamol
chloramphenicol-dexamethasone-tetrahydrozoline|Chloramphenicol / Dexamethasone / Tetrahydrozoline (eye)|كلورامفينيكول / ديكساميثازون / تتراهيدروزولين (عين)|Antibiotic + corticosteroid eye drops|eye|eye|rx||Phenidexoline|
calcium-chloride|Calcium chloride|كلوريد الكالسيوم|Electrolyte – calcium replacement|nutr|inj|rx|||
betamethasone-systemic|Betamethasone (injection / oral)|بيتاميثازون (حقن وفموي)|Glucocorticoid (long-acting, systemic)|endo,immuno,msk|inj|rx|steroid,hypok|Diprofos,Celestone|
betamethasone-eye|Betamethasone (eye / ear / nose drops)|بيتاميثازون (قطرة عين وأذن وأنف)|Corticosteroid eye drops|eye,ent|eye|rx|||
beclomethasone-nasal|Beclometasone (nasal)|بيكلوميثازون (بخاخ أنف)|Intranasal corticosteroid|ent|nas|rx||Beconase,Rino Clenil|
budesonide-nasal|Budesonide (nasal)|بوديزونايد (بخاخ أنف)|Intranasal corticosteroid|ent|nas|rx||Rhinocort|
budesonide-oral|Budesonide (oral / rectal, bowel)|بوديزونايد (للأمعاء)|Locally acting corticosteroid for the bowel|gi|cap|rx|3a4s|Entocort,Cortiment|
ciprofloxacin-eye|Ciprofloxacin (eye / ear drops)|سيبروفلوكساسين (قطرة عين وأذن)|Fluoroquinolone eye / ear drops|eye,ent|eye|rx||Ciloxan|
ciclosporin-eye|Ciclosporin (eye)|سيكلوسبورين (للعين)|Calcineurin inhibitor eye drops|eye|eye|rx||Restasis,cyclosporine eye|
prednisolone-eye|Prednisolone (eye)|بريدنيزولون (قطرة عين)|Corticosteroid eye drops|eye|eye|rx||Pred Forte|
diclofenac-eye|Diclofenac (eye)|ديكلوفيناك (قطرة عين)|NSAID eye drops|eye|eye|rx||Voltaren Ophtha|
indomethacin-eye|Indomethacin (eye)|إندوميثاسين (قطرة عين)|NSAID eye drops|eye|eye|rx||Indocollyre|
clotrimazole-ear|Clotrimazole (ear)|كلوتريمازول (قطرة أذن)|Antifungal ear drops|ent|eye|||Clotrex Otic|
hyaluronate-filler|Hyaluronic acid (dermal filler)|حمض الهيالورونيك (فيلر جلدي)|Dermal filler (medical device)|derm|inj||||
hyaluronate-bladder|Sodium hyaluronate (bladder)|هيالورونات الصوديوم (داخل المثانة)|Bladder instillation (GAG replacement)|gu|inj|rx|||
"""
CLS_AR = {
"Bone-forming and antiresorptive agent": "دواء هشاشة بيبني العظم وبيقلل هدمه",
"Enzyme replacement (Gaucher disease)": "إنزيم تعويضي (داء غوشيه)",
"Androgen": "أندروجين",
"Progestogen-only contraceptive": "مانع حمل بروجستيرون فقط",
"NK1-receptor antagonist antiemetic": "مضاد إقياء (حاصر مستقبلات NK1)",
"Haemorrhoidal preparation (oral)": "دواء بواسير بالفم",
"Aminopenicillin + penicillinase-resistant penicillin": "بنسلين أميني + بنسلين مقاوم للبنسليناز",
"Benzodiazepine + anticholinergic antispasmodic": "بنزوديازيبين + مضاد تشنج مضاد للكولين",
"Antibiotic + corticosteroid eye drops": "مضاد حيوي + كورتيزون (قطرة عين)",
"Electrolyte – calcium replacement": "كهرل – تعويض كالسيوم",
"Glucocorticoid (long-acting, systemic)": "كورتيكوستيرويد جهازي طويل المفعول",
"Intranasal corticosteroid": "كورتيزون أنفي",
"Locally acting corticosteroid for the bowel": "كورتيزون موضعي المفعول للأمعاء",
"Fluoroquinolone eye / ear drops": "قطرة فلوروكينولون للعين والأذن",
"Calcineurin inhibitor eye drops": "قطرة مثبط كالسينيورين للعين",
"Antifungal ear drops": "قطرة أذن مضادة للفطريات",
"Dermal filler (medical device)": "فيلر جلدي (جهاز طبي)",
"Bladder instillation (GAG replacement)": "تقطير داخل المثانة (تعويض GAG)",
}
# wrong drug | pattern in the row's own ingredient text | right drug
ROWFIX = r"""
adenosine|euphorbia|euphorbia-prostrata
amisulpride|^sulpiride|sulpiride
amobarbital|phenobarbit|phenobarbital
apremilast|fingolimod|fingolimod
betamethasone|beclomet|beclomethasone
bromocriptine|strontium|strontium-ranelate
calcium-carbonate|calcium gluconate|calcium-gluconate
gluconate-glucoheptonate|^$|calcium-gluconate
cefazolin|cefadroxil|cefadroxil
ceftriaxone|clarithromycin|clarithromycin
chlorpheniramine|valproate|valproate
citalopram|escitalopram|escitalopram
dexamethasone|^betamethasone|betamethasone
digoxin|atorvastatin|atorvastatin
docetaxel|irinotecan|irinotecan
ferrous-gluconate|carboxymaltose|ferric-carboxymaltose
fosaprepitant|^aprepitant|aprepitant
gliclazide|testosterone undecanoate|testosterone-undecanoate
gliclazide|testosterone|testosterone
indapamide|esomeprazole|esomeprazole
interferon-beta|metformin|metformin
lamotrigine|gabapentin|gabapentin
levofloxacin|aminophylline|aminophylline
methylprednisolone|^prednisolone|prednisolone
omeprazole|losartan|losartan
paracetamol|hydroxyzine|hydroxyzine
paracetamol|omeprazole|omeprazole
paracetamol|pregabalin|pregabalin
progesterone|desogestrel|desogestrel
pyrethrins|perme?thrin|permethrin
rosuvastatin|escitalopram|escitalopram
sevelamer|imiglucerase|imiglucerase
tenofovir-af|remdesivir|remdesivir
verapamil|isosorbide dinitrate|isosorbide-dinitrate
calcitriol|alfacalcidol|alfacalcidol
dapagliflozin-metformin|^empagliflozin tab|empagliflozin
fluticasone-salmeterol|^fluticasone furoate [^,]*$|fluticasone
chlordiazepoxide-clidinium|diazepam|diazepam-clidinium
amoxicillin-clavulanate|flucloxacillin|amoxicillin-flucloxacillin
paracetamol-aspirin-caffeine|propyphenazone|paracetamol-propyphenazone-caffeine
neomycin-polymyxin-dexamethasone|chloramphenicol|chloramphenicol-dexamethasone-tetrahydrozoline
gpd-syrup|^guaifenesin [^,]*$|guaifenesin
potassium-chloride|^sodium chloride|sodium-chloride
amino-acids|^sodium chloride|sodium-chloride
potassium-chloride|^calcium chloride|calcium-chloride
chloride-2h2o|calcium chloride|calcium-chloride
chloride-dihydrated|calcium chloride|calcium-chloride
"""
# rows whose ingredient text only says "iron": the brand decides
BRANDFIX = {('ferrous-gluconate','Cosmofer'):'iron-dextran', ('ferrous-gluconate','Maltofer'):'iron-polymaltose', ('ferrous-gluconate','Veltifer'):'iron-sucrose'}
# pages that hold nothing once their rows are in the right place
DROP = {'perindopril-arginine','valproic-acid-valproate','cromoglycate','bacitracin-zinc-neomycin','alogliptin-metformin','neomycin-polymyxin-b-bacitracin-zinc','hyalurnate','hyalorounate','amobarbital','chloride-2h2o','chloride-dihydrated','pyrethrins'}
# list rows that name a brand with a page of its own
BRANDTO = {'11-080000-005': {'Cystistat': 'hyaluronate-bladder'},
 '06-060501-015': {'Sustanon': 'testosterone-testosterone-phenylpropionate-testosterone-deca'}}

# the same drug under two names, and rows for another route: old | pattern in "brand | full name | ingredient | form | ATC" (or the JFDA item text) | right page
ROUTEFIX = r"""
perindopril-arginine|.|perindopril
valproic-acid-valproate|.|valproate
cromoglycate|.|cromoglicate
bacitracin-zinc-neomycin|.|neomycin-bacitracin
alogliptin-metformin|.|metformin-alogliptin
neomycin-polymyxin-b-bacitracin-zinc|.|neomycin-polymyxin-b-bacitracin
hyalurnate|.|sodium-hyaluronate-eye
hyalorounate|.|hyaluronate-filler
sodium-hyaluronate-eye|opera|dermal|hyaluronate-filler
betamethasone|H02AB01|Citadone|betamethasone-systemic
betamethasone|S0[13]B|Ophtamesone|betamethasone-eye
beclomethasone|nasal|rino|beclomethasone-nasal
budesonide|R01AD05|nasal|budesonide-nasal
budesonide|entocort|cortiment|enema|caps 3|tab 9|budesonide-oral
ciprofloxacin|eye drops|S0[123]|ciprofloxacin-eye
cyclosporine|S01X|opt?hthalmic|optha|ciclosporin-eye
prednisolone|eye drops|S01[BC]|e/d|prednisolone-eye
diclofenac|eye drops|S01B|eyes|diclofenac-eye
indomethacin|eye drops|S01B|indomethacin-eye
clotrimazole|ear drops|otic|otozol|clotrimazole-ear
"""
# rows whose form was read wrongly from the pack text
FORMFIX = {('beclomethasone', 'Clenil', 'nas'): ('inh', 'Inhaler'), ('indomethacin', 'Elmetacin', 'nas'): ('top', 'Spray'), ('finasteride', 'Finjuve', 'nas'): ('top', 'Spray')}
# rows whose ATC code belongs to another route of the same drug
ATCFIX = {('beclomethasone', 'Clenil'), ('budesonide', 'Pulmicort')}
# catalogue products (photos, JFDA price search) that carry only the ingredient name
NAMEFIX = {'diprokwal': 'betamethasone-systemic', 'diprover': 'betamethasone-systemic', 'durafos': 'betamethasone-systemic', 'citadone': 'betamethasone-systemic', 'minimsprednisolonena': 'prednisolone-eye'}
ROUTE_G = {('betamethasone', 'inj'): 'betamethasone-systemic', ('betamethasone', 'eye'): 'betamethasone-eye', ('beclomethasone', 'nas'): 'beclomethasone-nasal', ('budesonide', 'nas'): 'budesonide-nasal', ('ciprofloxacin', 'eye'): 'ciprofloxacin-eye',
           ('cyclosporine', 'eye'): 'ciclosporin-eye', ('prednisolone', 'eye'): 'prednisolone-eye', ('diclofenac', 'eye'): 'diclofenac-eye', ('indomethacin', 'eye'): 'indomethacin-eye'}
