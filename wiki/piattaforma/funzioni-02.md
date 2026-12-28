# Servizi della piattaforma Zoran: funzioni, parte 2 di 4

[Inizio](../README.md) · [Servizi della piattaforma Zoran](README.md) · [precedente](funzioni-01.md) · [successiva](funzioni-03.md)

## Tra Zcam/Servers/Browse/Index/Index.c e Zcam/Api/ApiPreCapt.c

14 funzioni, da `8017060c` a `80170ca0`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8017060c` | `BrowseIndexInit` | 324 | Testi: `Index`. Dati: `sIndexCfg`, `bIndexKeepAr`, `ulIndexRect` +6 | `_tx_mutex_create` | `BrowseOnInit` |
| `80170750` | `BrowseIndexSetDisplayWindow` | 56 | Dati: `ulIndexRect`, `bIndexKeepAr` | — | `BrowseOnDisplayWindow` |
| `80170788` | `BrowseIndexDoPip` | 784 | Testi: `ly support YUV422 format.`. Dati: `bPipIndexRedraw`, `pbyIndexFb`, `uiIndexFbCurrent` +1 | `DisplayGetCaps`, `PoolAllocEx`, `PipModeGetActiveState`, `_tx_mutex_get`, `PipGetSwCopyMode` +9 | via puntatore: `BrowseIndexActivatePip` |
| `80170a98` | `BrowseIndexActivatePip` | 56 | Dati: `ptxIndexPip` | `PipModeThreadControl` | `BrowseOnActivatePip` |
| `80170ad0` | `I43_SetWBMode` | 32 | Breve; unica chiamata a `AppWbSetMode` | `AppWbSetMode` | — |
| `80170af0` | `I43_SetWBValues` | 44 | Breve; unica chiamata a `AppWbSetValues` | `AppWbSetValues` | — |
| `80170b1c` | `I43_SetWBValuesEx` | 44 | Breve; unica chiamata a `AppWbSetValues` | `AppWbSetValues` | — |
| `80170b48` | `I43_GetWBValues` | 32 | Breve; unica chiamata a `AppGetWhiteBalance` | `AppGetWhiteBalance` | — |
| `80170b68` | `I43_SetAFRectangle` | 44 | Breve; unica chiamata a `AppAfWinSetDimensions` | `AppAfWinSetDimensions` | — |
| `80170b94` | `I43_SetSubWindowsAFRectangle` | 68 |  | `AppAfSubWindowsSetDimensions` | — |
| `80170bd8` | `I43_SetAFThresholds` | 36 | Breve; unica chiamata a `AppAfSetThresholds` | `AppAfSetThresholds` | — |
| `80170bfc` | `I43_SetAFMode` | 44 | Breve; unica chiamata a `AppAfSetMode` | `AppAfSetMode` | — |
| `80170c28` | `I43_GetAFValues` | 120 |  | `AppAfWinGetValues` | — |
| `80170ca0` | `I43_ConfigSubWindowsAF` | 76 |  | `AppConfigSubWindowsAF` | — |

## Zcam/Api/ApiPreCapt.c

5 funzioni, da `80170cec` a `80170dc0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80170cec` | `I43_GetSubWindowsAF` | 140 | Dati: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppAfStatGetEdges`, `OsSysHaltEx` | — |
| `80170d78` | `I43_SetAEMode` | 32 | Breve; unica chiamata a `AppSetAeMode` | `AppSetAeMode` | `MonitorExposureManual` |
| `80170d98` | `I43_SetAgcMode` | 32 | Breve; unica chiamata a `AppSetAgcMode` | `AppSetAgcMode` | — |
| `80170db8` | `I43_SetRGB2YUV` | 8 | Restituisce sempre 0 | — | — |
| `80170dc0` | `I43_GetLumaHistogram` | 124 | Dati: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppGetLumaHistogram`, `OsSysHaltEx` | — |

## Tra Zcam/Api/ApiPreCapt.c e Zcam/Api/ApiGraphic.c

14 funzioni, da `80170e3c` a `8017102c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80170e3c` | `I43_GetWeightedLuma` | 44 | Breve; unica chiamata a `AppGetWeightedLuma` | `AppGetWeightedLuma` | — |
| `80170e68` | `I43_GetExposureValueStep` | 44 | Breve; unica chiamata a `AppGetExposureValueStep` | `AppGetExposureValueStep` | — |
| `80170e94` | `I43_SetExposureDeviation` | 32 | Breve; unica chiamata a `AppSetExposureDeviation` | `AppSetExposureDeviation` | — |
| `80170eb4` | `I43_SetFormatConvert` | 48 |  | `AppSetFormatConvert` | — |
| `80170ee4` | `I43_SetEmulationParams` | 32 | Breve; unica chiamata a `AppSetEmulationParams` | `AppSetEmulationParams` | — |
| `80170f04` | `I43_GetEmulationParams` | 52 |  | `AppGetEmulationParamsFillIn` | — |
| `80170f38` | `I43_SetImageProcessing` | 32 | Breve; unica chiamata a `AppSetImageProcessing` | `AppSetImageProcessing` | `DspDrv_Af_CSC2_On`, `DspDrv_Af_GC_On`, `DspDrv_Af_CSC1_On`, `DspDrv_Af_WBC_On`, `DspDrv_AfLow_Pass_Filter_On` +15 |
| `80170f58` | `I43_SetImageProcessingEnable` | 32 | Breve; unica chiamata a `AppSetImageProcessingEnable` | `AppSetImageProcessingEnable` | `DspDrv_Af_CSC2_Off`, `DspDrv_Af_CSC2_On`, `DspDrv_Af_GC_Off`, `DspDrv_Af_GC_On`, `DspDrv_Af_CSC1_Off` +23 |
| `80170f78` | `I43_GetImageProcessing` | 52 |  | `AppGetImageProcessingFillIn` | — |
| `80170fac` | `I43_SetStabilizerParams` | 32 | Breve; unica chiamata a `AppSetStabilizerParams` | `AppSetStabilizerParams` | — |
| `80170fcc` | `I43_StatisticsEnable` | 32 | Breve; unica chiamata a `AppStatisticsEnable` | `AppStatisticsEnable` | `DspDrv_Zoran_Set_AfFilter`, `AeHWStatisticsInit` |
| `80170fec` | `I43_SetStatistics` | 32 | Breve; unica chiamata a `AppSetStatistics` | `AppSetStatistics` | `DspDrv_Zoran_Set_AfFilter`, `AeHWStatisticsInit` |
| `8017100c` | `I43_SetStatisticsGeometry` | 32 | Breve; unica chiamata a `AppSetStatisticsGeometry` | `AppSetStatisticsGeometry` | `DspDrv_Zoran_Set_AfWnd`, `AeHWSetHistogramWindow`, `AeHWStatisticsInit` |
| `8017102c` | `I43_SetImageProcessingInputWindow` | 72 |  | `AppSetImageProcessingInputWindow` | — |

## Zcam/Api/ApiGraphic.c

1 funzioni, da `80171074` a `80171074`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80171074` | `I43_DrawText` | 156 | Dati: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppGrDrawText`, `OsSysHaltEx` | `LoadImagePrint` |

## Tra Zcam/Api/ApiGraphic.c e Zcam/Commands/AppStatistics.c

15 funzioni, da `80171110` a `80171424`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80171110` | `I43_DrawTextID` | 52 |  | `AppGrDrawTextId` | — |
| `80171144` | `I43_SetGDA` | 52 |  | `AppGrSetGda` | `draw_black_image`, `Animation_Create`, `HCE_PlaybackConstructor`, `HCE_ThumbnailsConstructor`, `fr_draw_black_image` +5 |
| `80171178` | `I43_DrawShape` | 52 |  | `AppGrDrawShape` | `draw_black_image`, `Animation_Create`, `fr_draw_black_image`, `OSDClearGraphicLayer` |
| `801711ac` | `I43_DrawGraphics` | 52 |  | `AppGrDrawGraphics` | — |
| `801711e0` | `I43_DrawFile` | 64 |  | `AppGrDrawFile` | `ViewImage_DrawSingleImage`, `temp_code`, `draw_image`, `AddNoise_View`, `CaseOfErrorFile` +7 |
| `80171220` | `I43_DrawFileEx` | 96 |  | `AppGrDrawFileEx` | — |
| `80171280` | `I43_QuasiLoadFile` | 40 | Breve; unica chiamata a `AppGrQuasiLoadFile` | `AppGrQuasiLoadFile` | — |
| `801712a8` | `I43_PreLoadFile` | 48 | Breve; unica chiamata a `AppGrLoadImageFile` | `AppGrLoadImageFile` | — |
| `801712d8` | `I43_PreLoadDraw` | 76 |  | `AppGrDrawImageID` | — |
| `80171324` | `I43_PreLoadDrawEx` | 92 |  | `AppGrDrawImageID` | — |
| `80171380` | `I43_PreLoadConfig` | 44 | Breve; unica chiamata a `AppGrIDConfig` | `AppGrIDConfig` | — |
| `801713ac` | `I43_StringPreLoadConfig` | 40 | Breve; unica chiamata a `AppGrStringPreLoadConfig` | `AppGrStringPreLoadConfig` | — |
| `801713d4` | `I43_StringPreLoadFile` | 40 | Breve; unica chiamata a `AppGrPreLoadStringFile` | `AppGrPreLoadStringFile` | — |
| `801713fc` | `I43_UsePreLoadedString` | 40 | Breve; unica chiamata a `AppGrUsePreLoadedString` | `AppGrUsePreLoadedString` | — |
| `80171424` | `AppStatisticsEnable` | 88 |  | `ApsStatisticsConvertAppModeToApsMode`, `ApsStatisticsEnable` | `I43_StatisticsEnable`, `OnStatisticsEnable` |

## Zcam/Commands/AppStatistics.c

2 funzioni, da `8017147c` a `80171508`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8017147c` | `AppSetStatistics` | 140 | Testi: `Error: NULL pointer in AppSetStatistics()` | `ApsStatisticsConvertAppModeToApsMode`, `PoolAllocEx`, `memcpy`, `ApsStatisticsSet`, `Printf_B` | `I43_SetStatistics`, `OnSetStatistics` |
| `80171508` | `AppSetStatisticsGeometry` | 412 | Chiama tramite puntatore | `PoolAllocEx`, `ApsStatisticsConvertAppModeToApsMode`, `ApsStatisticsSetGeometry` | `I43_SetStatisticsGeometry`, `OnSetStatisticsGeometry` |

## Zcam/Services/Ip/ApsFlip.c

2 funzioni, da `801716a4` a `80171b28`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801716a4` | `ApsFlipFrameBufferInPlace` | 1156 |  | `PoolAllocEx`, `PathFlipBufferToFrame`, `memcpy`, `CPU_FlushDCache`, `PoolFreeEx` | `ApsFlipFrameBuffer` |
| `80171b28` | `ApsFlipFrameBuffer` | 516 | Testi: `Cannot allocate flip image memory !`, `ApsFlipFrameBuffer fail!` | `PoolAllocEx`, `OsSysHaltEx`, `ApsFlipFrameBufferInPlace`, `PathFlipBufferToFrame`, `PoolFreeEx` +2 | `EditImageFlip`, `EditImageSave`, `BrowseIndexDisplayScreen`, `BrowseIndexDoPip`, `AppGrDrawFileEx` +8 |

## Tra Zcam/Services/Ip/ApsFlip.c e Zcam/Servers/Still/Preview/PreviewInit.c

14 funzioni, da `80171d2c` a `80172030`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80171d2c` | `ApsFlipLeftTopCoord` | 84 |  | — | `BrowseIndexDisplayScreen`, `BrowseImageRedraw`, `StillPreviewGetDisplayStartCoord`, `BrowseScaleStart`, `BrowseScalerMain` +1 |
| `80171d80` | `AppGetExposure` | 48 | Breve; unica chiamata a `ApsPipeSend` | `ApsPipeSend` | `I43_GetPreviewExposure`, `I43_GetPreviewAgc`, `I43_GetCaptureExposure`, `I43_GetCaptureAgc`, `MonitorGetExposure` +2 |
| `80171db0` | `AppSetExposure` | 48 | Breve; unica chiamata a `ApsPipeSend` | `ApsPipeSend` | `I43_SetPreviewExposure`, `I43_SetPreviewAgc`, `I43_SetCaptureExposure`, `I43_SetCaptureAgc`, `OnSetPreviewExposure` +1 |
| `80171de0` | `AppConfigAeParams` | 56 |  | `ApsPipeSend` | `I43_ConfigAEParams`, `OnConfigAeParams` |
| `80171e18` | `AppSetAeMode` | 48 | Breve; unica chiamata a `ApsPipeSend` | `ApsPipeSend` | `I43_SetAEMode`, `MonitorSetAeMode`, `OnSetAeMode` |
| `80171e48` | `AppSetAgcMode` | 48 | Breve; unica chiamata a `ApsPipeSend` | `ApsPipeSend` | `I43_SetAgcMode`, `MonitorSetAeMode`, `OnSetAeMode` |
| `80171e78` | `AppSetExpLimits` | 84 |  | `ApsPipeSend` | `I43_SetPreviewExposureLimits`, `I43_SetCaptureExposureLimits`, `OnSetPreviewExpLimit`, `OnSetCaptureExpLimit` |
| `80171ecc` | `AppSetExposureDeviation` | 52 |  | `ApsPipeSend` | `I43_SetExposureDeviation`, `OnSetExposureDeviation` |
| `80171f00` | `AppGetLumaHistogram` | 52 |  | `ApsPipeSend` | `I43_GetLumaHistogram`, `OnGetLumaHistogram` |
| `80171f34` | `AppGetWeightedLuma` | 48 | Breve; unica chiamata a `ApsPipeSend` | `ApsPipeSend` | `I43_GetWeightedLuma`, `OnGetWeightedLuma` |
| `80171f64` | `AppGetExposureValueStep` | 48 | Breve; unica chiamata a `ApsPipeSend` | `ApsPipeSend` | `I43_GetExposureValueStep`, `OnGetExposureValueStep` |
| `80171f94` | `AppSetStrobeMode` | 52 |  | `ApsPipeSend` | `I43_SetFlashTrigger`, `OnSetFlashTrigger` |
| `80171fc8` | `AppSensorFaf` | 104 | Testi: `AppSensorWaitEvent` | `SensorClearEvent`, `OsThreadCreateEx`, `SensorFaf` | `AppSetParamLong` |
| `80172030` | `AppSensorWaitEvent` | 40 |  | `SensorWaitForEvent`, `HostPostMessage` | via puntatore: `AppSensorFaf` |

## Zcam/Servers/Still/Preview/PreviewInit.c

1 funzioni, da `80172058` a `80172058`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80172058` | `PreviewInit` | 952 | Dati: `hStillPreviewPath`, `uiStillPreviewBpp`, `pvImageProcessing` +4 | `PathImageProcessingCreate`, `PathSetImageProcessing`, `StillPreviewSetColorGain`, `AppSetParam`, `SensorGetCaps` +4 | `StillPreviewInit` |

## Tra Zcam/Servers/Still/Preview/PreviewInit.c e Zcam/Servers/Browse/Aaa/BrowseAaa.c

6 funzioni, da `80172410` a `801724b8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80172410` | `I43_ConfigStrobePin` | 32 | Breve; unica chiamata a `AppSensorSetStrobePins` | `AppSensorSetStrobePins` | `Init_HmCreate` |
| `80172430` | `I43_SetFlashTrigger` | 32 | Breve; unica chiamata a `AppSetStrobeMode` | `AppSetStrobeMode` | `AeHWSetPreFlash`, `MonitorStrobeMode`, `PM_Load` |
| `80172450` | `I43_ConfigFlashTrigger` | 36 | Breve; unica chiamata a `AppSensorStrobeConfig` | `AppSensorStrobeConfig` | — |
| `80172474` | `I43_ConfigFlashTriggerEx` | 32 | Breve; unica chiamata a `AppSensorStrobeConfig` | `AppSensorStrobeConfig` | `AeHWSetPreFlash`, `AeHWSetMainFlash` |
| `80172494` | `I43_EnableRER` | 36 | Breve; unica chiamata a `AppSetRERMode` | `AppSetRERMode` | — |
| `801724b8` | `I43_ConfigRER` | 52 |  | `AppSensorRerConfig` | — |

## Zcam/Servers/Browse/Aaa/BrowseAaa.c

1 funzioni, da `801724ec` a `801724ec`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801724ec` | `BrowseHistMain` | 312 | Testi: `BrowseHistMain: %d`, `Warning: BrowseHistMain pass did not get a histo…`, `Browse Histogram process terminating !!!`. Dati: `_libc_data`, `txBrowseAaaEvents` | `HistStatPlaybackOpen`, `fprintf`, `StatisticsGetNextType`, `HistStatPlaybackClose`, `_tx_event_flags_set` +4 | via puntatore: `BrowseAaaStart` |

## Tra Zcam/Servers/Browse/Aaa/BrowseAaa.c e Zcam/Commands/AppCs.c

3 funzioni, da `80172624` a `80172710`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80172624` | `BrowseAaaStart` | 136 | Testi: `BrowseAaaEvents`, `AaaHistBrowse`. Dati: `txBrowseAaaEvents` | `_tx_event_flags_create`, `OsThreadCreateEx` | `BrowseImageMain` |
| `801726ac` | `BrowseAaaStop` | 100 | Dati: `txBrowseAaaEvents` | `_tx_event_flags_get`, `_tx_event_flags_delete`, `ApsPipePost` | `BrowseImageMain` |
| `80172710` | `AppCsInit` | 24 | Breve; unica chiamata a `_tx_mutex_create`. Testi: `Free Params`. Dati: `txCSMutex` | `_tx_mutex_create` | `AppInit` |

## Zcam/Commands/AppCs.c

5 funzioni, da `80172728` a `80172cb4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80172728` | `AppCsUpdateFsp` | 232 | Testi: `C:\FSP.BIN`, `Failed to save FSP.`, `FSP saved successfully.` +2. Dati: `txCSMutex`, `puwAppColdStorage`, `uwAppColdStorageSize` | `_tx_mutex_get`, `AppResourceWrite`, `_tx_mutex_put`, `Printf_B`, `__assfail` | `I43_UpdateFSP`, `OnUpdateFsp` |
| `80172810` | `AppCsUpdateUsp` | 440 | Testi: `B:\USP.BIN`, `SP.BIN`, `Failed to save USP. Resource formated - 0x%X.` +4. Dati: `txCSMutex`, `puwAppColdStorage`, `uwAppColdStorageSize` +1 | `_tx_mutex_get`, `AppResourceWrite`, `AppMediaFormat`, `Printf_B`, `_tx_mutex_put` +1 | `I43_UpdateUSP`, `OnUpdateUsp` |
| `801729c8` | `AppCsRestore` | 580 | Testi: `C:\FSP.BIN`, `BrowseImage`, `FSP.BIN` +5. Dati: `bAccessUspInSecondaryPartitionC`, `txCSMutex`, `puwAppColdStorage` +1 | `AppResourceGetSize`, `Printf_B`, `PoolCallocEx`, `_tx_mutex_get`, `AppResourceRead` +4 | `I43_RevertFSP`, `I43_RestoreUSP`, `OnRestoreUsp`, `OnRevertFsp` |
| `80172c0c` | `AppCsSetParam` | 168 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `puwAppColdStorage != NULL`. Dati: `txCSMutex`, `puwAppColdStorage` | `_tx_mutex_get`, `memcpy`, `_tx_mutex_put`, `__assfail` | `I43_SetFreeParams`, `OnSetFreeParams` |
| `80172cb4` | `AppCsGetParam` | 168 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `puwAppColdStorage != NULL`. Dati: `txCSMutex`, `puwAppColdStorage` | `_tx_mutex_get`, `memcpy`, `_tx_mutex_put`, `__assfail` | `I43_GetFreeParams`, `OnGetFreeParams` |

## Tra Zcam/Commands/AppCs.c e Zcam/Servers/Browse/BrowseServer.c

17 funzioni, da `80172d5c` a `801737d0`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80172d5c` | `BrowseOrigBufferSet` | 84 | Dati: `sEmptyOrigImageBuffer`, `ulOrigBufferFlag` | — | `BrowseOnImageZoom` |
| `80172db0` | `BrowseOrigBufferReset` | 60 | Dati: `sEmptyOrigImageBuffer`, `ulOrigBufferFlag` | — | `BrowseOnInit`, `BrowseOnModeStart` |
| `80172dec` | `BrowseOrigBufferUpdate` | 96 | Dati: `ulOrigBufferFlag`, `sEmptyOrigImageBuffer` | — | `BrowseOnImageZoom` |
| `80172e4c` | `BrowseOrigBufferGet` | 92 | Dati: `sEmptyOrigImageBuffer`, `ulOrigBufferFlag` | — | `BrowseOnImageZoom`, `BrowseOnEditImageCrop` |
| `80172ea8` | `BrowseOnInit` | 752 | Testi: `BrowseImage`. Dati: `txBrowseImgMutex`, `ulBrowseImgProcessConf`, `bUpdateIndexDispOnSetCurrImg` +14 | `_tx_mutex_create`, `BrowseOrigBufferReset`, `BrowseIndexInit`, `BrowseImageInit`, `BrowseMenuInit` +3 | `BrowseServer` |
| `80173198` | `BrowseEndMode` | 172 | Testi: `BrowseEndMode`. Dati: `uiBrowseMode` | `Printf_B`, `BrowseMpeg4End`, `BrowseIndexEnd`, `BrowseImageEnd`, `BrowseMovieEnd` +1 | `BrowseOnActive`, `BrowseOnModeStart`, `BrowseOnModeEnd` |
| `80173244` | `BrowseStartMode` | 84 | Chiama tramite puntatore | `BrowseMpeg4Start`, `BrowseIndexStart`, `BrowseImageStart`, `BrowseMovieStart`, `BrowseMenuStart` | `BrowseOnModeStart`, `BrowseOnModeEnd` |
| `80173298` | `BrowseAbortMode` | 76 | Dati: `bBrowseAbort`, `uiBrowseMode` | `BrowseMovieSetState`, `BrowseMpeg4SetState` | `BrowseOnActive`, `BrowseOnModeStart` |
| `801732e4` | `BrowseOnIsActive` | 16 | Dati: `uiBrowseState` | — | `BrowseServer` |
| `801732f4` | `BrowseOnActive` | 260 | Testi: `Main`, `BrowseOnActive`. Dati: `uiBrowseMode`, `uiBrowseState` | `SmdbModePhaseToId`, `Printf_B`, `SmdbSwitchToSlotMac`, `BrowseAudioInit`, `BrowseAudioEnd` +2 | `BrowseServer` |
| `801733f8` | `BrowseOnExit` | 36 | Breve; unica chiamata a `Printf_B`. Testi: `BrowseOnExit` | `Printf_B` | `BrowseServer` |
| `8017341c` | `BrowseOnLayerShow` | 160 | Dati: `bBrowseDisplayImage` | `LayerGetHandle`, `LayerHold`, `LayerShow`, `LayerRelease` | `BrowseServer` |
| `801734bc` | `BrowseOnDriveMounted` | 36 | Breve; unica chiamata a `Printf_B`. Testi: `BrowseOnDriveMounted` | `Printf_B` | `BrowseServer` |
| `801734e0` | `BrowseOnModeStart` | 388 | Testi: `BrowseOnModeStart`. Dati: `uiBrowseMode`, `bBrowseDisplayBufferKeep`, `uiBrowseState` +2 | `Printf_B`, `BrowseMpeg4SetDisplayBufferKeep`, `BrowseEndMode`, `BrowseOrigBufferReset`, `BrowseStartMode` +1 | `BrowseServer` |
| `80173664` | `BrowseOnModeEnd` | 304 | Testi: `BrowseOnModeEnd`. Dati: `bBrowseAbort`, `uiBrowseState`, `uiBrowseDisplayCurrentIndex` +3 | `Printf_B`, `BrowseEndMode`, `BrowseStartMode` | `BrowseServer` |
| `80173794` | `BrowseOnIndexShift` | 60 | Dati: `uiBrowseMode` | `BrowseIndexShift` | `BrowseServer` |
| `801737d0` | `BrowseOnIndexQuery` | 64 |  | `BrowseIndexGetFirst` | `BrowseServer` |

## Zcam/Servers/Browse/BrowseServer.c

17 funzioni, da `80173810` a `80174dfc`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80173810` | `BrowseOnIndexConfig` | 80 | Testi: `BrowseOnIndexConfig` | `Printf_B`, `BrowseIndexConfig`, `PoolFreeEx` | `BrowseServer` |
| `80173860` | `BrowseOnIndexGetFirst` | 32 | Testi: `BrowseOnIndexGetFirst` | `Printf_B`, `BrowseIndexGetFirst` | `BrowseServer` |
| `80173880` | `BrowseOnIndexSetCurrentImage` | 84 | Dati: `uiBrowseState`, `uiBrowseMode` | `BrowseIndexSelectCurrentObject` | `BrowseServer` |
| `801738d4` | `BrowseOnImageZoom` | 896 | Dati: `uiBrowseMode`, `psCurrentOperateBuffer`, `uiBrowseState` +9 | `PoolFreeEx`, `StretchBltImage`, `BrowseImageUpdate`, `BrowseOrigBufferSet`, `ApsIsImageOverlappedBufferEnable` +8 | `BrowseServer` |
| `80173c54` | `BrowseOnDisplayWindow` | 756 | Testi: `BrowseOnDisplayWindow - %d %d`. Dati: `uiBrowseMode`, `uiBrowseState`, `bBrowseImageKeepAr` +5 | `Printf_B`, `PoolFreeEx`, `BrowseMenuRedrawBuffer`, `BrowseMpeg4SetDisplayWindow`, `HostPostMessage` +5 | `BrowseServer` |
| `80173f48` | `BrowseOnGetImageBuffer` | 72 | Dati: `psCurrentOperateBuffer` | — | `BrowseServer` |
| `80173f90` | `BrowseOnEditImageDrc` | 248 | Testi: `BrowseOnEditImageDrc`, `BrowseOnEditImageDrc - Failed`, `BrowseOnEditImageDrc - Drc end`. Dati: `psCurrentOperateBuffer` | `Printf_B`, `PoolFreeEx`, `EditImageDrc`, `AppSetStatusInfo`, `HostPostMessage` +1 | `BrowseServer` |
| `80174088` | `BrowseOnEditImageRotate` | 360 | Testi: `BrowseOnEditImageRotate`, `BrowseOnEditImageRotate - Failed to rotate`, `%s %d uSec` +2. Dati: `psCurrentOperateBuffer`, `gulChipFreq`, `_libc_data` +3 | `Printf_B`, `_tx_counter_get`, `EditImageRotate`, `AppSetStatusInfo`, `HostPostMessage` +2 | `BrowseServer` |
| `801741f0` | `BrowseOnEditImageRotatePreProcess` | 224 | Dati: `uiBrowseImageDisplaySizeX`, `uiBrowseImageDisplaySizeY` | `EditImageRotate`, `DisplayGetCaps` | `BrowseOnEditImageRotateDisplay` |
| `801742d0` | `BrowseOnEditImageRotateDisplay` | 1052 | Testi: `BrowseOnEditImageRotateDisplay - Failed in funct…`, `BrowseOnEditImageRotateDisplay`, `BrowseOnEditImageRotateDisplay - Failed in buffe…` +3. Dati: `bBrowseDisplayImgRotationEn`, `psCurrentOperateBuffer`, `sOrgCurrentDisplayBuffer` +12 | `Printf_B`, `AppSetStatusInfo`, `HostPostMessage`, `AppGetCurrentObject`, `PoolAllocEx` +6 | `BrowseServer` |
| `801746ec` | `BrowseOnEditImagePhotoFrame` | 332 | Testi: `BrowseOnEditImagePhotoFrame - Failed to paste fr…`, `BrowseOnEditImagePhotoFrame - display buffer`, `BrowseOnEditImagePhotoFrame - Photo frame paste …` +1. Dati: `gpsPhotoFrameSetting`, `psCurrentOperateBuffer` | `Printf_B`, `AppSetStatusInfo`, `HostPostMessage`, `AppGetDramBlockBuffer`, `ApsPastePhotoFrameOnImage` +1 | `BrowseServer` |
| `80174838` | `BrowseOnEditImageScale` | 344 | Testi: `BrowseOnEditImageScale`. Dati: `psCurrentOperateBuffer`, `sBrowseZoomPreScale`, `uwEditImageCodeReturn1` +1 | `Printf_B`, `PoolFreeEx`, `EditImageScale`, `AppSetStatusInfo`, `HostPostMessage` +1 | `BrowseServer` |
| `80174990` | `BrowseOnEditImageCrop` | 472 | Testi: `BrowseOnEditImageCrop`. Dati: `sBrowseZoomPreScale`, `psCurrentOperateBuffer`, `uwEditImageCodeReturn1` +1 | `Printf_B`, `PoolFreeEx`, `ApsIsImageOverlappedBufferEnable`, `EditImageCrop`, `AppSetStatusInfo` +3 | `BrowseServer` |
| `80174b68` | `BrowseOnEditImageFlip` | 300 | Testi: `BrowseOnEditImageFlip`. Dati: `psCurrentOperateBuffer`, `sBrowseZoomPreScale`, `uwEditImageCodeReturn1` +1 | `Printf_B`, `PoolFreeEx`, `EditImageFlip`, `AppSetStatusInfo`, `AppSetStatusEvent` +1 | `BrowseServer` |
| `80174c94` | `BrowseOnEditImageLdc` | 168 | Testi: `BrowseOnEditImageLdc`, `BrowseOnEditImageLdc - Failed`, `BrowseOnEditImageLdc - end`. Dati: `psCurrentOperateBuffer` | `Printf_B`, `EditImageLdc`, `AppSetStatusInfo`, `HostPostMessage`, `AppSetStatusEvent` | `BrowseServer` |
| `80174d3c` | `BrowseOnEditImageShow` | 192 | Testi: `BrowseOnEditImageShow`, `BrowseOnEditImageShow - Failed`. Dati: `bBrowseImageKeepAr`, `uiBrowseImageDisplaySizeX`, `bBrowseImageCentered` +3 | `Printf_B`, `BrowseImageShow`, `AppSetStatusInfo`, `HostPostMessage`, `AppSetStatusEvent` | `BrowseServer` |
| `80174dfc` | `BrowseOnEditImageSave` | 596 | Testi: `File`, `Resource`, `BrowseOnEditImageSave%s` +2. Dati: `psCurrentOperateBuffer`, `uiBrowseMode`, `sBrowseZoomPreScale` +3 | `Printf_B`, `EditImageScale`, `EditImageSave`, `PoolFreeEx`, `AppSetStatusInfo` +5 | `BrowseServer` |

## Tra Zcam/Servers/Browse/BrowseServer.c e Zcam/Api/ApiOsd.c

32 funzioni, da `80175050` a `80175f70`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80175050` | `BrowseOnAudio` | 328 | Testi: `BrowseOnAudio %d` | `Printf_B`, `AudioSetAttribute`, `ApsAudioWavChangeDirection`, `ApsWavGetEvent`, `ApsWavSetAudioRecording` +6 | `BrowseOnAudioCommand`, `BrowseServer` |
| `80175198` | `BrowseOnAviSetAutoPlay` | 56 |  | `MovieSetCaps`, `BrowseMpeg4AutoPlay` | `AppSetParamLong`, `BrowseServer` |
| `801751d0` | `BrowseOnMenuSetWidth` | 16 | Dati: `uwMenuWidth` | — | `AppSetParamLong`, `BrowseServer` |
| `801751e0` | `BrowseOnMenuSetHeight` | 16 | Dati: `uwMenuHeight` | — | `AppSetParamLong`, `BrowseServer` |
| `801751f0` | `BrowseOnAudioCommand` | 204 | Chiama tramite puntatore | `BrowseOnAudio` | `BrowseServer` |
| `801752bc` | `BrowseOnSetRecordingTime` | 60 | Testi: `BrowseOnSetRecordingTime %d`. Dati: `ulAudioRecordTime` | `Printf_B` | `BrowseServer` |
| `801752f8` | `BrowseOnSetAudioCompression` | 60 | Testi: `BrOnSetAudioCmp %d`. Dati: `uiAudioRecordCompression` | `Printf_B` | `BrowseServer` |
| `80175334` | `BrowseOnSetAudioSampleRate` | 16 | Dati: `uiAudioRecordRate` | — | `BrowseServer` |
| `80175344` | `BrowseOnSetAudioRecordChannels` | 16 | Dati: `uiAudioRecordChannels` | — | `BrowseServer` |
| `80175354` | `BrowseOnActivatePip` | 140 | Dati: `uiBrowseMode` | `BrowseIndexActivatePip`, `BrowseImageActivatePip`, `BrowseMenuActivatePip` | `BrowseServer` |
| `801753e0` | `BrowseOnEditImageMode` | 168 | Dati: `bEditImageMode` | `AppGetCurrentObject`, `AppDcfGetObjectInfo`, `BrowseImageStart`, `BrowseImageEnd` | `BrowseServer` |
| `80175488` | `BrowseOnAudioPort` | 32 | Breve; unica chiamata a `ApsAudioPort` | `ApsAudioPort` | `BrowseServer` |
| `801754a8` | `BrowseOnDownscaleRatio` | 32 | Breve; unica chiamata a `BrowseMpeg4SetRatio` | `BrowseMpeg4SetRatio` | `BrowseServer` |
| `801754c8` | `BrowseOnSetDisplayBufferKeep` | 44 | Dati: `bBrowseDisplayBufferKeep` | — | `BrowseServer` |
| `801754f4` | `BrowseOnSetIpbSendFlag` | 32 | Breve; unica chiamata a `BrowseMpeg4SetSendIpbFlag` | `BrowseMpeg4SetSendIpbFlag` | `AppSetParamLong` |
| `80175514` | `BrowseServer` | 1924 | Testi: `Unknown message %d %d`, `Exit browse server`. Dati: `uiBrowseMode` | `ApsPipeReceive`, `EditImageSetImageProcessing`, `BrowseOnSetAudioSampleRate`, `BrowseOnSetRecordingTime`, `BrowseSelectOperateBuffer` +56 | via puntatore: `BrowseServerInit` |
| `80175c98` | `BrowseServerInit` | 112 | Testi: `BrowseServer` | `ApsPipeOpen`, `ApsPipePost`, `OsThreadCreateStatic` | `AppPreInit` |
| `80175d08` | `BrowseOnSetEditImageRotateDisplay` | 40 | Dati: `bBrowseDisplayImgRotationEn` | — | `AppSetParamLong` |
| `80175d30` | `StillDraftSetImageSize` | 76 | Dati: `sDraftFrameStatus` | — | `StillOnSetImageSize` |
| `80175d7c` | `StillDraftGetImageSize` | 28 | Dati: `sDraftFrameStatus` | — | `StillPreviewMain` |
| `80175d98` | `StillDraftGetCurrentMode` | 12 | Restituisce `sDraftFrameStatus+0x4` | — | — |
| `80175da4` | `StillDraftSetCurrentMode` | 8 | Vuota: non fa nulla | — | — |
| `80175dac` | `StillDraftGetCurrentStatus` | 12 | Restituisce `sDraftFrameStatus` | — | `StillPreviewMain` |
| `80175db8` | `StillDraftSetCurrentStatus` | 12 | Imposta `sDraftFrameStatus` | — | — |
| `80175dc4` | `StillDraftFrameRelease` | 12 | Azzera `sDraftFrameStatus` | — | `StillPreviewMain` |
| `80175dd0` | `StillDraftFrameEnable` | 120 | Dati: `sDraftFrameStatus` | `SensorGetCaps`, `SensorRequestVideoStillFrame` | `StillOnModeStart` |
| `80175e48` | `I43_SetOSDCLUTEx` | 60 |  | `AppOsdSetClut` | `MonitorOsdRegHwClut`, `SpectraCoreSetPalette`, `UpdateCLUT` |
| `80175e84` | `I43_SetFDCLUT` | 52 |  | `AppOsdFdSetClut` | — |
| `80175eb8` | `I43_SetOSDDisplayAttr` | 56 |  | `AppOsdSetAttribute` | `AeHWScreenClear`, `AeDebugDisplayYRGB`, `TM_OSDClearPart`, `MonitorOsdDrawText`, `Adj_Tilt_ScriptDisplay` +29 |
| `80175ef0` | `I43_OSDDrawShape` | 56 |  | `AppOsdDrawShape` | `AeHWScreenClear`, `AeDebugDisplayYRGB`, `TM_OSDClearPart`, `Adj_Tilt_ScriptDisplay`, `PuntOSDDisplay` +13 |
| `80175f28` | `I43_OSDDrawFile` | 72 |  | `AppOsdDrawFile` | — |
| `80175f70` | `I43_OSDTextOutID` | 48 | Breve; unica chiamata a `AppOsdTextOutId` | `AppOsdTextOutId` | `OSDTextOutID` |

## Zcam/Api/ApiOsd.c

4 funzioni, da `80175fa0` a `801760c8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80175fa0` | `I43_OSDTextOut` | 156 | Dati: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppOsdTextOut`, `OsSysHaltEx` | `OSDTextOut` |
| `8017603c` | `I43_DBTextOut` | 56 |  | `AppDBTextOut` | — |
| `80176074` | `I43_OSDDrawTextID` | 84 |  | `AppOsdDrawTextId` | `OSDDrawTextID` |
| `801760c8` | `I43_OSDDrawText` | 224 | Dati: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppOsdDrawText`, `OsSysHaltEx` | `MonitorOsdDrawText`, `TextDraw`, `OSDDrawText` |

## Tra Zcam/Api/ApiOsd.c e Zcam/Commands/AppSensor.c

15 funzioni, da `801761a8` a `8017702c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801761a8` | `I43_LoadFontFile` | 40 | Breve; unica chiamata a `AppLoadFont` | `AppLoadFont` | — |
| `801761d0` | `I43_LoadStringFile` | 40 | Breve; unica chiamata a `AppLoadStringFile` | `AppLoadStringFile` | — |
| `801761f8` | `I43_SetHLRect` | 72 |  | `AppOsdSetHlRect` | — |
| `80176240` | `I43_ConfigHLRect` | 96 |  | `AppOsdConfigHlRect` | — |
| `801762a0` | `I43_ShowHLRect` | 40 | Breve; unica chiamata a `AppOsdShowHlRect` | `AppOsdShowHlRect` | `HCE_SetDisplayMode` |
| `801762c8` | `I43_SetFDHLRect` | 96 |  | `AppOsdSetFdHlRect` | — |
| `80176328` | `I43_ShowFDHLRect` | 32 | Breve; unica chiamata a `AppOsdShowFdHlRect` | `AppOsdShowFdHlRect` | — |
| `80176348` | `I43_OSDCreateBuffer` | 60 |  | `AppOsdCreateBufferEx` | — |
| `80176384` | `I43_OSDDestroyBuffer` | 44 | Breve; unica chiamata a `AppOsdDestroyBufferEx` | `AppOsdDestroyBufferEx` | — |
| `801763b0` | `I43_OSDDuplicateBuffer` | 44 | Breve; unica chiamata a `AppOsdDuplicateBuffer` | `AppOsdDuplicateBuffer` | — |
| `801763dc` | `I43_OsdDrawGraphics` | 52 |  | `AppGrDrawGraphics` | — |
| `80176410` | `I43_OSDDuplicateAttr` | 44 | Breve; unica chiamata a `AppOsdDuplicateAttr` | `AppOsdDuplicateAttr` | — |
| `8017643c` | `SetupScalePath` | 404 | Dati: `pvBrowseImageProcessing` | `PathCreate`, `PathSetImageProcessing` | `StretchBltImage` |
| `801765d0` | `StretchBltImage` | 2652 | Testi: `Can't allocate image strips buffer.`. Dati: `AppReadI2cBurst` | `memset`, `DisplayGetCaps`, `SetupScalePath`, `PathSetImageProcConf`, `PathScaleBest` +14 | `EditImageScale`, `EditImageCrop`, `EditImageThumbCreate`, `IndexDrawObject`, `BrowseIndexDisplayScreen` +3 |
| `8017702c` | `AppSensorInit` | 52 | Dati: `bAppSensorInitDone` | `SensorInit`, `StillOnInitSensor` | `AppInitSensor`, `I43_InitSensor`, `OnInitSensor` |

## Zcam/Commands/AppSensor.c

16 funzioni, da `80177060` a `80177c18`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80177060` | `AppSensorInitWaitDone` | 148 | Testi: `Timeout waiting for bAppSensorInitDone`. Dati: `bAppSensorInitDone` | `OsThreadSleepMS`, `OsSysHaltEx` | `I43_InitSensorWaitDone` |
| `801770f4` | `AppSensorRelease` | 28 |  | `StillOnReleaseSensor`, `SensorRelease` | `I43_ReleaseSensor` |
| `80177110` | `AppSetSensorWindow` | 152 |  | `PoolAllocEx`, `ApsPipeSend` | `I43_SetSensorWindow`, `AppPcVideoSetStreamConfig`, `OnSetSensorWindow` |
| `801771a8` | `AppGetSensorWindow` | 48 | Breve; unica chiamata a `ApsPipeSend` | `ApsPipeSend` | `I43_GetSensorWindow` |
| `801771d8` | `AppSetStatisticsPattern` | 172 | Testi: `Statistics pattern is too long`. Dati: `szCurrentStatisticsPattern`, `uwCurrentStatisticsPatternStartId` | `StatisticsSetRequest`, `strlen`, `OsSysHaltEx`, `memcpy` | `I43_SetStatisticsPattern`, `MonitorSetStatisticsPattern`, `OnSetStatisticsPattern` |
| `80177284` | `AppSetStatisticsPatternBeforeMpeg4` | 68 | Testi: `ceddewdedd`. Dati: `uwCurrentStatisticsPatternStartId`, `szCurrentStatisticsPattern` | `StatisticsSetRequest` | `StillMpeg4Start` |
| `801772c8` | `AppRestoreStatisticsPattern` | 68 | Testi: `cewf`. Dati: `uwCurrentStatisticsPatternStartId`, `szCurrentStatisticsPattern` | `StatisticsSetRequest` | `StillCalibrationMain`, `StillMpeg4End` |
| `8017730c` | `AppSetCcd` | 100 |  | `ApsPipeSend` | `I43_SetCCD`, `OnSetCcd` |
| `80177370` | `AppSensorLoadTables` | 1768 | Testi: `A:\AGC.BIN`, `GC.BIN`, `A:\TG.BIN` +8. Dati: `bSecondSensorTable`, `AppReadI2cBurst` | `HceGetSensorTables`, `AppResourceRead`, `PoolAllocEx`, `PoolFreeEx` | `StillOnActive`, `Filter`, `StillCaptureRawFromRawIn` |
| `80177a58` | `AppSensorStrobeConfig` | 44 | Breve; unica chiamata a `ApsPipeSend` | `ApsPipeSend` | `I43_ConfigFlashTrigger`, `I43_ConfigFlashTriggerEx`, `OnConfigFlashTrigger` |
| `80177a84` | `AppSensorRerConfig` | 156 |  | `PoolAllocEx`, `ApsPipeSend` | `I43_ConfigRER`, `OnConfigRER` |
| `80177b20` | `AppSetRERMode` | 44 | Breve; unica chiamata a `ApsPipeSend` | `ApsPipeSend` | `I43_EnableRER`, `OnEnableRER` |
| `80177b4c` | `AppSensorSetStrobePins` | 52 |  | `ApsPipeSend` | `I43_ConfigStrobePin`, `OnConfigStrobePin` |
| `80177b80` | `AppSensorDisableVsync` | 48 | Breve; unica chiamata a `ApsPipeSend` | `ApsPipeSend` | `I43_SensorDisableVsync` |
| `80177bb0` | `AppSetMeanBlackNoise` | 104 |  | `ApsPipeSend` | `I43_SetMeanBlackNoise`, `I43_SetMeanBlackNoiseAuto`, `OnSetMeanBlackNoise` |
| `80177c18` | `AppSetBle` | 152 |  | `PoolAllocEx`, `ApsPipeSend` | `I43_ConfigBlackLevel`, `OnSetBle`, `OnConfigBlackLevel` |

## Tra Zcam/Commands/AppSensor.c e Zcam/Algorithms/Hist/Hist.c

6 funzioni, da `80177cb0` a `80177d94`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80177cb0` | `AppSetCustomExposure` | 40 | Breve; unica chiamata a `SensorSetCustomExposureEntry` | `SensorSetCustomExposureEntry` | `I43_SetCustomExposure`, `OnSetCustomExposure` |
| `80177cd8` | `AppSensorInterfaceConfig` | 116 |  | `ApsPipeSend` | `I43_ConfigSensorInterface` |
| `80177d4c` | `HistInit` | 16 | Breve; unica chiamata a `StatisticsRegisterProcessFuncCapture` | `StatisticsRegisterProcessFuncCapture` | `StillOnInit` |
| `80177d5c` | `HistStatPreviewOpen` | 44 | Breve; unica chiamata a `StatisticsOpen`. Dati: `hHistStat` | `StatisticsOpen` | `StillHistMain` |
| `80177d88` | `HistStatPreviewClose` | 12 | Breve; unica chiamata a `StatisticsClose`. Dati: `hHistStat` | `StatisticsClose` | `StillHistMain` |
| `80177d94` | `HistStatPreviewClear` | 8 | Vuota: non fa nulla | — | — |

## Zcam/Algorithms/Hist/Hist.c

5 funzioni, da `80177d9c` a `80177ed4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80177d9c` | `HistStatProcessFrame` | 248 | Dati: `hHistStat` | `StatisticsRead`, `PoolFreeEx`, `HistOpenProcessFrame` | `StillHistMain` |
| `80177e94` | `HistStatPlaybackOpen` | 44 | Breve; unica chiamata a `StatisticsOpen`. Dati: `hHistStat` | `StatisticsOpen` | `BrowseHistMain` |
| `80177ec0` | `HistStatPlaybackClose` | 12 | Breve; unica chiamata a `StatisticsClose`. Dati: `hHistStat` | `StatisticsClose` | `BrowseHistMain` |
| `80177ecc` | `HistStatPlaybackClear` | 8 | Vuota: non fa nulla | — | — |
| `80177ed4` | `HistStatProcessFramePlayback` | 228 | Dati: `hHistStat` | `StatisticsRead`, `PoolFreeEx`, `HistOpenProcessFramePlayback` | `BrowseHistMain` |

## Tra Zcam/Algorithms/Hist/Hist.c e Zcam/Commands/HceDirect.c

16 funzioni, da `80177fb8` a `80179304`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80177fb8` | `HistCaptureProcessFrame` | 164 | Dati: `hHistStat` | `StatisticsRead`, `HistOpenProcessFrameCapture` | via puntatore: `HistInit` |
| `8017805c` | `BrowseMenuInit` | 128 | Testi: `MenuRedraw`. Dati: `hMenuBitmap`, `hMenuDc`, `txMenuRedraw` +5 | `_tx_mutex_create` | `BrowseOnInit` |
| `801780dc` | `BrowseMenuShowBuffer` | 680 | Dati: `hMenuDisplayDc`, `uwMenuWidth`, `uwMenuHeight` +3 | `LayerGetHandle`, `GdiGetDisplayMemoryBuffer`, `LayerGetScaleRatio`, `LayerHold`, `LayerSetFrameBuffer` +6 | `BrowseMenuStart`, `BrowseMenuDoPip`, `BrowseMenuRedrawBuffer` |
| `80178384` | `BrowseMenuStart` | 824 | Dati: `uiBrowseMode`, `uwMenuWidth`, `uwMenuHeight` +11 | `GdiSetRect`, `GdiCreateDisplayContextEx`, `GdiSelectFont`, `GdiGetRectWidth`, `GdiGetRectHeight` +9 | `BrowseStartMode` |
| `801786bc` | `BrowseMenuEnd` | 280 | Testi: `BrowseMenuEnd`. Dati: `ptxMenuPip`, `hMenuBitmap`, `hMenuDc` +2 | `Printf_B`, `LayerGetHandle`, `LayerShow`, `GdiDeleteBitmap`, `GdiSelectBitmap` +3 | `BrowseEndMode` |
| `801787d4` | `BrowseMenuDoPip` | 716 | Dati: `hMenuDisplayDc`, `hMenuBitmap`, `txMenuRedraw` +1 | `GdiGetDeviceCaps`, `GdiCreateCompatibleBitmapEx`, `DisplaySwitchLock`, `PipModeGetActiveState`, `DisplaySwitchLockPending` +14 | via puntatore: `BrowseMenuActivatePip` |
| `80178aa0` | `BrowseMenuActivatePip` | 56 | Dati: `ptxMenuPip` | `PipModeThreadControl` | `BrowseOnActivatePip` |
| `80178ad8` | `BrowseMenuRedrawBuffer` | 372 | Dati: `txMenuRedraw`, `bMenuRedrawMode`, `hMenuDc` +4 | `_tx_mutex_get`, `PipModeGetActiveState`, `_tx_mutex_put`, `BrowseMenuShowBuffer`, `GdiSelectFont` +1 | `BrowseOnDisplayWindow`, `AppSelectDisplayEx` |
| `80178c4c` | `BrowseMenuFastDoubleBufferSwitch` | 284 | Dati: `byMenuBitmapCurrent`, `hMenuDc`, `hAppGrFont` +8 | `LayerGetHandle`, `GdiSelectFont`, `GdiSelectBitmap`, `GdiGetDisplayMemoryBuffer`, `LayerHold` +5 | `AppDisplayWindow` |
| `80178d68` | `BrowseMenuGetDisplayBuffer` | 184 | Dati: `hMenuDisplayDc`, `byMenuBitmapCurrent`, `hMenuBitmap` | `GdiGetDeviceCaps`, `GdiGetBitmapBits` | `AppGetDramBlockBuffer` |
| `80178e20` | `DirectScaleYUV` | 424 |  | `CPU_InvalidateDCacheRegion`, `PathCreate`, `PathScaleBest`, `PathDestroy`, `CPU_FlushDCacheRegion` | `ADS_Text_YUV`, `ADS_ScaleYUV`, `AwbDirectScaleYUV`, `zoom_effect`, `AddNoise_View` +8 |
| `80178fc8` | `DirectConvertRawToYuv` | 748 | Dati: `uiStillImageProcessingEnable` | `PathCreate`, `StillImgProcessUpdate`, `PathImageProcessingCreate`, `PathSetImageProcessing`, `StillResourceLock` +5 | — |
| `801792b4` | `DirectPoolSelect` | 12 | Imposta `hCurrentPool` | — | `PreloadWav`, `HapticSound_Play` |
| `801792c0` | `DirectPoolGetCurrent` | 12 | Restituisce `hCurrentPool` | — | `PM_WavInteractiveTest`, `PreloadWav`, `HapticSound_Play`, `OSDInit` |
| `801792cc` | `DirectCurrPoolAllocEx` | 56 | Dati: `hCurrentPool` | `PoolAllocEx` | — |
| `80179304` | `DirectPoolDestroy` | 56 | Dati: `hCurrentPool` | `PoolDestroy` | — |

## Zcam/Commands/HceDirect.c

157 funzioni, da `8017933c` a `801802b8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8017933c` | `DirectDecompressEx` | 1068 | Testi: `Bad quantization tables (3)!!!`, `Wrong compression format!!!`, `JPEG path pass couldn't be created !!!`. Dati: `AppReadI2cBurst` | `memset`, `ApsJpegFindEOIMarker`, `JpegOpen`, `ApsCmpAllocDqt`, `Printf_B` +10 | — |
| `80179768` | `DirectCompress` | 588 |  | `memset`, `CPU_InvalidateDCacheRegion`, `PathCreate`, `PathSubmit`, `PathGo` +7 | — |
| `801799b4` | `DirectCreateMovieFrame` | 552 | Testi: `Currently only support YUV422 format.`, `2 format.`, `rt YUV422 format.` +4 | `OsSysHaltEx`, `ApsJpegCreate`, `Printf_B`, `PoolFreeEx`, `MovieGetCaps` +3 | — |
| `80179bdc` | `DirectImageOpen2` | 680 |  | `PoolAllocEx`, `AppResourceGetPath`, `AppDcfGetFileType`, `PoolFreeEx`, `ApsLoadObject` +4 | `LoadImageBlockbuffer`, `DCMSync::ExtractPhoto(unsigned char*, u…`, `FR_GetPersonList` |
| `80179e84` | `DirectImageSave` | 840 | Testi: `DirectImageSave(): File format is not supported!…`, `(DirectImageSave) Illegal BRC mode`, `YuvFrameEvent`. Dati: `hAppGrFont`, `uwBigThumbHSize`, `uwBigThumbVSize` +4 | `OsSysHaltEx`, `PoolCallocEx`, `StillCaptureGetFileSize`, `strlen`, `PoolAllocEx` +12 | `DirectSaveYUV` |
| `8017a1cc` | `DirectIPGetIPData` | 640 | Dati: `pvImageProcessing`, `pvAppImageProcessing`, `pvBrowseAppImageProcessing` +5 | `AppGetImageProcessingFilterType`, `AppGetImageProcessingFilterIndex` | `DirectImageProcessing` |
| `8017a44c` | `DirectImageProcessing` | 1460 | Testi: `DirectImageProcessint(): Image dimension must be…`, `Format %d is not supported.`. Dati: `pvBrowseAppImageProcessing`, `pvImageProcessing`, `pvIpuHqImageProcessing` | `memset`, `OsSysHaltEx`, `LdcProcessImage`, `Printf_B`, `PathCreate` +9 | `dcm_extract_color` |
| `8017aa00` | `DirectSaveYUV` | 140 |  | `DirectImageSave` | — |
| `8017aa8c` | `DirectFsFileOpen` | 408 |  | `AppMediaGetCurrentHandle`, `AppMediaGetFilePath`, `PoolAllocEx`, `_fx_file_open`, `PoolFreeEx` +5 | `AeDebugLogWrite`, `AeDebugFileWrite`, `OIS_Download`, `DirectImageOpen`, `AeModifyDefectBin` +99 |
| `8017ac24` | `DirectFsFileClose` | 208 |  | `_fx_file_close`, `_fx_media_flush`, `PoolFreeEx`, `AppMassStorageSetFsStatus` | `AeDebugLogWrite`, `AeDebugFileWrite`, `OIS_Download`, `DirectImageOpen`, `AeModifyDefectBin` +108 |
| `8017acf4` | `DirectFsFileRead` | 44 | Breve; unica chiamata a `_fx_file_read` | `_fx_file_read` | `OIS_Download`, `DirectImageOpen`, `AeModifyDefectBin`, `AeAddLoadPercentToLSCBin`, `AeHWReadLensShadingLutFile` +51 |
| `8017ad20` | `DirectImageOpen` | 668 | Dati: `uiAppFileType`, `fxAppMedia` | `DirectFsFileOpen`, `AppMediaGetCurrentIdFunc`, `AppGetCurrentObject`, `AppDcfGetFilePath`, `AppFileGetAttributes` +7 | — |
| `8017afbc` | `DirectFsFileWrite` | 32 | Breve; unica chiamata a `_fx_file_write` | `_fx_file_write` | `AeDebugLogWrite`, `AeDebugFileWrite`, `AeModifyDefectBin`, `AeAddLoadPercentToLSCBin`, `AeAdjustFileWritingforLensShading_GB` +65 |
| `8017afdc` | `DirectFsFileTell` | 32 | Breve; unica chiamata a `_fx_file_tell` | `_fx_file_tell` | `IPC_FileLoad`, `FR_Device_FileSeekBy`, `FR_Device_FileSeekEnd`, `FR_Device_FileTell`, `_osd_init_essential` |
| `8017affc` | `DirectFsFileSeek` | 32 | Breve; unica chiamata a `_fx_file_seek` | `_fx_file_seek` | `IPC_RawLoad`, `check_mpeg_id`, `FR_Device_FileSeekTo`, `FR_GetFaceNum_WithoutEngine`, `get_maker_note_tag` |
| `8017b01c` | `DirectFsFileRelSeek` | 32 | Breve; unica chiamata a `_fx_file_relative_seek` | `_fx_file_relative_seek` | `IPC_FileLoad`, `IPC_LoadDebugInfo`, `IPC_RawLoad`, `FR_Device_FileSeekBy`, `FR_Device_FileSeekEnd` +2 |
| `8017b03c` | `DirectFsFileGetLine` | 64 |  | `_fx_file_get_line`, `strlen` | `MountMedia` |
| `8017b07c` | `DirectFsDirectoryChange` | 768 | Testi: `%s\%s`, `\%s` | `toupper`, `strcmp`, `AppMediaGetCurrentHandle`, `_fx_directory_default_get`, `strncmp` +5 | `MonitorCd`, `Recycle_CreateFolder`, `Recycle_Update_List`, `DateSort_GetFileDate`, `Sub_Cmd_Delete_AllImage_ForBurnIn` +10 |
| `8017b37c` | `DirectFsDelete` | 252 |  | `AppMediaGetCurrentHandle`, `strcpy`, `AppMassStorageSetFsStatus`, `_fx_directory_name_test`, `_fx_directory_delete` +3 | `AeModifyDefectBin`, `TM_CheckDefectPixel`, `TM_CheckLensShading`, `AeDebugCopyDirectFsFile`, `MonitorDelete` +29 |
| `8017b478` | `DirectFsUnicodeDelete` | 212 |  | `AppMediaGetCurrentHandle`, `_fx_directory_unicode_name_test`, `_fx_file_unicode_delete`, `_fx_media_flush`, `_fx_directory_unicode_delete` | — |
| `8017b54c` | `DirectFsRename` | 248 |  | `AppMediaGetCurrentHandle`, `AppMassStorageSetFsStatus`, `_fx_directory_name_test`, `_fx_directory_rename`, `_fx_file_rename` +1 | `MonitorRename` |
| `8017b644` | `DirectFsDirectoryCreate` | 196 |  | `AppMediaGetCurrentHandle`, `strcpy`, `AppMassStorageSetFsStatus`, `_fx_directory_create`, `_fx_media_flush` +1 | `MonitorMkDir`, `Recycle_CreateFolder`, `Recycle_EraseAll`, `TM_MainFCTFormatResidentMem`, `DCMSync::createDB()` |
| `8017b708` | `DirectFsDirectoryEntryGet` | 280 |  | `memset`, `AppMediaGetCurrentHandle`, `_fx_directory_next_full_entry_find`, `strncpy`, `_fx_directory_first_full_entry_find` | `MonitorDir` |
| `8017b820` | `DirectFsDirectoryEntryGetEx` | 352 |  | `memset`, `PoolAllocEx`, `AppMediaGetCurrentHandle`, `_fx_directory_next_full_entry_find`, `memcpy` +2 | — |
| `8017b980` | `DirectFsDirectoryEntryGetEx2` | 368 |  | `memset`, `AppMediaGetCurrentHandle`, `_fx_directory_next_full_entry_find`, `strncpy`, `_fx_directory_first_full_entry_find` +1 | `Recycle_Update_List`, `Sub_Cmd_Delete_AllImage_ForBurnIn`, `PM_WavInteractiveTest`, `FirmwareUpgradeStandard`, `FR_Callback_GetFileList` |
| `8017baf0` | `DirectFsAttributesRead` | 156 |  | `AppMediaGetCurrentHandle`, `_fx_directory_attributes_read`, `_fx_file_attributes_read` | `DirectFsAttributesSet`, `DirectDcfGetDirInfo` |
| `8017bb8c` | `DirectFsAttributesSet` | 152 |  | `DirectFsAttributesRead`, `AppMediaGetCurrentHandle`, `_fx_directory_attributes_set`, `_fx_file_attributes_set` | — |
| `8017bc24` | `DirectFsFileDateTimeRead` | 72 |  | `AppResourceGetPath`, `_fx_file_date_time_read` | `Rotate_Handler_Enter`, `DateSort_GetFileDate`, `Get_ImageDate` |
| `8017bc6c` | `DirectFsFileDateTimeSet` | 60 |  | `AppResourceGetPath`, `_fx_file_date_time_set` | `Rotate_Handler_Enter` |
| `8017bca8` | `DirectFsMediaCheck` | 208 |  | `AppMediaGetHandle`, `PoolAllocEx`, `_fx_media_check`, `PoolFreeEx` | — |
| `8017bd78` | `DirectDcfGetDirInfo` | 868 | Testi: `JPG`, `WAV`, `MOV` +4 | `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `DcfGetRootHandle`, `DcfGetFirst`, `DcfGetInfo` +8 | `IPC_RawSave` |
| `8017c0dc` | `DirectStartVsyncInt` | 16 | Breve; unica chiamata a `CustomIsrStart` | `CustomIsrStart` | `DspDrv_Zoran_VDSync_OnOff`, `MonitorTimeCheck` |
| `8017c0ec` | `DirectStopVsyncInt` | 8 | Breve; unica chiamata a `CustomIsrStop` | `CustomIsrStop` | `DspDrv_Zoran_VDSync_OnOff` |
| `8017c0f4` | `DirectSensorCustomIsrStart` | 8 | Breve; unica chiamata a `CustomIsrStart` | `CustomIsrStart` | `AeHWSetInterruptAvTvSv` |
| `8017c0fc` | `DirectSensorCustomIsrStop` | 8 | Breve; unica chiamata a `CustomIsrStop` | `CustomIsrStop` | `IsrSetLsc`, `SdiModeStill`, `SdiModeVideo`, `AeLock` |
| `8017c104` | `DirectSensorCustomIsrDelayConfigure` | 8 | Breve; unica chiamata a `SensorCustomIsrDelayConfigure` | `SensorCustomIsrDelayConfigure` | `AeHWSetInterruptAvTvSv` |
| `8017c10c` | `DirectHandleIsr` | 28 | Testi: `Unknown ISR ID` | `CustomIsrStart`, `Printf_B` | — |
| `8017c128` | `DirectLoadFontEx` | 60 |  | `AppResourceGetPath`, `GdiLoadFontEx` | `OSDInit` |
| `8017c164` | `DirectSelectFont` | 160 | Dati: `hdcAppGr`, `hAppGrFont`, `hAppOsdFont` | `GdiSelectFont` | `OSDInit` |
| `8017c204` | `DirectDestroyFont` | 188 | Dati: `hAppOsdFont`, `hAppGrFont`, `hdcAppOsd` +2 | `GdiDeleteFont`, `GdiDeselectFont` | — |
| `8017c2c0` | `DirectGetTextExtent` | 108 | Dati: `hdcAppOsd`, `hdcAppGr` | `GdiGetTextExtentPoint` | — |
| `8017c32c` | `DirectGetTextExtentById` | 124 | Dati: `hdcAppOsd`, `hAppZst`, `hdcAppGr` | `GdiGetTextExtentPointById` | — |
| `8017c3a8` | `DirectLoadBitmapEx` | 64 | Dati: `hdcAppOsd` | `AppResourceGetPath`, `GdiLoadZbmEx` | — |
| `8017c3e8` | `DirectDestroyBitmap` | 28 | Breve; unica chiamata a `GdiDeleteBitmap` | `GdiDeleteBitmap` | — |
| `8017c404` | `DirectDrawBitmap` | 72 | Dati: `hdcAppOsd` | `GdiDrawZbmEx` | — |
| `8017c44c` | `DirectDrawBitmapEx` | 80 | Dati: `hdcAppOsd` | `GdiDrawZbmEx` | — |
| `8017c49c` | `DirectDrawBitmapBuffer` | 80 | Dati: `hdcAppOsd` | `GdiDrawZbmBuffer` | — |
| `8017c4ec` | `DirectGetCaptureInterruptId` | 8 | Breve; unica chiamata a `AppGetCaptureInterruptId` | `AppGetCaptureInterruptId` | — |
| `8017c4f4` | `DirectGetHceInterruptId` | 8 | Breve; unica chiamata a `AppGetHceInterruptId` | `AppGetHceInterruptId` | — |
| `8017c4fc` | `DirectCreateDBCompatibleString` | 200 |  | `memset`, `strcpy` | — |
| `8017c5c4` | `DirectLoadDatabaseConvertEx` | 892 | Testi: `A:\b2u.dat`, `A:\u2b.dat`, `A:\g2u.dat` +3. Dati: `sAppConvertTable` | `PoolFreeEx`, `AppResourceGetSize`, `PoolAllocEx`, `AppResourceRead` | — |
| `8017c940` | `DirectFreeDatabaseConvert` | 388 | Dati: `sAppConvertTable` | `PoolFreeEx` | — |
| `8017cac4` | `DirectEnableMic` | 68 |  | `AudioSetAttribute` | `Audio_AudioIint`, `ConfigMPEGCapture` |
| `8017cb08` | `DirectLoadWavToPoolEx` | 56 |  | `AppResourceGetPath`, `AppPreloadWav` | `SlideMusic_Control`, `PM_WavInteractiveTest`, `PreloadWav`, `HapticSound_Play` |
| `8017cb40` | `DirectPlayWavAsync` | 8 | Breve; unica chiamata a `AppPlayPreloadedWav` | `AppPlayPreloadedWav` | via puntatore: `DirectPlayWav` |
| `8017cb48` | `DirectPlayWavAsyncEx` | 8 | Breve; unica chiamata a `AppPlayPreloadedWavEx` | `AppPlayPreloadedWavEx` | via puntatore: `DirectPlayWavEx` |
| `8017cb50` | `DirectPlayWav` | 104 | Testi: `DirectPlayWav` | `OsThreadCreateEx`, `AppPlayPreloadedWav` | `AudioComm_DirectPlay` |
| `8017cbb8` | `DirectPlayWavEx` | 104 | Testi: `DirectPlayWavEx` | `OsThreadCreateEx`, `AppPlayPreloadedWavEx` | — |
| `8017cc20` | `DirectPlayWavRepeatThread` | 8 | Breve; unica chiamata a `AppPlayPreloadedWav` | `AppPlayPreloadedWav` | via puntatore: `DirectPlayWavRepeat` |
| `8017cc28` | `DirectPlayWavRepeat` | 104 | Testi: `DirectPlayWavRepeat` | `OsThreadCreateEx`, `AppPlayPreloadedWav` | `AudioComm_DirectPlayRepeat` |
| `8017cc90` | `DirectStopPlayWavRepeat` | 8 | Breve; unica chiamata a `ApsWavStopRepeat` | `ApsWavStopRepeat` | — |
| `8017cc98` | `DirectPlayPriorityWav` | 28 | Breve; unica chiamata a `AppPlayPriorityWav` | `AppPlayPriorityWav` | — |
| `8017ccb4` | `DirectDestroyWav` | 28 | Breve; unica chiamata a `AppFreePreloadedWav` | `AppFreePreloadedWav` | `SlideMusic_Control`, `PreloadWav`, `HapticSound_Play` |
| `8017ccd0` | `DirectPlayWavBuffer` | 28 | Breve; unica chiamata a `ApsWavPlayPreloaded` | `ApsWavPlayPreloaded` | — |
| `8017ccec` | `DirectBufferUnlock` | 204 |  | `PoolFreeEx`, `SensorQueueSet`, `LayerGetHandle`, `LayerQueuePush` | `HceBufferUnLock` |
| `8017cdb8` | `DirectDateStampUpdate` | 64 | Dati: `gszDateStamp` | `strlen` | — |
| `8017cdf8` | `DirectSensorSetCclkout` | 40 | Breve; unica chiamata a `SensorSetCclkout`. Dati: `ulCclkOut16Lsb` | `SensorSetCclkout` | — |
| `8017ce20` | `DirectDCFInvalidateCurrentObjectAttributes` | 156 | Dati: `uiAppFileType` | `AppMediaGetCurrentIdFunc`, `AppGetCurrentObject`, `ApsDcfGetFilePath`, `DcfSetAttributes` | — |
| `8017cebc` | `DirectDrawYuvBuffer` | 48 | Breve; unica chiamata a `AppGrDrawYuvBuffer` | `AppGrDrawYuvBuffer` | `FR_DCM_draw_bar`, `FR_List_draw` |
| `8017ceec` | `DirectCustomIsrStart` | 8 | Breve; unica chiamata a `CustomIsrStart` | `CustomIsrStart` | — |
| `8017cef4` | `DirectCustomIsrStop` | 8 | Breve; unica chiamata a `CustomIsrStop` | `CustomIsrStop` | — |
| `8017cefc` | `DcCbThread` | 252 | Chiama tramite puntatore | `_tx_semaphore_get`, `_tx_event_flags_set` | via puntatore: `DirectDcConversion` |
| `8017cff8` | `DirectDcConversion` | 1332 | Testi: `DC input image must be a multiple of 8X8 block`, `Subimage height must be less than 256`, `Subimage height must be greater than 64` +6. Dati: `AppReadI2cBurst` | `Printf_B`, `PathGetDcGeometry`, `PathCreate`, `PathSetImageProcConf`, `PathSubmit` +12 | — |
| `8017d52c` | `DirectNandReadElfCode` | 296 | Testi: `Open media fail`. Dati: `fxAppMedia`, `sAppMediaParams` | `PoolCallocEx`, `_fx_media_open`, `Printf_B`, `PoolFreeEx`, `NandReadElfCode` | — |
| `8017d654` | `DirectNandWriteProtect` | 116 |  | `AppGpioSelect`, `AppGpioConfig`, `AppGpioSet`, `AppSetNandWpMode` | — |
| `8017d6c8` | `DirectRotate` | 44 | Breve; unica chiamata a `ApsRotateYUV422Image` | `ApsRotateYUV422Image` | — |
| `8017d6f4` | `HceOsd8StretchBlit` | 8 | Restituisce sempre 1 | — | — |
| `8017d6fc` | `DirectMovAtomUpdate` | 208 |  | `ApsAvSetMovAtom`, `MovieGetCaps`, `PoolFreeEx`, `MovieSetCaps`, `PoolAllocEx` +1 | — |
| `8017d7cc` | `DirectDmaMemCopy` | 8 | Breve; unica chiamata a `DmaMemCopy` | `DmaMemCopy` | — |
| `8017d7d4` | `DirectDmaBlockCopy` | 40 | Breve; unica chiamata a `DmaBlockCopy` | `DmaBlockCopy` | `Direct_MemoryCopy` |
| `8017d7fc` | `DirectDmaClose` | 48 |  | `DmaClose`, `ScratchPadUnlock` | `DirectDmaFillLine`, `DirectDmaFillBlock` |
| `8017d82c` | `DirectDmaFillLine` | 436 | Testi: `Inefficient use of DirectDmaFillLine... Use only…` | `ScratchPadLock`, `DmaOpen`, `CPU_FlushDCacheRegion`, `DmaFill`, `DirectDmaClose` +4 | `DirectDmaFillBlock` |
| `8017d9e0` | `DirectDmaFillBlock` | 380 |  | `DirectDmaFillLine`, `ScratchPadLock`, `DmaOpen`, `CPU_FlushDCacheRegion`, `DmaFill` +2 | — |
| `8017db5c` | `DirectDmaWait` | 28 | Breve; unica chiamata a `DmaWaitComplete` | `DmaWaitComplete` | — |
| `8017db78` | `DirectGetWBValues` | 32 | Breve; unica chiamata a `AwbGetValues` | `AwbGetValues` | — |
| `8017db98` | `DirectOsdGetBuffer` | 208 |  | `DisplayResourceLock`, `AppOsdGetOsdDrawContext`, `DisplayResourceUnlock`, `GdiGetDisplayMemoryBuffer` | — |
| `8017dc68` | `DirectRiffChunkWrite` | 32 | Breve; unica chiamata a `RiffChunkWrite` | `RiffChunkWrite` | — |
| `8017dc88` | `DirectAviUpdateChunk` | 40 | Breve; unica chiamata a `ApsAviUpdateChunk` | `ApsAviUpdateChunk` | — |
| `8017dcb0` | `DirectGsiuSrWrite` | 12 | Breve; unica chiamata a `GsiuDirectSrWrite` | `GsiuDirectSrWrite` | — |
| `8017dcbc` | `DirectGsiuSrRead` | 8 | Breve; unica chiamata a `GsiuDirectSrRead` | `GsiuDirectSrRead` | — |
| `8017dcc4` | `DirectGsiuClkWrite` | 12 | Breve; unica chiamata a `GsiuDirectClkWrite` | `GsiuDirectClkWrite` | — |
| `8017dcd0` | `DirectGsiuSrStatusGet` | 8 | Breve; unica chiamata a `GsiuDirectSrStatusGet` | `GsiuDirectSrStatusGet` | — |
| `8017dcd8` | `DirectGsiuClkStatusGet` | 8 | Breve; unica chiamata a `GsiuDirectClkStatusGet` | `GsiuDirectClkStatusGet` | — |
| `8017dce0` | `DirectRiffChunkOpen` | 28 | Breve; unica chiamata a `RiffChunkOpen` | `RiffChunkOpen` | — |
| `8017dcfc` | `DirectRiffChunkRead` | 28 | Breve; unica chiamata a `RiffChunkRead` | `RiffChunkRead` | — |
| `8017dd18` | `DirectAviGetThumbnailToWrite` | 112 |  | `MovieGetCaps` | — |
| `8017dd88` | `DirectMassStorageLock` | 8 | Breve; unica chiamata a `MassStorageLock` | `MassStorageLock` | `Built_in_PC_SW` |
| `8017dd90` | `DirectMassStorageUnLock` | 8 | Breve; unica chiamata a `MassStorageUnLock` | `MassStorageUnLock` | `Built_in_PC_SW` |
| `8017dd98` | `DirectAviReadRiffChunk` | 40 | Breve; unica chiamata a `ApsAviReadRiffChunk` | `ApsAviReadRiffChunk` | — |
| `8017ddc0` | `DirectPreLoadFile` | 40 | Breve; unica chiamata a `AppGrLoadImageFile`. Dati: `hCurrentPool` | `AppGrLoadImageFile` | — |
| `8017dde8` | `DirectPreLoadConfig` | 36 | Breve; unica chiamata a `AppGrIDConfig`. Dati: `hCurrentPool` | `AppGrIDConfig` | — |
| `8017de0c` | `DirectPreLoadFileEx` | 32 | Breve; unica chiamata a `AppGrLoadImageFile` | `AppGrLoadImageFile` | — |
| `8017de2c` | `DirectPreLoadConfigEx` | 28 | Breve; unica chiamata a `AppGrIDConfig` | `AppGrIDConfig` | — |
| `8017de48` | `HceDirectGetPuPdGroupRegister` | 156 | Testi: `Incorrect Pin Value` | `GpioReadPuPdGroups`, `OsSysHaltEx` | — |
| `8017dee4` | `HceDirectGetPuPdPinRegister` | 252 | Testi: `Incorrect Pin Value` | `GpioReadPuPdPins`, `OsSysHaltEx` | — |
| `8017dfe0` | `DirectDecompressAudioFile` | 300 | Testi: `invalid size to decompress (0)`, `error opening audio file` | `memset`, `Printf_B`, `AppResourceGetPath`, `ApsDcfGetAvInfo`, `ApsAvAudioDecompress` | — |
| `8017e10c` | `DirectAudioFileInfoGet` | 248 | Testi: `error opening audio file` | `memset`, `AppResourceGetPath`, `ApsDcfGetAvInfo`, `Printf_B` | — |
| `8017e204` | `DirectCheckUsbSE1` | 28 |  | — | — |
| `8017e220` | `GetFastBootResourceMedia` | 380 | Dati: `AppReadI2cBurst` | `_fx_media_close`, `PoolFreeEx`, `PoolCallocEx`, `AppMediaGetDriverFunction`, `_fx_media_open` | `DirectFastBootResourceWrite`, `DirectFastBootResourceLoadEx` |
| `8017e39c` | `DirectFastBootResourceWrite` | 580 | Testi: `DirectFastBootResourceWrite: Invalid resource lo…`, `\RESOURCE\`, `OURCE\` +2. Dati: `pfxPrevMedia.2`, `AppReadI2cBurst` | `memset`, `HceGetResourceLocation`, `Printf_FB`, `HceGetResidentMemoryType`, `strcat` +12 | — |
| `8017e5e0` | `DirectFastBootResourceLoadEx` | 532 | Testi: `DirectFastBootResourceLoadEx: Invalid resource l…`, `\RESOURCE\`, `OURCE\`. Dati: `pfxPrevMedia.0` | `memset`, `HceGetResourceLocation`, `Printf_FB`, `HceGetResidentMemoryType`, `strcat` +9 | `DirectFastBootResourceLoad` |
| `8017e7f4` | `DirectFastBootResourceLoad` | 28 | Breve; unica chiamata a `DirectFastBootResourceLoadEx` | `DirectFastBootResourceLoadEx` | `AppInitSensorProc`, `DirectFastBootLogoDraw` |
| `8017e810` | `DirectFastBootLogoDraw` | 388 | Testi: `Load logo failure: %s`. Dati: `ppfxPrevMedia.1` | `DisplayGetCaps`, `PoolAllocEx`, `DirectFastBootResourceLoad`, `PoolFreeEx`, `Printf_B` +1 | — |
| `8017e994` | `DirectFsGetCurrentFilePath` | 36 | Breve; unica chiamata a `AppMediaGetFilePath` | `AppMediaGetFilePath` | — |
| `8017e9b8` | `DirectAviSearchVideoIndex` | 224 |  | `ApsAviGetCaps`, `ApsAviIsAudioExists`, `ApsAviIsChunkVideo` | `DirectAviGetYUVFrame` |
| `8017ea98` | `DirectUpdateThumbnail` | 624 | Testi: `DirectUpdateThumbnail: Wrong input parameter!`. Dati: `uiStillThumbCrIndex` | `MovieGetCaps`, `PoolFreeEx`, `MovieSetCaps`, `PoolAllocEx`, `StillEncoderScaleToThumbnail` +6 | `DirectAviFileCreate` |
| `8017ed08` | `DirectAviFileCreate` | 596 | Testi: `DirectAviFileCreate: Is suported for AVI only!`, `File creation fail!`. Dati: `guwMjpegFormat`, `uiAppDcfNumberingMode` | `MovieGetCaps`, `OsSysHaltEx`, `AppMediaGetCurrentHandle`, `MovieSetCaps`, `DirectUpdateThumbnail` +8 | — |
| `8017ef5c` | `DirectAviFileOpen` | 288 | Testi: `DirectAviFileOpen: Is suported for AVI only!`, `DirectAviFileOpen: Unsupported open mode!`, `DirectAviFileOpen(): failed to open AVI file for…` +1. Dati: `guwMjpegFormat` | `AppMediaGetCurrentHandle`, `OsSysHaltEx`, `ApsAviOpenFileRead`, `Printf_B`, `ApsAviOpenFileOnModify` | — |
| `8017f07c` | `DirectAviFileClose` | 220 | Testi: `DirectAviFileClose: Is suported for AVI only!`. Dati: `guwMjpegFormat` | `OsSysHaltEx`, `AppMediaGetCurrentHandle`, `ApsAviGetCaps`, `ApsAviClose`, `ApsAviCloseWrite` | `DirectAviDeleteFrame` |
| `8017f158` | `DirectAviGetYUVFrame` | 492 | Testi: `DirectAviGetYUVFrame: Is suported for AVI only!`, `DirectAviGetYUVFrame(): Video stream is absent`, `DirectAviGetYUVFrame: Invalid input parameters!`. Dati: `guwMjpegFormat`, `hGlobalPool` | `OsSysHaltEx`, `ApsAviIsVideoExists`, `DirectAviSearchVideoIndex`, `ApsAviReadChunk`, `BrowseGetMjpegDecodeFlags` +3 | — |
| `8017f344` | `DirectAviReleaseYUVFrame` | 292 | Testi: `DirectAviReleaseYUVFrame: Wrong input parameter!…` | `PoolFreeEx`, `OsSysHaltEx` | — |
| `8017f468` | `DirectAviCreateFrame` | 384 | Testi: `DirectAviCreateFrame: Wrong input parameters!`. Dati: `AppReadI2cBurst` | `ApsCmpGetScaleFactor`, `StillGetDqt`, `StillGetMjpegEncodeFlags`, `ApsJpegCreate`, `PoolFreeEx` +1 | — |
| `8017f5e8` | `DirectAviAddFrame` | 252 | Testi: `DirectAviAddFrame: Is supported for AVI only!`, `DirectAviAddFrame: Wrong input parameters!`. Dati: `guwMjpegFormat` | `AppMediaGetCurrentHandle`, `OsSysHaltEx`, `ApsAviWriteChunk` | — |
| `8017f6e4` | `DirectAviGetCaps` | 92 |  | `ApsAviGetCaps` | — |
| `8017f740` | `DirectAviDeleteFrame` | 264 | Testi: `DirectAviDeleteFrame: Is supported for AVI only!…`, `DirectAviDeleteFrame: Is not suported for movies…`. Dati: `guwMjpegFormat` | `AppMediaGetCurrentHandle`, `OsSysHaltEx`, `ApsAviIsAudioExists`, `ApsAviGetCaps`, `DirectAviFileClose` +2 | — |
| `8017f848` | `DirectDcfDirectoryCreate` | 28 | Breve; unica chiamata a `AppDcfCreateNewDirNumber` | `AppDcfCreateNewDirNumber` | `IPC_RawSave`, `IPC_LoadDebugScript` |
| `8017f864` | `DirectDcfSetLockStatusAllinDirNumber` | 32 | Breve; unica chiamata a `AppDcfSetLockStatusAllinDirNumber` | `AppDcfSetLockStatusAllinDirNumber` | — |
| `8017f884` | `DirectDcfDeleteAllinDirNumber` | 28 | Breve; unica chiamata a `AppDcfDeleteAllinDirNumber` | `AppDcfDeleteAllinDirNumber` | — |
| `8017f8a0` | `DirectFsDrmFileFuncRegister` | 36 | Dati: `DrmFileOpen`, `DrmFileClose`, `DrmFileRead` +1 | — | — |
| `8017f8c4` | `DirectFsDrmFileOpen` | 424 | Dati: `DrmFileOpen` | `AppMediaGetCurrentHandle`, `AppMediaGetFilePath`, `PoolAllocEx`, `PoolFreeEx`, `MassStorageSetFsStatus` +4 | — |
| `8017fa6c` | `DirectFsDrmFileClose` | 180 | Dati: `DrmFileClose` | `_fx_media_flush`, `PoolFreeEx`, `MassStorageSetFsStatus` | — |
| `8017fb20` | `DirectFsDrmFileRead` | 56 | Dati: `DrmFileRead` | — | — |
| `8017fb58` | `DirectFsDrmFileSeek` | 44 | Dati: `DrmFileRelSeek` | — | — |
| `8017fb84` | `DirectFsDrmFileRelSeek` | 40 | Dati: `DrmFileRelSeek` | — | — |
| `8017fbac` | `DirectMsSleep` | 148 |  | `AppMediaGetHandle`, `FcuMsOperation`, `FcuMsProOperation` | `DirectMsSleepWakeup` |
| `8017fc40` | `DirectMsSleepWakeup` | 396 | Testi: `MS Sleep`. Dati: `uiMsSleepTimerId` | `AppMediaGetHandle`, `TimerDeactivate`, `FcuMsOperation`, `TimerChange`, `TimerActivate` +3 | — |
| `8017fdcc` | `DirectSnapshotFree` | 120 |  | `PoolFreeEx`, `StillMpeg4FreeSnapshotCustomPool` | — |
| `8017fe44` | `DirectUpdateImageEXIFBuffer` | 184 |  | `TiffGetTag`, `TiffSetTag` | — |
| `8017fefc` | `DirectDcfSetCurrentObject` | 76 |  | `AppMediaGetCurrentIdFunc`, `ApsDcfSeek` | — |
| `8017ff48` | `DirectDcfSetNextObject` | 68 |  | `AppMediaGetCurrentIdFunc`, `ApsDcfSeek` | — |
| `8017ff8c` | `DirectDcfGetObjectNumber` | 152 | Dati: `sAppDcfPath` | `AppMediaGetCurrentIdFunc` | — |
| `80180024` | `DirectDcfFindObjectNumber` | 32 | Breve; unica chiamata a `AppDcfFindObjectByDcfNumber` | `AppDcfFindObjectByDcfNumber` | — |
| `80180044` | `DirectSetVideoFormatEx` | 72 |  | `AppGetCurrentOpeartionMode`, `AppSelectDisplayEx` | — |
| `8018008c` | `DirectOSDCreateBufferEx` | 60 |  | `AppOsdCreateBufferEx` | — |
| `801800c8` | `DirectOSDDestroyBufferEx` | 28 | Breve; unica chiamata a `AppOsdDestroyBufferEx` | `AppOsdDestroyBufferEx` | — |
| `801800e4` | `DirectSetDisplayOsdEx` | 36 | Breve; unica chiamata a `AppSelectDisplayOsd` | `AppSelectDisplayOsd` | — |
| `80180108` | `DirectScratchPadLock` | 8 | Breve; unica chiamata a `DmaLock` | `DmaLock` | — |
| `80180110` | `DirectScratchPadUnLock` | 44 | Breve; unica chiamata a `DmaUnlock` | `DmaUnlock` | — |
| `8018013c` | `DirectScratchPadIsLocked` | 8 | Breve; unica chiamata a `DmaIsLocked` | `DmaIsLocked` | — |
| `80180144` | `DirectScratchPadSetControl` | 32 | Breve; unica chiamata a `DmaSetBankControl` | `DmaSetBankControl` | — |
| `80180164` | `DirectScratchPadBackup` | 28 | Breve; unica chiamata a `BackupScratchpad` | `BackupScratchpad` | — |
| `80180180` | `DirectScratchPadRestore` | 28 | Breve; unica chiamata a `RestoreScratchpad` | `RestoreScratchpad` | — |
| `8018019c` | `DirectScratchPadGetInfo` | 128 |  | `ScratchPadGetMap` | — |
| `8018021c` | `DirectTerminateQp` | 8 | Breve; unica chiamata a `StillPreviewTerminateQP` | `StillPreviewTerminateQP` | `SecondaryButtonHandler`, `FrontLCD_StopQuickViewWait` |
| `80180224` | `DirectLDCMatrixDecompressDestroy` | 140 |  | `PoolFreeEx` | — |
| `801802b0` | `DirectLDCMatrixDecompress` | 8 | Breve; unica chiamata a `PathLdcDfTranslate` | `PathLdcDfTranslate` | — |
| `801802b8` | `DirectLDCMatrixMerge` | 372 | Testi: `DirectLDCMatrixMerge doesn't accept filters with…`, `DirectLDCMatrixMerge requires inputs to have the…`, `DirectLDCMatrixMerge requires inputs to have the…` +1 | `OsSysHaltEx` | — |

## Tra Zcam/Commands/HceDirect.c e Zcam/Services/Ip/ApsRotate.c

10 funzioni, da `8018042c` a `8018077c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8018042c` | `ServerGetActive` | 104 |  | `ApsPipeSend` | `AppSetParamLong`, `AppSetImageProcessingActiveServer`, `AppSetImageProcessingEnableActiveServer`, `AppEditImage`, `AppLayerShow` +6 |
| `80180494` | `ServerActivate` | 16 | Breve; unica chiamata a `ApsPipeSend` | `ApsPipeSend` | `AppSetMode`, `CaptureInit` |
| `801804a4` | `ServerDeactivate` | 100 |  | `ApsPipePost`, `ApsPipeSend` | `AppSetMode` |
| `80180508` | `CopyBlock` | 172 | Testi: `DMA Copy Fail` | `DmaBlockCopy`, `Printf_B` | `ApsRotateYUV422Image` |
| `801805b4` | `FlipBlock` | 344 | Testi: `Could not create Flip path.` | `memset`, `PathCreate`, `PathSetImageProcConf`, `PathSubmit`, `PathGo` +3 | `ApsRotateYUV422Image` |
| `8018070c` | `Load3BppPixel` | 44 |  | — | `ApsRotate444ImageInplace` |
| `80180738` | `Store3BppPixel` | 36 |  | — | `ApsRotate444ImageInplace` |
| `8018075c` | `Load2BppPixel` | 16 |  | — | — |
| `8018076c` | `Store2BppPixel` | 16 |  | — | — |
| `8018077c` | `RotateBlockCoordInplace` | 116 |  | — | `ApsRotate444ImageInplace`, `ApsRotateYUV422ImageInplace` |

## Zcam/Services/Ip/ApsRotate.c

2 funzioni, da `801807f0` a `80180a5c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801807f0` | `ApsRotate444ImageInplace` | 620 | Dati: `AppReadI2cBurst` | `PoolCallocEx`, `Load3BppPixel`, `Store3BppPixel`, `PoolFreeEx`, `RotateBlockCoordInplace` | `EditImageRotate` |
| `80180a5c` | `ApsRotateYUV422ImageInplace` | 1548 | Testi: `Not enough memory for temporary conversion buffe…` | `PoolAllocEx`, `PathCreate`, `PathSubmit`, `PathGo`, `PathWait` +6 | `ApsRotateYUV422Image` |

## Tra Zcam/Services/Ip/ApsRotate.c e Zcam/Commands/AppEmulationParams.c

6 funzioni, da `80181068` a `801820b8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80181068` | `ApsRotateYUV422Image` | 3896 | Testi: `Could not create Rotate path`. Dati: `AppReadI2cBurst` | `memset`, `PoolAllocEx`, `PathCreate`, `PathSubmit`, `PathGo` +7 | `EditImageRotate`, `EditImageSave`, `DirectRotate`, `ApsProcessJpeg`, `StillCreateThumbnails` |
| `80181fa0` | `Init` | 180 | Dati: `sInputDeviceFcu`, `sInputDeviceCtrlFcu`, `uiInputDeviceCount` +1 | — | in tabella: `sInputDeviceCtrlFcu` |
| `80182054` | `Read` | 8 | Breve; unica chiamata a `AppMediaDetectCardStatus` | `AppMediaDetectCardStatus` | in tabella: `sInputDeviceCtrlFcu` |
| `8018205c` | `SendMessage` | 84 |  | `HostPostMessage`, `ApsPipePost` | in tabella: `sInputDeviceCtrlFcu` |
| `801820b0` | `StartRepeat` | 8 | Restituisce sempre 0 | — | in tabella: `sInputDeviceCtrlFcu` |
| `801820b8` | `AppEmulationParamsCreate` | 28 |  | — | — |

## Zcam/Commands/AppEmulationParams.c

1 funzioni, da `801820d4` a `801820d4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801820d4` | `AppSetEmulationParams` | 128 | Testi: `Error: NULL pointer in AppSetEmulationParams()` | `PoolAllocEx`, `memcpy`, `StillOnSetEmulationParams`, `Printf_B` | `I43_SetEmulationParams`, `OnSetEmulationParams` |

## Tra Zcam/Commands/AppEmulationParams.c e Zcam/Api/ApiGeneral.c

12 funzioni, da `80182154` a `801823d4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80182154` | `AppGetEmulationParams` | 56 | Testi: `Error: NULL pointer in AppGetEmulationParams()` | `Printf_B` | `AppGetEmulationParamsFillIn` |
| `8018218c` | `AppGetEmulationParamsFillIn` | 32 | Breve; unica chiamata a `AppGetEmulationParams` | `AppGetEmulationParams` | `I43_GetEmulationParams` |
| `801821ac` | `I43_LoadCoachProgram` | 8 | Restituisce sempre 0 | — | — |
| `801821b4` | `I43_GetDcfDirAttr` | 40 | Breve; unica chiamata a `AppDcfGetDirAttr` | `AppDcfGetDirAttr` | — |
| `801821dc` | `I43_SetMode` | 32 | Breve; unica chiamata a `AppSetMode` | `AppSetMode` | `InitPreBootProc2`, `HceMain`, `AeHWSetCameraMode`, `AwbReturnViewMode`, `AwbCwbCapturemode` +55 |
| `801821fc` | `I43_SelectModeConfig` | 156 | Chiama tramite puntatore | `AppSelectModeConfig` | `MonitorSelectModeConfig` |
| `80182298` | `I43_GetStatusRegister` | 48 | Breve; unica chiamata a `AppGetStatus` | `AppGetStatus` | — |
| `801822c8` | `I43_QueryStatus` | 72 |  | `AppGetStatus` | `MonitorGetStatusRegister` |
| `80182310` | `I43_GetCOACHVersion` | 128 |  | `AppGetCoachVersion` | `coach_ver_dzoom_ldc_fix`, `Init_HceVariables` |
| `80182390` | `I43_SendI2C` | 36 | Breve; unica chiamata a `AppSendI2c` | `AppSendI2c` | — |
| `801823b4` | `I43_GetI2C` | 32 | Breve; unica chiamata a `AppGetI2c` | `AppGetI2c` | — |
| `801823d4` | `I43_ConfigI2CAccess` | 44 | Breve; unica chiamata a `AppConfigI2CAccess` | `AppConfigI2CAccess` | — |
