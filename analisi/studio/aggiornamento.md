# Boot, update, internal memory and recovery

Global ST500 firmware 1008241, file of 16,121,920 bytes. All camera tests were made on **one camera only**, on December 28–29, 2026.

**Seen** in the code or file · **deduced** · **proven** on the camera · **unknown**. Facts without a mark in sections 1–5 are seen in the code.

Logs and memory copies are private and not published: they contain the serial number, calibration and photos. The emulators written for these tests are not published either.

## Summary

1. Custom firmware **1.0** is installed and works. It has the same bytes as 0.8. Versions: [firmware-custom](../../firmware-custom/README.md).
2. The camera checks **no signature and no checksum** on the firmware.
3. An update **erases first and reads the data afterwards**. A truncated file or a bad card can leave the camera without firmware.
4. A normal update erases the internal photos. It does not touch the calibration.
5. A **recovery key** (Play + full shutter from power off) is installed in block 0. It recovered the camera after custom 0.1 failed to boot.

### Warnings

- **Never install 0.1 or 0.2: they block the boot.**
- **Without the recovery key, recovery from broken firmware is not proven.** The original firmware has no known way back. The official manual says an interrupted update requires replacing the main board.
- The key does not protect block 0 itself. Do not rewrite block 0 without need.
- **Samsung's official update rewrites block 0 and would remove the key** (deduced).
- After a write error, **do not power off and do not remove the battery**: the program is still running from RAM.
- Before any write, [save the calibration](configurazione.md#1-saving-the-calibration).
- To try something, prefer [RAM over USB](usb.md): it should all disappear when the battery is removed (deduced). Styles can also be applied [on the Mac](../../stili-mac/stili.py), without touching the camera.

## 1. The update file

| Position | Content |
|---|---|
| `0x0` | Header for the ROM: program position `0x200`, size `0xFFE00`, 128 MB of RAM, start sequence for clocks and RAM |
| `0x200` | **Loader**: ELF at `80010000`, entry `80010040`, with a table of 1,441 symbols |
| `0x100000` | 64 bytes of write parameters |
| `0x100040` | Internal memory header: becomes sector 0 |
| `0x100440` | Partition table, ending with `55AA` |
| `0x100640` | **Second boot**: MIPS16 ELF at `81000400` (section 5) |
| `0x102640` | Resident ELF, 7 segments, `0x85200` bytes |
| `0x1A0240`, `0x33FC48`, `0x735CE4` | Three more ELFs, loaded in pieces by `AppAfbLoader` / `AfbLoadElf` |
| `0xA44640` | Partition table of the resource disk |
| `0xA44840` | FAT resource disk, `a:`. Also holds four small audio ELFs (`0xA4F240`–`0xA54A40`) |

The first MB, loader included, is byte-for-byte identical to that of the USA TL220 (1008244). Partition sizes are the same too. Deduced: it is a common component.

### Parameters at `0x100000`

| Offset | Value | Meaning |
|---|---|---|
| +0 | `0xE60000` | Bytes to write: 115 blocks |
| +4 | `0x20000` | Piece size, equal to one block |
| +8 | 3 | Memory type: NAND → `BurnNand`. (`BurnLbaNand` is type 8) |
| +0xC | 1 | Power off at the end |
| +0x10, +0x14, +0x18 | 10, 4, 1 | LED to blink and its polarity |
| +0x1C | 0 | No total erase |
| +0x24 | 0 | **Photo partition not protected** |
| +0x28 | 0 | No bad block test |
| +0x2C | 0 | No copy of the user area |
| +0x30 | 1000 | Virtual blocks per zone |

### Header at `0x100040`

| Offset | Value | Meaning |
|---|---|---|
| +0, +8 | `0x600`, `0x1400` | Position and size of the second boot |
| +0xC, +0x10 | `0x85200`, `0x2600` | Size and position of the resident ELF |
| +0x204 | `0x6D26` | Sectors to write in A. For B, C and the user area it is 0 |
| +0x214–0x220 | `0x80A7`, `0x8000`, `0x11170`, `0x1800` | Sizes of A, B, C and user area, in sectors |
| +0x224 | `0x439` | Code sectors |
| +0x234 | 1 | 1 = "UPGRADE", 0 = "FULLBURN" |
| +0x310, +0x314 | — | User area position, copied from the old header |
| +0x318 | 128 bytes | Unique identifier, copied from the old header |
| +0x398 | 1 | Boot in sections enabled |
| +0x3A0 | `0x4523` | Start of the resource disk inside A |

From `0x30`, block 0 also holds a list of registers that the ROM writes at every power on.

## 2. Internal memory

128 MB NAND, ID `EC F1 00 95` (Samsung): 1,024 blocks of 128 KB, of which the firmware uses 1,000 (`BurnGetSectionsMap` `802e5e14`). Each block has 64 pages. The size of I is deduced by difference and matches the roughly 55 MB in the [manual](https://www.manualsdir.com/manuals/140758/samsung-st500.html?page=11).

| Section | Size | Content | "up" update |
|---|--:|---|---|
| Code | 0.6 MB | Header, second boot, resident ELF | **Rewritten** |
| A | 16 MB | Rest of the code and disk `a:` | **Rewritten** |
| I | ~55 MB | Internal photos | **Erased** |
| B | 16 MB | `b:`: images, sounds, user start image | Kept |
| C | 34 MB | `c:`: calibration, `cd.iso`, `FSP.BIN` | Kept |
| User area | 3 MB | Configuration and calibration, see [configurazione.md](configurazione.md) | Kept |

- Normal settings are still **reset first** (`ConfigReset`), except the calibration.
- The `full` and `smt` variants first copy the five calibration files to the card (`smt` only from the `FirmwareUpgrade` path), then mark the calibration as missing. Deduced: they also rewrite C with empty templates. **Do not use them.**
- On this camera block 45 is bad. From there on, firmware data sits one NAND block later than in the file. Block numbers in this document are NAND numbers.

## 3. Updating from the menu

1. `MountMedia` `80740a68` reads `FWUP.TXT`. First line: `upgrade dsp`, `ois`, `tsp` or `fpga`. Second line `keep`: do not delete `FWUP.TXT` after use. It has nothing to do with settings.
2. `FirmwareUpgradeStandard` takes the first `.elf` in the root folder and splits its name.
3. Half shutter confirms, Power cancels.
4. Settings are reset and saved.
5. `I43_UpgradeFlashFromCard` `801891e8` → `BurnUfcMain` `802e5d0c` → `DownloadCard` `802e2658` → `Burn` `802e72fc` → `BurnNand` `802eb8d4`. If it fails, it retries once.

**Keep only one `.elf` on the card.** `DownloadCard` looks for the first `.ELF` by itself, so with more than one the file checked in step 2 may not be the one written.

### Checks

| Check | If it fails | When |
|---|---|---|
| Battery ≥ half (entry 0x300) | Message and power off | Before |
| Model `columbus_iel`, extension `elf` | Message, firmware not written | Before |
| Variant | An unknown name counts as `full`: calibration copied to the card and marked as missing, **even before the model check** | Before |
| `DEFECTIVEPIXEL0.BIN` on the card | Restores the calibration instead of updating | Before |
| File opened, 64 bytes read | Error, nothing written | Before |
| Piece is a multiple of the block | Error 2 | Before |
| Sizes of B, C and user area equal to the old ones | Error 3 | Before |
| Enough total space | Error 4 | Before |
| — | **All unprotected blocks are erased** | — |
| Each piece read twice from the card and compared (`Read` `802e2b18`) | One retry, then error | **After** |
| Every written block read back | Block marked bad, moves to the next | **After** |
| End of memory | Error | **After** |

**Not checked:**

- **The ELF signature.** 64 bytes are read at `0x100000` without verifying them.
- **The total size.** `Read` compares the two reads with each other, not with the requested amount. The last, incomplete piece of a truncated file passes as good; the error comes only at the next piece.
- **Any checksum or signature.** The `crc`, `md5` and similar functions serve PNG, albums, audio and FPGA. The second boot and `AfbLoadElf` check nothing either. The only protection is the NAND error correction.

### If it fails

- The boot header is written **last**. After an error the camera is still on and running from RAM.
- There is one automatic retry, then the message stays, waiting for Power.
- If power is lost at that point, the memory has no valid header. **Do not power off and do not remove the battery.**

## 4. Boot sources and the ROM

The processor has its own ROM at `BFC00000`. It reads the second boot from the NAND and starts it. The source is chosen by hardware pins: bits 6–10 of register `B0802020`, with a copy in `90009400`. Codes from `HceGetResourceLocation` `80000c68`:

| Code | Source |
|---|---|
| `0` | Serial (UART) |
| `1`, `4` | SD card, MMC |
| `5`, `6`, `0x1D`, `0x1E` | Other card types |
| `0x10`–`0x17` | NAND, various types |
| `0x18`, `0x19`, `0x1A` | OneNAND, NOR |
| `0x1C` | **USB** |

This camera reads `0x431`, code `0x10`: NAND (proven).

### Restarting from another source

`AppSetMode` `801b04f4` → `Reboot` `8002d794` writes the source and jumps to the ROM at `BFC003D4`. It is reached from the monitor command `mode` and from USB command `1f` (`OnSetMode`). Nothing calls it in normal use.

| Mode | Restarts from |
|---|---|
| `0x14` | NAND |
| `0x18` (a mode, not a source: the source written is `1`) | SD card. **Do not use**, see below |
| `0x1B` | **USB** |
| other `0x1x` | Serial |

- **Proven**: `1f` with parameter `1b` replaces `1fab:4343` with **`0595:6161`**, USB 1.1, "Rom USB version 1.0.0", within 0.5 s. This is the ROM's emergency mode.
- **Not proven**: that restarting from NAND (`0x10`) starts the normal firmware.
- Firmware started from a card refuses to run: "Booting Zcam from external media is forbidden".

### The loader

The loader at `0x200` is a complete recovery program. The menu update does not use it: it is only for external boots. `BurnMain` `80015440` looks at the source and takes the firmware from there:

| Source | Function | Behavior |
|---|---|---|
| `1`, `5`, `6`, `0x1D`, `0x1E` | `DownloadCard` | First `.ELF` in the root folder. **Writes at once, without confirmation** |
| `0` | `DownloadUart` | 115200 baud, starts with command `0xF0` |
| `0x1C` | `DownloadUsb` | Device `0595:6161`, endpoints `01` and `81`, command `0xF0`, then the 64 bytes of parameters |
| others, including `4` and `0x18` | — | "Illegal download source", stops |

ROM and loader share identifier and endpoints. The USB version tells them apart: `0x110` ROM, `0x200` loader.

### No automatic fallback found

| Damage | Result without the key |
|---|---|
| Wrong resources or styles, healthy code | Probably boots: update again from the card (deduced) |
| Broken code in A, healthy resident ELF | Hangs at boot. The resident ELF has no emergency mode (deduced) |
| Unreadable resident ELF | The second boot enters an **endless loop** at `81000ABE` (seen) |
| Valid header, wrong code | Hangs: the ROM has already handed over (deduced) |
| Missing or erased header | The ROM decides. **Unknown** |

## 5. The second boot at `81000400`

This is the first code read from the NAND, stored in block 0. Without it the camera does not start. Twelve functions, all read:

| Address | Task |
|---|---|
| `81000400` | Entry: prepares the stack and calls the main function |
| `81000428` | Memory copy |
| `81000474` | **Main**: reads the header left by the ROM at `90009200`, prepares the NAND controller, loads the resident ELF and jumps to it |
| `81000604` | ELF loader: copies the segments and returns the entry. No checks |
| `81000798` | Is the block bad? Checks the first two pages through the ROM (`BFC02014`) |
| `8100086C` | NAND read: skips bad blocks and corrects errors (`BFC02E68`). If it cannot correct, it stops at `81000ABE` |
| `81000B14` | Prepares the serial port |
| `81000BA0` | Writes a text to the serial port |
| `81000C00` | Converts a number to hexadecimal digits |
| `81000C78` | Writes a value; printing disabled |
| `81000D14` | Reads a word and prints it |
| `81000E10` | Copies a word and prints source, destination and value |

The last four are diagnostic tools. No calls to `81000D14` and `81000E10` were found: the recovery key uses their space. The NAND controller microprogram is at `81000F60`.

## 6. The recovery key

**Play + full shutter from power off** opens the ROM's USB emergency mode before any firmware runs.

- It is a check at the start of the second boot, 67 words long, placed over `81000D14`–`81000F54`. The word at `81000424` leads to it.
- It reads the keys 16 times: Play (4.3) = 0, full shutter (7.3) = 0 **and Power (4.2) = 1**, that is, released. Then, like `Reboot`, it writes `0x1C` to `90009400` and jumps to `BFC003D4`.
- In any other case the normal boot continues. The check does not change clocks or pins.
- **260 bytes** change in block 0, between `0x698` and `0x1093`. The whole block still has to be erased and rewritten.

| Damage | Protected? |
|---|---|
| Resident ELF after block 0, part A, resources | Yes: the check runs earlier |
| Second boot or register list in block 0, or a write of block 0 cut short | **No** |
| Start of the resident ELF, also in block 0 | The key should still run (deduced), but fixing it means rewriting block 0 |

### Using it

1. Prepare the command on the computer first: `installa_custom.py … --togli` waits for the camera by itself (section 7).
2. Connect the cable **before** powering on.
3. From power off, hold Play + full shutter, without Power. `0595:6161` with USB version `0x110` appears; the screen stays off.
4. **Send the program at once.** After 1.5 s it was accepted; after about 20 s the ROM refused it with `Pipe error`. One test each, cause unknown.
5. Wait about 35 s: the loader appears as `0595:5780`.

- **Never call `d.reset()`** on the USB device: it blocks the ROM's data endpoints. Remove the battery to get out.
- For remote control too, the cable goes in before powering on with ▶ (Play). Otherwise `1fab:1027` appears instead of `1fab:4343`.

## 7. Installing and removing

[installa_custom.py](prove-usb/installa_custom.py) writes only the blocks that differ, never block 0. It needs a full private NAND read, made with [leggi_nand.py](prove-usb/leggi_nand.py) or by an earlier installation. **It writes to permanent memory:** read the [script warnings](prove-usb/README.md) first.

```
python3 analisi/studio/prove-usb/installa_custom.py BASE CUSTOM.bin BACKUP                       builds only, no USB
python3 analisi/studio/prove-usb/installa_custom.py BASE CUSTOM.bin BACKUP FOLDER --installa     writes CUSTOM
python3 analisi/studio/prove-usb/installa_custom.py BASE CUSTOM.bin BACKUP FOLDER --togli        puts BASE back
```

- `BASE`: the firmware now in the camera, official or custom. To return to the official one with `--togli`, `BASE` is the official file and `CUSTOM` the installed version.
- `BACKUP`: folder with a full NAND read that contains `BASE`. It tells where each block of the file is.
- `FOLDER`: a new folder for the copies made before and after.

`--installa`, in order:

1. Stops unless `BASE` and `CUSTOM` are known images (list `BUONE`: official, 0.3–0.7, 1.0).
2. Stops unless block 0 holds the whole recovery key, with correct error codes.
3. Reads the whole memory and stops unless every block to be written is the expected original.
4. For each block: receives it with a checksum, erases, writes, reads back inside the camera, up to 3 attempts. The computer then reads it twice and compares all codes.
5. If a block fails, puts the originals back before any power off.
6. Reads the whole memory again: only the planned blocks may have changed.
7. Powers the camera off with the same writes as `RtcPowerOff` and `PowerOff`. If it does not turn on again, remove the battery.

`--togli` only warns in steps 1 and 2 and goes on, because it is used for recovery. It works from the emergency mode, without the firmware.

If it prints `ATTENZIONE: NON SPEGNERE` ("do not power off"), do not power off.

Checks 1 and 2 were added after the last installation. They passed 17 tests on a simulated camera ([collauda_installa.py](../../firmware-custom/collauda_installa.py)); **not tested on the real camera**.

The key is installed by [installa_avvio.py](prove-usb/installa_avvio.py): `--prova` can write only block 600, `--scrivi` only block 0. While that program is still running, [soccorso_blocco0.py](prove-usb/soccorso_blocco0.py) can put the original block 0 back.

## 8. How recovery was proven

All on December 28, 2026.

| Step | Script | Result on the camera |
|--:|---|---|
| 1 | [riavvio_usb.py](prove-usb/riavvio_usb.py) | Healthy firmware enters the ROM's USB mode |
| 2 | [carica_emergenza.py](prove-usb/carica_emergenza.py) | The ROM accepts 1,048,576 bytes in 1.1 s. Samsung's loader never appears on USB |
| 3 | [prova_unica.py](prove-usb/prova_unica.py) | A chosen delay is measured: disappears at 1.08 s, calculated about 1.04 s. First sign that the ROM runs our code |
| 4 | [prova_led.py](prove-usb/prova_led.py) | Disappears at 9.76 s, just after the calculated start of `PowerInit` (9.54 s) |
| 5 | same, `--tutto --senza-power` | With `PowerInit` removed the loader answers as **`0595:5780`** after 34.99 s. That identifier exists only in our program: **the ROM runs the code it receives** |
| 6 | [leggi_nand.py](prove-usb/leggi_nand.py) | Full NAND backup: 65,536 pages, no errors, two identical reads, about 1 MB/s |
| 7 | [prova_salto.py](prove-usb/prova_salto.py) | Our program can return to emergency mode by itself (0.39 s). Keys can be read without firmware |
| 8 | [prova_scrittura.py](prove-usb/prova_scrittura.py) | Empty block 600 written, read back twice and erased. Rest of the memory unchanged |
| 9 | [ripristino.py](prove-usb/ripristino.py) | Firmware blocks 20 and 46 sent from the Mac to block 600: identical, including all 64 extra bytes per page |
| 10 | [avvio_emergenza.py](prove-usb/avvio_emergenza.py) | Key check tried in RAM only: works at the third attempt, final version at the fourth |
| 11 | [installa_avvio.py](prove-usb/installa_avvio.py) | Rehearsal on block 600, then **block 0 written** at 21:08, first attempt. The camera powers on normally |
| 12 | [prova_tasti_freddo.py](prove-usb/prova_tasti_freddo.py) | From power off, the keys open the emergency mode. First send, after 20 s, refused; second, after 1.5 s, accepted. NAND read without the firmware ever starting |
| 13 | [installa_custom.py](prove-usb/installa_custom.py) `--togli` | **Recovery from 0.1**, which did not boot: 17 blocks of 17 restored in 10 s, memory identical to before |

Notes:

- `PowerInit` stops the loader only when started from emergency mode. Why is unknown; the difference was seen once per variant.
- In the backup, 113 of the 115 official firmware blocks are identical. Block 0 differs (380 bytes of the camera's own data in the header) and so does block 5.
- A backup must not be written back blindly: extra area, bad blocks and error correction must be respected.
- The error codes are SmartMedia type. For the blocks tested, the camera calculates them by itself.

### Mistakes in the key check

- The first two attempts in RAM hung the camera. The code read clock register `B000800C`, added a bit and wrote it back. **That register always reads 0**, so every other clock was turned off (deduced).
- **Written to block 0, this error would have blocked the camera at every power on.** The RAM tests caught it.
- Pin selection and direction registers cannot be read back either. The final version writes no registers.

### Failed ROM reads

The ROM content was never read, so its fallback remains unknown.

- From running firmware ([leggi_rom.py](prove-usb/leggi_rom.py), [copia_rom.py](prove-usb/copia_rom.py)): bus error at `BFC00000`, also with 64 clock and register combinations.
- From emergency mode ([spedisci_rom.py](prove-usb/spedisci_rom.py), [leggi_rom_emergenza.py](prove-usb/leggi_rom_emergenza.py)): no data.
- As the first action of our program ([leggi_avvio.py](prove-usb/leggi_avvio.py)): bus error on every read of `BFC00000`–`BFC03FFF`. It is protected.

## 9. Why 0.1 did not boot

Symptom, reported by the user: the lens comes out, the screen and the button stay dark. The 17 blocks in memory were correct, so the write was not the cause.

The firmware loads in 4 sections (`AppAfbLoader`), in this order: resident ELF; `80084B20` (sensor, exposure, white balance); `8061A540` (menus); `802244E8`.

1. After section 2, `AppBootSectionInit` starts the `HcePreBoot` thread while the last two sections are still loading (seen).
2. That thread runs `InitPreBootProc2` → `AwbStart` → `AwbPhotoStyler`, and `AeConstructor` → `AeSetPhotoStylerGamma`, whatever the style (seen).
3. 0.1 hooked these functions to code at `80792304`–`80793E9C`, in the menu section (seen). It jumped into memory that was still empty (deduced).
4. 0.4 has the same looks with the code in section 2, and it boots. This confirms the cause.

The RAM test of 0.1 could not show this: all sections were already loaded. The 19 emulator tests did not cover it either. 0.2 has the same hooks and was never installed.

**Rule:** code hooked from a section must be in the same section or an earlier one. `costruisci.py` now rejects other hooks. The declared exception is `HCE_PCConstructor`, which already uses the menu section before the hook.

[collauda_avvio.py](../../firmware-custom/collauda_avvio.py) runs six real boot functions with 13 styles and the last two sections empty. Failures out of 78: official 0, 0.1 65, 0.2 78, 0.3–0.6 0. It is not a full boot.

## 10. Installation history

Each version was written over the previous one, except 0.3, written over the restored official firmware. From 0.3 on, every block succeeded and a full read showed only those blocks changed.

| Version | Date, 2026 | Adds | Blocks written | Result |
|---|---|---|---|---|
| 0.1 | Dec 28, 21:22 | Looks, ISO 6400, USB control | 17: 3, 14, 15, 26, 59–62, 73, 97–104 | **Does not boot.** Removed with the recovery key |
| 0.2 | — | 0.1 + Manual | — | Never installed, same defect |
| 0.3 | Dec 28, 21:45 | ISO 6400 | 3: 60, 61, 62 | Works |
| 0.4 | Dec 28, 22:01 | Three looks | 16: 3, 8, 14, 15, 60–62, 73, 97–104 | Works |
| 0.5 | Dec 28, 22:19 | RAW entry in Program | 9: 8, 16, 51, 60, 61, 62, 67, 68, 73 | Works |
| 0.6 | Dec 28, 22:36 | RAW in MENU > Fn, USB control without `WDM.txt` | 8: 26, 51, 59, 60, 61, 62, 67, 68 | Works; USB control proven |
| 0.7 | Dec 28 | Faster shooting | 3: 8, 14, 16 | Works |
| **1.0** (was 0.8) | Dec 29 | Faster menus | 4: 27, 59, 60, 63 | Works. Only the number changed from 0.8: nothing to reinstall |

"Works" is what the user reported; the block checks were read by the installer. 0.6 was also checked over USB: 2,188 words of 2,188 present in memory, and it boots with a new look saved.

## Open questions

- Does the ROM fall back to USB, card or serial by itself when the NAND is not valid?
- In what form does the ROM want the file on the card: name, sector or file system? Not to be tested: the loader writes without asking.
- Why does the ROM refuse a program after about 20 s?
- Why does `PowerInit` stop the loader only in emergency mode?
- Does the key work on other cameras? Recovery is proven on one only.
- Does the camera really turn off after the installer's command? It leaves USB, but this alone does not prove it.
- Do `full` and `smt` really rewrite C? Their files are not available.
- Where are the source pins and the serial port on the board? Finding out requires opening the camera.

## Public sources

- No public recovery procedure, key combination or tool was found for ST500/TL220, and no document on the USB ROM `0595:6161`.
- [coolpix-p600-re](https://github.com/aiaadikari-glitch/coolpix-p600-re): a Nikon with a Zoran COACH chip and the same loader (`DownloadCard`, `DownloadUart`, `DownloadUsb`). Modified firmware blocked it: [report](https://github.com/aiaadikari-glitch/coolpix-p600-re/blob/main/docs/POSTMORTEM_stage3e_brick.md). Its author says recovery is entered [only with the pins](https://github.com/aiaadikari-glitch/coolpix-p600-re/blob/main/docs/brick_recovery.md), by opening the camera. Not verified here; the chip may be of another generation.
- [Samsung ST500 service guide](https://www.scribd.com/document/223445939/Firmware-Update-for-camera-samsung-ST-500): seems to cover the full update. Not read, it requires an account.
- ["Zoran Coach Digital Camera ROM" driver](https://driverpack.io/en/devices/webcamera/zoran/coach-digital-camera-rom?os=windows-10-x64) for Windows: a hint, page not read.
