# Esposizione automatica: funzioni, parte 2 di 3

[Inizio](../README.md) · [Esposizione automatica](README.md) · [precedente](funzioni-01.md) · [successiva](funzioni-03.md)

## Esposizione automatica (AE)

400 funzioni, da `801bb854` a `801cacb8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801bb854` | `AeDriverSetPreFlashOB` | 28 | Breve; unica chiamata a `AeHWSetPreFlashOB`. Dati: `AeOBTableR`, `AeOBTableB`, `AeOBTableG` | `AeHWSetPreFlashOB` | `AeSetPreFlashOB` |
| `801bb870` | `AeDriverSetCaptureOB` | 364 | Dati: `AeOBTableR`, `AeOBTableG`, `AeOBTableB` | `AeGetParamInfo`, `AeGetAeSysInfo`, `AeGetOutInfoAE_OUTINFO_NIGHTF`, `AeGetMaxOBAdjustIso`, `STW_AE_GetMiddlePointTableUnsignedshort` +3 | `AeSetCaptureOB` |
| `801bb9dc` | `AeSetBlackOffset` | 20 | Breve; unica chiamata a `AeHWSetBlackOffset` | `AeHWSetBlackOffset` | `AeDriverSetPreviewCaptureOBOff`, `AeDriverSetPreviewCaptureOBInit` |
| `801bb9f0` | `AeDriverSetPreviewCaptureOBOff` | 56 |  | `AeSetBlackOffset` | `AeAdjustBlackLiveview`, `AeAdjustBlackCapture` |
| `801bba28` | `AeDriverSetPreviewCaptureOBInit` | 92 | Dati: `AeOBTableR`, `AeOBTableG`, `AeOBTableB` | `AeSetBlackOffset` | `AeConstructor`, `TM_OBCheck`, `AeAdjustGain1`, `AeAdjustGain2`, `AeAdjustLSC` +2 |
| `801bba84` | `AeReadBlackParam` | 580 | Dati: `AeOBTableR`, `AeOBLimitHigh`, `AeOBLimitLow` +2 | `OBAdjustGetOBStartE2promAddress`, `AeGetMaxOBAdjustIso`, `PM_OBAdjustSUCESS`, `AeHWGetConfig`, `AeGetOutInfoAE_OUTINFO_ADJMODE` | `AeReadParameter`, `TM_OBCheck` |
| `801bbcc8` | `AeDefectPixelSetting_PreviewInitial` | 136 | Dati: `nAEDefectivePixelSuccess` | `AeGetSystemTestMode`, `AeGetOutInfoAE_OUTINFO_ADJMODE`, `AeGetSensorMode`, `AeHWSetPreviewDefectSelect`, `AeHWSetDefectOn` | `Cmd_Start`, `Init_LoadResource` |
| `801bbd50` | `AeDefectPixelSetting_Preview_Resource_Preload` | 8 | Vuota: non fa nulla | — | `Init_LoadResource` |
| `801bbd58` | `AeDefectPixelSetting` | 424 | Testi: `DpcMode : %x`. Dati: `nAEDefectivePixelSuccess`, `DPC_LUT_TV_BOUNDARY_1`, `ubCurDefectCompensate.0` +3 | `AeGetParamInfo`, `AeHWSetDefectOn`, `AeDebugGetDefectTestEnable`, `AeGetSystemTestMode`, `AeHWSetCaptureDefectSelect` +2 | `CaptureImage` |
| `801bbf00` | `AeReadDefectParam` | 128 | Dati: `nAEDefectivePixelSuccess` | `AeIsLoadedDefect`, `AeGetSystemTestMode`, `AeHWSetDefectOn`, `AeHWGetConfig`, `AeHWSetPreviewDefectSelect` | `AeReadDefect`, `AeReadParameter` |
| `801bc198` | `AeAdjustCaptureForDP` | 1860 | Testi: `EXPOSURE:   1 SEC`, `GAIN: ISO LIVE MIN`, `x:%d, y:%d` +21. Dati: `AE_IRIS_STEP_OPEN` | `AeGetCurrPlAv`, `AeHWScreenTextOut`, `AeReadPLInfo`, `AeGetSensorCaptureStartX`, `AeGetSensorCaptureSizeX` +20 | `TM_CheckDefectPixel` |
| `801bc8dc` | `AeSetEShutterPointer` | 20 | Dati: `puwAeLiveTvPointer`, `puwAeCaptTvPointer` | — | — |
| `801bc8f0` | `AeSetLiveviewEShutter` | 52 |  | `AeHWSetPreviewEShutterExposure` | `SdiModeStill`, `AeStoroboPreSet`, `PM_PreviewExposureSet`, `AeSeqTvInit`, `Interrupt_TvSvSetting` |
| `801bc924` | `AeSetCaptureEShutter` | 52 |  | `AeHWSetCaptureEShutterExposure` | `AeS1P2`, `AeCWBSetting`, `SeqforFlashTableFindFullDistance`, `SeqforFlashTable`, `Adj_VertLineDetectCapture` +1 |
| `801bc958` | `AeGetMotionSuggestedTV` | 52 |  | `AeGetParamInfo`, `AeHWGetADSActionResultTV` | `AeCalcMotionTvSv` |
| `801bc98c` | `CalcRealDuration` | 24 | Breve; unica chiamata a `STW_AE_GetMiddlePointTableXY`. Dati: `AeFlashTableSize`, `AeFlashTable` | `STW_AE_GetMiddlePointTableXY` | `AeFlashSetPreFlash`, `AeFlashSetMainFlash` |
| `801bc9a4` | `AeFlashCalcPreFlashDelay` | 80 | Dati: `PRE_DELAY_HVGA`, `PRE_DELAY_VGA` | `AeGetSensorMode` | `AeStoroboPreSet` |
| `801bc9f4` | `AeFlashCalcMainFlashDelay` | 40 | Breve; unica chiamata a `AeGetCaptFixSubNum` | `AeGetCaptFixSubNum` | `AeStoroboMainSet`, `SeqforFlashTableFindFullDistance`, `SeqforFlashTable` |
| `801bca1c` | `AeFlashSetPreFlash` | 164 | Testi: `AeFlashSetPreFlash` | `IsMakeFlashTable`, `CalcRealDuration`, `AeDebugGetNewFlashSequenceTiming`, `AeHWSetPreFlash`, `AeHWTimingMark_TIMING_GROUP_STROBO` | `AeStoroboPreSet` |
| `801bcac0` | `AeFlashSetMainFlash` | 164 | Testi: `AeFlashSetMainFlash` | `IsMakeFlashTable`, `CalcRealDuration`, `AeDebugGetNewFlashSequenceTiming`, `AeHWSetMainFlash`, `AeHWTimingMark_TIMING_GROUP_STROBO` | `AeStoroboPreSet`, `AeStoroboMainSet` |
| `801bcb64` | `AeSetLiveviewGain` | 100 | Dati: `GainAdjust1` | `AeGetAGC_SMEAR_VALUE`, `AeHWSetPreviewAGCGain` | `SdiModeStill`, `AeStoroboPreSet`, `PM_PreviewGainSet`, `AeSeqSvInit`, `Interrupt_TvSvSetting` |
| `801bcbc8` | `AeSetCaptureGain` | 360 | Dati: `GainAdjust2` | `AeGetAeSysInfo`, `AeIsPostAEOn`, `AeHWSetCaptureAGCGain`, `AeGetOutInfoAE_OUTINFO_ADJMODE`, `AeGetOutInfoAE_OUTINFO_FLON` +2 | `SdiModeStill`, `AeS1P2`, `AeCWBSetting`, `SeqforFlashTableFindFullDistance`, `SeqforFlashTable` +1 |
| `801bcd30` | `AeReadGainParam` | 436 | Dati: `aeGainOffsetLiveview`, `aeGainOffsetCapture`, `GainAdjust1` +1 | `AeHWGetConfig`, `AeGetOutInfoAE_OUTINFO_ADJMODE` | `AeReadParameter` |
| `801bcee4` | `AeSetGammaInitial` | 128 |  | `AeHWSetIPPnDeGammaPreview`, `AeHWSetIPPnDeGammaCaptureMPEG`, `AeGetAE_SMEAR_CHANGE`, `AeHWSetIPUnGammaPreview`, `AeHWSetIPUnGammaCaptureMpeg` +1 | `AeConstructor` |
| `801bcf64` | `AeSetGammaCapture` | 144 |  | `AeHWSetIPUnGammaCaptureImage` | `AeS1P2`, `AeAdjustLSC`, `AeDramManipulationCapture` |
| `801bcff4` | `AeSetPhotoStylerGamma` | 160 | Sceglie la curva di tono del Photo Styler | `AeGetAE_SMEAR_CHANGE`, `AeHWSetIPUnGammaPreview`, `AeHWSetIPUnGammaCaptureMpeg`, `AeHWSetIPUnGammaCaptureImage` | `AeConstructor`, `AwbSceneEffect`, `AwbPhotoStyler` |
| `801bd094` | `AeSetFaceBeautyGamma` | 204 |  | `AeGetAE_SMEAR_CHANGE`, `AeHWSetIPUnGammaPreview`, `AeHWSetIPUnGammaCaptureMpeg`, `AeHWSetIPUnGammaCaptureImage` | — |
| `801bd160` | `AeReadIrisParam` | 280 | Dati: `AeAvInfoDefault`, `AeAvInfo` | `AeHWGetConfig` | `AeReadParameter` |
| `801bd278` | `AeGetLSCAdjustTableCount` | 12 | Restituisce `LSCAdjustTableCount` | — | `AeReadLensShading`, `AeLscGetIndexZoom` |
| `801bd284` | `AeSetLSCAdjustTableCount` | 12 | Imposta `LSCAdjustTableCount` | — | `Init_LoadResource` |
| `801bd290` | `AeReadLensShadingLutFile` | 32 | Breve; unica chiamata a `AeHWReadLensShadingLutFile` | `AeHWReadLensShadingLutFile` | `AeReadLensShading`, `TM_CheckLensShading` |
| `801bd2b0` | `AeSetLensShadingPercent` | 184 |  | `AeDebugGetLSCTestEnable`, `AeGetLSCLastSetParam`, `AeHWSetLensShadingPercent`, `AeDebugGetLSCTestFileIndex`, `AeDebugGetLSCTestPercent` | `AeSetLensShading`, `AeAdjustLSCRatio`, `AeDebugFindLSCRatioS1`, `AeDebugFindLSCRatioWideReleaseKey` |
| `801bd368` | `AeSetLensShading` | 888 | Dati: `gbLoadLSCT`, `AeSeqControlStart`, `LSCSuccess` +4 | `AeGetParamInfo`, `AeGetAeSysInfo`, `AeLscGetIndexZoom`, `AeGetLscLoadPercent`, `AeGetOutInfoAE_OUTINFO_ADJMODE` +8 | `AeS1P2`, `AeLSCPreview` |
| `801bd6e0` | `AeReadLSCParam` | 76 | Dati: `LSCSuccess`, `gbLoadLSCT`, `LSCResult` | `AeHWGetConfig` | `AeReadLensShading`, `AeReadParameter`, `PM_LSC_ON_OFF` |
| `801bd72c` | `AeLscSetAllDefaultPercent` | 32 | Breve; unica chiamata a `AeSetLscLoadPercent` | `AeSetLscLoadPercent` | `AeDebugLensShadingOff` |
| `801bd74c` | `AeSetCaptureMShutterClose` | 760 | Dati: `CclkPerHd`, `uwShutterLineDelay`, `uwShutterSubDelay` +11 | `AeGetParamInfo`, `AeConvAV2IDX`, `AeGetSensorMode`, `AeGetAeSysInfo`, `AeHWSetShutterConfig` +3 | `AeCaptureMShutterClose` |
| `801bda44` | `AeSetMShutterClose` | 48 |  | `AeSetMotorDriverCloseState`, `AeSetGpioMShutterClose`, `LogFile_Type_Shutter_Operation` | `AeCloseShutter` |
| `801bda74` | `ReadMShutterParam` | 404 | Dati: `ScIrisStepLineInit`, `ScIrisStepSubInit`, `uwShutterLineDelay` +1 | `AeHWGetConfig` | `AeReadParameter` |
| `801bdc08` | `AeGetCaptFixSubNum` | 12 | Restituisce `FixSubNum` | — | `SdiModeStill`, `AeFlashCalcMainFlashDelay` |
| `801bdc14` | `AeGetCaptureVdCount` | 12 | Restituisce `CaptVDCnt` | — | `SdiModeStill` |
| `801bdc20` | `AeGetCaptureVdCountTG` | 12 | Restituisce `CaptVDCntTG` | — | `SdiModeStill` |
| `801bdc2c` | `AeDriverMS_GetExpTimeTable` | 32 | Dati: `ExpTimeTable` | — | `AeAdjustMShutter` |
| `801bdc4c` | `AeDriverMS_CcdClk` | 24 | Dati: `CcdClk` | — | `AeAdjustMShutter` |
| `801bdc64` | `AeDriverMS_CclkPerHd` | 24 | Dati: `CclkPerHd` | — | `AeAdjustMShutter` |
| `801bdc7c` | `AeSetStatisticsPointer` | 76 | Dati: `uiSamplesPerLine`, `uiLines`, `pvTopLine` +3 | — | `AeAwb1OpenProcessFrame`, `AeAwb1OpenProcessFrameCapture` |
| `801bdcc8` | `AeSetHistogramPointer` | 16 | Dati: `pulHistoBuff` | — | `AeHistOpenProcessFrame` |
| `801bdcd8` | `AeSetHistogramWindow` | 12 | Breve; unica chiamata a `AeHWSetHistogramWindow` | `AeHWSetHistogramWindow` | — |
| `801bdce4` | `AeStatisticsInit` | 8 | Breve; unica chiamata a `AeHWStatisticsInit` | `AeHWStatisticsInit` | `AeConstructor` |
| `801bdcec` | `AeGetCaptureStatistcs` | 720 |  | `AwbGetPreviewRGain`, `AwbGetPreviewBGain` | `AeDramManipulationCaptureSdic`, `AeGatheringInOpenCalibration` |
| `801bdfbc` | `AeGetStroboCaptureStatistcs` | 624 |  | — | `AeDramManipulationCaptureSdic` |
| `801be22c` | `AeGetLiveviewRawStatistcs` | 620 | Dati: `sAeFDInfo`, `ulPreGamma`, `AeSeqControlStart` | `AeUseIPPNonLinearGamma`, `AeGetAE_SMEAR_CHANGE` | `AeDramManipulationView` |
| `801be498` | `AeDramManipulationCaptureSdic` | 360 | Dati: `sAePatchCapture`, `sAeStroboPatchCapture` | `AeGetOutInfoAE_OUTINFO_FLON`, `AeGetCaptureStatistcs`, `AeUseLowLVDetect`, `AeIsPostAEOn`, `AeGetOutInfoAE_OUTINFO_ADJMODE` +4 | `AeDramManipulationCapture` |
| `801be600` | `AeSetGpioMShutterClose` | 276 |  | `MotorGetStatus`, `DirectMotorConfig`, `DirectMotorWait`, `DirectMotorSet`, `DirectMotorGo` | `AeSetCaptureMShutterClose`, `AeSetMShutterClose` |
| `801be714` | `AeSetMotorDriverCloseState` | 8 | Breve; unica chiamata a `MDIC_Shutter_Drive` | `MDIC_Shutter_Drive` | `AeSetCaptureMShutterClose`, `AeSetMShutterClose` |
| `801be71c` | `AeMotorIsr` | 8 | Vuota: non fa nulla | — | via puntatore: `AeSetGpioMShutterOpen`, `AeSetGpioMShutterClose` |
| `801be724` | `AeDirectMotorStop` | 8 | Breve; unica chiamata a `DirectMotorStop` | `DirectMotorStop` | `AeMotorStop`, `AwbCwbCapturemode`, `Cmd_Capture` |
| `801be72c` | `AeIrisMotorPrePulseGen` | 112 |  | `MDIC_Iris_Drive` | `AeSetMultiIRISPreStart` |
| `801be79c` | `AeIrisIsMotorDriving` | 12 | Restituisce `iIrisDriving` | — | — |
| `801be7a8` | `AeIrisCurrentMotorStep` | 12 | Restituisce `iCurrentIrisStep` | — | — |
| `801be7b4` | `AeHWSetPreFlashOB` | 56 | Dati: `sSensorMode` | — | `AeDriverSetPreFlashOB` |
| `801be7ec` | `AeHWSetCaptureOB` | 56 | Dati: `sSensorMode` | — | `AeDriverSetCaptureOB` |
| `801be824` | `AeHWSetBlackOffset` | 120 |  | `I43_ConfigBlackLevel` | `AeSetBlackOffset` |
| `801be89c` | `AeHWSetCaptureDefectSelect` | 16 | Breve; unica chiamata a `I43_SetParam` | `I43_SetParam` | `AeDefectPixelSetting` |
| `801be8ac` | `AeHWSetAdjustCaptureDefectSelect` | 16 | Breve; unica chiamata a `I43_SetParam` | `I43_SetParam` | `AeAdjustCaptureForDP` |
| `801be8bc` | `AeHWSetPreviewDefectSelect` | 16 | Breve; unica chiamata a `I43_SetParam` | `I43_SetParam` | `AeDefectPixelSetting_PreviewInitial`, `AeReadDefectParam`, `AeAdjustCaptureForDP` |
| `801be8cc` | `AeHWSetDefectOn` | 16 | Breve; unica chiamata a `I43_SetParam` | `I43_SetParam` | `AeDefectPixelSetting_PreviewInitial`, `AeDefectPixelSetting`, `AeReadDefectParam` |
| `801be8dc` | `AeSetMaxDefectPixelNum` | 16 | Breve; unica chiamata a `I43_SetParam` | `I43_SetParam` | `AeAdjustCaptureForDP` |
| `801be8ec` | `AeSetDefectHighThreshold` | 16 | Breve; unica chiamata a `I43_SetParam` | `I43_SetParam` | `AeAdjustCaptureForDP` |
| `801be8fc` | `AeSetDefectLowThreshold` | 16 | Breve; unica chiamata a `I43_SetParam` | `I43_SetParam` | `AeAdjustCaptureForDP` |
| `801be90c` | `AeHWSetCaptureEShutterExposure` | 16 | Dati: `sSensorMode` | — | `AeSetCaptureEShutter` |
| `801be91c` | `AeHWSetPreviewEShutterExposure` | 8 | Breve; unica chiamata a `Write_Exposure` | `Write_Exposure` | `AeSetLiveviewEShutter` |
| `801be924` | `AeHWGetADSActionResultTV` | 40 | Breve; unica chiamata a `ADS_Get_ActionResultTv` | `ADS_Get_ActionResultTv` | `AeGetMotionSuggestedTV` |
| `801be94c` | `AeHWSetPreFlash` | 32 |  | `I43_ConfigFlashTriggerEx`, `I43_SetFlashTrigger` | `AeFlashSetPreFlash` |
| `801be96c` | `AeHWSetMainFlash` | 8 | Breve; unica chiamata a `I43_ConfigFlashTriggerEx` | `I43_ConfigFlashTriggerEx` | `AeFlashSetMainFlash` |
| `801be974` | `AeHWSetPreviewAGCGain` | 8 | Breve; unica chiamata a `Write_Gain` | `Write_Gain` | `AeIso100AutoFindView`, `AeSetLiveviewGain` |
| `801be97c` | `AeHWSetCaptureAGCGain` | 16 | Dati: `sSensorMode` | — | `AeSetCaptureGain` |
| `801be98c` | `SetIPPnDeGamma` | 332 | Dati: `ulPreGamma`, `ulLinPreGamma` | `AeUseIPPNonLinearGamma`, `AeGetAE_SMEAR_CHANGE`, `I43_SetImageProcessing`, `I43_SetImageProcessingEnable` | `AeHWSetIPPnDeGammaPreview`, `AeHWSetIPPnDeGammaCaptureMPEG` |
| `801bead8` | `SetIPUnGamma` | 164 | Dati: `ulCapGamma` | `I43_SetImageProcessing`, `I43_SetImageProcessingEnable` | `AeHWSetIPUnGammaPreview`, `AeHWSetIPUnGammaCaptureMpeg`, `AeHWSetIPUnGammaCaptureImage` |
| `801beb7c` | `AeSetLumaCorrection` | 196 | Dati: `ulLC` | `AEConvertAe2I43_IMAGE_PROCESSING_MODE`, `I43_SetImageProcessing`, `I43_SetImageProcessingEnable` | `AwbSceneEffect`, `AwbPhotoStyler`, `ImageAdjust_Contrast_Preview`, `PB_SetFormatConvert`, `ImageAdjust_Contrast_Playback` |
| `801bec40` | `AeHWSetIPPnDeGammaPreview` | 8 | Breve; unica chiamata a `SetIPPnDeGamma` | `SetIPPnDeGamma` | `AeSetGammaInitial` |
| `801bec48` | `AeHWSetIPPnDeGammaCaptureMPEG` | 8 | Breve; unica chiamata a `SetIPPnDeGamma` | `SetIPPnDeGamma` | `AeSetGammaInitial` |
| `801bec50` | `AeHWSetIPUnGammaPreview` | 16 | Breve; unica chiamata a `SetIPUnGamma` | `SetIPUnGamma` | `AeSetGammaInitial`, `AeSetPhotoStylerGamma`, `AeSetFaceBeautyGamma` |
| `801bec60` | `AeHWSetIPUnGammaCaptureMpeg` | 16 | Breve; unica chiamata a `SetIPUnGamma` | `SetIPUnGamma` | `AeSetGammaInitial`, `AeSetPhotoStylerGamma`, `AeSetFaceBeautyGamma` |
| `801bec70` | `AeHWSetIPUnGammaCaptureImage` | 16 | Breve; unica chiamata a `SetIPUnGamma` | `SetIPUnGamma` | `AeSetGammaInitial`, `AeSetGammaCapture`, `AeSetPhotoStylerGamma`, `AeSetFaceBeautyGamma` |
| `801bec80` | `AeGetLSCLastSetParam` | 40 | Dati: `aeLSClastSetIndex`, `aeLSCLastSetPercent`, `aeLSCLastSetMode` | — | `AeSetLensShadingPercent` |
| `801beca8` | `AeHWSetLensShadingPercent` | 420 | Dati: `sLensShading`, `aeLSClastSetIndex`, `aeLSCLastSetMode` +1 | `I43_SetImageProcessing`, `I43_SetImageProcessingEnable` | `AeSetLensShadingPercent` |
| `801bee4c` | `AeAddLoadPercentToLSCBin` | 200 | Testi: `C:\LSCLUT%d.BIN`, `File is not found!` | `sprintf`, `DirectFsFileOpen`, `Printf_B`, `DirectFsFileRead`, `DirectFsFileClose` +1 | `AeHWReadLensShadingLutFile`, `TM_CheckLensShading`, `AeAdjustLSCRatio` |
| `801bef14` | `AeHWReadLensShadingLutFile` | 288 | Testi: `C:\LSCLUT%d.BIN`. Dati: `sLensShading` | `sprintf`, `DirectFsFileOpen`, `DirectFsFileRead`, `DirectFsFileClose`, `AeHWGetConfig` +2 | `AeReadLensShadingLutFile` |
| `801bf034` | `AeHWModifyLensShadingLut` | 8 | Vuota: non fa nulla | — | — |
| `801bf03c` | `AeHWSetLscStrength` | 16 | Breve; unica chiamata a `I43_SetParam` | `I43_SetParam` | `AeAdjustLSC` |
| `801bf04c` | `AeHWSetLsc4Corner` | 16 | Breve; unica chiamata a `I43_SetParam` | `I43_SetParam` | `AeAdjustLSC` |
| `801bf05c` | `AeHWSetLscFITMethod` | 16 | Breve; unica chiamata a `I43_SetParam` | `I43_SetParam` | `AeAdjustLSC` |
| `801bf06c` | `AeHWSetCalibLSC` | 16 | Breve; unica chiamata a `I43_SetParam` | `I43_SetParam` | `AeAdjustLSC` |
| `801bf07c` | `AeHWGetCalibLSC` | 36 | Breve; unica chiamata a `I43_GetParam` | `I43_GetParam` | `AeAdjustLSC` |
| `801bf0a0` | `AeHWSetShutterConfig` | 16 | Breve; unica chiamata a `I43_SensorShutterConfig` | `I43_SensorShutterConfig` | `AeSetCaptureMShutterClose` |
| `801bf0b0` | `MShutAdjPWMDummyHandler` | 8 | Vuota: non fa nulla | — | via puntatore: `AeHWMShutAdjPWMInit` |
| `801bf0b8` | `AeHWMShutAdjPWMInit` | 84 |  | `DirectPwmTimerStop`, `DirectPwmTimerConfig`, `DirectPwmTimerAddEx`, `DirectPwmTimerExecuteSeq`, `OsThreadSleepMS` | `AeAdjustMShutter` |
| `801bf10c` | `AeHWMShutAdjPWMSet` | 64 | Dati: `MSHUTADJ_PWMTIME` | `DirectPwmTimerStop`, `DirectPwmTimerConfig`, `DirectPwmTimerAddEx` | `AeAdjustMShutter` |
| `801bf14c` | `AeHWMShutAdjPWMStart` | 16 | Breve; unica chiamata a `DirectPwmTimerExecuteSeq` | `DirectPwmTimerExecuteSeq` | `MShutAdjPWMStart` |
| `801bf15c` | `AeHWSetHistogramWindow` | 204 |  | `I43_SetStatisticsGeometry` | `AeSetHistogramWindow` |
| `801bf228` | `AeHWStatisticsInit` | 448 |  | `AEConvertAe2I43_IMAGE_PROCESSING_MODE`, `AeUseIPPNonLinearGamma`, `I43_SetStatistics`, `I43_SetStatisticsGeometry`, `I43_StatisticsEnable` +1 | `AeStatisticsInit` |
| `801bf3e8` | `AeHWSetSensorWindow` | 56 |  | `I43_SetSensorWindow` | `AeAdjustCaptureForDP` |
| `801bf420` | `AeHWSetCameraMode` | 8 | Breve; unica chiamata a `I43_SetMode` | `I43_SetMode` | `AeTerminate`, `AeStart_Adj`, `AeAdjustCapture`, `AeDebugIso100ConfirmCapture`, `AeIso100AutoCaptureProcess` +4 |
| `801bf428` | `AeHWWaitForCameraMode` | 44 |  | `HCE_WaitForCoachMode` | `AeTerminate`, `AeStart_Adj`, `AeAdjustCapture`, `AeDebugIso100ConfirmCapture`, `AeIso100AutoCaptureProcess` +4 |
| `801bf454` | `AeHWScreenTextOut` | 388 | Dati: `gAdjControl` | `vsprintf`, `IsTVConnected`, `I43_GetParam`, `OSDClearPart`, `TextDraw` +4 | `AeDebugInitShutterBlack`, `AeIso100AutoFindView`, `AeDebugLensShadingOff`, `AeDefectPixelSetting`, `AeAdjustCaptureForDP` +25 |
| `801bf5d8` | `AeHWScreenClear` | 108 |  | `I43_GetParam`, `I43_SetOSDDisplayAttr`, `I43_OSDDrawShape` | `TM_OBCheck`, `TM_CheckDefectPixel`, `TM_CheckLensShading`, `AeAdjustGain1`, `AeAdjustGain2` +6 |
| `801bf644` | `AeHWTimingMark_TIMING_GROUP_STROBO` | 12 | Breve; unica chiamata a `TimingMark` | `TimingMark` | `Awb1OpenProcessFrameCapture`, `AeFlashSetPreFlash`, `AeFlashSetMainFlash`, `AeDramManipulationCapture` |
| `801bf650` | `AeHWTimingMark_TIMING_GROUP_HCE_CAPTURE` | 12 | Breve; unica chiamata a `TimingMark` | `TimingMark` | `AeVDControl` |
| `801bf65c` | `AeHWTimingMark_TIMING_GROUP_TEMP` | 12 | Breve; unica chiamata a `TimingMark` | `TimingMark` | `AeOpenProcessFrameCapture` |
| `801bf668` | `AeHWDebugSleep` | 8 | Breve; unica chiamata a `DEBUG_SLEEP` | `DEBUG_SLEEP` | `AeTerminate` |
| `801bf670` | `AeHWWaitForViewAfterCapture` | 12 | Breve; unica chiamata a `I43_SetParam` | `I43_SetParam` | `AeAdjustLSCRatio`, `StroboLevelTest`, `SeqforFlashTable`, `AeDebugFindLSCRatioS1`, `AeDebugFindLSCRatioWideReleaseKey` |
| `801bf67c` | `AeHWGobackToViewWithOutStoring` | 8 | Breve; unica chiamata a `I43_ConfirmStore` | `I43_ConfirmStore` | `AeAdjustLSCRatio` |
| `801bf684` | `AeHWFastAFSensorSet` | 24 | Dati: `sSensorStatus` | — | `AeDecisionFAF` |
| `801bf69c` | `AeHWWait` | 24 | Breve; unica chiamata a `WaitMsgDelay` | `WaitMsgDelay` | `AeAdjustCaptureForDP`, `AeReadOnly`, `AeS1P1`, `AeS1P2`, `AeS1Rel` +4 |
| `801bf6b4` | `AeHWWaitStroboCharge` | 8 | Breve; unica chiamata a `Capture_FlashCharge` | `Capture_FlashCharge` | `StroboLevelTest`, `SeqforFlashTableFindFullDistance`, `SeqforFlashTable` |
| `801bf6bc` | `AeHWSetInterruptAvTvSv` | 60 |  | `DirectSensorCustomIsrDelayConfigure`, `DirectSensorCustomIsrStart` | `AeInterruptStart` |
| `801bf6f8` | `AeHWLDCCropSensorConfigforLSC` | 272 | Dati: `sSysSet`, `sCapResolutions`, `sSensorConfig` | `AeLDCCropLSCSizeX`, `AeLDCCropLSCSizeY`, `I43_SetSensorWindow`, `I43_SetImageSize` | `AeAdjustCapture` |
| `801bf808` | `AeConstructor` | 352 | Dati: `First.2` | `AeGetParamInfo`, `AeSetOutInfoAE_OUTINFO_IRISFIX`, `AeSetOutInfoAE_OUTINFO_AECV`, `AeSetOutInfoAE_OUTINFO_ZOOM`, `AeSetOutInfoAE_OUTINFO_MOVIECAP` +9 | `InitPreBootProc2`, `AeStart_Adj`, `OIS_Centering_Init`, `HCE_TestConstructor`, `HCE_ChangeHCEMode4Bootup` +2 |
| `801bf968` | `AeDestructor` | 8 | Vuota: non fa nulla | — | — |
| `801bf970` | `AeDecisionFAF` | 72 |  | `AeIsFAFCondition`, `AeHWFastAFSensorSet` | `AeCalclationAF` |
| `801bf9b8` | `AeCalcS1ChangeAv` | 120 |  | `AeGetAeSysInfo`, `AeGetParamInfo` | `AeDecisionLockAvalue`, `AeDecisionAFAvalue` |
| `801bfa30` | `AeCalcS1NoChangeAv` | 168 |  | `AeGetAeSysInfo`, `AeChangeIRISZoomposForAF`, `AeGetParamInfo` | `AeDecisionLockAvalue`, `AeDecisionAFAvalue` |
| `801bfad8` | `AeDecisionLockAvalue` | 68 |  | `AeS1_NO_CHANGE_IRISDEFINED`, `AeCalcS1ChangeAv`, `AeCalcS1NoChangeAv` | `AeS1P2`, `AeCalcLockCommon` |
| `801bfb1c` | `AeDecisionAFAvalue` | 68 |  | `AeS1_NO_CHANGE_IRISDEFINED`, `AeCalcS1ChangeAv`, `AeCalcS1NoChangeAv` | `AeCalcAFProgram` |
| `801bfb60` | `AeVDControl` | 208 | Testi: `<AeVDControl>`. Dati: `gIsInitForSmartAuto`, `smstatusflag` | `AeGetAeSysInfo`, `AeHWTimingMark_TIMING_GROUP_HCE_CAPTURE`, `AeSeqControlMain`, `STW_AE_Scene_Init`, `AeGetOutInfoAE_OUTINFO_SEQNO` +3 | `AeAwb1OpenProcessFrame`, `AeAwb1OpenProcessFrameCapture` |
| `801bfc30` | `IsSmartAutoRunning` | 12 | Restituisce `smstatusflag` | — | `SmartAuto_Uninit` |
| `801bfc3c` | `AeStart` | 236 | Testi: `ce+w+h`. Dati: `First.0` | `AeSetOutInfoAE_OUTINFO_RESET`, `AeSetOutInfoAE_OUTINFO_AECV`, `AeSetOutInfoAE_OUTINFO_IRISWAIT`, `AeSetOutInfoAE_OUTINFO_CAPT`, `AeSetOutInfoAE_OUTINFO_SEQNO` +2 | `InitPreBootProc2`, `SdiModeStill`, `AeS1Rel`, `AeStart_Adj`, `OIS_Centering_Init` +4 |
| `801bfd28` | `AeReadOnly` | 120 |  | `AeSetParamInfo`, `AeSetOutInfoAE_OUTINFO_SEQNO`, `AeHWWait`, `AeGetOutInfoAE_OUTINFO_SEQNO` | `AeAdjustCaptureForDP`, `AeGetLiveviewCenterRGBValue`, `AeAdjustCapture` |
| `801bfda0` | `AeS1P1` | 832 | Dati: `sAePatchLiveview`, `sAePatchLiveviewExif`, `sAePatchNonFlash` +5 | `AeDebugS1P1`, `AeADS_Set_3A_TripodResult`, `AeSmartAuto_ActionTripodOnSh1Press`, `AeSetOutInfoAE_OUTINFO_SH1FLAG`, `AeSetOutInfoAE_OUTINFO_FASTCV` +16 | `Adj_IRCheck_Capture`, `Adj_VertLineDetectCapture`, `TM_MainFCTCaptureVideoClip`, `TM_CaptureImage`, `Adj_Af_Cmd_S2` +7 |
| `801c00e0` | `AeS1P2` | 832 | Dati: `sADSDebugInfoExif`, `sAeSysInfoPostAE`, `sAeDebugInfoExif` +1 | `AeGetAeSysInfo`, `AeUpdateSysInfo`, `ADS_GetDebuggingData`, `AeGetOutInfoAE_OUTINFO_ADSCENE`, `AeSetOutInfoAE_OUTINFO_ADSCENES1` +31 | `Adj_IRCheck_Capture`, `Adj_VertLineDetectCapture`, `TM_MainFCTCaptureVideoClip`, `TM_CaptureImage`, `Adj_Af_Cmd_S2` +8 |
| `801c0420` | `AeS1Rel` | 248 | Testi: `ce+w` | `AeGetAeSysInfo`, `AeHWSetStatisticsPattern`, `AeGetOutInfoAE_OUTINFO_SEQNO`, `AeGetOutInfoAE_OUTINFO_SH1FLAG`, `AeHWWait` +5 | `HceMain`, `Adj_IRCheck_Capture`, `TM_CaptureImage`, `Adj_Af_Cmd_S2`, `Adj_Af_Cmd_FlickerTest` +17 |
| `801c0518` | `AeCaptureMShutterClose` | 8 | Breve; unica chiamata a `AeSetCaptureMShutterClose` | `AeSetCaptureMShutterClose` | `SdiModeStill` |
| `801c0520` | `AeCloseShutter` | 8 | Breve; unica chiamata a `AeSetMShutterClose` | `AeSetMShutterClose` | `AeDebugInitShutterBlack`, `AeAdjustCaptureForDP`, `PM_ShutterClose`, `AeAdjustBlackLiveview`, `AeAdjustBlackCapture` |
| `801c0528` | `AeIRISWaitOff` | 56 |  | `AeCkIrisDriving`, `OsThreadSleepMS`, `AeSetIRISEnd_PowerOff` | `HCE_PCConstructor`, `HCE_PlaybackConstructor`, `PowerOffCoach`, `HCE_ChangeHCEMode`, `HCE_PowerOff` |
| `801c0560` | `AeCWBSetting` | 316 |  | `AeGetParamInfo`, `AeIsSFValueLowlight`, `AeStoroboPreSet`, `AeSetOutInfoAE_OUTINFO_NIGHTF`, `AeSetParamInfo` +3 | `AwbCwbCapturemode` |
| `801c069c` | `AeReCalcTvSvByMotion` | 204 |  | `AeGetParamInfo`, `AeGetOutInfoAE_OUTINFO_ADSCENE`, `ADS_GetS2Scene_GUI`, `AeGetOutInfoAE_OUTINFO_FLON`, `AeSetParamInfo` +1 | `Capture_Shutter2` |
| `801c0768` | `AeMotorStop` | 8 | Breve; unica chiamata a `AeDirectMotorStop` | `AeDirectMotorStop` | — |
| `801c0770` | `AeSetPreFlashOB` | 8 | Breve; unica chiamata a `AeDriverSetPreFlashOB` | `AeDriverSetPreFlashOB` | `SdiModeStill` |
| `801c0778` | `AeSetCaptureOB` | 8 | Breve; unica chiamata a `AeDriverSetCaptureOB` | `AeDriverSetCaptureOB` | `SdiModeStill` |
| `801c0780` | `AeInterfaceSeqParamInit` | 52 |  | `AeSeqTvInit`, `AeSeqSvInit`, `AeSeqAvInit` | `SdiModeVideo` |
| `801c07b4` | `AeInterfaceSeqTvInit` | 12 | Breve; unica chiamata a `AeSeqTvInit` | `AeSeqTvInit` | — |
| `801c07c0` | `AeInterfaceSeqSvInit` | 12 | Breve; unica chiamata a `AeSeqSvInit` | `AeSeqSvInit` | — |
| `801c07cc` | `AeInterfaceSeqAvInit` | 12 | Breve; unica chiamata a `AeSeqAvInit` | `AeSeqAvInit` | — |
| `801c07d8` | `AeStoroboPreSet` | 624 | Testi: `PREDUR : %d`, `PREDel : %d`, `CaptAV(%x), PreFAV(%x)` +2. Dati: `TV_FL_ON_CAPT_COMMON`, `PRE_DURATION`, `PRE_DURATION_TEST` | `AeSetOutInfoAE_OUTINFO_FLON`, `AeFlashSetMainFlash`, `AeSetOutInfoAE_OUTINFO_SEQNO`, `AeGetParamInfo`, `AeGetAeSysInfo` +15 | `AeCWBSetting`, `StroboLevelTest`, `AeDebugIso100ConfirmCapture`, `AeIso100AutoCaptureProcess`, `SeqforFlashTableFindFullDistance` +8 |
| `801c0a48` | `AeStoroboMainSet` | 408 | Testi: `CAPDUR : %d`, `CAPdel : %d` | `AeGetParamInfo`, `IsMakeFlashTable`, `AeDebugGetNewFlashSequenceTiming`, `AeFlashSetMainFlash`, `AeFlashCalcMainFlashDelay` +7 | `AeSeqControlPreFlash` |
| `801c0be0` | `AeFlashGetSelectedIncLum` | 12 | Restituisce `SelectedIncLum` | — | `FlashGainMixingForCapture` |
| `801c0bec` | `AeGetIndexCaptureLum` | 16 | Breve; unica chiamata a `AeGetPatchAveData` | `AeGetPatchAveData` | `AePostProcess` |
| `801c0bfc` | `AeFlashCalcCaptureLum` | 32 | Dati: `sAeStroboPatchCapture` | — | via puntatore: `AeGetIndexCaptureLum` |
| `801c0c1c` | `AeSetExifInfo` | 2840 | Testi: `mahpore`. Dati: `AeAvInfo`, `AePlUsedIrisInfo`, `AeZoomInfo` +35 | `AeGetParamInfo`, `AeGetAeSysInfo`, `I43_SetMemLocationPtr`, `I43_SetImageEXIF`, `GetSF_Values` | `AeDramManipulationCapture`, `TM_MainFCTCaptureVideoClip`, `TM_CaptureImage`, `CaptureImageContinuous`, `CaptureImage1ofAEB` +1 |
| `801c1734` | `AeTvalueToExifTv` | 60 | Dati: `ulExif_Exp` | — | `AeGetOSDTvInfo` |
| `801c1770` | `AeLSCPreview` | 124 | Dati: `gbLoadLSCT`, `aePreviewLSCBootcount`, `sAeSysInfo` +1 | `AeIsPreviewLSCEnable`, `AeSetLensShading` | `AeUpdateSysInfo` |
| `801c17ec` | `AeGetOutInfo` | 680 | Dati: `sAeOutInfo` | — | `AeGetOutInfoAE_OUTINFO_ADJIRISFIX`, `AeGetOutInfoAE_OUTINFO_ADJMODE`, `AeGetOutInfoAE_OUTINFO_SH1FLAG`, `AeSetOutInfoAE_OUTINFO_ADSCENE`, `AeSetOutInfoAE_OUTINFO_ACTON` +81 |
| `801c1a94` | `AeGetOutInfoAE_OUTINFO_ADJIRISFIX` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `AeUpdateSysInfo`, `AeSeqControlMain`, `AeCalcCaptureCommon` |
| `801c1ab0` | `AeGetOutInfoAE_OUTINFO_ADJMODE` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `SdiModeStill`, `AeReadBlackParam`, `AeDefectPixelSetting_PreviewInitial`, `AeDefectPixelSetting`, `AeSetCaptureGain` +9 |
| `801c1acc` | `AeGetOutInfoAE_OUTINFO_SH1FLAG` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `AeS1Rel`, `AeUpdateSysInfo`, `AeGetADSSceneMode`, `FD_Get_AFState`, `OTS_Get_AFState` |
| `801c1ae8` | `AeSetOutInfo` | 520 | Dati: `sAeOutInfo` | — | `AeSetOutInfoAE_OUTINFO_ADSCENE`, `AeSetOutInfoAE_OUTINFO_ACTON`, `AeSetOutInfoAE_OUTINFO_MOVIECAP`, `AeSetOutInfoAE_OUTINFO_IRISFIX`, `AeSetOutInfoAE_OUTINFO_NIGHTF` +38 |
| `801c1cf0` | `AeSetOutInfoAE_OUTINFO_ADSCENE` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeUpdateSysInfo` |
| `801c1d38` | `AeSetOutInfoAE_OUTINFO_ACTON` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeUpdateSysInfo` |
| `801c1d80` | `AeSetOutInfoAE_OUTINFO_MOVIECAP` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeConstructor`, `AeUpdateSysInfo` |
| `801c1dc8` | `AeSetOutInfoAE_OUTINFO_IRISFIX` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeConstructor`, `AeS1Rel`, `AeUpdateSysInfo`, `AeAdjustCapture`, `PM_PreviewIrisSet` +5 |
| `801c1e10` | `AeUpdateSysInfo` | 1216 | Dati: `sAeSysInfo`, `AeZoomInfo`, `sAeFDInfo` +2 | `AeGetSystemShootMode`, `AeGetSystemIrisIndex`, `AeGetSystemShSpeedIndex`, `AeGetSystemOZoomStep`, `AeGetSystemDZoomStep` +38 | `AeS1P2`, `AeGetOSDTvInfo`, `AeGetOSDAvInfo`, `AeSeqControlMain` |
| `801c22d0` | `AeGetParamInfo` | 120 | Dati: `AeParamArray` | — | `Af_Get_SysInfo`, `Af_Get_AeInfo`, `Af_GetAeParam`, `Af_GetFastAFMode`, `IPC_GetInfoSv` +70 |
| `801c2348` | `AeSetParamInfo` | 100 | Dati: `AeParamArray` | — | `AeConstructor`, `AeReadOnly`, `AeS1P1`, `AeS1P2`, `AeCWBSetting` +21 |
| `801c23ac` | `AeGetOSDTvInfo` | 284 | Testi: `%ds`, `1/%ds`, `%d.%ds` | `AeGetParamInfo`, `AeUpdateSysInfo`, `AeTvalueToExifTv`, `snprintf` | `DrawInfoAVTV` |
| `801c24c8` | `AeGetOSDAvInfo` | 264 | Testi: `F%d.%d`. Dati: `AeAvInfo`, `sAeSysInfo`, `AeZoomInfo` | `AeGetParamInfo`, `AeUpdateSysInfo`, `snprintf` | `DrawInfoAVTV` |
| `801c25d0` | `AeGetOutInfoAE_OUTINFO_S1DEV` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `AeS1P2`, `AeGetConvergedErrInfo`, `AeGetEVCInfo`, `AeCalcLockAV`, `AeCalcLockTV` +1 |
| `801c25ec` | `AeGetConvergedErrInfo` | 100 |  | `AeGetOutInfoAE_OUTINFO_S1DEV`, `AeIsShootModeMotion`, `IsSystemFlashOff` | — |
| `801c2650` | `AeGetEVCInfo` | 324 |  | `AeGetOutInfoAE_OUTINFO_S1DEV`, `IsSystemFlashOff` | — |
| `801c2794` | `AeSetOutInfoAE_OUTINFO_NIGHTF` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeCWBSetting`, `AeSetNoiseSubtractionFlag`, `Adj_VertLineDetectCapture`, `TM_CaptureImage` |
| `801c27dc` | `AeSetNoiseSubtractionFlag` | 228 | Dati: `TV_FRAME_SUB`, `ADC_LEVEL_THERMISTER` | `AeGetOutInfoAE_OUTINFO_ADJMODE`, `AeIsFDBlinkDetection`, `AeGetAeSysInfo`, `AeDebugNoiseSubtractionOff`, `AeSetOutInfoAE_OUTINFO_NIGHTF` +1 | `AeCalcCaptureMain` |
| `801c28c0` | `AeGetOutInfoAE_OUTINFO_CURLV` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `LcdBrightness`, `IPC_GetInfoLv`, `AwbSetFnacColorMatrix`, `AeGetDeltaEVMain`, `Adj_Led_Cmd_Test` +3 |
| `801c28dc` | `AeSetOutInfoAE_OUTINFO_CURLV` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeCalclationLiveview`, `AeCalclationMovie` |
| `801c2924` | `AeGetOutInfoAE_OUTINFO_SEQNO` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `AeVDControl`, `AeReadOnly`, `AeS1P1`, `AeS1P2`, `AeS1Rel` +3 |
| `801c2940` | `AeSetOutInfoAE_OUTINFO_SEQNO` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `SdiModeStill`, `AeStart`, `AeReadOnly`, `AeS1P1`, `AeS1P2` +7 |
| `801c2988` | `AeGetOutInfoAE_OUTINFO_CUREV` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | — |
| `801c29a4` | `AeSetOutInfoAE_OUTINFO_CUREV` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeCalclationLiveview`, `AeCalclationMovie` |
| `801c29ec` | `AeGetOutInfoAE_OUTINFO_AF1LV` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `Af_Get_Filter_Coring_By_Lv`, `Af_Get_AeInfo` |
| `801c2a08` | `AeSetOutInfoAE_OUTINFO_AF1LV` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeCalclationLiveview`, `AeCalclationMovie` |
| `801c2a50` | `AeGetOutInfoAE_OUTINFO_AF2LV` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `Af_Get_AeInfo`, `AwbGetLvFromAE`, `AwbGetCaptureLvFromAE` |
| `801c2a6c` | `AeSetOutInfoAE_OUTINFO_AF2LV` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeCalclationLiveview`, `AeCalclationMovie` |
| `801c2ab4` | `AeGetOutInfoAE_OUTINFO_IPCACB` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `IPC_GetInfoBackLight` |
| `801c2ad0` | `AeSetOutInfoAE_OUTINFO_IPCACB` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeCalclationLiveview` |
| `801c2b18` | `AeGetOutInfoAE_OUTINFO_AWBFLON` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `AwbIsCaptureFlashOn` |
| `801c2b34` | `AeSetOutInfoAE_OUTINFO_AWBFLON` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeS1P2` |
| `801c2b7c` | `AeGetOutInfoAE_OUTINFO_AWBEFFECT` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | — |
| `801c2b98` | `AeSetOutInfoAE_OUTINFO_AWBEFFECT` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | — |
| `801c2be0` | `AeGetOutInfoAE_OUTINFO_LOWLIMIT` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `AeCalcCaptureCommon` |
| `801c2bfc` | `AeSetOutInfoAE_OUTINFO_LOWLIMIT` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeCalclationLiveview` |
| `801c2c44` | `AeGetOutInfoAE_OUTINFO_TGTEV` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `AeS1P1`, `AeAdjustGain1` |
| `801c2c60` | `AeSetOutInfoAE_OUTINFO_TGTEV` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeCalclationLiveview`, `AeCalclationMovie` |
| `801c2ca8` | `AeGetOutInfoAE_OUTINFO_S1EV` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `AeS1P1`, `AeS1P2`, `PM_AESH1LV`, `AeLimGorithm`, `AeGetMainDuration` +5 |
| `801c2cc4` | `AeSetOutInfoAE_OUTINFO_S1EV` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeS1P1`, `AeS1P2` |
| `801c2d0c` | `AeGetOutInfoAE_OUTINFO_S1LV` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | — |
| `801c2d28` | `AeSetOutInfoAE_OUTINFO_S1LV` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeS1P2` |
| `801c2d70` | `AeSetOutInfoAE_OUTINFO_S1DEV` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeCalcCaptureMain` |
| `801c2db8` | `AeGetOutInfoAE_OUTINFO_FASTCV` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `AeSeqControlMovie`, `AeSeqControlLiveview`, `AeSeqControlMain`, `AeCalclationLiveview`, `AeCalclationMovie` |
| `801c2dd4` | `AeSetOutInfoAE_OUTINFO_FASTCV` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeStart`, `AeS1P1`, `AeCalclationLiveview`, `AeCalclationMovie` |
| `801c2e1c` | `AeGetOutInfoAE_OUTINFO_AECV` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `AeS1P1`, `AeSeqControlMovie`, `AeSeqControlLiveview` |
| `801c2e38` | `AeSetOutInfoAE_OUTINFO_AECV` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeConstructor`, `AeStart`, `AeS1P1`, `AeCalclationLiveview`, `AeCalclationMovie` |
| `801c2e80` | `AeGetOutInfoAE_OUTINFO_HAND` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `AeSetASRBasicSet`, `AeSetNoSFMode`, `SystemTimer`, `OSDShowHandOn` |
| `801c2e9c` | `AeSetOutInfoAE_OUTINFO_HAND` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeCalcCaptureCommon`, `AeCalcCaptureLTManual`, `AeCalcCaptureManual`, `AeCalcCaptureFirework`, `SFValueAccordingToLvAndSize` |
| `801c2ee4` | `AeGetOutInfoAE_OUTINFO_RESET` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `AeSeqControlStart`, `AeSeqControlMain` |
| `801c2f00` | `AeSetOutInfoAE_OUTINFO_RESET` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeStart`, `CaptureImageSingle` |
| `801c2f48` | `AeGetOutInfoAE_OUTINFO_ZOOM` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | — |
| `801c2f64` | `AeSetOutInfoAE_OUTINFO_ZOOM` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeConstructor` |
| `801c2fac` | `AeGetOutInfoAE_OUTINFO_IRISFIX` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `AeSeqControlMain`, `AeCalcLiveviewCommon`, `AeCalcMovieProgram` |
| `801c2fc8` | `AeGetOutInfoAE_OUTINFO_NIGHTF` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `SdiModeStill`, `AeDriverSetCaptureOB`, `AeSetLensShading`, `IPC_GetInfoFrameSub`, `Capture_Shutter1NoCard` +1 |
| `801c2fe4` | `AeGetOutInfoAE_OUTINFO_FLON` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `SdiModeStill`, `AeSetCaptureGain`, `AeDramManipulationCaptureSdic`, `AeReCalcTvSvByMotion`, `AeMakenoteReadWrite` +9 |
| `801c3000` | `AeSetOutInfoAE_OUTINFO_FLON` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `SdiModeStill`, `AeS1P2`, `AeStoroboPreSet`, `TM_CheckDefectPixel`, `StroboLevelTest` +3 |
| `801c3048` | `AeSetOutInfoAE_OUTINFO_SH1FLAG` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `HceMain`, `AeS1P1`, `AeS1Rel`, `SD_CaptureHandling`, `Capture_Shutter2` +3 |
| `801c3090` | `AeGetOutInfoAE_OUTINFO_MOVIECAP` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | — |
| `801c30ac` | `AeGetOutInfoAE_OUTINFO_CAPT` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `Interrupt_TvSvSetting`, `Interrupt_IRISSetting` |
| `801c30c8` | `AeSetOutInfoAE_OUTINFO_CAPT` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `SdiModeStill`, `AeStart`, `AeStoroboPreSet`, `AeAdjustCapture`, `TM_CaptureImage` +2 |
| `801c3110` | `AeSetOutInfoAE_OUTINFO_ADJMODE` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `TM_OBCheck`, `TM_CheckDefectPixel`, `TM_CheckSTROBOadj`, `AeAdjustBlackLiveview`, `AeAdjustGain1` +8 |
| `801c3158` | `AeGetOutInfoAE_OUTINFO_ACTON` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `AeSeqControlMain`, `AeCalclationMovie` |
| `801c3174` | `AeGetOutInfoAE_OUTINFO_IRISWAIT` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `AeSeqControlMovie`, `AeSeqControlLiveview`, `AeCalclationLiveview`, `AeCalclationMovie` |
| `801c3190` | `AeSetOutInfoAE_OUTINFO_IRISWAIT` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeStart`, `AeCalcLiveviewCommon`, `AeCalcMovieProgram` |
| `801c31d8` | `AeGetOutInfoAE_OUTINFO_LCDONWAIT` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `S_ControlLcdon`, `AeSeqControlLiveview` |
| `801c31f4` | `AeSetOutInfoAE_OUTINFO_LCDONWAIT` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeSeqControlMovie`, `AeSeqControlLiveview` |
| `801c323c` | `AeSetOutInfoAE_OUTINFO_ADJIRISFIX` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `Cmd_AE`, `Adj_Af_ResolCaptureDefaultSetting` |
| `801c3284` | `AeGetOutInfoAE_OUTINFO_POSTAEGAIN` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | — |
| `801c32a0` | `AeSetOutInfoAE_OUTINFO_POSTAEGAIN` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeDramManipulationCaptureSdic` |
| `801c32e8` | `AeGetOutInfoAE_OUTINFO_AFMINGAIN` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | — |
| `801c3304` | `AeSetOutInfoAE_OUTINFO_AFMINGAIN` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | — |
| `801c334c` | `AeGetOutInfoAE_OUTINFO_AFMAXGAIN` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | — |
| `801c3368` | `AeSetOutInfoAE_OUTINFO_AFMAXGAIN` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | — |
| `801c33b0` | `AeGetOutInfoAE_OUTINFO_LVLOW` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `IPC_GetInfoNoLight` |
| `801c33cc` | `AeSetOutInfoAE_OUTINFO_LVLOW` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeDramManipulationCaptureSdic` |
| `801c3414` | `AeGetOutInfoAE_OUTINFO_IPCSVSHIFT` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `IPC_GetInfoSv`, `Awb_GetInfoSV` |
| `801c3430` | `AeSetOutInfoAE_OUTINFO_IPCSVSHIFT` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeS1P2` |
| `801c3478` | `AeGetOutInfoAE_OUTINFO_BLACKCHECK` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | — |
| `801c3494` | `AeSetOutInfoAE_OUTINFO_BLACKCHECK` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | — |
| `801c34dc` | `AeGetOutInfoAE_OUTINFO_ADSCENE` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `AeDriverSetCaptureOB`, `AeSetCaptureGain`, `AeS1P2`, `AeReCalcTvSvByMotion`, `AeGetADSFlashMode` +1 |
| `801c34f8` | `AeGetOutInfoAE_OUTINFO_ADSCENES1` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `IPC_GetInfoAutoScene` |
| `801c3514` | `AeSetOutInfoAE_OUTINFO_ADSCENES1` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeS1P2` |
| `801c355c` | `AeGetOutInfoAE_OUTINFO_ASFACE` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `AeCalcCaptureCommon` |
| `801c3578` | `AeSetOutInfoAE_OUTINFO_ASFACE` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeGetDeltaEVMain` |
| `801c35c0` | `AeGetOutInfoAE_OUTINFO_ACBL` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `IPC_GetInfoAcbLow` |
| `801c35dc` | `AeSetOutInfoAE_OUTINFO_ACBL` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeS1P2` |
| `801c3624` | `AeGetOutInfoAE_OUTINFO_ACBH` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `IPC_GetInfoAcbHigh` |
| `801c3640` | `AeSetOutInfoAE_OUTINFO_ACBH` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeS1P2` |
| `801c3688` | `AeGetOutInfoAE_OUTINFO_S1_SMEARCOLOR` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | — |
| `801c36a4` | `AeSetOutInfoAE_OUTINFO_S1_SMEARCOLOR` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | — |
| `801c36ec` | `AeGetOutInfoAE_OUTINFO_ZOOM_SMEARCOLOR` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | — |
| `801c3708` | `AeSetOutInfoAE_OUTINFO_ZOOM_SMEARCOLOR` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | — |
| `801c3750` | `AeGetOutInfoAE_OUTINFO_ZOOMIRISSTEP` | 28 | Breve; unica chiamata a `AeGetOutInfo` | `AeGetOutInfo` | `Interrupt_TvSvSetting`, `AeSeqControlMain`, `Interrupt_IRISSetting`, `AeCalclationLiveview`, `AeCalclationMovie` |
| `801c376c` | `AeSetOutInfoAE_OUTINFO_ZOOMIRISSTEP` | 72 |  | `AeGetOutInfo`, `AeSetOutInfo` | `AeConstructor`, `Interrupt_TvSvSetting`, `AeSeqControlMain`, `Interrupt_IRISSetting` |
| `801c37b4` | `AeGetSysInfoTVZoomFL` | 12 | Restituisce `sAeSysInfo+0x12` | — | `AeGetOneMainDuration`, `AeGetSelectdIndex`, `Calc_TargetLum`, `AeGetMainDuration`, `AEDISDecide` |
| `801c37c0` | `AeGetSysInfoAVZoom` | 12 | Restituisce `sAeSysInfo+0xe` | — | `STW_AE_Scene_Get_CurrentApex`, `AwbGetLvFromAE`, `AwbGetCaptureLvFromAE` |
| `801c37cc` | `AeGetSysInfoShootMode` | 12 | Restituisce `sAeSysInfo+0x18` | — | `SdiModeStill`, `AwbCwbCapturemode` |
| `801c37d8` | `AeGetSysInfoMeter` | 12 | Restituisce `sAeSysInfo+0x2` | — | `AeGetSelectdIndex`, `AeLimGorithm`, `Calc_TargetLum`, `AeGetMainDuration` |
| `801c37e4` | `AeGetSysInfoZoomPos` | 12 | Restituisce `sAeSysInfo+0x1c` | — | `AeDebugFindLSCRatioS1` |
| `801c37f0` | `AeGetSysInfoSVSet` | 12 | Restituisce `sAeSysInfo+0x4` | — | `AeGetMainDuration` |
| `801c37fc` | `AeGetSysInfoAEMode` | 12 | Restituisce `sAeSysInfo+0xa` | — | `AeGetMainDuration` |
| `801c3808` | `AeGetSysInfoFlashMode` | 12 | Restituisce `sAeSysInfo+0xc` | — | `STW_AE_Get_StroboMode`, `AeGetMainDuration` |
| `801c3814` | `AeGetSysInfoEVCShift` | 12 | Restituisce `sAeSysInfo+0x16` | — | `Calc_TargetLum` |
| `801c3820` | `AeGetSysInfoStroboLevel` | 12 | Restituisce `sAeSysInfo+0x2a` | — | — |
| `801c382c` | `AeGetSysInfoAEBCount` | 12 | Restituisce `sAeSysInfo+0x1a` | — | `SdiModeStill` |
| `801c3838` | `AeGetLiveviewPatch` | 12 | Dati: `sAePatchLiveview` | — | `STW_AE_Scene_Get_PatchY_Address`, `STW_AE_Scene_Get_PatchR_Address`, `STW_AE_Scene_Get_PatchG_Address`, `STW_AE_Scene_Get_PatchB_Address`, `STW_AE_Scene_Get_PatchH_Address` |
| `801c3844` | `AeGetParamInfo_AE_CAPT_PARAM_Avalue` | 36 | Breve; unica chiamata a `AeGetParamInfo` | `AeGetParamInfo` | — |
| `801c3868` | `AeGetParamInfo_AE_CAPT_PARAM_Tvalue` | 36 | Breve; unica chiamata a `AeGetParamInfo` | `AeGetParamInfo` | `IsOISEnbledShutterSpeed` |
| `801c388c` | `AeGetParamInfo_AE_CAPT_PARAM_Svalue` | 36 | Breve; unica chiamata a `AeGetParamInfo` | `AeGetParamInfo` | — |
| `801c38b0` | `AeGetPreviewYpatchAddress` | 12 | Dati: `sAePatchLiveview` | — | `Af_ydatacheck` |
| `801c38bc` | `AeGetIrisOpenAValue` | 36 | Breve; unica chiamata a `AeGetCurrPlAv`. Dati: `AE_IRIS_STEP_OPEN` | `AeGetCurrPlAv` | `AeStoroboPreSet`, `AeFlickerReduce`, `GetAVInfo` |
| `801c38e0` | `AeReadLensShading` | 108 | Dati: `gbLoadLSCT` | `AeReadLSCParam`, `AeZoomInfoLSCInit`, `AeReadLensShadingLutFile`, `AeGetLSCAdjustTableCount` | `Init_LoadResource` |
| `801c394c` | `AeReadDefect` | 8 | Breve; unica chiamata a `AeReadDefectParam` | `AeReadDefectParam` | `Init_LoadResource` |
| `801c3954` | `AeTerminate` | 56 |  | `AeHWSetStatisticsPattern`, `AeHWDebugSleep`, `AeHWSetCameraMode`, `AeHWWaitForCameraMode` | `AeStart_Adj`, `AeAdjustCapture`, `TM_OBCheck`, `TM_CheckShutterGainAdj`, `AeAdjustGain1` +5 |
| `801c398c` | `AeStart_Adj` | 72 |  | `AeTerminate`, `SensorConfigView`, `AeConstructor`, `AeStart`, `AwbInitial` +2 | `AeAdjustCaptureForDP`, `AeGetLiveviewCenterRGBValue`, `AeAdjustCapture`, `AeAdjustGain1`, `StroboLevelTest` |
| `801c39d4` | `AeSystemBasicSetting` | 100 |  | `AeSetSystemSceneMode`, `AeHWSetConfig`, `AeHWGetConfig`, `AwbManualWB` | `TM_CheckShutterGainAdj`, `TM_CheckLensShading`, `StroboLevelTest` |
| `801c3a38` | `AeGetLiveviewCenterRGBValue` | 124 | Dati: `sAePatchTest` | `AeStart_Adj`, `AeReadOnly`, `AeGetCenterRGBPatch` | `AeAdjustBlackLiveview`, `AeAdjustMShutter`, `AeAdjustIRIS` |
| `801c3ab4` | `AeAdjustCapture` | 552 |  | `AeStart_Adj`, `AeReadOnly`, `TempIPC_NR_FilterON`, `AeSetOutInfoAE_OUTINFO_CAPT`, `SensorConfigCapture` +12 | `AeAdjustCaptureForDP`, `AeGetStroboCaptureCenterRGBValue`, `AeGetCaptureCenterRGBValue`, `AeAdjustLSC`, `AeAdjustLSCRatio` +2 |
| `801c3cdc` | `AeGetStroboCaptureCenterRGBValue` | 188 | Dati: `sAeStroboPatchCapture` | `AeAdjustCapture`, `AeGetCenterRGBStroboPatch` | `StroboLevelTest` |
| `801c3d98` | `AeGetCaptureCenterRGBValue` | 112 | Dati: `sAePatchCapture` | `AeAdjustCapture`, `AeGetCenterRGBPatch` | `AeAdjustBlackCapture`, `AeAdjustGain2` |
| `801c3e08` | `PM_AeLock` | 8 | Breve; unica chiamata a `AeSetOutInfoAE_OUTINFO_SEQNO` | `AeSetOutInfoAE_OUTINFO_SEQNO` | `Cmd_AE` |
| `801c3e10` | `PM_AeUnLock` | 8 | Breve; unica chiamata a `AeSetOutInfoAE_OUTINFO_SEQNO` | `AeSetOutInfoAE_OUTINFO_SEQNO` | `Cmd_AE` |
| `801c3e18` | `PM_ShutterOpen` | 8 | Breve; unica chiamata a `AeOpenShutter` | `AeOpenShutter` | `Cmd_AE` |
| `801c3e20` | `PM_ShutterClose` | 8 | Breve; unica chiamata a `AeCloseShutter` | `AeCloseShutter` | `Adj_VertLineDetectCapture`, `Cmd_AE` |
| `801c3e28` | `PM_IrisSet` | 56 | Dati: `AE_IRIS_STEP_MIN`, `AeAvInfo` | `AeSetIRIS` | — |
| `801c3e60` | `PM_PreviewIrisSet` | 12 | Breve; unica chiamata a `AeSetOutInfoAE_OUTINFO_IRISFIX` | `AeSetOutInfoAE_OUTINFO_IRISFIX` | `Cmd_AE` |
| `801c3e6c` | `PM_PreviewExposureSet` | 16 | Breve; unica chiamata a `AeSetLiveviewEShutter` | `AeSetLiveviewEShutter` | `Cmd_AE` |
| `801c3e7c` | `PM_PreviewGainSet` | 12 | Breve; unica chiamata a `AeSetLiveviewGain` | `AeSetLiveviewGain` | `Cmd_AE` |
| `801c3e88` | `Get_ALamp_Lum_Check` | 72 | Dati: `sAePatchLiveview` | — | `Adj_Led_Cmd_Test` |
| `801c3ed0` | `PM_AESH1LV` | 120 | Dati: `sSysSet`, `gZoomStatus` | `AeGetOutInfoAE_OUTINFO_S1EV` | `TM_DisplayAE_LV` |
| `801c3f48` | `AeReadParameter` | 60 |  | `AeReadBlackParam`, `AeReadLSCParam`, `AeReadDefectParam`, `ReadMShutterParam`, `AeReadGainParam` +1 | `AeConstructor`, `AeAdjustBlackLiveview`, `AeAdjustBlackCapture`, `AeAdjustGain1`, `AeAdjustGain2` +3 |
| `801c3f84` | `TM_OBCheck` | 984 | Testi: `PREVIEW OB SETTING`, `R: %d G: %d B: %d`, `Adjust Success!!` +2 | `AeGetMaxOBAdjustIso`, `AeAdjustFileWritingforOB`, `AeReadBlackParam`, `AeDriverSetPreviewCaptureOBInit`, `AeTerminate` +8 | `TM_ParamSettingOBCheck` |
| `801c435c` | `TM_CheckDefectPixel` | 1984 | Testi: `DEFECT PIXEL(CAPT AELONG)`, `C:\DefectivePixVd0.bin`, `DEFECT PIXEL(LIVE_HALF)` +5. Dati: `_libc_data` | `AeSetOutInfoAE_OUTINFO_ADJMODE`, `I43_SetParam`, `PwmTimerLedEnable`, `SetSysFlashMode`, `AeSetOutInfoAE_OUTINFO_FLON` +8 | `TM_ParamSettingDefectivePixel` |
| `801c4b1c` | `TM_CheckShutterGainAdj` | 1144 | Testi: `Gain1   :%s`, `Gain2   :%s`, `Shutter :%s` +1 | `AeTerminate`, `FuncAf_Drv_MoveZoomStep`, `AeSystemBasicSetting`, `AeHWSetConfig`, `AeAdjustIRIS` +6 | `TM_ParamSettingShutterClose` |
| `801c4f94` | `TM_CheckLensShading` | 1052 | Testi: `C:\LSCLUT%d,BIN`, `LensShading`, `Lens Shading Final NG!!!` +2 | `AeSystemBasicSetting`, `AeHWSetConfig`, `sprintf`, `DirectFsDelete`, `AwbSetGatheringMode` +15 | `TM_ParamSettingLensShading` |
| `801c53b0` | `TM_CheckSTROBOadj` | 64 |  | `AeSetOutInfoAE_OUTINFO_ADJMODE`, `StroboLevelTest` | `TM_ParamSettingSTROBOadj` |
| `801c53f0` | `AeAdjSetCaptureFixVarFlag` | 12 | Imposta `aeAdjCaptureFixVarFlag` | — | `Cmd_AE` |
| `801c53fc` | `AeAdjGetCaptureFixVarFlag` | 12 | Restituisce `aeAdjCaptureFixVarFlag` | — | `AeS1P2` |
| `801c5408` | `AeAdjSaveCaptureFixVar` | 100 | Dati: `aeAdjFixParam` | `AeConvDefault2AdjustedAv` | `Cmd_AE` |
| `801c546c` | `AeAdjSetCaptureFixVar` | 72 | Dati: `aeAdjFixParam` | `AeSetParamInfo` | `AeS1P2` |
| `801c54b4` | `AeGetLSCStatus` | 12 | Restituisce `LscOnOffFlag` | — | `AeSetLensShading` |
| `801c54c0` | `AeSetLSCStatus` | 12 | Imposta `LscOnOffFlag` | — | `PM_LSC_ON_OFF` |
| `801c54cc` | `PM_LSC_ON_OFF` | 40 |  | `AeReadLSCParam`, `AeSetLSCStatus` | `Cmd_AE` |
| `801c54f4` | `AeAeGetSceneMode` | 380 | Chiama tramite puntatore | `AeGetSystemSceneMode` | `AeUpdateSysInfo` |
| `801c5670` | `AeGetSystemShootMode` | 12 | Restituisce `sSysSet+0x6` | — | `AeUpdateSysInfo` |
| `801c567c` | `AeGetSystemMeter` | 80 | Dati: `sSysSet` | — | `AeUpdateSysInfo` |
| `801c56cc` | `AeGetSystemThermisterADCValue` | 28 | Breve; unica chiamata a `ReadSensorThermisterADCValue` | `ReadSensorThermisterADCValue` | `AeUpdateSysInfo` |
| `801c56e8` | `AeGetSystemFrameRate` | 72 |  | `AeHWGetConfig` | `AeUpdateSysInfo` |
| `801c5730` | `AeGetSystemISO` | 156 | Dati: `sSysSet` | — | `AeUpdateSysInfo` |
| `801c57cc` | `AeGetSystemIrisIndex` | 12 | Restituisce `sSysSet+0xac` | — | `AeUpdateSysInfo` |
| `801c57d8` | `AeGetSystemShSpeedIndex` | 12 | Restituisce `sSysSet+0x28` | — | `AeUpdateSysInfo` |
| `801c57e4` | `AeGetSystemwFlashMode` | 120 | Dati: `sSysSet` | — | `AeUpdateSysInfo`, `AeLimGorithm`, `AeGetMainDuration` |
| `801c585c` | `IsSystemFlashOff` | 16 | Dati: `sSysSet` | — | `AeGetConvergedErrInfo`, `AeGetEVCInfo` |
| `801c586c` | `AeGetSystemOZoomStep` | 12 | Restituisce `gZoomStatus+0xa` | — | `AeUpdateSysInfo`, `AeAdjustLSCRatio`, `AeDebugFindLSCRatioS1`, `AeDebugFindLSCRatioWideReleaseKey` |
| `801c5878` | `AeGetSystemDZoomStep` | 12 | Restituisce `sSensorConfig` | — | `AeUpdateSysInfo` |
| `801c5884` | `AeGetSystemEVC` | 12 | Restituisce `sSysSet+0xc` | — | `AeUpdateSysInfo`, `AeDebugDisplayYRGB` |
| `801c5890` | `AeGetSystemContrast` | 12 | Restituisce `sSysSet+0x26` | — | `AeUpdateSysInfo` |
| `801c589c` | `AeGetSystemFocusZone` | 12 | Restituisce `sSysSet+0xa` | — | `AeUpdateSysInfo` |
| `801c58a8` | `AeSystemShutterIndexToAV` | 416 | Chiama tramite puntatore | — | `AeUpdateSysInfo` |
| `801c5a48` | `AeSystemLTShutterIndexToAV` | 120 | Chiama tramite puntatore | — | `AeUpdateSysInfo` |
| `801c5ac0` | `AeSystemEVCSetToAeEVCShift` | 200 | Chiama tramite puntatore | — | `AeUpdateSysInfo` |
| `801c5b88` | `AeSystemShootModeToAeShootMode` | 92 |  | — | `AeUpdateSysInfo` |
| `801c5be4` | `AeSystemContrastToAeContrast` | 108 | Chiama tramite puntatore | — | `AeUpdateSysInfo` |
| `801c5c50` | `AeSystemFocusZoneToAeFocusZone` | 20 |  | — | `AeUpdateSysInfo` |
| `801c5c64` | `AeGetSystemPhotoStyler` | 144 | Dati: `sSysSet` | — | `AeUpdateSysInfo`, `AeDramManipulationCapture` |
| `801c5cf4` | `AeGetSystemFDToneLevel` | 72 | Dati: `sSysSet` | — | `AeUpdateSysInfo`, `AeDramManipulationCapture` |
| `801c5d3c` | `AeGetSystemTestMode` | 12 | Restituisce `sSysSet+0xaa` | — | `AeDefectPixelSetting_PreviewInitial`, `AeDefectPixelSetting`, `AeReadDefectParam`, `AeSetLensShading`, `AeS1P1` +1 |
| `801c5d48` | `AeSetSystemTestMode` | 12 | Imposta `sSysSet+0xaa` | — | `SeqforFlashTable` |
| `801c5d54` | `AeGetSystemBootupDone` | 20 | Dati: `gSYSTEM` | — | `AeUpdateSysInfo` |
| `801c5d68` | `AeIsAfOpenFinish` | 12 | Restituisce `AF_bOpenFinish` | — | `AeIsSomethingMoving` |
| `801c5d74` | `AeIsShootModeMotion` | 36 | Breve; unica chiamata a `AeHWGetConfig` | `AeHWGetConfig` | `AeGetConvergedErrInfo` |
| `801c5d98` | `AeIsAviCaputring` | 20 | Dati: `gSYSTEM` | — | `AeUpdateSysInfo` |
| `801c5dac` | `AeGetFaceDetectionInfo` | 292 |  | `For_3A_Get_Face_Enable`, `For_3A_Get_Face_Info`, `IPC_GetRectOnLDC` | `AeGetFDInfo` |
| `801c5ed0` | `AeGetFD_DET_WIDTH` | 8 | Restituisce sempre 360 | — | — |
| `801c5ed8` | `AeGetFD_DET_HEIGHT` | 8 | Restituisce sempre 270 | — | — |
| `801c5ee0` | `AeIsLensDriving` | 92 |  | `AF_GetZoomOpenClose_Run_Flag`, `AF_Get_Saf_Run_Flag`, `AF_GetZoomStatus` | `AeIsSomethingMoving` |
| `801c5f3c` | `AeIsLensDrivingAF` | 28 | Breve; unica chiamata a `AF_Get_Saf_Run_Flag` | `AF_Get_Saf_Run_Flag` | `AeSeqControlMain` |
| `801c5f58` | `AeIsLensDrivingZoom` | 28 | Breve; unica chiamata a `AF_GetZoomStatus` | `AF_GetZoomStatus` | `AeSeqControlMovie`, `AeSeqControlLiveview` |
| `801c5f98` | `AeInterfaceGetAwbRGain` | 28 | Breve; unica chiamata a `AwbGetPreviewRGain` | `AwbGetPreviewRGain` | `AeGetDeltaEVMain` |
| `801c5fb4` | `AeInterfaceGetAwbBGain` | 28 | Breve; unica chiamata a `AwbGetPreviewBGain` | `AwbGetPreviewBGain` | `AeGetDeltaEVMain` |
| `801c5fd0` | `AeGetFDInfo` | 140 |  | `AeGetOutInfoAE_OUTINFO_SEQNO`, `AeIsPrimaryBootDone`, `FD_FRStatus`, `AeGetFaceDetectionInfo` | `AeUpdateSysInfo` |
| `801c605c` | `AeIsSomethingMoving` | 92 |  | `AeIsAfOpenFinish`, `AeIsLensDriving`, `GetSysChargingStrobo` | `AeUpdateSysInfo` |
| `801c60b8` | `AeGetADSSceneMode` | 372 | Chiama tramite puntatore | `AeGetOutInfoAE_OUTINFO_SH1FLAG`, `ADS_GetPreviewScene_3A`, `ADS_GetS1Scene_3A` | `AeUpdateSysInfo` |
| `801c622c` | `AeGetADSFlashMode` | 124 | Chiama tramite puntatore | `AeGetOutInfoAE_OUTINFO_ADSCENE` | `AeUpdateSysInfo` |
| `801c62a8` | `AeGetLDCOffset` | 16 | Breve; unica chiamata a `IPC_GetLDCOffset` | `IPC_GetLDCOffset` | `AeLensShadingForCapture_YUVSdic` |
| `801c62b8` | `AeSystemFlashToAeFlashMode` | 116 | Chiama tramite puntatore | — | `Capture_FlashSetting`, `CaptureImageSingle` |
| `801c632c` | `AeGetSensorViewStartX` | 16 | Dati: `sSensorConfig` | — | `AeModifyDefectBin`, `AeAdjustCaptureForDP` |
| `801c633c` | `AeGetSensorViewStartY` | 16 | Dati: `sSensorConfig` | — | `AeModifyDefectBin`, `AeAdjustCaptureForDP` |
| `801c634c` | `AeGetSensorViewSizeX` | 16 | Dati: `sSensorConfig` | — | `AeModifyDefectBin`, `AeAdjustCaptureForDP` |
| `801c635c` | `AeGetSensorViewSizeY` | 16 | Dati: `sSensorConfig` | — | `AeModifyDefectBin`, `AeAdjustCaptureForDP` |
| `801c636c` | `AeGetSensorCaptureStartX` | 16 | Dati: `sSensorConfig` | — | `AeAdjustCaptureForDP` |
| `801c637c` | `AeGetSensorCaptureStartY` | 16 | Dati: `sSensorConfig` | — | `AeAdjustCaptureForDP` |
| `801c638c` | `AeGetSensorCaptureSizeX` | 16 | Dati: `sSensorConfig` | — | `AeAdjustCaptureForDP` |
| `801c639c` | `AeGetSensorCaptureSizeY` | 16 | Dati: `sSensorConfig` | — | `AeAdjustCaptureForDP` |
| `801c63ac` | `AeIsPME2PromSave` | 8 | Breve; unica chiamata a `PM_IsE2promSave` | `PM_IsE2promSave` | `TM_OBCheck`, `TM_CheckLensShading`, `AeAdjustBlackLiveview`, `AeAdjustBlackCapture`, `AeAdjustGain1` +6 |
| `801c63b4` | `AeIsFAFCondition` | 8 | Restituisce sempre 0 | — | `AeDecisionFAF` |
| `801c63bc` | `AeIsSmartAutoMode` | 20 | Dati: `gModeStatus` | — | `AeVDControl`, `AeS1P2`, `AeS1Rel` |
| `801c63d0` | `AeIsSmartAutoPreview` | 32 | Breve; unica chiamata a `SmartAuto_GetStatus` | `SmartAuto_GetStatus` | `AeVDControl` |
| `801c63f0` | `AeSmartAuto_SceneDetectOnPreview` | 8 | Breve; unica chiamata a `SmartAuto_SceneDetectOnPreview` | `SmartAuto_SceneDetectOnPreview` | `AeVDControl` |
| `801c63f8` | `AeSetSmartAutoS1` | 36 |  | `SmartAuto_SetStatus`, `SmartAuto_SceneDetectOnSh1`, `SmartAuto_SetScene_ForTripod` | `AeS1P2` |
| `801c641c` | `AeSetSmartAutoS1Rel` | 28 |  | `SmartAuto_SetStatus`, `SmartAuto_InitScene_ForTripodAction` | `AeS1Rel` |
| `801c6438` | `AeSetASRBasicSet` | 52 |  | `ASRBasicSet`, `AeGetOutInfoAE_OUTINFO_HAND`, `OSDShowHandOn` | `AeS1P2` |
| `801c646c` | `AeSetNoSFMode` | 52 |  | `SetSF_Values`, `AeGetOutInfoAE_OUTINFO_HAND`, `OSDShowHandOn` | `AeS1P2` |
| `801c64a0` | `AeIsSFValueLowlight` | 36 | Breve; unica chiamata a `GetSF_Values` | `GetSF_Values` | `AeCWBSetting` |
| `801c64c4` | `AeSetSFvalueHighlight` | 8 | Breve; unica chiamata a `SetSF_Values` | `SetSF_Values` | `AeCWBSetting` |
| `801c64cc` | `AeADS_Set_3A_TripodResult` | 8 | Breve; unica chiamata a `ADS_Set_3A_TripodResult` | `ADS_Set_3A_TripodResult` | `AeS1P1` |
| `801c64d4` | `AeSmartAuto_ActionTripodOnSh1Press` | 8 | Breve; unica chiamata a `SmartAuto_ActionTripodOnSh1Press` | `SmartAuto_ActionTripodOnSh1Press` | `AeS1P1` |
| `801c64dc` | `AeIsFDBlinkDetection` | 36 | Breve; unica chiamata a `FD_GetMode` | `FD_GetMode` | `AeSetNoiseSubtractionFlag` |
| `801c6500` | `AeSendLVMessageForADS_CAF` | 8 | Vuota: non fa nulla | — | `AeCalclationLiveview` |
| `801c6508` | `AeAdjustBlackLiveview` | 512 | Dati: `AE_IRIS_STEP_OPEN` | `AeGetCurrPlAv`, `AeSetOutInfoAE_OUTINFO_ADJMODE`, `AeReadParameter`, `AeDriverSetPreviewCaptureOBOff`, `AeCloseShutter` +3 | `TM_OBCheck` |
| `801c6708` | `AeAdjustBlackCapture` | 572 | Testi: `MShutter error!!`. Dati: `AE_IRIS_STEP_OPEN` | `OBAdjustGetOBStartE2promAddress`, `AeGetCurrPlAv`, `AeReadParameter`, `AeDriverSetPreviewCaptureOBOff`, `AeCloseShutter` +5 | `TM_OBCheck` |
| `801c6944` | `AeAdjustGain1` | 484 | Testi: `GAIN1 ADJUST`, `Gain1 = %d`, `Adjust Range ERROR!!` +1. Dati: `AE_IRIS_STEP_OPEN`, `GainAdjust1` | `AeHWScreenClear`, `AeHWScreenTextOut`, `AeSetOutInfoAE_OUTINFO_ADJMODE`, `AeReadParameter`, `AeDriverSetPreviewCaptureOBInit` +10 | `TM_CheckShutterGainAdj` |
| `801c6b28` | `AeAdjustGain2` | 716 | Testi: `GAIN2 ADJUST`, `CaptureG: %d`, `Gain2   : %d` +2. Dati: `GainAdjust2` | `AeGetTargetGain2`, `AeGetAdjustGain2AValue`, `AeGetAdjustGain2TValue`, `AeGetAdjustGain2SValue`, `AeHWScreenClear` +14 | `TM_CheckShutterGainAdj` |
| `801c706c` | `AeDriverMS_SetMShutOn` | 12 | Imposta `MShutOn` | — | `AeAdjustMShutter` |
| `801c7078` | `MShutAdjPWMStart` | 8 | Breve; unica chiamata a `AeHWMShutAdjPWMStart` | `AeHWMShutAdjPWMStart` | `Interrupt_IRISSetting` |
| `801c7080` | `AeDriverMS_GetMShutOn` | 12 | Restituisce `MShutOn` | — | `AeSeqControlReadOnly` |
| `801c708c` | `AeModifyLensShadingLut` | 8 | Vuota: non fa nulla | — | — |
| `801c7094` | `AeLensShadingForCapture_YUVSdic` | 540 | Dati: `LS_PATCH` | `AeGetLDCOffset` | `LensShadingForCapture_YUV` |
| `801c72b0` | `AeLensCornerShadingCheck_YUVSdic` | 420 | Dati: `AeLensCornerShade` | `AeGetYValueYUV` | `AeLensCornerShadingCheck_YUV` |
| `801c7454` | `AeClacLSCRatio` | 860 | Testi: `%3d %3d %3d %3d %3d %3d`, `Ratio %3f`. Dati: `LS_PATCH` | `AeHWScreenTextOut`, `__floatsisf`, `__extendsfdf2`, `__muldf3`, `__divdf3` +2 | `AeAdjustLSCRatio` |
| `801c77b0` | `AeAdjustLSC` | 448 | Testi: `LensShading Success!`, `LensShading Failure! (%d)`. Dati: `AeZoomInfo`, `LSCADJ_LUT_TVALUE`, `LSCADJ_LUT_AVALUE` +2 | `AeGetAeSysInfo`, `AeReadParameter`, `AeDriverSetPreviewCaptureOBInit`, `AeSetGammaCapture`, `AeTerminate` +13 | `TM_CheckLensShading` |
| `801c7970` | `AeAdjustLSCRatio_PatchValidCheck` | 60 |  | — | `AeAdjustLSCRatio` |
| `801c79ac` | `AeFileFirstLineCheck` | 112 |  | `DirectFsFileOpen`, `DirectFsFileRead`, `DirectFsFileClose` | `AeAdjustFileWritingforLensShading_GB`, `AeAdjustFileWritingforShutter`, `AeAdjustFileWritingforMultiIrisShift`, `AeAdjustFileWritingforCCDGain`, `AeAdjustFileWritingforOB` +1 |
| `801c7a1c` | `AeAdjustFileWritingforLensShading_GB` | 1784 | Testi: `i:\%s_LENS_SHADING.CSV`, `%d,`, `ULTR,` +25. Dati: `aeszProjectName` | `sprintf`, `AeFileFirstLineCheck`, `DirectFsFileOpen`, `strlen`, `DirectFsFileWrite` +2 | `TM_CheckLensShading`, `AeAdjustLSCRatio` |
| `801c8114` | `AeAdjustLSCRatio` | 1788 | Testi: `0 Patch Found!!`, `LT: %2d    RT: %2d`, `LB: %2d    RB: %2d` +4. Dati: `AeZoomInfo`, `LSCADJ_RATIO_TVALUE`, `LSCADJ_RATIO_SVALUE` +2 | `AeHWGetConfig`, `AeGetAeSysInfo`, `AeHWWaitForViewAfterCapture`, `AeSetOutInfoAE_OUTINFO_ADJMODE`, `AeHWScreenClear` +21 | `TM_CheckLensShading` |
| `801c8810` | `AeAdjustFileWritingforShutter` | 768 | Testi: `i:\%s_SH_CLOSE.CSV`, `%-8d,`, `%-8d,%-8d,%-8d,` +10. Dati: `aeszProjectName` | `sprintf`, `AeFileFirstLineCheck`, `DirectFsFileOpen`, `strlen`, `DirectFsFileWrite` +1 | `AeAdjustMShutter` |
| `801c8b10` | `AeAdjustMShutter` | 1848 | Testi: `SHUTTER ADJUST`, `SHUTTER ADJ FAIL!!`, `ERROR CODE %d,%d` +1. Dati: `MSHUTADJ_TVALUE`, `MSHUTADJ_SVALUE`, `AeAvInfo` | `AeGetSensorMode`, `AeDriverMS_CcdClk`, `AeDriverMS_CclkPerHd`, `AeDriverMS_GetExpTimeTable`, `AeAdjust_MShutterStartIris` +19 | `TM_CheckShutterGainAdj` |
| `801c9248` | `AeAdjustFileWritingforMultiIrisShift` | 580 | Testi: `i:\%s_IRIS_SHIFT.csv`, `IRIS%d, Gvalue%d,`, `Result,` +3. Dati: `aeszProjectName` | `sprintf`, `AeFileFirstLineCheck`, `DirectFsFileOpen`, `strlen`, `DirectFsFileWrite` +1 | `AeAdjustIRIS` |
| `801c948c` | `AeAdjustIRIS` | 1284 | Testi: `IRIS ADJUST`, `IRIS ADJ FAIL!!`, `IRIS ADJ SUCCESS!!`. Dati: `AeAvInfoDefault`, `AeAvInfo`, `aepIrisRangeMax` | `AeAdjust_IrisMinAdjustStep`, `AeAdjust_IrisMaxAdjustStep`, `AeAdjust_IrisAdjustGap`, `AeHWScreenClear`, `AeHWScreenTextOut` +13 | `TM_CheckShutterGainAdj` |
| `801c9990` | `AeAdjustFileWritingforCCDGain` | 724 | Testi: `i:\COLUMBUS_IEL_CCD_GAIN.CSV`, `OLUMBUS_IEL_CCD_GAIN.CSV`, `BUS_IEL_CCD_GAIN.CSV` +15 | `AeHWGetConfig`, `AeFileFirstLineCheck`, `DirectFsFileOpen`, `strlen`, `DirectFsFileWrite` +2 | `TM_CheckShutterGainAdj` |
| `801c9c64` | `AeAdjustFileWritingforOB` | 908 | Testi: `i:\%s_OB.csv`, `%s,`, `%d,%d,%d,` +9. Dati: `aeszProjectName` | `sprintf`, `AeFileFirstLineCheck`, `DirectFsFileOpen`, `strlen`, `DirectFsFileWrite` +3 | `TM_OBCheck` |
| `801c9ff0` | `AeCheckLensShadingLut` | 492 | Testi: `C:\LSCLUT%d.BIN`, `File is not found!`, `LensShading LUT Slope Error`. Dati: `_libc_data` | `sprintf`, `DirectFsFileOpen`, `fwrite`, `DirectFsFileRead`, `DirectFsFileClose` +8 | `TM_CheckLensShading` |
| `801ca1dc` | `AeAdjustFileWritingforStrobo` | 340 | Testi: `i:\%s_FLASH.CSV`, `Strobo,R,G,B,Rgain,B gain,GAIN`, `bo,R,G,B,Rgain,B gain,GAIN` +4. Dati: `aeszProjectName` | `sprintf`, `AeFileFirstLineCheck`, `DirectFsFileOpen`, `strlen`, `DirectFsFileWrite` +1 | `StroboLevelTest` |
| `801ca330` | `StroboLevelTest` | 2224 | Testi: `Flash AWB TEST`, `StroboLevel OK!`, `StroboLevel NG(Over)` +12 | `memset`, `AeSystemBasicSetting`, `SetSysFlashMode`, `SetSysISO`, `AeGetCurrPlAv` +15 | `TM_CheckSTROBOadj` |
| `801cabe0` | `AeIsThereFileName` | 80 |  | `DirectFsFileOpen`, `DirectFsFileClose` | `AeDebugInit` |
| `801cac30` | `AeSetIsoAutoEnable` | 16 | Dati: `aeIso100AutoFindEnable` | — | `AeDebugInit` |
| `801cac40` | `AeSetDebugModeEnable` | 12 | Imposta `aeDebugModeEnable` | — | `AeDebugInit` |
| `801cac4c` | `AeDebugSetDisplayOutYRGB` | 12 | Imposta `aeDebugDisplayOutYRGB` | — | `AeDebugInit` |
| `801cac58` | `AeSetAutoLinearity` | 12 | Imposta `aeAutoLinearityMode` | — | `AeDebugInit` |
| `801cac64` | `AeDebugSetLSCTestEnable` | 12 | Imposta `aeDebugLscTestEable` | — | `AeDebugInit` |
| `801cac70` | `AeDebugGetLSCTestFileIndex` | 12 | Restituisce `aeDebugLscFileIndex` | — | `AeSetLensShadingPercent`, `AeDebugInit` |
| `801cac7c` | `AeDebugGetLSCTestPercent` | 12 | Restituisce `aeDebugLscPercent` | — | `AeSetLensShadingPercent`, `AeDebugInit` |
| `801cac88` | `AeGetLscFindEnable` | 12 | Restituisce `aeDebugLscFindEnable` | — | `AeDebugS1P1`, `AeDebug_WideRelease_Button` |
| `801cac94` | `IsMakeFlashTable` | 12 | Restituisce `makeFlashTableEnable` | — | `AeFlashSetPreFlash`, `AeFlashSetMainFlash`, `AeStoroboPreSet`, `AeStoroboMainSet`, `AeDebugS1P1` |
| `801caca0` | `AeGetIso100ConfirmEnable` | 12 | Restituisce `aeDebugIso100ConfirmEnable` | — | `AeDebugS1P1` |
| `801cacac` | `AeGetAutoLinearity` | 12 | Restituisce `aeAutoLinearityMode` | — | `AeDebugAutoLinearity`, `AeDebugS1P2` |
| `801cacb8` | `AeDebugDisplayYRGB` | 1044 | Testi: `Y : %4d %4d`, `R : %4d %4d`, `G : %4d %4d` +2. Dati: `sAePatchCapture`, `sAePatchLiveview`, `BootCnt.1` +1 | `AeGetOutInfoAE_OUTINFO_SEQNO`, `I43_SetOSDDisplayAttr`, `I43_OSDDrawShape`, `sprintf`, `OSDMultiTextOut` +1 | `AeDebugDisplayOut` |
