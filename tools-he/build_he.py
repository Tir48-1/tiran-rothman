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
TODAY = datetime.date.today().isoformat()
E = html.escape

# Set to True only after the client in the Alrov appraisal case approves a public reference.
INCLUDE_ALROV = False

EMAIL = "tiran@b-economics.com"
WA = "972526645234"
WA_DISPLAY = "052-664-5234"
LINKEDIN = "https://www.linkedin.com/in/tiran-rothman-01b1836/"
BOOK_URL = "https://link.springer.com/book/10.1007/978-3-030-38847-8"


def be_case(slug):
    return BE + "/client/" + quote(slug) + "/"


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
    "worksFor": {"@type": "Organization", "name": "BEconomics", "url": BE + "/"},
    "alumniOf": [{"@type": "CollegeOrUniversity", "name": "University of Haifa"}],
    "knowsAbout": ["חוות דעת כלכלית", "עד מומחה כלכלי", "תביעות ייצוגיות", "Event Study", "תביעה נגזרת",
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
<meta property="og:type" content="profile">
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
<nav aria-label="ראשי">
<a href="/he/expert-opinion/"{' aria-current="page"' if path == "/he/expert-opinion/" else ""}>חוות דעת לבית משפט</a>
<a href="/startup-valuation/">הערכות שווי</a>
<a href="/research/">מחקר ופרסומים</a>
<a href="{BE}/">BEconomics</a>
<a class="lang" href="/expert-opinions/" lang="en" hreflang="en">English</a>
<a class="cta" href="#contact">יצירת קשר</a>
</nav>
</div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap">
<span>© {datetime.date.today().year} ד"ר טיראן רוטמן. כל הזכויות שמורות.</span>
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
     ["הערכות שווי לחברות טכנולוגיה ומדעי החיים", "SAFE, אג\"ח להמרה וזכויות משקיעים", "סכסוכי שותפים ופירוק שותפויות", "ביקורת על חוות דעת נגדית"]),
]

PROOF = [
    {"featured": True, "title": "תביעה ייצוגית נגד חברה הנסחרת בנאסד\"ק",
     "meta": "Purple Biotech (Nasdaq: PPBT) · הגנה · בית המשפט הכלכלי בתל אביב",
     "text": "השאלה הייתה אם הודעה על ממצאי ועדה מייעצת היא שהפילה את המניה. חוות הדעת שילבה ניתוח אירוע עם ניתוח של אופן הפעולה של ועדות כאלה בחברות מדעי החיים.",
     "result": "יוני 2024: התביעה נדחתה. בית המשפט קיבל את חוות הדעת במלואה ודחה את חוות הדעת של המומחה מטעם התובעים.",
     "url": be_case("חוות-דעת-כלכלית-להגנה-מפני-תביעה-ייצוג-2")},
    {"featured": True, "title": "עדות מומחה בבית משפט באוסטרליה",
     "meta": "חברת אנרגיה ציבורית (ASX) · אישור מחיקה ממסחר ורישום בנאסד\"ק",
     "text": "חוות דעת של כלכלן בינלאומי על ההצדקה הכלכלית למעבר מהבורסה האוסטרלית לנאסד\"ק, לצד הערכת שווי לקראת הרישום.",
     "result": "אחרי העדות, בית המשפט קיבל את חוות הדעת במלואה ואישר את המהלך.",
     "url": be_case("חוות-דעת-כלכלית-לטובת-רישום-מניות-חברה")},
    {"featured": False, "title": "תביעה ייצוגית נגד חברת נדל\"ן ציבורית",
     "meta": "מטעם בעלי מניות (תובעים) · בית המשפט הכלכלי בתל אביב",
     "text": "ניתוח אירוע סביב פעולת החברה וההודעה עליה, כולל נזק ישיר ונזק עקיף בגישת העלות האלטרנטיבית.",
     "result": "נמצאה ירידה משמעותית ומובהקת במחיר המניה. ההליך מתנהל.",
     "url": be_case("חוות-דעת-כלכלית-לטובת-תביעת-חברת-נדלן")},
    {"featured": False, "title": "תביעה ייצוגית נגד חברה דואלית",
     "meta": "הגנה · חברה הנסחרת בתל אביב ובנאסד\"ק",
     "text": "האם החברה הייתה צריכה לחכות לתוצאות ניסוי קליני לפני גיוס ההון? ניתוח של מאות חברות ביוטכנולוגיה ושל התנהגות משקיעים סביב אירועי FDA.",
     "result": "גם אחרי אישור FDA, המניות נוטות לרדת בכ-8% בשלושים ימי המסחר שאחרי האישור. ההליך מתנהל.",
     "url": be_case("חוות-דעת-כלכלית-להגנה-מפני-תביעה-ייצוג")},
    {"featured": False, "title": "תביעת משקיעים: SAFE ואג\"ח להמרה",
     "meta": "חברת טכנולוגיה פרטית · בית המשפט הכלכלי בתל אביב",
     "text": "אילו זכויות מגיעות למשקיעים לפי מבנה ההשקעה, והאם SAFE הוא גיוס הון או גיוס חוב.",
     "result": "מסקנת חוות הדעת: SAFE הוא גיוס הון ולא חוב. ההליך מתנהל.",
     "url": be_case("חוות-דעת-כלכלית-לטובת-חברת-טכנולוגיה-פ")},
]
if INCLUDE_ALROV:
    PROOF.insert(2, {"featured": False, "title": "סעד הערכה בהצעת רכש מלאה",
                     "meta": "אלרוב נדל\"ן ומלונאות · מטעם המבקשת",
                     "text": "חוות דעת על השווי ההוגן של המניה במועד הקובע, מול התמורה ששולמה בהצעת הרכש המלאה.",
                     "result": "השווי ההוגן שנקבע: כ-357.94 ש\"ח למניה, כ-11% מעל התמורה ששולמה.",
                     "url": "https://www.news1.co.il/Archive/001-D-525965-00.html"})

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
    ("מה ההבדל בין מומחה כלכלי לרואה חשבון?",
     "רואה חשבון בודק בעיקר רישום ודיווח: מה נרשם בספרים ואם נרשם נכון. מומחה כלכלי בונה תרחיש נגדי ושואל מה היה קורה אילו: מה היה המחיר בשוק תחרותי, מה היה שווי החברה בלי העסקה, איך משקיעים הגיבו למידע. בתיקים מורכבים לעיתים צריך את שניהם."),
    ("מה זה סעד הערכה?",
     "תביעה לפי סעיף 338 לחוק החברות, שבה בעל מניות שמניותיו נרכשו בהצעת רכש מלאה טוען שהתמורה נמוכה מהשווי ההוגן ומבקש את ההפרש. חוות הדעת הכלכלית קובעת מה היה השווי ההוגן במועד הקובע, בדרך כלל בשיטת היוון תזרימי מזומנים לצד שיטות השוואתיות."),
    ("איך הכלכלה ההתנהגותית עוזרת בבית המשפט?",
     "בשתי דרכים. בתביעות צרכניות היא מסבירה איך מצג מסוים, כמו מחיר ייחוס מנופח או תוספת שמתגלה רק בתשלום, משפיע על החלטות צרכנים בפועל. בהערכות שווי היא חושפת הטיות חוזרות בתחזיות, בעיקר אופטימיות יתר ועיגון למחיר של עסקה קודמת, ומראה כמה השווי רגיש להן."),
    ("כמה זמן לוקח להכין חוות דעת?",
     "תלוי בהיקף הנתונים ובמורכבות השאלה. חוות דעת לשלב הבקשה לאישור תביעה ייצוגית לוקחת בדרך כלל כמה שבועות. כדאי לפנות מוקדם, כדי שיהיה זמן לבדיקות חוסן ולא רק לחישוב."),
]

MEDIA = [
    ("כלכליסט", "\"הרבה מאוד פעמים אנליסטים חוטאים באופטימיות\": על הטיות בהערכות שווי", "https://www.calcalist.co.il/markets/articles/0,7340,L-3743879,00.html"),
    ("TheMarker", "\"כוחה של ברירת המחדל\": טור על כלכלה התנהגותית", "https://themarker.com/opinion/1.3060700"),
    ("גלובס", "\"הקורונה עומדת להראות מי עשה פוילישטיקים\": על זיהוי הונאות חשבונאיות", "https://www.globes.co.il/news/article.aspx?did=1001334148"),
    ("מעריב", "סקר משקיעי הון סיכון: תחזיות להשקעות טכנולוגיות בישראל", "https://www.maariv.co.il/economy/israel/article-1136988"),
    ("Palgrave Macmillan", "Valuations of Early-Stage Companies and Disruptive Technologies (2020)", BOOK_URL),
    ("BrightTalk", "How to Value Start-ups and their Technologies from Cyber to Healthcare", "https://brighttalk.com/webcast/5562/547867"),
]


def build_hub():
    path = "/he/expert-opinion/"
    title = "חוות דעת כלכלית לבית משפט | ד\"ר טיראן רוטמן, מומחה כלכלי"
    desc = ("ד\"ר טיראן רוטמן, מומחה כלכלי לחוות דעת בבתי משפט: תביעות ייצוגיות בניירות ערך, Event Study, "
            "תביעות נגזרות, סעד הערכה, עשיית עושר ותביעות צרכניות. מטעם תובעים, נתבעים ובית המשפט.")

    creds = [
        ("רשימת המומחים של בית המשפט", "משמש מומחה מטעם בית המשפט המחוזי"),
        ("חוות דעת שהתקבלה במלואה", "תביעה ייצוגית נגד חברת נאסד\"ק נדחתה, 2024"),
        ("מחבר ספר על הערכות שווי", "Palgrave Macmillan, 2020"),
        ("PhD בכלכלה התנהגותית, MBA במימון", "מרצה לכלכלה התנהגותית, אוניברסיטת רייכמן"),
    ]
    creds_html = "".join(f"<li><strong>{E(a)}</strong>{E(b)}</li>" for a, b in creds)

    proof_html = "".join(f"""<article class="card{' featured' if p['featured'] else ''}">
<h3>{E(p['title'])}</h3><div class="meta">{E(p['meta'])}</div><p>{E(p['text'])}</p>
<div class="result">{E(p['result'])}</div><a class="more" href="{p['url']}">לפרטי התיק</a></article>""" for p in PROOF)

    areas_html = "".join(f"""<article class="area"><span class="tag">{E(t)}</span><h3>{E(h)}</h3><p>{E(p)}</p>
<ul>{''.join(f'<li>{E(x)}</li>' for x in items)}</ul></article>""" for t, h, p, items in AREAS)

    steps_html = "".join(f"<li><h3>{E(h)}</h3><p>{E(p)}</p></li>" for h, p in STEPS)
    faq_html = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in FAQ)
    media_html = "".join(f'<li><span class="src">{E(s)}</span><a href="{u}" rel="noopener">{E(t)}</a></li>' for s, t, u in MEDIA)

    body = f"""
<div class="hero"><div class="wrap">
<p class="crumbs"><a href="/he/">ד"ר טיראן רוטמן</a> / חוות דעת כלכלית לבית משפט</p>
<h1>חוות דעת כלכלית לבית משפט</h1>
<p class="lead">ד"ר טיראן רוטמן הוא מומחה כלכלי ועד מומחה בתביעות ייצוגיות, תביעות נגזרות, סעד הערכה וסכסוכי שווי. חוות דעת מטעם תובעים, מטעם נתבעים, וכמומחה מטעם בית המשפט.</p>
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
<p class="prose" style="color:var(--muted)">מבחר תיקים שבהם הכנתי חוות דעת. הפרטים מבוססים על פרסומים ופסקי דין פומביים, או מוצגים בלי שם הלקוח.</p>
<div class="proof">{proof_html}</div>
</div></section>

<section aria-labelledby="areas-t"><div class="wrap">
<h2 id="areas-t">תחומי חוות הדעת</h2>
<div class="areas">{areas_html}</div>
</div></section>

<section aria-labelledby="edge-t"><div class="wrap prose">
<h2 id="edge-t">היתרון: כלכלה התנהגותית בתוך חוות הדעת</h2>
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
<h2 id="who-t">ד"ר טיראן רוטמן</h2>
<p style="color:var(--muted)">כלכלן, מייסד <a href="{BE}/">BEconomics</a> ומחבר הספר <a href="{BOOK_URL}" rel="noopener">Valuations of Early-Stage Companies and Disruptive Technologies</a> (Palgrave Macmillan, 2020). עוסק בהערכות שווי, אומדן נזק וכלכלה התנהגותית יותר משני עשורים.</p>
<ul class="facts">
<li><strong>מומחה מטעם בית המשפט:</strong> רשום ברשימת המומחים של בית המשפט המחוזי</li>
<li><strong>השכלה:</strong> דוקטורט בכלכלה התנהגותית ו-MBA בהתמחות מימון. חוקר אורח (Visiting Scholar) באוניברסיטת ניו יורק</li>
<li><strong>אקדמיה:</strong> מרצה לכלכלה התנהגותית באוניברסיטת רייכמן. בעבר ראש בית הספר לניהול במרכז האקדמי ויצו חיפה, ומרצה למימון, ניתוח ניירות ערך והערכות שווי</li>
<li><strong>שוק ההון:</strong> מוביל את פעילות Frost &amp; Sullivan בישראל, כולל אנליזות על חברות ציבוריות. בעבר כלכלן ראשי בחברה הנסחרת בנאסד"ק</li>
<li><strong>רישוי:</strong> בעל רישיון מרשות ניירות ערך</li>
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
<ul class="media">{media_html}</ul>
</div></section>

<section id="contact" aria-labelledby="contact-t"><div class="wrap"><div class="contact">
<h2 id="contact-t">יש לכם תיק שצריך בו מומחה כלכלי?</h2>
<p>ספרו לי בקצרה על ההליך, על הצד שאתם מייצגים ועל לוחות הזמנים. אחזור אליכם לשיחת היכרות קצרה, ואבדוק קודם שאין ניגוד עניינים.</p>
<ul class="lines">
<li><a class="btn btn-main" href="mailto:{EMAIL}?subject={quote('פנייה בנושא חוות דעת כלכלית')}">{EMAIL}</a></li>
<li><a class="btn btn-ghost" href="https://wa.me/{WA}" rel="noopener">וואטסאפ {WA_DISPLAY}</a></li>
<li><a class="btn btn-ghost" href="{LINKEDIN}" rel="noopener">LinkedIn</a></li>
</ul>
</div></div></section>
"""

    graph = [
        PERSON,
        {"@type": "WebPage", "@id": DOMAIN + path + "#webpage", "url": DOMAIN + path, "name": title,
         "description": desc, "inLanguage": "he", "about": {"@id": PERSON_ID}, "author": {"@id": PERSON_ID},
         "dateModified": TODAY, "primaryImageOfPage": DOMAIN + "/assets/tiran-rothman-portrait.jpg"},
        {"@type": "Service", "@id": DOMAIN + path + "#service", "name": "חוות דעת כלכלית לבית משפט",
         "alternateName": ["עד מומחה כלכלי", "Economic expert witness"],
         "serviceType": "Economic expert opinion and testimony", "provider": {"@id": PERSON_ID},
         "areaServed": {"@type": "Country", "name": "Israel"}, "url": DOMAIN + path,
         "hasOfferCatalog": {"@type": "OfferCatalog", "name": "תחומי חוות הדעת",
                             "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": h, "description": p}} for _, h, p, _ in AREAS]}},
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
    built = [build_hub()]
    update_sitemap(built)
    update_llms(built)
    print("built", built)
