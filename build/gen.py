"""Multi-page, three-language site generator. Run: python3 build/gen.py  -> writes ../public"""
import json, pathlib, html

ROOT = pathlib.Path(__file__).resolve().parent.parent / "public"
VER = "1796418875"
SITE = "https://alsahebstones.com"
PHONE_DISPLAY = "02-2226067"
PHONE_TEL = "+97022226067"
LANGS = ["ar", "en", "he"]
PFX = {"ar": "", "en": "/en", "he": "/he"}
DIR = {"ar": "rtl", "en": "ltr", "he": "rtl"}
LABEL = {"ar": "AR", "en": "EN", "he": "עב"}
e = html.escape

def T(ar, en, he): return {"ar": ar, "en": en, "he": he}

I = {
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/></svg>',
 "quote": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/></svg>',
 "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>',
}

# ------------------------------------------------------------------ shared UI strings
U = {
 "ar": dict(brand="الصاحب للحجر والرخام", menu="القائمة", close="إغلاق القائمة", call="اتصل بنا", quote="اطلب عرض سعر", mquote="عرض سعر",
   photo="الصورة قريباً", home="الرئيسية", all="الكل", explore="استكشف", onpage="بهالصفحة", side_cta="بدك سعر لقطعة معينة؟ ابعتلنا الرسمة.",
   sizes="المقاسات", thick="السماكة", fins="التشطيبات", uses="بينفع لـ", aka="أسماؤه الثانية",
   ptype="النوع", pstone="الحجر", pfin="التشطيب", pyear="السنة", pname="اسم المشروع", soon="التفاصيل قريباً",
   cta_h="عندك مشروع؟ ابعتلنا الرسمة", cta_p="منرد بعرض سعر وتفاصيل التنفيذ بأسرع وقت.",
   f_about="مصنع حجر فلسطيني طبيعي في الخليل: حجر خليلي بكل التشطيبات، وكورنيش وقطع منحوتة بالسي إن سي.",
   f_site="الموقع", f_contact="تواصل", addr="المنطقة الصناعية، بجانب مسلخ البلدية، الخليل، فلسطين",
   legal="© شركة الصاحب التميمي الصناعية التجارية — الخليل", rights="كل الحقوق محفوظة", mkt_box="شو بنحتاج منك"),
 "en": dict(brand="Al-Saheb Marble & Stone", menu="Menu", close="Close menu", call="Call us", quote="Request a quote", mquote="Quote",
   photo="Photo coming soon", home="Home", all="All", explore="Explore", onpage="On this page", side_cta="Need a price for a specific piece? Send us the drawing.",
   sizes="Sizes", thick="Thickness", fins="Finishes", uses="Used for", aka="Also known as",
   ptype="Type", pstone="Stone", pfin="Finish", pyear="Year", pname="Project name", soon="Details coming soon",
   cta_h="Have a project? Send us the drawing", cta_p="We reply with a quote and production details as soon as possible.",
   f_about="Palestinian natural stone factory in Hebron: Hebron limestone in every finish, CNC cornices and carved elements.",
   f_site="Site", f_contact="Contact", addr="Industrial Zone, Hebron, Palestine",
   legal="© Al-Saheb Al-Tamimi Industrial & Commercial Co. — Hebron", rights="All rights reserved", mkt_box="What we need from you"),
 "he": dict(brand="אל-סאחב — אבן ושיש", menu="תפריט", close="סגירת התפריט", call="התקשרו", quote="בקשת הצעת מחיר", mquote="הצעת מחיר",
   photo="תמונה בקרוב", home="דף הבית", all="הכל", explore="לגלות", onpage="בעמוד הזה", side_cta="צריכים מחיר לפריט מסוים? שלחו תוכנית.",
   sizes="מידות", thick="עובי", fins="עיבודים", uses="מתאים ל", aka="שמות נוספים",
   ptype="סוג", pstone="אבן", pfin="עיבוד", pyear="שנה", pname="שם הפרויקט", soon="פרטים בקרוב",
   cta_h="יש לכם פרויקט? שלחו תוכנית", cta_p="נחזור עם הצעת מחיר ופרטי ביצוע בהקדם.",
   f_about="מפעל אבן טבעית בחברון: אבן חברון בכל העיבודים, קרניזים ופריטים בעיבוד CNC.",
   f_site="האתר", f_contact="צור קשר", addr="אזור התעשייה, חברון",
   legal="© אל-סאחב א-תמימי — חברון", rights="כל הזכויות שמורות", mkt_box="מה אנחנו צריכים מכם"),
}

# ------------------------------------------------------------------ pages (slug -> nav label, h1, intro, title, desc)
PAGES = {
 "": dict(
   nav=T("الرئيسية", "Home", "דף הבית"),
   title=T("حجر فلسطيني من الخليل | الصاحب للحجر والرخام — كورنيش ونحت سي إن سي",
           "Palestinian Stone from Hebron | Al-Saheb Marble & Stone — CNC Cornices",
           "אבן חברון ישירות מהמפעל | קרניזים ועיבוד CNC — אל-סאחב, חברון"),
   desc=T("مصنع حجر فلسطيني طبيعي في الخليل: حجر خليلي بتشطيبات مسمسم وطبزة وطلطيش وموطبة، كورنيش ونعلات شبابيك وأعمدة بالسي إن سي، قص حسب المقاس للمقاولين والتجار والتصدير.",
          "Palestinian stone — Hebron limestone — direct from our Hebron factory: every finish, CNC-carved cornices, window sills, columns and balustrades, cut to size for contractors, distributors and export.",
          "אבן חברון ישירות מהמפעל: עיבודי מסמסם, טובזה, טלטיש ומוטבה, קרניזים, ספי חלון, עמודים ומעקות בעיבוד CNC, חיתוך לפי מידה לקבלנים ולסוחרים.")),
 "products": dict(
   nav=T("منتجاتنا", "Products", "מוצרים"),
   h1=T("منتجاتنا", "Our products", "המוצרים שלנו"),
   intro=T("من الكتلة الخام لحد القطعة الجاهزة للتركيب: قطع منحوتة بالسي إن سي، حجر تلبيس مقصوص حسب المقاس، وأرضيات ودرج.",
           "From the raw block to the ready-to-install piece: CNC-carved elements, cladding cut to size, and floors and stairs.",
           "מהבלוק הגולמי ועד הפריט המוכן להתקנה: פריטים בעיבוד CNC, אבן חיפוי לפי מידה, ריצוף ומדרגות."),
   title=T("منتجات الحجر الفلسطيني | كورنيش، نعلات شبابيك، أعمدة، حجر تلبيس — الصاحب",
           "Palestinian Stone Products | Cornices, Window Sills, Columns, Cladding — Al-Saheb",
           "מוצרי אבן חברון | קרניזים, ספי חלון, עמודים, אבן חיפוי — אל-סאחב"),
   desc=T("كل منتجات مصنع الصاحب للحجر في الخليل: كورنيش ونعلات شبابيك وأطراف أبواب وأعمدة ودرابزين بالسي إن سي، حجر تلبيس للواجهات والأسوار، وبلاط أرضيات ودرج.",
          "All products from Al-Saheb stone factory in Hebron: CNC cornices, window sills, door surrounds, columns and balustrades, facade and wall cladding, floor tiles and stairs.",
          "כל המוצרים של מפעל אל-סאחב בחברון: קרניזים, ספי חלון, משקופים, עמודים ומעקות ב-CNC, אבן חיפוי לחזיתות ולגדרות, ריצוף ומדרגות.")),
 "finishes": dict(
   nav=T("أنواع التشطيب", "Finishes", "עיבודים"),
   h1=T("أنواع تشطيب الحجر", "Stone finishes", "סוגי עיבוד אבן"),
   intro=T("التشطيب هو اللي بيعطي الواجهة شخصيتها. هاي التشطيبات اللي منشتغلها، بأسمائها بالعربي والعبري والإنجليزي.",
           "The finish gives a facade its character. These are the finishes we produce, with their Arabic, Hebrew and English names.",
           "העיבוד נותן לחזית את האופי שלה. אלה העיבודים שאנחנו מייצרים, עם השמות בערבית, בעברית ובאנגלית."),
   title=T("تشطيبات الحجر الخليلي: مسمسم، طبزة، طلطيش، موطبة، مفجّر | الصاحب",
           "Hebron Stone Finishes: Mushamsham, Tubza, Taltish, Bush-hammered | Al-Saheb",
           "עיבודי אבן חברון: מסמסם, טובזה, טלטיש, מוטבה, מבוקע | אל-סאחב"),
   desc=T("دليل تشطيبات الحجر الفلسطيني: الفرق بين المسمسم والطبزة والطلطيش والموطبة والمفجّر والأملس والمعتّق، ووين بينفع كل واحد.",
          "A guide to Palestinian stone finishes: the difference between Mushamsham, Tubza, Taltish, bush-hammered, split face, honed and antique, and where each is used.",
          "מדריך לעיבודי אבן חברון: ההבדל בין מסמסם, טובזה, טלטיש, מוטבה, מבוקע, מוחלק ומעותק, ואיפה משתמשים בכל אחד.")),
 "projects": dict(
   nav=T("مشاريعنا", "Projects", "פרויקטים"),
   h1=T("مشاريعنا", "Our projects", "הפרויקטים שלנו"),
   intro=T("حجر من مصنعنا بالخليل على واجهات ومشاريع بفلسطين والداخل وإسرائيل وأمريكا.",
           "Stone from our Hebron factory on facades and projects in Palestine, Israel and the United States.",
           "אבן מהמפעל שלנו בחברון על חזיתות ופרויקטים בישראל, ברשות הפלסטינית ובארה״ב."),
   title=T("مشاريعنا بالحجر الفلسطيني — فلسطين، الداخل، إسرائيل، أمريكا | الصاحب",
           "Palestinian Stone Projects — Palestine, Israel, USA | Al-Saheb",
           "פרויקטים באבן חברון — ישראל, ארה״ב | אל-סאחב"),
   desc=T("مشاريع نفذناها بحجر مصنع الصاحب في الخليل: واجهات فلل وعمارات وقطع سي إن سي، بفلسطين والداخل وإسرائيل وأمريكا.",
          "Projects built with stone from Al-Saheb factory in Hebron: villa and building facades and CNC elements in Palestine, Israel and the USA.",
          "פרויקטים שבוצעו באבן ממפעל אל-סאחב בחברון: חזיתות וילות ובניינים ופריטי CNC בישראל ובארה״ב.")),
 "markets": dict(
   nav=T("وين بنوصل", "Where we deliver", "לאן אנחנו מגיעים"),
   h1=T("وين بنوصل", "Where we deliver", "לאן אנחנו מגיעים"),
   intro=T("من المصنع بالخليل للموقع عندك، سواء كان بالبلد أو برا. هون كيف منشتغل مع كل سوق.",
           "From our Hebron factory to your site, at home or abroad. Here is how we work with each market.",
           "מהמפעל בחברון לאתר שלכם, בארץ ובחו״ל. כך אנחנו עובדים עם כל שוק."),
   title=T("توريد حجر فلسطيني لفلسطين والداخل وإسرائيل وأمريكا والخليج | الصاحب",
           "Palestinian Stone Supply to Israel, the USA, the Gulf and Jordan | Al-Saheb",
           "אספקת אבן חברון לקבלנים בישראל ויצוא לארה״ב | אל-סאחב"),
   desc=T("مصنع الصاحب بيورّد حجر خليلي وقطع سي إن سي للمقاولين بفلسطين والداخل وإسرائيل، وبيصدّر لأمريكا والخليج والأردن.",
          "Al-Saheb supplies Hebron stone and CNC elements to contractors in Palestine and Israel, and exports to the USA, the Gulf and Jordan.",
          "אל-סאחב מספקת אבן חברון ופריטי CNC לקבלנים בישראל, ומייצאת לארה״ב, למפרץ ולירדן.")),
 "contact": dict(
   nav=T("تواصل معنا", "Contact", "צור קשר"),
   h1=T("اطلب عرض سعر", "Request a quote", "בקשת הצעת מחיר"),
   intro=T("ابعتلنا نوع الحجر والتشطيب والكمية أو الرسمة، ومنرد عليك بأسرع وقت.",
           "Send us the stone type, finish, quantity or drawing and we will reply as soon as possible.",
           "שלחו סוג אבן, עיבוד, כמות או תוכנית ונחזור אליכם בהקדם."),
   title=T("تواصل مع مصنع الصاحب للحجر في الخليل | عرض سعر حجر فلسطيني",
           "Contact Al-Saheb Stone Factory, Hebron | Palestinian Stone Quote",
           "צור קשר עם מפעל אל-סאחב בחברון | הצעת מחיר לאבן חברון"),
   desc=T("اتصل بمصنع الصاحب للحجر والرخام في الخليل لعرض سعر حجر خليلي أو كورنيش أو قطع سي إن سي.",
          "Call Al-Saheb Marble & Stone in Hebron for a quote on Hebron stone, cornices or CNC elements.",
          "התקשרו למפעל אל-סאחב בחברון להצעת מחיר על אבן חברון, קרניזים או פריטי CNC.")),
}
ORDER = ["products", "finishes", "projects", "markets", "contact"]

# ------------------------------------------------------------------ finishes
FIN = [
 dict(id="mushamsham", tex="t1", name=T("مسمسم", "Mushamsham (fine pointed)", "מסמסם"),
   desc=T("سطح فيه نقر ناعم ومنتظم على كامل الوجه. من أكثر التشطيبات طلباً للواجهات لأنه نظيف ومرتب وبيخفي فروق اللون البسيطة.",
          "A fine, regular pointed texture over the whole face. One of the most requested facade finishes: clean, orderly, and it hides slight colour variation.",
          "משטח עם שקעים קטנים וסדירים על כל הפנים. מהעיבודים המבוקשים ביותר לחזיתות: נקי, מסודר ומסתיר הבדלי גוון קלים."),
   uses=T(["واجهات فلل وعمارات", "أسوار", "أطراف شبابيك"], ["Villa and building facades", "Boundary walls", "Window surrounds"], ["חזיתות וילות ובניינים", "גדרות", "מסגרות חלון"])),
 dict(id="tubza", tex="t3", name=T("طبزة", "Tubza (rock face)", "טובזה"),
   desc=T("ضرب يدوي بيعطي وجه بارز ومنحوت مع حواف مستقيمة. بيعطي الواجهة طابع قوي وتقليدي.",
          "Hand-dressed with a raised, rugged face and straight margins. Gives a facade a strong, traditional character.",
          "סיתות ידני עם פנים בולטות ושוליים ישרים. נותן לחזית אופי חזק ומסורתי."),
   uses=T(["واجهات تقليدية", "أسوار وجدران استنادية", "زوايا وقواعد"], ["Traditional facades", "Boundary and retaining walls", "Quoins and plinths"], ["חזיתות מסורתיות", "גדרות וקירות תומכים", "פינות ובסיסים"])),
 dict(id="taltish", tex="t2", name=T("طلطيش", "Taltish (tooled lines)", "טלטיש"),
   desc=T("خطوط خشنة متوازية على السطح بالأزميل. تشطيب كلاسيكي بيبين الظل والضو على الواجهة.",
          "Rough parallel chisel lines across the surface. A classic finish that plays with light and shadow on a facade.",
          "קווים גסים ומקבילים בסיתות אזמל. עיבוד קלאסי שמשחק באור וצל על החזית."),
   uses=T(["واجهات", "أقواس ومداخل", "ترميم مباني قديمة"], ["Facades", "Arches and entrances", "Restoration of old buildings"], ["חזיתות", "קשתות וכניסות", "שימור מבנים"])),
 dict(id="mutabbe", tex="t6", name=T("موطبة", "Mutabbe (bush-hammered)", "מוטבה"),
   desc=T("نقر صغير وكثيف على كل السطح بالمطرقة. ناعم أكثر من المسمسم ومناسب للواجهات الحديثة.",
          "Small, dense hammer marks over the whole surface. Softer than Mushamsham and well suited to modern facades.",
          "סימני פטיש קטנים וצפופים על כל המשטח. עדין יותר ממסמסם ומתאים לחזיתות מודרניות."),
   uses=T(["واجهات حديثة", "ممرات وساحات", "درج خارجي"], ["Modern facades", "Paths and plazas", "Outdoor stairs"], ["חזיתות מודרניות", "שבילים ורחבות", "מדרגות חוץ"])),
 dict(id="split", tex="t5", name=T("مفجّر", "Split face", "מבוקע"),
   desc=T("وجه الحجر الطبيعي بعد الكسر، بدون تشطيب إضافي. شكل طبيعي وخام.",
          "The natural face of the stone after splitting, with no further tooling. A raw, natural look.",
          "פני האבן הטבעיים אחרי הביקוע, בלי עיבוד נוסף. מראה טבעי וגולמי."),
   uses=T(["أسوار", "جدران حدائق", "جدران استنادية"], ["Boundary walls", "Garden walls", "Retaining walls"], ["גדרות", "קירות גינה", "קירות תומכים"])),
 dict(id="honed", tex="t4", name=T("أملس ومجلّى", "Honed & polished", "מוחלק ומלוטש"),
   desc=T("سطح أملس أو مجلّى بيبين عروق الحجر ولونه. للأرضيات والدرج والعتبات والقطع الداخلية.",
          "A smooth or polished surface that shows the stone's grain and colour. For floors, stairs, thresholds and interior pieces.",
          "משטח חלק או מלוטש שמבליט את הגוון והמרקם. לריצוף, מדרגות, ספים ופריטי פנים."),
   uses=T(["أرضيات", "درج وعتبات", "نعلات شبابيك"], ["Floors", "Stairs and thresholds", "Window sills"], ["ריצוף", "מדרגות וספים", "ספי חלון"])),
 dict(id="antique", tex="t7", name=T("معتّق", "Antique (tumbled)", "מעותק"),
   desc=T("حواف وسطح معالجين ليعطوا شكل حجر قديم. مناسب للترميم وللبيوت اللي بدها طابع تراثي.",
          "Edges and surface treated to look like old stone. Suited to restoration and homes wanting a heritage feel.",
          "שוליים ומשטח מעובדים למראה אבן עתיקה. מתאים לשימור ולבתים עם אופי מסורתי."),
   uses=T(["ترميم", "بيوت تراثية", "ساحات وحدائق"], ["Restoration", "Heritage-style homes", "Courtyards and gardens"], ["שימור", "בתים בסגנון עתיק", "חצרות וגינות"])),
]
FN = {f["id"]: f["name"] for f in FIN}

def fins(lang, ids): return "، ".join(FN[i][lang].split(" (")[0] for i in ids) if lang == "ar" else ", ".join(FN[i][lang].split(" (")[0] for i in ids)

# ------------------------------------------------------------------ products
BYDRAW = T("حسب الرسمة", "To drawing", "לפי תוכנית")
BYPROJ = T("حسب المشروع", "To project sizes", "לפי הפרויקט")
BYREQ = T("حسب الطلب", "On request", "לפי הזמנה")
PROD = [
 dict(id="cnc", name=T("قطع السي إن سي", "CNC carved elements", "פריטים בעיבוד CNC"),
   lead=T("قطع منحوتة بماكينات السي إن سي حسب الرسمة، بتوصل الموقع جاهزة للتركيب وبتوفّر على المقاول وقت وعمال.",
          "Pieces carved on our CNC machines to your drawing, delivered ready to install to save site time and labour.",
          "פריטים מכורסמים במכונות CNC לפי תוכנית, מגיעים מוכנים להתקנה וחוסכים לקבלן זמן ועבודה."),
   items=[
    dict(id="cornice", tex="t3", fins=["honed", "mutabbe", "mushamsham"], name=T("كورنيش", "Cornices", "קרניזים"),
      desc=T("كورنيش لراس الجدران والواجهات، بأي بروفايل.", "Cornices for wall tops and facades, in any profile.", "קרניזים לראש קירות וחזיתות, בכל פרופיל.")),
    dict(id="sills", tex="t4", fins=["honed", "mutabbe"], name=T("نعلات شبابيك", "Window sills", "ספי חלון"),
      desc=T("نعلات بكل المقاسات، مع ميول وقطّارة للمي.", "Sills in any size, with slope and drip groove.", "ספים בכל מידה, עם שיפוע וחריץ טפטוף.")),
    dict(id="doors", tex="t1", fins=["mushamsham", "taltish", "honed"], name=T("أطراف أبواب ومداخل", "Door & entry surrounds", "משקופי כניסה"),
      desc=T("إطارات وأقواس للمداخل والشبابيك.", "Frames and arches for entrances and windows.", "מסגרות וקשתות לכניסות ולחלונות.")),
    dict(id="columns", tex="t4", fins=["honed", "mutabbe"], name=T("أعمدة وتيجان", "Columns & capitals", "עמודים וכותרות"),
      desc=T("أعمدة مستديرة ومربعة مع تيجان وقواعد.", "Round and square columns with capitals and bases.", "עמודים עגולים ומרובעים עם כותרות ובסיסים.")),
    dict(id="balustrades", tex="t6", fins=["honed", "mutabbe"], name=T("درابزين", "Balustrades", "מעקות אבן"),
      desc=T("درابزين حجر للدرج والبلكونات والأسطح.", "Stone balustrades for stairs, balconies and roofs.", "מעקות אבן למדרגות, מרפסות וגגות.")),
    dict(id="restoration", tex="t7", fins=["taltish", "antique", "tubza"], name=T("قطع ترميم", "Restoration pieces", "פריטי שימור"),
      desc=T("نسخ تفاصيل قديمة من صورة أو قطعة أصلية.", "Copies of historic details from a photo or an original piece.", "העתקת פרטים היסטוריים מתמונה או מפריט מקורי.")),
   ]),
 dict(id="cladding", name=T("حجر التلبيس", "Cladding stone", "אבן חיפוי"),
   lead=T("حجر خليلي مقصوص على مقاسات مشروعك، بكل التشطيبات.", "Hebron stone cut to your project sizes, in every finish.", "אבן חברון חתוכה למידות הפרויקט, בכל העיבודים."),
   items=[
    dict(id="facades", tex="t1", fins=["mushamsham", "tubza", "taltish", "mutabbe"], name=T("واجهات", "Facades", "חזיתות"),
      desc=T("حجر واجهات للفلل والعمارات والمباني العامة.", "Facade stone for villas, apartment buildings and public buildings.", "אבן לחזיתות וילות, בנייני מגורים ומבני ציבור.")),
    dict(id="walls", tex="t3", fins=["tubza", "split", "mushamsham"], name=T("أسوار", "Boundary walls", "גדרות"),
      desc=T("حجر للأسوار والبوابات وراس السور.", "Stone for boundary walls, gates and wall copings.", "אבן לגדרות, שערים וקופינג.")),
    dict(id="retaining", tex="t5", fins=["split", "tubza"], name=T("جدران استنادية", "Retaining walls", "קירות תומכים"),
      desc=T("حجر للجدران الاستنادية والمدرّجات.", "Stone for retaining walls and terraces.", "אבן לקירות תומכים ולטרסות.")),
   ]),
 dict(id="floors", name=T("أرضيات ودرج", "Floors & stairs", "ריצוף ומדרגות"),
   lead=T("بلاط ودرج وعتبات بتشطيب أملس أو موطبة، للداخل والخارج.", "Tiles, stairs and thresholds, honed or bush-hammered, for indoors and out.", "ריצוף, מדרגות וספים, מוחלקים או מוטבה, לפנים ולחוץ."),
   items=[
    dict(id="tiles", tex="t4", fins=["honed", "mutabbe"], name=T("بلاط أرضيات", "Floor tiles", "אריחי ריצוף"),
      desc=T("بلاط حجر للبيوت والساحات.", "Stone floor tiles for homes and plazas.", "אריחי אבן לבתים ולרחבות.")),
    dict(id="stairs", tex="t6", fins=["honed", "mutabbe"], name=T("درج وعتبات", "Stairs & thresholds", "מדרגות וספים"),
      desc=T("درج قطعة وحدة أو مركّب، مع حافة مدوّرة.", "Solid or clad stairs with a rounded nosing.", "מדרגות מלאות או מחופות עם אף מעוגל.")),
    dict(id="paving", tex="t5", fins=["mutabbe", "antique", "split"], name=T("ممرات وحواف", "Paving & edging", "שבילים ושוליים"),
      desc=T("حجر للممرات وحواف البرك والحدائق.", "Stone for paths, pool edges and gardens.", "אבן לשבילים, שולי בריכות וגינות.")),
   ]),
]

# ------------------------------------------------------------------ markets / regions
MKT = [
 dict(id="palestine", name=T("فلسطين", "Palestine", "הרשות הפלסטינית"),
   short=T("الخليل وكل الضفة", "Hebron and the West Bank", "חברון והגדה"),
   lead=T("هون بلدنا وأقرب سوق إلنا. منورّد للمقاولين والتجار وأصحاب البيوت مباشرة من المصنع، ومنشارك بعطاءات توريد الحجر للبلديات.",
          "Our home market. We supply contractors, merchants and homeowners directly from the factory, and bid on municipal stone-supply tenders.",
          "השוק הביתי שלנו. אנחנו מספקים לקבלנים, לסוחרים ולבעלי בתים ישירות מהמפעל, ומשתתפים במכרזים עירוניים לאספקת אבן."),
   pts=T(["توصيل للموقع بشاحناتنا", "عينات تشوفها بالمصنع", "توريد للعطاءات والمشاريع العامة"], ["Delivery to site", "Samples you can see at the factory", "Supply for tenders and public projects"], ["הובלה לאתר", "דוגמאות במפעל", "אספקה למכרזים ולפרויקטים ציבוריים"]),
   need=T("نوع الحجر والتشطيب والكمية بالمتر وعنوان المشروع.", "Stone type, finish, quantity in m² and site address.", "סוג אבן, עיבוד, כמות במ״ר וכתובת האתר.")),
 dict(id="interior", name=T("الداخل", "Arab towns in Israel", "היישובים הערביים"),
   short=T("المثلث والجليل والنقب", "Triangle, Galilee, Negev", "המשולש, הגליל והנגב"),
   lead=T("بيوت وفلل الداخل من أكبر زبائن الحجر الخليلي والكورنيش. منجهز الطلبية ومنرتب التوصيل للمقاول.",
          "Homes and villas in Arab towns in Israel are among the biggest buyers of Hebron stone and cornices. We prepare the order and arrange delivery to the contractor.",
          "בתים ווילות ביישובים הערביים הם מהלקוחות הגדולים של אבן חברון וקרניזים. אנחנו מכינים את ההזמנה ומתאמים משלוח לקבלן."),
   pts=T(["تشطيبات وكورنيش حسب الذوق المطلوب", "قطع سي إن سي للمداخل والأسوار", "تنسيق التوصيل مع المقاول"], ["Finishes and cornices to local taste", "CNC pieces for entrances and walls", "Delivery coordinated with the contractor"], ["עיבודים וקרניזים לפי הטעם המקומי", "פריטי CNC לכניסות ולגדרות", "תיאום משלוח עם הקבלן"]),
   need=T("مخطط الواجهة أو صورها، والكميات، والبلد.", "Facade drawing or photos, quantities and town.", "תוכנית או תמונות של החזית, כמויות ויישוב.")),
 dict(id="israel", name=T("إسرائيل", "Israel", "ישראל"),
   short=T("مقاولين وتجار حجر", "Contractors and stone merchants", "קבלנים וסוחרי אבן"),
   lead=T("السوق الإسرائيلي بيشتري الحجر الخليلي من زمان، وكثير منه بينباع باسم حجر القدس. منشتغل مع تجار ومقاولين بكميات وبمواصفات ثابتة.",
          "The Israeli market has long bought Hebron stone, much of it sold as Jerusalem stone. We work with merchants and contractors on volume orders to consistent specifications.",
          "השוק הישראלי קונה אבן חברון כבר שנים, וחלק גדול ממנה נמכר כאבן ירושלמית. אנחנו עובדים עם סוחרים וקבלנים בהזמנות בכמות ובמפרט אחיד."),
   pts=T(["كميات للمشاريع السكنية", "مقاسات وتشطيبات حسب المواصفة", "قطع سي إن سي جاهزة للتركيب"], ["Volume for residential projects", "Sizes and finishes to specification", "Ready-to-install CNC elements"], ["כמויות לפרויקטים למגורים", "מידות ועיבודים לפי מפרט", "פריטי CNC מוכנים להתקנה"]),
   need=T("جدول الكميات والمقاسات والتشطيب ومكان التسليم.", "Bill of quantities, sizes, finish and delivery point.", "כתב כמויות, מידות, עיבוד ונקודת מסירה.")),
 dict(id="usa", name=T("أمريكا", "United States", "ארה״ב"),
   short=T("تصدير بحري", "Sea freight export", "יצוא ימי"),
   lead=T("حجرنا وصل لمشاريع بأمريكا عن طريق موزّعين هناك. منجهز الشحنة على مشاطيح ومنرتب أوراق التصدير.",
          "Our stone has reached projects in the United States through local distributors. We pack shipments on crates and pallets and prepare export paperwork.",
          "האבן שלנו הגיעה לפרויקטים בארה״ב דרך מפיצים מקומיים. אנחנו אורזים את המשלוח על משטחים ומכינים את מסמכי היצוא."),
   pts=T(["تغليف مناسب للشحن البحري", "مقاسات بالإنش أو بالسنتيمتر", "عينات ترسل قبل الطلب"], ["Packing for sea freight", "Imperial or metric sizes", "Samples shipped before ordering"], ["אריזה למשלוח ימי", "מידות באינצ׳ים או בסנטימטרים", "דוגמאות לפני הזמנה"]),
   need=T("المواصفات والكمية وميناء الوصول.", "Specifications, quantity and destination port.", "מפרט, כמות ונמל יעד.")),
 dict(id="gulf", name=T("الخليج والأردن", "Gulf & Jordan", "המפרץ וירדן"),
   short=T("مشاريع وموزعين", "Projects and distributors", "פרויקטים ומפיצים"),
   lead=T("الحجر الطبيعي والقطع المنحوتة مطلوبة بمشاريع الفلل والفنادق. منجهز طلبيات للتجار والمقاولين هناك.",
          "Natural stone and carved elements are in demand for villa and hotel projects. We prepare orders for merchants and contractors there.",
          "אבן טבעית ופריטים מגולפים מבוקשים בפרויקטים של וילות ומלונות. אנחנו מכינים הזמנות לסוחרים ולקבלנים."),
   pts=T(["قطع سي إن سي حسب الرسمة", "تشطيبات حسب العينة", "تجهيز للشحن"], ["CNC pieces to drawing", "Finishes matched to sample", "Export-ready packing"], ["פריטי CNC לפי תוכנית", "עיבודים לפי דוגמה", "אריזה ליצוא"]),
   need=T("الرسومات والكميات وبلد الوصول.", "Drawings, quantities and destination country.", "תוכניות, כמויות ומדינת יעד.")),
]
RN = {m["id"]: m["name"] for m in MKT}

# ------------------------------------------------------------------ projects (placeholders until real data)
PROJ = [
 dict(region="usa", tex="t2", name=T("توريد حجر لموزّع بأمريكا", "Stone supply to a US distributor", "אספקת אבן למפיץ בארה״ב"),
   type=T("تصدير", "Export", "יצוא"), stone=T("حجر خليلي", "Hebron stone", "אבן חברון"), year="2014"),
 dict(region="palestine", tex="t1"), dict(region="palestine", tex="t3"),
 dict(region="interior", tex="t6"), dict(region="interior", tex="t4"),
 dict(region="israel", tex="t5"), dict(region="israel", tex="t7"),
 dict(region="usa", tex="t3"), dict(region="gulf", tex="t1"),
]

HOME = {
 "ar": dict(kicker="مصنع حجر فلسطيني · الخليل", h1="حجر فلسطيني أصلي، مقصوص ومنحوت حسب مخططك",
   intro="شركة الصاحب التميمي الصناعية التجارية. منقص ومنشطّب الحجر الخليلي، ومننحت الكورنيش والأعمدة ونعلات الشبابيك بماكينات السي إن سي، للمقاولين والتجار والمشاريع داخل البلاد وللتصدير.",
   trust=["من المصنع مباشرة، بدون وسطاء", "نحت بالسي إن سي حسب الرسمة", "حجرنا وصل لمشاريع بأمريكا"],
   t_e="استكشف", t_h="كل اشي عن حجرنا، بمكانه", t_p="اختار القسم اللي بيهمك.",
   tiles=[("products", "t3", "قطع سي إن سي، حجر تلبيس، أرضيات ودرج."), ("finishes", "t1", "مسمسم، طبزة، طلطيش، موطبة وغيرها."), ("projects", "t2", "واجهات وقطع من شغلنا.")],
   m_e="الأسواق", m_h="وين بنوصل",
   why_e="ليش الصاحب", why_h="المصدر، مش الوسيط",
   why=[("من المحجر للمصنع", "حجر خليلي من منطقة المحاجر نفسها، بدون حلقات وسيطة."), ("نحت دقيق بالسي إن سي", "أي بروفايل أو تفصيلة من الرسمة للحجر."), ("مقاسات حسب المشروع", "قص وتشطيب على مقاسات كل واجهة."), ("خبرة بالتصدير", "حجرنا وصل لمشاريع بأمريكا.")],
   p_e="طريقة الشغل", p_h="من المصنع لموقعك",
   steps=[("ابعتلنا الطلب", "نوع الحجر والكمية والمقاسات أو الرسمة."), ("عرض سعر وعينة", "منرد بعرض سعر، ومنجهز عينة إذا بدك."), ("التصنيع", "نشر وقص وتشطيب ونحت بالسي إن سي."), ("التغليف والتوصيل", "على مشاطيح، للموقع أو للتصدير.")],
   q_e="أسئلة متكررة", q_h="أسئلة عن الحجر الفلسطيني",
   faq=[("شو هو الحجر الفلسطيني الخليلي؟", "الحجر الفلسطيني حجر جيري طبيعي، وأشهره الحجر الخليلي، وهو بينقطع من محاجر منطقة الخليل، معروف بلونه الفاتح وصلابته، وبيستخدم للواجهات والأرضيات والدرج. بالعبري اسمه אבן חברון، وكثير منه بينباع باسم حجر القدس."),
        ("شو الفرق بين المسمسم والطبزة والطلطيش؟", "المسمسم سطح فيه نقر ناعم ومنتظم. الطبزة ضرب يدوي بيعطي وجه بارز ومنحوت. الطلطيش خطوط خشنة متوازية على السطح. كل تشطيب بيعطي الواجهة طابع مختلف."),
        ("بتقصّوا الحجر حسب المقاس؟", "آه، منقص على مقاسات المشروع للواجهات والأرضيات والدرج، وبالسماكة المطلوبة."),
        ("بتعملوا كورنيش ونعلات شبابيك بالسي إن سي؟", "آه. ابعتلنا الرسمة أو صورة القطعة، ومنحفرها بماكينات السي إن سي بنفس التفاصيل، وبتوصل جاهزة للتركيب."),
        ("بتوردوا للمقاولين وللخارج؟", "منورّد للمقاولين والتجار بفلسطين والداخل وإسرائيل، ومنجهّز شحنات للتصدير. حجرنا وصل لمشاريع بأمريكا."),
        ("كيف بطلب عرض سعر؟", "اتصل فينا وابعتلنا نوع الحجر والتشطيب والكمية بالمتر المربع أو الرسمة، ومنرد عليك بأسرع وقت.")]),
 "en": dict(kicker="Palestinian stone factory · Hebron", h1="Authentic Palestinian stone, cut and carved to your drawings",
   intro="Al-Saheb Al-Tamimi Industrial & Commercial Co. We cut and finish Hebron limestone and CNC-carve cornices, columns and window sills for contractors, distributors and projects at home and abroad.",
   trust=["Direct from the factory, no middlemen", "CNC carving to your drawings", "Shipped to projects in the USA"],
   t_e="Explore", t_h="Everything about our stone, in its place", t_p="Pick the section you need.",
   tiles=[("products", "t3", "CNC elements, cladding, floors and stairs."), ("finishes", "t1", "Mushamsham, Tubza, Taltish, bush-hammered and more."), ("projects", "t2", "Facades and pieces from our work.")],
   m_e="Markets", m_h="Where we deliver",
   why_e="Why Al-Saheb", why_h="The source, not the middleman",
   why=[("Quarry region to factory", "Hebron limestone from the quarry region itself, no intermediaries."), ("Precise CNC carving", "Any profile or detail, from drawing to stone."), ("Cut to your project", "Cut and finished to each facade's sizes."), ("Export experience", "Our stone has been shipped to projects in the USA.")],
   p_e="How it works", p_h="From our factory to your site",
   steps=[("Send your request", "Stone type, quantity, sizes or drawing."), ("Quote & sample", "We reply with a quote and a sample if needed."), ("Production", "Sawing, cutting, finishing and CNC carving."), ("Packing & delivery", "Palletised for site delivery or export.")],
   q_e="FAQ", q_h="Questions about Palestinian stone",
   faq=[("What is Palestinian (Hebron) stone?", "A natural limestone quarried in the Hebron region, known for its light colour and hardness, used for facades, floors and stairs. Much of the stone sold worldwide as Jerusalem stone comes from this region."),
        ("What is the difference between Mushamsham, Tubza and Taltish?", "Mushamsham is a fine, regular pointed surface. Tubza is hand-dressed with a raised rock face. Taltish has rough parallel tool lines. Each gives a facade a different character."),
        ("Do you cut stone to size?", "Yes, we cut to your project dimensions for facades, floors and stairs, in the thickness you need."),
        ("Do you make CNC cornices and window sills?", "Yes. Send a drawing or a photo of the piece and we carve it on our CNC machines, ready to install."),
        ("Do you export?", "Yes. We supply contractors and distributors and prepare export shipments. Our stone has been shipped to projects in the United States."),
        ("How do I request a quote?", "Call us with the stone type, finish, quantity in square metres or a drawing, and we will reply as soon as possible.")]),
 "he": dict(kicker="מפעל אבן טבעית · חברון", h1="אבן חברון מקורית, חתוכה ומעובדת לפי התוכנית שלך",
   intro="חברת אל-סאחב א-תמימי. אנחנו חותכים ומעבדים אבן חברון, ומייצרים קרניזים, עמודים וספי חלון במכונות CNC לקבלנים, לסוחרים ולפרויקטים.",
   trust=["ישירות מהמפעל, בלי מתווכים", "עיבוד CNC לפי תוכנית", "האבן שלנו יוצאה לארה״ב"],
   t_e="לגלות", t_h="כל מה שצריך לדעת על האבן שלנו", t_p="בחרו את המדור שמעניין אתכם.",
   tiles=[("products", "t3", "פריטי CNC, אבן חיפוי, ריצוף ומדרגות."), ("finishes", "t1", "מסמסם, טובזה, טלטיש, מוטבה ועוד."), ("projects", "t2", "חזיתות ופריטים מהעבודות שלנו.")],
   m_e="שווקים", m_h="לאן אנחנו מגיעים",
   why_e="למה אל-סאחב", why_h="המקור, לא המתווך",
   why=[("מאזור המחצבות למפעל", "אבן חברון מאזור המחצבות עצמו, בלי מתווכים."), ("כרסום CNC מדויק", "כל פרופיל או פרט, מהתוכנית לאבן."), ("חיתוך לפי הפרויקט", "חיתוך ועיבוד למידות של כל חזית."), ("ניסיון ביצוא", "האבן שלנו יוצאה לפרויקטים בארה״ב.")],
   p_e="איך זה עובד", p_h="מהמפעל לאתר שלך",
   steps=[("שלחו בקשה", "סוג אבן, כמות, מידות או תוכנית."), ("הצעת מחיר ודוגמה", "נחזור עם הצעה ודוגמה לפי הצורך."), ("ייצור", "ניסור, חיתוך, עיבוד וכרסום CNC."), ("אריזה ומשלוח", "על משטחים, לאתר או ליצוא.")],
   q_e="שאלות נפוצות", q_h="שאלות על אבן חברון",
   faq=[("מהי אבן חברון?", "אבן גיר טבעית שנחצבת באזור חברון, ידועה בגוון הבהיר ובקשיות שלה, ומשמשת לחזיתות, לריצוף ולמדרגות. חלק גדול מהאבן שנמכרת כאבן ירושלמית מגיע מהאזור הזה."),
        ("מה ההבדל בין מסמסם, טובזה וטלטיש?", "מסמסם הוא משטח עם שקעים קטנים וסדירים. טובזה היא סיתות ידני עם פנים בולטות. טלטיש הוא סיתות גס בקווים מקבילים."),
        ("אתם חותכים לפי מידה?", "כן, אנחנו חותכים למידות הפרויקט לחזיתות, לריצוף ולמדרגות, בעובי הנדרש."),
        ("אתם מייצרים קרניזים וספי חלון ב-CNC?", "כן. שלחו תוכנית או תמונה של הפריט ונייצר אותו במכונות CNC, מוכן להתקנה."),
        ("אתם מספקים לקבלנים בישראל?", "כן. אנחנו עובדים עם קבלנים וסוחרי אבן ומספקים לפי מפרט וכמויות."),
        ("איך מבקשים הצעת מחיר?", "התקשרו ושלחו סוג אבן, עיבוד, כמות במ״ר או תוכנית, ונחזור אליכם בהקדם.")]),
}

CONTACT = {
 "ar": dict(phone="هاتف المصنع", addr="العنوان", send="شو تبعتلنا", send_p="نوع الحجر، التشطيب، الكمية بالمتر المربع، المقاسات أو الرسمة، ومكان المشروع.", map="افتح على الخريطة"),
 "en": dict(phone="Factory phone", addr="Address", send="What to send", send_p="Stone type, finish, quantity in m², sizes or drawing, and project location.", map="Open in maps"),
 "he": dict(phone="טלפון המפעל", addr="כתובת", send="מה לשלוח", send_p="סוג אבן, עיבוד, כמות במ״ר, מידות או תוכנית, ומיקום הפרויקט.", map="פתיחה במפות"),
}

# ------------------------------------------------------------------ helpers
def url(lang, slug): return f"{PFX[lang]}/{slug + '/' if slug else ''}" or "/"
def sep(lang): return "، " if lang == "ar" else ", "

def drawer(lang, cur):
    u = U[lang]
    def grp(slug, items):
        cls = ' class="cur"' if slug == cur else ""
        lis = "".join(f'<li><a href="{url(lang, slug)}#{i}">{n}</a></li>' for i, n in items)
        return f'<details{" open" if slug == cur else ""}><summary{cls}>{PAGES[slug]["nav"][lang]}</summary><ul><li><a href="{url(lang, slug)}">{u["all"]}</a></li>{lis}</ul></details>'
    out = f'<a href="{url(lang, "")}"' + (' aria-current="page"' if cur == "" else "") + f'>{u["home"]}</a>'
    out += grp("products", [(c["id"], c["name"][lang]) for c in PROD])
    out += grp("finishes", [(f["id"], f["name"][lang].split(" (")[0]) for f in FIN])
    out += grp("projects", [(m["id"], m["name"][lang]) for m in MKT])
    out += grp("markets", [(m["id"], m["name"][lang]) for m in MKT])
    out += f'<a href="{url(lang, "contact")}"' + (' aria-current="page"' if cur == "contact" else "") + f'>{PAGES["contact"]["nav"][lang]}</a>'
    langs = "".join(f'<a href="{url(c, cur)}" lang="{c}" hreflang="{c}"' + (' aria-current="page"' if c == lang else "") + f'>{LABEL[c]}</a>' for c in LANGS)
    return f'''<div class="scrim" data-close></div>
<aside class="drawer" id="drawer" aria-label="{u["menu"]}" aria-hidden="true" inert>
<div class="dhead"><img src="/logo.svg" alt="" width="240" height="40"><button class="dclose" type="button" data-close aria-label="{u["close"]}">&times;</button></div>
<nav class="dnav">{out}</nav>
<div class="dfoot"><div class="langs">{langs}</div><a class="btn gold" href="tel:{PHONE_TEL}">{I["phone"]}<span class="ltr">{PHONE_DISPLAY}</span></a></div>
</aside>'''

def shell(lang, slug, body, ld_extra=None):
    u, p = U[lang], PAGES[slug]
    alts = "".join(f'<link rel="alternate" hreflang="{c}" href="{SITE}{url(c, slug)}">' for c in LANGS) + f'<link rel="alternate" hreflang="x-default" href="{SITE}{url("ar", slug)}">'
    nav = "".join(f'<a href="{url(lang, s)}"' + (' aria-current="page"' if s == slug else "") + f'>{PAGES[s]["nav"][lang]}</a>' for s in ORDER[:-1])
    langs = "".join(f'<a href="{url(c, slug)}" lang="{c}" hreflang="{c}"' + (' aria-current="page"' if c == lang else "") + f'>{LABEL[c]}</a>' for c in LANGS)
    biz = {"@context": "https://schema.org", "@type": "LocalBusiness", "name": "الصاحب للحجر والرخام", "legalName": "شركة الصاحب التميمي الصناعية التجارية",
           "alternateName": ["Al-Saheb Marble & Stone", "Al-Saheb Al-Tamimi Stone", "אל-סאחב אבן ושיש"], "url": SITE, "logo": f"{SITE}/logo-light.svg",
           "image": f"{SITE}/og.png", "telephone": PHONE_TEL,
           "address": {"@type": "PostalAddress", "streetAddress": "Industrial Zone", "addressLocality": "Hebron", "addressCountry": "PS"}}
    ld = [biz] if slug in ("", "contact") else []
    if slug:
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": u["home"], "item": SITE + url(lang, "")},
            {"@type": "ListItem", "position": 2, "name": p["nav"][lang], "item": SITE + url(lang, slug)}]})
    ld += ld_extra or []
    fl = "".join(f'<li><a href="{url(lang, s)}">{PAGES[s]["nav"][lang]}</a></li>' for s in ORDER)
    fm = "".join(f'<li><a href="{url(lang, "markets")}#{m["id"]}">{m["name"][lang]}</a></li>' for m in MKT)
    return f"""<!doctype html>
<html lang="{lang}" dir="{DIR[lang]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(p['title'][lang])}</title>
<meta name="description" content="{e(p['desc'][lang])}">
<link rel="canonical" href="{SITE}{url(lang, slug)}">
{alts}
<meta property="og:title" content="{e(p['title'][lang])}"><meta property="og:description" content="{e(p['desc'][lang])}"><meta property="og:url" content="{SITE}{url(lang, slug)}"><meta property="og:type" content="website"><meta property="og:image" content="{SITE}/og.png">
<meta name="theme-color" content="#191817">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;600&family=Noto+Kufi+Arabic:wght@700;800&family=Heebo:wght@400;600;800&family=Inter:wght@400;600&family=Montserrat:wght@600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css?v={VER}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body class="{'home' if not slug else 'inner'}">
<header class="site" id="top"><div class="wrap bar">
<a class="brand" href="{url(lang, '')}"><img src="/logo.svg" alt="{e(u['brand'])}" width="312" height="52"></a>
<nav class="top" aria-label="main">{nav}</nav>
<div class="hright"><div class="langs">{langs}</div><a class="btn gold sm" href="{url(lang, 'contact')}">{u['quote']}</a>
<button class="menubtn" type="button" aria-controls="drawer" aria-expanded="false" data-open><i></i><span>{u['menu']}</span></button></div>
</div></header>
{drawer(lang, slug)}
<main>
{body}
<section class="ctab" style="padding:0"><div class="wrap">
<div><h2>{u['cta_h']}</h2><p>{u['cta_p']}</p></div>
<div class="btns"><a class="btn gold" href="tel:{PHONE_TEL}">{I['phone']}<span class="ltr">{PHONE_DISPLAY}</span></a><a class="btn line" href="{url(lang, 'contact')}">{I['quote']}{u['quote']}</a></div>
</div></section>
</main>
<footer><div class="wrap">
<div class="fgrid">
<div><img src="/logo-light.svg" alt="{e(u['brand'])}" width="120" height="64"><p>{u['f_about']}</p></div>
<div><h4>{u['f_site']}</h4><ul>{fl}</ul></div>
<div><h4>{PAGES['markets']['nav'][lang]}</h4><ul>{fm}</ul></div>
<div><h4>{u['f_contact']}</h4><ul><li><a class="ltr" href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li><li>{u['addr']}</li><li class="ltr">alsahebstones.com</li></ul></div>
</div>
<div class="fbot"><span>{u['legal']}</span><span>{u['rights']}</span></div>
</div></footer>
<div class="mbar"><a href="tel:{PHONE_TEL}">{I['phone']}{u['call']}</a><a href="{url(lang, 'contact')}">{I['quote']}{u['mquote']}</a></div>
<script src="/site.js?v={VER}" defer></script>
</body>
</html>
"""

def phero(lang, slug):
    u, p = U[lang], PAGES[slug]
    return f'''<div class="phero"><div class="wrap">
<nav class="crumbs" aria-label="breadcrumb"><a href="{url(lang, '')}">{u['home']}</a> / <span>{p['nav'][lang]}</span></nav>
<h1>{p['h1'][lang]}</h1><p>{p['intro'][lang]}</p></div></div>'''

def side(lang, title, entries, cta=True):
    lis = ""
    for i, n, subs in entries:
        lis += f'<li><a href="#{i}">{n}</a></li>'
        for si, sn in subs:
            lis += f'<li class="sub"><a href="#{si}">{sn}</a></li>'
    c = f'<div class="cta"><p>{U[lang]["side_cta"]}</p><a class="btn gold sm" href="{url(lang, "contact")}">{U[lang]["quote"]}</a></div>' if cta else ""
    return f'<aside class="side" aria-label="{title}"><h4>{title}</h4><ol data-spy>{lis}</ol>{c}</aside>'

# ------------------------------------------------------------------ page bodies
def body_home(lang):
    h, u = HOME[lang], U[lang]
    met = "".join(f"<div>{x}</div>" for x in h["trust"])
    tiles = "".join(f'<a class="tile" href="{url(lang, s)}"><div class="bgx {tx}"></div><small>0{i+1}</small><h3>{PAGES[s]["nav"][lang]}</h3><p>{d}</p><span class="more">{u["explore"]}</span></a>' for i, (s, tx, d) in enumerate(h["tiles"]))
    mk = "".join(f'<a class="mkt" href="{url(lang, "markets")}#{m["id"]}"><b>{m["name"][lang]}</b><span>{m["short"][lang]}</span></a>' for m in MKT)
    why = "".join(f"<li><div><h3>{a}</h3><p>{b}</p></div></li>" for a, b in h["why"])
    steps = "".join(f'<div class="step"><em>0{i+1}</em><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate(h["steps"]))
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in h["faq"])
    body = f'''<section class="hero" style="padding:0">
<div class="art" aria-hidden="true"><img src="/mark-light.svg" alt=""></div><div class="grain"></div>
<div class="wrap"><span class="kicker">{h['kicker']}</span><h1>{h['h1']}</h1><p>{h['intro']}</p>
<div class="btns"><a class="btn gold" href="{url(lang, 'contact')}">{I['quote']}{u['quote']}</a><a class="btn line" href="tel:{PHONE_TEL}">{I['phone']}<span class="ltr">{PHONE_DISPLAY}</span></a></div>
<div class="heromet">{met}</div></div></section>
<section><div class="wrap"><div class="shead"><div><span class="eyebrow">{h['t_e']}</span><h2>{h['t_h']}</h2></div><p>{h['t_p']}</p></div><div class="tiles">{tiles}</div></div></section>
<section class="alt"><div class="wrap"><div class="shead"><div><span class="eyebrow">{h['m_e']}</span><h2>{h['m_h']}</h2></div><p>{PAGES['markets']['intro'][lang]}</p></div><div class="mkts">{mk}</div></div></section>
<section><div class="wrap why"><div class="big t3" role="img" aria-label="{u['photo']}"></div>
<div><span class="eyebrow">{h['why_e']}</span><h2 style="font-size:clamp(28px,3.6vw,46px);margin-bottom:24px">{h['why_h']}</h2><ol>{why}</ol></div></div></section>
<section class="alt"><div class="wrap"><div class="shead"><div><span class="eyebrow">{h['p_e']}</span><h2>{h['p_h']}</h2></div></div><div class="steps">{steps}</div></div></section>
<section><div class="wrap"><div class="shead"><div><span class="eyebrow">{h['q_e']}</span><h2>{h['q_h']}</h2></div></div><div class="faq">{faq}</div></div></section>'''
    ld = [{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in h["faq"]]}]
    return body, ld

def body_products(lang):
    u = U[lang]
    sd = side(lang, PAGES["products"]["nav"][lang], [(c["id"], c["name"][lang], [(it["id"], it["name"][lang]) for it in c["items"]]) for c in PROD])
    blocks = ""
    for c in PROD:
        cards = ""
        for it in c["items"]:
            size = BYDRAW if c["id"] == "cnc" else BYPROJ
            cards += f'''<article class="pcard" id="{it['id']}"><div class="ph {it['tex']}"><span>{u['photo']}</span></div><div class="tx">
<h3>{it['name'][lang]}</h3><p>{it['desc'][lang]}</p>
<dl class="specs"><dt>{u['sizes']}</dt><dd>{size[lang]}</dd><dt>{u['thick']}</dt><dd>{BYREQ[lang]}</dd><dt>{u['fins']}</dt><dd>{fins(lang, it['fins'])}</dd></dl></div></article>'''
        blocks += f'<div class="block" id="{c["id"]}"><h2>{c["name"][lang]}</h2><p class="lead">{c["lead"][lang]}</p><div class="pgrid">{cards}</div></div>'
    return phero(lang, "products") + f'<section><div class="wrap withside">{sd}<div>{blocks}</div></div></section>', []

def body_finishes(lang):
    u = U[lang]
    sd = side(lang, PAGES["finishes"]["nav"][lang], [(f["id"], f["name"][lang].split(" (")[0], []) for f in FIN])
    blocks = ""
    for f in FIN:
        aka = " · ".join(f'<span lang="{c}">{f["name"][c].split(" (")[0]}</span>' for c in LANGS if c != lang)
        tags = "".join(f"<li>{x}</li>" for x in f["uses"][lang])
        blocks += f'''<div class="block fdet" id="{f['id']}"><div class="sw {f['tex']}" role="img" aria-label="{u['photo']}"></div><div>
<h2>{f['name'][lang]}</h2><div class="aka">{u['aka']}: {aka}</div><p>{f['desc'][lang]}</p><h3 style="font-size:15px;margin-bottom:10px">{u['uses']}</h3><ul class="tags">{tags}</ul></div></div>'''
    return phero(lang, "finishes") + f'<section><div class="wrap withside">{sd}<div>{blocks}</div></div></section>', []

def body_projects(lang):
    u = U[lang]
    btn = f'<button type="button" data-f="all" aria-pressed="true">{u["all"]}</button>' + "".join(f'<button type="button" data-f="{m["id"]}" aria-pressed="false">{m["name"][lang]}</button>' for m in MKT)
    cards = ""
    for p in PROJ:
        if "name" in p:
            nm, rows = p["name"][lang], f'<dt>{u["ptype"]}</dt><dd>{p["type"][lang]}</dd><dt>{u["pstone"]}</dt><dd>{p["stone"][lang]}</dd><dt>{u["pyear"]}</dt><dd>{p["year"]}</dd>'
        else:
            nm, rows = u["pname"], f'<dt>{u["ptype"]}</dt><dd>—</dd><dt>{u["pstone"]}</dt><dd>—</dd><dt>{u["pfin"]}</dt><dd>—</dd>'
        cards += f'<article class="proj" data-r="{p["region"]}"><div class="ph {p["tex"]}"></div><div class="tx"><small>{RN[p["region"]][lang]}</small><h3>{nm}</h3><dl>{rows}</dl></div></article>'
    return phero(lang, "projects") + f'<section><div class="wrap"><div class="filters" role="group">{btn}</div><div class="prgrid">{cards}</div></div></section>', []

def body_markets(lang):
    u = U[lang]
    sd = side(lang, PAGES["markets"]["nav"][lang], [(m["id"], m["name"][lang], []) for m in MKT])
    blocks = ""
    for m in MKT:
        pts = "".join(f"<li>{I['check']}<span>{x}</span></li>" for x in m["pts"][lang])
        blocks += f'''<div class="block" id="{m['id']}"><span class="eyebrow">{m['short'][lang]}</span><h2>{m['name'][lang]}</h2><p class="lead">{m['lead'][lang]}</p>
<div class="mdet"><ul>{pts}</ul><div class="box"><h3>{u['mkt_box']}</h3><p>{m['need'][lang]}</p><a class="more" href="{url(lang, 'projects')}#{m['id']}">{PAGES['projects']['nav'][lang]}</a></div></div></div>'''
    return phero(lang, "markets") + f'<section><div class="wrap withside">{sd}<div>{blocks}</div></div></section>', []

def body_contact(lang):
    c = CONTACT[lang]
    return phero(lang, "contact") + f'''<section><div class="wrap"><div class="cgrid">
<div class="cbox"><h3>{c['phone']}</h3><a class="big ltr" href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></div>
<div class="cbox"><h3>{c['addr']}</h3><p>{U[lang]['addr']}</p><p style="margin-top:12px"><a class="more" href="https://maps.google.com/?q=Hebron+Industrial+Zone" rel="noopener" target="_blank">{c['map']}</a></p></div>
<div class="cbox"><h3>{c['send']}</h3><p>{c['send_p']}</p></div>
</div></div></section>''', []

BODIES = {"": body_home, "products": body_products, "finishes": body_finishes, "projects": body_projects, "markets": body_markets, "contact": body_contact}

JS = r"""(()=>{
const b=document.body,h=document.getElementById('top'),d=document.getElementById('drawer'),ob=document.querySelector('[data-open]');
if(b.classList.contains('home')){const f=()=>h.classList.toggle('solid',scrollY>40);addEventListener('scroll',f,{passive:true});f();}
const open=()=>{b.classList.add('menu-open','lock');d.removeAttribute('inert');d.setAttribute('aria-hidden','false');ob.setAttribute('aria-expanded','true');d.querySelector('.dclose').focus();};
const close=()=>{b.classList.remove('menu-open','lock');d.setAttribute('inert','');d.setAttribute('aria-hidden','true');ob.setAttribute('aria-expanded','false');};
ob.addEventListener('click',open);document.querySelectorAll('[data-close]').forEach(x=>x.addEventListener('click',()=>{close();ob.focus();}));
addEventListener('keydown',ev=>{if(ev.key==='Escape'&&b.classList.contains('menu-open')){close();ob.focus();}});
d.querySelectorAll('a').forEach(a=>a.addEventListener('click',close));
const spy=document.querySelector('[data-spy]');
if(spy){const links=[...spy.querySelectorAll('a')],map=new Map(links.map(a=>[a.hash.slice(1),a]));
 const top=links.filter(a=>!a.parentElement.classList.contains('sub'));
 const io=new IntersectionObserver(es=>{es.forEach(en=>{if(en.isIntersecting){const a=map.get(en.target.id);if(!a)return;links.forEach(x=>x.classList.remove('on'));a.classList.add('on');
  let li=a.parentElement;while(li&&li.classList.contains('sub'))li=li.previousElementSibling;const t=li&&li.querySelector('a');if(t){t.classList.add('on');spy.querySelectorAll('.sub').forEach(s=>s.classList.remove('show'));let n=li.nextElementSibling;while(n&&n.classList.contains('sub')){n.classList.add('show');n=n.nextElementSibling;}
  if(getComputedStyle(spy).display==='flex'){spy.scrollTo({left:t.offsetLeft-spy.clientWidth/2+t.offsetWidth/2,behavior:'smooth'});}}}});},{rootMargin:'-30% 0px -60% 0px'});
 map.forEach((a,id)=>{const el=document.getElementById(id);if(el)io.observe(el);});}
const fb=document.querySelectorAll('[data-f]');
if(fb.length){const cards=document.querySelectorAll('.proj');const set=r=>{fb.forEach(x=>x.setAttribute('aria-pressed',x.dataset.f===r));cards.forEach(c=>c.hidden=!(r==='all'||c.dataset.r===r));};
 fb.forEach(x=>x.addEventListener('click',()=>{set(x.dataset.f);history.replaceState(null,'',x.dataset.f==='all'?location.pathname:'#'+x.dataset.f);}));
 const sync=()=>{const r=location.hash.slice(1);set([...fb].some(x=>x.dataset.f===r)?r:'all');};sync();addEventListener('hashchange',sync);}
})();
"""

# ------------------------------------------------------------------ write
urls = []
for lang in LANGS:
    for slug in [""] + ORDER:
        body, ld = BODIES[slug](lang)
        out = ROOT / url(lang, slug).strip("/") / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(shell(lang, slug, body, ld), encoding="utf-8")
(ROOT / "site.js").write_text(JS, encoding="utf-8")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
sm = ""
for slug in [""] + ORDER:
    for lang in LANGS:
        sm += f"<url><loc>{SITE}{url(lang, slug)}</loc>" + "".join(f'<xhtml:link rel="alternate" hreflang="{c}" href="{SITE}{url(c, slug)}"/>' for c in LANGS) + "</url>"
(ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">{sm}</urlset>\n')
print("ok", len(LANGS) * (len(ORDER) + 1), "pages")
