#!/usr/bin/env python3
"""Copia la ROM di avvio (BFC00000, 32 KB) facendo eseguire alla ST500 un programmino in RAM.

La lettura diretta blocca la macchina: CopInit assegna la ROM al coprocessore (B0802008 = 1).
Mettere 0 in B0802008 e B0802018 non basta (provato: si blocca lo stesso). Il programmino spegne le
interruzioni, prepara gli stessi registri di Reboot, copia un pezzo in RAM e rimette i valori di
prima. Un gestore provvisorio recupera gli errori di lettura segnalati dal processore. Niente scritture nella memoria permanente.
ESITO SULLA MACCHINA: la ROM risponde sempre con un errore di bus, recuperato. Non legge la ROM.
Si avvia dal comando USB 42 (scorrimento miniature), di cui si cambia per poco il puntatore.

  python3 analisi/studio/prove-usb/copia_rom.py FILE_NUOVO.bin [--riprova]
"""
import struct, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import stili_nuovi as sn
pm = sn.pm
CMD = 0x42
VOCE = 0x809ABD88 + 8 * CMD             # tabella dei comandi: funzione, tipo
COD, CTRL, BUF = 0x80797000, 0x80797400, 0x80794800
ROM, FINE, PEZZO = 0xBFC00000, 0xBFC08000, 0x2000
REG = (0xB0800130, 0xB0802008, 0xB0802018, 0xB080203C)
COP, BANCHI, UNITA = 0x80084328, 0x800182BC, 0x8000DEBC  # copie in RAM: B0800130 si puo' solo scrivere
VETT, ORIG = 0x80000180, (0x3C1AB080, 0x375A2024, 0x8F5A0000, 0x17400004)
U = 0x20000000                          # stesso indirizzo, senza cache


def programma(lettura=(("lw", "t7", 0, "t3"), ("addiu", "t3", "t3", 4), ("sw", "t7", 0, "t2"), ("nop",), ("nop",), ("addiu", "t2", "t2", 4))):
    # CTRL: +0 inizio, +4 parole, +8 esito, +c causa dell'errore, +10 punto dell'errore, +14 registri di prima, +2c preparazione, +30 valori di B0802008, B0802018, B080203C
    def corpo(gest):
        r = [("addiu", "sp", "sp", -0x20), ("sw", "ra", 0x1C, "sp"), ("sw", "s0", 0x18, "sp"),
             ("jal", 0x8003FDD8), ("addiu", "a0", "zero", 0), ("addu", "s0", "v0", "zero")]
        def vettore(ws):                # gestore degli errori del processore, 4 parole
            x = sn.li("t0", VETT | U)
            for k, w in enumerate(ws): x += [*sn.li("t1", w), ("sw", "t1", 4 * k, "t0")]
            return x + [("lw", "t1", 12, "t0"), ("jal", 0x8002FE7C), ("nop",)]
        # lui k0 / ori k0 / jr k0: nel gestore si possono usare solo k0 e k1
        salto = [0x3C1A0000 | (gest | U) >> 16, 0x375A0000 | gest & 0xFFFF, 0x03400008, 0]
        r += vettore(salto)
        r += [*sn.li("t0", CTRL | U), *sn.li("t2", BUF | U), ("lw", "t3", 0, "t0"), ("lw", "t4", 4, "t0")]
        r += [*sn.li("t1", COP), ("lw", "t5", 0, "t1"), ("nop",), ("sltiu", "t5", "t5", 1), ("sw", "t5", 0x14, "t0"),
              *sn.li("t1", REG[1]), ("lw", "t5", 0, "t1"), ("lw", "t6", 0x10, "t1"), ("sw", "t5", 0x18, "t0"), ("sw", "t6", 0x1C, "t0"),
              *sn.li("t1", BANCHI), ("lw", "t1", 0, "t1"), ("nop",), ("lw", "t5", 0x10, "t1"), ("nop",), ("sw", "t5", 0x20, "t0")]
        r += [("lw", "t5", 0x2C, "t0"), ("nop",), ("beq", "t5", "zero", "pronto"), ("nop",)]
        # come Reboot: coprocessore fermo, unita' 2 accesa, ROM e banchi interni al processore
        r += [*sn.li("t1", REG[0]), ("addiu", "t6", "zero", 1), ("sw", "t6", 0, "t1"),
              ("addiu", "a0", "zero", 2), ("jal", UNITA), ("addiu", "a1", "zero", 1),
              *sn.li("t0", CTRL | U), *sn.li("t2", BUF | U), ("lw", "t3", 0, "t0"), ("lw", "t4", 4, "t0"),
              *sn.li("t1", REG[1]), ("lw", "t5", 0x30, "t0"), ("lw", "t6", 0x34, "t0"), ("sw", "t5", 0, "t1"), ("sw", "t6", 0x10, "t1"),
              ("lw", "t6", 0x38, "t0"), ("nop",), ("sw", "t6", 0x34, "t1"), ("lw", "t6", 0x1C, "t1")] + [("nop",)] * 8
        r += ["pronto", "giro", ("beq", "t4", "zero", "via"), ("addiu", "t4", "t4", -1),
              *lettura, ("bne", "zero", "t2", "giro"), ("nop",), "via"]
        r += [*sn.li("t0", CTRL | U), ("lw", "t5", 0x2C, "t0"), ("nop",), ("beq", "t5", "zero", "fine"), ("nop",)]
        for k in (3, 2, 1, 0): r += [*sn.li("t1", REG[k]), ("lw", "t5", 0x14 + 4 * k, "t0"), ("nop",), ("sw", "t5", 0, "t1")]
        r += [*sn.li("t1", REG[1]), ("lw", "t6", 0x1C, "t1"), ("addiu", "a0", "zero", 2), ("jal", UNITA), ("addiu", "a1", "zero", 0)]
        r += ["fine", *vettore(ORIG), *sn.li("t0", CTRL | U), *sn.li("t7", 0x0C0FFEE0), ("sw", "t7", 8, "t0"),
              ("jal", 0x8003FDD8), ("addu", "a0", "s0", "zero"),
              ("lw", "ra", 0x1C, "sp"), ("lw", "s0", 0x18, "sp"), ("addiu", "v0", "zero", 0), ("jr", "ra"), ("addiu", "sp", "sp", 0x20)]
        return r
    n = len(sn.asm(COD, corpo(COD))[0]); gest = COD + 4 * n + 15 & ~15
    ws, eti = sn.asm(COD, corpo(gest))
    ws += [0] * ((gest - COD) // 4 - len(ws))
    c, v = CTRL | U, eti["via"]
    ws += [0x3C1B0000 | c >> 16, 0x377B0000 | c & 0xFFFF,   # k1 = CTRL
           0x401A6800, 0, 0xAF7A000C,                       # causa -> +c
           0x401A7000, 0, 0xAF7A0010,                       # punto -> +10
           0x3C1A0000 | v >> 16, 0x375A0000 | v & 0xFFFF, 0x409A7000, 0, 0, 0, 0x42000018, 0]  # riprende da "via"
    assert COD + 4 * len(ws) <= CTRL
    return struct.pack(f"<{len(ws)}I", *ws)


def pezzo(c, a, n, prepara=1, val=(0, 0, 0xF), resa=1):
    pm.scrivi(c, CTRL | U, struct.pack("<15I", a, n // 4, *[0] * 9, prepara, *val))
    c._t(0x40, 0, CMD << 8, 0, b"")
    for _ in range(20):
        time.sleep(.1)
        r = struct.unpack("<12I", pm.leggi(c, CTRL | U, 48))
        if r[2] == 0x0C0FFEE0: return pm.leggi(c, BUF | U, n * resa), r
    raise pm.Stop("il programmino non ha risposto")


def principale(c, uscita):
    if c.versione()[2:] != pm.FIRMA: raise pm.Stop("versione inattesa")
    print("1. macchina riconosciuta", flush=True)
    L = sn.firmware(); cod = programma(); orig = L(VOCE)
    if pm.parola(c, VOCE) != orig: raise pm.Stop("tabella dei comandi inattesa")
    if pm.leggi(c, VETT | U, 16) != struct.pack("<4I", *ORIG): raise pm.Stop("gestore degli errori inatteso")
    if pm.parola(c, COP) not in (0, 1): raise pm.Stop("stato del coprocessore inatteso")
    for a, n in ((COD, len(cod)), (CTRL, 60), (BUF, 16)):
        if pm.leggi(c, a | U, n) != b"".join(struct.pack("<I", L(a + k)) for k in range(0, n, 4)):
            if "--riprova" not in sys.argv: raise pm.Stop("zona di lavoro gia' usata: spegni e riaccendi, o usa --riprova se l'ha usata questo script")
    pm.scrivi(c, COD | U, cod); pm.scrivi(c, VOCE, struct.pack("<I", COD))
    print("2. programmino caricato e riletto", flush=True)
    def viva():
        if c.versione()[2:] != pm.FIRMA or pm.leggi(c, VETT | U, 16) != struct.pack("<4I", *ORIG): raise pm.Stop("la macchina non risponde bene")
    try:
        b, r = pezzo(c, COD, 4, 0)
        if b != cod[:4] or r[3]: raise pm.Stop(f"lettura della RAM fallita: causa {r[3]:#x}, punto {r[4]:#x}")
        viva(); print("3. lettura della RAM riuscita; registri " + " ".join(f"{x:#x}" for x in r[5:9]), flush=True)
        b, r = pezzo(c, CTRL + 1, 4, 0)
        if r[3] >> 2 & 31 != 4: raise pm.Stop(f"il gestore degli errori non funziona (causa {r[3]:#x})")
        viva(); print("4. errore provocato e recuperato", flush=True)
        b, r = pezzo(c, COD, 4)
        if b != cod[:4] or r[3]: raise pm.Stop(f"preparazione fallita: causa {r[3]:#x}, punto {r[4]:#x}")
        viva(); print("5. preparazione dei registri riuscita; ora la ROM", flush=True)
        def rom(a, n):
            b, r = pezzo(c, a, n)
            if r[3]: raise pm.Stop(f"la ROM non risponde, ma l'errore e' stato recuperato: causa {r[3]:#x}, punto {r[4]:#x}")
            return b
        b = rom(ROM, 4); viva(); print(f"6. prima parola {b[::-1].hex()}", flush=True)
        tutto = b"".join(rom(a, PEZZO) for a in range(ROM, FINE, PEZZO))
        ancora = b"".join(rom(a, PEZZO) for a in range(ROM, FINE, PEZZO))
        if tutto != ancora: raise pm.Stop("due copie diverse")
        with open(uscita, "xb") as f: f.write(tutto)
        print(f"7. ROM copiata due volte, identica: {len(tutto)} byte, valori diversi {len(set(tutto))}")
    finally:
        try: pm.scrivi(c, VOCE, struct.pack("<I", orig))
        except pm.Stop: print("puntatore non ripristinato: spegni la macchina")


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1].startswith("-"): sys.exit(__doc__)
    try: principale(pm.Usb(), sys.argv[1])
    except pm.Stop as e: sys.exit(f"STOP: {e}. Se non risponde, togli la batteria.")
