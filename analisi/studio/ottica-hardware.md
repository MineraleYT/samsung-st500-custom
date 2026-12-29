# Focus, zoom, stabilizer, faces and hardware

Global ST500 firmware 1008241, read from the code only. Facts without a mark are **seen** in the code or data; *deduced* and *unknown* are marked. Pins are written `group.number`, for example 6.13.

## Summary

- 11 zoom positions, 27 to 125 mm equivalent.
- Normal autofocus makes **a single fine scan**. The double scan (coarse, then fine) exists but is never chosen.
- In video the zoom never goes fully wide: it starts from 31 mm in HD and 47 mm in the small sizes.
- The stabilizer is a separate processor with its own firmware, on I2C.
- Pin 0.2 is an **internal test point** (`TEST_TP1`). If high at power on, the camera behaves differently.
- A debug serial port is open at start-up: 115200 baud, pins 7.0 and 7.1. Its console closes when the main program starts.

## 1. Focus

| Function | Address | Job |
|---|---|---|
| `Af_Control_Main` | `80068a58` | Receives every command (numbers below `0x27`) |
| `Af_Saf_MainSequence` | `80709220` | Single focus, at half shutter |
| `Af_Thread` | — | Focus thread: event bit 0 = continuous AF step, bit 3 = stop |
| `Af_Caf_Vd_Isr` | — | Wakes continuous AF at every frame |
| `Af_Get_AreaInfo` | `800693fc` | Chooses the measuring windows |
| `Af_Calc_TargetData` | `80813d18` | Chooses the winning window |
| `Af_Calc_LowCon_Dis` | `80816430` | Fallback distance for low contrast |

`Af_Control_Main` commands: 8 opens the zoom, 9 closes it, `0x1f`/`0x20` detect motion, `0x21` self-timer guide sound with faces, `0x23` minimum zoom for video, `0x25` start-up preparation. Others cover calibration, continuous AF, macro and a 52-sample measurement of lamp flicker.

### Single focus

1. Prepares the data and stops continuous AF.
2. Turns on the AF lamp if the scene is dark and entry `0x13` is on.
3. Chooses the scan. `Af_Get_MinTime_ScanMode` (`80813fe8`) **always returns 1**: one fine scan.
4. Moves the focus and measures contrast in 9 windows with 2 filters, up to 59 samples.
5. Without a peak, scans again.
6. Finds the exact point with a parabola on 3 samples (`Af_Calc_InterPos_3P_Quad`).
7. Goes there and takes up the mechanical play (10 steps).

**Which window wins.** Windows below 10% of the best are dropped. Among the rest it takes the **highest position, i.e. the nearest subject**. Other valid windows close enough are marked in focus too.

**With no valid window** it uses a fixed distance:

| Case | Distance |
|---|---|
| Normal | 2.0–2.5 m, by zoom |
| Macro | 50 cm |
| Super macro | 5 cm |
| Smart Auto macro | 2 m |
| Internal scenes 9, `0xc`, `0x10`, `0x11`, `0x13`, `0x14` (deduced: night, fireworks, landscape and similar) | infinity |
| Scenes `0x15`–`0x17` | 2 m |
| Scene `0xf` | 50 cm |

### Scanned distances

The 11 values are the zoom levels, wide to tele, in mm.

| Mode | Near limit | Far limit |
|---|---|---|
| Normal | 800 for all | infinity |
| Macro | 50 80 200 300 300 300 350 350 400 450 500 | 800 |
| Super macro | 30 | 80 |
| Smart Auto macro | 30 80 200 300 300 300 350 350 400 450 500 | 300 400 400 900 900 1000 … |

The scan goes a little further: 17–84 steps nearer, 33–81 farther. The mechanical range is −160 to 723 steps.

### Thresholds

| Threshold | Value |
|---|---|
| Minimum contrast (`T_AF_VAL_THRES`) | 501 |
| Drop that confirms a peak: normal / macro / super macro / auto / Smart Auto macro | 15 / 30 / 35 / 30 / 23 % |
| Falling samples needed, same order | 2 / 3 / 5 / 2 / 2 |
| Light below which the lamp turns on | 64 (wide) to 80 (tele); deduced sixteenths, so LV 4–5 |
| Motion detected | 110% |
| No motion | 105–110% |

Results of `Af_Judgement`: 1 limit reached, 3 and 6 success, 4 and 5 unstable, 7 no peak, 99 low contrast. `0xb` and `0x22` also exist, meaning unknown.

### Continuous focus

Runs only if focus, zoom and aperture are still, the lens is open and no menu is open.

| State | What it does |
|---|---|
| 0 | Waits 3 frames |
| 1 | Waits for a stable scene: 6 frames within 12%, at most 45 |
| 2 | Tries a direction |
| 3 | Climbs toward the best contrast |
| 4 | Returns to the peak |
| 5 | Checks the peak |
| 6 | Watches the scene |
| 7 | Fixed focus |

It restarts about 16 frames after a scene change, with thresholds of 10%, 20% and 90%. Small or large windows and two filters are chosen with thresholds 2000 and 4000.

### Areas, faces, touch and tracking

- **Multi or center**: 9 windows. The center one is 48×36 on a 320×240 image, from (136,102).
- **Faces** (`sSysSet+0xda` = 2): a window on the main face.
- **Tracking** (3): a window on the tracked object, 10% threshold.
- **One-touch shot** (6): a window 173 points wide on the 960×240 screen.
- **Manual focus**: 100 distances down to 50 mm (`T_MFDist_100`, `8007fdc0`).

The focus motor is a stepper: normal speed 714, opening 900, closing 200, homing 153 (deduced: steps per second). More than 800 homing steps is an error.

## 2. Zoom

Tables from `80623488` to `80623a68`:

| Level | Equivalent mm | Focal mm | `T_FNO` | Aperture (deduced) | Motor pulses |
|--:|--:|--:|--:|--:|--:|
| 0 | 27 | 5.0 | 116 | f/3.5 | 25904 |
| 1 | 31 | 5.5 | 121 | f/3.7 | 71444 |
| 2 | 37 | 6.7 | 135 | f/4.1 | 107022 |
| 3 | 47 | 8.6 | 156 | f/4.7 | 144024 |
| 4 | 60 | 10.8 | 182 | f/5.5 | 179602 |
| 5 | 74 | 13.3 | 135 | f/4.1 | 216603 |
| 6 | 88 | 15.9 | 152 | f/4.6 | 253604 |
| 7 | 100 | 18.1 | 167 | f/5.1 | 289182 |
| 8 | 111 | 20.1 | 181 | f/5.5 | 326184 |
| 9 | 118 | 21.3 | 190 | f/5.8 | 361762 |
| 10 | 125 | 21.8 | 194 | f/5.9 | 401609 |

- Aperture is `T_FNO` / 33, which gives 3.5 and 5.9 at the ends. The scale is not in the code.
- The jump between levels 4 and 5 is real; the reason is unknown.
- The unit of the pulses is unclear: motor checks use numbers in the hundreds.

### Motor

DC motor with two pulsed outputs (156,250 Hz): 4.4 tele, 4.5 wide. `Uniform_Driving` (`800678d0`) adjusts power between 15 and 63 for a constant speed. Pin 0.0 senses the rest position, 0.1 counts pulses. Backlash is compensated at every reversal: from calibration (`0x2f9`) if `0x198` is `0xaa`, otherwise −50.

`CHK_Zoom_Error` (`80067240`) checks the motor every 5 ms:

| Situation | Reaction |
|---|---|
| Still for 10 checks while opening | Closes the focus and retries |
| Still for 100 checks (0.5 s) while opening | Closes the zoom, error |
| Still during use | At 10 reverses, at 20 retries, at 120 error |
| Still for 100 checks while closing | Error |
| 826 pulses without seeing the rest sensor | Error |

On error the code simulates the power key.

The lens opens very early, in a thread started by `InitPreBootProc1` (`80003430`), only in a shooting mode, with the power key, without an update request and with `TEST_TP1` low.

### Video

`Af_GetMinZoomLevel` (`80064d6c`) limits the wide end in mode `0x18`:

| Entry 9 | Lowest level | Focal |
|---|--:|--:|
| 0 or 1 (HD 1280×720) | 1 | 31 mm |
| 2 or 3 (small 4:3 sizes) | 3 | 47 mm |

For 2 and 3 the function name says why, `…EscapingLDC`: it avoids distortion correction.

### Digital zoom

- 40 steps for photos, 20 for video.
- Crops the sensor from 4000×3000 to 816×612, **up to 4.9×** (`DZoomStep_12M_NormalSize`, `80055268`). The preview crop goes from 1332×250 to 276×52, so at full zoom it has little real detail.
- Other tables serve wide and 3:2 sizes (entry `0x2a`).
- Blocked in some modes, with face or tracking areas and during person recognition (`GetDZoomDisableFlag`).

## 3. Optical stabilizer

Software I2C: 9.0 data, 9.1 clock, 7-bit address **`0x24`** (`0x48` write, `0x49` read). An EEPROM is on the same bus at `0x50`. Pin 6.13 gives power, 6.14 selects normal use (1) or firmware writing (0), 6.15 is reset. Commands are 16-bit, high byte first, plus a check byte, all through `OIS_Run_Cmd` (`8005b1c0`).

| Command | Meaning |
|---|---|
| `0x0010` | Stops centering |
| `0x0011` | Returns to center (waits up to 600 ms) |
| `0x0311`, `0x0411` | Other returns to center (50 and 40 ms) |
| `(zoom<<8) \| 0x0012` | On, for photos |
| `(zoom<<8) \| 0x1012` | On, for video |
| `0x009c` | Limits the gyroscope, at full shutter |
| `0x1498` | "HPS", 80 ms, before the shot |
| `0x3022` | System check; right answer `0x3f` |
| `0x3090` | Factory centering, 30 s |
| `0x3091` | Used at start-up |
| `0x1153`, `0x1154`, `0x1158`, `0x1159` | Position sensor readings |
| `0x0070` | Firmware version |
| `0x20a3` | Writes an internal register |
| `0x2050` | Marks production |

Answers: `0xa1` and `0xa2` centering done, 0 no answer.

**Start-up.** `OIS_Init` (`8005c090`) powers it, waits 70 ms, 5 ms, then 100 ms of reset. If there is no answer it restarts once, then gives up. State in `sSysSet+0xbc`: 1 fine, 2 error.

**When it works.** `IsOISEnbledShutterSpeed` (`8005c2e4`) allows it in photos from about 0.8 s to about 1/54 s at wide or 1/215 s at tele (deduced units). Not with self-timer, battery below level 2, or entry `0x83` not 0 (deduced: bursts). So **exposures over one second need a tripod** (deduced).

**Firmware.** `OIS_Download` (`8005c7d8`) reads `i:\C_IELOIS.HEX` and sends 32,768 bytes to the chip. **A wrong file can ruin the stabilizer.** Paths that reach it, none to be tried:

1. `Init_HmCreate` and `HCE_OnCreate`, only if `TEST_TP1` is high **and** the file is on the card;
2. the factory menu (`PM_OIS_Download`);
3. `FWUP.TXT` with `upgrade ois`.

Factory calibration uses `COLUMBUS_IEL_OIS_CENTERING.CSV`, `_EEP.CSV`, `_READ_HALLCENTER.CSV` and `_SYS_CHECK.CSV`; center values go to the EEPROM.

## 4. Faces, smile and closed eyes

### SDIC library: preview, smile, eyes

| Item | Value |
|---|---|
| Faces handled | 9 slots in `sdic_fd_where_FD`; **9 at most, deduced** |
| Working image | 360 points wide |
| Angles searched | 0°, ±30°, ±60°, ±90°, in turn, if no face is found |
| Tracking | 15 frames, then a new search |
| Smallest face for smile and eyes | over 24 points |
| Main face | score from size and closeness to the center (`SelectMainFace`) |

**Smile** (`SDIC_SmileDetection`, `803849bc`): a neural network says yes or no at each frame. The camera shoots with **at least 3 of the last 5** (deduced from a score above 50).

**Closed eyes** (`SDIC_BlinkDetection`, `80383864`): a network looks at a 13×9 crop; the second eye is mirrored. It reports only if it says yes for **both** eyes, so one closed eye should give no warning (deduced).

`FD_SetMode` (`80719644`): 0 and 6 off, 1 faces, 2 self-timer with faces, 3 smile, 4 eyes, 5 and 7 person recognition.

### Ola library (Olaworks): recognizing people

| Item | Value |
|---|---|
| Faces analyzed | up to 10 |
| People recognized at once in preview | 5 |
| Archive | 500 records |
| Smallest face | 22 points |
| Reserved memory | 6 MB, plus 13 MB for effects |
| Effects module version | 8.10.1 |

Distance below 9200: same person. Between 9200 and 10701 a second check is needed. The archive is described in [interfaccia.md](interfaccia.md#face-recognition).

## 5. Sensors, vibration, displays and LEDs

**Accelerometer.** 3 wires: 4.7 select, 1.23 clock, 1.22 data; interrupts on 11.4 and 11.5. Registers match the **ADXL345/346** family (deduced). Used for photo orientation, taps and gestures. Calibration in entries `0x32c`–`0x331`.

| Function | Setting (deduced scale) |
|---|---|
| Tap | 8 g, 50 ms |
| Double tap | 40 ms wait, 300 ms window |
| Activity | 3 g |

**Vibration.** Immersion TouchSense library. Pin 6.10 amplifier, 4.1 signal at 22,080 Hz. Low, medium, high: 3000, 6000, 10000.

**Front display.** Two paths:

- **Display**: serial on 6.7 (select), 1.0 (clock), 1.7 (data); power 1.24, light 1.25.
- **FPGA**, deduced Actel/Microsemi ProASIC3 or IGLOO: serial on 6.6, 1.12, 1.9; reset 0.9, power 1.26.

Behind the FPGA is a memory that must answer `C2 20 16` (deduced: 32 Mbit Macronix), with 85 backgrounds, animations and icons. `FpgaBmpWrite` (`80748b80`) **erases it all**, then rewrites it from the card; it starts with `ANI_UPGRADE.TXT` or from the factory menu. `dp_main` (`80751e88`) reprograms the FPGA itself. Try neither.

**Touch.** I2C on 1.27 (data) and 1.28 (clock), 7-bit address **`0x48`**, touch signal 1.1 (low), reset or power 10.0. 10-bit coordinates become 960×240 with calibration `0xc1`–`0xd0`. The chip is reset every 100 readings. Model unknown.

**LEDs.** AF lamp and self-timer 4.6, function LED 10.4, test output 14.0.

No separate microcontroller for keys and power was found: the main processor reads keys, battery and clock directly. Other programmable parts are the stabilizer, the FPGA and probably the touch controller (`upgrade tsp`).

## 6. Hardware map

### Components

| Component | Connection | Model |
|---|---|---|
| Processor | — | Zoran COACH 10 |
| Stabilizer | I2C 9.0/9.1, `0x24` | unknown |
| Stabilizer EEPROM | same bus, `0x50` | unknown |
| Touch | I2C 1.27/1.28, `0x48` | unknown |
| Motor driver ("MDIC") | 16-bit serial 6.3/6.4/6.5 | unknown |
| Accelerometer | serial 4.7/1.23/1.22 | ADXL345/346 family, deduced |
| Front FPGA | serial 6.6/1.12/1.9 and JTAG | Actel ProASIC3/IGLOO, deduced |
| Front memory | behind the FPGA | ID `C2 20 16`, deduced 32 Mbit Macronix |
| Main display | serial 14.1/1.31/10.3 | AUO if 3.16 = 0, Samsung SMD if 1 |
| CCD and timing generator | hardware serial (GSIU, channel 0) | unknown |

The hardware I2C bus is used only by debug commands, as far as found.

### Pins

| Pin | Use |
|---|---|
| 0.0 | Zoom: rest sensor |
| 0.1 | Zoom: pulse count |
| 0.2 | **`TEST_TP1`**, read at power on; then focus test output |
| 0.7 | Focus: position sensor |
| 0.9 | FPGA reset |
| 1.0, 1.7, 6.7 | Front display: clock, data, select |
| 1.1, 1.27, 1.28, 10.0 | Touch |
| 1.2–1.5, 1.30 | SD card bus |
| 1.6 | Card power |
| 1.9, 1.12, 6.6 | FPGA: data, clock, select |
| 1.10 | Card inserted (low) |
| 1.22, 1.23, 4.7 | Accelerometer |
| 1.24, 1.25, 1.26 | Front display power and light; FPGA power |
| 1.29, 1.12, 6.2, 6.6, 1.9 | FPGA JTAG: TRST, TCK, TMS, TDI, TDO |
| 1.11, 2.6–2.9, 0.8 | CCD: power and control |
| 2.2, 2.22, 2.23 | Timing generator: mode |
| 3.9, 3.15, 3.16, 6.12, 8.0 | Main display |
| 14.1, 1.31, 10.3 | Main display: serial lines |
| 4.0 | Motor driver clock, about 5 MHz |
| 4.1, 6.10 | Vibration |
| 4.2, 4.3 | Power and Play keys (low = pressed) |
| 4.4, 4.5 | Zoom: tele, wide |
| 4.6 | AF lamp |
| 5.0, 5.1 | Flash: control, charge done |
| 6.1, 6.3, 6.4, 6.5 | Motor driver: enable, select, clock, data |
| 6.11 | Power off |
| 6.13, 6.14, 6.15 | Stabilizer: power, mode, reset |
| 7.0, 7.1 | Debug serial (which one transmits is unknown) |
| 7.2, 7.3 | Half and full shutter |
| 9.0, 9.1 | Stabilizer: data, clock |
| 10.1, 10.2, 10.4 | Speaker, power, LED |
| 11.0, 11.2 | Focus motor interrupts |
| 11.4, 11.5 | Accelerometer interrupts |
| 14.0 | Test output |
| 14.2 | TV cable (low = connected) |

Analog inputs: `0x4a` battery, `0x4b` voltage used to detect a special connection (`0x52` ± 6), `0x4d` sensor temperature. The two zoom keys share input 2.

Processor PWM channels: 0 flash charge, 2 mechanical shutter, 3 display light.

### Test point `TEST_TP1`

`InitPreBootProc1` reads pin 0.2 and saves it in `S_info+0x24`. If high:

- the lens does not open at power on;
- `C_IELOIS.HEX`, if on the card, is written to the stabilizer;
- USB, card, playback, key and power-off paths change.

Deduced: a factory contact on the board, normally low. **Leave it alone.**

### Debug serial port

| Item | Value |
|---|---|
| Pins | 7.0 and 7.1 |
| Speed | 115200 baud, 8 bits, no parity, 1 stop |
| Configuration | fixed: `HceGetMonitorType` (`80000cfc`) returns `0x29` |
| General prints | off (`DebugEnableAllPrints(0)`) |
| Command protocol on serial | off (bit 2 is 0) |
| `MON>` console | thread started, but see below |

`HceMain` (`800869e8`) first sets `monitor_thread_flag` to 1; `MonitorMain` (`802fa9c8`) checks it at each turn and exits. If already waiting for a line, it might run **one last command** (deduced). Where the contacts are on the board, and their voltage, is unknown.

## Open questions

- Why does `T_FNO` drop between levels 4 and 5? What is the unit of `T_ZOOM_PULS`?
- Models of stabilizer, touch controller and motor driver.
- Which of 7.0 and 7.1 transmits, and where are the contacts?
- Does the eye network say "yes" for a closed eye?
- Which scenes match the internal focus numbers?
