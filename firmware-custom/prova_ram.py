#!/usr/bin/env python3
"""Carica il custom 0.7 SOLO in RAM: tre stili, ISO 6400, RAW, velocita' e il codice USB. Sparisce allo spegnimento.

Scrive le stesse parole dell'immagine. Il controllo USB dal menu agisce solo all'accensione,
quindi da qui non si puo' provare: serve l'immagine installata.
Come stili_nuovi.py: scheda con WDM.txt, cavo collegato, accendere con il tasto Riproduzione.

  python3 firmware-custom/prova_ram.py              scrive e passa a Program
  python3 firmware-custom/prova_ram.py --controlla  solo lettura
"""
import sys
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import costruisci as co
sn, pm = co.sn, co.sn.pm
_stili = sn.costruisci


def costruisci(leggi32, chiave):
    res = co.pw_res.Res(str(co.RADICE / "analisi/risorse/PW_RES.BIN"))
    cava, ganci, nomi, attese = co.tutto(leggi32, chiave, res, _stili)
    sn.ATTESE.update(attese); return cava, ganci, nomi


def principale(c, solo):
    sn.costruisci = costruisci
    try: return sn.principale(c, solo)
    finally: sn.costruisci = _stili


if __name__ == "__main__":
    try: sys.exit(0 if principale(pm.Usb(), "--controlla" in sys.argv[1:]) else 1)
    except pm.Stop as e: sys.exit(f"STOP: {e}. Per tornare agli originali, spegni la macchina.")
