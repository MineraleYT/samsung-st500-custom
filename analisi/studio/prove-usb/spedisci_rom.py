#!/usr/bin/env python3
"""Dalla modalita' di emergenza (0595:6161) fa eseguire un programmino che spedisce al Mac la ROM di avvio.

Invia il primo MB ufficiale con due pezzi cambiati (ingresso del caricatore e gestore degli errori a
80000180), solo in RAM. Il programmino usa il canale USB 81 gia' aperto dalla ROM. Niente scritture
nella memoria permanente, niente comandi alla flash. Alla fine stacca l'USB e torna alla ROM.

  python3 analisi/studio/prove-usb/spedisci_rom.py FILE_UFFICIALE.elf USCITA.bin
"""
import struct, sys, time
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[3] / "local-research/.deps")]
from stili_nuovi import asm, li
INGRESSO, POS = 0x80010040, 0x200 + 0x2B4 + 0x40
GEST, POSG = 0x80000180, 0x200 + 0x114
DIAG, BUF = 0xA1800000, 0xA1810000                    # RAM esterna, senza cache
USB, CODA, TD = 0xB0100000, 0xB01010C0, 0xB01011E0    # registri; coda e descrittore del canale 1 in uscita
DMA = 0xCFEFF000                                      # memoria interna dell'USB vista dal controllore
BLOCCHI = [(DIAG, 64), (BUF, 0x4000), (BUF + 0x4000, 0x4000), (DIAG + 64, 64)]
SPIE = [0xB0100158, 0xB01001C4, 0xB0100140, 0xB0100184, 0xB0802020, 0xB0802024, 0xB080203C, 0x90009400, 0xBFC003D4]


def gestore():      # salta l'istruzione che ha dato errore; s7 conta, s6 tiene l'ultima causa
    return struct.pack("<8I", 0x401A7000, 0x40166800, 0x275A0004, 0x409A7000, 0x26F70001, 0, 0x42000018, 0)


def programma():
    r = [("w", 0x40096000), *li("t2", 0xFFBFFFF8), ("w", 0x012A4824), ("w", 0x40896000), *[("nop",)] * 4,
         ("addu", "s7", "zero", "zero"), ("addu", "s6", "zero", "zero")]
    r += li("s0", DIAG)
    for k, a in enumerate(SPIE):
        r += [*li("t3", 0xBAD0BAD0), *li("t0", a), ("lw", "t3", 0, "t0"), ("nop",), ("sw", "t3", 4 * k, "s0")]
    r += [("w", 0x400B7800), ("sw", "t3", 0x30, "s0"), ("w", 0x400B6000), ("sw", "t3", 0x34, "s0"),
          ("sw", "s7", 0x38, "s0"), ("sw", "s6", 0x3C, "s0")]
    # coda nostra nella memoria interna dell'USB
    r += [*li("s1", CODA), *li("t1", 0x20400000), ("sw", "t1", 0, "s1"), ("sw", "zero", 4, "s1"),
          *li("s2", USB), *li("t1", CODA - 0xC0 + DMA & 0xFFFFFFFF), ("sw", "t1", 0x158, "s2"), *li("s3", TD),
          ("lw", "t1", 0x1C4, "s2"), *li("t2", 0x00880000), ("w", 0x012A4825), ("sw", "t1", 0x1C4, "s2")]
    for n, (a, l) in enumerate(BLOCCHI):
        if n == 1:          # copia la ROM; le parole illeggibili restano BAD0BAD0
            r += [("sw", "zero", 0, "s0"), *li("t1", 0xBFC00000), *li("t2", 0xBFC08000), *li("t0", BUF),
                  "copia", *li("t3", 0xBAD0BAD0), ("lw", "t3", 0, "t1"), ("nop",), ("sw", "t3", 0, "t0"),
                  ("addiu", "t1", "t1", 4), ("bne", "t1", "t2", "copia"), ("addiu", "t0", "t0", 4)]
        if n == 3:
            for k in range(16): r += [("sw", "zero", 64 + 4 * k, "s0")]
            r += [*li("t1", 0x46494E45), ("sw", "t1", 64, "s0"), ("sw", "s7", 68, "s0"), ("sw", "s6", 72, "s0")]
        f = a & 0x1FFFFFFF
        r += [("addiu", "t1", "zero", 1), ("sw", "t1", 0, "s3"), *li("t1", l << 16 | 0x8080), ("sw", "t1", 4, "s3")]
        for k in range(5): r += [*li("t1", f + 0x1000 * k), ("sw", "t1", 8 + 4 * k, "s3")]
        r += [*li("t1", TD + DMA & 0xFFFFFFFF), ("sw", "t1", 8, "s1"), ("sw", "zero", 12, "s1"),
              *li("t2", 0x00020000), ("sw", "t2", 0x1BC, "s2"), ("lw", "t1", 0, "s1"), ("sw", "t2", 0x1B0, "s2"),
              f"attesa{n}", ("lw", "t1", 0x1BC, "s2"), ("nop",), ("w", 0x012A4824), ("beq", "t1", "zero", f"attesa{n}"), ("nop",),
              ("sw", "t2", 0x1BC, "s2")]
    # stacca l'USB e torna alla ROM (come Reboot)
    r += [("lw", "t1", 0x140, "s2"), ("addiu", "t2", "zero", -2), ("w", 0x012A4824), ("sw", "t1", 0x140, "s2"),
          *li("t0", 0xB0802020), ("lw", "t1", 0, "t0"), ("nop",), ("andi", "t1", "t1", 3), ("ori", "t1", "t1", 0x700),
          *li("t2", 0x90009400), ("sw", "t1", 0, "t2"), ("lw", "t3", 0, "t2"),
          *li("t5", 0x80000000), *li("t6", 0x80002000), "svuota", ("w", 0xBDA10000), ("addiu", "t5", "t5", 16),
          ("bne", "t5", "t6", "svuota"), ("nop",), ("addiu", "t3", "zero", 0xF), *li("t4", 0xBFC003D4),
          ("sw", "t3", 0x1C, "t0"), *[("nop",)] * 5, ("jr", "t4"), ("nop",)]
    ws, _ = asm(INGRESSO, r)
    return struct.pack(f"<{len(ws)}I", *ws)


def immagine(nome):
    d = bytearray(open(nome, "rb").read()[:0x100000]); p, g = programma(), gestore()
    assert d[:4] == b"\0\2\0\0" and d[0x200:0x204] == b"\x7fELF"
    d[POS:POS + len(p)] = p; d[POSG:POSG + len(g)] = g
    return bytes(d)


def principale():
    if len(sys.argv) != 3: sys.exit(__doc__)
    import usb.core
    dati = immagine(sys.argv[1])
    d = usb.core.find(idVendor=0x595, idProduct=0x6161)
    if d is None: sys.exit("modalita' di emergenza non trovata")
    if [e.bEndpointAddress for e in d[0][(0, 0)]] != [0x81, 1]: sys.exit("non e' la ROM")
    d.set_configuration()           # mai d.reset(): blocca i canali dati
    d.write(1, dati[:0x200], 3000); time.sleep(.5)
    for k in range(0x200, len(dati), 4096): d.write(1, dati[k:k + 4096], 3000)
    print("programma inviato", flush=True)
    t = bytes(d.read(0x81, 64, 3000)); w = struct.unpack("<16I", t)
    for a, x in zip(SPIE, w): print(f"  {a:08x} = {x:08x}")
    print(f"  PRId {w[12]:08x} Status {w[13]:08x} errori {w[14]} causa {w[15]:#x}", flush=True)
    rom = b""
    while len(rom) < 0x8000: rom += bytes(d.read(0x81, 0x4000, 5000))
    fine = struct.unpack("<16I", bytes(d.read(0x81, 64, 3000)))
    print(f"ricevuti {len(rom)} byte; fine {fine[0]:08x}, errori di lettura {fine[1]}, ultima causa {fine[2]:#x}")
    with open(sys.argv[2], "xb") as f: f.write(rom)


if __name__ == "__main__": principale()
