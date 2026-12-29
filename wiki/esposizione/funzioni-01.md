# Auto exposure: functions, part 1 of 3

[Home](../README.md) · [Auto exposure](README.md) · [next](funzioni-02.md)

## Aperture, shutter and AE state

105 functions, `80005034` to `800069a8`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80005034` | `SensorRegisterSony677_5140GG` | 104 | Data: `sSensorFunctions` | `SensorSetFunctionalPins` | `HceRegisterSensor` |
| `8000509c` | `SensorSetFunctionalPins` | 60 |  | `GpioGroupSelect` | `SensorRegisterSony677_5140GG`, `SensorCloseCustom` |
| `800050d8` | `SensorPreInit` | 236 | Texts: `SensorEvent`. Data: `txSensorEvent`, `sSensorFunctions`, `sSensorInitParam` | `_tx_event_flags_create` | `AppSensorPreInit` |
| `800051c4` | `ConfigGet` | 32 | Data: `records` | — | `S_CheckMode`, `BatteryConfigGet`, `InitPreBootProc1`, `GetConfigValue`, `Display_LCDBacklightOn` +274 |
| `800051e4` | `MDIC_Serial_Write` | 416 | Texts: `MDIC Semahpore`. Data: `MDIC_sem_created`, `MDIC_sem` | `_tx_semaphore_get`, `GpioGroupSet`, `_tx_semaphore_put`, `_tx_semaphore_create` | `MDIC_Iris_Initial`, `MDIC_Iris_Drive`, `AE_MDIC_Iris_Drive`, `Focus_ISR_STOP`, `MDIC_Sensor_Control` +7 |
| `80005384` | `MDIC_Iris_Initial` | 104 |  | `MDIC_Serial_Write` | `MDIC_Initial` |
| `800053ec` | `MDIC_Iris_Drive` | 416 |  | `MDIC_Serial_Write` | `AeIrisMotorPrePulseGen` |
| `8000558c` | `AeGetPreviousAValue` | 12 | Returns `PreAvalue` | — | `AeSeqControlStart`, `AeFlickerReduce`, `AeCalcStartCommon` |
| `80005598` | `AeSetPreviousAValue` | 12 | Sets `PreAvalue` | — | — |
| `800055a4` | `ConvAvtoState` | 120 | Data: `AeIrisState`, `AeAvInfo` | `LogFile_Type_IRIS_Operation` | `AeSetIRISStart`, `AeSetMultiIRISStartForInt` |
| `8000561c` | `AeGetCurrPlAvIDX` | 72 | Data: `AePlUsedIrisInfo` | `AeGetAeSysInfo` | `AeGetCurrPlAv`, `AeUpdateSysInfo`, `AeAdjustGain1` |
| `80005664` | `AeGetCurrPlAv` | 136 | Data: `AeAvInfoDefault`, `AeAvInfo` | `AeGetCurrPlAvIDX` | `AeIrisInit`, `AeIso100AutoFindView`, `AeAdjustCaptureForDP`, `AeUpdateSysInfo`, `AeGetIrisOpenAValue` +18 |
| `800056ec` | `AeConvDefault2AdjustedAv` | 92 | Data: `AeAvInfo`, `AeAvInfoDefault` | — | `AeSetIRISStart`, `AeAdjSaveCaptureFixVar` |
| `80005748` | `AeSetIRISStart` | 164 | Data: `PreAvalue`, `bIrisDriving` | `AeIrisType`, `AeConvDefault2AdjustedAv`, `ConvAvtoState`, `AeIrisMoveToByStep` | `AeSetIRIS`, `SdiModeStill`, `Interrupt_IRISSetting` |
| `800057ec` | `AeSetMultiIRISPreStart` | 84 | Data: `PreAvalue`, `bIrisDriving` | `AeIrisMotorPrePulseGen` | `Interrupt_TvSvSetting` |
| `80005840` | `AeSetMultiIRISStartForInt` | 120 | Data: `PreAvalue` | `ConvAvtoState`, `AeIrisMoveToByStep` | `Interrupt_IRISSetting` |
| `800058b8` | `AeSetUndecidedIRISDrive` | 12 | Sets `bUndecidedIrisDrive` | — | `AeSetIRISEnd`, `AeSetIRISEnd_PowerOff`, `AeSeqControlMain` |
| `800058c4` | `AeSetIRISEnd` | 96 | Data: `bIrisDriving`, `bIris_forced_check` | `AeIrisMotorOff`, `AeSetUndecidedIRISDrive` | `AeSetIRIS`, `AeIrisInit`, `AeIRISOFF`, `Interrupt_IRISSetting` |
| `80005924` | `AeSetIRISEnd_PowerOff` | 16 | Short; only call is to `AeSetUndecidedIRISDrive`. Data: `bIrisDriving` | `AeSetUndecidedIRISDrive` | `AeIRISWaitOff` |
| `80005934` | `AeSetIRIS` | 64 | Data: `bIris_forced_check` | `AeSetIRISStart`, `OsThreadSleepMS`, `AeSetIRISEnd` | `AeIrisInit`, `AeStoroboPreSet`, `PM_IrisSet`, `StroboLevelTest`, `AeSeqAvInit` +3 |
| `80005974` | `AeGetIRISDrivingInfo` | 12 | Returns `bIrisDriving` | — | `AeCkIrisDriving`, `AeS1P1`, `AeS1P2`, `AeSeqControlStart`, `Interrupt_TvSvSetting` +2 |
| `80005980` | `AeSetIRISDrivingInfo` | 12 | Sets `bIrisDriving` | — | — |
| `8000598c` | `AeIrisForcedReturn` | 12 | Short; only call is to `AeIrisMoveToByStep` | `AeIrisMoveToByStep` | `AeIrisInit`, `AeAdjustGain1`, `AeAdjustGain2`, `AeAdjustLSC`, `AeAdjustMShutter` +1 |
| `80005998` | `AeGetUndecidedIRISDrive` | 12 | Returns `bUndecidedIrisDrive` | — | `AeCkIrisDriving` |
| `800059a4` | `AeDriverIrisMoveToByZoomStep` | 16 | Short; only call is to `AeIrisMoveToByZoomStep`. Data: `bIrisDriving` | `AeIrisMoveToByZoomStep` | `AeIrisInit`, `Interrupt_IRISSetting` |
| `800059b4` | `AeSetMShutterOpen` | 48 |  | `AeSetMotorDriverOpenState`, `AeSetGpioMShutterOpen`, `LogFile_Type_Shutter_Operation` | `AeOpenShutter`, `AeSeqControlReadOnly` |
| `800059e4` | `AeSetGpioMShutterOpen` | 240 |  | `MotorGetStatus`, `DirectMotorConfig`, `DirectMotorSet`, `DirectMotorGo`, `DirectMotorWait` | `AeSetMShutterOpen` |
| `80005ad4` | `AeSetMotorDriverOpenState` | 8 | Short; only call is to `MDIC_Shutter_Drive` | `MDIC_Shutter_Drive` | `AeSetMShutterOpen` |
| `80005adc` | `AeIrisInit` | 152 | Data: `AV_FIX_START_RESET_INDEX`, `SetAvalueIC`, `SetAvalue0` | `AeGetCurrPlAv`, `AeIrisType`, `AeIrisForcedReturn`, `AeDriverIrisMoveToByZoomStep`, `OsThreadSleepMS` +2 | `AeMotorInit` |
| `80005b74` | `AeShutterInit` | 8 | Short; only call is to `AeOpenShutter` | `AeOpenShutter` | `AeMotorInit` |
| `80005b7c` | `AE_MDIC_Iris_Drive` | 192 |  | `MDIC_Serial_Write` | `AeIrisMoveToByZoomStep`, `AeIrisMotorOff`, `AeIrisMoveToByStep` |
| `80005c3c` | `AeIrisMoveToByZoomStep` | 120 | Data: `iCurrentZoomIrisStep` | `AE_MDIC_Iris_Drive` | `AeDriverIrisMoveToByZoomStep` |
| `80005cb4` | `AeIrisMotorOff` | 16 | Short; only call is to `AE_MDIC_Iris_Drive` | `AE_MDIC_Iris_Drive` | `AeSetIRISEnd` |
| `80005cc4` | `AeIrisMoveToByStep` | 100 | Data: `iCurrentIrisStep` | `AE_MDIC_Iris_Drive` | `AeSetIRISStart`, `AeSetMultiIRISStartForInt`, `AeIrisForcedReturn` |
| `80005d28` | `AeHWGetConfig` | 28 | Short; only call is to `ConfigGet` | `ConfigGet` | `PM_OBAdjustSUCESS`, `AeReadBlackParam`, `AeReadDefectParam`, `AeReadGainParam`, `AeReadIrisParam` +10 |
| `80005d44` | `AeHWSetConfig` | 8 | Short; only call is to `ConfigSet` | `ConfigSet` | `AeAdjustCaptureForDP`, `AeSystemBasicSetting`, `TM_CheckShutterGainAdj`, `TM_CheckLensShading`, `AeAdjustBlackCapture` +8 |
| `80005d4c` | `AeHWSetStatisticsPattern` | 8 | Short; only call is to `I43_SetStatisticsPattern` | `I43_SetStatisticsPattern` | `AeStart`, `AeS1P2`, `AeS1Rel`, `AeTerminate` |
| `80005d54` | `AeOpenShutter` | 44 |  | `AeDebugIsBlackShutter`, `AeSetMShutterOpen` | `AeShutterInit`, `HceMain`, `PM_ShutterOpen`, `AeAdjustGain2`, `AeAdjustLSC` +1 |
| `80005d80` | `AeIRISOFF` | 8 | Short; only call is to `AeSetIRISEnd` | `AeSetIRISEnd` | `SdiModeStill` |
| `80005d88` | `AeMotorInit` | 28 |  | `AeIrisInit`, `AeShutterInit` | `InitPreBootProc1`, `CheckZoomLensOpen`, `OIS_Centering_Init` |
| `80005da4` | `AeCkIrisDriving` | 88 |  | `AeGetIRISDrivingInfo`, `AeGetUndecidedIRISDrive` | `Af_LensDrv_Wait_IrisStop`, `HceMain`, `AeIRISWaitOff`, `TM_MainFCTCaptureVideoClip`, `TM_CaptureImage` +4 |
| `80005dfc` | `AeGetAeSysInfo` | 12 | Data: `sAeSysInfo` | — | `AeGetCurrPlAvIDX`, `AeDriverSetCaptureOB`, `AeSetCaptureGain`, `AeSetLensShading`, `AeSetCaptureMShutterClose` +42 |
| `80005e08` | `AeIsPrimaryBootDone` | 8 | Short; only call is to `IsPrimaryBootDone` | `IsPrimaryBootDone` | `AeGetFDInfo` |
| `80005e10` | `AeIsLoadedDefect` | 8 | Short; only call is to `IsLoadedDefect` | `IsLoadedDefect` | `AeReadDefectParam` |
| `80005e18` | `AeGetSystemAEBIndex` | 8 | Short; only call is to `GetAEBIndex` | `GetAEBIndex` | `AeUpdateSysInfo` |
| `80005e20` | `AeGetSensorMode` | 68 |  | `GetSensorMode` | `AeDefectPixelSetting_PreviewInitial`, `AeFlashCalcPreFlashDelay`, `AeSetCaptureMShutterClose`, `AeAdjustMShutter`, `AeInterruptStart` +3 |
| `80005e64` | `AeIsIsoAutoEnable` | 12 | Returns `aeIso100AutoFindEnable` | — | `AeCaptureYUVManipulation`, `AeSdicViewYUVManipulation`, `AeDebugS1P2` |
| `80005e70` | `AeGetDebugModeEnable` | 12 | Returns `aeDebugModeEnable` | — | `AeCaptureYUVManipulation`, `AeSdicViewYUVManipulation`, `AeDebugS1P2`, `AeDebugS1P1` |
| `80005e7c` | `AeSetDebugNoiseSubtractionOff` | 16 | Data: `aeDebugNoiseSubtractionOff` | — | `AeDebugInit` |
| `80005e8c` | `AeSetDrawPrgramLineOn` | 12 | Sets `aeDrawProgramLineOn` | — | `AeDebugInit` |
| `80005e98` | `AeSetLscFindEnable` | 12 | Sets `aeDebugLscFindEnable` | — | `AeDebugInit` |
| `80005ea4` | `AeSetIso100ConfirmEnable` | 12 | Sets `aeDebugIso100ConfirmEnable` | — | `AeDebugInit` |
| `80005eb0` | `AeDebugSetNewFlashSequenceTiming` | 12 | Sets `aeFlashSequenceTime` | — | `AeDebugInit` |
| `80005ebc` | `AeDebugSetDefectTestEnable` | 12 | Sets `aeDebugDefectTestEnable` | — | `AeDebugInit` |
| `80005ec8` | `AeDebugSetLogWriteEnable` | 12 | Sets `aeDebugLogWriteEable` | — | `AeDebugInit` |
| `80005ed4` | `AeGetDrawPrgramLineOn` | 12 | Returns `aeDrawProgramLineOn` | — | `AeSdicViewYUVManipulation`, `AeDebugS1P1` |
| `80005ee0` | `AeDebugIsDisplayYRGB` | 12 | Returns `aeDebugDisplayOutYRGB` | — | `AeDebugDisplayOut` |
| `80005eec` | `AeDebugBlackShutterOn` | 16 | Data: `aeblackshutter` | — | `AeDebugInitShutterBlack` |
| `80005efc` | `AeDebugBlackShutterOff` | 12 | Clears `aeblackshutter` | — | — |
| `80005f08` | `AeDebugIsBlackShutter` | 12 | Returns `aeblackshutter` | — | `AeOpenShutter` |
| `80005f14` | `AeDebugInitShutterBlack` | 68 | Texts: `BlackShutterOn` | `AeDebugBlackShutterOn`, `SystemFlashOff`, `SystemIso100`, `AeCloseShutter`, `AeHWScreenTextOut` | `AeDebugInit` |
| `80005f58` | `AeIso100AutoFindView` | 448 | Texts: `plz set %d LV`, `gain1 : %4d y: %4d  g: %4d`, `gain2: %04d y: %04d g: %04d`. Data: `aeLockStatus`, `aePreviewAutoIso100Enable`, `sAePatchTest` +6 | `AeGetAverageYUV`, `AeGetCenterRGBPatch`, `AeGetCurrPlAv`, `AeHWScreenTextOut`, `AeHWSetPreviewAGCGain` +1 | `AeSdicViewYUVManipulation` |
| `80006118` | `AeIso100AutoFindCapture` | 40 | Short; only call is to `AeGetAverageYUV`. Data: `aeIso100AutoCaptureY` | `AeGetAverageYUV` | `AeCaptureYUVManipulation` |
| `80006140` | `AeCaptureYUVManipulation` | 80 |  | `AeGetDebugModeEnable`, `AeIsIsoAutoEnable`, `AeIso100AutoFindCapture` | `AeHceCaptureYUVManipulation` |
| `80006190` | `AeDebugNoiseSubtractionOff` | 12 | Returns `aeDebugNoiseSubtractionOff` | — | `AeSetNoiseSubtractionFlag` |
| `8000619c` | `AeDebugLensShadingOff` | 44 | Texts: `AeDebugLensShadingOff()` | `AeLscSetAllDefaultPercent`, `AeHWScreenTextOut` | `AeDebugInit` |
| `800061c8` | `AeSdicViewYUVManipulationDrawProgramLine` | 172 | Data: `aeDebugDrawProgramlineEnavle`, `toggle.0` | `AeSdicViewYUVManipulationDrawProgramLin…`, `ui_osd_screen_clear` | `AeSdicViewYUVManipulation` |
| `80006274` | `AeDebugGetNewFlashSequenceTiming` | 12 | Returns `aeFlashSequenceTime` | — | `SdiModeStill`, `Awb1OpenProcessFrameCapture`, `AeFlashSetPreFlash`, `AeFlashSetMainFlash`, `AeStoroboPreSet` +3 |
| `80006280` | `AeDebugGetDefectTestEnable` | 12 | Returns `aeDebugDefectTestEnable` | — | `AeDefectPixelSetting` |
| `8000628c` | `AeDebugGetLogWriteEnable` | 12 | Returns `aeDebugLogWriteEable` | — | — |
| `80006298` | `AeDebugLogWrite` | 168 | Texts: `i:\aedebuglog.txt` | `OsThreadSleepMS`, `AeDebugGetLogWriteFlag`, `AeDebugSetLogWriteFlag`, `DirectFsFileOpen`, `vsprintf` +3 | `AeDebugInit` |
| `80006340` | `AeDebugFileWrite` | 108 |  | `DirectFsFileOpen`, `vsprintf`, `strlen`, `DirectFsFileWrite`, `DirectFsFileClose` | — |
| `800063ac` | `AeSdicViewYUVManipulation` | 180 | Data: `aeBootCount` | `AeGetDebugModeEnable`, `AeIsIsoAutoEnable`, `AeGetDrawPrgramLineOn`, `AeIso100AutoFindView`, `AeSdicViewYUVManipulationDrawProgramLine` +1 | `AeHceViewYUVManipulation` |
| `80006460` | `AeHceViewYUVManipulation` | 8 | Short; only call is to `AeSdicViewYUVManipulation` | `AeSdicViewYUVManipulation` | `HceViewYUVManipulation` |
| `80006468` | `AeDramManipulationView` | 8 | Short; only call is to `AeGetLiveviewRawStatistcs` | `AeGetLiveviewRawStatistcs` | `HceViewDramManipulation` |
| `80006470` | `AeAwb1OpenProcessFrame` | 40 |  | `AeSetStatisticsPointer`, `AeVDControl` | `Awb1OpenProcessFrame` |
| `80006498` | `AeGetStartSV_MIN_LIVE` | 8 | Always returns 96 | — | `AeChangeMinSVTo` |
| `800064a0` | `AeSetCurrentLiveSvMin` | 12 | Sets `aeCurrentLive_SV_MIN` | — | `AeSetLiveSvMin` |
| `800064ac` | `AeGetSV_MIN_LIVE` | 12 | Returns `aeCurrentLive_SV_MIN` | — | `AeStoroboPreSet` |
| `800064b8` | `AeGetSV_PreFlash` | 8 | Always returns 112 | — | `AeStoroboPreSet`, `StroboLevelTest` |
| `800064c0` | `AeGet_DurationSlope` | 12 | Returns `DURATION_SLOPE_FNAC` | — | `AeStoroboMainSet` |
| `800064cc` | `AeGet_ReducedDurationSlope` | 12 | Returns `REDUCED_DURATION_SLOPE_FNAC` | — | `AeStoroboMainSet` |
| `800064d8` | `AeSet720pMovieSvMin` | 12 | Sets `ae720pMovie_SV_MIN` | — | `AeSetLiveSvMin` |
| `800064e4` | `AeGetSV_MIN_720pMovie` | 12 | Returns `ae720pMovie_SV_MIN` | — | `AeCalcAFProgram`, `AeCalcLockCommon`, `AeCalcMovieProgram` |
| `800064f0` | `AeGetSV_MIN_CAPT` | 8 | Always returns 75 | — | `AeSetCaptureGain`, `AeCalcCaptureLTManual` |
| `800064f8` | `AeGetTV_MAX_CAPT` | 8 | Always returns 176 | — | `AeCalcMotionTvSv` |
| `80006500` | `AeGetAE_SMEAR_CHANGE` | 8 | Always returns 1: this is why the Photo Styler uses curves 8, 9 and 10. Always returns 1 | — | `AeSetGammaInitial`, `AeSetPhotoStylerGamma`, `AeSetFaceBeautyGamma`, `AeGetLiveviewRawStatistcs`, `SetIPPnDeGamma` +2 |
| `80006508` | `AeGetAGC_SMEAR_VALUE` | 8 | Always returns 8 | — | `AeSetLiveSvMin`, `AeSetLiveviewGain`, `AeGetTargetMulti`, `AeGetTargetSpot`, `AeGetTargetCenter` +5 |
| `80006510` | `AeIsCalibrationPossible` | 8 | Always returns 1 | — | `AeAdjustBlackCapture`, `AeAdjustGain2` |
| `80006518` | `AeGetMaxOBAdjustIso` | 8 | Always returns 5 | — | `AeDriverSetCaptureOB`, `AeReadBlackParam`, `TM_OBCheck`, `AeAdjustFileWritingforOB` |
| `80006520` | `AeUseIPPNonLinearGamma` | 8 | Always returns 1 | — | `AeGetLiveviewRawStatistcs`, `SetIPPnDeGamma`, `AeHWStatisticsInit` |
| `80006528` | `AeIrisType` | 8 | Always returns 1 | — | `AeSetIRISStart`, `AeIrisInit`, `AeSeqControlStart`, `AeSeqControlMovie`, `AeSeqControlAF` +6 |
| `80006530` | `AeZoomIrisShiftValue` | 12 | Returns `aeZoomIrisShift` | — | `AeCalclationLiveview`, `AeCalclationMovie` |
| `8000653c` | `AeGetLiveSvMinOffset` | 12 | Returns `aeLiveviewSvMinOffset` | — | `AeSetLiveSvMin` |
| `80006548` | `AeGet720pSvMinOffset` | 12 | Returns `ae720pSvMinOffset` | — | `AeSetLiveSvMin` |
| `80006554` | `AeIsPreviewLRFlip` | 8 | Always returns 0 | — | `SdiModeStill` |
| `8000655c` | `AeMakeHistogram` | 68 | Data: `pulHistoBuff`, `sAePatchLiveview` | — | `AeGetStatistcs` |
| `800065a0` | `AePatch2AwbPatchPreview` | 108 | Data: `sAePatchLiveview` | `AwbGetPreviewLock`, `AwbGetPreviewPatch` | `AeGetStatistcs` |
| `8000660c` | `AeGetStatistcs` | 376 | Data: `uiSamplesPerLine`, `pvTopLine`, `uiNextSampleLineOffset` +2 | `AwbGetPreviewRGain`, `AwbGetPreviewBGain`, `AePatch2AwbPatchPreview`, `AeMakeHistogram`, `AeDebugDisplayOut` | `AeSeqControlReadOnly`, `AeSeqControlMovie`, `AeSeqControlLiveview` |
| `80006784` | `AeGetStroboStatistcs` | 132 | Data: `uiLines`, `uiNextSampleLineOffset`, `uiNextSampleOffset` +2 | — | `AeSeqControlPreFlash` |
| `80006808` | `OBAdjustGetOBStartE2promAddress` | 8 | Always returns 500 | — | `AeReadBlackParam`, `AeAdjustBlackCapture` |
| `80006810` | `PM_OBAdjustSUCESS` | 36 | Short; only call is to `AeHWGetConfig` | `AeHWGetConfig` | `AeReadBlackParam` |
| `80006834` | `AeChangeMinSVTo` | 144 |  | `AeGetStartSV_MIN_LIVE` | `AeSetLiveSvMin` |
| `800068c4` | `AeSetLiveSvMin` | 228 | Data: `GainAdjust1`, `PL_Live_Program`, `PL_Live_Night` +4 | `AeGetAGC_SMEAR_VALUE`, `AeGetLiveSvMinOffset`, `AeGet720pSvMinOffset`, `AeSetCurrentLiveSvMin`, `AeSet720pMovieSvMin` +1 | `AeConstructor` |
| `800069a8` | `IpCompsInit` | 8 | Always returns 0 | — | `DcuInit` |
