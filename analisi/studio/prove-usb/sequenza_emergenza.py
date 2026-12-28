#!/usr/bin/env python3
"""Aspetta la ST500 in modalita' controllo ed esegue: emergenza, copia (con diagnosi e avvio normale), lettura della ROM.

Si ferma al primo risultato inatteso. Niente scritture nella memoria permanente.
  python3 analisi/studio/prove-usb/sequenza_emergenza.py FILE_UFFICIALE.elf USCITA_ROM.bin
"""
import re, struct, subprocess, sys, time
from pathlib import Path
QUI = Path(__file__).resolve().parent
sys.path[:0] = [str(QUI), str(QUI.parents[2] / "local-research/.deps")]
import usb.core
import copia_rom as cr, carica_emergenza as ce
pm = cr.pm
c_e = lambda v, p: usb.core.find(idVendor=v, idProduct=p) is not None
FW, EM = (0x1FAB, 0x4343), (0x595, 0x6161)


def aspetta(chi, s, presente=True):
    t = time.time()
    while time.time() - t < s:
        if c_e(*chi) == presente: return True
        time.sleep(.1)
    return False


def di(*a): print(time.strftime("%H:%M:%S"), *a, flush=True)


def invia(*a):
    r = subprocess.run([sys.executable, "-B", str(QUI / "carica_emergenza.py"), sys.argv[1], *a], capture_output=True, text=True)
    di("invio", *a, "\n" + "\n".join((r.stdout + r.stderr).splitlines()[-7:]))
    e = [(float(x), y) for x, y in re.findall(r"([\d.]+) s (PRESENTE|ASSENTE)", r.stdout)]
    if "inviati 0x100000" not in r.stdout: sys.exit("STOP: invio non completato")
    return e


def stacco(e):      # quando sparisce, contato dall'inizio dell'invio
    return next((x for x, y in e if y == "ASSENTE"), None)


di("aspetto la macchina")
if c_e(*EM): aspetta(EM, 1500, False)
if not aspetta(FW, 1500): sys.exit("STOP: macchina non comparsa")
time.sleep(6)
c = pm.Usb()
if c.versione()[2:] != pm.FIRMA: sys.exit("STOP: versione inattesa")
for a in ce.COPIE + ce.DIAG:       # niente avanzi di prove precedenti: si azzera la firma
    pm.scrivi(c, a + (ce.LUNGO if a in ce.COPIE else 0x78), bytes(4))


def emergenza(c):
    di("macchina riconosciuta, passo in emergenza")
    try: c._t(0x40, 0, 0x1F1B, 0, b"")
    except pm.Stop: pass
    if not aspetta(EM, 10): sys.exit("STOP: emergenza non comparsa")
    time.sleep(1.5)


emergenza(c); del c
invia("copia", "1")
if c_e(*EM): di("ancora in emergenza")
if not aspetta(FW, 60): sys.exit("STOP: il firmware normale non e' ricomparso dopo 'copia'")
time.sleep(6); c = pm.Usb(); di("firmware normale riavviato:", c.versione()[2:] == pm.FIRMA)
w = struct.unpack("<32I", pm.leggi(c, ce.DIAG[0], 128)); di("diagnosi, firma", w[30] == ce.FIRMA)
for n, x in zip(("Status", "Cause", "EBase", "PRId", "Count", "Count dopo"), w): print(f"  {n:10} {x:08x}")
for a, x in zip(ce.SPIE, w[8:]): print(f"  {a:08x}   {x:08x}")
print(f"  sorgente riletta {w[31]:08x}")
copie = {}
for a in ce.COPIE:
    b = pm.leggi(c, a, ce.LUNGO + 4)
    di(hex(a), b[:8].hex(), "firma", struct.unpack("<I", b[-4:])[0] == ce.FIRMA)
    copie.setdefault(b, []).append(a)
b, dove = max(copie.items(), key=lambda x: len(x[1]))
di(f"copie identiche: {len(dove)} su {len(ce.COPIE)}")
if len(dove) >= 3 and struct.unpack("<I", b[-4:])[0] == ce.FIRMA:
    with open(sys.argv[2], "xb") as f: f.write(b[:-4])
    di("ROM salvata")
else:
    with open(sys.argv[2] + ".copie", "wb") as f:
        for k, v in copie.items(): f.write(k * len(v))
    di("copie non concordi: salvate tutte per il confronto")
