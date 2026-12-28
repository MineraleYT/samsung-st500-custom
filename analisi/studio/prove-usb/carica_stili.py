#!/usr/bin/env python3
"""Aspetta la ST500 e carica gli stili nuovi, SOLO in RAM. Si avvia con doppio clic su carica-stili.command.

  python3 analisi/studio/prove-usb/carica_stili.py [SECONDI_DI_ATTESA]     (600 se non indicati)
"""
import contextlib, io, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import stili_nuovi as sn
pm = sn.pm


def presente(v, p):
    import usb.core, usb.backend.libusb1 as b
    be = b.get_backend() or b.get_backend(find_library=lambda _: "/opt/homebrew/lib/libusb-1.0.dylib")
    if be is None: raise pm.Stop("manca libusb: installala con  brew install libusb")
    return usb.core.find(idVendor=v, idProduct=p, backend=be) is not None


def aspetta(secondi):
    fine, avviso = time.time() + secondi, False
    while time.time() < fine:
        if presente(0x1FAB, 0x4343):
            time.sleep(4)                       # lascia finire l'accensione
            if presente(0x1FAB, 0x4343): return
        if not avviso and presente(0x595, 0x6161):
            print("La macchina e' in modalita' di emergenza: stacca il cavo, togli la batteria 10 secondi e riparti dal punto 1.", flush=True)
            avviso = True
        time.sleep(.5)
    raise pm.Stop("macchina non trovata")


def muto(solo):
    f = io.StringIO()
    with contextlib.redirect_stdout(f): return sn.principale(pm.Usb(), solo), f.getvalue()


def principale(secondi):
    print("""
CARICA STILI ST500
  1. Scheda con WDM.txt nella macchina
  2. Collega il cavo a macchina spenta
  3. Accendi tenendo premuto il tasto Riproduzione
Aspetto la macchina...""", flush=True)
    aspetta(secondi)
    if muto(True)[0]:
        print("\nGli stili sono gia' caricati. Puoi staccare il cavo."); return
    print("Macchina trovata. Carico gli stili: non staccare il cavo...", flush=True)
    try:
        muto(False)
        ok, testo = muto(True)
    except pm.Stop as e:
        raise pm.Stop(f"{e}\nCaricamento incompleto: stacca il cavo, togli la batteria 10 secondi e riprova")
    if not ok: raise pm.Stop("il controllo finale non torna: togli la batteria 10 secondi e riprova\n" + testo)
    print("""
FATTO, caricati e ricontrollati. Ora puoi staccare il cavo e scattare.
  In fondo a Photo Style trovi: Flashback, Pellicola
Restano finche' la macchina e' accesa. Spegnendola torna originale.""")


if __name__ == "__main__":
    try: principale(float(sys.argv[1]) if len(sys.argv) > 1 else 600)
    except pm.Stop as e: sys.exit(f"\nNON RIUSCITO: {e}.")
    except KeyboardInterrupt: sys.exit("\nInterrotto.")
