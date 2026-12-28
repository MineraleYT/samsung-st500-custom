#!/usr/bin/env python3
"""Il caricatore Samsung innocuo di prova_unica.py, che in piu' fa lampeggiare il LED di funzione a ogni tappa.

Il LED (GPIO 10.4) non dipende dall'USB: l'ultimo gruppo di lampi dice dove il caricatore si ferma.
Solo RAM. Funzioni che scrivono la memoria permanente e FcuInit restano tolte; F0 non viene mai inviato.
Senza --invia NON usa l'USB.

  python3 analisi/studio/prove-usb/prova_led.py UFFICIALE.elf USCITA.bin    (solo costruzione)
  python3 analisi/studio/prove-usb/prova_led.py UFFICIALE.elf --tutto       (macchina, solo se l'utente lo chiede)
  python3 analisi/studio/prove-usb/prova_led.py UFFICIALE.elf --invia       (come sopra, ma con la macchina gia' in emergenza)

--senza-power, in aggiunta, salta PowerInit (registri dell'alimentazione).
--tutto aspetta la macchina in modalita' controllo, fa lampeggiare il LED dal firmware sano (cosi' si sa che si vede),
passa in emergenza e invia il programma. Per uscire: togliere la batteria 10 secondi.

Lettura: gruppi di lampi separati da una pausa di circa 1 s. Il numero di lampi e' la tappa RAGGIUNTA:
  1 programma avviato       2 prima di CguInit (clock)   3 clock fatto, parte ThreadX   4 BurnMain, prima di GpioInit
  5 PowerInit               6 RtcInit                    7 DcuInit                      8 SmdbInit
  9 UsbInit                10 file system               11 UsbDeviceOpen               12 UsbDeviceConnect
 LED fisso acceso: aspetta il computer    sfarfallio continuo: errore fatale del caricatore (OsSysHaltEx)
"""
import struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import prova_unica as P
from stili_nuovi import asm, li

CAVA2, FINE2 = 0x80019DE0, 0x80019DD8 + 6192          # corpo di BurnNand, gia' disattivata (jr ra nelle prime 2 parole)
GRUPPO10 = 0xB0022804                                 # selezione; +4 direzione; +0x1C livello del piedino 4 (come LedStart)
UNITA, UNITA2 = 0xB000800C, 0xB0008228
LAMPO = 0x01400000                                    # giri da 2 istruzioni: circa 0,16 s a 270 MHz
HALT = 0x8002065C
POWERINIT = 0x80059074                                # sospetta: prima prova LED, la macchina sparisce quando parte
# posto della chiamata -> (funzione originale, lampi)
TAPPE = {0x80010020: (0x80058EBC, 2), 0x80010028: (0x8002212C, 3), 0x8001546C: (0x8001C6FC, 4), 0x80015474: (0x80059074, 5),
         0x8001547C: (0x8003FBFC, 6), 0x80015494: (0x800494F8, 7), 0x800154B0: (0x8005BB88, 8), 0x800154B8: (0x80054848, 9),
         0x80015500: (0x80033494, 10), 0x8001BF1C: (0x80054AF4, 11), 0x8001BF2C: (0x80054CE4, 12), 0x8001BF44: (0x800513AC, 0)}


def programma(lampo=None):
    """Usa solo registri t: nei punti di chiamata sono liberi. a0-a3 e ra restano intatti per la funzione vera."""
    lampo = lampo or LAMPO
    attesa = lambda n, giri: [*li("t2", giri), n, ("bne", "t2", "zero", n), ("addiu", "t2", "t2", -1)]
    # t8 = ritorno al chiamante, t7 = lampi, t9 = unita' da accendere (0 = non toccarle)
    r = ["lampeggia",                                                     # ritorno in t6
         ("beq", "t9", "zero", "pronto"), ("nop",),
         *li("t0", UNITA2), ("addiu", "t1", "zero", 1), ("sw", "t1", 0, "t0"), *li("t0", UNITA), ("sw", "t9", 0, "t0"), *attesa("u", 0x1000),
         "pronto", *li("t0", GRUPPO10), ("addiu", "t1", "zero", -1), ("sw", "t1", 0, "t0"), ("addiu", "t1", "zero", -0x11), ("sw", "t1", 4, "t0"),
         ("beq", "t7", "zero", "fisso"), ("addiu", "t1", "zero", 1),
         "giro", ("sw", "t1", 0x1C, "t0"), *attesa("a", lampo), ("sw", "zero", 0x1C, "t0"), *attesa("b", lampo),
         ("addiu", "t7", "t7", -1), ("bne", "t7", "zero", "giro"), ("nop",), *attesa("c", 5 * lampo), ("jr", "t6"), ("nop",),
         "fisso", ("sw", "t1", 0x1C, "t0"), ("jr", "t6"), ("nop",)]
    def chiama(nome, n, unita):
        return [*li("t9", unita), ("addiu", "t7", "zero", n), ("addu", "t8", "ra", "zero"), ("jal", "lampeggia"), ("nop",), nome]
    def tappa(k, a, f, n):
        u = {2: 0x0400214F, 3: 0x04002103}.get(n, 0)                      # 3: USB spenta come la lascia CguInit, solo GPIO in piu'
        return [f"tappa{k}", ("addu", "t8", "ra", "zero"), *li("t9", u), ("addiu", "t7", "zero", n), ("jal", "ponte"), ("nop",),
                ("addu", "ra", "t8", "zero"), ("j", f), ("nop",)]
    r += ["ponte", ("addu", "t6", "ra", "zero"), ("beq", "zero", "zero", "lampeggia"), ("nop",)]
    r += ["inizio", ("w", 0x40086000), *li("t1", 0xFFFFFFFE), ("w", 0x01094024), ("w", 0x40886000), *[("nop",)] * 4,   # interruzioni spente
          *li("t9", 0x0400214F), ("addiu", "t7", "zero", 1), ("jal", "ponte"), ("nop",), ("j", P.CAVA), ("nop",)]
    for k, (a, (f, n)) in enumerate(TAPPE.items()): r += tappa(k, a, f, n)
    r += ["fatale", ("w", 0x40086000), *li("t1", 0xFFFFFFFE), ("w", 0x01094024), ("w", 0x40886000), *[("nop",)] * 4, *li("t0", GRUPPO10),
          "sfarfalla", ("addiu", "t1", "zero", 1), ("sw", "t1", 0x1C, "t0"), *attesa("d", max(lampo // 4, 1)), ("sw", "zero", 0x1C, "t0"), *attesa("e", max(lampo // 4, 1)),
          ("beq", "zero", "zero", "sfarfalla"), ("nop",)]
    return asm(CAVA2, r)


def immagine(nome, lampo=None, power=True):
    d = bytearray(P.immagine(nome)); ws, e = programma(lampo)
    p = lambda a: P.POS + a - P.BASE
    assert CAVA2 + 4 * len(ws) <= FINE2
    orig = open(nome, "rb").read()[:0x100000]
    j = lambda a, op: op << 26 | a >> 2 & 0x3FFFFFF
    metti = lambda a, *w: struct.pack_into(f"<{len(w)}I", d, p(a), *w)
    metti(CAVA2, *ws); metti(P.INGRESSO, j(e["inizio"], 2), 0)
    for k, (a, (f, _)) in enumerate(TAPPE.items()):
        assert struct.unpack_from("<I", orig, p(a))[0] == j(f, 3), f"chiamata inattesa a {a:#x}"
        metti(a, j(e[f"tappa{k}"], 3))
    metti(HALT, j(e["fatale"], 2), 0)
    if not power:
        assert struct.unpack_from("<I", orig, p(POWERINIT))[0] == 0x3C08B000
        metti(POWERINIT, 0x03E00008, 0)               # jr ra: i registri B0005xxx non vengono toccati
    return bytes(d)


def led_dal_firmware():
    """Cinque lampi lenti scritti nel registro del LED dal firmware normale, poi spento."""
    import time, preset_menu as pm
    print("aspetto la macchina", flush=True); t = time.time()
    while True:
        import usb.core
        if usb.core.find(idVendor=0x1FAB, idProduct=0x4343) is not None: break
        if time.time() - t > 1700: sys.exit("STOP: macchina non comparsa")
        time.sleep(.2)
    time.sleep(6); c = pm.Usb()
    if c.versione()[2:] != pm.FIRMA: sys.exit("STOP: versione inattesa")
    print("guarda il LED: cinque lampi lenti", flush=True)
    for _ in range(5):
        for v in (1, 0): c.scrivi4(GRUPPO10 + 0x1C, v); time.sleep(.5)
    if c.versione()[2:] != pm.FIRMA: sys.exit("STOP: la macchina non risponde piu'")


if __name__ == "__main__":
    power = "--senza-power" not in sys.argv; sys.argv = [x for x in sys.argv if x != "--senza-power"]
    if len(sys.argv) != 3: sys.exit(__doc__)
    dati = immagine(sys.argv[1], power=power)
    if sys.argv[2] == "--tutto":
        led_dal_firmware()
        import confronti_emergenza as ce
        ce.attesa_macchina()
        print("ora conta i lampi, meglio con un video", flush=True); P.invia(dati); sys.exit()
    if sys.argv[2] == "--invia": P.invia(dati)
    else:
        with open(sys.argv[2], "xb") as f: f.write(dati)
        print("costruito, niente USB:", len(programma()[0]), "parole nella cava di BurnNand")
