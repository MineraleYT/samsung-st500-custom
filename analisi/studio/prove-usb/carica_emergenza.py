#!/usr/bin/env python3
"""Manda alla ROM (0595:6161, canale 01) il primo MB del firmware ufficiale, solo in RAM.

  originale  caricatore Samsung intatto: aspetta il comando F0, che questo script NON invia mai
  ritorno    l'ingresso del caricatore e' sostituito: aspetta, poi fa ripartire la ROM con un errore voluto
  avvia      come ritorno, ma fa partire il firmware normale dalla memoria interna
  copia      come avvia, ma prima copia i primi 16 KB della ROM in piu' punti della RAM
Nessuno scrive nella memoria permanente. Per uscire: togliere la batteria 10 secondi.

  python3 analisi/studio/prove-usb/carica_emergenza.py FILE_UFFICIALE.elf originale|ritorno|avvia|copia [ATTESA 1-15]
"""
import struct, sys, time
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[3] / "local-research/.deps")]

INGRESSO, POS = 0x80010040, 0x200 + 0x2B4 + 0x40      # primo codice del caricatore: indirizzo, posto nel file
DIAG = [0xA4C00000]
SPIE = [0xB0100140, 0xB0100158, 0xB0100184, 0xB01001C4, 0xB0100148, 0xB0103010, 0xB0802000, 0xB0802008, 0xB0802018,
        0xB0802020, 0xB0802024, 0xB080203C, 0x90009400, 0xBFC00000, 0xBFC003D4, 0xBFC02014, 0x90009200, 0xB8000024]
POSG = 0x200 + 0x114
COPIE = [0xA1800000 + k * 0x400000 for k in range(12)]  # una ogni 4 MB, 16 KB ciascuna + firma
FIRMA, LUNGO = 0x524F4D21, 0x4000


def gestore():      # a 80000180: salta l'istruzione che ha dato errore
    return struct.pack("<8I", 0x401A7000, 0, 0x275A0004, 0x409A7000, 0, 0, 0x42000018, 0)


def programma(quale, attesa=1):
    from stili_nuovi import asm, li
    # la ROM ha gia' staccato e spento l'USB: NON toccare i suoi registri (errore di bus, e la ROM riparte da capo)
    # prima spegne le interruzioni (Status, bit 0): mfc0 t1 / and / mtc0 t1
    # diagnosi: Status, Cause, EBase, PRId, Count, poi i registri di SPIE (BAD0BAD0 = illeggibile)
    diag = [*li("t7", DIAG[0])]
    for k, w in enumerate((0x400B6000, 0x400B6800, 0x400B7801, 0x400B7800, 0x400B4800)): diag += [("w", w), ("nop",), ("sw", "t3", 4 * k, "t7")]
    spie = [("w", 0x400B4800), ("nop",), ("sw", "t3", 0x14, "t7")]
    for k, a in enumerate(SPIE): spie += [*li("t0", a), *li("t3", 0xBAD0BAD0), ("lw", "t3", 0, "t0"), ("nop",), ("sw", "t3", 0x20 + 4 * k, "t7")]
    spie += [*li("t3", FIRMA), ("sw", "t3", 0x78, "t7")]
    # interruzioni spente ed errori mandati al gestore a 80000180 (Status: via IE, EXL, ERL, BEV)
    r = diag + [("w", 0x40096000), *li("t2", 0xFFBFFFF8), ("w", 0x012A4824), ("w", 0x40896000), *[("nop",)] * 4]
    if quale == "ritorno":      # attesa sul contatore Count; non si sa se nella ROM sia attivo
        r += [("w", 0x400A4800), *li("t3", attesa * 0x08000000),                      # t2 = Count
         "aspetta", ("w", 0x400C4800), ("nop",), ("w", 0x018A6023), ("w", 0x018B682B), ("bne", "t5", "zero", "aspetta"), ("nop",)]
    r += spie
    if quale == "copia":
        r += [*li("t0", COPIE[0]), *li("t4", COPIE[-1] + 0x400000), *li("t5", 0x400000),
                  "copia", *li("t1", 0xBFC00000), ("addiu", "t2", "zero", LUNGO // 4), ("addu", "t6", "t0", "zero"),
                  "parola", *li("t3", 0xBAD0BAD0), ("lw", "t3", 0, "t1"), ("nop",), ("addiu", "t1", "t1", 4), ("sw", "t3", 0, "t6"), ("addiu", "t2", "t2", -1),
                  ("bne", "t2", "zero", "parola"), ("addiu", "t6", "t6", 4),
                  *li("t3", FIRMA), ("sw", "t3", 0, "t6"), ("addu", "t0", "t0", "t5"), ("bne", "t0", "t4", "copia"), ("nop",)]
    if quale == "ritorno":
        # gestore degli errori della ROM rimesso (BEV = 1), poi un errore voluto: la ROM riparte da capo, pulita
        r += [("w", 0x40096000), *li("t2", 0x00400000), ("w", 0x012A4825), ("w", 0x40896000), *[("nop",)] * 4,
              *li("t0", 0xB0100140), ("lw", "t1", 0, "t0"), *[("nop",)] * 4, "fermo", ("beq", "zero", "zero", "fermo"), ("nop",)]
        ws, _ = asm(INGRESSO, r)
        return struct.pack(f"<{len(ws)}I", *ws)
    # uscita come Reboot 8002d794: clock accesi, banchi al processore PRIMA di scrivere la sorgente, cache svuotata, salto
    r += [*li("t0", 0xB0800130), ("addiu", "t1", "zero", 1), ("sw", "t1", 0, "t0"),
          *li("t0", 0xB0008228), ("sw", "t1", 0, "t0"),
          *li("t0", 0xB000800C), *li("t1", 0x040D63DF), ("sw", "t1", 0, "t0"),      # unita' accese dal firmware + flash
          *li("t0", 0xB0802020), ("sw", "zero", -0x20, "t0"), ("sw", "zero", -0x18, "t0"), ("sw", "zero", -8, "t0"),
          ("addiu", "t3", "zero", 0xF), ("sw", "t3", 0x1C, "t0"), ("lw", "t3", 4, "t0"),
          ("lw", "t1", 0, "t0"), ("nop",), ("andi", "t1", "t1", 3), ("ori", "t1", "t1", 0x10 << 6),
          *li("t2", 0x90009400), ("sw", "t1", 0, "t2"), ("lw", "t3", 0, "t2"),
          *li("t5", 0x80000000), *li("t6", 0x80002000), "svuota", ("w", 0xBDA10000), ("addiu", "t5", "t5", 16),
          ("bne", "t5", "t6", "svuota"), ("nop",), ("lw", "t3", 0, "t2"), *li("t7", DIAG[0]), ("sw", "t3", 0x7C, "t7"),
          ("addiu", "t3", "zero", 0xF), *li("t4", 0xBFC003D4), ("sw", "t3", 0x1C, "t0"),
          *[("nop",)] * 5, ("jr", "t4"), ("nop",)]
    ws, _ = asm(INGRESSO, r)
    return struct.pack(f"<{len(ws)}I", *ws)



def principale():
    if len(sys.argv) not in (3, 4): sys.exit(__doc__)
    import usb.core, usb.util

    def trova(): return usb.core.find(idVendor=0x595, idProduct=0x6161)
    def canali(d): return [hex(e.bEndpointAddress) for e in d[0][(0, 0)]], hex(d.bcdUSB)


    quale = sys.argv[2]
    if quale not in ("originale", "ritorno", "avvia", "copia"): sys.exit(__doc__)
    dati = open(sys.argv[1], "rb").read()[:0x100000]
    assert dati[:4] == b"\0\2\0\0" and dati[0x200:0x204] == b"\x7fELF"
    if quale != "originale":
        p = programma(quale, int(sys.argv[3]) if len(sys.argv) > 3 else 1); dati = dati[:POS] + p + dati[POS + len(p):]
        g = gestore(); dati = dati[:POSG] + g + dati[POSG + len(g):]
    d = trova()
    if d is None: sys.exit("modalita' di emergenza non trovata")
    print("prima:", *canali(d))
    if canali(d)[0] != ["0x81", "0x1"]: sys.exit("non e' la ROM")
    # NON usare d.reset(): dopo un reset USB la ROM blocca i canali dati (visto), e serve togliere la batteria
    d.set_configuration()


    fatti = 0; t = time.time()
    try:
        for passo in [64] * 8 + [512] * 8 + [4096] * 255:
            b = dati[fatti:fatti + passo]
            if not b: break
            n = d.write(1, b, 3000); fatti += n
            if n != len(b): break
            if fatti == 0x200: print("intestazione accettata", flush=True); time.sleep(.5)   # la ROM prepara la RAM
        print(f"inviati {fatti:#x} byte in {time.time() - t:.1f} s")
    except usb.core.USBError as e:
        print(f"fermo a {fatti:#x} dopo {time.time() - t:.1f} s: {e}")
    usb.util.dispose_resources(d)
    prima = None
    while time.time() - t < 25:
        ora = trova() is not None
        if ora != prima: print(f"  {time.time() - t:6.2f} s", "PRESENTE" if ora else "ASSENTE", flush=True); prima = ora
        time.sleep(.02)


if __name__ == "__main__": principale()
