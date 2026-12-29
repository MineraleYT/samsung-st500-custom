# Color, white balance, look and RAW

How the global ST500 firmware 1008241 turns sensor data into a picture.
Mostly read from the code; tests on the camera are marked as such, see also [prove-usb.md](prove-usb.md).

**[V]** seen in the code or data · **[D]** deduced · **[?]** unknown

## Summary

1. Photos use tone curves **0, 3 and 4**. Curves 8, 9 and 10 are only for preview and video.
2. Saturation scales only Cb and Cr. Level −2 is ×0.69, or ×0.75 with flash or high ISO. A test on photos measured −27%.
3. Contrast is a lookup table on brightness. Level −2 gives 22→38, 47→73, 200→173; photos measured 38, 73 and 174.
4. With the flash on, white balance presets and Custom Set are **ignored**.
5. RAW files have no header: 16 bits per pixel, **big-endian**, about 10 useful bits. [`raw_st500.py`](raw_st500.py) converts them to DNG or TIFF.
6. The **Retro style with contrast −2** is already close to a '70s look, with no firmware change.

## 1. From sensor to JPEG

### Raw stage, in memory [V]

| Step | Function | What it does |
|--:|---|---|
| 1 | `SdiModeStill` | Reads the sensor in 6 fields of 504 rows |
| 2 | `CaptureSwapBufferEx` | Puts the rows back in order |
| 3 | `HcePreDpcManipulation`, `ApsDefPixFix` (8018fe78) | Fixes defective pixels |
| 4 | `IPC_VertLineComp` | Fixes vertical lines |
| 5 | `AwbDramManipulationCapture` | Computes white balance; picks matrices, saturation, enhancement |
| 6 | `ASRCaptureDramManipulation` | Anti-shake filter |
| 7 | `AeDramManipulationCapture` (801cf700) | Loads the photo **tone curve** |
| 8 | `IPC_Setting` | Picks sharpness and noise reduction; **saves the RAW** if enabled |
| 9 | `StillCaptureImageProcess` | Develops the image |

Steps 2–9 run in `CaptureOnFileCreate`, steps 4–8 in `HceCaptureDramManipulation` (806ffc5c).

### Development stage

The code switches the filters on one by one. Their order inside the chip is **not** visible in the code; this one is deduced.

| Order [D] | Filter | Number |
|--:|---|---|
| 1 | Black level | `0x12` |
| 2 | Pixels, noise and spikes on raw data | 1, 2, 3 |
| 3 | White balance gains | `0xb` |
| 4 | Demosaic | 0 |
| 5 | Sensor matrix RGB→RGB | `0xe` |
| 6 | Tone curve | `0xa` |
| 7 | RGB→YCbCr matrix: style, saturation, tint | `0xf` |
| 8 | Contrast, on Y only | 9 |
| 9 | Color correction **or** enhancement | `0xc` / `0xd` |
| 10 | Sharpness | `0x10` |
| 11 | Spikes, YCbCr noise, color suppression | `0x15`, 200, 202 |
| 12 | Shadow lift (ZLight, ACB) | 203 |
| 13 | Lens distortion correction (LDC), separate pass | 1001 |
| 14 | JPEG compression | — |

- Contrast acts after the curve: photo measurements agree.
- Lens shading correction (`0x13`) is off at this stage (`AwbInitial`) **[V]**. It is probably applied while reading the sensor (`SensorSetLscFieldParameters`), and so is already in the RAW **[D]**.
- LDC is used only at the first three zoom positions **[V]**.

Mode codes: `0x40` preview, `0x50` photo, `0x90` playback, `0xb0` video, `0xff` preview + photo + video.

## 2. Styles

Names come from `MultiLangaugaeSetEng` (80791f80), texts `0x60`–`0x69` **[V]**. Matching them to numbers 0–9 is deduced from order and behavior.

| No. | Internal name | Menu (Italian) | Photo curve | Preview/video curve | Tint Cb / Cr | Saturation | Other |
|--:|---|---|--:|--:|---|---|---|
| 0 | Normal | Normale | 0 | 8 | 0 / 0 | menu | |
| 1 | Soft | Morbido | **3** | 9 | 0 / 0 | −1 | half sharpness |
| 2 | Vivid | Vivace | 0 | 8 | 0 / 0 | +2 | |
| 3 | Forest | Foresta | **3** | 9 | −3 / −3 | +1 | "Forest" enhancement |
| 4 | **Sepia** | Retrò | **3** | 9 | −9 / +14 | −2 | |
| 5 | Cool | Freddo | 0 | 8 | +12 / 0 | 0 | |
| 6 | Calm | Calmo | 0 | 8 | 0 / 0 | −1 | "Calm" enhancement |
| 7 | Black & White | Classico | **4** | 10 | 0 / 0 | — | Cb = Cr = 0 |
| 8 | Negative | Negativo | 0 | 8 | 0 / 0 | menu | contrast 5: Y inverted |
| 9 | Custom RGB | RGB | 0 | 8 | sliders | menu, reset to 0 | |

- `AeSetGammaCapture` (801bcf64) reloads the curve **at every shot** **[V]**.
- Beauty Shot photos use curves 5, 6 or 7, by tone level **[V]**.
- `IPC_forPhotoStyler_Soft` (80087f88) is **empty**: the only special treatment of Soft is the halved sharpness **[V]**.

### How the menus affect each other [V]

- Choosing any style but 0 resets the menu **saturation** (`UI_Check_Saturation`).
- **Contrast** is reset only by Negative (`UI_Check_Contrast`).
- `UI_Check_ColorStyle` returns the style to Normal if saturation is not centered.

The camera locks image adjustment while RGB is active. Setting contrast **before** the style seems to be enough **[D]**.

### Saturation

`AwbSetColorConvert` (801e3748) scales the Cb and Cr rows. Brightness and tint do not change **[V]**.

| Level | Normal photo, preview | Flash, high ISO | Video (Normal style) |
|--:|--:|--:|--:|
| −2 | 22/32 = 0.69 | 24/32 = 0.75 | 1 |
| −1 | 27/32 = 0.84 | 28/32 = 0.875 | 1 |
| 0 | 1 | 1 | 1 |
| +1 | 37/32 = 1.16 | 36/32 = 1.125 | 1 |
| +2 | 42/32 = 1.31 | 40/32 = 1.25 | 1 |

- A level −3 exists (9/32 = 0.28) but no menu or style reaches it.
- Video uses the fixed factor with matrix 4 (Normal style). Other styles seem to use matrix 0, so the first column **[D]**.
- Constants, normal photo: −2 `801e3948`, −1 `801e3940`, +1 `801e393c`, +2 `801e3934`.
- Constants, flash and high ISO: −2 `801e38d0`, −1 `801e38cc`, +1 `801e38c8`, +2 `801e38c4`.

### ISO and flash

`AwbISOColorReproduction` (801e4ecc) chooses again at every shot, except for B&W and Negative **[V]**.

| Internal Sv | ISO, about | Matrix | Color enhancement |
|---|---|--:|---|
| < `0x68` | up to 280 | 0, or 3 with flash | Capture, Forest or Calm |
| `0x68`–`0x77` | 280–565 | 7 | **off** |
| `0x78`–`0x87` | 565–1130 | 8 | **off** |
| ≥ `0x88` | above 1130 | 9 | **off** |

Correction (`0xc`) and enhancement (`0xd`) exclude each other. So **from ISO 400 Forest and Calm lose their enhancement**; the style tint stays.

### Color enhancement

Each entry has two slopes, two sides and a strength, and acts on one sector of the Cb/Cr plane (`PathCalcChromaEnhancementValues`). What the strength means in percent is unknown **[?]**.

| Entry | Address | Slopes | Sides | Strength |
|---|---|---|---|--:|
| BlueSky | `801fe9d4` | −10, −512 | 1, 0 | 34 |
| NaturalGreen | `801fe9dc` | −1, 3000 | 1, 0 | 39 |
| Calm | `801fe9e4` | −130, −512 | 1, 0 | 21 |
| Forest | `801fe9ec` | −1, 3000 | 1, 0 | 40 |
| Mpeg (video) | `801fe9f4` | 100, 1000 | 0, 1 | 25 |
| Preview | `801fe9fc` | 100, 1000 | 0, 1 | 25 |
| HighISO | `801fea04` | 1, 1000 | 0, 1 | 25 |
| **Capture** (photo) | `801fea0c` | −60, 3000 | 1, 0 | 35 |

So even Normal photos are enhanced at low ISO. BlueSky and NaturalGreen are used by Smart Auto for sky and greenery, without flash.

### Matrices

Sensor matrix RGB→RGB, divided by 1024, the same in every case **[V]**:

```
R' = ( 1350 R −  350 G +   24 B) / 1024
G' = ( −126 R + 1455 G −  305 B) / 1024
B' = (   83 R −  239 G + 1180 B) / 1024
```

| Case | Address | Case | Address |
|---|---|---|---|
| Photo | `801feba8` | ISO 400 | `801feb58` |
| Preview | `801feb94` | ISO 800 | `801feb44` |
| Video | `801feb80` | ISO 1600 | `801feb30` |

All color RGB→YCbCr matrices hold the same numbers, except Negative, which flips the signs. The ISO ones are at `801feaa4` (400), `801fea90` (800) and `801fea7c` (1600). Their Cb and Cr coefficients are about 1.25–1.33 times the JPEG standard: a "normal" photo is already more saturated **[V]**.

If the camera believes it sees a lab color chart (no flash, low ISO, bright light), it uses a dedicated matrix and correction (`AwbChartDetectAction`, "Fnac") **[V]**.

### Effects and scenes [V]

| Case | Effect | Tint Cb / Cr |
|---|---|---|
| Sunset scene | 9 | −23 / +20 |
| Dawn scene | 10 | +10 / −5 |
| Playback: Forest, Retro, Cool | — | same as when shooting |
| Playback: Calm | — | +1 / −1 |
| Playback: "Elegant" | — | −12 / +20 |

Scenes: `AwbStart` → `AwbSceneEffect`. Playback: `ImageAdjust_ColorTable` (8075553c) and `ImageAdjust_Elegant`, with stronger saturation steps: 0.62, 0.81, 1, 1.25, 1.5.

## 3. Curves, contrast, sharpness, noise

### Curves

`ulCapGamma`, `801d6b04`: 14 curves of `0x400` bytes. Input and output 0–4095.

| Input | Curve 0 | Curve 3 | Curve 4 | Curve 8 | Curve 9 | Curve 10 |
|--:|--:|--:|--:|--:|--:|--:|
| 16 | 14 | 27 | 16 | 3 | 0 | 0 |
| 32 | 94 | 100 | 61 | 41 | 38 | 23 |
| 64 | 296 | 304 | 192 | 184 | 179 | 110 |
| 128 | 648 | 640 | 448 | 460 | 439 | 292 |
| 256 | 1202 | 1216 | 944 | 903 | 913 | 661 |
| 512 | 1955 | 2112 | 1968 | 1574 | 1628 | 1396 |
| 1024 | 2770 | 3248 | 3440 | 2408 | 2757 | 2813 |
| 2048 | 3600 | 3840 | 3968 | 3412 | 3720 | 3896 |
| 3072 | 3939 | 4016 | 4048 | 3916 | 3999 | 4048 |
| 4095 | 4095 | 4082 | 4080 | 4095 | 4095 | 4095 |

- Addresses: 0 `801d6b04`, 3 `801d7704`, 4 `801d7b04`, 8 `801d8b04`, 9 `801d8f04`, 10 `801d9304`.
- Curve 3 brightens midtones and highlights: 18% gray goes from 148 to 172 (calculated). **Retro is brighter and more contrasty**, not faded.
- Slope in each word = round((y[x+step−1] − y[x]) × 256 / (step−1)). It matches the original values checked.
- Preview and video also have an earlier curve (`ulPreGamma` `801d43dc`, `ulLinPreGamma` `801d38b4`), probably why theirs differ **[D]**.

### Contrast

`AeSetLumaCorrection` (801beb7c), table `ulLC` `801d4f04`, 7 levels of `0x400` bytes **[V]**. 8-bit values:

| Input Y | −2 | −1 | 0 | +1 | +2 |
|--:|--:|--:|--:|--:|--:|
| 8 | 14 | 11 | 8 | 5 | 3 |
| 22 | 38 | 30 | 22 | 13 | 9 |
| 47 | 73 | 61 | 47 | 32 | 25 |
| 80 | 105 | 94 | 80 | 65 | 55 |
| 128 | 128 | 128 | 128 | 128 | 128 |
| 176 | 153 | 163 | 176 | 190 | 199 |
| 200 | 173 | 185 | 200 | 214 | 225 |
| 224 | 201 | 210 | 224 | 234 | 242 |
| 255 | 255 | 255 | 255 | 255 | 255 |

Level 5 inverts brightness, for Negative. No user of level 6 was found.

### Sharpness

`ucIndexEdgeSharpness`, `8008c330` **[V]**. Saving at a smaller size changes it too.

| Menu | −2 | −1 | 0 | +1 | +2 |
|---|--:|--:|--:|--:|--:|
| All styles but Soft | 4 | 6 | 8 | 10 | 12 |
| Soft | 2 | 3 | 4 | 5 | 6 |

### Noise reduction

ISO index = (Sv × 3 − 184) / 16. The numbers select a parameter group; higher should mean stronger **[D]**.

| Table | 100 | 200 | 400 | 800 | 1600 | 3200 |
|---|--:|--:|--:|--:|--:|--:|
| Raw noise (`Bnf`) | 4 | 5 | 6 | 7 | 8 | 9 |
| Luma noise (`Ylpf`) | 3 | 4 | 5 | 6 | 7 | 8 |
| Color noise (`Clpf`) | 3 | 4 | 4 | 5 | 6 | 8 |
| Spikes on raw data | 2 | 3 | 5 | 6 | 7 | 8 |
| Color suppression | 0 | 0 | 0 | 2 | 2 | 5 |

It seems active **even at ISO 100**, and no menu item turns it off.

### JPEG quality

`SetCompression` uses `wCompRatio.1` (`809a2318`: 0, 8, 13), then `sCmpFormat` (`800fa8b0`) **[V]**.

| Menu [D] | Index | Compression |
|---|--:|--:|
| Super Fine | 0 | 1:4 |
| Fine | 8 | 1:8 |
| Normal | 13 | 1:12 |

At 4000×3000 that is about 6, 3 and 2 MB in 4:2:2, or 4.5, 2.25 and 1.5 MB in 4:2:0. Which one is used is unknown **[?]**. Use Super Fine for editing.

## 4. White balance

Below, 256 means 1.0. The green gain is always 1.0.

### Presets

`AwbManualWB` (801e6d00) multiplies this camera's own "sun" base by two fixed numbers **[V]**.

| Menu | R | B | R / B addresses |
|---|--:|--:|---|
| Daylight | 257 | 253 | `801e8610` / `801e860c` |
| Cloudy | 320 | 228 | `801e8608` / `801e8604` |
| Fluorescent H | 280 | 280 | `801e8600` / `801e85fc` |
| Fluorescent L | 213 | 381 | `801e85f8` / `801e85f4` |
| Tungsten | 156 | 506 | `801e85f0` / `801e85ec` |

The base comes from the factory flash calibration **[V]**. Values outside these limits are clamped:

| | Flash reading | "Sun" base for photos |
|---|---|---|
| R | 440 to 660 | 350 to 521 |
| B | 310 to 466 | 375 to 571 |

- Without valid calibration (entry `0x2d0` not `0x77`) the firmware uses R 415 and B 481, so the base is 350 and 571.
- In that case Cloudy is R 1.71, B 1.99, against 1.37 and 2.20 for Daylight: the warmest preset.

### Custom Set [V]

Configuration entries `0xaf` and `0xb1` for preview (R, B), `0xb3` and `0xb5` for photos. Limits 100–1100, 1120 for photo B. Defaults: R 480, B 380.

### Automatic [V]

`AwbMainCapture` (801e7cd8):

1. splits the sensor into **17 × 13 zones** (`AwbMakePatchCapture`);
2. drops unsuitable zones and sorts the others into 7 kinds of light (`awbLightDegreeRangeCapture`);
3. takes the weighted average and limits it (R 250–650, B 200–1350);
4. blends it with daylight according to brightness;
5. handles special cases: fluorescent, brown scenes, mixed light, high ISO;
6. limits the result to **R 150–600, B 256–1500** (`AwbGainLimitCapture`).

Bursts and AEB keep the first shot's value. The preview moves to a new value in 3 steps.

### With flash [V]

When the flash fires, `AwbMainCapture` always uses the automatic result, then `FlashGainMixingForCapture` blends it with the "sun" base according to ISO, light, zoom and focus. **Presets and Custom Set are not used**, as test photos confirmed.

Style tint and RGB sliders act later, so they still work with flash.

## 5. RAW

### Results on the camera (28 December 2026)

Seven shots with `ipc_d` gave seven RAW and seven JPEG files.

| JPEG size | RAW size | Bytes |
|---|---|--:|
| 3840 × 2160 | 3664 × 2304 | 16,884,112 |
| 4000 × 3000 | 3680 × 2856 | 21,020,560 |

- **Size:** both JPEGs are wider than the RAW, so they are upscaled. The code (`SdiInit`, 80153a58) sets the sensor to 4032 × 3024; the reason for the crop is unknown. Zoom and other modes were not tested.
- **Color order:** RGGB (`01 04 10 40`) in every file.
- **Depth:** values move almost always in steps of 4, about 1,000 levels: **about 10 real bits** in a 12-bit container.
- **Black:** with the lens covered (ISO 400, 1 s) the median is 0 and the mean 5 of 4095, equal in all four channels. Black is already subtracted, so `--nero 0` is right.
- **Converter:** `info`, `dng` and `tiff` work on real files. The DNG opened in macOS has less faithful colors than the TIFF.

### Enabling it

Custom firmware 1.0 has a RAW menu entry. The original way:

- A file named `ipc_d` in the card root containing exactly `save raw mode`: 13 bytes, **no newline** **[V]**.
- `IPC_SetDebugMode` (80200c0c) reads it **once**, when the preview starts. Insert the card **before** switching on **[V]**.
- More than 32 bytes or unknown text: RAW stays off. The text `load raw mode` starts a different function: do not use it.
- Each photo saves both RAW and normal JPEG **[V]**.

### File format

`IPC_RawSave` (802042c8) writes `DCIM\<folder>\RAW_nnnn.srw`, with the number of the coming JPEG.

| Part | Content |
|---|---|
| Start | Pixels row by row, no header |
| Each pixel | 16 bits **big-endian**, the 12 useful bits **at the top** [V] |
| Last 400 bytes | `IPCD` block |

- For the 0–4095 value, swap the two bytes and divide by 16 **[V]**.
- Defective pixels and lines are already fixed. White balance, matrices, curves, sharpness and distortion are not applied.
- Above about ISO 400 it may include an anti-shake filter (`AD_SWDIS_Main`), see [esposizione.md](esposizione.md).

Four bytes in `IPCD` describe the 2×2 color square: `01` red, `04` green on the red row, `10` green on the blue row, `40` blue.

| Phase | Bytes | Order |
|--:|---|---|
| 0 | `01 04 10 40` | RGGB |
| 1 | `10 40 01 04` | GBRG |
| 4 | `04 01 40 10` | GRBG |
| 5 | `40 10 04 01` | BGGR |

### `IPCD` block (little-endian) [V]

| Offset | Content |
|---|---|
| `0x00` | Text `IPCD` |
| `0x04` | u32: 6, probably the version |
| `0x08` | u32: 400, length |
| `0x0c`, `0x0e` | u16: width, height |
| `0x10` | 4 bytes: color order |
| `0x14`–`0x17` | 0, 12 useful bits, 16 stored bits, 4 |
| `0x18` | Processor and software versions |
| `0x4e` | Text `COLUMBUSIE` |
| `0x60` | 4 × u16: white balance gains R, G, B, G (4096 = 1.0) |
| `0x68` | Shooting data, `0x98` bytes |
| `0x100` | 12 × u32: sharpness and noise indexes |
| `0x130`–`0x18f` | Not written by this function |

Shooting data, from `0x68`:

| Offset | Content |
|---|---|
| +`04`, +`08` | Mode, scene |
| +`0c`, +`10`, +`14` | Contrast, saturation, sharpness |
| +`18`, +`1a`, +`1c`, +`1e` | s16: Sv, Tv, Av, Lv in 1/16 stop |
| +`20`, +`22`, +`24` | Downscale, zoom, digital zoom |
| +`29` | Flash |
| +`2c`, +`30` | Style (internal numbering differs from the menu), effect |
| +`3c`, +`3e` | Shadow lift, low and high |

The same block is copied into the EXIF MakerNote of **normal JPEGs** (`Write_MakerNote`) **[V]**, so `info` works on them too. Edited copies may lose it.

### The converter

```
python3 raw_st500.py info  SAM_3300.JPG     read the IPCD block, also from an original JPEG
python3 raw_st500.py dng   RAW_0001.srw     DNG, standard Python only
python3 raw_st500.py tiff  RAW_0001.srw     16-bit TIFF, needs numpy
python3 raw_st500.py tiff  RAW_0001.srw --tono anni70 -o test.tif
python3 raw_st500.py prova                  self-test, needs numpy
```

Limits: DNG colors rely on the firmware matrix and on the guess that the camera works in sRGB. The TIFF does no noise reduction or distortion correction. The `macchina` tone uses curve 0 and the firmware matrices, without enhancement, sharpness or ZLight.

## 6. A '70s look

### With the menus only

Contrast survives a style change, so two combinations are possible, also with flash:

| Test | Tint Cb / Cr | Saturation | Contrast | Curve |
|---|---|---|---|--:|
| **A.** Normal → contrast −2 → **Retro** | −9 / +14 | 0.69 (flash 0.75) | −2 | 3, brighter |
| **B.** Normal → contrast −2 → **RGB** R +4, G 0, B −4 | −11 / +9 | 1 | −2 | 0 |

A should give most of the look in one shot, with a redder tint. If too bright, lower exposure by 1/3–2/3 stop.

### With changed values in the Retro style

This was the original design; for what was then built and tested see [stili-nuovi.md](stili-nuovi.md) and [firmware-custom](../../firmware-custom/README.md).

| What | Address | Original | Proposed |
|---|---|---|---|
| Tint (Cb, Cr) | `801fea4c`, 4 bytes | −9, +14 = `000efff7` | **−11, +9 = `0009fff5`** |
| Photo curve 3 | `801d7704`–`801d7b03` | curve 3 | "photo" table below |
| Preview/video curve 9 | `801d8f04`–`801d9303` | curve 9 | "preview" table below |
| Saturation | — | 0.69 / 0.75 | unchanged |
| Contrast | menu | — | **0**: already in the curve |

Curves 3 and 9 are shared with **Soft** and **Forest**, which would change too.

The new curve starts from curve 0, adds 35% of the softness of contrast −2, then puts black at 10 and white at 245 of 255. The preview one does the same to curve 8.

| Input | 0 | 32 | 64 | 128 | 256 | 512 | 1024 | 2048 | 3072 | 4095 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Curve 0 | 0 | 94 | 296 | 648 | 1202 | 1955 | 2770 | 3600 | 3939 | 4095 |
| **'70s photo** | 161 | 270 | 505 | 898 | 1412 | 1984 | 2590 | 3359 | 3750 | 3934 |
| **'70s preview** | 161 | 208 | 375 | 699 | 1144 | 1715 | 2308 | 3167 | 3722 | 3934 |

**Simulated** result, without color enhancement or ZLight (RGB). "Menu preset" is contrast and saturation −2 with tint (−11, +9):

| Subject | Normal photo | Menu preset | Proposed |
|---|---|---|---|
| Black | 0, 0, 0 | 13, 0, 0 | 23, 7, 0 |
| 18% gray | 148, 148, 148 | 149, 133, 117 | 155, 139, 123 |
| White | 254, 254, 254 | 255, 251, 235 | 255, 241, 225 |
| Skin | 239, 172, 139 | 209, 148, 109 | 221, 162, 128 |
| Green | 15, 200, 8 | 64, 177, 27 | 76, 162, 38 |
| Sky | 120, 178, 243 | 127, 151, 179 | 146, 160, 186 |

An optional matrix gives yellower greens and less pure blues. Not recommended as a first step: it affects every style and must be copied to each ISO case (`801feba8`, `801feb58`, `801feb44`, `801feb30`). Rows add up to 1024, so grays stay neutral.

```
1287  −244   −19
 −88  1351  −239
  62   −70  1032
```

Photos reread curve, matrix and tint **at every shot** **[V]**, so changes in RAM are enough. The preview updates when the style is chosen again **[D]**. RAM changes vanish at power off.

### Full tables

Proposed curves, calculated by the author: 256 32-bit words each, in firmware order. On the left, the byte offset from the start of the curve. Decoding them back gives an error of at most 1 in 4095.

These tables are read by `preset_menu.py` and `look70.py`: do not change their titles or layout.

Photo: from `801d7704`

```
000: 00142000 00142000 00142000 00142000 00142000 00142000 00142000 00142000
020: 00142000 00142000 00144000 00148000 0014c000 00150000 00156000 0015c000
040: 007044db 007524b7 0079e4b7 007e8492 0083046e 00876449 008bc425 008fe400
060: 0093e3db 0097c3db 009ba3b7 009f43b7 00a2e392 00a6836e 00a9e36e 00ad4349
080: 00b08325 00b3a325 00b6c300 00b9c300 00bcc2db 00bfa2db 00c282db 00c542db
0a0: 00c802b7 00cac292 00cd4292 00cfe26e 00d2426e 00d4a26e 00d70225 00d94225
0c0: 00db6225 00dd8200 00df8200 00e18200 00e381db 00e561db 00e741db 00e901db
0e0: 00eae1b7 00eca1b7 00ee61b7 00f001b7 00f1a1b7 00f341b7 00f4e192 00f6816e
100: 01a3e084 01a5e084 01a7e07c 01a9e07c 01abc07c 01ada074 01af8074 01b14074
120: 01b30074 01b4c074 01b6806b 01b8206b 01b9e063 01bb606b 01bd0063 01bea05b
140: 01c0205b 01c1a05b 01c30063 01c4805b 01c5e05b 01c76053 01c8c053 01ca005b
160: 01cb6053 01cca053 01cde053 01cf204a 01d0604a 01d1804a 01d2a042 01d3c042
180: 01d4c042 01d5c042 01d6c03a 01d7c03a 01d8a03a 01d9803a 01da8032 01db403a
1a0: 01dc203a 01dd0032 01ddc032 01dea032 01df6032 01e02032 01e0e029 01e1a029
1c0: 01e24032 01e30029 01e3a029 01e44029 01e4e029 01e58029 01e62021 01e6c021
1e0: 01e74029 01e7e021 01e86029 01e90021 01e98029 01ea2021 01eaa029 01eb4021
200: 00000000 00000000 00000000 00000000 001623ab 00182555 001ac655 001e07ab
220: 0021c755 002587ab 002947ab 002d27ab 0030e755 00348755 00382700 003ba700
240: 003f2755 0042c700 00466700 0049e700 004d6700 0050e6ab 00544655 00578655
260: 005aa600 005da5ab 006065ab 00634555 0065e555 0068a500 006b2555 006dc500
280: 00f80177 00fb0177 00fde177 0100e166 0103a166 01068155 01092155 010bc155
2a0: 010e6144 0110e144 01136144 0115e133 01184133 011aa133 011d0122 011f6122
2c0: 0121a122 0123e122 01264122 01288111 012aa122 012ce122 012f2111 01314111
2e0: 01336111 01358111 0137a111 0139c100 013bc100 013dc100 013fc100 0141c100
300: 0143c0ef 0145a100 0147a0ef 01498100 014b6100 014d60ef 014f4100 015140ef
320: 015320ef 01550100 015700ef 0158e0ef 015ac0ef 015ca0ef 015e80ef 016060ef
340: 016240ef 016420de 0165e0ef 0167c0de 016980de 016b40de 016d00de 016ec0cd
360: 017060de 017220cd 0173c0cd 017560cd 017700bc 017880cd 017a00cd 017b80bc
380: 017d00bc 017e80ab 017fe0ab 018140bc 0182a0bc 018400bc 018560ab 0186c0ab
3a0: 018820ab 018960ab 018ac09a 018c00ab 018d40ab 018e80ab 018fc0ab 0191009a
3c0: 0192409a 0193809a 0194a09a 0195e089 01970089 0198209a 0199409a 019a6089
3e0: 019b8089 019ca089 019da09a 019ec089 019fe077 01a0e089 01a1e089 01a2e089
```

Preview and video: from `801d8f04`

```
000: 00142000 00142000 00142000 00142000 00142000 00142000 00142000 00142000
020: 00142000 00142000 00142000 00142000 00144000 00144000 00146000 00146000
040: 0057646e 005bc425 005fe3db 0063c3db 006783b7 006b4392 006ec392 0072436e
060: 0075c36e 00792349 007c8349 007fc325 00830325 00862300 00892300 008c22db
080: 008f02db 0091e2b7 0094a2b7 00976292 009a02b7 009ca2b7 009f4292 00a1e26e
0a0: 00a4626e 00a6e26e 00a96249 00abc249 00ae2249 00b0626e 00b2c249 00b50249
0c0: 00b74225 00b96249 00bba225 00bdc225 00bfe225 00c20200 00c40200 00c60200
0e0: 00c80200 00ca01db 00cbe1db 00cdc1b7 00cf81db 00d141db 00d301b7 00d4c192
100: 018be0b6 018ec0b6 0191a0b6 019480ad 019740ad 019a00ad 019cc0a5 019f60a5
120: 01a2009d 01a4809d 01a7009d 01a98095 01abe095 01ae4095 01b08095 01b2c08c
140: 01b4e08c 01b70084 01b92084 01bb2084 01bd207c 01bf207c 01c1007c 01c2e074
160: 01c4c06b 01c6806b 01c84063 01c9e063 01cb8063 01cd0063 01ce805b 01cfe05b
180: 01d1405b 01d2a053 01d3e053 01d52053 01d6604a 01d7a04a 01d8c04a 01d9e042
1a0: 01dae04a 01dc0042 01dd0042 01de003a 01dee03a 01dfc03a 01e0a03a 01e18032
1c0: 01e24032 01e30032 01e3c029 01e46029 01e50029 01e5a029 01e64029 01e6e021
1e0: 01e76021 01e80021 01e88021 01e90021 01e9a021 01ea2021 01eaa029 01eb4021
200: 00000000 00000000 00000000 00000000 00148155 001542ab 00168300 001823ab
220: 001a0455 001c2455 001e6500 0020c555 00236555 002625ab 00290600 002c05ab
240: 002ee555 00318555 00342500 0036a500 00392500 003ba500 003e2500 0040a500
260: 00434500 0045c555 00486555 004b0555 004da500 00502500 0052a500 005504ab
280: 00d66189 00d98189 00dc8177 00df8166 00e24166 00e50155 00e7c144 00ea6144
2a0: 00ece144 00ef6144 00f1e133 00f44133 00f6a133 00f90133 00fb6122 00fdc122
2c0: 01000122 01024122 01048122 0106c111 0108e122 010b2100 010d2111 010f4100
2e0: 01114111 011360ef 01154100 011740ef 01192100 011b00ef 011ce0ef 011ec0de
300: 012080ef 012240ef 012400de 0125c0de 012780de 012940cd 012ae0de 012c80de
320: 012e40cd 012fe0cd 013180cd 013320cd 0134c0cd 013660cd 013800bc 013980cd
340: 013b20cd 013ca0cd 013e40cd 013fe0bc 014160cd 014300bc 014480cd 014620cd
360: 0147a0cd 014940cd 014ae0cd 014c60cd 014e00cd 014fa0cd 015140de 0152e0de
380: 0154a0cd 015640de 015800de 0159c0de 015b60ef 015d20ef 015f00de 0160c0de
3a0: 016280de 016440ef 016620de 0167e0ef 0169c0de 016b80ef 016d60de 016f20ef
3c0: 017100de 0172c0ef 0174a0de 017660de 017820de 0179e0de 017ba0de 017d60de
3e0: 017f20cd 0180c0de 018280cd 018420cd 0185c0bc 018740cd 0188e0bc 018a60bc
```

## Open questions

- Exact order of the filters inside the chip.
- Is lens shading correction already in the RAW?
- What `ulPreGamma` does to the preview.
- What the color enhancement strength means in percent.
- 4:2:2 or 4:2:0 in the JPEGs.
- Can a curve with lifted blacks affect ZLight or face detection?
