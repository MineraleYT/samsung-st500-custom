# Pipeline immagine: funzioni, parte 2 di 2

[Inizio](../README.md) · [Pipeline immagine](README.md) · [precedente](funzioni-01.md)

## Os/Path/Scale.c

18 funzioni, da `8012b4dc` a `8012bc34`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8012b4dc` | `PathSetSubImageCfg` | 316 | Testi: `psScale->uiSingleSubImageInputY + psSubImgCfg->u…` | `__assfail` | `DrcScaleImage`, `ApsPastePhotoFrameOnImage`, `DirectDcConversion`, `StillPreviewConfigSubimages`, `StillCaptureImageTuneScale` +5 |
| `8012b618` | `PathGetSubImagesNum` | 8 |  | — | `DrcScaleImage`, `ApsPastePhotoFrameOnImage`, `StillCaptureImageTuneScale`, `StillCaptureImageTuneProcess`, `StillImageTuneIpu` +3 |
| `8012b620` | `PathGetSubImagesInfo` | 132 |  | — | `DrcScaleImage`, `StillCaptureImageTuneScale`, `StillCaptureImageTuneProcess`, `StillImageTuneIpu`, `StillImageTuneIpuC10` +2 |
| `8012b6a4` | `PathSetFields` | 72 |  | — | `StillCaptureImageProcessCreatePath` |
| `8012b6ec` | `PathSetScaleFlags` | 56 |  | — | `StillCaptureImageProcess` |
| `8012b724` | `PathSetTriggerLine` | 12 |  | — | `StillCaptureImageProcess` |
| `8012b730` | `PathWaitForTriggerLineEvent` | 56 | Dati: `txPathEvent` | `_tx_event_flags_get` | `StillCaptureDrawDateStamp` |
| `8012b768` | `PathSetExtension` | 28 |  | — | — |
| `8012b784` | `PathSetFormat` | 76 |  | — | `BuildZoomGeometryCalculate`, `PreviewInit`, `StillPreviewScaleDc`, `StillPreviewStart`, `ApsVideoStabilize` +2 |
| `8012b7d0` | `PathSetMode` | 132 | Testi: `Unexpected path type %d`, `JpegMutex` | `Printf_B` | `Filter` |
| `8012b854` | `PathGetMode` | 116 | Testi: `Unexpected path type %d` | `Printf_B` | — |
| `8012b8c8` | `PathSetThreshold` | 120 | Chiama tramite puntatore | — | `DrcScaleImage`, `DrcScaleImageOld`, `PathSetConversionMode`, `DirectConvertRawToYuv`, `StillPreviewMain` +3 |
| `8012b940` | `PathGetImageData` | 56 |  | — | — |
| `8012b978` | `PathGetEstimatedTime` | 8 | Breve; unica chiamata a `TimeCalculations` | `TimeCalculations` | `IfCalibarationPathGetTime` |
| `8012b980` | `PathGetValidData` | 172 | Dati: `txPathEvent` | `_tx_event_flags_get` | `ApsCmpGetEstimatedCodeVolume`, `StillCaptureImageProcess` |
| `8012ba2c` | `PathGetScalingRatio` | 396 |  | — | `PathScaleBestStart` |
| `8012bbb8` | `PathScaleBestFinalize` | 124 |  | `PathSetBuffers`, `PathDestroy`, `PoolFreeEx`, `PathSetScale` | `PathScaleBest`, `StillCaptureImageProcess` |
| `8012bc34` | `PathScaleBestStart` | 1164 |  | `PathGetScalingRatio`, `memset`, `PoolAllocEx`, `PathSetScale`, `PathSetBuffers` +5 | `PathScaleBest`, `StillCaptureImageProcess` |

## Tra Os/Path/Scale.c e Os/Path/Init.c

6 funzioni, da `8012c0c0` a `8012c384`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8012c0c0` | `PathScaleBest` | 436 |  | `PathScaleBestStart`, `PathSubmit`, `PathGo`, `PathWait`, `PathScaleBestFinalize` | `StretchBlit`, `StretchBlit`, `PathScaleBestStart`, `StretchBltImage`, `DirectScaleYUV` +6 |
| `8012c274` | `PathSetConversionMode` | 216 |  | `PathSetThreshold` | `Filter`, `IfCalibarationPathGetTime` |
| `8012c34c` | `PathUpdateBuffer` | 24 |  | — | `DrcScaleImage`, `ApsPastePhotoFrameOnImage`, `StillCaptureImageTuneScale`, `StillCaptureImageTuneProcess`, `StillImageTuneIpu` +1 |
| `8012c364` | `PathGetStripVSize` | 20 |  | — | `ApsPastePhotoFrameOnImage` |
| `8012c378` | `PathSetScalingRatioMethod` | 12 |  | — | `Go`, `ConfigDownScalingPath`, `ThrInternalGo` |
| `8012c384` | `PathSetDcScaler` | 160 |  | — | `CreateDrcFinal`, `ThrInternalGo` |

## Os/Path/Init.c

1 funzioni, da `8012c424` a `8012c424`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8012c424` | `PathInit` | 572 | Testi: `PathEvent`, `ConvertMutex`, `JpegMutex` +4. Dati: `txPathEvent`, `gsGpioIsr`, `hGlobalPool` +2 | `_tx_event_flags_create`, `PoolAllocEx`, `_tx_mutex_create`, `ConvertPathInit`, `ScalePathInit` +10 | in tabella: `sSectionInit` |

## Tra Os/Path/Init.c e Os/Path/Scale/ScalePath.c

1 funzioni, da `8012c660` a `8012c660`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8012c660` | `Create` | 640 | Testi: `ScaleEvents`. Dati: `g_bPrintReg`, `lLineBuffer` | `_tx_event_flags_create` | via puntatore: `ScalePathInit` |

## Os/Path/Scale/ScalePath.c

1 funzioni, da `8012c8e0` a `8012c8e0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8012c8e0` | `Destroy` | 108 |  | `_tx_event_flags_delete`, `PoolFreeEx` | via puntatore: `ScalePathInit` |

## Tra Os/Path/Scale/ScalePath.c e Os/Path/Ldc/LdcPath.c

9 funzioni, da `8012c94c` a `8012df08`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8012c94c` | `Wait` | 300 | Dati: `psCurrScalePath`, `isrStripDone` | `DcuSetClientControls`, `DcuClientClose`, `CguUnitSetEnabled`, `_tx_isr_mask`, `_tx_isr_unregister` +1 | via puntatore: `ScalePathInit` |
| `8012ca78` | `ProgramSubImage` | 768 |  | `DcuClientSet`, `DcuClientSubmit`, `DcuClientStart`, `LensShadingWriteRegisterBlock`, `ChromaticAberrationWriteRegisterBlock` | `Go`, `FnScaleDone` |
| `8012cd78` | `Go` | 2380 | Testi: `Off`, `DGC = %s`, `ISU = %s` +1. Dati: `psCurrScalePath`, `hCurrActiveScalePath`, `isrBatch` +3 | `CguUnitSetEnabled`, `DcuClientOpen`, `DcuClientStart`, `PowerSendData`, `DcuClientSet` +10 | via puntatore: `ScalePathInit` |
| `8012d6c4` | `FnScaleDone` | 500 | Dati: `hCurrActiveScalePath`, `txPathEvent`, `sPathProc` | `_tx_event_flags_set`, `_tx_isr_suspend`, `ProgramSubImage`, `BlemishPixelsCalculation` | `IsrConvertDone`, `IsrScaleDone` |
| `8012d8b8` | `IsrScaleDone` | 8 | Breve; unica chiamata a `FnScaleDone` | `FnScaleDone` | via puntatore: `ScalePathInit` |
| `8012d8c0` | `IsrStripDone` | 156 | Dati: `psCurrScalePath`, `uiPathStripCount`, `txPathEvent` | `_tx_event_flags_set` | via puntatore: `Go` |
| `8012d95c` | `IsrBatchDone` | 392 | Dati: `hCurrActiveScalePath`, `txPathEvent`, `isrBatch` | `_tx_isr_mask`, `_tx_isr_unmask`, `_tx_event_flags_set`, `_tx_isr_suspend`, `CguUnitSetEnabled` | via puntatore: `ScalePathInit` |
| `8012dae4` | `Copy` | 1060 |  | — | via puntatore: `ScalePathInit` |
| `8012df08` | `ScalePathInit` | 232 | Dati: `sPathProc`, `isrBatch`, `psCurrScalePath` | `CguUnitSetEnabled`, `_tx_isr_register`, `_tx_isr_unmask` | `PathInit` |

## Os/Path/Ldc/LdcPath.c

8 funzioni, da `8012dff0` a `8012e60c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8012dff0` | `Create` | 448 | Testi: `LDCPathEvent`, `vent`, `Vertical mode works only in LDC Dram to Dram mod…` | `PoolAllocEx`, `_tx_event_flags_create`, `OsSysHaltEx` | via puntatore: `LdcPathInit` |
| `8012e1b0` | `Destroy` | 252 |  | `_tx_event_flags_delete`, `PoolFreeEx` | via puntatore: `LdcPathInit` |
| `8012e2ac` | `Wait` | 612 | Dati: `isrLdcTsSync` | `_tx_event_flags_get`, `DcuClientStop`, `PoolFreeEx`, `DcuClientClose`, `DcuSetClientDataConfig` +6 | via puntatore: `LdcPathInit` |
| `8012e510` | `Copy` | 8 | Restituisce sempre 1 | — | via puntatore: `LdcPathInit` |
| `8012e518` | `LdcPathInit` | 200 | Dati: `sPathProc`, `isrLdcTsSync` | `_tx_isr_register`, `SetMepCurrentCode` | `PathInit` |
| `8012e5e0` | `LdcGetPath` | 24 |  | — | `PathSetLdcDistortionFunction`, `PathSetLdcScale`, `PathSetLdcGAFunction`, `PathSetLdcDigitalZoomWindow`, `PathSetLdcFlags` +3 |
| `8012e5f8` | `IsrLdcDone` | 20 | Breve; unica chiamata a `_tx_event_flags_set`. Dati: `txPathEvent` | `_tx_event_flags_set` | via puntatore: `LdcPathInit` |
| `8012e60c` | `IsrLdcTsSync` | 140 | Testi: `[LDC] - No massage`. Dati: `gpsCurLdcPath` | `OsSysHaltEx`, `CguUnitSetEnabled` | via puntatore: `LdcPathInit` |

## Tra Os/Path/Ldc/LdcPath.c e Os/Path/Jpeg/JpegVlc.c

9 funzioni, da `8012e698` a `8012f5ec`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8012e698` | `Go` | 2852 | Testi: `LDC rounded up output size is bigger than frame …`, `Wrong output height to LDC. should be divided by…`, `Wrong converter client configuration un LDC Path…`. Dati: `gulGppLdcCode`, `lLineBuffer`, `gpsCurLdcPath` | `CguUnitSetEnabled`, `OsSysHaltEx`, `PathSetCodecOwnerId`, `GetMepCurrentCode`, `SetMepCurrentCode` +11 | via puntatore: `LdcPathInit` |
| `8012f1bc` | `CalcArrSize` | 36 |  | — | `CreateTables` |
| `8012f1e0` | `GenSizeTable` | 100 |  | — | `CreateTables` |
| `8012f244` | `GenCodeTable` | 84 |  | — | `CreateTables` |
| `8012f298` | `OrderCodeAndSize` | 80 |  | — | `CreateTables` |
| `8012f2e8` | `SiftOrderedArrays` | 372 |  | — | `CreateTables` |
| `8012f45c` | `CalcRunLength` | 148 |  | — | `CreateTables` |
| `8012f4f0` | `CalcHead` | 252 |  | — | `CreateCmem` |
| `8012f5ec` | `GetTail` | 48 |  | — | `CreateCmem` |

## Os/Path/Jpeg/JpegVlc.c

4 funzioni, da `8012f61c` a `8013043c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8012f61c` | `CreateCmem` | 2128 |  | `PoolCallocEx`, `CalcHead`, `GetTail`, `PoolFreeEx` | `CreateTmemCmem` |
| `8012fe6c` | `CreateTmemCmem` | 596 |  | `PoolAllocEx`, `PoolCallocEx`, `CreateCmem`, `memcpy`, `PoolFreeEx` | `CreateTables` |
| `801300c0` | `CreateTables` | 892 |  | `CalcArrSize`, `PoolAllocEx`, `PoolCallocEx`, `GenSizeTable`, `GenCodeTable` +5 | `LoadVlmTables` |
| `8013043c` | `LoadVlmTables` | 336 | Dati: `gulVlcCodeMemory`, `gulVlcTableMemory`, `gulVldTableMemory` +1 | `PoolFreeEx`, `CreateTables` | `Go` |

## Tra Os/Path/Jpeg/JpegVlc.c e Os/Path/ConvertHQ/ConvertPathHQ.c

17 funzioni, da `8013058c` a `801315f8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8013058c` | `PathSetBuffers` | 80 |  | — | `PathScaleBestFinalize`, `PathScaleBestStart`, `ConfigDownScalingPath`, `ThrInternalGo`, `BuildZoomGeometryCalculate` +9 |
| `801305dc` | `PathSetExtraBuffer` | 24 |  | — | — |
| `801305f4` | `PathGetOverlapGeometric` | 616 |  | `Lcm` | `ApsSetImageOverlappedBuffer`, `StillCanCaptureImage`, `StillCaptureFrame`, `StillCaptureDraftFrame` |
| `8013085c` | `PathGetDcGeometry` | 300 |  | — | `DirectDcConversion`, `StillCreateFile`, `CaptureMemoryAllocate`, `StillCaptureCreateExtraPools` |
| `80130988` | `PathGetLrmeGeomtry` | 232 |  | `LrmeChooseSearchType` | — |
| `80130a70` | `PathGetBuffers` | 220 |  | — | — |
| `80130b4c` | `PathSetOffsets` | 116 |  | — | — |
| `80130bc0` | `PathSetBufferById` | 1032 | Chiama tramite puntatore | — | `StopStatOperation`, `CreateDcImage`, `StatisticsActivatePlayback`, `StatisticsActivateCapture`, `StatisticsActivate` +12 |
| `80130fc8` | `PathSetProperty` | 52 |  | — | `StillPreviewMain`, `Filter`, `StillStreamMain` |
| `80130ffc` | `PathSetSensorGeometry` | 120 |  | — | `StatisticsActivateCapture`, `StatisticsActivate`, `StillPreviewMain`, `Filter`, `StillStreamMain` +1 |
| `80131074` | `PathSetIPPFlip` | 92 |  | — | `StillPreviewMain`, `Filter`, `StillStreamMain`, `StillCaptureImageProcess` |
| `801310d0` | `PathSetSensorDecimation` | 84 |  | — | `CreateDcImage`, `StatisticsActivateCapture`, `StatisticsActivate`, `StillPreviewMain`, `Filter` +1 |
| `80131124` | `PathSetBlockBuffers` | 248 |  | — | — |
| `8013121c` | `PathHqGetBufferGeometrybyId` | 12 | Breve; unica chiamata a `ConvertHqGetBufferGeometrybyId` | `ConvertHqGetBufferGeometrybyId` | `StillPreviewCalcPreallocAnrZBufferSizeb…`, `CalcAnrBufferSize` |
| `80131228` | `ConvertHqGetBufferGeometrybyId` | 860 | Testi: `No buffer geometry for bufferID %d!!!`, `Overlapped buffer for zlight is not supported YE…`. Dati: `byDrcLLut` | `Printf_B` | `PathHqGetBufferGeometrybyId` |
| `80131584` | `Destroy` | 116 | Dati: `sPathProc` | `PathImageProcessingDestroy` | via puntatore: `ConvertHqPathInit` |
| `801315f8` | `Go` | 648 | Testi: `ThrInternalGo`. Dati: `psCurrPath`, `ThrInternalGo`, `txPathEvent` | `OsThreadCreateExSilent`, `_tx_event_flags_set`, `PathSetScalingRatioMethod` | via puntatore: `ConvertHqPathInit` |

## Os/Path/ConvertHQ/ConvertPathHQ.c

21 funzioni, da `80131880` a `80135800`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80131880` | `Wait` | 528 | Dati: `sIpuDebugData` | `PoolFreeEx` | via puntatore: `ConvertHqPathInit` |
| `80131a90` | `Copy` | 496 | Dati: `sPathProc` | `_tx_mutex_get`, `_tx_mutex_put`, `PathSetImageProcessing` | via puntatore: `ConvertHqPathInit` |
| `80131c80` | `DuplicateSides` | 440 |  | `memcpy` | `CreateDcImage` |
| `80131e38` | `RunInternalPath` | 404 | Dati: `sPathProc`, `txPathEvent` | `_tx_event_flags_get`, `_tx_event_flags_set` | `ConfigDownScalingPath`, `ThrInternalGo` |
| `80131fcc` | `IsrConvertHqDone` | 112 | Dati: `psCurrPath`, `sPathProc` | `IsrConvertDone`, `_tx_isr_suspend` | via puntatore: `ConvertHqPathInit` |
| `8013203c` | `ConvertHqPathInit` | 268 | Dati: `sPathProc`, `byDrcLLut`, `bNrOverlappedBufferDisable` | `_tx_isr_register`, `CguUnitSetEnabled` | `PathInit` |
| `80132148` | `ConfigDownScalingPath` | 384 |  | `PathSetScale`, `PathSetBuffers`, `PathSetScalingRatioMethod`, `PathSetImageProcConf`, `PathSubmit` +2 | `CreateDcImage`, `ThrInternalGo` |
| `801322c8` | `DrcWriteRegisters` | 544 |  | `CguUnitSetEnabled`, `IpConfigComponent` | `CreateDrcFinal`, `ThrInternalGo` |
| `801324e8` | `CreateDrcFinal` | 560 | Dati: `psCurrPath` | `DrcSetDefaults`, `DrcSetFinalPathRegisters`, `PathSetDcScaler`, `DrcWriteRegisters`, `CguUnitSetEnabled` | `SetDrcRegisters`, `ThrInternalGo` |
| `80132718` | `PathCreateDefaultFilters` | 580 |  | `PathImageProcessingCreate`, `PathSetImageProcessing`, `PathImageProcessingEnable`, `PathImageProcessingDestroy` | `Create` |
| `8013295c` | `Create` | 304 | Dati: `g_bPrintReg`, `sPathProc`, `sIpuDebugData` | `memset`, `PathCreateDefaultFilters` | via puntatore: `ConvertHqPathInit` |
| `80132a8c` | `CreateDcImage` | 1508 |  | `ConfigDownScalingPath`, `memcpy`, `PoolAllocEx`, `PathCreate`, `PathSetSensorDecimation` +17 | `ThrInternalGo`, `PathCreateDcImage` |
| `80133070` | `CalculateGeometry` | 188 | Dati: `byChromaStrength2Depth`, `byLumaStrength2Depth` | `CylpfCheckFilterSize` | `PathImageProcessingEnable`, `ThrInternalGo` |
| `8013312c` | `SetDrcRegisters` | 204 |  | `CguUnitSetEnabled`, `CreateDrcFinal` | `ThrInternalGo` |
| `801331f8` | `SetNrRegisters` | 1988 |  | `CguUnitSetEnabled`, `PathSetImageProcConf` | `ThrInternalGo` |
| `801339bc` | `ThrInternalGo` | 6668 | Testi: `No valid VB mid window, scaler is off!`, `DC Rounded Buffer not supported for View`, `BAD VB SCALER INPUTS` +3. Dati: `psCurrPath`, `bNrOverlappedBufferDisable`, `lLineBuffer` +4 | `PathSetImageProcConf`, `PathSetDcScaler`, `CalculateGeometry`, `memset`, `_tx_event_flags_set` +25 | via puntatore: `Go` |
| `801353c8` | `PathGetBuffer` | 108 |  | — | — |
| `80135434` | `PathCreateDcImage` | 716 | Testi: `DC Bits per pixel not supported`. Dati: `bNrOverlappedBufferDisable` | `PoolCallocEx`, `OsSysHaltEx`, `CreateDcImage`, `PoolFreeEx` | `StatisticsStillDcPathGo` |
| `80135700` | `PathIsPhase2Needed` | 76 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `PATH_TYPE_CONVERT_HQ == hPath->uiType` | `__assfail` | — |
| `8013574c` | `IpuGetPhase2Input` | 180 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `psPhase2Input`, `PATH_TYPE_CONVERT_HQ == hPath->uiType`. Dati: `lLineBuffer`, `CenterWeightChangeTable` | `__assfail` | `Filter` |
| `80135800` | `IpuSetPhase2Input` | 180 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `psPhase2Input`, `PATH_TYPE_CONVERT_HQ == hPath->uiType`. Dati: `lLineBuffer`, `CenterWeightChangeTable` | `__assfail` | — |

## Tra Os/Path/ConvertHQ/ConvertPathHQ.c e Os/Sensor/Driver/ConfigSensorC10.c

7 funzioni, da `801358b4` a `8013bea0`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801358b4` | `Create` | 12 |  | — | via puntatore: `VopuPathInit` |
| `801358c0` | `Destroy` | 8 | Restituisce sempre 1 | — | via puntatore: `VopuPathInit` |
| `801358c8` | `Go` | 1564 | Dati: `evDisplay`, `ulActualFlags`, `sLocalInput` | `DisplayGetCaps`, `_tx_event_flags_get`, `VOPU_SetBuffer`, `VOPU_StopRtChain`, `VOPU_SetMode` +10 | via puntatore: `VopuPathInit` |
| `80135ee4` | `Wait` | 88 |  | `VOPU_Cleanup` | via puntatore: `VopuPathInit` |
| `80135f3c` | `Copy` | 8 | Restituisce sempre 1 | — | via puntatore: `VopuPathInit` |
| `80135f44` | `VopuPathInit` | 88 | Dati: `sPathProc` | — | `PathInit` |
| `8013bea0` | `SensorGetNightModeFixAdjustment` | 8 | Restituisce sempre 0 | — | `BuildZoomGeometryCalculate`, `SensorGetCaps` |

## Os/Effect/PipHwRender.c

2 funzioni, da `80155cd8` a `801561d0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80155cd8` | `PipHwAlphaAndMixing` | 1272 | Dati: `gsPipLocalCntx` | `PoolCallocEx`, `CPU_FlushDCache`, `memset`, `memcpy` | `PipLayerDraw` |
| `801561d0` | `PipHwEffectStep` | 2824 | Testi: `HW PIP Steps: Invalid StepX or StepY value`. Dati: `gsPipLocalCntx`, `__ghsbegin_free_mem_Cop`, `ulParamZLightLTable` | `memset`, `CPU_FlushDCacheRegion`, `OsSysHaltEx` | `PipLayerDraw` |

## Tra Os/Effect/PipHwRender.c e Os/Effect/PipSwRender.c

5 funzioni, da `80156cd8` a `80158428`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80156cd8` | `PipUniLayerRenderer` | 1052 | Dati: `gtxPipModeRenderEvents`, `gsPipLocalCntx`, `guiPipLatestActivatedMode` | `LayerGetHandle`, `PipGetLayerById`, `PipModeGetActiveState`, `_tx_event_flags_get`, `PipGetLayerId` +10 | via puntatore: `PipIncrementHwMixedLayers` |
| `801570f4` | `PipSwLayerSetEffect` | 1048 | Dati: `gsPipLocalCntx` | `PipGetLayerById`, `PipRecalcTransparentLuts` | `PipLayerSetEffect` |
| `8015750c` | `PipSwMixing` | 1260 | Dati: `gsPipLocalCntx` | `PipGetSwCopyMode`, `memcpy`, `DmaBlockCopy`, `DmaMemCopy` | `PipLayerDraw`, `PipUtilityLayerRender`, `PipUtilityEffectCreateAndRender`, `PipUtilityEffectStepAndRender` |
| `801579f8` | `PipSwEffectStep` | 2608 | Dati: `gsPipLocalCntx` | `PipRecalcTransparentLuts` | `PipLayerDraw`, `PipUtilityEffectStepAndRender` |
| `80158428` | `PipSwCheckTime` | 120 | Dati: `gulChipFreq` | `_tx_counter_get` | `PipSwMixingStep` |

## Os/Effect/PipSwRender.c

1 funzioni, da `801584a0` a `801584a0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801584a0` | `PipSwMixingStep` | 1028 | Testi: `SW PIP Steps: Invalid StepX or StepY value` | `PipSwCheckTime`, `memcpy`, `OsSysHaltEx` | `PipLayerDraw` |

## Tra Os/Effect/PipSwRender.c e Os/Effect/PipData.c

10 funzioni, da `801588a4` a `80158e14`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801588a4` | `PipSwMixingAlpha` | 240 |  | — | `PipLayerDraw` |
| `80158994` | `PipGetLayerById` | 104 | Dati: `sPipLayers` | — | `PipHwLayerSetEffect`, `PipUniLayerRenderer`, `PipSwLayerSetEffect`, `PipModeActivate`, `PipRecalcTransparentLuts` +29 |
| `801589fc` | `PipSetLayerById` | 100 | Dati: `sPipLayers` | — | `PipLayerCreate`, `PipLayerCustomCreate`, `PipLayerDestroy` |
| `80158a60` | `PipGetLayerId` | 20 |  | — | `PipUniLayerRenderer`, `PipModeActivate`, `PipLayerDoCaptureEffect`, `PipGetCaptureEffectNumber`, `PipDrawObjects` +1 |
| `80158a74` | `PipLayerGetMode` | 24 |  | — | `PipLayerEnableCaptureEffect`, `AppPipLayerCreate` |
| `80158a8c` | `PipModeGetActiveState` | 24 | Dati: `uiPipModeActive` | — | `PipUniLayerRenderer`, `PipLayerDoCaptureEffect`, `PipDrawObjects`, `PipReusePreviousBuffer`, `BrowseIndexDoPip` +7 |
| `80158aa4` | `PipModeActivate` | 408 | Dati: `uiPipModeActive`, `byPipThreadControl`, `guiPipLatestActivatedMode` +2 | `_tx_event_flags_set`, `PipGetLayerId`, `PipGetLayerById` | `PipLayerDoCaptureEffect`, `PipDrawObjects`, `BrowseIndexEnd`, `BrowseMenuEnd`, `BrowseImageEnd` +1 |
| `80158c3c` | `PipInit` | 292 | Testi: `Pip layer destroy`, `Mode related events`, `Layer related events` +2. Dati: `sPipLayers`, `uiPipModeActive`, `txPipLayerDestroyMutex` +5 | `_tx_mutex_create`, `_tx_event_flags_create` | `ApsPipInit` |
| `80158d60` | `PipIncrementHwMixedLayers` | 180 | Testi: `LayersMixing`. Dati: `gtxPipHwLayerCountMutex`, `guiPipHwMixedLayers`, `bThreadSpawned` | `_tx_mutex_get`, `_tx_mutex_put`, `OsThreadCreateEx` | `PipLayerCustomCreate`, `PipLayerSetHwMixing` |
| `80158e14` | `PipRecalcTransparentLuts` | 148 |  | `PipGetLayerById` | `PipSwLayerSetEffect`, `PipSwEffectStep`, `PipLayerCreate`, `PipLayerCustomCreate`, `PipLayerSetTransparent` |

## Os/Effect/PipData.c

36 funzioni, da `80158ea8` a `8015ae78`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80158ea8` | `PipLayerCreate` | 960 | Testi: `ulBackgroundColor 0x%08X`. Dati: `sDcYuv` | `PipGetLayerById`, `PoolAllocEx`, `VOPU_GetBackgroundColor`, `Printf_B`, `CPU_FlushDCacheRegion` +8 | `PipUtilityEffectCreateAndRender`, `AppPipLayerCreate` |
| `80159268` | `PipLayerCustomCreate` | 824 | Dati: `sDcYuv` | `PipGetLayerById`, `GdiCreateDisplayContextEx`, `GdiGetDeviceCaps`, `GdiCreateBitmapEx`, `GdiSelectBitmap` +6 | `AppPipLayerCustomCreate` |
| `801595a0` | `PipLayerDestroyAlphaChannel` | 104 |  | `PipGetLayerById`, `PoolFreeEx` | `PipLayerDestroy`, `PipLayerEnableAlphaChannel` |
| `80159608` | `PipLayerDestroy` | 540 | Dati: `txPipLayerDestroyMutex`, `gsPipLocalCntx`, `uiCaptureEffectActiveLayerId` +3 | `LayerGetHandle`, `_tx_mutex_get`, `PipGetLayerById`, `_tx_mutex_put`, `GdiSetBitmapBits` +9 | `AppPipLayerDestroy` |
| `80159824` | `PipLayerShow` | 140 | Dati: `gtxPipLayerRenderEvents` | `PipGetLayerById`, `_tx_event_flags_set` | `PipLayerDoCaptureEffect`, `AppPipLayerShow` |
| `801598b0` | `PipLayerSetBuffer` | 156 |  | `PipGetLayerById`, `PoolFreeEx` | — |
| `8015994c` | `PipLayerDoCaptureEffect` | 564 | Dati: `uiCaptureEffectActiveLayerId`, `gtxPipCaptureEffectEvents` | `PipModeGetActiveState`, `PipGetLayerId`, `PipGetLayerById`, `memcpy`, `PipLayerShow` +2 | `StillHandleQuickPreview`, `StillCreateFile` |
| `80159b80` | `PipGetCaptureEffectNumber` | 120 |  | `PipGetLayerId`, `PipGetLayerById` | `StillCalibrationMain`, `StillCanCaptureImage`, `StillCaptureMain`, `StillCaptureDraftFrame` |
| `80159bf8` | `PipLayerSetStep` | 100 |  | `PipGetLayerById`, `_tx_thread_interrupt_control` | `PipUtilityEffectCreateAndRender`, `PipUtilityEffectStepAndRender`, `AppPipSetAttrib` |
| `80159c5c` | `PipLayerSetOffset` | 132 |  | `PipGetLayerById`, `_tx_thread_interrupt_control` | `AppPipSetAttrib` |
| `80159ce0` | `PipLayerSetTransparent` | 80 |  | `PipGetLayerById`, `PipRecalcTransparentLuts` | `PipUtilityEffectCreateAndRender`, `PipUtilityEffectStepAndRender`, `AppPipSetAttrib` |
| `80159d30` | `PipLayerSetDisplayOnly` | 92 |  | `PipGetLayerById` | `AppPipSetAttrib` |
| `80159d8c` | `PipLayerSetGdi` | 220 | Dati: `hdcAppGrSave`, `gsPipLocalCntx`, `__ghsbegin_free_mem_Cop` | `PipGetLayerById`, `GdiSelectFont` | `AppPipSetAttrib` |
| `80159e68` | `PipDrawRect` | 316 | Dati: `sDcYuv` | `PipGetLayerById`, `GdiCreateDisplayContextEx`, `GdiCreateBitmapEx`, `GdiSelectBitmap`, `GdiSetRect` +4 | — |
| `80159fa4` | `PipLayerSetTransparentThreshold` | 56 |  | `PipGetLayerById` | `PipUtilityEffectCreateAndRender`, `PipUtilityEffectStepAndRender`, `AppPipSetAttrib` |
| `80159fdc` | `PipLayerSetCaptureRect` | 96 |  | `PipGetLayerById` | `AppPipSetAttrib` |
| `8015a03c` | `PipLayerSetSourceOffset` | 72 |  | `PipGetLayerById` | `AppPipSetAttrib` |
| `8015a084` | `PipLayerEnableCaptureEffect` | 100 |  | `PipLayerGetMode`, `PipGetLayerById` | `AppPipSetAttrib` |
| `8015a0e8` | `PipSetCaptureEffectActiveLayer` | 16 | Dati: `uiCaptureEffectActiveLayerId` | — | `AppPipSetAttrib` |
| `8015a0f8` | `PipLayerGetSize` | 128 |  | `PipGetLayerById` | — |
| `8015a178` | `PipLayerSetEffect` | 132 |  | `PipGetLayerById`, `PipHwLayerSetEffect`, `PipSwLayerSetEffect` | `PipUtilityEffectCreateAndRender`, `AppPipSetAttrib` |
| `8015a1fc` | `PipLayerDraw` | 492 | Dati: `gsPipLocalCntx` | `PipGetLayerById`, `PipSwMixing`, `PipSwEffectStep`, `PipHwAlphaAndMixing`, `PipHwEffectStep` +2 | `PipUniLayerRenderer`, `PipDrawObjects` |
| `8015a3e8` | `PipDrawObjects` | 440 | Dati: `sPipLayers`, `gtxPipCaptureEffectEvents` | `PipGetLayerId`, `PipModeGetActiveState`, `_tx_mutex_get`, `_tx_event_flags_get`, `PipModeActivate` +4 | `BrowseIndexDoPip`, `BrowseMenuDoPip`, `BrowseImageRedraw`, `BrowseImageDoPip`, `StillPreviewLDCMain` +1 |
| `8015a5a0` | `PipModeThreadControl` | 332 | Testi: `PIP control thread is not supported in this mode…`, `PlaybackPIP`, `MenuPIP` +1. Dati: `byPipThreadControl`, `ptxCurrPipModeThread`, `gsPipLocalCntx` | `OsSysHaltEx`, `_tx_thread_resume_api`, `OsThreadCreateEx` | `BrowseIndexActivatePip`, `BrowseMenuActivatePip`, `BrowseImageActivatePip` |
| `8015a6ec` | `PipLayerSetHwMixing` | 160 |  | `PipGetLayerById`, `PipIncrementHwMixedLayers` | `AppPipSetAttrib` |
| `8015a78c` | `PipLayerSetMixFrameTime` | 56 |  | `PipGetLayerById` | `AppPipSetAttrib` |
| `8015a7c4` | `PipSetSwCopyMode` | 16 | Dati: `uiSwPipCopyMode` | — | `AppPipSetAttrib` |
| `8015a7d4` | `PipGetSwCopyMode` | 12 | Restituisce `uiSwPipCopyMode` | — | `PipSwMixing`, `BrowseIndexDoPip`, `BrowseMenuDoPip`, `BrowseImageRedraw`, `BrowseImageDoPip` |
| `8015a7e0` | `PipUtilityLayerRender` | 340 |  | `memset`, `PipSwMixing` | `AppPipUtilityLayerRender` |
| `8015a934` | `PipUtilityEffectCreateAndRender` | 328 |  | `PipLayerCreate`, `PipGetLayerById`, `PoolFreeEx`, `PipLayerSetTransparent`, `PipLayerSetStep` +3 | `AppPipUtilityEffectCreateAndRender` |
| `8015aa7c` | `PipUtilityEffectStepAndRender` | 188 |  | `PipGetLayerById`, `PipLayerSetTransparent`, `PipLayerSetStep`, `PipLayerSetTransparentThreshold`, `PipSwEffectStep` +1 | `AppPipUtilityEffectStepAndRender` |
| `8015ab38` | `PipReusePreviousBuffer` | 144 |  | `PipGetLayerId`, `PipModeGetActiveState`, `PipGetLayerById` | `BrowseImageDoPip` |
| `8015abc8` | `PipGetLayerByDc` | 108 |  | `PipGetLayerById` | `PipLayerSetAlphaBuffer` |
| `8015ac34` | `PipLayerCreateAlphaChannel` | 156 |  | `PipGetLayerById`, `PoolAllocEx`, `memset` | `PipLayerEnableAlphaChannel` |
| `8015acd0` | `PipLayerSetAlphaBuffer` | 424 |  | `PipGetLayerByDc` | `AppGrDrawAlpha` |
| `8015ae78` | `PipLayerEnableAlphaChannel` | 332 | Testi: `IMix unsupported!!`. Dati: `gsPipLocalCntx` | `PipGetLayerById`, `PipLayerDestroyAlphaChannel`, `memset`, `PipLayerCreateAlphaChannel`, `OsSysHaltEx` | `AppPipSetAttrib` |

## Tra Os/Effect/PipData.c e Os/Dcf/Utils.c

1 funzioni, da `8015afc4` a `8015afc4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8015afc4` | `PipLayerClearSavedDisplayContext` | 36 | Dati: `hdcAppGrSave` | — | `GdiDeleteDisplayContext` |

## Ip/CA\_Calibration/CA\_apifunc.cc

1 funzioni, da `80253e40` a `80253e40`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80253e40` | `CaFitModel` | 252 | Dati: `hGlobalPool` | `PoolAllocEx`, `CA_fit_model(CA_ANALYSIS*, int, int, in…`, `PoolFreeEx` | `StillImageTuneFitCAModel` |

## Tra Ip/CA\_Calibration/CA\_apifunc.cc e Ip/CA\_Calibration/CA\_memory.cc

26 funzioni, da `80253f3c` a `80257914`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80253f3c` | `CaCreateImagetuneBlock` | 8 | Breve; unica chiamata a `CA_create_imagetune_block(unsigned char*, unsigned char*)` | `CA_create_imagetune_block(unsigned char…` | `StillImageTuneFitCAModel` |
| `80253f44` | `CA_analyze_distortion_threadfunc(unsigned long)` | 1804 |  | `__floatsidf`, `__muldf3`, `floor`, `__fixdfsi`, `CA_extract_image_fixed(CA_INPUT_IMAGE*,…` +7 | `CA_analyze_distortion(CA_INPUT_IMAGE*, …` |
| `80254650` | `CA_analyze_distortion(CA_INPUT_IMAGE*, int*, int*, int, CA_ANALYSIS*, int, void (*)(int, int))` | 328 | Testi: `K = %d` | `Printf_B`, `CA_alloc2d_fixed(int, int)`, `CA_alloc2d_double(int, int)`, `CA_analyze_distortion_threadfunc(unsign…`, `CA_free2d_fixed(unsigned long**, int)` +1 | `CaAnalyzeDistortion` |
| `80254798` | `CA_normxcorr2_fixed(unsigned long**, unsigned long**, int, int, int, int, int, int, int, int, int, int, double` | 2844 |  | `CA_point_normxcorr2_fixed(unsigned long…` | `CA_analyze_distortion_threadfunc(unsign…` |
| `802552b4` | `CA_ImageReader::GetNextLine()` | 212 |  | `CA_TestAndSet(int*, int)` | `CA_ImageReader::Read(int, int, int, int)` |
| `80255388` | `CA_ImageReader::CA_ImageReader(CA_INPUT_IMAGE*)` | 32 | Dati: `_ZTV14CA_ImageReader` | — | `CA_extract_image_fixed(CA_INPUT_IMAGE*,…`, `CA_extract_image_all_channels_fixed(CA_…` |
| `802553a8` | `CA_ImageReader::CA_ImageReader(CA_INPUT_IMAGE*)` | 32 | Dati: `_ZTV14CA_ImageReader` | — | — |
| `802553c8` | `CA_ImageReader::Read(int, int, int, int)` | 568 | Chiama tramite puntatore | `CA_ImageReader::GetNextLine()` | `CA_extract_image_fixed(CA_INPUT_IMAGE*,…`, `CA_extract_image_all_channels_fixed(CA_…` |
| `80255600` | `CA_least_squares_poly(double (*) [4], double*, int, double*)` | 408 |  | `__muldf3`, `__adddf3`, `CA_lin_eq_sol_poly(double (*) [4], doub…` | `CA_calc_coeff(double (*) [2], double (*…` |
| `80255798` | `CA_least_squares_9_6(double (*) [6], double*, double*)` | 388 |  | `__muldf3`, `__adddf3`, `CA_lin_eq_sol_6(double (*) [6], double*)` | `CA_findpeak(double**, int, int, int, in…` |
| `8025591c` | `CA_AtomicInit()` | 8 | Vuota: non fa nulla | — | — |
| `80255924` | `CA_AtomicRelease()` | 8 | Vuota: non fa nulla | — | — |
| `8025592c` | `CA_TestAndSet(int*, int)` | 12 |  | — | `CA_ImageReader::GetNextLine()` |
| `80255938` | `CA_AcquireLock()` | 8 | Vuota: non fa nulla | — | `CA_progress_step(CA_PROGRESS_DATA*)` |
| `80255940` | `CA_ReleaseLock()` | 8 | Vuota: non fa nulla | — | `CA_progress_step(CA_PROGRESS_DATA*)` |
| `80255948` | `CA_elliptic_coeff_err(double (*) [2], double (*) [2], int, double, double, double, double, double, double*, do` | 1036 |  | `__subdf3`, `__muldf3`, `__adddf3`, `sqrt`, `__ltdf2` | `CA_circular_model_opt(double (*) [2], d…`, `fit_model_worker(unsigned long)`, `CA_elliptic_model_opt(double (*) [2], d…` |
| `80255d54` | `CA_calc_coeff(double (*) [2], double (*) [2], int, double, double, double, double, double, double*, double (*)` | 820 |  | `__subdf3`, `__muldf3`, `__adddf3`, `sqrt`, `CA_least_squares_poly(double (*) [4], d…` | `CA_circular_model_opt(double (*) [2], d…`, `CA_elliptic_model_opt(double (*) [2], d…` |
| `80256088` | `CA_progress_step(CA_PROGRESS_DATA*)` | 104 | Chiama tramite puntatore | `CA_AcquireLock()`, `CA_ReleaseLock()` | `CA_analyze_distortion_threadfunc(unsign…`, `CA_circular_model_opt(double (*) [2], d…`, `CA_elliptic_model_opt(double (*) [2], d…` |
| `802560f0` | `CA_create_imagetune_block(unsigned char*, unsigned char*)` | 1896 |  | `memset`, `__muldf3`, `__adddf3`, `floor`, `__fixdfdi` +3 | `CaCreateImagetuneBlock` |
| `80256858` | `CA_circular_model_opt(double (*) [2], double (*) [2], int, int, int, int*, int*, double*, double**, double*, C` | 888 |  | `__floatsidf`, `__divdf3`, `__adddf3`, `floor`, `__fixdfsi` +7 | `fit_model_worker(unsigned long)` |
| `80256bd0` | `CA_ExtractChannel_R_Fixed::Pixel(int, int, int)` | 588 |  | — | in tabella: `_ZTV25CA_ExtractChannel_R_Fixed` |
| `80256e1c` | `CA_ExtractChannel_G_Fixed::Pixel(int, int, int)` | 520 |  | — | in tabella: `_ZTV25CA_ExtractChannel_G_Fixed` |
| `80257024` | `CA_ExtractChannel_B_Fixed::Pixel(int, int, int)` | 588 |  | — | in tabella: `_ZTV25CA_ExtractChannel_B_Fixed` |
| `80257270` | `CA_ExtractImage_Fixed::Pixel(int, int, int)` | 1348 |  | — | in tabella: `_ZTV21CA_ExtractImage_Fixed` |
| `802577b4` | `CA_extract_image_fixed(CA_INPUT_IMAGE*, _CA_CHANNEL, unsigned long**, int, int, int, int)` | 352 | Dati: `_ZTV25CA_ExtractChannel_R_Fixed`, `_ZTV25CA_ExtractChannel_G_Fixed`, `_ZTV25CA_ExtractChannel_B_Fixed` | `CA_ImageReader::CA_ImageReader(CA_INPUT…`, `CA_ImageReader::Read(int, int, int, int)` | `CA_analyze_distortion_threadfunc(unsign…` |
| `80257914` | `CA_extract_image_all_channels_fixed(CA_INPUT_IMAGE*, unsigned long**, unsigned long**, unsigned long**, int, i` | 132 | Dati: `_ZTV21CA_ExtractImage_Fixed` | `CA_ImageReader::CA_ImageReader(CA_INPUT…`, `CA_ImageReader::Read(int, int, int, int)` | `CA_analyze_distortion_threadfunc(unsign…` |

## Ip/CA\_Calibration/CA\_memory.cc

4 funzioni, da `80257998` a `80257bac`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80257998` | `CA_alloc2d_double(int, int)` | 196 | Dati: `hGlobalPool` | `PoolAllocEx` | `CA_analyze_distortion(CA_INPUT_IMAGE*, …`, `PrepareBuffers(FITMODEL_FUNC_PARAMS*, C…` |
| `80257a5c` | `CA_free2d_double(double**, int)` | 140 |  | `PoolFreeEx` | `CA_analyze_distortion(CA_INPUT_IMAGE*, …`, `FreeBuffers(FITMODEL_FUNC_PARAMS*)` |
| `80257ae8` | `CA_alloc2d_fixed(int, int)` | 196 | Dati: `hGlobalPool` | `PoolAllocEx` | `CA_analyze_distortion(CA_INPUT_IMAGE*, …` |
| `80257bac` | `CA_free2d_fixed(unsigned long**, int)` | 140 |  | `PoolFreeEx` | `CA_analyze_distortion(CA_INPUT_IMAGE*, …` |

## Tra Ip/CA\_Calibration/CA\_memory.cc e Ip/CA\_Calibration/CA\_fit\_model.cc

1 funzioni, da `80257c38` a `80257c38`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80257c38` | `CA_point_normxcorr2_fixed(unsigned long**, unsigned long**, int, int, int, int, int, int, double*, int, long l` | 928 |  | `__floatdidf`, `__divdi3`, `__subdf3`, `__muldf3`, `__gtdf2` +2 | `CA_normxcorr2_fixed(unsigned long**, un…` |

## Ip/CA\_Calibration/CA\_fit\_model.cc

2 funzioni, da `80257fd8` a `80258144`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80257fd8` | `PrepareBuffers(FITMODEL_FUNC_PARAMS*, CA_ANALYSIS*, _CA_CHANNEL, CA_MODEL*)` | 364 | Dati: `hGlobalPool` | `CA_alloc2d_double(int, int)`, `PoolAllocEx` | `CA_fit_model(CA_ANALYSIS*, int, int, in…` |
| `80258144` | `FreeBuffers(FITMODEL_FUNC_PARAMS*)` | 112 |  | `CA_free2d_double(double**, int)`, `PoolFreeEx` | `CA_fit_model(CA_ANALYSIS*, int, int, in…` |

## Tra Ip/CA\_Calibration/CA\_fit\_model.cc e Ip/CA\_Calibration/CA\_lin\_eq\_sol.cc

2 funzioni, da `802581b4` a `8025847c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802581b4` | `fit_model_worker(unsigned long)` | 712 |  | `CA_elliptic_coeff_err(double (*) [2], d…`, `__floatsidf`, `__divdf3`, `sqrt`, `CA_circular_model_opt(double (*) [2], d…` +2 | `CA_fit_model(CA_ANALYSIS*, int, int, in…` |
| `8025847c` | `CA_fit_model(CA_ANALYSIS*, int, int, int, CA_MODEL*, CA_MODEL*, void (*)(int, int))` | 732 | Testi: `FitModel: No centers found in analysis, cannot p…` | `__floatsidf`, `__divdf3`, `__adddf3`, `floor`, `__fixdfsi` +6 | `CaFitModel` |

## Ip/CA\_Calibration/CA\_lin\_eq\_sol.cc

2 funzioni, da `80258758` a `80258bd0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80258758` | `CA_lin_eq_sol_poly(double (*) [4], double*)` | 1144 | Testi: `No solution found for equation set, icol = %d`, `Failed assertion '%s' at line %d of '%s'.` | `__gedf2`, `__eqdf2`, `__divdf3`, `__muldf3`, `__subdf3` +2 | `CA_least_squares_poly(double (*) [4], d…` |
| `80258bd0` | `CA_lin_eq_sol_6(double (*) [6], double*)` | 1168 | Testi: `No solution found for equation set`, `Failed assertion '%s' at line %d of '%s'.` | `__gedf2`, `__eqdf2`, `__divdf3`, `__muldf3`, `__subdf3` +2 | `CA_least_squares_9_6(double (*) [6], do…` |

## Tra Ip/CA\_Calibration/CA\_lin\_eq\_sol.cc e Os/Avf/avidec.c

4 funzioni, da `80259060` a `80259c44`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80259060` | `CA_LUT_build(int, int, int, int, double, double, double, double*, double*, double*)` | 1564 |  | `__floatsidf`, `__muldf3`, `__adddf3`, `__gtdf2`, `__divdf3` +1 | `fit_model_worker(unsigned long)` |
| `8025967c` | `CA_vector_copy(double*, double*, int)` | 48 |  | — | `CA_circular_model_opt(double (*) [2], d…`, `CA_elliptic_model_opt(double (*) [2], d…` |
| `802596ac` | `CA_elliptic_model_opt(double (*) [2], double (*) [2], int, int, int, int, int, double*, double*, double*, doub` | 1432 |  | `__gtdf2`, `__ledf2`, `cos`, `__muldf3`, `sin` +8 | `fit_model_worker(unsigned long)` |
| `80259c44` | `CA_matrix_copy(double**, double**, int, int)` | 88 |  | — | `CA_circular_model_opt(double (*) [2], d…`, `CA_elliptic_model_opt(double (*) [2], d…` |
