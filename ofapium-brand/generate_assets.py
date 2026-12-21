#!/usr/bin/env python3
"""Régénère les visuels Ofapium Office à partir de logo-source.png.
Usage (depuis la racine du dépôt) : python3 ofapium-brand/generate_assets.py"""
import base64, io, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
logo = Image.open(os.path.join(HERE, "logo-source.png")).convert("RGBA")
bbox = logo.getbbox(); logo = logo.crop(bbox)          # rogne les marges transparentes
FONT = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
if not os.path.exists(FONT):
    FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
INK, SUB = (38, 40, 66), (110, 114, 150)

def b64(img):
    b = io.BytesIO(); img.save(b, "PNG"); return base64.b64encode(b.getvalue()).decode()

def intro(w, h):
    s = w / 644
    im = Image.new("RGBA", (w, h), (255, 255, 255, 255))
    d = ImageDraw.Draw(im)
    size = int(104 * s); lg = logo.resize((size, size), Image.LANCZOS)
    im.alpha_composite(lg, (int(48 * s), int(38 * s)))
    f1 = ImageFont.truetype(FONT, int(50 * s)); f2 = ImageFont.truetype(FONT, int(17 * s))
    d.text((int(178 * s), int(50 * s)), "Ofapium Office", font=f1, fill=INK)
    d.text((int(180 * s), int(112 * s)), "Suite bureautique libre", font=f2, fill=SUB)
    return im.convert("RGB")

intro(644, 199).save(os.path.join(HERE, "intro.png"))
intro(990, 306).save(os.path.join(HERE, "intro-highres.png"))

def wordmark(color):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="345.611" height="71.5" viewBox="0 0 345.611 71.5">'
            f'<image width="71.5" height="71.5" xlink:href="data:image/png;base64,{b64(logo.resize((256,256), Image.LANCZOS))}"/>'
            f'<text x="88" y="50" font-family="Inter, Helvetica, Arial, sans-serif" font-weight="600" '
            f'font-size="44" fill="{color}">Ofapium Office</text></svg>')
for name, col in (("logo.svg", "#262842"), ("logo-sc.svg", "#262842"),
                  ("logo_inverted.svg", "#ffffff"), ("logo-sc_inverted.svg", "#ffffff")):
    open(os.path.join(HERE, name), "w").write(wordmark(col))

open(os.path.join(HERE, "about.svg"), "w").write(
    f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
    f'width="372.72406mm" height="354.72815mm" viewBox="0 0 372.72406 354.72815">'
    f'<image x="46" y="30" width="280" height="280" xlink:href="data:image/png;base64,{b64(logo.resize((512,512), Image.LANCZOS))}"/>'
    f'<text x="186.4" y="338" text-anchor="middle" font-family="Inter, Helvetica, Arial, sans-serif" '
    f'font-weight="600" font-size="30" fill="#6b78e0">Ofapium Office</text></svg>')

# Couleurs de la barre de progression (coordonnées pour intro.png 644x199)
open(os.path.join(HERE, "progress.conf"), "w").write(
    'PROGRESSBARCOLOR="107,120,224"\nPROGRESSSIZE="548,6"\nPROGRESSPOSITION="48,168"\n'
    'PROGRESSFRAMECOLOR="107,120,224"\nPROGRESSTEXTCOLOR="38,40,66"\nPROGRESSTEXTBASELINE="160"\n')

# Icônes du bureau Linux (lanceur principal + Start Center)
icons = os.path.join(ROOT, "sysui/desktop/icons/hicolor")
for sizedir in os.listdir(icons):
    base = sizedir.split("@")[0]
    if base == "scalable": continue
    px = int(base.split("x")[0]) * (2 if "@2" in sizedir else 1)
    for n in ("main", "startcenter"):
        p = os.path.join(icons, sizedir, "apps", n + ".png")
        if os.path.exists(p): logo.resize((px, px), Image.LANCZOS).save(p)
        sv = os.path.join(icons, sizedir, "apps", n + ".svg")
        if os.path.exists(sv):
            open(sv, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
              f'width="{px}" height="{px}" viewBox="0 0 {px} {px}"><image width="{px}" height="{px}" '
              f'xlink:href="data:image/png;base64,{b64(logo.resize((max(px,64),)*2, Image.LANCZOS))}"/></svg>')
for n in ("main", "startcenter"):
    sv = os.path.join(icons, "scalable/apps", n + ".svg")
    if os.path.exists(sv):
        open(sv, "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
          f'width="256" height="256" viewBox="0 0 256 256"><image width="256" height="256" '
          f'xlink:href="data:image/png;base64,{b64(logo.resize((256,256), Image.LANCZOS))}"/></svg>')
print("ok")
