#!/usr/bin/env python3
"""Riavvia la ST500 con sorgente USB (OnSetMode 0x1B -> Reboot(0x1C)) e osserva il bus.

Un solo comando, nessuna scrittura nella memoria permanente. Dopo NON invia nulla:
legge solo l'elenco dei dispositivi. Per uscire: togliere la batteria 10 secondi.
"""
import sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import leggi_rom as l
u = l.u
import usb.core


def elenco():
    r = {}
    for d in usb.core.find(find_all=True):
        r[(d.idVendor, d.idProduct, d.bus, d.address)] = (d.bcdDevice, d.bDeviceClass, d.bcdUSB, d.bMaxPacketSize0)
    return r


m = l.Lettore(l.reale()); print("macchina riconosciuta:", m.versione().hex(" "))
prima = elenco(); t = time.time()
try:
    print("inviato 1f/1b:", m.c.controllo(u.OUT, 0x1F1B, 0, b""), flush=True)
except u.Errore as e:
    print("risposta al comando:", e, flush=True)
while time.time() - t < 40:
    try: ora = elenco()
    except usb.core.USBError as e: print(e); time.sleep(.3); continue
    for k in ora.keys() - prima.keys():
        print(f"{time.time() - t:5.1f} s  COMPARSO {k[0]:04x}:{k[1]:04x} bus {k[2]} ind {k[3]} (rev, classe, usb, pacchetto) {[hex(x) for x in ora[k]]}", flush=True)
    for k in prima.keys() - ora.keys():
        print(f"{time.time() - t:5.1f} s  sparito  {k[0]:04x}:{k[1]:04x} bus {k[2]} ind {k[3]}", flush=True)
    prima = ora; time.sleep(.25)
