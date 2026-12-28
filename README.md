<img src="assets/icon.svg" width="64" height="64" alt="">

# Samsung ST500: custom firmware and documentation

**English** | [Italiano](README.it.md)

Modified firmware and a complete map of firmware 1008241 for the Samsung ST500, a compact camera from 2010 (Zoran COACH processor, MIPS).

This page is in English; **all the other documents, and the scripts' messages, are in Italian**.

## What it adds (version 1.0)

- **RAW from the menu**: MENU > Fn, in every photo mode (modes checked in the emulator). Convert the files with [raw_st500.py](analisi/studio/raw_st500.py).
- **ISO 6400**.
- **Three new photo styles**: Flashback, Pellicola (film), Anni 2000 (2000s).
- **Faster**: MENU to Program takes 0.26 s instead of 0.68; next photo 0.20 s instead of 0.47. With exposures between 1/4 and 1/2 s, shutter press to camera ready takes about 1 s instead of 2 (4000×3000, Quick View off), because the second noise-reduction exposure is skipped.
- **Control from a computer over USB**, with no special files on the card: set USB to **Computer**, insert a card, connect the cable with the camera off, then power on with ▶ (Play).

Measurements, limits and the status of each version: [firmware-custom](firmware-custom/README.md).

## Before installing: read everything

> **You can make the camera permanently unusable.** No warranty; entirely at your own risk.

- It has been installed on **one ST500 only**, with global firmware **1008241**. Other versions and other models, including the TL220 and ST550, are **untested**.
- Recovery with full shutter press + Play (without Power) **does not exist on stock cameras**: it only works after block 0 has been modified. If that step goes wrong and the camera powers off, there is no known recovery.
- `installa_custom.py --installa` stops if it does not find the recovery code in block 0, or if the image is not one of the tested ones. **That is not enough**: before installing, actually try the recovery, starting with the camera off. Send the program right away: after about 20 s the camera no longer accepted it.
- You need a **full copy of your own camera's memory**. A copy from another camera will not do: calibration and bad blocks differ. Keep the first one, made with the official firmware: you need it to go back.
- **Do not publish your copy**: it contains the serial number, calibration data and internal photos.
- **0.1 and 0.2 prevent the camera from starting.** Never install them.
- Samsung's official update rewrites block 0, so it removes the recovery (deduced from the code).
- **Do not touch the zoom together with the half-pressed shutter while powering on or off.** According to the code:

| When | Buttons | Effect |
|---|---|---|
| Power on, with a card | Tele + half shutter | Tries to replace the calibration with files from the card, then deletes those files from the card |
| Power on | Wide + half shutter | Service menu: it can update immediately or change the calibration |
| Power on with Play, no card | Wide + half shutter | **Formats the internal memory** |
| Power off | Wide + half shutter | **Resets the settings and deletes the internal photos** |

- **Some scripts write to permanent memory**, and most do not ask for confirmation: `installa_avvio.py`, `installa_custom.py`, `soccorso_blocco0.py`, `prova_scrittura.py` and `ripristino.py`. The last two need no explicit option. Others control the camera as soon as they start. Read the [full list](analisi/studio/prove-usb/README.md) first.

There is no step-by-step guide. The full history, mistakes included, is in [aggiornamento.md](analisi/studio/aggiornamento.md).

## Building the image

Samsung's firmware is **not included**. You only need Python 3.9 or later; these commands do not touch the camera.

1. Put the official `ST500_FW_1008241.zip` in `firmware-st500-globale/`. SHA-256 of the zip: `0fecfed5f73c802596017ad2b7ba8bff3d89edd97bbed77cf90a297fe97b5c1c`
2. `python3 analisi/strumenti/prepara.py`
3. `python3 firmware-custom/costruisci.py`

The image is written to `firmware-custom/uscita/`. Version 1.0 must have this SHA-256:

`f8efdbd52c71c7a6904f24cdd4fa2eea9395d61285246b1162135481c0929a71`

> **Do not rename the image to `.elf` and do not put it on the card.** According to the code, Samsung's updater would accept it without checking it: it erases before reading everything, rewrites block 0 (which removes the recovery) and deletes the internal photos. This route has never been tried. `NON-INSTALLARE` ("do not install") in the file name is there as a reminder.

Everything else needs:

| What | Dependencies |
|---|---|
| Tests (`collauda*.py`) | `unicorn` (tested with 2.1.4) |
| USB scripts | `pyusb` and the `libusb` library. Tested only on an Apple Silicon Mac with Homebrew |
| `raw_st500.py tiff` | `numpy` |
| `stili-mac` | `uv`, which downloads `pillow` and `numpy` by itself |

## What is here

| Where | Contents |
|---|---|
| [wiki](wiki/README.md) | Map of the 21,669 named functions |
| [analisi](analisi/README.md) | Studies on color, exposure, interface, USB, boot and recovery, with an index |
| [firmware-note.md](firmware-note.md) | Short early notes, including files not to put on the card |
| [firmware-custom](firmware-custom/README.md) | Build, tests and measurements |
| [carica-stili.command](carica-stili.command) | Loads the styles into RAM on a camera with Samsung's firmware. [How to use it](analisi/studio/stili-nuovi.md) |
| [stili-mac](stili-mac) | The same styles, applied to photos on a Mac |
| [preset-st500.md](preset-st500.md) | Color settings that need no firmware changes |
| [azzurri](azzurri) | Flat color cards for measuring white balance, used by the presets |
| [local-research](local-research/README.md) | First read-only USB tests |

The documents sometimes mention photos, logs, memory copies and emulators (`emu_*.py`) that are **not published**: some are private, others contain Samsung material.

## Notes

Independent project, not affiliated with Samsung, Zoran or Flashback. Trademarks belong to their respective owners.

Original code and text: [MIT](LICENSE) license. It does not cover Samsung's firmware or anything derived from it, including the built images. The function names, texts, numeric tables and firmware screenshots quoted in `wiki/`, `analisi/` and `firmware-custom/` also remain the property of their respective owners.
