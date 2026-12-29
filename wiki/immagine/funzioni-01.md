# Image pipeline: functions, part 1 of 2

[Home](../README.md) · [Image pipeline](README.md) · [next](funzioni-02.md)

## Ip/ImgProcess.c

5 functions, `800e6240` to `800e732c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800e6240` | `CaptureInsertProgressiveField` | 1040 | Texts: `[ERR]: %s(%d): Assert Failed`, `[ERR]: %s(%d): Swap Error: not enough da…` | `memset`, `SensorGetFields`, `DmaFastCopyGetDataSize`, `DmaAllocateTransactionBuffer`, `Printf_B` +3 | `CaptureOnFileCreate` |
| `800e6650` | `CaptureSwapBufferEx` | 3148 | Texts: `[SwapBuffer] - start`, `[SwapBuffer] - end`, `Reordering failure at %d:%d:%d:%d` +2. Data: `ulParamZLightLTable` | `memset`, `TimingMarkF`, `SensorGetFields`, `DmaFastCopyGetDataSize`, `PoolAllocEx` +7 | `CaptureInterlaceBuffer`, `CaptureSwapBuffer`, `StillCalibrationMain`, `CaptureOnFileCreate` |
| `800e729c` | `CaptureInterlaceBuffer` | 72 |  | `CaptureSwapBufferEx` | — |
| `800e72e4` | `CaptureSwapBuffer` | 72 |  | `CaptureSwapBufferEx` | — |
| `800e732c` | `CaptureInsertField` | 912 | Texts: `[CaptureInsertField] - start`, `[ERR]: %s(%d): Assert Failed`, `[ERR]: %s(%d): invalid chunk size uiChun…` +3 | `memset`, `TimingMarkF`, `SensorGetFields`, `Printf_B`, `DmaFastCopyGetDataSize` +4 | `StillCaptureRawFromSensorEx` |

## Between Ip/ImgProcess.c and Ip/ApsJpegUserData.c

1 function, `800e76bc` to `800e76bc`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800e76bc` | `CaptureEstimateSwapTime` | 108 |  | — | — |

## Ip/ApsJpegUserData.c

5 functions, `800e7728` to `800e7a4c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800e7728` | `JpegUserDataAddContainer` | 208 |  | `PoolAllocEx`, `memcpy`, `JpegSetUserData` | `GetDescByType` |
| `800e77f8` | `GetDescByType` | 424 | Texts: `COACH` | `memset`, `JpegGetUserData`, `JpegFindMarker`, `JpegGetBuffer`, `strcmp` +1 | `JpegUserDataTypeGet`, `JpegUserDataQueryType` |
| `800e79a0` | `JpegUserDataTypeGet` | 100 |  | `GetDescByType`, `memcpy` | — |
| `800e7a04` | `JpegUserDataQueryType` | 72 |  | `GetDescByType` | — |
| `800e7a4c` | `JpegUserDataRelease` | 112 |  | `JpegGetUserData`, `JpegSetUserData`, `PoolFreeEx` | `JpegUserDataSubmit` |

## Between Ip/ApsJpegUserData.c and Ip/Drc.c

6 functions, `800e7abc` to `800e81dc`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800e7abc` | `JpegUserDataSubmit` | 232 | Texts: `COACH` | `JpegGetUserData`, `JpegAddMarker`, `JpegAppendMarker`, `JpegUserDataRelease` | `ApsJpegCreateMarkers` |
| `800e7ba4` | `DrcFindScaleFIX` | 1120 |  | — | `DrcProcessImageOld`, `DrcProcessImage` |
| `800e8004` | `DrcSetCodeRecreationCallback` | 12 | Sets `fnGetOriginalJpegCode` | — | — |
| `800e8010` | `DrcSetEnableZLightCallback` | 12 | Sets `fnEnableDrcProcessing` | — | `EditImageDrc` |
| `800e801c` | `DrcLumaCorrection` | 448 |  | `PathCreate`, `PathSetImageProcConf`, `PathImageProcessingCreate`, `PathSetImageProcessing`, `PathSubmit` +3 | `DrcProcessImageOld`, `DrcPreIntensityImage`, `DrcProcessImage` |
| `800e81dc` | `DrcLowPassFilter` | 476 |  | `PathCreate`, `PathSetImageProcConf`, `PathImageProcessingCreate`, `PathSetImageProcessing`, `PathSubmit` +3 | `DrcProcessImageOld`, `DrcPreFullProcess`, `DrcProcessImage` |

## Ip/Drc.c

13 functions, `800e83b8` to `800e9f20`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800e83b8` | `DrcScaleImage` | 784 |  | `PathCreate`, `PathSetThreshold`, `PathSubmit`, `PathGetSubImagesNum`, `PoolAllocEx` +6 | `DrcPreFullProcess`, `DrcProcessImage` |
| `800e86c8` | `DrcScaleImageOld` | 444 |  | `PathCreate`, `PathSetThreshold`, `PathSubmit`, `PathGo`, `PathWait` +1 | `DrcProcessImageOld` |
| `800e8884` | `DrcFormatConvert` | 644 |  | `PathCreate`, `PathSetImageProcConf`, `PathImageProcessingCreate`, `PathSetImageProcessing`, `PathSubmit` +3 | `DrcProcessImageOld`, `DrcPreIntensityImage`, `DrcPreFullProcess`, `DrcProcessImage` |
| `800e8b08` | `DrcImageGain` | 244 | Data: `psGainTable` | — | `DrcProcessImageOld` |
| `800e8bfc` | `DrcGainCorrection` | 148 | Data: `psGainTable` | — | `DrcProcessImageOld` |
| `800e8c90` | `DrcImageCorrection` | 516 | Data: `psGainTable` | — | — |
| `800e8e94` | `DrcImageCorrectionOld` | 368 | Data: `psGainTable` | — | `DrcProcessImageOld` |
| `800e9004` | `DrcImageCorrectionNew` | 572 | Data: `psGainTable` | — | `DrcProcessImage` |
| `800e9240` | `DrcImageCorrectionBetaByPass` | 412 | Data: `psGainTable`, `sAlfaLUT` | — | `DrcProcessImage` |
| `800e93dc` | `DrcIntensityImage` | 228 |  | — | `DrcProcessImage` |
| `800e94c0` | `DrcIntensityImageOld` | 136 |  | — | `DrcProcessImageOld` |
| `800e9548` | `DrcProcessImageOld` | 2520 | Texts: `[Drc] - Start`, `Unsupported size`, `[FormatConvert] - End` +18. Data: `sDrcGainTable`, `psGainTable`, `ulLumaCorrection` +5 | `TimingMark`, `DrcFindScaleFIX`, `Printf_B`, `PoolReallocEx`, `PoolAllocEx` +12 | — |
| `800e9f20` | `DrcAssessMemory` | 532 | Data: `fnGetOriginalJpegCode` | `ApsCmpGetCaps`, `PoolAllocEx`, `PoolFreeEx` | `DrcProcessImage` |

## Between Ip/Drc.c and Ip/LrmeFilter.c

4 functions, `800ea134` to `800ea68c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800ea134` | `DrcPreIntensityImage` | 112 | Data: `ulLumaCorrection` | `DrcLumaCorrection`, `DrcFormatConvert` | `DrcProcessImage` |
| `800ea1a4` | `DrcPreFullProcess` | 972 | Data: `uiRedecodedYuvSpareLines.2`, `uiRedecodedLines.3`, `uiRedecodedStart.4` +4 | `DrcScaleImage`, `CPU_FlushDCacheRegion`, `DrcFormatConvert`, `PathJpegSetImageBuffer`, `PathSetJpegFlags` +5 | `DrcProcessImage` |
| `800ea570` | `_drc_alignInput` | 284 |  | `memcpy` | `DrcProcessImage` |
| `800ea68c` | `DrcProcessImage` | 9204 | Texts: `[Drc] - Start`, `[MEMORY-TEST] - Start`, `DRC cannot be run on image - not enough memory..…` +22. Data: `sHRGainTable`, `sPrevRecreatedYuvBuffer.1`, `psGainTable` +8 | `memset`, `PoolAllocEx`, `_tx_counter_get`, `TimingMark`, `DrcFindScaleFIX` +33 | `EditImageDrc`, `StillCaptureImageTuneDrc` |

## Ip/LrmeFilter.c

1 function, `800eca80` to `800eca80`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800eca80` | `Filter` | 2244 | Calls through a pointer | `memset`, `FilterIsActive`, `PinReceive`, `PoolAllocEx`, `MediaSampleInit` +14 | via pointer: `CreateLrmeFilter` |

## Between Ip/LrmeFilter.c and Ip/Ldc.c

3 functions, `800ed344` to `800ed438`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800ed344` | `CreateLrmeFilter` | 200 | Texts: `Out` | `FilterCreate`, `PinCreate`, `AvGetCodecGetContextDefaultsFn` | `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateTranscoderGraph` |
| `800ed40c` | `IfSetThreshold` | 44 |  | — | — |
| `800ed438` | `IfSetIBIorPBISequenceEnable` | 8 |  | — | `DirectMovieApiRecorderEnableIBIorPBISeq…`, `DirectMovieApiTranscoderEnableIBIorPBIS…` |

## Ip/Ldc.c

1 function, `800ed440` to `800ed440`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800ed440` | `LdcProcessImage` | 936 |  | `memset`, `PoolAllocEx`, `memcpy`, `PathGetLdcGeometry`, `PathCreate` +7 | `EditImageLdc`, `DirectImageProcessing` |

## Between Ip/Ldc.c and Ip/Cmp.c

1 function, `800ed7e8` to `800ed7e8`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800ed7e8` | `ApsCmpRecalcDqt` | 236 | Data: `byQtC`, `byQtY`, `bUseCustomBaseDqts` +2 | — | `DrcProcessImage`, `ApsCmpAllocDqt`, `ApsCmpGetEstimatedCodeVolume`, `VideoWriterMain`, `StillEncoderMain` +2 |

## Ip/Cmp.c

11 functions, `800ed8d4` to `800ee3bc`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800ed8d4` | `ApsCmpAllocDqt` | 140 |  | `PoolAllocEx`, `ApsCmpRecalcDqt` | `DrcProcessImage`, `ApsCmpGetCodeSizeBySf`, `ApsCmpGetEstimatedCodeVolume`, `DirectDecompressEx`, `StillEncoderMain` +3 |
| `800ed960` | `ApsCmpGetDqt` | 12 |  | — | `DrcProcessImage`, `ApsCmpGetCodeSizeBySf`, `StillImageCompressStripStart`, `StillCreateFile`, `ApsJpegCreateCodeGo` |
| `800ed96c` | `ApsCmpGetPureDqt` | 188 |  | — | `VideoWriterMain` |
| `800eda28` | `ApsCmpGetCaps` | 136 | Data: `sCmpFormat` | — | `DrcAssessMemory`, `DrcProcessImage`, `ApsCmpGetScaleFactor` |
| `800edab0` | `ApsCmpGetCodeSizeByCr` | 220 | Data: `sCmpFormat` | — | `ApsCmpGetScaleFactorByLastResult`, `ApsCmpGetScaleFactor`, `EditImageSave`, `EditImageSaveThm`, `StillEncoderMain` +4 |
| `800edb8c` | `ApsCmpGetBrcSf` | 356 |  | `Log2`, `Pow2` | `ApsCmpGetScaleFactorByLastResult`, `ApsCmpGetScaleFactor`, `ApsCmpGetScaleFactorByThisResult`, `StillEncoderMain` |
| `800edcf0` | `ApsCmpGetScaleFactorByLastResult` | 84 |  | `ApsCmpGetCodeSizeByCr`, `ApsCmpGetBrcSf` | `StillCreateFile` |
| `800edd44` | `ApsCmpGetCodeSizeBySf` | 372 |  | `memset`, `ApsCmpGetDqt`, `PathCreate`, `PathSubmit`, `PathGo` +5 | `ApsCmpGetEstimatedCodeVolume`, `EditImageSave`, `EditImageSaveThm`, `ApsSnapshotImageCompress`, `StillCaptureImageTuneJpegEnc` |
| `800edeb8` | `ApsCmpGetEstimatedCodeVolume` | 872 |  | `PoolCallocEx`, `PathGetValidData`, `ApsCmpGetCodeSizeBySf`, `ApsCmpRecalcDqt`, `__udivdi3` +2 | `ApsCmpGetScaleFactor`, `StillCaptureImageProcess` |
| `800ee220` | `ApsCmpGetScaleFactor` | 412 |  | `ApsCmpGetEstimatedCodeVolume`, `ApsCmpGetCodeSizeByCr`, `ApsCmpGetBrcSf`, `ApsCmpGetCaps` | `DrcProcessImage`, `EditImageSave`, `EditImageSaveThm`, `DirectCompress`, `DirectCreateMovieFrame` +9 |
| `800ee3bc` | `ApsCmpChangeBaseDqts` | 472 | Data: `pbyCustomQtY`, `bUseCustomBaseDqts`, `pbyCustomQtC` | `PoolAllocEx`, `PoolFreeEx` | `StillSetCustomQTs` |

## Between Ip/Cmp.c and Ip/Lsc.c

20 functions, `800ee594` to `800f18bc`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800ee594` | `ApsCmpGetScaleFactorByThisResult` | 124 | Texts: `CR: %d, SF: %d`. Data: `_libc_data` | `ApsCmpGetBrcSf`, `fprintf` | `StillCreateFile` |
| `800ee610` | `SensorSetLs` | 8 | Always returns 1 | — | — |
| `800ee618` | `SensorLsConf` | 8 | Always returns 1 | — | `SensorIppUpdateSubmit`, `SensorSetLsMode`, `SensorInit` |
| `800ee620` | `SensorGetLsConf` | 12 | Returns `byLsModeShadow` | — | `StillImgProcessUpdate`, `StillCaptureFrame` |
| `800ee62c` | `SensorSetLscParameters` | 8 | Empty: does nothing | — | `SensorIppUpdateSubmit`, `SensorLoadLsc` |
| `800ee634` | `LscSetFieldParameters` | 8 | Empty: does nothing | — | `IsrEndOfFrame`, `SensorSetMode`, `SensorSetLscFieldParameters`, `IsrSetLsc` |
| `800ee63c` | `LscSetParameters` | 3416 | Data: `byLsModeShadow` | `memcmp`, `_tx_thread_interrupt_control`, `__floatsisf`, `__mulsf3`, `__addsf3` +7 | — |
| `800ef394` | `WriteLscRes` | 112 | Texts: `C:\LSCLUT`, `SCLUT`, `%c.BIN` | `sprintf`, `AppResourceWrite` | `LscCalib` |
| `800ef404` | `LscCalibFindMaxP` | 1848 |  | `__eqsf2`, `__fixunsdfsi`, `__extendsfdf2`, `__floatsidf`, `__muldf3` +2 | `LscCalibFindFuncAttrib`, `CreateLscRes`, `LscCalib` |
| `800efb3c` | `LSC_function` | 424 |  | `__floatsidf`, `__muldf3`, `__adddf3`, `__fixunsdfsi` | `CreateLscLut`, `LscCalibFindFuncAttrib`, `LscCalibError` |
| `800efce4` | `CreateLscLut` | 400 |  | `LSC_function` | `CreateLscRes` |
| `800efe74` | `LscCalibAvg` | 1140 |  | `PoolAllocEx`, `PoolFreeEx` | `LscCalib` |
| `800f02e8` | `LscCalibMassFunc` | 52 |  | — | `LscCalibFindCenter` |
| `800f031c` | `LscCalibFindCenter` | 420 |  | `LscCalibMassFunc` | `LscCalib` |
| `800f04c0` | `LcsCalibComp` | 508 |  | `__floatsisf`, `__divsf3`, `__ltsf2`, `__addsf3` | `LscCalib` |
| `800f06bc` | `LscCalibRect2Pt` | 44 |  | — | `LscCalibFindFuncAttrib`, `LscCalibError`, `LscCalib` |
| `800f06e8` | `LscCalibSolve` | 2992 |  | `__floatsidf`, `__extendsfdf2`, `__muldf3`, `__adddf3`, `__ltdf2` +2 | `LscCalibFindFuncAttrib` |
| `800f1298` | `LscCalibFindFuncAttrib` | 1140 | Data: `bLscCalib4Corners`, `uiLscCalibStrength` | `LscCalibRect2Pt`, `LscCalibFindMaxP`, `LscCalibSolve`, `__truncdfsf2`, `__addsf3` +6 | `LscCalibFindCoeffs` |
| `800f170c` | `LscCalibError` | 432 |  | `LscCalibRect2Pt`, `LSC_function`, `__mulsf3`, `__fixsfsi` | `LscCalibErrorSum` |
| `800f18bc` | `LscCalibErrorSum` | 104 |  | `LscCalibError` | — |

## Ip/Lsc.c

11 functions, `800f1924` to `800f32b0`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800f1924` | `LscCalibFindCoeffs` | 344 | Texts: `Could not find monotonic increasing polynom` | `LscCalibFindFuncAttrib`, `OsSysHaltEx` | `LscCalib` |
| `800f1a7c` | `LscCalibFindShape` | 2684 |  | `__floatsidf`, `__muldf3`, `__fixdfsi`, `__adddf3`, `__subdf3` +3 | `LscCalib` |
| `800f24f8` | `LscScaleBase` | 92 |  | — | `LscScaleLut` |
| `800f2554` | `LscCalcSlope` | 176 |  | — | `LscScaleLut` |
| `800f2604` | `LscScaleLut` | 88 |  | `LscScaleBase`, `LscCalcSlope` | `StillOnSetLSCFilter`, `AppAdjustLscLut` |
| `800f265c` | `LscGetParamSize` | 8 | Always returns 812 | — | `LscConvertLut`, `SensorIppUpdateRequest`, `AppLoadLscLut` |
| `800f2664` | `SensorSetData` | 100 |  | `DcuConfig0` | `SensorCloseCustom`, `IsrStartOfFrame`, `SensorInit` |
| `800f26c8` | `LscConvertLut` | 384 |  | `LscGetParamSize`, `PoolAllocEx`, `PoolFreeEx` | `StillOnSetLSCFilter`, `AppConvertLscLut` |
| `800f2848` | `CreatePiecewiseLscLut` | 1436 | Data: `ulParamZLightLTable` | `__floatsidf`, `pow`, `__truncdfsf2`, `__floatsisf`, `__mulsf3` +6 | `CreateLscRes` |
| `800f2de4` | `CreateLscRes` | 1228 | Texts: `LSC: lsb difference:`. Data: `uiLscSensorHorizontalFieldNumber`, `uiLscCurveFitMethod` | `LscCalibFindMaxP`, `Log2`, `OsSysHaltEx`, `SensorGetCaps`, `__floatsisf` +5 | `LscCalib` |
| `800f32b0` | `LscCalib` | 1440 | Texts: `LSC: Sensor Horizontal Field Number = 0!!!`. Data: `uiLscSensorHorizontalFieldNumber`, `uiLscCurveFitMethod` | `memset`, `SensorGetCaps`, `PoolAllocEx`, `LscCalibAvg`, `LscCalibFindCenter` +16 | `StillCalibrationHandler` |

## Between Ip/Lsc.c and Ip/IpDebug.c

4 functions, `800f3850` to `800f3880`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800f3850` | `AppSetLscStrength` | 16 | Data: `uiLscCalibStrength` | — | `AppSetParamLong` |
| `800f3860` | `AppSetLsc4Corners` | 16 | Data: `bLscCalib4Corners` | — | `AppSetParamLong` |
| `800f3870` | `AppSetLscSensorHorizontalFieldNumber` | 16 | Data: `uiLscSensorHorizontalFieldNumber` | — | `AppSetParamLong` |
| `800f3880` | `AppSetLscCurveFitMethod` | 16 | Data: `uiLscCurveFitMethod` | — | `AppSetParamLong` |

## Ip/IpDebug.c

1 function, `800f3890` to `800f3890`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800f3890` | `IpDebugInit` | 68 | Data: `ppulRegisters` | `PoolCallocEx` | in a table: `sSectionInit` |

## Between Ip/IpDebug.c and Ip/Awb.c

6 functions, `800f38d4` to `800f44dc`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800f38d4` | `IpDebugGetBlockPtr` | 136 | Texts: `Error: IpDebugGetBlockPtr()`. Data: `ppulRegisters` | `Printf_B` | `AppSetParamLong`, `IpDebugGetRegister`, `IpDebugSetRegister` |
| `800f395c` | `IpDebugGetRegister` | 60 |  | `IpDebugGetBlockPtr` | `MonitorReadRegisterShadow` |
| `800f3998` | `IpDebugSetRegister` | 96 | Texts: `0x%x` | `IpDebugGetBlockPtr`, `Printf_B` | `MonitorWriteRegisterShadow` |
| `800f39f8` | `AwbUpdateScalers` | 672 | Data: `ulAwbSumWeight`, `ulAwbGRatio`, `ulAwbSumGr` +12 | — | `AwbProcessFrame` |
| `800f3c98` | `AwbProcessFrame` | 2116 | Data: `ulAwbSumWeight`, `ulAwbSumGb`, `ulAwbAverageG` +13 | `CPU_FlushDCacheRegion`, `AwbPreviewGetSampleLine`, `AwbCaptureGetSampleLine`, `AwbIsEnabled`, `AwbUpdateScalers` | `AwbCaptureProcess`, `AwbPreviewProcess` |
| `800f44dc` | `AwbCaptureProcess` | 412 | Data: `sAwb` | `AwbProcessFrame` | `StillHandleQuickPreviewFirstField`, `CaptureOnFileCreate` |

## Ip/Awb.c

1 function, `800f4678` to `800f4678`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800f4678` | `AwbPrepareCtcTable` | 1036 | Data: `ulAwbLutSizeGr`, `ulAwbLutSizeGb`, `uwAwbDLut` +3 | `PoolAllocEx`, `PoolFreeEx` | `AwbSetCtcPoints` |

## Between Ip/Awb.c and Ip/StabilizerC10.c

11 functions, `800f4a84` to `800f5444`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800f4a84` | `AwbSetCtcPoints` | 416 | Texts: `%d:(%d,%d)`, `R(%d,%d) B(%d,%d)`, `ulAwbLutSize(Gr,Gb) = (%d,%d)`. Data: `sAwb`, `ulAwbMaxGb`, `ulAwbLutSizeGr` +4 | `Printf_B`, `AwbPrepareCtcTable` | `StillOnSetCtcPoints`, `AwbInit` |
| `800f4c24` | `AwbSetGThresh` | 12 | Sets `uwAwbGThresh` | — | `AppSetParamLong` |
| `800f4c30` | `AwbSetSatThresh` | 12 | Sets `uwAwbSatThresh` | — | `AppSetParamLong` |
| `800f4c3c` | `StabilizerDrawRect` | 176 |  | — | — |
| `800f4cec` | `MotionLimit` | 32 |  | — | `ApsVideoStabilize`, `Filter`, `IfAdjustWindowOrigin` |
| `800f4d0c` | `GetFilterResult` | 80 |  | — | `ApsVideoStabilize`, `Filter` |
| `800f4d5c` | `HistogramAddElement` | 112 |  | — | `Stabilize`, `StabilizerAnalyzeMotion` |
| `800f4dcc` | `HistogramInit` | 36 |  | — | `Stabilize`, `StabilizerAnalyzeMotion` |
| `800f4df0` | `HistogramFindRegionPeaks` | 1096 |  | — | `Stabilize` |
| `800f5238` | `SortLrmeMeResults` | 524 |  | — | `Stabilize` |
| `800f5444` | `SetRobustness` | 212 |  | — | `Stabilize` |

## Ip/StabilizerC10.c

16 functions, `800f5518` to `800f8fd8`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800f5518` | `Stabilize` | 7068 | Texts: `Failed assertion '%s' at line %d of '%s'.`, `( psFineTargetPoint->pbyBufferIn >= psStabTarget…`, `( iMeReferenceStartX >= 0 ) && ( iMeReferenceSta…`. Data: `lLineBuffer` | `PathLrmeSetAttribute`, `PathSubmit`, `PathGo`, `PathWait`, `HistogramInit` +9 | `StabilizerGetMotion`, `ApsVideoStabilize`, `Filter` |
| `800f70b4` | `StabilizerContextCreate` | 60 |  | `PoolCallocEx` | `StillPreviewDistServMain`, `ApsVideoStabCreate`, `Filter` |
| `800f70f0` | `CreateCoarseFpxPath` | 480 |  | `memset`, `PathLrmeGetGeometry`, `PathCreate`, `PathLrmeSetAttribute` | `StabilizerContextAlloc` |
| `800f72d0` | `CreateCoarseMePath` | 404 |  | `memset`, `PathLrmeGetGeometry`, `PathCreate`, `PathLrmeSetAttribute` | `StabilizerContextAlloc` |
| `800f7464` | `CreateFineIpuPath` | 232 |  | `memset`, `PathCreate` | `StabilizerContextAlloc` |
| `800f754c` | `CreateFineFpxPath` | 300 |  | `memset`, `PathCreate`, `PathLrmeSetAttribute` | `StabilizerContextAlloc` |
| `800f7678` | `CreateFineMePath` | 524 |  | `memset`, `PathCreate`, `PathLrmeSetAttribute` | `StabilizerContextAlloc` |
| `800f7884` | `StabilizerCalculatePoolSize` | 280 |  | — | `StabilizerContextAlloc` |
| `800f799c` | `StabilizerReducedDcWindow` | 120 |  | — | `StabilizerGetActualDcWindow` |
| `800f7a14` | `StabilizerGetActualDcWindow` | 232 |  | `StabilizerReducedDcWindow` | `StabilizerContextAlloc` |
| `800f7afc` | `StabilizerContextAlloc` | 1568 | Texts: `Stabilzier - unsupported input format` | `OsSysHaltEx`, `StabilizerGetActualDcWindow`, `CreateCoarseFpxPath`, `CreateCoarseMePath`, `CreateFineIpuPath` +7 | `StabilizerGetMotion`, `ApsVideoStabilize`, `Filter` |
| `800f811c` | `StabilizerContextFree` | 832 |  | `PoolFreeEx`, `PoolDestroy`, `PathDestroy` | `StillPreviewDistServMain`, `ApsVideoStabDestroy`, `Filter` |
| `800f845c` | `StabilizerDefault` | 52 |  | — | `StabilizerGetMotion`, `ApsVideoStabCreate`, `CreateStabilizerFilter` |
| `800f8490` | `StabilizerSetParams` | 248 |  | `_tx_thread_interrupt_control` | `StabilizerGetMotion` |
| `800f8588` | `StabilizerAnalyzeMotion` | 2640 | Calls through a pointer | `__floatsidf`, `__muldf3`, `__adddf3`, `sqrt`, `__fixunsdfsi` +6 | `StabilizerGetMotion` |
| `800f8fd8` | `StabilizerGetMotion` | 948 | Texts: `DIST requires YUV of VGA size to run!`, `Stab: No memory`, `DIST requires at least %d YUV display buffers to…`. Data: `lLineBuffer` | `memset`, `OsSysHaltEx`, `StabilizerDefault`, `StabilizerContextAlloc`, `Printf_B` +7 | `StillPreviewDistServMain` |

## Between Ip/StabilizerC10.c and Ip/BrcFilter.c

2 functions, `800f938c` to `800f93b4`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800f938c` | `StabilizerGetDB8BufferSize` | 40 |  | — | `ApsVideoStabilize`, `Filter` |
| `800f93b4` | `IpGetVersion` | 100 | Texts: `Mar 11 2009`, `%s, %s`, `10:48:14` | `sprintf` | `AppGetCoachVersion` |

## Ip/BrcFilter.c

1 function, `800f9418` to `800f9418`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800f9418` | `Filter` | 2576 | Calls through a pointer | `memset`, `FilterIsActive`, `PinReceive`, `PoolAllocEx`, `MediaSampleInit` +6 | via pointer: `CreateBrcFilter` |

## Between Ip/BrcFilter.c and Os/Path/Ldc/LdcTrans.c

5 functions, `800f9e28` to `800f9f70`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `800f9e28` | `CreateBrcFilter` | 188 | Texts: `Out` | `FilterCreate`, `PinCreate` | `DirectMovieApiCreateRecorderGraph`, `DirectMovieApiCreateGStabilizerGraph`, `DirectMovieApiCreateTranscoderGraph` |
| `800f9ee4` | `IfSetBrcWindowSize` | 32 |  | — | `DirectMovieApiRecorderSetBrcWindowSize`, `DirectMovieApiGStabilizerSetBrcWindowSi…`, `DirectMovieApiTranscoderSetBrcWindowSize` |
| `800f9f04` | `IfSetBrcTool` | 24 |  | — | `GraphProc`, `GraphProc` |
| `800f9f1c` | `IfSetBrcAllowDuplicate` | 84 | Texts: `Enable`, `%s duplicate-frame tool`, `Disable` | `Printf_B` | `DirectMovieApiRecorderAllowDuplicateFra…`, `DirectMovieApiTranscoderAllowDuplicateF…` |
| `800f9f70` | `IfSetBrcAllowInsert` | 100 | Texts: `%s i-insertion tool`, `Enable`, `Disable` | `Printf_B` | `DirectMovieApiRecorderAllowInsert`, `DirectMovieApiTranscoderAllowInsert` |

## Os/Path/Ldc/LdcTrans.c

4 functions, `80108a7c` to `8010c21c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80108a7c` | `DFStartCalculation` | 616 | Texts: `No such operation type of LDC`, `leared event`, `Translator` +8 | `OsSysHaltEx`, `_tx_thread_create`, `PoolAllocEx` | `Go` |
| `80108ce4` | `LdcDfTranslatorVertical` | 6696 | Texts: `Not Enough memory` | `__divdi3`, `PoolAllocEx`, `CpuPreFetchStart`, `PoolFreeEx`, `CpuPreFetchStop` +3 | `LdcDfTranslatorCaller`, `PathLdcDfTranslate` |
| `8010a70c` | `LdcDfTranslatorCaller` | 6928 | Texts: `[LDCTRANS]Start`, `[LDCTRANS]Done`, `Not Enough memory` | `TimingMark`, `__divdi3`, `PoolAllocEx`, `CpuPreFetchStart`, `PoolFreeEx` +6 | via pointer: `DFStartCalculation` |
| `8010c21c` | `PathLdcDfTranslate` | 668 |  | `PoolCallocEx`, `PathGetLdcGeometry`, `PoolAllocEx`, `LdcDfTranslatorVertical`, `PoolFreeEx` | `DirectLDCMatrixDecompress` |

## Between Os/Path/Ldc/LdcTrans.c and Os/Path/ImageProcess.c

4 functions, `8010c4b8` to `8010dfbc`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8010c4b8` | `LdcScaleDfCreator` | 680 |  | `_tx_event_flags_set`, `_tx_thread_suspend_api` | via pointer: `DFStartCalculation` |
| `8010c760` | `ChromaticAberrationCalculation` | 4912 | Texts: `*** CA INPUTS ***`, `uiNormRatio;                = %d`, `lXcOrigin;                  = %d` +49. Data: `bIpuDebug` | `__divdi3`, `_tx_mutex_get`, `_tx_mutex_put`, `Printf_B` | `ScaleCalculation` |
| `8010da90` | `ChromaticAberrationSubImageCalc` | 1324 | Texts: `lXStartSubImage;          = %d`, `lYStartSubImage;          = %d`, `llCaRinit                 = %lld` +4. Data: `bIpuDebug` | `__divdi3`, `Printf_B` | `ScaleCalculation` |
| `8010dfbc` | `PathApplyCaStrengthToLut` | 196 |  | — | `ConvertImgProcStructToPathParam` |

## Os/Path/ImageProcess.c

4 functions, `8010e080` to `8010e52c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8010e080` | `PathImageProcessingGetDataSize` | 768 | Texts: `Error in PathImageProcessingGetDataSize(): Filte…`, `[ERR]: %s(%d): Invalid Filter - Filter(%…` | `Printf_B` | `PathImageProcessingCreate`, `AppImageProcessingCreate` |
| `8010e380` | `PathImageProcessingSetDefaults` | 248 |  | — | `PathImageProcessingCreate`, `PathSetImageProcessing` |
| `8010e478` | `PathImageProcessingCreate` | 180 | Data: `hSmallPathPool` | `PathImageProcessingGetDataSize`, `PathImageProcessingSetDefaults`, `PoolCallocEx` | `DrcLumaCorrection`, `DrcLowPassFilter`, `DrcFormatConvert`, `PathSetImageProcessing`, `Create` +22 |
| `8010e52c` | `PathImageProcessingDestroy` | 52 |  | `PoolFreeEx` | `PathSetImageProcessing`, `Create`, `Destroy`, `Destroy`, `PathCreateDefaultFilters` +4 |

## Between Os/Path/ImageProcess.c and Os/Path/Convert/ConvertPath.c

19 functions, `8010e560` to `8010ff54`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8010e560` | `PathGetImageProcessing` | 104 |  | — | `IfSetUserPath` |
| `8010e5c8` | `PathSetImageProcessing` | 1240 | Calls through a pointer | `_tx_mutex_get`, `PathImageProcessingCreate`, `memcpy`, `_tx_mutex_put`, `PathImageProcessingDestroy` +2 | `DrcLumaCorrection`, `DrcLowPassFilter`, `DrcFormatConvert`, `Create`, `Copy` +29 |
| `8010eaa0` | `PathImageProcessingEnable` | 144 |  | `CalculateGeometry` | `PathCreateDefaultFilters`, `CreateDcImage`, `StatisticsImageProcessUpdate`, `ImgProcessUpdateHq`, `DirectImageProcessing` +3 |
| `8010eb30` | `PathSetImageProcConf` | 1592 | Calls through a pointer | — | `DrcLumaCorrection`, `DrcLowPassFilter`, `DrcFormatConvert`, `PathFlipFrame`, `ConfigDownScalingPath` +19 |
| `8010f168` | `PathSetLsIps` | 96 |  | `CguUnitSetEnabled` | `WriteLuts` |
| `8010f1c8` | `PathLscIpsCalculateParameters` | 1592 | Texts: `****** IPS LENS SHADING *******`, `lHScale %d`, `lVScale %d` +6 | `_tx_thread_interrupt_control`, `Printf_B`, `__extendsfdf2`, `__floatsisf`, `__mulsf3` +5 | `PathSetLscParameters` |
| `8010f800` | `TranslateBrfWeightC9toC10` | 56 |  | — | `Go` |
| `8010f838` | `PathSetLscParameters` | 160 |  | `CguUnitSetEnabled`, `PathLscIpsCalculateParameters` | `PathCreateLensShadingFromResource` |
| `8010f8d8` | `PathCreateLensShadingFromResource` | 44 | Short; only call is to `PathSetLscParameters` | `PathSetLscParameters` | — |
| `8010f904` | `PathCreateIpuLensShadingFromResource` | 116 |  | — | `ConvertImgProcStructToPathParam` |
| `8010f978` | `IpuSetFilterModeStatus` | 376 | Calls through a pointer | — | — |
| `8010faf0` | `IpuGetFilterModeStatus` | 48 |  | — | — |
| `8010fb20` | `PathSubmit` | 280 |  | `BlemishPixelsCalculation`, `PathStatisticsSubmit`, `ScaleCalculation` | `DrcLumaCorrection`, `DrcLowPassFilter`, `DrcScaleImage`, `DrcScaleImageOld`, `DrcFormatConvert` +58 |
| `8010fc38` | `Create` | 128 | Data: `sPathProc`, `g_bPrintReg` | `memset`, `PathImageProcessingCreate`, `PathSetImageProcessing`, `PathImageProcessingDestroy` | via pointer: `ConvertPathInit` |
| `8010fcb8` | `Destroy` | 124 | Data: `sPathProc` | `PathImageProcessingDestroy` | via pointer: `ConvertPathInit` |
| `8010fd34` | `LsWrite64BitRegisterPair` | 52 |  | — | `LensShadingWriteRegisterBlock` |
| `8010fd68` | `LensShadingWriteRegisterBlock` | 364 |  | `LsWrite64BitRegisterPair` | `Go`, `ProgramSubImage` |
| `8010fed4` | `CaWrite35BitRegisterPair` | 128 |  | — | `ChromaticAberrationWriteRegisterBlock` |
| `8010ff54` | `ChromaticAberrationWriteRegisterBlock` | 740 |  | `IpConfigComponent`, `CaWrite35BitRegisterPair` | `Go`, `ProgramSubImage` |

## Os/Path/Convert/ConvertPath.c

1 function, `80110238` to `80110238`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80110238` | `Go` | 12412 | Texts: `Off`, `GC = %s`, `CM = %s` +19. Data: `pulRegisterArray`, `bAlwaysUpdate`, `_libc_data` +2 | `_tx_mutex_get`, `CguUnitSetEnabled`, `PowerSendData`, `PathGetGammaLutSize`, `fprintf` +8 | via pointer: `ConvertPathInit` |

## Between Os/Path/Convert/ConvertPath.c and Os/Path/Jpeg.c

24 functions, `801132b4` to `8011450c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `801132b4` | `Wait` | 64 | Data: `bUseRegisterArray`, `sPathProc` | — | via pointer: `ConvertPathInit` |
| `801132f4` | `IsrConvertDone` | 128 | Data: `hCurrActiveScalePath`, `txPathEvent`, `sPathProc` | `FnScaleDone`, `_tx_event_flags_set`, `_tx_isr_suspend` | `IsrConvertHqDone` |
| `80113374` | `Copy` | 948 | Data: `sPathProc` | `_tx_mutex_get`, `_tx_mutex_put`, `PathSetImageProcessing` | via pointer: `ConvertPathInit` |
| `80113728` | `ConvertPathInit` | 168 | Data: `sPathProc` | `_tx_isr_register`, `_tx_isr_unmask` | `PathInit` |
| `801137d0` | `BlemishPixelsCalculation` | 1116 |  | — | `PathSubmit`, `FnScaleDone` |
| `80113c2c` | `QtConvert` | 156 | Data: `uwInvZigZag` | — | `PathSetJpeg`, `Create` |
| `80113cc8` | `Create` | 176 |  | — | via pointer: `DebugModeInit` |
| `80113d78` | `Destroy` | 8 | Always returns 1 | — | via pointer: `DebugModeInit` |
| `80113d80` | `Go` | 524 | Texts: `Custom Sensor start` | `memset`, `CguUnitSetEnabled`, `DcuClientOpen`, `DcuClientSet`, `DcuClientSubmit` +9 | via pointer: `DebugModeInit` |
| `80113f8c` | `Wait` | 56 |  | `CguUnitSetEnabled`, `DcuClientClose` | via pointer: `DebugModeInit` |
| `80113fc4` | `Copy` | 8 | Always returns 1 | — | via pointer: `DebugModeInit` |
| `80113fcc` | `DebugModeInit` | 88 | Data: `sPathProc` | — | `PathInit` |
| `80114024` | `PathDebugSetSensorParams` | 60 |  | — | — |
| `80114060` | `PathSetJpeg` | 100 |  | `QtConvert` | — |
| `801140c4` | `PathGetCodeSize` | 44 |  | — | `ApsCmpGetCodeSizeBySf`, `PathJpegCondense`, `DirectCompress`, `StillImageCompressStripStart`, `StillCreateFile` +1 |
| `801140f0` | `PathGetActivity` | 56 |  | — | — |
| `80114128` | `PathSetJpegMbcv` | 12 |  | — | `PathJpegCondense`, `StillImageCompressStripStart`, `StillCreateFile` |
| `80114134` | `PathSetJpegFlags` | 160 |  | `PathSetLdcFlags` | `DrcPreFullProcess`, `DrcProcessImage`, `StillImageCompressStripStart`, `StillCreateFile`, `ApsJpegCreateCodeGo` |
| `801141d4` | `PathGetJpegFlags` | 20 |  | — | — |
| `801141e8` | `PathJpegCondense` | 348 |  | `PathSetJpegMbcv`, `PathGo`, `PathWait`, `PathGetCodeSize` | `ApsJpegCreateCodeWait` |
| `80114344` | `PathGetJpegEstimatedTime` | 44 | Short; only call is to `JpegTimeCalculations` | `JpegTimeCalculations` | `PathSetJpegMinTime` |
| `80114370` | `PathSetJpegMinTime` | 368 | Data: `gulChipFreq` | `PathGetJpegEstimatedTime` | `StillImageCompressStripStart`, `ApsJpegCreateCodeGo`, `StillCaptureFrame` |
| `801144e0` | `PathJpegSetCodeBuffer` | 44 |  | — | `StillImageCompressStripStart`, `StillCreateFile` |
| `8011450c` | `PathJpegSetImageBuffer` | 108 |  | — | `DrcPreFullProcess`, `DrcProcessImage`, `StillCreateFile` |

## Os/Path/Jpeg.c

1 function, `80114578` to `80114578`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80114578` | `PathSetHuffmanTables` | 368 |  | `PoolAllocEx`, `memcpy` | `ApsJpegDecode`, `ApsJpegCreateCodeGo` |

## Between Os/Path/Jpeg.c and Os/Path/ConvertHQ/FlowCalculations.c

47 functions, `801146e8` to `80115cf4`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `801146e8` | `PathFreezeBlock` | 16 |  | — | `StillImageCompressStripStart` |
| `801146f8` | `PathResetFreeze` | 88 | Data: `sPathProc` | — | `StillImageCompressStripStart` |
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
| `80114da0` | `CnfSetSwitches` | 20 | Short; only call is to `CnfEncodeSubRegisters` | `CnfEncodeSubRegisters` | `CalcRegistersByGeometry` |
| `80114db4` | `CnfSetGreySwitches` | 12 |  | — | `CalcRegistersByGeometry` |
| `80114dc0` | `CnfSetGcsSwitches` | 324 |  | `CnfEncodeSubRegisters` | `CalcRegistersByGeometry` |
| `80114f04` | `CnfSetCdcBlendSwitches` | 88 |  | `CnfEncodeSubRegisters` | `CnfSetDefaults` |
| `80114f5c` | `CnfSetDefaults` | 232 |  | `CnfSetCdcBlendSwitches` | `CalcRegistersByGeometry` |
| `80115044` | `EeynfEncodeSubRegisters` | 308 |  | — | `EeynfSetYnfLinearBlend`, `EeynfSetCntDC`, `EeynfSetSwitches`, `EeynfSetDefaults`, `EeynfSetYnfSwitches` |
| `80115178` | `EeynfSetYnfLinearBlend` | 180 |  | `EeynfEncodeSubRegisters` | `EeynfSetDefaults`, `CalcRegistersByGeometry` |
| `8011522c` | `EeynfSetMainSwitches` | 48 |  | — | `CalcRegistersByGeometry` |
| `8011525c` | `EeynfSetCntDC` | 64 |  | `EeynfEncodeSubRegisters` | `CalcRegistersByGeometry` |
| `8011529c` | `EeynfSetSwitches` | 8 | Short; only call is to `EeynfEncodeSubRegisters` | `EeynfEncodeSubRegisters` | `CalcRegistersByGeometry` |
| `801152a4` | `EeynfSetDefaults` | 180 |  | `EeynfSetYnfLinearBlend`, `EeynfEncodeSubRegisters` | `CalcRegistersByGeometry` |
| `80115358` | `EeynfSetYnfSwitches` | 36 |  | `EeynfEncodeSubRegisters` | `CalcRegistersByGeometry` |
| `8011537c` | `EeynfSetEeSwitches` | 16 |  | — | `CalcRegistersByGeometry` |
| `8011538c` | `EeynfSetEeCoefficients` | 68 |  | — | `CalcRegistersByGeometry` |
| `801153d0` | `EeynfSetEeLimits` | 28 |  | — | `CalcRegistersByGeometry` |
| `801153ec` | `EeynfSetZLightNrBlendLut` | 76 |  | — | `CalcRegistersByGeometry` |
| `80115438` | `EeynfSetEeScale` | 156 | Data: `pbyBlendLut45` | — | `CalcRegistersByGeometry` |
| `801154d4` | `DrcEncodeSubRegisters` | 368 |  | — | `DrcSetMainSwitches`, `DrcSetDefaults`, `DrcSetPass1Regs`, `DrcSetPass2Regs`, `DrcSetPass3PosRegs` +3 |
| `80115644` | `DrcSetMainSwitches` | 32 | Short; only call is to `DrcEncodeSubRegisters` | `DrcEncodeSubRegisters` | `DrcSetPass2Regs`, `DrcSetFinalPathRegisters` |
| `80115664` | `DrcSetDefaults` | 280 |  | `DrcEncodeSubRegisters` | `CreateDrcFinal`, `ThrInternalGo` |
| `8011577c` | `DrcSetPass1Regs` | 64 |  | `DrcEncodeSubRegisters` | `ThrInternalGo` |
| `801157bc` | `SetDrcPass2Switches` | 120 |  | `CylpfSetLumaSwitches`, `CylpfSetChromaSwitches`, `CylpfEncodeSubRegisters` | `ThrInternalGo` |
| `80115834` | `DrcSetPass2Regs` | 108 |  | `DrcSetMainSwitches`, `DrcEncodeSubRegisters` | `ThrInternalGo` |
| `801158a0` | `DrcSetPass3PosRegs` | 56 |  | `DrcEncodeSubRegisters` | `DrcSetFinalPathRegisters` |
| `801158d8` | `DrcSetPass3NegRegs` | 32 |  | `DrcEncodeSubRegisters` | `DrcSetFinalPathRegisters` |
| `801158f8` | `DrcSetPass3PosBlendingRegs` | 272 |  | `DrcEncodeSubRegisters` | `DrcSetFinalPathRegisters` |
| `80115a08` | `DrcSetPass3NegBlendingRegs` | 272 |  | `DrcEncodeSubRegisters` | `DrcSetFinalPathRegisters` |
| `80115b18` | `DrcSetFinalPathRegisters` | 344 |  | `DrcSetPass3PosRegs`, `DrcSetPass3PosBlendingRegs`, `DrcSetPass3NegRegs`, `DrcSetPass3NegBlendingRegs`, `DrcSetMainSwitches` | `CreateDrcFinal` |
| `80115c70` | `FindZlightGainLimit` | 132 | Texts: `------- uiMax: %d`, `------- uiResult: %d` | `Printf_B` | `CalcRegistersByGeometry` |
| `80115cf4` | `CylpfCheckFilterSize` | 172 |  | — | `CalcRegistersByGeometry`, `CalcC10CylpfRegisters`, `CalculateGeometry` |

## Os/Path/ConvertHQ/FlowCalculations.c

2 functions, `80115da0` to `801171ac`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80115da0` | `CalcRegistersByGeometry` | 5132 | Texts: `Luma filtering strength %d is not supported yet!…`, `System halted: filtering strength is not support…`, `Invalied ZLight Gain limit parameter`. Data: `pbyBlendLut45`, `pbyBlendLut63`, `pbyBlendLut54` | `CnfSetDefaults`, `CylpfSetDefaults`, `EeynfSetDefaults`, `CylpfCheckFilterSize`, `EeynfSetYnfLinearBlend` +21 | `ThrInternalGo` |
| `801171ac` | `CalcC10CylpfRegisters` | 564 | Texts: `Luma filtering strength %d is not supported yet!…`, `System halted: filtering strength is not support…`, `FILTER SIZE MUST NOT BE GREATER THEN 5` | `CylpfCheckFilterSize`, `Printf_B`, `OsSysHaltEx`, `CylpfSetLumaSwitches`, `CylpfSetChromaSwitches` | — |

## Between Os/Path/ConvertHQ/FlowCalculations.c and Os/Path/Ldc.c

8 functions, `801173e0` to `80118244`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `801173e0` | `LdcPrepareBufferFromBasic` | 392 |  | `memcpy` | `PathSetLdcTimeStampCfg` |
| `80117568` | `LdcPrepareBufferFromAlphaMap` | 212 |  | — | `PathSetLdcTimeStampCfg` |
| `8011763c` | `PathGetLdcGeometry` | 2656 | Texts: `LDC - Not enough memory` | `__divdi3`, `PoolAllocEx`, `PoolFreeEx`, `Printf_B` | `LdcProcessImage`, `PathLdcDfTranslate`, `StillPreviewDistServMain`, `StillPreviewLDCCalc`, `StillStreamSetSensorWindow` +5 |
| `8011809c` | `PathSetLdcDistortionFunction` | 108 |  | `LdcGetPath` | `LdcProcessImage`, `StillPreviewDistServMain`, `StillPreviewLDCMain`, `StillLDCMain`, `StillHandleQuickPreview` +5 |
| `80118108` | `PathSetLdcScale` | 44 | Short; only call is to `LdcGetPath` | `LdcGetPath` | — |
| `80118134` | `PathSetLdcGAFunction` | 112 |  | `LdcGetPath` | — |
| `801181a4` | `PathSetLdcDigitalZoomWindow` | 160 |  | `LdcGetPath` | `LdcProcessImage`, `StillPreviewDistServMain`, `StillPreviewLDCMain`, `StillLDCMain`, `StillHandleQuickPreview` +5 |
| `80118244` | `PathSetLdcFlags` | 268 |  | `LdcGetPath` | `PathSetJpegFlags` |

## Os/Path/Ldc.c

3 functions, `80118350` to `80118440`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80118350` | `PathSetLdcSubImageHeight` | 140 | Texts: `SubImage height is not a multiple of the format …` | `LdcGetPath`, `OsSysHaltEx` | — |
| `801183dc` | `PathSetLdcTimeStampEnable` | 100 | Texts: `Failed assertion '%s' at line %d of '%s'.`, `NULL != psLdcPath->sTimeStampFormattedBuffer.pby…` | `LdcGetPath`, `__assfail` | `StillImageCompressStripStart` |
| `80118440` | `PathSetLdcTimeStampCfg` | 876 | Texts: `Failed assertion '%s' at line %d of '%s'.`, `0 == (psTimeStamp->uiHeight % 8)`, `0 == (psTimeStamp->uiWidth % 16)` +8. Data: `lLineBuffer`, `ubAeFlashWindowMask` | `LdcGetPath`, `PoolReallocEx`, `LdcPrepareBufferFromAlphaMap`, `CPU_FlushDCache`, `__assfail` +2 | `StillImageCompressStripStart` |

## Os/Path/Rotate/RotatePath.c

2 functions, `801187ac` to `80118ba4`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `801187ac` | `Create` | 1016 | Data: `PtpCheckFileMatch` | `PoolAllocEx` | via pointer: `RotatePathInit` |
| `80118ba4` | `Destroy` | 48 | Short; only call is to `PoolFreeEx` | `PoolFreeEx` | via pointer: `RotatePathInit` |

## Between Os/Path/Rotate/RotatePath.c and Os/Path/Statistics/StatisticsPath.c

9 functions, `80118bd4` to `8011976c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80118bd4` | `Go` | 132 | Data: `hIsrPath` | `DcuClientOpen`, `CguUnitSetEnabled` | via pointer: `RotatePathInit` |
| `80118c58` | `Wait` | 88 |  | `DcuClientStop`, `DcuClientClose`, `CguUnitSetEnabled` | via pointer: `RotatePathInit` |
| `80118cb0` | `IsrRotateDone` | 420 | Data: `iSubBlock.0`, `hIsrPath`, `txPathEvent` +1 | `DcuClientSet`, `DcuClientSubmit`, `DcuClientStart`, `_tx_event_flags_set`, `_tx_isr_suspend` | via pointer: `RotatePathInit` |
| `80118e54` | `Copy` | 8 | Always returns 1 | — | via pointer: `RotatePathInit` |
| `80118e5c` | `RotatePathInit` | 168 | Data: `sPathProc` | `_tx_isr_register`, `_tx_isr_unmask` | `PathInit` |
| `80118f04` | `InitViewModeRegisters` | 1704 |  | `CguUnitSetEnabled` | `PathStatisticsSetOperationMode` |
| `801195ac` | `StatisticsPathDcuConfigOverride` | 12 | Sets `bDcuConfigAllowableOverride` | — | `StopStatOperation` |
| `801195b8` | `StatisticsPathDcuSubmit` | 436 | Texts: `DcuStatus:%d%d, %08x, ovr %d`, `DcuLatch: Stat:%d,%d,%d`. Data: `sStatisticsDcuLatch`, `bDcuConfigAllowableOverride`, `bIpsAborted` | `DcuClientGetStatus`, `TimingMarkF`, `DcuClientSet`, `DcuClientSubmit`, `DcuClientStart` | `Go` |
| `8011976c` | `Create` | 240 | Data: `gsStatisticsConsts` | `PathStatisticsSetDivisionsNum` | via pointer: `StatisticsPathInit` |

## Os/Path/Statistics/StatisticsPath.c

25 functions, `8011985c` to `8011ba8c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8011985c` | `PathStatisticClearGeometry` | 184 |  | `PoolFreeEx` | `Destroy`, `PathStatisticsSetDivisionsNum` |
| `80119914` | `Destroy` | 124 |  | `PathStatisticClearGeometry`, `PoolFreeEx` | via pointer: `StatisticsPathInit` |
| `80119990` | `ClearHistLut` | 40 | Data: `bHistInit` | — | `IsrHistogram`, `Go` |
| `801199b8` | `Wait` | 380 | Data: `bClientsOpened`, `bDcSwAbort`, `bIpsClockIsOn` +1 | `DcuClientStop`, `DcuClientClose`, `_tx_event_flags_set`, `CguUnitSetEnabled` | via pointer: `StatisticsPathInit` |
| `80119b34` | `HandleInterrupt` | 1188 | Texts: `[Statistics] - Client %d`, `INTRPT stat: %d done: %d`, `next intrp at: %d` +2. Data: `uiActivePath`, `psCurrPath`, `sStatCount` +4 | `TimingMarkF`, `_tx_event_flags_set`, `DcuClientGetStatus`, `DcuClientSet`, `DcuClientSubmit` +1 | `IsrDci`, `IsrAe`, `IsrAwb1`, `IsrAwb2`, `IsrAf` |
| `80119fd8` | `IsrDci` | 8 | Short; only call is to `HandleInterrupt` | `HandleInterrupt` | via pointer: `StatisticsPathInit` |
| `80119fe0` | `IsrAe` | 8 | Short; only call is to `HandleInterrupt` | `HandleInterrupt` | via pointer: `StatisticsPathInit` |
| `80119fe8` | `IsrAwb1` | 8 | Short; only call is to `HandleInterrupt` | `HandleInterrupt` | via pointer: `StatisticsPathInit` |
| `80119ff0` | `IsrAwb2` | 8 | Short; only call is to `HandleInterrupt` | `HandleInterrupt` | via pointer: `StatisticsPathInit` |
| `80119ff8` | `IsrAf` | 8 | Short; only call is to `HandleInterrupt` | `HandleInterrupt` | via pointer: `StatisticsPathInit` |
| `8011a000` | `Copy` | 8 | Always returns 1 | — | via pointer: `StatisticsPathInit` |
| `8011a008` | `DcGetSampleLine` | 308 | Data: `uiActivePath`, `psCurrPath`, `sStatState` +2 | `_tx_event_flags_get` | `PathStatisticsDcSwProcess` |
| `8011a13c` | `PathStatisticsDcSwProcess` | 548 | Data: `bDcSwAbort`, `uiActivePath`, `psCurrPath` +1 | `_tx_event_flags_get`, `DcGetSampleLine`, `memcpy` | via pointer: `Go` |
| `8011a360` | `StatisticsPathInit` | 468 | Data: `sStatisticsDcuLatch`, `sStatState`, `sStatCount` +8 | `memset`, `_tx_isr_register`, `_tx_isr_unmask` | `PathInit` |
| `8011a534` | `MinimumAndMaximumOfArray` | 60 |  | — | `FindOptimalInputWindow` |
| `8011a570` | `FindOptimalInputWindow` | 772 |  | `MinimumAndMaximumOfArray` | `PathStatisticsSubmit` |
| `8011a874` | `FindOptimalWinNum` | 168 | Texts: `FindOptimalWinNum: wrong window sizes` | `Printf_B` | `SetActualGeometry` |
| `8011a91c` | `SetActualGeometry` | 624 | Data: `gsStatisticsConsts` | `FindOptimalWinNum` | `PathStatisticsSubmit` |
| `8011ab8c` | `SetOutputGeometry` | 872 |  | — | `PathStatisticsSubmit` |
| `8011aef4` | `PathStatisticsSubmit` | 2396 | Texts: `uiFrameWidth %d`, `uiFrameHeight %d`, `uiWidth %d` +8. Data: `gsStatisticsConsts` | `FindOptimalInputWindow`, `TimingMarkF`, `TimingMark`, `SetActualGeometry`, `SetOutputGeometry` | `PathSubmit`, `ThrDivisionHandler` |
| `8011b850` | `CopyHistLut` | 116 | Texts: `NO BUFFER`. Data: `_libc_data` | `fwrite` | `IsrHistogram` |
| `8011b8c4` | `IsrHistogram` | 160 | Texts: `<HIST_ISR %d>`. Data: `uiActivePath`, `psCurrPath`, `txPathEvent` | `TimingMarkF`, `CopyHistLut`, `_tx_event_flags_set`, `ClearHistLut` | via pointer: `StatisticsPathInit` |
| `8011b964` | `StatisticsGetNumOfSamples` | 168 | Data: `sGuidWhiteBalanceVariance` | — | `PathStatisticsSetInterruptFrequency` |
| `8011ba0c` | `PathStatisticCreateITuneResultBuffer` | 128 |  | `PoolAllocEx`, `memset` | `StillCaptureAllocEmulationBuffer` |
| `8011ba8c` | `PathStatisticFreeITuneResultBuffer` | 108 |  | `PoolFreeEx` | `StillCaptureAllocEmulationBuffer` |

## Between Os/Path/Statistics/StatisticsPath.c and Os/Path/Statistics.c

10 functions, `8011baf8` to `8011e250`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8011baf8` | `StatisticCalculateWinSizes` | 84 |  | — | `PathStatisticITuneResultFillBuffer` |
| `8011bb4c` | `PathStatisticITuneResultFillBuffer` | 1104 | Data: `sGuidDc`, `sGuidHistogram`, `sGuidExposure` +2 | `StatisticCalculateWinSizes` | `StillImageTuneStatistics` |
| `8011bf9c` | `WriteLuts` | 464 | Texts: `LS = Off`, `Off`, `LS = %s` | `PowerSendData`, `PathSetLsIps` | `Go`, `IsrStatisticsDone` |
| `8011c16c` | `Go` | 7128 | Texts: `ThrDivisionHandler`, `uiSubmitToPath: %d`, `PathStatisticsDcSwProcess` +53. Data: `bIpsClockIsOn`, `bTurnVbOff`, `uiLastSubmitted` +12 | `OsThreadCreateEx`, `TimingMarkF`, `OsThreadCreateExSilent`, `PowerSendData`, `StatisticsPathDcuSubmit` +11 | `ThrDivisionHandler` |
| `8011dd44` | `ThrDivisionHandler` | 204 | Data: `psCurrPath`, `txPathEvent`, `uiActivePath` +1 | `_tx_event_flags_get`, `PathStatisticsSubmit`, `Go` | via pointer: `Go` |
| `8011de10` | `IsrStatisticsDone` | 436 | Texts: `IPS working end`, `--- ignoring interrupt ---`, `ISR, changed path to: %d` +2. Data: `uiActivePath`, `psCurrPath`, `bTurnVbOff` +3 | `TimingMarkF`, `_tx_event_flags_set`, `TimingMark`, `WriteLuts` | via pointer: `StatisticsPathInit` |
| `8011dfc4` | `PathStatisticsEnable` | 56 |  | — | `StopStatOperation`, `CreateDcImage`, `StatisticsStart`, `StatisticsInit`, `StatisticsActivatePlayback` +5 |
| `8011dffc` | `PathStatisticsChannelSelect` | 28 |  | — | `StopStatOperation`, `CreateDcImage`, `StillImageTuneStatistics` |
| `8011e018` | `PathStatisticsSetGeometry` | 568 | Calls through a pointer | — | `StopStatOperation`, `CreateDcImage`, `StatisticsActivatePlayback`, `StatisticsActivateCapture`, `StatisticsActivate` +2 |
| `8011e250` | `PathStatisticsGetGeometry` | 564 | Calls through a pointer | — | `StopStatOperation`, `StatisticsActivatePlayback`, `StatisticsActivateCapture`, `StatisticsFillDcInfo`, `StatisticsActivate` +2 |

## Os/Path/Statistics.c

25 functions, `8011e484` to `8011f0d8`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8011e484` | `PathStatisticsSetDivisionsNum` | 380 | Texts: `Too many Divisions` | `PathStatisticClearGeometry`, `PoolAllocEx`, `OsSysHaltEx` | `Create` |
| `8011e600` | `PathStatisticsActivateFifo` | 104 | Texts: `Activate FIFO:` | `Printf_B` | — |
| `8011e668` | `PathStatisticsAbortEventClear` | 48 | Short; only call is to `_tx_event_flags_set`. Data: `txPathEvent` | `_tx_event_flags_set` | `StatisticsActivatePlayback`, `StatisticsActivateCapture`, `StatisticsActivate` |
| `8011e698` | `PathStatisticsDoneEventsClear` | 48 | Short; only call is to `_tx_event_flags_set`. Data: `txPathEvent` | `_tx_event_flags_set` | `StopStatOperation`, `PathAbort` |
| `8011e6c8` | `PathStatisticsWait` | 672 | Data: `txPathEvent`, `sStatState`, `sStatCount` | `_tx_event_flags_get`, `_tx_event_flags_set` | `StatisticsRead`, `SensorAe` |
| `8011e968` | `PathStatisticsSetInterruptFrequency` | 172 |  | `StatisticsGetNumOfSamples` | — |
| `8011ea14` | `PathStatisticsParamsGetDataSize` | 212 | Texts: `Error in PathStatisticsParamsGetDataSize(): Filt…` | `Printf_B` | `PathStatisticsParamsCreate` |
| `8011eae8` | `PathStatisticsParamsCreate` | 152 |  | `PathStatisticsParamsGetDataSize`, `PoolAllocEx` | `PathStatisticsSetParams`, `CreateDcImage`, `ApsStatisticsConvertParamsStructToPathP…`, `ActivaeStatisticsAwb2` |
| `8011eb80` | `PathStatisticsParamsDestroy` | 52 |  | `PoolFreeEx` | `PathStatisticsSetParams`, `CreateDcImage` |
| `8011ebb4` | `PathStatisticsSetParams` | 472 | Texts: `PathStatisticsSetParams psHdr is NULL!!!!!`. Data: `lLineBuffer` | `_tx_mutex_get`, `memcpy`, `PathStatisticsParamsDestroy`, `PathStatisticsParamsCreate`, `_tx_mutex_put` +1 | `CreateDcImage`, `StatisticsInit`, `StatisticsImageProcessUpdate`, `ActivaeStatisticsAwb2`, `StillImageTuneStatistics` |
| `8011ed8c` | `PathStatisticsGetParams` | 16 |  | — | `StatisticsActivate` |
| `8011ed9c` | `PathStatisticsSetOperationMode` | 184 |  | `CguUnitSetEnabled`, `InitViewModeRegisters` | `StatisticsStop`, `StatisticsActivate` |
| `8011ee54` | `PathStatisticsGetOperationMode` | 28 |  | — | — |
| `8011ee70` | `PathSetParams` | 152 |  | — | `CreateDcImage`, `StatisticsActivatePlayback`, `StatisticsActivateCapture`, `StatisticsActivate` |
| `8011ef08` | `PathStatisticsSetAcquireState` | 32 | Data: `sStatState` | — | `StatisticsStart`, `StatisticsRead`, `SensorAe` |
| `8011ef28` | `PathStatisticsSetInterruptState` | 32 | Data: `sStatState` | — | `StatisticsStart`, `StillImageTuneStatistics` |
| `8011ef48` | `PathStatisticsSetProgramState` | 32 | Data: `sStatState` | — | `StatisticsStart`, `StatisticsActivateCapture`, `StatisticsActivate`, `StillImageTuneStatistics` |
| `8011ef68` | `PathStatisticsIppIpsSyncEnable` | 56 |  | — | `StatisticsStop`, `StatisticsStart` |
| `8011efa0` | `PathStatisticsWriteIpsGcLut` | 96 |  | `CguUnitSetEnabled` | `SensorUpdateIppGamma` |
| `8011f000` | `PathStatisticsReset` | 76 |  | `CguUnitSetEnabled` | — |
| `8011f04c` | `PathStatisticsStop` | 80 |  | `CguUnitSetEnabled` | — |
| `8011f09c` | `PathStatisticAbort` | 36 | Data: `bIpsAborted` | — | `StopStatOperation`, `Wait` |
| `8011f0c0` | `PathStatisticSetAbortFlag` | 12 | Sets `bIpsAborted` | — | `SensorStop` |
| `8011f0cc` | `PathStatisticIsAborted` | 12 | Returns `bIpsAborted` | — | `SensorUpdateIppGamma` |
| `8011f0d8` | `StopStatOperation` | 928 | Texts: `RunResetPath - START`, `RunResetPath - Before PathWait`, `RunResetPath - END`. Data: `txPathEvent` | `CguUnitSetEnabled`, `PathStatisticAbort`, `memset`, `TimingMark`, `PathCreate` +15 | `StatisticsStop` |

## Between Os/Path/Statistics.c and Os/Path/Jpeg/JpegPath.c

5 functions, `8011f478` to `8011f548`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8011f478` | `IpsNextFrameIsDummy` | 16 | Short; only call is to `TimingMark`. Texts: `Turn on IPS dummy` | `TimingMark` | — |
| `8011f488` | `IpsDummyReset` | 8 | Empty: does nothing | — | `StatisticsStart` |
| `8011f490` | `IpsVbMode` | 176 | Texts: `SET IPS VB = %d`. Data: `bTurnVbOff` | `CguUnitSetEnabled`, `TimingMarkF` | — |
| `8011f540` | `PathGetJpegImageLineOffset` | 8 | Always returns 0 | — | `DirectDecompressEx`, `ApsJpegDecode` |
| `8011f548` | `PathGetJpegCodeSafetyMargin` | 8 | Always returns 0 | — | `ApsJpegLoad`, `ApsTiffLoad` |

## Os/Path/Jpeg/JpegPath.c

11 functions, `8011f550` to `80120ad4`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8011f550` | `Create` | 752 | Texts: `Failed assertion '%s' at line %d of '%s'.`, `(psImageFrame->uiHeight != 0) && (psImageFrame->…`. Data: `sPathProc` | `__assfail`, `QtConvert`, `memset` | via pointer: `JpegPathInit` |
| `8011f840` | `Destroy` | 72 | Data: `sPathProc` | — | via pointer: `JpegPathInit` |
| `8011f888` | `JpegTimeCalculations` | 416 | Data: `gulChipFreq` | `__udivdi3` | `PathGetJpegEstimatedTime`, `Go` |
| `8011fa28` | `Go` | 3648 | Texts: `Failed assertion '%s' at line %d of '%s'.`, `iTmp >= 0`. Data: `sPathProc`, `isrJpegFreeze`, `lLineBuffer` | `PathSetCodecOwnerId`, `DcuClientOpen`, `CguUnitSetEnabled`, `IpConfigComponent`, `LoadVlmTables` +11 | via pointer: `JpegPathInit` |
| `80120868` | `IsrJpegDone` | 128 | Data: `sPathProc`, `txPathEvent`, `isrJpegFreeze` | `TimerDeactivate`, `_tx_event_flags_set`, `_tx_isr_suspend` | via pointer: `JpegPathInit` |
| `801208e8` | `IsrJpegFreeze` | 64 | Data: `sPathProc`, `txPathEvent`, `isrJpegFreeze` | `TimerDeactivate`, `_tx_event_flags_set`, `_tx_isr_suspend` | via pointer: `JpegPathInit` |
| `80120928` | `IsrJpegSubImage` | 64 | Data: `sPathProc`, `txPathEvent`, `isrJpegSubImage` | `TimerDeactivate`, `_tx_event_flags_set`, `_tx_isr_suspend` | via pointer: `JpegPathInit` |
| `80120968` | `JpegTimeOut` | 64 | Data: `txPathEvent`, `sPathProc`, `isrJpegSubImage` | `_tx_event_flags_set`, `_tx_isr_suspend` | via pointer: `JpegPathInit` |
| `801209a8` | `Copy` | 8 | Always returns 1 | — | via pointer: `JpegPathInit` |
| `801209b0` | `JpegPathInit` | 292 | Texts: `JpegTimeOut`. Data: `sPathProc`, `isrJpegSubImage`, `isrJpegFreeze` | `_tx_isr_register`, `TimerCreate`, `_tx_isr_unmask` | `PathInit` |
| `80120ad4` | `Wait` | 2540 | Texts: `JPEG timeout 0x%X 0x%X!`, `JPEG error 0x%x!`. Data: `sPathProc`, `byLocalQtY`, `byLocalQtC` | `TimerDeactivate`, `CguUnitSetEnabled`, `memset`, `PoolCallocEx`, `PathCreate` +9 | via pointer: `JpegPathInit` |

## Between Os/Path/Jpeg/JpegPath.c and Os/Path/Lrme.c

1 function, `801214c0` to `801214c0`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `801214c0` | `PathSetMvGain` | 12 |  | — | `StabilizerGetMotion` |

## Os/Path/Lrme.c

1 function, `801214cc` to `801214cc`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `801214cc` | `LrmeChooseSearchType` | 672 | Texts: `No legal LRME search type was found !!!`, `Failed assertion '%s' at line %d of '%s'.` | `Printf_B`, `__assfail` | `PathGetLrmeGeomtry` |

## Between Os/Path/Lrme.c and Os/Path/Scale/ImageConfigC10.c

6 functions, `8012176c` to `80121fc0`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8012176c` | `PathLrmeSetAttribute` | 416 | Calls through a pointer | — | `Filter`, `Stabilize`, `CreateCoarseFpxPath`, `CreateCoarseMePath`, `CreateFineFpxPath` +2 |
| `8012190c` | `PathLrmeSetBatch` | 16 |  | — | `Stabilize` |
| `8012191c` | `PathLrmeGetGeometry` | 540 | Calls through a pointer | — | `Filter`, `CreateCoarseFpxPath`, `CreateCoarseMePath`, `Go` |
| `80121b38` | `CalculateInterlaceJump` | 608 |  | — | `CalcBufferParams`, `MmuCalculations` |
| `80121d98` | `CalcBufferParams` | 552 |  | `__udivdi3`, `CalculateInterlaceJump` | `MmuCalculations`, `ScaleCalculation` |
| `80121fc0` | `GetIsuMaxDAndWeight` | 256 |  | — | `ScaleCalculationY`, `ScaleCalculation` |

## Os/Path/Scale/ImageConfigC10.c

6 functions, `801220c0` to `80126bbc`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `801220c0` | `ScaleCalculationY` | 3808 | Texts: `BAD SCALE!!!!!!!!!!!!!!!!!!`, `Failed assertion '%s' at line %d of '%s'.` | `__udivdi3`, `Printf_B`, `GetIsuMaxDAndWeight`, `__assfail` | `ScaleCalculation` |
| `80122fa0` | `MmuCalculations` | 3564 | Texts: `Failed assertion '%s' at line %d of '%s'.`. Data: `lLineBuffer` | `CalcBufferParams`, `CalculateInterlaceJump`, `__udivdi3`, `__assfail` | `ScaleCalculation` |
| `80123d8c` | `DcndScalerCalculation` | 2568 | Data: `byGlobalVerScale` | `__udivdi3` | `ScaleCalculation` |
| `80124794` | `LensShadingCalculation` | 8320 | Texts: `***** lut address: 0x%x`. Data: `bIpuDebug` | `__floatsisf`, `__mulsf3`, `__fixsfdi`, `fprintf` | `Go`, `ScaleCalculation` |
| `80126814` | `LensShadingSubImageCalc` | 936 |  | — | `ScaleCalculation` |
| `80126bbc` | `ScaleCalculation` | 7132 | Texts: `Illegal path format %d.`, `&(psScale->sPath.sInFrame): %d %d %d %d %d %d 0x…`. Data: `byGlobalVerScale`, `_libc_data` | `__udivdi3`, `Printf_B`, `LensShadingCalculation`, `LensShadingSubImageCalc`, `CalcBufferParams` +9 | `PathSubmit` |

## Between Os/Path/Scale/ImageConfigC10.c and Os/Path/Create.c

29 functions, `80128798` to `80129f78`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80128798` | `TimeCalculations` | 2092 | Data: `gulChipFreq` | — | `PathGetEstimatedTime` |
| `80128fc4` | `CalcCyclesFor1Pass` | 80 |  | — | `TimeCalculation10` |
| `80129014` | `TimeCalculation10` | 424 | Data: `gulChipFreq` | `CalcCyclesFor1Pass` | `StillCaptureFrame` |
| `801291bc` | `PathGetCodecOwnerId` | 12 | Returns `uiCodecOwnerId` | — | `H264DecodeFrame`, `Mpg1EncodeFrame`, `Mpg4EncodeFrame`, `Mpg1DecodeFrame`, `Mpg4DecodeFrame` +1 |
| `801291c8` | `PathSetCodecOwnerId` | 56 | Data: `uiCodecOwnerId` | `IpConfigComponent` | `Go`, `Go`, `H264DecoderReset`, `Mpg1EncoderInit`, `Mpg4EncoderInit` +3 |
| `80129200` | `PathLock` | 164 | Data: `sPathProc` | `_tx_mutex_info_get`, `_tx_mutex_get`, `_tx_thread_identify` | `SmdbSwitchToSlotMac`, `PathGo`, `PathSetDeGamma`, `Go`, `StatisticsStillWaitDone` +4 |
| `801292a4` | `PathGo` | 232 | Data: `sPathProc`, `txPathEvent` | `PathLock`, `_tx_event_flags_set`, `_tx_isr_resume` | `DrcLumaCorrection`, `DrcLowPassFilter`, `DrcScaleImage`, `DrcScaleImageOld`, `DrcFormatConvert` +52 |
| `8012938c` | `PathUnlock` | 56 | Data: `sPathProc` | `_tx_mutex_put` | `SmdbSwitchToSlotMac`, `PathWait`, `PathSetDeGamma`, `Wait`, `StatisticsStillWaitDone` +4 |
| `801293c4` | `PathWait` | 172 | Data: `sPathProc`, `txPathEvent` | `PathUnlock`, `_tx_event_flags_get` | `DrcLumaCorrection`, `DrcLowPassFilter`, `DrcScaleImage`, `DrcScaleImageOld`, `DrcFormatConvert` +52 |
| `80129470` | `PathWaitForStart` | 108 | Data: `txPathEvent` | `_tx_event_flags_get` | `StillCaptureImageProcess` |
| `801294dc` | `Create` | 68 |  | — | via pointer: `IppMixPathInit` |
| `80129520` | `Destroy` | 8 | Always returns 1 | — | via pointer: `IppMixPathInit` |
| `80129528` | `Go` | 308 | Data: `hCurrActiveScalePath` | `memset`, `CguUnitSetEnabled`, `DcuClientOpen`, `DcuClientSet`, `DcuClientSubmit` +2 | via pointer: `IppMixPathInit` |
| `8012965c` | `Wait` | 52 |  | `DcuClientClose`, `PathStatisticAbort`, `CguUnitSetEnabled` | via pointer: `IppMixPathInit` |
| `80129690` | `Copy` | 8 | Always returns 1 | — | via pointer: `IppMixPathInit` |
| `80129698` | `IppMixPathInit` | 88 | Data: `sPathProc` | — | `PathInit` |
| `801296f0` | `PathGetGammaLutSize` | 8 | Always returns 256 | — | `Go`, `PathSetGamma` |
| `801296f8` | `PathSetGamma` | 104 |  | `PathGetGammaLutSize`, `PathImageProcessingCreate`, `memcpy`, `PathSetImageProcessing` | — |
| `80129760` | `PathSetColorGain` | 108 |  | `PathImageProcessingCreate`, `PathSetImageProcessing` | — |
| `801297cc` | `PathSetFormatConvert` | 156 |  | `PathImageProcessingCreate`, `PathSetImageProcessing` | — |
| `80129868` | `PathSetChromaCorrection` | 160 |  | `PathImageProcessingCreate`, `PathSetImageProcessing` | — |
| `80129908` | `PathSetChromaEnhancement` | 140 |  | `PathImageProcessingCreate`, `PathSetImageProcessing` | — |
| `80129994` | `PathCalcChromaEnhancementValues` | 332 | Texts: `Error in Chroma Enhancement  - division by zero!…` | `Printf_B` | `PathSetImageProcessing` |
| `80129ae0` | `PathSetInterpolationData` | 324 |  | `PathImageProcessingCreate`, `PathSetImageProcessing` | — |
| `80129c24` | `PathFlipFrame` | 308 |  | `PathCreate`, `PathSetImageProcConf`, `PathSubmit`, `PathGo`, `PathWait` +1 | `PathFlipBufferToFrame` |
| `80129d58` | `PathFlipBufferToFrame` | 284 |  | `CPU_FlushDCache`, `PathFlipFrame`, `memcpy`, `CPU_FlushDCacheRegion` | `ApsFlipFrameBufferInPlace`, `ApsFlipFrameBuffer` |
| `80129e74` | `PathSetDeGamma` | 116 |  | `PathLock`, `CguUnitSetEnabled`, `PathUnlock` | `AppImageProcessingLoadDeGammaTable`, `StillImageTuneIpu`, `StillImageTuneIpuC10` |
| `80129ee8` | `PathSetColorMatching` | 144 |  | `PathImageProcessingCreate`, `PathSetImageProcessing` | — |
| `80129f78` | `PathConvertSetBatch` | 24 |  | — | `Stabilize` |

## Os/Path/Create.c

2 functions, `80129f90` to `8012a0e8`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80129f90` | `PathCreate` | 344 | Texts: `PathParamMutex`. Data: `sPathProc` | `PoolCallocEx`, `_tx_thread_interrupt_control`, `_tx_mutex_create` | `StretchBlit`, `StretchBlit`, `DrcLumaCorrection`, `DrcLowPassFilter`, `DrcScaleImage` +62 |
| `8012a0e8` | `PathDestroy` | 180 | Data: `sPathProc` | `_tx_thread_interrupt_control`, `_tx_mutex_delete`, `PoolFreeEx` | `StretchBlit`, `StretchBlit`, `DrcLumaCorrection`, `DrcLowPassFilter`, `DrcScaleImage` +60 |

## Between Os/Path/Create.c and Os/Path/Scale.c

11 functions, `8012a19c` to `8012b410`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8012a19c` | `PathTerminate` | 84 | Data: `sPathProc` | `_tx_isr_suspend`, `PathDestroy` | — |
| `8012a1f0` | `PathCopy` | 104 | Data: `sPathProc` | — | `StatPathGoMain`, `DirectConvertRawToYuv`, `Filter`, `IfCalibrationPathCreate`, `StillCaptureImageProcessCreatePath` |
| `8012a258` | `PathAbort` | 104 | Data: `txPathEvent`, `sPathProc` | `_tx_event_flags_set`, `PathStatisticsDoneEventsClear` | `StatisticsStop`, `StatisticsActivate` |
| `8012a2c0` | `Create` | 256 |  | `PathLrmeSetAttribute` | via pointer: `LrmePathInit` |
| `8012a3c0` | `Destroy` | 8 | Always returns 1 | — | via pointer: `LrmePathInit` |
| `8012a3c8` | `Go` | 3052 | Data: `pbThresholds`, `psCurrPath`, `sPathProc` | `CguUnitSetEnabled`, `PathLrmeGetGeometry`, `DcuClientOpen`, `DcuClientSet`, `DcuClientSubmit` +5 | via pointer: `LrmePathInit` |
| `8012afb4` | `Wait` | 436 |  | `DcuSetClientControls`, `DcuClientStop`, `DcuClientClose`, `_tx_isr_mask`, `CguUnitSetEnabled` +1 | via pointer: `LrmePathInit` |
| `8012b168` | `IsrLrmeDone` | 508 | Data: `psCurrPath`, `txPathEvent`, `sPathProc` | `_tx_event_flags_set`, `_tx_isr_suspend`, `DcuClientSet`, `DcuClientSubmit`, `DcuClientStart` | via pointer: `LrmePathInit` |
| `8012b364` | `Copy` | 8 | Always returns 1 | — | via pointer: `LrmePathInit` |
| `8012b36c` | `LrmePathInit` | 164 | Data: `sPathProc` | `_tx_isr_register` | `PathInit` |
| `8012b410` | `PathSetScale` | 204 |  | — | `Stabilize`, `PathScaleBestFinalize`, `PathScaleBestStart`, `ConfigDownScalingPath`, `ThrInternalGo` +12 |
