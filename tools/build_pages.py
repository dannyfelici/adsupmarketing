#!/usr/bin/env python3
"""Build the interior pages and keep the header nav the same on every page.

Usage:
    python3 tools/build_pages.py

What it does:
- Writes the hub and service pages defined in PAGES below, using the styles
  from services/seo/index.html so every interior page looks the same.
- Replaces the <header> on services/seo/index.html with the shared header,
  so its Services menu lists every built page.
- Rebuilds tools/budget-planner/ so it picks up the new header.

To add a page to the Services menu, add it to MENU. To add a page, add an
entry to PAGES.
"""
import html
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://adsup.marketing/"
PHONE = "(561) 599-5331"
TEL = "tel:+15615995331"

# Pages listed in the header's Services menu: (path from site root, title, one-line description)
MENU = [
    ("addiction-treatment-marketing/", "Addiction treatment marketing", "How every channel works together for rehabs"),
    ("behavioral-health-marketing/", "Behavioral health marketing", "For PHP, IOP, and residential mental health"),
    ("services/seo/", "Addiction treatment SEO", "Local first, content mapped to the stages of change"),
    ("services/call-tracking-vob-detection/", "Call tracking and VOB detection", "Know which calls became admits"),
    ("tools/budget-planner/", "Census gap planner", "Plan a budget from your census"),
]

# Extra CSS for the Services dropdown. Shared with the homepage.
DROPDOWN_CSS = """
.dd{position:relative;display:inline-block}
.dd>a:after{content:"";display:inline-block;width:6px;height:6px;margin-left:7px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:translateY(-3px) rotate(45deg)}
.ddm{position:absolute;top:100%;left:-18px;padding-top:14px;display:none;z-index:60}
.dd:hover .ddm,.dd:focus-within .ddm{display:block}
.ddm>div{background:#fff;border:1px solid #ECE5D9;border-radius:18px;box-shadow:0 24px 48px -20px rgba(15,27,51,.28);padding:8px;width:330px}
.ddm a{display:block;padding:10px 12px;border-radius:12px;text-decoration:none;color:#0F1B33;font-weight:700;font-size:14.5px;line-height:1.3}
.ddm a span{display:block;font-weight:500;font-size:13px;color:#5E6880;margin-top:2px}
.ddm a:hover,.ddm a[aria-current]{background:#F6F1E8}
.ddm a[aria-current]{color:#1E63C9}
"""


def header(prefix, current=None):
    """Header markup. prefix is the path back to the site root, such as '../../'."""
    items = []
    for path, title, desc in MENU:
        cur = ' aria-current="page"' if path == current else ""
        items.append(f'<a href="{prefix}{path}"{cur}>{title}<span>{desc}</span></a>')
    menu = "\n            ".join(items)
    return f'''<header>
  <nav aria-label="Main">
    <a class="brand" href="{prefix or './'}">
      <img src="{prefix}assets/img/adsup-logo.png" alt="">
      <span>AdsUp Marketing</span>
    </a>
    <div class="navlinks">
      <a class="lnk" href="{prefix}#process">How it works</a>
      <div class="dd">
        <a class="lnk" href="{prefix}#services">Services</a>
        <div class="ddm">
          <div>
            {menu}
          </div>
        </div>
      </div>
      <a class="lnk" href="{prefix}#work">Websites</a>
      <a class="lnk" href="{prefix}#serve">Who we serve</a>
      <a class="lnk" href="{prefix}#about">About</a>
      <a class="lnk" href="{prefix}#faq">FAQ</a>
      <a class="lnk" href="{prefix}tools/budget-planner/" style="color:#E2603F">Budget planner</a>
    </div>
    <div style="display:flex;align-items:center;gap:18px">
      <a class="lnk navphone" href="{TEL}" style="font-size:15px;font-weight:700">{PHONE}</a>
      <a class="btn" href="{prefix}contact/">Book a strategy call</a>
    </div>
  </nav>
</header>'''


def footer(prefix):
    def link(path, label):
        built = any(p == path for p, _, _ in MENU)
        return f'<a class="flnk" href="{prefix}{path if built else "#services"}">{label}</a>'
    return f'''<footer>
  <div class="top">
    <div style="flex:1 1 280px;max-width:360px">
      <img src="{prefix}assets/img/adsup-logo.png" alt="AdsUp Marketing, performance marketing company" style="width:96px;height:96px">
      <p style="color:#C3CCDD;font-size:15px;line-height:1.6;margin:16px 0 0">Built by owners and operators, for owners and operators.</p>
    </div>
    <div class="cols">
      <div><div class="h">Services</div>{link("addiction-treatment-marketing/", "Addiction treatment marketing")}{link("behavioral-health-marketing/", "Behavioral health marketing")}{link("services/seo/", "Behavioral health SEO")}{link("services/ppc/", "Behavioral health PPC")}{link("services/website-design/", "Web design &amp; development")}{link("services/call-tracking-vob-detection/", "Call tracking &amp; attribution")}</div>
      <div><div class="h">Company</div><a class="flnk" href="{prefix}#about">About</a><a class="flnk" href="{prefix}#process">How it works</a><a class="flnk" href="{prefix}tools/budget-planner/">Budget planner</a><a class="flnk" href="{prefix}#faq">FAQ</a></div>
      <div><div class="h">Contact</div><a class="flnk" href="{TEL}">{PHONE}</a><a class="flnk" href="{prefix}contact/">[EMAIL]</a></div>
    </div>
  </div>
  <div class="bot"><span>© 2026 AdsUp Marketing</span><span><a class="flnk" href="{prefix or './'}">Home</a></span></div>
</footer>'''


def seo_css():
    s = (ROOT / "services/seo/index.html").read_text()
    css = s[s.index("<style>") + 7:s.index("</style>")]
    if ".dd{" not in css:
        css += DROPDOWN_CSS
    return css


def strip_tags(x):
    return html.unescape(re.sub(r"<[^>]+>", "", x)).strip()


def page_html(p):
    prefix = "../" * p["path"].count("/")
    R = prefix
    crumbs = " &nbsp;/&nbsp; ".join(
        [f'<a href="{R}">Home</a>'] + [f'<a href="{R}{h}">{t}</a>' if h else t for t, h in p["crumbs"]]
    )
    proof = ""
    if p.get("proof"):
        proof = '<div class="proof">' + "".join(f"<div><b>{b}</b><span>{t}</span></div>" for b, t in p["proof"]) + "</div>"
    toc = "\n    ".join(f'<a href="#{i}">{t}</a>' for i, t in p["toc"])
    body = p["body"].replace("{R}", R)
    faqs = "\n      ".join(
        f'<details{" open" if n == 0 else ""}><summary>{q}</summary><p>{a.replace("{R}", R)}</p></details>'
        for n, (q, a) in enumerate(p["faqs"])
    )
    related = ""
    for path, title, desc in p["related"]:
        if any(path == m[0] for m in MENU):
            related += f'<a href="{R}{path}">{title}<span>{desc}</span></a>'
        else:
            related += f'<a class="soon" aria-disabled="true">{title}<span>Coming soon · {desc}</span></a>'
    url = SITE + p["path"]
    graph = [
        {"@type": "Service", "name": p["service_name"], "provider": {"@type": "Organization", "name": "AdsUp Marketing", "url": SITE}, "areaServed": "US", "url": url},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE}] + [
            {"@type": "ListItem", "position": i + 2, "name": t, "item": SITE + (h or p["path"])} for i, (t, h) in enumerate(p["crumbs"])]},
        {"@type": "Person", "name": "Danny Felici", "jobTitle": "Partner", "worksFor": {"@type": "Organization", "name": "AdsUp Marketing"}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": strip_tags(q), "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in p["faqs"]]},
    ]
    schema = json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=1)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(p["title"])}</title>
<meta name="description" content="{html.escape(p["description"])}">
<!-- Staging build: keep it out of search results until launch. -->
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{url}">
<link rel="icon" type="image/png" href="{R}assets/img/adsup-mark.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<script type="application/ld+json">
{schema}
</script>
<style>{CSS}{p.get("css", "")}</style>
</head>
<body>

{header(R, p["path"])}

<main>
<section class="hero">
  <div class="wrap">
    <div class="crumbs">{crumbs}</div>
    <span class="eyebrow">{p["eyebrow"]}</span>
    <h1>{p["h1"]}</h1>
    <p class="lede">{p["lede"]}</p>
    <div class="ctas">
      <a class="btn" href="{R}contact/" style="font-size:16px;padding:15px 24px">Book a strategy call</a>
      <a class="ghost" href="{R}tools/budget-planner/">Try the budget planner</a>
    </div>
    {proof}
    <div class="byline"><div class="av">DF</div><div>Written by <strong>Danny Felici</strong>, Partner. Former national director of admissions and contact center operations lead for 15 treatment centers.</div></div>
  </div>
</section>

<div class="wrap body">
  <nav class="toc" aria-label="On this page">
    <p>On this page</p>
    {toc}
    <a href="#faq">FAQ</a>
  </nav>

  <article>
{body}
    <section id="faq">
      <h2>{p["faq_title"]}</h2>
      {faqs}

      <h3>Related</h3>
      <div class="related">{related}</div>
    </section>
  </article>
</div>

<section class="cta" id="contact">
  <div>
    <img src="{R}assets/img/adsup-mark.png" alt="">
    <h2>{p["cta_h2"]}</h2>
    <p>{p["cta_p"]}</p>
    <div class="row">
      <a class="w" href="{R}contact/">Book a strategy call</a>
      <a class="o" href="{TEL}">Call {PHONE}</a>
    </div>
  </div>
</section>
</main>

{footer(R)}

<script>
// Highlight the current section in the on-page menu.
(function(){{
  var links=[].slice.call(document.querySelectorAll('.toc a'));
  if(!('IntersectionObserver' in window)||!links.length)return;
  var map={{}};links.forEach(function(a){{map[a.getAttribute('href').slice(1)]=a}});
  var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{links.forEach(function(a){{a.classList.remove('on')}});var a=map[e.target.id];if(a)a.classList.add('on')}}}})}},{{rootMargin:'-30% 0px -60% 0px'}});
  Object.keys(map).forEach(function(id){{var s=document.getElementById(id);if(s)io.observe(s)}});
}})();
</script>
</body>
</html>
'''



def raw_page_html(p):
    """A page with its own <main>, such as the contact page."""
    R = "../" * p["path"].count("/")
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(p["title"])}</title>
<meta name="description" content="{html.escape(p["description"])}">
<!-- Staging build: keep it out of search results until launch. -->
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{SITE + p["path"]}">
<link rel="icon" type="image/png" href="{R}assets/img/adsup-mark.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<style>{CSS}{p.get("css", "")}</style>
</head>
<body>

{header(R, p["path"])}

{p["main"].replace("{R}", R)}

{footer(R)}
{p.get("script", "")}
</body>
</html>
'''


sys.path.insert(0, str(ROOT / "tools/src"))
from pages_content import PAGES  # noqa: E402
from contact import PAGE as CONTACT  # noqa: E402

CSS = seo_css()

for p in PAGES + [CONTACT]:
    out = ROOT / p["path"] / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(raw_page_html(p) if p.get("raw") else page_html(p))
    print("Wrote", out.relative_to(ROOT))

# Give the hand-written SEO page the shared header, dropdown styles, footer, and live related links.
seo_path = ROOT / "services/seo/index.html"
s = seo_path.read_text()
s = s[:s.index("<header>")] + header("../../", "services/seo/") + s[s.index("</header>") + 9:]
s = s[:s.index("<footer>")] + footer("../../") + s[s.index("</footer>") + 9:]
if ".dd{" not in s:
    s = s.replace("</style>", DROPDOWN_CSS + "</style>", 1)
for path, title in [("../../addiction-treatment-marketing/", "Addiction treatment marketing"),
                    ("../call-tracking-vob-detection/", "Call tracking and VOB detection")]:
    s = re.sub(r'<a class="soon" aria-disabled="true">' + re.escape(title) + r'<span>Coming soon · ',
               f'<a href="{path}">{title}<span>', s)
s = s.replace('href="#contact"', 'href="../../contact/"')
seo_path.write_text(s)
print("Updated services/seo/index.html")

subprocess.run([sys.executable, str(ROOT / "tools/build_budget_planner.py")], check=True)
