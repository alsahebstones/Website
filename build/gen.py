"""Builds the three language home pages into ../public. Run: python3 build/gen.py"""
import json, pathlib, html

ROOT = pathlib.Path(__file__).resolve().parent.parent / "public"
SITE = "https://alsahebstones.com"
PHONE_DISPLAY = "02-2226067"
PHONE_TEL = "+97022226067"

I = {  # inline stroke icons
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
 "quote": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/></svg>',
 "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>',
 "cnc": '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="M6 40h36M10 40V22h28v18M10 22c0-6 6-10 14-10s14 4 14 10"/><path d="M18 40V30a6 6 0 0 1 12 0v10"/></svg>',
 "cut": '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="M8 16l16-8 16 8-16 8z"/><path d="M8 16v16l16 8 16-8V16M24 24v16"/></svg>',
 "ship": '<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path d="M4 32h40l-5 8H9z"/><path d="M10 32V20h12v12M22 32V14h14v18"/></svg>',
}

L = {
 "ar": dict(dir="rtl", path="/", hl="ar",
  title="حجر فلسطيني من الخليل | الصاحب للحجر والرخام — كورنيش ونحت سي إن سي",
  desc="مصنع حجر فلسطيني طبيعي في الخليل: حجر خليلي بتشطيبات مسمسم وطبزة وطلطيش وموطبة، كورنيش ونعلات شبابيك وأعمدة بالسي إن سي، قص حسب المقاس للمقاولين والتجار والتصدير.",
  brand="الصاحب للحجر والرخام", nav=[("#services","خدماتنا"),("#stone","الحجر"),("#finishes","التشطيبات"),("#faq","أسئلة"),("#contact","تواصل")],
  call="اتصل بنا", kicker="مصنع حجر فلسطيني · الخليل",
  h1="حجر فلسطيني أصلي، مقصوص ومنحوت حسب مخططك",
  intro="شركة الصاحب التميمي الصناعية التجارية. منقص ومنشطّب الحجر الفلسطيني الخليلي، ومننحت الكورنيش والأعمدة ونعلات الشبابيك بماكينات السي إن سي، للمقاولين والتجار والمشاريع داخل البلاد وللتصدير.",
  cta1="اطلب عرض سعر", trust=["من المصنع مباشرة، بدون وسطاء","نحت بالسي إن سي حسب الرسمة","حجرنا وصل لمشاريع بأمريكا"],
  s_eyebrow="شو منعمل", s_h="ثلاث خدمات، من مصنع واحد", s_p="من الكتلة الخام لحد القطعة الجاهزة للتركيب.",
  services=[("cnc","الكورنيش والقطع المنحوتة","قطع جاهزة للتركيب بتوفّر على المقاول وقت وعمال بالموقع.",["كورنيش وكوبينغ لراس الجدران","نعلات شبابيك وأطراف أبواب","أعمدة وتيجان ودرابزين","نسخ تفاصيل قديمة للترميم"]),
            ("cut","حجر تلبيس حسب المقاس","حجر خليلي بكل التشطيبات، مقصوص على مقاسات مشروعك.",["واجهات فلل وعمارات","أرضيات ودرج","أسوار وجدران استنادية","سماكات حسب الطلب"]),
            ("ship","توريد وتصدير","توريد للمقاولين والتجار، وتجهيز شحنات للتصدير.",["تغليف على مشاطيح","توصيل للموقع","تجهيز للشحن البحري","عينات قبل الطلب"])],
  st_eyebrow="الحجر", st_h="أنواع الحجر", st_p="حجر جيري طبيعي من محاجر منطقة الخليل. الألوان بتختلف حسب الدفعة، اسألنا عن المتوفر هلأ.",
  stones=[("حجر خليلي أبيض","#EDE3CF","للواجهات، لون فاتح ثابت"),("حجر أصفر ذهبي","#D9C29A","دافئ ومناسب للفلل"),("حجر بيج ووردي","#E3C9B8","للواجهات والأقواس"),("حجر للأرضيات والدرج","#CFC8BA","أملس ومجلّى")],
  f_eyebrow="التشطيبات", f_h="تشطيبات الحجر الخليلي", f_p="بأسمائها اللي بيعرفها كل مقاول.",
  fins=[("dots","مسمسم","نقر ناعم منتظم"),("rock","طبزة","ضرب يدوي بارز"),("lines","طلطيش","خطوط خشنة متوازية"),("bush","موطبة","نقر صغير على كل السطح"),("split","مفجّر","وجه طبيعي مكسور"),("smooth","أملس ومجلّى","للأرضيات والدرج"),("antique","معتّق","مظهر قديم"),("dots","حسب الطلب","ابعتلنا عينة ومنطابقها")],
  p_eyebrow="طريقة الشغل", p_h="من المصنع لموقعك",
  steps=[("ابعتلنا الطلب","نوع الحجر والكمية والمقاسات أو الرسمة."),("عرض سعر وعينة","منرد بعرض سعر، ومنجهز عينة إذا بدك."),("التصنيع","نشر وقص وتشطيب ونحت بالسي إن سي."),("التغليف والتوصيل","على مشاطيح، للموقع أو للتصدير.")],
  q_eyebrow="أسئلة متكررة", q_h="أسئلة عن الحجر الفلسطيني",
  faq=[("شو هو الحجر الفلسطيني الخليلي؟","الحجر الفلسطيني حجر جيري طبيعي، وأشهره الحجر الخليلي، وهو بينقطع من محاجر منطقة الخليل، معروف بلونه الفاتح وصلابته، وبيستخدم للواجهات والأرضيات والدرج. بالعبري اسمه אבן חברון، وكثير منه بينباع باسم حجر القدس."),
       ("شو الفرق بين المسمسم والطبزة والطلطيش؟","المسمسم سطح فيه نقر ناعم ومنتظم. الطبزة ضرب يدوي بيعطي وجه بارز ومنحوت. الطلطيش خطوط خشنة متوازية على السطح. كل تشطيب بيعطي الواجهة طابع مختلف."),
       ("بتقصّوا الحجر حسب المقاس؟","آه، منقص على مقاسات المشروع للواجهات والأرضيات والدرج، وبالسماكة المطلوبة."),
       ("بتعملوا كورنيش ونعلات شبابيك بالسي إن سي؟","آه. ابعتلنا الرسمة أو صورة القطعة، ومنحفرها بماكينات السي إن سي بنفس التفاصيل، وبتوصل جاهزة للتركيب."),
       ("بتوردوا للمقاولين وللخارج؟","منورّد للمقاولين والتجار، ومنجهّز شحنات للتصدير. حجرنا وصل لمشاريع بأمريكا."),
       ("كيف بطلب عرض سعر؟","اتصل فينا وابعتلنا نوع الحجر والتشطيب والكمية بالمتر المربع أو الرسمة، ومنرد عليك بأسرع وقت.")],
  c_eyebrow="تواصل معنا", c_h="اطلب عرض سعر", c_p="ابعتلنا نوع الحجر والكمية والمقاسات أو الرسمة، ومنرد عليك بأسرع وقت.",
  c_phone="هاتف المصنع", c_addr="العنوان", addr="المنطقة الصناعية، بجانب مسلخ البلدية، الخليل، فلسطين",
  foot="© شركة الصاحب التميمي الصناعية التجارية — الخليل", mquote="عرض سعر"),
 "en": dict(dir="ltr", path="/en/", hl="en",
  title="Palestinian Stone from Hebron | Al-Saheb Marble & Stone — CNC Cornices",
  desc="Palestinian stone — Hebron and Jerusalem limestone — direct from our Hebron factory: all finishes, CNC-carved cornices, window sills, columns and balustrades, cut to size for contractors, distributors and export.",
  brand="Al-Saheb Marble & Stone", nav=[("#services","Services"),("#stone","Stone"),("#finishes","Finishes"),("#faq","FAQ"),("#contact","Contact")],
  call="Call us", kicker="Palestinian stone factory · Hebron",
  h1="Authentic Palestinian stone, cut and carved to your drawings",
  intro="Al-Saheb Al-Tamimi Industrial & Commercial Co. We cut and finish Hebron limestone and CNC-carve cornices, columns and window sills for contractors, distributors and projects at home and abroad.",
  cta1="Request a quote", trust=["Direct from the factory, no middlemen","CNC carving to your drawings","Shipped to projects in the USA"],
  s_eyebrow="What we do", s_h="Three services, one factory", s_p="From the raw block to the ready-to-install piece.",
  services=[("cnc","Cornices & carved elements","Ready-to-install pieces that save site time and labour.",["Cornices and coping","Window sills and door surrounds","Columns, capitals, balustrades","Restoration copies of historic details"]),
            ("cut","Cladding cut to size","Hebron stone in every finish, cut to your project sizes.",["Villa and building facades","Floors and stairs","Boundary and retaining walls","Any thickness"]),
            ("ship","Supply & export","Supply to contractors and distributors, export-ready shipments.",["Palletised and crated","Delivery to site","Prepared for sea freight","Samples before ordering"])],
  st_eyebrow="Stone", st_h="Stone types", st_p="Natural limestone from the Hebron quarry region. Colours vary by batch; ask what is in stock.",
  stones=[("Hebron White","#EDE3CF","Facades, consistent light tone"),("Golden Yellow","#D9C29A","Warm tone for villas"),("Beige & Pink","#E3C9B8","Facades and arches"),("Floor & stair stone","#CFC8BA","Honed and polished")],
  f_eyebrow="Finishes", f_h="Hebron stone finishes", f_p="Named the way contractors know them.",
  fins=[("dots","Mushamsham","Fine regular pointing"),("rock","Tubza","Hand-dressed rock face"),("lines","Taltish","Rough parallel tooling"),("bush","Mutabbe","Bush-hammered texture"),("split","Split face","Natural broken face"),("smooth","Honed & polished","Floors and stairs"),("antique","Antique","Aged look"),("dots","Custom","Send a sample, we match it")],
  p_eyebrow="How it works", p_h="From our factory to your site",
  steps=[("Send your request","Stone type, quantity, sizes or drawing."),("Quote & sample","We reply with a quote and a sample if needed."),("Production","Sawing, cutting, finishing and CNC carving."),("Packing & delivery","Palletised for site delivery or export.")],
  q_eyebrow="FAQ", q_h="Questions about Hebron stone",
  faq=[("What is Hebron stone?","A natural limestone quarried in the Hebron region, known for its light colour and hardness, used for facades, floors and stairs. Much of the stone sold worldwide as Jerusalem stone comes from this region."),
       ("What is the difference between Mushamsham, Tubza and Taltish?","Mushamsham is a fine, regular pointed surface. Tubza is hand-dressed with a raised rock face. Taltish has rough parallel tool lines. Each gives a facade a different character."),
       ("Do you cut stone to size?","Yes, we cut to your project dimensions for facades, floors and stairs, in the thickness you need."),
       ("Do you make CNC cornices and window sills?","Yes. Send a drawing or a photo of the piece and we carve it on our CNC machines, ready to install."),
       ("Do you export?","Yes. We supply contractors and distributors and prepare export shipments. Our stone has been shipped to projects in the United States."),
       ("How do I request a quote?","Call us with the stone type, finish, quantity in square metres or a drawing, and we will reply as soon as possible.")],
  c_eyebrow="Contact", c_h="Request a quote", c_p="Send the stone type, quantity, sizes or drawing and we will reply as soon as possible.",
  c_phone="Factory phone", c_addr="Address", addr="Industrial Zone, Hebron, Palestine",
  foot="© Al-Saheb Al-Tamimi Industrial & Commercial Co. — Hebron", mquote="Quote"),
 "he": dict(dir="rtl", path="/he/", hl="he",
  title="אבן חברון ישירות מהמפעל | קרניזים ועיבוד CNC — אל-סאחב, חברון",
  desc="אבן חברון ישירות מהמפעל: עיבודי מסמסם, טובזה, טלטיש ומוטבה, קרניזים, ספי חלון, עמודים ומעקות בעיבוד CNC, חיתוך לפי מידה לקבלנים ולסוחרים.",
  brand="אל-סאחב — אבן ושיש", nav=[("#services","שירותים"),("#stone","אבן"),("#finishes","עיבודים"),("#faq","שאלות"),("#contact","צור קשר")],
  call="התקשרו", kicker="מפעל אבן טבעית · חברון",
  h1="אבן חברון מקורית, חתוכה ומעובדת לפי התוכנית שלך",
  intro="חברת אל-סאחב א-תמימי. אנחנו חותכים ומעבדים אבן חברון, ומייצרים קרניזים, עמודים וספי חלון במכונות CNC לקבלנים, לסוחרים ולפרויקטים.",
  cta1="בקשת הצעת מחיר", trust=["ישירות מהמפעל, בלי מתווכים","עיבוד CNC לפי תוכנית","האבן שלנו יוצאה לארה״ב"],
  s_eyebrow="מה אנחנו עושים", s_h="שלושה שירותים, מפעל אחד", s_p="מהבלוק הגולמי ועד הפריט המוכן להתקנה.",
  services=[("cnc","קרניזים ופריטים מעובדים","פריטים מוכנים להתקנה שחוסכים לקבלן זמן וידיים עובדות.",["קרניזים וקופינג","ספי חלון ומשקופים","עמודים, כותרות ומעקות","העתקת פרטים לשימור"]),
            ("cut","אבן חיפוי לפי מידה","אבן חברון בכל העיבודים, חתוכה למידות הפרויקט.",["חזיתות וילות ובניינים","ריצוף ומדרגות","גדרות וקירות תומכים","כל עובי"]),
            ("ship","אספקה ויצוא","אספקה לקבלנים ולסוחרים, ומשלוחים ליצוא.",["אריזה על משטחים","הובלה לאתר","הכנה למשלוח ימי","דוגמאות לפני הזמנה"])],
  st_eyebrow="אבן", st_h="סוגי אבן", st_p="אבן גיר טבעית מאזור המחצבות של חברון. הגוונים משתנים לפי מנה, שאלו מה במלאי.",
  stones=[("חברון לבן","#EDE3CF","לחזיתות, גוון בהיר ואחיד"),("צהוב זהוב","#D9C29A","גוון חם לווילות"),("בז׳ וורוד","#E3C9B8","לחזיתות וקשתות"),("אבן לריצוף ומדרגות","#CFC8BA","מוחלקת ומלוטשת")],
  f_eyebrow="עיבודים", f_h="עיבודי אבן חברון", f_p="בשמות שכל קבלן מכיר.",
  fins=[("dots","מסמסם","שקעים קטנים וסדירים"),("rock","טובזה","סיתות ידני בולט"),("lines","טלטיש","סיתות גס בקווים"),("bush","מוטבה","שקעים קטנים על כל המשטח"),("split","מבוקע","פני אבן טבעיים"),("smooth","מוחלק ומלוטש","לריצוף ולמדרגות"),("antique","מעותק","מראה עתיק"),("dots","לפי הזמנה","שלחו דוגמה ונתאים")],
  p_eyebrow="איך זה עובד", p_h="מהמפעל לאתר שלך",
  steps=[("שלחו בקשה","סוג אבן, כמות, מידות או תוכנית."),("הצעת מחיר ודוגמה","נחזור עם הצעה ודוגמה לפי הצורך."),("ייצור","ניסור, חיתוך, עיבוד וכרסום CNC."),("אריזה ומשלוח","על משטחים, לאתר או ליצוא.")],
  q_eyebrow="שאלות נפוצות", q_h="שאלות על אבן חברון",
  faq=[("מהי אבן חברון?","אבן גיר טבעית שנחצבת באזור חברון, ידועה בגוון הבהיר ובקשיות שלה, ומשמשת לחזיתות, לריצוף ולמדרגות. חלק גדול מהאבן שנמכרת כאבן ירושלמית מגיע מהאזור הזה."),
       ("מה ההבדל בין מסמסם, טובזה וטלטיש?","מסמסם הוא משטח עם שקעים קטנים וסדירים. טובזה היא סיתות ידני עם פנים בולטות. טלטיש הוא סיתות גס בקווים מקבילים."),
       ("אתם חותכים לפי מידה?","כן, אנחנו חותכים למידות הפרויקט לחזיתות, לריצוף ולמדרגות, בעובי הנדרש."),
       ("אתם מייצרים קרניזים וספי חלון ב-CNC?","כן. שלחו תוכנית או תמונה של הפריט ונייצר אותו במכונות CNC, מוכן להתקנה."),
       ("איך מבקשים הצעת מחיר?","התקשרו ושלחו סוג אבן, עיבוד, כמות במ״ר או תוכנית, ונחזור אליכם בהקדם.")],
  c_eyebrow="צור קשר", c_h="בקשת הצעת מחיר", c_p="שלחו סוג אבן, כמות, מידות או תוכנית ונחזור אליכם בהקדם.",
  c_phone="טלפון המפעל", c_addr="כתובת", addr="אזור התעשייה, חברון",
  foot="© אל-סאחב א-תמימי — חברון", mquote="הצעת מחיר"),
}
LABEL = {"ar":"AR","en":"EN","he":"עב"}
e = html.escape
X = {
 "ar": dict(caps_e="قدراتنا", caps_h="قطع منحوتة بالسي إن سي", caps_p="كل قطعة بتنقص وبتنحفر حسب الرسمة، وبتوصل الموقع جاهزة للتركيب.",
   caps=[("كورنيش","لراس الجدران والواجهات"),("نعلات شبابيك","بكل المقاسات والبروفايلات"),("أطراف أبواب ومداخل","إطارات وأقواس"),("أعمدة وتيجان","مستديرة ومربعة"),("درابزين","للدرج والبلكونات"),("قطع ترميم","نسخ تفاصيل قديمة")],
   photo="الصورة قريباً",
   why_e="ليش الصاحب", why_h="المصدر، مش الوسيط",
   why=[("من المحجر للمصنع","حجر خليلي من منطقة المحاجر نفسها، بدون حلقات وسيطة."),("نحت دقيق بالسي إن سي","أي بروفايل أو تفصيلة من الرسمة للحجر."),("مقاسات حسب المشروع","قص وتشطيب على مقاسات كل واجهة."),("خبرة بالتصدير","حجرنا وصل لمشاريع بأمريكا.")],
   cta_h="عندك مشروع؟ ابعتلنا الرسمة", cta_p="منرد بعرض سعر وتفاصيل التنفيذ بأسرع وقت.",
   f_services="الخدمات", f_links="روابط", f_contact="تواصل", f_about="مصنع حجر طبيعي في الخليل: حجر خليلي بكل التشطيبات، وكورنيش وقطع منحوتة بالسي إن سي.", rights="كل الحقوق محفوظة"),
 "en": dict(caps_e="Capabilities", caps_h="CNC-carved stone elements", caps_p="Every piece is cut and carved to the drawing and arrives ready to install.",
   caps=[("Cornices","Wall tops and facades"),("Window sills","Any size and profile"),("Door & entry surrounds","Frames and arches"),("Columns & capitals","Round and square"),("Balustrades","Stairs and balconies"),("Restoration pieces","Copies of historic details")],
   photo="Photo coming soon",
   why_e="Why Al-Saheb", why_h="The source, not the middleman",
   why=[("Quarry region to factory","Hebron limestone from the quarry region itself, no intermediaries."),("Precise CNC carving","Any profile or detail, from drawing to stone."),("Cut to your project","Cut and finished to each facade's sizes."),("Export experience","Our stone has been shipped to projects in the USA.")],
   cta_h="Have a project? Send us the drawing", cta_p="We reply with a quote and production details as soon as possible.",
   f_services="Services", f_links="Links", f_contact="Contact", f_about="Natural stone factory in Hebron: Hebron limestone in every finish, CNC cornices and carved elements.", rights="All rights reserved"),
 "he": dict(caps_e="יכולות", caps_h="פריטי אבן בעיבוד CNC", caps_p="כל פריט נחתך ומכורסם לפי התוכנית ומגיע מוכן להתקנה.",
   caps=[("קרניזים","לראש קירות וחזיתות"),("ספי חלון","בכל מידה ופרופיל"),("משקופי כניסה","מסגרות וקשתות"),("עמודים וכותרות","עגולים ומרובעים"),("מעקות אבן","למדרגות ולמרפסות"),("פריטי שימור","העתקת פרטים היסטוריים")],
   photo="תמונה בקרוב",
   why_e="למה אל-סאחב", why_h="המקור, לא המתווך",
   why=[("מאזור המחצבות למפעל","אבן חברון מאזור המחצבות עצמו, בלי מתווכים."),("כרסום CNC מדויק","כל פרופיל או פרט, מהתוכנית לאבן."),("חיתוך לפי הפרויקט","חיתוך ועיבוד למידות של כל חזית."),("ניסיון ביצוא","האבן שלנו יוצאה לפרויקטים בארה״ב.")],
   cta_h="יש לכם פרויקט? שלחו תוכנית", cta_p="נחזור עם הצעת מחיר ופרטי ביצוע בהקדם.",
   f_services="שירותים", f_links="קישורים", f_contact="צור קשר", f_about="מפעל אבן טבעית בחברון: אבן חברון בכל העיבודים, קרניזים ופריטים בעיבוד CNC.", rights="כל הזכויות שמורות"),
}
TEX = ["t3","t1","t2","t5","t4","t6"]

def page(code):
    t = {**L[code], **X[code]}
    alts = "".join(f'<link rel="alternate" hreflang="{L[c]["hl"]}" href="{SITE}{L[c]["path"]}">' for c in L) + f'<link rel="alternate" hreflang="x-default" href="{SITE}/">'
    ld = [{"@context":"https://schema.org","@type":"LocalBusiness","name":"الصاحب للحجر والرخام","legalName":"شركة الصاحب التميمي الصناعية التجارية",
           "alternateName":["Al-Saheb Marble & Stone","Al-Saheb Al-Tamimi Stone"],"url":SITE,"logo":f"{SITE}/logo-light.svg","image":f"{SITE}/og.png","telephone":PHONE_TEL,
           "address":{"@type":"PostalAddress","streetAddress":"Industrial Zone","addressLocality":"Hebron","addressCountry":"PS"},"description":t["desc"]},
          {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in t["faq"]]}]
    nav = "".join(f'<a href="{h}">{x}</a>' for h,x in t["nav"])
    langs = "".join(f'<a href="{L[c]["path"]}" lang="{c}" hreflang="{c}"' + (' aria-current="page"' if c==code else '') + f'>{LABEL[c]}</a>' for c in L)
    met = "".join(f'<div><b>{x}</b></div>' for x in t["trust"])
    svcs = "".join(f'<article class="svc"><div class="n">0{i+1}</div><h3>{h}</h3><div class="body"><p>{p}</p><ul>' + "".join(f"<li>{li}</li>" for li in lis) + '</ul></div></article>' for i,(ic,h,p,lis) in enumerate(t["services"]))
    n = len(t["caps"])
    caps = "".join(f'<article class="cap"><div class="ph {TEX[i%6]}"><span>{t["photo"]}</span></div><div class="meta"><small>{i+1:02d} / {n:02d}</small><h3>{a}</h3><p>{b}</p></div></article>' for i,(a,b) in enumerate(t["caps"]))
    texmap = {"dots":"t1","rock":"t3","lines":"t2","bush":"t6","split":"t5","smooth":"t4","antique":"t3"}
    fins = "".join(f'<div class="fin"><div class="sw {texmap.get(k,"t4")}"></div><div class="tx"><b>{a}</b><small>{b}</small></div></div>' for k,a,b in t["fins"])
    why = "".join(f'<li><div><h3>{a}</h3><p>{b}</p></div></li>' for a,b in t["why"])
    steps = "".join(f'<div class="step"><em>0{i+1}</em><h3>{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate(t["steps"]))
    faq = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in t["faq"])
    fsv = "".join(f'<li><a href="#services">{h}</a></li>' for _,h,_,_ in t["services"])
    flk = "".join(f'<li><a href="{h}">{x}</a></li>' for h,x in t["nav"])
    return f"""<!doctype html>
<html lang="{code}" dir="{t['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['desc'])}">
<link rel="canonical" href="{SITE}{t['path']}">
{alts}
<meta property="og:title" content="{e(t['title'])}"><meta property="og:description" content="{e(t['desc'])}"><meta property="og:url" content="{SITE}{t['path']}"><meta property="og:type" content="website"><meta property="og:image" content="{SITE}/og.png">
<meta name="theme-color" content="#191817">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;600&family=Noto+Kufi+Arabic:wght@700;800&family=Heebo:wght@400;600;800&family=Inter:wght@400;600&family=Montserrat:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<header id="top"><div class="wrap bar">
<a class="brand" href="{t['path']}"><img src="/logo.svg" alt="{e(t['brand'])}" width="312" height="52"></a>
<nav class="main" aria-label="menu">{nav}</nav>
<div class="hright"><div class="langs">{langs}</div><a class="btn gold sm" href="#contact">{t['cta1']}</a></div>
</div></header>
<main>
<section class="hero" style="padding:0">
<div class="art" aria-hidden="true"><img src="/mark-light.svg" alt=""></div><div class="grain"></div>
<div class="wrap">
<span class="kicker">{t['kicker']}</span>
<h1>{t['h1']}</h1>
<p>{t['intro']}</p>
<div class="btns"><a class="btn gold" href="#contact">{I['quote']}{t['cta1']}</a><a class="btn line" href="tel:{PHONE_TEL}">{I['phone']}<span class="ltr">{PHONE_DISPLAY}</span></a></div>
<div class="heromet">{met}</div>
</div></section>

<section id="services"><div class="wrap">
<div class="shead"><div><span class="eyebrow">{t['s_eyebrow']}</span><h2>{t['s_h']}</h2></div><p>{t['s_p']}</p></div>
<div class="svcs">{svcs}</div>
</div></section>

<section id="cnc" class="alt"><div class="wrap">
<div class="shead"><div><span class="eyebrow">{t['caps_e']}</span><h2>{t['caps_h']}</h2></div><p>{t['caps_p']}</p></div>
<div class="carousel" id="car">{caps}</div>
<div class="cnav"><button type="button" aria-label="previous" onclick="slide(-1)">&#8594;</button><button type="button" aria-label="next" onclick="slide(1)">&#8592;</button></div>
</div></section>

<section id="finishes"><div class="wrap">
<div class="shead"><div><span class="eyebrow">{t['f_eyebrow']}</span><h2>{t['f_h']}</h2></div><p>{t['f_p']} {t['st_p']}</p></div>
<div class="fins">{fins}</div>
</div></section>

<section class="alt"><div class="wrap why">
<div class="big t3" role="img" aria-label="{t['photo']}"></div>
<div><span class="eyebrow">{t['why_e']}</span><h2 style="font-size:clamp(28px,3.6vw,46px);margin-bottom:24px">{t['why_h']}</h2><ol>{why}</ol></div>
</div></section>

<section><div class="wrap">
<div class="shead"><div><span class="eyebrow">{t['p_eyebrow']}</span><h2>{t['p_h']}</h2></div></div>
<div class="steps">{steps}</div>
</div></section>

<section id="faq" class="alt"><div class="wrap">
<div class="shead"><div><span class="eyebrow">{t['q_eyebrow']}</span><h2>{t['q_h']}</h2></div></div>
<div class="faq">{faq}</div>
</div></section>

<section id="contact" class="cta" style="padding:0"><div class="wrap">
<div><h2>{t['cta_h']}</h2><p>{t['cta_p']}</p></div>
<div class="btns"><a class="btn gold" href="tel:{PHONE_TEL}">{I['phone']}<span class="ltr">{PHONE_DISPLAY}</span></a></div>
</div></section>
</main>
<footer><div class="wrap">
<div class="fgrid">
<div><img src="/logo-light.svg" alt="{e(t['brand'])}" width="120" height="64"><p>{t['f_about']}</p></div>
<div><h4>{t['f_services']}</h4><ul>{fsv}</ul></div>
<div><h4>{t['f_links']}</h4><ul>{flk}</ul></div>
<div><h4>{t['f_contact']}</h4><ul><li><a class="ltr" href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li><li>{t['addr']}</li><li class="ltr">alsahebstones.com</li></ul></div>
</div>
<div class="fbot"><span>{t['foot']}</span><span>{t['rights']}</span></div>
</div></footer>
<div class="mbar"><a href="tel:{PHONE_TEL}">{I['phone']}{t['call']}</a><a href="#contact">{I['quote']}{t['mquote']}</a></div>
<script>
const h=document.getElementById('top');const f=()=>h.classList.toggle('solid',scrollY>40);addEventListener('scroll',f,{{passive:true}});f();
function slide(d){{const c=document.getElementById('car');const w=c.querySelector('.cap').offsetWidth+20;const rtl=getComputedStyle(c).direction==='rtl';c.scrollBy({{left:(rtl?-d:d)*w,behavior:'smooth'}});}}
</script>
</body>
</html>
"""

for code, t in L.items():
    out = ROOT / "index.html" if t["path"] == "/" else ROOT / t["path"].strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page(code), encoding="utf-8")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
urls = "".join(f"<url><loc>{SITE}{L[c]['path']}</loc>" + "".join(f'<xhtml:link rel="alternate" hreflang="{L[d]["hl"]}" href="{SITE}{L[d]["path"]}"/>' for d in L) + "</url>" for c in L)
(ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">{urls}</urlset>\n')
print("ok")
