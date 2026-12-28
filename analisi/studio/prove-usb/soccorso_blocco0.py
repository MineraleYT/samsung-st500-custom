#!/usr/bin/env python3
"""Solo se installa_avvio.py --scrivi si interrompe e la macchina e' ANCORA ACCESA: si ricollega al programma gia' in RAM.

  python3 analisi/studio/prove-usb/soccorso_blocco0.py CARTELLA              dice com'e' il blocco 0 (originale, nuovo, altro)
  python3 analisi/studio/prove-usb/soccorso_blocco0.py CARTELLA --originale  rimette il blocco 0 letto prima della scrittura
"""
import struct, sys, time
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent)]
import ripristino as R
W, N = R.W, R.N


def stato(l, c):
    v = open(c / "prima.bin", "rb").read(N.DATI), open(c / "prima-extra.bin", "rb").read(0x400); n = (c / "blocco0-nuovo.bin").read_bytes()
    a, b = l.blocco(0), l.blocco(0); y = l.chiedi(5, 3, 0, 0x1000, 8000)
    print("due letture uguali:", a == b, "| esiti puliti:", not any(a[2]), "| codici originali:", y == (c / "extra64-0-prima.bin").read_bytes())
    r = "ORIGINALE" if a[:2] == v else "NUOVO" if a[0] + a[1] == n else "ALTRO: NON SPEGNERE"
    print("blocco 0:", r, flush=True); return r, v


def soccorri(l, c, rimetti):
    l.testata(1); r, v = stato(l, c)
    for k in range(3 if rimetti else 0):
        if r == "ORIGINALE": break
        l.d.ctrl_transfer(0x40, 1, 5 << 8 | W.SCRIVI, 0, None, 5000); p = R.pacco(*v, 0)
        for q in range(0, len(p), 0x1000): l.d.write(1, p[q:q + 0x1000], 5000)
        b = b""
        while len(b) < 256: b += bytes(l.d.read(0x81, 256 - len(b), 20000))
        print("scrittura:", W.ESITI.get(struct.unpack_from("<I", b, 12)[0])); r, v = stato(l, c)
    return r


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3) or len(sys.argv) == 3 and sys.argv[2] != "--originale": sys.exit(__doc__)
    import usb.core
    d = next((x for x in usb.core.find(find_all=True, idVendor=0x595) if x.idProduct >> 8 == 0x57), None)
    if d is None: sys.exit("programma non trovato sull'USB. NON SPEGNERE: ricollegare il cavo e riprovare")
    soccorri(N.Lettore(d), Path(sys.argv[1]), len(sys.argv) == 3)
