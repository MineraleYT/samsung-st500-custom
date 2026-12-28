#!/usr/bin/env python3
"""Convertitore di base per i file RAW_nnnn.srw della Samsung ST500.

Formato ricavato SOLO dal firmware 1008241 (IPC_RawSave 802042c8,
IPC_SaveDebugInfo), poi provato su file veri.
Il file ha i pixel riga per riga, 16 bit big-endian con 12 bit utili in alto,
e poi 400 byte di informazioni che iniziano con "IPCD".

Uso:
  raw_st500.py info  RAW_0001.srw            informazioni (va bene anche una JPEG della macchina)
  raw_st500.py dng   RAW_0001.srw [-o x.dng] DNG da aprire in un programma RAW
  raw_st500.py tiff  RAW_0001.srw [-o x.tif] TIFF a colori, 16 bit (serve numpy)
  raw_st500.py prova                         controllo interno con dati sintetici

Il file originale non viene mai modificato.
"""
import argparse
import array
import os
import struct
import sys
import tempfile

CODA = 400
# Codice nel blocco IPCD -> colore. 04 = verde sulla riga del rosso, 10 = sulla riga del blu.
CODICI = {0x01: "R", 0x04: "G", 0x10: "G", 0x40: "B"}
CFA_VALIDI = ("RGGB", "GBRG", "GRBG", "BGGR")

# Matrice colore del sensore nel firmware (801feba8), righe con somma 1024.
MATRICE = ((1350, -350, 24), (-126, 1455, -305), (83, -239, 1180))
# Matrice da RGB a YCbCr del firmware (801feb08), divisa per 512.
YCC = ((154, 300, 58), (-111, -210, 321), (340, -280, -60))
# Guadagni "luce diurna" con la taratura predefinita: solo riferimento per il DNG.
GUADAGNI_RIF = (351 / 256, 1.0, 564 / 256)

# Curve di tono: ingresso e uscita 0-4095.
CURVA_X = (0, 8, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512, 768, 1024,
           1536, 2048, 2560, 3072, 3584, 4095)
CURVA_0 = (0, 0, 14, 46, 94, 198, 296, 483, 648, 945, 1202, 1628, 1955, 2420,
           2770, 3290, 3600, 3800, 3939, 4030, 4095)
CURVA_70 = (161, 161, 177, 214, 270, 391, 505, 725, 898, 1183, 1412, 1755,
            1984, 2317, 2590, 3048, 3359, 3585, 3750, 3858, 3934)


class Errore(Exception):
    pass


# ---------------------------------------------------------------- lettura

def leggi_coda(b):
    """Interpreta il blocco IPCD (400 byte)."""
    if len(b) < CODA or b[:4] != b"IPCD":
        return None
    versione, lunghezza, larg, alt = struct.unpack_from("<IIHH", b, 4)
    cfa = "".join(CODICI.get(x, "?") for x in b[0x10:0x14])
    cam = 0x68
    s16 = lambda o: struct.unpack_from("<h", b, cam + o)[0]
    i32 = lambda o: struct.unpack_from("<i", b, cam + o)[0]
    return {
        "versione": versione, "lunghezza": lunghezza,
        "larghezza": larg, "altezza": alt,
        "cfa": cfa, "cfa_byte": b[0x10:0x14].hex(),
        "bit": b[0x15], "contenitore": b[0x16],
        "guadagni": struct.unpack_from("<4H", b, 0x60),   # R, G, B, G; 4096 = 1,0
        "modo": i32(4), "scena": i32(8), "contrasto": i32(0xC),
        "saturazione": i32(0x10), "nitidezza": i32(0x14),
        "Sv": s16(0x18), "Tv": s16(0x1A), "Av": s16(0x1C), "Lv": s16(0x1E),
        "flash": b[cam + 0x29], "stile": i32(0x2C), "effetto": i32(0x30),
        "indici": struct.unpack_from("<12I", b, 0x100),
    }


def trova_coda(dati):
    """Cerca un blocco IPCD plausibile, per esempio nel MakerNote di una JPEG."""
    p = dati.find(b"IPCD")
    while p >= 0:
        c = leggi_coda(dati[p:p + CODA])
        if c and c["lunghezza"] == CODA:
            return c, p
        p = dati.find(b"IPCD", p + 1)
    return None, -1


def apri_raw(nome, larg=None, alt=None, cfa=None):
    with open(nome, "rb") as f:
        dati = f.read()
    if dati[:2] == b"\xff\xd8":
        raise Errore("e' una JPEG: con questo file funziona solo il comando info")
    coda = leggi_coda(dati[-CODA:])
    pixel = dati[:-CODA] if coda else dati
    if coda:
        larg, alt = larg or coda["larghezza"], alt or coda["altezza"]
        cfa = cfa or coda["cfa"]
    if not larg or not alt:
        raise Errore("blocco IPCD assente: indicare --larghezza e --altezza (forse 4032 e 3024)")
    if larg < 8 or alt < 8 or larg % 2 or alt % 2:
        raise Errore("dimensioni non valide: %s x %s" % (larg, alt))
    cfa = (cfa or "").upper()
    if cfa not in CFA_VALIDI:
        raise Errore("ordine dei colori sconosciuto (%s): indicare --cfa" % (cfa or "assente"))
    attesi = larg * alt * 2
    if len(pixel) != attesi:
        raise Errore("attesi %d byte di pixel per %dx%d, trovati %d"
                     % (attesi, larg, alt, len(pixel)))
    return pixel, larg, alt, cfa, coda


def guadagni(coda, wb):
    """Guadagni R, G, B con G = 1."""
    if wb:
        try:
            r, b = (float(x) for x in wb.split(","))
        except ValueError:
            raise Errore("--wb vuole due numeri, per esempio 1.4,2.2")
        if r <= 0 or b <= 0:
            raise Errore("i valori di --wb devono essere positivi")
        return r, 1.0, b
    if coda:
        r, g, b, _ = coda["guadagni"]
        if r and g and b:
            return r / g, 1.0, b / g
    print("Guadagni di bianco assenti: uso la luce diurna predefinita.", file=sys.stderr)
    return GUADAGNI_RIF


# ---------------------------------------------------------------- matrici 3x3

def per(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def inversa(m):
    (a, b, c), (d, e, f), (g, h, i) = m
    det = a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    return [[(e * i - f * h) / det, (c * h - b * i) / det, (b * f - c * e) / det],
            [(f * g - d * i) / det, (a * i - c * g) / det, (c * d - a * f) / det],
            [(d * h - e * g) / det, (b * g - a * h) / det, (a * e - b * d) / det]]


SRGB_XYZ_D65 = ((.4124564, .3575761, .1804375), (.2126729, .7151522, .0721750),
                (.0193339, .1191920, .9503041))
SRGB_XYZ_D50 = ((.4360747, .3850649, .1430804), (.2225045, .7168786, .0606169),
                (.0139322, .0971045, .7141733))


# ---------------------------------------------------------------- scrittura TIFF/DNG

def scrivi_tiff(nome, voci, immagine):
    """TIFF little-endian con una sola pagina e una sola striscia.
    voci: (etichetta, tipo, valori); 1/7 byte, 2 testo, 3 u16, 4 u32, 5 razionale, 10 con segno."""
    voci = sorted(voci + [(273, 4, [0]), (279, 4, [len(immagine)])])
    pos = 8 + 2 + 12 * len(voci) + 4
    fine_ifd, extra, punto = pos, b"", None
    ifd = struct.pack("<H", len(voci))
    for tag, tipo, val in voci:
        if tipo in (1, 7):
            d, n = bytes(val), len(val)
        elif tipo == 2:
            d = val.encode("ascii") + b"\0"
            n = len(d)
        elif tipo in (3, 4):
            d, n = struct.pack("<%d%s" % (len(val), "HI"[tipo - 3]), *val), len(val)
        else:
            d = b"".join(struct.pack("<iI" if tipo == 10 else "<II", round(x * 1000000), 1000000)
                         for x in val)
            n = len(val)
        if tag == 273:
            punto = len(ifd) + 8
        if len(d) <= 4:
            campo = d.ljust(4, b"\0")
        else:
            campo = struct.pack("<I", fine_ifd + len(extra))
            extra += d + b"\0" * (len(d) % 2)
        ifd += struct.pack("<HHI", tag, tipo, n) + campo
    ifd += struct.pack("<I", 0)
    inizio = fine_ifd + len(extra)
    ifd = ifd[:punto] + struct.pack("<I", inizio) + ifd[punto + 4:]
    with open(nome, "wb") as f:
        f.write(b"II*\0" + struct.pack("<I", 8) + ifd + extra)
        f.write(immagine)


def fai_dng(pixel, larg, alt, cfa, coda, wb, nero, uscita):
    a = array.array("H")
    a.frombytes(pixel)
    if sys.byteorder == "little":
        a.byteswap()                       # valori invariati: 12 bit in alto, bianco 65520
    immagine = a.tobytes()
    if sys.byteorder == "big":
        a.byteswap()
        immagine = a.tobytes()
    m = [[x / 1024 for x in r] for r in MATRICE]
    # ColorMatrix: da XYZ ai colori del sensore; ForwardMatrix: da sensore bilanciato a XYZ D50.
    cm = per(inversa(m), inversa(SRGB_XYZ_D65))
    cm = [[x / GUADAGNI_RIF[i] for x in cm[i]] for i in range(3)]
    fm = per(SRGB_XYZ_D50, m)
    voci = [
        (254, 4, [0]), (256, 4, [larg]), (257, 4, [alt]), (258, 3, [16]), (259, 3, [1]),
        (262, 3, [32803]), (271, 2, "SAMSUNG"), (272, 2, "ST500"), (274, 3, [1]),
        (277, 3, [1]), (278, 4, [alt]), (284, 3, [1]), (305, 2, "raw_st500.py"),
        (33421, 3, [2, 2]), (33422, 1, ["RGB".index(c) for c in cfa]),
        (50706, 1, [1, 3, 0, 0]), (50707, 1, [1, 2, 0, 0]), (50708, 2, "Samsung ST500"),
        (50710, 1, [0, 1, 2]), (50711, 3, [1]),
        (50714, 4, [round(nero * 16)]), (50717, 4, [65520]),
        (50721, 10, [x for r in cm for x in r]), (50778, 3, [21]),
        (50728, 5, [1 / g for g in wb]),
        (50964, 10, [x for r in fm for x in r]),
    ]
    scrivi_tiff(uscita, voci, immagine)


# ---------------------------------------------------------------- sviluppo (numpy)

def demosaico(np, x, cfa):
    """Interpolazione bilineare corretta con il gradiente (Malvar-He-Cutler)."""
    p = np.pad(x, 2, mode="reflect")       # 'reflect' conserva l'alternanza dei colori
    alt, larg = x.shape

    def v(dy, dx):
        return p[2 + dy:2 + dy + alt, 2 + dx:2 + dx + larg]

    croce2o, croce2v = v(0, -2) + v(0, 2), v(-2, 0) + v(2, 0)
    ori, ver = v(0, -1) + v(0, 1), v(-1, 0) + v(1, 0)
    diag = v(-1, -1) + v(-1, 1) + v(1, -1) + v(1, 1)
    verde = (4 * x + 2 * (ori + ver) - croce2o - croce2v) / 8
    da_ori = (5 * x + 4 * ori - croce2o + .5 * croce2v - diag) / 8
    da_ver = (5 * x + 4 * ver - croce2v + .5 * croce2o - diag) / 8
    opposto = (6 * x + 2 * diag - 1.5 * (croce2o + croce2v)) / 8
    out = np.empty((alt, larg, 3), np.float32)
    for i, c in enumerate(cfa):
        r, k = i // 2, i % 2
        s = (slice(r, None, 2), slice(k, None, 2))
        if c == "G":
            vicino = "RGB".index(cfa[r * 2 + 1 - k])      # colore sulla stessa riga
            out[s + (1,)] = x[s]
            out[s + (vicino,)] = da_ori[s]
            out[s + (2 - vicino,)] = da_ver[s]
        else:
            io = "RGB".index(c)
            out[s + (io,)] = x[s]
            out[s + (1,)] = verde[s]
            out[s + (2 - io,)] = opposto[s]
    return out


def sviluppa(pixel, larg, alt, cfa, wb, nero, ev, tono):
    try:
        import numpy as np
    except ImportError:
        raise Errore("per il TIFF serve numpy (il comando dng funziona senza)")
    x = np.frombuffer(pixel, ">u2").reshape(alt, larg).astype(np.float32) / 16
    x = np.maximum(x - nero, 0) / (4095 - nero)
    for i, c in enumerate(cfa):
        x[i // 2::2, i % 2::2] *= wb["RGB".index(c)]
    x = np.minimum(x, 1)                   # luci bianche, non rosa
    rgb = np.clip(demosaico(np, x, cfa), 0, 1) * 2 ** ev
    rgb = np.clip(rgb @ (np.array(MATRICE, np.float32).T / 1024), 0, 1)
    if tono == "srgb":
        rgb = np.where(rgb <= .0031308, rgb * 12.92,
                       1.055 * np.maximum(rgb, 1e-9) ** (1 / 2.4) - .055)
    elif tono in ("macchina", "anni70"):
        curva, sat, spost = ((CURVA_0, 1, (0, 0)) if tono == "macchina"
                             else (CURVA_70, 22 / 32, (-11, 9)))
        rgb = np.interp(rgb * 4095, CURVA_X, curva).astype(np.float32) / 4095
        ycc = rgb @ (np.array(YCC, np.float32).T / 512)
        y = ycc[..., 0]
        cb, cr = (ycc[..., i + 1] * sat + spost[i] / 255 for i in (0, 1))
        rgb = np.stack([y + 1.402 * cr, y - .344136 * cb - .714136 * cr, y + 1.772 * cb], -1)
    return np.rint(np.clip(rgb, 0, 1) * 65535).astype("<u2")


def fai_tiff(rgb, uscita):
    alt, larg, _ = rgb.shape
    scrivi_tiff(uscita, [
        (254, 4, [0]), (256, 4, [larg]), (257, 4, [alt]), (258, 3, [16, 16, 16]),
        (259, 3, [1]), (262, 3, [2]), (271, 2, "SAMSUNG"), (272, 2, "ST500"),
        (274, 3, [1]), (277, 3, [3]), (278, 4, [alt]), (284, 3, [1]),
        (282, 5, [72]), (283, 5, [72]), (296, 3, [2]),
        (305, 2, "raw_st500.py")], rgb.tobytes())


# ---------------------------------------------------------------- informazioni

def info(nome):
    with open(nome, "rb") as f:
        dati = f.read()
    coda, pos = trova_coda(dati)
    if not coda:
        raise Errore("blocco IPCD non trovato in %d byte" % len(dati))
    print("Blocco IPCD alla posizione %d di %d" % (pos, len(dati)))
    print("Sensore: %(larghezza)d x %(altezza)d, ordine %(cfa)s (byte %(cfa_byte)s), "
          "%(bit)d bit in %(contenitore)d" % coda)
    if dati[:2] != b"\xff\xd8":
        atteso = coda["larghezza"] * coda["altezza"] * 2 + CODA
        print("Lunghezza del file: %s (attesa %d)"
              % ("corretta" if atteso == len(dati) else "DIVERSA", atteso))
    print("Guadagni di bianco R G B G: " + "  ".join("%.3f" % (g / 4096) for g in coda["guadagni"]))
    print("ISO circa %.0f (Sv %d), Tv %d, Av %d, Lv %d, flash %d"
          % (3.125 * 2 ** (coda["Sv"] / 16), coda["Sv"], coda["Tv"], coda["Av"],
             coda["Lv"], coda["flash"]))
    print("Contrasto %(contrasto)d, saturazione %(saturazione)d, nitidezza %(nitidezza)d, "
          "stile IPC %(stile)d, effetto %(effetto)d" % coda)
    print("Indici resa: " + " ".join(str(x) for x in coda["indici"]))


# ---------------------------------------------------------------- prova

def coda_sintetica(larg, alt, cfa, wb):
    b = bytearray(CODA)
    struct.pack_into("<4sIIHH", b, 0, b"IPCD", 6, CODA, larg, alt)
    b[0x10:0x14] = {"RGGB": b"\x01\x04\x10\x40", "GBRG": b"\x10\x40\x01\x04",
                    "GRBG": b"\x04\x01\x40\x10", "BGGR": b"\x40\x10\x04\x01"}[cfa]
    b[0x15:0x18] = bytes((12, 16, 4))
    struct.pack_into("<4H", b, 0x60, *(round(g * 4096) for g in (wb[0], 1, wb[1], 1)))
    struct.pack_into("<h", b, 0x68 + 0x18, 80)
    return bytes(b)


def prova():
    try:
        import numpy as np
    except ImportError:
        raise Errore("la prova richiede numpy")
    larg, alt, wb = 96, 64, (1.5, 2.0)
    # Quattro riquadri di colore noto, gia' bilanciati (lineari 0-1).
    scena = np.zeros((alt, larg, 3))
    colori = [(.18, .18, .18), (.40, .20, .10), (.10, .30, .12), (.12, .20, .40)]
    for i, c in enumerate(colori):
        scena[i // 2 * 32:i // 2 * 32 + 32, i % 2 * 48:i % 2 * 48 + 48] = c
    with tempfile.TemporaryDirectory() as d:
        for cfa in CFA_VALIDI:
            mosaico = np.zeros((alt, larg))
            for i, c in enumerate(cfa):
                k = "RGB".index(c)
                mosaico[i // 2::2, i % 2::2] = (scena[i // 2::2, i % 2::2, k]
                                                / (wb[0], 1, wb[1])[k])
            nome = os.path.join(d, cfa + ".srw")
            with open(nome, "wb") as f:
                f.write((np.rint(mosaico * 4095).astype(np.uint16) << 4).astype(">u2").tobytes())
                f.write(coda_sintetica(larg, alt, cfa, wb))
            pixel, l, a, ordine, coda = apri_raw(nome)
            assert (l, a, ordine) == (larg, alt, cfa)
            g = guadagni(coda, None)
            assert abs(g[0] - 1.5) < 1e-3 and abs(g[2] - 2) < 1e-3
            rgb = sviluppa(pixel, l, a, ordine, g, 0, 0, "lineare") / 65535
            for i, c in enumerate(colori):
                atteso = np.clip(np.array(MATRICE) / 1024 @ np.array(c), 0, 1)
                zona = rgb[i // 2 * 32 + 8:i // 2 * 32 + 24, i % 2 * 48 + 8:i % 2 * 48 + 40]
                assert np.abs(zona - atteso).max() < .002, (cfa, c, zona.mean((0, 1)), atteso)
            # Il DNG deve contenere gli stessi valori, in fondo al file.
            uscita = os.path.join(d, cfa + ".dng")
            fai_dng(pixel, l, a, ordine, coda, g, 0, uscita)
            with open(uscita, "rb") as f:
                dng = f.read()
            assert np.array_equal(np.frombuffer(dng[-len(pixel):], "<u2"),
                                  np.frombuffer(pixel, ">u2"))
        # Un file troncato va rifiutato.
        with open(nome, "rb") as f:
            corto = f.read()[100:]
        with open(nome, "wb") as f:
            f.write(corto)
        try:
            apri_raw(nome)
        except Errore:
            pass
        else:
            raise AssertionError("file troncato accettato")
    print("Prova superata: 4 ordini dei colori, bianco, matrice, DNG, file troncato.")


# ---------------------------------------------------------------- comandi

def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("comando", choices=("info", "dng", "tiff", "prova"))
    p.add_argument("file", nargs="?")
    p.add_argument("-o", "--uscita")
    p.add_argument("--wb", help="guadagni R,B (per esempio 1.4,2.2); altrimenti quelli dello scatto")
    p.add_argument("--nero", type=float, default=0, help="livello del nero, 0-4095 (da misurare)")
    p.add_argument("--ev", type=float, default=0, help="correzione della luminosita' (solo tiff)")
    p.add_argument("--tono", default="macchina", choices=("macchina", "anni70", "srgb", "lineare"))
    p.add_argument("--larghezza", type=int)
    p.add_argument("--altezza", type=int)
    p.add_argument("--cfa", choices=CFA_VALIDI)
    a = p.parse_args()
    if a.comando == "prova":
        return prova()
    if not a.file:
        p.error("manca il file")
    if a.comando == "info":
        return info(a.file)
    if not 0 <= a.nero < 4000:
        raise Errore("--nero deve stare fra 0 e 3999")
    pixel, larg, alt, cfa, coda = apri_raw(a.file, a.larghezza, a.altezza, a.cfa)
    uscita = a.uscita or os.path.splitext(a.file)[0] + (".dng" if a.comando == "dng" else ".tif")
    if os.path.exists(uscita):
        raise Errore("esiste gia': %s" % uscita)
    wb = guadagni(coda, a.wb)
    if a.comando == "dng":
        fai_dng(pixel, larg, alt, cfa, coda, wb, a.nero, uscita)
    else:
        fai_tiff(sviluppa(pixel, larg, alt, cfa, wb, a.nero, a.ev, a.tono), uscita)
    print("Scritto %s (%dx%d, %s, bianco R %.3f B %.3f)" % (uscita, larg, alt, cfa, wb[0], wb[2]))


if __name__ == "__main__":
    try:
        main()
    except (Errore, OSError) as e:
        sys.exit("Errore: %s" % e)
