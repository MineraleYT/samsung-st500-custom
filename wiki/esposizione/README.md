# Auto exposure

[Home](../README.md)

Light metering, program line, aperture, shutter, ISO, gamma and lens shading correction (LSC). `AeSetPhotoStylerGamma` picks the Photo Styler tone curve. `AeDebugInit` reads the debug files from the card. `AeSystemShutterIndexToAV` and `AeSystemLTShutterIndexToAV` return shutter times (Tv), despite the "AV" in the name.

**771 functions**, 136 KB of code.

## Functions studied by hand

| Function | What it does | Page |
|---|---|---|
| `AeDebugInit` | Turns on exposure debugging based on the `i:\ae….txt` files | [funzioni-03](funzioni-03.md) |
| `AeSetPhotoStylerGamma` | Picks the Photo Styler tone curve | [funzioni-02](funzioni-02.md) |
| `AeGetAE_SMEAR_CHANGE` | Always returns 1: this is why the Photo Styler uses curves 8, 9 and 10 | [funzioni-01](funzioni-01.md) |

## Most called functions

`ConfigGet` (279), `AeGetOutInfo` (86), `AeGetParamInfo` (75), `AeGetAeSysInfo` (47), `AeSetOutInfo` (43), `AeHWScreenTextOut` (30), `AeSetParamInfo` (26), `AeGetCurrPlAv` (23), `AeS1Rel` (22), `AeReadPLParam` (21), `AeHWGetConfig` (15), `AE_ConvLin2Log` (15)

## Largest functions

`AeLimGorithm` (6,440 bytes), `STW_AE_GetDeltaEV_Multi` (3,828 bytes), `AeDebugProgramLine_SP` (3,516 bytes), `STW_AE_Scene_SceneDetect` (3,448 bytes), `AeSetExifInfo` (2,840 bytes), `StroboLevelTest` (2,224 bytes), `TM_CheckDefectPixel` (1,984 bytes), `AeAdjustCaptureForDP` (1,860 bytes), `AeAdjustMShutter` (1,848 bytes), `AeAdjustLSCRatio` (1,788 bytes), `AeAdjustFileWritingforLensShading_GB` (1,784 bytes), `AeCalcCaptureCommon` (1,736 bytes)

## Contents

| Group | Origin | Functions | Addresses | Page |
|---|---|--:|---|---|
| Aperture, shutter and AE state | deduced | 105 | `80005034`–`800069a8` | [funzioni-01](funzioni-01.md) |
| Auto exposure (AE) | deduced | 400 | `801bb854`–`801cacb8` | [funzioni-02](funzioni-02.md) |
| Auto exposure (AE) (continued) | deduced | 123 | `801cb0cc`–`801d19cc` | [funzioni-03](funzioni-03.md) |
| Hce/3A/AE/AeDriver/AeDriverDefect.c | certain | 1 | `801bbf80`–`801bbf80` | [funzioni-03](funzioni-03.md) |
| Hce/3A/AE/AeInterface/AeInterfaceGetSystemValue.c | certain | 1 | `801c5f74`–`801c5f74` | [funzioni-03](funzioni-03.md) |
| Hce/3A/AE/AeInterface/AeDebug.c | certain | 11 | `801cc888`–`801ce4c0` | [funzioni-03](funzioni-03.md) |
| Anti-flicker (gate rate) | deduced | 34 | `801e842c`–`801e8c00` | [funzioni-03](funzioni-03.md) |
| Per-scene exposure (STW\_AE) | deduced | 96 | `801e8da8`–`801f2a54` | [funzioni-03](funzioni-03.md) |
