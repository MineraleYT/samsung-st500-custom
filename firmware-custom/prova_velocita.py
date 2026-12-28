#!/usr/bin/env python3
"""Prova la 0.7 SOLO in RAM su una macchina con la 0.6: scrive le poche parole in cui differiscono. Sparisce allo spegnimento.

  python3 firmware-custom/prova_velocita.py              controlla soltanto (sola lettura)
  python3 firmware-custom/prova_velocita.py --prova      scrive: prima il codice nuovo, poi i cinque agganci
  python3 firmware-custom/prova_velocita.py --togli      rimette i cinque agganci della 0.6
"""
import struct, sys
import misura_tempi as mt
co, pm = mt.co, mt.pm


def differenze():
    _, a, p, _ = co.costruisci(5); _, b, q, _ = co.costruisci(6); r = {}
    assert {i & ~3 for i in range(len(a)) if a[i] != b[i]} <= {co.posizione(x) & ~3 for x in q}
    for x in q:
        v, w = (struct.unpack_from("<I", d, co.posizione(x))[0] for d in (a, b))
        if v != w: r[x] = (v, w)
    zona = {x: v for x, v in r.items() if any(i <= x < f for i, f in co.sn.ZONE)}
    return zona, {x: v for x, v in r.items() if x not in zona}


def principale(c, cosa):
    if c.versione()[2:] != pm.FIRMA: raise pm.Stop("versione inattesa")
    zona, ganci = differenze(); assert len(ganci) == 5
    for x, (v, w) in {**zona, **ganci}.items():
        ora = pm.parola(c, x | 0x20000000)
        if ora not in (v, w): raise pm.Stop(f"valore inatteso a {x:#x}: {ora:#x}")
    for x, (_, w) in sorted(zona.items()) if cosa == "--prova" else (): pm.scrivi(c, x | 0x20000000, struct.pack("<I", w))
    if cosa:
        for x, (v, w) in ganci.items(): pm.scrivi(c, x | 0x20000000, struct.pack("<I", w if cosa == "--prova" else v))
    print(f"{len(zona)} parole di codice; agganci attivi", sum(pm.parola(c, x | 0x20000000) == w for x, (_, w) in ganci.items()), "su 5")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a not in ([], ["--prova"], ["--togli"]): sys.exit(__doc__)
    try: principale(pm.Usb(), a[0] if a else None)
    except pm.Stop as e: sys.exit(f"STOP: {e}. Per tornare agli originali, spegni la macchina.")
