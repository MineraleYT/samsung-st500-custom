# Scene, inseguimento e stabilizzazione digitale

[Inizio](../README.md)

Riconoscimento automatico della scena (`ADS_…`), inseguimento del soggetto (`OBJTracking_…`) e stabilizzazione digitale.

**257 funzioni**, 47 KB di codice.

## Funzioni più richiamate

`OBJTracking_GetStatus` (15), `ADS_SetCurrentScene` (15), `ADS_GetCurrentScene` (11), `ADS_GetDetectTuningParam` (10), `OBJTracking_Destroy` (10), `OBJTracking_Create` (9), `ADS_GetAePatchNum` (6), `OBJTracking_SetStatus` (6), `ADS_GetS1Scene_GUI` (5), `ADS_GetS1AddScene_GUI` (5), `ADS_GetPreviewNightState` (5), `ADS_GetDetectedResult_UI` (5)

## Funzioni più grandi

`Object_Tracking_LK_Cop` (5.956 byte), `ADS_DetectWhite` (2.176 byte), `ADS_DetectSunset` (1.824 byte), `ADS_TripodDetect2` (1.660 byte), `ADS_DetectBlueSky` (1.484 byte), `ADS_DetectText` (1.416 byte), `ADS_DetectActionCapture` (1.364 byte), `ADS_ACTION_DetectPreview` (1.356 byte), `ADS_S1DetectText` (1.348 byte), `BlockImageCalc_TOP_Cop` (1.316 byte), `ADS_DetectColor` (1.284 byte), `BlockImageCalc_Top` (1.256 byte)

## Contenuto

| Gruppo | Origine | Funzioni | Indirizzi | Pagina |
|---|---|--:|---|---|
| Funzioni sparse | dedotto | 66 | `801d19f4`–`808a1a8c` | [funzioni-01](funzioni-01.md) |
| Riconoscimento scena (ADScene) | dedotto | 120 | `801d1ab0`–`808a629c` | [funzioni-01](funzioni-01.md) |
| Hce/3A/ADScene/ADScene\_Open\_Interface.c | file certo | 3 | `801d1c48`–`801d1d34` | [funzioni-01](funzioni-01.md) |
| Hce/ExModule/DIS/STW\_DIS.c | file certo | 2 | `8071b5d4`–`8071b700` | [funzioni-01](funzioni-01.md) |
| Stabilizzazione digitale e inseguimento | dedotto | 34 | `8071b91c`–`8071c004` | [funzioni-01](funzioni-01.md) |
| Hce/3A/ADScene/ADScene\_Tripod.c | file certo | 2 | `808a4d60`–`808a4e6c` | [funzioni-01](funzioni-01.md) |
| Inseguimento soggetto | dedotto | 29 | `808a6320`–`808a9708` | [funzioni-01](funzioni-01.md) |
| Hce/ExModule/OBJTracking/AD\_OBJTracking.c | file certo | 1 | `808a7994`–`808a7994` | [funzioni-01](funzioni-01.md) |
