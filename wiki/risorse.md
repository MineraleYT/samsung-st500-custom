# Resource disk

[Home](README.md)

Inside the firmware, at position `0xa44840`, there is a small FAT16 disk named `RESOURCE_A`, which the camera sees as `a:`. It holds 67 files. Descriptions come from the name and, where the wiki says so, from the content.

Copy of the files: `analisi/risorse/`, not included in the public copy (Samsung files).

| File | Bytes | Content |
|---|--:|---|
| `ADC.BIN` | 3,586 | Sensor converter |
| `AE.BIN` | 190 | Exposure |
| `AF.BIN` | 72 | Focus |
| `AGC.BIN` | 1,049 | Signal gain |
| `AGCCFG.BIN` | 13 | Signal gain |
| `AVIMODELSTR.BIN` | 16 | Texts put in videos |
| `AVISTRLSTR.BIN` | 38 | Texts put in videos |
| `AVISTRNSTR.BIN` | 24 | Texts put in videos |
| `AWBCFG.BIN` | 54 | White balance |
| `AWBSETTINGS.BIN` | 24 | White balance |
| `B.BIN` | 4,592 | Video microcode (from the name) |
| `COPMASKING.BIN` | 7,082 | Coprocessor program for AAC audio (see [Auxiliary code](codice-ausiliario.md)) |
| `COPNMRLOOP1.BIN` | 7,413 | Coprocessor program for AAC audio (see [Auxiliary code](codice-ausiliario.md)) |
| `COPQTTABLE.BIN` | 6,277 | Coprocessor program for AAC audio (see [Auxiliary code](codice-ausiliario.md)) |
| `COPTRANSFORM.BIN` | 5,282 | Coprocessor program for AAC audio (see [Auxiliary code](codice-ausiliario.md)) |
| `CTLUT1.BIN` | 7,844 | White balance |
| `DLUT.BIN` | 64 | Curve or table for display or brightness (from the name) |
| `EPS_GCP0.BIN` | 124 | Resizing table (from the name) |
| `EPS_XSCL.BIN` | 64 | Resizing table (from the name) |
| `GAMMADDE1.BIN` | 256 | Curve or table for display or brightness (from the name) |
| `GPP.BIN` | 4,252 | Auxiliary processor microcode |
| `H264BCODEC10.BIN` | 16,384 | Video encoder microcode |
| `H264BSHUTTLECODE.BIN` | 16,384 | Video encoder microcode |
| `H264BVOCODEC10.BIN` | 16,384 | Video encoder microcode |
| `H264GPPCABACC10.BIN` | 16,384 | Video encoder microcode |
| `H264GPPCABACSHUTTLECODE.BIN` | 16,384 | Video encoder microcode |
| `H264ICODEC10.BIN` | 16,384 | Video encoder microcode |
| `H264ISHUTTLECODE.BIN` | 16,384 | Video encoder microcode |
| `H264IVOCODEC10.BIN` | 16,384 | Video encoder microcode |
| `H264PCODEC10.BIN` | 16,384 | Video encoder microcode |
| `H264PSHUTTLECODE.BIN` | 16,384 | Video encoder microcode |
| `H264PV0CODEC10.BIN` | 16,384 | Video encoder microcode |
| `H264VLDCODEC10.BIN` | 2,352 | Video encoder microcode |
| `I.BIN` | 928 | Video microcode (from the name) |
| `LCLUT0.BIN` | 1,028 | Correction table, for the display judging by the name |
| `LCLUT1.BIN` | 1,028 | Correction table, for the display judging by the name |
| `LCLUT2.BIN` | 1,028 | Correction table, for the display judging by the name |
| `LCLUT3.BIN` | 1,028 | Correction table, for the display judging by the name |
| `LCLUT4.BIN` | 1,028 | Correction table, for the display judging by the name |
| `LCLUT5.BIN` | 1,028 | Correction table, for the display judging by the name |
| `MAIN.SORT.TXT` | 1,182,141 | List of firmware symbols: the names in this wiki come from here |
| `MEDIAFORMAT.BIN` | 67 | Names written when formatting a memory |
| `MPG1BCODEC10.BIN` | 16,384 | Video encoder microcode |
| `MPG1GPPCODEC10.BIN` | 16,384 | Video encoder microcode |
| `MPG1ICODEC10.BIN` | 16,384 | Video encoder microcode |
| `MPG1PCODEC10.BIN` | 16,384 | Video encoder microcode |
| `MPG1VLCECODEMEMORYC10.BIN` | 2,372 | Video encoder microcode |
| `MPG1VLDCODEMEMORYC10.BIN` | 2,116 | Video encoder microcode |
| `MPG4BCODEC10.BIN` | 16,384 | Video encoder microcode |
| `MPG4GPPCODEC10.BIN` | 16,384 | Video encoder microcode |
| `MPG4ICODEC10.BIN` | 16,384 | Video encoder microcode |
| `MPG4ISHUTTLECODEC10.BIN` | 16,384 | Video encoder microcode |
| `MPG4PCODEC10.BIN` | 16,384 | Video encoder microcode |
| `MPG4PSHUTTLECODEC10.BIN` | 16,384 | Video encoder microcode |
| `MPG4VLCECODEMEMORYC10.BIN` | 3,380 | Video encoder microcode |
| `MPG4VLDCODEMEMORYC10.BIN` | 1,944 | Video encoder microcode |
| `P.BIN` | 3,320 | Video microcode (from the name) |
| `PW_RES.BIN` | 3,582,640 | Planetweb menu graphics: 1388 images and 895 texts in 26 languages, [decoded](../analisi/studio/interfaccia.md#4-pw_resbin) |
| `TG.BIN` | 2,574 | Sensor timing |
| `TGCFG.BIN` | 12 | Sensor timing |
| `USBDEVDESC.BIN` | 6 | USB VID and class |
| `USBMODEDESC.BIN` | 60 | PID for each USB mode |
| `USBMSINQSTR.BIN` | 28 | USB texts |
| `USBSTRINGS.BIN` | 62 | USB texts |
| `VIDSIZE.BIN` | 2 | Video size, empty |
| `WAVEXIF.BIN` | 44 | Texts put in audio files |
| `YLUT.BIN` | 64 | Curve or table for display or brightness (from the name) |

## Drives

[`AppResourceGetPath`](piattaforma/funzioni-03.md) recognizes these letters: `A:` resources, `B:` `C:` `S:` internal partitions, `I:` memory in use, `R:` `E:` `D:` other drives. The calibration of each camera is in `C:` and is **not part of the firmware**.
