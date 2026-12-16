# Corrections from the image/pack audit (15-12-2026).
# Applied AFTER IDs and image paths are generated, so every ID and image path stays stable.
# key = variant ID; fields: s (strength), a (ingredients), f (form), lbl (local trade label),
#        nt / na (note EN / AR)
FIX = {
 'amoclan-625mg-tab': dict(lbl='Amoclan Forte'),
 'amoclan-457mg-5ml-syr': dict(lbl='Amoclan BID 457'),
 'amoclan-312mg-5ml-syr': dict(s='312.5 mg/5 mL'),
 'isoptin-40mg-tab': dict(lbl='Isoptin mite'),
 'berodual-20-50mcg-dose-inh': dict(lbl='Berodual N'),
 'concor-2_5mg-tab': dict(nt='May be marketed as Concor Cor in some markets.', na='قد يُسوَّق باسم Concor Cor ببعض الأسواق.'),
 'contractubex-gel-top': dict(s='', a='Allium cepa extract 10% + Heparin sodium 50 IU/g + Allantoin 1%'),
 'sopa-k-std-syr': dict(s='312 mg/mL', f='Oral solution', a='Potassium gluconate 312 mg/mL (1.56 g/5 mL ≈ 6.7 mmol K⁺ per 5 mL)'),
 'duphalac-3_3g-5ml-syr': dict(s='3.335 g/5 mL (667 g/L)'),
 'betaloc-5mg-5ml-inj': dict(s='5 mg/5 mL (1 mg/mL)'),
 'rocephin-500mg-inj': dict(nt='IM packs (with lidocaine diluent) and IV packs are different — check the diluent and route.', na='عبوة العضل (مع مذيب ليدوكائين) غير عبوة الوريد. تأكد من المذيب وطريق الإعطاء.'),
 'rocephin-1g-inj': dict(nt='IM packs (with lidocaine diluent) and IV packs are different — check the diluent and route.', na='عبوة العضل (مع مذيب ليدوكائين) غير عبوة الوريد. تأكد من المذيب وطريق الإعطاء.'),
 'norvasc-5mg-tab': dict(nt='Jordan listings show Norvasc as capsules — check the local pack.', na='السجلات الأردنية بتذكر Norvasc ككبسولات. تأكد من العبوة المحلية.'),
 'norvasc-10mg-tab': dict(nt='Jordan listings show Norvasc as capsules — check the local pack.', na='السجلات الأردنية بتذكر Norvasc ككبسولات. تأكد من العبوة المحلية.'),
 'neupogen-30mu-inj': dict(nt='Fill volume differs between packs (syringe vs vial) — check the pack.', na='حجم التعبئة بيختلف بين العبوات (حقنة جاهزة أو فيال). راجع العبوة.'),
 'engerix-b-20mcg-1ml-inj': dict(f='Suspension for injection (vial or pre-filled syringe)'),
}
# images that must not be shown (wrong picture in the batch)
BAD_IMAGES = {
 'Medicines/Imdur/Imdur_60mg_Tablets.webp',  # placeholder logo, not the product
}
