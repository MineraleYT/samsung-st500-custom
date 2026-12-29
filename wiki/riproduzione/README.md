# Photo playback and editing

[Home](../README.md)

Viewing, albums, slideshows, cropping, filters, trash, protection and print orders.

**922 functions**, 151 KB of code.

## Most called functions

`get_image_exif` (51), `PB_SetDisplayMode` (50), `PB_LED_OFF` (30), `PB_LED_ON` (29), `IsCardCheckStatus` (26), `Category_GetStatus` (25), `ImageDisplay_Show` (23), `ViewImage_GetStatus` (20), `ImageEdit_Show` (20), `UI_FadeErrorMsg` (18), `Change_DCFType` (16), `ImageDisplay_GetData` (14)

## Largest functions

`SlideShow_EffectDraw` (5,892 bytes), `HCE_OnPlaybackProcessKeys` (1,840 bytes), `HCE_OnThumbnailsProcessKeys` (1,792 bytes), `HCE_PlaybackConstructor` (1,468 bytes), `draw_image` (1,436 bytes), `HCE_PZoomConstructor` (1,436 bytes), `SlideEffect_DrawZoom` (1,420 bytes), `HCE_OnViewImageProcessKeys` (1,340 bytes), `HCE_ThumbnailsConstructor` (1,332 bytes), `calculate_zoom` (1,224 bytes), `FR_DCM_draw_bar` (1,116 bytes), `ImageEdit_Save` (1,084 bytes)

## Contents

| Group | Origin | Functions | Addresses | Page |
|---|---|--:|---|---|
| Red-eye correction | deduced | 2 | `8032c814`–`8032c848` | [funzioni-01](funzioni-01.md) |
| File and EXIF reading | deduced | 71 | `8032e2fc`–`8032fb28` | [funzioni-01](funzioni-01.md) |
| Hce/Playback/Touch/Dcm/Category.c | certain | 1 | `8032fb64`–`8032fb64` | [funzioni-01](funzioni-01.md) |
| Between Hce/Playback/Touch/Dcm/Category.c and Hce/Playback/Touch/Dcm/ViewImage.c | deduced | 59 | `8032fd1c`–`80331308` | [funzioni-01](funzioni-01.md) |
| Hce/Playback/Touch/Dcm/ViewImage.c | certain | 1 | `80331320`–`80331320` | [funzioni-01](funzioni-01.md) |
| Between Hce/Playback/Touch/Dcm/ViewImage.c and Hce/Playback/Touch/Dcm/ViewImage\_Thumb.c | deduced | 35 | `8033177c`–`8033342c` | [funzioni-01](funzioni-01.md) |
| Hce/Playback/Touch/Dcm/ViewImage\_Thumb.c | certain | 13 | `803334a0`–`8033389c` | [funzioni-01](funzioni-01.md) |
| Between Hce/Playback/Touch/Dcm/ViewImage\_Thumb.c and Hce/Playback/Touch/ImageAdjust/Addnoise.c | deduced | 67 | `80333dd8`–`80337918` | [funzioni-01](funzioni-01.md) |
| Hce/Playback/Touch/ImageAdjust/Addnoise.c | certain | 2 | `803379b0`–`80337ab0` | [funzioni-01](funzioni-01.md) |
| Between Hce/Playback/Touch/ImageAdjust/Addnoise.c and Hce/Playback/Touch/Menu/Delete.c | deduced | 25 | `80337bbc`–`80338e2c` | [funzioni-01](funzioni-01.md) |
| Hce/Playback/Touch/Menu/Delete.c | certain | 1 | `80338eb4`–`80338eb4` | [funzioni-01](funzioni-01.md) |
| Between Hce/Playback/Touch/Menu/Delete.c and Hce/Playback/Touch/Menu/DPOF\_Interface.c | deduced | 35 | `80338fdc`–`8033ad80` | [funzioni-01](funzioni-01.md) |
| Hce/Playback/Touch/Menu/DPOF\_Interface.c | certain | 2 | `8033ade4`–`8033aebc` | [funzioni-01](funzioni-01.md) |
| Between Hce/Playback/Touch/Menu/DPOF\_Interface.c and Hce/Playback/Touch/Menu/Protect.c | deduced | 30 | `8033af30`–`8033bb44` | [funzioni-01](funzioni-01.md) |
| Hce/Playback/Touch/Menu/Protect.c | certain | 12 | `8033bb78`–`8033c178` | [funzioni-01](funzioni-01.md) |
| Between Hce/Playback/Touch/Menu/Protect.c and Hce/Playback/Touch/Menu/Recycle.c | deduced | 16 | `8033c38c`–`8033c9d8` | [funzioni-01](funzioni-01.md) |
| Hce/Playback/Touch/Menu/Recycle.c | certain | 4 | `8033ca18`–`8033d130` | [funzioni-01](funzioni-01.md) |
| Between Hce/Playback/Touch/Menu/Recycle.c and Hce/Playback/Touch/Mode/ImageDZoom.c | deduced | 30 | `8033d450`–`8033e484` | [funzioni-02](funzioni-02.md) |
| Hce/Playback/Touch/Mode/ImageDZoom.c | certain | 1 | `8033e494`–`8033e494` | [funzioni-02](funzioni-02.md) |
| Between Hce/Playback/Touch/Mode/ImageDZoom.c and Hce/Playback/Touch/Mode/PB\_Avi.c | deduced | 67 | `8033e7bc`–`80341804` | [funzioni-02](funzioni-02.md) |
| Hce/Playback/Touch/Mode/PB\_Avi.c | certain | 1 | `8034194c`–`8034194c` | [funzioni-02](funzioni-02.md) |
| Between Hce/Playback/Touch/Mode/PB\_Avi.c and Hce/Playback/Touch/Mode/PB\_Image.c | deduced | 25 | `80341ba4`–`80342ef0` | [funzioni-02](funzioni-02.md) |
| Hce/Playback/Touch/Mode/PB\_Image.c | certain | 18 | `80343128`–`80345554` | [funzioni-02](funzioni-02.md) |
| Between Hce/Playback/Touch/Mode/PB\_Image.c and Hce/Playback/Touch/Slideshow/DateSort.c | deduced | 69 | `803458ec`–`80348a2c` | [funzioni-02](funzioni-02.md) |
| Hce/Playback/Touch/Slideshow/DateSort.c | certain | 2 | `80348c10`–`80348ec0` | [funzioni-02](funzioni-02.md) |
| Between Hce/Playback/Touch/Slideshow/DateSort.c and Hce/Playback/Touch/Slideshow/Slideshow.c | deduced | 21 | `803490f4`–`8034a178` | [funzioni-02](funzioni-02.md) |
| Hce/Playback/Touch/Slideshow/Slideshow.c | certain | 13 | `8034a1a4`–`8034acbc` | [funzioni-02](funzioni-02.md) |
| Between Hce/Playback/Touch/Slideshow/Slideshow.c and Hce/Playback/Touch/UI/PlaybackControl.c | deduced | 119 | `8034b0e0`–`80350600` | [funzioni-02](funzioni-02.md) |
| Hce/Playback/Touch/UI/PlaybackControl.c | certain | 2 | `80350608`–`80350660` | [funzioni-02](funzioni-02.md) |
| Between Hce/Playback/Touch/UI/PlaybackControl.c and Hce/System/Columbus/Production/PM\_Command.c | deduced | 134 | `803506f0`–`80352008` | [funzioni-03](funzioni-03.md) |
| Image editing | deduced | 43 | `80754fb0`–`80756e5c` | [funzioni-03](funzioni-03.md) |
| Hce/Playback/Touch/Mode/Image.c | certain | 1 | `80756d50`–`80756d50` | [funzioni-03](funzioni-03.md) |
