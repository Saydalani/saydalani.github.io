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
DROP = {'amobarbital','chloride-2h2o','chloride-dihydrated','pyrethrins'}
# list rows that name a brand with a page of its own
BRANDTO = {'06-060501-015': {'Sustanon': 'testosterone-testosterone-phenylpropionate-testosterone-deca'}}
