"""Ricava dal firmware ufficiale i file che servono a costruisci.py e agli altri script.

Uso: python3 analisi/strumenti/prepara.py
Vuole firmware-st500-globale/ST500_FW_1008241.zip. Non tocca la macchina.
"""
import hashlib, pickle, zipfile
from pathlib import Path

RADICE = Path(__file__).resolve().parents[2]
SHA = "eef1a0a163b809ef48b49cba707983f457f58094e354bd347c7d3cf00e2a0c69"
RISORSE, LUNGHE = 0xBD7640, 3582640     # PW_RES.BIN dentro il file, tutto contiguo
# (indirizzo in memoria, posizione nel file, byte, inizio dell'ELF)
SEGMENTI = [
    (0x80000180, 788, 416, 512),
    (0x80010000, 1204, 431880, 512),
    (0x80079710, 433088, 40, 512),
    (0x80079738, 433128, 61440, 512),
    (0x90009404, 494568, 180, 512),
    (0xbfc08000, 494748, 452, 512),
    (0xbfc09200, 495200, 44, 512),
    (0x81000400, 1050292, 2900, 1050176),
    (0x81000f60, 1053192, 892, 1050176),
    (0x80000180, 1058644, 416, 1058368),
    (0x80000600, 1059060, 736, 1058368),
    (0x800008e0, 1059796, 538536, 1058368),
    (0x90009000, 1598332, 992, 1058368),
    (0x90009404, 1599324, 680, 1058368),
    (0xbfc08000, 1600004, 3308, 1058368),
    (0xbfc09200, 1603312, 200, 1058368),
    (0x80084b20, 1704596, 1702324, 1704512),
    (0x802244e8, 3407004, 4153416, 3406920),
    (0x8061a540, 7560536, 2918832, 7560420),
    (0x809a1130, 10479368, 286372, 7560420),
    (0xbfc08000, 10810036, 3824, 10809920),
    (0xbfc08000, 10817204, 4016, 10817088),
    (0xbfc08000, 10825396, 2836, 10825280),
    (0xbfc08000, 10832564, 2140, 10832448),
]


def main():
    zp = RADICE / "firmware-st500-globale/ST500_FW_1008241.zip"
    if not zp.exists():
        raise SystemExit(f"Manca {zp.relative_to(RADICE)}: leggere firmware-st500-globale/LEGGIMI.md")
    z = zipfile.ZipFile(zp)
    d = z.read(next(n for n in z.namelist() if n.endswith(".elf")))
    if hashlib.sha256(d).hexdigest() != SHA:
        raise SystemExit("Firmware diverso dal 1008241 previsto: mi fermo.")
    for nome, b in {"analisi/strumenti/fw.bin": d, "analisi/strumenti/segs.pkl": pickle.dumps(SEGMENTI),
                    "analisi/risorse/PW_RES.BIN": d[RISORSE:RISORSE + LUNGHE]}.items():
        p = RADICE / nome
        p.parent.mkdir(exist_ok=True)
        p.write_bytes(b)
        print("scritto", nome, len(b))


if __name__ == "__main__":
    main()
