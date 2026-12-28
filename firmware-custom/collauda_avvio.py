#!/usr/bin/env python3
"""Prova l'avvio con le parti non ancora caricate. Non usa la macchina.

La ST500 si accende caricando quattro parti; le funzioni di esposizione e bianco della parte 2 girano prima che arrivino
la 3 e la 4. Qui le parti mancanti sono vuote: saltarci dentro, o leggerne dati che l'ufficiale non legge, e' un guasto.
Per ogni stile salvato (0-12) si eseguono le funzioni vere di InitPreBootProc2. La 0.1, che non si avviava, deve fallire.

  python3 firmware-custom/collauda_avvio.py IMMAGINE.bin [...]      senza argomenti: 0.1, 0.2 e tutte le tappe
"""
import csv, struct, sys
from pathlib import Path
RADICE = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path[:0] = [str(RADICE / "firmware-custom"), str(RADICE / "local-research/strumenti-analisi/pylib")]
import costruisci as co
from unicorn import Uc, UC_ARCH_MIPS, UC_MODE_MIPS32, UC_MODE_LITTLE_ENDIAN, UC_HOOK_MEM_READ, UC_HOOK_MEM_WRITE, UC_HOOK_CODE, UcError
from unicorn.mips_const import *
PILA, FINE = 0x81700000, 0x81900000
MANCA = (co.INIZI[2] & 0x1FFFFFFF, max(va + n for va, _, n, _ in co.segmenti()) & 0x1FFFFFFF)      # parti 3 e 4
# Finte solo le funzioni I43_*, cioe' l'interfaccia verso l'hardware. Di I43_SetImageProcessing si registra cosa riceve.
SET, CONV = 0x80170F38, 0x801E3748
FINTE = {int(r[0], 16) for r in csv.reader(open(RADICE / "wiki/funzioni.csv")) if len(r) > 1 and r[1].startswith("I43_")} - {SET}
FUNZIONI = {"AwbPhotoStyler": 0x801E3EC8, "AeSetPhotoStylerGamma": 0x801BCFF4, "AeSetGammaCapture": 0x801BCF64, "AeUpdateSysInfo": 0x801C1E10,
            "AeConstructor": 0x801BF808, "AwbStart": 0x801E70CC}


def prova(d, nome, stile, ammessi=None, tutte=False):
    """Restituisce (esito, cosa riceve il motore immagine, accessi alle parti mancanti). Le parti mancanti sono a zero."""
    u = Uc(UC_ARCH_MIPS, UC_MODE_MIPS32 | UC_MODE_LITTLE_ENDIAN); u.mem_map(0, 0x2000000); u.mem_map(0x10000000, 0x10000000)
    for va, o, n, _ in co.segmenti():
        if tutte or co.parte(va) <= 2: u.mem_write(va & 0x1FFFFFFF, d[o:o + n])
    modo = 3
    for a in (0xDC, 0x8A): u.mem_write(0x6A90 + a, struct.pack("<H", stile if a == 0xDC else 0))
    u.mem_write(0x6FF2, struct.pack("<H", modo)); fuori, visto = [], []
    rg = lambda n: u.reg_read(globals()["UC_MIPS_REG_" + n]) & 0xFFFFFFFF
    def torna(v=0): u.reg_write(UC_MIPS_REG_V0, v); u.reg_write(UC_MIPS_REG_PC, rg("RA"))
    def immagine(u, a, n, _):
        p = rg("A0") & 0x1FFFFFFF; n = struct.unpack("<I", u.mem_read(p, 4))[0]; visto.append(bytes(u.mem_read(p, n)) if 0 < n <= 0x1000 else ("misura ignota", n)); torna()
    def tinta(u, a, n, _): visto.append(("tinta", rg("A0"), rg("A1"), bytes(u.mem_read((rg("SP") & 0x1FFFFFFF) + 0x1C, 4)))); 
    u.hook_add(UC_HOOK_CODE, immagine, begin=SET, end=SET); [u.hook_add(UC_HOOK_CODE, lambda *a: torna(), begin=a, end=a) for a in FINTE if co.parte(a) <= 2 and a < co.INIZI[2]]
    u.hook_add(UC_HOOK_CODE, tinta, begin=CONV, end=CONV)
    accessi = set()
    def tocca(u, t, a, n, v, _):
        accessi.add(a & 0x1FFFFFFF)
        if ammessi is not None and a & 0x1FFFFFFF not in ammessi and not fuori: fuori.append(f"usa {a & 0xFFFFFFFF:#x}, non ancora caricato, da {rg('PC'):#x}"); u.emu_stop()
    def esegue(u, a, n, _):
        if not fuori: fuori.append(f"salta a {a & 0xFFFFFFFF:#x}, non ancora caricato"); u.emu_stop()
    if not tutte:
        u.hook_add(UC_HOOK_MEM_READ | UC_HOOK_MEM_WRITE, tocca, begin=MANCA[0], end=MANCA[1] - 1); u.hook_add(UC_HOOK_CODE, esegue, begin=MANCA[0] | 0x80000000, end=MANCA[1] - 1 | 0x80000000)
    for k, v in (("SP", PILA), ("RA", FINE), ("A0", 1 if nome == "AeSetGammaCapture" else stile), ("A1", stile)): u.reg_write(globals()["UC_MIPS_REG_" + k], v)
    try: u.emu_start(FUNZIONI[nome], FINE, count=3000000)
    except UcError as e: fuori.append(f"{e} a {rg('PC'):#x}")
    if not fuori and rg("PC") != FINE: fuori.append(f"non finisce, pc {rg('PC'):#x}")
    return fuori[0] if fuori else "ok", visto, accessi


def collauda(d, orig):
    """Elenco dei guasti: vuoto = l'avvio passa e gli stili originali inviano esattamente quello che invia l'ufficiale."""
    r = []
    for nome in FUNZIONI:
        # Gli accessi dell'ufficiale sono ammessi: legge un segnalatore della parte 4 (gbLoadDefect) e si avvia lo stesso.
        rif = [prova(orig, nome, k) for k in range(10)]; assert all(x[0] == "ok" for x in rif), (nome, rif[0][0])
        ammessi = set().union(*(x[2] for x in rif))
        for stile in range(13):
            e, v, _ = prova(d, nome, stile, ammessi); prima = (e, v)
            if e != "ok": r.append(f"{nome}, stile {stile}: {e}"); continue
            if stile < 10 and v != rif[stile][1]: r.append(f"{nome}, stile {stile}: diverso dall'ufficiale")
            if prova(d, nome, stile, tutte=True)[:2] != prima and prova(orig, nome, 0, tutte=True)[1] == rif[0][1]: r.append(f"{nome}, stile {stile}: a caricamento finito cambia")
    return r


if __name__ == "__main__":
    orig = co.originale(); u = RADICE / "firmware-custom/uscita"; ok = True
    file = [Path(x) for x in sys.argv[1:]] or [f for v in ("0.1", "0.2", *co.TAPPE.values()) if (f := u / f"ST500-custom-{v}.NON-INSTALLARE.bin").exists()]
    if not file: sys.exit("Nessuna immagine: eseguire prima firmware-custom/costruisci.py")
    r = collauda(orig, orig); print(f"ufficiale: {len(r)} guasti su {len(FUNZIONI) * 13}", *r[:9], sep="\n    ")
    for f in file:
        r = collauda(f.read_bytes(), orig); atteso = "0.1" in f.name or "0.2" in f.name; ok &= bool(r) == atteso
        print(f"{f.name}: {len(r)} guasti su {len(FUNZIONI) * 13}", "(attesi: non si avvia)" if atteso else "", *(f"\n    {x}" for x in r[:6]))
    # I look nuovi inviano le stesse curve e tinte della 0.1, che in RAM sulla macchina erano giuste.
    f = u / "ST500-custom-0.1.NON-INSTALLARE.bin"
    if f.exists():
        solo = lambda d, n, k: [x for x in prova(d, n, k, tutte=True)[1] if x[0] != "tinta"]; a = f.read_bytes()
        for t in list(co.TAPPE)[1:]:
            if not co.uscita(t).exists(): continue
            d = co.uscita(t).read_bytes(); casi = [(n, k) for n in list(FUNZIONI)[:3] for k in (10, 11, 12)]
            ug = all(solo(d, *q) == solo(a, *q) for q in casi) and len({str(solo(d, list(FUNZIONI)[0], k)) for k in range(9, 13)}) == 4; ok &= ug
            print(f"{co.TAPPE[t]}: look nuovi uguali alla 0.1 e diversi tra loro:", "si'" if ug else "NO")
    print("\nPROVA SUPERATA" if ok else "\nPROVA FALLITA"); sys.exit(not ok)
