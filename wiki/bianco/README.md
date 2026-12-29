# White balance and color

[Home](../README.md)

Calculation of the gains and the color matrix. `AwbSetColorConvert` applies saturation and RGB shift, the controls used by the '70s preset. It is also called by `AwbPhotoStyler`.

**228 functions**, 66 KB of code.

## Functions studied by hand

| Function | What it does | Page |
|---|---|---|
| `AwbGetRGB2YUV_CCGaimMatrixFromSDCard` | Reads the color matrix from `i:\AWBRGB2YUV.txt`; **no caller found** | [funzioni-01](funzioni-01.md) |
| `AwbSetColorConvert` | Applies color matrix, saturation and RGB shift | [funzioni-01](funzioni-01.md) |
| `AwbPhotoStyler` | Applies curve, contrast, matrix, shift and boost for the chosen style (see [Styles and color](../stili-colore.md)) | [funzioni-01](funzioni-01.md) |

## Most called functions

`GetMiddlePointNum` (26), `AwbManualWB` (9), `AwbSetChromaEnhancement` (7), `AwbSetColorConvert` (7), `AwbPhotoStyler` (7), `GetMiddlePointNumScaled` (7), `AwbInitial` (7), `AwbSetPreviewLock` (7), `AwbSetColorMatching` (6), `GetMiddlePointNumArray` (6), `TempIPC_NR_FilterON` (6), `AwbGetPhotoStylerMode` (5)

## Largest functions

`AwbGetConditionalWbInfoCapture` (2,988 bytes), `AwbGetConditionalWbInfoPreview` (2,652 bytes), `AwbRgb2TspaceCapture` (2,468 bytes), `BrownSceneandINCForCapture` (2,416 bytes), `AwbRgb2TspacePreview` (2,248 bytes), `AwbVariablesInitCapture` (2,140 bytes), `AwbHeightInsideCapture` (1,864 bytes), `AwbVarianceCapture` (1,860 bytes), `AwbPhotoStyler` (1,816 bytes), `BrownSceneDetectForCapture` (1,784 bytes), `TypicalGainMixingForCapture` (1,716 bytes), `MultiLightSourceForCapture` (1,672 bytes)

## Contents

| Group | Origin | Functions | Addresses | Page |
|---|---|--:|---|---|
| Scattered functions | deduced | 14 | `801b1ca0`–`801e85e0` | [funzioni-01](funzioni-01.md) |
| White balance (AWB) | deduced | 132 | `801d3380`–`801e7e44` | [funzioni-01](funzioni-01.md) |
| White balance: calculation | deduced | 82 | `801f3eb0`–`801ff7a0` | [funzioni-01](funzioni-01.md) |
