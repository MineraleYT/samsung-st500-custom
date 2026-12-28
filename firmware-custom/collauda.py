#!/usr/bin/env python3
"""Collauda l'immagine custom in un emulatore MIPS, confrontandola con l'originale. Non usa la macchina.

  python3 firmware-custom/collauda.py [TAPPA]      1 ISO, 2 look, 3 RAW nella barra, 5 RAW in Fn e USB, 6 velocita', 7 menu svelti (predefinita), 8 Manuale
"""
import struct, sys
from pathlib import Path
RADICE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(RADICE / "firmware-custom"), str(RADICE / "local-research/strumenti-analisi/pylib")]
sys.dont_write_bytecode = True
import costruisci as co
from unicorn import Uc, UC_ARCH_MIPS, UC_MODE_MIPS32, UC_MODE_LITTLE_ENDIAN, UcError
from unicorn.mips_const import *

SYS, MODO, REC = 0x80006A90, 0x80006FF2, 0x800602F8
STRUTT, PILA, FINE = 0x81800000, 0x81700000, 0x81900000
MENU = 0x80765D58


class Mac:
    def __init__(s, d):
        s.u = u = Uc(UC_ARCH_MIPS, UC_MODE_MIPS32 | UC_MODE_LITTLE_ENDIAN); u.mem_map(0, 0x2000000)
        for va, o, n, _ in co.segmenti(): u.mem_write(va & 0x1FFFFFFF, d[o:o + n])
    def w(s, a, b): s.u.mem_write(a & 0x1FFFFFFF, b)
    def r(s, a, n): return bytes(s.u.mem_read(a & 0x1FFFFFFF, n))
    def h(s, a, v): s.w(a, struct.pack("<H", v))
    def config(s, e, v): s.h(REC + 10 * e, v)
    def vai(s, da, fino, passi=200000, **reg):
        for k, v in dict(sp=PILA, ra=FINE, **reg).items(): s.u.reg_write(globals()["UC_MIPS_REG_" + k.upper()], v)
        if isinstance(fino, int):
            s.u.emu_start(da, fino, count=passi); pc = s.reg("PC")
            assert pc == fino, f"da {da:#x}: fermo a {pc:#x}"
            return pc
        # Piu' arrivi possibili: un'istruzione per volta
        pc = da
        for _ in range(passi):
            if pc in fino: return pc
            s.u.emu_start(pc, 0, count=1); pc = s.reg("PC")
        raise AssertionError(f"da {da:#x}: fermo a {pc:#x}")
    def reg(s, n): return s.u.reg_read(globals()["UC_MIPS_REG_" + n]) & 0xFFFFFFFF


def menu(m, tipo, iso=0, stile=0, regola=2):
    for k in (0x22, 0x24, 0x26): m.h(SYS + k, regola)      # contrasto e saturazione, 2 = centro
    m.h(SYS + 0x8A, iso); m.h(SYS + 0xDC, stile); m.w(STRUTT, bytes(0x200))
    m.vai(MENU, FINE, a0=STRUTT, a1=tipo)
    b = m.r(STRUTT, 0x200); n, sel = struct.unpack_from("<2h", b, 4)
    return b, n, sel, list(struct.unpack_from(f"<{n}i", b, 0x50)) if 0 <= n <= 15 else None


def prova(nome, ok):
    print(("ok   " if ok else "ERRORE  ") + nome); esiti.append(ok)


esiti = []
TAPPA = int(sys.argv[1]) if len(sys.argv) > 1 else 7
VOCE = co.RAW_BARRA if TAPPA == 3 else co.RAW_FN
orig, nuovo, parole, _ = co.costruisci(TAPPA); print("versione", co.TAPPE[TAPPA])
prova("il file in uscita coincide con la costruzione", co.uscita(TAPPA).exists() and co.uscita(TAPPA).read_bytes() == nuovo)
diversi = [i for i in range(len(orig)) if orig[i] != nuovo[i]]
prova("primo MB, intestazioni e secondo avvio identici", diversi[0] >= 0x102BD4)
r0, r1 = co.RISORSE, co.RISORSE + 3582640
amm = {co.posizione(a) + k for a in parole for k in range(4)}
prova("nessun byte cambiato fuori dal previsto", all(i in amm or r0 <= i < r1 for i in diversi))
res = [i for i in diversi if i < 0x1A0240]
prova(f"parte residente: {len(res)} byte cambiati (limite degli stili)", len(res) == (TAPPA >= 2))

# Testi, letti con lo stesso algoritmo di StringMgr_LoadChunk
import tempfile
with tempfile.TemporaryDirectory() as t:
    f = Path(t) / "r.bin"; f.write_bytes(nuovo[r0:r1]); B = co.pw_res.Res(str(f))
A = co.pw_res.Res(str(RADICE / "analisi/risorse/PW_RES.BIN")); T = set(co.sn.TESTI) | {co.SCARTO} if TAPPA >= 2 else set()
prova("26 lingue: cambiano solo i testi previsti", all({i for i, (x, y) in enumerate(zip(A.testi(l), B.testi(l))) if x != y} <= T
      and len(B.testi(l)) == 895 for l in range(26)))
if TAPPA >= 2: prova("nomi in inglese e italiano", all([B.testi(l)[i] for i in co.sn.TESTI] == co.NOMI for l in (0, 5)))

o, m = Mac(orig), Mac(nuovo)
ug, saltati, fatti = True, [], 0
for t in range(1, 0x2A):
    if t in (0xD,) + (0x15,) * (TAPPA >= 2) + (VOCE,) * (TAPPA >= 3) + (3, 4) * (TAPPA == 8): continue
    try: a = menu(o, t)[0]
    except (UcError, AssertionError): saltati.append(hex(t)); continue
    ug &= a == menu(m, t)[0]; fatti += 1
prova(f"{fatti} altri menu identici all'originale (non emulabili: {saltati or 'nessuno'})", ug and fatti >= 30)
def scelte(t, f): m.h(co.SCELTA_T, t); m.h(co.SCELTA_F, f)
scelte(co.MARCA + 12, co.MARCA + 3)
if TAPPA == 8: prova("Manuale: 12 tempi e 3 diaframmi, da Auto; scelta non valida = Auto", all(
    menu(m, t)[1:] == (n, 0, list(range(1, n + 1))) for t, n in ((4, 12), (3, 3))))
def evidenzia(t, n):
    for i in range(n):
        scelte(*(co.MARCA + i,) * 2)
        if menu(m, t)[2] != i: return False
    return True
if TAPPA == 8: prova("ogni tempo e ogni diaframma evidenzia la sua voce", evidenzia(4, 12) and evidenzia(3, 3))
prova("originale: 8 voci ISO", menu(o, 0xD)[1] == 8)
prova("custom: 9 voci ISO", menu(m, 0xD)[3] == list(range(1, 10)))
prova("ogni ISO evidenzia la sua voce", all(menu(m, 0xD, iso=i)[2] == i for i in range(9)))
if TAPPA >= 2: prova("custom: 13 stili, i primi 10 come prima", menu(m, 0x15)[3] == list(range(1, 14)) and menu(o, 0x15)[3] == list(range(1, 11)))
so, sn_ = menu(o, 0x15, regola=0)[3], menu(m, 0x15, regola=0)[3]
if TAPPA >= 2: prova(f"con contrasto o saturazione regolati: {len(sn_)} stili, {len(so)} originali", sn_ == so + [11, 12, 13])
if TAPPA >= 2: prova("ogni stile evidenzia la sua voce", all(menu(m, 0x15, stile=i)[2] == i for i in range(13)))

# RAW: IPC_DebugProc arriva a salvare (802042C8), a non fare niente di nuovo (80203A04) o a caricare (80203EB4)
def salva(x, voce, liberi, ipc_d):
    x.config(co.RAW_CONFIG, voce); x.w(co.SPAZIO, struct.pack("<Q", liberi)); x.w(0x802081BC, struct.pack("<I", ipc_d))
    return x.vai(0x80204500, (0x802042C8, 0x80203A04, 0x80203EB4), a0=0x81234560, a1=0x81234570), x.reg("A0" if ipc_d or voce else "A1"), x.reg("SP")
MB = 1 << 20; quanti = (0, 39 * MB, 40 * MB, 900 * MB, 4095 * MB, 4096 * MB, 30000 * MB)
prova("originale: la voce 0x9E non fa niente", len({salva(o, v, q, 0)[0] for v in (0, 1) for q in quanti}) == 1)
if TAPPA >= 3:
    prova("RAW spento: tutto come prima, anche con ipc_d", all(salva(m, 0, q, i)[:2] == salva(o, 0, q, i)[:2] for q in quanti for i in (0, 1, 2)))
    prova("RAW acceso: salva se ci sono almeno 40 MB, altrimenti solo JPEG", all(salva(m, 1, q, 0)[0] == (0x802042C8 if q >= 40 * MB else 0x80203A04) for q in quanti))
    prova("RAW acceso: il salvataggio riceve gli stessi dati", salva(m, 1, 900 * MB, 0)[:2] == salva(o, 1, 900 * MB, 1)[:2])
    def voce(v): m.config(co.RAW_CONFIG, v); return menu(m, VOCE)[1:]
    prova("menu RAW: due voci, evidenziata quella attiva", all(voce(v) == (2, v, [1, 2]) for v in (0, 1)))
    prova("impostazione RAW: da 0 a 1, di fabbrica spenta", struct.unpack("<5H", m.r(REC + 10 * co.RAW_CONFIG, 10))[1:4] == (0, 1, 0))

# Controllo USB: dal controllo di GetCurrentModeStatus in poi
def wdm(x, file, usb, modo):
    x.w(co.WDM, bytes(4)); x.config(0x18, usb); x.h(MODO, modo)
    x.vai(0x80740ED0, 0x80740D28, s0=file); return x.r(co.WDM, 2) == b"\1\1"
casi = [(f, u, k) for f in (0, 1) for u in (0, 1, 2) for k in (3, 0x23)]
prova("originale: controllo solo con il file", all(wdm(o, f, u, k) == (f == 1 and k == 0x23) for f, u, k in casi))
if TAPPA >= 5: prova("custom: controllo con il file o con USB su Computer", all(wdm(m, f, u, k) == ((f == 1 or u == 1) and k == 0x23) for f, u, k in casi))
def pc(x, attivo, usb):
    x.w(co.WDM, bytes((0, attivo, 0, 0))); x.config(0x18, usb)
    return x.vai(0x8032DB9C, (0x8032DC74, 0x8032DCB0, 0x8032DBD0), s1=1)
rami = {0: 0x8032DBD0, 1: 0x8032DC74, 2: 0x8032DCB0}
prova("collegamento normale invariato", all(pc(x, 0, u) == rami[u] for x in (o, m) for u in rami))
if TAPPA >= 5: prova("con il controllo attivo nessun altro collegamento", all(pc(m, 1, u) == rami[0] for u in rami))

# Salvataggio del RAW, dal file aperto (80204394) all'uscita: 802044D4 = informazioni finali, 802043B0 = errore
def file_raw(x, larg, alt, passo, guasto=None):
    """Restituisce uscita, byte scritti e numero di chiamate. guasto = chiamata che fallisce."""
    P, B = 0x81400000, 0x81410000; b = bytes((i * 7 + (i >> 8) * 13 + (i >> 16)) & 255 for i in range(passo * alt)); x.w(B, b); x.w(P, struct.pack("<4I", larg, alt, passo, B))
    pc, scritti, n = 0x80204394, [], 0
    for k, v in dict(S1=0x1234, S3=P, S4=0x5678, SP=PILA).items(): x.u.reg_write(globals()["UC_MIPS_REG_" + k], v)
    for _ in range(400000):
        if pc in (0x802044D4, 0x802043B0): return pc, b"".join(scritti), n, x.reg("SP"), x.reg("S1"), x.reg("S3"), x.reg("S4") if pc == 0x802044D4 else 0
        if pc == 0x8017AFBC:
            assert x.reg("A0") == 0x1234; n += 1; ok = n != guasto
            if ok: scritti.append(x.r(x.reg("A1"), x.reg("A2")))
            for k in "V1 A0 A1 A2 A3 T0 T1 T2 T3 T4 T5 T6 T7 T8 T9".split(): x.u.reg_write(globals()["UC_MIPS_REG_" + k], 0xDEADBEEF)
            x.u.reg_write(UC_MIPS_REG_V0, int(ok)); pc = x.reg("RA"); continue
        if pc == 0x801BB020: pc = x.reg("RA"); continue
        x.u.emu_start(pc, 0, count=1); pc = x.reg("PC")
    raise AssertionError(f"fermo a {pc:#x}")
if TAPPA in (6, 7):
    misure = ((368, 285), (368, 128), (16, 1), (16, 64), (40, 65))
    due = [(file_raw(o, a, b, 2 * a), file_raw(m, a, b, 2 * a)) for a, b in misure]
    prova(f"file RAW identico, chiamate da {due[0][0][2]} a {due[0][1][2]}", all(x[:2] == y[:2] and x[3:] == y[3:] and x[0] == 0x802044D4 for x, y in due) and [y[2] for _, y in due] == [-(-b // 64) for _, b in misure])
    prova("righe distanziate: una per volta come prima", file_raw(m, 40, 130, 96) == file_raw(o, 40, 130, 96))
    prova("scrittura fallita: stesso errore di prima, anche all'ultimo blocco", all(file_raw(m, 368, 285, 736, g)[0] == 0x802043B0 for g in (1, 3, 5)) and file_raw(o, 368, 285, 736, 2)[0] == 0x802043B0)
    def nome_raw(x, esistono, numero, dir_ok):
        """Percorsi aperti in scrittura da IPC_RawSave, eseguita fino a ogni file aperto; il registro delle chiamate e' simulato."""
        aperti, letti, chiusi, pc = [], 0, 0, 0x80204300; PER = 0x18 + PILA; x.w(PER, bytes(0x40))
        for k, v in dict(SP=PILA, S3=0x81400000, S4=0).items(): x.u.reg_write(globals()["UC_MIPS_REG_" + k], v)
        x.config(4, 100); x.config(6, numero)
        for _ in range(30000):
            if pc in (0x80204394, 0x80204474): return aperti, letti - chiusi, pc == 0x80204394 and x.reg("S1"), x.reg("SP") == PILA and x.reg("S0") == 100
            esito = None
            if pc == 0x800522C4: esito = 0
            elif pc == 0x8017BD78: x.w(x.reg("A1"), b"\0\0PHOTO\0"); esito = dir_ok
            elif pc == 0x801BB3B8: x.w(x.reg("A0"), b"i:\\DCIM\\%03dPHOTO\\RAW_%04d.srw\0" % (x.reg("A2"), struct.unpack("<I", x.r(x.reg("SP") + 0x10, 4))[0])); esito = 0
            elif pc == 0x8017AA8C:
                q = x.r(x.reg("A0"), 40).split(b"\0")[0].decode(); n = int(q[-8:-4]); assert q == rf"i:\DCIM\100PHOTO\RAW_{n:04d}.srw", q
                if x.reg("A1") == 0: esito = 0x7000 if n in esistono else 0; letti += esito != 0
                else: assert x.reg("A1") == 6; aperti.append(n); esito = 0x9000
            elif pc == 0x8017AC24: assert x.reg("A0") == 0x7000; chiusi += 1; esito = 1
            if esito is not None:
                for k in "V1 A0 A1 A2 A3 T0 T1 T2 T3 T4 T5 T6 T7 T8 T9".split(): x.u.reg_write(globals()["UC_MIPS_REG_" + k], 0xDEADBEEF)
                x.u.reg_write(UC_MIPS_REG_V0, esito); pc = x.reg("RA"); continue
            x.u.emu_start(pc, 0, count=1); pc = x.reg("PC")
        raise AssertionError(hex(pc))
    nomi = [((), 88, 89), ({89}, 88, 90), ({89, 90}, 88, 91), ({199}, 198, 200), ({1999, 2000}, 1998, 2001), ({9999}, 9998, 0), (set(range(1, 200)), 0, 50)]
    prova("nome del RAW: sempre uno libero, due foto di fila non si uniscono", all(nome_raw(m, set(q), n, d) == ([a], 0, 0x9000, True) for q, n, a in nomi for d in (0, 1)))
    prova("originale: con due foto di fila il nome e' lo stesso", nome_raw(o, {89}, 88, 0)[0] == [89])
    def dopo(modo, sysset, stile, tono):
        """Chiamate fatte dal salvataggio in poi, con i registri sporcati da ognuna."""
        m.h(0x80006B6C, sysset); m.h(MODO, modo); visti, pc = [], 0x80204558; m.w(PILA - 0x20, bytes(0x40)); m.w(PILA - 0x20 + 0x10, struct.pack("<3I", 0x111, 0x222, FINE))
        m.u.reg_write(UC_MIPS_REG_SP, PILA - 0x20); m.u.reg_write(UC_MIPS_REG_A0, 0x81234560); m.u.reg_write(UC_MIPS_REG_A1, 0x81234570)
        esiti_ = {0x802042C8: 1, 0x801E4ECC: 0, 0x801C5C64: stile, 0x801C5CF4: tono, 0x801BCF64: 0}
        for _ in range(300):
            if pc == FINE: return visti, x_ok(m)
            if pc in esiti_:
                visti.append((pc, x_a(m)) if pc in (0x802042C8, 0x801BCF64) else pc)
                for k in "V1 A0 A1 A2 A3 T0 T1 T2 T3 T4 T5 T6 T7 T8 T9".split(): m.u.reg_write(globals()["UC_MIPS_REG_" + k], 0xDEADBEEF)
                m.u.reg_write(UC_MIPS_REG_V0, esiti_[pc]); pc = m.reg("RA"); continue
            m.u.emu_start(pc, 0, count=1); pc = m.reg("PC")
        raise AssertionError(hex(pc))
    x_a, x_ok = lambda x: (x.reg("A0"), x.reg("A1")), lambda x: x.reg("SP") == PILA and x.reg("S0") == 0x111 and x.reg("S1") == 0x222
    R, C, ST, TO, G = 0x802042C8, 0x801E4ECC, 0x801C5C64, 0x801C5CF4, 0x801BCF64; dati = (R, (0x81234560, 0x81234570))
    prova("dopo il RAW: colori e curva della foto ricaricati, come fa Samsung prima", dopo(3, 1, 7, 2) == ([dati, C, ST, (G, (1, 7))], True)
          and dopo(3, 0, 7, 2) == ([dati, C, (G, (0, 0))], True) and dopo(6, 1, 7, 2) == ([dati, C, TO, (G, (2, 2))], True))
    def buio(x, tv, temp=90, sv=112, giorno=0):
        x.w(0x80A78E7C, bytes(0x40)); x.h(0x80A78E7C + 0x18, giorno); x.h(0x80A78E7C + 0x2C, temp); x.h(0x81400000, tv & 0xFFFF)
        x.w(0x80A79DCC + 0x80, struct.pack("<8h", tv, 59, sv, 0, 0, tv, 8, 0))
        x.u.reg_write(UC_MIPS_REG_S1, 0x81400000); x.u.reg_write(UC_MIPS_REG_S0, 0); x.u.reg_write(UC_MIPS_REG_SP, PILA); pc = 0x801C2810
        for _ in range(300):
            if pc == 0x801C2858: return x.reg("S0")
            x.u.emu_start(pc, 0, count=1); pc = x.reg("PC")
        raise AssertionError(hex(pc))
    prova("doppia ripresa: prima oltre 1/4 s, ora oltre 1/2 s", all(buio(o, v) == (v < 32) and buio(m, v) == (v < 16) for v in range(-80, 180)))
    prova("doppia ripresa: regole di temperatura e scena notturna invariate", all(buio(o, v, k, sv) == buio(m, v, k, sv) for v in (32, 64, 100) for k in (60, 69, 70, 71) for sv in (100, 127, 128, 150))
          and all(buio(o, v, giorno=1) == buio(m, v, giorno=1) for v in (16, 31, 32, 33)))
if TAPPA == 7:
    prima = co.costruisci(6)[1]; dove = {co.posizione(a) for a in (*co.PAUSE, co.BIP)}
    prova("rispetto alla 0.7 cambiano solo 8 pause e l'attesa del bip", {i & ~3 for i in range(len(nuovo)) if nuovo[i] != prima[i]} == dove and len(dove) == 9)
    def pausa(x, a):
        """Millisecondi passati a OsThreadSleepMS dalla chiamata che usa la parola in a."""
        w = [struct.unpack("<I", x.r(a + d, 4))[0] for d in (-4, 4)]; sonno = 0x800395F8
        da = a - 4 if w[0] == 3 << 26 | (sonno >> 2) & 0x3FFFFFF else a
        x.vai(da, sonno, passi=5); return x.reg("A0")
    prova("ogni pausa arriva a OsThreadSleepMS con il valore nuovo", all((pausa(o, a), pausa(m, a)) == (v, n) for a, (v, n, _) in co.PAUSE.items()))
    def bip(x, tasto):
        for a in (0x80084140, 0x80084144): x.w(a, struct.pack("<I", 0x800 if tasto else 0))
        p = x.vai(0x807284E8, (0x8071EA18, FINE), a0=1); return p, p == 0x8071EA18 and (x.reg("A0"), x.reg("A1"))
    prova("bip: stesso suono, senza attesa; tasto gia' lasciato = niente, come prima", bip(o, 1) == (0x8071EA18, (1, 1)) and bip(m, 1) == (0x8071EA18, (1, 0)) and bip(o, 0) == bip(m, 0) == (FINE, False))
print(f"\n{sum(esiti)} prove superate su {len(esiti)}"); sys.exit(not all(esiti))
