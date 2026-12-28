#!/usr/bin/env python3
"""Dopo l'installazione del tasto di emergenza: la macchina, accesa da spenta con Play + scatto, compare come ROM?

Al firmware normale non manda NESSUN comando: se compare, lo dice e continua ad aspettare. Con la ROM invia
subito (1,5 s, come le prove riuscite: aspettando 20 s l'invio si e' bloccato)
il programma di sola lettura (guardia di leggi_nand.py), rilegge il blocco 0 e tiene la macchina sotto osservazione per un minuto.

  python3 analisi/studio/prove-usb/prova_tasti_freddo.py UFFICIALE.elf BLOCCO0_NUOVO.bin
"""
import sys, time
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent)]
import avvio_emergenza as V
import usb.core
N, S = V.N, V.S
nuovo = Path(sys.argv[2]).read_bytes()[:N.DATI]; dati = N.immagine(sys.argv[1]); di = lambda *a: print(time.strftime("%H:%M:%S"), *a, flush=True)
vedi = lambda: sorted((f"{x.idVendor:04x}:{x.idProduct:04x}", hex(x.bcdUSB)) for v in (0x595, 0x1FAB, 0x4E8) for x in usb.core.find(find_all=True, idVendor=v))
ROM = ("0595:6161", "0x110"); di("aspetto la macchina"); prima = []; t = time.time()
while ROM not in prima:
    ora = vedi()
    if ora != prima: di("USB:", ora or "niente", "" if ROM in ora or not ora else "(firmware normale: tasti non riconosciuti)"); prima = ora
    if time.time() - t > 3000: sys.exit("STOP: tempo scaduto")
    time.sleep(.05)
di("EMERGENZA RAGGIUNTA DAI TASTI. Lasciare i tasti"); time.sleep(1.5)
_find = usb.core.find; inviati = [0]
def trova(**k):                                       # conta i byte accettati, per sapere dove si ferma
    d = _find(**k)
    if k.get("idProduct") == 0x6161 and d is not None:
        w = d.write
        def scrivi(ep, b, ms): w(ep, b, ms); inviati[0] += len(b)
        d.write = scrivi
    return d
usb.core.find = trova
try: l = S.carica(dati)
except usb.core.USBError as x: sys.exit(f"STOP: invio fermo dopo {inviati[0]:#x} byte su {len(dati):#x}: {x}")
finally: usb.core.find = _find
di("programma partito")
l.testata(1); l.testata(2); b, w = l.testata(3); a = l.blocco(0)
di("NAND identificata:", bool(w[3]), "| blocco 0 uguale a quello installato:", a[0] == nuovo)
for _ in range(6): time.sleep(10); l.testata(1)
di("il programma risponde ancora dopo un altro minuto"); print("RECUPERO RIUSCITO" if w[3] and a[0] == nuovo else "RECUPERO INCOMPLETO")
