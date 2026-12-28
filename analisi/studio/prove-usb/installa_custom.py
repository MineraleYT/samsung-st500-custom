#!/usr/bin/env python3
"""Installa o toglie il firmware custom scrivendo solo i blocchi che cambiano. Non tocca il blocco 0 (tasto di emergenza).

  python3 analisi/studio/prove-usb/installa_custom.py BASE CUSTOM.bin BACKUP                         (solo costruzione)
  python3 analisi/studio/prove-usb/installa_custom.py BASE CUSTOM.bin BACKUP CARTELLA --installa     PERMANENTE
  python3 analisi/studio/prove-usb/installa_custom.py BASE CUSTOM.bin BACKUP CARTELLA --togli        rimette BASE

BASE e' il firmware che c'e' ora nella macchina: l'ufficiale, oppure il custom installato prima.
A lavoro riuscito e verificato la macchina si spegne da sola (stessa sequenza di Samsung), senza togliere la batteria.

La macchina si collega in due modi: accesa normalmente con il controllo USB, oppure da spenta con scatto + Play (emergenza).
Prima di scrivere --installa vuole due cose, altrimenti si ferma senza toccare nulla:
  1. BASE e CUSTOM sono immagini conosciute (BUONE): ufficiale o versioni gia' installate e avviate su una macchina vera;
  2. il blocco 0 della macchina contiene il tasto di emergenza (installa_avvio.py), l'unica via di ritorno conosciuta.
--togli non si ferma mai per questi controlli, avvisa soltanto: serve a recuperare.

BACKUP: lettura completa (nand, prima o dopo: vale la prima che contiene BASE); serve a sapere dove sta ogni blocco del file.
Protezione nella macchina: si cancella e si scrive solo il blocco appena ricevuto con somma giusta, e solo se e' nell'elenco.
"""
import hashlib, struct, sys, time
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent)]
import installa_avvio as I
from stili_nuovi import asm, li
R, W, N, S = I.R, I.W, I.N, I.S
P, LED, FF, INIZIO = N.P, N.LED, b"\xff", 0x100040


# SHA-256 delle sole immagini avviate davvero su una ST500. Una versione nuova si aggiunge qui solo dopo la prova in RAM e i collaudi.
UFFICIALE = "eef1a0a163b809ef48b49cba707983f457f58094e354bd347c7d3cf00e2a0c69"
BUONE = {UFFICIALE: "ufficiale 1008241",
         "52ba04708c919043c0b7c5a8c8d622bcd75d92be1866489edc1c7aac8e18bf9d": "0.3",
         "78385565be4d905eec2b02506390f3595cbc2bf5a23755f2068d8761f808fe8d": "0.4",
         "6577d716aaa658fc5892d7eee97719585e110fde126584a548cb4322f07b4d7f": "0.5",
         "b3afefcea78256dd5fb2f4c3a874d95ff07149d9ad7017127f4ca8b866645bd5": "0.6",
         "18833a72181d2ca8e647a7ac0d912e2602b0f61fe9737355783aa97edda5c4d3": "0.7",
         "f8efdbd52c71c7a6904f24cdd4fa2eea9395d61285246b1162135481c0929a71": "1.0 (prima 0.8)"}
CATTIVE = {"9a07d3906f73a27ca4aadf6bbb798eff9a46784106e2c82f98337c7a8953c883": "0.1, BLOCCA L'AVVIO",
           "e696a1407217109bac8ff7358fb286f645bb91f21a46845be1bc3c33ce13aac7": "0.2, BLOCCA L'AVVIO",
           "57aaee934e8ca1ff928b2357781e2c5b792d5ad93fcfde4ad19ce6b23420048b": "manuale, mai installata"}


def controlla_immagini(base, custom, installa):
    """Le immagini devono essere conosciute. Con --togli avvisa e basta."""
    male = []
    for ruolo, f in ("BASE", base), ("CUSTOM", custom):
        h = hashlib.sha256(Path(f).read_bytes()).hexdigest(); print(f"{ruolo}: {BUONE.get(h) or CATTIVE.get(h) or 'SCONOSCIUTA, sha256 ' + h}")
        if h not in BUONE: male.append(ruolo)
    if installa and hashlib.sha256(Path(custom).read_bytes()).hexdigest() == UFFICIALE: sys.exit("STOP: per rimettere l'ufficiale si usa --togli")
    if male and installa: sys.exit(f"STOP: {' e '.join(male)} fuori dall'elenco delle immagini provate. Niente e' stato scritto")
    if male: print("avviso:", " e ".join(male), "fuori dall'elenco delle immagini provate")


def tasto(l, base):
    """None se il blocco 0 contiene il tasto di emergenza, intero e con i codici giusti; altrimenti il motivo."""
    uno, due = l.blocco(0), l.blocco(0); x = l.chiedi(5, 3, 0, 0x1000, 8000); d, e, stato = uno
    if uno != due: return "due letture del blocco 0 diverse"
    o = Path(base).read_bytes()[INIZIO:INIZIO + N.DATI]; a = I.ELF0 + 0x74; s = I.V.secondo_avvio(base)
    if d[I.ELF0:] == o[I.ELF0:]: return "il blocco 0 e' quello di Samsung: il tasto di emergenza non c'e'"
    if d[I.ELF0:] != o[I.ELF0:a] + s + o[a + len(s):]: return "il blocco 0 non e' quello previsto"
    if any(stato) or sedici(x) != e or b"".join(I.extra_di(d[512 * k:512 * k + 512], x[16 * k:16 * k + 16]) for k in range(256)) != x: return "codici di correzione del blocco 0 non a posto"


def piano(ufficiale, custom, backup):
    """{blocco NAND: (originale, nuovo, extra 16 per pagina originale)}; ogni blocco del file deve stare in un solo posto."""
    u, c = Path(ufficiale).read_bytes(), Path(custom).read_bytes(); b = Path(backup); assert len(u) == len(c) and u[:INIZIO + N.DATI] == c[:INIZIO + N.DATI]
    for nome in (("nand", "extra"), ("prima", "prima-extra"), ("dopo", "dopo-extra")):
        if (b / f"{nome[0]}.bin").exists():
            r = cerca(u, c, *((b / f"{k}.bin").read_bytes() for k in nome))
            if r: return r
    sys.exit("STOP: nessuna lettura del BACKUP contiene BASE")


def cerca(u, c, n, x):
    r = {}; assert len(n) == 1024 * N.DATI
    for k in range(1, (len(u) - INIZIO) // N.DATI):
        a, d = (f[INIZIO + k * N.DATI:INIZIO + (k + 1) * N.DATI] for f in (u, c))
        if a == d: continue
        posti = [q for q in range(1024) if n[q * N.DATI:(q + 1) * N.DATI] == a]
        if len(posti) != 1 or posti[0] - k not in (0, 1): return None
        r[posti[0]] = (a, d, x[posti[0] * 0x400:(posti[0] + 1) * 0x400])
    assert r and 0 not in r and u[INIZIO + len(r):] and sum(p != q for p, q in zip(u, c)) == sum(p != q for a, d, _ in r.values() for p, q in zip(a, d))
    return r


def extra(dati, vecchia):
    """64 byte per pagina: segni del blocco (uguali nei quattro settori) e codici ricalcolati."""
    return b"".join(I.extra_di(dati[512 * k:512 * k + 512], vecchia[16 * (k // 4):16 * (k // 4) + 16]) for k in range(256))
sedici = lambda e64: b"".join(e64[64 * p:64 * p + 16] for p in range(64))


SPEGNI, CONFERMA = 7, 0xFF
def spegnimento():
    """RtcPowerOff (80032CF8) e PowerOff (8000FAD0) di Samsung, stesse scritture nello stesso ordine. Non tocca la NAND."""
    s = lambda a, v: ("sw", "t0" if v else "zero", a - 0x8000, "t8"); giro = [s(0x5100, 0), s(0x5100, 1), s(0x5100, 0)]
    return [("w", 0x41606000), ("nop",), *li("t8", 0xB0008000), ("addiu", "t0", "zero", 1),        # di: niente interruzioni
            s(0x6020, 0), s(0x6040, 0), *[s(0x6020, 0), s(0x6020, 1)] * 4, s(0x6004, 0), s(0x5004, 0), s(0x5008, 1), s(0x5010, 0),
            ("addiu", "t1", "zero", 128), "sp1", ("addiu", "t1", "t1", -1), ("bne", "t1", "zero", "sp1"), ("nop",),
            s(0x5008, 0), s(0x5800, 1), s(0x5200, 0), *giro, *[s(0x5200, 0), s(0x5100, 1), s(0x5100, 0)] * 3, s(0x8010, 1),
            "sp2", s(0x6004, 0), s(0x5004, 0), s(0x5008, 0), ("beq", "zero", "zero", "sp2"), s(0x5010, 0)]


def programma(rispondi, passa, elenco, dove):
    esito = lambda n: [("addiu", "t0", "zero", n), ("sw", "t0", 12, "s1"), ("sw", "s6", 16, "s1"), ("j", rispondi), ("nop",)]
    r = R.corpo(esito); piu = lambda reg, n: [*li("t0", n), ("addu", reg, "s1", "t0")]; perm = lambda reg: li("t0", dove["permesso"]) + [("sw", reg, 0, "t0")]
    def opera(op, dati, ext):
        return [*dati, ("sw", "t1", 0x10, "sp"), *ext, ("sw", "t1", 0x14, "sp"), ("addiu", "t0", "zero", 16), ("sw", "t0", 0x18, "sp"), ("sll", "t0", "s6", 2), ("sll", "a2", "s2", 8), ("addu", "a2", "a2", "t0"),
                ("addu", "a0", "s0", "zero"), ("addiu", "a1", "zero", op), ("jal", N.NANDOP), ("addiu", "a3", "zero", 4)]
    pagina = [("sll", "t0", "s6", 11), ("addu", "t1", "t0", "s1")]; ext = [*piu("t1", N.EXTRA), ("sll", "t0", "s6", 4), ("addu", "t1", "t1", "t0")]
    r = ["comando", ("addu", "s6", "zero", "zero"), ("addiu", "t0", "zero", SPEGNI), ("bne", "s3", "t0", "altro"), ("addiu", "t0", "zero", CONFERMA), ("bne", "s2", "t0", "no"), ("nop",), *spegnimento(), "altro", ("beq", "s0", "zero", "no"), ("addiu", "t0", "zero", 3), ("beq", "s3", "t0", "extra64"), ("addiu", "t0", "zero", W.SCRIVI), ("bne", "s3", "t0", "no"), ("nop",), *li("t1", dove["elenco"]),
         "cerca", ("lw", "t0", 0, "t1"), ("nop",), ("beq", "t0", "zero", "no"), ("nop",), ("bne", "t0", "s2", "cerca"), ("addiu", "t1", "t1", 4), ("beq", "zero", "zero", "vuoto"), ("nop",), "no", *esito(9),
         *r[:r.index("guarda")], ("addiu", "s7", "zero", 3),
         "tenta", ("addiu", "t1", "s2", 0), *perm("t1"), ("addu", "s6", "zero", "zero"), ("addu", "a0", "s0", "zero"), ("addiu", "a1", "zero", 8), ("addu", "a2", "s2", "zero"), ("sw", "zero", 0x10, "sp"), ("sw", "zero", 0x14, "sp"), ("sw", "zero", 0x18, "sp"), ("jal", N.NANDOP), ("addiu", "a3", "zero", 1),
         ("bne", "v0", "zero", "ancora"), ("nop",),
         "scrivi", *opera(5, pagina, ext), ("bne", "v0", "zero", "ancora"), ("nop",), ("addiu", "s6", "s6", 1), ("addiu", "t0", "zero", 64), ("bne", "s6", "t0", "scrivi"), ("nop",), ("addu", "s6", "zero", "zero"),
         "rileggi", *opera(4, piu("t1", R.PAG), piu("t1", R.EXT)), ("bne", "v0", "zero", "ancora"), ("nop",),
         *pagina, ("addiu", "t2", "t1", 2048), *piu("t3", R.PAG), "uguali", ("lw", "t4", 0, "t1"), ("lw", "t5", 0, "t3"), ("addiu", "t1", "t1", 4), ("bne", "t4", "t5", "diversa"), ("addiu", "t3", "t3", 4), ("bne", "t1", "t2", "uguali"), ("nop",),
         ("addiu", "s6", "s6", 1), ("addiu", "t0", "zero", 64), ("bne", "s6", "t0", "rileggi"), ("nop",), *perm("zero"), *R.testata(), *esito(1),
         "diversa", ("addiu", "v0", "zero", 0x55), "ancora", ("addiu", "s7", "s7", -1), ("bne", "s7", "zero", "tenta"), ("nop",), ("addu", "s5", "v0", "zero"), *perm("zero"), *R.testata(), ("sw", "s5", 20, "s1"), *esito(6),
         "piena_", "errore_", "male", *R.testata(), *esito(4), "persa", *R.testata(), *esito(5), *r[r.index("extra64"):],
         # davanti a FcuNandOperationEx: a1 = memoria, a2 = operazione, a3 = settore o blocco, sp+0x10 = quanti. "permesso" = blocco autorizzato, 0 = nessuno
         "guardia2", ("lhu", "t0", 0xF38, "a1"), ("addiu", "t1", "zero", 8), ("bne", "t0", "t1", "rifiuta"), ("lw", "t0", 0xF3C, "a1"), ("andi", "t0", "t0", 0xFF), ("addiu", "t1", "zero", 4), ("bne", "t0", "t1", "rifiuta"),
         *li("t3", dove["permesso"]), ("lw", "t1", 0, "t3"), ("nop",), ("beq", "t1", "zero", "rifiuta"), ("lw", "t2", 0x10, "sp"), ("addiu", "t0", "zero", 5), ("beq", "a2", "t0", "g5"), ("addiu", "t0", "zero", 8), ("bne", "a2", "t0", "rifiuta"), ("nop",),
         ("bne", "a3", "t1", "rifiuta"), ("addiu", "t0", "zero", 1), ("bne", "t2", "t0", "rifiuta"), ("nop",), ("j", passa), ("nop",),
         "g5", ("w", 2 | 7 << 16 | 8 << 11 | 8 << 6), ("bne", "t0", "t1", "rifiuta"), ("andi", "t0", "a3", 3), ("bne", "t0", "zero", "rifiuta"), ("addiu", "t1", "zero", 4), ("bne", "t2", "t1", "rifiuta"), ("nop",), ("j", passa), ("nop",),
         "rifiuta", ("jr", "ra"), ("addiu", "v0", "zero", 1), "permesso", ("w", 0), "elenco", *[("w", k) for k in elenco], ("w", 0)]
    return asm(W.CODICE, r)


def parti(nome, elenco):
    assert 0 not in elenco and all(0 < k < 1024 for k in elenco); R.prepara(nome); e0 = N.servizio(struct.unpack_from("<2I", open(nome, "rb").read(), P.POS + N.EX - P.BASE))[1]; e = {"permesso": 0, "elenco": 0}
    for _ in 1, 2: ws, e = programma(e0["rispondi"], e0["passa"], sorted(elenco), e)
    assert W.CODICE + 4 * len(ws) <= LED.FINE2, len(ws); return e0, ws, e


def immagine(nome, elenco, lampo=None):
    d = bytearray(N.immagine(nome, lampo)); p = lambda a: P.POS + a - P.BASE; e0, ws, e = parti(nome, elenco); j = lambda a: 2 << 26 | a >> 2 & 0x3FFFFFF
    struct.pack_into(f"<{len(ws)}I", d, p(W.CODICE), *ws); struct.pack_into("<2I", d, p(e0["c5"]), j(e["comando"]), 0)
    assert struct.unpack_from("<2I", d, p(e0["passa"] - 8)) == (0x03E00008, 0x24020001); struct.pack_into("<2I", d, p(e0["passa"] - 8), j(e["guardia2"]), 0)
    return bytes(d)


def attesa():
    """Emergenza gia' raggiunta con i tasti, oppure firmware acceso con il controllo USB: in tal caso la chiede come le altre prove."""
    import usb.core, confronti_emergenza as ce
    print("aspetto la macchina", flush=True); t = time.time()
    while time.time() - t < 3000:
        d = usb.core.find(idVendor=0x595, idProduct=0x6161)
        if d is not None and d.bcdUSB == 0x110: print("in emergenza con i tasti", flush=True); time.sleep(1.5); return
        if usb.core.find(idVendor=0x1FAB, idProduct=0x4343) is not None: return ce.attesa_macchina()
        time.sleep(.1)
    sys.exit("STOP: macchina non comparsa")


def spegni(l):
    """Solo a lavoro finito e riletto. Se non funziona la macchina resta nera: si toglie la batteria, come prima."""
    import usb.core
    l.d.ctrl_transfer(0x40, 1, 5 << 8 | SPEGNI, CONFERMA, None, 5000); t = time.time()
    while time.time() - t < 15:
        if usb.core.find(idVendor=0x595, idProduct=0x5780) is None: print("LA MACCHINA HA LASCIATO L'USB: si e' spenta, o si e' fermata", flush=True); return
        time.sleep(.2)
    print("La macchina e' ancora sull'USB: togliere la batteria", flush=True)


def lavora(l, c, pi, installa, base):
    di = lambda *a: print(time.strftime("%H:%M:%S"), *a, flush=True); l.testata(1); l.testata(2); b, w = l.testata(3); geo = b[0x80:0xD0]
    if not w[3] or b[0x40:0x44] != bytes.fromhex("ecf10095") or struct.unpack_from("<H", geo, 0x34)[0] != 8 or geo[0x38] != 4: sys.exit("STOP: memoria non riconosciuta, non scrivo")
    manca = tasto(l, base); di("tasto di emergenza:", manca or "presente")
    if manca and installa: sys.exit("STOP: senza tasto di emergenza non c'e' via di ritorno (vedi installa_avvio.py). Niente e' stato scritto")
    com_e = lambda k, d, e: l.blocco(k) == (d, sedici(e), bytes(0x100)) and l.chiedi(5, 3, k, 0x1000, 8000) == e
    vecchi, nuovi = ({k: (v[q], extra(v[q], v[2])) for k, v in pi.items()} for q in (0, 1))
    assert all(sedici(vecchi[k][1]) == pi[k][2] for k in pi)
    prima = W.tutto(l, c, "prima") if installa else None
    if installa and not all(com_e(k, *vecchi[k]) for k in pi): sys.exit("STOP: un blocco non e' l'originale atteso. Niente e' stato scritto")
    def scrivi(k, d, e):
        l.d.ctrl_transfer(0x40, 1, 5 << 8 | W.SCRIVI, k, None, 5000); p = R.pacco(d, sedici(e), k); r = b""
        for q in range(0, len(p), 0x1000): l.d.write(1, p[q:q + 0x1000], 5000)
        while len(r) < 256: r += bytes(l.d.read(0x81, 256 - len(r), 20000))
        r = struct.unpack("<64I", r); ok = r[:4] == (N.FIRMA, 5, k, 1) and com_e(k, d, e); di(f"blocco {k}:", W.ESITI.get(r[3], r[3]), "| riletto due volte e codici uguali:", ok); return ok
    def rimetti(quali):
        male = [k for k in quali if not com_e(k, *vecchi[k]) and not any(scrivi(k, *vecchi[k]) for _ in range(3))]
        di("ORIGINALI RIMESSI" if not male else f"ATTENZIONE: NON SPEGNERE, blocchi non a posto {male}"); return not male
    if not installa:
        di("prima del ripristino:", {k: "custom" if d == pi[k][1] else "originale" if d == pi[k][0] else "ALTRO" for k in sorted(pi) for d in (l.blocco(k)[0],)})
        return rimetti(sorted(pi))
    di("blocchi da scrivere, tutti uguali all'originale atteso:", sorted(pi))
    for k in sorted(pi):
        if not scrivi(k, *nuovi[k]): rimetti(sorted(pi)); return False
    dopo = W.tutto(l, c, "dopo"); div = [n for n in range(1024) if dopo[n] != prima[n]]; di("blocchi diversi tra prima e dopo:", div)
    if div != sorted(pi) or any(dopo[k][0] != pi[k][1] for k in pi): di("ATTENZIONE: differenze inattese"); return False
    return True


if __name__ == "__main__":
    if len(sys.argv) not in (4, 6) or len(sys.argv) == 6 and sys.argv[5] not in ("--installa", "--togli"): sys.exit(__doc__)
    controlla_immagini(*sys.argv[1:3], sys.argv[5:] == ["--installa"]); pi = piano(*sys.argv[1:4]); dati = immagine(sys.argv[1], pi); print("blocchi:", sorted(pi), "| byte diversi:", sum(p != q for a, d, _ in pi.values() for p, q in zip(a, d)))
    if len(sys.argv) == 4: print("costruito, niente USB"); sys.exit()
    c = Path(sys.argv[4]); c.mkdir(parents=True); attesa()
    l = S.carica(dati); ok = lavora(l, c, pi, sys.argv[5] == "--installa", sys.argv[1]); print("RIUSCITO" if ok else "NON RIUSCITO", flush=True)
    if ok: spegni(l)
