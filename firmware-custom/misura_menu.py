#!/usr/bin/env python3
"""Cronometra i menu della ST500 (0.7) via USB. SOLO in RAM: tutto sparisce allo spegnimento.

Mette un registro in una zona di codice Samsung mai usata (la stessa di misura_tempi.py) e devia 9 funzioni dell'interfaccia,
che annotano ora d'ingresso e d'uscita. Il dito e' simulato dentro la lettura del pannello: il resto del percorso e' quello vero.
Serve: USB su Computer, scheda inserita, cavo collegato da spenta, accensione con il tasto Riproduzione.

  misura_menu.py controlla              sola lettura
  misura_menu.py installa | togli       mette o leva le deviazioni
  misura_menu.py tocca X Y [NOME]       un tocco (X 0-959, Y 0-239) e il resoconto
  misura_menu.py riproduzione [NOME]    preme e rilascia il tasto Riproduzione
  misura_menu.py scatto [NOME]          uno scatto vero (fuoco, poi a fondo): la foto resta sulla scheda
  misura_menu.py program                passa a Program
  misura_menu.py pause [corte|originali] mostra, accorcia o rimette le pause fisse (solo in RAM)
  misura_menu.py bip [libero|originale]  attesa della fine del bip di fuoco (solo in RAM)
  misura_menu.py schermo FILE.bin       copia lo schermo (circa 10 s)
"""
import json, struct, sys, time
from pathlib import Path
sys.dont_write_bytecode = True
QUI = Path(__file__).resolve().parent
sys.path[:0] = [str(QUI), str(QUI.parent / "local-research/.deps")]
import costruisci as co
sn, pm = co.sn, co.sn.pm

CODICE, REG, FINE = 0x80793000, 0x80794000, 0x80798300
NC = 0x20000000                                    # stesso indirizzo senza cache
IDX, CONTA, POS, SLOT, VOCI = 0, 4, 8, 0x10, 0x40  # nel registro: quante voci, letture col dito giu', posizione, ritorni
N = (FINE - REG - VOCI) // 16
XX, YY = 0x809A3FA0, 0x809A3F9E
FREQ = 135e6
# numero: nome, indirizzo, modo. A: devia la seconda istruzione; B: le prime due (funzioni ferme mentre si scrive)
FUN = {2: ("tocco gestito", 0x807A4100, "A"), 3: ("disegno", 0x8083ED8C, "A"), 4: ("lettura risorse", 0x8075D358, "A"),
       5: ("schermata nuova", 0x8075C7C4, "B"), 6: ("schermata vecchia chiusa", 0x8075C844, "B"),
       7: ("cambio modo", 0x807380F4, "B"), 8: ("tasto gestito", 0x8072432C, "A"), 9: ("suono", 0x8071EDA8, "B")}
ALTRI = (0x80745C50, 0x807474E8, 0x8003BA78)       # pause degli altri fili: pannello, sensore di posizione, sistema
PAUSE, BIP = co.PAUSE, co.BIP                      # le modifiche della 0.8
PAUSA, LETTURA = 0x800395F8, 0x80743548


def nota(k, a="a0", b="ra"):
    salta = f"n{k}{a}{b}"
    return [*sn.li("t6", REG + NC), ("lw", "t7", IDX, "t6"), ("sltiu", "t8", "t7", N), ("beq", "t8", "zero", salta), ("sll", "t8", "t7", 4),
            ("addu", "t8", "t8", "t6"), ("addiu", "t7", "t7", 1), ("sw", "t7", IDX, "t6"), ("w", 0x40194800), ("sw", "t9", VOCI, "t8"),
            ("sll", "t9", "sp", 16), ("ori", "t9", "t9", k), ("sw", "t9", VOCI + 4, "t8"), ("sw", a, VOCI + 8, "t8"), ("sw", b, VOCI + 12, "t8"), salta]


def codice(leggi32):
    """Restituisce (parole nuove, deviazioni {indirizzo: (prima, dopo)})."""
    prog = []
    for k, (_, a, modo) in FUN.items():
        w0, w1, s = leggi32(a), leggi32(a + 4), SLOT + 4 * k
        prog += [f"e{k}", *nota(k), *sn.li("t6", REG + NC), ("lw", "t7", s, "t6"), ("bne", "t7", "zero", f"p{k}"), ("nop",),
                 ("sw", "ra", s, "t6"), ("lui", "ra", f"hi:u{k}"), ("ori", "ra", "ra", f"lo:u{k}"), f"p{k}"]
        if modo == "B": prog += [("w", w0)]
        prog += [("w", w1), ("j", a + (8 if modo == "B" else 12)), ("nop",)]
        prog += [f"u{k}", *nota(k | 0x80, "v0"), *sn.li("t6", REG + NC), ("lw", "ra", s, "t6"), ("jr", "ra"), ("sw", "zero", s, "t6")]
    # pause: solo mentre l'interfaccia lavora (tocco, tasto o cambio modo). a0 e' gia' ms + 1
    prog += ["pausa", *sn.li("t6", REG + NC), ("lw", "t7", SLOT + 8, "t6"), ("lw", "t8", SLOT + 28, "t6"), ("lw", "t9", SLOT + 32, "t6"),
             ("addu", "t7", "t7", "t8"), ("addu", "t7", "t7", "t9"), ("beq", "t7", "zero", "pz"), ("nop",), *nota(1), "pz", ("j", 0x8003570C), ("nop",)]
    # lettura del pannello: finche' CONTA > 0 il dito e' giu' in POS
    prog += ["dito", *sn.li("t6", REG + NC), ("lw", "t7", CONTA, "t6"), ("beq", "t7", "zero", "d0"), ("addiu", "t7", "t7", -1), ("sw", "t7", CONTA, "t6"),
             ("lhu", "t8", POS, "t6"), ("lhu", "t9", POS + 2, "t6"), ("lui", "t7", 0x809A), ("sh", "t8", 0x3FA0, "t7"), ("sh", "t9", 0x3F9E, "t7"),
             *nota(0, "t8", "t9"), ("addiu", "v0", "zero", 1), ("jr", "ra"), ("nop",),
             "d0", ("w", leggi32(LETTURA)), ("j", LETTURA + 8), ("nop",)]
    eti, k = {}, 0
    for r in prog:
        if isinstance(r, str): eti[r] = CODICE + 4 * k
        else: k += 1
    def risolvi(r):
        if not isinstance(r, str) and isinstance(r[-1], str) and r[-1][:3] in ("hi:", "lo:"):
            v = eti[r[-1][3:]]; return (*r[:-1], v >> 16 if r[-1][:3] == "hi:" else v & 0xFFFF)
        return r
    ws, e = sn.asm(CODICE, [risolvi(r) for r in prog]); assert e == eti and CODICE + 4 * len(ws) <= REG, len(ws)
    j = lambda t: 2 << 26 | (t >> 2) & 0x3FFFFFF; dev = {}
    for k, (_, a, modo) in FUN.items():
        if modo == "A": dev[a + 4] = (leggi32(a + 4), j(e[f"e{k}"]))
        else: dev[a] = (leggi32(a), j(e[f"e{k}"])); dev[a + 4] = (leggi32(a + 4), 0)
    dev[PAUSA] = (leggi32(PAUSA), j(e["pausa"])); dev[LETTURA] = (leggi32(LETTURA), j(e["dito"]))
    return {CODICE + 4 * k: w & 0xFFFFFFFF for k, w in enumerate(ws)}, dev


def metti(c, a, v): c.scrivi4(a + NC, v)


def stato(c, dev):
    v = {a: pm.parola(c, a + NC) for a in dev}
    if any(v[a] not in dev[a] for a in dev): raise pm.Stop("istruzioni inattese: " + ", ".join(f"{a:#x}={v[a]:#x}" for a in dev if v[a] not in dev[a]))
    return sum(v[a] == dev[a][1] for a in dev)


def azzera(c): metti(c, REG + IDX, 0)


def registro(c):
    n = min(pm.parola(c, REG + NC), N); b = pm.leggi(c, REG + NC + VOCI, 16 * n) if n else b""
    return [struct.unpack_from("<4I", b, 16 * k) for k in range(n)]


def resoconto(voci, nome):
    if not voci: print(nome, ": niente nel registro"); return []
    t0 = voci[0][0]; righe = []; aperti = {}
    print(f"== {nome}: {len(voci)} voci")
    for t, k, a, b in voci:
        if k & 0x7F == 1 and b - 8 in ALTRI: continue
        ms = ((t - t0) & 0xFFFFFFFF) / FREQ * 1000; id_, pila = k & 0x7F, k >> 16
        if id_ == 0: testo = "dito"
        elif id_ == 1: testo = f"  pausa {a - 1} ms  (da {b - 8:#x}, pila {pila:04x})"
        else:
            testo = FUN[id_][0]
            if k & 0x80: testo = f"fine {testo}: {ms - aperti.pop(id_, ms):.1f} ms"
            else: aperti.setdefault(id_, ms); testo = f"{testo} (a0 {a:#x}, da {b - 8:#x})"
        righe.append((round(ms, 2), testo))
    let = [float(x.split(": ")[1][:-3]) for _, x in righe if x.startswith("fine lettura")]
    if let: print(f"           letture dalle risorse: {len(let)}, {sum(let):.0f} ms in tutto")
    prima = None
    for ms, testo in righe:
        if testo == "dito" == prima or "lettura risorse" in testo: continue
        print(f"{ms:9.1f}  {testo}"); prima = testo
    return righe


def finche_fermo(c, quiete=1.2, massimo=15):
    """Aspetta che il registro smetta di crescere."""
    fine, ultimo, da = time.time() + massimo, -1, time.time()
    while time.time() < fine:
        n = pm.parola(c, REG + NC)
        if n != ultimo: ultimo, da = n, time.time()
        elif time.time() - da > quiete and n: return
        time.sleep(.1)


def salva(voci, nome):
    f = QUI.parent / "local-research/tempi-menu.jsonl"
    with f.open("a") as g: g.write(json.dumps({"nome": nome, "voci": voci}) + "\n")


def principale(a):
    c = pm.Usb()
    if c.versione()[2:] != pm.FIRMA: raise pm.Stop("versione inattesa")
    leggi32 = sn.firmware(); nuove, dev = codice(leggi32); cosa = a[0]
    if cosa in ("controlla", "installa"):
        q = stato(c, dev); print(f"deviazioni attive: {q} su {len(dev)}; modo {pm.stato(c)[:2]}, {len(nuove)} parole, {N} voci")
        if cosa == "controlla" or q == len(dev): return
        if q: raise pm.Stop("deviazioni a meta'")
        mia = all(pm.parola(c, x + NC) == w for x, w in list(nuove.items())[::16])      # rimasto da prima, dopo "togli"
        for x in () if mia else range(CODICE, FINE, 256):
            if pm.parola(c, x) != leggi32(x): raise pm.Stop(f"zona occupata a {x:#x}")
        for x in range(REG, REG + VOCI, 4): metti(c, x, 0)
        for x, w in nuove.items(): metti(c, x, w)
        b = pm.leggi(c, CODICE + NC, 4 * len(nuove))
        if b != b"".join(struct.pack("<I", w) for w in nuove.values()): raise pm.Stop("codice riletto diverso")
        for x, (_, w) in sorted(dev.items()): metti(c, x, w)
        print("deviazioni attive:", stato(c, dev))
        return
    if cosa == "pause":
        for x, (o, k, dove) in PAUSE.items():
            v = pm.parola(c, x + NC)
            if leggi32(x) != 0x24040000 | o or v not in (0x24040000 | o, 0x24040000 | k): raise pm.Stop(f"istruzione inattesa a {x:#x}: {v:#x}")
            if len(a) > 1: v = 0x24040000 | {"corte": k, "originali": o}[a[1]]; metti(c, x, v)
            print(f"{x:#x}  {v & 0xFFFF:4} ms  (Samsung {o})  {dove}")
        return
    if cosa == "bip":
        v = pm.parola(c, BIP + NC)
        if leggi32(BIP) != 0x24050001 or v not in (0x24050000, 0x24050001): raise pm.Stop(f"istruzione inattesa: {v:#x}")
        if len(a) > 1: v = 0x24050000 | {"libero": 0, "originale": 1}[a[1]]; metti(c, BIP, v)
        print("attesa del bip:", "si'" if v & 1 else "no"); return
    if cosa == "togli":
        for x, (v, _) in sorted(dev.items(), reverse=True): metti(c, x, v)
        print("deviazioni attive:", stato(c, dev)); return
    if cosa == "program": pm.vai_program(c); print(pm.stato(c)[:2]); return
    if cosa == "schermo":
        b = pm.leggi(c, 0x809E75AC, 960 * 240); Path(a[1]).with_suffix(".bin").write_bytes(b); print(len(b)); return
    if stato(c, dev) != len(dev): raise pm.Stop("prima: installa")
    if cosa == "tocca":
        x, y = int(a[1]), int(a[2]); nome = a[3] if len(a) > 3 else f"tocco {x},{y}"
        azzera(c); metti(c, REG + POS, y << 16 | x); metti(c, REG + CONTA, 8)
    elif cosa == "riproduzione":
        nome = a[1] if len(a) > 1 else "tasto Riproduzione"
        azzera(c); c.tasto(4, 0x5400); time.sleep(.12); c.tasto(0x0C, 0x5400)
    elif cosa == "scatto":
        import misura_tempi as mt
        nome = a[1] if len(a) > 1 else "scatto"
        metti(c, REG + SLOT + 8, 1); azzera(c)                 # registra le pause anche fuori dai menu
        try: print(mt.scatta(c))
        finally: v = registro(c); metti(c, REG + SLOT + 8, 0)
        resoconto(v, nome); salva(v, nome); print("modo", pm.stato(c)[:2]); return
    else: raise pm.Stop("comando sconosciuto")
    finche_fermo(c); v = registro(c); resoconto(v, nome); salva(v, nome); print("modo", pm.stato(c)[:2])


if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    try: principale(sys.argv[1:])
    except pm.Stop as e: sys.exit(f"STOP: {e}. Per tornare agli originali, spegni la macchina.")
