# Esposizione automatica: funzioni, parte 1 di 3

[Inizio](../README.md) · [Esposizione automatica](README.md) · [successiva](funzioni-02.md)

## Diaframma, otturatore e stato AE

105 funzioni, da `80005034` a `800069a8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80005034` | `SensorRegisterSony677_5140GG` | 104 | Dati: `sSensorFunctions` | `SensorSetFunctionalPins` | `HceRegisterSensor` |
| `8000509c` | `SensorSetFunctionalPins` | 60 |  | `GpioGroupSelect` | `SensorRegisterSony677_5140GG`, `SensorCloseCustom` |
| `800050d8` | `SensorPreInit` | 236 | Testi: `SensorEvent`. Dati: `txSensorEvent`, `sSensorFunctions`, `sSensorInitParam` | `_tx_event_flags_create` | `AppSensorPreInit` |
| `800051c4` | `ConfigGet` | 32 | Dati: `records` | — | `S_CheckMode`, `BatteryConfigGet`, `InitPreBootProc1`, `GetConfigValue`, `Display_LCDBacklightOn` +274 |
| `800051e4` | `MDIC_Serial_Write` | 416 | Testi: `MDIC Semahpore`. Dati: `MDIC_sem_created`, `MDIC_sem` | `_tx_semaphore_get`, `GpioGroupSet`, `_tx_semaphore_put`, `_tx_semaphore_create` | `MDIC_Iris_Initial`, `MDIC_Iris_Drive`, `AE_MDIC_Iris_Drive`, `Focus_ISR_STOP`, `MDIC_Sensor_Control` +7 |
| `80005384` | `MDIC_Iris_Initial` | 104 |  | `MDIC_Serial_Write` | `MDIC_Initial` |
| `800053ec` | `MDIC_Iris_Drive` | 416 |  | `MDIC_Serial_Write` | `AeIrisMotorPrePulseGen` |
| `8000558c` | `AeGetPreviousAValue` | 12 | Restituisce `PreAvalue` | — | `AeSeqControlStart`, `AeFlickerReduce`, `AeCalcStartCommon` |
| `80005598` | `AeSetPreviousAValue` | 12 | Imposta `PreAvalue` | — | — |
| `800055a4` | `ConvAvtoState` | 120 | Dati: `AeIrisState`, `AeAvInfo` | `LogFile_Type_IRIS_Operation` | `AeSetIRISStart`, `AeSetMultiIRISStartForInt` |
| `8000561c` | `AeGetCurrPlAvIDX` | 72 | Dati: `AePlUsedIrisInfo` | `AeGetAeSysInfo` | `AeGetCurrPlAv`, `AeUpdateSysInfo`, `AeAdjustGain1` |
| `80005664` | `AeGetCurrPlAv` | 136 | Dati: `AeAvInfoDefault`, `AeAvInfo` | `AeGetCurrPlAvIDX` | `AeIrisInit`, `AeIso100AutoFindView`, `AeAdjustCaptureForDP`, `AeUpdateSysInfo`, `AeGetIrisOpenAValue` +18 |
| `800056ec` | `AeConvDefault2AdjustedAv` | 92 | Dati: `AeAvInfo`, `AeAvInfoDefault` | — | `AeSetIRISStart`, `AeAdjSaveCaptureFixVar` |
| `80005748` | `AeSetIRISStart` | 164 | Dati: `PreAvalue`, `bIrisDriving` | `AeIrisType`, `AeConvDefault2AdjustedAv`, `ConvAvtoState`, `AeIrisMoveToByStep` | `AeSetIRIS`, `SdiModeStill`, `Interrupt_IRISSetting` |
| `800057ec` | `AeSetMultiIRISPreStart` | 84 | Dati: `PreAvalue`, `bIrisDriving` | `AeIrisMotorPrePulseGen` | `Interrupt_TvSvSetting` |
| `80005840` | `AeSetMultiIRISStartForInt` | 120 | Dati: `PreAvalue` | `ConvAvtoState`, `AeIrisMoveToByStep` | `Interrupt_IRISSetting` |
| `800058b8` | `AeSetUndecidedIRISDrive` | 12 | Imposta `bUndecidedIrisDrive` | — | `AeSetIRISEnd`, `AeSetIRISEnd_PowerOff`, `AeSeqControlMain` |
| `800058c4` | `AeSetIRISEnd` | 96 | Dati: `bIrisDriving`, `bIris_forced_check` | `AeIrisMotorOff`, `AeSetUndecidedIRISDrive` | `AeSetIRIS`, `AeIrisInit`, `AeIRISOFF`, `Interrupt_IRISSetting` |
| `80005924` | `AeSetIRISEnd_PowerOff` | 16 | Breve; unica chiamata a `AeSetUndecidedIRISDrive`. Dati: `bIrisDriving` | `AeSetUndecidedIRISDrive` | `AeIRISWaitOff` |
| `80005934` | `AeSetIRIS` | 64 | Dati: `bIris_forced_check` | `AeSetIRISStart`, `OsThreadSleepMS`, `AeSetIRISEnd` | `AeIrisInit`, `AeStoroboPreSet`, `PM_IrisSet`, `StroboLevelTest`, `AeSeqAvInit` +3 |
| `80005974` | `AeGetIRISDrivingInfo` | 12 | Restituisce `bIrisDriving` | — | `AeCkIrisDriving`, `AeS1P1`, `AeS1P2`, `AeSeqControlStart`, `Interrupt_TvSvSetting` +2 |
| `80005980` | `AeSetIRISDrivingInfo` | 12 | Imposta `bIrisDriving` | — | — |
| `8000598c` | `AeIrisForcedReturn` | 12 | Breve; unica chiamata a `AeIrisMoveToByStep` | `AeIrisMoveToByStep` | `AeIrisInit`, `AeAdjustGain1`, `AeAdjustGain2`, `AeAdjustLSC`, `AeAdjustMShutter` +1 |
| `80005998` | `AeGetUndecidedIRISDrive` | 12 | Restituisce `bUndecidedIrisDrive` | — | `AeCkIrisDriving` |
| `800059a4` | `AeDriverIrisMoveToByZoomStep` | 16 | Breve; unica chiamata a `AeIrisMoveToByZoomStep`. Dati: `bIrisDriving` | `AeIrisMoveToByZoomStep` | `AeIrisInit`, `Interrupt_IRISSetting` |
| `800059b4` | `AeSetMShutterOpen` | 48 |  | `AeSetMotorDriverOpenState`, `AeSetGpioMShutterOpen`, `LogFile_Type_Shutter_Operation` | `AeOpenShutter`, `AeSeqControlReadOnly` |
| `800059e4` | `AeSetGpioMShutterOpen` | 240 |  | `MotorGetStatus`, `DirectMotorConfig`, `DirectMotorSet`, `DirectMotorGo`, `DirectMotorWait` | `AeSetMShutterOpen` |
| `80005ad4` | `AeSetMotorDriverOpenState` | 8 | Breve; unica chiamata a `MDIC_Shutter_Drive` | `MDIC_Shutter_Drive` | `AeSetMShutterOpen` |
| `80005adc` | `AeIrisInit` | 152 | Dati: `AV_FIX_START_RESET_INDEX`, `SetAvalueIC`, `SetAvalue0` | `AeGetCurrPlAv`, `AeIrisType`, `AeIrisForcedReturn`, `AeDriverIrisMoveToByZoomStep`, `OsThreadSleepMS` +2 | `AeMotorInit` |
| `80005b74` | `AeShutterInit` | 8 | Breve; unica chiamata a `AeOpenShutter` | `AeOpenShutter` | `AeMotorInit` |
| `80005b7c` | `AE_MDIC_Iris_Drive` | 192 |  | `MDIC_Serial_Write` | `AeIrisMoveToByZoomStep`, `AeIrisMotorOff`, `AeIrisMoveToByStep` |
| `80005c3c` | `AeIrisMoveToByZoomStep` | 120 | Dati: `iCurrentZoomIrisStep` | `AE_MDIC_Iris_Drive` | `AeDriverIrisMoveToByZoomStep` |
| `80005cb4` | `AeIrisMotorOff` | 16 | Breve; unica chiamata a `AE_MDIC_Iris_Drive` | `AE_MDIC_Iris_Drive` | `AeSetIRISEnd` |
| `80005cc4` | `AeIrisMoveToByStep` | 100 | Dati: `iCurrentIrisStep` | `AE_MDIC_Iris_Drive` | `AeSetIRISStart`, `AeSetMultiIRISStartForInt`, `AeIrisForcedReturn` |
| `80005d28` | `AeHWGetConfig` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | `PM_OBAdjustSUCESS`, `AeReadBlackParam`, `AeReadDefectParam`, `AeReadGainParam`, `AeReadIrisParam` +10 |
| `80005d44` | `AeHWSetConfig` | 8 | Breve; unica chiamata a `ConfigSet` | `ConfigSet` | `AeAdjustCaptureForDP`, `AeSystemBasicSetting`, `TM_CheckShutterGainAdj`, `TM_CheckLensShading`, `AeAdjustBlackCapture` +8 |
| `80005d4c` | `AeHWSetStatisticsPattern` | 8 | Breve; unica chiamata a `I43_SetStatisticsPattern` | `I43_SetStatisticsPattern` | `AeStart`, `AeS1P2`, `AeS1Rel`, `AeTerminate` |
| `80005d54` | `AeOpenShutter` | 44 |  | `AeDebugIsBlackShutter`, `AeSetMShutterOpen` | `AeShutterInit`, `HceMain`, `PM_ShutterOpen`, `AeAdjustGain2`, `AeAdjustLSC` +1 |
| `80005d80` | `AeIRISOFF` | 8 | Breve; unica chiamata a `AeSetIRISEnd` | `AeSetIRISEnd` | `SdiModeStill` |
| `80005d88` | `AeMotorInit` | 28 |  | `AeIrisInit`, `AeShutterInit` | `InitPreBootProc1`, `CheckZoomLensOpen`, `OIS_Centering_Init` |
| `80005da4` | `AeCkIrisDriving` | 88 |  | `AeGetIRISDrivingInfo`, `AeGetUndecidedIRISDrive` | `Af_LensDrv_Wait_IrisStop`, `HceMain`, `AeIRISWaitOff`, `TM_MainFCTCaptureVideoClip`, `TM_CaptureImage` +4 |
| `80005dfc` | `AeGetAeSysInfo` | 12 | Dati: `sAeSysInfo` | — | `AeGetCurrPlAvIDX`, `AeDriverSetCaptureOB`, `AeSetCaptureGain`, `AeSetLensShading`, `AeSetCaptureMShutterClose` +42 |
| `80005e08` | `AeIsPrimaryBootDone` | 8 | Breve; unica chiamata a `IsPrimaryBootDone` | `IsPrimaryBootDone` | `AeGetFDInfo` |
| `80005e10` | `AeIsLoadedDefect` | 8 | Breve; unica chiamata a `IsLoadedDefect` | `IsLoadedDefect` | `AeReadDefectParam` |
| `80005e18` | `AeGetSystemAEBIndex` | 8 | Breve; unica chiamata a `GetAEBIndex` | `GetAEBIndex` | `AeUpdateSysInfo` |
| `80005e20` | `AeGetSensorMode` | 68 |  | `GetSensorMode` | `AeDefectPixelSetting_PreviewInitial`, `AeFlashCalcPreFlashDelay`, `AeSetCaptureMShutterClose`, `AeAdjustMShutter`, `AeInterruptStart` +3 |
| `80005e64` | `AeIsIsoAutoEnable` | 12 | Restituisce `aeIso100AutoFindEnable` | — | `AeCaptureYUVManipulation`, `AeSdicViewYUVManipulation`, `AeDebugS1P2` |
| `80005e70` | `AeGetDebugModeEnable` | 12 | Restituisce `aeDebugModeEnable` | — | `AeCaptureYUVManipulation`, `AeSdicViewYUVManipulation`, `AeDebugS1P2`, `AeDebugS1P1` |
| `80005e7c` | `AeSetDebugNoiseSubtractionOff` | 16 | Dati: `aeDebugNoiseSubtractionOff` | — | `AeDebugInit` |
| `80005e8c` | `AeSetDrawPrgramLineOn` | 12 | Imposta `aeDrawProgramLineOn` | — | `AeDebugInit` |
| `80005e98` | `AeSetLscFindEnable` | 12 | Imposta `aeDebugLscFindEnable` | — | `AeDebugInit` |
| `80005ea4` | `AeSetIso100ConfirmEnable` | 12 | Imposta `aeDebugIso100ConfirmEnable` | — | `AeDebugInit` |
| `80005eb0` | `AeDebugSetNewFlashSequenceTiming` | 12 | Imposta `aeFlashSequenceTime` | — | `AeDebugInit` |
| `80005ebc` | `AeDebugSetDefectTestEnable` | 12 | Imposta `aeDebugDefectTestEnable` | — | `AeDebugInit` |
| `80005ec8` | `AeDebugSetLogWriteEnable` | 12 | Imposta `aeDebugLogWriteEable` | — | `AeDebugInit` |
| `80005ed4` | `AeGetDrawPrgramLineOn` | 12 | Restituisce `aeDrawProgramLineOn` | — | `AeSdicViewYUVManipulation`, `AeDebugS1P1` |
| `80005ee0` | `AeDebugIsDisplayYRGB` | 12 | Restituisce `aeDebugDisplayOutYRGB` | — | `AeDebugDisplayOut` |
| `80005eec` | `AeDebugBlackShutterOn` | 16 | Dati: `aeblackshutter` | — | `AeDebugInitShutterBlack` |
| `80005efc` | `AeDebugBlackShutterOff` | 12 | Azzera `aeblackshutter` | — | — |
| `80005f08` | `AeDebugIsBlackShutter` | 12 | Restituisce `aeblackshutter` | — | `AeOpenShutter` |
| `80005f14` | `AeDebugInitShutterBlack` | 68 | Testi: `BlackShutterOn` | `AeDebugBlackShutterOn`, `SystemFlashOff`, `SystemIso100`, `AeCloseShutter`, `AeHWScreenTextOut` | `AeDebugInit` |
| `80005f58` | `AeIso100AutoFindView` | 448 | Testi: `plz set %d LV`, `gain1 : %4d y: %4d  g: %4d`, `gain2: %04d y: %04d g: %04d`. Dati: `aeLockStatus`, `aePreviewAutoIso100Enable`, `sAePatchTest` +6 | `AeGetAverageYUV`, `AeGetCenterRGBPatch`, `AeGetCurrPlAv`, `AeHWScreenTextOut`, `AeHWSetPreviewAGCGain` +1 | `AeSdicViewYUVManipulation` |
| `80006118` | `AeIso100AutoFindCapture` | 40 | Breve; unica chiamata a `AeGetAverageYUV`. Dati: `aeIso100AutoCaptureY` | `AeGetAverageYUV` | `AeCaptureYUVManipulation` |
| `80006140` | `AeCaptureYUVManipulation` | 80 |  | `AeGetDebugModeEnable`, `AeIsIsoAutoEnable`, `AeIso100AutoFindCapture` | `AeHceCaptureYUVManipulation` |
| `80006190` | `AeDebugNoiseSubtractionOff` | 12 | Restituisce `aeDebugNoiseSubtractionOff` | — | `AeSetNoiseSubtractionFlag` |
| `8000619c` | `AeDebugLensShadingOff` | 44 | Testi: `AeDebugLensShadingOff()` | `AeLscSetAllDefaultPercent`, `AeHWScreenTextOut` | `AeDebugInit` |
| `800061c8` | `AeSdicViewYUVManipulationDrawProgramLine` | 172 | Dati: `aeDebugDrawProgramlineEnavle`, `toggle.0` | `AeSdicViewYUVManipulationDrawProgramLin…`, `ui_osd_screen_clear` | `AeSdicViewYUVManipulation` |
| `80006274` | `AeDebugGetNewFlashSequenceTiming` | 12 | Restituisce `aeFlashSequenceTime` | — | `SdiModeStill`, `Awb1OpenProcessFrameCapture`, `AeFlashSetPreFlash`, `AeFlashSetMainFlash`, `AeStoroboPreSet` +3 |
| `80006280` | `AeDebugGetDefectTestEnable` | 12 | Restituisce `aeDebugDefectTestEnable` | — | `AeDefectPixelSetting` |
| `8000628c` | `AeDebugGetLogWriteEnable` | 12 | Restituisce `aeDebugLogWriteEable` | — | — |
| `80006298` | `AeDebugLogWrite` | 168 | Testi: `i:\aedebuglog.txt` | `OsThreadSleepMS`, `AeDebugGetLogWriteFlag`, `AeDebugSetLogWriteFlag`, `DirectFsFileOpen`, `vsprintf` +3 | `AeDebugInit` |
| `80006340` | `AeDebugFileWrite` | 108 |  | `DirectFsFileOpen`, `vsprintf`, `strlen`, `DirectFsFileWrite`, `DirectFsFileClose` | — |
| `800063ac` | `AeSdicViewYUVManipulation` | 180 | Dati: `aeBootCount` | `AeGetDebugModeEnable`, `AeIsIsoAutoEnable`, `AeGetDrawPrgramLineOn`, `AeIso100AutoFindView`, `AeSdicViewYUVManipulationDrawProgramLine` +1 | `AeHceViewYUVManipulation` |
| `80006460` | `AeHceViewYUVManipulation` | 8 | Breve; unica chiamata a `AeSdicViewYUVManipulation` | `AeSdicViewYUVManipulation` | `HceViewYUVManipulation` |
| `80006468` | `AeDramManipulationView` | 8 | Breve; unica chiamata a `AeGetLiveviewRawStatistcs` | `AeGetLiveviewRawStatistcs` | `HceViewDramManipulation` |
| `80006470` | `AeAwb1OpenProcessFrame` | 40 |  | `AeSetStatisticsPointer`, `AeVDControl` | `Awb1OpenProcessFrame` |
| `80006498` | `AeGetStartSV_MIN_LIVE` | 8 | Restituisce sempre 96 | — | `AeChangeMinSVTo` |
| `800064a0` | `AeSetCurrentLiveSvMin` | 12 | Imposta `aeCurrentLive_SV_MIN` | — | `AeSetLiveSvMin` |
| `800064ac` | `AeGetSV_MIN_LIVE` | 12 | Restituisce `aeCurrentLive_SV_MIN` | — | `AeStoroboPreSet` |
| `800064b8` | `AeGetSV_PreFlash` | 8 | Restituisce sempre 112 | — | `AeStoroboPreSet`, `StroboLevelTest` |
| `800064c0` | `AeGet_DurationSlope` | 12 | Restituisce `DURATION_SLOPE_FNAC` | — | `AeStoroboMainSet` |
| `800064cc` | `AeGet_ReducedDurationSlope` | 12 | Restituisce `REDUCED_DURATION_SLOPE_FNAC` | — | `AeStoroboMainSet` |
| `800064d8` | `AeSet720pMovieSvMin` | 12 | Imposta `ae720pMovie_SV_MIN` | — | `AeSetLiveSvMin` |
| `800064e4` | `AeGetSV_MIN_720pMovie` | 12 | Restituisce `ae720pMovie_SV_MIN` | — | `AeCalcAFProgram`, `AeCalcLockCommon`, `AeCalcMovieProgram` |
| `800064f0` | `AeGetSV_MIN_CAPT` | 8 | Restituisce sempre 75 | — | `AeSetCaptureGain`, `AeCalcCaptureLTManual` |
| `800064f8` | `AeGetTV_MAX_CAPT` | 8 | Restituisce sempre 176 | — | `AeCalcMotionTvSv` |
| `80006500` | `AeGetAE_SMEAR_CHANGE` | 8 | Restituisce sempre 1: per questo il Photo Styler usa le curve 8, 9 e 10. Restituisce sempre 1 | — | `AeSetGammaInitial`, `AeSetPhotoStylerGamma`, `AeSetFaceBeautyGamma`, `AeGetLiveviewRawStatistcs`, `SetIPPnDeGamma` +2 |
| `80006508` | `AeGetAGC_SMEAR_VALUE` | 8 | Restituisce sempre 8 | — | `AeSetLiveSvMin`, `AeSetLiveviewGain`, `AeGetTargetMulti`, `AeGetTargetSpot`, `AeGetTargetCenter` +5 |
| `80006510` | `AeIsCalibrationPossible` | 8 | Restituisce sempre 1 | — | `AeAdjustBlackCapture`, `AeAdjustGain2` |
| `80006518` | `AeGetMaxOBAdjustIso` | 8 | Restituisce sempre 5 | — | `AeDriverSetCaptureOB`, `AeReadBlackParam`, `TM_OBCheck`, `AeAdjustFileWritingforOB` |
| `80006520` | `AeUseIPPNonLinearGamma` | 8 | Restituisce sempre 1 | — | `AeGetLiveviewRawStatistcs`, `SetIPPnDeGamma`, `AeHWStatisticsInit` |
| `80006528` | `AeIrisType` | 8 | Restituisce sempre 1 | — | `AeSetIRISStart`, `AeIrisInit`, `AeSeqControlStart`, `AeSeqControlMovie`, `AeSeqControlAF` +6 |
| `80006530` | `AeZoomIrisShiftValue` | 12 | Restituisce `aeZoomIrisShift` | — | `AeCalclationLiveview`, `AeCalclationMovie` |
| `8000653c` | `AeGetLiveSvMinOffset` | 12 | Restituisce `aeLiveviewSvMinOffset` | — | `AeSetLiveSvMin` |
| `80006548` | `AeGet720pSvMinOffset` | 12 | Restituisce `ae720pSvMinOffset` | — | `AeSetLiveSvMin` |
| `80006554` | `AeIsPreviewLRFlip` | 8 | Restituisce sempre 0 | — | `SdiModeStill` |
| `8000655c` | `AeMakeHistogram` | 68 | Dati: `pulHistoBuff`, `sAePatchLiveview` | — | `AeGetStatistcs` |
| `800065a0` | `AePatch2AwbPatchPreview` | 108 | Dati: `sAePatchLiveview` | `AwbGetPreviewLock`, `AwbGetPreviewPatch` | `AeGetStatistcs` |
| `8000660c` | `AeGetStatistcs` | 376 | Dati: `uiSamplesPerLine`, `pvTopLine`, `uiNextSampleLineOffset` +2 | `AwbGetPreviewRGain`, `AwbGetPreviewBGain`, `AePatch2AwbPatchPreview`, `AeMakeHistogram`, `AeDebugDisplayOut` | `AeSeqControlReadOnly`, `AeSeqControlMovie`, `AeSeqControlLiveview` |
| `80006784` | `AeGetStroboStatistcs` | 132 | Dati: `uiLines`, `uiNextSampleLineOffset`, `uiNextSampleOffset` +2 | — | `AeSeqControlPreFlash` |
| `80006808` | `OBAdjustGetOBStartE2promAddress` | 8 | Restituisce sempre 500 | — | `AeReadBlackParam`, `AeAdjustBlackCapture` |
| `80006810` | `PM_OBAdjustSUCESS` | 36 | Breve; unica chiamata a `AeHWGetConfig` | `AeHWGetConfig` | `AeReadBlackParam` |
| `80006834` | `AeChangeMinSVTo` | 144 |  | `AeGetStartSV_MIN_LIVE` | `AeSetLiveSvMin` |
| `800068c4` | `AeSetLiveSvMin` | 228 | Dati: `GainAdjust1`, `PL_Live_Program`, `PL_Live_Night` +4 | `AeGetAGC_SMEAR_VALUE`, `AeGetLiveSvMinOffset`, `AeGet720pSvMinOffset`, `AeSetCurrentLiveSvMin`, `AeSet720pMovieSvMin` +1 | `AeConstructor` |
| `800069a8` | `IpCompsInit` | 8 | Restituisce sempre 0 | — | `DcuInit` |
