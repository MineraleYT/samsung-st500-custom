# Volti: funzioni, parte 2 di 4

[Inizio](../README.md) · [Volti](README.md) · [precedente](funzioni-01.md) · [successiva](funzioni-03.md)

## Motore di riconoscimento volti (Ola, FR\_Engine)

400 funzioni, da `803849bc` a `8045ba6c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `803849bc` | `SDIC_SmileDetection` | 664 | Dati: `m_smile_sequence_cnt`, `m_bSmileSequence` | `SDIC_SetEyeToRot`, `sdic_smile`, `__floatsidf`, `__divdf3`, `__muldf3` +1 | `FD_Task` |
| `8043fe2c` | `FR_Engine_GetVersion` | 44 | Breve; unica chiamata a `Ola_DscRecogApp_GetVersion` | `Ola_DscRecogApp_GetVersion` | — |
| `8043fe58` | `FR_Engine_GetMinHeapSize` | 8 |  | — | — |
| `8043fe60` | `FR_Engine_Create` | 688 | Testi: `Ola_Engine_Created with managed mem size %d, at …`, `Ola_DscRecogApp_Create returned %d`, `FR_Engine_Create is returning (freng=%x, dapp=%x…` | `Ola_Engine_Create`, `Ola_Log_WriteInt3`, `Ola_DscRecogApp_Create`, `Ola_Log_WriteInt1`, `Ola_Engine_Calloc` +5 | `FR_Init` |
| `80440110` | `FR_Engine_Destroy` | 328 | Testi: `FR_Engine_Destroy is called (freng=%x, dsc=%x, e…`, `FR_Engine_Destroy: waiting for at least one lock…`, `OlaEngine destroyed.` +1 | `Ola_Log_WriteInt3`, `Ola_Log_WriteStr`, `FR_Device_Sleep`, `Ola_Engine_Free`, `Ola_Engine_Destroy` +1 | `FR_UnInit` |
| `80440258` | `FR_Engine_Init` | 80 | Testi: `FR_Engine_Init with %x` | `Ola_Log_WriteInt1`, `Ola_DscRecogApp_Init` | — |
| `804402a8` | `FR_Engine_SetParam` | 8 | Restituisce sempre -2 | — | `FR_test_main` |
| `804402b0` | `FR_Engine_CheckDbOffline` | 208 | Testi: `FR_Engine_CheckDbOffline is called with %s`, `FR_Engine_CheckDbOffline: open %s at %d` | `Ola_Log_WriteInt1`, `Ola_DscRecogApp_GetTotalFacesPosition`, `Ola_Log_WriteInt2`, `FR_Device_FileOpenReadOnly`, `FR_Device_FileSeekTo` +2 | — |
| `80440380` | `FR_Engine_AdjustShowRect` | 88 |  | — | `FR_Engine_ProcessPreviewDetection`, `FR_Engine_PreprocessRegistration`, `FR_Engine_PreprocessImage`, `FR_Engine_GetPersonList` |
| `804403d8` | `FR_Engine_ProcessPreviewDetection` | 768 |  | `FR_Engine_AdjustShowRect`, `Ola_FaceDetector_SetParam`, `Ola_DscRecogApp_ProcessPreviewDetection` | `FR_Execution` |
| `804406d8` | `FR_Engine_ProcessPreviewRecognition` | 168 |  | `Ola_DscRecogApp_ProcessPreviewRecogniti…` | `FR_Task` |
| `80440780` | `FR_Engine_PublishPreviewResult` | 288 | Testi: `Publish %d faces -----------`, `Publish %d, (x=%d, y=%d), id=%d, score=%d`, `Main face index = %d, center=%d` | `Ola_DscRecogApp_PublishPreviewResult`, `Ola_Log_WriteInt1`, `Ola_Log_WriteInt5`, `Ola_Log_WriteInt2` | `FR_Task` |
| `804408a0` | `FR_Engine_RegisterPreview` | 8 | Breve; unica chiamata a `Ola_DscRecogApp_RegisterPreview` | `Ola_DscRecogApp_RegisterPreview` | — |
| `804408a8` | `FR_Engine_RegisterPreviewSpecial` | 24 |  | — | — |
| `804408c0` | `FR_Engine_PreprocessRegistration` | 420 | Testi: `FR_Engine_PreprocessRegistration is called, w=%d…` | `FR_Device_Sleep`, `Ola_Log_WriteInt3`, `Ola_DscRecogApp_PreprocessRegistration`, `FR_Engine_AdjustShowRect`, `Ola_DscRecogApp_ClearDetectedFaces` | `FR_Playback_Detect`, `FR_FDpreprocessRegister`, `FR_Process_Detect` |
| `80440a64` | `FR_Engine_ProcessAutoRegistration` | 192 | Testi: `FR_Engine_ProcessAutoRegistration is called, fol…`, `# faces after Ola_DscRecogApp_ProcessAutoRegistr…` | `Ola_Log_WriteInt2`, `FR_Device_Sleep`, `Ola_DscRecogApp_ProcessAutoRegistration`, `Ola_Log_WriteInt1` | `FR_Process_Register` |
| `80440b24` | `FR_Engine_ProcessManualRegistration` | 344 | Testi: `FR_Engine_ProcessManualRegistration is called, p…`, `FR_Engine_ProcessManualRegistration w/ image : w…`, `FR_Engine_ProcessManualRegistration w/ photo_inf…` | `Ola_Log_WriteInt2`, `FR_Device_Sleep`, `Ola_DscRecogApp_ProcessManualRegistrati…` | `FR_Playback_Register`, `FR_FDpostprocessRegister`, `FR_Preview_Manual_Register` |
| `80440c7c` | `FR_Engine_PreprocessCapture` | 56 |  | `Ola_DscRecogApp_PreprocessCapture` | — |
| `80440cb4` | `FR_Engine_ProcessCapture` | 48 | Breve; unica chiamata a `Ola_DscRecogApp_ProcessCapture` | `Ola_DscRecogApp_ProcessCapture` | — |
| `80440ce4` | `FR_Engine_PreprocessImage` | 228 |  | `Ola_DscRecogApp_PreprocessImage`, `FR_Engine_AdjustShowRect` | — |
| `80440dc8` | `FR_Engine_ProcessImage` | 48 | Breve; unica chiamata a `Ola_DscRecogApp_ProcessImage` | `Ola_DscRecogApp_ProcessImage` | — |
| `80440df8` | `FR_Engine_GetNumManualEntry` | 52 | Testi: `FR_Engine_GetNumManualEntry is called with freng…` | `Ola_Log_WriteInt1`, `Ola_DscRecogApp_GetNumManualEntry` | — |
| `80440e2c` | `FR_Engine_GetManualEntry` | 172 | Testi: `FR_Engine_GetManualEntry is called with freng=%x…` | `Ola_Log_WriteInt1`, `Ola_DscRecogApp_GetManualEntry` | `FR_GetSpecialPersonList` |
| `80440ed8` | `FR_Engine_ModifyManualEntry` | 352 | Testi: `FR_Engine_ModifyManualEntry is called with eng=%…` | `Ola_Log_WriteInt4`, `Ola_DscRecogApp_ModifyManualEntry`, `Ola_DscRecogApp_RollbackPreviewDb` | `FR_Modify_Priority`, `FR_Modify_Prioirty_Ok`, `FR_Modify_Prioirty_Cancel`, `FR_Preview_Manual_Reginit` |
| `80441038` | `FR_Engine_RemoveManualEntry` | 48 |  | `Ola_DscRecogApp_ModifyManualEntry` | `FR_Delete_SpecialFace` |
| `80441068` | `FR_Engine_GetPersonList` | 316 | Testi: `FR_Engine_GetPersonList: Playback lock..` | `Ola_Log_WriteStr`, `FR_Device_Sleep`, `Ola_DscRecogApp_GetPersonList`, `FR_Engine_AdjustShowRect` | `FR_GetPersonList` |
| `804411a4` | `FR_Engine_GetPhotosOfPerson` | 240 |  | `Ola_Engine_Malloc`, `Ola_DscRecogApp_GetPhotosOfPerson`, `Ola_Engine_Free` | `FR_GetPhotoList` |
| `80441294` | `FR_Engine_RemovePhoto` | 48 | Breve; unica chiamata a `Ola_DscRecogApp_RemovePhoto` | `Ola_DscRecogApp_RemovePhoto` | `FR_DeletePhoto` |
| `804412c4` | `FR_Engine_GetPersonIndex` | 48 | Breve; unica chiamata a `Ola_DscRecogApp_GetPersonIndex` | `Ola_DscRecogApp_GetPersonIndex` | `FR_GetPersonIndexOfPhoto` |
| `804412f4` | `FR_Engine_GetBrowsingIndex` | 48 | Breve; unica chiamata a `Ola_DscRecogApp_GetBrowsingIndex` | `Ola_DscRecogApp_GetBrowsingIndex` | `FR_GetImageIndexOfPhoto` |
| `80441324` | `FR_Engine_GetBrowsingPhoto` | 60 |  | `Ola_DscRecogApp_GetBrowsingPhoto` | `FR_GetPhotoOfImageIndex` |
| `80441360` | `FR_Engine_GetNumBrowsingPhotos` | 8 | Breve; unica chiamata a `Ola_DscRecogApp_GetNumBrowsingPhotos` | `Ola_DscRecogApp_GetNumBrowsingPhotos` | `FR_GetNumPhotos` |
| `80441368` | `FR_Engine_GetTotalPhotos` | 8 | Breve; unica chiamata a `Ola_DscRecogApp_GetTotalPhotos` | `Ola_DscRecogApp_GetTotalPhotos` | `FR_GetNumPhotos` |
| `80441370` | `FR_Engine_GetBrowsingIndexOfPerson` | 8 | Breve; unica chiamata a `Ola_DscRecogApp_GetBrowsingIndexOfPerson` | `Ola_DscRecogApp_GetBrowsingIndexOfPerson` | `FR_GetImageIndexOfPerson` |
| `80441378` | `FR_Engine_GetPersonOfBrowsingIndex` | 8 | Breve; unica chiamata a `Ola_DscRecogApp_GetPersonOfBrowsingIndex` | `Ola_DscRecogApp_GetPersonOfBrowsingIndex` | `FR_GetPersonIndexOfImageIndex` |
| `80441380` | `FR_Engine_GetFrDbClusterId` | 8 | Restituisce sempre 0 | — | — |
| `80441388` | `FR_Engine_MakeFacenail` | 372 |  | `Ola_Bitmap_Crop` | `FR_GetPersonList` |
| `804414fc` | `FR_Engine_SyncDb` | 756 | Testi: `FR_Engine_SyncDb: Playback lock..`, `Ola_DscRecogApp_SyncFrDbStart returned %d`, `FR_Engine_SyncDb: Processing folder %d` +4 | `Ola_Log_WriteStr`, `FR_Device_Sleep`, `Ola_Engine_Calloc`, `Ola_Engine_Malloc`, `Ola_DscRecogApp_SyncFrDbStart` +5 | `FR_SyncDB` |
| `804417f0` | `FR_Engine_DrawDebugInfo` | 8 | Vuota: non fa nulla | — | — |
| `804417f8` | `FE_Engine_GetVersion` | 12 |  | — | — |
| `80441804` | `FE_Engine_GetMinHeapSize` | 8 |  | — | `FE_Engine_Create` |
| `8044180c` | `FE_Engine_Create` | 332 | Testi: `Ola_Engine_Created with managed mem size %d, at …`, `Ola_FaceFilterEngine_Create returned %d` | `FE_Engine_GetMinHeapSize`, `Ola_Engine_Create`, `Ola_Log_WriteInt3`, `Ola_FaceFilterEngine_Create`, `Ola_Engine_Destroy` +2 | `FE_Init` |
| `80441958` | `FE_Engine_Destroy` | 140 | Testi: `OlaEngine destroyed.`, `OlaFaceFilterEngine destroyed.` | `Ola_Engine_Free`, `Ola_Engine_Destroy`, `Ola_Log_WriteStr`, `Ola_FaceFilterEngine_Destroy` | `FE_Destroy` |
| `804419e4` | `FE_Engine_SetParam` | 456 |  | `Ola_FaceFilterEngine_SetParam`, `Ola_FaceFilterEngine_SetFilter` | `FE_SetParam` |
| `80441bac` | `FE_Engine_DetectFacesPreview` | 752 | Testi: `FE_Engine_DetectFacesPreview: width=%d, height=%…` | `Ola_Log_WriteInt3`, `Ola_Engine_GetInstance`, `Ola_FaceDetector_SetParam`, `Ola_FaceDetector_ProcessPreview` | `FE_PreviewDetect` |
| `80441e9c` | `FE_Engine_DetectFacesImage` | 740 | Testi: `FE_Engine_DetectFacesImage: width=%d, height=%d,…` | `Ola_Log_WriteInt4`, `Ola_Engine_GetInstance`, `Ola_FaceDetector_SetParam`, `Ola_FaceDetector_ProcessImage` | `FE_PlaybackDetect` |
| `80442180` | `FE_Engine_ApplyEffector` | 540 | Testi: `FE_Engine_ApplyEffector: width=%d, height=%d, da…`, `Apply to face at %d` | `Ola_Log_WriteInt4`, `Ola_Log_WriteInt1`, `Ola_FaceFilterEngine_ApplyFilterAtRect`, `Ola_Log_WriteStr`, `memcpy` | `FE_Execution` |
| `8044239c` | `rotation_degree` | 132 |  | `Ola_Math_SinS`, `Ola_Math_CosS` | `FaceFeatureDetector_FindFeature` |
| `80442420` | `vinv_copy_mat_uc` | 96 |  | — | `OlaFFD_Proc_1Face` |
| `80442480` | `strength2Pnts_i` | 100 |  | — | `OlaFFD_Proc_1Face` |
| `804424e4` | `warpPointBy2Points` | 304 |  | — | `OlaFFD_Proc_1Face` |
| `80442614` | `warpImageBy2Points_uc` | 680 |  | — | `warpImageBy2Points_uc_scale` |
| `804428bc` | `warpImageBy2Points_uc_scale` | 368 |  | `warpImageBy2Points_uc` | `OlaFFD_Proc_1Face` |
| `80442a2c` | `free_data` | 132 |  | `free_uc_matrix`, `free_int_matrix_start_index`, `free_uc_matrix_D3`, `Ola_Engine_Free` | `malloc_data`, `OlaFFD_Close_FromHeader_iS10` |
| `80442ab0` | `malloc_data` | 260 |  | `free_data`, `Ola_Engine_Malloc`, `uc_matrix_D3`, `int_matrix_start_index`, `uc_matrix` | `OlaFFD_SetROI`, `OlaFFD_Init_FromHeader_iS10` |
| `80442bb4` | `make_integralimage_yj` | 192 |  | — | `make_MB_ULBP` |
| `80442c74` | `make_imgB` | 588 |  | — | `make_MB_ULBP` |
| `80442ec0` | `make_imgB2mbLBP_sub` | 448 |  | — | `make_MB_ULBP` |
| `80443080` | `make_MB_ULBP` | 504 |  | `make_integralimage_yj`, `make_imgB2mbLBP_sub`, `make_imgB` | `OlaFFD_Proc_1Face` |
| `80443278` | `make_integralimage_0padding_yj` | 232 |  | — | — |
| `80443360` | `make_imgB2mbLBP` | 360 |  | — | — |
| `804434c8` | `ffd_update_clidx` | 56 |  | — | `ffd_decide_cluster` |
| `80443500` | `ffd_decide_cluster` | 428 |  | `ffd_update_clidx` | `ffd_integrate_iS10` |
| `804436ac` | `ffd_integrate_iS10` | 712 |  | `int_vector_start_index`, `ffd_decide_cluster`, `free_int_vector_start_index` | `OlaFFD_decide_ffornot_full_MB_ULBP_iS10` |
| `80443974` | `bound_chck_fd` | 152 |  | — | `OlaFFD_Proc_1Face` |
| `80443a0c` | `get_mb_max_len` | 52 |  | — | `OlaFFD_Init_FromHeader_iS10` |
| `80443a40` | `get_mb_min_len` | 56 |  | — | `OlaFFD_Init_FromHeader_iS10` |
| `80443a78` | `trans_global_idx` | 36 |  | — | `OlaFFD_SetROI` |
| `80443a9c` | `OlaFFD_SetROI` | 956 |  | `malloc_data`, `trans_global_idx` | `OlaFFD_Init_FromHeader_iS10`, `OlaFFD_Proc_1Face` |
| `80443e58` | `OlaFFD_Close_FromHeader_iS10` | 240 |  | `Ola_Engine_Free`, `free_data` | `FaceFeatureDetector_Destroy` |
| `80443f48` | `ffd_load_OlaAdaStrong_FromHeader_iS10` | 168 |  | `Ola_Engine_Malloc` | `OlaFFD_Init_FromHeader_iS10` |
| `80443ff0` | `OlaFFD_Init_FromHeader_iS10` | 1876 | Dati: `AdaStrong_ffd0_cas0_nweak`, `AdaStrong_ffd0_cas0_LUT`, `AdaStrong_ffd0_cas0_FEAT` +25 | `Ola_Engine_Malloc`, `ffd_load_OlaAdaStrong_FromHeader_iS10`, `get_mb_max_len`, `get_mb_min_len`, `OlaFFD_SetROI` +1 | `FaceFeatureDetector_Create` |
| `80444744` | `cal_tothypoth_MB_ULBP_su_iS10` | 140 |  | — | `OlaFFD_decide_ffornot_full_MB_ULBP_iS10` |
| `804447d0` | `OlaFFD_decide_ffornot_full_MB_ULBP_iS10` | 724 |  | `Ola_Engine_Malloc`, `cal_tothypoth_MB_ULBP_su_iS10`, `Ola_Engine_Free`, `ffd_integrate_iS10` | `OlaFFD_Proc_1Face` |
| `80444aa4` | `OlaFFD_Proc_1Face` | 1148 |  | `strength2Pnts_i`, `bound_chck_fd`, `OlaFFD_SetROI`, `warpImageBy2Points_uc_scale`, `make_MB_ULBP` +4 | `OlaED_Proc`, `FaceFeatureDetector_FindFeature` |
| `80444f20` | `OlaED_Proc` | 216 |  | `OlaFFD_Proc_1Face` | — |
| `80444ff8` | `FaceFeatureDetector_Create` | 192 |  | `Ola_Engine_IsUidRegistered`, `Ola_Engine_IsUidCreated`, `Ola_Engine_GetInstance`, `OlaFFD_Init_FromHeader_iS10`, `Ola_Engine_RegisterInstance` | via puntatore: `Ola_Engine_RegisterApp` |
| `804450b8` | `FaceFeatureDetector_Init` | 8 | Restituisce sempre 0 | — | — |
| `804450c0` | `FaceFeatureDetector_SetFindPoints` | 12 |  | — | `EyeDetector_FindEyes` |
| `804450cc` | `FaceFeatureDetector_SetBitFindPoints` | 28 |  | — | `EyeDetector_FindEyes` |
| `804450e8` | `FaceFeatureDetector_FindFeature` | 312 |  | `OlaFFD_Proc_1Face`, `rotation_degree` | `EyeDetector_FindEyes` |
| `80445220` | `FaceFeatureDetector_GetNCand` | 20 |  | — | — |
| `80445234` | `FaceFeatureDetector_GetResult` | 64 |  | — | `EyeDetector_FindEyes` |
| `80445274` | `FaceFeatureDetector_Destroy` | 116 |  | `Ola_Engine_IsUidCreated`, `OlaFFD_Close_FromHeader_iS10`, `Ola_Engine_UnregisterInstance` | via puntatore: `Ola_Engine_RegisterApp` |
| `804452e8` | `EyeDetector_Create` | 224 |  | `Ola_Engine_IsUidRegistered`, `Ola_Engine_IsUidCreated`, `Ola_Engine_Malloc`, `Ola_Engine_GetInstance`, `Ola_Engine_RegisterInstance` | via puntatore: `Ola_Engine_RegisterApp` |
| `804453c8` | `EyeDetector_Init` | 8 | Restituisce sempre 0 | — | — |
| `804453d0` | `EyeDetector_GetDefaultEyes` | 264 |  | `Ola_Rect_GetCenterPoint`, `Ola_Point_Rotate` | `Ola_FaceTracker_DetectEye`, `Ola_FaceDetector_ProcessImage` |
| `804454d8` | `EyeDetector_GetResult` | 76 |  | — | `Ola_FaceTracker_DetectEye`, `Ola_FaceDetector_ReprocessFace`, `Ola_FaceDetector_ProcessImage` |
| `80445524` | `EyeDetector_Destroy` | 136 |  | `Ola_Engine_IsUidCreated`, `Ola_Engine_FreeInstance`, `Ola_Engine_Free`, `Ola_Engine_UnregisterInstance` | via puntatore: `Ola_Engine_RegisterApp` |
| `804455ac` | `EyeDetector_FindEyes` | 172 |  | `FaceFeatureDetector_SetFindPoints`, `FaceFeatureDetector_SetBitFindPoints`, `FaceFeatureDetector_FindFeature`, `FaceFeatureDetector_GetResult` | `Ola_FaceTracker_DetectEye`, `Ola_FaceDetector_ReprocessFace`, `Ola_FaceDetector_ProcessImage` |
| `80445658` | `warpImageByAngle360` | 616 | Dati: `cos_shift8`, `sin_shift8` | — | `FaceTracker_BlockMatchWithAngle_noResize`, `FaceTracker_BlockMatchWithAngle` |
| `804458c0` | `FaceTracker_BlockMatch_ComputeThreshold` | 184 | Dati: `mask` | — | `Ola_FaceDetector_ProcessPreview` |
| `80445978` | `ComputeSAD` | 156 |  | — | `MotionEstES`, `MotionEstDSLoop` |
| `80445a14` | `ComputeSAD16x16` | 136 | Dati: `mask` | — | `MotionEstDS`, `MotionEstDSalpha` |
| `80445a9c` | `MotionEstDS` | 896 | Dati: `todoMapLD.5`, `LDSP.3`, `SDSP.4` | `ComputeSAD16x16` | `FaceTracker_BlockMatchWithAngle_noResize`, `FaceTracker_BlockMatch_noResize`, `FaceTracker_BlockMatch`, `FaceTracker_BlockMatchWithAngle` |
| `80445e1c` | `FaceTracker_BlockMatchWithAngle_noResize` | 392 | Dati: `todoMapLD.5` | `myNewImage`, `warpImageByAngle360`, `MotionEstDS`, `myDestroyImage` | — |
| `80445fa4` | `FaceTracker_BlockMatch_noResize` | 132 |  | `MotionEstDS` | — |
| `80446028` | `FaceTracker_BlockMatch` | 224 |  | `mySampleImage`, `MotionEstDS`, `myDestroyImage` | — |
| `80446108` | `FaceTracker_BlockMatchWithAngle` | 480 | Dati: `todoMapLD.5` | `mySampleImage`, `myNewImage`, `warpImageByAngle360`, `MotionEstDS`, `myDestroyImage` | — |
| `804462e8` | `MotionEstDSalpha` | 1272 | Dati: `todoMapLD.8`, `LDSP.6`, `SDSP.7` | `ComputeSAD16x16` | `FaceTracker_BlockMatch_noResize_2way` |
| `804467e0` | `FaceTracker_BlockMatch_noResize_2way` | 140 |  | `MotionEstDSalpha` | — |
| `8044686c` | `ComputeSSD16x16` | 132 | Dati: `mask` | — | `FaceTracker_BlockMatch_noResize_Thr` |
| `804468f0` | `FaceTracker_BlockMatch_noResize_Thr` | 1032 | Dati: `todoMapLD.11`, `LDSP.9`, `SDSP.10` | `ComputeSSD16x16` | `Ola_FaceDetector_ProcessPreview` |
| `80446cf8` | `MotionEstES` | 724 |  | `myNewImage`, `ComputeSAD`, `myDestroyImage` | — |
| `80446fcc` | `MotionEstDSLoop` | 1408 | Dati: `LDSP.0`, `todoMapLD.2`, `SDSP.1` | `ComputeSAD` | — |
| `8044754c` | `fd_where` | 172 |  | `memcpy` | `FaceDetector_GetResults` |
| `804475f8` | `fd_isintersection_tight` | 176 |  | — | `fd_enroll` |
| `804476a8` | `fd_isintersection` | 176 |  | — | `fd_enroll`, `fd_final` |
| `80447758` | `fd_enroll` | 824 |  | `fd_isintersection_tight`, `fd_isintersection` | `fd_verification_frontal`, `fd_scan_frontal` |
| `80447a90` | `fd_verification_frontal` | 448 | Dati: `m_nFrontalMCTAlpha` | `fd_enroll` | `fd_scan_frontal_new` |
| `80447c50` | `fd_scan_frontal_new` | 1060 | Dati: `m_nFrontalMCTFeatureY0`, `m_nFrontalMCTFeatureX0` | `fd_verification_frontal` | — |
| `80448074` | `fd_scan_frontal` | 1172 | Dati: `m_nFrontalMCTFeatureY0`, `m_nFrontalMCTFeatureX0` | `fd_enroll` | `fd_find`, `FaceDetector_StepFindFace_FD`, `FaceDetector_StepFindFace_PD` |
| `80448508` | `fd_find` | 608 | Dati: `P_SIZE4` | `Ola_Engine_Free`, `Ola_Engine_Malloc`, `memset`, `Resize_NN`, `image2MCT` +1 | `FaceDetector_FindFaces` |
| `80448768` | `fd_final` | 432 |  | `fd_isintersection` | — |
| `80448918` | `FaceDetector_SetupInfo` | 296 | Dati: `P_SIZE4`, `search_scale_presetPD_3step`, `search_angle_preview3` +4 | — | `Ola_FaceDetector_Init`, `Ola_FaceDetector_SetParam` |
| `80448a40` | `FaceDetector_Init` | 124 |  | `memset` | `FaceDetector_Create`, `Ola_FaceTracker_AddFullDetectionToPrevi…`, `Ola_FaceTracker_DoPreviewFullDetection`, `Ola_FaceDetector_ProcessPreview`, `Ola_FaceDetector_DoDetection` |
| `80448abc` | `FaceDetector_Create` | 132 | Dati: `m_nFrontalMCTThreshold` | `Ola_Engine_Malloc`, `Ola_Util_BzeroMp`, `FaceDetector_Init` | `Ola_FaceDetector_Create` |
| `80448b40` | `FaceDetector_Destroy` | 76 |  | `Ola_Engine_Free` | `Ola_FaceDetector_Destroy` |
| `80448b8c` | `FaceDetector_SetStrictFrontalThreshold` | 16 | Dati: `m_nFrontalMCTThreshold` | — | `Ola_FaceDetector_SetParam` |
| `80448b9c` | `FaceDetector_FindFaces` | 52 |  | `fd_find` | `Ola_FaceDetector_DoDetection` |
| `80448bd0` | `FaceDetector_GetResults` | 28 |  | `fd_where` | `Ola_FaceTracker_AddFullDetectionToPrevi…`, `Ola_FaceDetector_ProcessPreview`, `Ola_FaceDetector_DoDetection` |
| `80448bec` | `FaceDetector_StepFindFace_FD` | 972 | Dati: `m_nFrontalMCTThreshold_harder` | `Ola_ByteImage_RotateCropResize_NN`, `image2MCT`, `fd_scan_frontal`, `Ola_Rect_Rotate`, `Ola_Rect_Move` +3 | `Ola_FaceTracker_DoPreviewFullDetection` |
| `80448fb8` | `FaceDetector_StepFindFace_PD` | 892 | Dati: `m_nFrontalMCTThreshold_harder`, `m_nFrontalMCTThreshold` | `Ola_ByteImage_RotateCropResize_NN`, `image2MCT`, `fd_scan_frontal`, `Ola_Rect_Rotate`, `Ola_Rect_Move` +3 | `Ola_FaceDetector_ProcessPreview` |
| `80449334` | `Ola_FaceDetector_ClearDetectedFaces` | 12 |  | — | `Ola_DscRecogApp_ClearDetectedFaces` |
| `80449340` | `Ola_FaceDetector_InitPreviewDetector` | 72 |  | — | `Ola_FaceDetector_Create`, `Ola_DscRecogApp_InitPreview`, `Ola_DscRecogApp_PreprocessRegistration`, `Ola_DscRecogApp_PreprocessImage` |
| `80449388` | `Ola_FaceTracking_ShiftHistory` | 132 |  | — | `Ola_FaceDetector_ProcessPreview` |
| `8044940c` | `Ola_FaceTracker_IsOverlapped` | 240 |  | `Ola_Rect_Intersects`, `Ola_Rect_GetIntersectionArea`, `Ola_Rect_GetArea` | `Ola_FaceTracker_AddFullDetectionToPrevi…`, `Ola_FaceDetector_ProcessPreview` |
| `804494fc` | `Ola_FaceTracker_AddFullDetectionToPreviewGuide` | 388 |  | `FaceDetector_GetResults`, `Ola_FaceTracker_IsOverlapped`, `FaceDetector_Init` | `Ola_FaceTracker_DoPreviewFullDetection` |
| `80449680` | `Ola_FaceTracker_DetectEye` | 388 |  | `Ola_Engine_GetInstance`, `Ola_Rect_GetCenterPoint`, `EyeDetector_GetDefaultEyes`, `EyeDetector_FindEyes`, `EyeDetector_GetResult` | `Ola_FaceDetector_ProcessPreview` |
| `80449804` | `Ola_FaceTracker_DoPreviewFullDetection` | 1584 |  | `FaceDetector_Init`, `FaceDetector_StepFindFace_FD`, `Ola_FaceTracker_AddFullDetectionToPrevi…` | `Ola_FaceDetector_ProcessPreview` |
| `80449e34` | `Ola_FaceDetector_ProcessPreview` | 9636 | Testi: `error return from aligning :` | `Ola_Util_ConvertOrientationToAngle`, `Ola_FaceDetector_ScalePreviewPoints`, `Ola_FaceTracker_DoPreviewFullDetection`, `Ola_ByteImage_Init`, `Ola_FaceTracker_IsOverlapped` +31 | `FE_Engine_DetectFacesPreview`, `Ola_DscRecogApp_ProcessPreviewDetection` |
| `8044c3d8` | `Ola_FaceDetector_ReprocessFace` | 400 |  | `Ola_Engine_GetInstance`, `EyeDetector_FindEyes`, `EyeDetector_GetResult` | `Ola_DscRecogApp_ProcessPreviewRecogniti…` |
| `8044c568` | `Ola_FaceDetector_GetVersion` | 12 | Dati: `Ola_FaceDetector_Version` | — | — |
| `8044c574` | `Ola_FaceDetector_Init` | 104 |  | `Ola_FaceDetector_SetupParams`, `FaceDetector_SetupInfo` | `Ola_FaceDetector_Create` |
| `8044c5dc` | `Ola_FaceDetector_Create` | 524 |  | `Ola_Engine_IsUidRegistered`, `Ola_Engine_IsUidCreated`, `Ola_Engine_Malloc`, `Ola_Util_BzeroMp`, `Ola_ByteImage_Init` +6 | via puntatore: `Ola_Engine_RegisterApp` |
| `8044c7e8` | `Ola_FaceDetector_Destroy` | 316 |  | `Ola_Engine_IsUidCreated`, `Ola_ByteImage_Destroy`, `Ola_Engine_Free`, `FaceDetector_Destroy`, `Ola_Engine_UnregisterInstance` | via puntatore: `Ola_Engine_RegisterApp` |
| `8044c924` | `Ola_FaceDetector_SetProgressCallback` | 16 |  | — | — |
| `8044c934` | `Ola_FaceDetector_SetParam` | 440 | Dati: `FACEDETECTOR_VERSION_STRING` | `Ola_ByteImage_GetLoadFunc`, `FaceDetector_SetupInfo`, `FaceDetector_SetStrictFrontalThreshold` | `FR_Engine_Create`, `FR_Engine_ProcessPreviewDetection`, `FE_Engine_DetectFacesPreview`, `FE_Engine_DetectFacesImage`, `Ola_DscRecogApp_InitPreview` +3 |
| `8044caec` | `Ola_FaceDetector_GetParam` | 128 | Dati: `FACEDETECTOR_VERSION_STRING` | — | — |
| `8044cb6c` | `Ola_FaceDetector_DoDetection` | 116 |  | `FaceDetector_Init`, `FaceDetector_FindFaces`, `FaceDetector_GetResults` | `Ola_FaceDetector_ProcessImage` |
| `8044cbe0` | `Ola_FaceDetector_ImageRestrictPoints` | 236 |  | — | `Ola_FaceDetector_ProcessImage` |
| `8044cccc` | `Ola_FaceDetector_GetBitmap` | 8 |  | — | — |
| `8044ccd4` | `Ola_FaceDetector_GetHighResByteImage` | 64 |  | `Ola_ByteImage_Load` | — |
| `8044cd14` | `Ola_FaceDetector_GetByteImage` | 8 |  | — | `Ola_DscRecogApp_PreprocessRegistration`, `Ola_DscRecogApp_PreprocessImage` |
| `8044cd1c` | `Ola_FaceDetector_GetPreviewImage` | 8 |  | — | `Ola_DscRecogApp_ProcessPreviewDetection` |
| `8044cd24` | `Ola_FaceDetector_GetPreviewFaceRect` | 52 |  | — | — |
| `8044cd58` | `Ola_FaceDetector_GetImageFaceRect` | 148 |  | — | `Ola_DscRecogApp_PreprocessRegistration`, `Ola_DscRecogApp_PreprocessImage` |
| `8044cdec` | `Ola_FaceDetector_GetPreviewEyePos` | 52 |  | — | — |
| `8044ce20` | `Ola_FaceDetector_GetImageEyePos` | 148 |  | — | `Ola_DscRecogApp_PreprocessRegistration`, `Ola_DscRecogApp_PreprocessImage` |
| `8044ceb4` | `Ola_FaceDetector_GetPreviewFaceId` | 24 |  | — | `Ola_DscRecogApp_ProcessPreviewDetection` |
| `8044cecc` | `Ola_FaceDetector_GetPreviewEyeDetectorResult` | 24 |  | — | — |
| `8044cee4` | `Ola_FaceDetector_GetBrightness` | 8 |  | — | — |
| `8044ceec` | `Ola_FaceDetector_AdjustRectByPreviewScale` | 168 |  | — | `Ola_FaceDetector_PreviewScalePoints` |
| `8044cf94` | `Ola_FaceDetector_AdjustPointByPreviewScale` | 88 |  | — | `Ola_FaceDetector_PreviewScalePoints` |
| `8044cfec` | `Ola_FaceDetector_RevertRectByPreviewScale` | 136 |  | — | `Ola_FaceDetector_PreviewUnScalePoints` |
| `8044d074` | `Ola_FaceDetector_RevertPointByPreviewScale` | 72 |  | — | `Ola_FaceDetector_PreviewUnScalePoints` |
| `8044d0bc` | `Ola_FaceDetector_GetOsdScale` | 20 |  | — | `Ola_DscRecogApp_OverlayResult` |
| `8044d0d0` | `Ola_FaceDetector_PreviewUnScalePoints` | 332 |  | `Ola_FaceDetector_RevertRectByPreviewSca…`, `Ola_FaceDetector_RevertPointByPreviewSc…` | `Ola_FaceDetector_ProcessPreview` |
| `8044d21c` | `Ola_FaceDetector_PreviewScalePoints` | 200 |  | `Ola_FaceDetector_AdjustRectByPreviewSca…`, `Ola_FaceDetector_AdjustPointByPreviewSc…` | — |
| `8044d2e4` | `Ola_FaceDetector_AdjustRectScale` | 104 |  | — | `Ola_FaceDetector_ImageUnScalePoints` |
| `8044d34c` | `Ola_FaceDetector_AdjustPointScale` | 56 |  | — | `Ola_FaceDetector_ImageUnScalePoints` |
| `8044d384` | `Ola_FaceDetector_AdjustRectByImageScaleExternal` | 120 |  | — | — |
| `8044d3fc` | `Ola_FaceDetector_AdjustPointByImageScaleExternal` | 72 |  | — | — |
| `8044d444` | `Ola_FaceDetector_AdjustRectByImageScale` | 180 |  | — | `Ola_FaceDetector_ImageScalePoints` |
| `8044d4f8` | `Ola_FaceDetector_AdjustPointByImageScale` | 116 |  | — | `Ola_FaceDetector_ImageScalePoints` |
| `8044d56c` | `Ola_FaceDetector_RevertRectByImageScale` | 180 |  | — | — |
| `8044d620` | `Ola_FaceDetector_RevertPointByImageScale` | 116 |  | — | — |
| `8044d694` | `Ola_FaceDetector_RevertRectByImageScaleExternal` | 152 |  | — | — |
| `8044d72c` | `Ola_FaceDetector_RevertPointByImageScaleExternal` | 72 |  | — | — |
| `8044d774` | `Ola_FaceDetector_ImageUnScalePoints` | 344 |  | `Ola_Rect_Move`, `Ola_FaceDetector_AdjustRectScale`, `Ola_Point_Move`, `Ola_FaceDetector_AdjustPointScale` | `Ola_FaceDetector_ProcessImage` |
| `8044d8cc` | `Ola_FaceDetector_ImageScalePoints` | 136 |  | `Ola_FaceDetector_AdjustRectByImageScale`, `Ola_FaceDetector_AdjustPointByImageScale` | — |
| `8044d954` | `Ola_FaceDetector_ScalePublicPoints` | 584 |  | `Ola_Math_SinS`, `Ola_Math_CosS`, `Ola_Math_ArcTan` | `Ola_FaceDetector_ProcessImage` |
| `8044db9c` | `Ola_FaceDetector_ScalePreviewPoints` | 540 |  | `Ola_Math_SinS`, `Ola_Math_CosS`, `Ola_Math_ArcTan` | `Ola_FaceDetector_ProcessPreview` |
| `8044ddb8` | `Ola_FaceDetector_GetConfidence` | 56 |  | `memcpy` | — |
| `8044ddf0` | `Ola_FaceDetector_RotatePublicPoints` | 544 |  | `Ola_Util_ConvertOrientationToAngle`, `Ola_Rect_Rotate`, `Ola_Rect_Move`, `Ola_Point_Rotate`, `Ola_Point_Move` | `Ola_FaceDetector_ProcessImage` |
| `8044e010` | `Ola_FaceDetector_ProcessImage` | 3012 | Chiama tramite puntatore | `Ola_ByteImage_Init`, `Ola_FaceDetector_RotatePublicPoints`, `Ola_FaceDetector_ScalePublicPoints`, `Ola_Rect_GetCenterPoint`, `Ola_Rect_SetCenterPoint` +26 | `FE_Engine_DetectFacesImage`, `Ola_DscRecogApp_PreprocessRegistration`, `Ola_DscRecogApp_PreprocessImage` |
| `8044ebd4` | `Ola_FaceDetector_RotatePreviewPoints` | 504 |  | `Ola_Util_ConvertOrientationToAngle`, `Ola_Rect_Rotate`, `Ola_Rect_Move`, `Ola_Point_Rotate`, `Ola_Point_Move` | `Ola_FaceDetector_ProcessPreview` |
| `8044edcc` | `Ola_FaceDetector_GetPreviousBitmapWidthHeight` | 24 |  | — | — |
| `8044ede4` | `Ola_FaceDetector_FreeInternalBuffer` | 52 |  | `Ola_ByteImage_Destroy` | — |
| `8044ee18` | `FaceAligner_Create` | 68 |  | `Ola_Engine_Malloc` | `Ola_DscRecogApp_Create` |
| `8044ee5c` | `FaceAligner_Init` | 8 | Restituisce sempre 0 | — | `Ola_DscRecogApp_Init` |
| `8044ee64` | `FaceAligner_Destroy` | 24 |  | `Ola_Engine_Free` | `Ola_DscRecogApp_Destroy` |
| `8044ee7c` | `fr_Affine_2DPCA_40_48` | 652 |  | `memset` | — |
| `8044f108` | `fr_Affine_2DPCA_40_48_bi` | 900 |  | `Ola_Util_BzeroMp` | — |
| `8044f48c` | `fr_Affine_30_36` | 552 |  | `memset` | `FaceAligner_AlignFace` |
| `8044f6b4` | `FaceAligner_AlignFace` | 156 |  | `Ola_ByteImage_SetSize`, `fr_Affine_30_36` | `Ola_DscRecogApp_ProcessPreviewRecogniti…`, `Ola_DscRecogApp_PreprocessRegistration`, `Ola_DscRecogApp_PreprocessImage` |
| `8044f750` | `FaceFeatureAnalyzer_CheckSamePersonPrimary` | 16 |  | — | `DscRecogApp_GetMatchedCluster` |
| `8044f760` | `fr_svm_combination` | 1628 | Dati: `m_nSVMAlpha_P`, `m_nSVMData_P`, `m_nSVMAlpha_N` +1 | `__floatsidf`, `__muldf3`, `__fixdfsi` | `FaceFeatureAnalyzer_CheckSamePersonSeco…` |
| `8044fdbc` | `FaceFeatureAnalyzer_Create` | 200 |  | `Ola_Engine_IsUidRegistered`, `Ola_Engine_IsUidCreated`, `Ola_Engine_Calloc`, `Ola_Engine_RegisterInstance`, `Ola_Engine_GetInstance` | `Ola_DscRecogApp_Create` |
| `8044fe84` | `FaceFeatureAnalyzer_Init` | 8 | Restituisce sempre 0 | — | `Ola_DscRecogApp_Init` |
| `8044fe8c` | `FaceFeatureAnalyzer_Destroy` | 108 |  | `Ola_Engine_IsUidCreated`, `Ola_Engine_Free`, `Ola_Engine_UnregisterInstance` | `Ola_DscRecogApp_Destroy` |
| `8044fef8` | `conv4` | 696 |  | — | `FaceFeatureAnalyzer_ExtractFeature` |
| `804501b0` | `UnCompressFeature` | 144 |  | — | `FaceFeatureAnalyzer_UncompressAll` |
| `80450240` | `FaceFeatureAnalyzer_UncompressAll` | 200 |  | `UnCompressFeature` | `FaceFeatureAnalyzer_CalculateDistance`, `FaceFeatureAnalyzer_CheckSamePersonSeco…` |
| `80450308` | `FaceFeatureAnalyzer_CalculateDistance` | 812 | Dati: `m_nChiSquareWeight`, `m_nChiSquareX` | `FaceFeatureAnalyzer_UncompressAll` | `DscRecogApp_GetMatchedCluster`, `DscRecogApp_GetMatchedFrCluster`, `Ola_DscRecogApp_AnalyzePreviewDb` |
| `80450634` | `fr_ChiSquareDistance_LGBP` | 352 | Dati: `m_nChiSquareWeight`, `m_nChiSquareX` | — | `fr_svm_input` |
| `80450794` | `fr_ChiSquareDistance_ULBP` | 332 | Dati: `m_nChiSquareWeight`, `m_nChiSquareX` | — | `fr_svm_input` |
| `804508e0` | `fr_svm_input` | 788 |  | `fr_ChiSquareDistance_LGBP`, `fr_ChiSquareDistance_ULBP` | `FaceFeatureAnalyzer_CheckSamePersonSeco…` |
| `80450bf4` | `FaceFeatureAnalyzer_CheckSamePersonSecondary` | 180 |  | `FaceFeatureAnalyzer_UncompressAll`, `fr_svm_input`, `fr_svm_combination` | `DscRecogApp_GetMatchedCluster` |
| `80450ca8` | `normalize_mean_std_fixed` | 436 | Dati: `nor_table` | `Ola_Engine_Malloc`, `Ola_Engine_Free` | `FaceFeatureAnalyzer_ExtractFeature` |
| `80450e5c` | `quick_sort` | 188 |  | — | — |
| `80450f18` | `quick_sort_count` | 264 |  | — | `CompressFeature` |
| `80451020` | `quick_sort_index` | 264 |  | — | `CompressFeature` |
| `80451128` | `CompressFeature` | 340 |  | `quick_sort_count`, `quick_sort_index` | `FaceFeatureAnalyzer_ExtractFeature` |
| `8045127c` | `image2LBP8_2_FR_ui` | 388 |  | `memset` | `FaceFeatureAnalyzer_ExtractFeature` |
| `80451400` | `image2LBP8_1_FR_ui` | 368 |  | `memset` | `FaceFeatureAnalyzer_ExtractFeature` |
| `80451570` | `image2LBP8_2_FR_uc` | 388 |  | `memset` | `FaceFeatureAnalyzer_ExtractFeature` |
| `804516f4` | `image2LBP8_1_FR_uc` | 368 |  | `memset` | `FaceFeatureAnalyzer_ExtractFeature` |
| `80451864` | `LBP2ULBP` | 644 | Dati: `m_nChiSquareWeight` | `Region`, `memset` | `FaceFeatureAnalyzer_ExtractFeature` |
| `80451ae8` | `FaceFeatureAnalyzer_ExtractFeature` | 1280 | Dati: `m_nGaborImag_s1_o1`, `m_nGaborReal_s1_o1`, `m_nGaborReal_s1_o2` +9 | `normalize_mean_std_fixed`, `image2LBP8_1_FR_uc`, `image2LBP8_2_FR_uc`, `LBP2ULBP`, `CompressFeature` +3 | `Ola_DscRecogApp_ProcessPreviewRecogniti…`, `Ola_DscRecogApp_PreprocessRegistration`, `Ola_DscRecogApp_PreprocessImage` |
| `80451fe8` | `Ola_FaceDetector_SetupParams` | 192 |  | — | `Ola_FaceDetector_Init` |
| `804520a8` | `Ola_Engine_RegisterApp` | 184 |  | `Ola_Engine_RegisterUidEntry` | `Ola_Engine_Create` |
| `80452160` | `Ola_Engine_SetupParams` | 64 | Testi: `I:\DCIM\`, `I:\` | `Ola_Engine_SetUserDirectory`, `Ola_Engine_SetLogDirectory` | `Ola_Engine_Create` |
| `804521a0` | `Ola_ByteImage_WriteData` | 140 | Testi: `I:\%03d_%s_%03d_%03d.raw` | `Ola_Util_SnprintfInt4`, `Ola_File_Open`, `Ola_File_Write`, `Ola_File_Close` | — |
| `8045222c` | `Ola_ByteImage_ReadData` | 140 | Testi: `I:\%03d_%s_%03d_%03d.raw` | `Ola_Util_SnprintfInt4`, `Ola_File_Open`, `Ola_File_Read`, `Ola_File_Close` | — |
| `804522b8` | `Ola_Util_AssertionFailed` | 8 | Vuota: non fa nulla | — | — |
| `804522c0` | `Ola_Time_Time` | 44 |  | `FR_Device_Time` | `Ola_DscRecogApp_RegisterPreview`, `Ola_DscRecogApp_ProcessCapture`, `Ola_DscRecogApp_ProcessManualRegistrati…`, `Ola_DscRecogApp_ProcessImage` |
| `804522ec` | `Ola_Time_Clock` | 8 | Breve; unica chiamata a `_tx_time_get` | `_tx_time_get` | `Ola_FaceFilter_OutFocusingYuv422YUYV` |
| `804522f4` | `Ola_Time_Sleep` | 8 | Breve; unica chiamata a `FR_Device_Sleep` | `FR_Device_Sleep` | `Ola_Engine_LockAllocator` |
| `804522fc` | `Ola_Image_GetImagePointer` | 8 |  | — | `Ola_ByteImage_Load`, `Ola_ByteImage_Load1over2`, `Ola_ByteImage_Load1over4`, `Ola_ByteImage_Load1overMax`, `Ola_ByteImage_Load3x1x` +25 |
| `80452304` | `Ola_Image_ReleaseImagePointer` | 8 | Vuota: non fa nulla | — | `Ola_ByteImage_Load`, `Ola_ByteImage_Load1over2`, `Ola_ByteImage_Load1over4`, `Ola_ByteImage_Load1overMax`, `Ola_ByteImage_Load3x1x` +23 |
| `8045230c` | `Ola_Log_WriteStr` | 8 | Vuota: non fa nulla | — | `FR_Engine_Destroy`, `FR_Engine_GetPersonList`, `FR_Engine_SyncDb`, `FE_Engine_Destroy`, `FE_Engine_ApplyEffector` +25 |
| `80452314` | `Ola_Time_Tzset_r` | 16 |  | — | `Ola_Time_Localtime_r` |
| `80452324` | `Ola_FileWrapper_OpenReadOnly` | 8 | Breve; unica chiamata a `FR_Device_FileOpenReadOnly` | `FR_Device_FileOpenReadOnly` | `Ola_File_Exists`, `Ola_File_Open` |
| `8045232c` | `Ola_FileWrapper_OpenReadWrite` | 8 | Breve; unica chiamata a `FR_Device_FileOpenReadWrite` | `FR_Device_FileOpenReadWrite` | `Ola_File_Open` |
| `80452334` | `Ola_FileWrapper_Close` | 8 | Breve; unica chiamata a `FR_Device_FileClose` | `FR_Device_FileClose` | `Ola_File_Close`, `Ola_File_Exists` |
| `8045233c` | `Ola_FileWrapper_Read` | 8 | Breve; unica chiamata a `FR_Device_FileRead` | `FR_Device_FileRead` | `Ola_File_Read` |
| `80452344` | `Ola_FileWrapper_Write` | 48 | Breve; unica chiamata a `FR_Device_FileWrite` | `FR_Device_FileWrite` | `Ola_File_Write`, `Ola_File_Seek` |
| `80452374` | `Ola_FileWrapper_SeekTo` | 8 | Breve; unica chiamata a `FR_Device_FileSeekTo` | `FR_Device_FileSeekTo` | `Ola_File_GetSize`, `Ola_File_Seek`, `Ola_File_Open` |
| `8045237c` | `Ola_FileWrapper_SeekBy` | 8 | Breve; unica chiamata a `FR_Device_FileSeekBy` | `FR_Device_FileSeekBy` | `Ola_File_Tell` |
| `80452384` | `Ola_FileWrapper_SeekEnd` | 8 | Breve; unica chiamata a `FR_Device_FileSeekEnd` | `FR_Device_FileSeekEnd` | `Ola_File_GetSize`, `Ola_File_Seek`, `Ola_File_Open` |
| `8045238c` | `Ola_FileWrapper_Tell` | 8 | Breve; unica chiamata a `FR_Device_FileTell` | `FR_Device_FileTell` | `Ola_File_Tell` |
| `80452394` | `Ola_FileWrapper_Remove` | 8 | Restituisce sempre -2 | — | `Ola_File_Close`, `Ola_File_Remove` |
| `8045239c` | `Ola_FileWrapper_Truncate` | 8 | Restituisce sempre -2 | — | `Ola_File_Truncate` |
| `804523a4` | `Ola_FileWrapper_Flush` | 8 | Restituisce sempre 0 | — | `Ola_File_Flush` |
| `804523ac` | `Ola_FileWrapper_GetTime` | 8 | Restituisce sempre -2 | — | `Ola_File_GetTime` |
| `804523b4` | `Ola_FileWrapper_GetSize` | 8 | Restituisce sempre -2 | — | `Ola_File_GetSize` |
| `804523bc` | `Ola_FileWrapper_Exists` | 8 | Restituisce sempre -2 | — | `Ola_File_Exists` |
| `804523c4` | `Ola_FileWrapper_IsFullPath` | 92 |  | — | `Ola_File_IsFullPath` |
| `80452420` | `Ola_FileWrapper_Mkdir` | 8 | Restituisce sempre -2 | — | `Ola_File_Mkdir` |
| `80452428` | `Ola_FileWrapper_Rmdir` | 8 | Restituisce sempre -2 | — | `Ola_File_Rmdir` |
| `80452430` | `Resize_BI` | 532 |  | — | — |
| `80452644` | `Resize_NN` | 148 |  | — | `fd_find`, `Ola_ByteImage_LoadResizedFromByteStream` |
| `804526d8` | `Region` | 200 |  | `memcpy` | `LBP2ULBP` |
| `804527a0` | `CImageProcessing_rotation` | 524 | Dati: `cos_shift10`, `sin_shift10` | `memset` | — |
| `804529ac` | `preprocessByteImage` | 268 |  | — | — |
| `80452ab8` | `image2LBP8_1_Reco` | 364 |  | `Ola_Util_BzeroMp` | — |
| `80452c24` | `image2LBP8_1_FR` | 364 |  | `memset` | — |
| `80452d90` | `image2LBP8_2_FR` | 384 |  | `memset` | — |
| `80452f10` | `amhe` | 288 |  | `memset`, `memcpy` | `Ola_FaceDetector_ProcessPreview`, `Ola_FaceDetector_ProcessImage` |
| `80453030` | `mean_filt` | 232 |  | `memset` | — |
| `80453118` | `gaussian_filt` | 260 |  | `memset` | `Ola_FaceDetector_ProcessPreview`, `Ola_FaceDetector_ProcessImage` |
| `8045321c` | `image2MCT9_1` | 516 |  | — | — |
| `80453420` | `image2MCT` | 508 |  | `memset` | `fd_find`, `FaceDetector_StepFindFace_FD`, `FaceDetector_StepFindFace_PD` |
| `8045361c` | `image2MCT_Final` | 304 |  | — | — |
| `8045374c` | `Ola_ByteImage_GetLoadFunc` | 40 | Dati: `Ola_ByteImage_LoadFunclist` | — | `Ola_FaceDetector_SetParam` |
| `80453774` | `Ola_ByteImage_Init` | 76 |  | `Ola_Util_BzeroMp` | `Ola_FaceDetector_ProcessPreview`, `Ola_FaceDetector_Create`, `Ola_FaceDetector_ProcessImage`, `Ola_ByteImage_Transfer`, `Ola_DscRecogApp_Create` +4 |
| `804537c0` | `Ola_ByteImage_Destroy` | 108 |  | `Ola_Engine_Free` | `Ola_FaceDetector_ProcessPreview`, `Ola_FaceDetector_Destroy`, `Ola_FaceDetector_ProcessImage`, `Ola_FaceDetector_FreeInternalBuffer`, `Ola_ByteImage_SetSize` +7 |
| `8045382c` | `Ola_ByteImage_SetSize` | 240 |  | `Ola_ByteImage_Destroy`, `Ola_Engine_Malloc`, `Ola_Engine_Free` | `Ola_FaceDetector_ProcessPreview`, `Ola_FaceDetector_ProcessImage`, `FaceAligner_AlignFace`, `Ola_ByteImage_Load`, `Ola_ByteImage_Load1over2` +26 |
| `8045391c` | `Ola_ByteImage_Load` | 1208 |  | `Ola_ByteImage_SetSize`, `Ola_Image_GetImagePointer`, `Ola_Image_ReleaseImagePointer`, `memcpy` | `Ola_FaceDetector_GetHighResByteImage`, `Ola_ByteImage_Load1overMax` |
| `80453dd4` | `Ola_ByteImage_Load1over2` | 1256 |  | `Ola_ByteImage_SetSize`, `Ola_Image_GetImagePointer`, `Ola_Image_ReleaseImagePointer` | `Ola_ByteImage_Load1overMax` |
| `804542bc` | `Ola_ByteImage_Load1over4` | 1264 |  | `Ola_ByteImage_SetSize`, `Ola_Image_GetImagePointer`, `Ola_Image_ReleaseImagePointer` | `Ola_ByteImage_Load1overMax` |
| `804547ac` | `Ola_ByteImage_Load1overMax` | 1028 |  | `Ola_ByteImage_SetSize`, `Ola_Image_GetImagePointer`, `Ola_Image_ReleaseImagePointer`, `Ola_ByteImage_Load`, `Ola_ByteImage_Load1over4` +2 | via puntatore: `Ola_FaceDetector_Init`, `Ola_FaceDetector_SetupParams` |
| `80454bb0` | `Ola_ByteImage_Load3x1x` | 236 |  | `Ola_ByteImage_SetSize`, `Ola_Image_GetImagePointer`, `Ola_Image_ReleaseImagePointer` | in tabella: `Ola_ByteImage_LoadFunclist` |
| `80454c9c` | `Ola_ByteImage_Load3over2x1x` | 264 |  | `Ola_ByteImage_SetSize`, `Ola_Image_GetImagePointer`, `Ola_Image_ReleaseImagePointer` | in tabella: `Ola_ByteImage_LoadFunclist` |
| `80454da4` | `Ola_ByteImage_Load3x2x` | 260 |  | `Ola_ByteImage_SetSize`, `Ola_Image_GetImagePointer`, `Ola_Image_ReleaseImagePointer` | in tabella: `Ola_ByteImage_LoadFunclist` |
| `80454ea8` | `Ola_ByteImage_Load9over4x2x` | 344 |  | `Ola_ByteImage_SetSize`, `Ola_Image_GetImagePointer`, `Ola_Image_ReleaseImagePointer` | in tabella: `Ola_ByteImage_LoadFunclist` |
| `80455000` | `Ola_ByteImage_Load9over4x7over3x` | 656 |  | `Ola_ByteImage_SetSize`, `Ola_Image_GetImagePointer`, `Ola_Image_ReleaseImagePointer` | in tabella: `Ola_ByteImage_LoadFunclist` |
| `80455290` | `Ola_ByteImage_Load2x2over3` | 380 |  | `Ola_ByteImage_SetSize`, `Ola_Image_GetImagePointer`, `Ola_Image_ReleaseImagePointer` | in tabella: `Ola_ByteImage_LoadFunclist` |
| `8045540c` | `resize_const` | 164 |  | — | — |
| `804554b0` | `Ola_ByteImage_RotateToOrientation` | 476 |  | `Ola_ByteImage_SetSize`, `Ola_Engine_Free` | — |
| `8045568c` | `Ola_ByteImage_ConvertBGR888ToYCbCr` | 232 |  | — | `Ola_ByteImage_LoadSkin1overN`, `Ola_ByteImage_NormalizeYCbCr_GrayWorld` |
| `80455774` | `Ola_ByteImage_ConvertRGB888ToYCbCr` | 232 |  | — | `Ola_ByteImage_LoadSkin1overN` |
| `8045585c` | `Ola_ByteImage_ConvertRGB565ToYCbCr` | 220 |  | — | `Ola_ByteImage_LoadSkin1overN` |
| `80455938` | `Ola_ByteImage_ConvertYCbCrToRGB565` | 220 |  | — | — |
| `80455a14` | `Ola_ByteImage_NormalizeYCbCr` | 200 |  | — | — |
| `80455adc` | `Ola_ByteImage_FillSkinData` | 288 | Dati: `skin_array` | `Ola_Util_BzeroMp` | `Ola_ByteImage_LoadSkin1overN` |
| `80455bfc` | `Ola_ByteImage_GetCbCr` | 264 |  | `Ola_ByteImage_Destroy`, `Ola_ByteImage_SetSize` | `Ola_ByteImage_LoadSkin1overN` |
| `80455d04` | `Ola_ByteImage_LoadSkin1overN` | 2400 |  | `Ola_ByteImage_SetSize`, `Ola_Engine_Malloc`, `Ola_Engine_Free`, `Ola_Image_GetImagePointer`, `Ola_ByteImage_ConvertRGB888ToYCbCr` +5 | — |
| `80456664` | `Ola_ByteImage_Morph` | 392 |  | — | `Ola_ByteImage_ErodeAndDilate` |
| `804567ec` | `Ola_ByteImage_ErodeAndDilate` | 88 |  | `Ola_ByteImage_Morph` | — |
| `80456844` | `Ola_ByteImage_ResizeMask` | 492 |  | `Ola_ByteImage_SetSize`, `Ola_Engine_Malloc`, `Ola_Engine_Free` | — |
| `80456a30` | `Ola_ByteImage_ResizeMask2over1` | 320 |  | `Ola_ByteImage_SetSize`, `Ola_Util_BzeroMp` | — |
| `80456b70` | `Ola_ByteImage_LoadResizedFromByteStream` | 240 |  | `Ola_ByteImage_SetSize`, `Resize_NN` | — |
| `80456c60` | `Ola_ByteImage_RotateVersatile` | 636 |  | `Ola_Math_CosS`, `Ola_Math_SinS`, `Ola_ByteImage_SetSize` | — |
| `80456edc` | `Ola_ByteImage_RotatePreview` | 508 | Dati: `sin_shift10`, `cos_shift10` | `Ola_ByteImage_SetSize` | `Ola_FaceDetector_ProcessImage` |
| `804570d8` | `Ola_ByteImage_CropMargin` | 356 |  | `Ola_ByteImage_SetSize`, `memcpy` | — |
| `8045723c` | `Ola_ByteImage_Resize` | 576 |  | `Ola_ByteImage_SetSize`, `Ola_Engine_Malloc`, `Ola_Engine_Free` | — |
| `8045747c` | `Ola_ByteImage_ResizeTo` | 392 |  | `Ola_ByteImage_SetSize` | — |
| `80457604` | `Ola_ByteImage_Resize1over2` | 236 |  | `Ola_ByteImage_SetSize` | — |
| `804576f0` | `Ola_ByteImage_CropResize1over2` | 8 | Vuota: non fa nulla | — | — |
| `804576f8` | `Ola_ByteImage_CropMargin_Align` | 336 |  | `Ola_ByteImage_SetSize`, `memcpy`, `Ola_Util_BzeroMp` | `Ola_FaceDetector_ProcessImage` |
| `80457848` | `Ola_ByteImage_ConvertYCbCrToBGR888` | 148 |  | — | `Ola_ByteImage_NormalizeYCbCr_GrayWorld` |
| `804578dc` | `Ola_ByteImage_ConvertYCbCrToRGB888` | 148 |  | — | — |
| `80457970` | `Ola_ByteImage_NormalizeYCbCr_GrayWorld` | 816 |  | `Ola_Engine_Malloc`, `Ola_ByteImage_ConvertYCbCrToBGR888`, `Ola_ByteImage_ConvertBGR888ToYCbCr`, `Ola_Engine_Free` | — |
| `80457ca0` | `Ola_ByteImage_Clone` | 148 |  | `Ola_ByteImage_SetSize`, `memcpy` | `Ola_FaceDetector_ProcessPreview`, `Ola_FaceDetector_ProcessImage` |
| `80457d34` | `Ola_ByteImage_CropResize_NN` | 188 |  | — | `Ola_FaceDetector_ProcessPreview` |
| `80457df0` | `Ola_ByteImage_CropResizeMargin_NN` | 536 |  | `Ola_Util_BzeroMp` | `Ola_FaceDetector_ProcessPreview` |
| `80458008` | `Ola_ByteImage_RotateCropResize_NN` | 1028 | Dati: `sin_shift10`, `cos_shift10` | — | `FaceDetector_StepFindFace_FD`, `FaceDetector_StepFindFace_PD` |
| `8045840c` | `Ola_ByteImage_RotateCrop` | 396 | Dati: `sin_shift10`, `cos_shift10` | — | `Ola_FaceDetector_ProcessImage` |
| `80458598` | `Ola_ByteImage_RotateResize_NN` | 484 |  | — | — |
| `8045877c` | `Ola_ByteImage_FlipV` | 128 |  | `memcpy` | — |
| `804587fc` | `Ola_ByteImage_GetBrightness` | 148 |  | — | `Ola_FaceDetector_ProcessPreview`, `Ola_FaceDetector_ProcessImage` |
| `80458890` | `Ola_ByteImage_Transfer` | 100 |  | `Ola_ByteImage_Destroy`, `Ola_ByteImage_Init` | `Ola_DscRecogApp_ProcessPreviewDetection` |
| `804588f4` | `erhand` | 8 | Vuota: non fa nulla | — | — |
| `804588fc` | `int_vector` | 32 | Breve; unica chiamata a `Ola_Engine_Malloc` | `Ola_Engine_Malloc` | — |
| `8045891c` | `int_matrix` | 136 |  | `Ola_Engine_Malloc` | — |
| `804589a4` | `free_int_vector` | 28 |  | `Ola_Engine_Free` | — |
| `804589c0` | `free_int_matrix` | 116 |  | `Ola_Engine_Free` | — |
| `80458a34` | `vector_start_index` | 8 | Breve; unica chiamata a `Ola_Engine_Malloc` | `Ola_Engine_Malloc` | — |
| `80458a3c` | `int_vector_start_index` | 8 | Breve; unica chiamata a `Ola_Engine_Malloc` | `Ola_Engine_Malloc` | `ffd_integrate_iS10` |
| `80458a44` | `matrix_start_index` | 136 |  | `Ola_Engine_Malloc` | — |
| `80458acc` | `int_matrix_start_index` | 136 |  | `Ola_Engine_Malloc` | `malloc_data` |
| `80458b54` | `free_vector_start_index` | 24 |  | `Ola_Engine_Free` | — |
| `80458b6c` | `free_int_vector_start_index` | 24 |  | `Ola_Engine_Free` | `ffd_integrate_iS10` |
| `80458b84` | `free_matrix_start_index` | 124 |  | `Ola_Engine_Free` | — |
| `80458c00` | `free_int_matrix_start_index` | 124 |  | `Ola_Engine_Free` | `free_data` |
| `80458c7c` | `uc_matrix` | 128 |  | `Ola_Engine_Malloc` | `malloc_data` |
| `80458cfc` | `uc_matrix_D3` | 236 |  | `Ola_Engine_Malloc` | `malloc_data` |
| `80458de8` | `free_uc_matrix` | 124 |  | `Ola_Engine_Free` | `free_data` |
| `80458e64` | `free_uc_matrix_D3` | 164 |  | `Ola_Engine_Free` | `free_data` |
| `80458f08` | `myIsIntersects` | 112 |  | — | — |
| `80458f78` | `myIsPointInRect` | 8 | Restituisce sempre 0 | — | — |
| `80458f80` | `myGetIntersectRect` | 96 |  | — | — |
| `80458fe0` | `myAreaOfRect` | 32 |  | — | — |
| `80459000` | `myWidthOfRect` | 16 |  | — | `myRectMargin`, `myCropImage` |
| `80459010` | `myHeightOfRect` | 16 |  | — | `myRectMargin`, `myCropImage` |
| `80459020` | `mySquaredDist` | 40 |  | — | — |
| `80459048` | `myAbsDist` | 56 |  | — | `Ola_FaceDetector_ProcessPreview` |
| `80459080` | `myRectMargin` | 240 |  | `myWidthOfRect`, `myHeightOfRect` | `Ola_FaceFilter_Mosaic`, `Ola_FaceFilter_OutFocusing`, `Ola_FaceFilter_Still_OutFocusing` |
| `80459170` | `myRectOffset` | 64 |  | — | — |
| `804591b0` | `myRectScale` | 112 |  | — | — |
| `80459220` | `myNewImage` | 268 |  | `Ola_Engine_Malloc`, `Ola_Engine_Free` | `FaceTracker_BlockMatchWithAngle_noResize`, `FaceTracker_BlockMatchWithAngle`, `MotionEstES`, `mySampleImage`, `myResizeImage` +6 |
| `8045932c` | `myDestroyImage` | 132 |  | `Ola_Engine_Free` | `FaceTracker_BlockMatchWithAngle_noResize`, `FaceTracker_BlockMatch`, `FaceTracker_BlockMatchWithAngle`, `MotionEstES` |
| `804593b0` | `mySampleImage` | 608 |  | `myNewImage` | `FaceTracker_BlockMatch`, `FaceTracker_BlockMatchWithAngle` |
| `80459610` | `myResizeImage` | 720 |  | `myNewImage`, `myDevideInt` | — |
| `804598e0` | `myCloneImage` | 176 |  | `myNewImage`, `memcpy` | `myConvert2Gray` |
| `80459990` | `myClearImage` | 116 |  | `memset` | `myCropImage` |
| `80459a04` | `myCropImage` | 412 |  | `myWidthOfRect`, `myHeightOfRect`, `myNewImage`, `myClearImage` | — |
| `80459ba0` | `myByte2Int` | 236 |  | `myNewImage` | — |
| `80459c8c` | `myInt2Byte` | 244 |  | `myNewImage` | — |
| `80459d80` | `myGetNChannels` | 56 |  | — | `myConvert2Gray`, `myConvert2Color` |
| `80459db8` | `myConvert2Gray` | 336 |  | `myGetNChannels`, `myNewImage`, `myCloneImage` | — |
| `80459f08` | `myConvert2Color` | 276 |  | `myGetNChannels`, `myNewImage` | — |
| `8045a01c` | `warpImageBy2Points` | 728 |  | — | `Ola_FaceDetector_ProcessPreview` |
| `8045a2f4` | `mySqrtInt` | 108 |  | — | — |
| `8045a360` | `myDevideInt` | 92 |  | — | `myResizeImage` |
| `8045a3bc` | `Ola_File_IsMemFile` | 60 | Testi: `:mem:`, `mem:` | — | `Ola_File_IsFullPath`, `Ola_File_Open` |
| `8045a3f8` | `Ola_File_Close` | 140 |  | `Ola_Engine_Free`, `Ola_FileWrapper_Close`, `Ola_FileWrapper_Remove` | `Ola_ByteImage_WriteData`, `Ola_ByteImage_ReadData`, `DscRecogApp_WriteFrDbHeader`, `DscRecogApp_ReadFrDbHeader`, `DscRecogApp_ReadPreviewDbFile` +4 |
| `8045a484` | `Ola_File_Read` | 188 |  | `memcpy`, `Ola_FileWrapper_Read` | `Ola_ByteImage_ReadData`, `DscRecogApp_CheckDbHeader`, `DscRecogApp_ReadFrDbHeader`, `DscRecogApp_ReadPreviewDbFile`, `DscRecogApp_ReadFrDbRecord` |
| `8045a540` | `Ola_File_Write` | 168 |  | `memcpy`, `Ola_FileWrapper_Write` | `Ola_ByteImage_WriteData`, `DscRecogApp_WriteDbHeader`, `DscRecogApp_WriteFrDbHeader`, `DscRecogApp_WritePreviewDbFile`, `DscRecogApp_WriteIndexDbFile` +1 |
| `8045a5e8` | `Ola_File_Tell` | 108 |  | `Ola_FileWrapper_Tell`, `Ola_FileWrapper_SeekBy` | `Ola_File_GetSize`, `Ola_File_Seek` |
| `8045a654` | `Ola_File_Remove` | 8 | Breve; unica chiamata a `Ola_FileWrapper_Remove` | `Ola_FileWrapper_Remove` | — |
| `8045a65c` | `Ola_File_Truncate` | 28 |  | `Ola_FileWrapper_Truncate` | — |
| `8045a678` | `Ola_File_Exists` | 88 |  | `Ola_FileWrapper_Exists`, `Ola_FileWrapper_OpenReadOnly`, `Ola_FileWrapper_Close` | — |
| `8045a6d0` | `Ola_File_GetTime` | 28 |  | `Ola_FileWrapper_GetTime` | — |
| `8045a6ec` | `Ola_File_GetSize` | 160 |  | `Ola_FileWrapper_GetSize`, `Ola_File_Tell`, `Ola_FileWrapper_SeekEnd`, `Ola_FileWrapper_SeekTo` | `Ola_File_Seek` |
| `8045a78c` | `Ola_File_Seek` | 432 |  | `Ola_File_GetSize`, `Ola_File_Tell`, `Ola_Engine_Calloc`, `Ola_FileWrapper_SeekEnd`, `Ola_FileWrapper_Write` +2 | `DscRecogApp_ReadFrDbRecord`, `DscRecogApp_WriteFrDbRecord` |
| `8045a93c` | `Ola_File_Flush` | 28 |  | `Ola_FileWrapper_Flush` | — |
| `8045a958` | `Ola_File_Ferror` | 8 | Restituisce sempre -2 | — | — |
| `8045a960` | `Ola_File_IsFullPath` | 64 |  | `Ola_File_IsMemFile`, `Ola_FileWrapper_IsFullPath` | — |
| `8045a9a0` | `Ola_File_GetPathDelimiter` | 12 | Restituisce `Ola_FileWrapper_KPathDelimiter` | — | — |
| `8045a9ac` | `Ola_File_Mkdir` | 8 | Breve; unica chiamata a `Ola_FileWrapper_Mkdir` | `Ola_FileWrapper_Mkdir` | — |
| `8045a9b4` | `Ola_File_Rmdir` | 8 | Breve; unica chiamata a `Ola_FileWrapper_Rmdir` | `Ola_FileWrapper_Rmdir` | — |
| `8045a9bc` | `Ola_File_CreateMemFileName` | 44 | Breve; unica chiamata a `Ola_Util_SnprintfInt2`. Testi: `:mem:%d,%d` | `Ola_Util_SnprintfInt2` | — |
| `8045a9e8` | `Ola_File_GetMemFileAddress` | 168 |  | `Ola_Util_Atoi` | `Ola_File_Open` |
| `8045aa90` | `Ola_File_Open` | 396 |  | `Ola_File_IsMemFile`, `Ola_FileWrapper_OpenReadOnly`, `Ola_Engine_Calloc`, `Ola_Util_StrcpyMp`, `Ola_FileWrapper_SeekEnd` +3 | `Ola_ByteImage_WriteData`, `Ola_ByteImage_ReadData`, `DscRecogApp_WriteFrDbHeader`, `DscRecogApp_ReadFrDbHeader`, `DscRecogApp_ReadPreviewDbFile` +4 |
| `8045ac1c` | `Ola_Rect_GetCenterPoint` | 60 |  | — | `EyeDetector_GetDefaultEyes`, `Ola_FaceTracker_DetectEye`, `Ola_FaceDetector_ProcessPreview`, `Ola_FaceDetector_ProcessImage`, `Ola_Rect_Rotate` |
| `8045ac58` | `Ola_Rect_SetCenterPoint` | 132 |  | — | `Ola_FaceDetector_ProcessPreview`, `Ola_FaceDetector_ProcessImage`, `Ola_Rect_Rotate` |
| `8045acdc` | `Ola_Rect_Intersects` | 80 |  | — | `Ola_FaceTracker_IsOverlapped`, `Ola_FaceDetector_ProcessImage` |
| `8045ad2c` | `Ola_Rect_IsInRect` | 72 |  | — | — |
| `8045ad74` | `Ola_Rect_GetArea` | 32 |  | — | `Ola_FaceTracker_IsOverlapped`, `Ola_FaceDetector_ProcessPreview`, `Ola_FaceDetector_ProcessImage`, `Ola_Rect_GetIntersectionArea` |
| `8045ad94` | `Ola_Rect_GetBoundingRect` | 84 |  | — | — |
| `8045ade8` | `Ola_Rect_GetIntersectionRect` | 84 |  | — | `Ola_Rect_GetIntersectionArea` |
| `8045ae3c` | `Ola_Rect_GetIntersectionArea` | 44 |  | `Ola_Rect_GetIntersectionRect`, `Ola_Rect_GetArea` | `Ola_FaceTracker_IsOverlapped`, `Ola_FaceDetector_ProcessPreview`, `Ola_FaceDetector_ProcessImage` |
| `8045ae68` | `Ola_Rect_Margin` | 120 |  | — | `Ola_FaceDetector_ProcessImage` |
| `8045aee0` | `Ola_Rect_ClipToBound` | 108 |  | — | `Ola_FaceDetector_ProcessPreview` |
| `8045af4c` | `Ola_Rect_Move` | 52 |  | — | `FaceDetector_StepFindFace_FD`, `FaceDetector_StepFindFace_PD`, `Ola_FaceDetector_ImageUnScalePoints`, `Ola_FaceDetector_RotatePublicPoints`, `Ola_FaceDetector_ProcessImage` +1 |
| `8045af80` | `Ola_Point_Move` | 28 |  | — | `Ola_FaceDetector_ImageUnScalePoints`, `Ola_FaceDetector_RotatePublicPoints`, `Ola_FaceDetector_RotatePreviewPoints`, `Ola_FaceFilter_Snow` |
| `8045af9c` | `Ola_Point_Dist` | 40 | Breve; unica chiamata a `Ola_Math_Sqrt` | `Ola_Math_Sqrt` | — |
| `8045afc4` | `Ola_Point_Rotate` | 208 |  | `Ola_Math_CosS`, `Ola_Math_SinS` | `EyeDetector_GetDefaultEyes`, `Ola_FaceDetector_ProcessPreview`, `Ola_FaceDetector_RotatePublicPoints`, `Ola_FaceDetector_RotatePreviewPoints`, `Ola_Rect_Rotate` +1 |
| `8045b094` | `Ola_Rect_Rotate` | 120 |  | `Ola_Rect_GetCenterPoint`, `Ola_Point_Rotate`, `Ola_Rect_SetCenterPoint` | `FaceDetector_StepFindFace_FD`, `FaceDetector_StepFindFace_PD`, `Ola_FaceDetector_RotatePublicPoints`, `Ola_FaceDetector_ProcessImage`, `Ola_FaceDetector_RotatePreviewPoints` |
| `8045b10c` | `Ola_Util_ConvertOrientationToAngle` | 88 | Dati: `DAYS_PER_MONTH` | — | `Ola_FaceDetector_ProcessPreview`, `Ola_FaceDetector_RotatePublicPoints`, `Ola_FaceDetector_ProcessImage`, `Ola_FaceDetector_RotatePreviewPoints` |
| `8045b164` | `Ola_Rect_SetRect` | 24 |  | — | — |
| `8045b17c` | `Ola_Time_IsSameDay` | 40 |  | — | `DscRecogApp_StoreToPreviewDb` |
| `8045b1a4` | `Ola_Time_IsLeapYear` | 96 |  | — | `Ola_DateTime_GetDayCountInMonth`, `Ola_Time_Gmtime_r`, `Ola_Time_Mktime`, `Ola_DateTime_ConvertToTimet`, `Ola_DateTime_ConvertFromTimet` |
| `8045b204` | `Ola_DateTime_GetDayCountInMonth` | 92 | Dati: `DAYS_PER_MONTH` | `Ola_Time_IsLeapYear` | — |
| `8045b260` | `Ola_Time_Gmtime_r` | 460 | Dati: `DAYS_PER_MONTH` | `Ola_Time_IsLeapYear` | `Ola_Time_Localtime_r` |
| `8045b42c` | `Ola_Time_Mktime` | 260 | Dati: `DAYS_PER_MONTH` | `Ola_Time_IsLeapYear` | — |
| `8045b530` | `Ola_Time_Localtime_r` | 80 |  | `Ola_Time_Tzset_r`, `Ola_Time_Gmtime_r` | — |
| `8045b580` | `Ola_DateTime_ConvertToTimet` | 292 | Dati: `DAYS_PER_MONTH` | `Ola_Time_IsLeapYear` | — |
| `8045b6a4` | `Ola_DateTime_ConvertFromTimet` | 396 | Dati: `DAYS_PER_MONTH` | `Ola_Time_IsLeapYear` | — |
| `8045b830` | `Ola_Util_SwapInt` | 20 |  | — | `FaceDetector_StepFindFace_FD`, `FaceDetector_StepFindFace_PD` |
| `8045b844` | `Ola_Util_SwapTime` | 20 |  | — | — |
| `8045b858` | `Ola_Util_Itoa` | 216 |  | — | `Ola_Log_WriteNumArray` |
| `8045b930` | `Ola_Util_Atoi` | 196 |  | — | `Ola_File_GetMemFileAddress` |
| `8045b9f4` | `Ola_Util_Srand` | 8 | Breve; unica chiamata a `Ola_Engine_SetRandSeed` | `Ola_Engine_SetRandSeed` | — |
| `8045b9fc` | `Ola_Util_Rand` | 88 |  | `Ola_Engine_GetRandSeed`, `Ola_Engine_SetRandSeed` | `newSnow`, `Ola_FaceFilter_Snow` |
| `8045ba54` | `Ola_Util_Toupper` | 24 |  | — | — |
| `8045ba6c` | `Ola_Util_Tolower` | 24 |  | — | — |
