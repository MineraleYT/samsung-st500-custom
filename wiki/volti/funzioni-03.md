# Volti: funzioni, parte 3 di 4

[Inizio](../README.md) · [Volti](README.md) · [precedente](funzioni-02.md) · [successiva](funzioni-04.md)

## Motore di riconoscimento volti (Ola, FR\_Engine) (continua)

238 funzioni, da `8045ba84` a `80470830`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8045ba84` | `Ola_Util_BzeroMp` | 192 |  | — | `FR_Engine_SyncDb`, `FaceDetector_Create`, `Ola_FaceDetector_Create`, `fr_Affine_2DPCA_40_48_bi`, `image2LBP8_1_Reco` +12 |
| `8045bb44` | `Ola_Util_MemsetMp` | 100 |  | `Ola_Util_BzeroMp` | `KF1D64f_Init`, `KF2D64f_Init`, `KF1D32i_Init` |
| `8045bba8` | `Ola_Util_MemcpyMp` | 172 |  | — | `Snprintf_WriteString`, `Ola_Engine_Create`, `Ola_Mem_Realloc` |
| `8045bc54` | `Ola_Util_MemcmpMp` | 48 |  | — | — |
| `8045bc84` | `Ola_Util_StrlenMp` | 36 |  | — | `Ola_Log_WriteNumArray`, `Ola_Util_Snprintf`, `Ola_Bitmap_DrawString`, `Ola_Engine_SetLogDirectory`, `Ola_Engine_SetUserDirectory` |
| `8045bca8` | `Ola_Util_Strcm` | 52 |  | — | — |
| `8045bcdc` | `Ola_Util_StrcpyMp` | 56 |  | — | `Ola_File_Open`, `Ola_Log_WriteNumArray`, `Ola_Engine_SetLogDirectory`, `Ola_Engine_SetUserDirectory`, `Ola_DscRecogApp_SetBaseDirectory` |
| `8045bd14` | `Ola_Util_StrcmpMp` | 168 |  | — | — |
| `8045bdbc` | `Ola_Log_WriteNumArray` | 212 |  | `Ola_Util_StrcpyMp`, `Ola_Util_StrlenMp`, `Ola_Util_Itoa`, `Ola_Log_WriteStr` | `Ola_Log_WriteNum1`, `Ola_Log_WriteNum2`, `Ola_Log_WriteNum3`, `Ola_Log_WriteNum4` |
| `8045be90` | `Ola_Log_WriteNum1` | 36 | Breve; unica chiamata a `Ola_Log_WriteNumArray` | `Ola_Log_WriteNumArray` | `Ola_FaceDetector_ProcessPreview`, `Ola_Engine_Destroy`, `Ola_Engine_GetInstance`, `Ola_Mem_Malloc`, `Ola_DscRecogApp_RegisterPreview` +4 |
| `8045beb4` | `Ola_Log_WriteNum2` | 40 | Breve; unica chiamata a `Ola_Log_WriteNumArray` | `Ola_Log_WriteNumArray` | `Ola_FaceDetector_ProcessPreview` |
| `8045bedc` | `Ola_Log_WriteNum3` | 44 | Breve; unica chiamata a `Ola_Log_WriteNumArray` | `Ola_Log_WriteNumArray` | — |
| `8045bf08` | `Ola_Log_WriteNum4` | 52 |  | `Ola_Log_WriteNumArray` | — |
| `8045bf3c` | `Ola_Log_DumpHex` | 196 | Dati: `dec2hex.3` | `Ola_Log_WriteStr` | — |
| `8045c000` | `Snprintf_WriteString` | 120 |  | `Ola_Util_MemcpyMp` | `Ola_Util_Snprintf` |
| `8045c078` | `Snprintf_WriteSpace` | 76 |  | — | `Ola_Util_Snprintf` |
| `8045c0c4` | `Ola_Util_Snprintf` | 1460 | Dati: `aPrefix.2`, `fmtinfo`, `aDigits.1` +1 | `Snprintf_WriteString`, `Ola_Util_StrlenMp`, `Snprintf_WriteSpace` | `Ola_Util_SnprintfInt6`, `Ola_Util_SnprintfInt5`, `Ola_Util_SnprintfInt4`, `Ola_Util_SnprintfInt3`, `Ola_Util_SnprintfInt2` +1 |
| `8045c678` | `Ola_Util_SnprintfInt6` | 80 |  | `Ola_Util_Snprintf` | `Ola_Log_WriteInt6` |
| `8045c6c8` | `Ola_Log_WriteInt6` | 80 |  | `Ola_Util_SnprintfInt6`, `Ola_Log_WriteStr` | `Ola_DscRecogApp_DumpFrDb`, `Ola_DscRecogApp_DumpPreviewDb` |
| `8045c718` | `Ola_Util_SnprintfInt5` | 72 |  | `Ola_Util_Snprintf` | `Ola_Log_WriteInt5` |
| `8045c760` | `Ola_Log_WriteInt5` | 72 |  | `Ola_Util_SnprintfInt5`, `Ola_Log_WriteStr` | `FR_Engine_PublishPreviewResult`, `Ola_DscRecogApp_DumpPreviewDb` |
| `8045c7a8` | `Ola_Util_SnprintfInt4` | 64 |  | `Ola_Util_Snprintf` | `Ola_ByteImage_WriteData`, `Ola_ByteImage_ReadData`, `Ola_Log_WriteInt4` |
| `8045c7e8` | `Ola_Log_WriteInt4` | 64 |  | `Ola_Util_SnprintfInt4`, `Ola_Log_WriteStr` | `FR_Engine_Create`, `FR_Engine_ModifyManualEntry`, `FE_Engine_DetectFacesImage`, `FE_Engine_ApplyEffector`, `DscRecogApp_GetMatchedCluster` +3 |
| `8045c828` | `Ola_Util_SnprintfInt3` | 56 |  | `Ola_Util_Snprintf` | `Ola_Log_WriteInt3` |
| `8045c860` | `Ola_Log_WriteInt3` | 56 |  | `Ola_Util_SnprintfInt3`, `Ola_Log_WriteStr` | `FR_Engine_Create`, `FR_Engine_Destroy`, `FR_Engine_PreprocessRegistration`, `FE_Engine_Create`, `FE_Engine_DetectFacesPreview` +5 |
| `8045c898` | `Ola_Util_SnprintfInt2` | 48 | Breve; unica chiamata a `Ola_Util_Snprintf` | `Ola_Util_Snprintf` | `Ola_File_CreateMemFileName`, `Ola_Log_WriteInt2`, `Ola_DscRecogApp_GetTotalFacesPosition`, `DscRecogApp_GetFullPath`, `Ola_DscRecogApp_OverlayResult` |
| `8045c8c8` | `Ola_Log_WriteInt2` | 52 |  | `Ola_Util_SnprintfInt2`, `Ola_Log_WriteStr` | `FR_Engine_CheckDbOffline`, `FR_Engine_PublishPreviewResult`, `FR_Engine_ProcessAutoRegistration`, `FR_Engine_ProcessManualRegistration`, `Ola_DscRecogApp_Create` +14 |
| `8045c8fc` | `Ola_Util_SnprintfInt1` | 40 | Breve; unica chiamata a `Ola_Util_Snprintf` | `Ola_Util_Snprintf` | `Ola_Log_WriteInt1`, `Ola_DscRecogApp_DumpPreviewDb` |
| `8045c924` | `Ola_Log_WriteInt1` | 48 |  | `Ola_Util_SnprintfInt1`, `Ola_Log_WriteStr` | `FR_Engine_Create`, `FR_Engine_Init`, `FR_Engine_CheckDbOffline`, `FR_Engine_PublishPreviewResult`, `FR_Engine_ProcessAutoRegistration` +18 |
| `8045c954` | `Ola_Color_GetRgb565` | 36 |  | — | `Ola_Bitmap_Plot`, `Ola_Bitmap_DrawVLine`, `Ola_Bitmap_DrawHLine`, `Ola_Bitmap_DrawRect`, `Ola_Bitmap_DrawString` +1 |
| `8045c978` | `Ola_Color_GetY` | 72 |  | — | `Ola_Color_GetYUV`, `Ola_Bitmap_Overlay` |
| `8045c9c0` | `Ola_Color_GetUV` | 124 |  | — | `Ola_Color_GetYUV`, `Ola_Bitmap_Overlay` |
| `8045ca3c` | `Ola_Color_GetYUV` | 64 |  | `Ola_Color_GetY`, `Ola_Color_GetUV` | `Ola_Bitmap_Plot`, `Ola_Bitmap_DrawVLine`, `Ola_Bitmap_DrawHLine`, `Ola_Bitmap_DrawString`, `Ola_Bitmap_FillRect` |
| `8045ca7c` | `Ola_Color_ConvertYuvToRgb565L` | 256 |  | — | via puntatore: `Ola_Bitmap_ConvertYuvToRgb` |
| `8045cb7c` | `Ola_Color_ConvertYuvToRgb888` | 232 |  | — | `Ola_Bitmap_ConvertYuvToRgb` |
| `8045cc64` | `Ola_Color_ConvertYuvToBgr888` | 232 |  | — | `Ola_Bitmap_ConvertYuvToRgb` |
| `8045cd4c` | `Ola_Color_ConvertYuvToBgr8880` | 236 |  | — | — |
| `8045ce38` | `Ola_Color_ConvertYuvToBgr0888` | 236 |  | — | — |
| `8045cf24` | `Ola_Color_ConvertRgb888ToYuv` | 180 |  | — | `Ola_Bitmap_ConvertRgbToYuv` |
| `8045cfd8` | `Ola_Color_ConvertBgr888ToYuv` | 180 |  | — | `Ola_Bitmap_ConvertRgbToYuv` |
| `8045d08c` | `Ola_Color_ConvertRgb565LToYuv` | 208 |  | — | via puntatore: `Ola_Bitmap_ConvertRgbToYuv` |
| `8045d15c` | `Ola_Color_ConvertBgr8880ToYuv` | 180 |  | — | — |
| `8045d210` | `Ola_Color_ConvertBgr0888ToYuv` | 180 |  | — | — |
| `8045d2c4` | `Ola_Color_ConvertRgb888ToBgr888` | 20 |  | — | — |
| `8045d2d8` | `Ola_Color_ConvertRgb888ToBgr0888` | 24 |  | — | — |
| `8045d2f0` | `Ola_Color_ConvertRgb888ToBgr8880` | 24 |  | — | via puntatore: `Ola_Bitmap_ConvertRgbToRgb` |
| `8045d308` | `Ola_Color_ConvertRgb888ToRgb565L` | 48 |  | — | via puntatore: `Ola_Bitmap_ConvertRgbToRgb` |
| `8045d338` | `Ola_Color_ConvertRgb565LToRgb888` | 48 |  | — | `Ola_Bitmap_ConvertRgbToRgb` |
| `8045d368` | `Ola_Color_ConvertRgb565LToBgr888` | 52 |  | — | via puntatore: `Ola_Bitmap_ConvertRgbToRgb` |
| `8045d39c` | `Ola_Bitmap_Plot` | 628 |  | `Ola_Color_GetRgb565`, `Ola_Color_GetYUV` | `Ola_DscRecogApp_OverlayResult` |
| `8045d610` | `Ola_Bitmap_DrawVLine` | 780 |  | `Ola_Color_GetYUV`, `Ola_Color_GetRgb565` | `Ola_Bitmap_DrawRect` |
| `8045d91c` | `Ola_Bitmap_DrawHLine` | 764 |  | `Ola_Color_GetYUV`, `Ola_Color_GetRgb565` | `Ola_Bitmap_DrawRect` |
| `8045dc18` | `Ola_Bitmap_DrawRect` | 1692 |  | `Ola_Color_GetRgb565`, `Ola_Bitmap_DrawVLine`, `Ola_Bitmap_DrawHLine`, `Ola_Image_GetImagePointer`, `Ola_Image_ReleaseImagePointer` | `Ola_DscRecogApp_OverlayResult` |
| `8045e2b4` | `Ola_Bitmap_DrawString` | 1708 | Dati: `Ola_Font_EngFont` | `Ola_Util_StrlenMp`, `Ola_Color_GetYUV`, `Ola_Color_GetRgb565`, `Ola_Image_GetImagePointer`, `Ola_Image_ReleaseImagePointer` | `Ola_DscRecogApp_OverlayResult` |
| `8045e960` | `Ola_Bitmap_FillRect` | 1556 |  | `Ola_Color_GetYUV`, `Ola_Color_GetRgb565` | — |
| `8045ef74` | `Ola_Bitmap_DrawBitmap` | 288 |  | `memcpy` | — |
| `8045f094` | `Ola_Bitmap_Crop` | 1260 |  | `Ola_Image_GetImagePointer`, `Ola_Image_ReleaseImagePointer`, `memcpy` | `FR_Engine_MakeFacenail` |
| `8045f580` | `Ola_Bitmap_SetBuffer` | 288 |  | `Ola_Engine_Malloc` | — |
| `8045f6a0` | `Ola_Bitmap_Destroy` | 76 |  | `Ola_Engine_Free` | — |
| `8045f6ec` | `Ola_Bitmap_ConvertRgbToYuv` | 1028 | Chiama tramite puntatore | `Ola_Color_ConvertRgb888ToYuv`, `Ola_Color_ConvertBgr888ToYuv` | `Ola_Bitmap_ConvertFormat` |
| `8045faf0` | `Ola_Bitmap_ConvertYuvToRgb` | 1256 | Chiama tramite puntatore | `Ola_Color_ConvertYuvToRgb888`, `Ola_Color_ConvertYuvToBgr888` | `Ola_Bitmap_ConvertFormat` |
| `8045ffd8` | `Ola_Bitmap_ConvertRgbToRgb` | 484 |  | `Ola_Color_ConvertRgb565LToRgb888` | `Ola_Bitmap_ConvertFormat` |
| `804601bc` | `Ola_Bitmap_ConvertFormat` | 124 |  | `Ola_Bitmap_ConvertYuvToRgb`, `Ola_Bitmap_ConvertRgbToRgb`, `Ola_Bitmap_ConvertRgbToYuv` | — |
| `80460238` | `Ola_Bitmap_AdjustContrast` | 472 |  | `Ola_Image_GetImagePointer`, `Ola_Image_ReleaseImagePointer` | — |
| `80460410` | `Ola_Bitmap_AdjustBrightness` | 424 |  | `Ola_Image_GetImagePointer`, `Ola_Image_ReleaseImagePointer` | — |
| `804605b8` | `Ola_Bitmap_InvertImage` | 256 |  | `Ola_Image_GetImagePointer`, `Ola_Image_ReleaseImagePointer` | — |
| `804606b8` | `Ola_Bitmap_GrayScale` | 444 |  | `memset`, `Ola_Image_GetImagePointer`, `Ola_Image_ReleaseImagePointer` | — |
| `80460874` | `Ola_Bitmap_GetChannel` | 160 |  | — | `Ola_ByteImage_Load1overMax`, `Ola_Bitmap_Resize`, `Ola_Bitmap_Clone`, `Ola_Bitmap_Padding`, `Ola_Bitmap_Blur` |
| `80460914` | `Ola_Bitmap_Resize` | 752 |  | `Ola_Image_GetImagePointer`, `Ola_Bitmap_GetChannel`, `Ola_Image_ReleaseImagePointer` | — |
| `80460c04` | `Ola_Bitmap_ColorBalance` | 440 |  | `Ola_Image_GetImagePointer`, `Ola_Image_ReleaseImagePointer` | — |
| `80460dbc` | `Ola_Bitmap_Rotate` | 3684 |  | `Ola_Image_GetImagePointer`, `Ola_Image_ReleaseImagePointer` | — |
| `80461c20` | `Ola_Bitmap_Overlay` | 2260 |  | `Ola_Image_GetImagePointer`, `Ola_Color_GetY`, `Ola_Color_GetUV`, `Ola_Image_ReleaseImagePointer` | — |
| `804624f4` | `Ola_Bitmap_Clone` | 264 |  | `Ola_Bitmap_GetChannel`, `Ola_Engine_Malloc`, `memcpy`, `Ola_Engine_Free` | — |
| `804625fc` | `Ola_Bitmap_Padding` | 312 |  | `Ola_Bitmap_GetChannel`, `Ola_Engine_Calloc`, `memcpy` | — |
| `80462734` | `Ola_Bitmap_Blur` | 1764 |  | `Ola_Bitmap_GetChannel`, `Ola_Image_GetImagePointer`, `Ola_Image_ReleaseImagePointer`, `Ola_Engine_Free`, `Ola_Engine_Malloc` +1 | `Ola_FaceFilter_OutFocusing` |
| `80462e18` | `Ola_Engine_Create` | 268 | Chiama tramite puntatore | `Ola_Util_BzeroMp`, `Ola_Util_MemcpyMp`, `Ola_Engine_SetupParams`, `Ola_Engine_RegisterApp`, `Ola_Mem_Initialize` | `FR_Engine_Create`, `FE_Engine_Create` |
| `80462f24` | `Ola_Engine_Abort` | 24 |  | — | — |
| `80462f3c` | `Ola_Engine_FinalizeAbortion` | 16 |  | — | — |
| `80462f4c` | `Ola_Engine_SetDebugLevel` | 16 |  | — | — |
| `80462f5c` | `Ola_Engine_UnlockAllocator` | 8 |  | — | `Ola_Engine_Realloc`, `Ola_Engine_Free`, `Ola_Engine_Malloc` |
| `80462f64` | `Ola_Engine_GetFreeMemory` | 16 |  | — | — |
| `80462f74` | `Ola_Engine_GetUsedMemory` | 8 |  | — | — |
| `80462f7c` | `Ola_Engine_GetPeakMemory` | 8 |  | — | `Ola_DscRecogApp_Destroy` |
| `80462f84` | `Ola_Engine_GetUserDirectory` | 8 |  | — | — |
| `80462f8c` | `Ola_Engine_SetLogDirectory` | 88 |  | `Ola_Util_StrlenMp`, `Ola_Util_StrcpyMp` | `Ola_Engine_SetupParams`, `Ola_Engine_SetBaseDirectory` |
| `80462fe4` | `Ola_Engine_SetUserDirectory` | 88 |  | `Ola_Util_StrlenMp`, `Ola_Util_StrcpyMp` | `Ola_Engine_SetupParams`, `Ola_Engine_SetBaseDirectory` |
| `8046303c` | `Ola_Engine_SetBaseDirectory` | 80 |  | `Ola_Engine_SetUserDirectory`, `Ola_Engine_SetLogDirectory` | — |
| `8046308c` | `Ola_Engine_GetLogDirectory` | 8 |  | — | — |
| `80463094` | `Ola_Engine_GetVersion` | 12 | Testi: `build Jul 23 2009, 12:52:42` | — | — |
| `804630a0` | `Ola_Engine_LockAllocator` | 68 |  | `Ola_Time_Sleep` | `Ola_Engine_Realloc`, `Ola_Engine_Free`, `Ola_Engine_Malloc` |
| `804630e4` | `Ola_Engine_Realloc` | 184 | Testi: `realloc is called, but not supported.` | `Ola_Engine_LockAllocator`, `Ola_Mem_Realloc`, `Ola_Engine_UnlockAllocator`, `Ola_Log_WriteStr` | — |
| `8046319c` | `Ola_Engine_Free` | 128 | Chiama tramite puntatore | `Ola_Engine_LockAllocator`, `Ola_Mem_Free`, `Ola_Engine_UnlockAllocator` | `FR_Engine_Destroy`, `FR_Engine_GetPhotosOfPerson`, `FR_Engine_SyncDb`, `FE_Engine_Destroy`, `free_data` +43 |
| `8046321c` | `Ola_Engine_Malloc` | 136 | Chiama tramite puntatore | `Ola_Engine_LockAllocator`, `Ola_Mem_Malloc`, `Ola_Engine_UnlockAllocator` | `FR_Engine_GetPhotosOfPerson`, `FR_Engine_SyncDb`, `malloc_data`, `ffd_load_OlaAdaStrong_FromHeader_iS10`, `OlaFFD_Init_FromHeader_iS10` +34 |
| `804632a4` | `Ola_Engine_Calloc` | 76 |  | `Ola_Engine_Malloc`, `Ola_Util_BzeroMp` | `FR_Engine_Create`, `FR_Engine_SyncDb`, `FE_Engine_Create`, `FaceFeatureAnalyzer_Create`, `Ola_File_Seek` +5 |
| `804632f0` | `Ola_Engine_GetRandSeed` | 8 |  | — | `Ola_Util_Rand` |
| `804632f8` | `Ola_Engine_SetRandSeed` | 8 |  | — | `Ola_Util_Srand`, `Ola_Util_Rand` |
| `80463300` | `Ola_Engine_RegisterUidEntry` | 96 |  | — | `Ola_Engine_RegisterApp` |
| `80463360` | `Ola_Engine_RegisterInstance` | 72 |  | — | `FaceFeatureDetector_Create`, `EyeDetector_Create`, `Ola_FaceDetector_Create`, `FaceFeatureAnalyzer_Create` |
| `804633a8` | `Ola_Engine_IsUidRegistered` | 100 |  | — | `FaceFeatureDetector_Create`, `EyeDetector_Create`, `Ola_FaceDetector_Create`, `FaceFeatureAnalyzer_Create`, `Ola_Engine_FreeInstance` +2 |
| `8046340c` | `Ola_Engine_FreeInstance` | 124 | Chiama tramite puntatore | `Ola_Engine_IsUidRegistered` | `EyeDetector_Destroy`, `Ola_Engine_Destroy` |
| `80463488` | `Ola_Engine_Destroy` | 192 | Testi: `Failed to free all allocated memory, amount =` | `Ola_Engine_FreeInstance`, `Ola_Mem_Finalize`, `Ola_Log_WriteNum1` | `FR_Engine_Create`, `FR_Engine_Destroy`, `FE_Engine_Create`, `FE_Engine_Destroy` |
| `80463548` | `Ola_Engine_IsUidCreated` | 60 |  | — | `FaceFeatureDetector_Create`, `FaceFeatureDetector_Destroy`, `EyeDetector_Create`, `EyeDetector_Destroy`, `Ola_FaceDetector_Create` +3 |
| `80463584` | `Ola_Engine_GetInstance` | 164 | Testi: `Error on creating instance :` | `Ola_Engine_IsUidRegistered`, `Ola_Log_WriteNum1` | `FR_Engine_Create`, `FE_Engine_DetectFacesPreview`, `FE_Engine_DetectFacesImage`, `FaceFeatureDetector_Create`, `EyeDetector_Create` +14 |
| `80463628` | `Ola_Engine_UnregisterInstance` | 112 |  | `Ola_Engine_IsUidRegistered` | `FaceFeatureDetector_Destroy`, `EyeDetector_Destroy`, `Ola_FaceDetector_Destroy`, `FaceFeatureAnalyzer_Destroy` |
| `80463698` | `Ola_Engine_InitPeakMem` | 8 |  | — | — |
| `804636a0` | `Ola_Mem_Malloc` | 1416 | Testi: `Malloc error for size` | `Ola_Log_WriteNum1` | `Ola_Engine_Malloc`, `Ola_Mem_Realloc` |
| `80463c28` | `Ola_Mem_Free` | 616 |  | — | `Ola_Engine_Free`, `Ola_Mem_Realloc` |
| `80463e90` | `Ola_Mem_Realloc` | 1016 |  | `Ola_Mem_Malloc`, `Ola_Util_MemcpyMp`, `Ola_Mem_Free` | `Ola_Engine_Realloc` |
| `80464288` | `Ola_Mem_Initialize` | 104 |  | — | `Ola_Engine_Create` |
| `804642f0` | `Ola_Mem_Finalize` | 16 |  | — | `Ola_Engine_Destroy` |
| `80464300` | `Ola_Math_Log10000` | 124 | Dati: `Ola_LogTable` | — | — |
| `8046437c` | `Ola_Math_Devide` | 36 |  | — | — |
| `804643a0` | `Ola_Math_Sqrt` | 88 |  | — | `Ola_FaceDetector_ProcessPreview`, `Ola_Point_Dist` |
| `804643f8` | `Ola_Math_SinS` | 200 | Dati: `Ola_Math_CosSTable` | — | `rotation_degree`, `Ola_FaceDetector_ScalePublicPoints`, `Ola_FaceDetector_ScalePreviewPoints`, `Ola_ByteImage_RotateVersatile`, `Ola_Point_Rotate` |
| `804644c0` | `Ola_Math_CosS` | 200 | Dati: `Ola_Math_CosSTable` | — | `rotation_degree`, `Ola_FaceDetector_ScalePublicPoints`, `Ola_FaceDetector_ScalePreviewPoints`, `Ola_ByteImage_RotateVersatile`, `Ola_Point_Rotate` |
| `80464588` | `Ola_Math_ArcTan` | 268 | Dati: `Ola_Math_TanSTable` | — | `Ola_FaceDetector_ProcessPreview`, `Ola_FaceDetector_ScalePublicPoints`, `Ola_FaceDetector_ScalePreviewPoints` |
| `80464694` | `Ola_Math_SquareInt` | 52 | Dati: `OLA_MATH_SQUARE_TABLE` | — | — |
| `804646c8` | `Ola_Math_SquareRoot` | 200 | Dati: `OLA_MATH_SQUARE_TABLE` | — | — |
| `80464790` | `Ola_DscRecogApp_GetVersion` | 12 | Dati: `Ola_DscRecogApp_Version` | — | `FR_Engine_GetVersion` |
| `8046479c` | `Ola_DscRecogApp_Create` | 264 | Testi: `Ola_DscRecogApp_Create: dri=%d, eng=%d`, `OlaDscRecogApp: Error in allocating buffer for f…` | `Ola_Engine_Calloc`, `Ola_Log_WriteInt2`, `FaceFeatureAnalyzer_Create`, `FaceAligner_Create`, `Ola_Engine_Malloc` +2 | `FR_Engine_Create` |
| `804648a4` | `Ola_DscRecogApp_SetMaxRecognizableFaces` | 28 |  | — | `Ola_DscRecogApp_Init` |
| `804648c0` | `Ola_DscRecogApp_ClearDetectedFaces` | 76 |  | `Ola_Engine_GetInstance`, `Ola_FaceDetector_ClearDetectedFaces` | `FR_Engine_PreprocessRegistration` |
| `8046490c` | `Ola_DscRecogApp_Destroy` | 176 | Testi: `Ola_DscRecogApp_Destroy: Peak memory usage was %…` | `Ola_Engine_GetPeakMemory`, `Ola_Log_WriteInt1`, `FaceFeatureAnalyzer_Destroy`, `FaceAligner_Destroy`, `Ola_ByteImage_Destroy` +1 | `FR_Engine_Destroy` |
| `804649bc` | `Ola_DscRecogApp_InitPreview` | 176 |  | `Ola_Engine_GetInstance`, `Ola_FaceDetector_InitPreviewDetector`, `Ola_FaceDetector_SetParam` | `Ola_DscRecogApp_Init` |
| `80464a6c` | `Ola_DscRecogApp_SetBaseDirectory` | 8 | Breve; unica chiamata a `Ola_Util_StrcpyMp` | `Ola_Util_StrcpyMp` | `FR_Engine_Create` |
| `80464a74` | `Ola_DscRecogApp_GetTotalFacesPosition` | 56 | Testi: `frdb.db`, `%s%s` | `Ola_Util_SnprintfInt2` | `FR_Engine_CheckDbOffline` |
| `80464aac` | `DscRecogApp_AdjustLevel` | 384 |  | — | `Ola_DscRecogApp_PublishPreviewResult` |
| `80464c2c` | `Ola_DscRecogApp_PublishPreviewResult` | 240 |  | `DscRecogApp_AdjustLevel` | `FR_Engine_PublishPreviewResult`, `Ola_DscRecogApp_OverlayResult` |
| `80464d1c` | `DscRecogApp_GetCluster` | 76 |  | — | `DscRecogApp_StoreToPreviewDb`, `Ola_DscRecogApp_ProcessPreviewRecogniti…`, `Ola_DscRecogApp_ProcessManualRegistrati…`, `Ola_DscRecogApp_ProcessImage` |
| `80464d68` | `DscRecogApp_GetScore` | 76 |  | — | `Ola_DscRecogApp_ProcessPreviewRecogniti…` |
| `80464db4` | `DscRecogApp_GetFaceInfo` | 84 |  | — | `Ola_DscRecogApp_PreprocessCapture`, `Ola_DscRecogApp_RegisterPreview` |
| `80464e08` | `DscRecogApp_AlignManualEntry` | 132 |  | — | `Ola_DscRecogApp_ProcessManualRegistrati…` |
| `80464e8c` | `DscRecogApp_CalculateScore` | 212 |  | — | `DscRecogApp_StoreToPreviewDb`, `Ola_DscRecogApp_ProcessManualRegistrati…`, `Ola_DscRecogApp_ModifyManualEntry`, `Ola_DscRecogApp_ProcessImage` |
| `80464f60` | `DscRecogApp_ReorderRanking` | 284 |  | `memset` | `DscRecogApp_StoreToPreviewDb`, `Ola_DscRecogApp_ProcessManualRegistrati…`, `Ola_DscRecogApp_ModifyManualEntry`, `Ola_DscRecogApp_ProcessImage` |
| `8046507c` | `DscRecogApp_GetNextVacantFrDataPos` | 196 |  | — | `DscRecogApp_StoreToFrDb`, `Ola_DscRecogApp_ProcessManualRegistrati…`, `Ola_DscRecogApp_ProcessImage` |
| `80465140` | `DscRecogApp_GetManualEntryRecord` | 264 |  | `Ola_Util_BzeroMp` | `Ola_DscRecogApp_ProcessManualRegistrati…` |
| `80465248` | `DscRecogApp_GetMatchedCluster` | 1056 | Testi: `dist=%d, same_person=%d, second dist: %d,  MAX_F…`, `if (!same_person ) {`, `if (!same_person && second_dist < MAX_FACE_FEAT…` | `Ola_Engine_Malloc`, `FaceFeatureAnalyzer_CalculateDistance`, `FaceFeatureAnalyzer_CheckSamePersonPrim…`, `Ola_Log_WriteInt4`, `Ola_Engine_Free` +2 | `Ola_DscRecogApp_ProcessPreviewRecogniti…`, `Ola_DscRecogApp_ProcessManualRegistrati…`, `Ola_DscRecogApp_ProcessImage` |
| `80465668` | `DscRecogApp_StoreToPreviewDb` | 692 | Testi: `StoreToPreviewDb: processing %d faces to store %…`, `toreToPreviewDb: processing %d faces to store %d…`, `DscRecogApp_StorePreviewDb: NULL db_record in %d…`. Dati: `_Z20M_EndianConvertSTR32Pvl` | `Ola_Time_IsSameDay`, `DscRecogApp_GetCluster`, `DscRecogApp_CalculateScore`, `DscRecogApp_ReorderRanking`, `Ola_Log_WriteInt2` +2 | `Ola_DscRecogApp_RegisterPreview`, `Ola_DscRecogApp_ProcessCapture` |
| `8046591c` | `DscRecogApp_GetFullPath` | 64 | Testi: `%s%s` | `Ola_Util_SnprintfInt2` | `DscRecogApp_WriteFrDbHeader`, `DscRecogApp_ReadFrDbHeader`, `DscRecogApp_ReadPreviewDbFile`, `DscRecogApp_WritePreviewDbFile`, `DscRecogApp_WriteIndexDbFile` +2 |
| `8046595c` | `DscRecogApp_CheckDbHeader` | 228 |  | `Ola_File_Read` | `DscRecogApp_ReadFrDbHeader`, `DscRecogApp_ReadPreviewDbFile` |
| `80465a40` | `DscRecogApp_WriteDbHeader` | 100 |  | `Ola_File_Write` | `DscRecogApp_WriteFrDbHeader`, `DscRecogApp_WritePreviewDbFile`, `DscRecogApp_WriteIndexDbFile` |
| `80465aa4` | `DscRecogApp_WriteFrDbHeader` | 268 | Testi: `frdb.db`, `Ola_DscRecogApp: Failed to open FrDb for writing…`, `Ola_DscRecogApp: Failed to write FrDB signature` +1 | `DscRecogApp_GetFullPath`, `Ola_File_Open`, `DscRecogApp_WriteDbHeader`, `Ola_File_Write`, `Ola_File_Close` +2 | `DscRecogApp_ReadFrDbHeader`, `Ola_DscRecogApp_ProcessCapture`, `Ola_DscRecogApp_ProcessManualRegistrati…`, `Ola_DscRecogApp_SyncFrDbFinalize`, `Ola_DscRecogApp_RemovePhoto` +1 |
| `80465bb0` | `DscRecogApp_ReadFrDbHeader` | 256 | Testi: `frdb.db`, `Ola_DscRecogApp: Failed to open FrDB for reading…`, `Ola_DscRecogApp: FrDB signature check failed` +1 | `DscRecogApp_GetFullPath`, `Ola_File_Open`, `DscRecogApp_CheckDbHeader`, `Ola_File_Read`, `Ola_File_Close` +3 | `Ola_DscRecogApp_Init`, `DscRecogApp_RebuildIndexDb`, `Ola_DscRecogApp_DumpFrDb`, `Ola_DscRecogApp_FullLoadFrDb` |
| `80465cb0` | `DscRecogApp_ReadPreviewDbFile` | 268 | Testi: `previewdb.db`, `Ola_DscRecogApp: Failed to open PreviewDB for re…`, `Ola_DscRecogApp: PreviewDB signature check faile…` +1 | `DscRecogApp_GetFullPath`, `Ola_File_Open`, `DscRecogApp_CheckDbHeader`, `Ola_File_Read`, `Ola_File_Close` +2 | `Ola_DscRecogApp_Init`, `Ola_DscRecogApp_RollbackPreviewDb` |
| `80465dbc` | `DscRecogApp_WritePreviewDbFile` | 264 | Testi: `previewdb.db`, `Ola_DscRecogApp: Failed to open PreviewDB for wr…`, `Ola_DscRecogApp: Failed to write PreviewDB signa…` +1 | `DscRecogApp_GetFullPath`, `Ola_File_Open`, `DscRecogApp_WriteDbHeader`, `Ola_File_Write`, `Ola_File_Close` +2 | `Ola_DscRecogApp_RegisterPreview`, `Ola_DscRecogApp_ProcessCapture`, `Ola_DscRecogApp_ProcessManualRegistrati…`, `Ola_DscRecogApp_ModifyManualEntry`, `DscRecogApp_DeletePreviewDbRecord` +1 |
| `80465ec4` | `DscRecogApp_WriteIndexDbFile` | 256 | Testi: `indexdb.db`, `Ola_DscRecogApp: Failed to open indexDB for writ…`, `Ola_DscRecogApp: Failed to write indexDb signatu…` +1 | `DscRecogApp_GetFullPath`, `Ola_File_Open`, `DscRecogApp_WriteDbHeader`, `Ola_File_Write`, `Ola_File_Close` +2 | `Ola_DscRecogApp_GetPersonList`, `Ola_DscRecogApp_ProcessManualRegistrati…`, `Ola_DscRecogApp_SyncFrDbFinalize`, `Ola_DscRecogApp_RemovePhoto`, `Ola_DscRecogApp_ProcessImage` |
| `80465fc4` | `DscRecogApp_ReadFrDbRecord` | 428 | Testi: `OlaDscRecogApp: Request to read frDb record from…`, `frdb.db`, `Ola_DscRecogApp: Failed to read FrDB record, ret…` +1 | `Ola_Log_WriteInt2`, `DscRecogApp_GetFullPath`, `Ola_File_Open`, `Ola_File_Seek`, `Ola_File_Read` +3 | `DscRecogApp_GetFrRecord`, `Ola_DscRecogApp_Init`, `Ola_DscRecogApp_DumpFrDb`, `Ola_DscRecogApp_FullLoadFrDb` |
| `80466170` | `DscRecogApp_GetFrRecord` | 132 |  | `DscRecogApp_ReadFrDbRecord` | `DscRecogApp_GetMatchedFrCluster`, `Ola_DscRecogApp_GetPersonList`, `DscRecogApp_WriteFrDbRecord`, `DscRecogApp_StoreToFrDb`, `Ola_DscRecogApp_ProcessManualRegistrati…` +3 |
| `804661f4` | `DscRecogApp_GetMatchedFrCluster` | 404 |  | `DscRecogApp_GetFrRecord`, `FaceFeatureAnalyzer_CalculateDistance` | `DscRecogApp_StoreToFrDb` |
| `80466388` | `Ola_DscRecogApp_Init` | 252 | Testi: `Ola_DscRecogApp_Init: Trying to load database..(…`, `Ola_DscRecogApp_Init: Fatal error: NULL engine`, `Ola_DscRecogApp_Init: succeeded in loading datab…` | `Ola_Log_WriteInt2`, `FaceFeatureAnalyzer_Init`, `FaceAligner_Init`, `DscRecogApp_ReadPreviewDbFile`, `DscRecogApp_ReadFrDbHeader` +4 | `FR_Engine_Init`, `Ola_DscRecogApp_GetManualEntry`, `Ola_DscRecogApp_GetNumManualEntry`, `Ola_DscRecogApp_GetPhotosOfPerson`, `Ola_DscRecogApp_GetPersonList` +20 |
| `80466484` | `Ola_DscRecogApp_GetManualEntry` | 220 |  | `Ola_DscRecogApp_Init` | `FR_Engine_GetManualEntry`, `DscRecogApp_RebuildIndexDb` |
| `80466560` | `DscRecogApp_RebuildIndexDb` | 1492 | Testi: `OlaDscRecogApp: Failed to read frDb, ret=%d`, `DscRecogApp_RebuildIndexDb: Ok to cluster %d fac…` | `DscRecogApp_ReadFrDbHeader`, `Ola_Log_WriteInt1`, `Ola_Engine_Calloc`, `Ola_Engine_Free`, `Ola_DscRecogApp_GetManualEntry` +1 | `Ola_DscRecogApp_GetPersonList`, `Ola_DscRecogApp_ProcessManualRegistrati…`, `Ola_DscRecogApp_SyncFrDbFinalize`, `Ola_DscRecogApp_RemovePhoto`, `Ola_DscRecogApp_ProcessImage` |
| `80466b34` | `Ola_DscRecogApp_GetNumManualEntry` | 132 |  | `Ola_DscRecogApp_Init` | `FR_Engine_GetNumManualEntry`, `Ola_DscRecogApp_ProcessPreviewRecogniti…`, `Ola_DscRecogApp_ProcessImage` |
| `80466bb8` | `Ola_DscRecogApp_ProcessPreviewRecognition` | 1756 | Testi: `Try to recognize trackingId=%d,%d, recogCycle=%d…` | `Ola_Engine_GetInstance`, `Ola_Log_WriteInt3`, `Ola_FaceDetector_ReprocessFace`, `Ola_ByteImage_Init`, `FaceAligner_AlignFace` +6 | `FR_Engine_ProcessPreviewRecognition`, `Ola_DscRecogApp_OverlayResult` |
| `80467294` | `Ola_DscRecogApp_GetPhotosOfPerson` | 228 |  | `Ola_DscRecogApp_Init` | `FR_Engine_GetPhotosOfPerson` |
| `80467378` | `Ola_DscRecogApp_GetPersonList` | 348 | Testi: `Ola_DscRecogApp_GetPersonList is called, dri=%d,…` | `Ola_Log_WriteInt2`, `DscRecogApp_GetFrRecord`, `DscRecogApp_RebuildIndexDb`, `DscRecogApp_WriteIndexDbFile`, `Ola_DscRecogApp_Init` +1 | `FR_Engine_GetPersonList` |
| `804674d4` | `Ola_DscRecogApp_PreprocessCapture` | 308 |  | `DscRecogApp_GetFaceInfo`, `Ola_DscRecogApp_Init` | `FR_Engine_PreprocessCapture`, `Ola_DscRecogApp_PreprocessRegistration` |
| `80467608` | `Ola_DscRecogApp_PreprocessRegistration` | 1092 | Testi: `Ola_DscRecogApp_PreprocessRegistration: matched …`, `Ola_DscRecogApp_PreprocessRegistration: picked c…` | `Ola_Engine_GetInstance`, `Ola_FaceDetector_InitPreviewDetector`, `Ola_FaceDetector_SetParam`, `Ola_FaceDetector_ProcessImage`, `Ola_ByteImage_Destroy` +10 | `FR_Engine_PreprocessRegistration` |
| `80467a4c` | `Ola_DscRecogApp_RegisterPreview` | 420 | Testi: `OlaDscRecogApp: Failed to save preview db file, …`, `StorePreviewDb failed` | `DscRecogApp_GetFaceInfo`, `Ola_DscRecogApp_Init`, `Ola_Time_Time`, `DscRecogApp_StoreToPreviewDb`, `DscRecogApp_WritePreviewDbFile` +2 | `FR_Engine_RegisterPreview` |
| `80467bf0` | `Ola_DscRecogApp_ProcessPreviewDetection` | 1540 | Testi: `>>>>>>> Assertion failed : processed count = %d,…`, `ERROR : no empty slot in face iamge pool`, `------ centered_id=%d (tr_id=%d), main_id=%d` | `Ola_Engine_GetInstance`, `Ola_FaceDetector_ProcessPreview`, `Ola_FaceDetector_GetPreviewFaceId`, `Ola_Log_WriteInt2`, `memcpy` +5 | `FR_Engine_ProcessPreviewDetection`, `Ola_DscRecogApp_OverlayResult` |
| `804681f4` | `Ola_DscRecogApp_OverlayResult` | 584 |  | `Ola_Engine_GetInstance`, `Ola_DscRecogApp_ProcessPreviewDetection`, `Ola_DscRecogApp_ProcessPreviewRecogniti…`, `Ola_DscRecogApp_PublishPreviewResult`, `Ola_FaceDetector_GetOsdScale` +4 | — |
| `8046843c` | `DscRecogApp_WriteFrDbRecord` | 284 | Testi: `frdb.db` | `DscRecogApp_GetFullPath`, `Ola_File_Open`, `Ola_File_Seek`, `DscRecogApp_GetFrRecord`, `Ola_File_Write` +2 | `DscRecogApp_StoreToFrDb`, `Ola_DscRecogApp_ProcessManualRegistrati…`, `Ola_DscRecogApp_ProcessImage` |
| `80468558` | `DscRecogApp_StoreToFrDb` | 1032 | Testi: `Ola_DscRecogApp: frDb full error in inserting %d…`, `to insert face %d`, `insert face %d` +2. Dati: `_ZN14MCAceDBHandler17diffResultForUintElPP17MCCursorNavigatorlPP11MIRecordSetP8MSTSort_Pl` | `DscRecogApp_GetNextVacantFrDataPos`, `Ola_Log_WriteInt1`, `DscRecogApp_GetMatchedFrCluster`, `DscRecogApp_GetFrRecord`, `DscRecogApp_WriteFrDbRecord` +2 | `Ola_DscRecogApp_ProcessCapture` |
| `80468960` | `Ola_DscRecogApp_ProcessCapture` | 356 | Testi: `StorePreviewDb failed`, `StoreFrDb failed`, `OlaDscRecogApp: Failed to save preview db file, …` | `Ola_Time_Time`, `DscRecogApp_StoreToPreviewDb`, `DscRecogApp_WritePreviewDbFile`, `DscRecogApp_StoreToFrDb`, `Ola_Log_WriteNum1` +2 | `FR_Engine_ProcessCapture`, `Ola_DscRecogApp_ProcessAutoRegistration` |
| `80468ac4` | `Ola_DscRecogApp_ProcessAutoRegistration` | 8 | Breve; unica chiamata a `Ola_DscRecogApp_ProcessCapture` | `Ola_DscRecogApp_ProcessCapture` | `FR_Engine_ProcessAutoRegistration` |
| `80468acc` | `Ola_DscRecogApp_ProcessManualRegistration` | 1436 | Testi: `Ola_DscRecogApp_ProcessManualRegistration: No ce…`, `Ola_DscRecogApp_ProcessManualRegistration: clust…`, `Ola_DscRecogApp_ProcessManualRegistration: rect …` +5. Dati: `_Z11M_GetFormatPcP11MSTDateTimeS_` | `Ola_Log_WriteInt2`, `DscRecogApp_GetMatchedCluster`, `Ola_Log_WriteInt1`, `DscRecogApp_GetManualEntryRecord`, `DscRecogApp_AlignManualEntry` +15 | `FR_Engine_ProcessManualRegistration` |
| `80469068` | `Ola_DscRecogApp_SyncFrDbStart` | 140 |  | `Ola_DscRecogApp_Init` | `FR_Engine_SyncDb` |
| `804690f4` | `Ola_DscRecogApp_SyncFrDbFinalize` | 100 |  | `DscRecogApp_WriteFrDbHeader`, `DscRecogApp_RebuildIndexDb`, `DscRecogApp_WriteIndexDbFile` | `FR_Engine_SyncDb` |
| `80469158` | `Ola_DscRecogApp_ModifyManualEntry` | 1036 |  | `DscRecogApp_CalculateScore`, `DscRecogApp_ReorderRanking`, `Ola_DscRecogApp_Init`, `DscRecogApp_WritePreviewDbFile` | `FR_Engine_ModifyManualEntry`, `FR_Engine_RemoveManualEntry`, `DscRecogApp_DeletePreviewDbRecord` |
| `80469564` | `DscRecogApp_DeletePreviewDbRecord` | 212 |  | `DscRecogApp_WritePreviewDbFile`, `Ola_DscRecogApp_ModifyManualEntry` | `Ola_DscRecogApp_SyncFrDbProcessFolder`, `Ola_DscRecogApp_RemovePhoto` |
| `80469638` | `Ola_DscRecogApp_SyncFrDbProcessFolder` | 444 |  | `DscRecogApp_DeletePreviewDbRecord` | `FR_Engine_SyncDb` |
| `804697f4` | `Ola_DscRecogApp_RemovePhoto` | 552 |  | `DscRecogApp_DeletePreviewDbRecord`, `Ola_DscRecogApp_Init`, `DscRecogApp_WriteFrDbHeader`, `DscRecogApp_RebuildIndexDb`, `DscRecogApp_WriteIndexDbFile` | `FR_Engine_RemovePhoto` |
| `80469a1c` | `Ola_DscRecogApp_PreprocessImage` | 596 |  | `Ola_Engine_GetInstance`, `Ola_FaceDetector_InitPreviewDetector`, `Ola_FaceDetector_SetParam`, `Ola_FaceDetector_ProcessImage`, `Ola_ByteImage_Init` +6 | `FR_Engine_PreprocessImage` |
| `80469c70` | `Ola_DscRecogApp_ProcessImage` | 1920 | Testi: `ProcessImage: processed face %d of %d/%d`, `rocessImage: processed face %d of %d/%d`, `Ola_DscRecogApp_ProcessImage: frDb full, failed …` +4 | `Ola_DscRecogApp_GetNumManualEntry`, `DscRecogApp_GetMatchedCluster`, `DscRecogApp_GetCluster`, `DscRecogApp_CalculateScore`, `DscRecogApp_ReorderRanking` +13 | `FR_Engine_ProcessImage` |
| `8046a3f0` | `Ola_DscRecogApp_GetPersonIndex` | 288 |  | `Ola_DscRecogApp_Init` | `FR_Engine_GetPersonIndex` |
| `8046a510` | `Ola_DscRecogApp_GetBrowsingIndex` | 280 |  | `Ola_DscRecogApp_Init` | `FR_Engine_GetBrowsingIndex` |
| `8046a628` | `Ola_DscRecogApp_GetBrowsingPhoto` | 188 |  | `Ola_DscRecogApp_Init` | `FR_Engine_GetBrowsingPhoto` |
| `8046a6e4` | `Ola_DscRecogApp_GetNumBrowsingPhotos` | 88 |  | `Ola_DscRecogApp_Init` | `FR_Engine_GetNumBrowsingPhotos` |
| `8046a73c` | `Ola_DscRecogApp_GetTotalPhotos` | 88 |  | `Ola_DscRecogApp_Init` | `FR_Engine_GetTotalPhotos` |
| `8046a794` | `Ola_DscRecogApp_GetBrowsingIndexOfPerson` | 216 |  | `Ola_DscRecogApp_Init` | `FR_Engine_GetBrowsingIndexOfPerson` |
| `8046a86c` | `Ola_DscRecogApp_GetPersonOfBrowsingIndex` | 112 |  | `Ola_DscRecogApp_Init` | `FR_Engine_GetPersonOfBrowsingIndex` |
| `8046a8dc` | `Ola_DscRecogApp_RollbackPreviewDb` | 8 | Breve; unica chiamata a `DscRecogApp_ReadPreviewDbFile` | `DscRecogApp_ReadPreviewDbFile` | `FR_Engine_ModifyManualEntry` |
| `8046a8e4` | `Ola_DscRecogApp_DumpFrDb` | 464 | Testi: `Dumping FrDB -----------------------------------…`, `lastUpdatedTime = %u  numData = %d  maxClusterI…`, `----------------------------------------- End of…` | `DscRecogApp_ReadFrDbHeader`, `DscRecogApp_ReadFrDbRecord`, `Ola_Log_WriteStr`, `Ola_Log_WriteInt4`, `Ola_Log_WriteInt6` +2 | — |
| `8046aab4` | `Ola_DscRecogApp_DumpPreviewDb` | 340 | Testi: `Dumping PreviewDB ------------------------------…`, `lastUpdatedTime=%u  maxClusterId=%d  totalPhoto…`, `ranking=%d, score=%d, numFaces=%d %s` +3. Dati: `DscRecogApp_KDbFileMagic` | `Ola_Log_WriteStr`, `Ola_Log_WriteInt5`, `Ola_Log_WriteInt6`, `Ola_Util_SnprintfInt1`, `Ola_Log_WriteInt4` +1 | — |
| `8046ac08` | `Ola_DscRecogApp_FullLoadFrDb` | 404 | Testi: `Full load FrDB ---------------------------------…`, `----------------------------------------- End of…` | `DscRecogApp_ReadFrDbHeader`, `DscRecogApp_ReadFrDbRecord`, `Ola_Log_WriteStr`, `DscRecogApp_GetFrRecord`, `Ola_DscRecogApp_Init` | — |
| `8046ad9c` | `Ola_DscRecogApp_AnalyzePreviewDb` | 380 | Testi: `Analyzing PreviewDB ----------------------------…`, `In cluster %d (at %d)`, `------------------------------------------- End …` | `Ola_Log_WriteStr`, `Ola_Log_WriteInt2`, `FaceFeatureAnalyzer_CalculateDistance`, `Ola_Log_WriteInt1`, `Ola_DscRecogApp_Init` | — |
| `8046af18` | `Ola_DscRecogApp_GetEyePosition` | 52 |  | — | — |
| `8046af4c` | `Ola_DscRecogApp_GetClusterId` | 36 |  | — | — |
| `8046af70` | `FR_Device_Sleep` | 8 | Breve; unica chiamata a `_tx_thread_sleep` | `_tx_thread_sleep` | `FR_Engine_Destroy`, `FR_Engine_PreprocessRegistration`, `FR_Engine_ProcessAutoRegistration`, `FR_Engine_ProcessManualRegistration`, `FR_Engine_GetPersonList` +2 |
| `8046af78` | `FR_Device_Time` | 8 | Breve; unica chiamata a `time` | `time` | `Ola_Time_Time` |
| `8046af80` | `FR_Device_WriteLog` | 16 | Breve; unica chiamata a `Printf_B` | `Printf_B` | — |
| `8046af90` | `FR_Device_FileOpenReadOnly` | 8 | Breve; unica chiamata a `DirectFsFileOpen` | `DirectFsFileOpen` | `FR_Engine_CheckDbOffline`, `Ola_FileWrapper_OpenReadOnly` |
| `8046af98` | `FR_Device_FileOpenReadWrite` | 8 | Breve; unica chiamata a `DirectFsFileOpen` | `DirectFsFileOpen` | `Ola_FileWrapper_OpenReadWrite` |
| `8046afa0` | `FR_Device_FileClose` | 32 | Breve; unica chiamata a `DirectFsFileClose` | `DirectFsFileClose` | `FR_Engine_CheckDbOffline`, `Ola_FileWrapper_Close` |
| `8046afc0` | `FR_Device_FileRead` | 8 | Breve; unica chiamata a `DirectFsFileRead` | `DirectFsFileRead` | `FR_Engine_CheckDbOffline`, `Ola_FileWrapper_Read` |
| `8046afc8` | `FR_Device_FileWrite` | 44 | Breve; unica chiamata a `DirectFsFileWrite` | `DirectFsFileWrite` | `Ola_FileWrapper_Write` |
| `8046aff4` | `FR_Device_FileSeekTo` | 48 | Breve; unica chiamata a `DirectFsFileSeek` | `DirectFsFileSeek` | `FR_Engine_CheckDbOffline`, `Ola_FileWrapper_SeekTo` |
| `8046b024` | `FR_Device_FileSeekBy` | 108 |  | `DirectFsFileRelSeek`, `DirectFsFileTell` | `Ola_FileWrapper_SeekBy` |
| `8046b090` | `FR_Device_FileSeekEnd` | 60 |  | `DirectFsFileRelSeek`, `DirectFsFileTell` | `Ola_FileWrapper_SeekEnd` |
| `8046b0cc` | `FR_Device_FileTell` | 32 | Breve; unica chiamata a `DirectFsFileTell` | `DirectFsFileTell` | `Ola_FileWrapper_Tell` |
| `8046b0ec` | `Ola_FaceFilter_Distortion` | 8 | Restituisce sempre 0 | — | — |
| `8046b0f4` | `Ola_FaceFilterEngine_Init` | 60 |  | `Ola_Util_BzeroMp` | `Ola_FaceFilterEngine_Create` |
| `8046b130` | `Ola_FaceFilterEngine_Create` | 100 |  | `Ola_Engine_Malloc`, `Ola_FaceFilterEngine_Init` | `FE_Engine_Create` |
| `8046b194` | `Ola_FaceFilter_DestroySnow` | 28 | Breve; unica chiamata a `Ola_Engine_Free` | `Ola_Engine_Free` | `Ola_FaceFilterEngine_Destroy` |
| `8046b1b0` | `Ola_FaceFilterEngine_Destroy` | 180 |  | `Ola_Engine_Free`, `Ola_FaceFilter_DestroySnow` | `FE_Engine_Destroy` |
| `8046b264` | `Ola_FaceFilterEngine_SetFilter` | 240 |  | `Ola_Engine_GetInstance`, `Ola_FaceDetector_SetParam` | `FE_Engine_SetParam` |
| `8046b354` | `Ola_FaceFilter_GetMosaicFace` | 2616 |  | `Ola_ByteImage_SetSize`, `Ola_Image_GetImagePointer`, `Ola_Image_ReleaseImagePointer` | `Ola_FaceFilter_Mosaic` |
| `8046bd8c` | `Ola_FaceFilter_Mosaic` | 1568 |  | `myRectMargin`, `Ola_ByteImage_Init`, `Ola_FaceFilter_GetMosaicFace`, `Ola_Image_GetImagePointer`, `Ola_ByteImage_Destroy` +1 | `Ola_FaceFilterEngine_ApplyFilterAtRect` |
| `8046c3ac` | `newSnow` | 928 |  | `Ola_Util_Rand` | `Ola_FaceFilter_CreateSnow`, `Ola_FaceFilter_Snow` |
| `8046c74c` | `Ola_FaceFilter_CreateSnow` | 180 |  | `Ola_Engine_Calloc`, `newSnow` | `Ola_FaceFilterEngine_ApplyFilterAtRect` |
| `8046c800` | `Ola_FaceFilter_Snow` | 2212 | Testi: `nSnows = %d` | `Ola_Log_WriteInt1`, `Ola_Point_Rotate`, `Ola_Point_Move`, `Ola_Util_Rand`, `Ola_Image_GetImagePointer` +2 | `Ola_FaceFilterEngine_ApplyFilterAtRect` |
| `8046d0a4` | `Ola_FaceFilter_ConvertByteImageToBitmapRGB565` | 112 |  | — | — |
| `8046d114` | `merge_pixel_same` | 96 |  | — | `Ola_FaceFilter_EnlargeImageN_RGB` |
| `8046d174` | `merge_pixel_same888` | 92 |  | — | `Ola_FaceFilter_EnlargeImageN_RGB888` |
| `8046d1d0` | `merge_pixel` | 148 |  | — | — |
| `8046d264` | `SmoothImage_RGB0888` | 488 |  | — | — |
| `8046d44c` | `Ola_FaceFilter_Load1overN_RGB` | 664 |  | `Ola_ByteImage_SetSize`, `Ola_Image_GetImagePointer`, `Ola_Image_ReleaseImagePointer` | — |
| `8046d6e4` | `Ola_FaceFilter_EnlargeImageN_RGB` | 496 |  | `Ola_ByteImage_SetSize`, `merge_pixel_same` | — |
| `8046d8d4` | `Ola_FaceFilter_EnlargeImageN_RGB888` | 464 |  | `Ola_ByteImage_SetSize`, `merge_pixel_same888` | — |
| `8046daa4` | `Ola_FaceFilter_OutFocusing` | 1024 |  | `Ola_Image_GetImagePointer`, `Ola_Engine_Malloc`, `memcpy`, `Ola_Bitmap_Blur`, `myRectMargin` +1 | `Ola_FaceFilterEngine_ApplyFilterAtRect` |
| `8046dea4` | `SmoothImageRadial_YUV420NV21` | 8 | Restituisce sempre 0 | — | — |
| `8046deac` | `SmoothImage_Still_RGB0888` | 464 |  | — | — |
| `8046e07c` | `SmoothImage_Still_RGB888` | 392 |  | — | — |
| `8046e204` | `Ola_FaceFilter_OutFocusingYuv422YUYV` | 1628 | Testi: `Elapsed time %d, %d, %d` | `Ola_Image_GetImagePointer`, `Ola_Time_Clock`, `Ola_Log_WriteInt3`, `Ola_Image_ReleaseImagePointer` | `Ola_FaceFilter_Still_OutFocusing` |
| `8046e860` | `Ola_FaceFilter_Still_OutFocusing` | 980 |  | `Ola_Image_GetImagePointer`, `Ola_Engine_Malloc`, `memcpy`, `Ola_FaceFilter_OutFocusingYuv422YUYV`, `myRectMargin` +1 | `Ola_FaceFilterEngine_ApplyFilterAtRect` |
| `8046ec34` | `Ola_FaceFilterEngine_SetParam` | 116 | Chiama tramite puntatore | — | `FE_Engine_SetParam` |
| `8046eca8` | `Ola_FaceFilterEngine_ApplyFilterAtRect` | 1044 |  | `memset`, `Ola_Engine_GetInstance`, `Ola_Engine_Malloc`, `Ola_FaceFilter_Snow`, `Ola_FaceFilter_OutFocusing` +4 | `FE_Engine_ApplyEffector` |
| `8046f0bc` | `KF1D64f_Init` | 120 |  | `Ola_Util_MemsetMp` | — |
| `8046f134` | `mul_matvec_64f` | 224 |  | `__muldf3`, `__adddf3` | `KF1D64f_Filter`, `KF2D64f_Filter` |
| `8046f214` | `mul_matmat_64f` | 376 |  | `__muldf3`, `__adddf3` | `KF1D64f_Filter`, `KF2D64f_Filter` |
| `8046f38c` | `KF1D64f_Filter` | 1052 |  | `mul_matvec_64f`, `mul_matmat_64f`, `__muldf3`, `__adddf3`, `__subdf3` +1 | — |
| `8046f7a8` | `KF2D64f_Init` | 252 | Testi: `MbP?` | `Ola_Util_MemsetMp` | — |
| `8046f8a4` | `KF2D64f_Filter` | 3216 |  | `__muldf3`, `__adddf3`, `__subdf3`, `mul_matmat_64f`, `mul_matvec_64f` +1 | — |
| `80470534` | `KF1D32i_Init` | 92 |  | `Ola_Util_MemsetMp` | `Ola_FaceDetector_ProcessPreview` |
| `80470590` | `mul_matmat_32i` | 132 |  | — | `KF1D32i_Filter` |
| `80470614` | `KF1D32i_Filter` | 532 |  | `mul_matmat_32i` | `Ola_FaceDetector_ProcessPreview` |
| `80470828` | `KF2D32i_Init` | 8 | Vuota: non fa nulla | — | — |
| `80470830` | `KF2D32i_Filter` | 8 | Vuota: non fa nulla | — | — |

## Ritocco e rilevamento volti

19 funzioni, da `80712020` a `80712d48`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80712020` | `BD_Get_Blink_State` | 12 | Restituisce `gBlink_status` | — | `For_UI_BD_Get_Blink_State`, `For_UI_Get_FDINFO` |
| `8071202c` | `BD_Set_Blink_State` | 12 | Imposta `gBlink_status` | — | `BD_Blink_Check_Postprocessing`, `FD_Task` |
| `80712038` | `BD_Blink_Check_Postprocessing` | 228 |  | `FaceDetection_Capture`, `Get_Face_Info_Capture`, `BD_Set_Blink_State`, `FaceDetection_withImage` | `For_UI_BD_Postprocessing` |
| `8071211c` | `For_UI_BD_Get_Blink_State` | 8 | Breve; unica chiamata a `BD_Get_Blink_State` | `BD_Get_Blink_State` | `BD_Get_Blink_Result` |
| `80712124` | `For_UI_BD_Postprocessing` | 8 | Breve; unica chiamata a `BD_Blink_Check_Postprocessing` | `BD_Blink_Check_Postprocessing` | `BD_Postprocessing` |
| `8071212c` | `AutoFaceBeautifierFix` | 44 |  | `SDIC_Face_Beauty` | — |
| `80712158` | `FaceBeautifier` | 532 | Dati: `edit_height`, `edit_width` | `SDIC_Face_Beauty_FD` | `For_UI_Facebeauty_Postprocessing`, `For_PB_Facebeauty_processing` |
| `8071236c` | `For_UI_Facebeauty_Postprocessing` | 172 |  | `FaceDetection_Capture`, `Get_Face_Info_Capture`, `FaceBeautifier`, `FaceDetection_withImage` | `HceCaptureYUVManipulation`, `HCE_FD_cmd_msg_handler`, `FB_BeautyProcess` |
| `80712418` | `For_PB_Facebeauty_processing` | 108 | Dati: `Face_Info`, `preFrame_FaceInfo` | `FaceBeautifier` | `FR_Process` |
| `80712484` | `GetSortScore` | 264 |  | — | `SelectMainFace` |
| `8071258c` | `SelectMainFace` | 420 |  | `GetSortScore` | `Chg_FaceInfo`, `FaceDetection_Capture` |
| `80712730` | `FD_Run_status` | 12 | Restituisce `gFD_Task_status` | — | `SetEventFlag_FDTask`, `FD_Processing`, `For_UI_FD_init_uninit_Control`, `For_UI_FD_Control`, `FD_DrawWindow_Contror` +4 |
| `8071273c` | `saveDataToFile` | 116 |  | `DirectFsFileOpen`, `DirectFsFileWrite`, `DirectFsFileClose` | — |
| `807127b0` | `Get_YImageData` | 40 |  | — | `FaceDetection_Capture`, `FaceDetection_withImage`, `FD_Task` |
| `807127d8` | `Chg_FaceInfo` | 704 | Dati: `preFrame_FaceInfo`, `fdDetWidth`, `fdDetHeight` | `SelectMainFace` | `FaceDetection` |
| `80712a98` | `Get_face_mode` | 12 | Restituisce `g_fd_mode` | — | `FaceDetection`, `FaceDetection_Capture`, `For_3A_Get_Face_Info`, `For_3A_Get_Face_Enable`, `For_UI_Get_FDINFO` +5 |
| `80712aa4` | `FaceDetection` | 604 | Dati: `m_nTrackingMode`, `failcount.0` | `Get_face_mode`, `SDIC_FaceDetection`, `Chg_FaceInfo`, `SDIC_FaceTracking`, `SDIC_SmileDetectionInit` | `FD_Task` |
| `80712d00` | `Get_Face_Info_Capture` | 72 | Dati: `eroll_face_info` | — | `BD_Blink_Check_Postprocessing`, `For_UI_Facebeauty_Postprocessing`, `For_UI_FD_Enable`, `For_UI_Get_FDINFO`, `For_UI_RedeyeFix_Postprocessing` |
| `80712d48` | `Set_Face_Info_Capture` | 88 | Dati: `eroll_face_info` | — | `FaceDetection_Capture` |

## Hce/ExModule/Face\_new/FD\_driver.c

6 funzioni, da `80712da0` a `80713324`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80712da0` | `FaceDetection_Capture` | 852 | Dati: `fdDetWidth`, `fdDetHeight`, `Face_Info` | `DirectPoolAllocEx`, `DirectScaleYUV`, `Get_YImageData`, `DirectPoolFreeEx`, `SetEditSize` +7 | `BD_Blink_Check_Postprocessing`, `For_UI_Facebeauty_Postprocessing`, `For_UI_FaceDetection_Capture`, `For_UI_RedeyeFix_Postprocessing` |
| `807130f4` | `FaceDetection_withImage` | 464 |  | `SetEditSize`, `DirectPoolAllocEx`, `DirectScaleYUV`, `Get_YImageData`, `DirectPoolFreeEx` +1 | `BD_Blink_Check_Postprocessing`, `For_UI_Facebeauty_Postprocessing`, `For_UI_FD_NumFace_InImage`, `For_UI_RedeyeFix_Postprocessing` |
| `807132c4` | `init_face_info` | 12 | Breve; unica chiamata a `memset` | `memset` | `For_UI_FD_Control`, `Trans_FaceInfo` |
| `807132d0` | `Set_fd_running` | 20 | Dati: `FD_Task_Running` | — | `FD_Task` |
| `807132e4` | `SetEventFlag_FDTask` | 64 | Dati: `evFlag_FD` | `FD_Run_status`, `_tx_event_flags_set` | `FD_Processing` |
| `80713324` | `FD_Processing` | 584 | Dati: `fdDetWidth`, `fdDetHeight`, `sSysSet` +4 | `FD_Run_status`, `For_UI_Get_fd_running`, `__mulsf3`, `__fixsfsi`, `DirectPoolAllocEx` +4 | `For_UI_FD_Processing` |

## Rilevamento volti: collegamento con la camera

100 funzioni, da `8071356c` a `80718338`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8071356c` | `For_UI_Get_fd_running` | 12 | Restituisce `FD_Task_Running` | — | `FD_Processing`, `FD_UnInitial` |
| `80713578` | `From_UI_Set_face_mode` | 12 | Imposta `g_fd_mode` | — | `Face_test_main`, `FD_SetMode`, `FD_FRExceptionForUI` |
| `80713584` | `For_UI_FD_Task_start` | 92 | Testi: `FD_FLAG`, `FD_TASK`. Dati: `evFlag_FD` | `_tx_event_flags_create`, `OsThreadCreateEx` | `Face_test_main`, `FD_Thread_Create` |
| `807135e0` | `For_UI_FD_Processing` | 8 | Breve; unica chiamata a `FD_Processing` | `FD_Processing` | `FD_Process` |
| `807137e4` | `For_UI_FD_Control` | 184 | Dati: `gFD_init_uninit_status`, `evFlag_FD`, `gFD_Task_status` +3 | `FD_Run_status`, `_tx_event_flags_set`, `frame_init`, `init_face_info` | `Face_test_main`, `FR_test_main`, `FD_Thread_Control`, `FD_SetMode`, `FD_FRExceptionForUI` |
| `8071389c` | `For_UI_FD_NumFace_InImage` | 12 | Breve; unica chiamata a `FaceDetection_withImage`. Dati: `Face_Info` | `FaceDetection_withImage` | `RedEye_Fix_Init`, `FaceRetouch_Init` |
| `807138a8` | `For_UI_FaceDetection_Capture` | 8 | Breve; unica chiamata a `FaceDetection_Capture` | `FaceDetection_Capture` | — |
| `807138b0` | `For_UI_Get_FaceCount_BeforeCap` | 12 | Restituisce `Face_Info+0x2fc` | — | — |
| `807138bc` | `For_3A_Get_Face_Info` | 316 | Dati: `Face_Info`, `fdDetWidth`, `fdDetHeight` | `Get_face_mode` | `Af_Get_AreaInfo`, `AeGetFaceDetectionInfo` |
| `807139f8` | `For_3A_Get_Face_Enable` | 52 | Dati: `Face_Info` | `Get_face_mode` | `Af_Get_SysInfo`, `AeGetFaceDetectionInfo` |
| `80713a2c` | `For_UI_FD_Enable` | 32 | Breve; unica chiamata a `Get_Face_Info_Capture` | `Get_Face_Info_Capture` | — |
| `80713a4c` | `For_UI_Get_FDINFO` | 304 | Dati: `fdDetWidth`, `fdDetHeight`, `isSmileCapture` | `Get_Face_Info_Capture`, `Get_face_mode`, `BD_Get_Blink_State`, `memset` | — |
| `80713b7c` | `For_UI_Set_FrontLCD_Enable` | 28 | Dati: `fd_box_width` | — | `FrontLCD_SetFrontLCD_VideoOut`, `FrontLCD_SetPowerOff`, `UI_Check_Front_LCD_Change_FD_TargetBox_…` |
| `80713b98` | `For_UI_FD_Box_Enable` | 36 | Dati: `fd_box_enable` | — | — |
| `80713bbc` | `frame_init` | 20 | Dati: `selectface`, `wasTouched` | — | `For_UI_FD_Control` |
| `80713bd0` | `FR_ChangeMain_byTouch` | 472 | Dati: `wasTouched`, `Face_Info`, `selectface` +1 | `TSP_GetToUI`, `touch_pos_to_FD_pos` | `FD_DrawWindow` |
| `80713da8` | `FD_DrawWindow_Contror` | 32 | Breve; unica chiamata a `FD_Run_status` | `FD_Run_status` | — |
| `80713dc8` | `FD_DrawLineH` | 132 |  | — | `FD_DrawRectangle`, `FR_DrawStar`, `FR_DrawCircle` |
| `80713e4c` | `FD_DrawLineV` | 176 |  | — | `FD_DrawRectangle` |
| `80713efc` | `FD_DrawRectangle` | 1068 |  | `FD_DrawLineV`, `FD_DrawLineH` | `FD_DrawRectYuv`, `FE_DrawWindow`, `FE_PlaybackDetect`, `FR_Playback_Detect` |
| `80714328` | `FD_DrawRectYuv` | 148 | Dati: `fdDetWidth`, `fdDetHeight` | `FD_DrawRectangle` | `FD_DrawWindow` |
| `807143bc` | `FD_DrawWindow` | 756 | Dati: `fd_box_enable`, `Face_Info`, `fd_box_height` +1 | `FD_Run_status`, `FR_ChangeMain_byTouch`, `UI_Get_Capture_State`, `FD_Get_AFState`, `FD_DrawRectYuv` +3 | `FD_Processing` |
| `807146b0` | `FD_Task` | 816 | Dati: `evFlag_FD`, `Face_Info`, `gpbyScaledBuffer` +2 | `_tx_event_flags_set`, `Set_fd_running`, `BD_Set_Blink_State`, `_tx_event_flags_get`, `FD_Run_status` +8 | via puntatore: `For_UI_FD_Task_start` |
| `807149e0` | `SetEditSize` | 20 | Dati: `edit_width`, `edit_height` | — | `FaceDetection_Capture`, `FaceDetection_withImage` |
| `807149f4` | `Func_procees_RER` | 664 | Dati: `edit_height`, `edit_width` | `SDIC_Reduct_RedEye` | `For_UI_RedeyeFix_Postprocessing`, `For_PB_Redeyefix_processing` |
| `80714c8c` | `For_UI_RedeyeFix_Postprocessing` | 168 |  | `Get_face_mode`, `FaceDetection_Capture`, `Get_Face_Info_Capture`, `Func_procees_RER`, `FaceDetection_withImage` | `HCE_FD_cmd_msg_handler`, `RF_RedeyeFixProcess` |
| `80714d34` | `For_PB_Redeyefix_processing` | 40 | Breve; unica chiamata a `Func_procees_RER`. Dati: `Face_Info` | `Func_procees_RER` | `RedEye_Fix_MenuHandler` |
| `80714d5c` | `SD_Smile_capture` | 12 | Breve; unica chiamata a `I43_SendHCEMessage` | `I43_SendHCEMessage` | `FD_Task` |
| `80714d68` | `FR_test_main` | 1792 | Testi: `%s %s %s %s %s`, `init`, `uninit` +30. Dati: `gAF_status`, `frEngine`, `frFaceInfo` +2 | `sscanf`, `Printf_B`, `strcmp`, `For_UI_FD_Control`, `For_UI_FR_Control` +22 | — |
| `80715584` | `Set_FE_Running` | 12 | Imposta `Fe_Status` | — | `FE_Execution` |
| `80715590` | `Get_FE_Running` | 12 | Restituisce `Fe_Status` | — | — |
| `8071559c` | `FE_SetParam` | 396 | Dati: `feEngine` | `FE_Engine_SetParam` | `FR_test_main`, `FE_PlaybackDetect` |
| `80715728` | `FE_PreviewDetect` | 168 | Dati: `do_detection.0`, `feFaceInfo`, `feEngine` | `FE_Engine_DetectFacesPreview` | — |
| `807157d0` | `FE_DrawWindow` | 288 | Dati: `feFaceInfo`, `selected_face` | `FD_DrawRectangle` | `For_UI_FE_DrawWindow` |
| `807158f0` | `FE_PlaybackDetect` | 328 | Dati: `feEngine`, `feFaceInfo` | `FE_SetParam`, `FE_Engine_DetectFacesImage`, `FD_DrawRectangle` | `For_UI_Faceeffect_Preprocessing` |
| `80715a38` | `FE_Execution` | 184 | Dati: `feEngine` | `Set_FE_Running`, `_tx_time_get`, `FE_Engine_ApplyEffector` | `For_UI_Faceeffect_Postprocessing` |
| `80715af0` | `For_UI_FE_init_uninit_Control` | 28 |  | `FE_Init`, `FE_Destroy` | `FR_FUN_Init`, `FR_FUN_MenuHandler`, `PB_DestroyEdit`, `Edit_Effect_Return`, `Face_test_main` +1 |
| `80715b0c` | `For_UI_Faceeffect_Preprocessing` | 56 |  | `FE_PlaybackDetect` | `FR_FUN_Init`, `Face_test_main`, `HCE_FD_cmd_msg_handler` |
| `80715b44` | `For_UI_Faceeffect_Postprocessing` | 56 |  | `FE_Execution` | `FR_FUN_SNOW_TIMER`, `FR_FUN_process`, `HCE_FD_cmd_msg_handler`, `HCE_FD_snow_msg_handler` |
| `80715b7c` | `For_UI_FE_FaceInfo` | 12 | Dati: `feFaceInfo` | — | `Edit_FunnyFace_Select_Face`, `FunnyFace_GetFaceCount` |
| `80715b88` | `For_UI_Set_SelectFace` | 52 | Dati: `selected_face` | — | `Edit_FunnyFace_Select_Face` |
| `80715bbc` | `For_UI_FE_DrawWindow` | 20 | Breve; unica chiamata a `FE_DrawWindow` | `FE_DrawWindow` | `Edit_FunnyFace_Select_Face` |
| `80715bd0` | `For_UI_Get_fr_running` | 12 | Restituisce `FR_Task_Running` | — | — |
| `80715bdc` | `For_UI_FR_Task_start` | 92 | Testi: `FR_FLAG`, `FR_TASK`. Dati: `evFlag_FR` | `_tx_event_flags_create`, `OsThreadCreateEx` | `Face_test_main`, `FD_Thread_Create` |
| `80715c38` | `For_UI_FR_Control` | 132 | Dati: `evFlag_FR`, `gFR_Task_status` | `FR_Run_status`, `_tx_event_flags_set` | `Face_test_main`, `FR_test_main`, `FD_Thread_Control`, `FD_SetMode`, `FD_FRExceptionForUI` |
| `80715cbc` | `For_UI_FR_Special_RegInit` | 8 | Breve; unica chiamata a `FR_Preview_Manual_Reginit` | `FR_Preview_Manual_Reginit` | `HCE_OnBkgStoreComplete` |
| `80715cc4` | `For_UI_FR_Special_Register` | 12 | Breve; unica chiamata a `FR_Preview_Manual_Register` | `FR_Preview_Manual_Register` | `HCE_OnBkgStoreComplete` |
| `80715cd0` | `For_UI_FR_PostprocessCapture` | 8 | Breve; unica chiamata a `FR_Process_Register` | `FR_Process_Register` | `HCE_OnBkgStoreComplete` |
| `80715cd8` | `For_UI_FR_PreprocessCapture` | 8 | Breve; unica chiamata a `FR_Process_Detect` | `FR_Process_Detect` | `HceCaptureYUVManipulation` |
| `80715ce0` | `For_UI_FR_PB_Manual_Detect` | 48 | Breve; unica chiamata a `FR_Playback_Detect` | `FR_Playback_Detect` | `FR_test_main` |
| `80715d10` | `For_UI_FR_PB_Manual_Register` | 8 | Breve; unica chiamata a `FR_Playback_Register` | `FR_Playback_Register` | `FR_test_main` |
| `80715d18` | `For_UI_Get_FR_FaceInfo` | 12 | Dati: `frFaceInfo` | — | `Write_MakerNote` |
| `80715d24` | `For_UI_FR_Get_Person_List` | 8 | Breve; unica chiamata a `FR_GetPersonList` | `FR_GetPersonList` | `FR_test_main`, `FR_DB_Refresh`, `FR_DCM_GetTotolFRRecordNum`, `FR_List_start`, `FR_List_delete` +2 |
| `80715d2c` | `For_UI_FR_Get_PhotoPerPerson_List` | 8 | Breve; unica chiamata a `FR_GetPhotoList` | `FR_GetPhotoList` | `FR_DCM_draw_bar`, `FR_test_main` |
| `80715d34` | `For_UI_FD_FRGetPersonNum` | 100 | Dati: `Face_Info`, `frFaceInfo` | `FD_Run_status`, `Get_face_mode` | `AFSoundnMark`, `Capture_Shutter1`, `SystemTimer`, `OSD_Get_Data_FRPersonNum` |
| `80715d98` | `For_UI_Get_SpecialList` | 8 | Breve; unica chiamata a `FR_GetSpecialPersonList` | `FR_GetSpecialPersonList` | `FR_test_main`, `rearrange_ListInfo2OSD`, `FR_List_draw`, `FR_List_modify`, `OSD_Get_Data_FR_List_SpecialList` |
| `80715da0` | `For_UI_Modify_Priority` | 8 | Breve; unica chiamata a `FR_Modify_Priority` | `FR_Modify_Priority` | `FR_test_main`, `FR_List_rank` |
| `80715da8` | `For_UI_Modify_Prioirty_Ok` | 8 | Breve; unica chiamata a `FR_Modify_Prioirty_Ok` | `FR_Modify_Prioirty_Ok` | `FR_List_modify` |
| `80715db0` | `For_UI_Modify_Prioirty_Cancel` | 8 | Breve; unica chiamata a `FR_Modify_Prioirty_Cancel` | `FR_Modify_Prioirty_Cancel` | `FR_List_modify` |
| `80715db8` | `For_UI_Delete_SpecialFace` | 8 | Breve; unica chiamata a `FR_Delete_SpecialFace` | `FR_Delete_SpecialFace` | `FR_test_main`, `FR_List_delete` |
| `80715dc0` | `For_UI_FR_DCM_DeletePhoto` | 12 | Breve; unica chiamata a `FR_DeletePhoto` | `FR_DeletePhoto` | `FR_test_main`, `FR_DCM_DeletePhoto` |
| `80715dcc` | `For_UI_Get_PersonIndex_OfPhoto` | 12 | Breve; unica chiamata a `FR_GetPersonIndexOfPhoto` | `FR_GetPersonIndexOfPhoto` | `FR_DCM_GetRecordNum` |
| `80715dd8` | `For_UI_Get_BrowsingIndex_OfPhoto` | 12 | Breve; unica chiamata a `FR_GetImageIndexOfPhoto` | `FR_GetImageIndexOfPhoto` | `FR_DCM_GetFRImageNum`, `FR_DCM_IsOnTheFR` |
| `80715de4` | `For_UI_Get_PhotoIndex_OfBrowsing` | 8 | Breve; unica chiamata a `FR_GetPhotoOfImageIndex` | `FR_GetPhotoOfImageIndex` | `FR_DCM_GetFileID` |
| `80715dec` | `For_UI_Get_TotalPhotos` | 8 | Breve; unica chiamata a `FR_GetNumPhotos` | `FR_GetNumPhotos` | `FR_DCM_GetTotolFRImageNum` |
| `80715df4` | `For_UI_Get_StartBrowsingIndex_OfPerson` | 8 | Breve; unica chiamata a `FR_GetImageIndexOfPerson` | `FR_GetImageIndexOfPerson` | `FR_DCM_GetFirstFRImageNum` |
| `80715dfc` | `For_UI_Get_PersonIndex_OfBrowsingIndex` | 8 | Breve; unica chiamata a `FR_GetPersonIndexOfImageIndex` | `FR_GetPersonIndexOfImageIndex` | `FR_DCM_GetRecordNum_withImageIndex` |
| `80715e04` | `For_UI_Get_FaceNum_WithoutEngine` | 8 | Breve; unica chiamata a `FR_GetFaceNum_WithoutEngine` | `FR_GetFaceNum_WithoutEngine` | `FR_test_main`, `frList_GetListExistence`, `OSD_Get_Data_Facenum` |
| `80715e0c` | `For_UI_Sync_DB` | 8 | Breve; unica chiamata a `FR_SyncDB` | `FR_SyncDB` | `For_UI_FR_init_uninit_Control` |
| `80715eb4` | `For_UI_Get_Complete_toRegister` | 28 | Breve; unica chiamata a `FR_Get_Complete_Registering` | `FR_Get_Complete_Registering` | `CaptureImageSingle`, `process_fr_main_special_release_operati…` |
| `80715ed0` | `FR_Task` | 172 | Dati: `evFlag_FR`, `gpbyScaledBuffer`, `fdDetWidth` +3 | `_tx_event_flags_get`, `Set_fr_running`, `FR_Engine_ProcessPreviewRecognition`, `FR_Engine_PublishPreviewResult`, `_tx_event_flags_set` | via puntatore: `For_UI_FR_Task_start` |
| `80715f7c` | `FR_GetFilename` | 40 | Testi: `new`, `I:\DCIM\%03dPHOTO\SAM_%04d.JPG`, `I:\DCIM\%03dSSCAM\SDC1%04d.JPG` | `sprintf` | `FR_GetPersonList` |
| `80716204` | `FR_GetPhotoList` | 108 | Dati: `frFaceInfo`, `frEngine`, `frDeviceBusy` | `FR_Engine_GetPhotosOfPerson` | `FR_test_main`, `For_UI_FR_Get_PhotoPerPerson_List` |
| `80716270` | `FR_DeletePhoto` | 88 | Dati: `frEngine`, `frDeviceBusy` | `FR_Engine_RemovePhoto`, `FR_GetPersonList` | `For_UI_FR_DCM_DeletePhoto` |
| `807162c8` | `FR_Playback_Detect` | 340 | Dati: `frFaceInfo`, `frEngine`, `frDeviceBusy` | `FR_Engine_PreprocessRegistration`, `FD_DrawRectangle` | `For_UI_FR_PB_Manual_Detect` |
| `8071641c` | `FR_Playback_Register` | 104 | Dati: `frEngine`, `gCurrDCFInfo`, `frDeviceBusy` | `FR_Engine_ProcessManualRegistration` | `For_UI_FR_PB_Manual_Register` |
| `80716484` | `FR_GetSpecialPersonList` | 20 | Breve; unica chiamata a `FR_Engine_GetManualEntry`. Dati: `frEngine`, `frFaceInfo` | `FR_Engine_GetManualEntry` | `For_UI_Get_SpecialList`, `FR_Modify_Priority` |
| `80716498` | `FR_Modify_Priority` | 296 | Dati: `frDeviceBusy`, `frEngine`, `frFaceInfo` | `FR_GetSpecialPersonList`, `FR_Engine_ModifyManualEntry` | `For_UI_Modify_Priority` |
| `807165c0` | `FR_Modify_Prioirty_Ok` | 24 | Breve; unica chiamata a `FR_Engine_ModifyManualEntry`. Dati: `frEngine` | `FR_Engine_ModifyManualEntry` | `For_UI_Modify_Prioirty_Ok` |
| `807165d8` | `FR_Modify_Prioirty_Cancel` | 24 | Breve; unica chiamata a `FR_Engine_ModifyManualEntry`. Dati: `frEngine` | `FR_Engine_ModifyManualEntry` | `For_UI_Modify_Prioirty_Cancel` |
| `807165f0` | `FR_Delete_SpecialFace` | 76 | Dati: `frDeviceBusy`, `frEngine` | `FR_Engine_RemoveManualEntry` | `For_UI_Delete_SpecialFace` |
| `8071663c` | `FR_GetPersonIndexOfPhoto` | 80 | Dati: `frEngine`, `frFaceInfo`, `frDeviceBusy` | `FR_Engine_GetPersonIndex` | `For_UI_Get_PersonIndex_OfPhoto` |
| `8071668c` | `FR_GetImageIndexOfPhoto` | 80 | Dati: `frEngine`, `frFaceInfo`, `frDeviceBusy` | `FR_Engine_GetBrowsingIndex` | `For_UI_Get_BrowsingIndex_OfPhoto` |
| `807166dc` | `FR_GetPhotoOfImageIndex` | 104 | Dati: `frEngine`, `frDeviceBusy` | `FR_Engine_GetBrowsingPhoto` | `For_UI_Get_PhotoIndex_OfBrowsing` |
| `80716744` | `FR_GetNumPhotos` | 132 | Dati: `frEngine`, `frDeviceBusy` | `FR_Engine_GetNumBrowsingPhotos`, `FR_Engine_GetTotalPhotos` | `For_UI_Get_TotalPhotos` |
| `807167c8` | `FR_GetImageIndexOfPerson` | 88 | Dati: `frEngine`, `frDeviceBusy` | `FR_Engine_GetBrowsingIndexOfPerson` | `For_UI_Get_StartBrowsingIndex_OfPerson` |
| `80716820` | `FR_GetPersonIndexOfImageIndex` | 60 | Dati: `frEngine`, `frDeviceBusy` | `FR_Engine_GetPersonOfBrowsingIndex` | `For_UI_Get_PersonIndex_OfBrowsingIndex` |
| `8071685c` | `FR_GetFaceNum_WithoutEngine` | 160 | Testi: `I:\DCIM\frdb.db` | `DirectFsFileOpen`, `DirectFsFileSeek`, `DirectFsFileRead`, `DirectFsFileClose` | `For_UI_Get_FaceNum_WithoutEngine` |
| `807168fc` | `FR_Callback_GetFileList` | 412 | Testi: `\DCIM`, `\DCIM\%03dPHOTO` | `DirectFsDirectoryChange`, `sprintf`, `DirectFsDirectoryEntryGetEx2`, `strtol` | via puntatore: `FR_SyncDB` |
| `80716a98` | `FR_SyncDB` | 128 | Testi: `FR] FR_Engine_SyncDb returned %d`. Dati: `isDBrefresh`, `frEngine` | `FR_Engine_SyncDb`, `Printf_B` | `For_UI_Sync_DB` |
| `80716b18` | `Set_fr_running` | 12 | Imposta `FR_Task_Running` | — | `FR_Task` |
| `80716b24` | `FR_GetStatus` | 12 | Restituisce `FR_Init_Status` | — | `FR_DBRefreshThread`, `Prepare_Mode_Change`, `FR_IsRegisterButtonEnable`, `Dcm_Tab_Handler`, `For_UI_FR_init_uninit_Control` +5 |
| `80716b30` | `FR_Run_status` | 12 | Restituisce `gFR_Task_status` | — | `For_UI_FR_Control`, `FR_Face_Recognition` |
| `80716b3c` | `FR_Set_Complete_Registering` | 12 | Imposta `RegisteringState` | — | `FR_Process_Detect`, `FR_Process_Register`, `FR_Preview_Manual_Register` |
| `80716b48` | `FR_Get_Complete_Registering` | 12 | Restituisce `RegisteringState` | — | `For_UI_Get_Complete_toRegister` |
| `80717234` | `FR_Process_Register` | 92 | Dati: `frEngine`, `frDeviceBusy` | `FR_SetNextDCF`, `FR_Engine_ProcessAutoRegistration`, `FR_Set_Complete_Registering` | `For_UI_FR_PostprocessCapture` |
| `80717290` | `FR_Preview_Manual_Register` | 216 | Dati: `frPreprocessedFaceNum`, `frDeviceBusy`, `fdDetHeight` +3 | `FR_SetNextDCF`, `FR_Engine_ProcessManualRegistration`, `FR_Set_Complete_Registering` | `For_UI_FR_Special_Register` |
| `80717368` | `FR_Preview_Manual_Reginit` | 44 | Dati: `frPreprocessedFaceNum`, `frEngine` | `FR_Engine_ModifyManualEntry` | `For_UI_FR_Special_RegInit` |
| `80717394` | `FR_DrawStar` | 4004 | Dati: `frFaceInfo`, `fdDetHeight`, `fdDetWidth` | `FD_DrawLineH` | `FD_DrawWindow` |
| `80718338` | `FR_DrawCircle` | 2468 | Dati: `frFaceInfo`, `fdDetHeight`, `fdDetWidth` | `FD_DrawLineH` | `FD_DrawWindow` |

## Hce/ExModule/Face\_new/FD\_interface.c

1 funzioni, da `807135e8` a `807135e8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807135e8` | `For_UI_FD_init_uninit_Control` | 508 | Dati: `gFD_init_uninit_status`, `sSysSet`, `lastPreviewSize` +4 | `FD_Run_status`, `__mulsf3`, `__fixsfsi`, `DirectPoolAllocEx`, `sdic_fd_init` +1 | `Face_test_main`, `FD_Initial`, `FD_UnInitial` |

## Hce/ExModule/Face/FE/FE\_Driver/FE\_driver.c

2 funzioni, da `80715468` a `80715504`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80715468` | `FE_Init` | 156 | Dati: `feEngine`, `FE_MemoryPool`, `selected_face` | `DirectPoolAllocEx`, `FE_Engine_Create` | `For_UI_FE_init_uninit_Control` |
| `80715504` | `FE_Destroy` | 128 | Dati: `feEngine`, `selected_face`, `FE_MemoryPool` | `FE_Engine_Destroy`, `DirectPoolFreeEx` | `For_UI_FE_init_uninit_Control` |

## Hce/ExModule/Face/FR/FR\_Task/FR\_interface.c

1 funzioni, da `80715e14` a `80715e14`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80715e14` | `For_UI_FR_init_uninit_Control` | 160 | Dati: `frFaceInfo`, `gpbyScaledBuffer` | `FR_GetStatus`, `FR_UnInit`, `FR_Init`, `For_UI_Sync_DB`, `DirectPoolFreeEx` | `Face_test_main`, `FD_Initial`, `FD_UnInitial`, `FR_Playback_Start`, `FR_Playback_End` +1 |

## Hce/ExModule/Face/FR/FR\_Driver/FR\_playback\_driver.c

1 funzioni, da `80715fa4` a `80715fa4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80715fa4` | `FR_GetPersonList` | 608 | Testi: `new`, `old`. Dati: `frFaceInfo` | `FR_Engine_GetPersonList`, `FR_GetFilename`, `DirectImageOpen2`, `FR_Engine_MakeFacenail`, `DirectPoolFreeEx` | `FR_test_main`, `For_UI_FR_Get_Person_List`, `FR_DeletePhoto` |

## Hce/ExModule/Face/FR/FR\_Driver/FR\_preview\_driver.c

9 funzioni, da `80716b54` a `807170d4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80716b54` | `FR_Init` | 268 | Testi: `I:\DCIM\`, `CIM\`. Dati: `frEngine`, `FR_MemoryPool`, `frFaceInfo` +1 | `DirectPoolAllocEx`, `FR_Engine_Create` | `FR_test_main`, `For_UI_FR_init_uninit_Control` |
| `80716c60` | `FR_UnInit` | 252 | Testi: `FR] fragmentized the facenail memory`. Dati: `frFaceInfo`, `frEngine`, `FR_MemoryPool` +1 | `DirectPoolFreeEx`, `FR_Engine_Destroy`, `Printf_B` | `FR_test_main`, `For_UI_FR_init_uninit_Control` |
| `80716d5c` | `FR_Face_Recognition` | 96 | Dati: `evFlag_FR` | `FR_Run_status`, `FD_Run_status`, `_tx_event_flags_set` | `FR_Execution` |
| `80716dbc` | `Trans_FaceInfo` | 192 | Dati: `frFaceInfo`, `Face_Info` | `init_face_info` | `FR_Execution` |
| `80716e7c` | `FR_Execution` | 160 | Dati: `frEngine`, `frFaceInfo`, `frDeviceBusy` | `FR_Engine_ProcessPreviewDetection`, `Trans_FaceInfo`, `FR_Face_Recognition` | `FD_Task` |
| `80716f1c` | `FR_SetNextDCF` | 128 |  | `ConfigGet`, `I43_GetParamLong` | `FR_FDpostprocessRegister`, `FR_Process_Register`, `FR_Preview_Manual_Register` |
| `80716f9c` | `FR_FDpreprocessRegister` | 108 | Dati: `frEngine`, `frFaceInfo`, `frDeviceBusy` | `FR_Engine_PreprocessRegistration` | — |
| `80717008` | `FR_FDpostprocessRegister` | 204 | Dati: `frFaceInfo`, `frDeviceBusy`, `frEngine` | `FR_SetNextDCF`, `FR_Engine_ProcessManualRegistration` | — |
| `807170d4` | `FR_Process_Detect` | 352 | Dati: `fdDetHeight`, `frDeviceBusy`, `fdDetWidth` +3 | `Get_face_mode`, `FR_Set_Complete_Registering`, `DirectPoolAllocEx`, `DirectScaleYUV`, `FR_Engine_PreprocessRegistration` +1 | `For_UI_FR_PreprocessCapture` |
