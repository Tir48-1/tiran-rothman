# -*- coding: utf-8 -*-
"""Builds the static Hebrew expert-opinion pages of tiranrothman.com.

These pages are plain HTML (no app bundle), so they are readable by Google,
Bing and AI crawlers exactly as written. Run:  python3 tools-he/build_he.py
"""
import os, json, html, datetime
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOMAIN = "https://tiranrothman.com"
BE = "https://b-economics.com"
TODAY = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=2))).replace(microsecond=0).isoformat()
E = html.escape


EMAIL = "tiran@b-economics.com"
WA = "972526645234"
WA_DISPLAY = "052-664-5234"
LINKEDIN = "https://www.linkedin.com/in/tiran-rothman-01b1836/"
BOOK_URL = "https://link.springer.com/book/10.1007/978-3-030-38847-8"


def be_case(slug):
    return BE + "/client/" + quote(slug) + "/"


def links_html(links):
    out = []
    for t, u in links:
        rel = "" if u.startswith("/") else ' rel="noopener"'
        out.append(f'<a class="more" href="{u}"{rel}>{E(t)}</a>')
    return " · ".join(out)


TEL = "+972526645234"


def contact_html():
    wa_text = quote("שלום ד\"ר רוטמן, אני פונה בעניין חוות דעת כלכלית לתיק.")
    return f"""<section id="contact" aria-labelledby="contact-t"><div class="wrap"><div class="contact contact-grid">
<div>
<h2 id="contact-t">יש לכם תיק שצריך בו מומחה כלכלי?</h2>
<p>ספרו לי בקצרה על ההליך, על הצד שאתם מייצגים ועל לוחות הזמנים. אחזור אליכם לשיחת היכרות, ואבדוק קודם שאין ניגוד עניינים.</p>
<ul class="lines">
<li><a class="btn btn-main" href="tel:{TEL}">חיוג: {WA_DISPLAY}</a></li>
<li><a class="btn btn-ghost" href="https://wa.me/{WA}?text={wa_text}" rel="noopener">וואטסאפ</a></li>
<li><a class="btn btn-ghost" href="mailto:{EMAIL}?subject={quote('פנייה בנושא חוות דעת כלכלית')}">{EMAIL}</a></li>
<li><a class="btn btn-ghost" href="{LINKEDIN}" rel="noopener">LinkedIn</a></li>
</ul>
</div>
<form id="contact-form" class="form" action="https://formsubmit.co/ajax/{EMAIL}" method="POST" novalidate>
<input type="hidden" name="_subject" value="פנייה בנושא חוות דעת כלכלית (tiranrothman.com)">
<input type="hidden" name="_template" value="table">
<input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
<div class="row2">
<label>שם<input name="שם" autocomplete="name" required></label>
<label>טלפון<input name="טלפון" type="tel" autocomplete="tel" dir="ltr"></label>
</div>
<label>אימייל<input name="email" type="email" autocomplete="email" dir="ltr" required></label>
<label>משרד או ארגון<input name="משרד" autocomplete="organization"></label>
<label>על התיק בקצרה<textarea name="הודעה" rows="4" required placeholder="סוג ההליך, הצד שאתם מייצגים, מועד הגשה משוער"></textarea></label>
<button class="btn btn-main" type="submit">שליחה</button>
<p class="form-status" role="status" aria-live="polite"></p>
</form>
</div></div></section>
<script>
(function(){{var f=document.getElementById('contact-form');if(!f)return;var st=f.querySelector('.form-status');
f.addEventListener('submit',function(e){{e.preventDefault();if(f._honey&&f._honey.value)return;
if(!f.checkValidity()){{st.className='form-status err';st.textContent='נא למלא שם, אימייל ותיאור קצר.';return;}}
var b=f.querySelector('button');b.disabled=true;st.className='form-status';st.textContent='שולח...';
fetch(f.action,{{method:'POST',body:new FormData(f),headers:{{Accept:'application/json'}}}}).then(function(r){{if(!r.ok)throw 0;return r.json();}})
.then(function(){{f.reset();st.className='form-status ok';st.textContent='ההודעה נשלחה. אחזור אליכם בהקדם.';}})
.catch(function(){{st.className='form-status err';st.innerHTML='ההודעה לא נשלחה. אפשר לכתוב ל-<a href="mailto:{EMAIL}">{EMAIL}</a> או בוואטסאפ.';}})
.finally(function(){{b.disabled=false;}});}});}})();
</script>"""


HE_NAV = [
    ("/he/expert-opinion/", "חוות דעת לבית משפט"),
    ("/he/valuation/", "הערכות שווי"),
    ("/he/behavioral-finance/", "כלכלה התנהגותית"),
    ("/he/speaking/", "הרצאות"),
    ("/he/book/", "הספר"),
    ("/he/research/", "מחקר ופרסומים"),
]
# Hebrew page -> English counterpart
EN_ALT = {"/he/": "/", "/he/expert-opinion/": "/expert-opinions/", "/he/valuation/": "/startup-valuation/",
          "/he/behavioral-finance/": "/behavioral-finance/", "/he/speaking/": "/speaking/",
          "/he/book/": "/book/", "/he/research/": "/research/"}


def alt_html(path):
    en = EN_ALT.get(path)
    if not en:
        return ""
    return (f'<link rel="alternate" hreflang="he" href="{DOMAIN}{path}">\n'
            f'<link rel="alternate" hreflang="en" href="{DOMAIN}{en}">\n'
            f'<link rel="alternate" hreflang="x-default" href="{DOMAIN}{en}">')


def nav_html(path):
    en = EN_ALT.get(path, "/")
    items = "".join(f'<a href="{h}"' + (' aria-current="page"' if path == h or (h != "/he/" and path.startswith(h)) else "") + f'>{E(t)}</a>' for h, t in HE_NAV)
    return f"""<nav aria-label="ראשי">
{items}
<a class="lang" href="{en}" lang="en" hreflang="en">English</a>
<a class="cta" href="#contact">יצירת קשר</a>
<details class="menu"><summary aria-label="תפריט">תפריט</summary><div class="menu-panel">{items}<a href="{BE}/">BEconomics</a><a href="{en}" lang="en">English</a></div></details>
</nav>"""


LOGO = ('<svg viewBox="0 0 40 40" aria-hidden="true"><defs><linearGradient id="trg" x1="0" y1="0" x2="40" y2="40" '
        'gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#E6F1FB"/><stop offset=".55" stop-color="#5BB4FF"/>'
        '<stop offset="1" stop-color="#6D5BFF"/></linearGradient></defs><rect x=".75" y=".75" width="38.5" height="38.5" '
        'rx="11" fill="#0A1628" stroke="url(#trg)" stroke-width="1.5"/><text x="20" y="25.5" text-anchor="middle" '
        'font-family="Sora,sans-serif" font-size="14" font-weight="700" fill="#E6F1FB">TR</text></svg>')

PERSON_ID = DOMAIN + "/#person"
PERSON = {
    "@type": "Person",
    "@id": PERSON_ID,
    "name": "Dr. Tiran Rothman",
    "alternateName": ["ד\"ר טיראן רוטמן", "טיראן רוטמן", "Tiran Rothman"],
    "givenName": "Tiran", "familyName": "Rothman",
    "jobTitle": "מומחה כלכלי לחוות דעת בבתי משפט",
    "description": "כלכלן ועד מומחה בתביעות ייצוגיות, תביעות נגזרות, סעד הערכה וסכסוכי שווי. מחבר הספר Valuations of Early-Stage Companies and Disruptive Technologies.",
    "url": DOMAIN + "/he/",
    "image": DOMAIN + "/assets/tiran-rothman-portrait.jpg",
    "email": "mailto:" + EMAIL,
    "worksFor": [{"@type": "Organization", "@id": BE + "/#org", "name": "BEconomics", "alternateName": ["B-Economics", "ביאקונומיקס"], "url": BE + "/", "founder": {"@id": PERSON_ID}},
                 {"@type": "Organization", "name": "Frost & Sullivan"}],
    "alumniOf": [{"@type": "CollegeOrUniversity", "name": "University of Haifa"}, {"@type": "CollegeOrUniversity", "name": "Reichman University (IDC Herzliya)"}],
    "affiliation": [{"@type": "CollegeOrUniversity", "name": "Reichman University"}, {"@type": "CollegeOrUniversity", "name": "New York University Stern School of Business"}],
    "hasCredential": {"@type": "EducationalOccupationalCredential", "credentialCategory": "license", "name": "רישיון יועץ השקעות", "recognizedBy": {"@type": "Organization", "name": "רשות ניירות ערך"}},
    "telephone": "+972526645234",
    "knowsAbout": ["חוות דעת כלכלית", "עד מומחה כלכלי", "תביעות ייצוגיות", "תובענות ייצוגיות", "Event Study", "ניתוח אירוע", "הערכות שווי", "תביעה נגזרת",
                   "סעד הערכה", "הערכות שווי", "עשיית עושר ולא במשפט", "כלכלה התנהגותית", "Economic expert witness",
                   "Securities class actions", "Business valuation", "Behavioral economics"],
    "sameAs": [LINKEDIN, BE + "/", BE + "/about-us/", "https://www.researchgate.net/profile/Tiran-Rothman-2",
               "https://www.frost.com/author/tiran-rothman/", BOOK_URL],
}


def shell(path, title, desc, body, ld_graph):
    canonical = DOMAIN + path
    ld = {"@context": "https://schema.org", "@graph": ld_graph}
    return f"""<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="author" content="ד&quot;ר טיראן רוטמן">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<link rel="canonical" href="{canonical}">
{alt_html(path)}
<meta property="og:type" content="website">
<meta property="og:locale" content="he_IL">
<meta property="og:site_name" content="Tiran Rothman">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{DOMAIN}/assets/social-card.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#040A14">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Heebo:wght@300..800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/he/assets/he-pages.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">דילוג לתוכן</a>
<header class="top"><div class="wrap">
<a class="brand" href="/he/">{LOGO}<span>ד"ר טיראן רוטמן</span></a>
{nav_html(path)}
</div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap">
<span>© <span class="yr">{datetime.date.today().year}</span> ד"ר טיראן רוטמן. כל הזכויות שמורות.</span>
<script>document.querySelectorAll(".yr").forEach(e=>e.textContent=new Date().getFullYear())</script>
<span><a href="/he/">דף הבית</a> · <a href="{BE}/">BEconomics: כלכלה התנהגותית וייעוץ</a> · <a href="/">English</a></span>
</div></footer>
</body>
</html>
"""


# ---------------------------------------------------------------- content
AREAS = [
    ("ניירות ערך", "תביעות ייצוגיות בניירות ערך",
     "האם דיווח, הודעה או מחדל של חברה ציבורית הזיזו את מחיר המניה, ובכמה. זו שאלה סטטיסטית וכלכלית, ולא רק משפטית.",
     ["ניתוח אירוע (Event Study) ותשואה חריגה", "קשר סיבתי בין הגילוי לירידת המחיר", "אומדן מספר המניות שניזוקו ושיעור הנזק לקבוצה", "חוות דעת מטעם מבקשים ומטעם חברות נתבעות"]),
    ("תאגידי", "תביעות נגזרות ועסקאות בעלי שליטה",
     "מיזוגים, עסקאות עם בעל השליטה והחלטות דירקטוריון. השאלה היא אם החברה קיבלה תמורה הוגנת, ומה היה מצבה בלי העסקה.",
     ["הוגנות התמורה ופרמיית שליטה", "תרחיש נגדי: מה היה קורה בלי העסקה", "הבחנה בין נזק לחברה לנזק לבעלי המניות", "ביקורת על Fairness Opinion"]),
    ("שווי הוגן", "סעד הערכה והצעות רכש מלאות",
     "תביעה לפי סעיף 338 לחוק החברות, כשבעלי מניות המיעוט טוענים שהתמורה בהצעת הרכש המלאה נמוכה מהשווי ההוגן.",
     ["שווי הוגן במועד הקובע", "היוון תזרימי מזומנים (DCF) ושיטות השוואתיות", "ניכיון מההון העצמי ופער מהשווי בספרים", "ביקורת על הערכת השווי של המציע"]),
    ("תחרות", "עשיית עושר ולא במשפט, קרטלים והסדרים כובלים",
     "כמה הרוויח צד אחד שלא כדין, ומה היה המחיר בשוק תחרותי. התשובה נבנית על תרחיש נגדי מבוסס נתונים.",
     ["אומדן תוספת המחיר (Overcharge)", "מחיר תחרותי ותרחיש נגדי", "רווח שהופק שלא כדין", "אובדן הפצה וזיכיון"]),
    ("צרכנות", "תביעות צרכניות: הטעיה ותמחור",
     "כאן הכלכלה ההתנהגותית היא היתרון. צריך להראות איך המצג השפיע על החלטת הרכישה בפועל, ואז לתרגם את זה לנזק לקבוצה.",
     ["מחיר ייחוס מנופח ומבצעים פיקטיביים", "תמחור חלקי ותוספות חובה בשלב התשלום", "ברירות מחדל, מנויים מתחדשים וביטול מסורבל", "עיגון, מסגור וכימות הנזק הקבוצתי"]),
    ("שווי", "סכסוכי שווי, שותפים ומשקיעים",
     "מחלוקות על גיוסי הון, על זכויות משקיעים ועל שווי חברות טכנולוגיה, כולל מכשירים כמו SAFE ואג\"ח להמרה.",
     ["הערכות שווי לחברות טכנולוגיה ומדעי החיים", "SAFE, אג\"ח להמרה וזכויות משקיעים", "קיפוח בעלי מניות, סכסוכי שותפים ופירוק שותפויות", "אובדן רווחים ונזק עסקי", "ביקורת על חוות דעת נגדית"]),
]

# Public case studies. Every fact here comes from a public source linked on the page.
CASES = [
    {"slug": "kitov-purple-biotech", "kind": "ruling",
     "title": "כיטוב פארמה (Purple Biotech): ייצוגית נגד חברת נאסד\"ק נדחתה",
     "short": "ייצוגית נגד כיטוב פארמה נדחתה",
     "meta": "ת\"צ 23821-02-17 חיות ואח' נ' כיטוב פארמה החזקות בע\"מ ואח' · בית המשפט המחוזי בתל אביב, המחלקה הכלכלית · כב' השופט מגן אלטוביה · 19.6.2024",
     "side": "מטעם החברה ונושאי המשרה (הגנה)",
     "background": "בקשה לאישור תביעה ייצוגית נגד חברת הביומד כיטוב פארמה, הנסחרת בתל אביב ובנאסד\"ק, ונגד נושאי משרה בה. נטען שהחברה כללה פרטים מטעים בדיווחים על ועדה חיצונית לניטור נתונים (DMC) בניסוי קליני שלב 3, ושבעלי המניות ניזוקו כשהפרטים נחשפו בפברואר 2017.",
     "question": "האם למידע על הוועדה לניטור הנתונים הייתה השפעה מהותית על המשקיע הסביר ועל מחיר המניה, והאם יש קשר סיבתי בין הפרטים המטעים לבין ירידת השער.",
     "method": "חוות הדעת בדקה את התנהגות המניות של 78 חברות מדעי החיים שעבורן התכנסה ועדה מייעצת ל-FDA בין השנים 2002 ל-2016, בחלון של 50 ימים לפני ההודעה ו-50 ימים אחריה. גם הודעה דרמטית יחסית של ועדה מייעצת ל-FDA לא הובילה לעלייה משמעותית ורציפה במחיר. במקביל נותחו התנודות במניית החברה עצמה: העליות היו סביב פרסום תוצאות הניסוי, והירידה החדה הייתה סביב הפרסום על מעצר המנכ\"ל, בלי קשר למידע על הוועדה.",
     "outcome": "ד\"ר רוטמן נחקר על חוות דעתו ועמד על מסקנותיו. בית המשפט דחה את חוות הדעת של המומחה מטעם המבקשים, ד\"ר כורש גליל, וקבע שלא ניתן לייחס ולו לכאורה קשר סיבתי בין הפרטים המטעים לבין תנודות השער. הבקשה לאישור התביעה הייצוגית נדחתה.",
     "result": "הבקשה נדחתה. בית המשפט קיבל את חוות הדעת של ד\"ר רוטמן ודחה את חוות הדעת שכנגד.",
     "quotes": [("סעיף 27 לפסק הדין", "מקובלת עליי חוות הדעת של ד\"ר רוטמן לפיה המידע שפרסמה או שלא פרסמה החברה אודות הוועדה החיצונית ואופן עבודתה אינו בגדר עובדה אשר לו המשקיע הסביר בניירות ערך היה יודע אודותיה, היה בכך כדי לשנות באופן משמעותי את מכלול האינפורמציה"),
                ("סעיף 19 לפסק הדין", "בהתחשב באמור בחוות הדעת של ד\"ר רוטמן, נראה כי לא ניתן לייחס ולו לכאורה קשר סיבתי בין הפרטים המטעים בדיווחי החברה בשנת 2015 אודות הוועדה החיצונית ו/או אופן עבודתה לבין העלייה בשער המנייה"),
                ("סעיף 25 לפסק הדין, על המומחה מטעם המבקשים", "איני רואה בכל הכבוד, לסמוך או לקבל את חוות הדעת של ד\"ר כורש גליל"),
                ("סעיף 25(ב) לפסק הדין", "בכך, למעשה מאשר ד\"ר כורש גליל את טענת המומחה רוטמן")],
     "sources": [("פסק הדין המלא (PDF)", "/he/assets/rulings/kitov-pharma-23821-02-17.pdf"),
                 ("פסק הדין באתר משרד עו\"ד FWMK", "https://www.fwmk-law.co.il/wp-content/uploads/2024/06/W6026182-V001_LAW.pdf"),
                 ("דיווח החברה ל-SEC על דחיית הבקשה", "https://www.sec.gov/Archives/edgar/data/1614744/000121390025022192/ea0232483-20f_purple.htm"),
                 ("פסק הדין במאגר גילוי נאות", "https://www.giluy-naot.org.il/verdict/Z0JnBlNV")]},
    {"slug": "levinsky-ofer", "kind": "ruling",
     "title": "לוינסקי-עופר: ייצוגית בניירות ערך אושרה חלקית",
     "short": "תביעה ייצוגית נגד לוינסקי-עופר",
     "meta": "ת\"צ 62995-12-21 · בית המשפט המחוזי בתל אביב, המחלקה הכלכלית · כב' השופט יעקב שרביט · 14.12.2023",
     "side": "מטעם המבקשים (בעלי מניות)",
     "background": "בעלי מניות טענו שלוינסקי-עופר כללה פרטים מטעים בדיווחים על פרויקט התחדשות עירונית בקריית מלאכי, ובהם מצג שלפיו נחתם הסכם מחייב מול הרשות המקומית. אחרי דיווח מיידי מ-26 בדצמבר 2021 מחיר המניה ירד בחדות.",
     "question": "האם הדיווחים המטעים הזיזו את מחיר המניה והאג\"ח, ומה גובה הנזק לבעלי ניירות הערך.",
     "method": "ניתוח אירוע (Event Study) סביב מועדי הדיווח, מבוסס על השערת השוק היעיל. חוות הדעת מצאה קשר ישיר וחזק בין הדיווח לבין ירידת המחיר, ואמדה את הנזק המצרפי בעשרות מיליוני שקלים.",
     "outcome": "המומחה מטעם המשיבים טען שהניתוח לא מפריד בין הדיווח לבין כתבות שפורסמו באותו חלון זמן. בית המשפט קבע שהכתבות תרמו כנראה לחלק מהירידה, אבל לא קיבל את הטענה שניתוח האירוע אינו שמיש. הבקשה לאישור התביעה הייצוגית התקבלה בחלקה, לגבי המצג על הסכם מחייב עם הרשות המקומית. ב-23 בספטמבר 2026 אישר בית המשפט הסדר פשרה שבו החברה תשלם לחברי הקבוצה 4.02 מיליון ש\"ח.",
     "result": "הבקשה אושרה בחלקה, וההליך הסתיים בהסדר פשרה של 4.02 מיליון ש\"ח לטובת חברי הקבוצה.",
     "sources": [("פסק הדין במאגר אפיק ושות'", "https://he.afiklaw.com/caselaw/16004"), ("פסק הדין המאשר את הסדר הפשרה (גילוי נאות)", "https://www.giluy-naot.org.il/verdict/Z0BBrKPV")]},
    {"slug": "nofar-energy", "kind": "filed",
     "title": "נופר אנרג'י: הסתרת התפטרות המנכ\"לים",
     "short": "בקשה לייצוגית נגד נופר",
     "meta": "בקשה לאישור תביעה ייצוגית · בית המשפט המחוזי מרכז-לוד · יוני 2025",
     "side": "מטעם המבקשת (בעלת מניות)",
     "background": "בעלת מניות טענה שנופר ובעל השליטה הסתירו מהמשקיעים את ההתפטרות הצפויה של שני המנכ\"לים, וכן הסכם שהגביל את מכירת המניות שלהם. לטענתה נגרם לציבור בעלי המניות נזק של כ-58.8 מיליון ש\"ח.",
     "question": "מה הייתה ההשפעה של ההודעה על התפטרות המנכ\"לים על מחיר המניה, והאם עיתוי הדיווחים נועד לרכך אותה.",
     "method": "אמידת השפעת ההודעה על מחיר המניה, שנאמדה בכ-4.3%. בנוסף נותח הדפוס ההתנהגותי של תזמון גילוי: חברות שמצמידות הודעה שלילית למידע חיובי כדי להסיט ממנה את תשומת הלב.",
     "outcome": "הבקשה הוגשה ביוני 2025. ההליך מתנהל.",
     "result": "השפעת ההודעה על המניה נאמדה בכ-4.3%. ההליך מתנהל.",
     "sources": [("Ynet, יוני 2025", "https://www.ynet.co.il/economy/article/b1yxaurvex"),
                 ("ספונסר: בקשה לתביעה ייצוגית נגד נופר אנרגיה", "https://www.sponser.co.il/Article.aspx?ArticleId=118721")]},
    {"slug": "alrov-appraisal", "kind": "filed",
     "title": "אלרוב: סעד הערכה אחרי הצעת רכש מלאה",
     "short": "סעד הערכה באלרוב נדל\"ן ומלונאות",
     "meta": "בקשה לסעד הערכה לפי סעיף 338 לחוק החברות · אלרוב נדל\"ן ומלונאות",
     "side": "מטעם המבקשת",
     "background": "המבקשת טענה שהתמורה בהצעת הרכש המלאה, 322.41 ש\"ח למניה, משקפת ניכיון של כ-10% מההון העצמי, ושבחברה שבעל השליטה מחזיק בכ-88% ממניותיה והסחירות בה דלה, מחיר השוק אינו אמת מידה לשווי ההוגן.",
     "question": "מה היה השווי ההוגן של מניית אלרוב במועד הקובע.",
     "method": "הערכת שווי הוגן למועד הקובע, ובחינת הפער בין השווי לבין התמורה ששולמה.",
     "outcome": "חוות הדעת העמידה את השווי ההוגן על כ-357.94 ש\"ח למניה, פער של כ-35.53 ש\"ח (כ-11%) מעל התמורה. ההליך מתנהל.",
     "result": "שווי הוגן של כ-357.94 ש\"ח למניה, כ-11% מעל התמורה ששולמה.",
     "sources": [("News1", "https://www.news1.co.il/Archive/001-D-525965-00.html")]},
    {"slug": "sunny-samsung", "kind": "filed",
     "title": "סאני תקשורת: פגיעה ביבוא המקביל של סמסונג",
     "short": "ייצוגית בתחום התחרות נגד סאני",
     "meta": "ת\"צ 32281-07-26 · בית המשפט המחוזי בתל אביב · 2026",
     "side": "מטעם המבקשים (צרכנים)",
     "background": "הבקשה טוענת שסאני תקשורת סלולרית, יבואנית סמסונג, פגעה ביבוא המקביל של מכשירי סמסונג וניצלה כוח שוק כדי לגבות מחירים מופרזים מהצרכנים, על רקע הודעה של רשות התחרות על עיצום כספי.",
     "question": "האם ההתנהלות המיוחסת לחברה מסוגלת לצמצם את היבוא המקביל ולשמר מחירים גבוהים לצרכן.",
     "method": "ניתוח כלכלת תחרות: השוואה בין תרחיש ההתנהלות בפועל לבין תנאי שוק תחרותי שבו היבוא המקביל מרסן את המחירים.",
     "outcome": "לפי חוות הדעת, ההתנהלות המיוחסת מסוגלת לצמצם את היבוא המקביל באופן מובהק ולשמר רמות מחיר גבוהות. ההליך מתנהל.",
     "result": "חוות הדעת: ההתנהלות מסוגלת לצמצם את היבוא המקביל ולשמר מחירים גבוהים.",
     "sources": [("News1", "https://www.news1.co.il/Archive/001-D-521104-00.html")]},
    {"slug": "bezeq-negbi", "kind": "ruling",
     "title": "בזק: תובענה ייצוגית בניירות ערך שאושרה והסתיימה בפשרה של 8.55 מיליון ש\"ח",
     "short": "ייצוגית נגד בזק: אושרה והסתיימה בפשרה",
     "seo_title": "ייצוגית נגד בזק הסתיימה בפשרה | חוות דעת של ד\"ר רוטמן",
     "meta": "ת\"צ 28270-11-20 נגבי נ' בזק החברה הישראלית לתקשורת בע\"מ · בית המשפט המחוזי בתל אביב, המחלקה הכלכלית · כב' השופטת סיגל יעקבי · 6.3.2026",
     "side": "מטעם התובעת המייצגת (בעלי מניות)",
     "background": "תובענה ייצוגית בניירות ערך נגד בזק ונושאי משרה בה. נטען שהחברה לא דיווחה בזמן על כוונות משרד התקשורת בעניין \"מנויים כפולים\" בחברת הבת בזק בינלאומי, ושהדבר פגע במשקיעים שהחזיקו במניות סביב 30 באוקטובר 2020. ב-3 ביוני 2024 אישר בית המשפט את התובענה כייצוגית בחלקה.",
     "question": "מה היקף הנזק שנגרם לחברי הקבוצה, כפי שהוגדרה בהחלטת האישור.",
     "method": "לאחר אישור התובענה הוגש ב-29 באוקטובר 2024 כתב תביעה מתוקן, ולו צורפה חוות דעת של ד\"ר רוטמן שאמדה את הנזק לחברי הקבוצה בכ-23.6 מיליון ש\"ח.",
     "outcome": "הצדדים פנו לגישור, ובמרץ 2026 אישר בית המשפט הסדר פשרה בסך 8.55 מיליון ש\"ח, שקיבל תוקף של פסק דין.",
     "result": "התובענה אושרה כייצוגית והסתיימה בהסדר פשרה של 8.55 מיליון ש\"ח לטובת חברי הקבוצה.",
     "sources": [("החלטת אישור הסדר הפשרה (lawz)", "https://lawz.co.il/bezeq-ruling-28270-11-20/")]},
    {"slug": "amir-marketing", "kind": "ruling",
     "title": "עמיר שיווק: תובענה ייצוגית בניירות ערך שהסתיימה בפשרה של 2.64 מיליון ש\"ח",
     "short": "ייצוגית נגד עמיר שיווק: הסתיימה בפשרה",
     "seo_title": "ייצוגית נגד עמיר שיווק הסתיימה בפשרה | חוות דעת של ד\"ר רוטמן",
     "seo_desc": "תובענה ייצוגית בניירות ערך נגד עמיר שיווק והשקעות בחקלאות על טעות בדוחות הכספיים. חוות דעת כלכלית של ד\"ר טיראן רוטמן מטעם המבקש. הסתיימה בפשרה של 2.64 מיליון ש\"ח.",
     "meta": "ת\"צ 31635-08-22 שנהב נ' עמיר שיווק והשקעות בחקלאות בע\"מ · בית המשפט המחוזי בתל אביב, המחלקה הכלכלית · כב' השופט מגן אלטוביה · 18.12.2025",
     "side": "מטעם המבקש (בעל מניות)",
     "background": "בעל מניות טען שהדוחות הכספיים של עמיר שיווק שפורסמו ב-19 באוגוסט 2021 כללו מידע מטעה. הטעות נגעה לחברה הכלולה BOL פארמה, שעמיר שיווק מחזיקה בכ-35% ממניותיה: BOL דיווחה על רווח של כ-19 מיליון ש\"ח לשנת 2021, ובהמשך התברר שבגלל טעות בחישוב חוב לספקים הרווח בפועל היה כ-400 אלף ש\"ח בלבד. הטעות נחשפה ב-31 ביולי 2022.",
     "question": "האם המידע המטעה בדוחות הזיז את מחיר המניה, ומה גובה הנזק למשקיעים שרכשו מניות בתקופה שבין הפרסום לגילוי.",
     "method": "ניתוח אירוע (Event Study): תשואת המניה בשבוע שאחרי הדיווח על הטעות, ביחס למדד ת\"א 125. חוות הדעת של ד\"ר רוטמן מטעם המבקש מצאה ירידה של כ-11% ביחס למדד, ותמכה בכך שהיא נגרמה בגלל הדיווח. הנזק לכלל בעלי המניות נאמד בבקשה בכ-46.8 מיליון ש\"ח.",
     "outcome": "הצדדים הגיעו להסדר פשרה בגישור, ובדצמבר 2025 אישר בית המשפט את ההסדר בסך 2.64 מיליון ש\"ח, שקיבל תוקף של פסק דין.",
     "result": "ההליך הסתיים בהסדר פשרה של 2.64 מיליון ש\"ח לטובת חברי הקבוצה.",
     "sources": [("פסק הדין המאשר את הסדר הפשרה (גילוי נאות)", "https://www.giluy-naot.org.il/verdict/7OWzGLm7"), ("מגזין קנאביס, אוגוסט 2022", "https://www.xn--4dbcyzi5a.com/%D7%AA%D7%91%D7%99%D7%A2%D7%94-%D7%99%D7%99%D7%A6%D7%95%D7%92%D7%99%D7%AA-%D7%A2%D7%9C-%D7%A1%D7%9A-46-%D7%9E%D7%99%D7%9C%D7%99%D7%95%D7%9F-%D7%A9%D7%A7%D7%9C-%D7%94%D7%95%D7%92%D7%A9%D7%94-%D7%A0/")]},
    {"slug": "delek-car-hailo", "kind": "filing",
     "title": "דלק רכב והיילו: בקשה לתובענה ייצוגית על הטעיה בדיווחים על שווי השקעה",
     "short": "בקשה לייצוגית נגד דלק רכב (היילו)",
     "seo_title": "בקשה לייצוגית נגד דלק רכב (היילו) | חוות דעת של ד\"ר רוטמן",
     "seo_desc": "בקשה לתובענה ייצוגית נגד דלק רכב על דיווחים על שווי ההשקעה בחברת השבבים היילו, בצירוף חוות דעת כלכלית של ד\"ר טיראן רוטמן.",
     "meta": "בקשה לאישור תובענה ייצוגית נגד דלק רכב · הוגשה ביוני 2026",
     "side": "מטעם המבקש (בעל מניות)",
     "background": "דלק רכב השקיעה בחברת השבבים Hailo כ-58.5 מיליון דולר עד סוף 2025 ומחזיקה ב-12.1% ממניותיה. לפי הבקשה, החברה דיווחה לבורסה ששווי ההשקעה לא ישתנה גם אם המיזוג של היילו עם ספאק ייכשל, ו-69 ימים לאחר מכן דיווחה על כוונה למחוק את מרבית ההשקעה בעקבות כישלון המיזוג.",
     "question": "האם הדיווחים על שווי ההשקעה בהיילו היו מטעים, והאם הם גרמו נזק לבעלי המניות של דלק רכב.",
     "method": "לבקשה צורפה חוות דעת כלכלית של ד\"ר רוטמן מטעם המבקש. לפי הדיווחים בתקשורת, חוות הדעת אומדת את הנזק הכולל לחברי הקבוצה, בעלי המניות שרכשו מניות מיום הדיווח ועד הדיווח על המחיקה, בכ-9.4 מיליון ש\"ח.",
     "outcome": "הבקשה הוגשה לבית המשפט ותלויה ועומדת.",
     "result": "הבקשה תלויה ועומדת.",
     "sources": [("TheMarker: בקשה לתביעה ייצוגית נגד דלק רכב על הטעיה בפרשת ההשקעה בהיילו", "https://www.themarker.com/markets/2026-06-30/ty-article/.premium/0000019f-18cf-d4c7-a39f-7edfc5f60000"), ("ביזפורטל: בקשה לייצוגית נגד דלק רכב, האם המשקיעים הוטעו בפרשת היילו?", "https://www.bizportal.co.il/capitalmarket/news/article/20034866")]}
]

SEC_PURPLE = "https://www.sec.gov/Archives/edgar/data/1614744/000121390025022192/ea0232483-20f_purple.htm"

PROOF = [
    {"featured": True, "title": CASES[0]["title"], "meta": CASES[0]["meta"],
     "text": "השאלה הייתה אם המידע על ועדה לניטור נתונים בניסוי קליני השפיע על המשקיע הסביר. חוות הדעת בחנה 78 חברות מדעי חיים ואת התנודות במניית החברה עצמה.",
     "result": CASES[0]["result"],
     "links": [("לקייס המלא", "/he/expert-opinion/cases/kitov-purple-biotech/"), ("פסק הדין", CASES[0]["sources"][0][1])]},
    {"featured": True, "title": CASES[1]["title"], "meta": CASES[1]["meta"], "text": CASES[1]["question"],
     "result": CASES[1]["result"], "links": [("לקייס המלא", "/he/expert-opinion/cases/levinsky-ofer/"), ("פסק הדין", CASES[1]["sources"][0][1])]},
    {"featured": True, "title": "עדות מומחה בבית משפט באוסטרליה",
     "meta": "חברת אנרגיה ציבורית (ASX) · אישור מחיקה ממסחר ורישום בנאסד\"ק",
     "text": "חוות דעת של כלכלן בינלאומי על ההצדקה הכלכלית למעבר מהבורסה האוסטרלית לנאסד\"ק, לצד הערכת שווי לקראת הרישום.",
     "result": "אחרי העדות, בית המשפט קיבל את חוות הדעת במלואה ואישר את המהלך.",
     "links": [("לפרטי התיק", be_case("חוות-דעת-כלכלית-לטובת-רישום-מניות-חברה"))]},
] + [
    {"featured": False, "title": c["title"], "meta": c["meta"], "text": c["question"], "result": c["result"],
     "links": [("לקייס המלא", f"/he/expert-opinion/cases/{c['slug']}/"), ("מקור", c["sources"][0][1])]} for c in CASES[2:]
] + [
    {"featured": False, "title": "תביעה ייצוגית נגד חברה דואלית",
     "meta": "הגנה · חברה הנסחרת בתל אביב ובנאסד\"ק",
     "text": "האם החברה הייתה צריכה לחכות לתוצאות ניסוי קליני לפני גיוס ההון? ניתוח של מאות חברות ביוטכנולוגיה ושל התנהגות משקיעים סביב אירועי FDA.",
     "result": "גם אחרי אישור FDA, המניות נוטות לרדת בכ-8% בשלושים ימי המסחר שאחרי האישור. ההליך מתנהל.",
     "links": [("לפרטי התיק", be_case("חוות-דעת-כלכלית-להגנה-מפני-תביעה-ייצוג"))]},
    {"featured": False, "title": "תביעת משקיעים: SAFE ואג\"ח להמרה",
     "meta": "חברת טכנולוגיה פרטית · בית המשפט הכלכלי בתל אביב",
     "text": "אילו זכויות מגיעות למשקיעים לפי מבנה ההשקעה, והאם SAFE הוא גיוס הון או גיוס חוב.",
     "result": "מסקנת חוות הדעת: SAFE הוא גיוס הון ולא חוב. ההליך מתנהל.",
     "links": [("לפרטי התיק", be_case("חוות-דעת-כלכלית-לטובת-חברת-טכנולוגיה-פ"))]},
]

STEPS = [
    ("שיחת היכרות ובדיקת ניגוד עניינים", "שיחה קצרה על התיק, על לוחות הזמנים ועל הצד שאני מתבקש לייצג. לפני כל דבר אחר אני בודק שאין ניגוד עניינים."),
    ("הגדרת השאלה הכלכלית", "מתרגמים את הטענה המשפטית לשאלה שאפשר לבדוק: מה בדיוק צריך להוכיח, למועד מה, ובאיזו רמת ודאות."),
    ("נתונים ומתודולוגיה", "בחירת השיטה שמתאימה לשאלה, איסוף נתוני מסחר, דוחות ונתוני שוק, ותיעוד של כל הנחה כך שאפשר יהיה לבדוק אותה."),
    ("טיוטה ובדיקות חוסן", "בדיקה איך התוצאה משתנה כשמשנים הנחות מהותיות. חוות דעת שמחזיקה רק בתרחיש אחד לא תחזיק בחקירה נגדית."),
    ("הגשה, עדות וחקירה נגדית", "הגשת חוות הדעת, מענה לחוות דעת נגדית, ועדות בבית המשפט."),
]

FAQ = [
    ("מהי חוות דעת כלכלית לבית משפט?",
     "חוות דעת כלכלית היא מסמך שמגיש מומחה כלכלי לבית המשפט, ובו הוא עונה על שאלה כלכלית שנויה במחלוקת: מה גובה הנזק, מה היה השווי ההוגן, או אם אירוע מסוים השפיע על מחיר מניה. חוות דעת טובה מציגה שיטה שקופה, מפרידה בין עובדות להנחות, ומראה איך המסקנה משתנה כשההנחות משתנות."),
    ("מתי צריך מומחה כלכלי בתביעה ייצוגית?",
     "כמעט תמיד, כשהטענה נוגעת לנזק כספי לקבוצה. בתביעות ניירות ערך צריך להוכיח שהמידע המטעה השפיע על מחיר המניה ולכמת את הנזק. בתביעות צרכניות צריך להראות שהמצג השפיע על החלטת הרכישה ולתרגם את זה לסכום. כדאי לערב את המומחה כבר לפני הגשת הבקשה לאישור, כי הוא יכול לחזק או להחליש את עילת התביעה."),
    ("האם אתה מכין חוות דעת מטעם תובעים או מטעם נתבעים?",
     "שניהם. הכנתי חוות דעת מטעם חברות ציבוריות שנתבעו בתביעות ייצוגיות ומטעם בעלי מניות שתבעו. אני רשום גם ברשימת המומחים של בית המשפט המחוזי, ומשמש מומחה מטעם בית המשפט. בכל תיק אני בודק קודם שאין ניגוד עניינים."),
    ("מהו Event Study (ניתוח אירוע)?",
     "שיטה סטטיסטית שבודקת אם מחיר מניה זז בגלל אירוע מסוים, ולא בגלל השוק או הענף. אומדים איך המניה מתנהגת בדרך כלל ביחס למדד, ובודקים אם בימים שסביב האירוע הייתה תשואה חריגה מובהקת. זו השיטה המקובלת בבתי המשפט לכימות נזק בתביעות ניירות ערך."),
    ("איך מחשבים נזק בתביעה ייצוגית בניירות ערך?",
     "בשלושה שלבים. קודם מודדים בניתוח אירוע את התשואה החריגה סביב מועד הגילוי, ומפרידים אותה מהשפעות של השוק, של הענף ושל אירועים אחרים. אחר כך קובעים את שיעור הנזק למניה לפי שיטת חסרון הכיס. לבסוף אומדים כמה מניות נרכשו והוחזקו בתקופה הרלוונטית, כלומר את גודל הקבוצה. הגדרת הקבוצה וחלון האירוע משפיעות על התוצאה לא פחות מהחישוב עצמו."),
    ("איך בוחרים מומחה כלכלי לתביעה ייצוגית?",
     "כדאי לבדוק שלושה דברים. ניסיון בתיקים דומים, כולל עדות וחקירה נגדית. הבנה אקדמית של השיטה, כי בתיקי ניירות ערך הוויכוח הוא לרוב על המתודולוגיה. ויכולת להסביר את המסקנה בשפה שבית המשפט מבין. מומחה טוב לא מבטיח תוצאה מראש, ומציג גם את המגבלות של הניתוח."),
    ("כמה עולה חוות דעת כלכלית?",
     "זה תלוי בשאלה, בהיקף הנתונים ובשלב ההליך. חוות דעת לבקשה לאישור תביעה ייצוגית שונה בהיקפה מחוות דעת לשלב ההוכחות או מביקורת על חוות דעת נגדית. אחרי שיחת היכרות קצרה אני נותן הצעה מסודרת, עם היקף עבודה ולוח זמנים."),
    ("מהי חוות דעת נגדית, ומתי צריך אותה?",
     "חוות דעת נגדית מוגשת בתגובה לחוות הדעת של הצד השני, ובוחנת את השיטה, את ההנחות ואת החישוב שלה. בתביעות ייצוגיות היא נפוצה במיוחד בשלב התגובה לבקשת האישור. לעיתים היא מצמצמת משמעותית את הנזק הנטען, גם בלי לפסול את השיטה כולה."),
    ("האם בית המשפט חייב לקבל חוות דעת כלכלית?",
     "לא. בית המשפט שוקל את חוות הדעת לצד שאר הראיות, ובוחן את השיטה, את ההנחות ואת העמידה בחקירה נגדית. לכן חוות דעת שקופה, שמראה איך התוצאה משתנה כשההנחות משתנות, משכנעת יותר מחוות דעת שמציגה מספר אחד בלי הסבר."),
    ("מה ההבדל בין מומחה כלכלי לרואה חשבון?",
     "רואה חשבון בודק בעיקר רישום ודיווח: מה נרשם בספרים ואם נרשם נכון. מומחה כלכלי בונה תרחיש נגדי ושואל מה היה קורה אילו: מה היה המחיר בשוק תחרותי, מה היה שווי החברה בלי העסקה, איך משקיעים הגיבו למידע. בתיקים מורכבים לעיתים צריך את שניהם."),
    ("מה זה סעד הערכה?",
     "תביעה לפי סעיף 338 לחוק החברות, שבה בעל מניות שמניותיו נרכשו בהצעת רכש מלאה טוען שהתמורה נמוכה מהשווי ההוגן ומבקש את ההפרש. חוות הדעת הכלכלית קובעת מה היה השווי ההוגן במועד הקובע, בדרך כלל בשיטת היוון תזרימי מזומנים לצד שיטות השוואתיות."),
    ("איך הכלכלה ההתנהגותית עוזרת בבית המשפט?",
     "בשתי דרכים. בתביעות צרכניות היא מסבירה איך מצג מסוים, כמו מחיר ייחוס מנופח או תוספת שמתגלה רק בתשלום, משפיע על החלטות צרכנים בפועל. בהערכות שווי היא חושפת הטיות חוזרות בתחזיות, בעיקר אופטימיות יתר ועיגון למחיר של עסקה קודמת, ומראה כמה השווי רגיש להן."),
    ("כמה זמן לוקח להכין חוות דעת?",
     "תלוי בהיקף הנתונים ובמורכבות השאלה. חוות דעת לשלב הבקשה לאישור תביעה ייצוגית לוקחת בדרך כלל כמה שבועות. כדאי לפנות מוקדם, כדי שיהיה זמן לבדיקות חוסן ולא רק לחישוב."),
]

OUTLETS = ["TheMarker", "גלובס", "כלכליסט", "ynet", "מעריב", "ערוץ 10", "mako", "גיקטיים", "Palgrave Macmillan"]

def outlets_html():
    return '<p class="seen-k">הופיע ופרסם ב:</p><ul class="outlets" aria-label="כלי תקשורת">' + "".join(f"<li>{E(o)}</li>" for o in OUTLETS) + "</ul>"

MEDIA = [
    ("כלכליסט", "\"הרבה מאוד פעמים אנליסטים חוטאים באופטימיות\": על הטיות בהערכות שווי", "https://www.calcalist.co.il/articles/0,7340,L-3743879,00.html"),
    ("TheMarker", "\"כוחה של ברירת המחדל\": טור על כלכלה התנהגותית", "https://themarker.com/opinion/1.3060700"),
    ("כלכליסט (CTech)", "The dark side of an economic crisis among technology companies: על נזק כלכלי למשקיעים בחברות פרטיות", "https://www.calcalistech.com/ctechnews/article/byvbxk2fq"),
    ("גלובס", "\"הקורונה עומדת להראות מי עשה פוילישטיקים\": על זיהוי הונאות חשבונאיות", "https://www.globes.co.il/news/article.aspx?did=1001334148"),
    ("מעריב", "סקר משקיעי הון סיכון: תחזיות להשקעות טכנולוגיות בישראל", "https://www.maariv.co.il/economy/israel/article-1136988"),
    ("Palgrave Macmillan", "Valuations of Early-Stage Companies and Disruptive Technologies (2020)", BOOK_URL),
    ("BrightTalk", "How to Value Start-ups and their Technologies from Cyber to Healthcare", "https://brighttalk.com/webcast/5562/547867"),
    ("גלובס", "עוד צד של הבועה: איך קובעים את השווי של חברות הקנאביס", "https://www.globes.co.il/news/article.aspx?did=1001274238"),
    ("גלובס", "\"שוק ההון זה לא משחק סכום אפס\": על הערכות שווי בגל ההנפקות", "https://www.globes.co.il/news/article.aspx?did=1001359889"),
    ("גלובס", "פורטפוליו: ד\"ר טיראן רוטמן", "https://www.globes.co.il/news/article.aspx?did=1001242235"),
    ("TheMarker", "המשולש האסטרטגי: מדע, תעשייה, טכנולוגיה (מגזין יועצים)", "https://www.themarker.com/labels/consultant/2020-10-28/ty-article-labels/0000017f-f88f-d460-afff-fbef06280000"),
    ("mako", "שלוש רפורמות לממשלה החדשה: טור של ד\"ר רוטמן", "https://www.mako.co.il/finances-magazine/Article-ba0d736d98ac171027.htm"),
    ("Frost & Sullivan", "Doing Business with the UAE", "https://www.frost.com/frost-perspectives/doing-business-with-the-uae-how-will-the-20-families-that-control-the-uae-economy-interact-with-their-new-ally-israel/"),
    ("גיקטיים", "מיתוג אישי כיתרון של יזמים: ההיבט הפסיכולוגי", "https://www.geektime.co.il/founder-led-branding-seminar-2025/"),
]



GLOSSARY = [
    ("כימות נזק", "תרגום הטענה המשפטית לסכום כסף לקבוצה כולה. בתביעה ייצוגית בניירות ערך זה בדרך כלל שיעור הנזק למניה כפול מספר המניות שניזוקו. בתביעה צרכנית זה הפער בין המחיר ששולם למחיר שהיה משולם בלי המצג."),
    ("ניתוח אירוע (Event Study)", "השיטה הסטטיסטית המקובלת לבדוק אם אירוע, כמו דיווח או גילוי, הזיז את מחיר המניה מעבר לתנועה הרגילה שלה ביחס לשוק ולענף."),
    ("תשואה חריגה", "ההפרש בין התשואה בפועל ביום האירוע לבין התשואה הצפויה לפי מודל השוק. תשואה חריגה מובהקת היא הראיה הכמותית להשפעת המידע."),
    ("חלון האירוע", "מספר ימי המסחר שבהם נמדדת התגובה למידע. בחירת החלון משפיעה על גובה הנזק, ולכן צריך לנמק אותה ולבדוק חלונות חלופיים."),
    ("קשר סיבתי", "השאלה אם הירידה במחיר נבעה מהמידע המטעה עצמו, ולא מאירועים אחרים באותו זמן כמו כתבות, דוחות או תנודות בשוק."),
    ("מהותיות המידע", "האם משקיע סביר היה מייחס למידע חשיבות. בפועל בודקים אם השוק הגיב אליו, ובאיזו עוצמה."),
    ("השערת השוק היעיל וחזקת ההסתמכות", "בשוק יעיל המחיר משקף את המידע הפומבי, ולכן מי שקנה במחיר השוק הסתמך בעקיפין על הדיווחים. זה הבסיס לניהול תביעה ייצוגית בניירות ערך."),
    ("שיטת חסרון הכיס", "השיטה לחישוב נזק בתביעות ניירות ערך לפי פסק הדין בעניין רייכרט: הפער בין המחיר ששולם לבין השווי שהיה למניה אילו המידע הנכון היה ידוע."),
    ("הגדרת הקבוצה", "מי נכלל בקבוצה, למשל רק מי שקנה בין מועד הדיווח למועד הגילוי. ההגדרה קובעת את מספר המניות שניזוקו, ולכן את גובה הנזק."),
    ("תרחיש נגדי", "מה היה קורה אילולא ההתנהגות הנטענת: מחיר בשוק תחרותי, שווי החברה בלי העסקה, או רווחי העסק בלי ההפרה. זה הלב של רוב חוות הדעת הכלכליות."),
    ("תוספת מחיר (Overcharge)", "המחיר העודף שנגבה בגלל קרטל, הסדר כובל או תמחור מטעה, ביחס למחיר התחרותי."),
    ("הטיות התנהגותיות", "עיגון, מסגור, ברירות מחדל ואופטימיות יתר. הן מסבירות למה מצג מסוים משנה החלטות של צרכנים ומשקיעים, ולמה תחזיות של הנהלות נוטות להיות אופטימיות."),
    ("חוות דעת נגדית", "חוות דעת שמגיש הצד השני כדי לערער את השיטה, ההנחות או החישוב. חוות דעת טובה צופה את הטענות האלה מראש ובודקת את עצמה מולן."),
]

def cases_table_html():
    rows = ""
    for c in CASES:
        parts = [x.strip() for x in c["meta"].split("·")]
        rows += (f'<tr><td><a href="/he/expert-opinion/cases/{c["slug"]}/">{E(c["short"])}</a></td>'
                 f'<td>{E(parts[0])}</td><td>{E(" · ".join(parts[1:]))}</td><td>{E(c["side"])}</td><td>{E(c["result"])}</td></tr>')
    return ('<div class="table-wrap"><table class="cases-table"><caption>תיקים שבהם הוגשה חוות דעת של ד"ר רוטמן</caption>'
            '<thead><tr><th>תיק</th><th>מספר ההליך</th><th>בית המשפט ומועד</th><th>מטעם</th><th>תוצאה</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>')

def build_hub():
    path = "/he/expert-opinion/"
    title = "חוות דעת כלכלית לתביעה ייצוגית ולבית משפט | ד\"ר טיראן רוטמן"
    desc = ("מומחה כלכלי לתביעות ייצוגיות: חוות דעת כלכלית, כימות נזק, ניתוח אירוע (Event Study) והיבטים התנהגותיים. "
            "ד\"ר טיראן רוטמן, מטעם תובעים, נתבעים ובית המשפט.")

    creds = [
        ("רשימת המומחים של בית המשפט", "משמש מומחה מטעם בית המשפט המחוזי"),
        ("\"מקובלת עליי חוות הדעת של ד\"ר רוטמן\"", "השופט מגן אלטוביה, ייצוגית נגד כיטוב פארמה נדחתה, 2024"),
        ("מחבר ספר על הערכות שווי", "Palgrave Macmillan, 2020"),
        ("דוקטור לכלכלה, התמחות במימון התנהגותי", "MBA במימון · מרצה לכלכלה התנהגותית, אוניברסיטת רייכמן"),
    ]
    creds_html = "".join(f"<li><strong>{E(a)}</strong>{E(b)}</li>" for a, b in creds)

    proof_html = "".join(f"""<article class="card{' featured' if p['featured'] else ''}">
<h3>{E(p['title'])}</h3><div class="meta">{E(p['meta'])}</div><p>{E(p['text'])}</p>
<div class="result">{E(p['result'])}</div><div class="links">{links_html(p['links'])}</div></article>""" for p in PROOF)

    areas_html = "".join(f"""<article class="area"><span class="tag">{E(t)}</span><h3>{E(h)}</h3><p>{E(p)}</p>
<ul>{''.join(f'<li>{E(x)}</li>' for x in items)}</ul></article>""" for t, h, p, items in AREAS)

    steps_html = "".join(f"<li><h3>{E(h)}</h3><p>{E(p)}</p></li>" for h, p in STEPS)
    faq_html = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in FAQ)
    gloss_html = "".join(f"<div><dt>{E(t)}</dt><dd>{E(d)}</dd></div>" for t, d in GLOSSARY)
    media_html = "".join(f'<li><span class="src">{E(s)}</span><a href="{u}" rel="noopener">{E(t)}</a></li>' for s, t, u in MEDIA)

    body = f"""
<div class="hero"><div class="wrap">
<p class="crumbs"><a href="/he/">ד"ר טיראן רוטמן</a> / חוות דעת כלכלית לבית משפט</p>
<h1>חוות דעת כלכלית לבית משפט ולתביעות ייצוגיות</h1>
<p class="lead">ד"ר טיראן רוטמן (Ph.D., MBA) הוא כלכלן ועד מומחה בתביעות ייצוגיות (תובענות ייצוגיות) בניירות ערך ובצרכנות, תביעות נגזרות, סעד הערכה וסכסוכי שווי. הוא מתמחה בכימות נזק, בניתוח אירוע (Event Study) ובהיבטים ההתנהגותיים של החלטות משקיעים וצרכנים, עם יותר מעשרים שנות ניסיון בכלכלה, מימון והערכות שווי. חוות דעת מטעם תובעים, מטעם נתבעים, וכמומחה מטעם בית המשפט. בית המשפט המחוזי קיבל את חוות דעתו בתיק כיטוב פארמה.</p>
<p class="phone-line">טלפון: <a href="tel:+972526645234">052-6645234</a> · אימייל: <a href="mailto:tiran@b-economics.com">tiran@b-economics.com</a></p>
<div class="btns"><a class="btn btn-main" href="#contact">שיחת היכרות על התיק</a><a class="btn btn-ghost" href="#proof">חוות דעת שהוגשו</a></div>
<ul class="creds">{creds_html}</ul>
</div></div>

<section aria-labelledby="short"><div class="wrap">
<div class="answer"><span class="kicker">התשובה הקצרה</span>
<h2 id="short" style="font-size:1.35rem">מה עושה מומחה כלכלי בהליך משפטי?</h2>
<p>הוא מתרגם שאלה משפטית שנויה במחלוקת לשאלה כלכלית שאפשר לבדוק: האם אירוע הזיז את מחיר המניה, מה היה השווי ההוגן, מה היה המחיר בשוק תחרותי, וכמה נזק נגרם. חוות דעת טובה לא מחפשת את המספר הכי גבוה. היא מציגה שיטה שקופה, מפרידה בין עובדות להנחות ומראה מה קורה לתוצאה כשההנחות משתנות. זה מה שמחזיק בחקירה נגדית.</p>
</div>
</div></section>

<section id="proof" aria-labelledby="proof-t"><div class="wrap">
<h2 id="proof-t">חוות דעת שהוגשו לבתי משפט</h2>
<p class="prose" style="color:var(--muted)">מבחר תיקים שבהם הכנתי חוות דעת. כשהתיק פומבי, מצורף קישור לפסק הדין או לפרסום. תיקים שאינם פומביים מוצגים בלי שם הלקוח.</p>
<div class="proof">{proof_html}</div>
{cases_table_html()}
<p class="prose"><a href="/he/expert-opinion/event-study/">איך בונים ניתוח אירוע (Event Study) לתובענה ייצוגית בניירות ערך: המתודולוגיה המלאה</a></p>
</div></section>

<section aria-labelledby="areas-t"><div class="wrap">
<h2 id="areas-t">תחומי חוות הדעת</h2>
<div class="areas">{areas_html}</div>
</div></section>

<section aria-labelledby="gloss-t"><div class="wrap">
<h2 id="gloss-t">מונחי יסוד בכימות נזק בתביעה ייצוגית</h2>
<p class="prose" style="color:var(--muted)">המונחים שחוזרים כמעט בכל חוות דעת כלכלית בתביעה ייצוגית, ומה כל אחד מהם אומר בפועל.</p>
<dl class="gloss">{gloss_html}</dl>
</div></section>

<section aria-labelledby="edge-t"><div class="wrap prose">
<h2 id="edge-t">היבטים התנהגותיים בתביעה ייצוגית: כלכלה התנהגותית בתוך חוות הדעת</h2>
<p>רוב המחלוקות הכלכליות בבית המשפט הן בסופו של דבר מחלוקות על התנהגות. האם משקיעים הבינו הודעה של חברה? הגיבו אליה מהר מדי, לאט מדי או בעוצמה מוגזמת? האם צרכן שראה "70% הנחה" קנה בגלל ההנחה או למרות המחיר?</p>
<p>מספר מובהק לבדו לא מספיק כדי לענות על השאלות האלה. צריך גם להסביר את ההיגיון הכלכלי: למה האירוע היה אמור להשפיע, ואיך אנשים מגיבים בפועל למידע מסוגו. זה התחום שבו אני חוקר ומלמד, ושילבתי אותו בחוות דעת שהתקבלו בבתי משפט.</p>
<p>אותו עיקרון חל על הערכות שווי. בתחזיות של הנהלות יש שתי הטיות שחוזרות כמעט בכל תיק: אופטימיות יתר, ועיגון למחיר של סבב קודם או של עסקה קודמת. חוות דעת טובה לא מתעלמת מהן. היא מודדת כמה השווי רגיש להן ומציגה את זה לבית המשפט.</p>
</div></section>

<section aria-labelledby="steps-t"><div class="wrap">
<h2 id="steps-t">איך עובדים</h2>
<ol class="steps">{steps_html}</ol>
</div></section>

<section aria-labelledby="who-t"><div class="wrap split">
<div>
<h2 id="who-t">ד"ר טיראן רוטמן (Ph.D., MBA)</h2>
<p style="color:var(--muted)">כלכלן, מייסד <a href="{BE}/">BEconomics</a> ומחבר הספר <a href="{BOOK_URL}" rel="noopener">Valuations of Early-Stage Companies and Disruptive Technologies</a> (Palgrave Macmillan, 2020). עוסק בהערכות שווי, אומדן נזק וכלכלה התנהגותית יותר משני עשורים.</p>
<ul class="facts">
<li><strong>ניסיון:</strong> עשרות רבות של חוות דעת כלכליות שהוגשו לבתי משפט, מטעם תובעים, נתבעים ובית המשפט</li>
<li><strong>מומחה מטעם בית המשפט:</strong> רשום ברשימת המומחים של בית המשפט המחוזי</li>
<li><strong>השכלה:</strong> דוקטור לכלכלה, התמחות במימון התנהגותי. MBA במימון. עמית מחקר במחלקה למימון בבית הספר למנהל עסקים Stern באוניברסיטת ניו יורק. פרסי הצטיינות במחקר, אוניברסיטת חיפה</li>
<li><strong>אקדמיה:</strong> מרצה לכלכלה התנהגותית באוניברסיטת רייכמן. בעבר ראש בית הספר למנהל עסקים, מרצה בכיר, יו"ר ועדת המחקר וחבר המועצה האקדמית במרכז האקדמי ויצו חיפה, ועמית הוראה בחוג לכלכלה באוניברסיטת חיפה</li>
<li><strong>שוק ההון:</strong> סגן נשיא בכיר (EVP) ב-Frost &amp; Sullivan, אחראי על השקעות ופיתוח עסקי גלובלי. בעבר מנכ"ל Frost &amp; Sullivan ישראל, כולל אנליזות על חברות ציבוריות. בעבר כלכלן ראשי בקבוצת אמפל (נאסד"ק: AMPL) ומייסד שותף של חברת הייעוץ במדעי החיים Bioassociate. מעריך שווי ואנליסט לחברות רבות בארץ ובחו"ל, בהן חברות רבות במדעי החיים</li>
<li><strong>הון סיכון:</strong> חבר דירקטוריון במספר חברות טכנולוגיה צעירות ומשקיע אנג'ל בסטארטאפים</li>
<li><strong>אנליזה:</strong> אנליסט ראשי בתוכנית האנליזה של הבורסה לתל אביב מטעם Frost &amp; Sullivan, ומוביל תוכנית הערכות שווי לחברות טכנולוגיה</li>
<li><strong>רישוי:</strong> בעל רישיון יועץ השקעות מטעם רשות ניירות ערך</li>
</ul>
</div>
<img class="portrait" src="/assets/tiran-rothman-portrait.jpg" alt="ד&quot;ר טיראן רוטמן, מומחה כלכלי" width="360" height="450" loading="lazy">
</div></section>

<section aria-labelledby="faq-t"><div class="wrap">
<h2 id="faq-t">שאלות נפוצות</h2>
<div class="faq">{faq_html}</div>
</div></section>

<section aria-labelledby="media-t"><div class="wrap">
<h2 id="media-t">בתקשורת ובפרסומים</h2>
{outlets_html()}
<ul class="media">{media_html}</ul>
</div></section>

{contact_html()}
"""

    graph = [
        PERSON,
        {"@type": "WebPage", "@id": DOMAIN + path + "#webpage", "url": DOMAIN + path, "name": title,
         "description": desc, "inLanguage": "he", "about": {"@id": PERSON_ID}, "author": {"@id": PERSON_ID},
         "dateModified": TODAY, "primaryImageOfPage": DOMAIN + "/assets/tiran-rothman-portrait.jpg",
         "keywords": "חוות דעת כלכלית, תביעה ייצוגית, תובענה ייצוגית, מומחה כלכלי, כלכלן מומחה, עד מומחה כלכלי, כימות נזק, ניתוח אירוע, Event Study, תשואה חריגה, קשר סיבתי, שיטת חסרון הכיס, כלכלה התנהגותית, היבטים התנהגותיים, חוות דעת נגדית, סעד הערכה, תביעה נגזרת"},
        {"@type": "Service", "@id": DOMAIN + path + "#service", "name": "חוות דעת כלכלית לבית משפט",
         "alternateName": ["עד מומחה כלכלי", "מומחה כלכלי לתביעה ייצוגית", "כלכלן מומחה לבית משפט", "חוות דעת כלכלית לתובענה ייצוגית", "כימות נזק בתביעה ייצוגית", "Economic expert witness"],
         "serviceType": "Economic expert opinion and testimony", "provider": {"@id": PERSON_ID},
         "areaServed": {"@type": "Country", "name": "Israel"}, "url": DOMAIN + path,
         "hasOfferCatalog": {"@type": "OfferCatalog", "name": "תחומי חוות הדעת",
                             "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": h, "description": p}} for _, h, p, _ in AREAS]}},
        {"@type": "DefinedTermSet", "@id": DOMAIN + path + "#glossary", "name": "מונחי יסוד בכימות נזק בתביעה ייצוגית", "inLanguage": "he",
         "hasDefinedTerm": [{"@type": "DefinedTerm", "name": t, "description": d} for t, d in GLOSSARY]},
        {"@type": "FAQPage", "@id": DOMAIN + path + "#faq",
         "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "ד\"ר טיראן רוטמן", "item": DOMAIN + "/he/"},
            {"@type": "ListItem", "position": 2, "name": "חוות דעת כלכלית לבית משפט", "item": DOMAIN + path}]},
    ]
    out = os.path.join(ROOT, path.strip("/"), "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(shell(path, title, desc, body, graph))
    return path


def quotes_html(c):
    if not c.get("quotes"):
        return ""
    items = "".join(f'<blockquote class="q"><p>"{E(q)}"</p><cite>{E(w)}</cite></blockquote>' for w, q in c["quotes"])
    return f"<h2>מתוך פסק הדין</h2>{items}"


def build_cases():
    paths = []
    for c in CASES:
        path = f"/he/expert-opinion/cases/{c['slug']}/"
        title = c.get("seo_title") or f"{c['short']} | חוות דעת של ד\"ר רוטמן"
        desc = c.get("seo_desc") or f"{c['short']}: {c['result']}"
        src_html = "".join(f'<li><a href="{u}"' + ('' if u.startswith('/') else ' rel="noopener"') + f'>{E(t)}</a></li>' for t, u in c["sources"])
        others = "".join(f'<li><a href="/he/expert-opinion/cases/{o["slug"]}/">{E(o["title"])}</a></li>' for o in CASES if o is not c)
        status = "פסק דין" if c["kind"] == "ruling" else "בקשה שהוגשה, ההליך מתנהל"
        body = f"""
<div class="hero"><div class="wrap">
<p class="crumbs"><a href="/he/">ד"ר טיראן רוטמן</a> / <a href="/he/expert-opinion/">חוות דעת כלכלית לבית משפט</a> / {E(c['short'])}</p>
<h1 style="font-size:clamp(1.8rem,4vw,2.7rem)">{E(c['title'])}</h1>
<p class="lead">{E(c['meta'])}</p>
</div></div>
<section><div class="wrap prose case-body">
<ul class="case-facts">
<li><strong>תפקיד</strong>{E(c['side'])}</li>
<li><strong>סטטוס</strong>{E(status)}</li>
<li><strong>המומחה</strong>ד"ר טיראן רוטמן</li>
</ul>
<h2>הרקע</h2><p>{E(c['background'])}</p>
<h2>השאלה הכלכלית</h2><p>{E(c['question'])}</p>
<h2>השיטה וחוות הדעת</h2><p>{E(c['method'])}</p>
<h2>מה קרה</h2><p>{E(c['outcome'])}</p>
{quotes_html(c)}
<p class="case-result">{E(c['result'])}</p>
<h2>מקורות</h2><ul>{src_html}</ul>
<p class="disclaimer">הפרטים בעמוד מבוססים על המקורות הפומביים המקושרים. הם אינם מתיימרים לסכם את מלוא טענות הצדדים או את ההליך כולו.</p>
<h2>תיקים נוספים</h2><ul class="more-cases">{others}<li><a href="/he/expert-opinion/">כל תחומי חוות הדעת</a></li></ul>
</div></section>
{contact_html()}
"""
        graph = [
            PERSON,
            {"@type": "Article", "@id": DOMAIN + path + "#article", "headline": c["title"], "description": desc,
             "inLanguage": "he", "author": {"@id": PERSON_ID}, "about": {"@type": "Thing", "name": c["short"]},
             "mainEntityOfPage": DOMAIN + path, "dateModified": TODAY,
             "citation": [(DOMAIN + u if u.startswith("/") else u) for _, u in c["sources"]], "isPartOf": {"@id": DOMAIN + "/he/expert-opinion/#webpage"}},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "ד\"ר טיראן רוטמן", "item": DOMAIN + "/he/"},
                {"@type": "ListItem", "position": 2, "name": "חוות דעת כלכלית לבית משפט", "item": DOMAIN + "/he/expert-opinion/"},
                {"@type": "ListItem", "position": 3, "name": c["short"], "item": DOMAIN + path}]},
        ]
        out = os.path.join(ROOT, path.strip("/"), "index.html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "w", encoding="utf-8").write(shell(path, title, desc, body, graph))
        paths.append(path)
    return paths


def update_sitemap(paths):
    sm_path = os.path.join(ROOT, "sitemap.xml")
    sm = open(sm_path, encoding="utf-8").read()
    for p in paths:
        loc = DOMAIN + p
        if f"<loc>{loc}</loc>" not in sm:
            sm = sm.replace("</urlset>", f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>{TODAY}</lastmod>\n  </url>\n</urlset>")
    open(sm_path, "w", encoding="utf-8").write(sm)


def update_llms(paths):
    p = os.path.join(ROOT, "llms.txt")
    s = open(p, encoding="utf-8").read()
    block = ("\n## Hebrew: economic expert opinions (חוות דעת כלכלית לבית משפט)\n"
             f"- Main page: {DOMAIN}/he/expert-opinion/\n"
             "- Dr. Tiran Rothman is an economic expert witness in Israel: securities class actions (event studies), "
             "derivative actions, appraisal remedy (Companies Law s.338), unjust enrichment and cartel damages, consumer "
             "class actions (deceptive pricing, behavioral economics) and valuation disputes. Listed on the district "
             "court's roster of court-appointed experts. Works for plaintiffs, defendants and the court.\n"
             "- Case example: class action against Purple Biotech (Nasdaq: PPBT) dismissed in June 2024 by the Tel Aviv "
             "Economic Court; the court accepted his expert opinion in full.\n"
             f"- Related firm site: {BE}/ (BEconomics: behavioral economics and consulting)\n")
    if "/he/expert-opinion/" not in s:
        s = s.rstrip() + "\n" + block
    open(p, "w", encoding="utf-8").write(s)


if __name__ == "__main__":
    built = [build_hub()] + build_cases()
    import pages_he
    built += pages_he.build_all()
    update_sitemap(built)
    update_llms(built)
    print("built", built)
