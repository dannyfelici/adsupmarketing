#!/usr/bin/env python3
"""Rebuild the staging homepage from the Claude design canvas file.

Usage:
    python3 tools/build_from_canvas.py path/to/Main.dc.html

It writes index.html and assets/js/home.js at the repo root. The design's
markup becomes an inert <template>, and assets/js/dc-lite.js renders it.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Uploaded canvas images -> files in assets/img
BLOBS = {
    "663755d5bb7d842703a05334f6da8383": "assets/img/adsup-mark.png",
    "42b5767fb969c15d4796272daa9c1756": "assets/img/adsup-mark.png",
    "2f3006b511bd6f814a5767c6ea01510c": "assets/img/adsup-logo.png",
    "34f4d7c027da1f62a78926706711d06d": "assets/img/adsup-logo.png",
}

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AdsUp Marketing | Performance Marketing for Behavioral Health</title>
<meta name="description" content="AdsUp is a performance marketing agency built by former treatment center operators. Websites, SEO, PPC, and call qualification measured in calls, VOBs, and admits.">
<!-- Staging build: keep it out of search results until launch. -->
<meta name="robots" content="noindex, nofollow">
<link rel="icon" type="image/png" href="assets/img/adsup-mark.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{helmet}
</head>
<body>
<div id="root"></div>
<noscript><p style="padding:24px;font-family:sans-serif">This preview needs JavaScript turned on.</p></noscript>
<template id="app">
{template}
</template>
<script src="assets/js/dc-lite.js"></script>
<script src="assets/js/home.js"></script>
<script>dcLite.mount(Component, document.getElementById('app'), document.getElementById('root'));</script>
</body>
</html>
"""


def main(src: str) -> None:
    text = Path(src).read_text(encoding="utf-8")
    for blob, path in BLOBS.items():
        text = text.replace("/_blob/" + blob, path)

    helmet = re.search(r"<helmet>(.*?)</helmet>", text, re.S).group(1).strip()
    body = re.search(r"<x-dc>(.*?)</x-dc>", text, re.S).group(1)
    body = re.sub(r"<helmet>.*?</helmet>", "", body, flags=re.S).strip()
    script = re.search(r'<script type="text/x-dc"[^>]*>(.*?)</script>', text, re.S).group(1).strip()

    if "/_blob/" in body:
        raise SystemExit("Unmapped /_blob/ image found; add it to BLOBS.")

    (ROOT / "index.html").write_text(HEAD.format(helmet=helmet, template=body), encoding="utf-8")
    (ROOT / "assets/js/home.js").write_text(
        "/* Generated from the design canvas by tools/build_from_canvas.py. */\n" + script + "\n",
        encoding="utf-8",
    )
    print("Wrote index.html and assets/js/home.js")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
