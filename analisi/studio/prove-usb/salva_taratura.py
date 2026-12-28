#!/usr/bin/env python3
"""Copia dalla ST500 i file di taratura della partizione C:, SOLO LETTURA.

Usa f1 (tipo 5 = C:) + f3, un settore da 512 byte per volta, e interpreta FAT12/16.
Ogni file viene letto due volte e confrontato. Salta cd.iso. Dati specifici della
macchina: non pubblicarli.

  python3 analisi/studio/prove-usb/salva_taratura.py CARTELLA_NUOVA
"""
import hashlib, struct, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import leggi_rom as l
u = l.u


class Disco:
    def __init__(self, m): self.m, self.n, self.fat = m, 0, {}

    def settore(self, s):
        c = self.m.c
        if c.controllo(u.OUT, 0xF105, 0, struct.pack("<II", s * 512, 512)) != 8:
            raise u.Errore("f1 incompleto")
        time.sleep(u.PAUSA)
        b = c.controllo(u.IN, 0xF300, 0, 512); time.sleep(u.PAUSA); self.n += 1
        if len(b) != 512:
            raise u.Errore(f"settore {s}: {len(b)} byte")
        return b

    def apri(self):
        b = self.settore(0)
        if b[510:] != b"\x55\xaa":
            raise u.Errore(f"settore 0 inatteso: {b[:64].hex()}")
        self.base = 0
        if struct.unpack_from("<H", b, 11)[0] != 512:       # tabella delle partizioni
            self.base = struct.unpack_from("<I", b, 0x1C6)[0]; b = self.settore(self.base)
        bps, self.spc, ris, nf, nr, t16, _, spf = struct.unpack_from("<HBHBHHBH", b, 11)
        if bps != 512 or not self.spc or not nf or not spf or not nr:
            raise u.Errore(f"formato inatteso: {b[:64].hex()}")
        tot = t16 or struct.unpack_from("<I", b, 32)[0]
        self.f0 = self.base + ris; self.r0 = self.f0 + nf * spf; self.nr = (nr * 32 + 511) // 512
        self.d0 = self.r0 + self.nr; self.cl = (tot - (self.d0 - self.base)) // self.spc
        self.dodici = self.cl < 4085
        print(f"C: FAT{12 if self.dodici else 16}, {tot * 512 / 1e6:.1f} MB, cluster da {self.spc * 512} byte", flush=True)

    def byte_fat(self, o):
        s = o // 512
        if s not in self.fat: self.fat[s] = self.settore(self.f0 + s)
        return self.fat[s][o % 512]

    def segue(self, c):
        o = c * 3 // 2 if self.dodici else c * 2
        v = self.byte_fat(o) | self.byte_fat(o + 1) << 8
        if self.dodici: v = v >> 4 if c & 1 else v & 0xFFF
        return None if v >= (0xFF8 if self.dodici else 0xFFF8) else v

    def leggi(self, c, n):
        r = b""
        while len(r) < n:
            if c is None or not 2 <= c < self.cl + 2: raise u.Errore("catena FAT rotta")
            for k in range(self.spc):
                if len(r) < n: r += self.settore(self.d0 + (c - 2) * self.spc + k)
            if len(r) < n: c = self.segue(c)
        return r[:n]

    def radice(self):
        for k in range(self.nr):
            b = self.settore(self.r0 + k)
            for i in range(0, 512, 32):
                e = b[i:i + 32]
                if e[0] == 0: return
                if e[0] == 0xE5 or e[11] & 8: continue
                nome = e[:8].decode("latin1").strip(); est = e[8:11].decode("latin1").strip()
                yield nome + ("." + est if est else ""), bool(e[11] & 16), *struct.unpack_from("<HI", e, 26)


def main():
    if len(sys.argv) != 2 or sys.argv[1].startswith("-"): sys.exit(__doc__)
    m = l.Lettore(l.reale()); print("macchina riconosciuta:", m.versione().hex(" "), flush=True)
    d = Path(sys.argv[1]); d.mkdir(parents=True)
    k = Disco(m); k.apri(); t = time.time(); voci = list(k.radice())
    for nome, cart, c, n in voci: print(f"  {nome:14} {'cartella' if cart else n}", flush=True)
    for nome, cart, c, n in voci:
        if cart or not n or nome.upper() == "CD.ISO" or n > 2_000_000: continue
        if "/" in nome or "\\" in nome: raise u.Errore("nome inatteso")
        a = k.leggi(c, n)
        if k.leggi(c, n) != a: raise u.Errore(f"{nome}: due letture diverse")
        with open(d / nome, "xb") as f: f.write(a)
        print(f"{nome}: {n} byte, sha256 {hashlib.sha256(a).hexdigest()[:16]}", flush=True)
    with open(d / "config-map.bin", "xb") as f: f.write(b"".join(m.copia(l.MAPPA, 1000)))
    print(f"finito: {k.n} settori in {time.time() - t:.0f} s")


if __name__ == "__main__":
    try: main()
    except (u.Errore, OSError) as e: sys.exit(f"STOP: {e}")
