"""Génère les versions web des visuels de la boutique.

Lit les PNG originaux de assets/merch/ (jamais modifiés) et écrit dans
assets/merch/web/ une version WebP et une version PNG de repli, redimensionnées
à 600 px de large (ratio conservé, transparence conservée).

Usage (depuis la racine du dépôt) :  python bin/merch_web.py
Nécessite Pillow (pip install pillow).
"""

from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "assets" / "merch"
DST = SRC / "web"
WIDTH = 600

EXPECTED = [
    "corbeau-averti-fier",
    "corbeau-averti-mefiant",
    "corbeau-averti-comble",
    "corbeau-averti-fier-sticker",
    "corbeau-averti-mefiant-sticker",
    "corbeau-averti-comble-sticker",
    "tshirt-poitrine-250x275mm",
    "mug-tour-200x85mm",
    "badge-70x70mm-fond-perdu",
]


def main() -> None:
    DST.mkdir(parents=True, exist_ok=True)
    missing = []
    for name in EXPECTED:
        src = SRC / f"{name}.png"
        if not src.exists():
            missing.append(src.name)
            continue
        with Image.open(src) as im:
            im = im.convert("RGBA")
            if im.width > WIDTH:
                height = round(im.height * WIDTH / im.width)
                im = im.resize((WIDTH, height), Image.LANCZOS)
            im.save(DST / f"{name}.webp", "WEBP", quality=85, method=6)
            im.save(DST / f"{name}.png", "PNG", optimize=True)
            print(f"ok  {name}  {im.width}x{im.height}")
    if missing:
        print("\nOriginaux absents de assets/merch/ :")
        for m in missing:
            print(f"  - {m}")


if __name__ == "__main__":
    main()
