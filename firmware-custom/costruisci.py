#!/usr/bin/env python3
"""Costruisce il firmware custom ST500 partendo da quello ufficiale 1008241. Lavora solo sul Mac.

  python3 firmware-custom/costruisci.py            crea in uscita/ la 1.0
  python3 firmware-custom/costruisci.py --tutte    crea anche le tappe di lavoro; ognuna contiene le precedenti

  0.3 ISO 6400 | 0.4 tre stili | 0.5 voce RAW nella barra di Program | 0.6 RAW in MENU > Fn, non piu' nella barra,
  e controllo USB senza WDM.txt | 0.7 velocita' (RAW a blocchi, doppia ripresa solo oltre 1/2 s) | 1.0 menu svelti
  (pause fisse piu' corte, bip del fuoco senza attesa), prima chiamata 0.8 | manuale = 0.6 + Manuale, messo da parte: non ci sta insieme alla 0.7

La 0.1 e la 0.2 bloccano l'avvio: codice agganciato dalla parte 2 stava nella parte 4, caricata dopo. Ora ogni aggancio
salta solo a codice della stessa parte o delle prime due (assicurato da parti_in_ordine, provato da collauda_avvio.py).
Prima di installare serve il consenso, una tappa per volta.
L'uscita non finisce in .elf apposta: la macchina prende qualunque .elf trovi sulla scheda.
Ogni modifica controlla prima il valore originale. La lunghezza del file non cambia.
"""
import hashlib, pickle, struct, sys, zipfile
from pathlib import Path

RADICE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(RADICE / "analisi/studio/prove-usb"), str(RADICE / "analisi/studio")]
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import icone
import pw_res
import stili_nuovi as sn

TAPPE = {1: "0.3", 2: "0.4", 3: "0.5", 5: "0.6", 6: "0.7", 7: "1.0", 8: "manuale"}       # la 4 (solo RAW in Fn) e' unita alla 5
uscita = lambda t: RADICE / f"firmware-custom/uscita/ST500-custom-{TAPPE[t]}.NON-INSTALLARE.bin"
SHA = "eef1a0a163b809ef48b49cba707983f457f58094e354bd347c7d3cf00e2a0c69"
RISORSE = 0xBD7640                      # PW_RES.BIN dentro il file, tutto contiguo
CONFIG_GET, GET_MODO = 0x800051C4, 0x8072EAA4
WDM = 0x809A3F30                        # TryConnectWDM, bWDMPCmode (un byte ciascuno)
NOMI = [s[0] for s in sn.STILI]
SCARTO = 778                            # testo senza riferimenti: cede spazio ai nomi


def originale():
    zp = RADICE / "firmware-st500-globale/ST500_FW_1008241.zip"
    if not zp.exists(): sys.exit("Manca il firmware ufficiale: leggere firmware-st500-globale/LEGGIMI.md")
    if not all((RADICE / f).exists() for f in ("analisi/strumenti/segs.pkl", "analisi/risorse/PW_RES.BIN")): sys.exit("Eseguire prima: python3 analisi/strumenti/prepara.py")
    z = zipfile.ZipFile(zp)
    d = z.read(next(n for n in z.namelist() if n.endswith(".elf")))
    assert hashlib.sha256(d).hexdigest() == SHA, "firmware di partenza diverso"
    return d


def segmenti():
    s = pickle.load(open(RADICE / "analisi/strumenti/segs.pkl", "rb"))
    return [x for x in s if 0x102640 <= x[3] < 0xA00000 and x[0] >> 28 == 8]


def posizione(a):
    p = [o + a - va for va, o, n, _ in segmenti() if va <= a and a + 4 <= va + n]
    assert len(p) == 1, f"{a:#x}: {len(p)} posizioni"
    return p[0]


INIZI = (0x80000000, 0x80084B20, 0x802244E8, 0x8061A540)      # le quattro parti: 1 e 2 prima, poi quella dei menu (8061A540), poi l'altra
parte = lambda a: sum(a >= x for x in INIZI)
# Unica eccezione: HCE_PCConstructor sta nella parte 3, ma prima di arrivare qui chiama gia' molte funzioni della 4.
DOPO_AVVIO = (0x8032DB9C, 0x8032DBAC, 0x8032DBC0)


def parti_in_ordine(cava, ganci):
    """Ogni salto o puntatore scritto porta alle parti 1 e 2 o a quella di chi lo usa, quindi non conta l'ordine di 3 e 4. Restituisce quanti ne ha visti."""
    n = 0
    for a, w in {**cava, **ganci}.items():
        t = (a & 0xF0000000) | (w & 0x3FFFFFF) << 2 if w >> 26 in (2, 3) else w
        if t != w or any(x <= t < y for x, y in sn.ZONE):
            assert parte(t) <= 2 or parte(t) == parte(a) or a in DOPO_AVVIO, f"{a:#x} (parte {parte(a)}) porta a {t:#x} (parte {parte(t)})"; n += 1
    return n


def iso6400(base):
    """Nona voce nel menu ISO. Restituisce codice e {indirizzo: (vecchio, nuovo)}, come le altre."""
    ws, e = sn.asm(base, [
        # menu ISO: nona voce. t9 = casella dell'ottava, v1 = numero di voci, s7 = struttura
        "iso", ("addiu", "t1", "zero", 9), ("sw", "t1", 0x54, "t9"), ("sw", "t1", 0x18, "t9"),
        ("addiu", "v1", "v1", 1), ("sh", "v1", 4, "s7"), ("j", 0x80766334), ("nop",)])
    return {base + 4 * k: w for k, w in enumerate(ws)}, {
        0x8076632C: (0x1B00FEBE, 2 << 26 | (e["iso"] >> 2) & 0x3FFFFFF),
        0x8076141C: (0x2CA30008, 0x2CA30009)}          # OSD_Get_Data_ISO: fino a 9


def usb(base):
    """Controllo USB dal menu USB."""
    ws, e = sn.asm(base, [
        # MountMedia: USB su Computer vale come WDM.txt. s0 bit 0 = file trovato
        "wdm", ("addiu", "sp", "sp", -0x18), ("sw", "ra", 0x10, "sp"), ("jal", CONFIG_GET), ("addiu", "a0", "zero", 0x18),
        ("addiu", "t0", "zero", 1), ("bne", "v0", "t0", "w1"), ("nop",), ("ori", "s0", "s0", 1),
        "w1", ("lw", "ra", 0x10, "sp"), ("j", GET_MODO), ("addiu", "sp", "sp", 0x18),
        # HCE_PCConstructor: con il controllo attivo la voce USB vale Auto, che non apre altri collegamenti
        "pc", *sn.li("t0", WDM), ("lw", "t0", 0, "t0"), ("andi", "t0", "t0", 0xFF00), ("bne", "t0", "zero", "p1"), ("nop",),
        ("j", CONFIG_GET), ("nop",),
        "p1", ("jr", "ra"), ("addu", "v0", "zero", "zero")])
    jal = lambda n: 3 << 26 | (e[n] >> 2) & 0x3FFFFFF
    vai = lambda a: 3 << 26 | (a >> 2) & 0x3FFFFFF
    g = {0x80740ED0: (vai(GET_MODO), jal("wdm"))}
    for a in (0x8032DB9C, 0x8032DBAC, 0x8032DBC0): g[a] = (vai(CONFIG_GET), jal("pc"))
    return {base + 4 * k: w for k, w in enumerate(ws)}, g


RIGHE = 64                              # 64 righe: sempre settori interi (con 3680 punti sono 471 KB)
FILE_WRITE, FILE_OPEN, FILE_CLOSE = 0x8017AFBC, 0x8017AA8C, 0x8017AC24
CIFRA = len(r"i:\DCIM\100PHOTO\RAW_0001") - 1       # ultima cifra nel percorso; la cartella ha sempre 8 lettere


def velocita(presto):
    """RAW scritto a blocchi di righe invece che una per volta, nome libero se due foto sono ravvicinate, e seconda ripresa
    al buio solo oltre 1/2 s (prima da 1/4 s). Dopo il RAW si ricaricano curva e colori della foto: mentre si scrive, l'anteprima
    che riparte (AwbStart -> AwbPhotoStyler) ci mette sopra i suoi, e il JPEG usciva scuro. Il numero del RAW viene da ConfigGet(6)+1, aggiornato solo a salvataggio finito:
    con due foto di fila il secondo RAW si accodava al primo. Ora, se il file esiste, si prova il numero dopo (fino a 50)."""
    byte = lambda op, t, o, s: ("w", op << 26 | sn.R[s] << 21 | sn.R[t] << 16 | o)
    mul = lambda d, s, t: ("w", 0x70000002 | sn.R[s] << 21 | sn.R[t] << 16 | sn.R[d] << 11)
    subu = lambda d, s, t: ("w", sn.R[s] << 21 | sn.R[t] << 16 | sn.R[d] << 11 | 0x23)
    ws, e = sn.asm(presto, [
        # IPC_RawSave: s1 = file, s2 = byte per riga, s3 = {larghezza, altezza, passo, inizio}, s0 = 0. Le righe devono essere attaccate
        "blocchi", ("lw", "t0", 8, "s3"), ("bne", "t0", "s2", "righe"), ("lw", "v1", 4, "s3"),
        "b1", ("beq", "s0", "v1", "fatto"), ("nop",), subu("t0", "v1", "s0"), ("sltiu", "t1", "t0", RIGHE), ("bne", "t1", "zero", "b2"), ("nop",), ("addiu", "t0", "zero", RIGHE),
        "b2", mul("t1", "s0", "s2"), ("lw", "a1", 0xC, "s3"), ("addu", "a1", "a1", "t1"), mul("a2", "t0", "s2"), ("addu", "s0", "s0", "t0"),
        ("jal", FILE_WRITE), ("addu", "a0", "s1", "zero"), ("bne", "v0", "zero", "b1"), ("lw", "v1", 4, "s3"),
        ("j", 0x80204424), ("addu", "s0", "zero", "zero"),              # errore: messaggio e chiusura di Samsung
        "righe", ("beq", "v1", "zero", "fatto"), ("nop",), ("j", 0x80204400), ("nop",),
        "fatto", ("j", 0x802043A8), ("nop",),
        # al posto di DirectFsFileOpen(percorso, 6): a0 = percorso
        "apri", ("addiu", "sp", "sp", -0x28), ("sw", "ra", 0x20, "sp"), ("sw", "s0", 0x18, "sp"), ("sw", "s1", 0x1C, "sp"), ("addu", "s0", "a0", "zero"), ("addiu", "s1", "zero", 50),
        "a1", ("addu", "a0", "s0", "zero"), ("jal", FILE_OPEN), ("addu", "a1", "zero", "zero"), ("beq", "v0", "zero", "a9"), ("nop",),   # sola lettura: 0 = non esiste
        ("jal", FILE_CLOSE), ("addu", "a0", "v0", "zero"), ("addiu", "s1", "s1", -1), ("beq", "s1", "zero", "a9"),
        ("addiu", "t0", "s0", CIFRA), ("addiu", "t3", "zero", 4),
        "a2", byte(36, "t1", 0, "t0"), ("addiu", "t2", "zero", 0x39), ("bne", "t1", "t2", "a3"), ("addiu", "t1", "t1", 1),              # 9 -> 0 e riporto
        ("addiu", "t1", "zero", 0x30), byte(40, "t1", 0, "t0"), ("addiu", "t3", "t3", -1), ("bne", "t3", "zero", "a2"), ("addiu", "t0", "t0", -1), ("beq", "zero", "zero", "a1"), ("nop",),
        "a3", ("beq", "zero", "zero", "a1"), byte(40, "t1", 0, "t0"),
        "a9", ("addu", "a0", "s0", "zero"), ("lw", "ra", 0x20, "sp"), ("lw", "s0", 0x18, "sp"), ("lw", "s1", 0x1C, "sp"), ("addiu", "a1", "zero", 6), ("j", FILE_OPEN), ("addiu", "sp", "sp", 0x28),
        # al posto di "j IPC_RawSave" in IPC_DebugProc: salva, poi colori e curva come AwbDram/AeDramManipulationCapture
        "salva7", ("addiu", "sp", "sp", -0x18), ("sw", "ra", 0x10, "sp"), ("jal", 0x802042C8), ("nop",), ("jal", 0x801E4ECC), ("nop",),
        *sn.li("t0", 0x80006FF2), ("lhu", "v0", 0, "t0"), ("addiu", "t0", "zero", 6), ("beq", "v0", "t0", "s6"), ("nop",),
        *sn.li("t0", 0x80006B6C), ("lhu", "a2", 0, "t0"), ("addu", "a0", "zero", "zero"), ("beq", "a2", "zero", "s8"), ("addu", "a1", "zero", "zero"),
        ("jal", 0x801C5C64), ("nop",), ("addu", "a1", "v0", "zero"), ("beq", "zero", "zero", "s8"), ("addiu", "a0", "zero", 1),
        "s6", ("jal", 0x801C5CF4), ("nop",), ("addu", "a1", "v0", "zero"), ("addiu", "a0", "zero", 2),
        "s8", ("lw", "ra", 0x10, "sp"), ("j", 0x801BCF64), ("addiu", "sp", "sp", 0x18)])
    assert presto + 4 * len(ws) <= SCELTA_T & ~3
    return {presto + 4 * k: w & 0xFFFFFFFF for k, w in enumerate(ws)}, {
        0x802043A0: (0x14600017, 2 << 26 | (e["blocchi"] >> 2) & 0x3FFFFFF),
        **{a: (3 << 26 | (FILE_OPEN >> 2) & 0x3FFFFFF, 3 << 26 | (e["apri"] >> 2) & 0x3FFFFFF) for a in (0x80204384, 0x80204464)},
        0x80204564: (0x080810B2, 2 << 26 | (e["salva7"] >> 2) & 0x3FFFFFF),
        0x801C2834: (0x00E4302A, 0x28E60010)}                           # slt a2,a3,a0 (32 = 1/4 s) -> slti a2,a3,16 (1/2 s)


# Manuale. Le due scelte stanno in fondo alla zona libera della parte 2: 5A00 + scelta. Qualunque altro valore vale Auto,
# quindi all'accensione si riparte sempre da Auto.
SCELTA_T, SCELTA_F, MARCA = sn.FINE_PRESTO - 4, sn.FINE_PRESTO - 2, 0x5A00
CHIAVE, IDX_ICONE, IDX_TESTI, IDX_F = 0x7A11, 0x7000, 0x7020, 0x7030
APERTI = "3.5 3.7 4.1 4.7 5.5 4.4 4.9 5.4 5.7 5.8 5.9".split()         # per posizione dello zoom, dalle icone LT
CHIUSI = "9.1 9.5 10.6 12.3 14.3 10.7 12.0 13.2 14.3 15.0 15.3".split()
ICONE_F = (0x809A6568, 0x809A653C)       # gOsdLTApertureOpenIcon, gOsdLTApertureCloseIcon: 11 chiavi ciascuna
ZOOM, MODO = 0x80760FFC, 0x80006FF2

# RAW. Le voci 2 e 0x21 esistono nelle tabelle ma non le usa nessuno; l'impostazione 0x9E (0 o 1, di fabbrica 0) nemmeno.
# MENU > Fn accetta solo le voci da 9 a 0x21, quindi dalla 0.6 serve la seconda.
RAW_BARRA, RAW_FN, RAW_CONFIG, RAW_LIBERO, CONFIG_SET = 2, 0x21, 0x9E, 40 << 20, 0x8005A738
RAW_ICONE, RAW_TESTI = 0x7040, 0x7050
SPAZIO = 0x809A3EF8                     # byte liberi sulla memoria in uso, 64 bit, riletti a ogni scatto


IN_COMUNE = {0x80765DDC, 0x8079E1A8, 0x8084459C, 0x808471DC}      # agganci del RAW che il Manuale riprende


def blocco(c, base):
    """Restituisce metti(byte) -> indirizzo e la funzione che dice dove si e' arrivati; scrive in c da base in poi."""
    d = [base]
    def metti(b):
        a = d[0]; b += bytes(-len(b) % 4)
        for k, w in enumerate(struct.unpack(f"<{len(b) // 4}I", b)): c[a + 4 * k] = w
        d[0] += len(b); return a
    return metti, lambda: d[0]


par = lambda v: struct.pack(f"<{len(v)}I", *v)
mia = lambda i: CHIAVE << 16 | i & 0xFFF


def raw(base, presto, leggi32, chiave, res, fn=True):
    """Voce RAW Off/On in MENU > Fn, oppure (solo 0.5) nella barra in basso di Program. Restituisce anche gli ingressi, a cui il Manuale passa cio' che non e' suo."""
    assert not any(h >> 16 == CHIAVE for h, _ in res.hash())
    c = {}; metti, qui = blocco(c, base)
    ic = icone.raw(res); tab_ic = metti(par([metti(icone.comprimi(w, px)) for w, px in ic]))
    testi = ["RAW", "JPEG", "JPEG + RAW"]; tab_t = metti(par([metti((t + "\0").encode("utf-16-le")) for t in testi]))
    nomi = metti(par([mia(RAW_TESTI), chiave(155), chiave(156)]))                     # Off, On: gia' tradotti
    des = metti(par([mia(RAW_TESTI + 2), mia(RAW_TESTI + 1), mia(RAW_TESTI + 2)]))
    li, voce = sn.li, RAW_FN if fn else RAW_BARRA
    # IPC_DebugProc: 1 = salva il RAW. Serve la voce accesa e spazio libero, altrimenti decide ipc_d come prima
    ws, prima = sn.asm(presto, [
        "salva", ("addiu", "sp", "sp", -0x18), ("sw", "ra", 0x10, "sp"), ("jal", CONFIG_GET), ("addiu", "a0", "zero", RAW_CONFIG),
        ("lw", "ra", 0x10, "sp"), ("addiu", "sp", "sp", 0x18), ("addiu", "t0", "zero", 1), ("bne", "v0", "t0", "sa9"), ("nop",),
        *li("t0", SPAZIO), ("lw", "t1", 4, "t0"), ("bne", "t1", "zero", "sa1"), ("nop",),
        ("lhu", "t1", 2, "t0"), ("sltiu", "t1", "t1", RAW_LIBERO >> 16), ("bne", "t1", "zero", "sa9"), ("nop",),
        "sa1", ("jr", "ra"), ("addiu", "v0", "zero", 1),
        "sa9", ("j", 0x80200C6C), ("nop",)])
    c |= {presto + 4 * k: w & 0xFFFFFFFF for k, w in enumerate(ws)}; assert presto + 4 * len(ws) <= SCELTA_T & ~3
    in_fn = [
        # ui_make_menu_data_setup1 (a0 = struttura): prima fa la sua lista, poi RAW entra dopo Qualita' (0x11) o, se manca, dopo Dimensione (0x10)
        "liv1", ("addiu", "sp", "sp", -0x18), ("sw", "ra", 0x10, "sp"), ("jal", "sua"), ("sw", "a0", 0x14, "sp"), ("lw", "t7", 0x14, "sp"),
        ("lw", "t0", 0x100, "t7"), ("addiu", "t1", "zero", 5), ("bne", "t0", "t1", "fn9"), ("nop",),
        ("lh", "t2", 4, "t7"), ("addu", "t3", "zero", "zero"), ("addu", "t4", "zero", "zero"), ("addu", "t5", "t7", "zero"),
        "fn1", ("beq", "t3", "t2", "fn2"), ("nop",), ("lw", "t6", 0xC, "t5"), ("addiu", "t6", "t6", -0x10), ("sltiu", "t6", "t6", 2), ("addiu", "t3", "t3", 1),
        ("beq", "t6", "zero", "fn1"), ("addiu", "t5", "t5", 4), ("beq", "zero", "zero", "fn1"), ("addu", "t4", "t3", "zero"),
        "fn2", ("beq", "t4", "zero", "fn9"), ("addiu", "t3", "t2", 1), ("sh", "t3", 4, "t7"),
        "fn3", ("beq", "t2", "t4", "fn4"), ("addiu", "t2", "t2", -1), ("lw", "t6", 8, "t5"), ("sw", "t6", 0xC, "t5"), ("lw", "t6", 0x58, "t5"), ("sw", "t6", 0x5C, "t5"),
        ("beq", "zero", "zero", "fn3"), ("addiu", "t5", "t5", -4),
        "fn4", ("addiu", "t0", "zero", RAW_FN), ("sw", "t0", 0xC, "t5"), ("jal", CONFIG_GET), ("addiu", "a0", "zero", RAW_CONFIG),
        ("addiu", "v0", "v0", 1), ("sw", "v0", 0x5C, "t5"),
        "fn9", ("lw", "ra", 0x10, "sp"), ("jr", "ra"), ("addiu", "sp", "sp", 0x18),
        "sua", ("addiu", "sp", "sp", -0x28), ("j", 0x80769034), ("sw", "ra", 0x20, "sp")]
    in_barra = [
        # menu di Program, dopo la voce 0xF: s0 = la sua casella, v0 = il suo valore non ancora scritto
        "liv1", ("sw", "v0", 0x88, "s0"), ("jal", CONFIG_GET), ("addiu", "a0", "zero", RAW_CONFIG),
        ("addiu", "v0", "v0", 1), ("sw", "v0", 0x8C, "s0"), ("addiu", "t0", "zero", RAW_BARRA), ("sw", "t0", 0x14, "s0"),
        ("lhu", "t3", 4, "s5"), ("addiu", "t3", "t3", 1), ("sh", "t3", 4, "s5"), ("lw", "v0", 0x88, "s0"),
        ("j", 0x80763974), ("addiu", "a1", "zero", 0x10)]
    ws, e = sn.asm(qui(), (in_fn if fn else in_barra) + [
        # elenco: s0 = tipo, s7 = struttura
        "liv2", ("addiu", "t0", "zero", voce), ("beq", "s0", "t0", "l21"), ("addiu", "a1", "s0", -5),
        ("j", 0x80765DE4), ("sltiu", "v1", "a1", 0xE3),
        "l21", ("jal", CONFIG_GET), ("addiu", "a0", "zero", RAW_CONFIG), ("sh", "v0", 6, "s7"), ("addiu", "t1", "zero", 1), ("addiu", "t2", "zero", 2),
        ("sh", "t2", 4, "s7"), ("sw", "t1", 0x50, "s7"), ("sw", "t1", 0x14, "s7"), ("sw", "t1", 0x8C, "s7"),
        ("sw", "t2", 0x54, "s7"), ("sw", "t2", 0x18, "s7"), ("j", 0x80765E28), ("sw", "t1", 0x90, "s7"),
        # icona: s0 = tipo, s2 = voce da 1, s1 = 1 per la scheda grande. v1 = chiave
        "ico", ("addiu", "t0", "zero", voce), ("bne", "s0", "t0", "ico9"), ("addu", "v1", "zero", "zero"),
        ("lui", "v1", CHIAVE), ("addiu", "t0", "zero", 1), ("beq", "s1", "t0", "ico9"), ("addiu", "v1", "v1", (RAW_ICONE & 0xFFF) + 2),
        ("lui", "v1", CHIAVE), ("addu", "v1", "v1", "s2"), ("addiu", "v1", "v1", (RAW_ICONE & 0xFFF) - 1),
        "ico9", ("lw", "ra", 0x20, "sp"), ("j", 0x8079E1B0), ("nop",),
        # AppMgr_GetHashValue: le chiavi 7A11xxxx diventano 7xxx senza cercare. s1 = chiave, sp del chiamante
        "chiave", ("lui", "t2", 0x10000 - CHIAVE), ("addu", "t2", "s1", "t2"), ("sltiu", "t3", "t2", 0x1000), ("bne", "t3", "zero", "ch1"), ("nop",),
        ("jr", "ra"), ("nop",),
        "ch1", ("ori", "v0", "t2", 0x7000), ("lw", "ra", 0x18, "sp"), ("lw", "s1", 0x14, "sp"), ("lw", "s0", 0x10, "sp"), ("jr", "ra"), ("addiu", "sp", "sp", 0x20),
        # OSDMgr_GetBMP: s0 = numero, v1 = risultato
        "bmp", ("addiu", "t0", "s0", -RAW_ICONE), ("sltiu", "t1", "t0", len(ic)), ("beq", "t1", "zero", "bm1"), ("nop",),
        ("sll", "t0", "t0", 2), *li("t1", tab_ic), ("addu", "t0", "t0", "t1"), ("lw", "v1", 0, "t0"),
        "bm1", ("lw", "ra", 0x18, "sp"), ("lw", "s0", 0x10, "sp"), ("addu", "v0", "v1", "zero"), ("jr", "ra"), ("addiu", "sp", "sp", 0x20),
        # StringMgr_GetStaticString, solo quando il numero non esiste: a1 = numero
        "str", ("addiu", "t0", "a1", -RAW_TESTI), ("sltiu", "t1", "t0", len(testi)), ("beq", "t1", "zero", "st1"), ("sll", "t0", "t0", 2),
        *li("t1", tab_t), ("addu", "t0", "t0", "t1"), ("jr", "ra"), ("lw", "v0", 0, "t0"),
        "st1", ("jr", "ra"), ("addu", "v0", "zero", "zero"),
        # tocco: a0 = voce, da 1
        "scegli", ("andi", "a0", "a0", 0xFFFF), ("addiu", "a1", "a0", -1), ("j", CONFIG_SET), ("addiu", "a0", "zero", RAW_CONFIG)])
    metti(par([w & 0xFFFFFFFF for w in ws])); assert qui() < sn.FINE_CAVA
    j = lambda n: 2 << 26 | (e[n] >> 2) & 0x3FFFFFF
    vai = lambda a: 3 << 26 | (a >> 2) & 0x3FFFFFF
    g = {0x80204514: (vai(0x80200C6C), vai(prima["salva"])), 0x80765DDC: (0x2605FFFB, j("liv2")), 0x8079E1A8: (0x00001821, j("ico")),
         0x8084012C: (vai(0x8075D410), vai(e["chiave"])), 0x8084459C: (0x8FBF0018, j("bmp")), 0x808471DC: (0x03E00008, j("str")),
         0x809A5EB4: (leggi32(0x809A5EB4), nomi), 0x809A5EB8: (leggi32(0x809A5EB8), des)}
    # per ultimo il menu, come nel Manuale
    if fn: g |= {0x806355AC + 4 * (RAW_FN - 8): (0x807B1010, e["scegli"]),
                 0x8062EBB8 + 4 * RAW_FN: (0x8079EC04, 0x8079ED60),              # i testi della voce 0x21 sono quelli della 2
                 0x80769030: (0xAFBF0020, 0), 0x8076902C: (0x27BDFFD8, j("liv1"))}
    else: g |= {0x8063499C + 4 * RAW_BARRA: (0x807A7BFC, e["scegli"]), 0x8076396C: (0x96AB0004, j("liv1"))}
    return c, g, e


def manuale(base, presto, leggi32, chiave, res, dopo):
    """Tempo e diaframma nel menu di Program; le scelte e l'esposizione stanno nella parte 2, da "presto". "dopo" = ingressi del RAW, per cio' che non e' suo. Restituisce {indirizzo: parola} e {indirizzo: (vecchio, nuovo)}."""
    c = {}; metti, qui = blocco(c, base)
    ic = icone.tutte(res); n_ic = len(ic); nt = len(icone.TEMPI)
    tab_ic = metti(par([metti(icone.comprimi(w, px)) for w, px in ic]))
    u16 = lambda s, n: s.encode("utf-16-le").ljust(n, b"\0")
    tab_t = metti(par([metti(u16(s + (" s" if s[1] == "/" else ""), 2 * len(s) + 6)) for s in icone.TEMPI]))
    tab_f = metti(b"".join(u16("F" + s, 16) for s in APERTI + CHIUSI))
    # nomi e spiegazioni: 78-79 "Auto", 165/166 titoli, 730/733 spiegazioni gia' tradotte
    auto, tt, tf, st, sf = (chiave(k) for k in (79, 165, 166, 730, 733))
    nomi_t = metti(par([tt, auto] + [mia(IDX_TESTI + k) for k in range(nt)])); des_t = metti(par([st] * (nt + 2)))
    nomi_f = metti(par([tf, auto, mia(IDX_F), mia(IDX_F + 1)])); des_f = metti(par([sf] * 4))
    li = sn.li
    primo = [
        # scelte: v0 = 0 Auto, poi la voce. Usano solo t0 e t1
        "leggi_t", *li("t0", SCELTA_T), ("lhu", "v0", 0, "t0"), ("addiu", "v0", "v0", -MARCA), ("sltiu", "t1", "v0", nt + 1),
        ("bne", "t1", "zero", "lt1"), ("nop",), ("addu", "v0", "zero", "zero"), "lt1", ("jr", "ra"), ("nop",),
        "leggi_f", *li("t0", SCELTA_F), ("lhu", "v0", 0, "t0"), ("addiu", "v0", "v0", -MARCA), ("sltiu", "t1", "v0", 3),
        ("bne", "t1", "zero", "lf1"), ("nop",), ("addu", "v0", "zero", "zero"), "lf1", ("jr", "ra"), ("nop",),
        # tocco su una voce: a0 = voce, da 1
        "scegli_t", *li("t0", SCELTA_T), ("andi", "a0", "a0", 0xFFFF), ("addiu", "a0", "a0", MARCA - 1), ("jr", "ra"), ("sh", "a0", 0, "t0"),
        "scegli_f", *li("t0", SCELTA_F), ("andi", "a0", "a0", 0xFFFF), ("addiu", "a0", "a0", MARCA - 1), ("jr", "ra"), ("sh", "a0", 0, "t0"),
        # esposizione, dentro AeUpdateSysInfo. Solo in Program (3); altrove rispondono le funzioni originali
        "ae_f", ("lui", "t0", MODO >> 16), ("lhu", "t0", MODO & 0xFFFF, "t0"), ("addiu", "t1", "zero", 3), ("beq", "t0", "t1", "af1"), ("nop",),
        ("j", 0x801C57CC), ("nop",),
        "af1", ("addiu", "sp", "sp", -0x18), ("sw", "ra", 0x10, "sp"), ("jal", "leggi_f"), ("nop",), ("beq", "v0", "zero", "af2"), ("nop",),
        ("addiu", "v0", "v0", -1), "af2", ("lw", "ra", 0x10, "sp"), ("jr", "ra"), ("addiu", "sp", "sp", 0x18),
        "ae_t", ("lui", "t0", MODO >> 16), ("lhu", "t0", MODO & 0xFFFF, "t0"), ("addiu", "t1", "zero", 3), ("beq", "t0", "t1", "at1"), ("nop",),
        ("j", 0x801C57D8), ("nop",),
        "at1", ("addiu", "sp", "sp", -0x18), ("sw", "ra", 0x10, "sp"), ("jal", "leggi_t"), ("nop",), ("sll", "v0", "v0", 1),   # passi interi
        ("lw", "ra", 0x10, "sp"), ("jr", "ra"), ("addiu", "sp", "sp", 0x18),
        # modo AE: 1 Program, 2 diaframma scelto, 3 tempo scelto, 4 tutti e due
        "ae_m", ("addiu", "sp", "sp", -0x18), ("sw", "ra", 0x10, "sp"), ("jal", 0x801C54F4), ("sw", "s0", 0x14, "sp"),
        ("addu", "s0", "v0", "zero"), ("addiu", "t1", "zero", 1), ("bne", "s0", "t1", "am9"), ("nop",),
        ("lui", "t0", MODO >> 16), ("lhu", "t0", MODO & 0xFFFF, "t0"), ("addiu", "t1", "zero", 3), ("bne", "t0", "t1", "am9"), ("nop",),
        ("jal", "leggi_f"), ("nop",), ("beq", "v0", "zero", "am1"), ("nop",), ("addiu", "s0", "s0", 1),
        "am1", ("jal", "leggi_t"), ("nop",), ("beq", "v0", "zero", "am9"), ("nop",), ("addiu", "s0", "s0", 2),
        "am9", ("addu", "v0", "s0", "zero"), ("lw", "s0", 0x14, "sp"), ("lw", "ra", 0x10, "sp"), ("jr", "ra"), ("addiu", "sp", "sp", 0x18),
        ]
    ws, prima = sn.asm(presto, primo); assert presto + 4 * len(ws) <= SCELTA_T & ~3
    c |= {presto + 4 * k: w & 0xFFFFFFFF for k, w in enumerate(ws)}
    prog = [
        # menu in basso di Program: Tempo (4) e Diaframma (3) davanti a EV. t7, s1 = caselle 10 e 11, t2 = ultima
        "liv1", ("addiu", "t0", "zero", 4), ("jal", "leggi_t"), ("sw", "t0", 0x10, "t7"), ("addiu", "v0", "v0", 1), ("sw", "v0", 0x88, "t7"),
        ("addiu", "t0", "zero", 3), ("jal", "leggi_f"), ("sw", "t0", 0x10, "s1"), ("addiu", "v0", "v0", 1), ("sw", "v0", 0x88, "s1"),
        ("addiu", "t2", "t2", 2), ("addiu", "t7", "t7", 8), ("addiu", "s1", "s1", 8), ("sh", "t2", 4, "s5"), ("j", 0x807638D8), ("sw", "t8", 0x10, "t7"),
        # elenco: s0 = tipo, s7 = struttura
        "liv2", ("addiu", "t0", "s0", -3), ("sltiu", "t0", "t0", 2), ("bne", "t0", "zero", "l21"), ("nop",),
        ("j", dopo["liv2"]), ("nop",),
        "l21", ("addiu", "t0", "zero", 3), ("bne", "s0", "t0", "l22"), ("nop",), ("jal", "leggi_f"), ("nop",), ("beq", "zero", "zero", "l23"), ("addiu", "t2", "zero", 3),
        "l22", ("jal", "leggi_t"), ("nop",), ("addiu", "t2", "zero", nt + 1),
        "l23", ("sh", "v0", 6, "s7"), ("sh", "t2", 4, "s7"), ("addu", "t0", "zero", "zero"), ("addiu", "t3", "zero", 1),
        "l24", ("addiu", "t0", "t0", 1), ("sw", "t0", 0x50, "s7"), ("sw", "t0", 0x14, "s7"), ("sw", "t3", 0x8C, "s7"),
        ("bne", "t0", "t2", "l24"), ("addiu", "s7", "s7", 4), ("j", 0x80765E28), ("nop",),
        # icone: s0 = tipo, s2 = voce, s1 = 1 per la scheda grande. v1 = chiave
        "ico", ("addiu", "t0", "s0", -3), ("sltiu", "t0", "t0", 2), ("bne", "t0", "zero", "ico1"), ("nop",), ("j", dopo["ico"]), ("nop",),
        "ico1", ("addu", "v1", "zero", "zero"),
        ("lui", "v1", CHIAVE), ("addiu", "t0", "zero", 1), ("addiu", "t1", "zero", 3), ("bne", "s1", "t0", "ico2"), ("nop",),
        ("beq", "s0", "t1", "ico9"), ("addiu", "v1", "v1", nt + 3), ("beq", "zero", "zero", "ico9"), ("addiu", "v1", "v1", -1),
        "ico2", ("beq", "s0", "t1", "ico4"), ("nop",), ("beq", "s2", "zero", "ico9"), ("nop",), ("addu", "v1", "v1", "s2"),
        ("beq", "zero", "zero", "ico9"), ("addiu", "v1", "v1", -1),
        "ico4", ("addiu", "t0", "s2", -2), ("sltiu", "t0", "t0", 2), ("bne", "t0", "zero", "ico5"), ("nop",),
        ("beq", "zero", "zero", "ico9"), ("addiu", "v1", "v1", nt + 1),
        "ico5", ("jal", "zoom"), ("nop",), ("sll", "v0", "v0", 2), ("addiu", "t0", "zero", 2), *li("t1", ICONE_F[0]),
        ("beq", "s2", "t0", "ico6"), ("nop",), *li("t1", ICONE_F[1]), "ico6", ("addu", "t1", "t1", "v0"), ("lw", "v1", 0, "t1"),
        "ico9", ("lw", "ra", 0x20, "sp"), ("j", 0x8079E1B0), ("nop",),
        "zoom", ("addiu", "sp", "sp", -0x18), ("sw", "ra", 0x10, "sp"), ("jal", ZOOM), ("nop",), ("sltiu", "t0", "v0", len(APERTI)),
        ("bne", "t0", "zero", "zo1"), ("nop",), ("addu", "v0", "zero", "zero"),
        "zo1", ("lw", "ra", 0x10, "sp"), ("jr", "ra"), ("addiu", "sp", "sp", 0x18),
        # OSDMgr_GetBMP: s0 = numero, v1 = risultato
        "bmp", ("addiu", "t0", "s0", -IDX_ICONE), ("sltiu", "t1", "t0", n_ic), ("bne", "t1", "zero", "bm1"), ("nop",), ("j", dopo["bmp"]), ("nop",),
        "bm1", ("sll", "t0", "t0", 2), *li("t1", tab_ic), ("addu", "t0", "t0", "t1"), ("lw", "v1", 0, "t0"),
        ("lw", "ra", 0x18, "sp"), ("lw", "s0", 0x10, "sp"), ("addu", "v0", "v1", "zero"), ("jr", "ra"), ("addiu", "sp", "sp", 0x20),
        # StringMgr_GetStaticString, solo quando il numero non esiste: a1 = numero
        "str", ("addiu", "t0", "a1", -IDX_TESTI), ("sltiu", "t1", "t0", nt), ("beq", "t1", "zero", "st1"), ("sll", "t0", "t0", 2),
        *li("t1", tab_t), ("addu", "t0", "t0", "t1"), ("jr", "ra"), ("lw", "v0", 0, "t0"),
        "st1", ("addiu", "t0", "a1", -IDX_F), ("sltiu", "t1", "t0", 2), ("bne", "t1", "zero", "st2"), ("nop",), ("j", dopo["str"]), ("nop",),
        "st2", ("addiu", "sp", "sp", -0x18), ("sw", "ra", 0x10, "sp"), ("jal", "zoom"), ("sw", "t0", 0x14, "sp"), ("lw", "t0", 0x14, "sp"),
        ("sll", "v0", "v0", 4), *li("t1", tab_f), ("beq", "t0", "zero", "st3"), ("addu", "v0", "v0", "t1"), ("addiu", "v0", "v0", 16 * len(APERTI)),
        "st3", ("lw", "ra", 0x10, "sp"), ("jr", "ra"), ("addiu", "sp", "sp", 0x18)]
    prog = [(x[0], prima[x[1]]) if x[0] == "jal" and x[1] in prima else x for x in prog]
    ws, e = sn.asm(qui(), prog); e |= prima; metti(par([w & 0xFFFFFFFF for w in ws]))
    j = lambda n: 2 << 26 | (e[n] >> 2) & 0x3FFFFFF
    jal = lambda n: 3 << 26 | (e[n] >> 2) & 0x3FFFFFF
    vai = lambda a: 3 << 26 | (a >> 2) & 0x3FFFFFF
    g = {0x801C1E40: (vai(0x801C57CC), jal("ae_f")), 0x801C1E48: (vai(0x801C57D8), jal("ae_t")), 0x801C1ED0: (vai(0x801C54F4), jal("ae_m")),
         0x80765DDC: (0x2605FFFB, j("liv2")),
         0x8079E1A8: (0x00001821, j("ico")),
         0x8084459C: (0x8FBF0018, j("bmp")),
         0x808471DC: (0x03E00008, j("str")),
         0x806349A8: (0x807A7BFC, e["scegli_f"]), 0x806349AC: (0x807A7BFC, e["scegli_t"])}
    for nome, a, v in (("gOsdApertureText", 0x809A5D94, (nomi_f, des_f)), ("gOsdShutterText", 0x809A5DAC, (nomi_t, des_t))):
        for k in range(2): g[a + 4 * k] = (leggi32(a + 4 * k), v[k])
    # Per ultimo il menu, cosi' in RAM le voci compaiono quando il resto c'e' gia'. Un solo salto per aggancio:
    # l'istruzione dopo resta quella originale ed e' innocua, quindi non esistono stati a meta'.
    g[0x807638D0] = (0xA6AA0004, j("liv1"))
    assert qui() < sn.FINE_CAVA and all(leggi32(SCELTA_T & ~3) >> s & 0xFF00 != MARCA for s in (0, 16))
    return c, g


def testi(res):
    """Scrive i tre nomi in tutte le lingue, con lo spazio del testo 778. La dimensione di ogni lingua resta uguale."""
    d = bytearray(res.d)
    cod = lambda s: (lambda b: b + bytes(-len(b) % 4))((s + "\0").encode("utf-16-le"))
    corti = []
    for l in range(res.nl):
        o = res.STR + res.u(res.STR + 0x14 + 4 * l)[0]; dim, n = res.u(o, 2); p, voci = o + 8, []
        for _ in range(n):
            k = res.u(p)[0]; assert k % 4 == 0
            voci.append(res.d[p + 4:p + 4 + k]); p += 4 + k
        assert p - o == dim
        tot = sum(map(len, voci)); vecchio = voci[SCARTO].decode("utf-16-le").split("\0")[0]
        for nomi in (NOMI, NOMI[:2] + ["Y2K"]):
            for i, t in zip(sn.TESTI, nomi): voci[i] = cod(t)
            resto = tot - sum(len(v) for i, v in enumerate(voci) if i != SCARTO)
            if resto >= 4: break
        else: raise AssertionError(f"lingua {l}: spazio insufficiente")
        if nomi is not NOMI: corti.append(l)
        voci[SCARTO] = cod(vecchio[:resto // 2 - 1]).ljust(resto, b"\0")
        b = b"".join(struct.pack("<I", len(v)) + v for v in voci); assert len(b) == dim - 8
        d[o + 8:o + dim] = b
    return bytes(d), corti


# Pause fisse di Samsung, "addiu a0, zero, ms": {indirizzo: (originale, corta, dove)}. Misurate e provate in RAM con misura_menu.py
PAUSE = {0x80738410: (100, 20, "cambio modo: schermo spento prima di smontare la schermata"),
         0x8072FE30: (70, 10, "anteprima ferma, poi c'e' gia' l'attesa della conferma"),
         0x807580C0: (50, 10, "apertura di MENU, dopo la conferma del modo"),
         0x807B1F20: (50, 10, "voci di MENU con l'anteprima dietro, dopo la conferma del modo"),
         0x80739DB4: (500, 150, "ritorno all'anteprima: schermo nero mentre l'esposizione si assesta"),
         0x80345858: (100, 20, "foto: dopo aver posizionato la finestra"),
         0x80344A94: (200, 20, "foto successiva: dopo averla mostrata"),
         0x80344AB8: (200, 20, "foto precedente: dopo averla mostrata")}
BIP = 0x80728518                        # AF_SetAFSoundBeep, "addiu a1, zero, 1": 1 = aspetta la fine del bip, 0 = lo lascia suonare


def menu_svelti():
    return {}, {**{a: (0x24040000 | o, 0x24040000 | k) for a, (o, k, _) in PAUSE.items()}, BIP: (0x24050001, 0x24050000)}


def tutto(leggi32, chiave, res, stili=sn.costruisci, tappa=6):
    """Le modifiche fino alla tappa, uguali per l'immagine e per la prova in RAM: zona libera, agganci, nomi, valori attesi."""
    cava, ganci, nomi = stili(leggi32, chiave) if tappa >= 2 else ({}, {}, []); attese = dict(sn.ATTESE) if tappa >= 2 else {}
    def libero(inizio, fine): return max([a + 4 for a in cava if inizio <= a < fine], default=inizio)
    tardi, presto = lambda: libero(sn.CAVA, sn.FINE_CAVA), lambda: libero(sn.PRESTO, sn.FINE_PRESTO)
    ingressi = {}
    def con_raw(fn): codice, nuovi, e = raw(tardi(), presto(), leggi32, chiave, res, fn); ingressi.update(e); return codice, nuovi
    passi = (lambda: iso6400(tardi()), None, (lambda: con_raw(False)) if tappa == 3 else None, lambda: con_raw(True), lambda: usb(tardi()), (lambda: velocita(presto())) if tappa in (6, 7) else None, menu_svelti if tappa == 7 else None, lambda: manuale(tardi(), presto(), leggi32, chiave, res, ingressi))
    for t, f in enumerate(passi[:tappa], 1):
        if not f: continue
        codice, nuovi = f(); ripresi = set(nuovi) & set(ganci)
        assert all(any(x <= a < y for x, y in sn.ZONE) for a in codice) and not set(codice) & set(cava) and ripresi <= (IN_COMUNE if t == 8 else set())
        cava |= codice; ganci |= {a: n for a, (_, n) in nuovi.items()}; attese |= {a: v for a, (v, _) in nuovi.items()}
    parti_in_ordine(cava, ganci)
    return cava, ganci, nomi, attese


def costruisci(tappa=6):
    orig = originale(); d = bytearray(orig)
    leggi32 = lambda a: struct.unpack_from("<I", orig, posizione(a))[0]
    res = pw_res.Res(str(RADICE / "analisi/risorse/PW_RES.BIN"))
    assert orig[RISORSE:RISORSE + len(res.d)] == res.d, "risorse in posizione inattesa"
    chiavi = {v: h for h, v in reversed(res.hash())}
    # I nomi in RAM servono solo al caricatore USB; qui stanno nelle risorse, le copie restano inutilizzate.
    cava, ganci, _, attese = tutto(leggi32, lambda t: chiavi[t], res, tappa=tappa)
    for a, v in attese.items(): assert leggi32(a) == v, f"{a:#x}: {leggi32(a):#x}"
    parole = {**cava, **ganci}
    for a, w in parole.items(): struct.pack_into("<I", d, posizione(a), w & 0xFFFFFFFF)
    nuove, corti = testi(res) if tappa >= 2 else (res.d, []); d[RISORSE:RISORSE + len(nuove)] = nuove
    assert len(d) == len(orig)
    return orig, bytes(d), parole, corti


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--tutte"]): sys.exit(__doc__)
    for t in TAPPE if sys.argv[1:] else (7,):
        orig, d, parole, corti = costruisci(t); f = uscita(t)
        f.parent.mkdir(exist_ok=True); f.write_bytes(d)
        print(f"{f.name}: {len(d)} byte, {sum(a != b for a, b in zip(orig, d))} diversi, {len(parole)} parole di codice e tabelle")
        print("  sha256", hashlib.sha256(d).hexdigest(), "| lingue con il terzo nome abbreviato:", corti)
