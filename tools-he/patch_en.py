"""Inject a small script into the English SPA pages so the Hebrew toggle does a real page load
to the matching static Hebrew page (the SPA otherwise renders its old client-side /he route)."""
import glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARK = "<!--he-link-fix-->"
JS = MARK + """<script>(function(){var m={"/speaking/":"/he/speaking/","/book/":"/he/book/","/research/":"/he/research/","/behavioral-finance/":"/he/behavioral-finance/","/startup-valuation/":"/he/valuation/","/expert-opinions/":"/he/expert-opinion/"};
document.addEventListener('click',function(e){var a=e.target&&e.target.closest&&e.target.closest('a[href^="/he"]');if(!a)return;e.preventDefault();e.stopImmediatePropagation();var p=location.pathname.replace(/\\/?$/,'/');location.href=m[p]||a.getAttribute('href');},true);})();</script>"""
n = 0
for f in glob.glob(os.path.join(ROOT, "**", "index.html"), recursive=True) + [os.path.join(ROOT, "404.html")]:
    rel = os.path.relpath(f, ROOT)
    if rel.startswith("he" + os.sep) or rel.startswith("tools"):
        continue
    s = open(f, encoding="utf-8").read()
    if MARK in s:
        continue
    s = s.replace("</head>", JS + "</head>", 1)
    open(f, "w", encoding="utf-8").write(s); n += 1
print("patched", n)
