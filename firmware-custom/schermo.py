#!/usr/bin/env python3
r"""Fa girare sul Mac l'interfaccia vera del firmware e disegna lo schermo. Non usa la macchina.

  uv run --no-project --python cpython-3.12-macos-x86_64 --with unicorn==2.1.4 --with setuptools \
    python firmware-custom/schermo.py CARTELLA [TAPPA]      prova menu, tocchi ed esposizione e disegna le schermate in PNG

Serve il Python x86_64: la versione arm64 di unicorn si blocca a meta' disegno.

Usa il codice, i menu e le immagini dell'immagine custom. Sistema operativo, suoni e sensori sono finti.
"""
import re, struct, sys, zlib
from pathlib import Path
RADICE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(RADICE / "firmware-custom"), str(RADICE / "local-research/strumenti-analisi")]
sys.dont_write_bytecode = True
import costruisci as co
from unicorn import Uc, UcError, UC_ARCH_MIPS, UC_MODE_MIPS32, UC_MODE_LITTLE_ENDIAN
from unicorn.mips_const import *

RIS, PILA, FINE, HEAP = 0x81200000, 0x81700000, 0x81900000, 0x81A00000
SCHERMO, W, H = 0x809E75AC, 960, 240
LIV1, LIV2, ISTANZA = 0x80A6E660, 0x80A6E76C, 0x80084230     # menu di primo e secondo livello, gSWInstance


def simboli():
    from funz import carica
    return {n: a for n, (a, _) in carica(str(RADICE / "local-research/strumenti-analisi/p.c")).items()}


class Schermo:
    def __init__(s, img):
        s.u = u = Uc(UC_ARCH_MIPS, UC_MODE_MIPS32 | UC_MODE_LITTLE_ENDIAN); u.mem_map(0, 0x20000000)     # anche i registri, come memoria vuota
        for va, o, n, _ in co.segmenti(): u.mem_write(va & 0x1FFFFFFF, img[o:o + n])
        s.N = simboli()
        s.w(RIS, img[co.RISORSE:co.RISORSE + 3582640])
        s.finto("DirectPoolAllocEx", HEAP)
        for n in ("AppMgr_Printf", "printf", "fprintf", "HapticSound_Play", "OsThreadSleepMS",
                  "AppCreateHCETimer", "UpdateDateTime", "Front_LCD_Make_Black_Status", "Front_LCD_Self_Timer_Action", "TSP_ThreadPause"):
            if n in s.N: s.finto(n, 0)
        s.chiama("set_heap_memory", 1)
        i = s.chiama("AppMgr_CreateInstance", RIS, 3); assert i
        s.ist = i
        s.chiama("OSDMgr_SetBitDepth", i, 8); s.chiama("OSDMgr_SetFrameSize", i, W, H); s.chiama("OSDMgr_SetFrameBuffer", i, SCHERMO)
        s.chiama("OSDMgr_SetBackColor", i, 0)
        s.w(ISTANZA, struct.pack("<I", i))
    def finto(s, nome, v):
        """La funzione restituisce subito v: lui v0 / ori v0 / jr ra."""
        s.finto_a(s.N[nome], v)
    def testo(s, i):
        a = s.chiama("StringMgr_GetStaticString", s.ist, i)
        return s.r(a, 400).decode("utf-16-le", "replace").split("\0")[0] if a else None
    def finto_a(s, a, v):
        s.w(a, struct.pack("<4I", 0x3C020000 | v >> 16, 0x34420000 | v & 0xFFFF, 0x03E00008, 0)); s.u.ctl_flush_tb()     # senza, resta il codice gia' tradotto
    def w(s, a, b): s.u.mem_write(a & 0x1FFFFFFF, bytes(b))
    def r(s, a, n): return bytes(s.u.mem_read(a & 0x1FFFFFFF, n))
    def r32(s, a): return struct.unpack("<I", s.r(a, 4))[0]
    def h(s, a, v): s.w(a, struct.pack("<H", v))
    def reg(s, n): return s.u.reg_read(globals()["UC_MIPS_REG_" + n]) & 0xFFFFFFFF
    def chiama(s, f, *a, passi=80_000_000):
        u = s.u; pc = s.N[f] if isinstance(f, str) else f
        for r, v in zip((UC_MIPS_REG_A0, UC_MIPS_REG_A1, UC_MIPS_REG_A2, UC_MIPS_REG_A3), a): u.reg_write(r, v & 0xFFFFFFFF)
        u.reg_write(UC_MIPS_REG_SP, PILA); u.reg_write(UC_MIPS_REG_RA, FINE)
        for k, v in enumerate(a[4:]): s.w(PILA + 16 + 4 * k, struct.pack("<I", v))
        try: u.emu_start(pc, FINE, count=passi)
        except UcError as e: raise RuntimeError(f"{f}: {e} a {s.reg('PC'):#x} {s.pila()}") from None
        if s.reg("PC") != FINE: raise RuntimeError(f"{f}: fermo a {s.reg('PC'):#x}, ra {s.reg('RA'):#x}")
        return s.reg("V0")
    def pila(s):
        import bisect
        L = sorted((a, n) for n, a in s.N.items()); q = []
        for v in [s.reg("RA")] + [s.r32(s.reg("SP") + 4 * k) for k in range(300)]:
            i = bisect.bisect(L, (v, "~")) - 1
            if 0x80084B20 <= v < 0x808F0000: q.append(f"{L[i][1]}+{v - L[i][0]:#x}")
        return " < ".join(q[:14])
    def foto(s, f, sfondo=(92, 104, 96)):
        p = s.r(s.chiama("OSDMgr_GetPalette", s.ist), 1024); b = s.r(SCHERMO, W * H)
        T = [sfondo if i == 0 else (p[4 * i + 2], p[4 * i + 1], p[4 * i]) for i in range(256)]
        co.pw_res.png(str(f), W, 2 * H, b"".join(bytes(v for x in b[y // 2 * W:(y // 2 + 1) * W] for v in T[x]) for y in range(2 * H)))


SYS, MODO, LIV = 0x80006A90, 0x80006FF2, 0x801DAFE4


def prepara(img):
    s = Schermo(img); s.h(MODO, 3)
    for k in (0x22, 0x24, 0x26): s.h(SYS + k, 2)
    return s


def menu(s):
    s.chiama("ui_osd_draw_capture", 1); s.w(LIV1, b"\2\0\0\0"); s.chiama("ui_osd_draw_capture_changed_menu")


def scelte(s): return tuple(v - co.MARCA for v in struct.unpack("<2H", s.r(co.SCELTA_T, 4)))


def esposizione(s, t, f, iso=0, ev=140, zoom=0, flash=0, modo=3, scena=1):
    """Il calcolo vero dello scatto: tempo (Tv), diaframma e ISO in uscita, in unita' interne."""
    s.h(MODO, modo); s.w(LIV, struct.pack("<I", scena)); s.h(co.SCELTA_T, co.MARCA + t); s.h(co.SCELTA_F, co.MARCA + f)
    s.h(SYS + 0x8A, iso); s.h(SYS + 0x14, flash); s.finto("AeGetSystemOZoomStep", zoom)
    s.chiama("AeUpdateSysInfo"); s.w(0x81800000, bytes(64)); s.chiama("AeCalcCaptureMain", ev, 0x81800000)
    return struct.unpack("<3h", s.r(0x81800000, 6))


def prove_raw(img, prova, cartella):
    """La voce RAW, toccando lo schermo come farebbe l'utente: menu, seconda pagina, RAW, On, poi Off."""
    s = prepara(img); cfg = 0x800602F8 + 10 * co.RAW_CONFIG; vale = lambda: struct.unpack("<H", s.r(cfg, 2))[0]
    tutte = lambda: s.r(0x800602F8, 10 * 0x9E) + s.r(cfg + 10, 200)
    def tocca(x, y): s.chiama("UI_Capture_Function", 1, x, y); s.chiama("UI_Capture_Function", 0, x, y)
    def apri(f):
        menu(s)
        for g, v in (("UI_Set_Capture_State", 2), ("UI_Set_Function_State", 2), ("UI_Set_Function_Item", 0)): s.chiama(g, v)
        n = struct.unpack("<h", s.r(LIV1 + 4, 2))[0]; tipi = struct.unpack(f"<{n}i", s.r(LIV1 + 0x10, 4 * n)); k = tipi.index(co.RAW_BARRA) - 10
        for _ in range(k // 5 if f == "spento" else 0): tocca(808, 217)      # poi il menu resta sulla stessa pagina
        s.foto(cartella / f"raw-{f}-1.png"); tocca(265 + 108 * (k % 5), 217); s.foto(cartella / f"raw-{f}-2.png")
        return struct.unpack("<2h", s.r(LIV2 + 4, 4))
    prima = tutte()
    a = apri("spento"); v0 = vale(); tocca(535, 177); v1 = vale()
    b = apri("acceso"); tocca(425, 177); v2 = vale()
    prova(f"RAW: elenco Off/On, tocco su On e poi su Off ({a}, {v0}, {v1}, {b}, {v2})", (a, v0, v1, b, v2) == ((2, 0), 0, 1, (2, 1), 0))
    prova("RAW: nessun'altra impostazione cambia", tutte() == prima)


def prove_fn(orig, img, prova, cartella):
    """RAW in MENU > Fn: elenco in ogni modo, poi i tocchi dell'utente: pagina 2, RAW, On; di nuovo, Off."""
    setup, prec = 0x80A6E938, 0x80006FF0            # struttura di MENU, modo di scatto da cui si arriva
    def elenco(x, scheda, m):
        x.h(MODO, m); x.h(prec, m); x.w(setup, bytes(0x120)); x.w(setup + 0xFC, struct.pack("<2I", 2, scheda)); x.chiama("ui_make_menu_data_setup1", setup)
        b = x.r(setup, 0x120); n = struct.unpack_from("<h", b, 4)[0]
        return list(zip(struct.unpack_from(f"<{n}i", b, 0xC), struct.unpack_from(f"<{n}i", b, 0x5C)))
    o, s = prepara(orig), prepara(img); cfg = 0x800602F8 + 10 * co.RAW_CONFIG; vale = lambda: struct.unpack("<H", s.r(cfg, 2))[0]
    foto, giusti = [], True
    for v in (0, 1):
        s.h(cfg, v)
        for m in range(0x24):
            a, b = elenco(o, 5, m), elenco(s, 5, m); t = [x for x, _ in a]
            if 0x10 in t: k = t.index(0x11 if 0x11 in t else 0x10) + 1; a.insert(k, (co.RAW_FN, v + 1)); foto += [m] * v
            giusti &= a == b
    prova(f"MENU > Fn: RAW dopo Qualita' nei {len(foto)} modi foto, il resto invariato", giusti and 3 in foto)
    prova("le altre schede di MENU sono identiche", all(elenco(o, c, m) == elenco(s, c, m) for c in range(5) for m in (1, 3, 8, 0x18)))
    def fresco(v):
        x = prepara(img); x.h(prec, 3); x.h(cfg, v)
        # cambi di modo dell'hardware: qui rispondono subito
        for n, r in (("DestroyBG", 0), ("I43_SetMode", 0), ("HCE_WaitForCoachMode", 1), ("I43_SetStatisticsPattern", 0), ("HCE_SetVirtualHCEMode", 0)): x.finto(n, r)
        menu(x); x.chiama("ui_osd_set_setup_mode", 2); x.chiama("UI_Capture_State_Reset"); x.chiama("UI_Set_Capture_State", 3)
        x.chiama("UI_Set_Setup_State", 1); x.chiama("ui_osd_draw_setup", 1); return x
    esiti = []
    for v, nome, tasto in ((0, "spento", 535), (1, "acceso", 425)):
        s = fresco(v); prima = s.r(0x800602F8, 9000)
        def tocca(x, y): s.chiama("UI_Capture_Setup", 1, x, y); s.chiama("UI_Capture_Setup", 0, x, y)
        tocca(573, 220); s.foto(cartella / f"fn-{nome}-1.png"); tocca(500, 106); s.foto(cartella / f"fn-{nome}-2.png")
        e = struct.unpack("<2h", s.r(LIV2 + 4, 4)); tocca(tasto, 177); dopo = s.r(0x800602F8, 9000); k = 10 * co.RAW_CONFIG
        esiti.append((e, vale(), prima[:k] + prima[k + 2:] == dopo[:k] + dopo[k + 2:], s.chiama("UI_Get_Setup_State")))
    prova(f"MENU > Fn: tocco su On e su Off, nessun'altra impostazione cambia ({esiti})", esiti == [((2, 0), 1, True, 0), ((2, 1), 0, True, 0)])


def prove(cartella, tappa):
    esiti = []
    def prova(nome, ok): print(("ok   " if ok else "ERRORE  ") + nome, flush=True); esiti.append(bool(ok))
    print("versione", co.TAPPE[tappa]); orig, nuovo, _, _ = co.costruisci(tappa); o, s = prepara(orig), prepara(nuovo)

    # Le funzioni comuni agganciate rispondono come prima a tutto cio' che esisteva gia'
    chiavi = [k for k, _ in co.pw_res.Res(str(RADICE / "analisi/risorse/PW_RES.BIN")).hash()]
    p = [[x.chiama("AppMgr_GetHashValue", x.ist, k) for k in chiavi + [0, 1, 0x7A10FFFF, 0x7A120000, 0xFFFFFFFF]] for x in (o, s)]
    prova(f"{len(chiavi)} chiavi delle risorse invariate", p[0] == p[1])
    prova("895 testi invariati, a parte i tre nomi, e nessun testo ai numeri inesistenti", all(
        o.testo(i) == s.testo(i) for i in list(range(895)) + [895, 5000, 0x701F, 0x702B, 0x7032, 0x704F, 0x7053, 0x7FFF] if i not in set(co.sn.TESTI) | {co.SCARTO}))

    diversi, disegnati = [], []
    for m in range(0, 0x24):
        if m == 3 and tappa in (3, 7): continue
        q = []
        for x in (o, s):
            x.h(MODO, m); x.w(SCHERMO, bytes(W * H))
            try: menu(x); q.append(x.r(SCHERMO, W * H))
            except RuntimeError: q.append(None)
        if q[0] is None: continue
        if q[0] != q[1]: diversi.append(m)
        if len(set(q[0])) > 3: disegnati.append(m)
    prova(f"schermo identico all'originale nei modi che disegnano un menu: {disegnati} (diversi: {diversi or 'nessuno'})", len(disegnati) > 4 and not diversi)

    if tappa == 3: prove_raw(nuovo, prova, cartella)
    if tappa >= 4: prove_fn(orig, nuovo, prova, cartella)
    if tappa != 8: print(f"\n{sum(esiti)} prove superate su {len(esiti)}. Immagini in {cartella}"); return all(esiti)

    s = prepara(nuovo); menu(s); s.foto(cartella / "1-menu-auto.png")
    for f, v in (("UI_Set_Capture_State", 2), ("UI_Set_Function_State", 2), ("UI_Set_Function_Item", 0)): s.chiama(f, v)
    def tocca(x, y):
        s.chiama("UI_Capture_Function", 1, x, y); s.chiama("UI_Capture_Function", 0, x, y)
    tocca(265, 217); s.foto(cartella / "2-tempi.png")
    prova("tocco su TIME: elenco dei 12 tempi", struct.unpack("<h", s.r(LIV2 + 4, 2))[0] == 12)
    tocca(647, 177); prova("tocco su 1/125", scelte(s)[0] == icone_tempi().index("1/125") + 1)
    tocca(373, 217); s.foto(cartella / "3-diaframmi.png"); tocca(480, 177); prova("tocco sul diaframma aperto", scelte(s)[1] == 1)
    s.foto(cartella / "4-manuale.png")
    s.h(MODO, 3)
    giusti = 0
    for z in range(11):
        s.finto_a(co.ZOOM, z); menu(s)
        giusti += s.testo(co.IDX_F) == "F" + co.APERTI[z] and s.testo(co.IDX_F + 1) == "F" + co.CHIUSI[z]
    s.foto(cartella / "5-manuale-tele.png")
    prova("i testi dei diaframmi seguono le 11 posizioni dello zoom", giusti == 11)

    atteso = [16 * v for v in (10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0)]
    prova("Manuale: gli 11 tempi escono come scelti, con ogni luce, zoom e flash", all(
        esposizione(s, t + 1, f, 0, ev, z, fl)[0] == v for t, v in enumerate(atteso) for f in (1, 2) for ev in (40, 140, 240) for z in (0, 5, 10) for fl in (0, 1, 2)))
    a, b = (esposizione(s, 4, f)[1] for f in (1, 2)); prova(f"Manuale: diaframma aperto {2 ** (a / 32):.1f}, chiuso {2 ** (b / 32):.1f}", a < b)
    prova("Manuale: ogni ISO cambia la sensibilita'", (lambda v: v == sorted(set(v)))([esposizione(s, 4, 1, i)[2] for i in range(2, 9)]))
    evs = [(ev, i, fl) for ev in range(20, 260, 20) for i in range(9) for fl in range(3)]
    prova("tutto Auto: esposizione identica all'originale", all(esposizione(s, 0, 0, i, ev, 0, fl) == esposizione(o, 0, 0, i, ev, 0, fl) for ev, i, fl in evs))
    prova("valori sporchi in memoria valgono Auto", all(esposizione(s, t, f) == esposizione(o, 0, 0) for t, f in ((12, 3), (0xFF, 0xFF), (-0x5A00, -0x5A00), (0x7FFF, 1000))))
    prova("altri modi: le scelte non hanno effetto", all(esposizione(s, 4, 1, 0, ev, 0, 0, m, c) == esposizione(o, 4, 1, 0, ev, 0, 0, m, c)
          for m in (1, 2, 4, 5, 6, 7, 8, 9, 10) for c in (1, 2, 5, 9) for ev in (40, 140, 240)))
    print(f"\n{sum(esiti)} prove superate su {len(esiti)}. Immagini in {cartella}"); return all(esiti)


def icone_tempi(): return co.icone.TEMPI


if __name__ == "__main__":
    c = Path(sys.argv[1]); c.mkdir(parents=True, exist_ok=True); sys.exit(not prove(c, int(sys.argv[2]) if len(sys.argv) > 2 else 6))
