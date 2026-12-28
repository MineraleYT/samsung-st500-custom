#!/usr/bin/env python3
"""Client USB di SOLA LETTURA per la Samsung ST500 in modalità di controllo (WDM.txt).

Ricavato dal codice del firmware e collaudato con il simulatore interno. Per le prove
sulla macchina vera vedi prove-usb.md. Spiegazioni in usb.md.

  python3 st500_usb.py --simula prova          controlli automatici, senza macchina
  python3 st500_usb.py elenco                  mostra i dispositivi Samsung 1fab
  python3 st500_usb.py versione                f8 OnGetCoachVersion
  python3 st500_usb.py stato                   d0 OnQueryStatus (azzera gli avvisi già letti)
  python3 st500_usb.py leggi 0x801fea3c        fe + ff, una parola di 32 bit
  python3 st500_usb.py copia awbCbCrOffset -o offset.bin        f1 + f3, un blocco
  python3 st500_usb.py copia 0x801d6b04 0x3800 -o gamma.bin

Serve pyusb (con libusb) solo per la macchina vera. Il programma può inviare
soltanto i comandi in PERMESSI: non contiene comandi di scrittura.
"""
import argparse, struct, sys, time

VID, PID = 0x1FAB, 0x4343
MODI = {0x4343: "0 controllo remoto", 0x1026: "4 PTP", 0x1025: "5 disco",
        0x2016: "6 disco + controllo", 0x3011: "7 PTP/MTP", 0x1027: "8 disco e PTP",
        0x1337: "9 personalizzata"}
OUT, IN = 0x40, 0xC0
# comando: (direzione, parametro ammesso, lunghezza ammessa; None = lunghezza di f1)
PERMESSI = {0xF8: (IN, 0, 10), 0xD0: (IN, 0, 4), 0xFE: (OUT, 0, 4), 0xFF: (IN, 0, 4),
            0xF1: (OUT, 1, 8), 0xF3: (IN, 0, None)}
FIRMA = bytes.fromhex("00000111f1a17904")      # byte 2-9 della risposta a f8
BLOCCO = 4096
PAUSA = 0.02    # la macchina azzera wLength DOPO lo stato: mai comandi attaccati
ATTESA = 3000   # ms
RAM = 0x80000000
# Il firmware occupa più di 8 MB e DcuGetDramAttributes ammette 8/16/32/64/128 MB:
# 16 MB è quindi il minimo sicuro. Oltre, serve --ram-mb.
RAM_MB = 16
NOMI = {"ulCapGamma": (0x801D6B04, 14 * 1024), "awbsColorConversion": (0x801FE97C, 11 * 8),
        "matrici": (0x801FEA54, 0x801FEBCE - 0x801FEA54 + 2), "awbCbCrOffset": (0x801FEA3C, 24)}


class Errore(Exception):
    pass


class Reale:
    """Una macchina collegata, tramite pyusb."""

    def __init__(self):
        usb = importa_usb()
        trovati = list(usb.core.find(find_all=True, idVendor=VID, idProduct=PID))
        if len(trovati) != 1:
            raise Errore(f"attesa una macchina {VID:04x}:{PID:04x}, trovate {len(trovati)}. "
                         "Usa 'elenco' per vedere in che modalità è.")
        self.d, self.errore_usb = trovati[0], usb.core.USBError
        # Il thread dei comandi nasce con SET_CONFIGURATION: non ripeterlo se è già attivo.
        try:
            self.d.get_active_configuration()
        except usb.core.USBError:
            self.d.set_configuration()
            time.sleep(0.3)

    def controllo(self, tipo, valore, indice, dati):
        try:
            r = self.d.ctrl_transfer(tipo, 0, valore, indice, dati, ATTESA)
        except self.errore_usb as e:
            raise Errore(f"errore USB: {e}") from e
        return bytes(r) if tipo & 0x80 else r


class Simulata:
    """Imita UsbClientCommand/Read/Write, compresi i casi in cui la macchina non risponde."""

    def __init__(self, orologio=time.monotonic):
        self.mem = bytearray(struct.pack("<I", 0x5A5A0000) * (RAM_MB * 0x40000))
        a = 0x801FEA3C - RAM
        self.mem[a:a + 24] = struct.pack("<12h", 0, 0, -23, 20, 10, -5, -3, -3, -9, 14, 12, 0)
        self.valore, self.config, self.fine = 0, (0, 0, 0), -1.0
        self.orologio, self.registro, self.guasto = orologio, [], None

    def controllo(self, tipo, valore, indice, dati):
        if self.orologio() - self.fine < 0.005:
            raise Errore("simulatore: comando troppo vicino al precedente")
        cmd, par = valore >> 8, valore & 255
        n = dati if tipo & 0x80 else len(dati)
        self.registro.append((cmd, par, n))
        if tipo == OUT:
            if cmd == 0xFE:
                self.valore = struct.unpack_from("<I", self.mem, struct.unpack("<I", dati)[0] - RAM)[0]
            elif cmd == 0xF1:
                self.config = (par, *struct.unpack("<II", dati))
            else:
                raise Errore("simulatore: nessuno stato, tempo scaduto")
            self.fine = self.orologio()
            return n
        if cmd == 0xF8:
            r = b"\x34\x12" + FIRMA
        elif cmd == 0xD0:
            r = struct.pack("<HH", 1, 0)
        elif cmd == 0xFF:
            r = struct.pack("<I", self.valore)
        elif cmd == 0xF3 and self.config[0] == 1:
            _, a, l = self.config
            r = bytes(self.mem[a - RAM:a - RAM + l])
        else:
            raise Errore("simulatore: nessuna risposta, tempo scaduto")
        if self.guasto == "corta":
            r = r[:-1]
        elif self.guasto == "firma":
            r = bytes(len(r))
        elif self.guasto == "muta":
            raise Errore("simulatore: nessuna risposta, tempo scaduto")
        if len(r) > n:
            raise Errore("simulatore: risposta più lunga di wLength")
        self.fine = self.orologio()
        return r


class ST500:
    def __init__(self, canale, ram_mb=RAM_MB):
        self.c, self.fine_ram = canale, RAM + ram_mb * 0x100000
        self.lunghezza = 0      # quella dell'ultimo f1
        self.ferma = False      # dopo un errore lo stato della macchina è ignoto
        self.riconosciuta = False

    def _invia(self, cmd, dati, par=0):
        if cmd not in PERMESSI:
            raise Errore(f"comando {cmd:02x} non permesso")
        tipo, par_ok, n_ok = PERMESSI[cmd]
        n = len(dati) if tipo == OUT else dati
        if par != par_ok or n != (self.lunghezza if n_ok is None else n_ok) or not n:
            raise Errore(f"forma non permessa per {cmd:02x}")
        if self.ferma:
            raise Errore("errore precedente: spegni e riaccendi la macchina prima di riprovare")
        if cmd != 0xF8 and not self.riconosciuta:
            self.versione()
        try:
            r = self.c.controllo(tipo, cmd << 8 | par, 0, dati)
            if (len(r) if tipo == IN else r) != n:
                raise Errore(f"comando {cmd:02x}: trasferimento incompleto")
        except BaseException:
            self.ferma = True
            raise
        time.sleep(PAUSA)
        return r

    def _controlla(self, ind, n):
        if ind % 4 or n % 4 or n <= 0:
            raise Errore("indirizzo e lunghezza devono essere multipli di 4")
        if not (RAM <= ind and ind + n <= self.fine_ram):
            raise Errore(f"fuori dalla RAM ammessa {RAM:#x}-{self.fine_ram - 1:#x}")

    def versione(self):
        r = self._invia(0xF8, 10)
        if r[2:] != FIRMA:
            self.ferma = True
            raise Errore(f"risposta inattesa a f8: {r.hex(' ')}. Mi fermo.")
        self.riconosciuta = True
        return r

    def stato(self):
        return struct.unpack("<HH", self._invia(0xD0, 4))

    def leggi(self, ind):
        self._controlla(ind, 4)
        self._invia(0xFE, struct.pack("<I", ind))
        return struct.unpack("<I", self._invia(0xFF, 4))[0]

    def copia(self, ind, n, avanti=None):
        self._controlla(ind, n)
        fatto = 0
        while fatto < n:
            k = min(BLOCCO, n - fatto)
            self._invia(0xF1, struct.pack("<II", ind + fatto, k), par=1)
            self.lunghezza = k
            yield self._invia(0xF3, k)
            fatto += k
            if avanti:
                avanti(fatto, n)


def importa_usb():
    try:
        import usb.core
    except ImportError:
        raise Errore("manca pyusb: python3 -m pip install pyusb (serve anche libusb)") from None
    return sys.modules["usb"]


def prova():
    def rifiuta(f):
        try:
            f()
        except Errore:
            return
        raise AssertionError("doveva fallire")

    s = Simulata()
    m = ST500(s)
    assert m.leggi(0x801FEA3C) == 0 and m.leggi(0x801FEA40) == 0x0014FFE9
    assert s.registro[0] == (0xF8, 0, 10)               # prima si riconosce la macchina
    assert m.stato() == (1, 0)
    assert b"".join(m.copia(0x801FEA3C, 24)) == bytes(s.mem[0x1FEA3C:0x1FEA3C + 24])
    ultimo = RAM + RAM_MB * 0x100000 - 8196             # tre blocchi, fino all'ultimo byte
    assert b"".join(m.copia(ultimo, 8196)) == bytes(s.mem[-8196:])
    assert {c for c, *_ in s.registro} == set(PERMESSI)
    prima = len(s.registro)
    for c in set(range(256)) - set(PERMESSI):
        rifiuta(lambda: m._invia(c, 4))
    for tipo in (0, 2, 5, 0x10, 0x11):
        rifiuta(lambda: m._invia(0xF1, bytes(8), par=tipo))
    for ind, n in ((0x801FEA3D, 4), (0x801FEA3C, 3), (0x801FEA3C, 0), (0xBFC00000, 4),
                   (0xB0800124, 4), (0, 4), (RAM + RAM_MB * 0x100000 - 4, 8)):
        rifiuta(lambda: list(m.copia(ind, n)))
    assert len(s.registro) == prima                     # niente è partito
    for guasto in ("corta", "firma", "muta"):
        s = Simulata()
        s.guasto = guasto
        m = ST500(s)
        rifiuta(m.versione)
        s.guasto = None
        rifiuta(m.stato)                                # resta ferma
        assert len(s.registro) == 1
    s = Simulata()
    s.controllo(IN, 0xF800, 0, 10)
    rifiuta(lambda: s.controllo(IN, 0xF800, 0, 10))     # la pausa serve
    print("Simulazione riuscita: nessun dispositivo vero è stato usato.")


def numero(t):
    return int(t, 0)


def principale():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--simula", action="store_true", help="usa il dispositivo finto")
    p.add_argument("--ram-mb", type=int, choices=(16, 32, 64, 128), default=RAM_MB,
                   help="RAM leggibile; alzala solo se conosci la dimensione vera")
    s = p.add_subparsers(dest="azione", required=True)
    for n in ("prova", "elenco", "versione", "stato"):
        s.add_parser(n)
    s.add_parser("leggi").add_argument("indirizzo", type=numero)
    c = s.add_parser("copia", help="indirizzo e lunghezza, oppure un nome: " + ", ".join(NOMI))
    c.add_argument("indirizzo")
    c.add_argument("lunghezza", type=numero, nargs="?")
    c.add_argument("-o", "--uscita", required=True)
    a = p.parse_args()

    if a.azione == "prova":
        return prova()
    if a.azione == "elenco":
        for d in importa_usb().core.find(find_all=True, idVendor=VID):
            print(f"{d.idVendor:04x}:{d.idProduct:04x}  modalità {MODI.get(d.idProduct, 'sconosciuta')}")
        return
    if a.azione == "copia":
        if a.lunghezza is None and a.indirizzo not in NOMI:
            raise Errore("manca la lunghezza (oppure usa un nome: " + ", ".join(NOMI) + ")")
        ind, n = NOMI[a.indirizzo] if a.lunghezza is None else (numero(a.indirizzo), a.lunghezza)
    if a.simula:
        if a.ram_mb != RAM_MB:
            raise Errore(f"il simulatore ha {RAM_MB} MB")
        print("DISPOSITIVO SIMULATO", file=sys.stderr)
    m = ST500(Simulata() if a.simula else Reale(), a.ram_mb)
    if a.azione == "versione":
        r = m.versione()
        print(f"{r.hex(' ')}\nprocessore {r[1]:02x}{r[0]:02x}, piattaforma 1101.a1f1.0479")
    elif a.azione == "stato":
        print("stato {:#06x}, avvisi {:#06x}".format(*m.stato()))
    elif a.azione == "leggi":
        print(f"{a.indirizzo:#010x} = {m.leggi(a.indirizzo):#010x}")
    else:
        m._controlla(ind, n)
        with open(a.uscita, "xb") as f:         # non sovrascrive mai
            for b in m.copia(ind, n, lambda x, y: print(f"\r{x}/{y} byte", end="", file=sys.stderr)):
                f.write(b)
        print(f"\nsalvato {a.uscita}", file=sys.stderr)


if __name__ == "__main__":
    try:
        principale()
    except (Errore, OSError, ValueError) as e:
        sys.exit(f"Errore: {e}")
