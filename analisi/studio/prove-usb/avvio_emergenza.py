#!/usr/bin/env python3
"""Secondo avvio (blocco 0, 81000400) con il tasto di emergenza, e prova in RAM. NON scrive nella memoria permanente.

Modifica: 4 byte all'ingresso (l'indirizzo della principale, 81000424) portano a un controllo messo al posto di due
funzioni di diagnosi mai chiamate (81000D14-81000F54). Play + scatto a fondo premuti: sorgente 0x1C (USB) e salto alla ROM,
come Reboot di Samsung. Altrimenti rimette i registri com'erano e continua con la principale, 81000475.
Struttura ELF, dimensioni e tutto il resto restano uguali.

  python3 analisi/studio/prove-usb/avvio_emergenza.py UFFICIALE.elf            (solo costruzione e controlli)
  python3 analisi/studio/prove-usb/avvio_emergenza.py UFFICIALE.elf CARTELLA   (macchina, prova in RAM, solo se l'utente lo chiede)
"""
import struct, sys, time
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[3] / "local-research/.deps")]
import leggi_avvio as A, prova_salto as S
from stili_nuovi import asm, li
N, P, LED = A.N, A.P, A.LED
CODICE = 0x8001AC00
AVVIO, FINEAVVIO, LETTERALE, PRINCIPALE, SPAZIO, FINESPAZIO = 0x81000400, 0x81000F54, 0x81000424, 0x81000475, 0x81000D14, 0x81000F54
FINEDATI, FINEBSS = 0x810012DC, 0x810022E0
INTESTAZIONE, LETTURA, LUNGO, SALVA, CARICAELF = 0x90009200, 0xA1900000, 0x85200, 0xA1800300, 0x81000600   # CARICAELF: puntatore al caricatore ELF (81000605)
BLOB, BURNONE = 0x80016800, (0x800165F8, 6084)        # copia del secondo avvio: corpo di BurnOneNand, gia' disattivata
OROLOGIO, G4, G7 = 0xB000800C, 0xB0021004, 0xB0021C04 # gruppi 4 e 7: selezione, +4 direzione, +0x18 livello del piedino 3
# B000800C non si rilegge (da' 0): Samsung tiene il conto in RAM e scrive sempre il valore intero. Mai "leggi e aggiungi". Il controllo non lo tocca.
UNITA, COPIE = 0x80057B80, 0x8008E860                 # CguUnitGetEnabled(0x22) = valore intero; copie in RAM di selezione e direzione, 12 byte a gruppo
COLLEGA, FOTO = 0x80054CE4, A.DEST + 0x200
attesa = lambda n, g: [("addiu", "t9", "zero", g), n, ("bne", "t9", "zero", n), ("addiu", "t9", "t9", -1)]


def controllo():
    # non scrive nessun registro: la ROM usa gia' i piedini prima di qui (lista a 0x5C del blocco 0: B0021404=3, B0021408=2, B0021410=0) senza accenderne il clock.
    # t6 resta 0 solo se in sedici letture Play = 0, scatto = 0 e Power = 1: piedini muti (tutti 0 o tutti 1) = avvio normale
    r = ["controllo", *li("t0", G4), *li("t1", G7), ("addu", "t6", "zero", "zero"), ("addiu", "t7", "zero", 16),
         "leggi", ("lw", "t9", 0x18, "t0"), ("nop",), ("w", 0x01D97025), ("lw", "t9", 0x18, "t1"), ("nop",), ("w", 0x01D97025), ("lw", "t9", 0x14, "t0"), ("nop",), ("w", 0x2F390001), ("w", 0x01D97025),
         *attesa("p3", 0x400), ("addiu", "t7", "t7", -1), ("bne", "t7", "zero", "leggi"), ("nop",),
         ("beq", "t6", "zero", "emergenza"), ("nop",), *li("t9", PRINCIPALE), ("jr", "t9"), ("nop",),
         # come Reboot: interruzioni spente, banchi, sorgente in 90009400, cache dati scritta e cache istruzioni vuota
         "emergenza", ("w", 0x40096000), *li("t2", 0xFFFFFFFE), ("w", 0x012A4824), ("w", 0x40896000), *[("nop",)] * 4,
         *li("t0", 0xB0802000), ("sw", "zero", 0, "t0"), ("sw", "zero", 8, "t0"), ("sw", "zero", 0x18, "t0"), ("addiu", "t1", "zero", 15), ("sw", "t1", 0x3C, "t0"), ("lw", "t1", 0x3C, "t0"),
         ("lw", "t1", 0x20, "t0"), ("nop",), ("andi", "t1", "t1", 3), ("ori", "t1", "t1", 0x1C << 6), *li("t2", 0x90009400), ("sw", "t1", 0, "t2"),
         ("lui", "t0", 0x8000), ("ori", "t1", "t0", 0x2000), "c1", ("w", 0xBD010000), ("addiu", "t0", "t0", 16), ("bne", "t0", "t1", "c1"), ("nop",),
         ("lui", "t0", 0x8000), "c2", ("w", 0xBD000000), ("addiu", "t0", "t0", 16), ("bne", "t0", "t1", "c2"), ("nop",),
         *li("t9", 0xBFC003D4), ("jr", "t9"), ("nop",)]
    ws, e = asm(SPAZIO, r); assert SPAZIO + 4 * len(ws) <= FINESPAZIO, len(ws)
    return ws, e


def secondo_avvio(ufficiale):
    """Il codice modificato, da 81000400 a 81000F54. Cambia solo il valore a 81000424 e lo spazio delle due funzioni."""
    o = Path(ufficiale).read_bytes(); e = 0x100640; assert o[e:e + 4] == b"\x7fELF"
    c = bytearray(o[e + 0x74:e + 0x74 + FINEAVVIO - AVVIO])
    assert struct.unpack_from("<I", c, LETTERALE - AVVIO)[0] == PRINCIPALE and struct.unpack_from("<I", c, SPAZIO - AVVIO)[0] == 0x621963F3
    ws, _ = controllo(); struct.pack_into("<I", c, LETTERALE - AVVIO, SPAZIO); struct.pack_into(f"<{len(ws)}I", c, SPAZIO - AVVIO, *ws)
    return bytes(c)


def intero(ufficiale):
    """Secondo avvio modificato con i suoi dati, da 81000400 a 810012DC, come lo carica la ROM."""
    o = Path(ufficiale).read_bytes(); f, v, _, n = struct.unpack_from("<4I", o, 0x100640 + 52 + 32 + 4); assert (v, v + n) == (0x81000F60, FINEDATI)
    return secondo_avvio(ufficiale).ljust(v - AVVIO, b"\0") + o[0x100640 + f:0x100640 + f + n]


SALVATI = "s0 s1 s2 s3 s4 s5 s6 s7 sp fp gp".split()


def programma(inizio, rispondi, c5, h, dove):
    def copia(n, da, a, lungo, reg=None):
        return [*(li("t0", da) if da else [("addiu", "t0", "s1", 0x4000)]), *(li("t1", a) if a else [("addiu", "t1", "s1", 0x4000)]), ("addiu", "t2", "t0", lungo), n, ("lw", "t3", 0, "t0"), ("addiu", "t0", "t0", 4), ("sw", "t3", 0, "t1"), ("bne", "t0", "t2", n), ("addiu", "t1", "t1", 4)]
    lavaggio = [("jal", 0x8005088C), ("nop",), ("jal", 0x80050904), ("nop",)]
    r = ["prima", *li("t0", FOTO), *li("t1", N.FIRMA), ("sw", "t1", 0, "t0"), ("j", inizio), ("nop",),
          # comando 5: 0 = tasti, 2 = esegui il secondo avvio modificato, altro = memoria
          "comando", ("beq", "s3", "zero", "tasti"), ("addiu", "t0", "zero", 2), ("beq", "s3", "t0", "esegui"), ("nop",), ("sll", "t0", "s3", 24), ("sll", "t1", "s2", 8), ("j", c5 + 8), ("nop",), "tasti"]
    for g, m in ((4, 0x3C), (7, 0xC)):
        for f in (S.SELEZIONA, S.CONFIGURA): r += [("addiu", "a0", "zero", g), ("addiu", "a1", "zero", m), ("jal", f), ("addiu", "a2", "zero", 1)]
    for k, a in enumerate(A.TASTI.values()): r += [*li("t0", a), ("lw", "t1", 0, "t0"), ("nop",), ("sw", "t1", 16 + 4 * k, "s1")]
    r += [("jal", UNITA), ("addiu", "a0", "zero", 0x22), ("sw", "v0", 40, "s1")]
    for k, a in enumerate((G4, G4 + 4, G7, G7 + 4, COPIE + 48, COPIE + 52, COPIE + 84, COPIE + 88)): r += [*li("t0", a), ("lw", "t1", 0, "t0"), ("nop",), ("sw", "t1", 44 + 4 * k, "s1")]
    r += [("j", rispondi), ("nop",),
          # wIndex, bit 0: prima stacca l'USB e spegne le interruzioni del controllore, come Reboot (con i tasti premuti)
          #         bit 3: legge davvero il firmware dalla NAND in A1900000
          "esegui", ("jal", UNITA), ("addiu", "a0", "zero", 0x22), ("addu", "s4", "v0", "zero"), ("andi", "s6", "s2", 1), ("beq", "s6", "zero", "attaccata"), ("nop",), ("addiu", "a0", "zero", 100), ("jal", S.SPEDITO), ("nop",), ("addu", "a0", "zero", "zero"), ("addu", "a1", "zero", "zero"), ("jal", COLLEGA), ("addu", "a2", "zero", "zero"),
          ("addiu", "a0", "zero", 300), ("jal", S.SPEDITO), ("nop",),
          "attaccata", ("w", 0x40176000), *li("t2", 0xFFFFFFFE), ("w", 0x02EA4824), ("w", 0x40896000), *[("nop",)] * 4, ("beq", "s6", "zero", "pronta"), ("addiu", "t1", "zero", -1), *li("t0", 0xB0800000)]
    r += [("sw", "zero", o, "t0") for o in (0x298, 0x2A8, 0x2B8, 0x2C8, 0x2D8)] + [("sw", "t1", o, "t0") for o in (0x294, 0x2A4, 0x2B4, 0x2C4, 0x2D4)]
    r += ["pronta", *copia("k1", AVVIO, None, 0x2000), *copia("k2", BLOB, AVVIO, FINEDATI - AVVIO), *li("t0", FINEDATI), *li("t2", FINEBSS), "bss", ("sw", "zero", 0, "t0"), ("addiu", "t0", "t0", 4), ("bne", "t0", "t2", "bss"), ("nop",),
          # per tornare: registri, banchi e intestazione in A1800300
          *li("t0", SALVA), *[("sw", q, 4 * k, "t0") for k, q in enumerate(SALVATI)], *li("t1", 0xB0802000), ("lw", "t2", 0, "t1"), ("lw", "t3", 0x3C, "t1"), ("sw", "t2", 0x40, "t0"), ("sw", "t3", 0x44, "t0"),
          # bit 3: la principale legge davvero il firmware dalla NAND, ma in A1900000 e senza avviarlo. Altrimenti torna subito (jr ra, MIPS16)
          ("andi", "t1", "s2", 8), ("bne", "t1", "zero", "vera"), ("nop",), *li("t0", 0x81000474), *li("t1", 0x6500E820), ("sw", "t1", 0, "t0"), ("beq", "zero", "zero", "lava"), ("nop",),
          "vera", *li("t0", CARICAELF), *li("t1", dove["finto"]), ("sw", "t1", 0, "t0"), *li("t1", INTESTAZIONE), *li("t0", SALVA)]
    for o, v in ((0xC, h[3]), (0x10, h[4]), (0x20, LETTURA - 0xA0000000 + h[3])): r += [("lw", "t2", o, "t1"), ("nop",), ("sw", "t2", 0x50 + o, "t0"), *li("t2", v), ("sw", "t2", o, "t1")]
    r += ["lava", *lavaggio, *li("t9", AVVIO | 1), ("w", 0x0320F809), ("nop",),
          "ripresa", *li("t0", SALVA), *[("lw", q, 4 * k, "t0") for k, q in enumerate(SALVATI)], ("lw", "t2", 0x40, "t0"), ("lw", "t3", 0x44, "t0"), *li("t1", 0xB0802000), ("sw", "t2", 0, "t1"), ("sw", "t3", 0x3C, "t1"), ("lw", "t3", 0x3C, "t1"),
          ("andi", "t1", "s2", 8), ("beq", "t1", "zero", "tolta"), ("nop",), *li("t1", INTESTAZIONE), *[x for o in (0xC, 0x10, 0x20) for x in (("lw", "t2", 0x50 + o, "t0"), ("nop",), ("sw", "t2", o, "t1"))],
          "tolta", *li("t0", OROLOGIO), ("sw", "s4", 0, "t0"),
          *copia("k3", None, AVVIO, 0x2000), *lavaggio, ("w", 0x40976000), *[("nop",)] * 4, ("addiu", "t0", "zero", 1), ("sw", "t0", 12, "s1"), ("j", rispondi), ("nop",),
          # al posto del caricatore ELF: restituisce come "ingresso del firmware" il punto di ritorno
          "finto", *li("v0", dove["ripresa"]), ("w", 0x03E00008), ("nop",)]
    return r


def immagine(nome, lampo=None):
    d = bytearray(N.immagine(nome, lampo)); orig = open(nome, "rb").read()[:0x100000]; p = lambda a: P.POS + a - P.BASE
    ws0, e0 = N.servizio(struct.unpack_from("<2I", orig, p(N.EX))); assert N.SERVIZIO + 4 * len(ws0) <= CODICE
    h = struct.unpack_from("<16I", open(nome, "rb").read(), 0x100040); assert h[:5] == (0x600, 0, 0x1400, 0x85200, 0x2600) and h[8] == 0x8000000
    e = {"finto": 0, "ripresa": 0}
    for _ in 1, 2: ws, e = asm(CODICE, programma(LED.programma(lampo)[1]["inizio"], e0["rispondi"], e0["c5"], h, e))
    assert CODICE + 4 * len(ws) <= LED.FINE2, len(ws)
    j = lambda a: 2 << 26 | a >> 2 & 0x3FFFFFF
    struct.pack_into(f"<{len(ws)}I", d, p(CODICE), *ws)
    struct.pack_into("<2I", d, p(P.INGRESSO), j(e["prima"]), 0); struct.pack_into("<2I", d, p(e0["c5"]), j(e["comando"]), 0)
    b = intero(nome); assert BURNONE[0] + 8 <= BLOB and BLOB + len(b) <= sum(BURNONE); d[p(BLOB):p(BLOB) + len(b)] = b
    return bytes(d)


def leggi_tasti(l):
    b = l.chiedi(5, 0, 0, 256, 4000); w = struct.unpack_from("<15I", b, 16); return w


def prova(l, c):
    import usb.core, usb.util
    l.testata(1); w = leggi_tasti(l); X = lambda q: " ".join(f"{x:08x}" for x in q)
    print(f"clock secondo Samsung {w[6]:08x} | piedini (sel, dir gruppo 4; gruppo 7): registri {X(w[7:11])}, copie Samsung {X(w[11:15])}", flush=True)
    t = time.time()
    while not (w[1] and w[5]):
        if time.time() - t > 60: sys.exit("STOP: tasti ancora premuti")
        time.sleep(.1); w = leggi_tasti(l)
    def esegui(idx):
        ok = struct.unpack_from("<4I", l.chiedi(5, 2, idx, 256, 15000)) == (N.FIRMA, 5, idx, 1); l.testata(1); time.sleep(.5); l.testata(1); return ok
    print("SENZA TASTI, solo il controllo: torna", esegui(0), flush=True)
    # stato della NAND come dopo la ROM: controllore avviato. Il blocco 0 deve essere quello noto
    l.testata(2); b, g = l.testata(3); b0 = l.blocco(0)[0]; uff = Path(sys.argv[1]).read_bytes()
    print("NAND identificata", bool(g[3]), "| blocco 0 come il firmware ufficiale", b0[0x600:] == uff[0x100640:0x100640 + 0x1FA00], flush=True)
    if not g[3]: return False
    print("SENZA TASTI, controllo e lettura vera del firmware dalla NAND: torna", esegui(8), flush=True)
    letto = bytearray()
    for k in range(0, LUNGO, 0x1000): letto += l.chiedi(5, LETTURA + k >> 24, LETTURA + k >> 8 & 0xFFFF, 0x1000, 4000)
    letto = bytes(letto[:LUNGO]); (c / "firmware-letto.bin").write_bytes(letto); uguale = letto == uff[0x102640:0x102640 + LUNGO]
    print(f"firmware letto dall'avvio modificato: {LUNGO} byte, identico all'ufficiale: {uguale}", flush=True)
    if not uguale: return False
    print("ORA TIENI PREMUTI Play + scatto a fondo", flush=True); t = time.time()
    while True:
        w = leggi_tasti(l)
        if w[1] == 0 and w[5] == 0 and w[0] == 1: break
        if time.time() - t > 600: sys.exit("STOP: tasti non premuti")
        time.sleep(.03)
    print(f"{time.time() - t:.1f} s: tasti premuti, eseguo l'avvio modificato", flush=True)
    return verso_rom(l, 1)


def verso_rom(l, idx):
    import usb.core, usb.util
    try: l.d.ctrl_transfer(0x40, 1, 5 << 8 | 2, idx, None, 5000)
    except usb.core.USBError as x: print("  risposta:", x)
    usb.util.dispose_resources(l.d); t = time.time(); prima = None
    while time.time() - t < 30:
        ora = [(f"{x.idVendor:04x}:{x.idProduct:04x}", hex(x.bcdUSB)) for x in usb.core.find(find_all=True, idVendor=0x595)]
        if ora != prima: print(f"  {time.time() - t:5.2f} s", ora or "niente sull'USB", flush=True); prima = ora
        if any(o == ("0595:6161", "0x110") for o in ora): return True
        time.sleep(.03)
    return False


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3): sys.exit(__doc__)
    dati = immagine(sys.argv[1]); o = Path(sys.argv[1]).read_bytes()[0x1006B4:0x1006B4 + FINEAVVIO - AVVIO]; n = secondo_avvio(sys.argv[1])
    dif = [k for k in range(len(o)) if o[k] != n[k]]
    print("controllo:", len(controllo()[0]), "parole | byte cambiati fuori dallo spazio libero:", [hex(AVVIO + k) for k in dif if AVVIO + k < SPAZIO])
    if len(sys.argv) == 2: print("costruito, niente USB"); sys.exit()
    c = Path(sys.argv[2]); c.mkdir(parents=True)
    import confronti_emergenza as ce
    ce.attesa_macchina(); print("PROVA RIUSCITA" if prova(S.carica(dati), c) else "PROVA NON RIUSCITA", flush=True)
