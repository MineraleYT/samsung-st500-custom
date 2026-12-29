# Zoran platform services: functions, part 2 of 4

[Home](../README.md) · [Zoran platform services](README.md) · [previous](funzioni-01.md) · [next](funzioni-03.md)

## Between Zcam/Servers/Browse/Index/Index.c and Zcam/Api/ApiPreCapt.c

14 functions, `8017060c` to `80170ca0`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8017060c` | `BrowseIndexInit` | 324 | Texts: `Index`. Data: `sIndexCfg`, `bIndexKeepAr`, `ulIndexRect` +6 | `_tx_mutex_create` | `BrowseOnInit` |
| `80170750` | `BrowseIndexSetDisplayWindow` | 56 | Data: `ulIndexRect`, `bIndexKeepAr` | — | `BrowseOnDisplayWindow` |
| `80170788` | `BrowseIndexDoPip` | 784 | Texts: `ly support YUV422 format.`. Data: `bPipIndexRedraw`, `pbyIndexFb`, `uiIndexFbCurrent` +1 | `DisplayGetCaps`, `PoolAllocEx`, `PipModeGetActiveState`, `_tx_mutex_get`, `PipGetSwCopyMode` +9 | via pointer: `BrowseIndexActivatePip` |
| `80170a98` | `BrowseIndexActivatePip` | 56 | Data: `ptxIndexPip` | `PipModeThreadControl` | `BrowseOnActivatePip` |
| `80170ad0` | `I43_SetWBMode` | 32 | Short; only call is to `AppWbSetMode` | `AppWbSetMode` | — |
| `80170af0` | `I43_SetWBValues` | 44 | Short; only call is to `AppWbSetValues` | `AppWbSetValues` | — |
| `80170b1c` | `I43_SetWBValuesEx` | 44 | Short; only call is to `AppWbSetValues` | `AppWbSetValues` | — |
| `80170b48` | `I43_GetWBValues` | 32 | Short; only call is to `AppGetWhiteBalance` | `AppGetWhiteBalance` | — |
| `80170b68` | `I43_SetAFRectangle` | 44 | Short; only call is to `AppAfWinSetDimensions` | `AppAfWinSetDimensions` | — |
| `80170b94` | `I43_SetSubWindowsAFRectangle` | 68 |  | `AppAfSubWindowsSetDimensions` | — |
| `80170bd8` | `I43_SetAFThresholds` | 36 | Short; only call is to `AppAfSetThresholds` | `AppAfSetThresholds` | — |
| `80170bfc` | `I43_SetAFMode` | 44 | Short; only call is to `AppAfSetMode` | `AppAfSetMode` | — |
| `80170c28` | `I43_GetAFValues` | 120 |  | `AppAfWinGetValues` | — |
| `80170ca0` | `I43_ConfigSubWindowsAF` | 76 |  | `AppConfigSubWindowsAF` | — |

## Zcam/Api/ApiPreCapt.c

5 functions, `80170cec` to `80170dc0`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80170cec` | `I43_GetSubWindowsAF` | 140 | Data: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppAfStatGetEdges`, `OsSysHaltEx` | — |
| `80170d78` | `I43_SetAEMode` | 32 | Short; only call is to `AppSetAeMode` | `AppSetAeMode` | `MonitorExposureManual` |
| `80170d98` | `I43_SetAgcMode` | 32 | Short; only call is to `AppSetAgcMode` | `AppSetAgcMode` | — |
| `80170db8` | `I43_SetRGB2YUV` | 8 | Always returns 0 | — | — |
| `80170dc0` | `I43_GetLumaHistogram` | 124 | Data: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppGetLumaHistogram`, `OsSysHaltEx` | — |

## Between Zcam/Api/ApiPreCapt.c and Zcam/Api/ApiGraphic.c

14 functions, `80170e3c` to `8017102c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80170e3c` | `I43_GetWeightedLuma` | 44 | Short; only call is to `AppGetWeightedLuma` | `AppGetWeightedLuma` | — |
| `80170e68` | `I43_GetExposureValueStep` | 44 | Short; only call is to `AppGetExposureValueStep` | `AppGetExposureValueStep` | — |
| `80170e94` | `I43_SetExposureDeviation` | 32 | Short; only call is to `AppSetExposureDeviation` | `AppSetExposureDeviation` | — |
| `80170eb4` | `I43_SetFormatConvert` | 48 |  | `AppSetFormatConvert` | — |
| `80170ee4` | `I43_SetEmulationParams` | 32 | Short; only call is to `AppSetEmulationParams` | `AppSetEmulationParams` | — |
| `80170f04` | `I43_GetEmulationParams` | 52 |  | `AppGetEmulationParamsFillIn` | — |
| `80170f38` | `I43_SetImageProcessing` | 32 | Short; only call is to `AppSetImageProcessing` | `AppSetImageProcessing` | `DspDrv_Af_CSC2_On`, `DspDrv_Af_GC_On`, `DspDrv_Af_CSC1_On`, `DspDrv_Af_WBC_On`, `DspDrv_AfLow_Pass_Filter_On` +15 |
| `80170f58` | `I43_SetImageProcessingEnable` | 32 | Short; only call is to `AppSetImageProcessingEnable` | `AppSetImageProcessingEnable` | `DspDrv_Af_CSC2_Off`, `DspDrv_Af_CSC2_On`, `DspDrv_Af_GC_Off`, `DspDrv_Af_GC_On`, `DspDrv_Af_CSC1_Off` +23 |
| `80170f78` | `I43_GetImageProcessing` | 52 |  | `AppGetImageProcessingFillIn` | — |
| `80170fac` | `I43_SetStabilizerParams` | 32 | Short; only call is to `AppSetStabilizerParams` | `AppSetStabilizerParams` | — |
| `80170fcc` | `I43_StatisticsEnable` | 32 | Short; only call is to `AppStatisticsEnable` | `AppStatisticsEnable` | `DspDrv_Zoran_Set_AfFilter`, `AeHWStatisticsInit` |
| `80170fec` | `I43_SetStatistics` | 32 | Short; only call is to `AppSetStatistics` | `AppSetStatistics` | `DspDrv_Zoran_Set_AfFilter`, `AeHWStatisticsInit` |
| `8017100c` | `I43_SetStatisticsGeometry` | 32 | Short; only call is to `AppSetStatisticsGeometry` | `AppSetStatisticsGeometry` | `DspDrv_Zoran_Set_AfWnd`, `AeHWSetHistogramWindow`, `AeHWStatisticsInit` |
| `8017102c` | `I43_SetImageProcessingInputWindow` | 72 |  | `AppSetImageProcessingInputWindow` | — |

## Zcam/Api/ApiGraphic.c

1 function, `80171074` to `80171074`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80171074` | `I43_DrawText` | 156 | Data: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppGrDrawText`, `OsSysHaltEx` | `LoadImagePrint` |

## Between Zcam/Api/ApiGraphic.c and Zcam/Commands/AppStatistics.c

15 functions, `80171110` to `80171424`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80171110` | `I43_DrawTextID` | 52 |  | `AppGrDrawTextId` | — |
| `80171144` | `I43_SetGDA` | 52 |  | `AppGrSetGda` | `draw_black_image`, `Animation_Create`, `HCE_PlaybackConstructor`, `HCE_ThumbnailsConstructor`, `fr_draw_black_image` +5 |
| `80171178` | `I43_DrawShape` | 52 |  | `AppGrDrawShape` | `draw_black_image`, `Animation_Create`, `fr_draw_black_image`, `OSDClearGraphicLayer` |
| `801711ac` | `I43_DrawGraphics` | 52 |  | `AppGrDrawGraphics` | — |
| `801711e0` | `I43_DrawFile` | 64 |  | `AppGrDrawFile` | `ViewImage_DrawSingleImage`, `temp_code`, `draw_image`, `AddNoise_View`, `CaseOfErrorFile` +7 |
| `80171220` | `I43_DrawFileEx` | 96 |  | `AppGrDrawFileEx` | — |
| `80171280` | `I43_QuasiLoadFile` | 40 | Short; only call is to `AppGrQuasiLoadFile` | `AppGrQuasiLoadFile` | — |
| `801712a8` | `I43_PreLoadFile` | 48 | Short; only call is to `AppGrLoadImageFile` | `AppGrLoadImageFile` | — |
| `801712d8` | `I43_PreLoadDraw` | 76 |  | `AppGrDrawImageID` | — |
| `80171324` | `I43_PreLoadDrawEx` | 92 |  | `AppGrDrawImageID` | — |
| `80171380` | `I43_PreLoadConfig` | 44 | Short; only call is to `AppGrIDConfig` | `AppGrIDConfig` | — |
| `801713ac` | `I43_StringPreLoadConfig` | 40 | Short; only call is to `AppGrStringPreLoadConfig` | `AppGrStringPreLoadConfig` | — |
| `801713d4` | `I43_StringPreLoadFile` | 40 | Short; only call is to `AppGrPreLoadStringFile` | `AppGrPreLoadStringFile` | — |
| `801713fc` | `I43_UsePreLoadedString` | 40 | Short; only call is to `AppGrUsePreLoadedString` | `AppGrUsePreLoadedString` | — |
| `80171424` | `AppStatisticsEnable` | 88 |  | `ApsStatisticsConvertAppModeToApsMode`, `ApsStatisticsEnable` | `I43_StatisticsEnable`, `OnStatisticsEnable` |

## Zcam/Commands/AppStatistics.c

2 functions, `8017147c` to `80171508`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8017147c` | `AppSetStatistics` | 140 | Texts: `Error: NULL pointer in AppSetStatistics()` | `ApsStatisticsConvertAppModeToApsMode`, `PoolAllocEx`, `memcpy`, `ApsStatisticsSet`, `Printf_B` | `I43_SetStatistics`, `OnSetStatistics` |
| `80171508` | `AppSetStatisticsGeometry` | 412 | Calls through a pointer | `PoolAllocEx`, `ApsStatisticsConvertAppModeToApsMode`, `ApsStatisticsSetGeometry` | `I43_SetStatisticsGeometry`, `OnSetStatisticsGeometry` |

## Zcam/Services/Ip/ApsFlip.c

2 functions, `801716a4` to `80171b28`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `801716a4` | `ApsFlipFrameBufferInPlace` | 1156 |  | `PoolAllocEx`, `PathFlipBufferToFrame`, `memcpy`, `CPU_FlushDCache`, `PoolFreeEx` | `ApsFlipFrameBuffer` |
| `80171b28` | `ApsFlipFrameBuffer` | 516 | Texts: `Cannot allocate flip image memory !`, `ApsFlipFrameBuffer fail!` | `PoolAllocEx`, `OsSysHaltEx`, `ApsFlipFrameBufferInPlace`, `PathFlipBufferToFrame`, `PoolFreeEx` +2 | `EditImageFlip`, `EditImageSave`, `BrowseIndexDisplayScreen`, `BrowseIndexDoPip`, `AppGrDrawFileEx` +8 |

## Between Zcam/Services/Ip/ApsFlip.c and Zcam/Servers/Still/Preview/PreviewInit.c

14 functions, `80171d2c` to `80172030`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80171d2c` | `ApsFlipLeftTopCoord` | 84 |  | — | `BrowseIndexDisplayScreen`, `BrowseImageRedraw`, `StillPreviewGetDisplayStartCoord`, `BrowseScaleStart`, `BrowseScalerMain` +1 |
| `80171d80` | `AppGetExposure` | 48 | Short; only call is to `ApsPipeSend` | `ApsPipeSend` | `I43_GetPreviewExposure`, `I43_GetPreviewAgc`, `I43_GetCaptureExposure`, `I43_GetCaptureAgc`, `MonitorGetExposure` +2 |
| `80171db0` | `AppSetExposure` | 48 | Short; only call is to `ApsPipeSend` | `ApsPipeSend` | `I43_SetPreviewExposure`, `I43_SetPreviewAgc`, `I43_SetCaptureExposure`, `I43_SetCaptureAgc`, `OnSetPreviewExposure` +1 |
| `80171de0` | `AppConfigAeParams` | 56 |  | `ApsPipeSend` | `I43_ConfigAEParams`, `OnConfigAeParams` |
| `80171e18` | `AppSetAeMode` | 48 | Short; only call is to `ApsPipeSend` | `ApsPipeSend` | `I43_SetAEMode`, `MonitorSetAeMode`, `OnSetAeMode` |
| `80171e48` | `AppSetAgcMode` | 48 | Short; only call is to `ApsPipeSend` | `ApsPipeSend` | `I43_SetAgcMode`, `MonitorSetAeMode`, `OnSetAeMode` |
| `80171e78` | `AppSetExpLimits` | 84 |  | `ApsPipeSend` | `I43_SetPreviewExposureLimits`, `I43_SetCaptureExposureLimits`, `OnSetPreviewExpLimit`, `OnSetCaptureExpLimit` |
| `80171ecc` | `AppSetExposureDeviation` | 52 |  | `ApsPipeSend` | `I43_SetExposureDeviation`, `OnSetExposureDeviation` |
| `80171f00` | `AppGetLumaHistogram` | 52 |  | `ApsPipeSend` | `I43_GetLumaHistogram`, `OnGetLumaHistogram` |
| `80171f34` | `AppGetWeightedLuma` | 48 | Short; only call is to `ApsPipeSend` | `ApsPipeSend` | `I43_GetWeightedLuma`, `OnGetWeightedLuma` |
| `80171f64` | `AppGetExposureValueStep` | 48 | Short; only call is to `ApsPipeSend` | `ApsPipeSend` | `I43_GetExposureValueStep`, `OnGetExposureValueStep` |
| `80171f94` | `AppSetStrobeMode` | 52 |  | `ApsPipeSend` | `I43_SetFlashTrigger`, `OnSetFlashTrigger` |
| `80171fc8` | `AppSensorFaf` | 104 | Texts: `AppSensorWaitEvent` | `SensorClearEvent`, `OsThreadCreateEx`, `SensorFaf` | `AppSetParamLong` |
| `80172030` | `AppSensorWaitEvent` | 40 |  | `SensorWaitForEvent`, `HostPostMessage` | via pointer: `AppSensorFaf` |

## Zcam/Servers/Still/Preview/PreviewInit.c

1 function, `80172058` to `80172058`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80172058` | `PreviewInit` | 952 | Data: `hStillPreviewPath`, `uiStillPreviewBpp`, `pvImageProcessing` +4 | `PathImageProcessingCreate`, `PathSetImageProcessing`, `StillPreviewSetColorGain`, `AppSetParam`, `SensorGetCaps` +4 | `StillPreviewInit` |

## Between Zcam/Servers/Still/Preview/PreviewInit.c and Zcam/Servers/Browse/Aaa/BrowseAaa.c

6 functions, `80172410` to `801724b8`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80172410` | `I43_ConfigStrobePin` | 32 | Short; only call is to `AppSensorSetStrobePins` | `AppSensorSetStrobePins` | `Init_HmCreate` |
| `80172430` | `I43_SetFlashTrigger` | 32 | Short; only call is to `AppSetStrobeMode` | `AppSetStrobeMode` | `AeHWSetPreFlash`, `MonitorStrobeMode`, `PM_Load` |
| `80172450` | `I43_ConfigFlashTrigger` | 36 | Short; only call is to `AppSensorStrobeConfig` | `AppSensorStrobeConfig` | — |
| `80172474` | `I43_ConfigFlashTriggerEx` | 32 | Short; only call is to `AppSensorStrobeConfig` | `AppSensorStrobeConfig` | `AeHWSetPreFlash`, `AeHWSetMainFlash` |
| `80172494` | `I43_EnableRER` | 36 | Short; only call is to `AppSetRERMode` | `AppSetRERMode` | — |
| `801724b8` | `I43_ConfigRER` | 52 |  | `AppSensorRerConfig` | — |

## Zcam/Servers/Browse/Aaa/BrowseAaa.c

1 function, `801724ec` to `801724ec`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `801724ec` | `BrowseHistMain` | 312 | Texts: `BrowseHistMain: %d`, `Warning: BrowseHistMain pass did not get a histo…`, `Browse Histogram process terminating !!!`. Data: `_libc_data`, `txBrowseAaaEvents` | `HistStatPlaybackOpen`, `fprintf`, `StatisticsGetNextType`, `HistStatPlaybackClose`, `_tx_event_flags_set` +4 | via pointer: `BrowseAaaStart` |

## Between Zcam/Servers/Browse/Aaa/BrowseAaa.c and Zcam/Commands/AppCs.c

3 functions, `80172624` to `80172710`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80172624` | `BrowseAaaStart` | 136 | Texts: `BrowseAaaEvents`, `AaaHistBrowse`. Data: `txBrowseAaaEvents` | `_tx_event_flags_create`, `OsThreadCreateEx` | `BrowseImageMain` |
| `801726ac` | `BrowseAaaStop` | 100 | Data: `txBrowseAaaEvents` | `_tx_event_flags_get`, `_tx_event_flags_delete`, `ApsPipePost` | `BrowseImageMain` |
| `80172710` | `AppCsInit` | 24 | Short; only call is to `_tx_mutex_create`. Texts: `Free Params`. Data: `txCSMutex` | `_tx_mutex_create` | `AppInit` |

## Zcam/Commands/AppCs.c

5 functions, `80172728` to `80172cb4`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80172728` | `AppCsUpdateFsp` | 232 | Texts: `C:\FSP.BIN`, `Failed to save FSP.`, `FSP saved successfully.` +2. Data: `txCSMutex`, `puwAppColdStorage`, `uwAppColdStorageSize` | `_tx_mutex_get`, `AppResourceWrite`, `_tx_mutex_put`, `Printf_B`, `__assfail` | `I43_UpdateFSP`, `OnUpdateFsp` |
| `80172810` | `AppCsUpdateUsp` | 440 | Texts: `B:\USP.BIN`, `SP.BIN`, `Failed to save USP. Resource formated - 0x%X.` +4. Data: `txCSMutex`, `puwAppColdStorage`, `uwAppColdStorageSize` +1 | `_tx_mutex_get`, `AppResourceWrite`, `AppMediaFormat`, `Printf_B`, `_tx_mutex_put` +1 | `I43_UpdateUSP`, `OnUpdateUsp` |
| `801729c8` | `AppCsRestore` | 580 | Texts: `C:\FSP.BIN`, `BrowseImage`, `FSP.BIN` +5. Data: `bAccessUspInSecondaryPartitionC`, `txCSMutex`, `puwAppColdStorage` +1 | `AppResourceGetSize`, `Printf_B`, `PoolCallocEx`, `_tx_mutex_get`, `AppResourceRead` +4 | `I43_RevertFSP`, `I43_RestoreUSP`, `OnRestoreUsp`, `OnRevertFsp` |
| `80172c0c` | `AppCsSetParam` | 168 | Texts: `Failed assertion '%s' at line %d of '%s'.`, `puwAppColdStorage != NULL`. Data: `txCSMutex`, `puwAppColdStorage` | `_tx_mutex_get`, `memcpy`, `_tx_mutex_put`, `__assfail` | `I43_SetFreeParams`, `OnSetFreeParams` |
| `80172cb4` | `AppCsGetParam` | 168 | Texts: `Failed assertion '%s' at line %d of '%s'.`, `puwAppColdStorage != NULL`. Data: `txCSMutex`, `puwAppColdStorage` | `_tx_mutex_get`, `memcpy`, `_tx_mutex_put`, `__assfail` | `I43_GetFreeParams`, `OnGetFreeParams` |

## Between Zcam/Commands/AppCs.c and Zcam/Servers/Browse/BrowseServer.c

17 functions, `80172d5c` to `801737d0`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80172d5c` | `BrowseOrigBufferSet` | 84 | Data: `sEmptyOrigImageBuffer`, `ulOrigBufferFlag` | — | `BrowseOnImageZoom` |
| `80172db0` | `BrowseOrigBufferReset` | 60 | Data: `sEmptyOrigImageBuffer`, `ulOrigBufferFlag` | — | `BrowseOnInit`, `BrowseOnModeStart` |
| `80172dec` | `BrowseOrigBufferUpdate` | 96 | Data: `ulOrigBufferFlag`, `sEmptyOrigImageBuffer` | — | `BrowseOnImageZoom` |
| `80172e4c` | `BrowseOrigBufferGet` | 92 | Data: `sEmptyOrigImageBuffer`, `ulOrigBufferFlag` | — | `BrowseOnImageZoom`, `BrowseOnEditImageCrop` |
| `80172ea8` | `BrowseOnInit` | 752 | Texts: `BrowseImage`. Data: `txBrowseImgMutex`, `ulBrowseImgProcessConf`, `bUpdateIndexDispOnSetCurrImg` +14 | `_tx_mutex_create`, `BrowseOrigBufferReset`, `BrowseIndexInit`, `BrowseImageInit`, `BrowseMenuInit` +3 | `BrowseServer` |
| `80173198` | `BrowseEndMode` | 172 | Texts: `BrowseEndMode`. Data: `uiBrowseMode` | `Printf_B`, `BrowseMpeg4End`, `BrowseIndexEnd`, `BrowseImageEnd`, `BrowseMovieEnd` +1 | `BrowseOnActive`, `BrowseOnModeStart`, `BrowseOnModeEnd` |
| `80173244` | `BrowseStartMode` | 84 | Calls through a pointer | `BrowseMpeg4Start`, `BrowseIndexStart`, `BrowseImageStart`, `BrowseMovieStart`, `BrowseMenuStart` | `BrowseOnModeStart`, `BrowseOnModeEnd` |
| `80173298` | `BrowseAbortMode` | 76 | Data: `bBrowseAbort`, `uiBrowseMode` | `BrowseMovieSetState`, `BrowseMpeg4SetState` | `BrowseOnActive`, `BrowseOnModeStart` |
| `801732e4` | `BrowseOnIsActive` | 16 | Data: `uiBrowseState` | — | `BrowseServer` |
| `801732f4` | `BrowseOnActive` | 260 | Texts: `Main`, `BrowseOnActive`. Data: `uiBrowseMode`, `uiBrowseState` | `SmdbModePhaseToId`, `Printf_B`, `SmdbSwitchToSlotMac`, `BrowseAudioInit`, `BrowseAudioEnd` +2 | `BrowseServer` |
| `801733f8` | `BrowseOnExit` | 36 | Short; only call is to `Printf_B`. Texts: `BrowseOnExit` | `Printf_B` | `BrowseServer` |
| `8017341c` | `BrowseOnLayerShow` | 160 | Data: `bBrowseDisplayImage` | `LayerGetHandle`, `LayerHold`, `LayerShow`, `LayerRelease` | `BrowseServer` |
| `801734bc` | `BrowseOnDriveMounted` | 36 | Short; only call is to `Printf_B`. Texts: `BrowseOnDriveMounted` | `Printf_B` | `BrowseServer` |
| `801734e0` | `BrowseOnModeStart` | 388 | Texts: `BrowseOnModeStart`. Data: `uiBrowseMode`, `bBrowseDisplayBufferKeep`, `uiBrowseState` +2 | `Printf_B`, `BrowseMpeg4SetDisplayBufferKeep`, `BrowseEndMode`, `BrowseOrigBufferReset`, `BrowseStartMode` +1 | `BrowseServer` |
| `80173664` | `BrowseOnModeEnd` | 304 | Texts: `BrowseOnModeEnd`. Data: `bBrowseAbort`, `uiBrowseState`, `uiBrowseDisplayCurrentIndex` +3 | `Printf_B`, `BrowseEndMode`, `BrowseStartMode` | `BrowseServer` |
| `80173794` | `BrowseOnIndexShift` | 60 | Data: `uiBrowseMode` | `BrowseIndexShift` | `BrowseServer` |
| `801737d0` | `BrowseOnIndexQuery` | 64 |  | `BrowseIndexGetFirst` | `BrowseServer` |

## Zcam/Servers/Browse/BrowseServer.c

17 functions, `80173810` to `80174dfc`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80173810` | `BrowseOnIndexConfig` | 80 | Texts: `BrowseOnIndexConfig` | `Printf_B`, `BrowseIndexConfig`, `PoolFreeEx` | `BrowseServer` |
| `80173860` | `BrowseOnIndexGetFirst` | 32 | Texts: `BrowseOnIndexGetFirst` | `Printf_B`, `BrowseIndexGetFirst` | `BrowseServer` |
| `80173880` | `BrowseOnIndexSetCurrentImage` | 84 | Data: `uiBrowseState`, `uiBrowseMode` | `BrowseIndexSelectCurrentObject` | `BrowseServer` |
| `801738d4` | `BrowseOnImageZoom` | 896 | Data: `uiBrowseMode`, `psCurrentOperateBuffer`, `uiBrowseState` +9 | `PoolFreeEx`, `StretchBltImage`, `BrowseImageUpdate`, `BrowseOrigBufferSet`, `ApsIsImageOverlappedBufferEnable` +8 | `BrowseServer` |
| `80173c54` | `BrowseOnDisplayWindow` | 756 | Texts: `BrowseOnDisplayWindow - %d %d`. Data: `uiBrowseMode`, `uiBrowseState`, `bBrowseImageKeepAr` +5 | `Printf_B`, `PoolFreeEx`, `BrowseMenuRedrawBuffer`, `BrowseMpeg4SetDisplayWindow`, `HostPostMessage` +5 | `BrowseServer` |
| `80173f48` | `BrowseOnGetImageBuffer` | 72 | Data: `psCurrentOperateBuffer` | — | `BrowseServer` |
| `80173f90` | `BrowseOnEditImageDrc` | 248 | Texts: `BrowseOnEditImageDrc`, `BrowseOnEditImageDrc - Failed`, `BrowseOnEditImageDrc - Drc end`. Data: `psCurrentOperateBuffer` | `Printf_B`, `PoolFreeEx`, `EditImageDrc`, `AppSetStatusInfo`, `HostPostMessage` +1 | `BrowseServer` |
| `80174088` | `BrowseOnEditImageRotate` | 360 | Texts: `BrowseOnEditImageRotate`, `BrowseOnEditImageRotate - Failed to rotate`, `%s %d uSec` +2. Data: `psCurrentOperateBuffer`, `gulChipFreq`, `_libc_data` +3 | `Printf_B`, `_tx_counter_get`, `EditImageRotate`, `AppSetStatusInfo`, `HostPostMessage` +2 | `BrowseServer` |
| `801741f0` | `BrowseOnEditImageRotatePreProcess` | 224 | Data: `uiBrowseImageDisplaySizeX`, `uiBrowseImageDisplaySizeY` | `EditImageRotate`, `DisplayGetCaps` | `BrowseOnEditImageRotateDisplay` |
| `801742d0` | `BrowseOnEditImageRotateDisplay` | 1052 | Texts: `BrowseOnEditImageRotateDisplay - Failed in funct…`, `BrowseOnEditImageRotateDisplay`, `BrowseOnEditImageRotateDisplay - Failed in buffe…` +3. Data: `bBrowseDisplayImgRotationEn`, `psCurrentOperateBuffer`, `sOrgCurrentDisplayBuffer` +12 | `Printf_B`, `AppSetStatusInfo`, `HostPostMessage`, `AppGetCurrentObject`, `PoolAllocEx` +6 | `BrowseServer` |
| `801746ec` | `BrowseOnEditImagePhotoFrame` | 332 | Texts: `BrowseOnEditImagePhotoFrame - Failed to paste fr…`, `BrowseOnEditImagePhotoFrame - display buffer`, `BrowseOnEditImagePhotoFrame - Photo frame paste …` +1. Data: `gpsPhotoFrameSetting`, `psCurrentOperateBuffer` | `Printf_B`, `AppSetStatusInfo`, `HostPostMessage`, `AppGetDramBlockBuffer`, `ApsPastePhotoFrameOnImage` +1 | `BrowseServer` |
| `80174838` | `BrowseOnEditImageScale` | 344 | Texts: `BrowseOnEditImageScale`. Data: `psCurrentOperateBuffer`, `sBrowseZoomPreScale`, `uwEditImageCodeReturn1` +1 | `Printf_B`, `PoolFreeEx`, `EditImageScale`, `AppSetStatusInfo`, `HostPostMessage` +1 | `BrowseServer` |
| `80174990` | `BrowseOnEditImageCrop` | 472 | Texts: `BrowseOnEditImageCrop`. Data: `sBrowseZoomPreScale`, `psCurrentOperateBuffer`, `uwEditImageCodeReturn1` +1 | `Printf_B`, `PoolFreeEx`, `ApsIsImageOverlappedBufferEnable`, `EditImageCrop`, `AppSetStatusInfo` +3 | `BrowseServer` |
| `80174b68` | `BrowseOnEditImageFlip` | 300 | Texts: `BrowseOnEditImageFlip`. Data: `psCurrentOperateBuffer`, `sBrowseZoomPreScale`, `uwEditImageCodeReturn1` +1 | `Printf_B`, `PoolFreeEx`, `EditImageFlip`, `AppSetStatusInfo`, `AppSetStatusEvent` +1 | `BrowseServer` |
| `80174c94` | `BrowseOnEditImageLdc` | 168 | Texts: `BrowseOnEditImageLdc`, `BrowseOnEditImageLdc - Failed`, `BrowseOnEditImageLdc - end`. Data: `psCurrentOperateBuffer` | `Printf_B`, `EditImageLdc`, `AppSetStatusInfo`, `HostPostMessage`, `AppSetStatusEvent` | `BrowseServer` |
| `80174d3c` | `BrowseOnEditImageShow` | 192 | Texts: `BrowseOnEditImageShow`, `BrowseOnEditImageShow - Failed`. Data: `bBrowseImageKeepAr`, `uiBrowseImageDisplaySizeX`, `bBrowseImageCentered` +3 | `Printf_B`, `BrowseImageShow`, `AppSetStatusInfo`, `HostPostMessage`, `AppSetStatusEvent` | `BrowseServer` |
| `80174dfc` | `BrowseOnEditImageSave` | 596 | Texts: `File`, `Resource`, `BrowseOnEditImageSave%s` +2. Data: `psCurrentOperateBuffer`, `uiBrowseMode`, `sBrowseZoomPreScale` +3 | `Printf_B`, `EditImageScale`, `EditImageSave`, `PoolFreeEx`, `AppSetStatusInfo` +5 | `BrowseServer` |

## Between Zcam/Servers/Browse/BrowseServer.c and Zcam/Api/ApiOsd.c

32 functions, `80175050` to `80175f70`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80175050` | `BrowseOnAudio` | 328 | Texts: `BrowseOnAudio %d` | `Printf_B`, `AudioSetAttribute`, `ApsAudioWavChangeDirection`, `ApsWavGetEvent`, `ApsWavSetAudioRecording` +6 | `BrowseOnAudioCommand`, `BrowseServer` |
| `80175198` | `BrowseOnAviSetAutoPlay` | 56 |  | `MovieSetCaps`, `BrowseMpeg4AutoPlay` | `AppSetParamLong`, `BrowseServer` |
| `801751d0` | `BrowseOnMenuSetWidth` | 16 | Data: `uwMenuWidth` | — | `AppSetParamLong`, `BrowseServer` |
| `801751e0` | `BrowseOnMenuSetHeight` | 16 | Data: `uwMenuHeight` | — | `AppSetParamLong`, `BrowseServer` |
| `801751f0` | `BrowseOnAudioCommand` | 204 | Calls through a pointer | `BrowseOnAudio` | `BrowseServer` |
| `801752bc` | `BrowseOnSetRecordingTime` | 60 | Texts: `BrowseOnSetRecordingTime %d`. Data: `ulAudioRecordTime` | `Printf_B` | `BrowseServer` |
| `801752f8` | `BrowseOnSetAudioCompression` | 60 | Texts: `BrOnSetAudioCmp %d`. Data: `uiAudioRecordCompression` | `Printf_B` | `BrowseServer` |
| `80175334` | `BrowseOnSetAudioSampleRate` | 16 | Data: `uiAudioRecordRate` | — | `BrowseServer` |
| `80175344` | `BrowseOnSetAudioRecordChannels` | 16 | Data: `uiAudioRecordChannels` | — | `BrowseServer` |
| `80175354` | `BrowseOnActivatePip` | 140 | Data: `uiBrowseMode` | `BrowseIndexActivatePip`, `BrowseImageActivatePip`, `BrowseMenuActivatePip` | `BrowseServer` |
| `801753e0` | `BrowseOnEditImageMode` | 168 | Data: `bEditImageMode` | `AppGetCurrentObject`, `AppDcfGetObjectInfo`, `BrowseImageStart`, `BrowseImageEnd` | `BrowseServer` |
| `80175488` | `BrowseOnAudioPort` | 32 | Short; only call is to `ApsAudioPort` | `ApsAudioPort` | `BrowseServer` |
| `801754a8` | `BrowseOnDownscaleRatio` | 32 | Short; only call is to `BrowseMpeg4SetRatio` | `BrowseMpeg4SetRatio` | `BrowseServer` |
| `801754c8` | `BrowseOnSetDisplayBufferKeep` | 44 | Data: `bBrowseDisplayBufferKeep` | — | `BrowseServer` |
| `801754f4` | `BrowseOnSetIpbSendFlag` | 32 | Short; only call is to `BrowseMpeg4SetSendIpbFlag` | `BrowseMpeg4SetSendIpbFlag` | `AppSetParamLong` |
| `80175514` | `BrowseServer` | 1924 | Texts: `Unknown message %d %d`, `Exit browse server`. Data: `uiBrowseMode` | `ApsPipeReceive`, `EditImageSetImageProcessing`, `BrowseOnSetAudioSampleRate`, `BrowseOnSetRecordingTime`, `BrowseSelectOperateBuffer` +56 | via pointer: `BrowseServerInit` |
| `80175c98` | `BrowseServerInit` | 112 | Texts: `BrowseServer` | `ApsPipeOpen`, `ApsPipePost`, `OsThreadCreateStatic` | `AppPreInit` |
| `80175d08` | `BrowseOnSetEditImageRotateDisplay` | 40 | Data: `bBrowseDisplayImgRotationEn` | — | `AppSetParamLong` |
| `80175d30` | `StillDraftSetImageSize` | 76 | Data: `sDraftFrameStatus` | — | `StillOnSetImageSize` |
| `80175d7c` | `StillDraftGetImageSize` | 28 | Data: `sDraftFrameStatus` | — | `StillPreviewMain` |
| `80175d98` | `StillDraftGetCurrentMode` | 12 | Returns `sDraftFrameStatus+0x4` | — | — |
| `80175da4` | `StillDraftSetCurrentMode` | 8 | Empty: does nothing | — | — |
| `80175dac` | `StillDraftGetCurrentStatus` | 12 | Returns `sDraftFrameStatus` | — | `StillPreviewMain` |
| `80175db8` | `StillDraftSetCurrentStatus` | 12 | Sets `sDraftFrameStatus` | — | — |
| `80175dc4` | `StillDraftFrameRelease` | 12 | Clears `sDraftFrameStatus` | — | `StillPreviewMain` |
| `80175dd0` | `StillDraftFrameEnable` | 120 | Data: `sDraftFrameStatus` | `SensorGetCaps`, `SensorRequestVideoStillFrame` | `StillOnModeStart` |
| `80175e48` | `I43_SetOSDCLUTEx` | 60 |  | `AppOsdSetClut` | `MonitorOsdRegHwClut`, `SpectraCoreSetPalette`, `UpdateCLUT` |
| `80175e84` | `I43_SetFDCLUT` | 52 |  | `AppOsdFdSetClut` | — |
| `80175eb8` | `I43_SetOSDDisplayAttr` | 56 |  | `AppOsdSetAttribute` | `AeHWScreenClear`, `AeDebugDisplayYRGB`, `TM_OSDClearPart`, `MonitorOsdDrawText`, `Adj_Tilt_ScriptDisplay` +29 |
| `80175ef0` | `I43_OSDDrawShape` | 56 |  | `AppOsdDrawShape` | `AeHWScreenClear`, `AeDebugDisplayYRGB`, `TM_OSDClearPart`, `Adj_Tilt_ScriptDisplay`, `PuntOSDDisplay` +13 |
| `80175f28` | `I43_OSDDrawFile` | 72 |  | `AppOsdDrawFile` | — |
| `80175f70` | `I43_OSDTextOutID` | 48 | Short; only call is to `AppOsdTextOutId` | `AppOsdTextOutId` | `OSDTextOutID` |

## Zcam/Api/ApiOsd.c

4 functions, `80175fa0` to `801760c8`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80175fa0` | `I43_OSDTextOut` | 156 | Data: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppOsdTextOut`, `OsSysHaltEx` | `OSDTextOut` |
| `8017603c` | `I43_DBTextOut` | 56 |  | `AppDBTextOut` | — |
| `80176074` | `I43_OSDDrawTextID` | 84 |  | `AppOsdDrawTextId` | `OSDDrawTextID` |
| `801760c8` | `I43_OSDDrawText` | 224 | Data: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppOsdDrawText`, `OsSysHaltEx` | `MonitorOsdDrawText`, `TextDraw`, `OSDDrawText` |

## Between Zcam/Api/ApiOsd.c and Zcam/Commands/AppSensor.c

15 functions, `801761a8` to `8017702c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `801761a8` | `I43_LoadFontFile` | 40 | Short; only call is to `AppLoadFont` | `AppLoadFont` | — |
| `801761d0` | `I43_LoadStringFile` | 40 | Short; only call is to `AppLoadStringFile` | `AppLoadStringFile` | — |
| `801761f8` | `I43_SetHLRect` | 72 |  | `AppOsdSetHlRect` | — |
| `80176240` | `I43_ConfigHLRect` | 96 |  | `AppOsdConfigHlRect` | — |
| `801762a0` | `I43_ShowHLRect` | 40 | Short; only call is to `AppOsdShowHlRect` | `AppOsdShowHlRect` | `HCE_SetDisplayMode` |
| `801762c8` | `I43_SetFDHLRect` | 96 |  | `AppOsdSetFdHlRect` | — |
| `80176328` | `I43_ShowFDHLRect` | 32 | Short; only call is to `AppOsdShowFdHlRect` | `AppOsdShowFdHlRect` | — |
| `80176348` | `I43_OSDCreateBuffer` | 60 |  | `AppOsdCreateBufferEx` | — |
| `80176384` | `I43_OSDDestroyBuffer` | 44 | Short; only call is to `AppOsdDestroyBufferEx` | `AppOsdDestroyBufferEx` | — |
| `801763b0` | `I43_OSDDuplicateBuffer` | 44 | Short; only call is to `AppOsdDuplicateBuffer` | `AppOsdDuplicateBuffer` | — |
| `801763dc` | `I43_OsdDrawGraphics` | 52 |  | `AppGrDrawGraphics` | — |
| `80176410` | `I43_OSDDuplicateAttr` | 44 | Short; only call is to `AppOsdDuplicateAttr` | `AppOsdDuplicateAttr` | — |
| `8017643c` | `SetupScalePath` | 404 | Data: `pvBrowseImageProcessing` | `PathCreate`, `PathSetImageProcessing` | `StretchBltImage` |
| `801765d0` | `StretchBltImage` | 2652 | Texts: `Can't allocate image strips buffer.`. Data: `AppReadI2cBurst` | `memset`, `DisplayGetCaps`, `SetupScalePath`, `PathSetImageProcConf`, `PathScaleBest` +14 | `EditImageScale`, `EditImageCrop`, `EditImageThumbCreate`, `IndexDrawObject`, `BrowseIndexDisplayScreen` +3 |
| `8017702c` | `AppSensorInit` | 52 | Data: `bAppSensorInitDone` | `SensorInit`, `StillOnInitSensor` | `AppInitSensor`, `I43_InitSensor`, `OnInitSensor` |

## Zcam/Commands/AppSensor.c

16 functions, `80177060` to `80177c18`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80177060` | `AppSensorInitWaitDone` | 148 | Texts: `Timeout waiting for bAppSensorInitDone`. Data: `bAppSensorInitDone` | `OsThreadSleepMS`, `OsSysHaltEx` | `I43_InitSensorWaitDone` |
| `801770f4` | `AppSensorRelease` | 28 |  | `StillOnReleaseSensor`, `SensorRelease` | `I43_ReleaseSensor` |
| `80177110` | `AppSetSensorWindow` | 152 |  | `PoolAllocEx`, `ApsPipeSend` | `I43_SetSensorWindow`, `AppPcVideoSetStreamConfig`, `OnSetSensorWindow` |
| `801771a8` | `AppGetSensorWindow` | 48 | Short; only call is to `ApsPipeSend` | `ApsPipeSend` | `I43_GetSensorWindow` |
| `801771d8` | `AppSetStatisticsPattern` | 172 | Texts: `Statistics pattern is too long`. Data: `szCurrentStatisticsPattern`, `uwCurrentStatisticsPatternStartId` | `StatisticsSetRequest`, `strlen`, `OsSysHaltEx`, `memcpy` | `I43_SetStatisticsPattern`, `MonitorSetStatisticsPattern`, `OnSetStatisticsPattern` |
| `80177284` | `AppSetStatisticsPatternBeforeMpeg4` | 68 | Texts: `ceddewdedd`. Data: `uwCurrentStatisticsPatternStartId`, `szCurrentStatisticsPattern` | `StatisticsSetRequest` | `StillMpeg4Start` |
| `801772c8` | `AppRestoreStatisticsPattern` | 68 | Texts: `cewf`. Data: `uwCurrentStatisticsPatternStartId`, `szCurrentStatisticsPattern` | `StatisticsSetRequest` | `StillCalibrationMain`, `StillMpeg4End` |
| `8017730c` | `AppSetCcd` | 100 |  | `ApsPipeSend` | `I43_SetCCD`, `OnSetCcd` |
| `80177370` | `AppSensorLoadTables` | 1768 | Texts: `A:\AGC.BIN`, `GC.BIN`, `A:\TG.BIN` +8. Data: `bSecondSensorTable`, `AppReadI2cBurst` | `HceGetSensorTables`, `AppResourceRead`, `PoolAllocEx`, `PoolFreeEx` | `StillOnActive`, `Filter`, `StillCaptureRawFromRawIn` |
| `80177a58` | `AppSensorStrobeConfig` | 44 | Short; only call is to `ApsPipeSend` | `ApsPipeSend` | `I43_ConfigFlashTrigger`, `I43_ConfigFlashTriggerEx`, `OnConfigFlashTrigger` |
| `80177a84` | `AppSensorRerConfig` | 156 |  | `PoolAllocEx`, `ApsPipeSend` | `I43_ConfigRER`, `OnConfigRER` |
| `80177b20` | `AppSetRERMode` | 44 | Short; only call is to `ApsPipeSend` | `ApsPipeSend` | `I43_EnableRER`, `OnEnableRER` |
| `80177b4c` | `AppSensorSetStrobePins` | 52 |  | `ApsPipeSend` | `I43_ConfigStrobePin`, `OnConfigStrobePin` |
| `80177b80` | `AppSensorDisableVsync` | 48 | Short; only call is to `ApsPipeSend` | `ApsPipeSend` | `I43_SensorDisableVsync` |
| `80177bb0` | `AppSetMeanBlackNoise` | 104 |  | `ApsPipeSend` | `I43_SetMeanBlackNoise`, `I43_SetMeanBlackNoiseAuto`, `OnSetMeanBlackNoise` |
| `80177c18` | `AppSetBle` | 152 |  | `PoolAllocEx`, `ApsPipeSend` | `I43_ConfigBlackLevel`, `OnSetBle`, `OnConfigBlackLevel` |

## Between Zcam/Commands/AppSensor.c and Zcam/Algorithms/Hist/Hist.c

6 functions, `80177cb0` to `80177d94`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80177cb0` | `AppSetCustomExposure` | 40 | Short; only call is to `SensorSetCustomExposureEntry` | `SensorSetCustomExposureEntry` | `I43_SetCustomExposure`, `OnSetCustomExposure` |
| `80177cd8` | `AppSensorInterfaceConfig` | 116 |  | `ApsPipeSend` | `I43_ConfigSensorInterface` |
| `80177d4c` | `HistInit` | 16 | Short; only call is to `StatisticsRegisterProcessFuncCapture` | `StatisticsRegisterProcessFuncCapture` | `StillOnInit` |
| `80177d5c` | `HistStatPreviewOpen` | 44 | Short; only call is to `StatisticsOpen`. Data: `hHistStat` | `StatisticsOpen` | `StillHistMain` |
| `80177d88` | `HistStatPreviewClose` | 12 | Short; only call is to `StatisticsClose`. Data: `hHistStat` | `StatisticsClose` | `StillHistMain` |
| `80177d94` | `HistStatPreviewClear` | 8 | Empty: does nothing | — | — |

## Zcam/Algorithms/Hist/Hist.c

5 functions, `80177d9c` to `80177ed4`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80177d9c` | `HistStatProcessFrame` | 248 | Data: `hHistStat` | `StatisticsRead`, `PoolFreeEx`, `HistOpenProcessFrame` | `StillHistMain` |
| `80177e94` | `HistStatPlaybackOpen` | 44 | Short; only call is to `StatisticsOpen`. Data: `hHistStat` | `StatisticsOpen` | `BrowseHistMain` |
| `80177ec0` | `HistStatPlaybackClose` | 12 | Short; only call is to `StatisticsClose`. Data: `hHistStat` | `StatisticsClose` | `BrowseHistMain` |
| `80177ecc` | `HistStatPlaybackClear` | 8 | Empty: does nothing | — | — |
| `80177ed4` | `HistStatProcessFramePlayback` | 228 | Data: `hHistStat` | `StatisticsRead`, `PoolFreeEx`, `HistOpenProcessFramePlayback` | `BrowseHistMain` |

## Between Zcam/Algorithms/Hist/Hist.c and Zcam/Commands/HceDirect.c

16 functions, `80177fb8` to `80179304`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80177fb8` | `HistCaptureProcessFrame` | 164 | Data: `hHistStat` | `StatisticsRead`, `HistOpenProcessFrameCapture` | via pointer: `HistInit` |
| `8017805c` | `BrowseMenuInit` | 128 | Texts: `MenuRedraw`. Data: `hMenuBitmap`, `hMenuDc`, `txMenuRedraw` +5 | `_tx_mutex_create` | `BrowseOnInit` |
| `801780dc` | `BrowseMenuShowBuffer` | 680 | Data: `hMenuDisplayDc`, `uwMenuWidth`, `uwMenuHeight` +3 | `LayerGetHandle`, `GdiGetDisplayMemoryBuffer`, `LayerGetScaleRatio`, `LayerHold`, `LayerSetFrameBuffer` +6 | `BrowseMenuStart`, `BrowseMenuDoPip`, `BrowseMenuRedrawBuffer` |
| `80178384` | `BrowseMenuStart` | 824 | Data: `uiBrowseMode`, `uwMenuWidth`, `uwMenuHeight` +11 | `GdiSetRect`, `GdiCreateDisplayContextEx`, `GdiSelectFont`, `GdiGetRectWidth`, `GdiGetRectHeight` +9 | `BrowseStartMode` |
| `801786bc` | `BrowseMenuEnd` | 280 | Texts: `BrowseMenuEnd`. Data: `ptxMenuPip`, `hMenuBitmap`, `hMenuDc` +2 | `Printf_B`, `LayerGetHandle`, `LayerShow`, `GdiDeleteBitmap`, `GdiSelectBitmap` +3 | `BrowseEndMode` |
| `801787d4` | `BrowseMenuDoPip` | 716 | Data: `hMenuDisplayDc`, `hMenuBitmap`, `txMenuRedraw` +1 | `GdiGetDeviceCaps`, `GdiCreateCompatibleBitmapEx`, `DisplaySwitchLock`, `PipModeGetActiveState`, `DisplaySwitchLockPending` +14 | via pointer: `BrowseMenuActivatePip` |
| `80178aa0` | `BrowseMenuActivatePip` | 56 | Data: `ptxMenuPip` | `PipModeThreadControl` | `BrowseOnActivatePip` |
| `80178ad8` | `BrowseMenuRedrawBuffer` | 372 | Data: `txMenuRedraw`, `bMenuRedrawMode`, `hMenuDc` +4 | `_tx_mutex_get`, `PipModeGetActiveState`, `_tx_mutex_put`, `BrowseMenuShowBuffer`, `GdiSelectFont` +1 | `BrowseOnDisplayWindow`, `AppSelectDisplayEx` |
| `80178c4c` | `BrowseMenuFastDoubleBufferSwitch` | 284 | Data: `byMenuBitmapCurrent`, `hMenuDc`, `hAppGrFont` +8 | `LayerGetHandle`, `GdiSelectFont`, `GdiSelectBitmap`, `GdiGetDisplayMemoryBuffer`, `LayerHold` +5 | `AppDisplayWindow` |
| `80178d68` | `BrowseMenuGetDisplayBuffer` | 184 | Data: `hMenuDisplayDc`, `byMenuBitmapCurrent`, `hMenuBitmap` | `GdiGetDeviceCaps`, `GdiGetBitmapBits` | `AppGetDramBlockBuffer` |
| `80178e20` | `DirectScaleYUV` | 424 |  | `CPU_InvalidateDCacheRegion`, `PathCreate`, `PathScaleBest`, `PathDestroy`, `CPU_FlushDCacheRegion` | `ADS_Text_YUV`, `ADS_ScaleYUV`, `AwbDirectScaleYUV`, `zoom_effect`, `AddNoise_View` +8 |
| `80178fc8` | `DirectConvertRawToYuv` | 748 | Data: `uiStillImageProcessingEnable` | `PathCreate`, `StillImgProcessUpdate`, `PathImageProcessingCreate`, `PathSetImageProcessing`, `StillResourceLock` +5 | — |
| `801792b4` | `DirectPoolSelect` | 12 | Sets `hCurrentPool` | — | `PreloadWav`, `HapticSound_Play` |
| `801792c0` | `DirectPoolGetCurrent` | 12 | Returns `hCurrentPool` | — | `PM_WavInteractiveTest`, `PreloadWav`, `HapticSound_Play`, `OSDInit` |
| `801792cc` | `DirectCurrPoolAllocEx` | 56 | Data: `hCurrentPool` | `PoolAllocEx` | — |
| `80179304` | `DirectPoolDestroy` | 56 | Data: `hCurrentPool` | `PoolDestroy` | — |

## Zcam/Commands/HceDirect.c

157 functions, `8017933c` to `801802b8`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8017933c` | `DirectDecompressEx` | 1068 | Texts: `Bad quantization tables (3)!!!`, `Wrong compression format!!!`, `JPEG path pass couldn't be created !!!`. Data: `AppReadI2cBurst` | `memset`, `ApsJpegFindEOIMarker`, `JpegOpen`, `ApsCmpAllocDqt`, `Printf_B` +10 | — |
| `80179768` | `DirectCompress` | 588 |  | `memset`, `CPU_InvalidateDCacheRegion`, `PathCreate`, `PathSubmit`, `PathGo` +7 | — |
| `801799b4` | `DirectCreateMovieFrame` | 552 | Texts: `Currently only support YUV422 format.`, `2 format.`, `rt YUV422 format.` +4 | `OsSysHaltEx`, `ApsJpegCreate`, `Printf_B`, `PoolFreeEx`, `MovieGetCaps` +3 | — |
| `80179bdc` | `DirectImageOpen2` | 680 |  | `PoolAllocEx`, `AppResourceGetPath`, `AppDcfGetFileType`, `PoolFreeEx`, `ApsLoadObject` +4 | `LoadImageBlockbuffer`, `DCMSync::ExtractPhoto(unsigned char*, u…`, `FR_GetPersonList` |
| `80179e84` | `DirectImageSave` | 840 | Texts: `DirectImageSave(): File format is not supported!…`, `(DirectImageSave) Illegal BRC mode`, `YuvFrameEvent`. Data: `hAppGrFont`, `uwBigThumbHSize`, `uwBigThumbVSize` +4 | `OsSysHaltEx`, `PoolCallocEx`, `StillCaptureGetFileSize`, `strlen`, `PoolAllocEx` +12 | `DirectSaveYUV` |
| `8017a1cc` | `DirectIPGetIPData` | 640 | Data: `pvImageProcessing`, `pvAppImageProcessing`, `pvBrowseAppImageProcessing` +5 | `AppGetImageProcessingFilterType`, `AppGetImageProcessingFilterIndex` | `DirectImageProcessing` |
| `8017a44c` | `DirectImageProcessing` | 1460 | Texts: `DirectImageProcessint(): Image dimension must be…`, `Format %d is not supported.`. Data: `pvBrowseAppImageProcessing`, `pvImageProcessing`, `pvIpuHqImageProcessing` | `memset`, `OsSysHaltEx`, `LdcProcessImage`, `Printf_B`, `PathCreate` +9 | `dcm_extract_color` |
| `8017aa00` | `DirectSaveYUV` | 140 |  | `DirectImageSave` | — |
| `8017aa8c` | `DirectFsFileOpen` | 408 |  | `AppMediaGetCurrentHandle`, `AppMediaGetFilePath`, `PoolAllocEx`, `_fx_file_open`, `PoolFreeEx` +5 | `AeDebugLogWrite`, `AeDebugFileWrite`, `OIS_Download`, `DirectImageOpen`, `AeModifyDefectBin` +99 |
| `8017ac24` | `DirectFsFileClose` | 208 |  | `_fx_file_close`, `_fx_media_flush`, `PoolFreeEx`, `AppMassStorageSetFsStatus` | `AeDebugLogWrite`, `AeDebugFileWrite`, `OIS_Download`, `DirectImageOpen`, `AeModifyDefectBin` +108 |
| `8017acf4` | `DirectFsFileRead` | 44 | Short; only call is to `_fx_file_read` | `_fx_file_read` | `OIS_Download`, `DirectImageOpen`, `AeModifyDefectBin`, `AeAddLoadPercentToLSCBin`, `AeHWReadLensShadingLutFile` +51 |
| `8017ad20` | `DirectImageOpen` | 668 | Data: `uiAppFileType`, `fxAppMedia` | `DirectFsFileOpen`, `AppMediaGetCurrentIdFunc`, `AppGetCurrentObject`, `AppDcfGetFilePath`, `AppFileGetAttributes` +7 | — |
| `8017afbc` | `DirectFsFileWrite` | 32 | Short; only call is to `_fx_file_write` | `_fx_file_write` | `AeDebugLogWrite`, `AeDebugFileWrite`, `AeModifyDefectBin`, `AeAddLoadPercentToLSCBin`, `AeAdjustFileWritingforLensShading_GB` +65 |
| `8017afdc` | `DirectFsFileTell` | 32 | Short; only call is to `_fx_file_tell` | `_fx_file_tell` | `IPC_FileLoad`, `FR_Device_FileSeekBy`, `FR_Device_FileSeekEnd`, `FR_Device_FileTell`, `_osd_init_essential` |
| `8017affc` | `DirectFsFileSeek` | 32 | Short; only call is to `_fx_file_seek` | `_fx_file_seek` | `IPC_RawLoad`, `check_mpeg_id`, `FR_Device_FileSeekTo`, `FR_GetFaceNum_WithoutEngine`, `get_maker_note_tag` |
| `8017b01c` | `DirectFsFileRelSeek` | 32 | Short; only call is to `_fx_file_relative_seek` | `_fx_file_relative_seek` | `IPC_FileLoad`, `IPC_LoadDebugInfo`, `IPC_RawLoad`, `FR_Device_FileSeekBy`, `FR_Device_FileSeekEnd` +2 |
| `8017b03c` | `DirectFsFileGetLine` | 64 |  | `_fx_file_get_line`, `strlen` | `MountMedia` |
| `8017b07c` | `DirectFsDirectoryChange` | 768 | Texts: `%s\%s`, `\%s` | `toupper`, `strcmp`, `AppMediaGetCurrentHandle`, `_fx_directory_default_get`, `strncmp` +5 | `MonitorCd`, `Recycle_CreateFolder`, `Recycle_Update_List`, `DateSort_GetFileDate`, `Sub_Cmd_Delete_AllImage_ForBurnIn` +10 |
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
| `8017bd78` | `DirectDcfGetDirInfo` | 868 | Texts: `JPG`, `WAV`, `MOV` +4 | `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `DcfGetRootHandle`, `DcfGetFirst`, `DcfGetInfo` +8 | `IPC_RawSave` |
| `8017c0dc` | `DirectStartVsyncInt` | 16 | Short; only call is to `CustomIsrStart` | `CustomIsrStart` | `DspDrv_Zoran_VDSync_OnOff`, `MonitorTimeCheck` |
| `8017c0ec` | `DirectStopVsyncInt` | 8 | Short; only call is to `CustomIsrStop` | `CustomIsrStop` | `DspDrv_Zoran_VDSync_OnOff` |
| `8017c0f4` | `DirectSensorCustomIsrStart` | 8 | Short; only call is to `CustomIsrStart` | `CustomIsrStart` | `AeHWSetInterruptAvTvSv` |
| `8017c0fc` | `DirectSensorCustomIsrStop` | 8 | Short; only call is to `CustomIsrStop` | `CustomIsrStop` | `IsrSetLsc`, `SdiModeStill`, `SdiModeVideo`, `AeLock` |
| `8017c104` | `DirectSensorCustomIsrDelayConfigure` | 8 | Short; only call is to `SensorCustomIsrDelayConfigure` | `SensorCustomIsrDelayConfigure` | `AeHWSetInterruptAvTvSv` |
| `8017c10c` | `DirectHandleIsr` | 28 | Texts: `Unknown ISR ID` | `CustomIsrStart`, `Printf_B` | — |
| `8017c128` | `DirectLoadFontEx` | 60 |  | `AppResourceGetPath`, `GdiLoadFontEx` | `OSDInit` |
| `8017c164` | `DirectSelectFont` | 160 | Data: `hdcAppGr`, `hAppGrFont`, `hAppOsdFont` | `GdiSelectFont` | `OSDInit` |
| `8017c204` | `DirectDestroyFont` | 188 | Data: `hAppOsdFont`, `hAppGrFont`, `hdcAppOsd` +2 | `GdiDeleteFont`, `GdiDeselectFont` | — |
| `8017c2c0` | `DirectGetTextExtent` | 108 | Data: `hdcAppOsd`, `hdcAppGr` | `GdiGetTextExtentPoint` | — |
| `8017c32c` | `DirectGetTextExtentById` | 124 | Data: `hdcAppOsd`, `hAppZst`, `hdcAppGr` | `GdiGetTextExtentPointById` | — |
| `8017c3a8` | `DirectLoadBitmapEx` | 64 | Data: `hdcAppOsd` | `AppResourceGetPath`, `GdiLoadZbmEx` | — |
| `8017c3e8` | `DirectDestroyBitmap` | 28 | Short; only call is to `GdiDeleteBitmap` | `GdiDeleteBitmap` | — |
| `8017c404` | `DirectDrawBitmap` | 72 | Data: `hdcAppOsd` | `GdiDrawZbmEx` | — |
| `8017c44c` | `DirectDrawBitmapEx` | 80 | Data: `hdcAppOsd` | `GdiDrawZbmEx` | — |
| `8017c49c` | `DirectDrawBitmapBuffer` | 80 | Data: `hdcAppOsd` | `GdiDrawZbmBuffer` | — |
| `8017c4ec` | `DirectGetCaptureInterruptId` | 8 | Short; only call is to `AppGetCaptureInterruptId` | `AppGetCaptureInterruptId` | — |
| `8017c4f4` | `DirectGetHceInterruptId` | 8 | Short; only call is to `AppGetHceInterruptId` | `AppGetHceInterruptId` | — |
| `8017c4fc` | `DirectCreateDBCompatibleString` | 200 |  | `memset`, `strcpy` | — |
| `8017c5c4` | `DirectLoadDatabaseConvertEx` | 892 | Texts: `A:\b2u.dat`, `A:\u2b.dat`, `A:\g2u.dat` +3. Data: `sAppConvertTable` | `PoolFreeEx`, `AppResourceGetSize`, `PoolAllocEx`, `AppResourceRead` | — |
| `8017c940` | `DirectFreeDatabaseConvert` | 388 | Data: `sAppConvertTable` | `PoolFreeEx` | — |
| `8017cac4` | `DirectEnableMic` | 68 |  | `AudioSetAttribute` | `Audio_AudioIint`, `ConfigMPEGCapture` |
| `8017cb08` | `DirectLoadWavToPoolEx` | 56 |  | `AppResourceGetPath`, `AppPreloadWav` | `SlideMusic_Control`, `PM_WavInteractiveTest`, `PreloadWav`, `HapticSound_Play` |
| `8017cb40` | `DirectPlayWavAsync` | 8 | Short; only call is to `AppPlayPreloadedWav` | `AppPlayPreloadedWav` | via pointer: `DirectPlayWav` |
| `8017cb48` | `DirectPlayWavAsyncEx` | 8 | Short; only call is to `AppPlayPreloadedWavEx` | `AppPlayPreloadedWavEx` | via pointer: `DirectPlayWavEx` |
| `8017cb50` | `DirectPlayWav` | 104 | Texts: `DirectPlayWav` | `OsThreadCreateEx`, `AppPlayPreloadedWav` | `AudioComm_DirectPlay` |
| `8017cbb8` | `DirectPlayWavEx` | 104 | Texts: `DirectPlayWavEx` | `OsThreadCreateEx`, `AppPlayPreloadedWavEx` | — |
| `8017cc20` | `DirectPlayWavRepeatThread` | 8 | Short; only call is to `AppPlayPreloadedWav` | `AppPlayPreloadedWav` | via pointer: `DirectPlayWavRepeat` |
| `8017cc28` | `DirectPlayWavRepeat` | 104 | Texts: `DirectPlayWavRepeat` | `OsThreadCreateEx`, `AppPlayPreloadedWav` | `AudioComm_DirectPlayRepeat` |
| `8017cc90` | `DirectStopPlayWavRepeat` | 8 | Short; only call is to `ApsWavStopRepeat` | `ApsWavStopRepeat` | — |
| `8017cc98` | `DirectPlayPriorityWav` | 28 | Short; only call is to `AppPlayPriorityWav` | `AppPlayPriorityWav` | — |
| `8017ccb4` | `DirectDestroyWav` | 28 | Short; only call is to `AppFreePreloadedWav` | `AppFreePreloadedWav` | `SlideMusic_Control`, `PreloadWav`, `HapticSound_Play` |
| `8017ccd0` | `DirectPlayWavBuffer` | 28 | Short; only call is to `ApsWavPlayPreloaded` | `ApsWavPlayPreloaded` | — |
| `8017ccec` | `DirectBufferUnlock` | 204 |  | `PoolFreeEx`, `SensorQueueSet`, `LayerGetHandle`, `LayerQueuePush` | `HceBufferUnLock` |
| `8017cdb8` | `DirectDateStampUpdate` | 64 | Data: `gszDateStamp` | `strlen` | — |
| `8017cdf8` | `DirectSensorSetCclkout` | 40 | Short; only call is to `SensorSetCclkout`. Data: `ulCclkOut16Lsb` | `SensorSetCclkout` | — |
| `8017ce20` | `DirectDCFInvalidateCurrentObjectAttributes` | 156 | Data: `uiAppFileType` | `AppMediaGetCurrentIdFunc`, `AppGetCurrentObject`, `ApsDcfGetFilePath`, `DcfSetAttributes` | — |
| `8017cebc` | `DirectDrawYuvBuffer` | 48 | Short; only call is to `AppGrDrawYuvBuffer` | `AppGrDrawYuvBuffer` | `FR_DCM_draw_bar`, `FR_List_draw` |
| `8017ceec` | `DirectCustomIsrStart` | 8 | Short; only call is to `CustomIsrStart` | `CustomIsrStart` | — |
| `8017cef4` | `DirectCustomIsrStop` | 8 | Short; only call is to `CustomIsrStop` | `CustomIsrStop` | — |
| `8017cefc` | `DcCbThread` | 252 | Calls through a pointer | `_tx_semaphore_get`, `_tx_event_flags_set` | via pointer: `DirectDcConversion` |
| `8017cff8` | `DirectDcConversion` | 1332 | Texts: `DC input image must be a multiple of 8X8 block`, `Subimage height must be less than 256`, `Subimage height must be greater than 64` +6. Data: `AppReadI2cBurst` | `Printf_B`, `PathGetDcGeometry`, `PathCreate`, `PathSetImageProcConf`, `PathSubmit` +12 | — |
| `8017d52c` | `DirectNandReadElfCode` | 296 | Texts: `Open media fail`. Data: `fxAppMedia`, `sAppMediaParams` | `PoolCallocEx`, `_fx_media_open`, `Printf_B`, `PoolFreeEx`, `NandReadElfCode` | — |
| `8017d654` | `DirectNandWriteProtect` | 116 |  | `AppGpioSelect`, `AppGpioConfig`, `AppGpioSet`, `AppSetNandWpMode` | — |
| `8017d6c8` | `DirectRotate` | 44 | Short; only call is to `ApsRotateYUV422Image` | `ApsRotateYUV422Image` | — |
| `8017d6f4` | `HceOsd8StretchBlit` | 8 | Always returns 1 | — | — |
| `8017d6fc` | `DirectMovAtomUpdate` | 208 |  | `ApsAvSetMovAtom`, `MovieGetCaps`, `PoolFreeEx`, `MovieSetCaps`, `PoolAllocEx` +1 | — |
| `8017d7cc` | `DirectDmaMemCopy` | 8 | Short; only call is to `DmaMemCopy` | `DmaMemCopy` | — |
| `8017d7d4` | `DirectDmaBlockCopy` | 40 | Short; only call is to `DmaBlockCopy` | `DmaBlockCopy` | `Direct_MemoryCopy` |
| `8017d7fc` | `DirectDmaClose` | 48 |  | `DmaClose`, `ScratchPadUnlock` | `DirectDmaFillLine`, `DirectDmaFillBlock` |
| `8017d82c` | `DirectDmaFillLine` | 436 | Texts: `Inefficient use of DirectDmaFillLine... Use only…` | `ScratchPadLock`, `DmaOpen`, `CPU_FlushDCacheRegion`, `DmaFill`, `DirectDmaClose` +4 | `DirectDmaFillBlock` |
| `8017d9e0` | `DirectDmaFillBlock` | 380 |  | `DirectDmaFillLine`, `ScratchPadLock`, `DmaOpen`, `CPU_FlushDCacheRegion`, `DmaFill` +2 | — |
| `8017db5c` | `DirectDmaWait` | 28 | Short; only call is to `DmaWaitComplete` | `DmaWaitComplete` | — |
| `8017db78` | `DirectGetWBValues` | 32 | Short; only call is to `AwbGetValues` | `AwbGetValues` | — |
| `8017db98` | `DirectOsdGetBuffer` | 208 |  | `DisplayResourceLock`, `AppOsdGetOsdDrawContext`, `DisplayResourceUnlock`, `GdiGetDisplayMemoryBuffer` | — |
| `8017dc68` | `DirectRiffChunkWrite` | 32 | Short; only call is to `RiffChunkWrite` | `RiffChunkWrite` | — |
| `8017dc88` | `DirectAviUpdateChunk` | 40 | Short; only call is to `ApsAviUpdateChunk` | `ApsAviUpdateChunk` | — |
| `8017dcb0` | `DirectGsiuSrWrite` | 12 | Short; only call is to `GsiuDirectSrWrite` | `GsiuDirectSrWrite` | — |
| `8017dcbc` | `DirectGsiuSrRead` | 8 | Short; only call is to `GsiuDirectSrRead` | `GsiuDirectSrRead` | — |
| `8017dcc4` | `DirectGsiuClkWrite` | 12 | Short; only call is to `GsiuDirectClkWrite` | `GsiuDirectClkWrite` | — |
| `8017dcd0` | `DirectGsiuSrStatusGet` | 8 | Short; only call is to `GsiuDirectSrStatusGet` | `GsiuDirectSrStatusGet` | — |
| `8017dcd8` | `DirectGsiuClkStatusGet` | 8 | Short; only call is to `GsiuDirectClkStatusGet` | `GsiuDirectClkStatusGet` | — |
| `8017dce0` | `DirectRiffChunkOpen` | 28 | Short; only call is to `RiffChunkOpen` | `RiffChunkOpen` | — |
| `8017dcfc` | `DirectRiffChunkRead` | 28 | Short; only call is to `RiffChunkRead` | `RiffChunkRead` | — |
| `8017dd18` | `DirectAviGetThumbnailToWrite` | 112 |  | `MovieGetCaps` | — |
| `8017dd88` | `DirectMassStorageLock` | 8 | Short; only call is to `MassStorageLock` | `MassStorageLock` | `Built_in_PC_SW` |
| `8017dd90` | `DirectMassStorageUnLock` | 8 | Short; only call is to `MassStorageUnLock` | `MassStorageUnLock` | `Built_in_PC_SW` |
| `8017dd98` | `DirectAviReadRiffChunk` | 40 | Short; only call is to `ApsAviReadRiffChunk` | `ApsAviReadRiffChunk` | — |
| `8017ddc0` | `DirectPreLoadFile` | 40 | Short; only call is to `AppGrLoadImageFile`. Data: `hCurrentPool` | `AppGrLoadImageFile` | — |
| `8017dde8` | `DirectPreLoadConfig` | 36 | Short; only call is to `AppGrIDConfig`. Data: `hCurrentPool` | `AppGrIDConfig` | — |
| `8017de0c` | `DirectPreLoadFileEx` | 32 | Short; only call is to `AppGrLoadImageFile` | `AppGrLoadImageFile` | — |
| `8017de2c` | `DirectPreLoadConfigEx` | 28 | Short; only call is to `AppGrIDConfig` | `AppGrIDConfig` | — |
| `8017de48` | `HceDirectGetPuPdGroupRegister` | 156 | Texts: `Incorrect Pin Value` | `GpioReadPuPdGroups`, `OsSysHaltEx` | — |
| `8017dee4` | `HceDirectGetPuPdPinRegister` | 252 | Texts: `Incorrect Pin Value` | `GpioReadPuPdPins`, `OsSysHaltEx` | — |
| `8017dfe0` | `DirectDecompressAudioFile` | 300 | Texts: `invalid size to decompress (0)`, `error opening audio file` | `memset`, `Printf_B`, `AppResourceGetPath`, `ApsDcfGetAvInfo`, `ApsAvAudioDecompress` | — |
| `8017e10c` | `DirectAudioFileInfoGet` | 248 | Texts: `error opening audio file` | `memset`, `AppResourceGetPath`, `ApsDcfGetAvInfo`, `Printf_B` | — |
| `8017e204` | `DirectCheckUsbSE1` | 28 |  | — | — |
| `8017e220` | `GetFastBootResourceMedia` | 380 | Data: `AppReadI2cBurst` | `_fx_media_close`, `PoolFreeEx`, `PoolCallocEx`, `AppMediaGetDriverFunction`, `_fx_media_open` | `DirectFastBootResourceWrite`, `DirectFastBootResourceLoadEx` |
| `8017e39c` | `DirectFastBootResourceWrite` | 580 | Texts: `DirectFastBootResourceWrite: Invalid resource lo…`, `\RESOURCE\`, `OURCE\` +2. Data: `pfxPrevMedia.2`, `AppReadI2cBurst` | `memset`, `HceGetResourceLocation`, `Printf_FB`, `HceGetResidentMemoryType`, `strcat` +12 | — |
| `8017e5e0` | `DirectFastBootResourceLoadEx` | 532 | Texts: `DirectFastBootResourceLoadEx: Invalid resource l…`, `\RESOURCE\`, `OURCE\`. Data: `pfxPrevMedia.0` | `memset`, `HceGetResourceLocation`, `Printf_FB`, `HceGetResidentMemoryType`, `strcat` +9 | `DirectFastBootResourceLoad` |
| `8017e7f4` | `DirectFastBootResourceLoad` | 28 | Short; only call is to `DirectFastBootResourceLoadEx` | `DirectFastBootResourceLoadEx` | `AppInitSensorProc`, `DirectFastBootLogoDraw` |
| `8017e810` | `DirectFastBootLogoDraw` | 388 | Texts: `Load logo failure: %s`. Data: `ppfxPrevMedia.1` | `DisplayGetCaps`, `PoolAllocEx`, `DirectFastBootResourceLoad`, `PoolFreeEx`, `Printf_B` +1 | — |
| `8017e994` | `DirectFsGetCurrentFilePath` | 36 | Short; only call is to `AppMediaGetFilePath` | `AppMediaGetFilePath` | — |
| `8017e9b8` | `DirectAviSearchVideoIndex` | 224 |  | `ApsAviGetCaps`, `ApsAviIsAudioExists`, `ApsAviIsChunkVideo` | `DirectAviGetYUVFrame` |
| `8017ea98` | `DirectUpdateThumbnail` | 624 | Texts: `DirectUpdateThumbnail: Wrong input parameter!`. Data: `uiStillThumbCrIndex` | `MovieGetCaps`, `PoolFreeEx`, `MovieSetCaps`, `PoolAllocEx`, `StillEncoderScaleToThumbnail` +6 | `DirectAviFileCreate` |
| `8017ed08` | `DirectAviFileCreate` | 596 | Texts: `DirectAviFileCreate: Is suported for AVI only!`, `File creation fail!`. Data: `guwMjpegFormat`, `uiAppDcfNumberingMode` | `MovieGetCaps`, `OsSysHaltEx`, `AppMediaGetCurrentHandle`, `MovieSetCaps`, `DirectUpdateThumbnail` +8 | — |
| `8017ef5c` | `DirectAviFileOpen` | 288 | Texts: `DirectAviFileOpen: Is suported for AVI only!`, `DirectAviFileOpen: Unsupported open mode!`, `DirectAviFileOpen(): failed to open AVI file for…` +1. Data: `guwMjpegFormat` | `AppMediaGetCurrentHandle`, `OsSysHaltEx`, `ApsAviOpenFileRead`, `Printf_B`, `ApsAviOpenFileOnModify` | — |
| `8017f07c` | `DirectAviFileClose` | 220 | Texts: `DirectAviFileClose: Is suported for AVI only!`. Data: `guwMjpegFormat` | `OsSysHaltEx`, `AppMediaGetCurrentHandle`, `ApsAviGetCaps`, `ApsAviClose`, `ApsAviCloseWrite` | `DirectAviDeleteFrame` |
| `8017f158` | `DirectAviGetYUVFrame` | 492 | Texts: `DirectAviGetYUVFrame: Is suported for AVI only!`, `DirectAviGetYUVFrame(): Video stream is absent`, `DirectAviGetYUVFrame: Invalid input parameters!`. Data: `guwMjpegFormat`, `hGlobalPool` | `OsSysHaltEx`, `ApsAviIsVideoExists`, `DirectAviSearchVideoIndex`, `ApsAviReadChunk`, `BrowseGetMjpegDecodeFlags` +3 | — |
| `8017f344` | `DirectAviReleaseYUVFrame` | 292 | Texts: `DirectAviReleaseYUVFrame: Wrong input parameter!…` | `PoolFreeEx`, `OsSysHaltEx` | — |
| `8017f468` | `DirectAviCreateFrame` | 384 | Texts: `DirectAviCreateFrame: Wrong input parameters!`. Data: `AppReadI2cBurst` | `ApsCmpGetScaleFactor`, `StillGetDqt`, `StillGetMjpegEncodeFlags`, `ApsJpegCreate`, `PoolFreeEx` +1 | — |
| `8017f5e8` | `DirectAviAddFrame` | 252 | Texts: `DirectAviAddFrame: Is supported for AVI only!`, `DirectAviAddFrame: Wrong input parameters!`. Data: `guwMjpegFormat` | `AppMediaGetCurrentHandle`, `OsSysHaltEx`, `ApsAviWriteChunk` | — |
| `8017f6e4` | `DirectAviGetCaps` | 92 |  | `ApsAviGetCaps` | — |
| `8017f740` | `DirectAviDeleteFrame` | 264 | Texts: `DirectAviDeleteFrame: Is supported for AVI only!…`, `DirectAviDeleteFrame: Is not suported for movies…`. Data: `guwMjpegFormat` | `AppMediaGetCurrentHandle`, `OsSysHaltEx`, `ApsAviIsAudioExists`, `ApsAviGetCaps`, `DirectAviFileClose` +2 | — |
| `8017f848` | `DirectDcfDirectoryCreate` | 28 | Short; only call is to `AppDcfCreateNewDirNumber` | `AppDcfCreateNewDirNumber` | `IPC_RawSave`, `IPC_LoadDebugScript` |
| `8017f864` | `DirectDcfSetLockStatusAllinDirNumber` | 32 | Short; only call is to `AppDcfSetLockStatusAllinDirNumber` | `AppDcfSetLockStatusAllinDirNumber` | — |
| `8017f884` | `DirectDcfDeleteAllinDirNumber` | 28 | Short; only call is to `AppDcfDeleteAllinDirNumber` | `AppDcfDeleteAllinDirNumber` | — |
| `8017f8a0` | `DirectFsDrmFileFuncRegister` | 36 | Data: `DrmFileOpen`, `DrmFileClose`, `DrmFileRead` +1 | — | — |
| `8017f8c4` | `DirectFsDrmFileOpen` | 424 | Data: `DrmFileOpen` | `AppMediaGetCurrentHandle`, `AppMediaGetFilePath`, `PoolAllocEx`, `PoolFreeEx`, `MassStorageSetFsStatus` +4 | — |
| `8017fa6c` | `DirectFsDrmFileClose` | 180 | Data: `DrmFileClose` | `_fx_media_flush`, `PoolFreeEx`, `MassStorageSetFsStatus` | — |
| `8017fb20` | `DirectFsDrmFileRead` | 56 | Data: `DrmFileRead` | — | — |
| `8017fb58` | `DirectFsDrmFileSeek` | 44 | Data: `DrmFileRelSeek` | — | — |
| `8017fb84` | `DirectFsDrmFileRelSeek` | 40 | Data: `DrmFileRelSeek` | — | — |
| `8017fbac` | `DirectMsSleep` | 148 |  | `AppMediaGetHandle`, `FcuMsOperation`, `FcuMsProOperation` | `DirectMsSleepWakeup` |
| `8017fc40` | `DirectMsSleepWakeup` | 396 | Texts: `MS Sleep`. Data: `uiMsSleepTimerId` | `AppMediaGetHandle`, `TimerDeactivate`, `FcuMsOperation`, `TimerChange`, `TimerActivate` +3 | — |
| `8017fdcc` | `DirectSnapshotFree` | 120 |  | `PoolFreeEx`, `StillMpeg4FreeSnapshotCustomPool` | — |
| `8017fe44` | `DirectUpdateImageEXIFBuffer` | 184 |  | `TiffGetTag`, `TiffSetTag` | — |
| `8017fefc` | `DirectDcfSetCurrentObject` | 76 |  | `AppMediaGetCurrentIdFunc`, `ApsDcfSeek` | — |
| `8017ff48` | `DirectDcfSetNextObject` | 68 |  | `AppMediaGetCurrentIdFunc`, `ApsDcfSeek` | — |
| `8017ff8c` | `DirectDcfGetObjectNumber` | 152 | Data: `sAppDcfPath` | `AppMediaGetCurrentIdFunc` | — |
| `80180024` | `DirectDcfFindObjectNumber` | 32 | Short; only call is to `AppDcfFindObjectByDcfNumber` | `AppDcfFindObjectByDcfNumber` | — |
| `80180044` | `DirectSetVideoFormatEx` | 72 |  | `AppGetCurrentOpeartionMode`, `AppSelectDisplayEx` | — |
| `8018008c` | `DirectOSDCreateBufferEx` | 60 |  | `AppOsdCreateBufferEx` | — |
| `801800c8` | `DirectOSDDestroyBufferEx` | 28 | Short; only call is to `AppOsdDestroyBufferEx` | `AppOsdDestroyBufferEx` | — |
| `801800e4` | `DirectSetDisplayOsdEx` | 36 | Short; only call is to `AppSelectDisplayOsd` | `AppSelectDisplayOsd` | — |
| `80180108` | `DirectScratchPadLock` | 8 | Short; only call is to `DmaLock` | `DmaLock` | — |
| `80180110` | `DirectScratchPadUnLock` | 44 | Short; only call is to `DmaUnlock` | `DmaUnlock` | — |
| `8018013c` | `DirectScratchPadIsLocked` | 8 | Short; only call is to `DmaIsLocked` | `DmaIsLocked` | — |
| `80180144` | `DirectScratchPadSetControl` | 32 | Short; only call is to `DmaSetBankControl` | `DmaSetBankControl` | — |
| `80180164` | `DirectScratchPadBackup` | 28 | Short; only call is to `BackupScratchpad` | `BackupScratchpad` | — |
| `80180180` | `DirectScratchPadRestore` | 28 | Short; only call is to `RestoreScratchpad` | `RestoreScratchpad` | — |
| `8018019c` | `DirectScratchPadGetInfo` | 128 |  | `ScratchPadGetMap` | — |
| `8018021c` | `DirectTerminateQp` | 8 | Short; only call is to `StillPreviewTerminateQP` | `StillPreviewTerminateQP` | `SecondaryButtonHandler`, `FrontLCD_StopQuickViewWait` |
| `80180224` | `DirectLDCMatrixDecompressDestroy` | 140 |  | `PoolFreeEx` | — |
| `801802b0` | `DirectLDCMatrixDecompress` | 8 | Short; only call is to `PathLdcDfTranslate` | `PathLdcDfTranslate` | — |
| `801802b8` | `DirectLDCMatrixMerge` | 372 | Texts: `DirectLDCMatrixMerge doesn't accept filters with…`, `DirectLDCMatrixMerge requires inputs to have the…`, `DirectLDCMatrixMerge requires inputs to have the…` +1 | `OsSysHaltEx` | — |

## Between Zcam/Commands/HceDirect.c and Zcam/Services/Ip/ApsRotate.c

10 functions, `8018042c` to `8018077c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8018042c` | `ServerGetActive` | 104 |  | `ApsPipeSend` | `AppSetParamLong`, `AppSetImageProcessingActiveServer`, `AppSetImageProcessingEnableActiveServer`, `AppEditImage`, `AppLayerShow` +6 |
| `80180494` | `ServerActivate` | 16 | Short; only call is to `ApsPipeSend` | `ApsPipeSend` | `AppSetMode`, `CaptureInit` |
| `801804a4` | `ServerDeactivate` | 100 |  | `ApsPipePost`, `ApsPipeSend` | `AppSetMode` |
| `80180508` | `CopyBlock` | 172 | Texts: `DMA Copy Fail` | `DmaBlockCopy`, `Printf_B` | `ApsRotateYUV422Image` |
| `801805b4` | `FlipBlock` | 344 | Texts: `Could not create Flip path.` | `memset`, `PathCreate`, `PathSetImageProcConf`, `PathSubmit`, `PathGo` +3 | `ApsRotateYUV422Image` |
| `8018070c` | `Load3BppPixel` | 44 |  | — | `ApsRotate444ImageInplace` |
| `80180738` | `Store3BppPixel` | 36 |  | — | `ApsRotate444ImageInplace` |
| `8018075c` | `Load2BppPixel` | 16 |  | — | — |
| `8018076c` | `Store2BppPixel` | 16 |  | — | — |
| `8018077c` | `RotateBlockCoordInplace` | 116 |  | — | `ApsRotate444ImageInplace`, `ApsRotateYUV422ImageInplace` |

## Zcam/Services/Ip/ApsRotate.c

2 functions, `801807f0` to `80180a5c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `801807f0` | `ApsRotate444ImageInplace` | 620 | Data: `AppReadI2cBurst` | `PoolCallocEx`, `Load3BppPixel`, `Store3BppPixel`, `PoolFreeEx`, `RotateBlockCoordInplace` | `EditImageRotate` |
| `80180a5c` | `ApsRotateYUV422ImageInplace` | 1548 | Texts: `Not enough memory for temporary conversion buffe…` | `PoolAllocEx`, `PathCreate`, `PathSubmit`, `PathGo`, `PathWait` +6 | `ApsRotateYUV422Image` |

## Between Zcam/Services/Ip/ApsRotate.c and Zcam/Commands/AppEmulationParams.c

6 functions, `80181068` to `801820b8`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80181068` | `ApsRotateYUV422Image` | 3896 | Texts: `Could not create Rotate path`. Data: `AppReadI2cBurst` | `memset`, `PoolAllocEx`, `PathCreate`, `PathSubmit`, `PathGo` +7 | `EditImageRotate`, `EditImageSave`, `DirectRotate`, `ApsProcessJpeg`, `StillCreateThumbnails` |
| `80181fa0` | `Init` | 180 | Data: `sInputDeviceFcu`, `sInputDeviceCtrlFcu`, `uiInputDeviceCount` +1 | — | in a table: `sInputDeviceCtrlFcu` |
| `80182054` | `Read` | 8 | Short; only call is to `AppMediaDetectCardStatus` | `AppMediaDetectCardStatus` | in a table: `sInputDeviceCtrlFcu` |
| `8018205c` | `SendMessage` | 84 |  | `HostPostMessage`, `ApsPipePost` | in a table: `sInputDeviceCtrlFcu` |
| `801820b0` | `StartRepeat` | 8 | Always returns 0 | — | in a table: `sInputDeviceCtrlFcu` |
| `801820b8` | `AppEmulationParamsCreate` | 28 |  | — | — |

## Zcam/Commands/AppEmulationParams.c

1 function, `801820d4` to `801820d4`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `801820d4` | `AppSetEmulationParams` | 128 | Texts: `Error: NULL pointer in AppSetEmulationParams()` | `PoolAllocEx`, `memcpy`, `StillOnSetEmulationParams`, `Printf_B` | `I43_SetEmulationParams`, `OnSetEmulationParams` |

## Between Zcam/Commands/AppEmulationParams.c and Zcam/Api/ApiGeneral.c

12 functions, `80182154` to `801823d4`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80182154` | `AppGetEmulationParams` | 56 | Texts: `Error: NULL pointer in AppGetEmulationParams()` | `Printf_B` | `AppGetEmulationParamsFillIn` |
| `8018218c` | `AppGetEmulationParamsFillIn` | 32 | Short; only call is to `AppGetEmulationParams` | `AppGetEmulationParams` | `I43_GetEmulationParams` |
| `801821ac` | `I43_LoadCoachProgram` | 8 | Always returns 0 | — | — |
| `801821b4` | `I43_GetDcfDirAttr` | 40 | Short; only call is to `AppDcfGetDirAttr` | `AppDcfGetDirAttr` | — |
| `801821dc` | `I43_SetMode` | 32 | Short; only call is to `AppSetMode` | `AppSetMode` | `InitPreBootProc2`, `HceMain`, `AeHWSetCameraMode`, `AwbReturnViewMode`, `AwbCwbCapturemode` +55 |
| `801821fc` | `I43_SelectModeConfig` | 156 | Calls through a pointer | `AppSelectModeConfig` | `MonitorSelectModeConfig` |
| `80182298` | `I43_GetStatusRegister` | 48 | Short; only call is to `AppGetStatus` | `AppGetStatus` | — |
| `801822c8` | `I43_QueryStatus` | 72 |  | `AppGetStatus` | `MonitorGetStatusRegister` |
| `80182310` | `I43_GetCOACHVersion` | 128 |  | `AppGetCoachVersion` | `coach_ver_dzoom_ldc_fix`, `Init_HceVariables` |
| `80182390` | `I43_SendI2C` | 36 | Short; only call is to `AppSendI2c` | `AppSendI2c` | — |
| `801823b4` | `I43_GetI2C` | 32 | Short; only call is to `AppGetI2c` | `AppGetI2c` | — |
| `801823d4` | `I43_ConfigI2CAccess` | 44 | Short; only call is to `AppConfigI2CAccess` | `AppConfigI2CAccess` | — |
