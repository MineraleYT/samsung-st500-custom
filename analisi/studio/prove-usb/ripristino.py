#!/usr/bin/env python3
"""Prova di RIPRISTINO: copie di blocchi veri del firmware, mandate dal Mac e scritte nel solo blocco vuoto 600.

Stesso programma e stesso blocco di sicurezza di prova_scrittura.py (si scrive e si cancella solo il 600). Cambia l'origine:
i dati arrivano sul canale USB 01 con area extra e somma di controllo; se non torna, non si scrive niente. Le pagine
con area extra vuota non si scrivono, cosi' il blocco torna uguale all'originale anche dove non era mai stato scritto.

  python3 analisi/studio/prove-usb/ripristino.py UFFICIALE.elf                    (solo costruzione)
  python3 analisi/studio/prove-usb/ripristino.py UFFICIALE.elf BACKUP CARTELLA    (macchina, solo se l'utente lo chiede)
"""
import struct, sys, time
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent)]
import prova_scrittura as W
from stili_nuovi import li
N, S = W.N, W.S
LEGGI_USB, PAG, EXT = 0x80050E18, 0x20600, 0x20E00    # pagina di appoggio dopo i dati ricevuti
W.ESITI.update({4: "dati arrivati male, non scrivo", 5: "ricezione fallita"})
FF = b"\xff"


MANDA = 0                                             # indirizzo della risposta lunga, dal servizio di lettura


def corpo(esito):
    assert MANDA
    def piu(r, n): return [*li("t0", n), ("addu", r, "s1", "t0")]
    def tutte_ff(n, eti): return [("addu", "t2", "t1", "zero"), ("addiu", "t2", "t2", n), ("addiu", "t3", "zero", -1), eti, ("lw", "t0", 0, "t1"), ("nop",), ("bne", "t0", "t3", "piena_"), ("addiu", "t1", "t1", 4), ("bne", "t1", "t2", eti), ("nop",)]
    return ["vuoto",                                  # ricezione: 32 pezzi da 4096 e uno da 0x600
            "ricevi", ("sll", "t0", "s6", 12), ("addu", "a2", "s1", "t0"), ("addiu", "a3", "zero", 0x1000), ("addiu", "t0", "zero", 32), ("bne", "s6", "t0", "lungo"), ("nop",), ("addiu", "a3", "zero", 0x600),
            "lungo", ("addu", "a0", "zero", "zero"), ("addiu", "a1", "zero", 2), ("addiu", "t0", "sp", 0x20), ("sw", "t0", 0x10, "sp"), ("addiu", "t0", "zero", -1), ("jal", LEGGI_USB), ("sw", "t0", 0x14, "sp"),
            ("addiu", "t0", "zero", 1), ("bne", "v0", "t0", "persa"), ("addiu", "s6", "s6", 1), ("addiu", "t0", "zero", 33), ("bne", "s6", "t0", "ricevi"), ("nop",),
            # somma doppia su dati ed extra, e coda: firma, blocco, le due somme
            ("addu", "t1", "s1", "zero"), *piu("t2", N.STATO), ("addu", "t4", "zero", "zero"), ("addu", "t5", "zero", "zero"),
            "somma", ("lw", "t3", 0, "t1"), ("addiu", "t1", "t1", 4), ("addu", "t4", "t4", "t3"), ("bne", "t1", "t2", "somma"), ("addu", "t5", "t5", "t4"),
            ("addu", "s6", "zero", "zero"), *piu("t1", N.CODA), *li("t3", N.FIRMA), ("lw", "t2", 0, "t1"), ("nop",), ("bne", "t2", "t3", "male"), ("lw", "t2", 4, "t1"), ("nop",), ("bne", "t2", "s2", "male"),
            ("lw", "t2", 8, "t1"), ("nop",), ("bne", "t2", "t4", "male"), ("lw", "t2", 12, "t1"), ("nop",), ("bne", "t2", "t5", "male"), ("nop",),
            # il blocco deve essere vuoto
            "guarda", ("sll", "t0", "s6", 2), *li("a2", W.BLOCCO << 8), ("addu", "a2", "a2", "t0"), *piu("t1", PAG), ("sw", "t1", 0x10, "sp"), *piu("t1", EXT), ("sw", "t1", 0x14, "sp"), ("addiu", "t0", "zero", 16), ("sw", "t0", 0x18, "sp"),
            ("addu", "a0", "s0", "zero"), ("addiu", "a1", "zero", 4), ("jal", N.NANDOP), ("addiu", "a3", "zero", 4), ("bne", "v0", "zero", "errore_"), ("nop",),
            *piu("t1", PAG), *tutte_ff(2048, "f1"), *piu("t1", EXT), *tutte_ff(16, "f2"), ("addiu", "s6", "s6", 1), ("addiu", "t0", "zero", 64), ("bne", "s6", "t0", "guarda"), ("nop",), ("addu", "s6", "zero", "zero"),
            # scrittura, saltando le pagine mai scritte
            "scrivi", *piu("t1", N.EXTRA), ("sll", "t0", "s6", 4), ("addu", "t1", "t1", "t0"), ("addiu", "t2", "t1", 16), ("addiu", "t3", "zero", -1), ("addu", "t4", "t1", "zero"),
            "e1", ("lw", "t0", 0, "t4"), ("nop",), ("bne", "t0", "t3", "serve"), ("addiu", "t4", "t4", 4), ("bne", "t4", "t2", "e1"), ("nop",), ("beq", "zero", "zero", "prossima"), ("nop",),
            "serve", ("sw", "t1", 0x14, "sp"), ("sll", "t0", "s6", 11), ("addu", "t0", "t0", "s1"), ("sw", "t0", 0x10, "sp"), ("addiu", "t0", "zero", 16), ("sw", "t0", 0x18, "sp"),
            ("sll", "t0", "s6", 2), *li("a2", W.BLOCCO << 8), ("addu", "a2", "a2", "t0"), ("addu", "a0", "s0", "zero"), ("addiu", "a1", "zero", 5), ("jal", N.NANDOP), ("addiu", "a3", "zero", 4), ("bne", "v0", "zero", "errore_"), ("nop",),
            "prossima", ("addiu", "s6", "s6", 1), ("addiu", "t0", "zero", 64), ("bne", "s6", "t0", "scrivi"), ("nop",), *testata(), *esito(1),
            "piena_", *testata(), *esito(2), "errore_", *testata(), ("sw", "v0", 20, "s1"), *esito(3), "male", *testata(), *esito(4), "persa", *testata(), *esito(5),
            # sola lettura: tutti i 64 byte extra di ogni pagina del blocco richiesto
            "extra64", ("beq", "s0", "zero", "no"), ("addu", "s6", "zero", "zero"),
            "x1", ("sll", "a2", "s2", 8), ("sll", "t0", "s6", 2), ("addu", "a2", "a2", "t0"), ("addiu", "t0", "s1", 0x2000), ("sw", "t0", 0x10, "sp"), ("sll", "t0", "s6", 6), ("addu", "t0", "t0", "s1"), ("sw", "t0", 0x14, "sp"),
            ("addiu", "t0", "zero", 64), ("sw", "t0", 0x18, "sp"), ("addu", "a0", "s0", "zero"), ("addiu", "a1", "zero", 4), ("jal", N.NANDOP), ("addiu", "a3", "zero", 4),
            ("addiu", "s6", "s6", 1), ("addiu", "t0", "zero", 64), ("bne", "s6", "t0", "x1"), ("nop",), ("j", MANDA), ("addiu", "s5", "zero", 0x1000)]


def testata():                                        # i dati ricevuti hanno coperto la testata della risposta
    return [*li("t0", N.FIRMA), ("sw", "t0", 0, "s1"), ("sw", "s4", 4, "s1"), ("sw", "s2", 8, "s1"), ("sw", "zero", 20, "s1")]


def prepara(nome):
    global MANDA
    MANDA = N.servizio(struct.unpack_from("<2I", open(nome, "rb").read(), N.P.POS + N.EX - N.P.BASE))[1]["manda"]


def immagine(nome, lampo=None): prepara(nome); return W.immagine(nome, lampo, corpo)


def pacco(dati, extra, blocco=W.BLOCCO):
    assert len(dati) == N.DATI and len(extra) == 0x400
    a = b = 0
    for w in struct.unpack("<33024I", dati + extra): a = a + w & 0xFFFFFFFF; b = b + a & 0xFFFFFFFF
    return dati + extra + bytes(0x100) + struct.pack("<4I", N.FIRMA, blocco, a, b) + bytes(0xF0)


def manda(l, p):
    l.d.ctrl_transfer(0x40, 1, 5 << 8 | W.SCRIVI, W.BLOCCO, None, 5000)
    for k in range(0, len(p), 0x1000): l.d.write(1, p[k:k + 0x1000], 5000)
    b = b""
    while len(b) < 256: b += bytes(l.d.read(0x81, 256 - len(b), 15000))
    w = struct.unpack("<64I", b)
    if w[:3] != (N.FIRMA, 5, W.BLOCCO): sys.exit("STOP: risposta inattesa")
    return w[3], w[4], w[5]


def prova(l, backup, c, blocchi):
    di = lambda *a: print(time.strftime("%H:%M:%S"), *a, flush=True)
    l.testata(1); l.testata(2); b, w = l.testata(3); geo = b[0x80:0xD0]
    if not w[3] or b[0x40:0x44] != bytes.fromhex("ecf10095") or struct.unpack_from("<H", geo, 0x34)[0] != 8 or geo[0x38] != 4: sys.exit("STOP: memoria non riconosciuta, non scrivo")
    prima = W.tutto(l, c, "prima"); vuoto = (FF * N.DATI, FF * 0x400, bytes(0x100)); bene = True
    dati, extra = (open(Path(backup) / f, "rb") for f in ("nand.bin", "extra.bin"))
    if any(prima[n] != vuoto for n in (W.BLOCCO - 1, W.BLOCCO, W.BLOCCO + 1)): sys.exit("STOP: il blocco 600 o un vicino non e' vuoto. Niente e' stato scritto")
    for n in blocchi:
        dati.seek(n * N.DATI); extra.seek(n * 0x400); d, e = dati.read(N.DATI), extra.read(0x400)
        if (d, e) != prima[n][:2]: sys.exit(f"STOP: il blocco {n} non e' piu' uguale al backup")
        intera = l.chiedi(5, 3, n, 0x1000, 8000)
        if b"".join(intera[64 * p:64 * p + 16] for p in range(64)) != e: sys.exit(f"STOP: area extra del blocco {n} letta male, non scrivo")
        es = manda(l, pacco(d, e)); di(f"copia del blocco {n} nel 600:", W.ESITI.get(es[0], es[0]), "pagine", es[1], "valore", es[2])
        uno, due = l.blocco(W.BLOCCO), l.blocco(W.BLOCCO); giusto = es[0] == 1 and uno == due == (d, e, bytes(0x100))
        di("  dati uguali:", uno[0] == d, "| area extra uguale:", uno[1] == e, "| due letture uguali:", uno == due)
        copia = l.chiedi(5, 3, W.BLOCCO, 0x1000, 8000); giusto = giusto and copia == intera; (c / f"extra64-{n}.bin").write_bytes(intera + copia)
        di("  tutti i 64 byte extra uguali:", copia == intera)
        (c / f"copia-{n}.bin").write_bytes(b"".join(uno)); pulito = uno == vuoto
        if es[0] in (1, 3) and not pulito:
            ec = W.ordina(l, W.CANCELLA); pulito = l.blocco(W.BLOCCO) == vuoto; di("  cancellazione:", W.ESITI.get(ec[0], ec[0]), "| di nuovo vuoto:", pulito)
        bene = bene and giusto and pulito
        if not (giusto and pulito): break
    dopo = W.tutto(l, c, "dopo"); div = [n for n in range(1024) if dopo[n] != prima[n]]
    di("blocchi diversi tra prima e dopo:", div)
    return bene and not div


if __name__ == "__main__":
    if len(sys.argv) not in (2, 4): sys.exit(__doc__)
    dati = immagine(sys.argv[1])
    if len(sys.argv) == 2: print("costruito, niente USB"); sys.exit()
    if (Path(sys.argv[2]) / "nand.bin").stat().st_size != 1024 * N.DATI: sys.exit("STOP: backup mancante")
    c = Path(sys.argv[3]); c.mkdir(parents=True)
    import confronti_emergenza as ce
    ce.attesa_macchina(); print("PROVA RIUSCITA" if prova(S.carica(dati), sys.argv[2], c, (20, 46)) else "PROVA NON RIUSCITA", flush=True)
