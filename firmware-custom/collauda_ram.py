#!/usr/bin/env python3
"""Prova prova_ram.py su una macchina finta e confronta la RAM con l'immagine custom. Nessun accesso USB."""
import struct, sys
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import prova_ram as pr
co, sn, pm = pr.co, pr.sn, pr.pm


class Finta:
    def __init__(s, d):
        s.m = bytearray(0x2000000)
        for va, o, n, _ in co.segmenti(): s.m[va & 0x1FFFFFFF:(va & 0x1FFFFFFF) + n] = d[o:o + n]
        g, tab, t = 0x81100000, 0x81200000, 0x81300000
        s.scrivi4(0x80084230, g); s.scrivi4(g + 0x2534, 895); s.scrivi4(g + 0x2538, tab)
        for i in range(895): s.scrivi4(tab + 4 * i, t + 64 * i)
        s.scrivi4(0x80006FF0, 3 << 16); s.scrivi4(0x80006B94, 0x40)     # gia' in Program
        s.scritte = 0
    def versione(s): return b"\0\0" + pm.FIRMA
    def leggi(s, a, n): a &= 0x1FFFFFFF; return bytes(s.m[a:a + n])
    def scrivi4(s, a, v): struct.pack_into("<I", s.m, a & 0x1FFFFFFF, v); s.scritte = getattr(s, "scritte", 0) + 1
    def tasto(s, *a): raise AssertionError("non serve cambiare modo")


orig, nuovo, parole, _ = co.costruisci()
f = Finta(orig)
assert not pr.principale(f, True) and f.scritte == 0, "il controllo non deve scrivere"
assert pr.principale(f, False)
uguali = all(f.leggi(a, 4) == nuovo[co.posizione(a):co.posizione(a) + 4] for a in parole)
assert uguali, "RAM diversa dall'immagine"
assert pr.principale(f, True)
print(f"ok: {len(parole)} parole in RAM identiche all'immagine")
