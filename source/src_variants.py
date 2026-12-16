# product id: strength|form|active ingredients (optional, for combinations) ; next variant ...
VAR = r"""
panadol: 500 mg|Tablets
perfalgan: 1 g/100 mL|Solution for infusion
norgesic: 35/450 mg|Tablets|Orphenadrine citrate 35 mg + Paracetamol 450 mg
norvasc: 5 mg|Tablets; 10 mg|Tablets
exforge: 5/80 mg|Film-coated tablets|Amlodipine 5 mg + Valsartan 80 mg; 5/160 mg|Film-coated tablets|Amlodipine 5 mg + Valsartan 160 mg; 10/160 mg|Film-coated tablets|Amlodipine 10 mg + Valsartan 160 mg
caduet: 5/10 mg|Film-coated tablets|Amlodipine 5 mg + Atorvastatin 10 mg; 10/10 mg|Film-coated tablets|Amlodipine 10 mg + Atorvastatin 10 mg
lipitor: 10 mg|Film-coated tablets; 20 mg|Film-coated tablets; 40 mg|Film-coated tablets; 80 mg|Film-coated tablets
concor: 2.5 mg|Film-coated tablets; 5 mg|Film-coated tablets; 10 mg|Film-coated tablets
lasix: 40 mg|Tablets; 20 mg/2 mL|Injection
aldactone: 25 mg|Film-coated tablets; 50 mg|Film-coated tablets; 100 mg|Film-coated tablets
renitec: 5 mg|Tablets; 10 mg|Tablets; 20 mg|Tablets
coumadin: 1 mg|Tablets; 3 mg|Tablets; 5 mg|Tablets
xarelto: 2.5 mg|Film-coated tablets; 10 mg|Film-coated tablets; 15 mg|Film-coated tablets; 20 mg|Film-coated tablets
pradaxa: 75 mg|Hard capsules; 110 mg|Hard capsules; 150 mg|Hard capsules
plavix: 75 mg|Film-coated tablets
brilinta: 90 mg|Film-coated tablets
lanoxin: 0.25 mg|Tablets; 0.5 mg/2 mL|Injection
cordarone: 200 mg|Tablets; 150 mg/3 mL|Injection
glucophage: 500 mg|Film-coated tablets; 850 mg|Film-coated tablets; 1000 mg|Film-coated tablets
lantus: 100 units/mL|Pre-filled pen
toujeo: 300 units/mL|Pre-filled pen
diamicron-mr: 30 mg|Modified-release tablets; 60 mg|Modified-release tablets
amaryl: 1 mg|Tablets; 2 mg|Tablets; 3 mg|Tablets; 4 mg|Tablets
daonil: 5 mg|Tablets
euthyrox: 25 mcg|Tablets; 50 mcg|Tablets; 75 mcg|Tablets; 100 mcg|Tablets; 125 mcg|Tablets; 150 mcg|Tablets
losec: 20 mg|Gastro-resistant capsules; 40 mg|Powder for injection
nexium: 20 mg|Gastro-resistant tablets; 40 mg|Gastro-resistant tablets; 40 mg|Powder for injection
primperan: 10 mg|Tablets; 10 mg/2 mL|Injection
duphalac: 3.3 g/5 mL|Oral solution
rocephin: 500 mg|Powder for injection; 1 g|Powder for injection; 2 g|Powder for injection
meronem: 500 mg|Powder for injection; 1 g|Powder for injection
tazocin: 4.5 g|Powder for infusion|Piperacillin 4 g + Tazobactam 0.5 g
ciprobay: 250 mg|Film-coated tablets; 500 mg|Film-coated tablets; 400 mg/200 mL|Solution for infusion
clexane: 20 mg/0.2 mL|Pre-filled syringe; 40 mg/0.4 mL|Pre-filled syringe; 60 mg/0.6 mL|Pre-filled syringe; 80 mg/0.8 mL|Pre-filled syringe; 100 mg/1 mL|Pre-filled syringe
ventolin: 100 mcg/dose|Pressurised inhaler; 2.5 mg/2.5 mL|Nebules
symbicort-turbuhaler: 160/4.5 mcg|Inhalation powder (Turbuhaler)|Budesonide 160 mcg + Formoterol 4.5 mcg; 80/4.5 mcg|Inhalation powder (Turbuhaler)|Budesonide 80 mcg + Formoterol 4.5 mcg
foracort-rotacaps: 100/6 mcg|Inhalation capsules|Budesonide 100 mcg + Formoterol 6 mcg; 200/6 mcg|Inhalation capsules|Budesonide 200 mcg + Formoterol 6 mcg; 400/6 mcg|Inhalation capsules|Budesonide 400 mcg + Formoterol 6 mcg
keppra: 500 mg|Film-coated tablets; 500 mg/5 mL|Concentrate for infusion
dormicum: 5 mg/5 mL|Injection; 15 mg/3 mL|Injection
augmentin: 625 mg|Film-coated tablets|Amoxicillin 500 mg + Clavulanic acid 125 mg; 1 g|Film-coated tablets|Amoxicillin 875 mg + Clavulanic acid 125 mg; 457 mg/5 mL|Powder for oral suspension|Amoxicillin 400 mg + Clavulanic acid 57 mg per 5 mL; 1.2 g|Powder for injection|Amoxicillin 1 g + Clavulanic acid 200 mg
amoclan: 625 mg|Tablets|Amoxicillin 500 mg + Clavulanic acid 125 mg; 1 g|Tablets|Amoxicillin 875 mg + Clavulanic acid 125 mg; 457 mg/5 mL|Powder for oral suspension|Amoxicillin 400 mg + Clavulanic acid 57 mg per 5 mL; 312 mg/5 mL|Powder for oral suspension|Amoxicillin 250 mg + Clavulanic acid 62.5 mg per 5 mL
diovan: 80 mg|Film-coated tablets; 160 mg|Film-coated tablets; 320 mg|Film-coated tablets
co-diovan: 80/12.5 mg|Film-coated tablets|Valsartan 80 mg + Hydrochlorothiazide 12.5 mg; 160/12.5 mg|Film-coated tablets|Valsartan 160 mg + Hydrochlorothiazide 12.5 mg; 160/25 mg|Film-coated tablets|Valsartan 160 mg + Hydrochlorothiazide 25 mg
entresto: 24/26 mg|Film-coated tablets|Sacubitril 24 mg + Valsartan 26 mg; 49/51 mg|Film-coated tablets|Sacubitril 49 mg + Valsartan 51 mg; 97/103 mg|Film-coated tablets|Sacubitril 97 mg + Valsartan 103 mg
atacand: 8 mg|Tablets; 16 mg|Tablets; 32 mg|Tablets
capoten: 25 mg|Tablets; 50 mg|Tablets
moduretic: 5/50 mg|Tablets|Amiloride 5 mg + Hydrochlorothiazide 50 mg
natrilix-sr: 1.5 mg|Prolonged-release tablets
tenormin: 50 mg|Film-coated tablets; 100 mg|Film-coated tablets
dilatrend: 6.25 mg|Tablets; 12.5 mg|Tablets; 25 mg|Tablets
betaloc: 100 mg|Tablets; 5 mg/5 mL|Injection
nebilet: 5 mg|Tablets
inderal: 10 mg|Tablets; 40 mg|Tablets
procoralan: 5 mg|Film-coated tablets; 7.5 mg|Film-coated tablets
vastarel-mr: 35 mg|Modified-release tablets
adalat: 20 mg|Prolonged-release tablets (Retard); 30 mg|Prolonged-release tablets (LA); 60 mg|Prolonged-release tablets (LA)
isoptin: 40 mg|Film-coated tablets; 80 mg|Film-coated tablets; 240 mg|Sustained-release tablets
imdur: 60 mg|Extended-release tablets
persantin: 75 mg|Coated tablets
aldomet: 250 mg|Film-coated tablets
physiotens: 0.2 mg|Film-coated tablets; 0.4 mg|Film-coated tablets
cardura: 2 mg|Tablets; 4 mg|Tablets
lescol-xl: 80 mg|Prolonged-release tablets
lipanthyl: 200 mg|Capsules
galvus: 50 mg|Tablets
trajenta: 5 mg|Film-coated tablets
jardiance: 10 mg|Film-coated tablets; 25 mg|Film-coated tablets
forxiga: 10 mg|Film-coated tablets
novorapid: 100 units/mL|Pre-filled pen
actrapid: 100 units/mL|Vial
mixtard-30: 100 units/mL|Vial
novomix-30: 100 units/mL|Pre-filled pen
tresiba: 100 units/mL|Pre-filled pen
mimpara: 30 mg|Film-coated tablets; 60 mg|Film-coated tablets
one-alpha: 0.25 mcg|Soft capsules; 1 mcg|Soft capsules
creon: 10000 units|Gastro-resistant capsules; 25000 units|Gastro-resistant capsules
hepa-merz: 3 g|Granules in sachets; 5 g/10 mL|Concentrate for infusion
ursofalk: 250 mg|Capsules
duspatalin: 135 mg|Tablets; 200 mg|Prolonged-release capsules
motilium: 10 mg|Film-coated tablets
buscopan: 10 mg|Coated tablets; 20 mg/mL|Injection
dulcolax: 5 mg|Gastro-resistant tablets; 10 mg|Suppositories
pentasa: 500 mg|Prolonged-release tablets; 1 g|Prolonged-release tablets; 1 g|Suppositories
salazopyrin: 500 mg|Tablets
zofran: 8 mg|Film-coated tablets; 4 mg/2 mL|Injection; 8 mg/4 mL|Injection
sandostatin: 0.05 mg/mL|Injection; 0.1 mg/mL|Injection
zinnat: 250 mg|Film-coated tablets; 500 mg|Film-coated tablets
zinacef: 750 mg|Powder for injection; 1.5 g|Powder for injection
klacid: 250 mg|Film-coated tablets; 500 mg|Film-coated tablets
zithromax: 250 mg|Capsules; 500 mg|Film-coated tablets; 200 mg/5 mL|Powder for oral suspension
dalacin-c: 150 mg|Capsules; 300 mg|Capsules; 300 mg/2 mL|Injection
vibramycin: 100 mg|Capsules
tavanic: 500 mg|Film-coated tablets; 500 mg/100 mL|Solution for infusion
flagyl: 250 mg|Tablets; 500 mg|Tablets; 500 mg/100 mL|Solution for infusion
bactrim: 400/80 mg|Tablets|Sulfamethoxazole 400 mg + Trimethoprim 80 mg
diflucan: 150 mg|Capsules; 200 mg/100 mL|Solution for infusion
vfend: 50 mg|Film-coated tablets; 200 mg|Film-coated tablets; 200 mg|Powder for infusion
cresemba: 100 mg|Hard capsules|Isavuconazole 100 mg (as isavuconazonium sulfate 186 mg); 200 mg|Powder for infusion|Isavuconazole 200 mg (as isavuconazonium sulfate 372 mg)
zovirax: 200 mg|Tablets; 400 mg|Tablets; 800 mg|Tablets; 250 mg|Powder for infusion; 5%|Cream
valcyte: 450 mg|Film-coated tablets
tamiflu: 75 mg|Hard capsules
fluvir: 75 mg|Hard capsules
baraclude: 0.5 mg|Film-coated tablets; 1 mg|Film-coated tablets
zeffix: 100 mg|Film-coated tablets
vemlidy: 25 mg|Film-coated tablets
rifadin: 150 mg|Capsules; 300 mg|Capsules
veklury: 100 mg|Powder for infusion
maxipime: 1 g|Powder for injection; 2 g|Powder for injection
claforan: 1 g|Powder for injection
fortum: 1 g|Powder for injection; 2 g|Powder for injection
tienam: 500/500 mg|Powder for infusion|Imipenem 500 mg + Cilastatin 500 mg
invanz: 1 g|Powder for infusion
zerbaxa: 1 g/0.5 g|Powder for infusion|Ceftolozane 1 g + Tazobactam 0.5 g
zavicefta: 2 g/0.5 g|Powder for infusion|Ceftazidime 2 g + Avibactam 0.5 g
targocid: 200 mg|Powder for injection; 400 mg|Powder for injection
tygacil: 50 mg|Powder for infusion
zyvox: 600 mg|Film-coated tablets; 600 mg/300 mL|Solution for infusion
cancidas: 50 mg|Powder for infusion; 70 mg|Powder for infusion
mycamine: 50 mg|Powder for infusion; 100 mg|Powder for infusion
ecalta: 100 mg|Powder for infusion
ambisome: 50 mg|Powder for infusion
engerix-b: 20 mcg/1 mL|Suspension for injection
imuran: 50 mg|Film-coated tablets
cellcept: 500 mg|Film-coated tablets
myfortic: 180 mg|Gastro-resistant tablets; 360 mg|Gastro-resistant tablets
prograf: 0.5 mg|Hard capsules; 1 mg|Hard capsules; 5 mg|Hard capsules
advagraf: 0.5 mg|Prolonged-release capsules; 1 mg|Prolonged-release capsules; 3 mg|Prolonged-release capsules; 5 mg|Prolonged-release capsules
sandimmun-neoral: 25 mg|Soft capsules; 50 mg|Soft capsules; 100 mg|Soft capsules
rapamune: 1 mg|Coated tablets
thymoglobulin: 25 mg|Powder for infusion
revolade: 25 mg|Film-coated tablets; 50 mg|Film-coated tablets
hydrea: 500 mg|Capsules
tegretol: 200 mg|Tablets; 200 mg CR|Prolonged-release tablets; 400 mg CR|Prolonged-release tablets
depakine: 200 mg|Gastro-resistant tablets; 500 mg|Gastro-resistant tablets; 400 mg|Powder for injection
depakine-chrono: 500 mg|Prolonged-release tablets
lamictal: 25 mg|Tablets; 50 mg|Tablets; 100 mg|Tablets
topamax: 25 mg|Film-coated tablets; 50 mg|Film-coated tablets; 100 mg|Film-coated tablets
neurontin: 300 mg|Capsules; 400 mg|Capsules; 600 mg|Film-coated tablets
rivotril: 0.5 mg|Tablets; 2 mg|Tablets
valium: 10 mg/2 mL|Injection
epanutin: 100 mg|Capsules; 250 mg/5 mL|Injection
haldol: 5 mg|Tablets; 5 mg/mL|Injection
saroten: 10 mg|Film-coated tablets; 25 mg|Film-coated tablets
sinemet: 25/250 mg|Tablets|Carbidopa 25 mg + Levodopa 250 mg
pk-merz: 100 mg|Film-coated tablets
stugeron-forte: 75 mg|Capsules
nimotop: 30 mg|Film-coated tablets
ketalar: 50 mg/mL|Injection
anexate: 0.5 mg/5 mL|Injection
clenil-modulite: 50 mcg/dose|Pressurised inhaler; 100 mcg/dose|Pressurised inhaler; 250 mcg/dose|Pressurised inhaler
pulmicort-respules: 0.25 mg/mL|Nebuliser suspension; 0.5 mg/mL|Nebuliser suspension
foradil: 12 mcg|Inhalation capsules
seretide-diskus: 50/100 mcg|Inhalation powder (Diskus)|Salmeterol 50 mcg + Fluticasone propionate 100 mcg; 50/250 mcg|Inhalation powder (Diskus)|Salmeterol 50 mcg + Fluticasone propionate 250 mcg; 50/500 mcg|Inhalation powder (Diskus)|Salmeterol 50 mcg + Fluticasone propionate 500 mcg
combivent-udv: 0.5/2.5 mg per 2.5 mL|Nebuliser solution|Ipratropium 0.5 mg + Salbutamol 2.5 mg per 2.5 mL
berodual: 20/50 mcg/dose|Pressurised inhaler|Ipratropium 20 mcg + Fenoterol 50 mcg per dose
fucidin: 2%|Cream|Fusidic acid 2%; 2%|Ointment|Sodium fusidate 2%
daktarin: 2%|Cream; 2%|Oral gel
betnovate: 0.1%|Cream|Betamethasone (as valerate) 0.1%
flamazine: 1%|Cream
contractubex: Gel|Gel|Allium cepa extract + Heparin sodium + Allantoin
voltaren: 50 mg|Gastro-resistant tablets; 100 mg|Sustained-release tablets; 75 mg/3 mL|Injection; 1%|Emulgel
procto-glyvenol: 400/40 mg|Suppositories|Tribenoside 400 mg + Lidocaine 40 mg
sopa-k: |Oral|Potassium gluconate
konakion: 10 mg/mL|Injection
cyklokapron: 500 mg/5 mL|Injection
neupogen: 30 MU (0.3 mg)|Solution for injection
neorecormon: 2000 IU|Pre-filled syringe; 4000 IU|Pre-filled syringe
aranesp: 10 mcg|Pre-filled syringe; 20 mcg|Pre-filled syringe; 30 mcg|Pre-filled syringe; 40 mcg|Pre-filled syringe; 60 mcg|Pre-filled syringe; 100 mcg|Pre-filled syringe; 300 mcg|Pre-filled syringe
desferal: 500 mg|Powder for injection
cosmofer: 100 mg/2 mL|Injection
innohep: 4500 IU|Pre-filled syringe; 10000 IU|Pre-filled syringe; 14000 IU|Pre-filled syringe; 18000 IU|Pre-filled syringe; 20000 IU/mL|Vial
hibor: 2500 IU|Pre-filled syringe; 3500 IU|Pre-filled syringe; 5000 IU|Pre-filled syringe; 7500 IU|Pre-filled syringe; 10000 IU|Pre-filled syringe
adenocor: 6 mg/2 mL|Injection
apresoline: 20 mg|Powder for injection
solu-medrol: 40 mg|Powder for injection; 125 mg|Powder for injection; 500 mg|Powder for injection; 1 g|Powder for injection
solu-cortef: 100 mg|Powder for injection
haes-steril: 6%|Solution for infusion; 10%|Solution for infusion
aminoven: 10%|Solution for infusion
omnic: 0.4 mg|Modified-release capsules
mestinon: 60 mg|Tablets
"""

# keywords found in Al-Bashir labels -> brand name
BASHIR_BRANDS = {
 'Creon':'Creon','Foracort':'Foracort','Revolade':'Revolade','Saroten':'Saroten','Xarelto':'Xarelto','Tamiflu':'Tamiflu',
 'Fluvir':'Fluvir','Floratil':'Floratil','Cresemba':'Cresemba','Jardiance':'Jardiance','Toujeo':'Toujeo','NovoRapid':'NovoRapid',
 'Lantus':'Lantus','Mixtard':'Mixtard','Actrapid':'Actrapid','NovoMix':'NovoMix','Tresiba':'Tresiba','Hibor':'Hibor',
 'Zavicefta':'Zavicefta','Clenil':'Clenil','Pulmicort':'Pulmicort','Symbicort':'Symbicort','Nocuf':'Nocuf','Contractubex':'Contractubex',
 'Atrovent Comp':'Atrovent Comp','Hepa-Merz':'Hepa-Merz','Procto-Glyvenol':'Procto-Glyvenol','Sopa-K':'Sopa-K','Combivent':'Combivent',
 'Seretide':'Seretide','MEBO':'MEBO','HAES':'HAES'
}
