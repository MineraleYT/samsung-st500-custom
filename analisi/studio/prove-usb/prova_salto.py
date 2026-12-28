#!/usr/bin/env python3
"""Verifica i due mattoni del tasto di emergenza: tasti leggibili senza firmware e salto alla ROM. Solo RAM.

Servizio e protezioni di leggi_nand.py. Il comando 5 qui fa solo due cose:
  0  imposta i gruppi 4 e 7 come ingressi (come fa il firmware) e legge i tasti
  1  chiama Reboot di Samsung, solo con sorgente 0x1C (USB) o 0x10 (NAND, cioe' avvio normale)

  python3 analisi/studio/prove-usb/prova_salto.py UFFICIALE.elf            (solo costruzione)
  python3 analisi/studio/prove-usb/prova_salto.py UFFICIALE.elf --tutto    (macchina, solo se l'utente lo chiede)

Sequenza: emergenza, tasti per 60 s, salto in USB, emergenza di nuovo con un secondo invio, salto con avvio normale.
"""
import struct, sys, time
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[3] / "local-research/.deps")]
import leggi_avvio as A
from stili_nuovi import asm, li
N, P, LED = A.N, A.P, A.LED
CODICE, REBOOT, SELEZIONA, CONFIGURA, SPEDITO = 0x8001AC00, 0x8004E9C4, 0x8001C810, 0x8001C998, 0x8001F760


def programma(rispondi, ciclo):
    r = ["comando", ("bne", "s3", "zero", "salta"), ("nop",)]
    for g, m in ((4, 0x3C), (7, 0xC)):                # 4.2-4.5 e 7.2-7.3: funzione GPIO, ingresso
        for f in (SELEZIONA, CONFIGURA): r += [("addiu", "a0", "zero", g), ("addiu", "a1", "zero", m), ("jal", f), ("addiu", "a2", "zero", 1)]
    r += [("jal", SPEDITO), ("addiu", "a0", "zero", 2)]
    for k, a in enumerate(A.TASTI.values()): r += [*li("t0", a), ("lw", "t1", 0, "t0"), ("nop",), ("sw", "t1", 16 + 4 * k, "s1")]
    r += [("j", rispondi), ("nop",),
          "salta", ("addiu", "t0", "zero", 0x1C), ("beq", "s2", "t0", "vai"), ("addiu", "t0", "zero", 0x10), ("beq", "s2", "t0", "vai"), ("nop",), ("j", ciclo), ("nop",),
          "vai", ("jal", SPEDITO), ("addiu", "a0", "zero", 100), ("jal", REBOOT), ("addu", "a0", "s2", "zero"), "fermo", ("beq", "zero", "zero", "fermo"), ("nop",)]
    return asm(CODICE, r)


def immagine(nome, lampo=None):
    d = bytearray(N.immagine(nome, lampo)); orig = open(nome, "rb").read()[:0x100000]
    p = lambda a: P.POS + a - P.BASE
    ws0, e0 = N.servizio(struct.unpack_from("<2I", orig, p(N.EX))); assert N.SERVIZIO + 4 * len(ws0) <= CODICE
    ws, e = programma(e0["rispondi"], e0["ciclo"]); assert CODICE + 4 * len(ws) <= LED.FINE2
    struct.pack_into(f"<{len(ws)}I", d, p(CODICE), *ws)
    struct.pack_into("<2I", d, p(e0["c5"]), 2 << 26 | e["comando"] >> 2 & 0x3FFFFFF, 0)
    return bytes(d)


def carica(dati):
    """Invia il programma alla ROM gia' in emergenza e aspetta il servizio."""
    import usb.core, usb.util
    d = usb.core.find(idVendor=0x595, idProduct=0x6161)
    if d is None or d.bcdUSB != 0x110: sys.exit("STOP: la ROM non e' in emergenza")
    d.set_configuration(); d.write(1, dati[:0x200], 3000); time.sleep(.5)
    for k in range(0x200, len(dati), 4096): d.write(1, dati[k:k + 4096], 3000)
    usb.util.dispose_resources(d); d = None; t = time.time(); print("programma inviato: circa 35 secondi", flush=True)
    while time.time() - t < 90:
        d = next((x for x in usb.core.find(find_all=True, idVendor=0x595) if x.idProduct >> 8 == 0x57), None)
        if d is not None: break
        time.sleep(.1)
    if d is None: sys.exit("STOP: il caricatore non e' comparso")
    print(f"{time.time() - t:.1f} s: caricatore {d.idProduct:04x}", flush=True); time.sleep(1.5)
    l = N.Lettore(d); l.testata(1); return l


def salta(l, sorgente, vid, pid, attesa):
    import usb.core, usb.util
    try: l.d.ctrl_transfer(0x40, 1, 5 << 8 | 1, sorgente, None, 5000)
    except usb.core.USBError as x: print("  risposta al comando:", x)
    usb.util.dispose_resources(l.d); t = time.time(); prima = None
    while time.time() - t < attesa:
        ora = [(f"{x.idVendor:04x}:{x.idProduct:04x}", hex(x.bcdUSB)) for v in (0x595, 0x1FAB, 0x4E8) for x in usb.core.find(find_all=True, idVendor=v)]
        if ora != prima: print(f"  {time.time() - t:5.2f} s", ora or "niente sull'USB", flush=True); prima = ora
        if any(o[0] == f"{vid:04x}:{pid:04x}" for o in ora): return True
        time.sleep(.05)
    return False


def tasti(l, secondi=60):
    prima = None; t = time.time(); print("TASTI: premi e rilascia, uno alla volta", flush=True)
    while time.time() - t < secondi:
        ora = struct.unpack_from("<6I", l.chiedi(5, 0, 0, 256, 4000), 16)
        if ora != prima: print(f"{time.time() - t:5.1f} s", ", ".join(f"{n} = {x:x}" for n, x in zip(A.TASTI, ora)), flush=True); prima = ora
        time.sleep(.03)


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3): sys.exit(__doc__)
    dati = immagine(sys.argv[1])
    if len(sys.argv) == 2: print("costruito, niente USB"); sys.exit()
    if sys.argv[2] != "--tutto": sys.exit(__doc__)
    import confronti_emergenza as ce
    ce.attesa_macchina(); l = carica(dati); tasti(l)
    print("SALTO 1: ROM in modo USB", flush=True)
    if not salta(l, 0x1C, 0x595, 0x6161, 30): sys.exit("STOP: l'emergenza non e' ricomparsa")
    print("emergenza ricomparsa: secondo invio", flush=True); time.sleep(1.5); l = carica(dati)
    print("SALTO 2: avvio normale", flush=True)
    print("FIRMWARE RIPARTITO" if salta(l, 0x10, 0x1FAB, 0x4343, 60) else "firmware non visto sull'USB")
