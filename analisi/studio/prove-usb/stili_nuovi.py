#!/usr/bin/env python3
"""Aggiunge tre stili NUOVI al Photo Style della ST500, SOLO in RAM. I dieci originali restano.

  10 Flashback    neri molto sollevati, medi caldi (foto di joinflashback.co)
  11 Pellicola    neri sollevati, piu' contrasto, medi rosati
  12 Anni 2000    curva normale, tinta fredda leggera

Menu e icone stanno in MultiLangaugaeSetEng (80791f80, 25 KB), usata solo dal test delle
lingue di fabbrica; curve, tinte ed esposizione in due funzioni della parte 2 mai chiamate. Nel firmware cambia una sola istruzione per ogni gancio.
Non cambiare lingua e non salvare impostazioni di fabbrica con la modifica attiva.
Tutto sparisce allo spegnimento.

  python3 analisi/studio/prove-usb/stili_nuovi.py              controlla, scrive, passa a Program
  python3 analisi/studio/prove-usb/stili_nuovi.py --controlla  solo lettura
"""
import struct, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import preset_menu as pm

GAMMA, TINTE, SYS = 0x801D6B04, 0x801FEA3C, 0x80006A90
CAVA, FINE_CAVA = 0x80791F80, 0x80798328
# La macchina si carica in quattro parti: chi e' agganciato dalla parte 2 (esposizione, bianco) gira all'avvio, quando
# la 4 non c'e' ancora. Curve, tinte e codice di quegli agganci stanno quindi in due funzioni della parte 2 che nessuno
# chiama: LscSetParameters e DrcProcessImageOld. Curve a GAMMA + multipli di 0x400. "Anni 2000" usa le originali 0 e 8.
PRESTO, FINE_PRESTO = 0x800E9B04, 0x800E9F20                 # codice e tabelle, dentro DrcProcessImageOld
CURVE = (0x800EE704, 0x800EEB04, 0x800EEF04, 0x800E9704)
ZONE = ((0x800EE63C, 0x800EF394), (0x800E9548, 0x800E9F20), (CAVA, FINE_CAVA))
X = [0, .06, .15, .24, .34, .44, .54, .64, .73, .83, .93, 1]
STILI = [("Flashback", (-6, 2), 5, [.185, .215, .29, .38, .48, .58, .67, .75, .82, .885, .95, .985]),
         ("Pellicola", (0, 3), 2, [.125, .155, .235, .325, .425, .53, .625, .715, .79, .865, .94, .985]),
         ("Anni 2000", (5, -3), 6, X)]      # nome, Cb/Cr, voce da cui copiare l'icona, toni
TESTI = (357, 359, 361)                 # "Beep Sound", "1", "3": nessun riferimento nel codice
CHIAVI = None

# --- piccolo assemblatore -------------------------------------------------
R = {n: i for i, n in enumerate("zero at v0 v1 a0 a1 a2 a3 t0 t1 t2 t3 t4 t5 t6 t7 s0 s1 s2 s3 s4 s5 s6 s7 t8 t9 k0 k1 gp sp fp ra".split())}
I = dict(addiu=9, sltiu=11, andi=12, ori=13, lui=15, lh=33, lw=35, lhu=37, sh=41, sw=43, beq=4, bne=5)


def asm(base, righe):
    eti, prog = {}, []
    for r in righe:
        if isinstance(r, str): eti[r] = base + 4 * len(prog)
        else: prog.append(r)
    out = []
    for k, (op, *a) in enumerate(prog):
        pc = base + 4 * k
        if op == "nop": w = 0
        elif op == "w": w = a[0]
        elif op in ("j", "jal"): w = (2 if op == "j" else 3) << 26 | (eti.get(a[0], a[0]) >> 2) & 0x3FFFFFF
        elif op == "jr": w = R[a[0]] << 21 | 8
        elif op == "addu": w = R[a[1]] << 21 | R[a[2]] << 16 | R[a[0]] << 11 | 0x21
        elif op == "sll": w = R[a[1]] << 16 | R[a[0]] << 11 | a[2] << 6
        elif op in ("beq", "bne"): w = I[op] << 26 | R[a[0]] << 21 | R[a[1]] << 16 | (eti[a[2]] - pc - 4 >> 2) & 0xFFFF
        elif op == "lui": w = 15 << 26 | R[a[0]] << 16 | a[1] & 0xFFFF
        elif op in ("lw", "sw", "lh", "lhu", "sh"): w = I[op] << 26 | R[a[2]] << 21 | R[a[0]] << 16 | a[1] & 0xFFFF
        else: w = I[op] << 26 | R[a[1]] << 21 | R[a[0]] << 16 | a[2] & 0xFFFF
        out.append(w)
    return out, eti


def li(r, v): return [("lui", r, v >> 16), ("ori", r, r, v & 0xFFFF)]


def curva(orig, y):
    """Applica i toni y a una curva del firmware, parola per parola (valore << 13 | pendenza)."""
    def t(v):
        v = min(max(v / 4095, 0), 1)
        k = next(i for i in range(len(X) - 1) if v <= X[i + 1])
        return 4095 * (y[k] + (y[k + 1] - y[k]) * (v - X[k]) / (X[k + 1] - X[k]))
    passi = [1] * 16 + [8] * 48 + [32] * 64 + [4] * 32 + [16] * 96
    r = []
    for w, p in zip(orig, passi):
        v, s = w >> 13, (w & 0xFFF) - (w & 0x1000)
        a = round(t(v)); b = t(v + s * (p - 1) / 256)
        q = 0 if p == 1 or not s else round((b - a) * 256 / (p - 1))
        r.append(a << 13 | max(-4096, min(4095, q)) & 0x1FFF)
    return r


def costruisci(leggi32, chiave):
    """Restituisce (cava, ganci): parole da scrivere. leggi32 legge il firmware originale."""
    cava, ganci = {}, {}
    def metti(a, ws):
        for k, w in enumerate(ws):
            assert a + 4 * k not in cava and any(x <= a + 4 * k < y for x, y in ZONE)
            cava[a + 4 * k] = w & 0xFFFFFFFF
    def tab(a, n): return [leggi32(a + 4 * i) for i in range(n)]
    c0, c8 = tab(GAMMA, 256), tab(GAMMA + 0x2000, 256)
    liberi, indici = list(CURVE), []                                      # 3 per la foto, 3 per anteprima e video
    for c, base in ((c0, 0), (c8, 8)):
        for _, _, _, y in STILI:
            if y is X: indici.append(base); continue
            a = liberi.pop(0); metti(a, curva(c, y)); assert (a - GAMMA) % 0x400 == 0; indici.append((a - GAMMA) // 0x400)
    p = PRESTO
    tinte = p; metti(p, [cr % 65536 << 16 | cb % 65536 for _, (cb, cr), *_ in STILI]); p += 12
    tab_idx = p; metti(p, struct.unpack("<3I", struct.pack("<6h", *indici))); p += 12
    d = CAVA
    # testi e icone: tabelle da 14 voci
    for punt in (0x809A5F4C, 0x809A5F50):
        metti(d, tab(leggi32(punt), 11) + [chiave(t) for t in TESTI]); ganci[punt] = d; d += 56
    for punt in (0x809A6B84, 0x809A6B88, 0x809A6B8C):
        t = tab(leggi32(punt), 11); metti(d, t + [t[s[2]] for s in STILI]); ganci[punt] = d; d += 56
    nomi = []
    for n, *_ in STILI:
        b = (n + "\0").encode("utf-16-le"); b += bytes(-len(b) % 4)
        metti(d, struct.unpack(f"<{len(b) // 4}I", b)); nomi.append(d); d += len(b)
    lcfg = SYS + 0xDC
    prog = [
        # foto: AeSetGammaCapture(a0 = tipo, a1 = stile)
        "foto", ("andi", "a0", "a0", 0xFFFF), *li("t0", lcfg), ("lhu", "t0", 0, "t0"),
        ("addiu", "t0", "t0", -10), ("sltiu", "t1", "t0", 3), ("beq", "t1", "zero", "foto_no"), ("nop",),
        ("bne", "a0", "v1", "foto_no"), ("sll", "t0", "t0", 1), *li("t1", tab_idx), ("addu", "t1", "t1", "t0"),
        ("lh", "a1", 0, "t1"), ("j", 0x801BEAD8), ("addiu", "a0", "zero", 0x50),
        "foto_no", ("j", 0x801BCF6C), ("nop",),
        # anteprima: al posto di AeGetAE_SMEAR_CHANGE (che risponde sempre 1) dentro AeSetPhotoStylerGamma, s0 = stile
        "ante", ("addiu", "t0", "s0", -10), ("sltiu", "t1", "t0", 3), ("bne", "t1", "zero", "ante_si"), ("nop",),
        ("jr", "ra"), ("addiu", "v0", "zero", 1),
        "ante_si", ("sll", "t0", "t0", 1), *li("t1", tab_idx + 6), ("addu", "t1", "t1", "t0"), ("lh", "s0", 0, "t1"), ("addiu", "a0", "zero", 0x40), ("jal", 0x801BEAD8), ("addu", "a1", "s0", "zero"),
        ("addiu", "a0", "zero", 0xB0), ("jal", 0x801BEAD8), ("addu", "a1", "s0", "zero"),
        ("addiu", "a0", "zero", 0x50), ("addu", "a1", "s0", "zero"), ("lw", "ra", 0x14, "sp"), ("lw", "s0", 0x10, "sp"),
        ("j", 0x801BEAD8), ("addiu", "sp", "sp", 0x18),
        # tinta: caso predefinito di AwbPhotoStyler, s1 = stile
        "awb", ("addiu", "t0", "s1", -10), ("sltiu", "t1", "t0", 3), *li("s0", 0x801FE910),
        ("bne", "t1", "zero", "awb_si"), ("nop",), ("j", 0x801E3F80), ("lui", "s1", 0x8020),
        "awb_si", ("addiu", "s2", "t0", (tinte - TINTE) // 4 & 0xFFFF),
        ("lui", "t1", (tinte - TINTE) // 4 + 0x8000 >> 16), ("addu", "s2", "s2", "t1")]
    for modo, matrice in ((0x50, 0), (0xB0, 4), (0x40, 5)):
        prog += [("lw", "t0", 0xC, "s0"), ("lw", "t1", 0x10, "s0"), ("lw", "t2", 0x14, "s0"),
                 ("lw", "a2", 4, "s0"), ("lw", "a3", 8, "s0"), ("sw", "t0", 0x10, "sp"), ("sw", "t1", 0x14, "sp"),
                 ("sw", "t2", 0x18, "sp"), ("sw", "s2", 0x1C, "sp"), ("sw", "s2", 0x18, "s0"),
                 ("addiu", "a1", "zero", matrice), ("sw", "a1", 0, "s0"), ("jal", 0x801E3748), ("addiu", "a0", "zero", modo)]
    prog += [("j", 0x801E4034), ("nop",)]
    ws, e2 = asm(p, prog); metti(p, ws); assert p + 4 * len(ws) <= FINE_PRESTO
    prog = [
        # menu: aggiunge le voci 11, 12, 13. a2 = numero di voci, s7 = struttura, s0 = 1
        "menu", ("addiu", "t0", "zero", 11), ("addiu", "t2", "zero", 14),
        "m1", ("sll", "t1", "a2", 2), ("addu", "t1", "t1", "s7"), ("sw", "zero", 0xC8, "t1"), ("sw", "t0", 0x50, "t1"),
        ("sw", "t0", 0x14, "t1"), ("sw", "s0", 0x8C, "t1"), ("addiu", "t0", "t0", 1),
        ("bne", "t0", "t2", "m1"), ("addiu", "a2", "a2", 1), ("sh", "a2", 4, "s7"), ("j", 0x807673F4), ("nop",),
        # icona sullo schermo di scatto: gli stili nuovi mostrano quella di Retro (5)
        "icona", ("addiu", "sp", "sp", -0x18), ("sw", "ra", 0x10, "sp"), ("jal", 0x80761608), ("nop",),
        ("sltiu", "t0", "v0", 11), ("bne", "t0", "zero", "i1"), ("nop",), ("addiu", "v0", "zero", 5),
        "i1", ("lw", "ra", 0x10, "sp"), ("jr", "ra"), ("addiu", "sp", "sp", 0x18)]
    ws, e = asm(d, prog); metti(d, ws); e |= e2
    salto = lambda op, a: op << 26 | (a >> 2) & 0x3FFFFFF
    ganci |= {0x801BEAD8: 0x00A04021,                   # SetIPUnGamma: indice di curva intero, anche negativo
              0x801BCF64: salto(2, e["foto"]), 0x801BD000: salto(3, e["ante"]), 0x801E3F78: salto(2, e["awb"]),
              0x807673EC: salto(2, e["menu"]), 0x80761620: 0x2CA3000D,      # menu fino a 13
              0x8079C804: salto(3, e["icona"]), 0x8079C990: salto(3, e["icona"]), 0x8079CE10: salto(3, e["icona"]),
              0x80060860: 12}                           # limite della voce 8a: 9 -> 12
    return cava, ganci, nomi


ATTESE = {0x801BEAD8: 0x30A800FF, 0x801BCF64: 0x3084FFFF, 0x801BD000: 0x0C001940, 0x801E3F78: 0x3C118020,
          0x807673EC: 0x19E0FA8E, 0x80761620: 0x2CA3000A, 0x8079C804: 0x0C1D8582, 0x8079C990: 0x0C1D8582,
          0x8079CE10: 0x0C1D8582, 0x80060860: 9}


def firmware():
    import pickle
    d = (pm.RADICE / "analisi/strumenti/fw.bin").read_bytes()
    s = [x for x in pickle.load(open(pm.RADICE / "analisi/strumenti/segs.pkl", "rb")) if 0x102640 <= x[3] < 0xA00000]
    def leggi32(a):
        for va, o, n, _ in s:
            if va <= a and a + 4 <= va + n: return struct.unpack_from("<I", d, o + a - va)[0]
        raise pm.Stop(f"{a:#x} fuori dal firmware")
    return leggi32


def chiavi_testi():
    sys.path.insert(0, str(pm.QUI.parent)); import pw_res
    r = {v: h for h, v in reversed(pw_res.Res(str(pm.RADICE / "analisi/risorse/PW_RES.BIN")).hash())}
    return lambda t: r[t]


def principale(c, solo):
    if c.versione()[2:] != pm.FIRMA: raise pm.Stop("versione inattesa")
    leggi32 = firmware(); cava, ganci, nomi = costruisci(leggi32, chiavi_testi())
    g = pm.parola(c, 0x80084230); n, tab = pm.parola(c, g + 0x2534), pm.parola(c, g + 0x2538)
    if n != 895 or not 0x80000000 < tab < 0x88000000: raise pm.Stop("tabella dei testi inattesa")
    zone = {}
    for x, y in ZONE:
        dentro = [a for a in cava if x <= a < y]
        if not dentro: continue
        a0, a1 = min(dentro), max(dentro) + 4
        ora = pm.leggi(c, a0, a1 - a0); dopo = b"".join(struct.pack("<I", cava.get(a, leggi32(a))) for a in range(a0, a1, 4))
        orig = b"".join(struct.pack("<I", leggi32(a)) for a in range(a0, a1, 4)); zone[a0] = dopo
        if any(ora[k:k + 4] not in (orig[k:k + 4], dopo[k:k + 4]) for k in range(0, len(ora), 4)):
            raise pm.Stop("zona libera diversa dal firmware: qualcuno la usa")
    fatti = 0
    for a, w in ganci.items():
        v = pm.parola(c, a)
        if v not in (w, leggi32(a)) or ATTESE.get(a, leggi32(a)) != leggi32(a): raise pm.Stop(f"valore inatteso a {a:#x}: {v:#x}")
        fatti += v == w
    pt = [pm.parola(c, tab + 4 * i) for i in TESTI]
    print("testi riusati:", [pm.testo(c, p) for p in pt]); fatti += sum(p == q for p, q in zip(pt, nomi))
    print(f"zona libera intatta o gia' scritta; ganci attivi {fatti} su {len(ganci) + 3}")
    if solo: return fatti == len(ganci) + 3
    t = time.time()
    # Codice e tabelle per la via senza cache (Axxxxxxx); i ganci per ultimi, uno per volta.
    k = sum(pm.scrivi(c, a0 | 0x20000000, dopo) for a0, dopo in zone.items()); print(f"zona nuova: {k} parole", flush=True)
    for i, q in zip(TESTI, nomi): pm.scrivi(c, tab + 4 * i, struct.pack("<I", q))
    # Le tabelle passano dalla cache come i dati normali: scriverle aggirandola lascerebbe in uso i valori vecchi.
    tabelle = ((0x80060000, 0x80061000), (0x80634000, 0x80635000), (0x809A0000, 0x809B0000))
    codice = [a for a in ganci if not any(x <= a < y for x, y in tabelle)]
    for a in [a for a in ganci if a not in codice] + codice:
        pm.scrivi(c, a | (0x20000000 if a in codice else 0), struct.pack("<I", ganci[a]))
    print(f"scritto e riletto in {time.time() - t:.0f} s", flush=True)
    if pm.stato(c)[:2] != (3, 0x40): pm.vai_program(c)
    print("macchina in Program. I nuovi stili sono in fondo a Photo Style.")
    return True


if __name__ == "__main__":
    try: sys.exit(0 if principale(pm.Usb(), "--controlla" in sys.argv[1:]) else 1)
    except pm.Stop as e: sys.exit(f"STOP: {e}. Per tornare agli originali, spegni la macchina.")
