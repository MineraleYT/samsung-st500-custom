# Scenes, tracking and anti-shake filter

[Home](../README.md)

Automatic scene recognition (`ADS_…`), subject tracking (`OBJTracking_…`) and the anti-shake filter (`AD_SWDIS_…`): despite its name it is not a stabilizer but a noise filter on a single photo.

**257 functions**, 47 KB of code.

## Most called functions

`OBJTracking_GetStatus` (15), `ADS_SetCurrentScene` (15), `ADS_GetCurrentScene` (11), `ADS_GetDetectTuningParam` (10), `OBJTracking_Destroy` (10), `OBJTracking_Create` (9), `ADS_GetAePatchNum` (6), `OBJTracking_SetStatus` (6), `ADS_GetS1Scene_GUI` (5), `ADS_GetS1AddScene_GUI` (5), `ADS_GetPreviewNightState` (5), `ADS_GetDetectedResult_UI` (5)

## Largest functions

`Object_Tracking_LK_Cop` (5,956 bytes), `ADS_DetectWhite` (2,176 bytes), `ADS_DetectSunset` (1,824 bytes), `ADS_TripodDetect2` (1,660 bytes), `ADS_DetectBlueSky` (1,484 bytes), `ADS_DetectText` (1,416 bytes), `ADS_DetectActionCapture` (1,364 bytes), `ADS_ACTION_DetectPreview` (1,356 bytes), `ADS_S1DetectText` (1,348 bytes), `BlockImageCalc_TOP_Cop` (1,316 bytes), `ADS_DetectColor` (1,284 bytes), `BlockImageCalc_Top` (1,256 bytes)

## Contents

| Group | Origin | Functions | Addresses | Page |
|---|---|--:|---|---|
| Scattered functions | deduced | 66 | `801d19f4`–`808a1a8c` | [funzioni-01](funzioni-01.md) |
| Scene recognition (ADScene) | deduced | 120 | `801d1ab0`–`808a629c` | [funzioni-01](funzioni-01.md) |
| Hce/3A/ADScene/ADScene\_Open\_Interface.c | certain | 3 | `801d1c48`–`801d1d34` | [funzioni-01](funzioni-01.md) |
| Hce/ExModule/DIS/STW\_DIS.c | certain | 2 | `8071b5d4`–`8071b700` | [funzioni-01](funzioni-01.md) |
| Anti-shake noise filter and tracking | deduced | 34 | `8071b91c`–`8071c004` | [funzioni-01](funzioni-01.md) |
| Hce/3A/ADScene/ADScene\_Tripod.c | certain | 2 | `808a4d60`–`808a4e6c` | [funzioni-01](funzioni-01.md) |
| Subject tracking | deduced | 29 | `808a6320`–`808a9708` | [funzioni-01](funzioni-01.md) |
| Hce/ExModule/OBJTracking/AD\_OBJTracking.c | certain | 1 | `808a7994`–`808a7994` | [funzioni-01](funzioni-01.md) |
