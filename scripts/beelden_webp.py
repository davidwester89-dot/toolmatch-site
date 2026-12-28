#!/usr/bin/env python3
"""Maakt webp van de beelden voor de aankleding:
    python3 scripts/beelden_webp.py site <map met png's van voorbeeldsites_foto.cjs>   -> media/voorbeeldsite/
    python3 scripts/beelden_webp.py scherm <map met png's van schermen.cjs>            -> media/scherm/
    python3 scripts/beelden_webp.py 3d <map met doorzichtige png's, tm-<naam>.png of tmen-<naam>.png>     -> media/3d/ (bijgesneden, schaduw loopt zacht weg)"""
import sys
from multiprocessing import Pool
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFilter

UIT = Path(__file__).resolve().parent.parent / "media"

def vrij(p, doel, breed=1000):
    """Snijdt een 3D-beeld bij tot het onderwerp en laat de schaduw aan de randen verdwijnen."""
    i = Image.open(p).convert("RGBA"); a = i.getchannel("A")
    l, t, r, b = a.point(lambda v: 255 if v > 6 else 0).getbbox(); m = 14
    l, t, r, b = max(0, l - m), max(0, t - m), min(i.width, r + m), min(i.height, b + m)
    i = i.crop((l, t, r, b)); a = i.getchannel("A"); w, h = i.size; q = max(24, w // 26)
    rand = Image.new("L", (w // 4, h // 4), 0); ImageDraw.Draw(rand).rectangle((q // 4, q // 4, w // 4 - q // 4, h // 4 - q // 4), fill=255)
    rand = rand.filter(ImageFilter.GaussianBlur(q / 9)).resize((w, h))
    dicht = a.point(lambda v: 255 if v > 235 else 0)      # het onderwerp zelf blijft altijd helemaal zichtbaar
    i.putalpha(ImageChops.lighter(ImageChops.multiply(a, rand), ImageChops.multiply(a, dicht)))
    if i.width > breed: i = i.resize((breed, round(i.height * breed / i.width)), Image.LANCZOS)
    i.save(doel, quality=84, method=5)

def een(x):
    soort, p = x
    if soort == "3d":
        groep, n = p.stem.split("-", 1)
        if groep == "tmen": n += "-en"
        return vrij(p, UIT / "branche" / f"webshop-{n[1:]}.webp", 1000 if n == "pkop" else 700) if n in ("pkop", "plamp", "pmok", "pklok", "ptas", "pboeken") else vrij(p, UIT / "3d" / f"{n}.webp")
    Image.open(p).convert("RGB").save(UIT / {"site": "voorbeeldsite", "scherm": "scherm"}[soort] / f"{p.stem}.webp", quality=80, method=5)

if __name__ == "__main__":
    soort, map_ = sys.argv[1], Path(sys.argv[2])
    for d in ("3d", "voorbeeldsite", "scherm"): (UIT / d).mkdir(exist_ok=True)
    lijst = [(soort, p) for p in sorted(map_.glob("tm*-*.png" if soort == "3d" else "*.png"))]
    with Pool(3) as pool: pool.map(een, lijst)
    print(soort, len(lijst))
