#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow", "numpy"]
# ///
"""Applica Flashback, Pellicola e Anni 2000 a copie delle foto della ST500.

Gli originali non vengono mai modificati. Le copie vanno in una cartella "stili"
accanto alle foto; quelle gia' fatte vengono saltate.

  uv run stili-mac/stili.py FOTO_O_CARTELLA...
  uv run stili-mac/stili.py FOTO.JPG --stile flashback --forza 0.7
"""
import argparse
import sys
from pathlib import Path
import numpy as np
from PIL import Image

# Stessi valori di analisi/studio/prove-usb/stili_nuovi.py
X = [0, .06, .15, .24, .34, .44, .54, .64, .73, .83, .93, 1]
STILI = {  # nome: (spostamento Cb, Cr), curva dei toni
    "flashback": ((-6, 2), [.185, .215, .29, .38, .48, .58, .67, .75, .82, .885, .95, .985]),
    "pellicola": ((0, 3), [.125, .155, .235, .325, .425, .53, .625, .715, .79, .865, .94, .985]),
    "anni2000": ((5, -3), X),
}


def applica(img, stile, forza=1.0):
    (cb, cr), y = STILI[stile]
    ingresso = np.arange(256)
    curva = ingresso + forza * (np.interp(ingresso / 255, X, y) * 255 - ingresso)
    tab = np.clip(curva + .5, 0, 255).astype(int).tolist()
    ycc = list(img.convert("RGB").point(tab * 3).convert("YCbCr").split())
    for i, d in ((1, cb), (2, cr)):
        ycc[i] = ycc[i].point([min(255, max(0, round(v + d * forza))) for v in range(256)])
    return Image.merge("YCbCr", ycc)


def trova(percorsi):
    for p in map(Path, percorsi):
        if p.is_dir():
            yield from sorted(f for f in p.iterdir() if f.suffix.lower() in (".jpg", ".jpeg") and not f.name.startswith("."))
        elif p.is_file():
            yield p
        else:
            sys.exit(f"Non trovo {p}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("foto", nargs="+")
    p.add_argument("--stile", choices=[*STILI, "tutti"], default="tutti")
    p.add_argument("--forza", type=float, default=1.0, help="da 0 (originale) a 1 (pieno)")
    p.add_argument("--uscita", type=Path, help='cartella delle copie (predefinita: "stili" accanto alla foto)')
    p.add_argument("--rifai", action="store_true", help="rifa' anche le copie gia' presenti")
    q = p.parse_args()
    if not 0 <= q.forza <= 1:
        p.error("--forza deve stare tra 0 e 1")
    fatte = saltate = errori = 0
    for f in trova(q.foto):
        dest = q.uscita or f.parent / "stili"
        for s in (STILI if q.stile == "tutti" else [q.stile]):
            u = dest / f"{f.stem}-{s}.jpg"
            if u.exists() and (not q.rifai or u.samefile(f)):
                saltate += 1
                continue
            try:
                with Image.open(f) as img:
                    r = applica(img, s, q.forza)
                    extra = {k: img.info[k] for k in ("exif", "icc_profile") if img.info.get(k)}
                dest.mkdir(parents=True, exist_ok=True)
                r.save(u, quality=95, subsampling=0, **extra)
                fatte += 1
                print(u)
            except OSError as e:
                errori += 1
                print(f"ERRORE {f.name}: {e}", file=sys.stderr)
    print(f"{fatte} copie create, {saltate} gia' presenti, {errori} errori.")
    return 1 if errori else 0


if __name__ == "__main__":
    sys.exit(main())
