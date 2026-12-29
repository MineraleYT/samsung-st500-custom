# Calibration, configuration, special card files and factory modes

Global ST500 firmware 1008241. Read from the code, except copying the calibration over USB, which was tested: [salva_taratura.py](prove-usb/salva_taratura.py).

**V** seen in the code · **D** deduced · **?** unknown. Facts without a mark are seen in the code.

## Summary

1. The calibration lives in two places: five files in the internal `C:` partition, and configuration entries from 300 up. **Save both.**
2. The configuration is stored in three copies, **without a checksum**.
3. Resetting the settings only touches entries 0–174. The calibration stays.
4. The firmware contains a function that loads a look from a text file on the card, but nothing calls it.
5. `aesetlscbin.txt`, `ANI_UPGRADE.TXT`, `C_IELOIS.HEX` and factory scripts write to the camera. **Do not use them.**

## 1. Saving the calibration

**Never publish these copies**: they contain the camera's serial number.

### Over USB (tested, recommended)

[salva_taratura.py](prove-usb/salva_taratura.py) does this. It only reads:

- The configuration map `gwE2PRomMap` is in RAM at `0x80006B98`: 1000 bytes, one per entry number.
- `f1` + `f3` read logical sectors. Memory types: 2 = internal photos, 3 = A, 4 = B, **5 = C**, 7 = card. The address is in bytes from the start of the partition.
- `f2` is the command that **writes**. **Never use it.**

### With three empty text files (not tested)

`AeDebugInit` `801cec08` runs once, at the hundredth preview frame. If it finds `aedebug.txt`, two other names copy the calibration **from `C:` to the card**:

| File on the card | Function | What it copies |
|---|---|---|
| `aegetlscbin.txt` | `AeDebugGetLscBin` | the existing `LSCLUT0.BIN`–`LSCLUT9.BIN` |
| `aegetdefectbin.txt` | `AeDebugGetDefectBin` | the existing `DEFECTIVEPIXEL0`–`9.BIN` and `DEFECTIVEPIXVD0`–`9.BIN` |

1. Use a card formatted in the camera, with no other files.
2. Put `aedebug.txt`, `aegetlscbin.txt` and `aegetdefectbin.txt` in the root. Content does not matter. **Never `aesetlscbin.txt`**: it does the opposite and writes to `C:`.
3. Charged battery, no USB, no other keys. Switch on in a shooting mode and wait about ten seconds.
4. Switch off and copy the `.BIN` files to two places. Check their sizes (section 2): the copy does not report errors.
5. **Remove the `.BIN` and `.txt` files from the card at once.** With them there, switching on with Tele + half shutter starts a restore and then deletes them.

This saves only the files, not entries 300–821 (black, flash white, focus, zoom, stabilizer, accelerometer, serial number).

### Hidden service menu (avoid)

The maker's own backup (`S_UpgradeFW` `80731a48`, `CheckAdjData` `80731620`), with dangerous keys next to each other.

- Entered with **Power + half shutter + Wide**. If a `COLUMBUS_IEL*.ELF` is on the card, it **updates at once, without asking**.
- With an empty card it shows "File Name ERR". Holding Tele for 3 seconds opens "Tele : Back up / Wide : Restore / Pb : Exit".
- Back up writes `config_data.txt` (1000 decimal numbers) and the five files to the card, and sets entries 0x2EF = 1 and 0x16 = 0 in the camera. If file 0 or 1 is "NOT ADJUSTED", the files after it are skipped.
- **Wide** restores. Half shutter restores and then deletes the files. Play opens "One Card", which changes entry 0x2E6.

## 2. Calibration files

### Defective pixels

`DEFECTIVEPIXEL0.BIN` and `DEFECTIVEPIXEL1.BIN` are for photos; `DEFECTIVEPIXVD0.BIN` and `DEFECTIVEPIXVD2.BIN` for preview and video. Little-endian. Which one serves which sensor mode is unknown.

| Offset | Type | Content |
|---|---|---|
| 0 | u32 | Number N of pixels |
| 4 + 8·i | u32 | X. Bit 31 is a flag: `CaptureDphcLoad` skips the first entries that have it |
| 8 + 8·i | u32 | Y |

- Sorted by row, then column.
- 68 bytes (8 pixels) = empty template, "NOT ADJUSTED". The status shown also depends on entry 0x2AE.
- If the file is missing or has 0 pixels, `CaptureDphcLoad` **halts the camera**. Another reason to leave `C:` alone.

### Lens shading: `LSCLUT0.BIN`

| Offset | Content |
|---|---|
| 0–811 (`0x32C`) | Chip parameter block (`LscGetParamSize`) |
| 8 and 10 | Two 16-bit values tied to center or size; `AeCheckLensShadingLut` adds the X and Y crop (D) |
| 300–555 | 64 32-bit words; bits 8–18 hold a value that must not exceed 2000 |
| 812 | 1 byte: percentage applied. If missing, entry 0x22D (80) is used |

- 788 bytes = empty template. Below 812 bytes `Init_LoadResource` **turns the correction off**.
- `LscScaleLut` scales R, G and B separately: usable for a look with vignetting or tinted edges, in RAM (D).

### Other files in `C:`

`FSP.BIN` holds platform settings: 16-bit words, with `0xFAAC` at start and end as the only check (`AppCsRestore`). `B:\USP.BIN` has the same format. `cd.iso` is the PC software.

## 3. How the configuration is stored

The table `records` `800602F8` has 900 entries of 10 bytes: value, minimum, maximum, default, size (1 or 2 bytes). The map `gwE2PRomMap` `80006B98` holds the same values, one byte per number; 2-byte entries also use the next number.

| Blocks in the user area | Bytes | Content |
|---|---|---|
| 0, 1, 2 | 0–0xD2 | Settings, three equal copies |
| 3, 4, 5 | 0x12C–0x335 | Calibration, three copies |
| 6, 7, 8 | 0x2E4–0x335 | Factory data, three copies |

- **Reading** takes the first readable copy, without comparing them.
- **Validity:** only byte 0 = `0x51` and byte 1 = `0xAE`. If wrong, `ConfigLoadAll` resets entries 0–174 and still reads the calibration.
- **Out-of-range values** go back to default, one by one.
- **Writing:** `ConfigSet` changes only RAM. `ConfigSaveAll` writes, if something changed, at power off, when leaving the settings, and during updates.
- **Reset** (`ConfigReset`): entries 0–174, except 2, 0x5B, 0x5C and 0x5F. `SetResetAll` also keeps language, video output, time zone and daylight saving.

Removing the battery while the camera is on avoids saving changes made in RAM (D).

## 4. The entries

Defaults and limits come from the table and are always certain. The last column refers to the meaning.

Exposure code uses `AeHWGetConfig`/`AeHWSetConfig`, which reach the same entries.

### Settings (0–174, cleared by a reset)

| Entry | Hex | Meaning | Default | Limits | Bytes | |
|--:|---|---|--:|---|--:|:-:|
| 0 | `0x0` | First validity byte (0x51) | 81 | 0–255 | 1 | V |
| 2 | `0x2` | Year set | 2009 | 0–2050 | 2 | V |
| 4 | `0x4` | DCF folder number (100–999) | 100 | 0–999 | 2 | V |
| 6 | `0x6` | Last file number (0–9999) | 0 | 0–9999 | 2 | V |
| 8 | `0x8` | Selected scene (`SetSceneMode`) | 0 | 0–13 | 1 | V |
| 9 | `0x9` | Video size (0–3; values above 3 go back to 0) | 0 | 0–5 | 1 | V |
| 10 | `0xA` | Video frame rate (index 0–2) | 1 | 0–3 | 1 | V |
| 11 | `0xB` | Video stabilizer (`GetSysStabilizer`) | 0 | 0–1 | 1 | V |
| 12 | `0xC` | Video sound muted (`GetSysVoiceMute`) | 0 | 0–1 | 1 | V |
| 13 | `0xD` | File numbering: series or reset (`SetFileName`). Which value is which is unknown | 1 | 0–1 | 1 | V |
| 14 | `0xE` | Auto power off: 0 never, 1 = 60 s, 2 = 180 s, 3 = 300 s, 4 = 600 s (`gulAutoPowerOffTimeSec`) | 2 | 0–4 | 1 | V |
| 15 | `0xF` | Language (0–25) | 0 | 0–25 | 1 | V |
| 16 | `0x10` | Date format | 3 | 0–3 | 1 | V |
| 17 | `0x11` | Date printed on photos (0–2) | 0 | 0–2 | 1 | V |
| 19 | `0x13` | AF assist lamp | 1 | 0–1 | 1 | V |
| 20 | `0x14` | Volume (0–3) | 2 | 0–3 | 1 | V |
| 21 | `0x15` | Display brightness | 0 | 0–3 | 1 | V |
| 22 | `0x16` | Video output standard (NTSC/PAL) | 0 | 0–1 | 1 | V |
| 23 | `0x17` | Review after the shot (`SetQuickView`): 0, 0.5, 1 or 3 s; 0 speeds up shooting | 1 | 0–3 | 1 | V |
| 24 | `0x18` | USB connection type | 0 | 0–2 | 1 | V |
| 25 | `0x19` | Start image; 2 = user image `B:\IMG01234.JPG` | 0 | 0–3 | 1 | V |
| 26 | `0x1A` | Start sound | 0 | 0–3 | 1 | V |
| 27 | `0x1B` | Shutter sound | 1 | 0–3 | 1 | V |
| 28 | `0x1C` | Display power save | 0 | 0–1 | 1 | V |
| 29 | `0x1D` | Key sound | 3 | 0–3 | 1 | V |
| 30 | `0x1E` | AF sound | 1 | 0–1 | 1 | V |
| 31 | `0x1F` | AF area (0–4); 3 = tracking | 0 | 0–4 | 1 | V |
| 35 | `0x23` | Self-timer sound | 1 | 0–1 | 1 | V |
| 36 | `0x24` | Custom red; 8 = neutral | 8 | 0–16 | 1 | V |
| 37 | `0x25` | Custom green; 8 = neutral | 8 | 0–16 | 1 | V |
| 38 | `0x26` | Custom blue; 8 = neutral | 8 | 0–16 | 1 | V |
| 39 | `0x27` | ISO index: 0 auto, 1–8 = 80, 100, 200, 400, 800, 1600, 3200, 6400 | 0 | 0–8 | 1 | D |
| 40 | `0x28` | White balance: 0 auto, 1 daylight, 2 cloudy, 3 and 4 fluorescent, 5 tungsten, 6 custom (6 is deduced) | 0 | 0–6 | 1 | V |
| 41 | `0x29` | Exposure compensation; 6 = 0 EV | 6 | 0–12 | 1 | V |
| 42 | `0x2A` | Photo size | 2 | 0–9 | 1 | V |
| 43 | `0x2B` | JPEG quality | 1 | 0–2 | 1 | V |
| 44 | `0x2C` | Metering: 0 multi, 1 spot, 2 center | 0 | 0–2 | 1 | V |
| 45 | `0x2D` | Color effect (0–7) | 0 | 0–7 | 1 | V |
| 46 | `0x2E` | Sharpness (0–4); 2 = center | 2 | 0–4 | 1 | V |
| 47 | `0x2F` | Frame effect (`Cmd_Effect` 3). Cleared at power on | 0 | 0–9 | 1 | V |
| 48 | `0x30` | Out-of-focus effect (`Cmd_Effect` 1). Cleared at power on | 0 | 0–4 | 1 | V |
| 49 | `0x31` | Composite effect (`Cmd_Effect` 2). Cleared at power on | 0 | 0–4 | 1 | V |
| 52 | `0x34` | Flash in Program mode | 1 | 0–6 | 1 | V |
| 53 | `0x35` | Flash in Night mode (`08`) | 0 | 0–6 | 1 | V |
| 58 | `0x3A` | Shooting mode minus 2 (`SetCaptureMode`) | 0 | 0–24 | 1 | V |
| 60 | `0x3C` | Last mode used, restored at power on | 2 | 0–30 | 1 | V |
| 61 | `0x3D` | Playback volume (0–30) | 20 | 0–30 | 1 | V |
| 62 | `0x3E` | Used when leaving mode `04` for the playback notice. Meaning unclear | 0 | 0–1 | 1 | ? |
| 78 | `0x4E` | Read only by `AudioComm_CtrlSound`; if 0, a different level. Probably left from other models | 15 | 0–30 | 1 | D |
| 80 | `0x50` | Read only by `AudioComm_CtrlSound`; if 0, a different level. Probably left from other models | 0 | 0–1 | 1 | D |
| 87 | `0x57` | Read only by `AudioComm_CtrlSound`; if 0, a different level. Probably left from other models | 0 | 0–1 | 1 | D |
| 88 | `0x58` | Long exposure time (index 0–9) | 0 | 0–9 | 1 | V |
| 89 | `0x59` | Long exposure aperture (index 0–2) | 0 | 0–2 | 1 | V |
| 91 | `0x5B` | Production test, key 1 (0x51) | 0 | 0–255 | 1 | V |
| 92 | `0x5C` | Production test, key 2 (0xAE) | 0 | 0–255 | 1 | V |
| 95 | `0x5F` | Battery threshold group: 0 = entries 0x2FB–0x2FF, other = 0x300–0x304. `InitPreBootProc1` always sets it to 2 | 2 | 0–2 | 1 | V |
| 100 | `0x64` | Scene effect, field `sSysSet+0x1e`. Cleared at power on | 0 | 0–9 | 1 | ? |
| 104 | `0x68` | Scene effect, field `sSysSet+0x20`; if not 0, turns face detection off. Cleared at power on | 0 | 0–1 | 1 | ? |
| 105 | `0x69` | Saturation switch (0/1, `SetSaturation`) | 0 | 0–1 | 1 | V |
| 106 | `0x6A` | Contrast (0–4); 2 = center | 2 | 0–4 | 1 | V |
| 107 | `0x6B` | Saturation level (0–4); 2 = center | 2 | 0–4 | 1 | V |
| 110 | `0x6E` | On-screen information (0–4) | 0 | 0–4 | 1 | V |
| 112 | `0x70` | Focus zone in anti-shake mode `04` | 0 | 0–1 | 1 | V |
| 121 | `0x79` | Flash in Smart Auto (`05`) | 1 | 0–6 | 1 | V |
| 122 | `0x7A` | Focus zone in Video (`18`) | 0 | 0–2 | 1 | V |
| 123 | `0x7B` | Focus zone in Program (`03`) | 0 | 0–3 | 1 | V |
| 124 | `0x7C` | Flash in Portrait (`09`) | 2 | 0–6 | 1 | V |
| 125 | `0x7D` | Flash in Auto/Easy (`02`) | 1 | 0–6 | 1 | V |
| 126 | `0x7E` | Focus zone in Auto/Easy (`02`) | 0 | 0–1 | 1 | V |
| 127 | `0x7F` | Flash in Children (`0a`) | 0 | 0–6 | 1 | V |
| 128 | `0x80` | Flash in mode `16` | 1 | 0–6 | 1 | V |
| 129 | `0x81` | Focus zone in mode `16` | 0 | 0–3 | 1 | V |
| 131 | `0x83` | Drive (0–5); 2 = fast burst (forces size 8 and auto ISO). `PowerOffCoach` sets it back to 0 | 0 | 0–5 | 1 | D |
| 132 | `0x84` | Menu position, modes `02`, `04`, `18` | 0 | 0–5 | 1 | V |
| 133 | `0x85` | Menu position, mode `03` | 0 | 0–5 | 1 | V |
| 134 | `0x86` | Menu position, modes `05`–`15` | 0 | 0–5 | 1 | V |
| 137 | `0x89` | Saved scene (`HceModeInit`) | 0 | 0–23 | 1 | D |
| 138 | `0x8A` | Photo Styler style (0–9); 9 = custom RGB | 0 | 0–9 | 1 | V |
| 140 | `0x8C` | ACB, automatic contrast | 0 | 0–1 | 1 | V |
| 141 | `0x8D` | Flash in Beauty Shot (`06`) | 0 | 0–6 | 1 | V |
| 143 | `0x8F` | Optical stabilizer (0–2) | 1 | 0–2 | 1 | V |
| 144 | `0x90` | Face detection | 0 | 0–7 | 1 | V |
| 146 | `0x92` | Function key descriptions | 0 | 0–1 | 1 | V |
| 147 | `0x93` | Vibration strength (0–2) | 1 | 0–2 | 1 | V |
| 148 | `0x94` | Drive in Children mode | 0 | 0–1 | 1 | V |
| 149 | `0x95` | Flash in Frame Guide (`07`) | 1 | 0–6 | 1 | V |
| 152 | `0x98` | Grid (0–3) | 0 | 0–3 | 1 | V |
| 153 | `0x99` | Auto rotate | 1 | 0–1 | 1 | V |
| 157 | `0x9D` | Built-in PC software (`cd.iso`) | 1 | 0–1 | 1 | V |
| 159 | `0x9F` | Copy of entry 0x90, restored at power on | 0 | 0–5 | 1 | V |
| 161 | `0xA1` | Gesture view | 1 | 0–1 | 1 | V |

### Settings that survive a reset (175–210)

| Entry | Hex | Meaning | Default | Limits | Bytes | |
|--:|---|---|--:|---|--:|:-:|
| 175 | `0xAF` | Custom white: red gain, preview. Above 4000, 480 is used | 65535 | 0–65535 | 2 | V |
| 177 | `0xB1` | Custom white: blue gain, preview. Above 4000, 380 is used | 65535 | 0–65535 | 2 | V |
| 179 | `0xB3` | Custom white: red gain, **photo**. Above 4000, 480 is used | 65535 | 0–65535 | 2 | V |
| 181 | `0xB5` | Custom white: blue gain, **photo**. Above 4000, 380 is used | 65535 | 0–65535 | 2 | V |
| 183 | `0xB7` | Time zone | 0 | 0–30 | 1 | V |
| 184 | `0xB8` | Daylight saving | 0 | 0–1 | 1 | V |
| 185 | `0xB9` | Recycle bin | 0 | 0–1 | 1 | V |
| 186 | `0xBA` | Menu position, playback | 0 | 0–6 | 1 | V |
| 188 | `0xBC` | Year shown in diagnostics as firmware date | 2009 | 0–2050 | 2 | V |
| 190 | `0xBE` | Month, as above | 1 | 1–12 | 1 | V |
| 191 | `0xBF` | Day, as above | 1 | 1–31 | 1 | V |
| 192 | `0xC0` | Calibration copied to the card by a "full" update | 0 | 0–1 | 1 | V |
| 193 | `0xC1` | Touch calibration: `alpha_x` | 1 | 0–19 | 1 | V |
| 194 | `0xC2` | Touch calibration: `alpha_x` | 2 | 0–99 | 1 | V |
| 195 | `0xC3` | Touch calibration: `alpha_x` | 61 | 0–99 | 1 | V |
| 196 | `0xC4` | Touch calibration: `beta_x` | 10 | 0–19 | 1 | V |
| 197 | `0xC5` | Touch calibration: `beta_x` | 2 | 0–99 | 1 | V |
| 198 | `0xC6` | Touch calibration: `beta_x` | 82 | 0–99 | 1 | V |
| 199 | `0xC7` | Touch calibration: `delta_x`, sign | 1 | 0–10 | 1 | V |
| 200 | `0xC8` | Touch calibration: `delta_x`, value | 26 | 0–99 | 1 | V |
| 201 | `0xC9` | Touch calibration: `alpha_y` | 10 | 0–19 | 1 | V |
| 202 | `0xCA` | Touch calibration: `alpha_y` | 0 | 0–99 | 1 | V |
| 203 | `0xCB` | Touch calibration: `alpha_y` | 15 | 0–99 | 1 | V |
| 204 | `0xCC` | Touch calibration: `beta_y` | 0 | 0–19 | 1 | V |
| 205 | `0xCD` | Touch calibration: `beta_y` | 28 | 0–99 | 1 | V |
| 206 | `0xCE` | Touch calibration: `beta_y` | 5 | 0–99 | 1 | V |
| 207 | `0xCF` | Touch calibration: `delta_y`, sign | 1 | 0–10 | 1 | V |
| 208 | `0xD0` | Touch calibration: `delta_y`, value | 24 | 0–99 | 1 | V |
| 209 | `0xD1` | Front display demo (1 = on) | 0 | 0–1 | 1 | V |
| 210 | `0xD2` | Front animation write in progress: if left at 1, notice at power on | 0 | 0–1 | 1 | V |

Touch entries 0xC1–0xC6 and 0xC9–0xCE work in groups of three: (a × 10000 + b × 100 + c) divided by a constant. If the first is ≥ 10, the number is negative.

### Calibration and factory (from 300)

| Entry | Hex | Meaning | Default | Limits | Bytes | |
|--:|---|---|--:|---|--:|:-:|
| 300 | `0x12C` | PUNT (focus per zoom step): 0xAA = calibrated | 255 | 0–255 | 1 | V |
| 301 | `0x12D` | PUNT: 11 signed 2-byte values, 0x12D–0x142 | 65535 | 0–65535 | 2 | V |
| 391 | `0x187` | Defocus: sign of the first 5 values | 255 | 0–18 | 1 | V |
| 392 | `0x188` | Defocus: sign of the next values | 255 | 0–24 | 1 | V |
| 393 | `0x189` | Defocus: 11 1-byte values, 0x189–0x193 | 255 | 0–255 | 1 | V |
| 398 | `0x18E` | One of the 11 defocus values | 255 | 0–255 | 1 | V |
| 400 | `0x190` | One of the 11 defocus values | 255 | 0–255 | 1 | D |
| 403 | `0x193` | Last defocus value | 255 | 0–255 | 1 | V |
| 408 | `0x198` | Zoom backlash: 0xAA = calibrated | 255 | 0–255 | 1 | V |
| 410 | `0x19A` | Vertical lines: high half of the signature 0x09071401 | 0 | 0–65535 | 2 | V |
| 412 | `0x19C` | Vertical lines: low half of the signature | 0 | 0–65535 | 2 | V |
| 414 | `0x19E` | Vertical lines: how many (0–8). Positions from 0x1A2, values from 0x1B2 | 0 | 0–8 | 2 | V |
| 500 | `0x1F4` | Black: R, G, B (2 bytes each) for 6 sensitivity levels, 0x1F4–0x217 | 0 | 0–65535 | 2 | V |
| 556 | `0x22C` | Result of the last shading calibration | 0 | 0–255 | 1 | V |
| 557 | `0x22D` | Shading percentage or number of tables: the code uses it both ways | 80 | 0–255 | 1 | D |
| 561 | `0x231` | Shutter: times per aperture, from 0x231 | 0 | 0–65535 | 2 | D |
| 660 | `0x294` | Aperture: 2 values, 0x294–0x295 | 0 | 0–255 | 1 | V |
| 681 | `0x2A9` | Gain 1 + 0x80 | 0 | 0–255 | 1 | V |
| 682 | `0x2AA` | Gain 2 + 0x80 | 0 | 0–255 | 1 | V |
| 683 | `0x2AB` | Black (OB): 0x88 done, 0x44 preview only, 0xFF failed | 0 | 0–255 | 1 | V |
| 684 | `0x2AC` | Lens shading: 0x88 calibrated, 0xFF not | 0 | 0–255 | 1 | V |
| 685 | `0x2AD` | Shutter: 0x88 = calibrated | 0 | 0–255 | 1 | V |
| 686 | `0x2AE` | Defective pixels: 0x88 calibrated, 0xFF not | 0 | 0–255 | 1 | V |
| 687 | `0x2AF` | Flash: 0x88 = calibrated | 0 | 0–255 | 1 | V |
| 688 | `0x2B0` | Aperture: 0x88 = calibrated | 0 | 0–255 | 1 | V |
| 689 | `0x2B1` | Gain: 0x88 complete, 0x44 only the first | 0 | 0–255 | 1 | V |
| 720 | `0x2D0` | Flash white: 0x77 = valid | 255 | 0–255 | 1 | V |
| 721 | `0x2D1` | Flash white: green (valid 200–1500, otherwise 550) | 65535 | 0–65535 | 2 | V |
| 723 | `0x2D3` | Flash white: red (otherwise 415) | 65535 | 0–65535 | 2 | V |
| 725 | `0x2D5` | Flash white: blue (otherwise 481) | 65535 | 0–65535 | 2 | V |
| 740 | `0x2E4` | Factory inspection mark | 0 | 0–65535 | 2 | V |
| 742 | `0x2E6` | "One Card" step of the test line; 0xFF = none | 255 | 0–255 | 1 | V |
| 743 | `0x2E7` | Copy of the "One Card" step | 255 | 0–255 | 1 | V |
| 744 | `0x2E8` | Endurance test counter | 0 | 0–65535 | 2 | V |
| 746 | `0x2EA` | Endurance test counter, second part | 0 | 0–65535 | 2 | V |
| 748 | `0x2EC` | State used by `adj_data_store` | 1 | 0–1 | 1 | D |
| 750 | `0x2EE` | Shading calibration parameter, written and never read by a fixed number | 1 | 0–1 | 1 | D |
| 751 | `0x2EF` | 1 = calibration copied to the card and not restored yet | 0 | 0–1 | 1 | V |
| 752 | `0x2F0` | Clock test: start year | 2007 | 0–65535 | 2 | V |
| 754 | `0x2F2` | Clock test: start month | 1 | 1–12 | 1 | V |
| 755 | `0x2F3` | Clock test: start day | 1 | 1–31 | 1 | V |
| 756 | `0x2F4` | Clock test: start minute of the day | 0 | 0–1440 | 2 | V |
| 761 | `0x2F9` | Zoom backlash, signed (default −50) | −50 (65486) | 0–65535 | 2 | V |
| 763 | `0x2FB` | Battery thresholds of group 0 (0x2FB–0x2FF), normally unused | 142 | 100–200 | 1 | V |
| 768 | `0x300` | Battery threshold: half charge. Also the minimum for updating | 216 | 206–226 | 1 | V |
| 769 | `0x301` | Battery threshold: low | 212 | 202–222 | 1 | V |
| 770 | `0x302` | Battery threshold: nearly empty | 208 | 198–218 | 1 | V |
| 771 | `0x303` | Battery threshold: shut down | 192 | 182–202 | 1 | V |
| 772 | `0x304` | Battery threshold: minimum to switch on | 195 | 185–205 | 1 | V |
| 773 | `0x305` | Stabilizer: position sensor value 1 | 0 | 0–65535 | 2 | V |
| 775 | `0x307` | Stabilizer: position sensor value 2 | 0 | 0–65535 | 2 | V |
| 777 | `0x309` | Stabilizer: position sensor value 3 | 0 | 0–65535 | 2 | V |
| 779 | `0x30B` | Stabilizer: position sensor value 4 | 0 | 0–65535 | 2 | V |
| 781 | `0x30D` | Stabilizer centered: 0x88 | 0 | 0–255 | 1 | V |
| 783 | `0x30F` | Chinese language enabled | 0 | 0–255 | 1 | V |
| 784 | `0x310` | Factory country: 0 → language 0 and output 0; other → language 6 and output 1 | 0 | 0–255 | 1 | V |
| 785 | `0x311` | Allowed Wi-Fi channels (11–13) | 13 | 11–13 | 1 | V |
| 793 | `0x319` | Firmware country (1–2) | 1 | 1–2 | 1 | V |
| 795 | `0x31B` | Serial number: 15 characters, 0x31B–0x329. **Personal data** | 0 | 0–255 | 1 | V |
| 810 | `0x32A` | Serial number length | 15 | 0–15 | 1 | V |
| 811 | `0x32B` | Sample product: notice at every power on | 0 | 0–1 | 1 | V |
| 812 | `0x32C` | Accelerometer: X offset | 0 | 0–255 | 1 | V |
| 813 | `0x32D` | Accelerometer: Y offset | 0 | 0–255 | 1 | V |
| 814 | `0x32E` | Accelerometer: Z offset | 0 | 0–255 | 1 | V |
| 815 | `0x32F` | Accelerometer: X sensitivity; 0xFF = not calibrated | 255 | 0–255 | 1 | V |
| 816 | `0x330` | Accelerometer: Y sensitivity; 0xFF = not calibrated | 255 | 0–255 | 1 | V |
| 817 | `0x331` | Accelerometer: Z sensitivity; 0xFF = not calibrated | 255 | 0–255 | 1 | V |
| 820 | `0x334` | Expected configuration area version | 2 | 2–2 | 1 | D |
| 821 | `0x335` | Saved configuration area version: if different, "FW Version NG" | 0 | 0–2 | 1 | D |

## 5. Entries useful for looks

- **Style, RGB, contrast, saturation, sharpness:** 0x8A, 0x24–0x26, 0x6A, 0x6B, 0x2E. Choosing a style other than 9 resets RGB to 8/8/8 and saturation to 2 (`SetPhotoStylePicker`).
- **Custom white balance:** 0xB3 and 0xB5 are the photo gains, 0xAF and 0xB1 the preview ones. Much finer than the 17-step RGB, and they survive a reset. **Measuring white on a colored sheet is already a look, with nothing to modify.** The result is still to be tested.
- **Vignetting:** the shading percentage, section 2.

## 6. Special files on the card

`MountMedia` `80740a68` checks in this order: `FWUP.TXT`, `up.grade`, factory scripts, `WDM.txt`/`TestForte.txt`, Tele + half shutter, `DSC_Log.txt`, sample product, `ANI_UPGRADE.TXT`.

### They write to the camera: never use

| File | Effect |
|---|---|
| `FWUP.TXT` + `.elf` | Update, with a confirmation. See [aggiornamento.md](aggiornamento.md) |
| `up.grade` + `COLUMBUS_IEL*.ELF` | When switched on with Play: update **without asking** |
| `COLUMBUS_IEL.ELF`, `COLUMBUS_IELF.ELF`, `COLUMBUS_IELSMT.ELF` | Update without asking from the service menu |
| `C_IELOIS.HEX` | Rewrites the stabilizer's program: with an `ois` type `FWUP.TXT`, from scripts, or at power on if a test point on the board (GPIO 0.2) is active |
| `ANI_UPGRADE.TXT` | **Erases the whole front display memory**, then looks for 85 `.b18` images. If one is missing it stops with the memory already empty (`FpgaBmpWrite`) |
| `aedebug.txt` + `aesetlscbin.txt` | Copies `LSCLUT0`–`9.BIN` from the card to `C:` |
| `COLUMBUS_IEL_ADJ.TXT`, `COLUMBUS_IEL_DAT2.TXT`, `adjust6.txt`, `COLUMBUS_IEL_RTC.TXT` | Factory scripts (section 7) |
| `CHECK_AFSTEP.TXT` | Starts a focus test |
| `RESET_ONECARD.TXT` | Only inside a script: clears the test steps, then is deleted |
| `SampleProductOn.txt` / `SampleProductOff.txt` | Sets entry 0x32B and switches off. "On" shows a notice at every power on; "Off" removes it |
| `DEFECTIVEPIX*.BIN`, `LSCLUT0.BIN` | Harmless alone. With Tele + half shutter at power on they are restored and **deleted from the card** |
| `config_data.txt`, `COLUMBUS_IEL_Configdata.txt` | Read only by "Restore" and scripts: overwrite the whole configuration in RAM |
| `Tautology.txt` | Endless automatic test: it shoots and browses by itself. Risk of wear and deleted photos |

### Diagnostics or connection only

| File | Effect |
|---|---|
| `WDM.txt`, `TestForte.txt` | With USB connected: remote control. See [usb.md](usb.md) |
| `ipc_d` | Saves RAW files. See [colore.md](colore.md#5-raw) |
| `DSC_Log.txt` | Appends an event log to `SAMSUNG_DSC_LOG_FILE.TXT`: power on, modes, **configuration changes**, resets |
| `qa.txt` | Language test when the settings are opened |
| `ae*.txt` | Exposure tests, all needing `aedebug.txt`. See [esposizione.md](esposizione.md#6-debug-files-aetxt). Except `aesetlscbin.txt`, their effect ends when the files are removed and the camera restarted (D). **Do not use `aeflashtable.txt` or `aeconfirmtable.txt`**: at least 150 flashes in a row, and they turn off auto power off, maybe for good (D) |

`aelscoff.txt` is interesting for looks: without shading correction the corners stay dark, like an old compact.

### A look loader nobody calls

`AwbGetRGB2YUV_CCGaimMatrixFromSDCard` `801e51e0` reads `AWBRGB2YUV.txt` from the card (500 bytes at most) and applies four groups of numbers at once:

| Name in the file | Values | Where they go |
|---|--:|---|
| `iRGB2RGB` | 9 | Color matrix (`AwbSetColorMatching`, `awbRGB2RGB_Capture`) |
| `wRgb2YuvDefault` | 6 | Conversion to luma and chroma |
| `UV_Offset` | 2 | Cb and Cr offset, the tint |
| `ChromaEnhace` (spelled so) | 5 | Color enhancement |

**No code calls it**, so the file does nothing. A modified firmware would need just one call. The exact syntax is in `GetValueString` `801e58c4`, not studied yet.

## 7. Factory

| Mode | How to enter | What it does |
|---|---|---|
| `0x25` production test | Entries 0x5B = 0x51 and 0x5C = 0xAE, written by powering off with Wide + half shutter | Default language, output and date; component tests. **Deletes the internal photos on entry** |
| `0x26` scripts | `COLUMBUS_IEL_ADJ.TXT` on the card, or unplugging USB with `COLUMBUS_IEL_DAT2.TXT` or `adjust6.txt` | `PM_Load` runs one command per line |

### Script commands

The table at `803700D0` has 72 commands. Format: command, space, parameters; `//` for comments.

- **General**: `adj_title dummy mode poweroff capture delete mount format effect set ae af delay upgrade_fw usb wait osd lcd coach key play video_out movie set_dzoom config_save fpga`
- **Calibration**: `adj_fct adj_control adj_ob adj_lens_shading adj_defect adj_sh_close adj_strobe_intensity adj_burnin adj_current_consumption adj_defocus adj_check adj_battery check_flash adj_data_store touch adj_ois adj_haptic accel_selftest accel_sensitivity accel_offset accel_check vert_line ir_check`
- **Data**: `user_area demo_clip tour one_card sys_serial rtc rtc_manually compare_file data_copy configdata_backup wav_test check_signal dsp_version_check`
- **Focus**: `ev_af_step af_punt af_zoom af_etc af_af af_focus af_lens af_tilt af_led af_backlash`

`delete`, `format`, `upgrade_fw`, `sys_serial`, `config_save` and every `adj_*` change the camera. An unknown command stops the script with "COMMAND Err" until power off.

### Key combinations

| When | Keys | Effect |
|---|---|---|
| Power on | Power + half shutter + Wide | Service menu. The code also accepts a raw zoom value of 0, i.e. Tele fully pressed |
| Power on, with card | Tele + half shutter | Restores the calibration from the card |
| Power on with Play, no card | Wide + half shutter | **Formats the internal memory** (`Card_MountInternalDrive`) |
| Power off | Wide + half shutter | **Resets everything, deletes the internal photos**, enables the production test |
| Power off | Tele + half shutter | Ends the front display demo |
| Power on with Play | Tele, then Power | Front display demo |

**Rule: never touch the zoom together with the half shutter while switching on or off.**

In the service menu, Wide, Tele, full shutter and then USB exposes an internal partition as a disk (Wide = A, Tele = B, half shutter = C). **The computer can write to it**, and macOS does so by itself on mounting. Read the sectors over USB instead.

## Open questions

1. Internal fields of `LSCLUT0.BIN`; syntax of `AWBRGB2YUV.txt`.
2. Which pixel table serves which sensor mode.
3. Meaning of entries 0x3E, 0x64 and 0x68.
4. Whether entry 0x22D is a percentage or a count: the code uses it both ways.
