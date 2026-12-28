"""Disegna le icone nuove del Manuale nel formato delle immagini del firmware (8 bit, righe compresse)."""
import struct

VUOTO, BIANCO, BORDO, NERO = 0, 1, 6, 130           # voci della tavolozza originale
TEMPI = ["1/1000", "1/500", "1/250", "1/125", "1/60", "1/30", "1/15", "1/8", "1/4", "1/2", '1"']

# Stessi caratteri delle icone Samsung: 11 righe, una casella = 3 punti per 1 riga
_v, _s, _d = "##  ##", "##    ", "    ##"
CIFRE = {"0": [" #### "] + [_v] * 9 + [" #### "], "1": ["##"] * 11,
         "2": ["##### "] + [_d] * 4 + [" #### "] + [_s] * 4 + [" #####"],
         "3": ["##### "] + [_d] * 4 + [" #### "] + [_d] * 4 + ["##### "],
         "4": [_v] * 5 + ["######"] + [_d] * 5,
         "5": [" #####"] + [_s] * 4 + [" #### "] + [_d] * 4 + ["##### "],
         "6": [" #####"] + [_s] * 4 + ["##### "] + [_v] * 4 + [" #### "],
         "8": [" #### "] + [_v] * 4 + [" #### "] + [_v] * 4 + [" #### "],
         "/": ["  #"] * 4 + [" # "] * 3 + ["#  "] * 4, '"': ["# #"] * 3 + ["   "] * 8}


def lettera(c, righe):
    m = righe // 2
    if c == "T": return ["######"] + ["  ##  "] * (righe - 1)
    if c == "I": return ["##"] * righe
    if c == "M": return ["####### "] + ["## ## ##"] * (righe - 1)
    if c == "E": return ["#####"] + ["##   "] * (m - 1) + ["#### "] + ["##   "] * (righe - m - 2) + ["#####"]
    if c == "F": return ["#####"] + ["##   "] * (m - 1) + ["#### "] + ["##   "] * (righe - m - 1)
    if c == "O": return [" #### "] + ["##  ##"] * (righe - 2) + [" #### "]
    if c == "A": return [" #### "] + ["##  ##"] * (m - 1) + ["######"] + ["##  ##"] * (righe - m - 1)
    if c == "R": return ["##### "] + ["##  ##"] * (m - 1) + ["##### "] + ["##  ##"] * (righe - m - 1)
    if c == "W": return ["## ## ##"] * (righe - 1) + [" ##  ## "]
    if c == "N": return ["##  ##"] + ["### ##"] * (m - 1) + ["## ###"] * (righe - m - 1) + ["##  ##"]


def scritta(s, righe=11):
    g = [CIFRE.get(c) or lettera(c, righe) for c in s]
    return [" ".join(x[y] for x in g) for y in range(righe)]


def stampa(px, w, r, x, y, k=1, bordo=True):
    """Scrive la scritta r in px (larghezza w) dal punto x, y, ingrandita k volte, con il contorno scuro."""
    h = len(px) // w; n, m = len(r[0]), len(r)
    pieno = lambda a, b: 0 <= a < n and 0 <= b < m and r[b][a] == "#"
    for b in range(-1, m + 1):
        for a in range(-1, n + 1):
            if pieno(a, b): c = BIANCO
            elif bordo and any(pieno(a + i, b + j) for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))): c = BORDO
            else: continue
            for yy in range(y + b * k, y + b * k + k):
                for xx in range(x + 3 * a * k, x + 3 * (a + 1) * k):
                    assert 0 <= xx < w and 0 <= yy < h, "scritta fuori dall'icona"
                    px[yy * w + xx] = c


def comprimi(w, px):
    """Come OSDMgr_DecompressRLE8 si aspetta: riga = ff, lunghezza, poi ripetizioni (n, colore) o copie (80+n, punti)."""
    out = bytearray(); assert len(px) % w == 0
    for y in range(0, len(px), w):
        r, q, i = px[y:y + w], bytearray(), 0
        while i < w:
            k = i
            while k < w and r[k] == r[i] and k - i < 127: k += 1
            q += bytes((k - i, r[i])); i = k
        out += b"\xff" + struct.pack("<H", len(q) + 3) + q
    out += bytes(-len(out) % 4)
    return struct.pack("<4I", w, len(px) // w, len(out), 1) + bytes(out)


def raw(res):
    """RAW spento, RAW acceso, icona grande. Come tutte()."""
    L = []; w, h, _, _ = res.imm(127)
    for t in ("OFF", "ON"):
        px = bytearray(w * h)
        for s, y in (("RAW", 9), (t, 21)): r = scritta(s, 8); stampa(px, w, r, (w - 3 * len(r[0])) // 2, y)
        L.append((w, bytes(px)))
    W, _, _, b = res.imm(136); px = bytearray(NERO if x else 0 for x in b); r = scritta("RAW")
    stampa(px, W, r, (W - 6 * len(r[0])) // 2, 44, 2, False); L.append((W, bytes(px)))
    return L


def tutte(res):
    """TIME/AUTO, gli 11 tempi, F/AUTO, poi le due icone grandi. Restituisce (larghezza, punti)."""
    L = []; w, h, _, base = res.imm(127); assert (w, h) == (105, 38)      # icona ISO AUTO
    def auto(t):
        px = bytearray(base); px[8 * w:18 * w] = bytes(10 * w)
        r = scritta(t, 8); stampa(px, w, r, (w - 3 * len(r[0])) // 2, 9); px[18 * w:] = base[18 * w:]
        return w, bytes(px)
    L.append(auto("TIME"))
    for t in TEMPI:
        px = bytearray(w * h); r = scritta(t); stampa(px, w, r, (w - 3 * len(r[0])) // 2, 14); L.append((w, bytes(px)))
    L.append(auto("F"))
    W, H, _, b = res.imm(136); assert (W, H) == (231, 94)                 # cerchio nero della scheda grande
    for t, k in (("TIME", 2), ("F", 3)):
        px = bytearray(NERO if x else 0 for x in b); r = scritta(t)
        stampa(px, W, r, (W - 3 * k * len(r[0])) // 2, 44, k, False); L.append((W, bytes(px)))
    return L
