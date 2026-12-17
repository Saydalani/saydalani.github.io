# Drug-specific interactions for the batch 26–27 monographs
# a|b|severity|effect|management
PAIRS = r"""
amlodipine|simvastatin|moderate|Amlodipine raises simvastatin exposure → higher risk of myopathy.|Keep simvastatin at 20 mg/day or less, or switch to atorvastatin or rosuvastatin.
simvastatin|amiodarone|major|Amiodarone inhibits simvastatin metabolism → myopathy and rhabdomyolysis.|Max simvastatin 20 mg/day (UK labels: 10 mg); prefer rosuvastatin or pravastatin.
simvastatin|verapamil|major|Verapamil (CYP3A4 inhibitor) raises simvastatin levels → rhabdomyolysis risk.|Max simvastatin 10 mg/day, or switch to a statin not metabolised by CYP3A4.
simvastatin|diltiazem|major|Diltiazem raises simvastatin levels → myopathy risk.|Max simvastatin 10 mg/day (US label); consider rosuvastatin or pravastatin.
simvastatin|clarithromycin|ci|Clarithromycin strongly inhibits CYP3A4 → simvastatin levels rise many-fold → rhabdomyolysis.|Contraindicated. Pause simvastatin during the course or use azithromycin.
simvastatin|itraconazole|ci|Itraconazole strongly inhibits CYP3A4 → very high simvastatin levels → rhabdomyolysis.|Contraindicated. Pause simvastatin during and for a few days after antifungal treatment.
simvastatin|gemfibrozil|ci|Gemfibrozil blocks simvastatin glucuronidation and uptake → myopathy and rhabdomyolysis.|Contraindicated. Use fenofibrate if a fibrate is needed.
sildenafil|isosorbide-mononitrate|ci|PDE5 inhibitor + nitrate → profound, sometimes fatal hypotension.|Contraindicated. No nitrate within 24 hours of sildenafil.
tadalafil|isosorbide-mononitrate|ci|PDE5 inhibitor + nitrate → profound, sometimes fatal hypotension; tadalafil acts for up to 36 hours.|Contraindicated. No nitrate within 48 hours of tadalafil.
sildenafil|doxazosin|moderate|Both lower blood pressure → symptomatic postural hypotension.|Start sildenafil at 25 mg, be stable on the alpha-blocker first, and separate doses by about 4 hours.
tadalafil|doxazosin|moderate|Additive blood-pressure lowering → dizziness and fainting.|Be stable on the alpha-blocker first and start tadalafil at the lowest dose; not recommended together for BPH.
tramadol|fluoxetine|major|Fluoxetine blocks CYP2D6 → less analgesia, more serotonergic effect; serotonin syndrome and seizure risk.|Avoid if possible; choose a non-serotonergic analgesic. If used, low dose and watch for agitation, tremor, clonus or seizures.
tramadol|paroxetine|major|Paroxetine blocks CYP2D6 → less analgesia, more serotonergic effect; serotonin syndrome and seizure risk.|Avoid if possible; choose a non-serotonergic analgesic.
tamoxifen|paroxetine|major|Paroxetine strongly inhibits CYP2D6 → less endoxifen (the active metabolite) → possibly higher breast-cancer recurrence.|Avoid. Choose venlafaxine, citalopram or escitalopram instead.
tamoxifen|fluoxetine|major|Fluoxetine strongly inhibits CYP2D6 → less tamoxifen activation → reduced anticancer effect.|Avoid. Choose venlafaxine, citalopram or escitalopram instead.
isotretinoin|doxycycline|ci|Both can cause benign intracranial hypertension; together the risk rises.|Contraindicated. Stop the tetracycline before starting isotretinoin.
isotretinoin|minocycline|ci|Both can cause benign intracranial hypertension; together the risk rises.|Contraindicated. Stop the tetracycline before starting isotretinoin.
alendronate|calcium-carbonate|moderate|Calcium binds alendronate in the gut → absorption falls sharply.|Take alendronate first with plain water and wait at least 30 minutes (ideally longer) before calcium.
alprazolam|ketoconazole|ci|Ketoconazole raises alprazolam levels about 4-fold → deep sedation and respiratory depression.|Contraindicated. Use lorazepam or oxazepam (not CYP3A4-dependent) if a benzodiazepine is needed.
alprazolam|itraconazole|ci|Itraconazole markedly raises alprazolam levels → prolonged sedation.|Contraindicated. Use lorazepam or oxazepam instead.
olanzapine|fluvoxamine|moderate|Fluvoxamine strongly inhibits CYP1A2 → olanzapine levels can more than double.|Use a lower olanzapine dose and watch for sedation and orthostatic hypotension.
quetiapine|carbamazepine|major|Carbamazepine induces CYP3A4 → quetiapine levels fall by up to 80% → loss of effect.|Avoid, or a much higher quetiapine dose is needed; reduce again if carbamazepine stops.
escitalopram|omeprazole|minor|Omeprazole (CYP2C19 inhibitor) raises escitalopram levels by about 50%.|Usually fine; consider a lower escitalopram dose in the elderly or with other QT risks.
citalopram|omeprazole|moderate|Omeprazole raises citalopram levels → more QT prolongation.|Max citalopram 20 mg/day with omeprazole or esomeprazole.
apixaban|rifampicin|major|Rifampicin induces CYP3A4 and P-gp → apixaban levels fall about 50% → stroke or clot risk.|Avoid the combination; use another anticoagulant (e.g., LMWH or warfarin with INR monitoring).
lisinopril|sacubitril-valsartan|ci|ACE inhibitor + neprilysin inhibitor → high risk of angioedema.|Contraindicated. Stop the ACE inhibitor at least 36 hours before starting sacubitril/valsartan.
perindopril|sacubitril-valsartan|ci|ACE inhibitor + neprilysin inhibitor → high risk of angioedema.|Contraindicated. Stop the ACE inhibitor at least 36 hours before starting sacubitril/valsartan.
solifenacin|donepezil|moderate|Anticholinergic solifenacin opposes the cholinergic effect of donepezil and can worsen cognition.|Avoid together where possible; if needed, prefer trospium or mirabegron for the bladder.
meloxicam|methotrexate|major|NSAIDs reduce methotrexate clearance → myelosuppression and toxicity (especially at high methotrexate doses).|Avoid with high-dose methotrexate; with weekly low dose, monitor FBC and renal function.
hydroxychloroquine|azithromycin|major|Both prolong the QT interval → torsades de pointes risk.|Avoid if possible; if needed, check ECG and potassium/magnesium first.
febuxostat|azathioprine|ci|Febuxostat blocks xanthine oxidase, the enzyme that inactivates azathioprine → severe bone-marrow suppression.|Contraindicated. If urate lowering is essential, specialist care with a large azathioprine dose reduction is needed.
febuxostat|mercaptopurine|ci|Febuxostat blocks mercaptopurine breakdown → life-threatening myelotoxicity.|Contraindicated.
dapoxetine|sertraline|ci|Two SSRIs together → serotonin syndrome risk.|Contraindicated; wait 14 days after stopping sertraline before dapoxetine, and 7 days the other way.
dapoxetine|fluoxetine|ci|Two SSRIs together → serotonin syndrome; fluoxetine also raises dapoxetine (CYP2D6).|Contraindicated; fluoxetine's long half-life needs a long gap (about 5 weeks).
dapoxetine|tramadol|ci|Additive serotonergic effects → serotonin syndrome and seizures.|Contraindicated.
dapoxetine|ketoconazole|ci|Strong CYP3A4 inhibition raises dapoxetine levels sharply → syncope and serotonergic toxicity.|Contraindicated.
dapoxetine|sildenafil|moderate|Both can cause orthostatic hypotension → dizziness or fainting.|Use with caution; start dapoxetine at 30 mg and make sure he sits or lies down if light-headed.
memantine|amantadine|major|Both are NMDA antagonists → additive CNS toxicity (confusion, hallucinations, psychosis).|Avoid the combination.
memantine|dextromethorphan|major|Dextromethorphan also blocks NMDA receptors → additive toxicity.|Avoid; choose a different cough remedy.
rivastigmine|metoclopramide|major|Metoclopramide adds extrapyramidal effects to cholinesterase inhibition → tremor, rigidity, falls.|Avoid together; use domperidone (with QT caution) or another antiemetic.
pioglitazone|gemfibrozil|moderate|Gemfibrozil inhibits CYP2C8 → pioglitazone levels about double → oedema, weight gain, hypoglycaemia with other agents.|Limit pioglitazone to 15 mg/day.
aripiprazole|fluoxetine|moderate|Fluoxetine inhibits CYP2D6 → aripiprazole levels about double.|Halve the aripiprazole dose.
risperidone|fluoxetine|moderate|Fluoxetine inhibits CYP2D6 → higher active risperidone levels → more EPS and prolactin effects.|Use the lower end of the risperidone dose range and monitor.
donepezil|bisoprolol|moderate|Cholinesterase inhibitor + beta-blocker → additive bradycardia and syncope.|Check pulse before and after starting; report dizziness or fainting.
"""

PAIRS_AR = r"""
amlodipine|simvastatin|الأملوديبين بيرفع مستوى السيمفاستاتين، فبيزيد خطر الاعتلال العضلي.|خلي السيمفاستاتين 20 ملغ يومياً أو أقل، أو حوّل لأتورفاستاتين أو روزوفاستاتين.
simvastatin|amiodarone|الأميودارون بيثبط استقلاب السيمفاستاتين، فبيصير اعتلال عضلي وانحلال عضلات.|أقصى سيمفاستاتين 20 ملغ يومياً (النشرة البريطانية: 10 ملغ)؛ والروزوفاستاتين أو البرافاستاتين أفضل.
simvastatin|verapamil|الفيراباميل (مثبط CYP3A4) بيرفع مستوى السيمفاستاتين، فبيزيد خطر انحلال العضلات.|أقصى سيمفاستاتين 10 ملغ يومياً، أو حوّل لستاتين ما بيتكسّر على CYP3A4.
simvastatin|diltiazem|الديلتيازيم بيرفع مستوى السيمفاستاتين، فبيزيد خطر الاعتلال العضلي.|أقصى سيمفاستاتين 10 ملغ يومياً (النشرة الأمريكية)؛ وفكّر بالروزوفاستاتين أو البرافاستاتين.
simvastatin|clarithromycin|الكلاريثرومايسين بيثبط CYP3A4 بقوة، فمستوى السيمفاستاتين بيرتفع أضعاف، وبيصير انحلال عضلات.|ممنوع. وقّف السيمفاستاتين خلال الكورس أو استعمل أزيثرومايسين.
simvastatin|itraconazole|الإيتراكونازول بيثبط CYP3A4 بقوة، فمستوى السيمفاستاتين بيصير عالي كثير، وبيصير انحلال عضلات.|ممنوع. وقّف السيمفاستاتين أثناء علاج الفطريات وكم يوم بعده.
simvastatin|gemfibrozil|الجيمفيبروزيل بيمنع غلوكورنة السيمفاستاتين ودخوله للكبد، فبيصير اعتلال عضلي وانحلال عضلات.|ممنوع. استعمل الفينوفايبريت إذا لازم فايبريت.
sildenafil|isosorbide-mononitrate|مثبط PDE5 مع النترات بيعمل هبوط ضغط شديد، أحياناً قاتل.|ممنوع. لا نترات خلال 24 ساعة من السيلدينافيل.
tadalafil|isosorbide-mononitrate|مثبط PDE5 مع النترات بيعمل هبوط ضغط شديد، أحياناً قاتل؛ والتادالافيل مفعوله لحد 36 ساعة.|ممنوع. لا نترات خلال 48 ساعة من التادالافيل.
sildenafil|doxazosin|الاثنين بينزلوا الضغط، فبيصير هبوط ضغط وضعي مع أعراض.|ابدأ السيلدينافيل 25 ملغ، وخلي المريض مستقر على حاصر ألفا أول، وباعد الجرعات حوالي 4 ساعات.
tadalafil|doxazosin|تأثير إضافي بتنزيل الضغط، فبيصير دوخة وإغماء.|خلي المريض مستقر على حاصر ألفا أول وابدأ التادالافيل بأقل جرعة؛ ومش منصوح فيهم سوا لتضخم البروستات.
tramadol|fluoxetine|الفلوكسيتين بيحصر CYP2D6، فبيقل التسكين وبيزيد التأثير السيروتونيني؛ مع خطر متلازمة سيروتونين وتشنجات.|تجنّبه إذا ممكن واختار مسكن مش سيروتونيني. إذا لزم، جرعة قليلة وراقب الهيجان والرجفة والرمع والتشنجات.
tramadol|paroxetine|الباروكسيتين بيحصر CYP2D6، فبيقل التسكين وبيزيد التأثير السيروتونيني؛ مع خطر متلازمة سيروتونين وتشنجات.|تجنّبه إذا ممكن واختار مسكن مش سيروتونيني.
tamoxifen|paroxetine|الباروكسيتين بيثبط CYP2D6 بقوة، فبيقل الإندوكسيفين (المستقلب الفعال)، وممكن يزيد رجوع سرطان الثدي.|تجنّبه. اختار فينلافاكسين أو سيتالوبرام أو إسيتالوبرام بداله.
tamoxifen|fluoxetine|الفلوكسيتين بيثبط CYP2D6 بقوة، فبيقل تنشيط التاموكسيفين وبيقل مفعوله ضد السرطان.|تجنّبه. اختار فينلافاكسين أو سيتالوبرام أو إسيتالوبرام بداله.
isotretinoin|doxycycline|الاثنين ممكن يعملوا ارتفاع ضغط حميد داخل الجمجمة؛ وسوا الخطر بيزيد.|ممنوع. وقّف التتراسيكلين قبل ما تبلّش الإيزوتريتينوين.
isotretinoin|minocycline|الاثنين ممكن يعملوا ارتفاع ضغط حميد داخل الجمجمة؛ وسوا الخطر بيزيد.|ممنوع. وقّف التتراسيكلين قبل ما تبلّش الإيزوتريتينوين.
alendronate|calcium-carbonate|الكالسيوم بيرتبط بالأليندرونات بالأمعاء، فبيقل امتصاصه كثير.|ياخذ الأليندرونات أول مع مي عادية ويستنى 30 دقيقة على الأقل (والأفضل أكثر) قبل الكالسيوم.
alprazolam|ketoconazole|الكيتوكونازول بيرفع مستوى الألبرازولام حوالي 4 أضعاف، فبيصير نعاس عميق وتثبيط تنفس.|ممنوع. استعمل لورازيبام أو أوكسازيبام (ما بيعتمدوا على CYP3A4) إذا لازم بنزوديازيبين.
alprazolam|itraconazole|الإيتراكونازول بيرفع مستوى الألبرازولام كثير، فبيطول النعاس.|ممنوع. استعمل لورازيبام أو أوكسازيبام بداله.
olanzapine|fluvoxamine|الفلوفوكسامين بيثبط CYP1A2 بقوة، فمستوى الأولانزابين ممكن يتضاعف وأكثر.|استعمل جرعة أقل من الأولانزابين وراقب النعاس وهبوط الضغط الوضعي.
quetiapine|carbamazepine|الكاربامازيبين بيحفّز CYP3A4، فمستوى الكويتيابين بينزل لحد 80% وبيروح مفعوله.|تجنّبه، أو لازم جرعة كويتيابين أعلى بكثير؛ وخفّفها مرة ثانية إذا وقف الكاربامازيبين.
escitalopram|omeprazole|الأوميبرازول (مثبط CYP2C19) بيرفع مستوى الإسيتالوبرام حوالي 50%.|غالباً ما في مشكلة؛ فكّر بجرعة إسيتالوبرام أقل لكبار السن أو مع أسباب ثانية لإطالة QT.
citalopram|omeprazole|الأوميبرازول بيرفع مستوى السيتالوبرام، فبتزيد إطالة QT.|أقصى سيتالوبرام 20 ملغ يومياً مع الأوميبرازول أو الإيزوميبرازول.
apixaban|rifampicin|الريفامبيسين بيحفّز CYP3A4 وP-gp، فمستوى الأبيكسابان بينزل حوالي 50%، وبيزيد خطر الجلطات.|تجنّب الجمع؛ استعمل مضاد تخثر ثاني (مثل الهيبارين منخفض الوزن أو الوارفارين مع مراقبة INR).
lisinopril|sacubitril-valsartan|مثبط ACE مع مثبط النيبريليسين، فخطر الوذمة الوعائية عالي.|ممنوع. وقّف مثبط ACE قبل 36 ساعة على الأقل من بدء الساكوبيتريل/فالسارتان.
perindopril|sacubitril-valsartan|مثبط ACE مع مثبط النيبريليسين، فخطر الوذمة الوعائية عالي.|ممنوع. وقّف مثبط ACE قبل 36 ساعة على الأقل من بدء الساكوبيتريل/فالسارتان.
solifenacin|donepezil|السوليفيناسين المضاد للكولين بيعاكس تأثير الدونيبيزيل وممكن يسوّء الإدراك.|تجنّب الجمع إذا ممكن؛ وإذا لازم، التروسبيوم أو الميرابيغرون أفضل للمثانة.
meloxicam|methotrexate|مضادات الالتهاب بتقلل طرح الميثوتريكسات، فبيصير تثبيط نخاع وسمية (خصوصاً بجرعات الميثوتريكسات العالية).|تجنّبه مع الجرعات العالية؛ ومع الجرعة الأسبوعية القليلة راقب صورة الدم ووظائف الكلى.
hydroxychloroquine|azithromycin|الاثنين بيطوّلوا QT، فبيزيد خطر التورساد.|تجنّبه إذا ممكن؛ وإذا لازم، افحص تخطيط القلب والبوتاسيوم والمغنيسيوم أول.
febuxostat|azathioprine|الفيبوكسوستات بيحصر زانثين أوكسيداز، وهو الإنزيم اللي بيعطّل الأزاثيوبرين، فبيصير تثبيط نخاع شديد.|ممنوع. إذا تنزيل اليوريك ضروري، لازم أخصائي مع تخفيض كبير لجرعة الأزاثيوبرين.
febuxostat|mercaptopurine|الفيبوكسوستات بيمنع تكسير المركابتوبيورين، فبيصير سمية نخاع مهددة للحياة.|ممنوع.
dapoxetine|sertraline|اثنين SSRI سوا بيعملوا خطر متلازمة سيروتونين.|ممنوع؛ استنى 14 يوم بعد إيقاف السيرترالين قبل الدابوكسيتين، و7 أيام بالعكس.
dapoxetine|fluoxetine|اثنين SSRI سوا بيعملوا متلازمة سيروتونين؛ والفلوكسيتين كمان بيرفع الدابوكسيتين (CYP2D6).|ممنوع؛ وعمر نصف الفلوكسيتين الطويل بده فاصل طويل (حوالي 5 أسابيع).
dapoxetine|tramadol|تأثير سيروتونيني إضافي، فبيصير متلازمة سيروتونين وتشنجات.|ممنوع.
dapoxetine|ketoconazole|تثبيط CYP3A4 القوي بيرفع الدابوكسيتين كثير، فبيصير إغماء وسمية سيروتونينية.|ممنوع.
dapoxetine|sildenafil|الاثنين ممكن يعملوا هبوط ضغط وضعي، فبتصير دوخة أو إغماء.|بحذر؛ ابدأ الدابوكسيتين 30 ملغ وتأكد إنه بيقعد أو بيتمدد إذا داخ.
memantine|amantadine|الاثنين حاصرات NMDA، فبتصير سمية عصبية إضافية (تشوش، هلوسات، ذهان).|تجنّب الجمع.
memantine|dextromethorphan|الديكستروميثورفان كمان بيحصر مستقبلات NMDA، فبتصير سمية إضافية.|تجنّبه؛ واختار دوا سعال ثاني.
rivastigmine|metoclopramide|الميتوكلوبراميد بيضيف أعراض خارج هرمية على تثبيط الكولين إستيراز، فبتصير رجفة وتيبس وسقوط.|لا تجمعهم؛ استعمل الدومبيريدون (بحذر من QT) أو مضاد استفراغ ثاني.
pioglitazone|gemfibrozil|الجيمفيبروزيل بيثبط CYP2C8، فمستوى البيوغليتازون بيتضاعف تقريباً، فبتصير وذمة وزيادة وزن وهبوط سكر مع الأدوية الثانية.|خلي البيوغليتازون 15 ملغ يومياً كحد أقصى.
aripiprazole|fluoxetine|الفلوكسيتين بيثبط CYP2D6، فمستوى الأريبيبرازول بيتضاعف تقريباً.|نصّ جرعة الأريبيبرازول.
risperidone|fluoxetine|الفلوكسيتين بيثبط CYP2D6، فبيرتفع مستوى الريسبيريدون الفعال، فبتزيد الأعراض خارج الهرمية وتأثير البرولاكتين.|استعمل الحد الأدنى من جرعة الريسبيريدون وراقب.
donepezil|bisoprolol|مثبط كولين إستيراز مع حاصر بيتا بيعملوا بطء قلب وإغماء إضافي.|افحص النبض قبل البدء وبعده؛ وبلّغ عن أي دوخة أو إغماء.
"""
