#!/usr/bin/env python3
"""Copia la ROM di avvio della ST500 (32 KB da BFC00000), SOLO LETTURA (f8, fe, ff, f1, f3).

Serve a sapere se la macchina si puo' recuperare dopo una scrittura sbagliata.
Ordine: registro di avvio, 1 parola della ROM, 16 parole, poi il resto.
PROVATO il 28/12/2026: la prima parola della ROM blocca la macchina. Non ripetere
cosi' com'e': la ROM sembra spenta a macchina avviata (vedi aggiornamento.md).

Al primo errore si ferma; in quel caso togliere la batteria e riaccendere.

  python3 analisi/studio/prove-usb/leggi_rom.py CARTELLA_NUOVA
  python3 analisi/studio/prove-usb/leggi_rom.py --simula CARTELLA_NUOVA

Salva anche la mappa della configurazione (1000 byte dalla RAM: contiene il numero
di serie, non pubblicarla).
"""
import struct, sys, time
from pathlib import Path
QUI = Path(__file__).resolve().parent
sys.path[:0] = [str(QUI.parent), str(QUI.parents[2] / "local-research/.deps")]
import st500_usb as u

ROM, FINE, AVVIO, MAPPA = 0xBFC00000, 0xBFC08000, 0x90009400, 0x80006B98


class Lettore(u.ST500):
    def _controlla(self, ind, n):
        if n == 4 and ind % 4 == 0 and (ind == AVVIO or ROM <= ind < FINE):
            return
        super()._controlla(ind, n)


class Finta(u.Simulata):
    def controllo(self, tipo, valore, indice, dati):
        if valore >> 8 == 0xFE:
            a = struct.unpack("<I", dati)[0]
            if a >= 0x90000000:
                self.valore = a ^ 0x5A5A5A5A
                self.registro.append((0xFE, 0, 4)); self.fine = self.orologio()
                return 4
        return super().controllo(tipo, valore, indice, dati)


def reale():
    import usb.backend.libusb1 as b
    if b.get_backend() is None:     # pyusb non trova da solo la libusb di Homebrew
        b.get_backend(find_library=lambda _: "/opt/homebrew/lib/libusb-1.0.dylib")
    return u.Reale()


def main():
    arg = [a for a in sys.argv[1:] if a != "--simula"]
    if len(arg) != 1 or arg[0].startswith("-"):
        sys.exit(__doc__)
    simula = "--simula" in sys.argv
    m = Lettore(Finta() if simula else reale())
    d = Path(arg[0]); print("macchina riconosciuta:", m.versione().hex(" "))
    d.mkdir(parents=True)
    (d / "config-map.bin").write_bytes(b"".join(m.copia(MAPPA, 1000)))
    r = m.leggi(AVVIO); print(f"registro di avvio (copia in RAM): {r:#010x}, sorgente {r >> 6 & 31:#x}")
    t = time.time(); n = 0
    with open(d / "rom.bin", "xb") as f:
        for a in range(ROM, FINE, 4):
            f.write(struct.pack("<I", m.leggi(a))); n += 1
            if n in (1, 16) or n % 1024 == 0:
                f.flush(); print(f"{n * 4} byte letti in {time.time() - t:.0f} s", flush=True)
    b = (d / "rom.bin").read_bytes()
    if len(set(b)) < 8:
        print("ATTENZIONE: dati quasi tutti uguali, la ROM forse non e' leggibile")
    # seconda lettura di un campione: la ROM non deve cambiare
    for k in range(0, len(b), 2048):
        if m.leggi(ROM + k) != struct.unpack_from("<I", b, k)[0]:
            sys.exit(f"rilettura diversa a {ROM + k:#x}: dati non affidabili")
    print("copia completa e campione riletto uguale")


if __name__ == "__main__":
    try:
        main()
    except (u.Errore, OSError) as e:
        sys.exit(f"STOP: {e}")
