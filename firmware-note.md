# ST500 firmware 1008241: short notes

Early notes from reading `ST500_FW_1008241.zip` (not included, see [LEGGIMI.md](firmware-st500-globale/LEGGIMI.md)). Later tests and installs are in [firmware-custom](firmware-custom/README.md) and [aggiornamento.md](analisi/studio/aggiornamento.md). All functions are mapped in the [wiki](wiki/README.md).

## Structure

- MIPS little-endian processor, Zoran COACH platform, ThreadX system.
- Not encrypted. About 39,000 readable symbols.

| Drive | Contents |
|---|---|
| `i:\` | External storage in use |
| `a:\` | Internal resources |
| `c:\` | Internal data and calibration |

## Files NOT to put on the card

They start updates, bursts of shots and flashes, or tests, or they change configuration and calibration:

- `up.grade`, `ani_upgrade.txt`, `C_IELOIS.HEX`, `default_BG.b18`
- `RESET_ONECARD.TXT`, `SampleProductOn.txt`, `COLUMBUS_IEL_ADJ.TXT`, `Tautology.txt`
- `DEFECTIVEPIX*.BIN`, `LSCLUT*.BIN`
- `aesetlscbin.txt` (loads lens correction data), `aeconfirmtable.txt`, `aeflashtable.txt`, `aeiso100*.txt`, `aelinearity*.txt`

Also keep **modified `.elf` firmware** off the card (see [Update](#update)). More files and their effects: [special files](analisi/studio/configurazione.md#6-special-files-on-the-card).

## Dangerous button combinations

**Never touch the zoom together with the half-pressed shutter while powering on or off.** Effects seen in the code:

| When | Buttons | Effect |
|---|---|---|
| Power on, with a card | Tele + half shutter | Calls `RestoreADJData`: replaces the calibration with files from the card, then deletes them from the card |
| Power on | Wide + half shutter | Service menu: it can update immediately |
| Power on with Play, no card | Wide + half shutter | **Formats the internal memory** |
| Power off | Wide + half shutter | **Resets the settings and deletes the internal photos** |

## Update

- `FirmwareUpgradeStandard` takes the first `.elf` file on the card and reads its name (model, type, version, `up`/`full`/`smt`).
- Seen in the code: no signature and no checksum. The camera erases **before** it has read all the data. A modified firmware would be accepted: **do not install it from the card**.
- Versions 0.3–0.8 were written over USB, one block at a time. 1.0 is 0.8 with a new number.
- Recovery exists only after block 0 has been modified.
- A normal update deletes the photos in internal memory. The calibration stays.
- The full variants first copy the calibration data to the card. Find and save those files before erasing or formatting.
- [Save the calibration](analisi/studio/configurazione.md#1-saving-the-calibration) before any test. Keep the copy private.

Details: [update study](analisi/studio/aggiornamento.md) and [wiki page](wiki/aggiornamento.md).

## Where to find the rest

| Topic | Status | Page |
|---|---|---|
| RAW files with `i:\ipc_d` | Proven | [colore.md](analisi/studio/colore.md#5-raw) |
| USB control with `WDM.txt`: parameters, shooting, memory | Proven | [usb.md](analisi/studio/usb.md), [prove-usb.md](analisi/studio/prove-usb.md) |
| PTP commands `0x9005` and `0x9006`: variants of sending a file, not control commands | Seen in the code, not tested | [usb.md](analisi/studio/usb.md#6-ptp-0x9005-and-0x9006) |
| Curves, matrices, styles | Read from the camera, same as the firmware | [colore.md](analisi/studio/colore.md), [wiki](wiki/stili-colore.md) |
| `i:\AWBRGB2YUV.txt` | No caller found: probably ignored | [configurazione.md](analisi/studio/configurazione.md#a-look-loader-nobody-calls) |
| Exposure debug files, which need `i:\aedebug.txt` | Seen in the code. Factory tools | [esposizione.md](analisi/studio/esposizione.md#6-debug-files-aetxt) |
