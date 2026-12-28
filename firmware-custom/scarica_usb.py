#!/usr/bin/env python3
"""Copia file dalla scheda della ST500 via USB, scegliendoli per nome. Non cambia niente sulla scheda.

  python3 firmware-custom/scarica_usb.py CARTELLA_MAC NOME [NOME ...]      es. SAM_0092.JPG RAW_0092.srw
"""
import struct, sys, time
from pathlib import Path
import misura_tempi as mt
pm = mt.pm


def informazioni(c, percorso):
    """Dimensione del file, o None se non c'e'. Il nome vale per la richiesta 93 con parametro 1."""
    b = percorso.encode("ascii") + b"\0"; b += b"\0" * (len(b) % 2); assert len(b) <= 40
    c._t(0x40, 0, 0xB100, 0, b); a = bytes(c._t(0xC0, 0, 0xB901, 0, 28))
    errore, nome, lung = struct.unpack("<H", a[:2])[0], a[4:18].split(b"\0")[0], struct.unpack_from("<I", a, 20)[0]
    return lung if errore == 0 and nome.upper() == percorso.rsplit("\\", 1)[1].encode().upper() else None


def scarica(c, percorso, dove):
    c.tasto(0x0C, 0x5700)                      # tasto rilasciato: tentativo di tenerla sveglia, si e' spenta durante una copia
    n = informazioni(c, percorso)
    if n is None: return None
    if not 0 < n < 64 << 20: raise pm.Stop(f"dimensione strana: {n}")
    import usb.util
    usb.util.claim_interface(c.c, 0); c._t(0x40, 0, 0x9301, 0, None); r, t = bytearray(), time.time()
    try:
        while len(r) < n: r += bytes(c.c.read(0x81, min(65536, n - len(r)), timeout=8000))
    except c.errore as e: raise pm.Stop(f"trasferimento interrotto a {len(r)} byte su {n}: {e}") from e
    time.sleep(.3); Path(dove).write_bytes(r); return n, time.time() - t


if __name__ == "__main__":
    if len(sys.argv) < 3: sys.exit(__doc__)
    d = Path(sys.argv[1]); d.mkdir(parents=True, exist_ok=True); male = 0
    try:
        c = pm.Usb(); k = mt.u16(c, mt.CFG(4)); print("cartella attuale", k, flush=True)
        if c.versione()[2:] != pm.FIRMA: raise pm.Stop("versione inattesa")
        for n in sys.argv[2:]:
            r = scarica(c, f"\\DCIM\\{k:03d}PHOTO\\{n}", d / n); male += r is None
            print(n, "non trovato" if r is None else f"{r[0]} byte in {r[1]:.0f} s", flush=True)
    except pm.Stop as e: sys.exit(f"STOP: {e}")
    sys.exit(bool(male))
