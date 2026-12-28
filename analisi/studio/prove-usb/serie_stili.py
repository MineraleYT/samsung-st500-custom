#!/usr/bin/env python3
"""Scatta la stessa scena con piu' stili e scarica le foto. Uso: serie_stili.py CARTELLA STILE..."""
import os, sys, time, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from modi import *
VOCE = 0x800602F8 + 0x8A * 10
def stile(): return struct.unpack_from('<H', rd(0x80006b6c, 4))[0], struct.unpack_from('<H', rd(VOCE & ~3, 4), VOCE & 2)[0], struct.unpack('<i', rd(0x801FE928, 4))[0]
def imposta(n):
    meta(VOCE, n); meta(0x80006b6c, n); assert vai(3); time.sleep(1.5)
    s = stile(); print('stile', n, '-> attivo', s, flush=True); assert s[0] == n == s[1]; return s
if __name__ == '__main__':
    d = sys.argv[1]; era = stile()[0]; print('stile di partenza', era, 'foto corrente', get(0xb9, 28)[4:16])
    for k, n in enumerate(map(int, sys.argv[2:])):
        imposta(n); s = stato(); assert s['modo'] == '0x3' and s['piatt'] == '0x40' and get(0xee, 4)[0] == 1, s
        prima = get(0xb3, 2)
        tasto(8); time.sleep(1.8); tasto(0); time.sleep(.4); tasto(12); time.sleep(5)
        for _ in range(20):
            if rd(0x80006b94, 4)[0] == 0x40 and get(0xb3, 2) != prima: break
            time.sleep(.7)
        assert get(0xb3, 2) != prima, 'nessuna foto nuova'
        z = 0       # il file compare prima di essere scritto: aspetta una dimensione stabile
        for _ in range(20):
            y = struct.unpack_from('<I', get(0xb9, 28), 20)[0]
            if y and y == z: break
            z = y; time.sleep(.8)
        f = scarica(d); os.rename(f, f.replace('SAM_', f'{k}-stile{n:02d}-SAM_')); time.sleep(1)
    imposta(era)
