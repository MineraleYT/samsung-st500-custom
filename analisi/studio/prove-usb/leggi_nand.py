#!/usr/bin/env python3
"""Backup completo della memoria permanente (NAND) dalla modalita' di emergenza, in SOLA LETTURA.

Parte da prova_led.py senza PowerInit (la versione che ha risposto) e aggiunge un servizio di lettura sul canale USB 81.
Protezioni nel programma inviato:
  - FcuNandOperationEx accetta solo 2 (identifica), 4 (leggi), 6 (leggi area extra): scrittura e cancellazione tornano errore;
  - le funzioni degli altri tipi di memoria e tutti gli scrittori Burn* tornano subito;
  - non si usa _fx_media_open, che potrebbe riordinare i blocchi. F0 non esiste piu': il suo codice e' sostituito.

  python3 analisi/studio/prove-usb/leggi_nand.py UFFICIALE.elf              (solo costruzione, niente USB)
  python3 analisi/studio/prove-usb/leggi_nand.py UFFICIALE.elf CARTELLA     (macchina, solo se l'utente lo chiede)

In CARTELLA (nuova): nand.bin (dati), extra.bin (16 byte per pagina), stato.bin (esito per pagina), rom.bin se la ROM si legge.
ATTENZIONE: nand.bin contiene numero di serie, taratura e foto interne. Tenerlo privato.
"""
import hashlib, struct, sys, time
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[3] / "local-research/.deps")]
import prova_led as LED
from stili_nuovi import asm, li
P = LED.P

SERVIZIO = 0x8001A200                                 # ancora nel corpo di BurnNand, dopo il codice dei lampi
FIRMA = 0x4C454747
EX, FCUINIT = 0x8002A110, 0x80028584
ALTRE = {"FcuSsfdcOperationEx": 0x8002CD88, "FcuLbaNandOperationEx": 0x80028AF8, "FcuOneNandOperation": 0x8002B484, "FcuNorSingleOperation": 0x8002B808,
         "FcuSdOperation": 0x8002BB1C, "FcuMsProOperation": 0x8002C754, "FcuCfOperation": 0x8002AF2C, "FcuMsOperation": 0x8005E504}
COMANDO, SCRIVI_USB, ATTENDI, ALLOCA = 0x8001C498, 0x80051108, 0x8001F760, 0x800434C8
MEDIAINIT, NANDOP, PSMEDIA, SETUP = 0x80029900, 0x8002AE00, 0x8007BBC4, 0x80088800
PAGINE, PAGINA, DATI = 64, 2048, 0x20000
EXTRA, STATO, CODA, TOTALE = DATI, DATI + 0x400, DATI + 0x500, DATI + 0x600


def servizio(orig2):
    """orig2: le due parole originali all'inizio di FcuNandOperationEx."""
    r = ["servizio", *li("t0", 1), ("sw", "t0", 0x10, "sp"), ("addu", "a0", "zero", "zero"), *li("a1", 0x22000), ("addiu", "a2", "zero", 1), *li("a3", 0x80073940),
         ("jal", ALLOCA), ("addu", "s0", "zero", "zero"), ("addiu", "s1", "v0", 0xFFF), ("w", 0x7C110004 | 11 << 11),   # ins s1, zero, 0, 12
         "ciclo", ("addiu", "a0", "sp", 0x18), ("jal", COMANDO), ("addiu", "a1", "sp", 0x19), ("addiu", "t0", "zero", 1), ("beq", "v0", "t0", "ricevuto"), ("nop",),
         ("jal", ATTENDI), ("addiu", "a0", "zero", 20), ("beq", "zero", "zero", "ciclo"), ("nop",),
         "ricevuto", *li("t0", SETUP), ("lhu", "s2", 4, "t0"), ("lhu", "s3", 2, "t0"), ("w", 0x7C000000 | 19 << 21 | 20 << 16 | 7 << 11 | 8 << 6),   # s4 = comando
         ("andi", "s3", "s3", 0xFF),
         # testata comune dei primi 256 byte
         ("addu", "t1", "s1", "zero"), ("addiu", "t2", "s1", 256), "vuota", ("sw", "zero", 0, "t1"), ("addiu", "t1", "t1", 4), ("bne", "t1", "t2", "vuota"), ("nop",),
         *li("t1", FIRMA), ("sw", "t1", 0, "s1"), ("sw", "s4", 4, "s1"), ("sw", "s2", 8, "s1")]
    for n in (2, 3, 4, 5): r += [("addiu", "t1", "zero", n), ("beq", "s4", "t1", f"c{n}"), ("nop",)]
    r += ["rispondi", ("addiu", "s5", "zero", 256),
          "manda", ("addiu", "t0", "zero", -1), ("sw", "t0", 0x10, "sp"), ("addu", "a0", "zero", "zero"), ("addiu", "a1", "zero", 3), ("addu", "a2", "s1", "zero"),
          ("jal", SCRIVI_USB), ("addu", "a3", "s5", "zero"), ("beq", "zero", "zero", "ciclo"), ("nop",),
          # 2: avvia il controllore della flash
          "c2", ("jal", FCUINIT), ("nop",), ("addiu", "t0", "zero", 1), ("sw", "t0", 12, "s1"), ("beq", "zero", "zero", "rispondi"), ("nop",),
          # 3: identifica la memoria; geometria a +0x80, identificativo a +0x40
          "c3", ("addiu", "a0", "zero", 1), ("jal", MEDIAINIT), ("addu", "a1", "s3", "zero"), ("sw", "v0", 12, "s1"), ("beq", "v0", "zero", "rispondi"), ("nop",),
          *li("t0", PSMEDIA), ("lw", "t0", 0, "t0"), ("nop",), ("addiu", "s0", "t0", 4),
          ("addiu", "t1", "s0", 0xF04), ("addiu", "t2", "s0", 0xF54), ("addiu", "t3", "s1", 0x80),
          "geo", ("lw", "t0", 0, "t1"), ("addiu", "t1", "t1", 4), ("sw", "t0", 0, "t3"), ("bne", "t1", "t2", "geo"), ("addiu", "t3", "t3", 4),
          ("addu", "a0", "s0", "zero"), ("addiu", "a1", "zero", 2), ("addu", "a2", "zero", "zero"), ("addu", "a3", "zero", "zero"), ("addiu", "t0", "sp", 0x28), ("sw", "t0", 0x10, "sp"),
          ("sw", "zero", 0x14, "sp"), ("jal", NANDOP), ("sw", "zero", 0x18, "sp"), ("sw", "v0", 16, "s1"),
          ("lw", "t0", 0x28, "sp"), ("lw", "t1", 0x2C, "sp"), ("sw", "t0", 0x40, "s1"), ("sw", "t1", 0x44, "s1"), ("beq", "zero", "zero", "rispondi"), ("nop",),
          # 4: un blocco intero, una pagina per volta, con esito e area extra
          "c4", ("beq", "s0", "zero", "rispondi"), ("nop",), ("addu", "s6", "zero", "zero"),
          "pagina", ("sll", "t0", "s2", 8), ("sll", "t1", "s6", 2), ("addu", "a2", "t0", "t1"), ("sll", "t0", "s6", 11), ("addu", "t0", "t0", "s1"), ("sw", "t0", 0x10, "sp"),
          *li("t1", EXTRA), ("addu", "t1", "t1", "s1"), ("sll", "t0", "s6", 4), ("addu", "t1", "t1", "t0"), ("sw", "t1", 0x14, "sp"), ("addiu", "t0", "zero", 16), ("sw", "t0", 0x18, "sp"),
          ("addu", "a0", "s0", "zero"), ("addiu", "a1", "zero", 4), ("jal", NANDOP), ("addiu", "a3", "zero", 4),
          *li("t1", STATO), ("addu", "t1", "t1", "s1"), ("sll", "t0", "s6", 2), ("addu", "t1", "t1", "t0"), ("sw", "v0", 0, "t1"),
          ("addiu", "s6", "s6", 1), ("addiu", "t0", "zero", PAGINE), ("bne", "s6", "t0", "pagina"), ("nop",),
          *li("t1", CODA), ("addu", "t1", "t1", "s1"), *li("t0", FIRMA), ("sw", "t0", 0, "t1"), ("sw", "s2", 4, "t1"), *li("s5", TOTALE), ("beq", "zero", "zero", "manda"), ("nop",),
          # 5: 4096 byte di memoria da (byte alto << 24 | wIndex << 8). Un indirizzo illeggibile ferma il programma
          "c5", ("sll", "t0", "s3", 24), ("sll", "t1", "s2", 8), ("addu", "t0", "t0", "t1"), ("addu", "t1", "s1", "zero"), ("addiu", "t2", "s1", 0x1000),
          "copia", ("lw", "t3", 0, "t0"), ("addiu", "t0", "t0", 4), ("sw", "t3", 0, "t1"), ("addiu", "t1", "t1", 4), ("bne", "t1", "t2", "copia"), ("nop",),
          ("addiu", "s5", "zero", 0x1000), ("beq", "zero", "zero", "manda"), ("nop",),
          # blocco di sicurezza davanti a FcuNandOperationEx: a2 = operazione
          "guardia", ("addiu", "t0", "zero", 2), ("beq", "a2", "t0", "passa"), ("addiu", "t0", "zero", 4), ("beq", "a2", "t0", "passa"), ("addiu", "t0", "zero", 6),
          ("beq", "a2", "t0", "passa"), ("nop",), ("jr", "ra"), ("addiu", "v0", "zero", 1),
          "passa", ("w", orig2[0]), ("w", orig2[1]), ("j", EX + 8), ("nop",)]
    return asm(SERVIZIO, r)


def immagine(nome, lampo=None):
    d = bytearray(LED.immagine(nome, lampo, power=False)); orig = open(nome, "rb").read()[:0x100000]
    p = lambda a: P.POS + a - P.BASE
    parola = lambda b, a: struct.unpack_from("<I", b, p(a))[0]
    metti = lambda a, *w: struct.pack_into(f"<{len(w)}I", d, p(a), *w)
    j = lambda a, op=2: op << 26 | a >> 2 & 0x3FFFFFF
    assert LED.CAVA2 + 4 * len(LED.programma()[0]) <= SERVIZIO
    o2 = (parola(orig, EX), parola(orig, EX + 4))
    assert all(w >> 26 in (9, 13, 15, 43) or w >> 26 == 0 and w & 63 in (0x21, 0x25) for w in o2), [hex(x) for x in o2]   # niente salti da spostare
    ws, e = servizio(o2); assert SERVIZIO + 4 * len(ws) <= LED.FINE2
    metti(SERVIZIO, *ws)
    metti(EX, j(e["guardia"]), 0)
    for a in ALTRE.values(): metti(a, 0x03E00008, 0x24020001)                 # ritorna 1 = errore
    metti(FCUINIT, parola(orig, FCUINIT), parola(orig, FCUINIT + 4))          # di nuovo vera, ma chiamata solo dal comando 2
    assert parola(orig, 0x800154F8) == j(FCUINIT, 3); metti(0x800154F8, 0)
    assert parola(orig, 0x8001BFA8) == 0x27A40018; metti(0x8001BFA8, j(e["servizio"]), 0)
    return bytes(d)


class Lettore:
    def __init__(s, d): s.d = d

    def chiedi(s, cmd, sub, idx, n, ms):
        s.d.ctrl_transfer(0x40, 1, cmd << 8 | sub, idx, None, 5000)
        b = b""
        while len(b) < n: b += bytes(s.d.read(0x81, min(n - len(b), 0x4000), ms))
        return b

    def testata(s, cmd, sub=0, ms=8000):
        b = s.chiedi(cmd, sub, 0, 256, ms); w = struct.unpack("<64I", b)
        if w[:2] != (FIRMA, cmd): sys.exit(f"STOP: risposta inattesa {b[:16].hex()}")
        return b, w

    def blocco(s, n):
        b = s.chiedi(4, 0, n, TOTALE, 8000)
        if struct.unpack_from("<2I", b, CODA) != (FIRMA, n): sys.exit(f"STOP: blocco {n} fuori sequenza")
        return b[:DATI], b[EXTRA:EXTRA + 0x400], b[STATO:STATO + 0x100]


def backup(l, c, ufficiale):
    """l: Lettore. Restituisce True se due letture complete coincidono."""
    di = lambda *a: print(time.strftime("%H:%M:%S"), *a, flush=True)
    l.testata(1); di("il servizio risponde")
    l.testata(2); di("controllore della flash avviato")
    b, w = l.testata(3)
    di("identificazione", "riuscita" if w[3] else "FALLITA", "ID", b[0x40:0x48].hex(" "), "esito", w[4])
    if not w[3]: return False
    geo = b[0x80:0xD0]; (c / "geometria.bin").write_bytes(b)
    settori, = struct.unpack_from("<I", geo, 0x1C); sposta, = struct.unpack_from("<H", geo, 0x34); tipo = geo[0x38]
    di(f"settori {settori:#x}, settori per blocco {1 << sposta}, tipo {tipo}")
    if sposta != 8 or tipo not in (4, 5): sys.exit("STOP: geometria inattesa, non leggo")
    tutti = 1024
    uno, due = l.blocco(0), l.blocco(0); di("blocco 0 letto due volte, identico:", uno == due)
    if uno != due: sys.exit("STOP: letture diverse")
    t = time.time(); prime, errori = [], []
    with open(c / "nand.bin", "xb") as f, open(c / "extra.bin", "xb") as g, open(c / "stato.bin", "xb") as h:
        for n in range(tutti):
            x = l.blocco(n); f.write(x[0]); g.write(x[1]); h.write(x[2]); prime.append(hashlib.sha256(x[0]).digest())
            if any(x[2]): errori.append(n)
            if n % 64 == 63: di(f"{n + 1}/{tutti} blocchi, {time.time() - t:.0f} s")
    di("blocchi con pagine segnalate (anche vuote):", len(errori), errori[:20])
    diversi = [n for n in range(tutti) if hashlib.sha256(l.blocco(n)[0]).digest() != prime[n]]
    di("seconda lettura, blocchi diversi:", len(diversi), diversi[:20])
    n = open(c / "nand.bin", "rb").read(); fw = open(ufficiale, "rb").read()
    uguali = [k for k in range(0x120000, len(fw) - 0x20000, 0x20000) if fw[k + 0x4000:k + 0x4800].strip(b"\0\xff") and n.find(fw[k + 0x4000:k + 0x4800]) >= 0]
    di("pezzi del firmware ufficiale ritrovati nel backup:", len(uguali), "su", len(range(0x120000, len(fw) - 0x20000, 0x20000)))
    return not diversi


def principale():
    if len(sys.argv) not in (2, 3): sys.exit(__doc__)
    dati = immagine(sys.argv[1])
    if len(sys.argv) == 2: print("costruito, niente USB"); return
    c = Path(sys.argv[2]); c.mkdir(parents=True)      # deve essere nuova
    import usb.core, usb.util, confronti_emergenza as ce
    ce.attesa_macchina()
    d = usb.core.find(idVendor=0x595, idProduct=0x6161)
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
    l = Lettore(d)
    print("BACKUP COMPLETO" if backup(l, c, sys.argv[1]) else "BACKUP NON COMPLETO", flush=True)
    try:                                              # per ultima: se la ROM e' chiusa il programma si ferma
        rom = b"".join(l.chiedi(5, 0xBF, 0xC000 + k * 16, 0x1000, 4000) for k in range(8))
        (c / "rom.bin").write_bytes(rom); print("ROM letta:", rom[:16].hex(" "), "byte diversi:", len(set(rom)))
    except usb.core.USBError as x: print("ROM non letta:", x)


if __name__ == "__main__": principale()
