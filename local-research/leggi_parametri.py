#!/usr/bin/env python3
"""Letture USB limitate per Samsung ST500: f8, 03 e 0d.

Esempi (dalla radice del progetto):
  PYTHONPATH=local-research/.deps python3 local-research/leggi_parametri.py \
      --param 0x89 --param 0x8a
  PYTHONPATH=local-research/.deps python3 local-research/leggi_parametri.py \
      --cmd 0d --param 0x89
  python3 local-research/leggi_parametri.py --list-safe
  python3 local-research/leggi_parametri.py --dry-run --param 0x49

Il programma non contiene comandi di scrittura. Prima di ogni lettura verifica
la risposta a f8; dopo un errore si ferma senza ritentare. I parametri fuori
della whitelist richiedono esplicitamente --allow-unverified: alcuni getter
possono avere effetti collaterali o dipendere dallo stato della macchina.
I parametri `0x103`, `0x11c`, `0x11d`, `0x12f`, `0x177`, `0x1a4`, `0x213`
e `0x601` sono sempre rifiutati, anche con `--allow-unverified` o `--dry-run`.
"""
from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / ".deps"))

try:
    import usb.core
    import usb.backend.libusb1 as libusb1
except ImportError as exc:  # pragma: no cover - dipende dall'ambiente
    raise SystemExit("Manca pyusb: installare le dipendenze in local-research/.deps") from exc

VID, PID = 0x1FAB, 0x4343
IN = 0xC0
FIRMA = bytes.fromhex("00000111f1a17904")
TIMEOUT_MS = 3000
PAUSA = 0.03

# Parametri effettivamente letti nella sessione documentata in
# registro-letture-03-0d.md. Non sono una lista di comandi sicuri universali.
SAFE_PARAMS = {
    0x49, 0x4A, 0x4B, 0x4C, 0x4D, 0x4E, 0x4F, 0x50, 0x51, 0x52, 0x53, 0x54, 0x55, 0x56,
    0x5C, 0x5D, 0x5E, 0x5F, 0x61, 0x62, 0x67, 0x69, 0x6A, 0x6B, 0x6C, 0x6D, 0x70,
    0x73, 0x78, 0x85, 0x86, 0x89, 0x8A, 0x9E, 0x9F, 0xA2, 0xAC, 0xAD, 0xAF, 0xB0,
    0xBB, 0xBC, 0xC9, 0xD4, 0x104, 0x107, 0x108, 0x10A, 0x112, 0x114, 0x117,
}

# Letture con effetti o con riferimento al filmato aperto: sempre escluse.
PARAMETRI_ESCLUSI = {0x103, 0x11C, 0x11D, 0x12F, 0x177, 0x1A4, 0x213, 0x601}


class ErroreLettura(RuntimeError):
    pass


def backend_usb():
    backend = libusb1.get_backend()
    if backend is not None:
        return backend
    # Su questo Mac libusb è installata in Homebrew; il fallback rende lo script
    # riproducibile anche se pyusb non trova automaticamente la libreria.
    candidate = Path("/opt/homebrew/lib/libusb-1.0.dylib")
    if candidate.exists():
        backend = libusb1.get_backend(find_library=lambda _: str(candidate))
    if backend is None:
        raise ErroreLettura("libusb non trovata")
    return backend


class LettiUSB:
    def __init__(self):
        backend = backend_usb()
        dispositivi = list(usb.core.find(
            find_all=True, idVendor=VID, idProduct=PID, backend=backend
        ))
        if len(dispositivi) != 1:
            raise ErroreLettura(
                f"attesa una sola macchina {VID:04x}:{PID:04x}, trovate {len(dispositivi)}"
            )
        self.dispositivo = dispositivi[0]
        try:
            self.dispositivo.get_active_configuration()
        except usb.core.USBError as exc:
            raise ErroreLettura(
                "configurazione USB non attiva; non la modifico automaticamente"
            ) from exc

    def _richiesta(self, comando: int, parametro: int, lunghezza: int) -> bytes:
        if comando not in (0x03, 0x0D):
            raise ErroreLettura(f"comando non consentito: {comando:02x}")
        if lunghezza not in (2, 4):
            raise ErroreLettura("lunghezza non valida")
        try:
            risposta = self.dispositivo.ctrl_transfer(
                IN, 0, comando << 8, parametro, lunghezza, TIMEOUT_MS
            )
        except usb.core.USBError as exc:
            raise ErroreLettura(f"errore USB: {exc}") from exc
        dati = bytes(risposta)
        if len(dati) != lunghezza:
            raise ErroreLettura(
                f"risposta corta per {comando:02x}/{parametro:03x}: "
                f"{len(dati)}/{lunghezza} byte"
            )
        time.sleep(PAUSA)
        return dati

    def versione(self) -> bytes:
        try:
            risposta = self.dispositivo.ctrl_transfer(
                IN, 0, 0xF800, 0, 10, TIMEOUT_MS
            )
        except usb.core.USBError as exc:
            raise ErroreLettura(f"errore USB in f8: {exc}") from exc
        dati = bytes(risposta)
        if len(dati) != 10 or dati[2:] != FIRMA:
            raise ErroreLettura(f"risposta f8 inattesa: {dati.hex(' ')}; mi fermo")
        time.sleep(PAUSA)
        return dati

    def leggi(self, comando: int, parametro: int) -> bytes:
        lunghezza = 4 if comando == 0x03 else 2
        return self._richiesta(comando, parametro, lunghezza)


def numero(testo: str) -> int:
    try:
        valore = int(testo, 0)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"valore non valido: {testo}") from exc
    if not 0 <= valore <= 0xFFFF:
        raise argparse.ArgumentTypeError("il parametro deve stare tra 0 e 0xffff")
    return valore


def controlla_parametro(parametro: int, allow_unverified: bool) -> None:
    if parametro in PARAMETRI_ESCLUSI:
        raise ErroreLettura(
            f"parametro 0x{parametro:03x} escluso: effetto collaterale o riferimento al filmato"
        )
    if parametro not in SAFE_PARAMS and not allow_unverified:
        raise ErroreLettura(
            f"parametro 0x{parametro:03x} fuori whitelist; "
            "usare --allow-unverified solo dopo averne verificato gli effetti"
        )


def principale() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cmd", choices=("03", "0d"), default="03")
    parser.add_argument("--param", action="append", type=numero,
                        help="parametro esadecimale o decimale; ripetibile")
    parser.add_argument("--allow-unverified", action="store_true",
                        help="consente anche parametri fuori whitelist (leggere le avvertenze)")
    parser.add_argument("--dry-run", action="store_true",
                        help="mostra le richieste senza aprire il dispositivo")
    parser.add_argument("--list-safe", action="store_true",
                        help="elenca i parametri della whitelist e termina")
    args = parser.parse_args()

    if args.list_safe:
        for parametro in sorted(SAFE_PARAMS):
            print(f"0x{parametro:03x}")
        return 0
    if not args.param:
        parser.error("specificare almeno un --param (o --list-safe)")

    comando = int(args.cmd, 16)
    if args.dry_run:
        for parametro in args.param:
            controlla_parametro(parametro, args.allow_unverified)
            lunghezza = 4 if comando == 0x03 else 2
            print(f"DRY RUN cmd={comando:02x} param=0x{parametro:03x} "
                  f"wValue=0x{comando << 8:04x} wIndex=0x{parametro:04x} "
                  f"wLength={lunghezza}")
        return 0

    for parametro in args.param:
        controlla_parametro(parametro, args.allow_unverified)

    client = LettiUSB()
    client.versione()
    for parametro in args.param:
        dati = client.leggi(comando, parametro)
        valore = int.from_bytes(dati, "little")
        print(f"{args.cmd} 0x{parametro:03x} {dati.hex(' ')} dec={valore}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(principale())
    except (ErroreLettura, OSError, ValueError) as exc:
        print(f"STOP: {exc}", file=sys.stderr)
        sys.exit(2)
