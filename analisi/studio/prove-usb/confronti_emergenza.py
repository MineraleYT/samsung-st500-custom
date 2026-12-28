#!/usr/bin/env python3
"""Confronti per capire se la ROM esegue il codice inviato o se scarta il file. Solo RAM, mai il comando F0.

Aspetta la ST500 in modalita' controllo, la porta in emergenza e invia le varianti nell'ordine dato,
fermandosi se il dispositivo non torna. Va lanciato dalla cartella del progetto.
  python3 analisi/studio/prove-usb/confronti_emergenza.py magia-rotta ritorno senza-stacco ingresso-zeri
"""
import sys,time,struct;sys.path[:0]=['analisi/studio/prove-usb','local-research/.deps'];import usb.core,usb.util
import carica_emergenza as ce
from pathlib import Path
f=lambda:usb.core.find(idVendor=0x595,idProduct=0x6161)
_u=Path(__file__).resolve().parents[2]/'strumenti/fw.bin'          # il firmware ufficiale, scritto da prepara.py
if not _u.exists(): sys.exit('Manca analisi/strumenti/fw.bin: eseguire prima python3 analisi/strumenti/prepara.py')
o=_u.read_bytes()[:0x100000]
def con(p): return o[:ce.POS]+p+o[ce.POS+len(p):]
V={'ritorno':con(ce.programma('ritorno',1)),
 'senza-stacco':con(ce.programma('ritorno',1).replace(struct.pack('<I',0xAD090000),b'\0'*4,1)),
 'magia-rotta':o[:0x200]+b'XXXX'+o[0x204:],
 'ingresso-zeri':o[:ce.POS]+struct.pack('<2I',0x1000ffff,0)+o[ce.POS+8:]}   # ciclo infinito all'ingresso
def invia(n):
    d=f()
    if d is None: print(n,'assente');return False
    dati=V[n]
    try:
        d.set_configuration();d.write(1,dati[:0x200],3000);time.sleep(.5)
        for k in range(0x200,len(dati),4096): d.write(1,dati[k:k+4096],3000)
    except Exception as e: print(n,'invio fallito a',hex(k) if 'k' in dir() else 0,e);return False
    usb.util.dispose_resources(d);t=time.time();p=True;ev=[]
    while time.time()-t<8:
        x=f() is not None
        if x!=p: ev.append(('%.2f'%(time.time()-t),'presente' if x else 'assente'));p=x
        time.sleep(.02)
    print(n,ev or 'mai scollegata',flush=True);return p
def attesa_macchina():
    import copia_rom as cr
    pm=cr.pm;g=lambda:usb.core.find(idVendor=0x1FAB,idProduct=0x4343)
    print('aspetto la macchina',flush=True);t=time.time()
    while g() is None:
        if time.time()-t>1700: sys.exit('STOP: macchina non comparsa')
        time.sleep(.2)
    time.sleep(6);c=pm.Usb()
    if c.versione()[2:]!=pm.FIRMA: sys.exit('STOP: versione inattesa')
    try: c._t(0x40,0,0x1F1B,0,b"")
    except pm.Stop: pass
    t=time.time()
    while f() is None:
        if time.time()-t>10: sys.exit('STOP: emergenza non comparsa')
        time.sleep(.1)
    print('in emergenza',flush=True);time.sleep(1.5)


if __name__=='__main__':
    if not sys.argv[1:] or any(n not in V for n in sys.argv[1:]): sys.exit(__doc__)
    attesa_macchina()
    for n in sys.argv[1:]:
        if not invia(n): break
        time.sleep(1)
