"""Prepares the site's images from tools/img-src/ (needs Pillow; Playwright and Edge or Chrome for --shots).

    python tools/images.py           resize and convert every source image to WebP, write assets/img/manifest.json
    python tools/images.py --shots   first screenshot the live demos into tools/img-src/ and render the social cards

build.py reads the manifest for image sizes, so run this before it whenever an image changes.
"""

import json
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "tools" / "img-src"
OUT = ROOT / "assets" / "img"

# name: (width, crop to this width/height ratio or None, also write a large "-full" copy)
SPECS = {
    "arnav": (680, 4 / 5, False),
    "cert-automation-anywhere": (720, None, True),
    "cert-nptel-cloud": (720, None, True),
    "cert-efset": (720, None, True),
    "cert-freecodecamp": (720, None, True),
    "cert-udemy-blender": (720, None, True),
    "jlpt-today": (1360, None, False),
    "jlpt-kanji": (1360, None, False),
    "jlpt-lesson": (1360, None, False),
    "jlpt-stats": (1360, None, False),
    "sba-demo": (1600, None, False),
    "docflow-review": (1600, None, False),
}


def source(name):
    for ext in (".png", ".jpg", ".jpeg", ".webp"):
        if (SRC / (name + ext)).exists():
            return SRC / (name + ext)
    return None


def crop(im, ratio):
    w, h = im.size
    if w / h > ratio:  # too wide: keep the middle
        nw = round(h * ratio)
        return im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    nh = round(w / ratio)  # too tall: keep the top, where faces and titles are
    return im.crop((0, 0, w, nh))


def convert():
    OUT.mkdir(parents=True, exist_ok=True)
    manifest = {}
    for name, (width, ratio, full) in SPECS.items():
        src = source(name)
        if not src:
            print("skip (no source):", name)
            continue
        im = Image.open(src).convert("RGB")
        if ratio:
            im = crop(im, ratio)
        if full:
            big = im.copy()
            big.thumbnail((1800, 1800), Image.LANCZOS)
            big.save(OUT / f"{name}-full.webp", "WEBP", quality=82, method=6)
        im.thumbnail((width, width * 3), Image.LANCZOS)
        im.save(OUT / f"{name}.webp", "WEBP", quality=82, method=6)
        manifest[name] = list(im.size)
        print(f"{name}: {im.size[0]}x{im.size[1]}, {(OUT / f'{name}.webp').stat().st_size // 1024} KB")
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=1, sort_keys=True) + "\n", encoding="utf-8")


def shots():
    from playwright.sync_api import sync_playwright

    card = (ROOT / "tools" / "og.html").as_uri()
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge", headless=True)
        page = browser.new_page(viewport={"width": 1200, "height": 750}, device_scale_factor=2, color_scheme="light")
        page.goto("https://arnav-sinha01.github.io/sba-loan-risk/", wait_until="networkidle")
        page.click("[data-example='0']")
        page.wait_for_timeout(400)
        page.screenshot(path=str(SRC / "sba-demo.png"))
        for lang, name in (("en", "og.png"), ("ja", "og-ja.png")):
            og = browser.new_page(viewport={"width": 1200, "height": 630}, device_scale_factor=1)
            og.goto(f"{card}?lang={lang}")
            og.wait_for_timeout(300)
            og.screenshot(path=str(ROOT / "assets" / name))
        icon = browser.new_page(viewport={"width": 180, "height": 180})
        icon.goto((ROOT / "assets" / "favicon.svg").as_uri())
        icon.screenshot(path=str(ROOT / "assets" / "apple-touch-icon.png"))
        browser.close()


if __name__ == "__main__":
    if "--shots" in sys.argv:
        shots()
    convert()
