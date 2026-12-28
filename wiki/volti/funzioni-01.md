# Volti: funzioni, parte 1 di 4

[Inizio](../README.md) · [Volti](README.md) · [successiva](funzioni-02.md)

## Ritocco pelle (SDIC)

11 funzioni, da `80370414` a `80371ca0`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80370414` | `Sigma_Filter_Near` | 340 |  | — | `Outer_Processing` |
| `80370568` | `Sigma_Filter_Tot` | 868 |  | — | `Inner_Processing` |
| `803708cc` | `Define_Skintone` | 1032 |  | — | `SDIC_Face_Beauty_FD`, `Skin_Segmentation` |
| `80370cd4` | `Outer_Processing` | 1152 |  | `Sigma_Filter_Near` | `SDIC_Face_Beauty`, `SDIC_Face_Beauty_FD` |
| `80371154` | `Inner_Processing` | 1356 |  | `Sigma_Filter_Tot` | `SDIC_Face_Beauty`, `SDIC_Face_Beauty_FD` |
| `803716a0` | `SDIC_Face_Beauty` | 208 |  | `Inner_Processing`, `Outer_Processing` | `AutoFaceBeautifierFix` |
| `80371770` | `SDIC_Face_Beauty_FD` | 404 |  | `Define_Skintone`, `Inner_Processing`, `Outer_Processing` | `FaceBeautifier` |
| `80371904` | `Skin_Segmentation` | 536 |  | `Define_Skintone` | — |
| `80371b1c` | `RGB_2_YCC` | 192 |  | — | `Compensate_RedEye` |
| `80371bdc` | `YCC_2_RGB` | 196 |  | — | `Make_RednessMap`, `Compensate_RedEye` |
| `80371ca0` | `Calculate_Redness` | 124 | Dati: `table_ax`, `table_ay` | — | `Make_RednessMap` |

## Hce/ExModule/Face/FR/RedEyeReduction.c

3 funzioni, da `80371d1c` a `80371f0c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80371d1c` | `Threshold_Redness` | 428 |  | `DirectPoolAllocEx`, `memset`, `DirectPoolFreeEx` | `SDIC_Reduct_RedEye`, `Detect_RedEye` |
| `80371ec8` | `Binarization` | 68 |  | — | `SDIC_Reduct_RedEye`, `Detect_RedEye` |
| `80371f0c` | `Labeling` | 1072 |  | `DirectPoolAllocEx`, `memset`, `DirectPoolFreeEx` | `Find_Rect_Redeye` |

## Tra Hce/ExModule/Face/FR/RedEyeReduction.c e Hce/ExModule/Face/FR/FaceDetection.c

24 funzioni, da `8037233c` a `803757d4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8037233c` | `Make_RednessMap` | 416 |  | `YCC_2_RGB`, `Calculate_Redness` | `SDIC_Reduct_RedEye`, `Detect_RedEye` |
| `803724dc` | `Find_Valid_Pixel` | 128 |  | — | `Filtering` |
| `8037255c` | `Filtering` | 232 |  | `Find_Valid_Pixel` | `SDIC_Reduct_RedEye`, `Detect_RedEye` |
| `80372644` | `Average_Redness_Neighbor` | 128 |  | — | `LPF_Redness` |
| `803726c4` | `LPF_Redness` | 232 |  | `Average_Redness_Neighbor` | `SDIC_Reduct_RedEye`, `Detect_RedEye` |
| `803727ac` | `Find_Rect_Redeye` | 1528 | Dati: `FR_Engine_Create` | `DirectPoolAllocEx`, `memset`, `Labeling`, `DirectPoolFreeEx` | `SDIC_Reduct_RedEye`, `Detect_RedEye` |
| `80372da4` | `Expand_RedArea` | 200 |  | — | `SDIC_Reduct_RedEye`, `Detect_RedEye` |
| `80372e6c` | `Detect_Highlight` | 556 |  | — | `SDIC_Reduct_RedEye` |
| `80373098` | `Compensate_RedEye` | 772 | Dati: `sqrt_table` | `YCC_2_RGB`, `RGB_2_YCC` | `SDIC_Reduct_RedEye` |
| `8037339c` | `SDIC_Reduct_RedEye` | 1516 | Dati: `FR_Engine_Create` | `Detect_Highlight`, `DirectPoolFreeEx`, `DirectPoolAllocEx`, `Make_RednessMap`, `Threshold_Redness` +7 | `Func_procees_RER` |
| `80373988` | `Detect_RedEye` | 868 |  | `DirectPoolFreeEx`, `DirectPoolAllocEx`, `Make_RednessMap`, `Threshold_Redness`, `Binarization` +5 | — |
| `80373cec` | `sdic_fd_capture_init` | 96 | Dati: `find_run_size_bin`, `find_run_count` | — | `SDIC_FaceDetection` |
| `80373d4c` | `sdic_fd_where_FD` | 892 | Dati: `m_nFaceFinalOldCount`, `m_nFaceFinalCount`, `m_rcFinalFace` +3 | — | `SDIC_FaceDetection_FR`, `SDIC_FaceDetection_Gyro`, `SDIC_FaceDetection` |
| `803740c8` | `sdic_fd_init` | 196 | Dati: `find_run_size_bin`, `find_run_count`, `m_model` | — | `SDIC_FaceDetection`, `For_UI_FD_init_uninit_Control` |
| `8037418c` | `sdic_fd_where_IMAGE_FD` | 892 | Dati: `m_nFaceFinalOldCount`, `m_nFaceFinalCount`, `m_rcFinalFace` +4 | — | `SDIC_FaceEyeDetection_IMAGE_Fast`, `SDIC_FaceEyeDetection_3Angle`, `SDIC_FaceDetection_3Angle`, `SDIC_FaceEyeDetection_IMAGE`, `SDIC_FaceDetection_IMAGE` |
| `80374508` | `sdic_fd_where_IMAGE_FT` | 264 | Dati: `m_nFaceFinalCount`, `m_nFinalFaceAngle`, `m_rcFinalFace` | — | `SDIC_FaceTrackingEyeDetection_3Angle`, `SDIC_FaceTracking_3Angle` |
| `80374610` | `sdic_fd_where_FT` | 248 | Dati: `m_nFaceFinalCount`, `m_rcFinalFace` | — | `SDIC_FaceTracking` |
| `80374708` | `sdic_fd_isintersection` | 176 |  | — | `sdic_fd_final`, `sdic_fd_enroll`, `fd_intersectionrate` |
| `803747b8` | `sdic_fd_final` | 368 | Dati: `m_nFaceCount`, `m_bFaceValid`, `m_nFaceConfidence` | `sdic_fd_isintersection` | `SDIC_FaceEyeDetection_IMAGE_Fast`, `SDIC_FaceEyeDetection_3Angle`, `SDIC_FaceDetection_3Angle`, `SDIC_FaceEyeDetection_IMAGE`, `SDIC_FaceDetection_IMAGE` +4 |
| `80374928` | `sdic_fd_enroll` | 888 | Dati: `m_nFaceCandidateCount`, `m_nFaceCandidateConfidence`, `m_bFDRegionMode` +4 | `sdic_fd_isintersection` | `sdic_fd_verification`, `sdic_fd_scan_frontal_IMAGE_Fast`, `sdic_fd_scan_frontal_IMAGE`, `sdic_fd_scan_frontal`, `sdic_fd_scan_frontal_tracking` +1 |
| `80374ca0` | `sdic_fd_verification` | 472 | Dati: `m_nFrontalLBPAlpha` | `sdic_fd_enroll` | — |
| `80374e78` | `sdic_fd_scan_frontal_IMAGE_Fast` | 724 | Dati: `m_nFrontalLBPFeatureY0`, `m_nFrontalLBPFeatureX0`, `m_nFrontalLBPAlpha` | `PoolAllocEx`, `sdic_fd_enroll`, `PoolFreeEx` | `sdic_fd_find_run_IMAGE_Fast`, `sdic_fd_find_run_3Angle` |
| `8037514c` | `sdic_fd_find_run_IMAGE_Fast` | 1672 | Dati: `m_bFDRegionMode`, `m_nFaceCandidateCount`, `m_nFrontalLBPFeatureSize` +9 | `PoolAllocEx`, `memcpy`, `memset`, `sdic_Resize_NN`, `sdic_image2LBP8_1` +6 | `sdic_fd_find_IMAGE_Fast` |
| `803757d4` | `sdic_fd_find_IMAGE_Fast` | 152 | Dati: `m_nFaceCount` | `sdic_fd_find_run_IMAGE_Fast` | `SDIC_FaceEyeDetection_IMAGE_Fast` |

## Hce/ExModule/Face/FR/FaceDetection.c

25 funzioni, da `8037586c` a `8037bfa0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8037586c` | `SDIC_FaceEyeDetection_IMAGE_Fast` | 1092 | Dati: `m_nFaceFinalCount`, `m_nFaceFinalOldCount`, `m_rcFinalOldFace` +6 | `PoolAllocEx`, `memset`, `sdic_fd_find_IMAGE_Fast`, `sdic_fd_final`, `sdic_fd_where_IMAGE_FD` +5 | `FaceDetection_withImage` |
| `80375cb0` | `sdic_fd_find_run_3Angle` | 1624 | Dati: `m_bFDRegionMode`, `m_nFaceCandidateCount`, `m_nFrontalLBPFeatureSize` +9 | `PoolAllocEx`, `memcpy`, `memset`, `PoolFreeEx`, `sdic_InvRotate` +6 | `sdic_fd_find_3Angle` |
| `80376308` | `sdic_fd_find_3Angle` | 152 | Dati: `m_nFaceCount` | `sdic_fd_find_run_3Angle` | `SDIC_FaceEyeDetection_3Angle`, `SDIC_FaceDetection_3Angle` |
| `803763a0` | `SDIC_FaceEyeDetection_3Angle` | 836 | Dati: `m_nFaceFinalCount`, `m_nFaceFinalOldCount`, `m_rcFinalOldFace` +6 | `PoolAllocEx`, `memset`, `sdic_Rotate`, `sdic_fd_find_3Angle`, `sdic_fd_final` +3 | — |
| `803766e4` | `SDIC_FaceDetection_3Angle` | 796 | Dati: `m_nFaceFinalCount`, `m_nFaceFinalOldCount`, `m_rcFinalOldFace` +6 | `PoolAllocEx`, `memset`, `sdic_Rotate`, `sdic_fd_find_3Angle`, `sdic_fd_final` +2 | — |
| `80376a00` | `sdic_fd_scan_frontal_IMAGE` | 724 | Dati: `m_nFrontalLBPFeatureY0`, `m_nFrontalLBPFeatureX0`, `m_nFrontalLBPAlpha` | `PoolAllocEx`, `sdic_fd_enroll`, `PoolFreeEx` | `sdic_fd_find_run_IMAGE` |
| `80376cd4` | `sdic_fd_find_run_IMAGE` | 1672 | Dati: `m_bFDRegionMode`, `m_nFaceCandidateCount`, `m_nFrontalLBPFeatureSize` +9 | `PoolAllocEx`, `memcpy`, `memset`, `sdic_Resize_NN`, `sdic_image2LBP8_1` +6 | `sdic_fd_find_IMAGE` |
| `8037735c` | `sdic_fd_find_IMAGE` | 152 | Dati: `m_nFaceCount` | `sdic_fd_find_run_IMAGE` | `SDIC_FaceEyeDetection_IMAGE`, `SDIC_FaceDetection_IMAGE` |
| `803773f4` | `SDIC_FaceEyeDetection_IMAGE` | 1064 | Dati: `m_nFaceFinalOldCount`, `m_rcFinalOldFace`, `m_rcFinalFace` +5 | `PoolAllocEx`, `memset`, `sdic_Rotation_L`, `sdic_Rotation_R`, `sdic_Rotate` +5 | — |
| `8037781c` | `SDIC_FaceDetection_IMAGE` | 1040 | Dati: `m_nFaceFinalOldCount`, `m_rcFinalOldFace`, `m_rcFinalFace` +5 | `PoolAllocEx`, `memset`, `sdic_Rotation_L`, `sdic_Rotation_R`, `sdic_Rotate` +4 | — |
| `80377c2c` | `sdic_fd_scan_frontal` | 772 | Dati: `m_nFrontalLBPFeatureY0`, `m_nFrontalLBPFeatureX0`, `m_nFrontalLBPAlpha` | `PoolAllocEx`, `sdic_fd_enroll`, `PoolFreeEx` | `sdic_fd_find_run_FR`, `sdic_fd_find_run` |
| `80377f30` | `sdic_fd_find_run_FR` | 2016 | Dati: `m_bFDRegionMode`, `m_nFaceCandidateCount`, `find_run_count` +9 | `PoolAllocEx`, `memcpy`, `memset`, `sdic_image2LBP8_1`, `sdic_fd_scan_frontal` +7 | `sdic_fd_find_FR` |
| `80378710` | `sdic_fd_find_FR` | 548 | Dati: `m_nFaceFinalCount`, `m_nFaceFinalOldCount`, `m_rcFinalOldFace` +5 | `memset`, `sdic_fd_find_run_FR`, `sdic_fd_final` | `SDIC_FaceDetection_FR` |
| `80378934` | `SDIC_FaceDetection_FR` | 676 | Dati: `m_nFaceFinalCount`, `m_nRotationMode`, `m_nPyramidMode` | `sdic_fd_find_FR`, `sdic_fd_where_FD`, `PoolAllocEx`, `sdic_Rotate`, `memcpy` +3 | — |
| `80378bd8` | `sdic_fd_find_run` | 1944 | Dati: `m_bFDRegionMode`, `m_nFaceCandidateCount`, `find_run_size_bin` +9 | `PoolAllocEx`, `memcpy`, `memset`, `sdic_image2LBP8_1`, `sdic_fd_scan_frontal` +7 | `sdic_fd_find` |
| `80379370` | `sdic_fd_find` | 548 | Dati: `m_nFaceFinalCount`, `m_nFaceFinalOldCount`, `m_rcFinalOldFace` +5 | `memset`, `sdic_fd_find_run`, `sdic_fd_final` | `SDIC_FaceDetection_Gyro`, `SDIC_FaceDetection` |
| `80379594` | `SDIC_FaceDetection_Gyro` | 504 |  | `PoolAllocEx`, `sdic_Rotate`, `memcpy`, `sdic_fd_find`, `sdic_fd_where_FD` +3 | — |
| `8037978c` | `SDIC_FaceDetection` | 744 | Dati: `m_nFaceFinalCount`, `m_nRotationMode`, `m_nPyramidMode` +1 | `sdic_fd_find`, `sdic_fd_where_FD`, `sdic_fd_init`, `PoolAllocEx`, `sdic_Rotate` +5 | `FaceDetection`, `FaceDetection_Capture` |
| `80379a74` | `fd_intersectionrate` | 268 |  | `sdic_fd_isintersection` | — |
| `80379b80` | `sdic_fd_scan_frontal_tracking` | 684 | Dati: `m_nFrontalLBPFeatureY0`, `m_nFrontalLBPFeatureX0`, `m_nFrontalLBPAlpha` | `PoolAllocEx`, `sdic_fd_enroll`, `PoolFreeEx` | `sdic_fd_tracking_hist_3Angle`, `sdic_fd_tracking_hist` |
| `80379e2c` | `sdic_fd_tracking_hist_3Angle` | 3600 | Dati: `m_nFaceFinalCount`, `m_rcFinalFace`, `m_bFDRegionMode` +9 | `PoolAllocEx`, `sdic_Position_Org2L`, `memset`, `PoolFreeEx`, `sdic_InvRotate` +8 | `SDIC_FaceTrackingEyeDetection_3Angle`, `SDIC_FaceTracking_3Angle` |
| `8037ac3c` | `SDIC_FaceTrackingEyeDetection_3Angle` | 644 | Testi: `Before SDIC_EyeDetection_Left_eye: %d %d %d %d`, `After SDIC_EyeDetection_Left_eye: %d %d %d %d` | `PoolAllocEx`, `sdic_Rotate`, `sdic_fd_tracking_hist_3Angle`, `sdic_fd_where_IMAGE_FT`, `Printf_B` +2 | — |
| `8037aec0` | `SDIC_FaceTracking_3Angle` | 448 |  | `PoolAllocEx`, `sdic_Rotate`, `sdic_fd_tracking_hist_3Angle`, `sdic_fd_where_IMAGE_FT`, `PoolFreeEx` | — |
| `8037b080` | `sdic_fd_tracking_hist` | 3872 | Dati: `m_rcFinalFace`, `m_bFDRegionMode`, `m_rcFace` +5 | `PoolAllocEx`, `memset`, `sdic_Region`, `PoolFreeEx`, `sdic_InvRotate` +9 | `SDIC_FaceTracking` |
| `8037bfa0` | `SDIC_FaceTracking` | 372 |  | `sdic_fd_tracking_hist`, `sdic_fd_where_FT`, `PoolFreeEx`, `PoolAllocEx`, `sdic_Rotate` +3 | `FaceDetection` |

## Tra Hce/ExModule/Face/FR/FaceDetection.c e Hce/ExModule/Face/FR/ImageProcess.c

16 funzioni, da `8037c114` a `8037d1c4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8037c114` | `sdic_fd_tracking_ismove` | 8 | Restituisce sempre 1 | — | — |
| `8037c11c` | `sdic_fd_verification_tracking` | 436 | Dati: `m_nFrontalLBPAlpha` | `sdic_fd_enroll` | — |
| `8037c2d0` | `sdic_GetMinDist` | 16 | Dati: `m_nMinDistance` | — | — |
| `8037c2e0` | `sdic_fd_stable` | 232 |  | — | — |
| `8037c3c8` | `sdic_fd_stable_oldver` | 248 |  | — | — |
| `8037c4c0` | `sdic_fd_distance` | 248 |  | — | — |
| `8037c5b8` | `SDIC_error_init` | 16 | Dati: `m_nRotationMode` | — | `FaceDetection_Capture` |
| `8037c5c8` | `sdic_Resize_BI` | 532 |  | — | `sdic_fd_find_run_FR`, `sdic_fd_find_run`, `sdic_ed_find` |
| `8037c7dc` | `sdic_Resize_NN` | 148 |  | — | `sdic_fd_find_run_IMAGE_Fast`, `sdic_fd_find_run_3Angle`, `sdic_fd_find_run_IMAGE`, `sdic_fd_find_run_FR`, `sdic_fd_find_run` +2 |
| `8037c870` | `sdic_Resize_Image2LBP` | 568 |  | `malloc`, `memset` | — |
| `8037caa8` | `sdic_image2LBP8_1` | 328 |  | — | `sdic_fd_find_run_IMAGE_Fast`, `sdic_fd_find_run_3Angle`, `sdic_fd_find_run_IMAGE`, `sdic_fd_find_run_FR`, `sdic_fd_find_run` +2 |
| `8037cbf0` | `sdic_image2LBP8_1_FR` | 368 |  | `memset` | — |
| `8037cd60` | `sdic_image2LBP8_2_FR` | 388 |  | `memset` | — |
| `8037cee4` | `sdic_image2MCT9_1` | 500 |  | — | `sdic_ed_find` |
| `8037d0d8` | `sdic_Region` | 236 |  | `memcpy` | `sdic_fd_find_run_IMAGE_Fast`, `sdic_fd_find_run_3Angle`, `sdic_fd_find_run_IMAGE`, `sdic_fd_find_run_FR`, `sdic_fd_find_run` +3 |
| `8037d1c4` | `sdic_FlipX` | 260 |  | `PoolAllocEx`, `memcpy`, `PoolFreeEx` | `sdic_ed_find`, `sdic_classifyBlink` |

## Hce/ExModule/Face/FR/ImageProcess.c

1 funzioni, da `8037d2c8` a `8037d2c8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8037d2c8` | `sdic_he_small` | 348 |  | `PoolAllocEx`, `memset`, `PoolFreeEx` | `sdic_classifyBlink`, `sdic_smile` |

## Tra Hce/ExModule/Face/FR/ImageProcess.c e Hce/ExModule/Face/FR/EyeDetection.c

20 funzioni, da `8037d424` a `8037f4d8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8037d424` | `sdic_he` | 292 |  | `memset`, `memcpy` | — |
| `8037d548` | `sdic_Rotate` | 1848 |  | `__floatsidf`, `__muldf3`, `cos`, `__fixdfsi`, `sin` | `SDIC_FaceEyeDetection_IMAGE_Fast`, `SDIC_FaceEyeDetection_3Angle`, `SDIC_FaceDetection_3Angle`, `SDIC_FaceEyeDetection_IMAGE`, `SDIC_FaceDetection_IMAGE` +6 |
| `8037dc80` | `sdic_InvRotate` | 484 |  | `__floatsidf`, `__muldf3`, `cos`, `sin`, `__subdf3` +2 | `sdic_fd_find_run_IMAGE_Fast`, `sdic_fd_find_run_3Angle`, `sdic_fd_find_run_IMAGE`, `sdic_fd_find_run_FR`, `sdic_fd_find_run` +2 |
| `8037de64` | `sdic_Rotate_Rect` | 484 |  | `__floatsidf`, `__muldf3`, `cos`, `sin`, `__subdf3` +2 | — |
| `8037e048` | `sdic_Rotation_L` | 92 |  | — | `SDIC_FaceEyeDetection_IMAGE_Fast`, `SDIC_FaceEyeDetection_IMAGE`, `SDIC_FaceDetection_IMAGE`, `SDIC_FaceDetection_FR`, `SDIC_FaceDetection_Gyro` +2 |
| `8037e0a4` | `sdic_Rotation_R` | 92 |  | — | `SDIC_FaceEyeDetection_IMAGE_Fast`, `SDIC_FaceEyeDetection_IMAGE`, `SDIC_FaceDetection_IMAGE`, `SDIC_FaceDetection_FR`, `SDIC_FaceDetection_Gyro` +2 |
| `8037e100` | `sdic_Position_L2Org` | 48 |  | — | `sdic_fd_find_run_IMAGE_Fast`, `sdic_fd_find_run_3Angle`, `sdic_fd_find_run_IMAGE`, `sdic_fd_find_run_FR`, `sdic_fd_find_run` +4 |
| `8037e130` | `sdic_Position_R2Org` | 48 |  | — | `sdic_fd_find_run_IMAGE_Fast`, `sdic_fd_find_run_3Angle`, `sdic_fd_find_run_IMAGE`, `sdic_fd_find_run_FR`, `sdic_fd_find_run` +4 |
| `8037e160` | `sdic_Position_L2Org2` | 48 |  | — | `SDIC_SetEyeToRot` |
| `8037e190` | `sdic_Position_R2Org2` | 48 |  | — | `SDIC_SetEyeToRot` |
| `8037e1c0` | `sdic_Position_Org2Angle` | 472 |  | `__floatsidf`, `__muldf3`, `cos`, `sin`, `__adddf3` +2 | `sdic_fd_tracking_hist` |
| `8037e398` | `sdic_Position_Org2L` | 484 |  | `__floatsidf`, `__muldf3`, `cos`, `sin`, `__subdf3` +2 | `sdic_fd_tracking_hist_3Angle`, `sdic_fd_tracking_hist`, `SDIC_SetEyeToRot`, `SDIC_EyeDetection`, `SDIC_EyeDetection_IMAGE` |
| `8037e57c` | `sdic_Position_Org2R` | 484 |  | `__floatsidf`, `__muldf3`, `cos`, `sin`, `__adddf3` +2 | `sdic_fd_tracking_hist_3Angle`, `sdic_fd_tracking_hist`, `SDIC_SetEyeToRot`, `SDIC_EyeDetection`, `SDIC_EyeDetection_IMAGE` |
| `8037e760` | `SDIC_SetEyeToRot` | 892 |  | `sdic_Position_Org2R`, `sdic_Position_R2Org2`, `sdic_Position_L2Org2`, `sdic_Position_Org2L` | `SDIC_BlinkDetection`, `SDIC_SmileDetection` |
| `8037eadc` | `sdic_ed_whereBox` | 164 | Dati: `m_ed_rcEyeCandidateLeft`, `m_ed_rcLeft`, `m_ed_rcRight` +1 | — | `SDIC_EyeDetection`, `SDIC_EyeDetection_IMAGE` |
| `8037eb80` | `SDIC_FaceAngle` | 392 |  | `__floatsidf`, `__subdf3`, `__divdf3`, `atan`, `__muldf3` +2 | — |
| `8037ed08` | `sdic_ed_localizeLeft` | 916 | Dati: `m_nEyeClassLeft`, `m_nEyeLeftTotal`, `m_nEyePositionLeft_Bottom` +5 | `__floatsidf`, `__divdf3`, `__adddf3`, `__fixdfsi` | `sdic_ed_find` |
| `8037f09c` | `sdic_ed_localizeRight` | 916 | Dati: `m_nEyeClassRight`, `m_nEyeRightTotal`, `m_nEyePositionRight_Bottom` +5 | `__floatsidf`, `__divdf3`, `__adddf3`, `__fixdfsi` | `sdic_ed_find` |
| `8037f430` | `sdic_ed_where` | 168 | Dati: `m_ed_rcLeft`, `m_ed_rcEyeCandidateLeft`, `m_ed_rcRight` +1 | — | — |
| `8037f4d8` | `sdic_ed_isintersection` | 176 |  | — | `sdic_ed_enrollRight`, `sdic_ed_enrollLeft` |

## Hce/ExModule/Face/FR/EyeDetection.c

4 funzioni, da `8037f588` a `80380bfc`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8037f588` | `sdic_ed_enrollRight` | 2524 | Dati: `m_nEyeRightCandidateCount`, `m_bEyeRightCandidateValid`, `m_ed_rcRightCandidate` +10 | `sdic_ed_isintersection`, `PoolAllocEx`, `memcpy`, `PoolFreeEx` | `sdic_ed_scan` |
| `8037ff64` | `sdic_ed_enrollLeft` | 2532 | Dati: `m_nEyeLeftCandidateCount`, `m_bEyeLeftCandidateValid`, `m_ed_rcLeftCandidate` +9 | `sdic_ed_isintersection`, `PoolAllocEx`, `memcpy`, `PoolFreeEx` | `sdic_ed_scan` |
| `80380948` | `sdic_ed_scan` | 692 | Dati: `m_nEyeMCTFeatureY`, `m_nEyeMCTFeatureX`, `m_nEDMCTAlpha` | `PoolAllocEx`, `PoolFreeEx`, `sdic_ed_enrollRight`, `sdic_ed_enrollLeft` | `sdic_ed_find` |
| `80380bfc` | `sdic_ed_find` | 3428 | Dati: `m_nEyeRightCandidateIntersectionCount`, `m_ed_rcRight`, `m_ed_rcLeft` +25 | `__floatsidf`, `__muldf3`, `__adddf3`, `__fixdfsi`, `PoolAllocEx` +10 | `SDIC_EyeDetection`, `SDIC_EyeDetection_IMAGE` |

## Tra Hce/ExModule/Face/FR/EyeDetection.c e Hce/ExModule/Face/FR/BlinkDetection.c

5 funzioni, da `80381960` a `803830f0`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80381960` | `SDIC_EyeDetection` | 1700 |  | `sdic_ed_find`, `sdic_Position_Org2R`, `sdic_ed_whereBox`, `sdic_Position_Org2L`, `sdic_Position_L2Org` +1 | `SDIC_EyeDetection2`, `FaceDetection_Capture`, `FD_Task` |
| `80382004` | `SDIC_EyeDetection2` | 412 |  | `__floatsidf`, `__muldf3`, `__fixdfsi`, `SDIC_EyeDetection` | — |
| `803821a0` | `SDIC_EyeDetection_IMAGE` | 1660 |  | `sdic_ed_find`, `sdic_ed_whereBox`, `sdic_Position_Org2L`, `sdic_Position_Org2R`, `sdic_Position_L2Org` +1 | `SDIC_FaceEyeDetection_IMAGE_Fast`, `SDIC_FaceEyeDetection_3Angle`, `SDIC_FaceEyeDetection_IMAGE`, `SDIC_FaceTrackingEyeDetection_3Angle` |
| `8038281c` | `sdic_affine_trans_left_eye` | 2260 |  | `__floatsidf`, `__muldf3`, `__divdf3`, `__ltdf2`, `__subdf3` +4 | `sdic_classifyBlink` |
| `803830f0` | `sdic_nn_eye_left_fixed` | 1328 | Dati: `nn_eye_left_header`, `nn_eye_left_w1_data_int`, `nn_eye_left_w2_data_int` +2 | `PoolAllocEx`, `memcpy`, `memset`, `__floatsidf`, `__divdf3` +5 | `sdic_classifyBlink` |

## Hce/ExModule/Face/FR/BlinkDetection.c

1 funzioni, da `80383620` a `80383620`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80383620` | `sdic_classifyBlink` | 580 |  | `PoolAllocEx`, `sdic_FlipX`, `sdic_affine_trans_left_eye`, `sdic_he_small`, `sdic_nn_eye_left_fixed` +1 | `SDIC_BlinkDetection` |

## Tra Hce/ExModule/Face/FR/BlinkDetection.c e Hce/ExModule/Face/FR/SmileRecognition.c

4 funzioni, da `80383864` a `803843a8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80383864` | `SDIC_BlinkDetection` | 464 |  | `SDIC_SetEyeToRot`, `sdic_classifyBlink` | `FaceDetection_Capture`, `FD_Task` |
| `80383a34` | `SDIC_SmileDetectionInit` | 48 | Breve; unica chiamata a `memset`. Dati: `m_bSmileSequence`, `m_smile_sequence_cnt` | `memset` | `FaceDetection` |
| `80383a64` | `sdic_affine_trans_fr_with_mask` | 2372 | Dati: `m_nFEMask` | `memset`, `__floatsidf`, `__muldf3`, `__divdf3`, `__ltdf2` +5 | `sdic_smile` |
| `803843a8` | `sdic_fe_is_smile_fixed` | 1316 | Dati: `neuralNetworkHeader`, `w1_data_int`, `w2_data_int` +1 | `PoolAllocEx`, `memcpy`, `memset`, `__floatsidf`, `__muldf3` +5 | `sdic_smile` |

## Hce/ExModule/Face/FR/SmileRecognition.c

1 funzioni, da `803848cc` a `803848cc`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `803848cc` | `sdic_smile` | 240 |  | `PoolAllocEx`, `memset`, `sdic_affine_trans_fr_with_mask`, `sdic_he_small`, `sdic_fe_is_smile_fixed` +1 | `SDIC_SmileDetection` |
