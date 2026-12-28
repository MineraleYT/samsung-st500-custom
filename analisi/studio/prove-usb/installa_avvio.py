#!/usr/bin/env python3
"""Installa il tasto di emergenza nel blocco 0. Due programmi separati:

  --prova    scrive il blocco 0 modificato nel solo blocco vuoto 600, lo controlla e lo cancella (guardia: solo 600)
  --scrivi   scrive il blocco 0 (guardia: solo 0). PERMANENTE: solo con l'ultimo consenso esplicito dell'utente

  python3 analisi/studio/prove-usb/installa_avvio.py UFFICIALE.elf                             (solo costruzione)
  python3 analisi/studio/prove-usb/installa_avvio.py UFFICIALE.elf BACKUP CARTELLA --prova|--scrivi

La base e' il blocco 0 letto dalla macchina, che deve essere uguale al backup: contiene 380 byte diversi dall'ufficiale.
In --scrivi i dati arrivano tutti in RAM con somma doppia prima di cancellare; la macchina cancella, scrive, rilegge e
confronta da sola, fino a tre volte. Se poi il Mac trova differenze rimanda l'originale, senza spegnere.
"""
import struct, sys, time
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent)]
import ripristino as R, avvio_emergenza as V
from stili_nuovi import li
W, N, S = R.W, R.N, R.S
ELF0 = 0x600                                          # secondo avvio nel blocco 0; il codice comincia 0x74 byte dopo
PERMESSO = 0                                          # indirizzo della parola che autorizza la cancellazione, noto al secondo giro
R.W.ESITI.update({6: "riletto diverso dopo tre tentativi"})


def ecc(b):
    """Correzione d'errore SmartMedia su 256 byte, come la calcola la macchina."""
    c, lp = 0, [0] * 16
    for i, v in enumerate(b):
        c ^= v
        if bin(v).count("1") & 1:
            for k in range(8): lp[2 * k + (i >> k & 1)] ^= 1
    cp = [bin(c & m).count("1") & 1 for m in (0x55, 0xAA, 0x33, 0xCC, 0x0F, 0xF0)]
    return bytes((~sum(lp[k] << k for k in range(8)) & 255, ~sum(lp[8 + k] << k for k in range(8)) & 255, ~sum(cp[k] << k + 2 for k in range(6)) & 255 | 3))


def extra_di(settore, vecchia):
    """16 byte extra: gli stessi segni di prima, codici ricalcolati."""
    return vecchia[:8] + ecc(settore[256:]) + vecchia[11:13] + ecc(settore[:256])


def modifica(dati, extra64, ufficiale):
    """dati: blocco 0 vero; extra64: i suoi 64 byte extra per pagina. Restituisce dati, extra (16 per pagina) ed extra64 nuovi."""
    assert len(dati) == N.DATI and len(extra64) == 0x1000
    o = Path(ufficiale).read_bytes(); a = ELF0 + 0x74; lungo = V.FINEAVVIO - V.AVVIO; vecchio = o[0x100640 + 0x74:][:lungo]
    if dati[ELF0:] != o[0x100640:0x100640 + N.DATI - ELF0]: sys.exit("STOP: il blocco 0 non contiene l'avvio ufficiale")
    # la correzione d'errore calcolata qui deve spiegare tutto il blocco di oggi, altrimenti non si procede
    rifai = lambda d: b"".join(extra_di(d[512 * k:512 * k + 512], extra64[16 * k:16 * k + 16]) for k in range(256))
    if rifai(dati) != extra64: sys.exit("STOP: codici del blocco 0 non riconosciuti")
    nuovo = dati[:a] + V.secondo_avvio(ufficiale) + dati[a + lungo:]
    dif = [k for k in range(N.DATI) if nuovo[k] != dati[k]]; assert len(nuovo) == N.DATI and dati[a:a + lungo] == vecchio
    lecito = lambda k: a + 0x24 <= k < a + 0x28 or a + V.SPAZIO - V.AVVIO <= k < a + V.FINESPAZIO - V.AVVIO
    assert dif and all(map(lecito, dif)); e = rifai(nuovo)
    return nuovo, b"".join(e[64 * p:64 * p + 16] for p in range(64)), e


def corpo0(esito):
    """Dopo la ricezione controllata di ripristino.py: autorizza, cancella, scrive 64 pagine, rilegge e confronta."""
    r = R.corpo(esito); piu = lambda reg, n: [*li("t0", n), ("addu", reg, "s1", "t0")]
    vieta = [*li("t0", PERMESSO), ("sw", "zero", 0, "t0")]
    def opera(op, dati, ext, n16=16):
        return [*dati, ("sw", "t1", 0x10, "sp"), *ext, ("sw", "t1", 0x14, "sp"), ("addiu", "t0", "zero", n16), ("sw", "t0", 0x18, "sp"), ("sll", "a2", "s6", 2),
                ("addu", "a0", "s0", "zero"), ("addiu", "a1", "zero", op), ("jal", N.NANDOP), ("addiu", "a3", "zero", 4)]
    pagina = [("sll", "t0", "s6", 11), ("addu", "t1", "t0", "s1")]
    ext = [*piu("t1", N.EXTRA), ("sll", "t0", "s6", 4), ("addu", "t1", "t1", "t0")]
    return [*r[:r.index("guarda")], ("addiu", "s7", "zero", 3),
            "tenta", *li("t0", PERMESSO), ("addiu", "t1", "zero", 1), ("sw", "t1", 0, "t0"), ("addu", "s6", "zero", "zero"),
            ("addu", "a0", "s0", "zero"), ("addiu", "a1", "zero", 8), ("addu", "a2", "zero", "zero"), ("sw", "zero", 0x10, "sp"), ("sw", "zero", 0x14, "sp"), ("sw", "zero", 0x18, "sp"), ("jal", N.NANDOP), ("addiu", "a3", "zero", 1),
            ("bne", "v0", "zero", "ancora"), ("nop",),
            "scrivi", *opera(5, pagina, ext), ("bne", "v0", "zero", "ancora"), ("nop",), ("addiu", "s6", "s6", 1), ("addiu", "t0", "zero", 64), ("bne", "s6", "t0", "scrivi"), ("nop",), ("addu", "s6", "zero", "zero"),
            "rileggi", *opera(4, piu("t1", R.PAG), piu("t1", R.EXT)), ("bne", "v0", "zero", "ancora"), ("nop",),
            *pagina, ("addiu", "t2", "t1", 2048), *piu("t3", R.PAG), "uguali", ("lw", "t4", 0, "t1"), ("lw", "t5", 0, "t3"), ("addiu", "t1", "t1", 4), ("bne", "t4", "t5", "diversa"), ("addiu", "t3", "t3", 4), ("bne", "t1", "t2", "uguali"), ("nop",),
            ("addiu", "s6", "s6", 1), ("addiu", "t0", "zero", 64), ("bne", "s6", "t0", "rileggi"), ("nop",), *vieta, *R.testata(), *esito(1),
            "diversa", ("addiu", "v0", "zero", 0x55), "ancora", ("addiu", "s7", "s7", -1), ("bne", "s7", "zero", "tenta"), ("nop",), ("addu", "s5", "v0", "zero"), *vieta, *R.testata(), ("sw", "s5", 20, "s1"), *esito(6),
            "piena_", "errore_", "male", *R.testata(), *esito(4), "persa", *R.testata(), *esito(5), *r[r.index("extra64"):]]


def immagine0(nome, lampo=None):
    """Come ripristino.immagine, ma la guardia lascia passare solo il blocco 0. Il comando di cancellazione separato e' tolto."""
    global PERMESSO
    R.prepara(nome); vecchio = W.BLOCCO; W.BLOCCO = 0
    try:
        PERMESSO = 0x80010000
        for _ in 1, 2: PERMESSO = W.parti(nome, corpo0)[2]["scritto"]
        d = W.immagine(nome, lampo, corpo0)
    finally: W.BLOCCO = vecchio
    return d


def installa(l, backup, c, ufficiale, vero):
    di = lambda *a: print(time.strftime("%H:%M:%S"), *a, flush=True); bersaglio = 0 if vero else W.BLOCCO
    l.testata(1); l.testata(2); b, w = l.testata(3); geo = b[0x80:0xD0]
    if not w[3] or b[0x40:0x44] != bytes.fromhex("ecf10095") or struct.unpack_from("<H", geo, 0x34)[0] != 8 or geo[0x38] != 4: sys.exit("STOP: memoria non riconosciuta, non scrivo")
    prima = W.tutto(l, c, "prima"); d, e, stato = prima[0]; x64 = l.chiedi(5, 3, 0, 0x1000, 8000); (c / "extra64-0-prima.bin").write_bytes(x64)
    if d != open(Path(backup) / "nand.bin", "rb").read(N.DATI) or e != open(Path(backup) / "extra.bin", "rb").read(0x400) or any(stato): sys.exit("STOP: blocco 0 diverso dal backup. Niente e' stato scritto")
    if b"".join(x64[64 * p:64 * p + 16] for p in range(64)) != e or l.blocco(0) != prima[0]: sys.exit("STOP: letture diverse. Niente e' stato scritto")
    nd, ne, n64 = modifica(d, x64, ufficiale); (c / "blocco0-nuovo.bin").write_bytes(nd + ne)
    di("blocco 0 uguale al backup, codici ricalcolati uguali. Byte da cambiare:", sum(p != q for p, q in zip(d, nd)))
    vuoto = (R.FF * N.DATI, R.FF * 0x400, bytes(0x100))
    if not vero and any(prima[n] != vuoto for n in (599, 600, 601)): sys.exit("STOP: il blocco 600 o un vicino non e' vuoto. Niente e' stato scritto")
    def scrivi(dd, ee, e64, nome):
        l.d.ctrl_transfer(0x40, 1, 5 << 8 | W.SCRIVI, bersaglio, None, 5000); p = R.pacco(dd, ee, bersaglio)
        for k in range(0, len(p), 0x1000): l.d.write(1, p[k:k + 0x1000], 5000)
        r = b""
        while len(r) < 256: r += bytes(l.d.read(0x81, 256 - len(r), 20000))
        r = struct.unpack("<64I", r); di(f"{nome} nel blocco {bersaglio}:", W.ESITI.get(r[3], r[3]) if r[:3] == (N.FIRMA, 5, bersaglio) else r[:4], "pagine", r[4], "valore", r[5])
        uno, due = l.blocco(bersaglio), l.blocco(bersaglio); y = l.chiedi(5, 3, bersaglio, 0x1000, 8000); ok = uno == due == (dd, ee, bytes(0x100)) and y == e64
        di("  dati uguali:", uno[0] == dd, "| due letture uguali:", uno == due, "| tutti i codici uguali:", y == e64); (c / f"riletto-{nome}.bin").write_bytes(uno[0] + y); return ok
    bene = scrivi(nd, ne, n64, "modificato")
    if vero and not bene:
        for k in range(3):
            if scrivi(d, e, x64, f"originale-{k}"): di("RIMESSO L'ORIGINALE"); break
        else: di("ATTENZIONE: BLOCCO 0 NON A POSTO. NON SPEGNERE")
        return False
    if not vero:
        ec = W.ordina(l, W.CANCELLA); di("cancellazione del 600:", W.ESITI.get(ec[0], ec[0])); bene = bene and l.blocco(600) == vuoto
    dopo = W.tutto(l, c, "dopo"); div = [n for n in range(1024) if dopo[n] != prima[n]]; di("blocchi diversi tra prima e dopo:", div)
    return bene and div == ([0] if vero else [])


if __name__ == "__main__":
    if len(sys.argv) not in (2, 5) or len(sys.argv) == 5 and sys.argv[4] not in ("--prova", "--scrivi"): sys.exit(__doc__)
    if len(sys.argv) == 2: R.immagine(sys.argv[1]); immagine0(sys.argv[1]); print("costruiti, niente USB"); sys.exit()
    vero = sys.argv[4] == "--scrivi"; dati = (immagine0 if vero else R.immagine)(sys.argv[1])
    c = Path(sys.argv[3]); c.mkdir(parents=True)
    import confronti_emergenza as ce
    ce.attesa_macchina(); print("RIUSCITO" if installa(S.carica(dati), sys.argv[2], c, sys.argv[1], vero) else "NON RIUSCITO", flush=True)
