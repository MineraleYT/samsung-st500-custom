# Exposure, flash, shooting and scenes

Global ST500 firmware 1008241. Read from the code. Later tests, ISO 6400 included, are in [prove-usb.md](prove-usb.md) and [firmware-custom](../../firmware-custom/README.md).

**[C]** seen in the code or raw data · **[D]** deduced, not proven · **[?]** unknown. Addresses are hexadecimal; `analisi/strumenti/show.py` shows a function.

## Summary

1. The aperture has **only two positions**, open and closed. Time and ISO do the rest.
2. The code supports **ISO 6400**, but the menu stops at 3200.
3. Complete **aperture priority, shutter priority and Manual** modes exist in the AE code. No camera mode reaches them.
4. Night mode already has a long exposure menu ("Long Time Shutter"): 1 to 16 seconds, with aperture choice.
5. Anti-shake uses **one photo only**, filtered. It does not merge two shots.
6. Almost all `ae….txt` files are for the factory.

## 1. Automatic exposure

### Units [C]

The code works in sixteenths of a stop.

| Quantity | Formula | Examples |
|---|---|---|
| Time (Tv) | seconds = 2^(−Tv/16) | 48 = 1/8, 64 = 1/16, 88 = 1/45, 176 = 1/2000, −64 = 16 s |
| ISO (Sv) | ISO = 100 × 2^((Sv−80)/16) | 75 = 80, 80 = 100, 96 = 200, 112 = 400, 128 = 800, 175 = about 6100, called 6400 |
| Aperture (Av) | Av = 32 × log2(f) | 59 = f/3.6; 102 = f/9.1 |
| Exposure | EV = Av + Tv − Sv + 80 | |

### Aperture and zoom

`AeAvInfo` (80007220) holds two values, 59 and 102 [C]. `AeZoomInfo` (801dbaa0) has 11 zoom steps of 11 numbers [C]; the meaning of the columns is [D].

| Step | Focal mm | Equivalent | f open | f closed | Slowest handheld time (Tv) |
|--:|--:|--:|--:|--:|---|
| 0 | 4.9 | 27 | 3.5 | 9.1 | 88 = 1/45 |
| 1 | 5.3 | 30 | 3.7 | 9.5 | 89 |
| 2 | 6.5 | 36 | 4.1 | 10.6 | 90 |
| 3 | 8.3 | 46 | 4.7 | 12.3 | 92 |
| 4 | 10.4 | 58 | 5.5 | 14.3 | 94 |
| 5 | 13.7 | 76 | 4.4 | 10.7 | 96 = 1/64 |
| 6 | 16.3 | 91 | 4.9 | 12.0 | 97 |
| 7 | 18.7 | 103 | 5.4 | 13.2 | 98 |
| 8 | 20.7 | 115 | 5.7 | 14.3 | 99 |
| 9 | 22.0 | 122 | 5.8 | 15.0 | 99 |
| 10 | 22.5 | 125 | 5.9 | 15.3 | 99 = 1/73 |

At step 5 the f-number drops: from there the "open" aperture is physically different [D].

### Metering

- The image is split into **17 × 13 = 221 zones** [C].
- Configuration entry `0x2c`: 0 multi, 1 spot, 2 center [C].
- Main function: `AeGetDeltaEVMain` (801eae6c).

| Type | How it works [C] | Target (log scale, 100 = 1 stop) |
|---|---|--:|
| Multi | 23 zone groups. Looks for the subject in 13 positions and picks one of 4 center weights, by light and contrast | 780 |
| Center | 4 bands weighted 16, 9, 4 and 1 | 780 |
| Spot | 6 samples in a cross; the center counts double | 785 |
| Face | Corrects up to about +1.7 / −0.7 stops, with a dead zone | 750 |

Some modes ignore the user's choice. Brighter or darker is [D].

| Mode | Metering | Fixed correction |
|---|---|---|
| Night, Portrait, Children, Close-up, Dawn, Fireworks, Sunset | Multi | none |
| Backlight, Beach & Snow | Multi | about 0.3 stops brighter |
| Landscape | Multi | about 0.3 stops darker |
| Text | Center | about 0.3 stops brighter |
| Smart Auto | Multi | depends on the scene |

### Program lines

Each line gives the values from dark to bright; the camera interpolates between points [C].

**Auto** (`PL_Capt_Auto` 801db9bc) and **Smart Auto** (801db978):

| Aperture | Time | ISO |
|---|---|--:|
| open | 1/8 | 800 |
| open | 1/8 | 400 |
| open | 1/16 | 400 |
| open | 1/16 | 200 |
| open | 1/45 (handheld limit) | 200 |
| open | 1/45 | 80 |
| open | 1/790 | 80 |
| closed | 1/2000 | 80 |

The others differ mainly in the dark:

| Line | Address | Dark end | Highest auto ISO |
|---|---|---|--:|
| Program | 801dba34 | 1 s | 400 |
| Portrait | 801db8f4 | 1 s | 400 |
| Beauty | 801dba00 | 1 s | 200 |
| Anti-shake (ASR) | 801db8c8 | 1/8; keeps ISO 800 up to 1/45 | 800 |
| Night | 801db954 | 8 s | 80 |
| Fireworks | 801db8bc | always 2 s, aperture closed | 100 |

In practice, **auto ISO in Program never goes above 400**, but the time can reach 1 second. Auto does the opposite.

### Which line each mode uses [C]

`AeCalcCaptureMain` (801f11d0) chooses by AE mode number; `AeAeGetSceneMode` (801c54f4) turns the scene into that number.

| Camera mode | AE mode | Line |
|---|--:|---|
| Easy, Angle, Selfshot | 0 | Auto |
| Program, Guide | 1 | Program |
| *Aperture priority* | 2 | Program — **unreachable** |
| *Shutter priority* | 3 | Program — **unreachable** |
| *Manual* | 4 | Manual — **unreachable** |
| Shake Free | 5 | ASR |
| Night | 6 | Night |
| Night with chosen aperture | 7 | LT |
| Night with chosen time | 8 | LT |
| Night with both | 9 | manual LT |
| Portrait, Children, Close-up | 10, 13, 14 | Portrait |
| Backlight, Beach & Snow, Dawn, Landscape, Sunset, Text | 11, 12, 15, 17, 18, 19 | Program |
| Fireworks | 16 | Fireworks |
| Video | 20 | Movie |
| Beauty | 21 | Beauty |
| Smart Auto | 22 | Smart Auto, with rules per scene |

None of the 26 calls to `AeSetSystemSceneMode` (80087de8) passes 16, 17 or 18, the scenes that lead to modes 2, 3 and 4.

### Extra rules

- **Darkness** [C]: Auto and Smart Auto darken photos by up to 1 stop, Night by up to 1.5.
- **Shake warning** [C]: shown when the time is slower than the handheld limit.
- **Burst and bracketing** [C]: never slower than 1/4 s.
- **Moving subject** (`AeReCalcTvSvByMotion` 801c069c) [C]: Smart Auto only, no flash. Raises speed and ISO together, up to 1/2000 and the line's highest ISO. Not in night scenes.
- **Digital recovery** (`AePostProcess`) [C]: brightens a dark photo by at most 0.37 stops. No effect with flash.
- **Sensor gain limit** (`AeSetCaptureGain`) [C]: 127. ISO 6400 reaches about 112, so it fits.

### ISO

Entry `0x27` accepts 0 to 8 [C].

| Value | Sv | ISO | In the menu |
|--:|--:|--:|---|
| 0 | — | Auto | yes |
| 1 | 75 | 80 | yes |
| 2 | 80 | 100 | yes |
| 3 | 96 | 200 | yes |
| 4 | 112 | 400 | yes |
| 5 | 128 | 800 | yes |
| 6 | 143 | 1600 | yes |
| 7 | 159 | 3200 | yes |
| 8 | 175 | 6400 | **no** |

- The chosen ISO works **only in Program**: `LoadSystemSet` (8073acec) sets Auto in every other mode.
- Motion Capture goes back to Auto. ACB allows only Auto, 80 and 100 (`UI_Check_ISO`).

Exposure compensation: 13 steps, −2 to +2 stops, in thirds [C].

## 2. Flash

### Modes [C]

| Value | Name | Behavior |
|--:|---|---|
| 0 | Off | never |
| 1 | Auto | fires when light is below the handheld limit |
| 2 | Red-eye | like Auto |
| 3 | Fill-in | always |
| 4 | Slow sync | like Auto, but keeps the slow time |
| 5 | Red-eye fix | like Auto, plus software correction [D] |

The entry also accepts 6; its meaning is unknown [?].

It fires when EV < handheld time + Av − Sv + 80 (`AeCalcCaptureCommon` 801ef590). With flash:

- never faster than about 1/724 (`TV_MAX_FL` = 152);
- ISO 80–200, before a possible final increase;
- in macro: ISO 100 and closed aperture below zoom step 7;
- burst, bracketing and Motion Capture force it off.

### Preflash and power

1. `AeStoroboPreSet` (801c07d8) sets ISO 400 and at least 1/45.
2. `AeSeqControlPreFlash` (801cf838) reads the statistics **without** flash.
3. A small preflash fires (code 27) and the statistics are read again, on a 31 × 25 grid.
4. `AeLimGorithm` (801ec280) drops reflections and odd zones.
5. `AeGetMainDuration` (801eddfc) calculates the power [C]:

```
ambient light in the shot = light without flash × 2^((preflash Tv − shot Tv)/16)
code = 35 × (target − ambient) / increase from the preflash
final code = code − 45%   (13% × 35/10)
```

The code goes from 1 to **512**. If 512 is not enough, the camera **raises ISO** to about 640 (Sv 123), but not with an ISO fixed by the user. In Night it does so only in mode 5.

`AeFlashTable` (801dbc38) turns the code into a duration, probably microseconds [D].

| Code | 0 | 10 | 50 | 100 | 200 | 300 | 400 | 450 | 500 | 512 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Duration | 300 | 520 | 1050 | 1600 | 2760 | 4400 | 7500 | 10550 | 18680 | 36000 |

### Sync and recharge [C]

- The preflash delay is fixed (350 or 685, by sensor mode). The main flash delay is calculated with the mechanical shutter closing (`AeSetCaptureMShutterClose`).
- Both go through `AppSensorStrobeConfig` (message `0x102c`). There is no rear-curtain sync.
- `Flash_StartCharging` starts the charge; interrupt `FlashChargeDone` sends message `0x4200` when full. After about 10 seconds without success [D] the flash is marked faulty (`sSysSet+0xd9`).
- After a flash photo `CaptureImageSingle` **waits for the recharge**. One reason the camera is slow between shots [D].

## 3. From half shutter to file [C]

### Half shutter, thread `HceMain`

`Capture_Shutter1` (checks) → `Capture_Shutter1_APart`:

1. stabilizer ready, white balance locked (`AwbSetPreviewLock`);
2. `AeS1P1` (801bfda0): waits for stable light, freezes metering, moves the aperture;
3. `Af_Control_Main`: focus, skipped if continuous AF is already good;
4. `AeS1P2` (801c00e0): final time, ISO and flash, then gain, electronic shutter, gamma, shading. **Here the exposure becomes final**;
5. Smart Auto: final scene (`SmartAuto_SetScene_OnSh1`).

### Full shutter, thread `HceMain`

`Capture_Shutter2` handles sound, self-timer (8 + 2 seconds, or 2) and on-screen text, then `CaptureImage_Interface` picks the path:

| ShootMode | Function |
|--:|---|
| 0 | `CaptureImageSingle` |
| 1 | `CaptureImageContinuous` |
| 2 | Motion Capture |
| 3 | `CaptureImageMultiple(0)`, bracketing |
| other | takes no photo |

`CaptureImageSingle` fires the preflash, then calls `I43_SetMode(0x50)`, or `0x53` when black subtraction is needed.

| Message `0x800` | Meaning |
|---|---|
| `0x50` | exposing and reading the sensor |
| `0x60` | reading a burst |
| `0x80` | sensor done, processing |
| `0x40` | back in preview |

### Parallel work

```
HceMain        I43_SetMode(0x50)
StillCaptMain  StillCaptureMain → StillCaptureFrame
                 reads raw data from the sensor
                 if needed, takes a black photo and subtracts it
                 → message 0x1006 "raw data ready"
StillServer    StillOnRawReady → 0x1014
FileCreator    CaptureOnFileCreate
                 → HceCaptureDramManipulation (raw data)
                 → StillCaptureImageProcess (color)
                 → message 0x1044
StillServer    StillOnYuvReady → 0x1042
FileCompressor CaptureOnImageCompress
                 → HceCaptureYUVManipulation (color image)
                 → StillCreateFile: JPEG, thumbnails, EXIF
Store          StillStoreMain → StoreOnSave: writes to the card
```

### Fixed waits in the original firmware

- 400 ms after every Shake Free photo, or when fewer than 2 photos fit; 300 ms after a burst; 1 second after Motion Capture.
- Review (entry `0x17`): 0, 500, 1000 or 3000 ms.
- The code marks dozens of points with `TimingMark`, group `0x10000`; the monitor command `timing` can show them.

Measured times are in [firmware-custom](../../firmware-custom/README.md).

## 4. Smart Auto and scenes

### Scenes

Names come from the functions that set the number [C]. `AeGetADSSceneMode` (801c60b8) converts to AE numbers.

| No. | Scene | Main conditions [C] | AE number |
|--:|---|---|--:|
| 0 | none | — | 0 |
| 1 | portrait | face, probability ≥ 70 | 1 |
| 2 | night | ≥ 95, no face, flash off | 2 |
| 3 | night portrait | ≥ 70 | 3 |
| 4 | backlight | ≥ 70 | 5 |
| 5 | backlit portrait | ≥ 70 | 6 |
| 6 | macro | decided by autofocus | 7 |
| 7 | white | at least 40% of zones nearly colorless (saturation ≤ 7) | 8 |
| 8 | landscape | bright: Lv above about 11 | 9 |
| 9 | text | macro, probability > 50 | 10 |
| 10 | sunset | hue 1–59, light and contrast, probability ≥ 50 | 11 |
| 11 | blue sky | hue 191–249 on over 20%, Lv above about 13.5 | 12 |
| 12 | close portrait | macro with a face, or a large face, 160 to 288 | 13 |
| 13 | natural green | hue 60–140 on at least 40% | 14 |
| 14 | color macro | macro with at least 60% colored zones | 15 |
| 15 | not found | never set in the code read | 0 |
| 16 | tripod | added to scenes 2 and 3 | 16 |
| 17 | motion | added to other scenes | 17 |

Thresholds: `STW_AE_Scene_Get_TuningParam` (801d17f4) for scenes 1–5, `ADS_GetDetectTuningParam` (801d1e50) for the others; some functions use fixed numbers. Leaving a scene needs lower values (30–40), so the icon does not flicker.

### Order of decisions [C]

`ADS_DetectPreviewMain` (808a159c):

1. starts from the exposure scene (face, night, backlight);
2. if none: white → sunset → landscape → blue sky → green;
3. blue sky and green are checked **only after** landscape;
4. macro: text, then color;
5. backlight may become sunset;
6. portrait may become close portrait;
7. last, tripod (night scenes) or motion (the others).

The icon changes after about 8 equal checks, about 5 for tripod.

- **Tripod** (`ADS_TripodDetect2` 808a467c): compares blocks of two images; confirmed after 20 still frames.
- **Motion**: compares two small images. The preview needs at least 8 of 10 confirmations; at the shot it checks again with a lower threshold and suggests a time.

### What Smart Auto changes per scene [C]

| Scene | Effect on exposure |
|---|---|
| night | recognized only if the user turned the flash off; on a tripod up to 8 s and about ISO 160, then gain reduced by 1 stop with a floor at ISO 80 |
| night portrait | slow flash, at least 1/16; on a tripod up to 1 s |
| backlit portrait | fill-in flash |
| macro, color macro | accepts times 1.5 stops slower |
| text | half a stop brighter, flash off |
| close portrait | flash off, at least 1/16, ISO 400 at most |
| others | auto flash |

Flash turned off by the user always wins. Macro, text, close portrait and color macro use macro focus.

### Manual scene modes [C]

From `LoadSystemSet` (8073acec) and the program lines.

| Mode | Initial flash | Focus | Sharpness | Other |
|---|---|---|--:|---|
| Night (`08`) | entry `0x35` | normal | 2 | up to 8 s, long exposure menu |
| Portrait (`09`) | entry `0x7c` | normal | 2 | face detection |
| Children (`0a`) | entry `0x7f` | normal | 2 | faces, burst allowed |
| Landscape (`0b`) | off | normal | 3 | 0.3 stops darker |
| Close-up (`0c`) | off | value 2 | 2 | |
| Text (`0d`) | off | value 1 | 2 | center metering |
| Sunset (`0e`) | off | normal | 3 | |
| Dawn (`0f`) | off | normal | 3 | |
| Backlight (`10`) | fill-in | normal | 2 | 0.3 stops brighter |
| Fireworks (`11`) | off | normal | 3 | 2 s, aperture closed |
| Beach & Snow (`12`) | auto | normal | 2 | 0.3 stops brighter |

In modes `0b`–`15` "off" is set in the code, not read from a saved entry. Photo Styler works only in Easy, Program, Shake Free, Smart Auto, Portrait, Landscape, Close-up and Video.

## 5. Burst, bracketing, long exposure, anti-shake [C]

**Burst.** As many photos as the card holds, no flash. Delay set to 200 (`gCaptureDelay`), in milliseconds [D]. The first photo fixes white balance. If the camera detects closed eyes it takes a burst of 2 by itself (`CaptureImageMultiple(1)`).

**Motion Capture.** 640 × 480 images, mode `0xa3`. Needs room for at least 6 photos.

**Bracketing.** Three separate photos: normal, **half a stop darker**, **half a stop brighter**, each recalculated with `AeS1P2`. `AeGetAEB_WIDTH` (801f08f8) always returns 8, i.e. 0.5 stops, but **changing it is not enough**: only the final correction uses it. The real shift is written separately, +8 and −8, in `AeCalcCaptureCommon` (801ef590). All three numbers must change.

**Long exposure.** In the **Night** menu (item `0x1f`, `process_night_lt` 807a8904).

- Time, entry `0x58`: Auto, 1 – 1.4 – 2 – 2.8 – 4 – 5.7 – 8 – 11 – 16 seconds.
- Aperture, entry `0x59`: Auto, open, closed.
- Above 1/4 s the camera takes a second, black photo and subtracts it, so the wait about doubles [D]. It also does this with a hot sensor above about ISO 800.

**Anti-shake (Shake Free).** **A single exposure**; no second photo to merge was found. The ASR line keeps ISO 800 for faster times. Above ISO 400 `AD_SWDIS_Main` (8071b5d4) filters the raw data: a local average where contrast is low, leaving edges alone.

## 6. Debug files `ae….txt`

`AeDebugInit` (801cec08) checks the files **once**, at the hundredth preview frame. Only their presence matters, except `aelsctest.txt`, whose content is read. **Without `aedebug.txt` all the others are ignored**; alone, it does nothing visible.

**Do not use** `aesetlscbin.txt`, `aeflashtable.txt` or `aeconfirmtable.txt`.

### Show or record information

| File | What it does |
|---|---|
| `aeshowyrgb.txt` | shows light and color values on screen |
| `aeprogramline.txt` | at half shutter, saves the exposure curves to a `.prl` file |
| `aeprogramline1.txt` | same, and draws the curves on screen |
| `aegetflashtime.txt` | records flash sequence times |
| `aelogwrite.txt` | writes one line to `aedebuglog.txt`, used by nothing else |
| `aegetlscbin.txt` | copies `LSCLUT0–9.BIN` from internal memory to the card |
| `aegetdefectbin.txt` | copies the defective pixel maps to the card |

The two copies do not change the internal memory but **overwrite** files with the same name on the card. Remove those files afterwards: see [configurazione.md](configurazione.md#1-saving-the-calibration).

### Change photos until power off [D]

| File | What it does |
|---|---|
| `aelscoff.txt` | turns off lens shading correction |
| `aesuboff.txt` | turns off black subtraction |
| `aeblackshutter.txt` | closes the shutter, ISO 100, no flash: black photos |
| `aelsctest.txt` | uses the table (`file`) and percentage (`percent`) written in it |
| `aedefecttest.txt` | changes defective pixel correction at each photo |

### Start factory procedures

| File | What it does |
|---|---|
| `aeiso100.txt` | locks exposure and looks for the right gain in up to 150 shots |
| `aeiso100confirm.txt` | shoots with fixed values |
| `aelinearity_gain_capt.txt`, `aelinearity_shutter_capt.txt` | a series of shots and a table `aelinaerity_result.csv` |
| `aelinearity_gain_live.txt`, `aelinearity_shutter_live.txt` | only show a text |
| `aefindlscratio.txt`, `aefindlscratioAuto.txt` | try shading percentages; the second one moves the zoom |
| `aeflashtable.txt`, `aeconfirmtable.txt` | **at least 150 flashes in a row**, then power off. They can overheat the flash, and also disable auto power off, maybe for good [D] |

### Changes the calibration

| File | What it does |
|---|---|
| `aesetlscbin.txt` | copies `LSCLUT0–9.BIN` from the card to internal memory, deleting the originals |

### The `.prl` file [C]

The name contains mode, flash, zoom and ISO. At minimum zoom it has three blocks of 2,601 bytes: preview from dark to bright, preview from bright to dark, shot. Each block has 289 records, one per EV/16: aperture, time, ISO (2 bytes each), flash (1 byte), EV (2 bytes).

## 7. Hidden features

| What | State in the code | How to reach it |
|---|---|---|
| ISO 6400 | supported by configuration, AE, texts and gain [C] | write 8 to entry `0x27`; later added to the menu by the custom firmware |
| Full manual | AE mode 4, 31 times from 1/2000 to 16 s in half stops [C] | scene 18: nothing sets it |
| Aperture and shutter priority | AE modes 2 and 3 [C] | scenes 16 and 17: nothing sets them |
| Fixed shooting values | `AeAdjSetCaptureFixVar` (801c546c), applied in `AeS1P2` [C] | factory commands, below |
| `HCE_Manual…`, Food, Restaurant, Fun | functions without callers [C] | — |
| Drive 4 and 5 | accepted, but `CaptureImage_Interface` takes no photo [C] | useless |

`Cmd_AE` (8035739c) belongs to the factory script interpreter (`PM_AE`) [C]. Its names are `lock`, `unlock`, `metering`, `iso`, `evc`, `preview_gain`, `preview_fnum`, `preview_s_speed`, `capture_iris`, `s_open`, `s_close`, `aeconverge`, `fixvar_capture_on`, `set_capture_var`, `fixvar_capture_off`, `lsconoff`.

- `set_capture_var` takes three hexadecimal numbers, **aperture, time, ISO**, in the units above; `fixvar_capture_on` applies them to every shot.
- `iso` calls `SetISO` without the menu check, so it accepts 8.

The scripts run in **factory test mode** (`26`), where other commands format, delete and change the calibration. **Do not try them.**

## Open questions

- What is flash value 6 for?
- Does scene 15 exist? There is code for magenta, but nothing seen sets that number.
- Exact units of flash delays and durations.
- How many flashes does red-eye mode fire? No separate series was found.
- Do the monitor commands `aem` and `aecfg` act on Samsung's AE or only on Zoran's original one?
