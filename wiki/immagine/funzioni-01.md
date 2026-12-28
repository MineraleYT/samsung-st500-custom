# Pipeline immagine: funzioni, parte 1 di 2

[Inizio](../README.md) · [Pipeline immagine](README.md) · [successiva](funzioni-02.md)

## Ip/ImgProcess.c

5 funzioni, da `800e6240` a `800e732c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800e6240` | `CaptureInsertProgressiveField` | 1040 | Testi: `[ERR]: %s(%d): Assert Failed`, `[ERR]: %s(%d): Swap Error: not enough da…` | `memset`, `SensorGetFields`, `DmaFastCopyGetDataSize`, `DmaAllocateTransactionBuffer`, `Printf_B` +3 | `CaptureOnFileCreate` |
| `800e6650` | `CaptureSwapBufferEx` | 3148 | Testi: `[SwapBuffer] - start`, `[SwapBuffer] - end`, `Reordering failure at %d:%d:%d:%d` +2. Dati: `ulParamZLightLTable` | `memset`, `TimingMarkF`, `SensorGetFields`, `DmaFastCopyGetDataSize`, `PoolAllocEx` +7 | `CaptureInterlaceBuffer`, `CaptureSwapBuffer`, `StillCalibrationMain`, `CaptureOnFileCreate` |
| `800e729c` | `CaptureInterlaceBuffer` | 72 |  | `CaptureSwapBufferEx` | — |
| `800e72e4` | `CaptureSwapBuffer` | 72 |  | `CaptureSwapBufferEx` | — |
| `800e732c` | `CaptureInsertField` | 912 | Testi: `[CaptureInsertField] - start`, `[ERR]: %s(%d): Assert Failed`, `[ERR]: %s(%d): invalid chunk size uiChun…` +3 | `memset`, `TimingMarkF`, `SensorGetFields`, `Printf_B`, `DmaFastCopyGetDataSize` +4 | `StillCaptureRawFromSensorEx` |

## Tra Ip/ImgProcess.c e Ip/ApsJpegUserData.c

1 funzioni, da `800e76bc` a `800e76bc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800e76bc` | `CaptureEstimateSwapTime` | 108 |  | — | — |

## Ip/ApsJpegUserData.c

5 funzioni, da `800e7728` a `800e7a4c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800e7728` | `JpegUserDataAddContainer` | 208 |  | `PoolAllocEx`, `memcpy`, `JpegSetUserData` | `GetDescByType` |
| `800e77f8` | `GetDescByType` | 424 | Testi: `COACH` | `memset`, `JpegGetUserData`, `JpegFindMarker`, `JpegGetBuffer`, `strcmp` +1 | `JpegUserDataTypeGet`, `JpegUserDataQueryType` |
| `800e79a0` | `JpegUserDataTypeGet` | 100 |  | `GetDescByType`, `memcpy` | — |
| `800e7a04` | `JpegUserDataQueryType` | 72 |  | `GetDescByType` | — |
| `800e7a4c` | `JpegUserDataRelease` | 112 |  | `JpegGetUserData`, `JpegSetUserData`, `PoolFreeEx` | `JpegUserDataSubmit` |

## Tra Ip/ApsJpegUserData.c e Ip/Drc.c

6 funzioni, da `800e7abc` a `800e81dc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800e7abc` | `JpegUserDataSubmit` | 232 | Testi: `COACH` | `JpegGetUserData`, `JpegAddMarker`, `JpegAppendMarker`, `JpegUserDataRelease` | `ApsJpegCreateMarkers` |
| `800e7ba4` | `DrcFindScaleFIX` | 1120 |  | — | `DrcProcessImageOld`, `DrcProcessImage` |
| `800e8004` | `DrcSetCodeRecreationCallback` | 12 | Imposta `fnGetOriginalJpegCode` | — | — |
| `800e8010` | `DrcSetEnableZLightCallback` | 12 | Imposta `fnEnableDrcProcessing` | — | `EditImageDrc` |
| `800e801c` | `DrcLumaCorrection` | 448 |  | `PathCreate`, `PathSetImageProcConf`, `PathImageProcessingCreate`, `PathSetImageProcessing`, `PathSubmit` +3 | `DrcProcessImageOld`, `DrcPreIntensityImage`, `DrcProcessImage` |
| `800e81dc` | `DrcLowPassFilter` | 476 |  | `PathCreate`, `PathSetImageProcConf`, `PathImageProcessingCreate`, `PathSetImageProcessing`, `PathSubmit` +3 | `DrcProcessImageOld`, `DrcPreFullProcess`, `DrcProcessImage` |

## Ip/Drc.c

13 funzioni, da `800e83b8` a `800e9f20`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800e83b8` | `DrcScaleImage` | 784 |  | `PathCreate`, `PathSetThreshold`, `PathSubmit`, `PathGetSubImagesNum`, `PoolAllocEx` +6 | `DrcPreFullProcess`, `DrcProcessImage` |
| `800e86c8` | `DrcScaleImageOld` | 444 |  | `PathCreate`, `PathSetThreshold`, `PathSubmit`, `PathGo`, `PathWait` +1 | `DrcProcessImageOld` |
| `800e8884` | `DrcFormatConvert` | 644 |  | `PathCreate`, `PathSetImageProcConf`, `PathImageProcessingCreate`, `PathSetImageProcessing`, `PathSubmit` +3 | `DrcProcessImageOld`, `DrcPreIntensityImage`, `DrcPreFullProcess`, `DrcProcessImage` |
| `800e8b08` | `DrcImageGain` | 244 | Dati: `psGainTable` | — | `DrcProcessImageOld` |
| `800e8bfc` | `DrcGainCorrection` | 148 | Dati: `psGainTable` | — | `DrcProcessImageOld` |
| `800e8c90` | `DrcImageCorrection` | 516 | Dati: `psGainTable` | — | — |
| `800e8e94` | `DrcImageCorrectionOld` | 368 | Dati: `psGainTable` | — | `DrcProcessImageOld` |
| `800e9004` | `DrcImageCorrectionNew` | 572 | Dati: `psGainTable` | — | `DrcProcessImage` |
| `800e9240` | `DrcImageCorrectionBetaByPass` | 412 | Dati: `psGainTable`, `sAlfaLUT` | — | `DrcProcessImage` |
| `800e93dc` | `DrcIntensityImage` | 228 |  | — | `DrcProcessImage` |
| `800e94c0` | `DrcIntensityImageOld` | 136 |  | — | `DrcProcessImageOld` |
| `800e9548` | `DrcProcessImageOld` | 2520 | Testi: `[Drc] - Start`, `Unsupported size`, `[FormatConvert] - End` +18. Dati: `sDrcGainTable`, `psGainTable`, `ulLumaCorrection` +5 | `TimingMark`, `DrcFindScaleFIX`, `Printf_B`, `PoolReallocEx`, `PoolAllocEx` +12 | — |
| `800e9f20` | `DrcAssessMemory` | 532 | Dati: `fnGetOriginalJpegCode` | `ApsCmpGetCaps`, `PoolAllocEx`, `PoolFreeEx` | `DrcProcessImage` |

## Tra Ip/Drc.c e Ip/LrmeFilter.c

4 funzioni, da `800ea134` a `800ea68c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800ea134` | `DrcPreIntensityImage` | 112 | Dati: `ulLumaCorrection` | `DrcLumaCorrection`, `DrcFormatConvert` | `DrcProcessImage` |
| `800ea1a4` | `DrcPreFullProcess` | 972 | Dati: `uiRedecodedYuvSpareLines.2`, `uiRedecodedLines.3`, `uiRedecodedStart.4` +4 | `DrcScaleImage`, `CPU_FlushDCacheRegion`, `DrcFormatConvert`, `PathJpegSetImageBuffer`, `PathSetJpegFlags` +5 | `DrcProcessImage` |
| `800ea570` | `_drc_alignInput` | 284 |  | `memcpy` | `DrcProcessImage` |
| `800ea68c` | `DrcProcessImage` | 9204 | Testi: `[Drc] - Start`, `[MEMORY-TEST] - Start`, `DRC cannot be run on image - not enough memory..…` +22. Dati: `sHRGainTable`, `sPrevRecreatedYuvBuffer.1`, `psGainTable` +8 | `memset`, `PoolAllocEx`, `_tx_counter_get`, `TimingMark`, `DrcFindScaleFIX` +33 | `EditImageDrc`, `StillCaptureImageTuneDrc` |

## Ip/LrmeFilter.c

1 funzioni, da `800eca80` a `800eca80`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800eca80` | `Filter` | 2244 | Chiama tramite puntatore | `memset`, `FilterIsActive`, `PinReceive`, `PoolAllocEx`, `MediaSampleInit` +14 | via puntatore: `CreateLrmeFilter` |

## Tra Ip/LrmeFilter.c e Ip/Ldc.c

3 funzioni, da `800ed344` a `800ed438`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800ed344` | `CreateLrmeFilter` | 200 | Testi: `Out` | `FilterCreate`, `PinCreate`, `AvGetCodecGetContextDefaultsFn` | `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateTranscoderGraph` |
| `800ed40c` | `IfSetThreshold` | 44 |  | — | — |
| `800ed438` | `IfSetIBIorPBISequenceEnable` | 8 |  | — | `DirectMovieApiRecorderEnableIBIorPBISeq…`, `DirectMovieApiTranscoderEnableIBIorPBIS…` |

## Ip/Ldc.c

1 funzioni, da `800ed440` a `800ed440`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800ed440` | `LdcProcessImage` | 936 |  | `memset`, `PoolAllocEx`, `memcpy`, `PathGetLdcGeometry`, `PathCreate` +7 | `EditImageLdc`, `DirectImageProcessing` |

## Tra Ip/Ldc.c e Ip/Cmp.c

1 funzioni, da `800ed7e8` a `800ed7e8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800ed7e8` | `ApsCmpRecalcDqt` | 236 | Dati: `byQtC`, `byQtY`, `bUseCustomBaseDqts` +2 | — | `DrcProcessImage`, `ApsCmpAllocDqt`, `ApsCmpGetEstimatedCodeVolume`, `VideoWriterMain`, `StillEncoderMain` +2 |

## Ip/Cmp.c

11 funzioni, da `800ed8d4` a `800ee3bc`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800ed8d4` | `ApsCmpAllocDqt` | 140 |  | `PoolAllocEx`, `ApsCmpRecalcDqt` | `DrcProcessImage`, `ApsCmpGetCodeSizeBySf`, `ApsCmpGetEstimatedCodeVolume`, `DirectDecompressEx`, `StillEncoderMain` +3 |
| `800ed960` | `ApsCmpGetDqt` | 12 |  | — | `DrcProcessImage`, `ApsCmpGetCodeSizeBySf`, `StillImageCompressStripStart`, `StillCreateFile`, `ApsJpegCreateCodeGo` |
| `800ed96c` | `ApsCmpGetPureDqt` | 188 |  | — | `VideoWriterMain` |
| `800eda28` | `ApsCmpGetCaps` | 136 | Dati: `sCmpFormat` | — | `DrcAssessMemory`, `DrcProcessImage`, `ApsCmpGetScaleFactor` |
| `800edab0` | `ApsCmpGetCodeSizeByCr` | 220 | Dati: `sCmpFormat` | — | `ApsCmpGetScaleFactorByLastResult`, `ApsCmpGetScaleFactor`, `EditImageSave`, `EditImageSaveThm`, `StillEncoderMain` +4 |
| `800edb8c` | `ApsCmpGetBrcSf` | 356 |  | `Log2`, `Pow2` | `ApsCmpGetScaleFactorByLastResult`, `ApsCmpGetScaleFactor`, `ApsCmpGetScaleFactorByThisResult`, `StillEncoderMain` |
| `800edcf0` | `ApsCmpGetScaleFactorByLastResult` | 84 |  | `ApsCmpGetCodeSizeByCr`, `ApsCmpGetBrcSf` | `StillCreateFile` |
| `800edd44` | `ApsCmpGetCodeSizeBySf` | 372 |  | `memset`, `ApsCmpGetDqt`, `PathCreate`, `PathSubmit`, `PathGo` +5 | `ApsCmpGetEstimatedCodeVolume`, `EditImageSave`, `EditImageSaveThm`, `ApsSnapshotImageCompress`, `StillCaptureImageTuneJpegEnc` |
| `800edeb8` | `ApsCmpGetEstimatedCodeVolume` | 872 |  | `PoolCallocEx`, `PathGetValidData`, `ApsCmpGetCodeSizeBySf`, `ApsCmpRecalcDqt`, `__udivdi3` +2 | `ApsCmpGetScaleFactor`, `StillCaptureImageProcess` |
| `800ee220` | `ApsCmpGetScaleFactor` | 412 |  | `ApsCmpGetEstimatedCodeVolume`, `ApsCmpGetCodeSizeByCr`, `ApsCmpGetBrcSf`, `ApsCmpGetCaps` | `DrcProcessImage`, `EditImageSave`, `EditImageSaveThm`, `DirectCompress`, `DirectCreateMovieFrame` +9 |
| `800ee3bc` | `ApsCmpChangeBaseDqts` | 472 | Dati: `pbyCustomQtY`, `bUseCustomBaseDqts`, `pbyCustomQtC` | `PoolAllocEx`, `PoolFreeEx` | `StillSetCustomQTs` |

## Tra Ip/Cmp.c e Ip/Lsc.c

20 funzioni, da `800ee594` a `800f18bc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800ee594` | `ApsCmpGetScaleFactorByThisResult` | 124 | Testi: `CR: %d, SF: %d`. Dati: `_libc_data` | `ApsCmpGetBrcSf`, `fprintf` | `StillCreateFile` |
| `800ee610` | `SensorSetLs` | 8 | Restituisce sempre 1 | — | — |
| `800ee618` | `SensorLsConf` | 8 | Restituisce sempre 1 | — | `SensorIppUpdateSubmit`, `SensorSetLsMode`, `SensorInit` |
| `800ee620` | `SensorGetLsConf` | 12 | Restituisce `byLsModeShadow` | — | `StillImgProcessUpdate`, `StillCaptureFrame` |
| `800ee62c` | `SensorSetLscParameters` | 8 | Vuota: non fa nulla | — | `SensorIppUpdateSubmit`, `SensorLoadLsc` |
| `800ee634` | `LscSetFieldParameters` | 8 | Vuota: non fa nulla | — | `IsrEndOfFrame`, `SensorSetMode`, `SensorSetLscFieldParameters`, `IsrSetLsc` |
| `800ee63c` | `LscSetParameters` | 3416 | Dati: `byLsModeShadow` | `memcmp`, `_tx_thread_interrupt_control`, `__floatsisf`, `__mulsf3`, `__addsf3` +7 | — |
| `800ef394` | `WriteLscRes` | 112 | Testi: `C:\LSCLUT`, `SCLUT`, `%c.BIN` | `sprintf`, `AppResourceWrite` | `LscCalib` |
| `800ef404` | `LscCalibFindMaxP` | 1848 |  | `__eqsf2`, `__fixunsdfsi`, `__extendsfdf2`, `__floatsidf`, `__muldf3` +2 | `LscCalibFindFuncAttrib`, `CreateLscRes`, `LscCalib` |
| `800efb3c` | `LSC_function` | 424 |  | `__floatsidf`, `__muldf3`, `__adddf3`, `__fixunsdfsi` | `CreateLscLut`, `LscCalibFindFuncAttrib`, `LscCalibError` |
| `800efce4` | `CreateLscLut` | 400 |  | `LSC_function` | `CreateLscRes` |
| `800efe74` | `LscCalibAvg` | 1140 |  | `PoolAllocEx`, `PoolFreeEx` | `LscCalib` |
| `800f02e8` | `LscCalibMassFunc` | 52 |  | — | `LscCalibFindCenter` |
| `800f031c` | `LscCalibFindCenter` | 420 |  | `LscCalibMassFunc` | `LscCalib` |
| `800f04c0` | `LcsCalibComp` | 508 |  | `__floatsisf`, `__divsf3`, `__ltsf2`, `__addsf3` | `LscCalib` |
| `800f06bc` | `LscCalibRect2Pt` | 44 |  | — | `LscCalibFindFuncAttrib`, `LscCalibError`, `LscCalib` |
| `800f06e8` | `LscCalibSolve` | 2992 |  | `__floatsidf`, `__extendsfdf2`, `__muldf3`, `__adddf3`, `__ltdf2` +2 | `LscCalibFindFuncAttrib` |
| `800f1298` | `LscCalibFindFuncAttrib` | 1140 | Dati: `bLscCalib4Corners`, `uiLscCalibStrength` | `LscCalibRect2Pt`, `LscCalibFindMaxP`, `LscCalibSolve`, `__truncdfsf2`, `__addsf3` +6 | `LscCalibFindCoeffs` |
| `800f170c` | `LscCalibError` | 432 |  | `LscCalibRect2Pt`, `LSC_function`, `__mulsf3`, `__fixsfsi` | `LscCalibErrorSum` |
| `800f18bc` | `LscCalibErrorSum` | 104 |  | `LscCalibError` | — |

## Ip/Lsc.c

11 funzioni, da `800f1924` a `800f32b0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800f1924` | `LscCalibFindCoeffs` | 344 | Testi: `Could not find monotonic increasing polynom` | `LscCalibFindFuncAttrib`, `OsSysHaltEx` | `LscCalib` |
| `800f1a7c` | `LscCalibFindShape` | 2684 |  | `__floatsidf`, `__muldf3`, `__fixdfsi`, `__adddf3`, `__subdf3` +3 | `LscCalib` |
| `800f24f8` | `LscScaleBase` | 92 |  | — | `LscScaleLut` |
| `800f2554` | `LscCalcSlope` | 176 |  | — | `LscScaleLut` |
| `800f2604` | `LscScaleLut` | 88 |  | `LscScaleBase`, `LscCalcSlope` | `StillOnSetLSCFilter`, `AppAdjustLscLut` |
| `800f265c` | `LscGetParamSize` | 8 | Restituisce sempre 812 | — | `LscConvertLut`, `SensorIppUpdateRequest`, `AppLoadLscLut` |
| `800f2664` | `SensorSetData` | 100 |  | `DcuConfig0` | `SensorCloseCustom`, `IsrStartOfFrame`, `SensorInit` |
| `800f26c8` | `LscConvertLut` | 384 |  | `LscGetParamSize`, `PoolAllocEx`, `PoolFreeEx` | `StillOnSetLSCFilter`, `AppConvertLscLut` |
| `800f2848` | `CreatePiecewiseLscLut` | 1436 | Dati: `ulParamZLightLTable` | `__floatsidf`, `pow`, `__truncdfsf2`, `__floatsisf`, `__mulsf3` +6 | `CreateLscRes` |
| `800f2de4` | `CreateLscRes` | 1228 | Testi: `LSC: lsb difference:`. Dati: `uiLscSensorHorizontalFieldNumber`, `uiLscCurveFitMethod` | `LscCalibFindMaxP`, `Log2`, `OsSysHaltEx`, `SensorGetCaps`, `__floatsisf` +5 | `LscCalib` |
| `800f32b0` | `LscCalib` | 1440 | Testi: `LSC: Sensor Horizontal Field Number = 0!!!`. Dati: `uiLscSensorHorizontalFieldNumber`, `uiLscCurveFitMethod` | `memset`, `SensorGetCaps`, `PoolAllocEx`, `LscCalibAvg`, `LscCalibFindCenter` +16 | `StillCalibrationHandler` |

## Tra Ip/Lsc.c e Ip/IpDebug.c

4 funzioni, da `800f3850` a `800f3880`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800f3850` | `AppSetLscStrength` | 16 | Dati: `uiLscCalibStrength` | — | `AppSetParamLong` |
| `800f3860` | `AppSetLsc4Corners` | 16 | Dati: `bLscCalib4Corners` | — | `AppSetParamLong` |
| `800f3870` | `AppSetLscSensorHorizontalFieldNumber` | 16 | Dati: `uiLscSensorHorizontalFieldNumber` | — | `AppSetParamLong` |
| `800f3880` | `AppSetLscCurveFitMethod` | 16 | Dati: `uiLscCurveFitMethod` | — | `AppSetParamLong` |

## Ip/IpDebug.c

1 funzioni, da `800f3890` a `800f3890`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800f3890` | `IpDebugInit` | 68 | Dati: `ppulRegisters` | `PoolCallocEx` | in tabella: `sSectionInit` |

## Tra Ip/IpDebug.c e Ip/Awb.c

6 funzioni, da `800f38d4` a `800f44dc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800f38d4` | `IpDebugGetBlockPtr` | 136 | Testi: `Error: IpDebugGetBlockPtr()`. Dati: `ppulRegisters` | `Printf_B` | `AppSetParamLong`, `IpDebugGetRegister`, `IpDebugSetRegister` |
| `800f395c` | `IpDebugGetRegister` | 60 |  | `IpDebugGetBlockPtr` | `MonitorReadRegisterShadow` |
| `800f3998` | `IpDebugSetRegister` | 96 | Testi: `0x%x` | `IpDebugGetBlockPtr`, `Printf_B` | `MonitorWriteRegisterShadow` |
| `800f39f8` | `AwbUpdateScalers` | 672 | Dati: `ulAwbSumWeight`, `ulAwbGRatio`, `ulAwbSumGr` +12 | — | `AwbProcessFrame` |
| `800f3c98` | `AwbProcessFrame` | 2116 | Dati: `ulAwbSumWeight`, `ulAwbSumGb`, `ulAwbAverageG` +13 | `CPU_FlushDCacheRegion`, `AwbPreviewGetSampleLine`, `AwbCaptureGetSampleLine`, `AwbIsEnabled`, `AwbUpdateScalers` | `AwbCaptureProcess`, `AwbPreviewProcess` |
| `800f44dc` | `AwbCaptureProcess` | 412 | Dati: `sAwb` | `AwbProcessFrame` | `StillHandleQuickPreviewFirstField`, `CaptureOnFileCreate` |

## Ip/Awb.c

1 funzioni, da `800f4678` a `800f4678`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800f4678` | `AwbPrepareCtcTable` | 1036 | Dati: `ulAwbLutSizeGr`, `ulAwbLutSizeGb`, `uwAwbDLut` +3 | `PoolAllocEx`, `PoolFreeEx` | `AwbSetCtcPoints` |

## Tra Ip/Awb.c e Ip/StabilizerC10.c

11 funzioni, da `800f4a84` a `800f5444`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800f4a84` | `AwbSetCtcPoints` | 416 | Testi: `%d:(%d,%d)`, `R(%d,%d) B(%d,%d)`, `ulAwbLutSize(Gr,Gb) = (%d,%d)`. Dati: `sAwb`, `ulAwbMaxGb`, `ulAwbLutSizeGr` +4 | `Printf_B`, `AwbPrepareCtcTable` | `StillOnSetCtcPoints`, `AwbInit` |
| `800f4c24` | `AwbSetGThresh` | 12 | Imposta `uwAwbGThresh` | — | `AppSetParamLong` |
| `800f4c30` | `AwbSetSatThresh` | 12 | Imposta `uwAwbSatThresh` | — | `AppSetParamLong` |
| `800f4c3c` | `StabilizerDrawRect` | 176 |  | — | — |
| `800f4cec` | `MotionLimit` | 32 |  | — | `ApsVideoStabilize`, `Filter`, `IfAdjustWindowOrigin` |
| `800f4d0c` | `GetFilterResult` | 80 |  | — | `ApsVideoStabilize`, `Filter` |
| `800f4d5c` | `HistogramAddElement` | 112 |  | — | `Stabilize`, `StabilizerAnalyzeMotion` |
| `800f4dcc` | `HistogramInit` | 36 |  | — | `Stabilize`, `StabilizerAnalyzeMotion` |
| `800f4df0` | `HistogramFindRegionPeaks` | 1096 |  | — | `Stabilize` |
| `800f5238` | `SortLrmeMeResults` | 524 |  | — | `Stabilize` |
| `800f5444` | `SetRobustness` | 212 |  | — | `Stabilize` |

## Ip/StabilizerC10.c

16 funzioni, da `800f5518` a `800f8fd8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800f5518` | `Stabilize` | 7068 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `( psFineTargetPoint->pbyBufferIn >= psStabTarget…`, `( iMeReferenceStartX >= 0 ) && ( iMeReferenceSta…`. Dati: `lLineBuffer` | `PathLrmeSetAttribute`, `PathSubmit`, `PathGo`, `PathWait`, `HistogramInit` +9 | `StabilizerGetMotion`, `ApsVideoStabilize`, `Filter` |
| `800f70b4` | `StabilizerContextCreate` | 60 |  | `PoolCallocEx` | `StillPreviewDistServMain`, `ApsVideoStabCreate`, `Filter` |
| `800f70f0` | `CreateCoarseFpxPath` | 480 |  | `memset`, `PathLrmeGetGeometry`, `PathCreate`, `PathLrmeSetAttribute` | `StabilizerContextAlloc` |
| `800f72d0` | `CreateCoarseMePath` | 404 |  | `memset`, `PathLrmeGetGeometry`, `PathCreate`, `PathLrmeSetAttribute` | `StabilizerContextAlloc` |
| `800f7464` | `CreateFineIpuPath` | 232 |  | `memset`, `PathCreate` | `StabilizerContextAlloc` |
| `800f754c` | `CreateFineFpxPath` | 300 |  | `memset`, `PathCreate`, `PathLrmeSetAttribute` | `StabilizerContextAlloc` |
| `800f7678` | `CreateFineMePath` | 524 |  | `memset`, `PathCreate`, `PathLrmeSetAttribute` | `StabilizerContextAlloc` |
| `800f7884` | `StabilizerCalculatePoolSize` | 280 |  | — | `StabilizerContextAlloc` |
| `800f799c` | `StabilizerReducedDcWindow` | 120 |  | — | `StabilizerGetActualDcWindow` |
| `800f7a14` | `StabilizerGetActualDcWindow` | 232 |  | `StabilizerReducedDcWindow` | `StabilizerContextAlloc` |
| `800f7afc` | `StabilizerContextAlloc` | 1568 | Testi: `Stabilzier - unsupported input format` | `OsSysHaltEx`, `StabilizerGetActualDcWindow`, `CreateCoarseFpxPath`, `CreateCoarseMePath`, `CreateFineIpuPath` +7 | `StabilizerGetMotion`, `ApsVideoStabilize`, `Filter` |
| `800f811c` | `StabilizerContextFree` | 832 |  | `PoolFreeEx`, `PoolDestroy`, `PathDestroy` | `StillPreviewDistServMain`, `ApsVideoStabDestroy`, `Filter` |
| `800f845c` | `StabilizerDefault` | 52 |  | — | `StabilizerGetMotion`, `ApsVideoStabCreate`, `CreateStabilizerFilter` |
| `800f8490` | `StabilizerSetParams` | 248 |  | `_tx_thread_interrupt_control` | `StabilizerGetMotion` |
| `800f8588` | `StabilizerAnalyzeMotion` | 2640 | Chiama tramite puntatore | `__floatsidf`, `__muldf3`, `__adddf3`, `sqrt`, `__fixunsdfsi` +6 | `StabilizerGetMotion` |
| `800f8fd8` | `StabilizerGetMotion` | 948 | Testi: `DIST requires YUV of VGA size to run!`, `Stab: No memory`, `DIST requires at least %d YUV display buffers to…`. Dati: `lLineBuffer` | `memset`, `OsSysHaltEx`, `StabilizerDefault`, `StabilizerContextAlloc`, `Printf_B` +7 | `StillPreviewDistServMain` |

## Tra Ip/StabilizerC10.c e Ip/BrcFilter.c

2 funzioni, da `800f938c` a `800f93b4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800f938c` | `StabilizerGetDB8BufferSize` | 40 |  | — | `ApsVideoStabilize`, `Filter` |
| `800f93b4` | `IpGetVersion` | 100 | Testi: `Mar 11 2009`, `%s, %s`, `10:48:14` | `sprintf` | `AppGetCoachVersion` |

## Ip/BrcFilter.c

1 funzioni, da `800f9418` a `800f9418`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800f9418` | `Filter` | 2576 | Chiama tramite puntatore | `memset`, `FilterIsActive`, `PinReceive`, `PoolAllocEx`, `MediaSampleInit` +6 | via puntatore: `CreateBrcFilter` |

## Tra Ip/BrcFilter.c e Os/Path/Ldc/LdcTrans.c

5 funzioni, da `800f9e28` a `800f9f70`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800f9e28` | `CreateBrcFilter` | 188 | Testi: `Out` | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateGStabilizerGraph`, `DirectMovieApiCreateTranscoderGraph` |
| `800f9ee4` | `IfSetBrcWindowSize` | 32 |  | — | `DirectMovieApiRecorderSetBrcWindowSize`, `DirectMovieApiGStabilizerSetBrcWindowSi…`, `DirectMovieApiTranscoderSetBrcWindowSize` |
| `800f9f04` | `IfSetBrcTool` | 24 |  | — | `GraphProc`, `GraphProc` |
| `800f9f1c` | `IfSetBrcAllowDuplicate` | 84 | Testi: `Enable`, `%s duplicate-frame tool`, `Disable` | `Printf_B` | `DirectMovieApiRecorderAllowDuplicateFra…`, `DirectMovieApiTranscoderAllowDuplicateF…` |
| `800f9f70` | `IfSetBrcAllowInsert` | 100 | Testi: `%s i-insertion tool`, `Enable`, `Disable` | `Printf_B` | `DirectMovieApiRecorderAllowInsert`, `DirectMovieApiTranscoderAllowInsert` |

## Os/Path/Ldc/LdcTrans.c

4 funzioni, da `80108a7c` a `8010c21c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80108a7c` | `DFStartCalculation` | 616 | Testi: `No such operation type of LDC`, `leared event`, `Translator` +8 | `OsSysHaltEx`, `_tx_thread_create`, `PoolAllocEx` | `Go` |
| `80108ce4` | `LdcDfTranslatorVertical` | 6696 | Testi: `Not Enough memory` | `__divdi3`, `PoolAllocEx`, `CpuPreFetchStart`, `PoolFreeEx`, `CpuPreFetchStop` +3 | `LdcDfTranslatorCaller`, `PathLdcDfTranslate` |
| `8010a70c` | `LdcDfTranslatorCaller` | 6928 | Testi: `[LDCTRANS]Start`, `[LDCTRANS]Done`, `Not Enough memory` | `TimingMark`, `__divdi3`, `PoolAllocEx`, `CpuPreFetchStart`, `PoolFreeEx` +6 | via puntatore: `DFStartCalculation` |
| `8010c21c` | `PathLdcDfTranslate` | 668 |  | `PoolCallocEx`, `PathGetLdcGeometry`, `PoolAllocEx`, `LdcDfTranslatorVertical`, `PoolFreeEx` | `DirectLDCMatrixDecompress` |

## Tra Os/Path/Ldc/LdcTrans.c e Os/Path/ImageProcess.c

4 funzioni, da `8010c4b8` a `8010dfbc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8010c4b8` | `LdcScaleDfCreator` | 680 |  | `_tx_event_flags_set`, `_tx_thread_suspend_api` | via puntatore: `DFStartCalculation` |
| `8010c760` | `ChromaticAberrationCalculation` | 4912 | Testi: `*** CA INPUTS ***`, `uiNormRatio;                = %d`, `lXcOrigin;                  = %d` +49. Dati: `bIpuDebug` | `__divdi3`, `_tx_mutex_get`, `_tx_mutex_put`, `Printf_B` | `ScaleCalculation` |
| `8010da90` | `ChromaticAberrationSubImageCalc` | 1324 | Testi: `lXStartSubImage;          = %d`, `lYStartSubImage;          = %d`, `llCaRinit                 = %lld` +4. Dati: `bIpuDebug` | `__divdi3`, `Printf_B` | `ScaleCalculation` |
| `8010dfbc` | `PathApplyCaStrengthToLut` | 196 |  | — | `ConvertImgProcStructToPathParam` |

## Os/Path/ImageProcess.c

4 funzioni, da `8010e080` a `8010e52c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8010e080` | `PathImageProcessingGetDataSize` | 768 | Testi: `Error in PathImageProcessingGetDataSize(): Filte…`, `[ERR]: %s(%d): Invalid Filter - Filter(%…` | `Printf_B` | `PathImageProcessingCreate`, `AppImageProcessingCreate` |
| `8010e380` | `PathImageProcessingSetDefaults` | 248 |  | — | `PathImageProcessingCreate`, `PathSetImageProcessing` |
| `8010e478` | `PathImageProcessingCreate` | 180 | Dati: `hSmallPathPool` | `PathImageProcessingGetDataSize`, `PathImageProcessingSetDefaults`, `PoolCallocEx` | `DrcLumaCorrection`, `DrcLowPassFilter`, `DrcFormatConvert`, `PathSetImageProcessing`, `Create` +22 |
| `8010e52c` | `PathImageProcessingDestroy` | 52 |  | `PoolFreeEx` | `PathSetImageProcessing`, `Create`, `Destroy`, `Destroy`, `PathCreateDefaultFilters` +4 |

## Tra Os/Path/ImageProcess.c e Os/Path/Convert/ConvertPath.c

19 funzioni, da `8010e560` a `8010ff54`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8010e560` | `PathGetImageProcessing` | 104 |  | — | `IfSetUserPath` |
| `8010e5c8` | `PathSetImageProcessing` | 1240 | Chiama tramite puntatore | `_tx_mutex_get`, `PathImageProcessingCreate`, `memcpy`, `_tx_mutex_put`, `PathImageProcessingDestroy` +2 | `DrcLumaCorrection`, `DrcLowPassFilter`, `DrcFormatConvert`, `Create`, `Copy` +29 |
| `8010eaa0` | `PathImageProcessingEnable` | 144 |  | `CalculateGeometry` | `PathCreateDefaultFilters`, `CreateDcImage`, `StatisticsImageProcessUpdate`, `ImgProcessUpdateHq`, `DirectImageProcessing` +3 |
| `8010eb30` | `PathSetImageProcConf` | 1592 | Chiama tramite puntatore | — | `DrcLumaCorrection`, `DrcLowPassFilter`, `DrcFormatConvert`, `PathFlipFrame`, `ConfigDownScalingPath` +19 |
| `8010f168` | `PathSetLsIps` | 96 |  | `CguUnitSetEnabled` | `WriteLuts` |
| `8010f1c8` | `PathLscIpsCalculateParameters` | 1592 | Testi: `****** IPS LENS SHADING *******`, `lHScale %d`, `lVScale %d` +6 | `_tx_thread_interrupt_control`, `Printf_B`, `__extendsfdf2`, `__floatsisf`, `__mulsf3` +5 | `PathSetLscParameters` |
| `8010f800` | `TranslateBrfWeightC9toC10` | 56 |  | — | `Go` |
| `8010f838` | `PathSetLscParameters` | 160 |  | `CguUnitSetEnabled`, `PathLscIpsCalculateParameters` | `PathCreateLensShadingFromResource` |
| `8010f8d8` | `PathCreateLensShadingFromResource` | 44 | Breve; unica chiamata a `PathSetLscParameters` | `PathSetLscParameters` | — |
| `8010f904` | `PathCreateIpuLensShadingFromResource` | 116 |  | — | `ConvertImgProcStructToPathParam` |
| `8010f978` | `IpuSetFilterModeStatus` | 376 | Chiama tramite puntatore | — | — |
| `8010faf0` | `IpuGetFilterModeStatus` | 48 |  | — | — |
| `8010fb20` | `PathSubmit` | 280 |  | `BlemishPixelsCalculation`, `PathStatisticsSubmit`, `ScaleCalculation` | `DrcLumaCorrection`, `DrcLowPassFilter`, `DrcScaleImage`, `DrcScaleImageOld`, `DrcFormatConvert` +58 |
| `8010fc38` | `Create` | 128 | Dati: `sPathProc`, `g_bPrintReg` | `memset`, `PathImageProcessingCreate`, `PathSetImageProcessing`, `PathImageProcessingDestroy` | via puntatore: `ConvertPathInit` |
| `8010fcb8` | `Destroy` | 124 | Dati: `sPathProc` | `PathImageProcessingDestroy` | via puntatore: `ConvertPathInit` |
| `8010fd34` | `LsWrite64BitRegisterPair` | 52 |  | — | `LensShadingWriteRegisterBlock` |
| `8010fd68` | `LensShadingWriteRegisterBlock` | 364 |  | `LsWrite64BitRegisterPair` | `Go`, `ProgramSubImage` |
| `8010fed4` | `CaWrite35BitRegisterPair` | 128 |  | — | `ChromaticAberrationWriteRegisterBlock` |
| `8010ff54` | `ChromaticAberrationWriteRegisterBlock` | 740 |  | `IpConfigComponent`, `CaWrite35BitRegisterPair` | `Go`, `ProgramSubImage` |

## Os/Path/Convert/ConvertPath.c

1 funzioni, da `80110238` a `80110238`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80110238` | `Go` | 12412 | Testi: `Off`, `GC = %s`, `CM = %s` +19. Dati: `pulRegisterArray`, `bAlwaysUpdate`, `_libc_data` +2 | `_tx_mutex_get`, `CguUnitSetEnabled`, `PowerSendData`, `PathGetGammaLutSize`, `fprintf` +8 | via puntatore: `ConvertPathInit` |

## Tra Os/Path/Convert/ConvertPath.c e Os/Path/Jpeg.c

24 funzioni, da `801132b4` a `8011450c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801132b4` | `Wait` | 64 | Dati: `bUseRegisterArray`, `sPathProc` | — | via puntatore: `ConvertPathInit` |
| `801132f4` | `IsrConvertDone` | 128 | Dati: `hCurrActiveScalePath`, `txPathEvent`, `sPathProc` | `FnScaleDone`, `_tx_event_flags_set`, `_tx_isr_suspend` | `IsrConvertHqDone` |
| `80113374` | `Copy` | 948 | Dati: `sPathProc` | `_tx_mutex_get`, `_tx_mutex_put`, `PathSetImageProcessing` | via puntatore: `ConvertPathInit` |
| `80113728` | `ConvertPathInit` | 168 | Dati: `sPathProc` | `_tx_isr_register`, `_tx_isr_unmask` | `PathInit` |
| `801137d0` | `BlemishPixelsCalculation` | 1116 |  | — | `PathSubmit`, `FnScaleDone` |
| `80113c2c` | `QtConvert` | 156 | Dati: `uwInvZigZag` | — | `PathSetJpeg`, `Create` |
| `80113cc8` | `Create` | 176 |  | — | via puntatore: `DebugModeInit` |
| `80113d78` | `Destroy` | 8 | Restituisce sempre 1 | — | via puntatore: `DebugModeInit` |
| `80113d80` | `Go` | 524 | Testi: `Custom Sensor start` | `memset`, `CguUnitSetEnabled`, `DcuClientOpen`, `DcuClientSet`, `DcuClientSubmit` +9 | via puntatore: `DebugModeInit` |
| `80113f8c` | `Wait` | 56 |  | `CguUnitSetEnabled`, `DcuClientClose` | via puntatore: `DebugModeInit` |
| `80113fc4` | `Copy` | 8 | Restituisce sempre 1 | — | via puntatore: `DebugModeInit` |
| `80113fcc` | `DebugModeInit` | 88 | Dati: `sPathProc` | — | `PathInit` |
| `80114024` | `PathDebugSetSensorParams` | 60 |  | — | — |
| `80114060` | `PathSetJpeg` | 100 |  | `QtConvert` | — |
| `801140c4` | `PathGetCodeSize` | 44 |  | — | `ApsCmpGetCodeSizeBySf`, `PathJpegCondense`, `DirectCompress`, `StillImageCompressStripStart`, `StillCreateFile` +1 |
| `801140f0` | `PathGetActivity` | 56 |  | — | — |
| `80114128` | `PathSetJpegMbcv` | 12 |  | — | `PathJpegCondense`, `StillImageCompressStripStart`, `StillCreateFile` |
| `80114134` | `PathSetJpegFlags` | 160 |  | `PathSetLdcFlags` | `DrcPreFullProcess`, `DrcProcessImage`, `StillImageCompressStripStart`, `StillCreateFile`, `ApsJpegCreateCodeGo` |
| `801141d4` | `PathGetJpegFlags` | 20 |  | — | — |
| `801141e8` | `PathJpegCondense` | 348 |  | `PathSetJpegMbcv`, `PathGo`, `PathWait`, `PathGetCodeSize` | `ApsJpegCreateCodeWait` |
| `80114344` | `PathGetJpegEstimatedTime` | 44 | Breve; unica chiamata a `JpegTimeCalculations` | `JpegTimeCalculations` | `PathSetJpegMinTime` |
| `80114370` | `PathSetJpegMinTime` | 368 | Dati: `gulChipFreq` | `PathGetJpegEstimatedTime` | `StillImageCompressStripStart`, `ApsJpegCreateCodeGo`, `StillCaptureFrame` |
| `801144e0` | `PathJpegSetCodeBuffer` | 44 |  | — | `StillImageCompressStripStart`, `StillCreateFile` |
| `8011450c` | `PathJpegSetImageBuffer` | 108 |  | — | `DrcPreFullProcess`, `DrcProcessImage`, `StillCreateFile` |

## Os/Path/Jpeg.c

1 funzioni, da `80114578` a `80114578`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80114578` | `PathSetHuffmanTables` | 368 |  | `PoolAllocEx`, `memcpy` | `ApsJpegDecode`, `ApsJpegCreateCodeGo` |

## Tra Os/Path/Jpeg.c e Os/Path/ConvertHQ/FlowCalculations.c

47 funzioni, da `801146e8` a `80115cf4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801146e8` | `PathFreezeBlock` | 16 |  | — | `StillImageCompressStripStart` |
| `801146f8` | `PathResetFreeze` | 88 | Dati: `sPathProc` | — | `StillImageCompressStripStart` |
| `80114750` | `PathJpegSetImageHeight` | 16 |  | — | — |
| `80114760` | `PathJpegSetRestartInterval` | 8 |  | — | — |
| `80114768` | `PathGetProcessedSize` | 132 |  | — | `StillCaptureCreateStripBuffer` |
| `801147ec` | `PathResetTimeOut` | 20 |  | — | `StillImageCompressStripStart` |
| `80114800` | `PathTimeOut` | 16 |  | — | `StillImageCompressStripStart` |
| `80114810` | `CylpfEncodeSubRegisters` | 72 |  | — | `CylpfSetChromaSwitches`, `CylpfSetLumaSwitches`, `CylpfSetMainSwitches`, `CylpfSetDefaults`, `SetDrcPass2Switches` |
| `80114858` | `CylpfSetChromaSwitches` | 88 |  | `CylpfEncodeSubRegisters` | `SetDrcPass2Switches`, `CalcRegistersByGeometry`, `CalcC10CylpfRegisters` |
| `801148b0` | `CylpfSetGreyEdgeSwitches` | 128 |  | — | `CalcRegistersByGeometry` |
| `80114930` | `CylpfSetLumaSwitches` | 132 |  | `CylpfEncodeSubRegisters` | `SetDrcPass2Switches`, `CalcRegistersByGeometry`, `CalcC10CylpfRegisters` |
| `801149b4` | `CylpfSetMainSwitches` | 112 |  | `CylpfEncodeSubRegisters` | `CalcRegistersByGeometry` |
| `80114a24` | `CylpfSetThresholdFuncRegs` | 208 |  | — | `CylpfSetThresholdFuncs` |
| `80114af4` | `CylpfSetDefaults` | 236 |  | `CylpfEncodeSubRegisters` | `CalcRegistersByGeometry` |
| `80114be0` | `CylpfSetThresholdFuncs` | 224 |  | `CylpfSetThresholdFuncRegs` | `CalcRegistersByGeometry` |
| `80114cc0` | `CnfEncodeSubRegisters` | 88 |  | — | `CnfSetMainSwitches`, `CnfSetSwitches`, `CnfSetGcsSwitches`, `CnfSetCdcBlendSwitches` |
| `80114d18` | `CnfSetMainSwitches` | 136 |  | `CnfEncodeSubRegisters` | `CalcRegistersByGeometry` |
| `80114da0` | `CnfSetSwitches` | 20 | Breve; unica chiamata a `CnfEncodeSubRegisters` | `CnfEncodeSubRegisters` | `CalcRegistersByGeometry` |
| `80114db4` | `CnfSetGreySwitches` | 12 |  | — | `CalcRegistersByGeometry` |
| `80114dc0` | `CnfSetGcsSwitches` | 324 |  | `CnfEncodeSubRegisters` | `CalcRegistersByGeometry` |
| `80114f04` | `CnfSetCdcBlendSwitches` | 88 |  | `CnfEncodeSubRegisters` | `CnfSetDefaults` |
| `80114f5c` | `CnfSetDefaults` | 232 |  | `CnfSetCdcBlendSwitches` | `CalcRegistersByGeometry` |
| `80115044` | `EeynfEncodeSubRegisters` | 308 |  | — | `EeynfSetYnfLinearBlend`, `EeynfSetCntDC`, `EeynfSetSwitches`, `EeynfSetDefaults`, `EeynfSetYnfSwitches` |
| `80115178` | `EeynfSetYnfLinearBlend` | 180 |  | `EeynfEncodeSubRegisters` | `EeynfSetDefaults`, `CalcRegistersByGeometry` |
| `8011522c` | `EeynfSetMainSwitches` | 48 |  | — | `CalcRegistersByGeometry` |
| `8011525c` | `EeynfSetCntDC` | 64 |  | `EeynfEncodeSubRegisters` | `CalcRegistersByGeometry` |
| `8011529c` | `EeynfSetSwitches` | 8 | Breve; unica chiamata a `EeynfEncodeSubRegisters` | `EeynfEncodeSubRegisters` | `CalcRegistersByGeometry` |
| `801152a4` | `EeynfSetDefaults` | 180 |  | `EeynfSetYnfLinearBlend`, `EeynfEncodeSubRegisters` | `CalcRegistersByGeometry` |
| `80115358` | `EeynfSetYnfSwitches` | 36 |  | `EeynfEncodeSubRegisters` | `CalcRegistersByGeometry` |
| `8011537c` | `EeynfSetEeSwitches` | 16 |  | — | `CalcRegistersByGeometry` |
| `8011538c` | `EeynfSetEeCoefficients` | 68 |  | — | `CalcRegistersByGeometry` |
| `801153d0` | `EeynfSetEeLimits` | 28 |  | — | `CalcRegistersByGeometry` |
| `801153ec` | `EeynfSetZLightNrBlendLut` | 76 |  | — | `CalcRegistersByGeometry` |
| `80115438` | `EeynfSetEeScale` | 156 | Dati: `pbyBlendLut45` | — | `CalcRegistersByGeometry` |
| `801154d4` | `DrcEncodeSubRegisters` | 368 |  | — | `DrcSetMainSwitches`, `DrcSetDefaults`, `DrcSetPass1Regs`, `DrcSetPass2Regs`, `DrcSetPass3PosRegs` +3 |
| `80115644` | `DrcSetMainSwitches` | 32 | Breve; unica chiamata a `DrcEncodeSubRegisters` | `DrcEncodeSubRegisters` | `DrcSetPass2Regs`, `DrcSetFinalPathRegisters` |
| `80115664` | `DrcSetDefaults` | 280 |  | `DrcEncodeSubRegisters` | `CreateDrcFinal`, `ThrInternalGo` |
| `8011577c` | `DrcSetPass1Regs` | 64 |  | `DrcEncodeSubRegisters` | `ThrInternalGo` |
| `801157bc` | `SetDrcPass2Switches` | 120 |  | `CylpfSetLumaSwitches`, `CylpfSetChromaSwitches`, `CylpfEncodeSubRegisters` | `ThrInternalGo` |
| `80115834` | `DrcSetPass2Regs` | 108 |  | `DrcSetMainSwitches`, `DrcEncodeSubRegisters` | `ThrInternalGo` |
| `801158a0` | `DrcSetPass3PosRegs` | 56 |  | `DrcEncodeSubRegisters` | `DrcSetFinalPathRegisters` |
| `801158d8` | `DrcSetPass3NegRegs` | 32 |  | `DrcEncodeSubRegisters` | `DrcSetFinalPathRegisters` |
| `801158f8` | `DrcSetPass3PosBlendingRegs` | 272 |  | `DrcEncodeSubRegisters` | `DrcSetFinalPathRegisters` |
| `80115a08` | `DrcSetPass3NegBlendingRegs` | 272 |  | `DrcEncodeSubRegisters` | `DrcSetFinalPathRegisters` |
| `80115b18` | `DrcSetFinalPathRegisters` | 344 |  | `DrcSetPass3PosRegs`, `DrcSetPass3PosBlendingRegs`, `DrcSetPass3NegRegs`, `DrcSetPass3NegBlendingRegs`, `DrcSetMainSwitches` | `CreateDrcFinal` |
| `80115c70` | `FindZlightGainLimit` | 132 | Testi: `------- uiMax: %d`, `------- uiResult: %d` | `Printf_B` | `CalcRegistersByGeometry` |
| `80115cf4` | `CylpfCheckFilterSize` | 172 |  | — | `CalcRegistersByGeometry`, `CalcC10CylpfRegisters`, `CalculateGeometry` |

## Os/Path/ConvertHQ/FlowCalculations.c

2 funzioni, da `80115da0` a `801171ac`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80115da0` | `CalcRegistersByGeometry` | 5132 | Testi: `Luma filtering strength %d is not supported yet!…`, `System halted: filtering strength is not support…`, `Invalied ZLight Gain limit parameter`. Dati: `pbyBlendLut45`, `pbyBlendLut63`, `pbyBlendLut54` | `CnfSetDefaults`, `CylpfSetDefaults`, `EeynfSetDefaults`, `CylpfCheckFilterSize`, `EeynfSetYnfLinearBlend` +21 | `ThrInternalGo` |
| `801171ac` | `CalcC10CylpfRegisters` | 564 | Testi: `Luma filtering strength %d is not supported yet!…`, `System halted: filtering strength is not support…`, `FILTER SIZE MUST NOT BE GREATER THEN 5` | `CylpfCheckFilterSize`, `Printf_B`, `OsSysHaltEx`, `CylpfSetLumaSwitches`, `CylpfSetChromaSwitches` | — |

## Tra Os/Path/ConvertHQ/FlowCalculations.c e Os/Path/Ldc.c

8 funzioni, da `801173e0` a `80118244`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801173e0` | `LdcPrepareBufferFromBasic` | 392 |  | `memcpy` | `PathSetLdcTimeStampCfg` |
| `80117568` | `LdcPrepareBufferFromAlphaMap` | 212 |  | — | `PathSetLdcTimeStampCfg` |
| `8011763c` | `PathGetLdcGeometry` | 2656 | Testi: `LDC - Not enough memory` | `__divdi3`, `PoolAllocEx`, `PoolFreeEx`, `Printf_B` | `LdcProcessImage`, `PathLdcDfTranslate`, `StillPreviewDistServMain`, `StillPreviewLDCCalc`, `StillStreamSetSensorWindow` +5 |
| `8011809c` | `PathSetLdcDistortionFunction` | 108 |  | `LdcGetPath` | `LdcProcessImage`, `StillPreviewDistServMain`, `StillPreviewLDCMain`, `StillLDCMain`, `StillHandleQuickPreview` +5 |
| `80118108` | `PathSetLdcScale` | 44 | Breve; unica chiamata a `LdcGetPath` | `LdcGetPath` | — |
| `80118134` | `PathSetLdcGAFunction` | 112 |  | `LdcGetPath` | — |
| `801181a4` | `PathSetLdcDigitalZoomWindow` | 160 |  | `LdcGetPath` | `LdcProcessImage`, `StillPreviewDistServMain`, `StillPreviewLDCMain`, `StillLDCMain`, `StillHandleQuickPreview` +5 |
| `80118244` | `PathSetLdcFlags` | 268 |  | `LdcGetPath` | `PathSetJpegFlags` |

## Os/Path/Ldc.c

3 funzioni, da `80118350` a `80118440`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80118350` | `PathSetLdcSubImageHeight` | 140 | Testi: `SubImage height is not a multiple of the format …` | `LdcGetPath`, `OsSysHaltEx` | — |
| `801183dc` | `PathSetLdcTimeStampEnable` | 100 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `NULL != psLdcPath->sTimeStampFormattedBuffer.pby…` | `LdcGetPath`, `__assfail` | `StillImageCompressStripStart` |
| `80118440` | `PathSetLdcTimeStampCfg` | 876 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `0 == (psTimeStamp->uiHeight % 8)`, `0 == (psTimeStamp->uiWidth % 16)` +8. Dati: `lLineBuffer`, `ubAeFlashWindowMask` | `LdcGetPath`, `PoolReallocEx`, `LdcPrepareBufferFromAlphaMap`, `CPU_FlushDCache`, `__assfail` +2 | `StillImageCompressStripStart` |

## Os/Path/Rotate/RotatePath.c

2 funzioni, da `801187ac` a `80118ba4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801187ac` | `Create` | 1016 | Dati: `PtpCheckFileMatch` | `PoolAllocEx` | via puntatore: `RotatePathInit` |
| `80118ba4` | `Destroy` | 48 | Breve; unica chiamata a `PoolFreeEx` | `PoolFreeEx` | via puntatore: `RotatePathInit` |

## Tra Os/Path/Rotate/RotatePath.c e Os/Path/Statistics/StatisticsPath.c

9 funzioni, da `80118bd4` a `8011976c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80118bd4` | `Go` | 132 | Dati: `hIsrPath` | `DcuClientOpen`, `CguUnitSetEnabled` | via puntatore: `RotatePathInit` |
| `80118c58` | `Wait` | 88 |  | `DcuClientStop`, `DcuClientClose`, `CguUnitSetEnabled` | via puntatore: `RotatePathInit` |
| `80118cb0` | `IsrRotateDone` | 420 | Dati: `iSubBlock.0`, `hIsrPath`, `txPathEvent` +1 | `DcuClientSet`, `DcuClientSubmit`, `DcuClientStart`, `_tx_event_flags_set`, `_tx_isr_suspend` | via puntatore: `RotatePathInit` |
| `80118e54` | `Copy` | 8 | Restituisce sempre 1 | — | via puntatore: `RotatePathInit` |
| `80118e5c` | `RotatePathInit` | 168 | Dati: `sPathProc` | `_tx_isr_register`, `_tx_isr_unmask` | `PathInit` |
| `80118f04` | `InitViewModeRegisters` | 1704 |  | `CguUnitSetEnabled` | `PathStatisticsSetOperationMode` |
| `801195ac` | `StatisticsPathDcuConfigOverride` | 12 | Imposta `bDcuConfigAllowableOverride` | — | `StopStatOperation` |
| `801195b8` | `StatisticsPathDcuSubmit` | 436 | Testi: `DcuStatus:%d%d, %08x, ovr %d`, `DcuLatch: Stat:%d,%d,%d`. Dati: `sStatisticsDcuLatch`, `bDcuConfigAllowableOverride`, `bIpsAborted` | `DcuClientGetStatus`, `TimingMarkF`, `DcuClientSet`, `DcuClientSubmit`, `DcuClientStart` | `Go` |
| `8011976c` | `Create` | 240 | Dati: `gsStatisticsConsts` | `PathStatisticsSetDivisionsNum` | via puntatore: `StatisticsPathInit` |

## Os/Path/Statistics/StatisticsPath.c

25 funzioni, da `8011985c` a `8011ba8c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8011985c` | `PathStatisticClearGeometry` | 184 |  | `PoolFreeEx` | `Destroy`, `PathStatisticsSetDivisionsNum` |
| `80119914` | `Destroy` | 124 |  | `PathStatisticClearGeometry`, `PoolFreeEx` | via puntatore: `StatisticsPathInit` |
| `80119990` | `ClearHistLut` | 40 | Dati: `bHistInit` | — | `IsrHistogram`, `Go` |
| `801199b8` | `Wait` | 380 | Dati: `bClientsOpened`, `bDcSwAbort`, `bIpsClockIsOn` +1 | `DcuClientStop`, `DcuClientClose`, `_tx_event_flags_set`, `CguUnitSetEnabled` | via puntatore: `StatisticsPathInit` |
| `80119b34` | `HandleInterrupt` | 1188 | Testi: `[Statistics] - Client %d`, `INTRPT stat: %d done: %d`, `next intrp at: %d` +2. Dati: `uiActivePath`, `psCurrPath`, `sStatCount` +4 | `TimingMarkF`, `_tx_event_flags_set`, `DcuClientGetStatus`, `DcuClientSet`, `DcuClientSubmit` +1 | `IsrDci`, `IsrAe`, `IsrAwb1`, `IsrAwb2`, `IsrAf` |
| `80119fd8` | `IsrDci` | 8 | Breve; unica chiamata a `HandleInterrupt` | `HandleInterrupt` | via puntatore: `StatisticsPathInit` |
| `80119fe0` | `IsrAe` | 8 | Breve; unica chiamata a `HandleInterrupt` | `HandleInterrupt` | via puntatore: `StatisticsPathInit` |
| `80119fe8` | `IsrAwb1` | 8 | Breve; unica chiamata a `HandleInterrupt` | `HandleInterrupt` | via puntatore: `StatisticsPathInit` |
| `80119ff0` | `IsrAwb2` | 8 | Breve; unica chiamata a `HandleInterrupt` | `HandleInterrupt` | via puntatore: `StatisticsPathInit` |
| `80119ff8` | `IsrAf` | 8 | Breve; unica chiamata a `HandleInterrupt` | `HandleInterrupt` | via puntatore: `StatisticsPathInit` |
| `8011a000` | `Copy` | 8 | Restituisce sempre 1 | — | via puntatore: `StatisticsPathInit` |
| `8011a008` | `DcGetSampleLine` | 308 | Dati: `uiActivePath`, `psCurrPath`, `sStatState` +2 | `_tx_event_flags_get` | `PathStatisticsDcSwProcess` |
| `8011a13c` | `PathStatisticsDcSwProcess` | 548 | Dati: `bDcSwAbort`, `uiActivePath`, `psCurrPath` +1 | `_tx_event_flags_get`, `DcGetSampleLine`, `memcpy` | via puntatore: `Go` |
| `8011a360` | `StatisticsPathInit` | 468 | Dati: `sStatisticsDcuLatch`, `sStatState`, `sStatCount` +8 | `memset`, `_tx_isr_register`, `_tx_isr_unmask` | `PathInit` |
| `8011a534` | `MinimumAndMaximumOfArray` | 60 |  | — | `FindOptimalInputWindow` |
| `8011a570` | `FindOptimalInputWindow` | 772 |  | `MinimumAndMaximumOfArray` | `PathStatisticsSubmit` |
| `8011a874` | `FindOptimalWinNum` | 168 | Testi: `FindOptimalWinNum: wrong window sizes` | `Printf_B` | `SetActualGeometry` |
| `8011a91c` | `SetActualGeometry` | 624 | Dati: `gsStatisticsConsts` | `FindOptimalWinNum` | `PathStatisticsSubmit` |
| `8011ab8c` | `SetOutputGeometry` | 872 |  | — | `PathStatisticsSubmit` |
| `8011aef4` | `PathStatisticsSubmit` | 2396 | Testi: `uiFrameWidth %d`, `uiFrameHeight %d`, `uiWidth %d` +8. Dati: `gsStatisticsConsts` | `FindOptimalInputWindow`, `TimingMarkF`, `TimingMark`, `SetActualGeometry`, `SetOutputGeometry` | `PathSubmit`, `ThrDivisionHandler` |
| `8011b850` | `CopyHistLut` | 116 | Testi: `NO BUFFER`. Dati: `_libc_data` | `fwrite` | `IsrHistogram` |
| `8011b8c4` | `IsrHistogram` | 160 | Testi: `<HIST_ISR %d>`. Dati: `uiActivePath`, `psCurrPath`, `txPathEvent` | `TimingMarkF`, `CopyHistLut`, `_tx_event_flags_set`, `ClearHistLut` | via puntatore: `StatisticsPathInit` |
| `8011b964` | `StatisticsGetNumOfSamples` | 168 | Dati: `sGuidWhiteBalanceVariance` | — | `PathStatisticsSetInterruptFrequency` |
| `8011ba0c` | `PathStatisticCreateITuneResultBuffer` | 128 |  | `PoolAllocEx`, `memset` | `StillCaptureAllocEmulationBuffer` |
| `8011ba8c` | `PathStatisticFreeITuneResultBuffer` | 108 |  | `PoolFreeEx` | `StillCaptureAllocEmulationBuffer` |

## Tra Os/Path/Statistics/StatisticsPath.c e Os/Path/Statistics.c

10 funzioni, da `8011baf8` a `8011e250`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8011baf8` | `StatisticCalculateWinSizes` | 84 |  | — | `PathStatisticITuneResultFillBuffer` |
| `8011bb4c` | `PathStatisticITuneResultFillBuffer` | 1104 | Dati: `sGuidDc`, `sGuidHistogram`, `sGuidExposure` +2 | `StatisticCalculateWinSizes` | `StillImageTuneStatistics` |
| `8011bf9c` | `WriteLuts` | 464 | Testi: `LS = Off`, `Off`, `LS = %s` | `PowerSendData`, `PathSetLsIps` | `Go`, `IsrStatisticsDone` |
| `8011c16c` | `Go` | 7128 | Testi: `ThrDivisionHandler`, `uiSubmitToPath: %d`, `PathStatisticsDcSwProcess` +53. Dati: `bIpsClockIsOn`, `bTurnVbOff`, `uiLastSubmitted` +12 | `OsThreadCreateEx`, `TimingMarkF`, `OsThreadCreateExSilent`, `PowerSendData`, `StatisticsPathDcuSubmit` +11 | `ThrDivisionHandler` |
| `8011dd44` | `ThrDivisionHandler` | 204 | Dati: `psCurrPath`, `txPathEvent`, `uiActivePath` +1 | `_tx_event_flags_get`, `PathStatisticsSubmit`, `Go` | via puntatore: `Go` |
| `8011de10` | `IsrStatisticsDone` | 436 | Testi: `IPS working end`, `--- ignoring interrupt ---`, `ISR, changed path to: %d` +2. Dati: `uiActivePath`, `psCurrPath`, `bTurnVbOff` +3 | `TimingMarkF`, `_tx_event_flags_set`, `TimingMark`, `WriteLuts` | via puntatore: `StatisticsPathInit` |
| `8011dfc4` | `PathStatisticsEnable` | 56 |  | — | `StopStatOperation`, `CreateDcImage`, `StatisticsStart`, `StatisticsInit`, `StatisticsActivatePlayback` +5 |
| `8011dffc` | `PathStatisticsChannelSelect` | 28 |  | — | `StopStatOperation`, `CreateDcImage`, `StillImageTuneStatistics` |
| `8011e018` | `PathStatisticsSetGeometry` | 568 | Chiama tramite puntatore | — | `StopStatOperation`, `CreateDcImage`, `StatisticsActivatePlayback`, `StatisticsActivateCapture`, `StatisticsActivate` +2 |
| `8011e250` | `PathStatisticsGetGeometry` | 564 | Chiama tramite puntatore | — | `StopStatOperation`, `StatisticsActivatePlayback`, `StatisticsActivateCapture`, `StatisticsFillDcInfo`, `StatisticsActivate` +2 |

## Os/Path/Statistics.c

25 funzioni, da `8011e484` a `8011f0d8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8011e484` | `PathStatisticsSetDivisionsNum` | 380 | Testi: `Too many Divisions` | `PathStatisticClearGeometry`, `PoolAllocEx`, `OsSysHaltEx` | `Create` |
| `8011e600` | `PathStatisticsActivateFifo` | 104 | Testi: `Activate FIFO:` | `Printf_B` | — |
| `8011e668` | `PathStatisticsAbortEventClear` | 48 | Breve; unica chiamata a `_tx_event_flags_set`. Dati: `txPathEvent` | `_tx_event_flags_set` | `StatisticsActivatePlayback`, `StatisticsActivateCapture`, `StatisticsActivate` |
| `8011e698` | `PathStatisticsDoneEventsClear` | 48 | Breve; unica chiamata a `_tx_event_flags_set`. Dati: `txPathEvent` | `_tx_event_flags_set` | `StopStatOperation`, `PathAbort` |
| `8011e6c8` | `PathStatisticsWait` | 672 | Dati: `txPathEvent`, `sStatState`, `sStatCount` | `_tx_event_flags_get`, `_tx_event_flags_set` | `StatisticsRead`, `SensorAe` |
| `8011e968` | `PathStatisticsSetInterruptFrequency` | 172 |  | `StatisticsGetNumOfSamples` | — |
| `8011ea14` | `PathStatisticsParamsGetDataSize` | 212 | Testi: `Error in PathStatisticsParamsGetDataSize(): Filt…` | `Printf_B` | `PathStatisticsParamsCreate` |
| `8011eae8` | `PathStatisticsParamsCreate` | 152 |  | `PathStatisticsParamsGetDataSize`, `PoolAllocEx` | `PathStatisticsSetParams`, `CreateDcImage`, `ApsStatisticsConvertParamsStructToPathP…`, `ActivaeStatisticsAwb2` |
| `8011eb80` | `PathStatisticsParamsDestroy` | 52 |  | `PoolFreeEx` | `PathStatisticsSetParams`, `CreateDcImage` |
| `8011ebb4` | `PathStatisticsSetParams` | 472 | Testi: `PathStatisticsSetParams psHdr is NULL!!!!!`. Dati: `lLineBuffer` | `_tx_mutex_get`, `memcpy`, `PathStatisticsParamsDestroy`, `PathStatisticsParamsCreate`, `_tx_mutex_put` +1 | `CreateDcImage`, `StatisticsInit`, `StatisticsImageProcessUpdate`, `ActivaeStatisticsAwb2`, `StillImageTuneStatistics` |
| `8011ed8c` | `PathStatisticsGetParams` | 16 |  | — | `StatisticsActivate` |
| `8011ed9c` | `PathStatisticsSetOperationMode` | 184 |  | `CguUnitSetEnabled`, `InitViewModeRegisters` | `StatisticsStop`, `StatisticsActivate` |
| `8011ee54` | `PathStatisticsGetOperationMode` | 28 |  | — | — |
| `8011ee70` | `PathSetParams` | 152 |  | — | `CreateDcImage`, `StatisticsActivatePlayback`, `StatisticsActivateCapture`, `StatisticsActivate` |
| `8011ef08` | `PathStatisticsSetAcquireState` | 32 | Dati: `sStatState` | — | `StatisticsStart`, `StatisticsRead`, `SensorAe` |
| `8011ef28` | `PathStatisticsSetInterruptState` | 32 | Dati: `sStatState` | — | `StatisticsStart`, `StillImageTuneStatistics` |
| `8011ef48` | `PathStatisticsSetProgramState` | 32 | Dati: `sStatState` | — | `StatisticsStart`, `StatisticsActivateCapture`, `StatisticsActivate`, `StillImageTuneStatistics` |
| `8011ef68` | `PathStatisticsIppIpsSyncEnable` | 56 |  | — | `StatisticsStop`, `StatisticsStart` |
| `8011efa0` | `PathStatisticsWriteIpsGcLut` | 96 |  | `CguUnitSetEnabled` | `SensorUpdateIppGamma` |
| `8011f000` | `PathStatisticsReset` | 76 |  | `CguUnitSetEnabled` | — |
| `8011f04c` | `PathStatisticsStop` | 80 |  | `CguUnitSetEnabled` | — |
| `8011f09c` | `PathStatisticAbort` | 36 | Dati: `bIpsAborted` | — | `StopStatOperation`, `Wait` |
| `8011f0c0` | `PathStatisticSetAbortFlag` | 12 | Imposta `bIpsAborted` | — | `SensorStop` |
| `8011f0cc` | `PathStatisticIsAborted` | 12 | Restituisce `bIpsAborted` | — | `SensorUpdateIppGamma` |
| `8011f0d8` | `StopStatOperation` | 928 | Testi: `RunResetPath - START`, `RunResetPath - Before PathWait`, `RunResetPath - END`. Dati: `txPathEvent` | `CguUnitSetEnabled`, `PathStatisticAbort`, `memset`, `TimingMark`, `PathCreate` +15 | `StatisticsStop` |

## Tra Os/Path/Statistics.c e Os/Path/Jpeg/JpegPath.c

5 funzioni, da `8011f478` a `8011f548`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8011f478` | `IpsNextFrameIsDummy` | 16 | Breve; unica chiamata a `TimingMark`. Testi: `Turn on IPS dummy` | `TimingMark` | — |
| `8011f488` | `IpsDummyReset` | 8 | Vuota: non fa nulla | — | `StatisticsStart` |
| `8011f490` | `IpsVbMode` | 176 | Testi: `SET IPS VB = %d`. Dati: `bTurnVbOff` | `CguUnitSetEnabled`, `TimingMarkF` | — |
| `8011f540` | `PathGetJpegImageLineOffset` | 8 | Restituisce sempre 0 | — | `DirectDecompressEx`, `ApsJpegDecode` |
| `8011f548` | `PathGetJpegCodeSafetyMargin` | 8 | Restituisce sempre 0 | — | `ApsJpegLoad`, `ApsTiffLoad` |

## Os/Path/Jpeg/JpegPath.c

11 funzioni, da `8011f550` a `80120ad4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8011f550` | `Create` | 752 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `(psImageFrame->uiHeight != 0) && (psImageFrame->…`. Dati: `sPathProc` | `__assfail`, `QtConvert`, `memset` | via puntatore: `JpegPathInit` |
| `8011f840` | `Destroy` | 72 | Dati: `sPathProc` | — | via puntatore: `JpegPathInit` |
| `8011f888` | `JpegTimeCalculations` | 416 | Dati: `gulChipFreq` | `__udivdi3` | `PathGetJpegEstimatedTime`, `Go` |
| `8011fa28` | `Go` | 3648 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `iTmp >= 0`. Dati: `sPathProc`, `isrJpegFreeze`, `lLineBuffer` | `PathSetCodecOwnerId`, `DcuClientOpen`, `CguUnitSetEnabled`, `IpConfigComponent`, `LoadVlmTables` +11 | via puntatore: `JpegPathInit` |
| `80120868` | `IsrJpegDone` | 128 | Dati: `sPathProc`, `txPathEvent`, `isrJpegFreeze` | `TimerDeactivate`, `_tx_event_flags_set`, `_tx_isr_suspend` | via puntatore: `JpegPathInit` |
| `801208e8` | `IsrJpegFreeze` | 64 | Dati: `sPathProc`, `txPathEvent`, `isrJpegFreeze` | `TimerDeactivate`, `_tx_event_flags_set`, `_tx_isr_suspend` | via puntatore: `JpegPathInit` |
| `80120928` | `IsrJpegSubImage` | 64 | Dati: `sPathProc`, `txPathEvent`, `isrJpegSubImage` | `TimerDeactivate`, `_tx_event_flags_set`, `_tx_isr_suspend` | via puntatore: `JpegPathInit` |
| `80120968` | `JpegTimeOut` | 64 | Dati: `txPathEvent`, `sPathProc`, `isrJpegSubImage` | `_tx_event_flags_set`, `_tx_isr_suspend` | via puntatore: `JpegPathInit` |
| `801209a8` | `Copy` | 8 | Restituisce sempre 1 | — | via puntatore: `JpegPathInit` |
| `801209b0` | `JpegPathInit` | 292 | Testi: `JpegTimeOut`. Dati: `sPathProc`, `isrJpegSubImage`, `isrJpegFreeze` | `_tx_isr_register`, `TimerCreate`, `_tx_isr_unmask` | `PathInit` |
| `80120ad4` | `Wait` | 2540 | Testi: `JPEG timeout 0x%X 0x%X!`, `JPEG error 0x%x!`. Dati: `sPathProc`, `byLocalQtY`, `byLocalQtC` | `TimerDeactivate`, `CguUnitSetEnabled`, `memset`, `PoolCallocEx`, `PathCreate` +9 | via puntatore: `JpegPathInit` |

## Tra Os/Path/Jpeg/JpegPath.c e Os/Path/Lrme.c

1 funzioni, da `801214c0` a `801214c0`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801214c0` | `PathSetMvGain` | 12 |  | — | `StabilizerGetMotion` |

## Os/Path/Lrme.c

1 funzioni, da `801214cc` a `801214cc`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801214cc` | `LrmeChooseSearchType` | 672 | Testi: `No legal LRME search type was found !!!`, `Failed assertion '%s' at line %d of '%s'.` | `Printf_B`, `__assfail` | `PathGetLrmeGeomtry` |

## Tra Os/Path/Lrme.c e Os/Path/Scale/ImageConfigC10.c

6 funzioni, da `8012176c` a `80121fc0`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8012176c` | `PathLrmeSetAttribute` | 416 | Chiama tramite puntatore | — | `Filter`, `Stabilize`, `CreateCoarseFpxPath`, `CreateCoarseMePath`, `CreateFineFpxPath` +2 |
| `8012190c` | `PathLrmeSetBatch` | 16 |  | — | `Stabilize` |
| `8012191c` | `PathLrmeGetGeometry` | 540 | Chiama tramite puntatore | — | `Filter`, `CreateCoarseFpxPath`, `CreateCoarseMePath`, `Go` |
| `80121b38` | `CalculateInterlaceJump` | 608 |  | — | `CalcBufferParams`, `MmuCalculations` |
| `80121d98` | `CalcBufferParams` | 552 |  | `__udivdi3`, `CalculateInterlaceJump` | `MmuCalculations`, `ScaleCalculation` |
| `80121fc0` | `GetIsuMaxDAndWeight` | 256 |  | — | `ScaleCalculationY`, `ScaleCalculation` |

## Os/Path/Scale/ImageConfigC10.c

6 funzioni, da `801220c0` a `80126bbc`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801220c0` | `ScaleCalculationY` | 3808 | Testi: `BAD SCALE!!!!!!!!!!!!!!!!!!`, `Failed assertion '%s' at line %d of '%s'.` | `__udivdi3`, `Printf_B`, `GetIsuMaxDAndWeight`, `__assfail` | `ScaleCalculation` |
| `80122fa0` | `MmuCalculations` | 3564 | Testi: `Failed assertion '%s' at line %d of '%s'.`. Dati: `lLineBuffer` | `CalcBufferParams`, `CalculateInterlaceJump`, `__udivdi3`, `__assfail` | `ScaleCalculation` |
| `80123d8c` | `DcndScalerCalculation` | 2568 | Dati: `byGlobalVerScale` | `__udivdi3` | `ScaleCalculation` |
| `80124794` | `LensShadingCalculation` | 8320 | Testi: `***** lut address: 0x%x`. Dati: `bIpuDebug` | `__floatsisf`, `__mulsf3`, `__fixsfdi`, `fprintf` | `Go`, `ScaleCalculation` |
| `80126814` | `LensShadingSubImageCalc` | 936 |  | — | `ScaleCalculation` |
| `80126bbc` | `ScaleCalculation` | 7132 | Testi: `Illegal path format %d.`, `&(psScale->sPath.sInFrame): %d %d %d %d %d %d 0x…`. Dati: `byGlobalVerScale`, `_libc_data` | `__udivdi3`, `Printf_B`, `LensShadingCalculation`, `LensShadingSubImageCalc`, `CalcBufferParams` +9 | `PathSubmit` |

## Tra Os/Path/Scale/ImageConfigC10.c e Os/Path/Create.c

29 funzioni, da `80128798` a `80129f78`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80128798` | `TimeCalculations` | 2092 | Dati: `gulChipFreq` | — | `PathGetEstimatedTime` |
| `80128fc4` | `CalcCyclesFor1Pass` | 80 |  | — | `TimeCalculation10` |
| `80129014` | `TimeCalculation10` | 424 | Dati: `gulChipFreq` | `CalcCyclesFor1Pass` | `StillCaptureFrame` |
| `801291bc` | `PathGetCodecOwnerId` | 12 | Restituisce `uiCodecOwnerId` | — | `H264DecodeFrame`, `Mpg1EncodeFrame`, `Mpg4EncodeFrame`, `Mpg1DecodeFrame`, `Mpg4DecodeFrame` +1 |
| `801291c8` | `PathSetCodecOwnerId` | 56 | Dati: `uiCodecOwnerId` | `IpConfigComponent` | `Go`, `Go`, `H264DecoderReset`, `Mpg1EncoderInit`, `Mpg4EncoderInit` +3 |
| `80129200` | `PathLock` | 164 | Dati: `sPathProc` | `_tx_mutex_info_get`, `_tx_mutex_get`, `_tx_thread_identify` | `SmdbSwitchToSlotMac`, `PathGo`, `PathSetDeGamma`, `Go`, `StatisticsStillWaitDone` +4 |
| `801292a4` | `PathGo` | 232 | Dati: `sPathProc`, `txPathEvent` | `PathLock`, `_tx_event_flags_set`, `_tx_isr_resume` | `DrcLumaCorrection`, `DrcLowPassFilter`, `DrcScaleImage`, `DrcScaleImageOld`, `DrcFormatConvert` +52 |
| `8012938c` | `PathUnlock` | 56 | Dati: `sPathProc` | `_tx_mutex_put` | `SmdbSwitchToSlotMac`, `PathWait`, `PathSetDeGamma`, `Wait`, `StatisticsStillWaitDone` +4 |
| `801293c4` | `PathWait` | 172 | Dati: `sPathProc`, `txPathEvent` | `PathUnlock`, `_tx_event_flags_get` | `DrcLumaCorrection`, `DrcLowPassFilter`, `DrcScaleImage`, `DrcScaleImageOld`, `DrcFormatConvert` +52 |
| `80129470` | `PathWaitForStart` | 108 | Dati: `txPathEvent` | `_tx_event_flags_get` | `StillCaptureImageProcess` |
| `801294dc` | `Create` | 68 |  | — | via puntatore: `IppMixPathInit` |
| `80129520` | `Destroy` | 8 | Restituisce sempre 1 | — | via puntatore: `IppMixPathInit` |
| `80129528` | `Go` | 308 | Dati: `hCurrActiveScalePath` | `memset`, `CguUnitSetEnabled`, `DcuClientOpen`, `DcuClientSet`, `DcuClientSubmit` +2 | via puntatore: `IppMixPathInit` |
| `8012965c` | `Wait` | 52 |  | `DcuClientClose`, `PathStatisticAbort`, `CguUnitSetEnabled` | via puntatore: `IppMixPathInit` |
| `80129690` | `Copy` | 8 | Restituisce sempre 1 | — | via puntatore: `IppMixPathInit` |
| `80129698` | `IppMixPathInit` | 88 | Dati: `sPathProc` | — | `PathInit` |
| `801296f0` | `PathGetGammaLutSize` | 8 | Restituisce sempre 256 | — | `Go`, `PathSetGamma` |
| `801296f8` | `PathSetGamma` | 104 |  | `PathGetGammaLutSize`, `PathImageProcessingCreate`, `memcpy`, `PathSetImageProcessing` | — |
| `80129760` | `PathSetColorGain` | 108 |  | `PathImageProcessingCreate`, `PathSetImageProcessing` | — |
| `801297cc` | `PathSetFormatConvert` | 156 |  | `PathImageProcessingCreate`, `PathSetImageProcessing` | — |
| `80129868` | `PathSetChromaCorrection` | 160 |  | `PathImageProcessingCreate`, `PathSetImageProcessing` | — |
| `80129908` | `PathSetChromaEnhancement` | 140 |  | `PathImageProcessingCreate`, `PathSetImageProcessing` | — |
| `80129994` | `PathCalcChromaEnhancementValues` | 332 | Testi: `Error in Chroma Enhancement  - division by zero!…` | `Printf_B` | `PathSetImageProcessing` |
| `80129ae0` | `PathSetInterpolationData` | 324 |  | `PathImageProcessingCreate`, `PathSetImageProcessing` | — |
| `80129c24` | `PathFlipFrame` | 308 |  | `PathCreate`, `PathSetImageProcConf`, `PathSubmit`, `PathGo`, `PathWait` +1 | `PathFlipBufferToFrame` |
| `80129d58` | `PathFlipBufferToFrame` | 284 |  | `CPU_FlushDCache`, `PathFlipFrame`, `memcpy`, `CPU_FlushDCacheRegion` | `ApsFlipFrameBufferInPlace`, `ApsFlipFrameBuffer` |
| `80129e74` | `PathSetDeGamma` | 116 |  | `PathLock`, `CguUnitSetEnabled`, `PathUnlock` | `AppImageProcessingLoadDeGammaTable`, `StillImageTuneIpu`, `StillImageTuneIpuC10` |
| `80129ee8` | `PathSetColorMatching` | 144 |  | `PathImageProcessingCreate`, `PathSetImageProcessing` | — |
| `80129f78` | `PathConvertSetBatch` | 24 |  | — | `Stabilize` |

## Os/Path/Create.c

2 funzioni, da `80129f90` a `8012a0e8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80129f90` | `PathCreate` | 344 | Testi: `PathParamMutex`. Dati: `sPathProc` | `PoolCallocEx`, `_tx_thread_interrupt_control`, `_tx_mutex_create` | `StretchBlit`, `StretchBlit`, `DrcLumaCorrection`, `DrcLowPassFilter`, `DrcScaleImage` +62 |
| `8012a0e8` | `PathDestroy` | 180 | Dati: `sPathProc` | `_tx_thread_interrupt_control`, `_tx_mutex_delete`, `PoolFreeEx` | `StretchBlit`, `StretchBlit`, `DrcLumaCorrection`, `DrcLowPassFilter`, `DrcScaleImage` +60 |

## Tra Os/Path/Create.c e Os/Path/Scale.c

11 funzioni, da `8012a19c` a `8012b410`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8012a19c` | `PathTerminate` | 84 | Dati: `sPathProc` | `_tx_isr_suspend`, `PathDestroy` | — |
| `8012a1f0` | `PathCopy` | 104 | Dati: `sPathProc` | — | `StatPathGoMain`, `DirectConvertRawToYuv`, `Filter`, `IfCalibrationPathCreate`, `StillCaptureImageProcessCreatePath` |
| `8012a258` | `PathAbort` | 104 | Dati: `txPathEvent`, `sPathProc` | `_tx_event_flags_set`, `PathStatisticsDoneEventsClear` | `StatisticsStop`, `StatisticsActivate` |
| `8012a2c0` | `Create` | 256 |  | `PathLrmeSetAttribute` | via puntatore: `LrmePathInit` |
| `8012a3c0` | `Destroy` | 8 | Restituisce sempre 1 | — | via puntatore: `LrmePathInit` |
| `8012a3c8` | `Go` | 3052 | Dati: `pbThresholds`, `psCurrPath`, `sPathProc` | `CguUnitSetEnabled`, `PathLrmeGetGeometry`, `DcuClientOpen`, `DcuClientSet`, `DcuClientSubmit` +5 | via puntatore: `LrmePathInit` |
| `8012afb4` | `Wait` | 436 |  | `DcuSetClientControls`, `DcuClientStop`, `DcuClientClose`, `_tx_isr_mask`, `CguUnitSetEnabled` +1 | via puntatore: `LrmePathInit` |
| `8012b168` | `IsrLrmeDone` | 508 | Dati: `psCurrPath`, `txPathEvent`, `sPathProc` | `_tx_event_flags_set`, `_tx_isr_suspend`, `DcuClientSet`, `DcuClientSubmit`, `DcuClientStart` | via puntatore: `LrmePathInit` |
| `8012b364` | `Copy` | 8 | Restituisce sempre 1 | — | via puntatore: `LrmePathInit` |
| `8012b36c` | `LrmePathInit` | 164 | Dati: `sPathProc` | `_tx_isr_register` | `PathInit` |
| `8012b410` | `PathSetScale` | 204 |  | — | `Stabilize`, `PathScaleBestFinalize`, `PathScaleBestStart`, `ConfigDownScalingPath`, `ThrInternalGo` +12 |
