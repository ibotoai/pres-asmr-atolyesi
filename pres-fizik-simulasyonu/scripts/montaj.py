"""Deneme karelerini tek görsele dizer: python scripts/montaj.py klasor cikti.jpg [genislik]"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw

d = sorted(Path(sys.argv[1]).glob("*.png"))
gw = int(sys.argv[3]) if len(sys.argv) > 3 else 270
ims = [Image.open(p).convert("RGB") for p in d]
gh = int(ims[0].height * gw / ims[0].width)
kol = min(6, len(ims))
sat = (len(ims) + kol - 1) // kol
m = Image.new("RGB", (kol * gw, sat * gh), (40, 40, 40))
for k, (p, im) in enumerate(zip(d, ims)):
    x, y = (k % kol) * gw, (k // kol) * gh
    m.paste(im.resize((gw, gh), Image.LANCZOS), (x, y))
    ImageDraw.Draw(m).text((x + 4, y + 4), p.stem, fill=(255, 220, 0))
m.save(sys.argv[2], quality=90)
