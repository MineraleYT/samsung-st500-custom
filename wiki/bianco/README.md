# Bilanciamento del bianco e colore

[Inizio](../README.md)

Calcolo dei guadagni e della matrice colore. `AwbSetColorConvert` applica saturazione e spostamento RGB, cioè i controlli usati dal preset Anni '70. È chiamata anche da `AwbPhotoStyler`.

**228 funzioni**, 66 KB di codice.

## Funzioni studiate a mano

| Funzione | Cosa fa | Pagina |
|---|---|---|
| `AwbGetRGB2YUV_CCGaimMatrixFromSDCard` | Legge la matrice colore da `i:\AWBRGB2YUV.txt`; **nessun chiamante trovato** | [funzioni-01](funzioni-01.md) |
| `AwbSetColorConvert` | Applica matrice colore, saturazione e spostamento RGB | [funzioni-01](funzioni-01.md) |
| `AwbPhotoStyler` | Applica allo stile scelto curva, contrasto, matrice, spostamento e rinforzo (vedi [Stili e colore](../stili-colore.md)) | [funzioni-01](funzioni-01.md) |

## Funzioni più richiamate

`GetMiddlePointNum` (26), `AwbManualWB` (9), `AwbSetChromaEnhancement` (7), `AwbSetColorConvert` (7), `AwbPhotoStyler` (7), `GetMiddlePointNumScaled` (7), `AwbInitial` (7), `AwbSetPreviewLock` (7), `AwbSetColorMatching` (6), `GetMiddlePointNumArray` (6), `TempIPC_NR_FilterON` (6), `AwbGetPhotoStylerMode` (5)

## Funzioni più grandi

`AwbGetConditionalWbInfoCapture` (2.988 byte), `AwbGetConditionalWbInfoPreview` (2.652 byte), `AwbRgb2TspaceCapture` (2.468 byte), `BrownSceneandINCForCapture` (2.416 byte), `AwbRgb2TspacePreview` (2.248 byte), `AwbVariablesInitCapture` (2.140 byte), `AwbHeightInsideCapture` (1.864 byte), `AwbVarianceCapture` (1.860 byte), `AwbPhotoStyler` (1.816 byte), `BrownSceneDetectForCapture` (1.784 byte), `TypicalGainMixingForCapture` (1.716 byte), `MultiLightSourceForCapture` (1.672 byte)

## Contenuto

| Gruppo | Origine | Funzioni | Indirizzi | Pagina |
|---|---|--:|---|---|
| Funzioni sparse | dedotto | 14 | `801b1ca0`–`801e85e0` | [funzioni-01](funzioni-01.md) |
| Bilanciamento del bianco (AWB) | dedotto | 132 | `801d3380`–`801e7e44` | [funzioni-01](funzioni-01.md) |
| Bilanciamento del bianco: calcolo | dedotto | 82 | `801f3eb0`–`801ff7a0` | [funzioni-01](funzioni-01.md) |
