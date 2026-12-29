# Faces

[Home](../README.md)

Face detection and recognition, smile, closed eyes, skin retouching and red-eye.

**945 functions**, 314 KB of code.

## Most called functions

`Ola_Engine_Free` (48), `Ola_Engine_Malloc` (39), `Ola_ByteImage_SetSize` (31), `Ola_Image_GetImagePointer` (30), `Ola_Log_WriteStr` (30), `FD_FRStatus` (29), `Ola_Image_ReleaseImagePointer` (28), `Ola_DscRecogApp_Init` (25), `Ola_Log_WriteInt1` (23), `Ola_Log_WriteInt2` (19), `Ola_Engine_GetInstance` (19), `Ola_Util_BzeroMp` (17)

## Largest functions

`Ola_FaceDetector_ProcessPreview` (9,636 bytes), `FR_DrawStar` (4,004 bytes), `sdic_fd_tracking_hist` (3,872 bytes), `Ola_Bitmap_Rotate` (3,684 bytes), `sdic_fd_tracking_hist_3Angle` (3,600 bytes), `sdic_ed_find` (3,428 bytes), `KF2D64f_Filter` (3,216 bytes), `Ola_FaceDetector_ProcessImage` (3,012 bytes), `Ola_FaceFilter_GetMosaicFace` (2,616 bytes), `sdic_ed_enrollLeft` (2,532 bytes), `sdic_ed_enrollRight` (2,524 bytes), `FR_DrawCircle` (2,468 bytes)

## Contents

| Group | Origin | Functions | Addresses | Page |
|---|---|--:|---|---|
| Skin retouching (SDIC) | deduced | 11 | `80370414`–`80371ca0` | [funzioni-01](funzioni-01.md) |
| Hce/ExModule/Face/FR/RedEyeReduction.c | certain | 3 | `80371d1c`–`80371f0c` | [funzioni-01](funzioni-01.md) |
| Between Hce/ExModule/Face/FR/RedEyeReduction.c and Hce/ExModule/Face/FR/FaceDetection.c | deduced | 24 | `8037233c`–`803757d4` | [funzioni-01](funzioni-01.md) |
| Hce/ExModule/Face/FR/FaceDetection.c | certain | 25 | `8037586c`–`8037bfa0` | [funzioni-01](funzioni-01.md) |
| Between Hce/ExModule/Face/FR/FaceDetection.c and Hce/ExModule/Face/FR/ImageProcess.c | deduced | 16 | `8037c114`–`8037d1c4` | [funzioni-01](funzioni-01.md) |
| Hce/ExModule/Face/FR/ImageProcess.c | certain | 1 | `8037d2c8`–`8037d2c8` | [funzioni-01](funzioni-01.md) |
| Between Hce/ExModule/Face/FR/ImageProcess.c and Hce/ExModule/Face/FR/EyeDetection.c | deduced | 20 | `8037d424`–`8037f4d8` | [funzioni-01](funzioni-01.md) |
| Hce/ExModule/Face/FR/EyeDetection.c | certain | 4 | `8037f588`–`80380bfc` | [funzioni-01](funzioni-01.md) |
| Between Hce/ExModule/Face/FR/EyeDetection.c and Hce/ExModule/Face/FR/BlinkDetection.c | deduced | 5 | `80381960`–`803830f0` | [funzioni-01](funzioni-01.md) |
| Hce/ExModule/Face/FR/BlinkDetection.c | certain | 1 | `80383620`–`80383620` | [funzioni-01](funzioni-01.md) |
| Between Hce/ExModule/Face/FR/BlinkDetection.c and Hce/ExModule/Face/FR/SmileRecognition.c | deduced | 4 | `80383864`–`803843a8` | [funzioni-01](funzioni-01.md) |
| Hce/ExModule/Face/FR/SmileRecognition.c | certain | 1 | `803848cc`–`803848cc` | [funzioni-01](funzioni-01.md) |
| Face recognition engine (Ola, FR\_Engine) | deduced | 400 | `803849bc`–`8045ba6c` | [funzioni-02](funzioni-02.md) |
| Face recognition engine (Ola, FR\_Engine) (continued) | deduced | 238 | `8045ba84`–`80470830` | [funzioni-03](funzioni-03.md) |
| Face retouching and detection | deduced | 19 | `80712020`–`80712d48` | [funzioni-03](funzioni-03.md) |
| Hce/ExModule/Face\_new/FD\_driver.c | certain | 6 | `80712da0`–`80713324` | [funzioni-03](funzioni-03.md) |
| Face detection: camera integration | deduced | 100 | `8071356c`–`80718338` | [funzioni-03](funzioni-03.md) |
| Hce/ExModule/Face\_new/FD\_interface.c | certain | 1 | `807135e8`–`807135e8` | [funzioni-03](funzioni-03.md) |
| Hce/ExModule/Face/FE/FE\_Driver/FE\_driver.c | certain | 2 | `80715468`–`80715504` | [funzioni-03](funzioni-03.md) |
| Hce/ExModule/Face/FR/FR\_Task/FR\_interface.c | certain | 1 | `80715e14`–`80715e14` | [funzioni-03](funzioni-03.md) |
| Hce/ExModule/Face/FR/FR\_Driver/FR\_playback\_driver.c | certain | 1 | `80715fa4`–`80715fa4` | [funzioni-03](funzioni-03.md) |
| Hce/ExModule/Face/FR/FR\_Driver/FR\_preview\_driver.c | certain | 9 | `80716b54`–`807170d4` | [funzioni-03](funzioni-03.md) |
| Between Hce/ExModule/Face/FR/FR\_Driver/FR\_preview\_driver.c and Hce/ExModule/DIS/STW\_DIS.c | deduced | 53 | `80718cdc`–`8071b08c` | [funzioni-04](funzioni-04.md) |
