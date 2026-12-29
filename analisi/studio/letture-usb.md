# First USB readings

Session of December 28, 2026, on one ST500 with global firmware 1008241. Only read commands were sent: `f8`, `03` and `0d`. Later tests, which also shoot and write, are in [prove-usb.md](prove-usb.md).

**Read on the camera** · **seen** in the code · **deduced** · **unknown**. Raw numbers are not physical units unless the text says so.

## Summary

1. 51 parameters were read twice. 48 values were identical; three analog channels changed.
2. The display has 960 × 240 dots, that is 320 × 240 RGB pixels.
3. Eight parameters must never be read: they depend on an open video or change something.
4. The TL220 firmware is a different build. **Do not use TL220 firmware on the ST500.**

## 1. Connection

Read on the camera, from macOS:

| Item | Value |
|---|---|
| Name | Samsung Digital Camera |
| VID:PID | `1fab:4343` |
| Mode | USB remote control, mode 0 |
| Speed | USB 2.0, 480 Mbit/s |
| Configuration | 1 |
| Interface | 0, class 0/0/0 |
| Bulk endpoints | `0x01` OUT and `0x81` IN, packets up to 512 bytes |
| Reply to `f8` | `b1 10 00 00 01 11 f1 a1 79 04` |

The reply to `f8` means processor `10b1`, platform `1101.a1f1.0479`.

Requests: `bmRequestType` = `0xC0`, `wValue` = `0x0300` (`03`) or `0x0D00` (`0d`), parameter in `wIndex`, `wLength` exactly 4 (`03`) or 2 (`0d`). One at a time, about 30 ms apart. Replies are little-endian. The full command table is in [usb.md](usb.md).

## 2. The 51 parameters

Read with command `03`. Hex values are shown as 32-bit numbers, not in byte order. The values were read on the camera; the meanings come from the code. "Second reading" is filled in only where the value changed.

| Parameter | Hex answer | Decimal | Second reading | Interpretation |
|---|---|--:|--:|---|
| `0x049` | `00000002` | 2 | | ADC channel 0 (`AdcReadDirect`) |
| `0x04a` | `000000f9` | 249 | | ADC channel 1: battery voltage |
| `0x04b` | `000000ff` | 255 | | ADC channel 2: quantity unknown |
| `0x04c` | `000000f8` | 248 | 249 | ADC channel 3: unknown |
| `0x04d` | `0000006a` | 106 | 117 | ADC channel 4: sensor thermistor |
| `0x04e` | `00000069` | 105 | 115 | ADC channel 5: unknown |
| `0x04f` | `000000ff` | 255 | | ADC channel 6 |
| `0x050` | `00000000` | 0 | | Stored analog value, channel 0 (deduced) |
| `0x051` | `00000000` | 0 | | Stored analog value, channel 1 (deduced) |
| `0x052` | `000000ff` | 255 | | Stored analog value, channel 2 (deduced) |
| `0x053` | `00000000` | 0 | | Stored analog value, channel 3 (deduced) |
| `0x054` | `00000000` | 0 | | Stored analog value, channel 4 (deduced) |
| `0x055` | `00000000` | 0 | | Stored analog value, channel 5 (deduced) |
| `0x056` | `00000000` | 0 | | Stored analog value, channel 6 (deduced) |
| `0x05c` | `00000001` | 1 | | Internal autofocus variable |
| `0x05d` | `00000001` | 1 | | Internal variable |
| `0x05e` | `00000001` | 1 | | Internal white balance variable |
| `0x05f` | `00000005` | 5 | | Internal variable |
| `0x061` | `0000000d` | 13 | | Internal variable |
| `0x062` | `00000003` | 3 | | Internal variable |
| `0x067` | `00000003` | 3 | | Internal variable |
| `0x069` | `00000001` | 1 | | Internal variable |
| `0x06a` | `00000004` | 4 | | Internal variable |
| `0x06b` | `00000008` | 8 | | Internal variable |
| `0x06c` | `00000005` | 5 | | Internal variable |
| `0x06d` | `0000000a` | 10 | | Internal variable |
| `0x070` | `0000000f` | 15 | | Sum of two `DcfGetInfo` values (types 7 and 1), probably counts; not a bit field |
| `0x073` | `00000000` | 0 | | `AudioGetVolumeLevel` |
| `0x078` | `000001f4` | 500 | | `AudioGetVolume` |
| `0x085` | `00000001` | 1 | | `DisplayGetCaps(0,3)` |
| `0x086` | `00000003` | 3 | | `DisplayGetCaps(0,4)` |
| `0x089` | `000003c0` | 960 | | Display width: `DisplayGetCaps(0,2)`, driver field `+0x10` |
| `0x08a` | `000000f0` | 240 | | Display height: `DisplayGetCaps(0,1)`, driver field `+0x14` |
| `0x09e` | `00000050` | 80 | | Printed date position, first value: `CaptureGetCaps(0x2f)` |
| `0x09f` | `00000028` | 40 | | Printed date position, second value: `CaptureGetCaps(0x2f)` |
| `0x0a2` | `00000000` | 0 | | Destination memory for copying: `_uiFoDstDrive` |
| `0x0ac` | `00000064` | 100 | | Internal variable |
| `0x0ad` | `00000000` | 0 | | `CaptureGetCaps(0x31)` |
| `0x0af` | `00000000` | 0 | | Defective pixels, low threshold |
| `0x0b0` | `00000000` | 0 | | Defective pixels, high threshold |
| `0x0bb` | `00000140` | 320 | | Menu area width |
| `0x0bc` | `000000f0` | 240 | | Menu area height |
| `0x0c9` | `00000000` | 0 | | `_uiLscCalib` |
| `0x0d4` | `00000001` | 1 | | Field of the current media |
| `0x104` | `00000000` | 0 | | DPOF status |
| `0x107` | `00000140` | 320 | | GDI device caps |
| `0x108` | `000000f0` | 240 | | GDI device caps |
| `0x10a` | `000000f0` | 240 | | GDI device caps |
| `0x112` | `000002d0` | 720 | | `SensorGetCaps(0,1)` |
| `0x114` | `00000bd0` | 3024 | | `SensorGetCaps(1,1)` |
| `0x117` | `00000064` | 100 | | Internal variable |

- **Second reading**: 12:31 the same day, with [`leggi_parametri.py`](prove-usb/leggi_parametri.py), no errors. The first values are a transcription of direct `pyusb` calls; the second run confirms them.
- `0x04d` and `0x04e` rose together, so `0x04e` may be a second temperature (deduced). Whether a higher number means warmer is unknown.
- Do not take 720 and 3024 as sensor resolutions: their meaning is unknown.
- **16-bit check**: `0d` with parameter `0x89` returned `c0 03`, that is 960, the same as `03`. It was not repeated in the second run.

## 3. The display

- The values 960 and 240 match fields `+0x10` and `+0x14` of the `sDisplay` table at `0x800a59a0` (seen).
- That table has ID `0x1b`. `HceRegisterLcd` calls `DisplayRegisterUnipacUps051b25i` and sets `_guiHceCurrentDisplay = 0x1b` (seen).
- The other two local `sDisplay` tables hold 720 × 480 and 720 × 576 (seen).
- 960 × 240 = 230,400 dots, the "230K" of the manual. With three subpixels per pixel this is **320 × 240 RGB pixels** (deduced, almost certain).

## 4. Parameters never to read

[`leggi_parametri.py`](prove-usb/leggi_parametri.py) always refuses these eight.

| Parameter | Why |
|---|---|
| `0x11c` | Timed out on the camera (`Errno 60`). Calls `MovieGetCaps(0x33)` and `ApsAviGetCaps(...,2)` without checking that a video is open |
| `0x11d`, `0x177`, `0x1a4` | Use the same video reference as `0x11c`; not tried |
| `0x103` | `AppDpofGetAndResetError` clears `_eDpofError` |
| `0x213` | Reads `_uwPtpXferStatus`, then clears it |
| `0x12f` | Writes to the media handle and calls `_fx_ms_driver` |
| `0x601` | Clears an internal counter and prints the state of all memory |

The likely cause of the `0x11c` timeout is a **null pointer** (deduced): the video reference is zero after power on and is set back to zero after `ApsAviClose`. After the timeout the camera was still listed as `1fab:4343`; nothing else was sent in that session.

Other parameters outside the table were not read. Some depend on the card, a video or the system state. Known ones are in [messaggi-parametri.md](messaggi-parametri.md).

## 5. Reading again

Use [`leggi_parametri.py`](prove-usb/leggi_parametri.py); examples are at the top of the file. `--list-safe` and `--dry-run` never open the camera. A real reading checks `f8` first and stops at the first error. Do not retry after a timeout.

## 6. Comparison with the TL220

| Firmware | ELF inside | Size | SHA-256 of the ELF |
|---|---|--:|---|
| `ST500_FW_1008241.zip` | `COLUMBUS_IEL-DSP-1008241-up.elf` | 16,121,920 bytes | `eef1a0a163b809ef48b49cba707983f457f58094e354bd347c7d3cf00e2a0c69` |
| `TL220_FW_file_008244.zip` | `COLUMBUS_IEL-DSP-1008244-up.elf` | 16,384,064 bytes | `4333a84ee2724def2acf86e4c10171026113037f47861aa4293f97d219e487ea` |

- Both contain `SAMSUNG ST500 / SAMSUNG ST510 / VLUU ST500 / SAMSUNG TL220`. This suggests one family (deduced); it does not prove compatibility.
- Addresses and versions differ. The version marker ends in `-G` on the ST500 and `-U` on the TL220.
- A filtered comparison of the texts showed no new user controls.

**Do not use TL220 firmware on the ST500.**

## 7. Specifications from the manual

From the official Samsung manual `ST500_ST510_English.pdf`, on the [ST500 support page](https://www.samsung.com/it/support/model/EC-ST500ZBPSIT/). Not measured here.

| Item | Value |
|---|---|
| Sensor | CCD 1/2.33", about 12.2 effective megapixels (12.4 total) |
| Lens | Schneider-KREUZNACH 4.9–22.5 mm, equivalent to 27–124.2 mm |
| Zoom | 4.6× optical, up to 5× digital when shooting |
| Main display | 3.0" TFT, Wide QVGA (230K), full touch |
| Front display | 1.5" TFT (61K) |
| Stabilization | DUAL IS (OIS + DIS) |
| Video | H.264, up to 20 minutes |
| Photos | JPEG |
| Faces | Up to 10 detected, 14 registered, 5 in one scene, 6 favorites |
