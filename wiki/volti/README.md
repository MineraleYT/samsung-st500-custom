# Volti

[Inizio](../README.md)

Rilevamento e riconoscimento dei volti, sorriso, occhi chiusi, ritocco della pelle e occhi rossi.

**945 funzioni**, 314 KB di codice.

## Funzioni più richiamate

`Ola_Engine_Free` (48), `Ola_Engine_Malloc` (39), `Ola_ByteImage_SetSize` (31), `Ola_Image_GetImagePointer` (30), `Ola_Log_WriteStr` (30), `FD_FRStatus` (29), `Ola_Image_ReleaseImagePointer` (28), `Ola_DscRecogApp_Init` (25), `Ola_Log_WriteInt1` (23), `Ola_Log_WriteInt2` (19), `Ola_Engine_GetInstance` (19), `Ola_Util_BzeroMp` (17)

## Funzioni più grandi

`Ola_FaceDetector_ProcessPreview` (9.636 byte), `FR_DrawStar` (4.004 byte), `sdic_fd_tracking_hist` (3.872 byte), `Ola_Bitmap_Rotate` (3.684 byte), `sdic_fd_tracking_hist_3Angle` (3.600 byte), `sdic_ed_find` (3.428 byte), `KF2D64f_Filter` (3.216 byte), `Ola_FaceDetector_ProcessImage` (3.012 byte), `Ola_FaceFilter_GetMosaicFace` (2.616 byte), `sdic_ed_enrollLeft` (2.532 byte), `sdic_ed_enrollRight` (2.524 byte), `FR_DrawCircle` (2.468 byte)

## Contenuto

| Gruppo | Origine | Funzioni | Indirizzi | Pagina |
|---|---|--:|---|---|
| Ritocco pelle (SDIC) | dedotto | 11 | `80370414`–`80371ca0` | [funzioni-01](funzioni-01.md) |
| Hce/ExModule/Face/FR/RedEyeReduction.c | file certo | 3 | `80371d1c`–`80371f0c` | [funzioni-01](funzioni-01.md) |
| Tra Hce/ExModule/Face/FR/RedEyeReduction.c e Hce/ExModule/Face/FR/FaceDetection.c | dedotto | 24 | `8037233c`–`803757d4` | [funzioni-01](funzioni-01.md) |
| Hce/ExModule/Face/FR/FaceDetection.c | file certo | 25 | `8037586c`–`8037bfa0` | [funzioni-01](funzioni-01.md) |
| Tra Hce/ExModule/Face/FR/FaceDetection.c e Hce/ExModule/Face/FR/ImageProcess.c | dedotto | 16 | `8037c114`–`8037d1c4` | [funzioni-01](funzioni-01.md) |
| Hce/ExModule/Face/FR/ImageProcess.c | file certo | 1 | `8037d2c8`–`8037d2c8` | [funzioni-01](funzioni-01.md) |
| Tra Hce/ExModule/Face/FR/ImageProcess.c e Hce/ExModule/Face/FR/EyeDetection.c | dedotto | 20 | `8037d424`–`8037f4d8` | [funzioni-01](funzioni-01.md) |
| Hce/ExModule/Face/FR/EyeDetection.c | file certo | 4 | `8037f588`–`80380bfc` | [funzioni-01](funzioni-01.md) |
| Tra Hce/ExModule/Face/FR/EyeDetection.c e Hce/ExModule/Face/FR/BlinkDetection.c | dedotto | 5 | `80381960`–`803830f0` | [funzioni-01](funzioni-01.md) |
| Hce/ExModule/Face/FR/BlinkDetection.c | file certo | 1 | `80383620`–`80383620` | [funzioni-01](funzioni-01.md) |
| Tra Hce/ExModule/Face/FR/BlinkDetection.c e Hce/ExModule/Face/FR/SmileRecognition.c | dedotto | 4 | `80383864`–`803843a8` | [funzioni-01](funzioni-01.md) |
| Hce/ExModule/Face/FR/SmileRecognition.c | file certo | 1 | `803848cc`–`803848cc` | [funzioni-01](funzioni-01.md) |
| Motore di riconoscimento volti (Ola, FR\_Engine) | dedotto | 400 | `803849bc`–`8045ba6c` | [funzioni-02](funzioni-02.md) |
| Motore di riconoscimento volti (Ola, FR\_Engine) (continua) | dedotto | 238 | `8045ba84`–`80470830` | [funzioni-03](funzioni-03.md) |
| Ritocco e rilevamento volti | dedotto | 19 | `80712020`–`80712d48` | [funzioni-03](funzioni-03.md) |
| Hce/ExModule/Face\_new/FD\_driver.c | file certo | 6 | `80712da0`–`80713324` | [funzioni-03](funzioni-03.md) |
| Rilevamento volti: collegamento con la camera | dedotto | 100 | `8071356c`–`80718338` | [funzioni-03](funzioni-03.md) |
| Hce/ExModule/Face\_new/FD\_interface.c | file certo | 1 | `807135e8`–`807135e8` | [funzioni-03](funzioni-03.md) |
| Hce/ExModule/Face/FE/FE\_Driver/FE\_driver.c | file certo | 2 | `80715468`–`80715504` | [funzioni-03](funzioni-03.md) |
| Hce/ExModule/Face/FR/FR\_Task/FR\_interface.c | file certo | 1 | `80715e14`–`80715e14` | [funzioni-03](funzioni-03.md) |
| Hce/ExModule/Face/FR/FR\_Driver/FR\_playback\_driver.c | file certo | 1 | `80715fa4`–`80715fa4` | [funzioni-03](funzioni-03.md) |
| Hce/ExModule/Face/FR/FR\_Driver/FR\_preview\_driver.c | file certo | 9 | `80716b54`–`807170d4` | [funzioni-03](funzioni-03.md) |
| Tra Hce/ExModule/Face/FR/FR\_Driver/FR\_preview\_driver.c e Hce/ExModule/DIS/STW\_DIS.c | dedotto | 53 | `80718cdc`–`8071b08c` | [funzioni-04](funzioni-04.md) |
