# AdsUp Marketing website (staging)

Staging build of the new adsup.marketing homepage, for team feedback. It's a static site with no build step, so any static host can serve the repo root.

## What's here

- `index.html`: the homepage. The design markup sits in a `<template>` that `assets/js/dc-lite.js` renders.
- `assets/js/home.js`: the page's interactions (hero journey, channel map, search funnel, tabs, FAQ).
- `assets/img/`: AdsUp logo files.
- `tools/build_from_canvas.py`: originally generated `index.html` and `assets/js/home.js` from the Claude design canvas. Since the tabbed websites showcase (Dec 26, 2026), the staging homepage is ahead of the canvas, so edit `index.html` and `assets/js/home.js` directly. Running the script would overwrite those changes.

## Staging rules

- The page has `noindex, nofollow`, and `robots.txt` blocks all crawlers. Remove both at launch.
- Demo website cards use fictional brands. Bracketed text such as `[CLIENT QUOTE]` and `[X]` marks copy that still needs real content.

## Updating from the design canvas

```
python3 tools/build_from_canvas.py path/to/Main.dc.html
```

## Before launch

The page renders in the browser with JavaScript. For production, rebuild it as server-rendered pages (for example, Astro + Keystatic, like the client rebuilds) so search engines and AI crawlers can read the content without running JavaScript.

## Interior pages

- `tools/build_pages.py` builds the hub and service pages from `tools/src/pages_content.py`, gives every interior page the same header (with the Services menu) and footer, and rebuilds the budget planner.
- To add a page: add its copy to `tools/src/pages_content.py`, add it to `MENU` in `tools/build_pages.py` if it belongs in the Services menu, then run `python3 tools/build_pages.py`.
- The homepage's Services menu lives in `index.html`. Update it by hand when `MENU` changes.
