#!/usr/bin/env python3
"""Cronometra lo scatto della ST500 via USB, con RAW acceso e spento. NON installa niente.

Usa i cronometri interni del firmware (TimingMark): la memoria dei segni sta nella zona libera di stili_nuovi.py,
oltre il codice della 0.6. Scatta 5 foto, 9 con --doppi (la prima e' da buttare), che restano sulla scheda. Alla fine rimette il RAW
com'era; i cronometri spariscono allo spegnimento. Quick View NON si tocca: accenderlo in RAM quando era Off
ha lasciato lo scatto in attesa dell'anteprima (28 dicembre), finche' non si spegne.
Serve: USB su Computer, scheda inserita, cavo collegato da spenta, accensione con il tasto Riproduzione.

  python3 firmware-custom/misura_tempi.py              controlla soltanto (sola lettura)
  python3 firmware-custom/misura_tempi.py --misura F   uno scatto per caso con i cronometri interni; dati grezzi nel file F
  python3 firmware-custom/misura_tempi.py --doppi F    due scatti di fila per caso, senza cronometri interni
"""
import json, struct, sys, time
from pathlib import Path
sys.dont_write_bytecode = True
QUI = Path(__file__).resolve().parent
sys.path[:0] = [str(QUI), str(QUI.parent / "local-research/.deps")]
import costruisci as co
pm = co.sn.pm

STR, TEMPI, INDICE, MAX, CONTO, FILI, ATTIVO, GRUPPI = (0x80030000 + x for x in (0x18, 0x1C, 0x20, 0x24, 0x28, 0x2C, 0x30, 0x34))
N, BUF = 300, 0x80793000                       # 300 segni: 4 + 32 + 32 byte l'uno
B_T, B_S, B_F, FINE = BUF, BUF + 4 * N, BUF + 36 * N, BUF + 68 * N
assert FINE <= co.sn.FINE_CAVA
FREQ, PIATT = 0x80084460, 0x80006B94
CFG = lambda n: 0x800602F8 + 10 * n
QV, RAW, DIM = CFG(0x17), CFG(0x9E), 0x80006B10
STATO = 0x80006A44                             # GetHceStatus: 0 pronta, 0x13 fuoco fatto, 1 sta scattando


def u16(c, a): return struct.unpack("<H", pm.leggi(c, a, 2))[0]
def metti16(c, a, v): pm.scrivi(c, a, struct.pack("<H", v))


def segni(c):
    n = pm.parola(c, CONTO)
    if not n: return []
    primo = 1
    if n >= N: primo, n = pm.parola(c, INDICE), N - 1     # anello: restano gli ultimi N - 1, dal piu' vecchio
    t = struct.unpack(f"<{n + 1}I", pm.leggi(c, B_T, 4 * n + 4))
    s, f = pm.leggi(c, B_S, 32 * n + 32), pm.leggi(c, B_F, 32 * n + 32)
    nome = lambda b, k: b[32 * k:32 * k + 32].split(b"\0")[0].decode("latin1")
    return [(t[k], nome(s, k), nome(f, k)) for k in (range(1, n + 1) if primo == 1 else [*range(primo, N), *range(1, primo)])]


def cronometri(c, gruppi):
    pm.scrivi(c, ATTIVO, b"\0")
    for a, v in ((TEMPI, B_T), (STR, B_S), (FILI, B_F), (INDICE, 1), (CONTO, 0), (GRUPPI, gruppi), (MAX, N)):
        pm.scrivi(c, a, struct.pack("<I", v))
    pm.scrivi(c, ATTIVO, b"\1")


def stato_ui(c): return u16(c, STATO)


def aspetta(c, valore, quanto, fasi=None, t0=0):
    """Aspetta uno stato dell'interfaccia. In fasi annota i cambi di piattaforma e di stato."""
    fine, prima = time.time() + quanto, None
    while time.time() < fine:
        v = stato_ui(c)
        if fasi is not None:
            ora = (hex(pm.leggi(c, PIATT, 4)[0]), hex(v))
            if ora != prima: fasi.append((round(time.time() - t0, 2), *ora)); prima = ora
        if v == valore: return
    raise pm.Stop(f"stato {stato_ui(c):#x} invece di {valore:#x}; passaggi {fasi}")


def scatta(c):
    """Mezza corsa, fuoco pronto, scatto, rilascio, macchina di nuovo pronta. Tempi in secondi dal tasto a fondo."""
    if pm.stato(c)[:2] != (3, 0x40) or stato_ui(c): raise pm.Stop(f"non pronta: {pm.stato(c)[:2]}, {stato_ui(c):#x}")
    t = time.time(); c.tasto(8, 0x5700); aspetta(c, 0x13, 6); fuoco = round(time.time() - t, 2)
    fasi, t0 = [], time.time(); c.tasto(0, 0x5700); aspetta(c, 1, 5); time.sleep(.2); c.tasto(0x0C, 0x5700)
    aspetta(c, 0, 25, fasi, t0)
    return {"fuoco": fuoco, "pronta": round(time.time() - t0, 2), "fasi": fasi}


def principale(c, dove, due_scatti=False):
    if c.versione()[2:] != pm.FIRMA: raise pm.Stop("versione inattesa")
    raw, qv = u16(c, RAW), u16(c, QV)
    libera = [a for a in range(BUF, FINE, 1024)]
    leggi32 = co.sn.firmware()
    mia = [pm.parola(c, a) for a in (TEMPI, STR, FILI)] == [B_T, B_S, B_F]     # segni di una misura precedente
    for a in libera:
        if not mia and pm.leggi(c, a, 4) != struct.pack("<I", leggi32(a)): raise pm.Stop("zona dei cronometri occupata")
    if pm.parola(c, MAX) or pm.leggi(c, ATTIVO, 1)[0]: raise pm.Stop("cronometri gia' in uso")
    freq = pm.parola(c, FREQ)
    print(f"RAW = {raw}, Quick View = {qv}, dimensione foto = {u16(c, DIM)}, frequenza {freq / 1e6:.0f} MHz, stato {pm.stato(c)[:2]}", flush=True)
    if raw > 1 or qv > 3: raise pm.Stop("impostazioni inattese")
    if not dove: return
    if pm.stato(c)[:2] != (3, 0x40): pm.vai_program(c); time.sleep(3)
    dati = {"freq": freq, "raw": raw, "qv": qv, "dim": u16(c, DIM), "casi": []}
    try:
        print("prova:", scatta(c), flush=True); time.sleep(6)          # primo scatto, da buttare
        for r in (0, 1):
            metti16(c, RAW, r); time.sleep(.5)
            for gruppi in (0x10000, 0x1):
                due = []
                if due_scatti: due = [scatta(c), scatta(c)]             # due di fila: il secondo mostra l'attesa vera
                else:
                    cronometri(c, gruppi); due = [scatta(c)]; c.scrivi4(ATTIVO, 0)
                time.sleep(12 if r else 6)                              # lascia finire la scrittura sulla scheda
                s = [] if due_scatti else segni(c)
                dati["casi"].append({"raw": r, "gruppi": gruppi, "scatti": due, "segni": s})
                Path(dove).write_text(json.dumps(dati, indent=1))
                print(f"RAW {r}: {due}, {len(s)} segni", flush=True)
    finally:
        pm.scrivi(c, ATTIVO, b"\0"); pm.scrivi(c, MAX, bytes(4)); metti16(c, RAW, raw)
        print(f"rimesso RAW = {u16(c, RAW)}", flush=True)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and (len(a) != 2 or a[0] not in ("--misura", "--doppi")): sys.exit(__doc__)
    try: principale(pm.Usb(), a[1] if a else None, a[:1] == ["--doppi"])
    except pm.Stop as e: sys.exit(f"STOP: {e}. Per tornare agli originali, spegni la macchina.")
