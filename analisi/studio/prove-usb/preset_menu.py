#!/usr/bin/env python3
"""Sostituisce tre stili del menu della ST500 con preset personali, SOLO in RAM.

  Retro   -> Anni 70     tinta -11/+9, colori spenti (saturazione -2 dello stile)
  Foresta -> Ambra       tinta -8/+7, colori piu' vivi (saturazione +1 dello stile)
  Freddo  -> Anni 2000   tinta +5/-3, curva normale

Le curve 3 (foto) e 9 (anteprima e video) diventano quelle anni '70 dello studio
colore: cambia quindi anche lo stile Morbido. Tutto sparisce allo spegnimento.

Uso: scheda con WDM.txt, cavo collegato, accendere con il tasto Riproduzione, poi
  python3 analisi/studio/prove-usb/preset_menu.py            scrive i preset e passa a Program
  python3 analisi/studio/prove-usb/preset_menu.py --controlla   legge e confronta, non scrive
Alla fine si puo' staccare il cavo. Per tornare agli originali basta spegnere.
"""
import re, struct, subprocess, sys, time
from pathlib import Path

QUI = Path(__file__).resolve().parent
RADICE = QUI.parents[2]
sys.path.insert(0, str(RADICE / "local-research/.deps"))
FIRMA = bytes.fromhex("00000111f1a17904")
TINTE = 0x801FEA3C
CURVE = {0x801D7704: "Photo: from `801d7704`", 0x801D8F04: "Preview and video: from `801d8f04`"}
# numero di stile: nome, Cb, Cr, tinta originale, testi del menu, testo dell'avviso
PRESET = {4: ("Anni 70", -11, 9, (-9, 14), (140, 201), 677),
          3: ("Ambra", -8, 7, (-3, -3), (139, 200), 676),
          5: ("Anni 2000", 5, -3, (12, 0), (141, 202), 678)}


class Stop(Exception):
    pass


class Usb:
    def __init__(self):
        import usb.core, usb.backend.libusb1 as b
        be = b.get_backend() or b.get_backend(find_library=lambda _: "/opt/homebrew/lib/libusb-1.0.dylib")
        self.errore = usb.core.USBError
        self.c = usb.core.find(idVendor=0x1FAB, idProduct=0x4343, backend=be)
        if self.c is None:
            raise Stop("macchina non trovata in modalita' controllo (1fab:4343)")

    def _t(self, *a):
        try:
            r = self.c.ctrl_transfer(*a, timeout=2500)
        except self.errore as e:
            raise Stop(f"errore USB: {e}") from e
        time.sleep(.02)
        return r

    def versione(self): return bytes(self._t(0xC0, 0, 0xF800, 0, 10))
    def tasto(self, p, m): self._t(0x40, 0, 0x0E00 | p, 0, struct.pack("<H", m))
    def scrivi4(self, a, v): self._t(0x40, 0, 0xFA00, 0, struct.pack("<II", a, v))

    def leggi(self, a, n):
        self._t(0x40, 0, 0xF101, 0, struct.pack("<II", a, n))
        r = bytes(self._t(0xC0, 0, 0xF300, 0, n))
        if len(r) != n:
            raise Stop(f"lettura corta a {a:#x}")
        return r


def leggi(c, a, n):
    i = a & ~3; tot = (a + n - i + 3) & ~3
    b = b"".join(c.leggi(i + k, min(1024, tot - k)) for k in range(0, tot, 1024))
    return b[a - i:a - i + n]


def parola(c, a): return struct.unpack("<I", leggi(c, a, 4))[0]


def scrivi(c, a, nuovo):
    """Scrive solo le parole diverse e rilegge tutto."""
    i = a & ~3; fine = (a + len(nuovo) + 3) & ~3
    vecchio = leggi(c, i, fine - i); w = bytearray(vecchio); w[a - i:a - i + len(nuovo)] = nuovo
    k = 0
    for o in range(0, len(w), 4):
        if w[o:o + 4] != vecchio[o:o + 4]:
            c.scrivi4(i + o, struct.unpack_from("<I", w, o)[0]); k += 1
    if leggi(c, i, len(w)) != bytes(w):
        raise Stop(f"rilettura diversa a {a:#x}")
    return k


def curve_nuove():
    t = (RADICE / "analisi/studio/colore.md").read_text(); r = {}
    for a, titolo in CURVE.items():
        blocco = t[t.index(titolo):].split("```")[1]
        p = [int(x, 16) for l in re.findall(r"^[0-9a-f]{3}: (.*)$", blocco, re.M) for x in l.split()]
        if len(p) != 256:
            raise Stop("curva incompleta in colore.md")
        r[a] = struct.pack("<256I", *p)
    return r


def curve_originali():
    import pickle
    d = (RADICE / "analisi/strumenti/fw.bin").read_bytes()
    for va, o, n, _ in pickle.load(open(RADICE / "analisi/strumenti/segs.pkl", "rb")):
        if all(va <= a and a + 1024 <= va + n for a in CURVE) and _ >= 0x102640:
            return {a: d[o + a - va:o + a - va + 1024] for a in CURVE}
    raise Stop("curve originali non trovate nel firmware")


def nomi_attesi():
    """Per ogni lingua, i nomi (Foresta, Retro, Freddo) secondo le risorse."""
    r = set()
    for l in range(26):
        o = subprocess.run([sys.executable, str(QUI.parent / "pw_res.py"), "testi", str(l)],
                           capture_output=True, text=True).stdout
        d = dict(re.findall(r"^(\d+)\t(.*)$", o, re.M))
        r.add(tuple(d.get(str(i)) for i in (139, 140, 141)))
    return r


def stato(c):
    m = leggi(c, 0x80006FEC, 16)
    return m[6], leggi(c, 0x80006B94, 4)[0], m


def testo(c, p, n=160):
    b = leggi(c, p, n)
    return b.decode("utf-16-le", "replace").split("\0")[0]


def vai_program(c):
    s, y = leggi(c, 0x80006A34, 64), leggi(c, 0x80006B30, 16); m = stato(c)[2]
    if not (m[8:12] == bytes.fromhex("00000100") and s[0x20] == 4 and y[2] and y[10] == 0):
        raise Stop("stato inatteso: non cambio modo")
    c.scrivi4(0x80006FF4, 0x01000003); c.tasto(0x0C, 0x5700)
    for _ in range(15):
        time.sleep(1)
        if stato(c)[:2] == (3, 0x40):
            return
    raise Stop("Program non raggiunto")


def principale(c, solo_controllo=False):
    if c.versione()[2:] != FIRMA:
        raise Stop("versione inattesa")
    g = parola(c, 0x80084230)
    if not 0x81000000 < g < 0x88000000:
        raise Stop("tabella dei testi non trovata")
    n, tab = parola(c, g + 0x2534), parola(c, g + 0x2538)
    if n != 895 or not 0x80000000 < tab < 0x88000000:
        raise Stop("tabella dei testi inattesa")
    punt = {i: parola(c, tab + 4 * i) for p in PRESET.values() for i in (*p[4], p[5])}
    if not all(0x81000000 < p < 0x88000000 and p % 2 == 0 for p in punt.values()):
        raise Stop("puntatori ai testi inattesi")
    fatti = all(testo(c, punt[p[4][0]]) == p[0] for p in PRESET.values())
    nuove, vecchie = curve_nuove(), curve_originali()

    # Prima si controlla tutto, poi si scrive.
    curva_ok = True
    for a in CURVE:
        ora = leggi(c, a, 1024); curva_ok &= ora == nuove[a]
        # Una scrittura interrotta lascia un misto di parole vecchie e nuove: si puo' completare.
        if any(ora[k:k + 4] not in (nuove[a][k:k + 4], vecchie[a][k:k + 4]) for k in range(0, 1024, 4)):
            raise Stop(f"curva sconosciuta a {a:#x}")
    tinta_ok = True
    for k, (nome, cb, cr, orig, _, _) in PRESET.items():
        ora = struct.unpack("<2h", leggi(c, TINTE + 4 * k, 4)); tinta_ok &= ora == (cb, cr)
        if ora not in (orig, (cb, cr)):
            raise Stop(f"tinta sconosciuta per lo stile {k}: {ora}")
    if not fatti:
        nomi = tuple(testo(c, punt[i]) for i in (139, 140, 141))
        if nomi not in nomi_attesi():
            raise Stop(f"nomi inattesi nel menu: {nomi}")
        print("nomi di oggi:", ", ".join(nomi))
        for nome, *_, avviso in PRESET.values():
            if len(testo(c, punt[avviso])) < len(nome):
                raise Stop("spazio insufficiente per il nome")
    print(f"preset gia' presenti: curve {curva_ok}, tinte {tinta_ok}, nomi {fatti}")
    if solo_controllo:
        return curva_ok and tinta_ok and fatti

    t = time.time()
    for a in CURVE:
        print(f"curva {a:#x}: {scrivi(c, a, nuove[a])} parole", flush=True)
    for k, (nome, cb, cr, _, menu, avviso) in PRESET.items():
        scrivi(c, TINTE + 4 * k, struct.pack("<2h", cb, cr))
        if not fatti:
            # Il testo dell'avviso ospita il nome; menu e avviso puntano entrambi li'.
            scrivi(c, punt[avviso], (nome + "\0").encode("utf-16-le"))
            for i in menu:
                scrivi(c, tab + 4 * i, struct.pack("<I", punt[avviso]))
        for i in (*menu, avviso):
            if testo(c, parola(c, tab + 4 * i)) != nome:
                raise Stop(f"nome non riletto: testo {i}")
        print(f"stile {k}: {nome}, tinta {cb:+}/{cr:+}", flush=True)
    print(f"scritto e riletto in {time.time() - t:.0f} s", flush=True)
    if stato(c)[:2] != (3, 0x40):
        vai_program(c)
    print("macchina in Program: ora puoi staccare il cavo")
    return True


if __name__ == "__main__":
    try:
        sys.exit(0 if principale(Usb(), "--controlla" in sys.argv[1:]) else 1)
    except Stop as e:
        sys.exit(f"STOP: {e}. Per tornare agli originali, spegni la macchina.")
