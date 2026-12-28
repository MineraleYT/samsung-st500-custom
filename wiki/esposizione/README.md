# Esposizione automatica

[Inizio](../README.md)

Misura della luce, linea di programma, diaframma, otturatore, ISO, gamma e correzione della caduta di luce (LSC). `AeSetPhotoStylerGamma` sceglie la curva di tono del Photo Styler. `AeDebugInit` legge i file di debug dalla scheda.

**771 funzioni**, 136 KB di codice.

## Funzioni studiate a mano

| Funzione | Cosa fa | Pagina |
|---|---|---|
| `AeDebugInit` | Attiva il debug dell'esposizione secondo i file `i:\ae….txt` | [funzioni-03](funzioni-03.md) |
| `AeSetPhotoStylerGamma` | Sceglie la curva di tono del Photo Styler | [funzioni-02](funzioni-02.md) |
| `AeGetAE_SMEAR_CHANGE` | Restituisce sempre 1: per questo il Photo Styler usa le curve 8, 9 e 10 | [funzioni-01](funzioni-01.md) |

## Funzioni più richiamate

`ConfigGet` (279), `AeGetOutInfo` (86), `AeGetParamInfo` (75), `AeGetAeSysInfo` (47), `AeSetOutInfo` (43), `AeHWScreenTextOut` (30), `AeSetParamInfo` (26), `AeGetCurrPlAv` (23), `AeS1Rel` (22), `AeReadPLParam` (21), `AeHWGetConfig` (15), `AE_ConvLin2Log` (15)

## Funzioni più grandi

`AeLimGorithm` (6.440 byte), `STW_AE_GetDeltaEV_Multi` (3.828 byte), `AeDebugProgramLine_SP` (3.516 byte), `STW_AE_Scene_SceneDetect` (3.448 byte), `AeSetExifInfo` (2.840 byte), `StroboLevelTest` (2.224 byte), `TM_CheckDefectPixel` (1.984 byte), `AeAdjustCaptureForDP` (1.860 byte), `AeAdjustMShutter` (1.848 byte), `AeAdjustLSCRatio` (1.788 byte), `AeAdjustFileWritingforLensShading_GB` (1.784 byte), `AeCalcCaptureCommon` (1.736 byte)

## Contenuto

| Gruppo | Origine | Funzioni | Indirizzi | Pagina |
|---|---|--:|---|---|
| Diaframma, otturatore e stato AE | dedotto | 105 | `80005034`–`800069a8` | [funzioni-01](funzioni-01.md) |
| Esposizione automatica (AE) | dedotto | 400 | `801bb854`–`801cacb8` | [funzioni-02](funzioni-02.md) |
| Esposizione automatica (AE) (continua) | dedotto | 123 | `801cb0cc`–`801d19cc` | [funzioni-03](funzioni-03.md) |
| Hce/3A/AE/AeDriver/AeDriverDefect.c | file certo | 1 | `801bbf80`–`801bbf80` | [funzioni-03](funzioni-03.md) |
| Hce/3A/AE/AeInterface/AeInterfaceGetSystemValue.c | file certo | 1 | `801c5f74`–`801c5f74` | [funzioni-03](funzioni-03.md) |
| Hce/3A/AE/AeInterface/AeDebug.c | file certo | 11 | `801cc888`–`801ce4c0` | [funzioni-03](funzioni-03.md) |
| Anti-sfarfallio (gate rate) | dedotto | 34 | `801e842c`–`801e8c00` | [funzioni-03](funzioni-03.md) |
| Esposizione per scena (STW\_AE) | dedotto | 96 | `801e8da8`–`801f2a54` | [funzioni-03](funzioni-03.md) |
