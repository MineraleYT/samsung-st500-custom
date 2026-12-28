#!/usr/bin/env python3
"""Dalla modalita' di emergenza legge la ROM di avvio (32 KB da BFC00000) e la spedisce al Mac sul canale USB 81.

Solo RAM: il programma inviato non contiene accessi alla memoria permanente ne' al suo controllore, e non invia F0.
Rispetto a spedisci_rom.py: riaccende il clock dell'USB, toglie il blocco dal canale 81, ha un limite a ogni attesa,
stacca l'USB in modo pulito e torna sempre alla ROM. Se l'invio non riesce, il ritardo prima di sparire e' un codice.

  python3 analisi/studio/prove-usb/leggi_rom_emergenza.py UFFICIALE.elf              (solo costruzione, niente USB)
  python3 analisi/studio/prove-usb/leggi_rom_emergenza.py UFFICIALE.elf CARTELLA     (macchina, solo se l'utente lo chiede)
"""
import struct, sys, time
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[3] / "local-research/.deps")]
from stili_nuovi import asm, li

INGRESSO, POS = 0x80010040, 0x200 + 0x2B4 + 0x40      # primo codice del caricatore: indirizzo, posto nel file
POSG = 0x200 + 0x114                                  # gestore degli errori, a 80000180
TESTA, MEM, ROM = 0xA1800000, 0xA1801000, 0xA1810000  # RAM esterna, senza cache
USB, CODE, TD, PONTE = 0xB0100000, 0xB0101000, 0xB0101280, 0xB0101300    # registri; code, descrittore e 64 byte interni
FIRMA, CATTIVA, SECONDO = 0x4D4F5221, 0xBAD0BAD0, 135_000_000            # Count conta a meta' dei 270 MHz
SPIE = [0xB000800C, 0xB0100140, 0xB0100144, 0xB0100158, 0xB0100184, 0xB01001C0, 0xB01001C4, 0xB0100154, 0xB0103010, 0xB010302C,
        0xB0802000, 0xB0802008, 0xB0802018, 0xB0802020, 0xB0802024, 0xB080203C, 0x90009400, 0xBFC003D4, 0xB000821C, 0xB000820C]
PARTI = [("testa", TESTA, 0x100), ("sram", MEM, 0x2000), ("rom", ROM, 0x8000)]


def gestore():      # salta l'istruzione che ha dato errore; s7 conta gli errori
    return struct.pack("<8I", 0x401A7000, 0, 0x275A0004, 0x409A7000, 0x26F70001, 0, 0x42000018, 0)


def programma(sec=SECONDO):
    AND = lambda d, a, b: ("w", a << 21 | b << 16 | d << 11 | 0x24)
    OR = lambda d, a, b: ("w", a << 21 | b << 16 | d << 11 | 0x25)
    SUB = lambda d, a, b: ("w", a << 21 | b << 16 | d << 11 | 0x23)
    SLTU = lambda d, a, b: ("w", a << 21 | b << 16 | d << 11 | 0x2B)
    V0, V1, A0, A1, T0, T1, T2, T3, T4 = 2, 3, 4, 5, 8, 9, 10, 11, 12
    conta = lambda r: ("w", 0x40004800 | r << 16)     # r = Count
    def leggi(a): return [*li("t0", a), *li("t3", CATTIVA), ("lw", "t3", 0, "t0"), ("nop",)]
    def copia(n, da, a, lungo):
        return [*li("t1", da), *li("t2", da + lungo), *li("t0", a), f"c{n}", *li("t3", CATTIVA), ("lw", "t3", 0, "t1"), ("nop",),
                ("sw", "t3", 0, "t0"), ("addiu", "t1", "t1", 4), ("bne", "t1", "t2", f"c{n}"), ("addiu", "t0", "t0", 4)]
    # interruzioni spente, errori al gestore (BEV, ERL, EXL, IE = 0)
    r = [("w", 0x40116000), *li("t2", 0xFFBFFFF8), ("w", 0x022A4824), ("w", 0x40896000), *[("nop",)] * 4, ("addu", "s7", "zero", "zero"),
         *li("s0", TESTA)]
    # clock USB: valore trovato in s4, poi unita' 5 accesa come fa il caricatore
    r += [*leggi(0xB000800C), ("addu", "s4", "t3", "zero"), ("ori", "t3", "t3", 0x40), ("sw", "t3", 0, "t0"), ("lw", "t3", 0, "t0"),
          conta(T1), *li("t2", sec // 100), "p", conta(T3), ("nop",), SUB(T3, T3, T1), SLTU(T3, T3, T2), ("bne", "t3", "zero", "p"), ("nop",)]
    r += [*li("t1", FIRMA), ("sw", "t1", 0, "s0"), ("w", 0xAE110004)]          # firma; Status trovato
    r += [("sw", "s4", 8, "s0"), ("w", 0x400B7800), ("sw", "t3", 12, "s0"), ("w", 0x400B8000), ("sw", "t3", 16, "s0")]    # PRId, Config
    for k, a in enumerate(SPIE): r += [*leggi(a), ("sw", "t3", 0x20 + 4 * k, "s0")]
    r += [("addu", "s6", "s7", "zero"), ("sw", "s6", 20, "s0")]        # errori prima della copia
    # memoria interna, poi ROM: prima com'e', poi (solo se non si legge) con i banchi dati al processore come fa Reboot
    r += copia("m", 0x90008000, MEM, 0x2000) + copia("a", 0xBFC00000, ROM, 0x8000)
    r += [("addiu", "s5", "zero", 1), *li("t0", ROM), ("lw", "t1", 0, "t0"), *li("t2", CATTIVA), ("bne", "t1", "t2", "letta"), ("nop",),
          *li("t0", 0xB0802000), ("sw", "zero", 0, "t0"), ("sw", "zero", 8, "t0"), ("sw", "zero", 0x18, "t0"),
          ("addiu", "t1", "zero", 0xF), ("sw", "t1", 0x3C, "t0"), ("lw", "t1", 0x3C, "t0")] + copia("b", 0xBFC00000, ROM, 0x8000)
    r += [("addiu", "s5", "zero", 2), *li("t0", ROM), ("lw", "t1", 0, "t0"), *li("t2", CATTIVA), ("bne", "t1", "t2", "letta"), ("nop",),
          ("addu", "s5", "zero", "zero"), "letta", ("sw", "s5", 24, "s0"), ("sw", "s7", 28, "s0")]
    # somma di controllo a 32 bit di sram e rom
    for n, (a, l) in enumerate([(MEM, 0x2000), (ROM, 0x8000)]):
        r += [*li("t1", a), *li("t2", a + l), ("addu", "t3", "zero", "zero"), f"s{n}", ("lw", "t0", 0, "t1"), ("addiu", "t1", "t1", 4),
              ("bne", "t1", "t2", f"s{n}"), ("addu", "t3", "t3", "t0"), ("sw", "t3", 0x74 + 4 * n, "s0")]
    # canale 81: coda della ROM se e' nella memoria interna, altrimenti la nostra
    r += [*li("s2", USB), ("lw", "t1", 0x158, "s2"), ("nop",), ("w", 0x00095F02), ("addiu", "t2", "zero", 8), *li("s1", CODE),
          ("bne", "t3", "t2", "nostra"), ("nop",), ("w", 0x312A0800), ("beq", "zero", "zero", "coda"), ("addu", "s1", "s1", "t2"),
          "nostra", *li("t1", 0x80000000), ("sw", "t1", 0x158, "s2"),
          "coda", ("addiu", "s1", "s1", 0xC0), *li("s3", TD),
          *li("t2", 0x00020000), ("sw", "t2", 0x1B4, "s2"),                                   # svuota il canale
          ("lw", "t1", 0x1C4, "s2"), ("nop",), ("andi", "t1", "t1", 0xFFFF), *li("t2", 0x00C80000), OR(T1, T1, T2),    # via il blocco, DATA0
          ("sw", "t1", 0x1C4, "s2")]
    # t9 (r25) = modo: 0 dati presi dalla RAM esterna, 1 a pezzi di 64 byte dalla memoria interna dell'USB
    r += [*li("t9", 0), *li("a0", TESTA), *li("a1", 0x100), ("jal", "spedisci"), ("nop",), ("bne", "v0", "zero", "avanti"), ("nop",),
          ("addiu", "t9", "zero", 1), *li("a0", TESTA), *li("a1", 0x100), ("jal", "spedisci"), ("nop",), ("beq", "v0", "zero", "codice"), ("nop",), "avanti"]
    for _, a, l in PARTI[1:]: r += [*li("a0", a), *li("a1", l), ("jal", "spedisci"), ("nop",), ("beq", "v0", "zero", "codice"), ("nop",)]
    r += [("beq", "zero", "zero", "esci"), ("addiu", "s5", "zero", 1),
          # invio fallito: attesa di 1 + codice secondi. 1 = clock USB gia' acceso, 2 = ROM letta, 4 = registri USB leggibili
          "codice", ("w", 0x7C000000 | 20 << 21 | T1 << 16 | 6 << 6), SLTU(T2, 0, 21), ("sll", "t2", "t2", 1), ("addu", "s5", "t1", "t2"),
          *leggi(0xB0100140), *li("t2", CATTIVA), ("beq", "t3", "t2", "z"), ("nop",), ("addiu", "s5", "s5", 4), "z", ("addiu", "s5", "s5", 1),
          "esci", conta(T1), *li("t2", sec), "e", conta(T3), ("nop",), SUB(T3, T3, T1), SLTU(T3, T3, T2), ("bne", "t3", "zero", "e"), ("nop",),
          ("addiu", "s5", "s5", -1), ("bne", "s5", "zero", "esci"), ("nop",),
          # stacca l'USB, 0,3 s, e torna alla ROM in modo USB come Reboot
          ("sw", "zero", 0x148, "s2"), ("sw", "zero", 0x140, "s2"),
          conta(T1), *li("t2", sec * 3 // 10), "f", conta(T3), ("nop",), SUB(T3, T3, T1), SLTU(T3, T3, T2), ("bne", "t3", "zero", "f"), ("nop",),
          *li("t0", 0xB0802020), ("lw", "t1", 0, "t0"), ("nop",), ("andi", "t1", "t1", 3), ("ori", "t1", "t1", 0x700),
          *li("t2", 0x90009400), ("sw", "t1", 0, "t2"), ("lw", "t3", 0, "t2"),
          *li("t5", 0x80000000), *li("t6", 0x80002000), "svuota", ("w", 0xBDA10000), ("addiu", "t5", "t5", 16), ("bne", "t5", "t6", "svuota"), ("nop",),
          ("addiu", "t3", "zero", 0xF), *li("t4", 0xBFC003D4), ("sw", "t3", 0x1C, "t0"), *[("nop",)] * 5, ("jr", "t4"), ("nop",)]
    # spedisci(a0 indirizzo, a1 lunghezza): v0 = 1 se il Mac ha ricevuto tutto, 0 dopo 3 secondi senza progressi
    r += ["spedisci", *li("t4", 0x4000), ("beq", "t9", "zero", "s"), ("nop",), *li("t4", 0x40), "s", SLTU(T1, A1, T4), ("beq", "t1", "zero", "pieno"), ("nop",),
          ("addu", "t4", "a1", "zero"), "pieno", ("addu", "t5", "a0", "zero"), ("beq", "t9", "zero", "pronto"), ("nop",),
          *li("t0", PONTE), ("addu", "t1", "a0", "zero"), ("addu", "t2", "a0", "t4"),
          "ponte", ("lw", "t3", 0, "t1"), ("addiu", "t1", "t1", 4), ("sw", "t3", 0, "t0"), ("bne", "t1", "t2", "ponte"), ("addiu", "t0", "t0", 4),
          *li("t5", PONTE + 0xCFEFF000 & 0xFFFFFFFF), ("beq", "zero", "zero", "scrivi"), ("nop",),
          "pronto", *li("t1", 0x1FFFFFFF), AND(13, 13, T1),
          "scrivi", ("addiu", "t1", "zero", 1), ("sw", "t1", 0, "s3"), ("sll", "t1", "t4", 16), ("ori", "t1", "t1", 0x8080), ("sw", "t1", 4, "s3"),
          ("sw", "t5", 8, "s3"), ("w", 0x7C0D5804 | 0 << 6)]                                   # ins t5, zero, 0, 12: inizio pagina
    for k in range(4): r += [("addiu", "t5", "t5", 0x1000), ("sw", "t5", 12 + 4 * k, "s3")]
    r += [*li("t1", 0x20400000), ("sw", "t1", 0, "s1"), *li("t1", TD + 0xCFEFF000 & 0xFFFFFFFF), ("sw", "t1", 8, "s1"), ("sw", "zero", 12, "s1"),
          *li("t2", 0x00020000), ("sw", "t2", 0x1BC, "s2"), ("lw", "t1", 0, "s1"), ("sw", "t2", 0x1B0, "s2"),
          conta(T0), *li("t6", 3 * sec),
          "w", ("lw", "t1", 0x1BC, "s2"), ("nop",), AND(T1, T1, T2), ("bne", "t1", "zero", "fatto"), ("nop",),
          conta(T3), ("nop",), SUB(T3, T3, T0), SLTU(T3, T3, 14), ("bne", "t3", "zero", "w"), ("nop",),
          ("sw", "t2", 0x1B4, "s2"), ("jr", "ra"), ("addu", "v0", "zero", "zero"),
          "fatto", ("sw", "t2", 0x1BC, "s2"), ("addu", "a0", "a0", "t4"), SUB(A1, A1, T4), ("bne", "a1", "zero", "s"), ("nop",),
          ("jr", "ra"), ("addiu", "v0", "zero", 1)]
    ws, _ = asm(INGRESSO, r)
    return struct.pack(f"<{len(ws)}I", *ws)


def immagine(nome, sec=SECONDO):
    d = bytearray(open(nome, "rb").read()[:0x100000]); p, g = programma(sec), gestore()
    assert d[:4] == b"\0\2\0\0" and d[0x200:0x204] == b"\x7fELF"
    d[POS:POS + len(p)] = p; d[POSG:POSG + len(g)] = g
    return bytes(d)


def controlla(testa, sram, rom):
    """Restituisce (buona, righe da mostrare)."""
    w = struct.unpack("<64I", testa); s = lambda b: sum(struct.unpack(f"<{len(b) // 4}I", b)) & 0xFFFFFFFF
    r = [f"Status {w[1]:08x}  clock USB trovato {'acceso' if w[2] & 64 else 'spento'} ({w[2]:08x})  PRId {w[3]:08x}  Config {w[4]:08x}"]
    r += [f"  {a:08x} = {x:08x}" for a, x in zip(SPIE, w[8:])]
    r += [f"lettura della ROM: {('NON riuscita', 'riuscita subito', 'riuscita dopo i banchi')[w[6]] if w[6] < 3 else w[6]}; errori {w[5]} -> {w[7]}"]
    buona = w[0] == FIRMA and s(sram) == w[29] and s(rom) == w[30] and w[6] in (1, 2)
    return buona, r + [f"somme: sram {s(sram) == w[29]}, rom {s(rom) == w[30]}"]


def leggi(dati, cartella, giro):
    import usb.core, usb.util
    trova = lambda: usb.core.find(idVendor=0x595, idProduct=0x6161)
    d = trova()
    if d is None or d.bcdUSB != 0x110: sys.exit("STOP: la ROM non e' in emergenza")
    d.set_configuration()                             # mai d.reset(): blocca i canali dati
    d.write(1, dati[:0x200], 3000); time.sleep(.5)
    for k in range(0x200, len(dati), 4096): d.write(1, dati[k:k + 4096], 3000)
    t = time.time(); print(f"giro {giro}: programma inviato", flush=True); time.sleep(1)     # il canale va sbloccato prima di leggere
    pezzi, ok = [], False
    try:
        for nome, _, l in PARTI:
            b = b""
            while len(b) < l: b += bytes(d.read(0x81, min(l - len(b), 0x4000), 8000 if not pezzi else 4000))
            pezzi.append(b)
        ok, righe = controlla(*pezzi); print("\n".join(righe), flush=True)
    except usb.core.USBError as x: print(f"lettura interrotta dopo {time.time() - t:.1f} s, parti complete {len(pezzi)}: {x}", flush=True)
    for (nome, _, _), b in zip(PARTI, pezzi):
        with open(Path(cartella) / f"{nome}-{giro}.bin", "xb") as f: f.write(b)
    usb.util.dispose_resources(d); d = None; prima = True
    while time.time() - t < 25:                       # da qui si guarda soltanto
        ora = trova() is not None
        if ora != prima: print(f"{time.time() - t:6.2f} s", "presente" if ora else "assente", flush=True)
        if ora and not prima: time.sleep(1.5); return ok, True
        prima = ora; time.sleep(.02)
    return ok, False


def principale():
    if len(sys.argv) not in (2, 3): sys.exit(__doc__)
    dati = immagine(sys.argv[1])
    if len(sys.argv) == 2: print(f"costruito, niente USB: {len(programma()) // 4} parole"); return
    c = Path(sys.argv[2]); c.mkdir()                  # deve essere nuova
    import confronti_emergenza as ce
    ce.attesa_macchina()
    ok, torna = leggi(dati, c, 1)
    if ok and torna: ok2, _ = leggi(dati, c, 2); print("due letture identiche:", ok2 and (c / "rom-1.bin").read_bytes() == (c / "rom-2.bin").read_bytes())
    print("ROM letta" if ok else "ROM non letta")


if __name__ == "__main__": principale()
