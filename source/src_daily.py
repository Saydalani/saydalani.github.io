# "Drug of the day": one light story per drug. Shown in this order, one per calendar day, then it starts again.
# h = headline, x = the story, t = a tip to remember.  English ## Arabic (Jordanian)
RAW = r"""
@metformin
h: It started with a flower ## أصله من زهرة
x: Metformin comes from the story of goat's rue, a plant used for centuries for "sweet urine". It tells the liver to stop pouring extra sugar into the blood, so it rarely causes low sugar on its own. ## قصة الميتفورمين بلشت من نبتة اسمها «المدرة المخزنية»، كانوا يستعملوها زمان لأعراض السكري. بيحكي للكبد: «خفف، في سكر كفاية بالدم»، عشان هيك لحاله نادراً ما يعمل هبوط سكر.
t: Take it with food and raise the dose slowly: the stomach gets used to it. ## خذه مع الأكل وزيد الجرعة شوي شوي، المعدة بتتعود عليه.
@penicillin-g
h: The dish that was left uncovered ## الصحن اللي انتسى مكشوف
x: In 1928 Fleming came back from holiday and found mould in a dish with a clear ring around it: the bacteria had died. Penicillin stops bacteria from building their wall, so they burst. ## سنة 1928 رجع فلمنغ من الإجازة ولقى عفن بصحن المختبر وحواليه دائرة فاضية: البكتيريا ماتت. البنسلين بيمنع البكتيريا تبني جدارها، فبتنفجر.
t: Always ask about penicillin allergy, and ask what exactly happened. ## دايماً اسأل عن حساسية البنسلين، واسأل شو صار بالضبط وقتها.
@aspirin
h: One tablet, two personalities ## حبة وحدة وشخصيتين
x: At a small dose aspirin keeps platelets from sticking for their whole life, about 7 to 10 days. At a large dose it fights pain and fever. Its ancestor came from willow bark. ## بالجرعة الصغيرة بيمنع الصفائح تلزق ببعض طول عمرها، حوالي 7–10 أيام. وبالجرعة الكبيرة بيخفف الألم والحرارة. وجده الأول طلع من لحا شجرة الصفصاف.
t: Not for children with a viral illness: risk of Reye's syndrome. ## ممنوع للأطفال مع التهاب فيروسي، خطر متلازمة راي.
@digoxin
h: From a pretty garden plant to the heart ## من وردة بالجنينة للقلب
x: Digoxin comes from foxglove. It makes the heartbeat stronger and slower, but the gap between the helpful dose and the toxic one is very small. ## الديجوكسين طالع من زهرة القمعية. بيخلي دقة القلب أقوى وأبطأ، بس الفرق بين الجرعة المفيدة والجرعة السامة صغير كثير.
t: Yellow vision, nausea or a very slow pulse: think digoxin toxicity. ## المريض بيشوف أصفر، أو معه غثيان أو نبض بطيء؟ فكّر بسمية الديجوكسين.
@warfarin
h: A medicine that began as rat poison ## بلش سم فيران وصار دوا
x: Cows that ate spoiled sweet clover bled for no clear reason, and the culprit led to warfarin. It was sold first as rat poison, then became one of the best known blood thinners. ## بقرات أكلت برسيم خربان وصارت تنزف بدون سبب، ومن هون وصلوا للوارفارين. انباع أول إشي كسم فيران، وبعدين صار من أشهر المميعات.
t: Keep green vegetables steady from week to week, not zero. ## خلي كمية الخضرة ثابتة كل أسبوع، مش صفر.
@nitroglycerin
h: Explosive outside, gentle inside ## متفجر برا وحنون جوا
x: The same material used in dynamite relaxes the vessels and relieves angina in minutes. Alfred Nobel himself was prescribed it late in life. ## نفس مادة الديناميت بترخي الأوعية وبتخفف الذبحة خلال دقايق. وألفرد نوبل نفسه وصفوله إياها بآخر عمره.
t: Keep the tablets in their original glass bottle, and sit down before taking one. ## خلي الحبوب بقنينتها الزجاج الأصلية، واقعد قبل ما تحطها تحت لسانك.
@insulin-regular
h: The boy who opened the door ## الولد اللي فتح الباب
x: In January 1922 Leonard Thompson, 14, became the first person treated with insulin. Before it, type 1 diabetes was close to a death sentence. ## بكانون الثاني 1922 صار ليونارد تومبسون، وعمره 14 سنة، أول مريض ياخذ إنسولين. قبله كان السكري نوع 1 تقريباً حكم بالموت.
t: Regular insulin is the one given IV. Always double check the units. ## الإنسولين العادي هو اللي بينعطى وريدي. وتأكد من الوحدات مرتين.
@salbutamol
h: The blue inhaler, the fast friend ## البخاخ الأزرق، الصاحب السريع
x: It presses the β2 button in the airways and they open within minutes. A little of it reaches the heart, which is why hands may shake and the pulse may race. ## بيكبس على زر β2 بالقصبات فبتفتح خلال دقايق. وشوي منه بيوصل للقلب، عشان هيك ممكن ترجف الإيد ويسرع النبض.
t: Needing it more than twice a week means the asthma is not controlled. ## إذا بتحتاجه أكثر من مرتين بالأسبوع، يعني الربو مش مضبوط.
@furosemide
h: Six hours, that is the secret of its name ## سر الاسم: ست ساعات
x: Lasix is said to come from "lasts six" hours. It works in the loop of Henle and pushes out salt, and water follows. ## بيقولوا إن اسم Lasix جاي من «lasts six»، يعني بيضل 6 ساعات. بيشتغل بعروة هنلي وبيطلّع الملح، والمي بتلحقه.
t: Give the second dose in the early afternoon, so the patient can sleep. ## الجرعة الثانية بعد الظهر بكير، عشان المريض ينام.
@acetylcysteine
h: The smell of rotten eggs that saves the liver ## ريحة بيض خربان بتنقذ الكبد
x: Paracetamol overdose empties the liver's shield, glutathione. Acetylcysteine refills it. It smells bad because it contains sulfur. ## جرعة البارسيتامول الزايدة بتخلّص درع الكبد، الغلوتاثيون. الأسيتيل سيستئين بيعبّيه من جديد. وريحته من الكبريت اللي فيه.
t: Best within 8 hours of the overdose, but still useful later. ## الأفضل خلال 8 ساعات من التسمم، بس بيضل مفيد بعدها.
@paracetamol
h: Gentle, until the total adds up ## لطيف، لحد ما تجمع الحبوب
x: It lowers pain and fever and is kind to the stomach. The trap is that it hides inside many cold products, so people take it twice without knowing. ## بيخفف الألم والحرارة وما بيزعّل المعدة. المشكلة إنه متخبي بكثير من أدوية الرشح، فالواحد بياخذه مرتين وهو مش داري.
t: Count everything: no more than 4 g a day for a healthy adult. ## احسب الكل: مش أكثر من 4 غرام باليوم للبالغ السليم.
@omeprazole
h: The pump's off switch ## مفتاح إطفاء المضخة
x: Stomach acid comes out of tiny pumps. Omeprazole locks the pump that is working, so it needs food to wake the pumps up. ## حمض المعدة بيطلع من مضخات صغيرة. الأوميبرازول بيقفل المضخة وهي شغالة، فلازم الأكل يصحّيهم.
t: 30 to 60 minutes before breakfast, not after it. ## قبل الفطور بنص ساعة لساعة، مش بعده.
@amoxicillin
h: The pink bottle everyone remembers ## القنينة الزهرية اللي كلنا بنتذكرها
x: A broad-spectrum cousin of penicillin that is well absorbed with or without food. It is the first choice for many ear and chest infections in children. ## ابن عم البنسلين، بس بيغطي بكتيريا أكثر وبينمتص منيح مع الأكل أو بدونه. وهو أول خيار لكثير من التهابات الأذن والصدر عند الأطفال.
t: Shake the bottle, measure with the syringe, and throw the rest away when the course ends. ## خض القنينة، قيس بالسرنجة، وارمي الباقي لما يخلص الكورس.
@atropine
h: "Beautiful lady" and wide pupils ## «السيدة الجميلة» والبؤبؤ الواسع
x: It comes from belladonna. Women once used the plant to widen their pupils and look prettier. In the ward it speeds up a slow heart and dries secretions. ## طالع من نبتة البيلادونا. زمان كانوا النساء يستعملوها ليوسع بؤبؤ العين ويطلعوا أحلى. وبالقسم بيسرّع القلب البطيء وبينشّف الإفرازات.
t: Also the first antidote in organophosphate poisoning, sometimes in very large doses. ## وهو كمان أول ترياق لتسمم المبيدات الفسفورية، وأحياناً بجرعات كبيرة كثير.
@heparin
h: Named after the liver ## اسمه من الكبد
x: It was found in dog liver in 1916, and hepar means liver in Greek. It boosts the body's own anticoagulant, antithrombin, and works at once when given IV. ## اكتشفوه بكبد كلب سنة 1916، وhepar باليوناني يعني كبد. بيقوّي مضاد التخثر الطبيعي بالجسم، وبيشتغل فوراً بالوريد.
t: Platelets falling after day 5? Think of HIT and stop it. ## الصفائح نزلت بعد اليوم الخامس؟ فكّر بـ HIT ووقّفه.
@botulinum-toxin
h: The strongest poison, in the smallest dose ## أقوى سم، بأصغر جرعة
x: It is one of the most poisonous substances known. In tiny units it relaxes a tight muscle, calms the bladder, and yes, smooths wrinkles. ## من أقوى السموم المعروفة. وبوحدات صغيرة كثير بيرخي العضلة المشدودة، وبيهدّي المثانة، وآه، بيخفف التجاعيد.
t: Units of Botox and Dysport are not the same. ## وحدات Botox مش متل وحدات Dysport.
@sildenafil
h: A heart drug that surprised everyone ## دوا للقلب فاجأ الكل
x: It was being tested for angina and did little for it, but the men in the study reported another effect. Today it also treats pulmonary hypertension. ## كانوا يجربوه للذبحة وما نفع كثير، بس الرجال بالدراسة حكوا عن مفعول ثاني. واليوم كمان بيعالج ضغط الرئة.
t: Never with nitrates: blood pressure can collapse. ## ممنوع مع النترات، الضغط ممكن ينهار.
@captopril
h: A gift from a viper ## هدية من أفعى
x: Workers bitten by a Brazilian viper had their blood pressure drop. Its venom led to captopril, the first ACE inhibitor tablet. ## العمال اللي كانت تقرصهم أفعى برازيلية كان ينزل ضغطهم. ومن سمها طلعت فكرة الكابتوبريل، أول حبة من مثبطات ACE.
t: A dry cough that will not go away is a known effect of the whole family. ## السعلة الناشفة اللي ما بتروح من الآثار المعروفة لكل العيلة.
@propranolol
h: Calm for the heart, and for the stage ## هدوء للقلب وللمسرح
x: It blocks β1 in the heart and β2 in the lungs. Musicians use it for shaking hands before a concert. James Black won a Nobel Prize for work that included it. ## بيسكّر β1 بالقلب و β2 بالرئة. والموسيقيين بيستعملوه لرجفة الإيد قبل الحفلة. وجيمس بلاك أخذ نوبل على شغل منه هالدوا.
t: Because it blocks β2, it is not for asthma. ## لأنه بيسكّر β2، ممنوع مع الربو.
@bisoprolol
h: It knows its way to the heart ## بيعرف طريقه للقلب
x: It prefers β1, the receptor of the heart, over β2 in the lungs. The heart beats slower and rests longer between beats. ## بيفضّل مستقبل β1 تبع القلب على β2 تبع الرئة. فالقلب بيدق أهدا وبيرتاح أكثر بين الدقات.
t: Do not stop it suddenly: the heart rebounds. ## لا توقفه فجأة، القلب بيرجع أقوى من قبل.
@amlodipine
h: Slow, steady, once a day ## على مهله، مرة باليوم
x: It relaxes the arteries by keeping calcium out of their muscle. It stays in the body for a long time, so one missed tablet is not a disaster. ## بيرخي الشرايين لأنه بيمنع الكالسيوم يفوت على عضلتها. وبيضل بالجسم وقت طويل، فإذا نسيت حبة مش كارثة.
t: Swollen ankles come from the drug, not from salt: a diuretic will not fix them. ## تورم الكاحل من الدوا نفسه مش من الملح، والمدر ما بيحله.
@atorvastatin
h: The discovery that began in mould ## اكتشاف بلش من العفن
x: Akira Endo tested thousands of moulds until he found the first statin. This family slows the liver's cholesterol factory. ## الياباني أكيرا إندو فحص آلاف أنواع العفن لحد ما لقى أول ستاتين. وهالعيلة بتبطّئ مصنع الكوليسترول بالكبد.
t: It can be taken at any time of day. New muscle pain deserves a question. ## بينوخذ بأي وقت باليوم. وألم العضل الجديد بيستاهل سؤال.
@levothyroxine
h: The tablet that likes to be alone ## الحبة اللي بتحب تكون لحالها
x: It is the same hormone your thyroid makes. Coffee, calcium and iron hold it back in the gut, so it wants an empty stomach. ## هو نفس الهرمون اللي بتعمله الغدة. والقهوة والكالسيوم والحديد بيمسكوه بالأمعاء، عشان هيك بده معدة فاضية.
t: 30 to 60 minutes before breakfast, and calcium or iron 4 hours away. ## قبل الفطور بنص ساعة لساعة، والكالسيوم والحديد بعيد عنه 4 ساعات.
@vancomycin
h: Mississippi mud ## «طين المسيسيبي»
x: The first batches were brown, so doctors called it Mississippi mud. It came from a soil sample from Borneo and still guards us against MRSA. ## أول دفعات كان لونها بني، فالأطباء سمّوها «طين المسيسيبي». طلع من عينة تربة من جزيرة بورنيو، ولسا بيحمينا من MRSA.
t: Slow infusion: red face and itching mean it went in too fast. ## التسريب ببطء: احمرار الوجه والحكة يعني نزل بسرعة.
@azithromycin
h: Made in Zagreb ## صناعة زغرب
x: It was discovered in 1980 in Croatia. It loves to stay inside the tissues, so a short course keeps working after the last tablet. ## اكتشفوه سنة 1980 بكرواتيا. بيحب يضل جوا الأنسجة، فالكورس القصير بيضل يشتغل بعد آخر حبة.
t: Ask about QT and other medicines that prolong it. ## اسأل عن QT وعن الأدوية الثانية اللي بتطوّله.
@metronidazole
h: It dislikes places with oxygen ## ما بيحب الأكسجين
x: It wakes up only inside germs that live without oxygen, then breaks their DNA. That is why it is the star of dental and abdominal infections. ## ما بيتنشط إلا جوا الجراثيم اللي بتعيش بدون أكسجين، وبعدها بيكسر الـ DNA تبعها. عشان هيك هو نجم التهابات الأسنان والبطن.
t: Metallic taste is normal. No alcohol during the course. ## الطعم المعدني عادي. وممنوع الكحول خلال الكورس.
@acyclovir
h: It works only where the virus is ## ما بيشتغل إلا عند الفيروس
x: The herpes virus itself switches acyclovir on, so healthy cells are mostly left alone. Gertrude Elion's team was behind this clever idea. ## فيروس الهربس نفسه هو اللي بيشغّل الأسيكلوفير، فالخلايا السليمة بترتاح. وورا هالفكرة الذكية فريق جيرترود إليون.
t: The earlier the better, and give plenty of fluids with the IV form. ## كل ما كان أبكر أحسن، ومع الوريدي أعطِ سوائل كثير.
@naloxone
h: Back from the edge in two minutes ## بيرجّعهم بدقيقتين
x: It pushes the opioid off its receptor, and a patient who had stopped breathing may open their eyes. But it leaves the body before many opioids do. ## بيزيح الأفيون عن مستقبله، والمريض اللي وقف تنفسه ممكن يفتح عيونه. بس بيطلع من الجسم قبل كثير من الأفيونات.
t: Keep watching: sleepiness may return and need another dose. ## ضل راقب: النعاس ممكن يرجع ويحتاج جرعة ثانية.
@adrenaline
h: The most important minute ## أهم دقيقة
x: In anaphylaxis it does everything at once: raises blood pressure, opens the airways and calms the swelling. Nothing replaces it. ## بالصدمة التحسسية بيعمل كل إشي مع بعض: بيرفع الضغط وبيفتح القصبات وبيخفف التورم. وما في إشي بيحل محله.
t: Outer thigh, into the muscle, without waiting for the antihistamine. ## بعضلة الفخذ من برا، ولا تستنى مضاد الهيستامين.
@morphine
h: Named after the god of dreams ## على اسم إله الأحلام
x: It was isolated from opium around 1804 and named after Morpheus. It changes how pain is carried and how it is felt. ## انعزل من الأفيون حوالي 1804 وسمّوه على اسم مورفيوس إله الأحلام. بيغيّر كيف الألم بينتقل وكيف المريض بيحس فيه.
t: Start a laxative on day one: constipation does not wear off. ## ابدأ ملين من أول يوم، الإمساك ما بيروح لحاله.
@propofol
h: Milk of amnesia ## «حليب النسيان»
x: It is white because the drug is dissolved in an emulsion of soybean oil and egg. The patient sleeps in about half a minute and wakes clear-headed. ## لونه أبيض لأنه ذايب بمستحلب زيت الصويا والبيض. المريض بينام بحوالي نص دقيقة وبيصحى صافي.
t: Count its fat as calories in ICU, and change the line on time. ## بالعناية احسب دهونه مع السعرات، وغيّر الخط بوقته.
@ketamine
h: Asleep with open eyes ## نايم وعيونه مفتوحة
x: It separates the mind from the body: the patient feels no pain, keeps breathing, and blood pressure usually holds. ## بيفصل العقل عن الجسم: المريض ما بيحس بالألم، وبيضل يتنفس، والضغط غالباً بيضل ثابت.
t: Vivid dreams on waking are common. A quiet room helps. ## الأحلام الغريبة عند الصحيان عادية، والغرفة الهادية بتساعد.
@sugammadex
h: A cage for a molecule ## قفص لجزيء
x: It is a ring of sugar that swallows rocuronium whole, and muscle strength returns within minutes. Its name hints at sugar and gamma. ## هو حلقة من السكر بتبلع الروكورونيوم كامل، فبترجع قوة العضلات خلال دقايق.
t: Tell women on the pill to use another method for 7 days. ## احكي للي بتاخذ حبوب منع الحمل تستعمل وسيلة ثانية 7 أيام.
@tranexamic-acid
h: The clot's bodyguard ## حارس الجلطة المفيدة
x: Utako and Shosuke Okamoto in Japan looked for something to save mothers from bleeding after birth. It keeps a good clot from dissolving too soon. ## اليابانية أوتاكو أوكاموتو وزوجها دوّروا على إشي ينقذ الأمهات من نزيف الولادة. بيمنع الجلطة المفيدة تذوب بكير.
t: In trauma and birth bleeding, the first 3 hours matter. ## بنزيف الحوادث والولادة، أول 3 ساعات هم المهمين.
@oxytocin
h: The hormone of quick birth ## هرمون الولادة السريعة
x: Its name means quick birth in Greek. It is the first choice to prevent bleeding after delivery, because it squeezes the uterus closed. ## معنى اسمه باليوناني «ولادة سريعة». وهو أول خيار لمنع النزيف بعد الولادة، لأنه بيشد الرحم.
t: High-alert drug: never as a fast IV push. ## دوا عالي الخطورة، ممنوع دفعة وريدية سريعة.
@magnesium-sulfate
h: The mineral that quiets the storm ## معدن بيهدّي العاصفة
x: It prevents and treats the seizures of eclampsia, calms some arrhythmias, and helps in severe asthma. ## بيمنع وبيعالج تشنجات تسمم الحمل، وبيهدّي بعض اضطرابات النظم، وبيساعد بالربو الشديد.
t: Knee reflex gone? Stop it. The antidote is calcium gluconate. ## راح منعكس الركبة؟ وقّفه. والترياق غلوكونات الكالسيوم.
@ondansetron
h: It closes the vomiting gate ## بيسكّر بوابة الاستفراغ
x: Chemotherapy releases serotonin in the gut and the brain gets the message to vomit. Ondansetron cuts the line at 5-HT3. ## الكيماوي بيطلّع سيروتونين بالأمعاء والدماغ بتوصله رسالة «استفرغ». الأوندانسيترون بيقطع الخط عند 5-HT3.
t: Constipation and headache are common. Watch QT. ## الإمساك والصداع شائعين. وانتبه لـ QT.
@colchicine
h: Old as the pharaohs, sharp as a knife ## قديم متل الفراعنة
x: From autumn crocus, a plant known for thousands of years. It stops white cells from running to the inflamed joint in gout. ## من زهرة اللحلاح، نبتة معروفة من آلاف السنين. بيمنع كريات الدم البيض تركض على المفصل الملتهب بالنقرس.
t: Low dose is enough. Diarrhoea is an early sign that it is too much. ## الجرعة القليلة بتكفي. والإسهال أول علامة إنها زادت.
@allopurinol
h: Prevention, not first aid ## وقاية مش إسعاف
x: It lowers uric acid by blocking xanthine oxidase. It works for tomorrow's attack, not today's. ## بينزّل حمض البول لأنه بيثبط إنزيم أكسيداز الزانثين. بيشتغل لنوبة بكرا، مش لنوبة اليوم.
t: Any skin rash: stop and see the doctor. ## أي طفح جلدي: وقّفه وراجع الطبيب.
@methotrexate
h: Once a week. Really, once a week ## مرة بالأسبوع. عن جد، بالأسبوع
x: In arthritis and psoriasis it calms the immune system with a small weekly dose. Taking it daily by mistake can be deadly. ## بالروماتيزم والصدفية بيهدّي المناعة بجرعة صغيرة كل أسبوع. وإذا انوخذ كل يوم بالغلط ممكن يكون قاتل.
t: Write the day of the week on the box, and give folic acid on another day. ## اكتب اليوم على العلبة، وأعطِ حمض الفوليك بيوم ثاني.
@ciprofloxacin
h: Strong, but it does not like milk ## قوي بس ما بيحب الحليب
x: It stops the bacterial enzyme that unwinds DNA. Milk, calcium and antacids tie it up in the gut before it is absorbed. ## بيوقف الإنزيم اللي بيفك DNA البكتيريا. والحليب والكالسيوم ومضادات الحموضة بيمسكوه بالأمعاء قبل ما ينمتص.
t: Pain in the heel tendon means stop. ## ألم وتر الكعب يعني وقّف الدوا.
@ceftriaxone
h: One needle a day ## إبرة وحدة باليوم
x: A third-generation cephalosporin with a long half-life, so most patients need it once daily. It leaves partly through bile, partly through urine. ## سيفالوسبورين جيل ثالث وعمره بالجسم طويل، فأغلب المرضى بيكفيهم مرة باليوم. وبيطلع شوي مع الصفرا وشوي مع البول.
t: Never with calcium in the same line, especially in newborns. ## ممنوع مع الكالسيوم بنفس الخط، خاصة عند المواليد.
@fluconazole
h: One capsule for one problem ## كبسولة وحدة لمشكلة وحدة
x: For vaginal yeast infection a single 150 mg capsule is often enough, because it stays in the tissues for days. ## لفطريات المهبل كبسولة وحدة 150 ملغ غالباً بتكفي، لأنها بتضل بالأنسجة أيام.
t: Check warfarin: INR can climb. ## انتبه للوارفارين، ممكن يرتفع INR.
@ivermectin
h: A Nobel from the soil ## نوبل من التراب
x: The microbe behind it was found in soil near a golf course in Japan. It changed the lives of millions threatened by river blindness. ## الميكروب اللي ورا هالدوا لقوه بتربة قريبة من ملعب غولف باليابان. وغيّر حياة ملايين كان مهددهم عمى الأنهار.
t: For scabies the dose is repeated after 1 to 2 weeks, and the whole house is treated. ## بالجرب بتتكرر الجرعة بعد أسبوع لأسبوعين، وبتتعالج كل العيلة.
@spironolactone
h: It throws out water and keeps potassium ## بيطلّع المي وبيخلي البوتاسيوم
x: It blocks aldosterone. In heart failure this small tablet helps patients live longer, not only lose fluid. ## بيسكّر على الألدوستيرون. وبفشل القلب هالحبة الصغيرة بتطوّل عمر المريض، مش بس بتشيل السوائل.
t: Check potassium, especially with an ACE inhibitor or ARB. ## افحص البوتاسيوم، خاصة مع مثبط ACE أو ARB.
@clopidogrel
h: It needs the liver to wake it up ## بده الكبد يصحّيه
x: It is a sleeping drug: CYP2C19 turns it on, then it keeps platelets apart after a stent. ## هو دوا نايم: إنزيم CYP2C19 بيصحّيه، وبعدها بيمنع الصفائح تتجمع بعد الشبكة.
t: Never stop it early after a stent without asking the cardiologist. ## بعد الشبكة لا توقفه بكير بدون ما تسأل طبيب القلب.
@enoxaparin
h: The injection patients can give themselves ## الإبرة اللي بيعطيها المريض لحاله
x: A shorter heparin with a more predictable effect, so routine blood tests are usually not needed. ## هيبارين أقصر ومفعوله متوقع أكثر، فغالباً ما بيحتاج فحوصات دم روتينية.
t: Do not push out the air bubble, and do not rub after. ## لا تطلّع فقاعة الهوا، ولا تفرك المكان بعدها.
@prednisolone
h: A copy of your morning hormone ## نسخة من هرمون الصبح
x: The body makes cortisol early in the morning. Taking prednisolone at breakfast follows the same rhythm and helps sleep. ## الجسم بيعمل الكورتيزول الصبح بكير. لما تاخذ البريدنيزولون مع الفطور بتمشي مع نفس الإيقاع، وبتنام أحسن.
t: After weeks of use, lower it step by step. ## بعد أسابيع استعمال، نزّله درجة درجة.
@dexamethasone
h: Cheap, old, and a hero of the pandemic ## رخيص وقديم وبطل الجائحة
x: In 2020 a large trial showed that it saved lives in severe COVID-19. It is around 25 times stronger than cortisol. ## سنة 2020 طلعت دراسة كبيرة إنه أنقذ حياة مرضى كورونا الشديدة. وهو أقوى من الكورتيزول حوالي 25 مرة.
t: It raises sugar: tell patients with diabetes. ## بيرفع السكر، احكي لمرضى السكري.
@valproate
h: Discovered while it was "just the solvent" ## كان بس المذيب
x: Chemists used valproic acid to dissolve other drugs, and everything they tested seemed to stop seizures. The solvent was the medicine. ## كانوا يذوّبوا فيه أدوية ثانية، وكل إشي يجربوه يوقف التشنج. طلع المذيب هو الدوا.
t: Avoid it in girls and women who may become pregnant. ## تجنّبه للبنات والنساء اللي ممكن يحملوا.
@levetiracetam
h: Few arguments with other drugs ## ما بيتخانق مع باقي الأدوية
x: It works on a protein called SV2A and hardly touches liver enzymes, so interactions are few. ## بيشتغل على بروتين اسمه SV2A وتقريباً ما بيلمس إنزيمات الكبد، فتداخلاته قليلة.
t: Ask the family about mood: irritability is common. ## اسأل الأهل عن المزاج، العصبية شائعة معه.
@fluoxetine
h: The one that stays longest ## أطول واحد بيضل
x: It and its active form stay in the body for weeks. Missing a day matters less, but so does waiting before switching. ## هو ومستقلبه بيضلوا بالجسم أسابيع. إذا نسيت يوم مش مشكلة كبيرة، بس لازم تستنى قبل ما تبدّل لدوا ثاني.
t: Mood takes 2 to 4 weeks to improve. Say it on day one. ## المزاج بده 2–4 أسابيع ليتحسن. احكيها من أول يوم.
@montelukast
h: It turns down the volume of allergy ## بيوطّي صوت الحساسية
x: It blocks leukotrienes, the messengers that narrow the airways. One tablet in the evening, for prevention. ## بيسكّر على اللوكوترينات، الرسائل اللي بتضيّق القصبات. حبة بالمسا، للوقاية.
t: Watch for nightmares or mood change, and stop if they appear. ## انتبه للكوابيس أو تغير المزاج، ووقّفه إذا ظهروا.
@loratadine
h: Allergy relief with eyes open ## راحة من الحساسية وعيونك مفتوحة
x: It hardly enters the brain, so it blocks histamine with little sleepiness. That is the difference between the second and first generation. ## تقريباً ما بيفوت على الدماغ، فبيسكّر على الهيستامين بدون نعاس كثير. وهاد الفرق بين الجيل الثاني والأول.
t: Once a day is enough. ## مرة باليوم بتكفي.
@chlorpheniramine
h: The old one that makes you sleepy ## القديم اللي بيجيب النوم
x: A first-generation antihistamine: it reaches the brain, so it dries the nose and closes the eyes. ## مضاد هيستامين جيل أول: بيوصل للدماغ، فبينشّف الأنف وبيسكّر العيون.
t: No driving after it, and avoid it in older adults. ## لا تسوق بعده، وتجنّبه لكبار السن.
@ibuprofen
h: Tested on a headache ## انجرّب على صداع
x: Stewart Adams, who helped discover it, tried it on his own headache before a speech, and it worked. It lowers prostaglandins everywhere, the stomach's included. ## ستيوارت آدمز، من اللي اكتشفوه، جرّبه على صداعه قبل ما يلقي كلمة، ونفع. بينزّل البروستاغلاندين بكل مكان، حتى بالمعدة.
t: After food, and not with kidney disease or late pregnancy. ## بعد الأكل، ومش مع أمراض الكلى ولا آخر الحمل.
@tamsulosin
h: It opens the narrow road ## بيفتح الطريق الضيق
x: It relaxes the muscle of the prostate and bladder neck, so urine flows better within days. It does not shrink the prostate. ## بيرخي عضلة البروستات وعنق المثانة، فالبول بينزل أحسن خلال أيام. بس ما بيصغّر البروستات.
t: Tell the eye surgeon before cataract surgery. ## احكي لجراح العيون قبل عملية المي البيضا.
@lithium
h: It was once in a soft drink ## كان زمان بمشروب غازي
x: The first 7UP contained lithium. Today it is still one of the best mood stabilisers, with a narrow safe level. ## أول نسخة من 7UP كان فيها ليثيوم. واليوم لسا من أفضل مثبتات المزاج، بس مستواه الآمن ضيق.
t: Heat, vomiting or NSAIDs can raise it to a toxic level. ## الشوب والاستفراغ ومضادات الالتهاب ممكن يرفعوه لمستوى سام.
@ferrous-sulfate
h: Black stools, good news ## براز أسود، وخبر منيح
x: Iron builds haemoglobin. Dark stools only mean that some of it passed through. ## الحديد بيبني الهيموغلوبين. والبراز الغامق بس معناه إن جزء منه مرق بدون ما ينمتص.
t: Orange juice helps, tea holds it back. ## عصير البرتقال بيساعده، والشاي بيمسكه.
@folic-acid
h: The vitamin that comes before the baby ## الفيتامين اللي بييجي قبل البيبي
x: The baby's spine closes in the first four weeks, often before the mother knows she is pregnant. ## ظهر الجنين بيسكّر بأول 4 أسابيع، وغالباً قبل ما الأم تعرف إنها حامل.
t: 400 mcg daily, starting before pregnancy. ## 400 مكغ يومياً، والبداية قبل الحمل.
@vitamin-b12
h: The red vitamin ## الفيتامين الأحمر
x: It is red because there is cobalt in its heart. The stomach must make a helper for it to be absorbed. ## لونه أحمر لأن بقلبه ذرة كوبالت. والمعدة لازم تعمله مساعد عشان ينمتص.
t: Long use of metformin or acid reducers can lower it. ## الميتفورمين وأدوية الحموضة لفترة طويلة ممكن تنزّله.
@cisplatin
h: Discovered by an electrode ## اكتشفه قطب كهربا
x: Rosenberg was testing electricity on bacteria when they stopped dividing. The platinum of the electrode was the reason. ## روزنبرغ كان بيجرّب الكهربا على البكتيريا، فوقفت تنقسم. والسبب طلع البلاتين اللي بالقطب.
t: Plenty of fluids before and after, for the kidneys. ## سوائل كثير قبله وبعده، عشان الكلى.
@neostigmine
h: It lets the message last longer ## بيخلي الرسالة تضل أطول
x: It blocks the enzyme that breaks acetylcholine, so the weak muscle gets a longer signal. ## بيمنع الإنزيم اللي بيكسر الأستيل كولين، فالعضلة الضعيفة بتوصلها الإشارة وقت أطول.
t: Give it with atropine or glycopyrrolate, or the heart slows down. ## أعطيه مع الأتروبين، وإلا القلب بيبطّئ.
@suxamethonium
h: Sixty seconds ## ستين ثانية
x: It relaxes every muscle in about a minute and leaves in minutes. It is the classic choice for a fast airway. ## بيرخي كل العضلات بحوالي دقيقة وبيروح بدقايق. وهو الخيار الكلاسيكي للتنبيب السريع.
t: Not with burns after the first day, or with high potassium. ## ممنوع بالحروق بعد أول يوم، ولا مع بوتاسيوم عالي.
@mannitol
h: A sugar that pulls water ## سكر بيسحب المي
x: It stays in the blood and draws water out of a swollen brain. In the cold it forms crystals inside the bag. ## بيضل بالدم وبيسحب المي من الدماغ المتورم. وبالبرد بيعمل بلورات جوا الكيس.
t: Crystals? Warm the bag, let it cool, and use a filter. ## في بلورات؟ دفّي الكيس، خليه يبرد، واستعمل فلتر.
@dapagliflozin
h: It lets sugar leave with the urine ## بيخلي السكر يطلع مع البول
x: It closes the kidney's door for returning sugar. Then came the surprise: it protects the heart and kidneys too. ## بيسكّر باب الكلية اللي بيرجّع السكر. وبعدين طلعت المفاجأة: بيحمي القلب والكلى كمان.
t: Vomiting or fasting? Pause it: risk of ketoacidosis. ## استفراغ أو صيام طويل؟ وقّفه مؤقتاً، خطر الحماض الكيتوني.
@lactulose
h: A sugar the body does not want ## سكر الجسم ما بده إياه
x: We cannot digest it, so it travels to the colon, brings water and softens the stool. In liver disease it also traps ammonia. ## ما بنقدر نهضمه، فبيوصل للقولون وبيجيب معه مي وبيليّن البراز. وبأمراض الكبد كمان بيمسك الأمونيا.
t: It needs one to three days. Do not double the dose on the first evening. ## بده يوم لثلاث أيام. لا تضاعف الجرعة من أول ليلة.
"""


def daily(ids):
    out, cur = [], None
    for l in RAW.strip().split('\n'):
        if l.startswith('@'):
            cur = {'id': l[1:].strip()}; out.append(cur); continue
        k, v = l[0], l[2:].strip()
        en, ar = [x.strip() for x in v.split(' ## ')]
        cur[k] = [en, ar]
    bad = [c['id'] for c in out if c['id'] not in ids or set(c) != {'id', 'h', 'x', 't'}]
    assert not bad, bad
    assert len({c['id'] for c in out}) == len(out)
    return out
