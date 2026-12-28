#!/usr/bin/env python3
"""Collauda l'installatore su una macchina finta: memoria costruita dal firmware ufficiale, niente USB.

  python3 firmware-custom/collauda_installa.py      vuole prepara.py e costruisci.py gia' eseguiti

Prova la parte che gira sul computer (controlli, scritture, ritorno all'originale), non il programma dentro la macchina.
"""
import contextlib, io, struct, sys, tempfile
from pathlib import Path
RADICE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(RADICE / "firmware-custom"), str(RADICE / "analisi/studio/prove-usb")]
sys.dont_write_bytecode = True
import costruisci as co
import installa_custom as Z
N, W, R, I, D = Z.N, Z.W, Z.R, Z.I, Z.N.DATI
BASE, NUOVA = RADICE / "analisi/strumenti/fw.bin", co.uscita(7)
if not BASE.exists() or not NUOVA.exists(): sys.exit("Eseguire prima prepara.py e costruisci.py")
VUOTO = (b"\xff" * D, b"\xff" * 0x1000)
con_codici = lambda d: (d, Z.extra(d, b"\xff" * 0x400))


class Macchina:
    """Risponde come il programma in RAM. guasto: blocco che si scrive sempre male."""
    def __init__(s, nand, guasto=None, ballerino=False): s.n, s.guasto, s.ballerino, s.scritti, s.fuori, s.arrivo = dict(nand), guasto, ballerino, [], b"", None
    def ctrl_transfer(s, tipo, r, v, k, dati, ms):
        c, b = v >> 8, v & 255; d, x = s.n.get(k, VUOTO)
        if c in (1, 2, 3):
            t = bytearray(256); struct.pack_into("<4I", t, 0, N.FIRMA, c, 0, 1); t[0x40:0x44] = bytes.fromhex("ecf10095"); struct.pack_into("<H", t, 0x80 + 0x34, 8); t[0x80 + 0x38] = 4; s.fuori = bytes(t)
        elif c == 4:
            if s.ballerino and k == 0: s.ballerino = False; d = d[:-1] + bytes([d[-1] ^ 1])
            s.fuori = (d + Z.sedici(x) + bytes(0x100) + struct.pack("<2I", N.FIRMA, k)).ljust(N.TOTALE, b"\0")
        elif (c, b) == (5, 3): s.fuori = x
        elif (c, b) == (5, W.SCRIVI): s.arrivo = (k, b"")
        else: raise AssertionError(f"comando inatteso {c} {b}")
    def write(s, ep, b, ms):
        k, p = s.arrivo; p += bytes(b); s.arrivo = (k, p)
        if len(p) < len(R.pacco(bytes(D), bytes(0x400), k)): return
        d = p[:D]; assert p == R.pacco(d, p[D:D + 0x400], k); s.scritti.append(k); buono = k != s.guasto or d != nuovi[k]
        s.n[k] = (d if buono else d[:9] + bytes([d[9] ^ 4]) + d[10:], Z.extra(d, p[D:D + 0x400]))
        s.fuori = struct.pack("<6I", N.FIRMA, 5, k, 1 if buono else 6, 0, 0).ljust(256, b"\0")
    def read(s, ep, n, ms): r, s.fuori = s.fuori[:n], s.fuori[n:]; return r


esiti = []
def prova(nome, ok): esiti.append(bool(ok)); print("ok  " if ok else "NO  ", nome)
def silenzio(f, *a):
    """(risultato o messaggio di STOP, testo stampato)"""
    t = io.StringIO()
    with contextlib.redirect_stdout(t):
        try: r = f(*a)
        except SystemExit as e: r = str(e)
    return r, t.getvalue()


with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp); f = BASE.read_bytes(); blocchi = {k: f[Z.INIZIO + k * D:Z.INIZIO + (k + 1) * D] for k in range((len(f) - Z.INIZIO) // D)}
    nuova = NUOVA.read_bytes(); cambiati = [k for k in blocchi if nuova[Z.INIZIO + k * D:Z.INIZIO + (k + 1) * D] != blocchi[k]]
    samsung = {k: con_codici(d) if k in cambiati or k == 0 else (d, VUOTO[1]) for k, d in blocchi.items()}
    a = I.ELF0 + 0x74; s = I.V.secondo_avvio(BASE); zero = blocchi[0][:a] + s + blocchi[0][a + len(s):]; tasto = samsung | {0: con_codici(zero)}
    (tmp / "nand.bin").write_bytes(b"".join(samsung.get(k, VUOTO)[0] for k in range(1024))); (tmp / "extra.bin").write_bytes(b"".join(Z.sedici(samsung.get(k, VUOTO)[1]) for k in range(1024)))
    pi = Z.piano(BASE, NUOVA, tmp); nuovi = {k: v[1] for k, v in pi.items()}; prova(f"piano: {len(pi)} blocchi, il blocco 0 non c'e'", sorted(pi) == cambiati and 0 not in pi)
    installata = tasto | {k: con_codici(d) for k, d in nuovi.items()}; giro = 0
    def lavora(m, installa):
        global giro; giro += 1; c = tmp / str(giro); c.mkdir(); r = silenzio(Z.lavora, N.Lettore(m), c, pi, installa, BASE)
        for x in c.iterdir(): x.unlink()
        return r

    m = Macchina(tasto); r, t = lavora(m, True); prova("con il tasto: installa e rilegge tutto", r is True and m.n == installata and "tasto di emergenza: presente" in t)
    def rifiuta(nome, nand, testo, **k):
        m = Macchina(nand, **k); r, t = lavora(m, True); prova(nome + ": si ferma, zero scritture", str(r).startswith("STOP: senza tasto") and not m.scritti and m.n == nand and testo in t)
    rifiuta("blocco 0 di Samsung", samsung, "quello di Samsung")
    rotto = lambda k: zero[:k] + bytes([zero[k] ^ 1]) + zero[k + 1:]
    p = next(k for k in range(a, a + len(s)) if zero[k] != blocchi[0][k])
    rifiuta("tasto con un bit sbagliato", samsung | {0: con_codici(rotto(p))}, "non e' quello previsto")
    rifiuta("resto del blocco 0 con un bit sbagliato", samsung | {0: con_codici(rotto(D - 5))}, "non e' quello previsto")
    x = tasto[0][1]; rifiuta("codici del blocco 0 sbagliati", samsung | {0: (zero, x[:8] + bytes([x[8] ^ 1]) + x[9:])}, "codici di correzione")
    rifiuta("due letture del blocco 0 diverse", tasto, "diverse", ballerino=True)
    g = sorted(pi)[len(pi) // 2]; m = Macchina(tasto, guasto=g); r, t = lavora(m, True); prova(f"blocco {g} sempre guasto: rimette gli originali", r is False and m.n == tasto and "ORIGINALI RIMESSI" in t)
    for nome, z in ("con il tasto", tasto[0]), ("senza tasto, solo avviso", samsung[0]):
        m = Macchina(installata | {0: z}); r, t = lavora(m, False); prova(f"--togli {nome}: rimette tutto", r is True and m.n == samsung | {0: z} and ("quello di Samsung" in t) == (z == samsung[0]))

    immagini = lambda b, c, i: silenzio(Z.controlla_immagini, b, c, i)
    prova("immagini: ufficiale + 1.0 accettate", immagini(BASE, NUOVA, True)[0] is None)
    strana = tmp / "strana.bin"; strana.write_bytes(nuova[:-1] + bytes([nuova[-1] ^ 1]))
    prova("1.0 con un bit diverso: rifiutata", "STOP: CUSTOM" in str(immagini(BASE, strana, True)[0]))
    prova("BASE sconosciuta: rifiutata", "STOP: BASE" in str(immagini(strana, NUOVA, True)[0]))
    prova("ufficiale come CUSTOM: rimanda a --togli", "--togli" in str(immagini(NUOVA, BASE, True)[0]))
    r, t = immagini(BASE, strana, False); prova("--togli con immagine sconosciuta: avvisa e prosegue", r is None and "avviso" in t)
    man = tmp / "manuale.bin"; man.write_bytes(co.costruisci(8)[1]); r, t = immagini(BASE, man, True); prova("manuale: riconosciuta e rifiutata", str(r).startswith("STOP") and "mai installata" in t)
    prova("0.1 e 0.2 non sono tra le buone", sum("BLOCCA" in v for v in Z.CATTIVE.values()) == 2 and not set(Z.CATTIVE) & set(Z.BUONE))
print(f"\n{sum(esiti)} prove superate su {len(esiti)}"); sys.exit(not all(esiti))
