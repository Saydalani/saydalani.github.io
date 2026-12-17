# Mapping of the ingredient column of the JFDA drug list (Q2 2024, 1786 items) to Saydalani pages.
#   == header | class (EN) | class (AR)        -> class for the new pages that follow
#   ING|=id                                     -> ingredient belongs to an existing (or earlier-defined) page
#   ING|id|English name|Arabic name[|opts]      -> new page; opts: parts=a,b; cls=EN~AR; l=otc|ctrl|rx; f=flag,flag
#   +id|English name|Arabic name|opts            -> new page used only by row overrides
#   @item-code|id                                -> override for one list item
#   !BRAND|id                                    -> a brand that belongs to another page than its row
MAP = r"""
== Antacids | مضادات الحموضة
ALUMINIUM+MAGNESIUM|=antacid-almg
== Antispasmodic | مضاد تشنج
CHLORDIAZEPOXIDE+CLNIDINIUM BROMIDE|=chlordiazepoxide-clidinium
OTILONIUM BROMIDE|otilonium|Otilonium bromide|أوتيلونيوم بروميد
== Antimuscarinic antispasmodic | مضاد تشنج مضاد للموسكارين
PRIFINIUM BROMIDE|prifinium|Prifinium bromide|بريفينيوم بروميد
== NK1-receptor antagonist antiemetic | مضاد إقياء (حاصر مستقبلات NK1)
FOSAPREPITANT|fosaprepitant|Fosaprepitant|فوسابريبيتانت
== H2-receptor antagonist | حاصر مستقبلات H2
RANITIDINE|ranitidine|Ranitidine|رانيتيدين
== Ulcer-healing bismuth chelate | واقي للقرحة (مركّب بزموت)
BISMUTH SUBCITRATE|bismuth-subcitrate|Bismuth subcitrate|سيترات البزموت
== Prostaglandin analogue | نظير البروستاغلاندين
MISOPROSTOL|misoprostol|Misoprostol|ميزوبروستول
BIMATOPROST|bimatoprost|Bimatoprost|بيماتوبروست|cls=Prostaglandin analogue eye drops (glaucoma)~قطرة نظير بروستاغلاندين (للزرق)
LATANOPROST+TIMOLOL|latanoprost-timolol|Latanoprost / Timolol|لاتانوبروست / تيمولول|parts=latanoprost,timolol;cls=Prostaglandin analogue + β-blocker eye drops (glaucoma)~قطرة نظير بروستاغلاندين + حاصر بيتا (للزرق)
LATANOPROST|latanoprost|Latanoprost|لاتانوبروست|cls=Prostaglandin analogue eye drops (glaucoma)~قطرة نظير بروستاغلاندين (للزرق)
TRAVAPROST|travoprost|Travoprost|ترافوبروست|cls=Prostaglandin analogue eye drops (glaucoma)~قطرة نظير بروستاغلاندين (للزرق)
== Drug for GI bleeding (splanchnic vasoconstrictor) | دواء لنزيف الجهاز الهضمي (مضيّق للأوعية الحشوية)
SOMATOSTATIN|somatostatin|Somatostatin|سوماتوستاتين
TERLIPRESSIN|terlipressin|Terlipressin|تيرليبريسين
== Intestinal adsorbent (antidiarrhoeal) | ماص معوي (مضاد إسهال)
DIOSMECTITE|diosmectite|Diosmectite|ديوسمكتيت|l=otc
== Antidiarrhoeal (enkephalinase inhibitor) | مضاد إسهال (مثبط إنكيفاليناز)
RACECADOTRIL|racecadotril|Racecadotril|راسيكادوتريل|l=otc
== Bulk-forming laxative | ملين مكوّن للكتلة
STERCULIA, FRANGULA|sterculia-frangula|Sterculia / Frangula|ستيركوليا / فرانغولا|l=otc
== Stimulant laxative | ملين منبّه
GLYCERIN|glycerol|Glycerol (glycerin) suppositories|تحاميل الجلسرين|l=otc;cls=Rectal laxative (osmotic, lubricant)~ملين شرجي (تناضحي ومزلّق)
PRUCALOPRIDE|prucalopride|Prucalopride|بروكالوبرايد|cls=5-HT4 agonist (prokinetic laxative)~ناهض 5-HT4 (ملين محرّك للأمعاء)
SENNA GLYCOSIDES|=senna
SODIUM PICOSULFATE|sodium-picosulfate|Sodium picosulfate|بيكوسلفات الصوديوم|l=otc
== Bowel-cleansing preparation | محضّر تنظيف الأمعاء
SODIUM PHOSPHATE 8 %, SODIUM ACID PHOSPHATE 10 %|sodium-phosphate-enema|Sodium phosphate enema|حقنة شرجية فوسفات الصوديوم|l=otc
MACROGOL, POTASSIUM CHLORAID, SODIUM CHLORAIDE, SODIUM BICARBONATE,|=macrogol
== Haemorrhoidal preparation | مستحضر للبواسير
HAEMORRHOIDAL SIMPLE|haemorrhoidal-preparation|Haemorrhoidal preparations (soothing)|مستحضرات البواسير الملطّفة|l=otc
== Sclerosant | مادة مصلّبة للأوعية
ETHANOLAMINE OLEATE|ethanolamine-oleate|Ethanolamine oleate|أوليات الإيثانولامين
== Pancreatic enzymes | إنزيمات البنكرياس
PENCREATIN|=pancrelipase
|digestive-enzymes-methixene|Methixene / Dimeticone / Digestive enzymes|ميثيكسين / ديميثيكون / إنزيمات هاضمة|l=otc;cls=Antispasmodic + digestive enzymes~مضاد تشنج + إنزيمات هاضمة
== Hepatic encephalopathy | علاج اعتلال الدماغ الكبدي
ORNITHINE|=lola
== Potassium-sparing diuretic (aldosterone antagonist) | مدر حافظ للبوتاسيوم (مضاد ألدوستيرون)
EPLERENONE|eplerenone|Eplerenone|إبليرينون|f=hyperk,ksparing,3a4s
== Class Ic antiarrhythmic | مضاد اضطراب نظم من الصنف Ic
FLECAINIDE|flecainide|Flecainide|فليكاينيد
PROPAFENONE|propafenone|Propafenone|بروبافينون
== Vasodilator | موسّع أوعية
ALPROSTADIL|alprostadil|Alprostadil (prostaglandin E1)|ألبروستاديل (بروستاغلاندين E1)
NITROPRUSIDE|nitroprusside|Sodium nitroprusside|نيتروبروسايد الصوديوم
== Antihypertensive combination (reserpine) | خافض ضغط مركّب (ريزيربين)
RESERPINE+CLOPAMIDE,+DIHYDROERGOCRISTINE|reserpine-clopamide|Reserpine / Clopamide / Dihydroergocristine|ريزيربين / كلوباميد / ديهيدروإرغوكريستين
== Renin–angiotensin system drug | دواء يؤثر على نظام الرينين-أنجيوتنسين
LISINOPRIL|lisinopril|Lisinopril|ليزينوبريل|cls=ACE inhibitor~مثبط الإنزيم المحوّل للأنجيوتنسين (ACEi)
CANDESARTAN+ HYDROCHLOROTHIAZIDE|candesartan-hctz|Candesartan / Hydrochlorothiazide|كانديسارتان / هيدروكلوروثيازايد|parts=candesartan,hydrochlorothiazide;cls=ARB + thiazide diuretic~حاصر ARB + مدر ثيازيدي
VALSARTAN+SACUBITRIL|=sacubitril-valsartan
AZILSARTAN MEDOXOMIL+CHLORTHALIDONE|azilsartan-chlorthalidone|Azilsartan / Chlortalidone|أزيلسارتان / كلورثاليدون|cls=ARB + thiazide-like diuretic~حاصر ARB + مدر شبيه بالثيازيد
== Calcium channel blocker – dihydropyridine | حاصر قنوات الكالسيوم (ثنائي هيدروبيريدين)
LERCANIDIPINE|lercanidipine|Lercanidipine|ليركانيديبين
== Antianginal (late sodium current inhibitor) | مضاد للذبحة (مثبط تيار الصوديوم المتأخر)
RANOLAZINE|ranolazine|Ranolazine|رانولازين|f=qt,3a4s
== Ergot-derived vasodilator | موسّع أوعية من مشتقات الإرغوت
NICERGOLINE|nicergoline|Nicergoline|نيسيرغولين
== β-adrenergic agonist (inotrope / chronotrope) | ناهض بيتا (منشّط لعضلة القلب ونظمها)
ISOPRENALINE|isoprenaline|Isoprenaline|إيزوبرينالين
== Sympathomimetic vasopressor | محاكي ودي رافع للضغط
EPHEDRINE|ephedrine|Ephedrine|إيفيدرين
NOREPINPHRINE|=norepinephrine
== Low-molecular-weight heparin | هيبارين منخفض الوزن الجزيئي
DALTEPARIN|dalteparin|Dalteparin|دالتيبارين
HEPARIN SODIUM|=heparin
BEMIPARIN SODIUM|=bemiparin
== Direct oral anticoagulant (factor Xa inhibitor) | مضاد تخثر فموي مباشر (مثبط العامل Xa)
APIXABAN|apixaban|Apixaban|أبيكسابان|f=3a4s,pgps
== Heparin antagonist | مضاد الهيبارين
PROTAMINE|protamine|Protamine sulfate|كبريتات البروتامين
== Antiplatelet | مضاد صفائح
TIROFIBAN|tirofiban|Tirofiban|تيروفيبان|cls=Antiplatelet (GP IIb/IIIa inhibitor)~مضاد صفائح (مثبط GP IIb/IIIa)
PRASUGREL|prasugrel|Prasugrel|براسوغريل|cls=Antiplatelet (P2Y12 inhibitor)~مضاد صفائح (مثبط P2Y12)
== Fibrinolytic (thrombolytic) | مذيب للجلطات
ALTEPLASE|alteplase|Alteplase|ألتيبلاز
STREPTOKINASE|streptokinase|Streptokinase|ستربتوكيناز
TENECTEPLASE|tenecteplase|Tenecteplase|تينيكتيبلاز
== Fibrate (lipid-lowering) | فايبريت (خافض للدهون)
BEZAFIBRATE|bezafibrate|Bezafibrate|بيزافيبرات
GEMFIBROZIL|gemfibrozil|Gemfibrozil|جيمفيبروزيل
== HMG-CoA reductase inhibitor (statin) | ستاتين (خافض كوليسترول)
FLUVASTAT1N|=fluvastatin
SIMVASTATIN|simvastatin|Simvastatin|سيمفاستاتين|f=3a4s
== PCSK9-targeting siRNA (lipid-lowering) | خافض كوليسترول (siRNA ضد PCSK9)
INCLISIRAN|inclisiran|Inclisiran|إنكليسيران
== Endothelin receptor antagonist (pulmonary hypertension) | حاصر مستقبلات الإندوثيلين (ارتفاع ضغط الشريان الرئوي)
BOSENTAN|bosentan|Bosentan|بوسنتان|f=ind
MACITENTAN|macitentan|Macitentan|ماسيتنتان
== Long-acting β2 agonist (LABA) | ناهض بيتا2 طويل المفعول (LABA)
INDACATEROL|indacaterol|Indacaterol|إنداكاتيرول
INACATEROL|=indacaterol
SALMETEROL|salmeterol|Salmeterol|سالميتيرول
== Long-acting muscarinic antagonist (LAMA) | مضاد موسكاريني طويل المفعول (LAMA)
TIOTROPIUM|tiotropium|Tiotropium|تيوتروبيوم
GLYCOPYRRONIUM BROMIIDE|glycopyrronium|Glycopyrronium|غلايكوبيرونيوم
IPRATROPIUM|ipratropium|Ipratropium|إبراتروبيوم|cls=Short-acting muscarinic antagonist (SAMA)~مضاد موسكاريني قصير المفعول (SAMA)
== Combination inhaler | بخاخ مركّب
FORMETEROL+BUDESANIDE|=budesonide-formoterol
BECLOMETHASONE\FORMOTEROL|beclomethasone-formoterol|Beclometasone / Formoterol|بيكلوميثازون / فورموتيرول|parts=beclomethasone,formoterol;cls=Inhaled corticosteroid + LABA~كورتيزون مستنشق + ناهض بيتا2 طويل المفعول
SALMETROL+FLUTICASON|=fluticasone-salmeterol
IPRATROPIUM BROMIDE+FENOTEROL HBR|=ipratropium-fenoterol
INDACATEROL+GLYCOPYRONIUM|indacaterol-glycopyrronium|Indacaterol / Glycopyrronium|إنداكاتيرول / غلايكوبيرونيوم|parts=indacaterol,glycopyrronium;cls=LABA + LAMA~موسّعا قصبات طويلا المفعول (LABA + LAMA)
TIOTROPIUM + OLODATEROL|tiotropium-olodaterol|Tiotropium / Olodaterol|تيوتروبيوم / أولوداتيرول|parts=tiotropium;cls=LAMA + LABA~موسّعا قصبات طويلا المفعول (LAMA + LABA)
AMINOPHYLINE|=aminophylline
== Inhaled or intranasal corticosteroid | كورتيزون مستنشق أو أنفي
BECLOMETHASON|=beclomethasone
MOMETASONE FUROATE|mometasone|Mometasone|موميتازون|f=steroid
FLUTICASONE|fluticasone|Fluticasone|فلوتيكازون
== First-generation H1 antihistamine | مضاد هيستامين H1 من الجيل الأول
DIMETINDENE|dimetindene|Dimetindene|ديميتيندين|l=otc;f=cns
HYDROXYZINE|hydroxyzine|Hydroxyzine|هيدروكسيزين|f=cns,qt
CETRIZINE|=cetirizine
LEVOCETRIZINE|=levocetirizine
== Pulmonary surfactant | سيرفاكتانت رئوي
PHOSPHOLIPIDS|surfactant|Pulmonary surfactant (poractant / beractant)|السيرفاكتانت الرئوي (بوراكتانت / بيراكتانت)
== Mucolytic | مذيب للبلغم
BROMOHEXINE|bromhexine|Bromhexine|بروم هيكسين|l=otc
== Cough and cold combination | خلطة سعال ورشح
COUGH MIXTURE WITHOUT CODEINE|cough-mixture|Cough and cold mixtures (codeine-free)|خلطات السعال والرشح (بدون كوديين)|l=otc
PSEUDOEPHEDRINE+CETRIZINE|pseudoephedrine-cetirizine|Pseudoephedrine / Cetirizine|سودوإيفيدرين / سيتيريزين|parts=pseudoephedrine,cetirizine;l=otc;cls=Decongestant + antihistamine~مزيل احتقان + مضاد هيستامين
PSEUDOEPHEDRINE+DEXTROMETHORPHAN+CHLOROPHENIRAMINE+GLYCERYLGUAICOLATE|cold-combination-dxm|Pseudoephedrine / Dextromethorphan / Chlorpheniramine / Guaifenesin|سودوإيفيدرين / ديكستروميثورفان / كلورفينيرامين / غوايفينيسين|parts=pseudoephedrine,dextromethorphan,chlorpheniramine,guaifenesin;l=otc
PSEUDOEPHEDRINE+TRIPROLIDINE|pseudoephedrine-triprolidine|Pseudoephedrine / Triprolidine|سودوإيفيدرين / تريبروليدين|parts=pseudoephedrine;l=otc;f=cns;cls=Decongestant + antihistamine~مزيل احتقان + مضاد هيستامين
== Anti-IgE monoclonal antibody | جسم مضاد أحادي النسيلة ضد IgE
OMALIZUMAB|omalizumab|Omalizumab|أوماليزوماب
== PDE4 inhibitor | مثبط PDE4
ROFLUMILAST|roflumilast|Roflumilast|روفلوميلاست
== Hypnotic / sedative | منوّم ومهدّئ
ALPRAZOLAM|alprazolam|Alprazolam|ألبرازولام|l=ctrl;f=cns,3a4s;cls=Benzodiazepine anxiolytic~بنزوديازيبين مضاد للقلق
ZOLPIDEM|zolpidem|Zolpidem|زولبيديم|l=ctrl;f=cns;cls=Non-benzodiazepine hypnotic (Z-drug)~منوّم غير بنزوديازيبيني (Z-drug)
DEXMEDETOMIDINE|dexmedetomidine|Dexmedetomidine|ديكسميديتوميدين|f=cns,brady;cls=α2-agonist sedative (ICU)~مهدّئ ناهض ألفا2 (العناية الحثيثة)
== Benzodiazepine anxiolytic | بنزوديازيبين مضاد للقلق
BROMAZEPAM|bromazepam|Bromazepam|برومازيبام|l=ctrl;f=cns
LORAZEPAM|lorazepam|Lorazepam|لورازيبام|l=ctrl;f=cns
== Barbiturate | باربيتورات
AMYLOBARBITONE|amobarbital|Amobarbital (amylobarbitone)|أموباربيتال|l=ctrl;f=cns,ind
== Typical (first-generation) antipsychotic | مضاد ذهان تقليدي (الجيل الأول)
FLUPENTIXOL|flupentixol|Flupentixol|فلوبنتيكسول|f=da
FLUPENTIXOL + MELITRACEN|flupentixol-melitracen|Flupentixol / Melitracen|فلوبنتيكسول / ميليتراسين|parts=flupentixol;cls=Antipsychotic + tricyclic antidepressant~مضاد ذهان + مضاد اكتئاب ثلاثي الحلقة
FLUPHENAZINE|fluphenazine|Fluphenazine|فلوفينازين|f=da
SULPIRIDE|sulpiride|Sulpiride|سولبيرايد|f=da
ZUCLOPENTHIXOL|zuclopenthixol|Zuclopenthixol|زوكلوبنتيكسول|f=da
== Atypical (second-generation) antipsychotic | مضاد ذهان لا نمطي (الجيل الثاني)
AMISULPRIDE|amisulpride|Amisulpride|أميسولبرايد|f=da,qt
CLOZAPINE|clozapine|Clozapine|كلوزابين|f=myelo,cns,1a2s
OLANZAPINE|olanzapine|Olanzapine|أولانزابين|f=cns,1a2s
QUETIAPINE|quetiapine|Quetiapine|كويتيابين|f=cns,qt,3a4s
RISPERIDONE|risperidone|Risperidone|ريسبيريدون|f=da
ZIPRASIDONE|ziprasidone|Ziprasidone|زيبراسيدون|f=qt
PALIPERIDONE|paliperidone|Paliperidone|باليبيريدون|f=da
CARIPRAZINE|cariprazine|Cariprazine|كاريبرازين|f=3a4s
== Mood stabiliser | مثبت مزاج
LITHIUM CARBONATE|lithium|Lithium carbonate|كربونات الليثيوم
== Tricyclic antidepressant | مضاد اكتئاب ثلاثي الحلقة
CLOMIPRAMINE|clomipramine|Clomipramine|كلوميبرامين|f=sero,qt,cns
IMIPRAMINE|imipramine|Imipramine|إيميبرامين|f=qt,cns
== Selective serotonin reuptake inhibitor (SSRI) | مثبط انتقائي لإعادة امتصاص السيروتونين (SSRI)
CITALOPRAM|citalopram|Citalopram|سيتالوبرام|f=sero,qt,bleed
FLUOXETINE|fluoxetine|Fluoxetine|فلوكسيتين|f=sero,bleed
FLUVOXAMINE|fluvoxamine|Fluvoxamine|فلوفوكسامين|f=sero,1a2i,bleed
PAROXETINE|paroxetine|Paroxetine|باروكسيتين|f=sero,bleed
== Antidepressant | مضاد اكتئاب
MIRTAZAPINE|mirtazapine|Mirtazapine|ميرتازابين|f=cns;cls=Noradrenergic and specific serotonergic antidepressant (NaSSA)~مضاد اكتئاب نورأدريناليني وسيروتونيني نوعي (NaSSA)
VENLAFAXINE|venlafaxine|Venlafaxine|فينلافاكسين|f=sero,bleed;cls=Serotonin–noradrenaline reuptake inhibitor (SNRI)~مثبط إعادة امتصاص السيروتونين والنورأدرينالين (SNRI)
ESKETAMINE|esketamine|Esketamine (nasal spray)|إسكيتامين (بخاخ أنفي)|l=ctrl;f=cns;cls=NMDA-antagonist antidepressant~مضاد اكتئاب (حاصر NMDA)
DESVENLAFAXINE|desvenlafaxine|Desvenlafaxine|ديسفينلافاكسين|f=sero,bleed;cls=Serotonin–noradrenaline reuptake inhibitor (SNRI)~مثبط إعادة امتصاص السيروتونين والنورأدرينالين (SNRI)
== ADHD medicine | دواء لاضطراب نقص الانتباه وفرط الحركة
ATOMOXETINE|atomoxetine|Atomoxetine|أتوموكسيتين
METHYLPHENIDATE|methylphenidate|Methylphenidate|ميثيلفينيديت|l=ctrl
== Analgesic combination | مسكّن مركّب
PARACETAMOL+CAFFEIN+ACETYLSALISALIC ACID|paracetamol-aspirin-caffeine|Paracetamol / Aspirin / Caffeine|باراسيتامول / أسبرين / كافيين|parts=paracetamol,aspirin;l=otc
PARACETAMOL+CODEINE|paracetamol-codeine|Paracetamol / Codeine|باراسيتامول / كوديين|parts=paracetamol,codeine;l=ctrl
PARACETAMOL+ORPHENADRIN|=orphenadrine-paracetamol
== Opioid analgesic | مسكّن أفيوني
CODEINE|codeine|Codeine|كوديين|l=ctrl;f=cns
MORPHINE|morphine|Morphine|مورفين|l=ctrl;f=cns
MORPHIN|=morphine
TRAMADOL|tramadol|Tramadol|ترامادول|l=ctrl;f=cns,sero
METHADONE|methadone|Methadone|ميثادون|l=ctrl;f=cns,qt,3a4s
FENTANYL|fentanyl|Fentanyl|فنتانيل|l=ctrl;f=cns,3a4s
PETHIDINE|pethidine|Pethidine (meperidine)|بيثيدين (ميبيريدين)|l=ctrl;f=cns,sero
REMIFENTANIL|remifentanil|Remifentanil|ريميفنتانيل|l=ctrl;f=cns
== Antimigraine (triptan) | مضاد للشقيقة (تريبتان)
ELETRIPTAN|eletriptan|Eletriptan|إليتريبتان|f=sero,3a4s
SUMATRIPTAN|sumatriptan|Sumatriptan|سوماتريبتان|f=sero
RIZATRIPTAN|rizatriptan|Rizatriptan|ريزاتريبتان|f=sero
PIZOTIFEN|pizotifen|Pizotifen|بيزوتيفين|f=cns;cls=Migraine prophylaxis (serotonin antagonist)~وقاية من الشقيقة (مضاد سيروتونين)
ERENUMAB|erenumab|Erenumab|إيرينوماب|cls=Anti-CGRP-receptor antibody (migraine prevention)~جسم مضاد لمستقبل CGRP (وقاية من الشقيقة)
== Antiepileptic | مضاد صرع
PREGABALIN|pregabalin|Pregabalin|بريغابالين|l=ctrl;f=cns;cls=Gabapentinoid (epilepsy, neuropathic pain)~غابابنتينويد (الصرع والألم العصبي)
PRIMIDONE|primidone|Primidone|بريميدون|f=cns,ind
SODIUM VALPORATE|=valproate
SODIUM VALPORATE+VAPORIC ACID|=valproate
LACOSAMIDE|lacosamide|Lacosamide|لاكوساميد
PERAMPANEL|perampanel|Perampanel|بيرامبانيل|f=cns
== Antiparkinsonian (dopaminergic) | مضاد باركنسون (دوباميني)
ENTACAPONE|entacapone|Entacapone|إنتاكابون|cls=COMT inhibitor (antiparkinsonian)~مثبط COMT (مضاد باركنسون)
LEVODOPA+CARBIDOPA|=carbidopa-levodopa
LEVODOPA+CARBIDOPA+ENTACAPONE|levodopa-carbidopa-entacapone|Levodopa / Carbidopa / Entacapone|ليفودوبا / كاربيدوبا / إنتاكابون|parts=carbidopa-levodopa,entacapone
PRAMIPEXOLE|pramipexole|Pramipexole|براميبيكسول|f=dopa;cls=Dopamine agonist~ناهض الدوبامين
== Antimuscarinic antiparkinsonian | مضاد باركنسون مضاد للكولين
BIPERIDEN|biperiden|Biperiden|بيبيريدين
PROCYCLIDINE|procyclidine|Procyclidine|بروسيكليدين
BOTULINUM TOXIN|botulinum-toxin|Botulinum toxin type A|توكسين البوتولينيوم نوع A|cls=Neuromuscular blocker (botulinum toxin)~حاصر عصبي عضلي (توكسين البوتولينيوم)
ORPHENADRINE|orphenadrine|Orphenadrine|أورفينادرين|f=cns;cls=Centrally acting muscle relaxant~مرخّي عضلات مركزي
== Acetylcholinesterase inhibitor (dementia) | مثبط أسيتيل كولين إستيراز (للخرف)
DONEPEZIL|donepezil|Donepezil|دونيبيزيل|f=brady
GALANTAMINE|galantamine|Galantamine|غالانتامين|f=brady
RIVASTIGMIN|rivastigmine|Rivastigmine|ريفاستيغمين|f=brady
== NMDA-receptor antagonist (dementia) | حاصر مستقبلات NMDA (للخرف)
MEMANTINE|memantine|Memantine|ميمانتين
== Alcohol deterrent | رادع للكحول
DISULFIRAM|disulfiram|Disulfiram|ديسلفيرام
== Smoking-cessation aid (nicotinic partial agonist) | مساعد للإقلاع عن التدخين (ناهض نيكوتيني جزئي)
VARENICLINE|varenicline|Varenicline|فارينيكلين
== Multiple sclerosis disease-modifying therapy | علاج معدّل لمرض التصلب اللويحي
INTERFERON|interferon-beta|Interferon beta|إنترفيرون بيتا
NATALIZUMAB|natalizumab|Natalizumab|ناتاليزوماب
FINGOLIMOD|fingolimod|Fingolimod|فينغوليمود|f=brady,qt
OCRELIZUMAB|ocrelizumab|Ocrelizumab|أوكريليزوماب
FAMPRIDINE|fampridine|Fampridine|فامبريدين|cls=Potassium-channel blocker (walking in MS)~حاصر قنوات البوتاسيوم (لتحسين المشي بالتصلب اللويحي)
DIMETHYL FUMARATE|dimethyl-fumarate|Dimethyl fumarate|ثنائي ميثيل فومارات
CLADRIBIN|=cladribine
OFATUMUMAB|ofatumumab|Ofatumumab|أوفاتوموماب
SIPONIMOD|siponimod|Siponimod|سيبونيمود|f=brady
== Nootropic | منشّط ذهني
CEREBROLYSIN|cerebrolysin|Cerebrolysin|سيريبروليسين
== Penicillin | بنسلين
PENICILLIN BENZATHINE|benzathine-penicillin|Benzathine benzylpenicillin|بنزاثين بنزيل بنسلين
BENZYLPENCILLIN SODIUM|=penicillin-g
PHENOXYMETHYLPENCILLIN|penicillin-v|Phenoxymethylpenicillin (penicillin V)|فينوكسي ميثيل بنسلين (بنسلين V)
PROCAINE BENZYLPENICILLIN|procaine-penicillin|Procaine benzylpenicillin|بروكايين بنزيل بنسلين
== Cephalosporin | سيفالوسبورين
CEFAZOLIN|cefazolin|Cefazolin|سيفازولين|cls=1st-generation cephalosporin~سيفالوسبورين من الجيل الأول
CEFACLOR|cefaclor|Cefaclor|سيفاكلور|cls=2nd-generation cephalosporin~سيفالوسبورين من الجيل الثاني
CEFOXITIN|cefoxitin|Cefoxitin|سيفوكسيتين|cls=2nd-generation cephalosporin (cephamycin)~سيفالوسبورين من الجيل الثاني (سيفاميسين)
CEFDITOREN (AS PIVOXIL)|cefditoren|Cefditoren|سيفديتورين|cls=3rd-generation cephalosporin~سيفالوسبورين من الجيل الثالث
AZTREONAM|aztreonam|Aztreonam|أزتريونام|cls=Monobactam~مونوباكتام
CEFTAROLINE FOSAMIL|ceftaroline|Ceftaroline|سيفتارولين|cls=5th-generation cephalosporin (anti-MRSA)~سيفالوسبورين من الجيل الخامس (ضد MRSA)
CEFTOBIPROLE|ceftobiprole|Ceftobiprole|سيفتوبيبرول|cls=5th-generation cephalosporin (anti-MRSA)~سيفالوسبورين من الجيل الخامس (ضد MRSA)
== Tetracycline | تتراسيكلين
MINOCYCLINE|minocycline|Minocycline|مينوسيكلين|f=chels
== Aminoglycoside | أمينوغليكوزيد
GENTAMYCIN|=gentamicin
TOBRAMYCIN|tobramycin|Tobramycin|توبرامايسين|f=nephro,oto
TOBRAMYCIN+DEXAMETHASONE|tobramycin-dexamethasone|Tobramycin / Dexamethasone (eye)|توبرامايسين / ديكساميثازون (للعين)|cls=Antibiotic + corticosteroid eye drops~قطرة مضاد حيوي + كورتيزون
== Macrolide | ماكرولايد
SPIRAMYCIN|spiramycin|Spiramycin|سبيرامايسين
SPIRAMYCIN+METRONIDAZOLE|spiramycin-metronidazole|Spiramycin / Metronidazole|سبيرامايسين / ميترونيدازول|parts=spiramycin,metronidazole;cls=Macrolide + nitroimidazole (dental infections)~ماكرولايد + نيتروإيميدازول (التهابات الأسنان)
ERYTHROMYCIN|erythromycin|Erythromycin|إريثرومايسين|f=qt,3a4i
TRIMETHOPRIM+SULFAMETHOXAZOLE|=co-trimoxazole
== Antituberculosis drug | دواء مضاد للسل
ETHAMBUTOL|ethambutol|Ethambutol|إيثامبوتول
ISONIAZIDE|isoniazid|Isoniazid|أيزونيازيد
KANAMYCIN|kanamycin|Kanamycin|كانامايسين|f=nephro,oto
PARAAMINOSALYCILIC ACID|pas|Para-aminosalicylic acid (PAS)|حمض بارا أمينو ساليسيليك (PAS)
PYRAZINAMIDE|pyrazinamide|Pyrazinamide|بيرازيناميد
RIFAMPICIN+ISONIAZIDE|rifampicin-isoniazid|Rifampicin / Isoniazid|ريفامبيسين / أيزونيازيد|parts=rifampicin,isoniazid
STREPTOMYCIN|streptomycin|Streptomycin|ستربتومايسين|f=nephro,oto
== Antileprosy drug (sulfone) | مضاد للجذام (سلفون)
DAPSONE|dapsone|Dapsone|دابسون
== Nitroimidazole antibacterial/antiprotozoal | مضاد بكتيريا وطفيليات (نيتروإيميدازول)
TINIDAZOLE|tinidazole|Tinidazole|تينيدازول
== Fluoroquinolone | فلوروكينولون
GEMIFLOXACIN MESYLATE|gemifloxacin|Gemifloxacin|جيميفلوكساسين
NALIDIXIC ACID|nalidixic-acid|Nalidixic acid|حمض الناليديكسيك|cls=Quinolone (first generation)~كينولون (الجيل الأول)
MOXIFLOXACIN|moxifloxacin|Moxifloxacin|موكسيفلوكساسين
LOMEFLOXACIN|lomefloxacin|Lomefloxacin|لوميفلوكساسين
DELAFLOXACIN|delafloxacin|Delafloxacin|ديلافلوكساسين
GATIFLOXACIN|gatifloxacin|Gatifloxacin (eye)|غاتيفلوكساسين (للعين)|cls=Fluoroquinolone eye drops~قطرة فلوروكينولون للعين
OFLOXACIN|ofloxacin|Ofloxacin|أوفلوكساسين
== Urinary-tract antiseptic | مطهر للمسالك البولية
KHELLIN+PIPERAZINE+HEXAMINE|khellin-piperazine-hexamine|Khellin / Piperazine / Hexamine|خيلين / بيبيرازين / هيكسامين|cls=Urinary antispasmodic + antiseptic~مضاد تشنج ومطهر للمسالك البولية
NITROFURANTOIN|nitrofurantoin|Nitrofurantoin|نيتروفورانتوين
== Antifungal | مضاد فطريات
AMPHOTERICIN|amphotericin-b|Amphotericin B (conventional)|أمفوتيريسين B (التقليدي)|f=nephro,hypok;cls=Polyene antifungal (systemic)~مضاد فطريات بوليني (جهازي)
GRISEOFULVIN|griseofulvin|Griseofulvin|غريزيوفولفين|f=ind
ITRACONAZOLE|itraconazole|Itraconazole|إيتراكونازول|f=3a4i,pgpi;cls=Triazole antifungal~مضاد فطريات تريازول
== Antiretroviral (HIV) | مضاد فيروسات قهقرية (HIV)
EFAVIRENZ|efavirenz|Efavirenz|إيفافيرنز|f=ind,qt
LOPINAVIR + RITONAVIR|lopinavir-ritonavir|Lopinavir / Ritonavir|لوبينافير / ريتونافير|f=3a4i,pgpi,qt
STAVUDINE|stavudine|Stavudine|ستافودين
ZIDOVUDINE + LAMIVUDINE|zidovudine-lamivudine|Zidovudine / Lamivudine|زيدوفودين / لاميفودين|parts=lamivudine;f=myelo
== Antiviral (herpesviruses) | مضاد فيروسات (الهربس)
VALACICLOVIR|valacyclovir|Valaciclovir|فالاسيكلوفير|f=nephro
GANCICLOVIR|ganciclovir|Ganciclovir|غانسيكلوفير|f=myelo,nephro
== Antiviral (viral hepatitis) | مضاد فيروسات (التهاب الكبد الفيروسي)
ADEFOVIR|adefovir|Adefovir|أديفوفير|f=nephro
PEGINTERFERON ALFA-2A|peginterferon-alfa-2a|Peginterferon alfa-2a|بيغ إنترفيرون ألفا-2a|f=myelo
PEGINTERFERON ALFA-2B|peginterferon-alfa-2b|Peginterferon alfa-2b|بيغ إنترفيرون ألفا-2b|f=myelo
TELBIVUDINE|telbivudine|Telbivudine|تيلبيفودين
PARITAPREVIR+OMBITASVIR+RITONAVIR|ombitasvir-paritaprevir-ritonavir|Ombitasvir / Paritaprevir / Ritonavir|أومبيتاسفير / باريتابريفير / ريتونافير|f=3a4i
LEDIPASVIR + SOFOBUVIR|ledipasvir-sofosbuvir|Ledipasvir / Sofosbuvir|ليديباسفير / سوفوسبوفير|f=pgps
DASABUVIR|dasabuvir|Dasabuvir|داسابوفير
RIBAVIRIN|ribavirin|Ribavirin|ريبافيرين|f=myelo;cls=Antiviral (nucleoside analogue)~مضاد فيروسات (نظير نيوكليوزيد)
== Antimalarial | مضاد ملاريا
CHLOROQUIN|chloroquine|Chloroquine|كلوروكين|f=qt
MEFLOQUIN|mefloquine|Mefloquine|ميفلوكين|f=qt
PRIMAQUINE|primaquine|Primaquine|بريماكين
PROGUANIL|proguanil|Proguanil|بروغوانيل
PYRIMETHAMINE|pyrimethamine|Pyrimethamine|بيريميثامين|f=myelo
QUININE|quinine|Quinine|كينين|f=qt
== Anthelmintic | طارد ديدان
NICLOSAMIDE|niclosamide|Niclosamide|نيكلوساميد
PRAZIQUANTIL|praziquantel|Praziquantel|برازيكوانتيل|f=3a4s
== Specific immunoglobulin | غلوبولين مناعي نوعي
PALIVIZUMAB|palivizumab|Palivizumab (RSV prevention)|باليفيزوماب (للوقاية من RSV)
ANTIRABIES|rabies-ig|Rabies immunoglobulin|غلوبولين مناعي ضد داء الكلب
ANTITETANUS IMMUNOGLOBULIN|tetanus-ig|Tetanus immunoglobulin|غلوبولين مناعي ضد الكزاز
VARICELLA ZOSTER|varicella-ig|Varicella-zoster immunoglobulin|غلوبولين مناعي ضد جدري الماء
== Insulin | إنسولين
INSULIN|=insulin-regular
INSULIN ANALOGUE|=insulin-glargine
+insulin-lispro|Insulin lispro|إنسولين ليسبرو|f=hypogly,ha;cls=Rapid-acting insulin analogue~نظير إنسولين سريع المفعول
+insulin-glulisine|Insulin glulisine|إنسولين غلوليزين|f=hypogly,ha;cls=Rapid-acting insulin analogue~نظير إنسولين سريع المفعول
+insulin-lispro-mix|Biphasic insulin lispro (Mix 25 / Mix 50)|إنسولين ليسبرو ثنائي الطور|f=hypogly,ha;cls=Premixed insulin analogue (lispro / protamine lispro)~إنسولين مختلط (ليسبرو مع ليسبرو بروتامين)
+insulin-nph|Insulin isophane (NPH)|إنسولين إيزوفان (NPH)|f=hypogly,ha;cls=Intermediate-acting human insulin~إنسولين بشري متوسط المفعول
+insulin-detemir|Insulin detemir|إنسولين ديتيمير|f=hypogly,ha;cls=Long-acting basal insulin analogue~نظير إنسولين قاعدي طويل المفعول
@06-010101-001|insulin-regular
@06-010101-005|insulin-regular
@06-010101-010|insulin-aspart
@06-010101-015|insulin-aspart
@06-010101-020|insulin-lispro
@06-010101-021|insulin-lispro
@06-010101-023|insulin-glulisine
@06-010101-025|insulin-glulisine
@06-010101-028|insulin-glulisine
@06-010102-022|insulin-lispro-mix
@06-010102-023|insulin-lispro-mix
@06-010102-005|insulin-aspart-30
@06-010102-007|insulin-aspart-30
@06-010102-010|insulin-nph-regular
@06-010102-015|insulin-nph-regular
@06-010102-020|insulin-nph
@06-010103-003|insulin-detemir
@06-010103-005|insulin-glargine
@06-010103-010|insulin-glargine
@06-010103-013|insulin-glargine
@06-010103-016|insulin-degludec
@06-010103-019|insulin-degludec
@06-010103-022|insulin-degludec
== Oral antidiabetic | خافض سكر فموي
SAXAGLIPTIN|saxagliptin|Saxagliptin|ساكساغليبتين|cls=DPP-4 inhibitor (gliptin)~مثبط DPP-4 (غليبتين)
ALOGLIPTIN|alogliptin|Alogliptin|ألوغليبتين|cls=DPP-4 inhibitor (gliptin)~مثبط DPP-4 (غليبتين)
REPAGLINIDE|repaglinide|Repaglinide|ريباغلينايد|f=hypogly;cls=Meglitinide (prandial insulin secretagogue)~ميغليتينيد (منشّط إفراز الإنسولين مع الوجبات)
SAXAGLIPTIN + METFORMIN|saxagliptin-metformin|Saxagliptin / Metformin|ساكساغليبتين / ميتفورمين|parts=saxagliptin,metformin;cls=DPP-4 inhibitor + biguanide~مثبط DPP-4 + ميتفورمين
LINAGLIPTIN+METFORMIN|linagliptin-metformin|Linagliptin / Metformin|ليناغليبتين / ميتفورمين|parts=linagliptin,metformin;cls=DPP-4 inhibitor + biguanide~مثبط DPP-4 + ميتفورمين
VILDAGLIPTIN+METFORMIN|vildagliptin-metformin|Vildagliptin / Metformin|فيلداجليبتين / ميتفورمين|parts=vildagliptin,metformin;cls=DPP-4 inhibitor + biguanide~مثبط DPP-4 + ميتفورمين
SITAGLIPTIN+METFORMIN|sitagliptin-metformin|Sitagliptin / Metformin|سيتاغليبتين / ميتفورمين|parts=sitagliptin,metformin;cls=DPP-4 inhibitor + biguanide~مثبط DPP-4 + ميتفورمين
DAPAGLIFLOZIN+METFORMIN|dapagliflozin-metformin|Dapagliflozin / Metformin|داباغليفلوزين / ميتفورمين|parts=dapagliflozin,metformin;cls=SGLT2 inhibitor + biguanide~مثبط SGLT2 + ميتفورمين
DAPAGLIFLOZIN+ METFORMIN|=dapagliflozin-metformin
EMPAGLIFLOZIN+ METFORMIN|empagliflozin-metformin|Empagliflozin / Metformin|إمباغليفلوزين / ميتفورمين|parts=empagliflozin,metformin;cls=SGLT2 inhibitor + biguanide~مثبط SGLT2 + ميتفورمين
GLIBENCLAMIDE+METFORMIN|glibenclamide-metformin|Glibenclamide / Metformin|غليبنكلامايد / ميتفورمين|parts=glibenclamide,metformin;cls=Sulfonylurea + biguanide~سلفونيل يوريا + ميتفورمين
GLIMEPIRIDE+METFORMIN|glimepiride-metformin|Glimepiride / Metformin|غليميبرايد / ميتفورمين|parts=glimepiride,metformin;cls=Sulfonylurea + biguanide~سلفونيل يوريا + ميتفورمين
== Hyperglycaemic hormone | هرمون رافع للسكر
GLUCAGON|glucagon|Glucagon|غلوكاغون
== GLP-1 receptor agonist | ناهض مستقبلات GLP-1
LIRAGLUTIDE|liraglutide|Liraglutide|ليراغلوتايد
== Bisphosphonate | بايفوسفونيت
ALENDRONIC ACID|alendronate|Alendronic acid|حمض الأليندرونيك|f=chels
PAMIDRONIC|pamidronate|Pamidronic acid|حمض الباميدرونيك|f=nephro
RISEDRONATE|risedronate|Risedronate|ريزيدرونات|f=chels
ZOLEDRONIC|zoledronic-acid|Zoledronic acid|حمض الزوليدرونيك|f=nephro
COLECALCIFEROL (CALCIFEROL D3)|=cholecalciferol
== Bone and calcium regulator | منظم للعظم والكالسيوم
CALCITONIN (SALMON)/SALCATONIN|calcitonin|Calcitonin (salmon)|كالسيتونين (السلمون)
BROMOCRIPTINE|bromocriptine|Bromocriptine|بروموكريبتين|f=dopa;cls=Dopamine agonist~ناهض الدوبامين
DENOSUMAB|denosumab|Denosumab|دينوسوماب|cls=RANKL inhibitor (monoclonal antibody)~مثبط RANKL (جسم مضاد أحادي النسيلة)
== Corticosteroid / adrenal hormone | كورتيزون وهرمونات الكظر
FLUDROCORTISONE|fludrocortisone|Fludrocortisone|فلودروكورتيزون|f=hypok;cls=Mineralocorticoid~كورتيزون معدني (منظّم للأملاح)
TETRACOSACTRIN|tetracosactide|Tetracosactide (synthetic ACTH)|تيتراكوساكتيد (ACTH صناعي)|cls=Synthetic ACTH (diagnostic)~ACTH صناعي (للتشخيص)
== Gonadotrophin (fertility) | هرمون منشّط للمناسل (للخصوبة)
CHORIONIC GONADOTRPHIN|hcg|Chorionic gonadotrophin (hCG)|هرمون الحمل المشيمي (hCG)
MENOTROPHIN (LH+FSH)|menotrophin|Menotrophin (FSH + LH)|مينوتروفين (FSH + LH)
== GnRH analogue | نظير الهرمون المطلق للمناسل (GnRH)
GONADORELIN LH-RH|gonadorelin|Gonadorelin|غونادوريلين
GOSERELIN|goserelin|Goserelin|غوسيريلين
LEUPRORELIN|leuprorelin|Leuprorelin|ليوبروريلين
TRIPTORELIN|triptorelin|Triptorelin|تريبتوريلين
== Ovulation inducer (anti-oestrogen) | منشّط إباضة (مضاد إستروجين)
CLOMIFENE|clomifene|Clomifene|كلوميفين
== Growth hormone | هرمون النمو
SOMATROPIN|somatropin|Somatropin|سوماتروبين
== Somatostatin analogue | نظير السوماتوستاتين
LANREOTIDE|lanreotide|Lanreotide|لانريوتايد
== Vasopressin analogue (antidiuretic) | نظير الفازوبريسين (مضاد إدرار)
DESMOPRESSIN|desmopressin|Desmopressin|ديسموبريسين
== Dopamine agonist | ناهض الدوبامين
CABERGOLINE|cabergoline|Cabergoline|كابيرغولين|f=dopa
== Sex hormone / antiandrogen | هرمون جنسي / مضاد أندروجين
MESTEROLONE|mesterolone|Mesterolone|ميستيرولون|cls=Androgen~هرمون ذكري (أندروجين)
CYPROTERONE|cyproterone|Cyproterone acetate|سيبروتيرون أسيتات|cls=Antiandrogen~مضاد أندروجين
FINASTERIDE|finasteride|Finasteride|فيناستيرايد|cls=5α-reductase inhibitor~مثبط 5-ألفا ريدكتاز
== Menopausal hormone therapy | العلاج الهرموني لسن اليأس
CONJUGATED ESTROGENS|conjugated-estrogens|Conjugated estrogens|إستروجينات مقترنة
DYDROGESTERONE|dydrogesterone|Dydrogesterone|ديدروجيستيرون|cls=Progestogen~بروجستيرون (بروجستوجين)
ESTRADIOL+ DYDROGESTERON|estradiol-dydrogesterone|Estradiol / Dydrogesterone|إستراديول / ديدروجيستيرون|parts=dydrogesterone
OESTRADIOL+ NORTHESTERONE|estradiol-norethisterone|Estradiol / Norethisterone|إستراديول / نوريثيستيرون|parts=norethisterone
TRIBOLONE|tibolone|Tibolone|تيبولون
== Active vitamin D analogue | نظير فيتامين د الفعال
PARICALCITOL|paricalcitol|Paricalcitol|باريكالسيتول
== Combined hormonal contraceptive | مانع حمل هرموني مركّب
ESTROGEN + PROGESTERONE|combined-oral-contraceptive|Combined oral contraceptive (ethinylestradiol + progestogen)|حبوب منع الحمل المركبة (إيثينيل إستراديول + بروجستيرون)
CYPROTERONE+ETHINYL ESTRADIOL|cyproterone-ethinylestradiol|Cyproterone / Ethinylestradiol|سيبروتيرون / إيثينيل إستراديول|parts=cyproterone
== Progestogen | بروجستيرون (بروجستوجين)
ETONOGESTREL|etonogestrel|Etonogestrel (implant)|إيتونوجيستريل (غرسة)
HYDROXY PROGESTERONE|hydroxyprogesterone|Hydroxyprogesterone caproate|هيدروكسي بروجستيرون كابروات
LEVONORGESTREL|levonorgestrel|Levonorgestrel|ليفونورجيستريل
MEDROXY PROGESTERONE|medroxyprogesterone|Medroxyprogesterone acetate|ميدروكسي بروجستيرون أسيتات
NORETHISTERONE|norethisterone|Norethisterone|نوريثيستيرون
PROGESTERONE|progesterone|Progesterone|بروجستيرون
== Drug for endometriosis | دواء لبطانة الرحم المهاجرة
DANAZOL|danazol|Danazol|دانازول
DIENOGEST|dienogest|Dienogest|ديينوجيست
== Tocolytic | موقف للطلق (للولادة المبكرة)
ATOSIBAN|atosiban|Atosiban|أتوسيبان
RITODRINE|ritodrine|Ritodrine|ريتودرين
== Uterotonic / labour drug | دواء للولادة (مقبّض للرحم)
CARBETOCIN|carbetocin|Carbetocin|كاربيتوسين
DINOPROSTONE|dinoprostone|Dinoprostone (prostaglandin E2)|دينوبروستون (بروستاغلاندين E2)
OXYTOCIN+METHYLERGOMETRINE|oxytocin-ergometrine|Oxytocin / Ergometrine|أوكسيتوسين / إرغوميترين|parts=oxytocin,ergometrine
OXYTOCIN|oxytocin|Oxytocin|أوكسيتوسين
ERGOMETRINE|ergometrine|Ergometrine (methylergometrine)|إرغوميترين (ميثيل إرغوميترين)
== Vaginal anti-infective | مضاد التهابات مهبلية
ISOCONAZOLE|isoconazole|Isoconazole|إيزوكونازول
NYSTATIN +NEOMYCIN + POLYMYXIN B|nystatin-neomycin-polymyxin|Nystatin / Neomycin / Polymyxin B (vaginal)|نيستاتين / نيومايسين / بوليميكسين B (مهبلي)
== Genitourinary and obstetric drug | دواء للمسالك البولية والتوليد
ETHAMSYLATE|etamsylate|Etamsylate|إيتامسيلات|cls=Haemostatic~مرقئ (موقف للنزيف)
GLYCIN IRREGATION SOLUTION|glycine-irrigation|Glycine irrigation solution|محلول غلايسين للري|cls=Urological irrigation solution~محلول ري للمسالك البولية
MECLOZINE+PYRIDOXINE|meclozine-pyridoxine|Meclozine / Pyridoxine|ميكلوزين / بيريدوكسين|l=otc;f=cns;cls=Antiemetic (nausea of pregnancy)~مضاد إقياء (غثيان الحمل)
== α1-blocker (urinary retention) | حاصر ألفا1 (احتباس البول)
ALFUZOSIN|alfuzosin|Alfuzosin|ألفوزوسين|f=alpha
== Drug for overactive bladder | دواء لفرط نشاط المثانة
OXYBUTYNIN|oxybutynin|Oxybutynin|أوكسيبيوتينين
SOLIFENACIN|solifenacin|Solifenacin|سوليفيناسين|f=3a4s,qt
TOLTERODINE|tolterodine|Tolterodine|تولتيرودين
TROSPIUM CHLORIDE|trospium|Trospium|تروسبيوم
MIRABEGRON|mirabegron|Mirabegron|ميرابيغرون
TACROLIMUS PROLONGED RELEASE|=tacrolimus
ANTITHYMOCYTE GLOBULINS|=atg
== Immunosuppressant | مثبط مناعة
EVEROLIMUS|everolimus|Everolimus|إيفيروليمس|f=3a4s;cls=mTOR inhibitor~مثبط mTOR
MYCOPHENOLATE|=mycophenolate-mofetil
@08-010600-005|mycophenolic-acid
TOFACITINIB|tofacitinib|Tofacitinib|توفاسيتينيب|f=3a4s;cls=JAK inhibitor~مثبط JAK
GOLIMUMAB|golimumab|Golimumab|غوليموماب|cls=TNF-α inhibitor~مثبط TNF-ألفا
APREMILAST|apremilast|Apremilast|أبريميلاست|cls=PDE4 inhibitor~مثبط PDE4
== Interleukin inhibitor (monoclonal antibody) | مثبط إنترلوكين (جسم مضاد أحادي النسيلة)
BASILIXIMAB|basiliximab|Basiliximab|باسيليكسيماب
USTEKINUMAB|ustekinumab|Ustekinumab|أوستيكينوماب
GUSELKUMAB|guselkumab|Guselkumab|غوسيلكوماب
TILDRAKIZUMAB|tildrakizumab|Tildrakizumab|تيلدراكيزوماب
SECUKINUMAB|secukinumab|Secukinumab|سيكوكينوماب
== Interferon | إنترفيرون
INTERFERON ALFA-2A|interferon-alfa-2a|Interferon alfa-2a|إنترفيرون ألفا-2a|f=myelo
INTERFERON ALFA-2B|interferon-alfa-2b|Interferon alfa-2b|إنترفيرون ألفا-2b|f=myelo
== Alkylating agent (cytotoxic) | عامل مؤلكل (دواء سام للخلايا)
BUSULFAN|busulfan|Busulfan|بوسلفان
CHLORAMBUCIL|chlorambucil|Chlorambucil|كلورامبيوسيل
CYCLOPHOSPHAMIDE|cyclophosphamide|Cyclophosphamide|سيكلوفوسفاميد
DACARBAZINE|dacarbazine|Dacarbazine|داكاربازين
IFOSFAMIDE|ifosfamide|Ifosfamide|إيفوسفاميد
LOMUSTINE|lomustine|Lomustine|لوموستين
MELPHALAN|melphalan|Melphalan|ميلفالان
TEMOZOLAMIDE|temozolomide|Temozolomide|تيموزولومايد
BENDAMUSTINE|bendamustine|Bendamustine|بيندامستين
== Cytotoxic antibiotic (anthracycline and related) | مضاد حيوي سام للخلايا (أنثراسايكلين وما يشبهه)
DACTINOMYCIN|dactinomycin|Dactinomycin|داكتينومايسين
DOXORUBUCIN|doxorubicin|Doxorubicin|دوكسوروبيسين
IDARUBICIN|idarubicin|Idarubicin|إيداروبيسين
MITOMYCIN|mitomycin|Mitomycin|ميتومايسين
MITOXANTRONE|mitoxantrone|Mitoxantrone|ميتوكسانترون
== Antimetabolite (cytotoxic) | مضاد استقلاب (سام للخلايا)
CLADRIBINE|cladribine|Cladribine|كلادريبين
FLUDARABINE|fludarabine|Fludarabine|فلودارابين
MERCAPTOPURIN|mercaptopurine|Mercaptopurine|ميركابتوبيورين
CAPECITAPINE|capecitabine|Capecitabine|كابيسيتابين
CYTARABINE|cytarabine|Cytarabine|سيتارابين
FLUOROURACIL|fluorouracil|Fluorouracil (5-FU)|فلورويوراسيل (5-FU)
GEMCITABINE|gemcitabine|Gemcitabine|جيمسيتابين
COLASPASE|asparaginase|Asparaginase (colaspase)|أسباراجيناز|cls=Antineoplastic enzyme~إنزيم مضاد للأورام
PEMETREXED|pemetrexed|Pemetrexed|بيميتريكسيد
== Monoclonal antibody (cancer) | جسم مضاد أحادي النسيلة (للأورام)
BEVACIZUMAB|bevacizumab|Bevacizumab|بيفاسيزوماب
RITUXIMAB|rituximab|Rituximab|ريتوكسيماب
TRASTUZUMAB|trastuzumab|Trastuzumab|تراستوزوماب
PANITUMUMAB|panitumumab|Panitumumab|بانيتوموماب
CETUXIMAB|cetuximab|Cetuximab|سيتوكسيماب
PERTUZUMAB|pertuzumab|Pertuzumab|بيرتوزوماب
PEMBROILZUMAB|pembrolizumab|Pembrolizumab|بيمبروليزوماب|cls=Immune checkpoint inhibitor (anti-PD-1)~مثبط نقاط التفتيش المناعية (ضد PD-1)
ATEZOLIZUMAB|atezolizumab|Atezolizumab|أتيزوليزوماب|cls=Immune checkpoint inhibitor (anti-PD-L1)~مثبط نقاط التفتيش المناعية (ضد PD-L1)
DARATUMUMAB|daratumumab|Daratumumab|داراتوموماب
TRASTUZUMAB EMTANSINE|trastuzumab-emtansine|Trastuzumab emtansine (T-DM1)|تراستوزوماب إيمتانسين (T-DM1)|cls=Antibody–drug conjugate~جسم مضاد مقترن بدواء
NIVOLUMAB|nivolumab|Nivolumab|نيفولوماب|cls=Immune checkpoint inhibitor (anti-PD-1)~مثبط نقاط التفتيش المناعية (ضد PD-1)
PERTUZUMAB /TRASTUZUMAB|pertuzumab-trastuzumab|Pertuzumab / Trastuzumab|بيرتوزوماب / تراستوزوماب|parts=pertuzumab,trastuzumab
ALEMTUZUMAB|alemtuzumab|Alemtuzumab|أليمتوزوماب
== Protein kinase inhibitor | مثبط بروتين كيناز
DASATINIB|dasatinib|Dasatinib|داساتينيب|f=3a4s,qt
ERLOTINIB|erlotinib|Erlotinib|إرلوتينيب|f=3a4s
IMATINIB|imatinib|Imatinib|إيماتينيب|f=3a4s
LAPATINIB|lapatinib|Lapatinib|لاباتينيب|f=3a4s,qt
NILOTINIB|nilotinib|Nilotinib|نيلوتينيب|f=3a4s,qt
SORAFENIB|sorafenib|Sorafenib|سورافينيب
SUNITINIB|sunitinib|Sunitinib|سونيتينيب|f=3a4s,qt
GEFITINIB|gefitinib|Gefitinib|جيفيتينيب|f=3a4s
RIBOCICLIB|ribociclib|Ribociclib|ريبوسيكليب|f=3a4s,qt;cls=CDK4/6 inhibitor~مثبط CDK4/6
PALBOCICLIB|palbociclib|Palbociclib|بالبوسيكليب|f=3a4s;cls=CDK4/6 inhibitor~مثبط CDK4/6
OSIMERTINIB|osimertinib|Osimertinib|أوسيميرتينيب|f=qt
CRIZOTINIB|crizotinib|Crizotinib|كريزوتينيب|f=3a4s,qt,brady
NINTEDANIB|nintedanib|Nintedanib|نينتيدانيب
CABOZANTINIB|cabozantinib|Cabozantinib|كابوزانتينيب|f=3a4s
IBRUTINIB|ibrutinib|Ibrutinib|إبروتينيب|f=3a4s,bleed;cls=BTK inhibitor~مثبط BTK
AXITINIB|axitinib|Axitinib|أكسيتينيب|f=3a4s
RUXOLITINIB|ruxolitinib|Ruxolitinib|روكسوليتينيب|f=3a4s;cls=JAK inhibitor~مثبط JAK
== Platinum compound (cytotoxic) | مركّب بلاتين (سام للخلايا)
CARBOPLATIN|carboplatin|Carboplatin|كاربوبلاتين
CISPLATIN|cisplatin|Cisplatin|سيسبلاتين|f=nephro,oto
OXALIPLATINE|oxaliplatin|Oxaliplatin|أوكساليبلاتين
== Topoisomerase inhibitor (cytotoxic) | مثبط توبوإيزوميراز (سام للخلايا)
ETOPOSIDE|etoposide|Etoposide|إيتوبوسايد
IRINOTECAN|irinotecan|Irinotecan|إيرينوتيكان
TOPOTECAN|topotecan|Topotecan|توبوتيكان
== Taxane (cytotoxic) | تاكسان (سام للخلايا)
DOCETAXEL|docetaxel|Docetaxel|دوسيتاكسيل|f=3a4s
PACLITAXEL|paclitaxel|Paclitaxel|باكليتاكسيل
CABAZITAXEL|cabazitaxel|Cabazitaxel|كابازيتاكسيل|f=3a4s
== Vinca alkaloid (cytotoxic) | قلويد الونكة (سام للخلايا)
VINBLASTINE|vinblastine|Vinblastine|فينبلاستين|f=3a4s
VINCRISTIN|vincristine|Vincristine|فينكريستين|f=3a4s
VANORELBINE|vinorelbine|Vinorelbine|فينوريلبين|f=3a4s
== Antineoplastic | مضاد للأورام
BORTEZOMIB|bortezomib|Bortezomib|بورتيزوميب|cls=Proteasome inhibitor~مثبط البروتيازوم
CARFILZOMIB|carfilzomib|Carfilzomib|كارفيلزوميب|cls=Proteasome inhibitor~مثبط البروتيازوم
THALIDOMIDE|thalidomide|Thalidomide|ثاليدومايد|cls=Immunomodulatory drug (IMiD)~دواء معدّل للمناعة (IMiD)
LENAILDOMIDE|lenalidomide|Lenalidomide|ليناليدومايد|cls=Immunomodulatory drug (IMiD)~دواء معدّل للمناعة (IMiD)
TRETINOIN|tretinoin|Tretinoin|تريتينوين|cls=Retinoid (acute promyelocytic leukaemia, acne)~ريتينويد (ابيضاض الدم النقوي الحاد، حب الشباب)
== Antiandrogen (prostate cancer) | مضاد أندروجين (سرطان البروستات)
BICALUTAMIDE|bicalutamide|Bicalutamide|بيكالوتامايد
FLUTAMIDE|flutamide|Flutamide|فلوتامايد
ENZALUTAMIDE|enzalutamide|Enzalutamide|إنزالوتامايد|f=ind
APALUTAMIDE|apalutamide|Apalutamide|أبالوتامايد|f=ind
DEGARELIX|degarelix|Degarelix|ديغاريليكس|cls=GnRH antagonist~حاصر GnRH
ABIRATERONE ACETATE|abiraterone|Abiraterone acetate|أبيراتيرون أسيتات|cls=Androgen synthesis inhibitor (CYP17)~مثبط تصنيع الأندروجين (CYP17)
== Hormonal therapy for breast cancer | علاج هرموني لسرطان الثدي
TAMOXIFEN|tamoxifen|Tamoxifen|تاموكسيفين|cls=Anti-oestrogen (SERM)~مضاد إستروجين (SERM)
FULVESTRANT|fulvestrant|Fulvestrant|فولفيسترانت|cls=Oestrogen-receptor degrader~مفكك مستقبلات الإستروجين
ANASTROZOLE|anastrozole|Anastrozole|أناستروزول|cls=Aromatase inhibitor~مثبط الأروماتاز
LETROZOLE|letrozole|Letrozole|ليتروزول|cls=Aromatase inhibitor~مثبط الأروماتاز
EXEMESTANE|exemestane|Exemestane|إكسيميستان|cls=Aromatase inhibitor~مثبط الأروماتاز
MEGESTROL|megestrol|Megestrol acetate|ميجيسترول أسيتات|cls=Progestogen (antineoplastic, appetite stimulant)~بروجستيرون (مضاد أورام ومحفّز شهية)
== Supportive drug in cancer care | دواء داعم مع علاج الأورام
PEGFILGRASTIM|pegfilgrastim|Pegfilgrastim|بيغفيلغراستيم|cls=Granulocyte colony-stimulating factor (long-acting)~عامل محفّز لمستعمرات المحببات (طويل المفعول)
CALCIUM|calcium-folinate|Calcium folinate (leucovorin)|فولينات الكالسيوم (ليوكوفورين)|cls=Folate rescue (leucovorin)~إنقاذ بالفولات (ليوكوفورين)
@09-050100-010|calcium-gluconate
@09-050100-025|calcium-carbonate
MESNA|mesna|Mesna|ميسنا|cls=Uroprotective agent~واقي للمثانة
== Iron preparation | مستحضر حديد
FERROUS|ferrous-sulfate-folic-acid|Ferrous sulfate / Folic acid|كبريتات الحديدوز / حمض الفوليك|parts=folic-acid
@09-010101-005|ferrous-gluconate
+ferrous-sulfate|Ferrous sulfate|كبريتات الحديدوز|cls=Iron preparation (oral)~مستحضر حديد (فموي)
+iron-polymaltose|Iron(III) polymaltose|حديد بوليمالتوز|cls=Iron preparation (oral)~مستحضر حديد (فموي)
+iron-sucrose|Iron sucrose|حديد سكروز|cls=Iron preparation (IV)~مستحضر حديد (وريدي)
@09-010101-025|ferrous-sulfate
@09-010101-030|iron-polymaltose
@09-010101-035|ferrous-sulfate
@09-010102-005|iron-sucrose
@09-010102-015|iron-dextran
COBALAMINE|=vitamin-b12
== Erythropoiesis-stimulating agent | منشّط تكوين كريات الدم الحمراء
DARBEPOEITIN|=darbepoetin
METHOXY POLYETHELENE GLYCOL-EPOETIN BETA|mpg-epoetin-beta|Methoxy polyethylene glycol-epoetin beta|ميثوكسي بولي إيثيلين غلايكول-إيبويتين بيتا
ERYTHROPOIEITIN ALFA AND BETA AND ZETA|epoetin-alfa|Epoetin alfa / zeta|إيبويتين ألفا / زيتا
ERYTHROPOIEITIN ALFA AND BETA|=epoetin-alfa
!RECORMON|epoetin-beta
== Iron chelator | مخلّب للحديد
DEFERASIROX|deferasirox|Deferasirox|ديفيراسيروكس|f=nephro
DEFERIPRONE|deferiprone|Deferiprone|ديفيريبرون|f=myelo
== Coagulation factor and haemophilia therapy | عامل تخثر وعلاج الهيموفيليا
EMICIZUMAB|emicizumab|Emicizumab|إميسيزوماب|cls=Haemophilia A prophylaxis (bispecific antibody)~وقاية من الهيموفيليا A (جسم مضاد ثنائي النوعية)
FACTOR 7 , ANTIHEAMPHILLIC|factor-viia|Coagulation factor VIIa (recombinant)|عامل التخثر السابع المفعّل (VIIa)
FACTOR 8 , ANTIHEAMPHILLIC|factor-viii|Coagulation factor VIII|عامل التخثر الثامن
FACTOR 8 , RECOMBINANT ANTIHEAMPHILLIC|=factor-viii
FACTOR 9 , ANTIHEAMPHILLIC|factor-ix|Coagulation factor IX|عامل التخثر التاسع
FACTOR 9 , RECOMBINANT ANTIHEAMPHILLIC|=factor-ix
COAGULATION FACTOR IX, II, VII AND X IN COMBINATION|pcc|Prothrombin complex concentrate (factors II, VII, IX, X)|مركّز معقد البروثرومبين (العوامل II وVII وIX وX)
CIRZANLIZEUMAB|crizanlizumab|Crizanlizumab|كريزانليزوماب|cls=P-selectin inhibitor (sickle cell disease)~مثبط P-selectin (فقر الدم المنجلي)
== Fluids, electrolytes and nutrition | سوائل وأملاح وتغذية
SODIUM CHLORIDE+SODIUM CITRATE +POTASSIUM CHLORIDE|=ors
DEXTROSE IV|=dextrose
SODIUM CHLORIDE+DEXTROSE IV|=dextrose-saline
HETASTARCH+SODIUM CHLORIDE IV|=hes
@09-020100-005|potassium-chloride
DEXTRAN|dextran|Dextran (plasma expander)|ديكستران (موسّع بلازما)|cls=Colloid plasma expander~محلول غرواني موسّع للبلازما
INTRALIPID|lipid-emulsion|Lipid emulsion 20% (soybean oil)|مستحلب دهني 20% (زيت الصويا)|cls=Parenteral nutrition (lipid)~تغذية وريدية (دهون)
POTASSIUM PHOSPHATE|potassium-phosphate|Potassium phosphate (IV)|فوسفات البوتاسيوم (وريدي)|f=hyperk;cls=Phosphate supplement~مكمل فوسفات
PHOSPHATE|sodium-phosphate|Sodium phosphate (IV)|فوسفات الصوديوم (وريدي)|cls=Phosphate supplement~مكمل فوسفات
SEVELAMER|sevelamer|Sevelamer|سيفيلامير|f=chel;cls=Phosphate binder~رابط فوسفات
== Vitamin | فيتامين
RETINOL (VITAMIN A)|vitamin-a|Retinol (vitamin A)|ريتينول (فيتامين A)|l=otc
PYRIDOXINE (VITAMIN B6)|pyridoxine|Pyridoxine (vitamin B6)|بيريدوكسين (فيتامين B6)|l=otc
ALFACALCIDOL (VITAMIN D)|=alfacalcidol
CALCITRIOL|calcitriol|Calcitriol|كالسيتريول|cls=Active vitamin D analogue~نظير فيتامين د الفعال
COLECALCIFEROL(CALCIFEROL D3)|=cholecalciferol
CALCIFEDIOL|calcifediol|Calcifediol|كالسيفيديول|cls=Vitamin D metabolite~مستقلب فيتامين د
PHYTOMENADIONE (VITAMIN K1)|=phytonadione
MULTIVITAMIN|multivitamin|Multivitamins|فيتامينات متعددة|l=otc
MULTIVITAMIN WITH MINERALS|multivitamin-minerals|Multivitamins with minerals|فيتامينات متعددة مع معادن|l=otc
== Antirheumatic and anti-inflammatory | مضاد روماتيزم والتهاب
MELOXICAM|meloxicam|Meloxicam|ميلوكسيكام|f=nsaid,bleed,nephro;cls=NSAID (preferential COX-2 inhibitor)~مضاد التهاب غير ستيرويدي (يفضّل COX-2)
ADALIMUMAB|adalimumab|Adalimumab|أداليموماب|cls=TNF-α inhibitor~مثبط TNF-ألفا
ETANERCEPT|etanercept|Etanercept|إيتانرسبت|cls=TNF-α inhibitor~مثبط TNF-ألفا
INFLIXIMAB|infliximab|Infliximab|إنفليكسيماب|cls=TNF-α inhibitor~مثبط TNF-ألفا
TOCILIZUMAB|tocilizumab|Tocilizumab|توسيليزوماب|cls=Interleukin-6 inhibitor~مثبط إنترلوكين-6
TRIAMCINOLONE|triamcinolone|Triamcinolone|تريامسينولون|f=steroid;cls=Corticosteroid (glucocorticoid)~كورتيزون (جلوكوكورتيكويد)
HYDROXYCHLOROQUINE|hydroxychloroquine|Hydroxychloroquine|هيدروكسي كلوروكين|f=qt;cls=Antimalarial DMARD~مضاد ملاريا معدّل لمرض الروماتويد (DMARD)
PENICILLAMINE|penicillamine|Penicillamine|بنسيلامين|cls=DMARD / chelating agent~معدّل لمرض الروماتويد / مخلّب
== Skeletal muscle relaxant | مرخّي عضلات هيكلية
BACLOFEN|baclofen|Baclofen|باكلوفين|f=cns
DANTROLENE|dantrolene|Dantrolene|دانترولين
TIZANIDINE|tizanidine|Tizanidine|تيزانيدين|f=cns,1a2s
TOLPRISONE|tolperisone|Tolperisone|تولبيريزون
SALICYLIC ACID/DIETHYLAMINE|diethylamine-salicylate|Diethylamine salicylate (topical)|ساليسيلات ثنائي إيثيل أمين (موضعي)|l=otc;cls=Topical analgesic (rubefacient)~مسكّن موضعي
THIOCOLCHICOSIDE|thiocolchicoside|Thiocolchicoside|ثيوكولشيكوسايد
CHLORZOXAZONE +PARACETAMOL|chlorzoxazone-paracetamol|Chlorzoxazone / Paracetamol|كلورزوكسازون / باراسيتامول|parts=paracetamol;f=cns;cls=Muscle relaxant + analgesic~مرخّي عضلات + مسكّن
== Antibiotic eye preparation | مستحضر عيون مضاد حيوي
DEXAMETHASONE+CHLORAMPHENICOL|chloramphenicol-dexamethasone|Chloramphenicol / Dexamethasone (eye)|كلورامفينيكول / ديكساميثازون (للعين)|cls=Antibiotic + corticosteroid eye drops~قطرة مضاد حيوي + كورتيزون
CHLORAMPHENICOL|chloramphenicol|Chloramphenicol|كلورامفينيكول
POLYMYXIN+NEOMYCIN|neomycin-polymyxin|Neomycin / Polymyxin B (eye)|نيومايسين / بوليميكسين B (للعين)
POLYMYXIN+NEOMYCIN+DEXAMETHASONE|neomycin-polymyxin-dexamethasone|Neomycin / Polymyxin B / Dexamethasone (eye)|نيومايسين / بوليميكسين B / ديكساميثازون (للعين)|cls=Antibiotic + corticosteroid eye drops~قطرة مضاد حيوي + كورتيزون
== Glaucoma eye drops | قطرة للزرق (الجلوكوما)
BETAXOLAL|betaxolol|Betaxolol|بيتاكسولول|cls=β-blocker eye drops (glaucoma)~قطرة حاصر بيتا (للزرق)
CARTEOLOL|carteolol|Carteolol|كارتيولول|cls=β-blocker eye drops (glaucoma)~قطرة حاصر بيتا (للزرق)
TIMOLOL|timolol|Timolol|تيمولول|cls=β-blocker eye drops (glaucoma)~قطرة حاصر بيتا (للزرق)
BRIMONIDINE|brimonidine|Brimonidine|بريمونيدين|cls=α2-agonist eye drops (glaucoma)~قطرة ناهض ألفا2 (للزرق)
PILOCARPINE|pilocarpine|Pilocarpine|بيلوكاربين|cls=Miotic (cholinergic)~مقبّض للحدقة (كوليني)
BRINZOLAMIDE|brinzolamide|Brinzolamide|برينزولامايد|cls=Carbonic anhydrase inhibitor eye drops~قطرة مثبط أنهيدراز الكربونيك
DORZOLAMIDE+TIMOLOL|dorzolamide-timolol|Dorzolamide / Timolol|دورزولامايد / تيمولول|parts=dorzolamide,timolol
DORZOLAMIDE|dorzolamide|Dorzolamide|دورزولامايد|cls=Carbonic anhydrase inhibitor eye drops~قطرة مثبط أنهيدراز الكربونيك
== Anti-allergic eye drops | قطرة عيون للتحسس
ANTAZOLINE+NAPHAZOLINE|antazoline-naphazoline|Antazoline / Naphazoline|أنتازولين / نافازولين|l=otc;cls=Ocular decongestant + antihistamine~مزيل احتقان للعين + مضاد هيستامين
NAPHAZOLINE+CHLORPHENAMINE|naphazoline-chlorphenamine|Naphazoline / Chlorphenamine|نافازولين / كلورفينامين|l=otc;cls=Ocular decongestant + antihistamine~مزيل احتقان للعين + مضاد هيستامين
EPINASTINE|epinastine|Epinastine|إبيناستين
KETOTIFEN|ketotifen|Ketotifen|كيتوتيفين
OLOPATADINE|olopatadine|Olopatadine|أولوباتادين
SODIUM CROMOGLICATE|cromoglicate|Sodium cromoglicate|كروموغليكات الصوديوم|l=otc;cls=Mast-cell stabiliser~مثبت الخلايا البدينة
LODOXAMIDE|lodoxamide|Lodoxamide|لودوكساميد|cls=Mast-cell stabiliser~مثبت الخلايا البدينة
KETOROLAC|ketorolac|Ketorolac|كيتورولاك|cls=NSAID eye drops~قطرة مضاد التهاب غير ستيرويدي
== Topical corticosteroid | كورتيزون موضعي
FLUOROMETHOLONE|fluorometholone|Fluorometholone|فلوروميثولون|cls=Corticosteroid eye drops~قطرة كورتيزون للعين
LOTEPREDNOL|loteprednol|Loteprednol|لوتيبريدنول|cls=Corticosteroid eye drops~قطرة كورتيزون للعين
CLOBETASOL|clobetasol|Clobetasol propionate|كلوبيتازول بروبيونات|cls=Very potent topical corticosteroid~كورتيزون موضعي قوي جداً
DEXAMETHASONE+SALICYLIC ACID|dexamethasone-salicylic-acid|Dexamethasone / Salicylic acid (topical)|ديكساميثازون / حمض الساليسيليك (موضعي)
FLUOCINOLONE ACETONIDE|fluocinolone|Fluocinolone acetonide|فلوسينولون أسيتونايد
METHYLPREDNISOLON|=methylprednisolone
MOMETHASON|=mometasone
== Eye lubricant and procedure drug | مرطب للعين ودواء للإجراءات
BALANCED STERIL SALT SOLUTION|bss|Balanced salt solution (BSS)|محلول ملحي متوازن (BSS)
CARBOXYMETHYLCELLULOSE|carmellose|Carmellose (artificial tears)|كارميلوز (دموع صناعية)|l=otc
PROTEIN-FREE HAEMODIALYSATE OF CALVE'S BLOOD|calf-blood-dialysate|Deproteinised calf-blood haemodialysate|خلاصة دم العجول منزوعة البروتين|cls=Tissue-repair preparation~مستحضر لتجديد الأنسجة
CYCLOPENTOLATE|cyclopentolate|Cyclopentolate|سيكلوبنتولات|cls=Mydriatic / cycloplegic~موسّع حدقة / شالّ للتكيّف
TROPICAMIDE|tropicamide|Tropicamide|تروبيكامايد|cls=Mydriatic / cycloplegic~موسّع حدقة / شالّ للتكيّف
PHENYLEPHRINE|phenylephrine|Phenylephrine|فينيليفرين|cls=α1-agonist (mydriatic, vasopressor)~ناهض ألفا1 (موسّع حدقة ورافع ضغط)
BENOXINATE|oxybuprocaine|Oxybuprocaine (benoxinate)|أوكسي بوبروكايين (بينوكسينات)|cls=Local anaesthetic eye drops~قطرة مخدّر موضعي
OXYBUPROCAINE|=oxybuprocaine
AMETHOCAINE /TETRACAINE|tetracaine|Tetracaine (amethocaine)|تيتراكايين (أميثوكايين)|cls=Local anaesthetic~مخدّر موضعي
FLUORESCEIN|fluorescein|Fluorescein|فلورسين|cls=Diagnostic dye~صبغة تشخيصية
TRYPAN BLUE SOLUTION, INTRA OCULAR|trypan-blue|Trypan blue (intraocular)|أزرق التريبان (داخل العين)|cls=Diagnostic dye~صبغة تشخيصية
ACETYL CHOLINE|acetylcholine-intraocular|Acetylcholine (intraocular)|أسيتيل كولين (داخل العين)|cls=Intraocular miotic~مقبّض حدقة داخل العين
HALOURINATE SODIUM|sodium-hyaluronate-eye|Sodium hyaluronate (ophthalmic)|هيالورونات الصوديوم (للعين)|cls=Ophthalmic viscoelastic / lubricant~مادة لزجة مرنة ومرطّبة للعين
== Anti-VEGF agent (eye) | مضاد VEGF (للعين)
RANIBIZUMAB|ranibizumab|Ranibizumab|رانيبيزوماب
AFLIBERCEPT|aflibercept|Aflibercept|أفليبرسبت
BROLUCIZUMAB|brolucizumab|Brolucizumab|بروليوسيزوماب
== Ear, nose and throat preparation | مستحضر للأنف والأذن والحنجرة
POLYMYXIN-B+NEOMYCIN+HYDROCORTISON|neomycin-polymyxin-hydrocortisone|Neomycin / Polymyxin B / Hydrocortisone (ear)|نيومايسين / بوليميكسين B / هيدروكورتيزون (للأذن)|cls=Antibiotic + corticosteroid ear drops~قطرة أذن مضاد حيوي + كورتيزون
CINNARAZINE|=cinnarizine
DIAMATHINDINE+PHENYLEPHRINE|dimetindene-phenylephrine|Dimetindene / Phenylephrine (nasal)|ديميتيندين / فينيليفرين (للأنف)|l=otc;cls=Nasal decongestant + antihistamine~مزيل احتقان أنفي + مضاد هيستامين
== Dermatological preparation | مستحضر جلدي
PIMECROLIMUS|pimecrolimus|Pimecrolimus|بيميكروليمس|cls=Topical calcineurin inhibitor~مثبط كالسينيورين موضعي
ACITRETIN|acitretin|Acitretin|أسيتريتين|cls=Oral retinoid~ريتينويد فموي
ISOTRETINOIN|isotretinoin|Isotretinoin|إيزوتريتينوين|cls=Oral retinoid~ريتينويد فموي
ADAPALENE|adapalene|Adapalene|أدابالين|cls=Topical retinoid (acne)~ريتينويد موضعي (حب الشباب)
TRETINION|=tretinoin
ISOTRETINOIN+ERYTHROMYCIN|isotretinoin-erythromycin|Isotretinoin / Erythromycin (topical)|إيزوتريتينوين / إريثرومايسين (موضعي)|cls=Topical retinoid + antibiotic (acne)~ريتينويد موضعي + مضاد حيوي (حب الشباب)
ECONAZOLE + TRIAMCINOLONE|econazole-triamcinolone|Econazole / Triamcinolone|إيكونازول / تريامسينولون|cls=Topical antifungal + corticosteroid~مضاد فطريات + كورتيزون موضعي
HYDROCORTISONE+MICONAZOLE|hydrocortisone-miconazole|Hydrocortisone / Miconazole|هيدروكورتيزون / ميكونازول|cls=Topical antifungal + corticosteroid~مضاد فطريات + كورتيزون موضعي
BENZYL BENZOATE|benzyl-benzoate|Benzyl benzoate|بنزوات البنزيل|l=otc;cls=Scabicide / pediculicide~علاج الجرب والقمل
CROTAMITON|crotamiton|Crotamiton|كروتاميتون|l=otc;cls=Scabicide / antipruritic~علاج الجرب ومضاد للحكة
PYRETHRENE|pyrethrins|Pyrethrins|بيريثرينات|l=otc;cls=Scabicide / pediculicide~علاج الجرب والقمل
FUSIDIC ACID+BETAMETHASONE|fusidic-acid-betamethasone|Fusidic acid / Betamethasone|حمض الفوسيديك / بيتاميثازون|cls=Topical antibiotic + corticosteroid~مضاد حيوي موضعي + كورتيزون
FUSIDIC ACID+HYDROCORTISONE|fusidic-acid-hydrocortisone|Fusidic acid / Hydrocortisone|حمض الفوسيديك / هيدروكورتيزون|cls=Topical antibiotic + corticosteroid~مضاد حيوي موضعي + كورتيزون
NEOMYCIN+BACITRACIN|neomycin-bacitracin|Neomycin / Bacitracin|نيومايسين / باسيتراسين|l=otc;cls=Topical antibiotic~مضاد حيوي موضعي
TROMANTADINE|tromantadine|Tromantadine|ترومانتادين|l=otc;cls=Topical antiviral (herpes)~مضاد فيروسات موضعي (الهربس)
CALCIPOTRIOL+BETAMETHASONE|calcipotriol-betamethasone|Calcipotriol / Betamethasone|كالسيبوتريول / بيتاميثازون|cls=Antipsoriatic (vitamin D analogue + corticosteroid)~علاج الصدفية (نظير فيتامين د + كورتيزون)
METHOXSALEN|methoxsalen|Methoxsalen (psoralen)|ميثوكسالين (سورالين)|cls=Psoralen (PUVA therapy)~سورالين (علاج PUVA)
B-SITOSTEROL|=beta-sitosterol
CALAMINE+ZINC OXIDE|calamine|Calamine / Zinc oxide|كالامين / أكسيد الزنك|l=otc;cls=Soothing antipruritic~ملطّف ومضاد للحكة
DEPROTEINIZED DYALICATE|=calf-blood-dialysate
HEPARIN + CEPAE EXTRACT + ALLENTOIN|=contractubex
HYDROQUINONE|hydroquinone|Hydroquinone|هيدروكينون|cls=Skin-lightening agent~مفتّح للبشرة
ANTIMONIALS|sodium-stibogluconate|Sodium stibogluconate (antimonial)|ستيبوغلوكونات الصوديوم (مركّب أنتيمون)|f=qt;cls=Antileishmanial~مضاد لداء الليشمانيا
NEOSTIGMINE|neostigmine|Neostigmine|نيوستيغمين|f=brady;cls=Cholinesterase inhibitor (reverses neuromuscular block)~مثبط الكولين إستيراز (يعكس الإرخاء العضلي)
== Vaccine | مطعوم
BCG VACCINE FREEZE DRIED+DILUENT|bcg-vaccine|BCG vaccine|مطعوم السل (BCG)
DIPHTHERIA ANTOTOXIN|diphtheria-antitoxin|Diphtheria antitoxin|مضاد ذيفان الدفتيريا|cls=Antitoxin~مضاد ذيفان
TETANUS+DIPHTHERIA|td-vaccine|Tetanus–diphtheria vaccine (Td)|مطعوم الكزاز والدفتيريا (Td)
DTPWHB + HIB|dtwp-hepb-hib-vaccine|DTwP–HepB–Hib vaccine (pentavalent)|المطعوم الخماسي (DTwP–HepB–Hib)
DTPAIPV + HIB|dtap-ipv-hib-vaccine|DTaP–IPV–Hib vaccine|مطعوم DTaP–IPV–Hib
DTPAHBIPV + HIB|dtap-hepb-ipv-hib-vaccine|DTaP–HepB–IPV–Hib vaccine (hexavalent)|المطعوم السداسي (DTaP–HepB–IPV–Hib)
GAS GANGARINE ANTITOXIN HORSE SERUM|gas-gangrene-antitoxin|Gas gangrene antitoxin (equine)|مضاد ذيفان الغرغرينا الغازية (من الخيل)|cls=Antitoxin~مضاد ذيفان
HAEMOPHILLUS INFLUENZA TYPE-B CONUGATE VACCINE|hib-vaccine|Haemophilus influenzae type b vaccine (Hib)|مطعوم المستدمية النزلية نوع b (Hib)
INACTIVATED POLIOMYELITIS VACCINE (IPV)|ipv-vaccine|Inactivated polio vaccine (IPV)|مطعوم شلل الأطفال المعطّل (IPV)
INACTIVATED SUBUNIT OR SPLIT VIRUS OF INFLUENZA VIRUS VACCINE|influenza-vaccine|Influenza vaccine (inactivated)|مطعوم الإنفلونزا (معطّل)
MEASELES+MUMPS+RUBELLA VACCINE|mmr-vaccine|Measles–mumps–rubella vaccine (MMR)|مطعوم الحصبة والنكاف والحصبة الألمانية (MMR)
MEASELES VACCINE, LIVE ATTINUATED+VVM MONITOR|measles-vaccine|Measles vaccine (live attenuated)|مطعوم الحصبة (حي مضعّف)
MENINGITIS VACCINE|meningococcal-vaccine|Meningococcal vaccine|مطعوم المكورات السحائية
PNEUMOCOCAL VACCINE|pneumococcal-vaccine|Pneumococcal vaccine|مطعوم المكورات الرئوية
POLIOMYELITIS VACCINE, ORAL|opv-vaccine|Oral polio vaccine (OPV)|مطعوم شلل الأطفال الفموي (OPV)
PURIFIED PROTEIN DERIVATIVE ( PPD) (TUBERCULIN)|tuberculin-ppd|Tuberculin PPD|التيوبركولين (PPD)|cls=Diagnostic agent (tuberculin skin test)~مادة تشخيصية (فحص السل الجلدي)
RABIES VACCINE, FREEZE DRIED INACTIVATED|rabies-vaccine|Rabies vaccine|مطعوم داء الكلب
ROTAVIRUS VACCINE|rotavirus-vaccine|Rotavirus vaccine|مطعوم الروتا
TETANUS VACCINE (TOXOID), ADSORBED|tetanus-toxoid|Tetanus toxoid vaccine|مطعوم الكزاز (ذوفان)
TYPHOID FEVER VACCINE|typhoid-vaccine|Typhoid vaccine|مطعوم التيفوئيد
YELLOW FEVER VACCINE, FREAZE DRIED 17 D STRAIN WITH DILUENT|yellow-fever-vaccine|Yellow fever vaccine|مطعوم الحمى الصفراء
== Immunoglobulin | غلوبولين مناعي
IMMUNOGLOBULIN, NORMAL|ivig|Human normal immunoglobulin (IVIG)|الغلوبولين المناعي البشري (IVIG)
ANTI-D IMMUNOGLOBULIN|anti-d-ig|Anti-D immunoglobulin|غلوبولين مناعي مضاد D (Anti-D)
== Anaesthetic | مخدّر
HALOTHANE|halothane|Halothane|هالوثان|cls=Inhalational anaesthetic~مخدّر عام استنشاقي
ISOFLURANE|isoflurane|Isoflurane|إيزوفلوران|cls=Inhalational anaesthetic~مخدّر عام استنشاقي
NITROUS OXIDE|nitrous-oxide|Nitrous oxide|أكسيد النيتروز|cls=Inhalational anaesthetic~مخدّر عام استنشاقي
SEVOFLURANE|sevoflurane|Sevoflurane|سيفوفلوران|cls=Inhalational anaesthetic~مخدّر عام استنشاقي
DESFLURANE|desflurane|Desflurane|ديسفلوران|cls=Inhalational anaesthetic~مخدّر عام استنشاقي
THIOPENTAL SODIUM|thiopental|Thiopental sodium|ثيوبنتال الصوديوم|l=ctrl;f=cns;cls=Intravenous anaesthetic (barbiturate)~مخدّر عام وريدي (باربيتورات)
CISATRACURIUM|cisatracurium|Cisatracurium|سيساتراكوريوم|cls=Non-depolarising neuromuscular blocker~حاصر عصبي عضلي غير مزيل للاستقطاب
PANCURONIUM|pancuronium|Pancuronium|بانكورونيوم|cls=Non-depolarising neuromuscular blocker~حاصر عصبي عضلي غير مزيل للاستقطاب
ROCURONIUM|rocuronium|Rocuronium|روكورونيوم|cls=Non-depolarising neuromuscular blocker~حاصر عصبي عضلي غير مزيل للاستقطاب
VECURONIUM|vecuronium|Vecuronium|فيكورونيوم|cls=Non-depolarising neuromuscular blocker~حاصر عصبي عضلي غير مزيل للاستقطاب
SUXAMETHONIUM|suxamethonium|Suxamethonium (succinylcholine)|سوكساميثونيوم (سكسينيل كولين)|f=hyperk,brady;cls=Depolarising neuromuscular blocker~حاصر عصبي عضلي مزيل للاستقطاب
BUPIVACAINE|bupivacaine|Bupivacaine|بوبيفاكايين|cls=Local anaesthetic (amide)~مخدّر موضعي (أميد)
LIDOCAINE+ADRENALINE|lidocaine-adrenaline|Lidocaine / Adrenaline|ليدوكايين / أدرينالين|parts=lidocaine;cls=Local anaesthetic with vasoconstrictor~مخدّر موضعي مع مضيّق أوعية
LIDOCAINE+PRESERVATIVE|=lidocaine
== Antidote and antivenom | ترياق ومضاد سموم
NALOXONE|naloxone|Naloxone|نالوكسون|cls=Opioid antagonist~مضاد الأفيونات
CHARCOAL, ACTIVATED|activated-charcoal|Activated charcoal|الفحم الفعال|l=otc;f=chel;cls=Adsorbent (poisoning)~ماص (للتسمم)
CYNIDE KIT|cyanide-antidote-kit|Cyanide antidote kit|حقيبة ترياق السيانيد
DIMERCAPROL|dimercaprol|Dimercaprol (BAL)|ديميركابرول (BAL)|cls=Heavy-metal chelator~مخلّب للمعادن الثقيلة
METHYLENE BLUE|methylene-blue|Methylene blue (methylthioninium)|أزرق الميثيلين|f=sero,maoi;cls=Antidote (methaemoglobinaemia)~ترياق (ميثيموغلوبين الدم)
PROLIDOXAMINE|pralidoxime|Pralidoxime|براليدوكسيم|cls=Cholinesterase reactivator (organophosphate poisoning)~منشّط الكولين إستيراز (تسمم الفوسفات العضوية)
SUGAMMADEX|sugammadex|Sugammadex|سوغاماديكس|cls=Neuromuscular block reversal agent~عاكس للإرخاء العضلي
SCORPION VENUM ANTISERUM|scorpion-antivenom|Scorpion antivenom|مضاد سم العقرب|cls=Antivenom~مضاد سموم
SNAKE VENOM, MIDDLE EAST|snake-antivenom|Snake antivenom (Middle East)|مضاد سم الأفاعي (الشرق الأوسط)|cls=Antivenom~مضاد سموم
STONE FISH ANTIVENOM|stonefish-antivenom|Stonefish antivenom|مضاد سم سمكة الحجر|cls=Antivenom~مضاد سموم
== Contrast medium | مادة تباين
BARIUM SULFATE|barium-sulfate|Barium sulfate|كبريتات الباريوم
EFFERVESCENT GRANULES FOR THE DOUBLE CONTRAST STUDIES|effervescent-granules-contrast|Effervescent granules (double-contrast studies)|حبيبات فوّارة (لصور التباين المزدوج)
IODINATED IONIC CONTRAST MEDIA|iodinated-ionic-contrast|Iodinated ionic contrast media|مواد تباين يودية أيونية
IOBROROMIDE, IOHEXOL, IOXILAN, IOPROMIDE, IODIXANOL|iodinated-nonionic-contrast|Iodinated non-ionic contrast media (iohexol, iopromide, iodixanol)|مواد تباين يودية غير أيونية (يوهيكسول، يوبروميد، يوديكسانول)
MRI CONTRAST MEDIA 10 ML BOTTLE BT|gadolinium-contrast|Gadolinium-based MRI contrast media|مواد تباين الرنين المغناطيسي (غادولينيوم)
MRI CONTRAST MEDIA 15 ML BOTTLE BT|=gadolinium-contrast
MRI CONTRAST MEDIA 20 ML BOTTLE BT|=gadolinium-contrast
@05-020000-007|amphotericin-b-liposomal
"""
