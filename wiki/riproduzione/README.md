# Riproduzione e modifica foto

[Inizio](../README.md)

Visualizzazione, album, presentazioni, ritaglio, filtri, cestino, protezione e ordini di stampa.

**922 funzioni**, 151 KB di codice.

## Funzioni più richiamate

`get_image_exif` (51), `PB_SetDisplayMode` (50), `PB_LED_OFF` (30), `PB_LED_ON` (29), `IsCardCheckStatus` (26), `Category_GetStatus` (25), `ImageDisplay_Show` (23), `ViewImage_GetStatus` (20), `ImageEdit_Show` (20), `UI_FadeErrorMsg` (18), `Change_DCFType` (16), `ImageDisplay_GetData` (14)

## Funzioni più grandi

`SlideShow_EffectDraw` (5.892 byte), `HCE_OnPlaybackProcessKeys` (1.840 byte), `HCE_OnThumbnailsProcessKeys` (1.792 byte), `HCE_PlaybackConstructor` (1.468 byte), `draw_image` (1.436 byte), `HCE_PZoomConstructor` (1.436 byte), `SlideEffect_DrawZoom` (1.420 byte), `HCE_OnViewImageProcessKeys` (1.340 byte), `HCE_ThumbnailsConstructor` (1.332 byte), `calculate_zoom` (1.224 byte), `FR_DCM_draw_bar` (1.116 byte), `ImageEdit_Save` (1.084 byte)

## Contenuto

| Gruppo | Origine | Funzioni | Indirizzi | Pagina |
|---|---|--:|---|---|
| Correzione occhi rossi | dedotto | 2 | `8032c814`–`8032c848` | [funzioni-01](funzioni-01.md) |
| Lettura file ed EXIF | dedotto | 71 | `8032e2fc`–`8032fb28` | [funzioni-01](funzioni-01.md) |
| Hce/Playback/Touch/Dcm/Category.c | file certo | 1 | `8032fb64`–`8032fb64` | [funzioni-01](funzioni-01.md) |
| Tra Hce/Playback/Touch/Dcm/Category.c e Hce/Playback/Touch/Dcm/ViewImage.c | dedotto | 59 | `8032fd1c`–`80331308` | [funzioni-01](funzioni-01.md) |
| Hce/Playback/Touch/Dcm/ViewImage.c | file certo | 1 | `80331320`–`80331320` | [funzioni-01](funzioni-01.md) |
| Tra Hce/Playback/Touch/Dcm/ViewImage.c e Hce/Playback/Touch/Dcm/ViewImage\_Thumb.c | dedotto | 35 | `8033177c`–`8033342c` | [funzioni-01](funzioni-01.md) |
| Hce/Playback/Touch/Dcm/ViewImage\_Thumb.c | file certo | 13 | `803334a0`–`8033389c` | [funzioni-01](funzioni-01.md) |
| Tra Hce/Playback/Touch/Dcm/ViewImage\_Thumb.c e Hce/Playback/Touch/ImageAdjust/Addnoise.c | dedotto | 67 | `80333dd8`–`80337918` | [funzioni-01](funzioni-01.md) |
| Hce/Playback/Touch/ImageAdjust/Addnoise.c | file certo | 2 | `803379b0`–`80337ab0` | [funzioni-01](funzioni-01.md) |
| Tra Hce/Playback/Touch/ImageAdjust/Addnoise.c e Hce/Playback/Touch/Menu/Delete.c | dedotto | 25 | `80337bbc`–`80338e2c` | [funzioni-01](funzioni-01.md) |
| Hce/Playback/Touch/Menu/Delete.c | file certo | 1 | `80338eb4`–`80338eb4` | [funzioni-01](funzioni-01.md) |
| Tra Hce/Playback/Touch/Menu/Delete.c e Hce/Playback/Touch/Menu/DPOF\_Interface.c | dedotto | 35 | `80338fdc`–`8033ad80` | [funzioni-01](funzioni-01.md) |
| Hce/Playback/Touch/Menu/DPOF\_Interface.c | file certo | 2 | `8033ade4`–`8033aebc` | [funzioni-01](funzioni-01.md) |
| Tra Hce/Playback/Touch/Menu/DPOF\_Interface.c e Hce/Playback/Touch/Menu/Protect.c | dedotto | 30 | `8033af30`–`8033bb44` | [funzioni-01](funzioni-01.md) |
| Hce/Playback/Touch/Menu/Protect.c | file certo | 12 | `8033bb78`–`8033c178` | [funzioni-01](funzioni-01.md) |
| Tra Hce/Playback/Touch/Menu/Protect.c e Hce/Playback/Touch/Menu/Recycle.c | dedotto | 16 | `8033c38c`–`8033c9d8` | [funzioni-01](funzioni-01.md) |
| Hce/Playback/Touch/Menu/Recycle.c | file certo | 4 | `8033ca18`–`8033d130` | [funzioni-01](funzioni-01.md) |
| Tra Hce/Playback/Touch/Menu/Recycle.c e Hce/Playback/Touch/Mode/ImageDZoom.c | dedotto | 30 | `8033d450`–`8033e484` | [funzioni-02](funzioni-02.md) |
| Hce/Playback/Touch/Mode/ImageDZoom.c | file certo | 1 | `8033e494`–`8033e494` | [funzioni-02](funzioni-02.md) |
| Tra Hce/Playback/Touch/Mode/ImageDZoom.c e Hce/Playback/Touch/Mode/PB\_Avi.c | dedotto | 67 | `8033e7bc`–`80341804` | [funzioni-02](funzioni-02.md) |
| Hce/Playback/Touch/Mode/PB\_Avi.c | file certo | 1 | `8034194c`–`8034194c` | [funzioni-02](funzioni-02.md) |
| Tra Hce/Playback/Touch/Mode/PB\_Avi.c e Hce/Playback/Touch/Mode/PB\_Image.c | dedotto | 25 | `80341ba4`–`80342ef0` | [funzioni-02](funzioni-02.md) |
| Hce/Playback/Touch/Mode/PB\_Image.c | file certo | 18 | `80343128`–`80345554` | [funzioni-02](funzioni-02.md) |
| Tra Hce/Playback/Touch/Mode/PB\_Image.c e Hce/Playback/Touch/Slideshow/DateSort.c | dedotto | 69 | `803458ec`–`80348a2c` | [funzioni-02](funzioni-02.md) |
| Hce/Playback/Touch/Slideshow/DateSort.c | file certo | 2 | `80348c10`–`80348ec0` | [funzioni-02](funzioni-02.md) |
| Tra Hce/Playback/Touch/Slideshow/DateSort.c e Hce/Playback/Touch/Slideshow/Slideshow.c | dedotto | 21 | `803490f4`–`8034a178` | [funzioni-02](funzioni-02.md) |
| Hce/Playback/Touch/Slideshow/Slideshow.c | file certo | 13 | `8034a1a4`–`8034acbc` | [funzioni-02](funzioni-02.md) |
| Tra Hce/Playback/Touch/Slideshow/Slideshow.c e Hce/Playback/Touch/UI/PlaybackControl.c | dedotto | 119 | `8034b0e0`–`80350600` | [funzioni-02](funzioni-02.md) |
| Hce/Playback/Touch/UI/PlaybackControl.c | file certo | 2 | `80350608`–`80350660` | [funzioni-02](funzioni-02.md) |
| Tra Hce/Playback/Touch/UI/PlaybackControl.c e Hce/System/Columbus/Production/PM\_Command.c | dedotto | 134 | `803506f0`–`80352008` | [funzioni-03](funzioni-03.md) |
| Modifica immagini | dedotto | 43 | `80754fb0`–`80756e5c` | [funzioni-03](funzioni-03.md) |
| Hce/Playback/Touch/Mode/Image.c | file certo | 1 | `80756d50`–`80756d50` | [funzioni-03](funzioni-03.md) |
