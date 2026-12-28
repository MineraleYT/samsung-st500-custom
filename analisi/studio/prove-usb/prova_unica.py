#!/usr/bin/env python3
"""Prova unica del recupero: caricatore Samsung reso innocuo, con il punto di partenza rimesso in ordine.

Senza --invia NON usa l'USB: costruisce soltanto il file e lo descrive. Solo RAM, mai il comando F0.
Tutte le funzioni che scrivono la memoria permanente e l'avvio del suo controllore sono tolte dal programma inviato.

  python3 analisi/studio/prove-usb/prova_unica.py FILE_UFFICIALE.elf USCITA.bin      (solo costruzione)
  python3 analisi/studio/prove-usb/prova_unica.py FILE_UFFICIALE.elf --invia         (macchina, solo se l'utente lo chiede)

Codici mostrati dalla macchina: prodotto USB 57xx, con xx =
  1 errori diretti alla ROM (BEV)   2 interruzioni accese   4 EXL   8 ERL
  10 contatore Count spento (DC)    20 Count fermo          40 clock USB acceso   80 sorgente = USB
"""
import struct, sys, time
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[3] / "local-research/.deps")]
from stili_nuovi import asm, li

BASE, POS = 0x80010000, 0x200 + 0x2B4                 # primo segmento del caricatore: indirizzo, posto nel file
INGRESSO, CAVA = 0x80010040, 0x80014F58               # la cava e' la funzione Burn (516 byte), che cosi' sparisce
BSS = (0x80088738, 0x80094238)
ESITO = 0xA0015158                                    # ultima parola della cava, vista senza cache
GIRI = 0x08000000                                     # attesa: 2 istruzioni per giro
SCRITTURE = {"BurnLbaNand": 0x80011BB8, "BurnIde": 0x8001366C, "BurnSetUniqueId": 0x80013990, "BurnUpdateResourcesMBR": 0x80014C40,
             "UartOnWriteFlashBurst": 0x800151A0, "BurnOneNand": 0x800165F8, "BurnSdMmc": 0x800181A0, "BurnNand": 0x80019DD8,
             "BurnNor": 0x8001C0BC, "DownloadCard": 0x80010314, "DownloadUart": 0x80015270, "FcuInit": 0x80028584}
ORIGINALI = {0x80010040: 0x3C1C8009, 0x80014F58: 0x27BDFFC8, 0x80015530: 0x8CC70000, 0x8001BDA4: 0x0C014E7B, 0x8001BE2C: 0x0C014E7B,
             0x8001BF00: 0x0C015339, 0x80040EEC: 0x27BDFFB8, 0x80028584: 0x27BDFF50}


def cava():
    """Programma messo al posto di Burn. Restituisce parole ed etichette."""
    ext = lambda rt, rs, pos, n: ("w", 0x7C000000 | rs << 21 | rt << 16 | (n - 1) << 11 | pos << 6)
    ins = lambda rt, rs, pos, n: ("w", 0x7C000004 | rs << 21 | rt << 16 | (pos + n - 1) << 11 | pos << 6)
    T0, T1, S0, S1 = 8, 9, 16, 17
    r = [("w", 0x40106000), ("w", 0x40116800), ("nop",),                  # s0 = Status, s1 = Cause
         ("w", 0x40124800), *[("nop",)] * 8, ("w", 0x40134800), ("nop",),  # s2, s3 = Count, due volte
         ("addiu", "t2", "zero", -2), ("w", 0x020A4824), ("w", 0x40896000), *[("nop",)] * 4]    # interruzioni spente
    # codice in t0: BEV, IE, EXL ed ERL, DC, Count fermo
    r += [ext(T0, S0, 22, 1), ext(T1, S0, 0, 3), ins(T0, T1, 1, 1), ext(T1, T1, 1, 2), ins(T0, T1, 2, 2),
          ext(T1, S1, 27, 1), ins(T0, T1, 4, 1),
          ("w", 0x02534826), ("w", 0x2D290001), ins(T0, T1, 5, 1),        # t1 = (s2 ^ s3) == 0
          # attesa: 1 giro, x3 se BEV, x9 se Count e' fermo. Solo istruzioni, nessun contatore
          *li("t2", GIRI), ("w", 0x31030001), ("beq", "v1", "zero", "b"), ("sll", "t3", "t2", 1), ("addu", "t2", "t2", "t3"),
          "b", ("beq", "t1", "zero", "aspetta"), ("sll", "t3", "t2", 3), ("addu", "t2", "t2", "t3"),
          "aspetta", ("bne", "t2", "zero", "aspetta"), ("addiu", "t2", "t2", -1),
          # stato di partenza: errori al caricatore (BEV, ERL, EXL, IE = 0), Count acceso
          *li("t2", 0xFFBFFFF8), ("w", 0x020A4824), ("w", 0x40896000), *[("nop",)] * 4, ("w", 0x40806800), *[("nop",)] * 4,
          *li("t3", 0xB000800C), ("lw", "t1", 0, "t3"), ext(T1, T1, 6, 1), ins(T0, T1, 6, 1),
          *li("t3", 0x90009400), ("lw", "t1", 0, "t3"), ext(T1, T1, 6, 5), ("w", 0x3929001C), ("w", 0x2D290001), ins(T0, T1, 7, 1),
          ("ori", "t0", "t0", 0x5700), *li("t3", ESITO), ("sw", "t0", 0, "t3"),
          # memoria a zero (BSS), poi l'inizio originale
          *li("t1", BSS[0]), *li("t2", BSS[1]), "zero", ("addiu", "t1", "t1", 4), ("bne", "t1", "t2", "zero"), ("sw", "zero", -4, "t1"),
          ("lui", "gp", 0x8009), ("j", INGRESSO + 8), ("addiu", "gp", "gp", -0x4660),
          # identita' USB: prodotto = codice
          "identita", *li("a2", ESITO), ("lhu", "a2", 0, "a2"), ("j", 0x800539EC), ("nop",),
          # USB lasciato dalla ROM: fermo, senza interruzioni in sospeso (l'unita' e' gia' accesa da BurnMain)
          "pulisci", *li("t0", 0xB0100140), ("sw", "zero", 8, "t0"), ("sw", "zero", 0, "t0"), ("lw", "t1", 4, "t0"), ("sw", "t1", 4, "t0"),
          ("jr", "ra"), ("nop",)]
    return asm(CAVA, r)


def immagine(nome):
    d = bytearray(open(nome, "rb").read()[:0x100000])
    assert d[:4] == b"\0\2\0\0" and d[0x200:0x204] == b"\x7fELF"
    p = lambda a: POS + a - BASE
    for a, w in ORIGINALI.items(): assert struct.unpack_from("<I", d, p(a))[0] == w, f"versione inattesa a {a:#x}"
    ws, e = cava(); assert CAVA + 4 * len(ws) <= ESITO & 0x1FFFFFFF | 0x80000000, len(ws)
    def metti(a, *w): struct.pack_into(f"<{len(w)}I", d, p(a), *w)
    j = lambda a, op=2: op << 26 | a >> 2 & 0x3FFFFFF
    for a in SCRITTURE.values(): metti(a, 0x03E00008, 0x00001021)          # jr ra / v0 = 0
    metti(CAVA, *ws)
    metti(INGRESSO, j(CAVA), 0)
    metti(0x80015530, 0x24070700)                     # sorgente sempre USB
    metti(0x8001BDA4, j(e["identita"], 3)); metti(0x8001BE2C, j(e["identita"], 3))
    metti(0x8001BF00, j(e["pulisci"], 3))
    metti(0x80040EEC, 0x03E00008, 0x24020001)         # stampe sulla seriale: subito finite
    return bytes(d)


def invia(dati):
    import usb.core, usb.util
    trova = lambda: usb.core.find(idVendor=0x595)
    chi = lambda d: (f"{d.idProduct:04x}", [f"{x.bEndpointAddress:02x}" for x in d[0][(0, 0)]])
    d = trova()
    if d is None or chi(d) != ("6161", ["81", "01"]): sys.exit("STOP: la ROM non e' in emergenza")
    d.set_configuration()                             # mai d.reset(): blocca i canali dati
    d.write(1, dati[:0x200], 3000); time.sleep(.5)
    for k in range(0x200, len(dati), 4096): d.write(1, dati[k:k + 4096], 3000)
    prima = (d.idProduct, d.address); usb.util.dispose_resources(d); t = time.time()
    print("inviato: ora si guarda soltanto", flush=True)
    while time.time() - t < 90:                       # si guarda solo l'elenco del Mac: nessuna richiesta alla macchina
        d = trova(); ora = d and (d.idProduct, d.address)
        if ora != prima: print(f"{time.time() - t:6.2f} s", f"prodotto {ora[0]:04x}, indirizzo {ora[1]}" if ora else "assente", flush=True); prima = ora
        d = None; time.sleep(.02)
    d = trova(); print("alla fine:", "assente" if d is None else f"{chi(d)}, USB {d.bcdUSB:#x} (ROM = 0x110, caricatore = 0x200)")


if __name__ == "__main__":
    if len(sys.argv) != 3: sys.exit(__doc__)
    dati = immagine(sys.argv[1])
    if sys.argv[2] == "--invia": invia(dati)
    else:
        with open(sys.argv[2], "wb") as f: f.write(dati)
        print("costruito, niente USB:", len(cava()[0]), "parole al posto di Burn")
