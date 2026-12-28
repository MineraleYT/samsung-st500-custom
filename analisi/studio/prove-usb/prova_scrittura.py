#!/usr/bin/env python3
"""Prima prova di SCRITTURA nella memoria interna: un solo blocco vuoto, il 600, scritto, riletto e cancellato.

Parte da leggi_nand.py. Protezioni dentro il programma inviato, davanti a FcuNandOperationEx:
  - lettura come prima (2, 4, 6);
  - 5 (scrivi) solo nel blocco 600, una pagina intera per volta, e solo con la geometria attesa;
  - 8 (cancella) solo il blocco 600 e solo dopo una scrittura fatta in questa stessa accensione;
  - ogni altra operazione torna errore.
Prima di scrivere, il programma controlla da solo che tutte le 64 pagine del blocco siano vuote, area extra compresa.

  python3 analisi/studio/prove-usb/prova_scrittura.py UFFICIALE.elf                    (solo costruzione)
  python3 analisi/studio/prove-usb/prova_scrittura.py UFFICIALE.elf BACKUP CARTELLA    (macchina, solo se l'utente lo chiede)

CARTELLA (nuova) riceve la lettura completa di prima e quella di dopo: dati privati.
"""
import struct, sys, time
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parents[3] / "local-research/.deps")]
import leggi_nand as N, prova_salto as S
from stili_nuovi import asm, li
P, LED = N.P, N.LED
CODICE, BLOCCO, SEME, PASSO = 0x8001AC00, 600, 0x53543530, 0x9E3779B9
SCRIVI, CANCELLA = 1, 2
ESITI = {1: "riuscito", 2: "blocco non vuoto, non scrivo", 3: "errore della memoria", 9: "richiesta rifiutata"}


def motivo():
    """I 128 KB scritti: ogni parola e' diversa."""
    return struct.pack("<32768I", *((SEME + k * PASSO) & 0xFFFFFFFF for k in range(32768)))


def programma(rispondi, passa, corpo=None):         # corpo: sostituisce la parte che scrive (ripristino.py)
    esito = lambda n: [("addiu", "t0", "zero", n), ("sw", "t0", 12, "s1"), ("sw", "s6", 16, "s1"), ("j", rispondi), ("nop",)]
    def opera(op):                                    # pagina s6 del blocco 600: dati a s1+0x1000, extra a s1+0x2000
        return [("sll", "t0", "s6", 2), *li("a2", BLOCCO << 8), ("addu", "a2", "a2", "t0"), ("addiu", "t0", "s1", 0x1000), ("sw", "t0", 0x10, "sp"), ("addiu", "t0", "s1", 0x2000), ("sw", "t0", 0x14, "sp"),
                ("addiu", "t0", "zero", 16), ("sw", "t0", 0x18, "sp"), ("addu", "a0", "s0", "zero"), ("addiu", "a1", "zero", op), ("jal", N.NANDOP), ("addiu", "a3", "zero", 4)]
    def tutte_ff(da, n, eti):
        return [("addiu", "t1", "s1", da), ("addiu", "t2", "s1", da + n), ("addiu", "t3", "zero", -1), eti, ("lw", "t0", 0, "t1"), ("nop",), ("bne", "t0", "t3", "piena"), ("addiu", "t1", "t1", 4), ("bne", "t1", "t2", eti), ("nop",)]
    r = ["comando", ("addu", "s6", "zero", "zero"), ("beq", "s0", "zero", "no"), ("addiu", "t0", "zero", BLOCCO), ("bne", "s2", "t0", "no"), ("addiu", "t0", "zero", SCRIVI), ("beq", "s3", "t0", "vuoto"),
         ("addiu", "t0", "zero", CANCELLA), ("beq", "s3", "t0", "cancella"), ("nop",), "no", *esito(9),
         "vuoto", *opera(4), ("sw", "v0", 20, "s1"), ("bne", "v0", "zero", "errore"), ("nop",), *tutte_ff(0x1000, 2048, "v1_"), *tutte_ff(0x2000, 16, "v2_"),
         ("addiu", "s6", "s6", 1), ("addiu", "t0", "zero", 64), ("bne", "s6", "t0", "vuoto"), ("nop",), ("addu", "s6", "zero", "zero"), *li("s7", SEME),
         "scrivi", ("addiu", "t1", "s1", 0x1000), ("addiu", "t2", "s1", 0x1800), *li("t3", PASSO), "riempi", ("sw", "s7", 0, "t1"), ("addiu", "t1", "t1", 4), ("bne", "t1", "t2", "riempi"), ("addu", "s7", "s7", "t3"),
         ("addiu", "t0", "zero", -1), *[("sw", "t0", 0x2000 + 4 * k, "s1") for k in range(4)],
         *opera(5), ("sw", "v0", 20, "s1"), ("bne", "v0", "zero", "errore"), ("nop",), ("addiu", "s6", "s6", 1), ("addiu", "t0", "zero", 64), ("bne", "s6", "t0", "scrivi"), ("nop",), *esito(1),
         "cancella", ("addu", "a0", "s0", "zero"), ("addiu", "a1", "zero", 8), ("addiu", "a2", "zero", BLOCCO), ("sw", "zero", 0x10, "sp"), ("sw", "zero", 0x14, "sp"), ("sw", "zero", 0x18, "sp"), ("jal", N.NANDOP), ("addiu", "a3", "zero", 1),
         ("sw", "v0", 20, "s1"), ("bne", "v0", "zero", "errore"), ("nop",), *esito(1),
         "piena", *esito(2), "errore", *esito(3),
         # seconda parte del blocco di sicurezza. a1 = memoria, a2 = operazione, a3 = settore o blocco, sp+0x10 = quanti
         "guardia2", ("lhu", "t0", 0xF38, "a1"), ("addiu", "t1", "zero", 8), ("bne", "t0", "t1", "rifiuta"), ("lw", "t0", 0xF3C, "a1"), ("andi", "t0", "t0", 0xFF), ("addiu", "t1", "zero", 4), ("bne", "t0", "t1", "rifiuta"),
         ("lw", "t2", 0x10, "sp"), ("addiu", "t0", "zero", 5), ("beq", "a2", "t0", "g5"), ("addiu", "t0", "zero", 8), ("bne", "a2", "t0", "rifiuta"), ("addiu", "t0", "zero", BLOCCO), ("bne", "a3", "t0", "rifiuta"),
         ("addiu", "t0", "zero", 1), ("bne", "t2", "t0", "rifiuta"), ("nop",), ("w", 0), ("w", 0), ("lw", "t1", 0, "t3"), ("nop",), ("bne", "t1", "t0", "rifiuta"), ("nop",), ("j", passa), ("nop",),
         "g5", ("w", 2 | 7 << 16 | 8 << 11 | 8 << 6), ("addiu", "t1", "zero", BLOCCO), ("bne", "t0", "t1", "rifiuta"), ("andi", "t0", "a3", 3), ("bne", "t0", "zero", "rifiuta"), ("addiu", "t1", "zero", 4), ("bne", "t2", "t1", "rifiuta"), ("addiu", "t0", "zero", 1),
         ("w", 0), ("w", 0), ("sw", "t0", 0, "t3"), ("j", passa), ("nop",),
         "rifiuta", ("jr", "ra"), ("addiu", "v0", "zero", 1),
         "scritto", ("w", 0)]
    if corpo: r[r.index("vuoto"):r.index("cancella")] = corpo(esito); r[1:1] = [("addiu", "t0", "zero", 3), ("beq", "s3", "t0", "extra64"), ("nop",)]
    ws, e = asm(CODICE, r)                            # l'indirizzo di "scritto" si conosce solo ora: riempie le due coppie vuote
    q = li("t3", e["scritto"]); vuote = [k for k, x in enumerate(z for z in r if not isinstance(z, str)) if x == ("w", 0)][:4]
    for k, x in zip(vuote, asm(0, q + q)[0]): ws[k] = x
    return ws, e


def parti(nome, corpo=None):
    orig = open(nome, "rb").read()[:0x100000]
    ws0, e0 = N.servizio(struct.unpack_from("<2I", orig, P.POS + N.EX - P.BASE)); assert N.SERVIZIO + 4 * len(ws0) <= CODICE
    ws, e = programma(e0["rispondi"], e0["passa"], corpo); assert CODICE + 4 * len(ws) <= LED.FINE2
    return e0, ws, e


def immagine(nome, lampo=None, corpo=None):
    d = bytearray(N.immagine(nome, lampo)); p = lambda a: P.POS + a - P.BASE; e0, ws, e = parti(nome, corpo)
    j = lambda a: 2 << 26 | a >> 2 & 0x3FFFFFF
    struct.pack_into(f"<{len(ws)}I", d, p(CODICE), *ws)
    struct.pack_into("<2I", d, p(e0["c5"]), j(e["comando"]), 0)
    assert struct.unpack_from("<2I", d, p(e0["passa"] - 8)) == (0x03E00008, 0x24020001)
    struct.pack_into("<2I", d, p(e0["passa"] - 8), j(e["guardia2"]), 0)
    return bytes(d)


def ordina(l, sub, blocco=BLOCCO):
    w = struct.unpack("<64I", l.chiedi(5, sub, blocco, 256, 15000))
    if w[:3] != (N.FIRMA, 5, blocco): sys.exit("STOP: risposta inattesa")
    return w[3], w[4], w[5]                           # esito, pagina, valore della memoria


def tutto(l, c, nome):
    with open(c / f"{nome}.bin", "xb") as f, open(c / f"{nome}-extra.bin", "xb") as g:
        r = []
        for n in range(1024):
            x = l.blocco(n); f.write(x[0]); g.write(x[1]); r.append(x)
            if n % 256 == 255: print(time.strftime("%H:%M:%S"), f"lettura '{nome}': {n + 1}/1024", flush=True)
    return r


def prova(l, backup, c):
    di = lambda *a: print(time.strftime("%H:%M:%S"), *a, flush=True)
    l.testata(1); l.testata(2); b, w = l.testata(3); geo = b[0x80:0xD0]
    if not w[3] or b[0x40:0x44] != bytes.fromhex("ecf10095") or struct.unpack_from("<H", geo, 0x34)[0] != 8 or geo[0x38] != 4: sys.exit("STOP: memoria non riconosciuta, non scrivo")
    prima = tutto(l, c, "prima")
    vecchio = open(Path(backup) / "nand.bin", "rb").read()
    di("blocchi cambiati rispetto al backup (uso normale):", [n for n in range(1024) if prima[n][0] != vecchio[n * N.DATI:(n + 1) * N.DATI]])
    vuoto = (b"\xff" * N.DATI, b"\xff" * 0x400, bytes(0x100))
    if any(prima[n] != vuoto for n in (BLOCCO - 1, BLOCCO, BLOCCO + 1)): sys.exit("STOP: il blocco 600 o un vicino non e' vuoto. Niente e' stato scritto")
    di("blocco 600 e vicini vuoti: scrivo")
    es = ordina(l, SCRIVI); di("scrittura:", ESITI.get(es[0], es[0]), "pagine", es[1], "valore", es[2])
    uno, due = l.blocco(BLOCCO), l.blocco(BLOCCO)
    giusto = es[0] == 1 and uno[0] == motivo() and not any(uno[2]) and uno == due
    di("riletto due volte, identico a quanto scritto:", giusto); (c / "blocco600-scritto.bin").write_bytes(b"".join(uno))
    pulito = False
    if es[0] in (1, 3):
        ec = ordina(l, CANCELLA); di("cancellazione:", ESITI.get(ec[0], ec[0]), "valore", ec[2])
        pulito = l.blocco(BLOCCO) == vuoto; di("blocco di nuovo vuoto:", pulito)
    dopo = tutto(l, c, "dopo"); div = [n for n in range(1024) if dopo[n] != prima[n]]
    di("blocchi diversi tra prima e dopo:", div)
    return giusto and pulito and not div


if __name__ == "__main__":
    if len(sys.argv) not in (2, 4): sys.exit(__doc__)
    dati = immagine(sys.argv[1])
    if len(sys.argv) == 2: print("costruito, niente USB"); sys.exit()
    if (Path(sys.argv[2]) / "nand.bin").stat().st_size != 1024 * N.DATI: sys.exit("STOP: backup mancante")
    c = Path(sys.argv[3]); c.mkdir(parents=True)
    import confronti_emergenza as ce
    ce.attesa_macchina(); print("PROVA RIUSCITA" if prova(S.carica(dati), sys.argv[2], c) else "PROVA NON RIUSCITA", flush=True)
