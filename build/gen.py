"""Generates the three language versions of the home page into ../public.
Edit the strings in L (one dict per language) and run: python3 build/gen.py
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent / "public"
SITE = "https://alsahebstones.com"
PHONE_DISPLAY = "02-2226067"
PHONE_TEL = "+97022226067"

PALETTE = ["#EDE3CF", "#E2D3B4", "#D9C9A8", "#CBB287", "#B8955F", "#E9DFCB", "#D4C3A0"]
PATTERN = [[3,2,4,2],[2,4,3],[4,2,2,3],[2,3,4],[3,4,2,2],[4,3,2]]

def wall():
    rows = []
    for i, r in enumerate(PATTERN):
        spans = "".join(f'<span style="flex:{w};background:{PALETTE[(i*3+j*2)%len(PALETTE)]}"></span>' for j, w in enumerate(r))
        rows.append(f"<div>{spans}</div>")
    return "".join(rows)

L = {
 "ar": dict(dir="rtl", path="/", hreflang="ar",
   title="شركة الصاحب التميمي للحجر | حجر خليلي وكورنيش ونحت سي إن سي — الخليل",
   desc="مصنع حجر طبيعي في الخليل: حجر خليلي بتشطيبات مسمسم وطبزة وطلطيش وموطبة، كورنيش ونعلات شبابيك وأعمدة بالسي إن سي، قص حسب المقاس، توريد للمقاولين والتجار وتصدير.",
   brand="الصاحب التميمي للحجر",
   nav=[("#cnc","الكورنيش والسي إن سي"),("#stone","أنواع الحجر"),("#finishes","التشطيبات"),("#process","طريقة الشغل"),("#contact","تواصل معنا")],
   kicker="مصنع حجر طبيعي · المنطقة الصناعية، الخليل",
   h1="حجر الخليل الأصلي،<br>مقصوص ومنحوت حسب مخططك",
   intro="شركة الصاحب التميمي الصناعية التجارية. بنقص ونشطّب الحجر الخليلي، وبننحت الكورنيش والأعمدة ونعلات الشبابيك بماكينات السي إن سي، للمقاولين والتجار والمشاريع داخل البلاد وللتصدير. حجرنا وصل لمشاريع بأمريكا.",
   cta1="اطلب عرض سعر", cta2="اتصل بالمصنع",
   strip=[("المصدر مباشرة","من مصنعنا بالخليل بدون وسطاء"),("نحت بالسي إن سي","كورنيش وأعمدة وقطع حسب الرسمة"),("قص حسب المقاس","للواجهات والأرضيات والدرج"),("تصدير","حجرنا وصل لأمريكا")],
   cnc_h="الكورنيش والقطع الجاهزة بالسي إن سي",
   cnc_lead="قطع جاهزة للتركيب بتوصل الموقع مقصوصة ومنحوتة حسب المخطط، فبتوفّر على المقاول وقت وعمال بالموقع. ابعتلنا الرسمة أو صورة القطعة، ومننفذها بالزبط.",
   cnc=[("كورنيش","لراس الجدران والواجهات"),("نعلات شبابيك","بكل المقاسات"),("أطراف أبواب ومداخل","إطارات وأقواس"),("أعمدة وتيجان","مستديرة ومربعة"),("درابزين","للدرج والبلكونات"),("قطع ترميم","نسخ تفاصيل قديمة من صورة أو قياس")],
   stone_h="أنواع الحجر", stone_lead="حجر جيري طبيعي من محاجر منطقة الخليل. الألوان والأنواع المتوفرة بتختلف حسب الدفعة، اسألنا عن المتوفر هلأ.",
   stones=[("حجر خليلي أبيض","#EDE3CF","للواجهات، لون فاتح ثابت"),("حجر أصفر","#D9C29A","دافئ ومناسب للفلل"),("حجر بيج ووردي","#E3C9B8","لمسة لونية للواجهات والأقواس"),("حجر للأرضيات والدرج","#C8C3B8","أملس ومجلّى")],
   fin_h="التشطيبات",
   fins=[("مسمسم","سطح منقّط ناعم"),("طبزة","ضرب يدوي بارز"),("طلطيش","خطوط خشنة"),("موطبة","نقر صغير على كل السطح"),("مفجّر","وجه طبيعي خشن"),("أملس ومجلّى","للأرضيات والدرج"),("معتّق","مظهر قديم")],
   proc_h="من المصنع لموقعك",
   steps=[("اختيار الحجر","منختار الكتل حسب اللون والصلابة المطلوبة."),("النشر والقص","ماكينات نشر بتقص بمقاسات المشروع."),("التشطيب والنحت","تشطيب الوجه، والنحت بالسي إن سي حسب الرسمة."),("التغليف والتوصيل","على مشاطيح، للموقع أو للشحن والتصدير.")],
   contact_h="اطلب عرض سعر", contact_lead="ابعتلنا نوع الحجر والكمية والمقاسات أو الرسمة، ومنرد عليك بأسرع وقت.",
   call="اتصل: ", addr="المنطقة الصناعية، بجانب مسلخ البلدية، الخليل، فلسطين",
   foot="© شركة الصاحب التميمي الصناعية التجارية — الخليل"),
 "en": dict(dir="ltr", path="/en/", hreflang="en",
   title="Al-Saheb Al-Tamimi Stone | Hebron Stone, CNC Cornices & Cut-to-Size — Palestine",
   desc="Direct from the quarry region: Hebron and Jerusalem limestone in all finishes, CNC-carved cornices, window sills, columns and balustrades, cut to size for contractors, distributors and export.",
   brand="Al-Saheb Al-Tamimi Stone",
   nav=[("#cnc","CNC & cornices"),("#stone","Stone types"),("#finishes","Finishes"),("#process","How we work"),("#contact","Contact")],
   kicker="Natural stone factory · Industrial Zone, Hebron",
   h1="Authentic Hebron stone,<br>cut and carved to your drawings",
   intro="Al-Saheb Al-Tamimi Industrial & Commercial Co. We cut and finish Hebron limestone and CNC-carve cornices, columns and window sills for contractors, distributors and projects at home and abroad. Our stone has already been shipped to projects in the United States.",
   cta1="Request a quote", cta2="Call the factory",
   strip=[("Direct from source","From our Hebron factory, no middlemen"),("CNC carving","Cornices, columns and custom pieces"),("Cut to size","Facades, floors and stairs"),("Export","Shipped to the United States")],
   cnc_h="CNC cornices and ready-to-install elements",
   cnc_lead="Pieces arrive on site cut and carved to the drawing, saving contractors time and labour. Send us a drawing or a photo of the piece and we will match it.",
   cnc=[("Cornices & coping","For wall tops and facades"),("Window sills","Any size"),("Door & entry surrounds","Frames and arches"),("Columns & capitals","Round and square"),("Balustrades","Stairs and balconies"),("Restoration pieces","Copy historic details from a photo or measurement")],
   stone_h="Stone types", stone_lead="Natural limestone from the Hebron quarry region. Colours vary by batch; ask us what is in stock now.",
   stones=[("Hebron White","#EDE3CF","Facades, consistent light tone"),("Gold","#D9C29A","Warm tone for villas"),("Beige & Pink","#E3C9B8","Accent facades and arches"),("Floor & stair stone","#C8C3B8","Honed and polished")],
   fin_h="Finishes",
   fins=[("Mushamsham","Fine pointed surface"),("Tubza","Hand-dressed, rock-faced"),("Taltish","Rough tooled lines"),("Mutabbe","Bush-hammered texture"),("Split face","Natural rough face"),("Honed & polished","Floors and stairs"),("Antique","Aged look")],
   proc_h="From our factory to your site",
   steps=[("Block selection","Blocks chosen for colour and hardness."),("Sawing & cutting","Cut to your project dimensions."),("Finishing & carving","Surface finish and CNC carving to drawing."),("Crating & delivery","Palletised for site delivery or export.")],
   contact_h="Request a quote", contact_lead="Send the stone type, quantity, sizes or drawing and we will reply as soon as possible.",
   call="Call: ", addr="Industrial Zone, next to the municipal slaughterhouse, Hebron, Palestine",
   foot="© Al-Saheb Al-Tamimi Industrial & Commercial Co. — Hebron"),
 "he": dict(dir="rtl", path="/he/", hreflang="he",
   title="אבן חברון ישירות מהמפעל | קרניזים, ספי חלון ועיבוד CNC — אל-סאחב א-תמימי",
   desc="אבן חברון ישירות מהמפעל בחברון: עיבודי מסמסם, טובזה, טלטיש ומוטבה, קרניזים, ספי חלון, עמודים ומעקות בעיבוד CNC, חיתוך לפי מידה לקבלנים ולסוחרים.",
   brand="אל-סאחב א-תמימי — אבן",
   nav=[("#cnc","קרניזים ו-CNC"),("#stone","סוגי אבן"),("#finishes","עיבודים"),("#process","איך אנחנו עובדים"),("#contact","צור קשר")],
   kicker="מפעל אבן טבעית · אזור התעשייה, חברון",
   h1="אבן חברון מקורית,<br>חתוכה ומעובדת לפי התוכנית שלך",
   intro="חברת אל-סאחב א-תמימי. אנחנו חותכים ומעבדים אבן חברון, ומייצרים קרניזים, עמודים וספי חלון במכונות CNC לקבלנים, לסוחרים ולפרויקטים. האבן שלנו כבר יוצאה לפרויקטים בארצות הברית.",
   cta1="בקשת הצעת מחיר", cta2="התקשרו למפעל",
   strip=[("ישירות מהמקור","מהמפעל בחברון, בלי מתווכים"),("עיבוד CNC","קרניזים, עמודים ופריטים לפי תוכנית"),("חיתוך לפי מידה","חזיתות, ריצוף ומדרגות"),("יצוא","האבן שלנו הגיעה לארה״ב")],
   cnc_h="קרניזים ופריטים מוכנים להתקנה בעיבוד CNC",
   cnc_lead="הפריטים מגיעים לאתר חתוכים ומעובדים לפי התוכנית, וחוסכים לקבלן זמן וידיים עובדות. שלחו תוכנית או תמונה של הפריט ונייצר אותו בדיוק.",
   cnc=[("קרניזים וקופינג","לראש קירות וחזיתות"),("ספי חלון","בכל מידה"),("משקופי כניסה ודלתות","מסגרות וקשתות"),("עמודים וכותרות","עגולים ומרובעים"),("מעקות אבן","למדרגות ולמרפסות"),("פריטי שימור","העתקת פרטים ישנים מתמונה או ממידה")],
   stone_h="סוגי אבן", stone_lead="אבן גיר טבעית מאזור המחצבות של חברון. הגוונים משתנים לפי מנה, שאלו אותנו מה במלאי כעת.",
   stones=[("חברון לבן","#EDE3CF","לחזיתות, גוון בהיר ואחיד"),("צהוב","#D9C29A","גוון חם לווילות"),("בז׳ וורוד","#E3C9B8","להדגשות וקשתות"),("אבן לריצוף ולמדרגות","#C8C3B8","מוחלקת ומלוטשת")],
   fin_h="עיבודים",
   fins=[("מסמסם","משטח עם שקעים קטנים"),("טובזה","סיתות ידני בולט"),("טלטיש","סיתות גס ושטוח"),("מוטבה","שקעים קטנים על כל המשטח"),("מבוקע","פני אבן טבעיים"),("מוחלק ומלוטש","לריצוף ולמדרגות"),("מעותק","מראה עתיק")],
   proc_h="מהמפעל לאתר שלך",
   steps=[("בחירת אבן","בוחרים בלוקים לפי גוון וקשיות."),("ניסור וחיתוך","חיתוך למידות הפרויקט."),("עיבוד ו-CNC","עיבוד פני האבן וכרסום לפי תוכנית."),("אריזה ומשלוח","על משטחים, לאתר או ליצוא.")],
   contact_h="בקשת הצעת מחיר", contact_lead="שלחו סוג אבן, כמות, מידות או תוכנית ונחזור אליכם בהקדם.",
   call="טלפון: ", addr="אזור התעשייה, חברון",
   foot="© אל-סאחב א-תמימי — חברון"),
}

LANG_LABEL = {"ar":"عربي","en":"English","he":"עברית"}

def page(code):
    t = L[code]
    alternates = "".join(f'<link rel="alternate" hreflang="{L[c]["hreflang"]}" href="{SITE}{L[c]["path"]}">' for c in L)
    alternates += f'<link rel="alternate" hreflang="x-default" href="{SITE}/">'
    ld = {"@context":"https://schema.org","@type":"LocalBusiness","name":"شركة الصاحب التميمي الصناعية التجارية",
          "alternateName":["Al-Saheb Al-Tamimi Stone","Al-Saheb Al-Tamimi for Trading Industrial Co."],
          "url":SITE,"telephone":PHONE_TEL,
          "address":{"@type":"PostalAddress","streetAddress":"Industrial Zone","addressLocality":"Hebron","addressCountry":"PS"},
          "description":L["en"]["desc"]}
    nav = "".join(f'<a href="{h}">{x}</a>' for h,x in t["nav"])
    langs = "".join(f'<a href="{L[c]["path"]}" lang="{c}"' + (' aria-current="page"' if c==code else '') + f'>{LANG_LABEL[c]}</a>' for c in L)
    strip = "".join(f"<div><b>{a}</b><span>{b}</span></div>" for a,b in t["strip"])
    cnc = "".join(f'<div class="chip"><b>{a}</b><small>{b}</small></div>' for a,b in t["cnc"])
    stones = "".join(f'<article class="card"><div class="sw" style="background:{c}" role="img" aria-label="{a}"></div><div><h3>{a}</h3><p>{d}</p></div></article>' for a,c,d in t["stones"])
    fins = "".join(f'<div class="chip"><b>{a}</b><small>{b}</small></div>' for a,b in t["fins"])
    steps = "".join(f'<div><em>{i+1}</em><h3>{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate(t["steps"]))
    logo = '<span class="logo" aria-hidden="true"><i style="background:#D9C9A8"></i><i style="background:#B8955F"></i><i style="background:#B8955F"></i><i style="background:#EDE3CF"></i></span>'
    return f"""<!doctype html>
<html lang="{code}" dir="{t['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<link rel="canonical" href="{SITE}{t['path']}">
{alternates}
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:url" content="{SITE}{t['path']}">
<meta property="og:type" content="website">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;600&family=Noto+Kufi+Arabic:wght@700;800&family=Heebo:wght@400;600;800&family=Inter:wght@400;600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<header><div class="wrap bar">
<a class="brand" href="{t['path']}">{logo}{t['brand']}</a>
<nav aria-label="menu">{nav}</nav>
<div class="langs">{langs}</div>
</div></header>
<main>
<div class="wrap hero">
<div>
<div class="kicker">{t['kicker']}</div>
<h1>{t['h1']}</h1>
<p>{t['intro']}</p>
<div class="btns"><a class="btn dark" href="#contact">{t['cta1']}</a><a class="btn" href="tel:{PHONE_TEL}">{t['cta2']}</a></div>
</div>
<div class="wall" role="img" aria-label="stone wall">{wall()}</div>
</div>
<div class="strip"><div class="wrap">{strip}</div></div>
<section id="cnc" class="cnc"><div class="wrap"><h2>{t['cnc_h']}</h2><p class="lead">{t['cnc_lead']}</p><div class="chips">{cnc}</div></div></section>
<section id="stone"><div class="wrap"><h2>{t['stone_h']}</h2><p class="lead">{t['stone_lead']}</p><div class="grid">{stones}</div></div></section>
<section id="finishes" style="padding-top:0"><div class="wrap"><h2>{t['fin_h']}</h2><div class="chips" style="margin-top:20px">{fins}</div></div></section>
<section id="process"><div class="wrap"><h2>{t['proc_h']}</h2><div class="steps" style="margin-top:24px">{steps}</div></div></section>
<section id="contact" class="contact"><div class="wrap">
<h2>{t['contact_h']}</h2><p class="lead">{t['contact_lead']}</p>
<div class="btns"><a class="btn dark" href="tel:{PHONE_TEL}">{t['call']}<span class="ltr">{PHONE_DISPLAY}</span></a></div>
<address>{t['addr']}</address>
</div></section>
</main>
<footer><div class="wrap"><span>{t['foot']}</span><span class="ltr">alsahebstones.com</span></div></footer>
</body>
</html>
"""

for code, t in L.items():
    out = ROOT / t["path"].strip("/") / "index.html" if t["path"] != "/" else ROOT / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page(code), encoding="utf-8")

(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
urls = "".join(f"<url><loc>{SITE}{L[c]['path']}</loc></url>" for c in L)
(ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
(ROOT / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="15" height="15" fill="#D9C9A8"/><rect x="17" width="15" height="15" fill="#B8955F"/><rect y="17" width="15" height="15" fill="#B8955F"/><rect x="17" y="17" width="15" height="15" fill="#1F1B16"/></svg>')
print("ok")
