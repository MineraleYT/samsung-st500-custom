#!/usr/bin/env python3
"""Dalla modalita' di emergenza: copia la ROM di avvio come PRIMA cosa, poi legge i tasti. Solo RAM, nessuna scrittura permanente.

Usa il servizio di leggi_nand.py (stesse protezioni). In piu', prima di tutto il resto, copia in RAM memoria interna, ROM e pochi registri;
un indirizzo che da' errore diventa BAD0BAD0 e si prosegue. Il caricatore parte dopo, con tutto rimesso come prima.

  python3 analisi/studio/prove-usb/leggi_avvio.py UFFICIALE.elf              (solo costruzione)
  python3 analisi/studio/prove-usb/leggi_avvio.py UFFICIALE.elf CARTELLA     (macchina, solo se l'utente lo chiede)
"""
import struct, sys, time
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[3] / "local-research/.deps")]
import leggi_nand as N
from stili_nuovi import asm, li
P, LED = N.P, N.LED

CODICE = 0x8001AC00                                   # ancora nel corpo di BurnNand
DEST, CATTIVA, VETT = 0xA1800000, 0xBAD0BAD0, 0xA0000180
SRAM, ROM1, ROM2, REG = DEST + 0x1000, DEST + 0x8000, DEST + 0x10000, DEST
SPIE = [0xB0802000, 0xB0802008, 0xB0802018, 0xB0802020, 0xB0802024, 0xB080203C]
GEST = (0x401A7000, 0, 0x275A0004, 0x409A7000, 0, 0, 0x42000018, 0)          # salta l'istruzione che ha dato errore
TASTI = {"Accensione 4.2": 0xB0021018, "Riproduzione 4.3": 0xB002101C, "zoom 4.4": 0xB0021020, "zoom 4.5": 0xB0021024,
         "mezzo scatto 7.2": 0xB0021C18, "scatto 7.3": 0xB0021C1C}


def programma(inizio):
    def copia(n, da, a, lungo):
        return [*li("t1", da), *li("t2", da + lungo), *li("t0", a), n, *li("t3", CATTIVA), ("lw", "t3", 0, "t1"), ("nop",), ("sw", "t3", 0, "t0"),
                ("addiu", "t1", "t1", 4), ("bne", "t1", "t2", n), ("addiu", "t0", "t0", 4)]
    r = ["prima", ("w", 0x40176000), *li("t2", 0xFFBFFFF8), ("w", 0x02EA4824), ("w", 0x40896000), *[("nop",)] * 4]      # s7 = Status; IE, EXL, ERL, BEV = 0
    # gestore provvisorio: le otto parole originali restano in RAM
    r += [*li("t0", VETT), *li("t1", DEST + 0x100)]
    for k, w in enumerate(GEST): r += [("lw", "t2", 4 * k, "t0"), ("nop",), ("sw", "t2", 4 * k, "t1"), *li("t2", w), ("sw", "t2", 4 * k, "t0")]
    r += [("lw", "t2", 28, "t0"), *li("t0", VETT & 0x1FFFFFFF | 0x80000000), ("w", 0xBD100000), ("w", 0xBD100010), ("nop",), ("nop",)]       # cache istruzioni: via le due righe
    r += copia("sram", 0x90008000, SRAM, 0x2000)
    for k, a in enumerate(SPIE): r += [*li("t0", a), *li("t3", CATTIVA), ("lw", "t3", 0, "t0"), ("nop",), *li("t0", REG + 4 * k), ("sw", "t3", 0, "t0")]
    r += copia("rom", 0xBFC00000, ROM1, 0x8000)
    # solo se la prima parola non si legge: banchi come fa Reboot, seconda copia, banchi rimessi
    r += [*li("t0", ROM1), ("lw", "t1", 0, "t0"), *li("t2", CATTIVA), ("bne", "t1", "t2", "fine"), ("nop",), *li("t0", 0xB0802000),
          ("sw", "zero", 0, "t0"), ("sw", "zero", 8, "t0"), ("sw", "zero", 0x18, "t0"), ("addiu", "t1", "zero", 15), ("sw", "t1", 0x3C, "t0"), ("lw", "t1", 0x3C, "t0")]
    r += copia("rom2", 0xBFC00000, ROM2, 0x8000) + [*li("t0", 0xB0802000), *li("t4", REG)]
    for k, o in ((0, 0), (1, 8), (2, 0x18), (5, 0x3C)): r += [("lw", "t1", 4 * k, "t4"), ("nop",), ("sw", "t1", o, "t0")]
    r += ["fine", *li("t0", VETT), *li("t1", DEST + 0x100)]
    for k in range(8): r += [("lw", "t2", 4 * k, "t1"), ("nop",), ("sw", "t2", 4 * k, "t0")]
    r += [("lw", "t2", 28, "t0"), *li("t0", VETT & 0x1FFFFFFF | 0x80000000), ("w", 0xBD100000), ("w", 0xBD100010), *li("t0", REG + 0x80), *li("t1", N.FIRMA), ("sw", "t1", 0, "t0"),
          ("w", 0x40976000), *[("nop",)] * 4, ("j", inizio), ("nop",),
          # comando 5 con byte alto 0: livelli dei tasti invece della memoria
          "tasti", ("bne", "s3", "zero", "memoria"), ("nop",)]
    for k, a in enumerate(TASTI.values()): r += [*li("t0", a), ("lw", "t1", 0, "t0"), ("nop",), ("sw", "t1", 16 + 4 * k, "s1")]
    r += [("j", "RISPONDI"), ("nop",), "memoria", ("sll", "t0", "s3", 24), ("sll", "t1", "s2", 8), ("j", "C5"), ("nop",)]
    return r


def immagine(nome, lampo=None):
    d = bytearray(N.immagine(nome, lampo)); orig = open(nome, "rb").read()[:0x100000]
    p = lambda a: P.POS + a - P.BASE
    o2 = struct.unpack_from("<2I", orig, p(N.EX)); ws0, e0 = N.servizio(o2); assert N.SERVIZIO + 4 * len(ws0) <= CODICE
    dove = {"RISPONDI": e0["rispondi"], "C5": e0["c5"] + 8}
    r = [(x[0], dove.get(x[1], x[1])) if isinstance(x, tuple) and x[0] == "j" else x for x in programma(LED.programma(lampo)[1]["inizio"])]
    ws, e = asm(CODICE, r); assert CODICE + 4 * len(ws) <= LED.FINE2
    j = lambda a: 2 << 26 | a >> 2 & 0x3FFFFFF
    struct.pack_into(f"<{len(ws)}I", d, p(CODICE), *ws)
    struct.pack_into("<2I", d, p(P.INGRESSO), j(e["prima"]), 0)
    struct.pack_into("<2I", d, p(e0["c5"]), j(e["tasti"]), 0)
    return bytes(d)


def avvia(dati):
    """Porta la macchina in emergenza, invia il programma e restituisce il Lettore."""
    import usb.core, usb.util, confronti_emergenza as ce
    ce.attesa_macchina(); d = usb.core.find(idVendor=0x595, idProduct=0x6161)
    if d is None or d.bcdUSB != 0x110: sys.exit("STOP: la ROM non e' in emergenza")
    d.set_configuration(); d.write(1, dati[:0x200], 3000); time.sleep(.5)
    for k in range(0x200, len(dati), 4096): d.write(1, dati[k:k + 4096], 3000)
    usb.util.dispose_resources(d); d = None; t = time.time(); print("programma inviato: servono circa 35 secondi", flush=True)
    while time.time() - t < 90:
        d = next((x for x in usb.core.find(find_all=True, idVendor=0x595) if x.idProduct >> 8 == 0x57), None)
        if d is not None: break
        time.sleep(.1)
    if d is None: sys.exit("STOP: il caricatore non e' comparso")
    print(f"{time.time() - t:.1f} s: caricatore {d.idProduct:04x}", flush=True); time.sleep(1.5)
    return N.Lettore(d)


def raccogli(l, c):
    l.testata(1)
    pagina = lambda a: l.chiedi(5, a >> 24, a >> 8 & 0xFFFF, 0x1000, 4000)
    reg = pagina(REG); w = struct.unpack_from("<6I", reg); print("copia iniziale finita:", struct.unpack_from("<I", reg, 0x80)[0] == N.FIRMA)
    for a, x in zip(SPIE, w): print(f"  {a:08x} = {x:08x}")
    (c / "registri.bin").write_bytes(reg); (c / "sram.bin").write_bytes(b"".join(pagina(SRAM + k) for k in range(0, 0x2000, 0x1000)))
    buona = False
    for nome, a in (("rom", ROM1), ("rom-banchi", ROM2)):
        b = b"".join(pagina(a + k) for k in range(0, 0x8000, 0x1000)); q = struct.unpack("<8192I", b); male = q.count(CATTIVA)
        print(f"{nome}: parole illeggibili {male} su 8192, inizio {b[:16].hex(' ', 4)}", flush=True)
        if male < 8192 and (nome == "rom" or not buona): (c / f"{nome}.bin").write_bytes(b); buona = buona or male == 0
        if buona: break
    return buona


def tasti(l, secondi=60):
    prima = None; t = time.time(); print("TASTI: premi e rilascia, uno alla volta", flush=True)
    while time.time() - t < secondi:
        b = l.chiedi(5, 0, 0, 256, 4000); ora = struct.unpack_from("<6I", b, 16)
        if ora != prima: print(f"{time.time() - t:5.1f} s", ", ".join(f"{n} = {x:x}" for n, x in zip(TASTI, ora)), flush=True); prima = ora
        time.sleep(.05)


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3): sys.exit(__doc__)
    dati = immagine(sys.argv[1])
    if len(sys.argv) == 2: print("costruito, niente USB"); sys.exit()
    c = Path(sys.argv[2]); c.mkdir(parents=True)
    l = avvia(dati); print("ROM LETTA" if raccogli(l, c) else "ROM non leggibile per intero", flush=True); tasti(l)
