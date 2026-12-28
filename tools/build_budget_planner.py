"""Build tools/budget-planner/index.html from the shared SEO-page chrome and tools/src/ files."""
import pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
seo = (root/'services/seo/index.html').read_text()
src = root/'tools/src'
css_all = seo[seo.index('<style>')+7:seo.index('</style>')]
base = css_all[:css_all.index('/* body layout */')]
cta = css_all[css_all.index('/* cta + footer */'):css_all.index('@media (max-width:980px)')]
dd = css_all[css_all.index('\n.dd{'):] if '\n.dd{' in css_all else ''
mobile = '@media (max-width:700px){.wrap,header nav{padding-left:20px;padding-right:20px}.navlinks{display:none}.cta>div{padding:56px 24px}}\n'
hdr = seo[seo.index('<header>'):seo.index('</header>')+9].replace(' aria-current="page"', '')
ftr = seo[seo.index('<footer>'):seo.index('</footer>')+9].replace('class="flnk" href="./"', 'class="flnk" href="../../services/seo/"')
html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Treatment Center Census Gap Planner | AdsUp</title>
<meta name="description" content="Plan your treatment center marketing budget from your census. See how many admits and calls you need, and what a realistic monthly investment looks like.">
<!-- Staging build: keep it out of search results until launch. -->
<meta name="robots" content="noindex, nofollow">
<link rel="icon" type="image/png" href="../../assets/img/adsup-mark.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<style>
{base}{cta}
details summary{{cursor:pointer;list-style:none;font-weight:800;padding:18px 0;display:flex;justify-content:space-between}}
details summary::-webkit-details-marker{{display:none}}
details summary:after{{content:"+";font-size:24px;line-height:1;color:#1F6FE0}}
details[open] summary:after{{content:"\\2013"}}
{(src/'budget-planner.css').read_text()}{dd}{mobile}</style>
</head>
<body>
{hdr}
{(src/'budget-planner.body.html').read_text()}
{ftr}
<script>
{(src/'budget-planner.js').read_text()}</script>
</body>
</html>
'''
(root/'tools/budget-planner/index.html').write_text(html)
print('Wrote tools/budget-planner/index.html')
