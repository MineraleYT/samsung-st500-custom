# Esposizione automatica: funzioni, parte 3 di 3

[Inizio](../README.md) · [Esposizione automatica](README.md) · [precedente](funzioni-02.md)

## Esposizione automatica (AE) (continua)

123 funzioni, da `801cb0cc` a `801d19cc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801cb0cc` | `AeDebugDisplayOut` | 40 |  | `AeDebugIsDisplayYRGB`, `AeDebugDisplayYRGB` | `AeGetStatistcs` |
| `801cb0f4` | `AeLock` | 56 | Dati: `aeLockStatus` | `AeSetOutInfoAE_OUTINFO_SEQNO`, `DirectSensorCustomIsrStop` | `AeIso100AutoInitPreview` |
| `801cb12c` | `AeIso100AutoInitPreview` | 96 | Dati: `AE_IRIS_STEP_OPEN`, `aeIso100AutoSVPreview` | `AeLock`, `AeGetCurrPlAv`, `AeSetParamInfo` | `AeIso100AutoFindView`, `AeDebugInit` |
| `801cb18c` | `AeUnLock` | 36 | Breve; unica chiamata a `AeSetOutInfoAE_OUTINFO_SEQNO`. Dati: `aeLockStatus` | `AeSetOutInfoAE_OUTINFO_SEQNO` | — |
| `801cb1b0` | `AeGetAverageYUV` | 164 |  | — | `AeIso100AutoFindView`, `AeIso100AutoFindCapture` |
| `801cb254` | `AeDebugIso100ConfirmCapture` | 176 | Testi: `plz Set LV : %4.2d`. Dati: `AE_IRIS_STEP_OPEN` | `AeStoroboPreSet`, `AeGetCurrPlAv`, `AeHWScreenTextOut`, `AeSetParamInfo`, `AeHWSetCameraMode` +1 | `AeDebugS1P1` |
| `801cb304` | `AeIso100AutoCaptureProcess` | 504 | Testi: `gain2 : %3d y : %3d g: %4d`, `count : %d`. Dati: `aePreviewAutoIso100Enable`, `AE_IRIS_STEP_OPEN`, `aeIso100AutoCaptureY` +2 | `AeStoroboPreSet`, `AeGetCurrPlAv`, `AeSetParamInfo`, `AeHWSetCameraMode`, `AeHWWaitForCameraMode` +2 | `AeDebugS1P2` |
| `801cb4fc` | `GetCenterGvalForFlash` | 176 | Dati: `sAePatchPreFlash`, `sAeStroboPatchCapture` | — | `SeqforFlashTableFindFullDistance`, `SeqforFlashTable` |
| `801cb5ac` | `SeqforFlashTableFindFullDistance` | 592 | Testi: `Lum   :%d`, `Good distance!! %d`, `too far!!` +2. Dati: `makeFlashTableType`, `AE_IRIS_STEP_OPEN` | `AeGetParamInfo`, `AeGetCurrPlAv`, `AeGetAeSysInfo`, `AeFlashCalcMainFlashDelay`, `AeSetParamInfo` +13 | `SeqforFlashTable` |
| `801cb7fc` | `SeqforFlashTable` | 1184 | Testi: `Repeat:%d`, `Lum   :%d`, `PreDur PreLum MainDur MainLum` +6. Dati: `AE_IRIS_STEP_OPEN`, `makeFlashTableType` | `memset`, `AeGetParamInfo`, `AeHWWaitForViewAfterCapture`, `TempIPC_NR_FilterON`, `AeSetSystemTestMode` +21 | `AeDebugS1P1` |
| `801cbc9c` | `AeGetbugInfo` | 12 | Dati: `sAeDebugInfo` | — | `AeS1P1`, `AeGetDeltaEVMain`, `AeGetBackLightCoef` |
| `801cbca8` | `AeAutoLinearityShutterCapt` | 1432 | Testi: `plz set %d LV`, `i:\aelinaerity_result.csv`, `ShutterCaptureLinearity,,,Captured,,,Ideal,,,EvD…` +12. Dati: `AE_IRIS_STEP_OPEN` | `AeGetCurrPlAv`, `AeHWScreenTextOut`, `AeStoroboPreSet`, `DirectFsFileOpen`, `strlen` +16 | `AeDebugAutoLinearity` |
| `801cc240` | `AeAutoLinearityGainCapt` | 1432 | Testi: `plz set %d LV`, `i:\aelinaerity_result.csv`, `CaptureGainLinearity,,,Captured,,,Ideal,,,EvDiff…` +11. Dati: `AE_IRIS_STEP_OPEN` | `AeGetCurrPlAv`, `AeHWScreenTextOut`, `AeStoroboPreSet`, `DirectFsFileOpen`, `strlen` +17 | `AeDebugAutoLinearity` |
| `801cc7d8` | `AeDebugAutoLinearity` | 68 |  | `AeGetAutoLinearity`, `AeAutoLinearityGainCapt`, `AeAutoLinearityShutterCapt` | `AeDebugS1P2` |
| `801cc81c` | `AeDebugS1P2` | 108 |  | `AeGetDebugModeEnable`, `AeIsIsoAutoEnable`, `AeGetAutoLinearity`, `AeDebugAutoLinearity`, `AeIso100AutoCaptureProcess` | `AeS1P2` |
| `801ce5dc` | `AeDebugSetLscBin` | 292 | Testi: `I:\LSCLUT`, `C:\LSCLUT`, `.BIN` +3 | `sprintf`, `GetDirectFileSize`, `AeDebugCopyDirectFsFile` | `AeDebugInit` |
| `801ce700` | `AeDebugGetLscBin` | 292 | Testi: `C:\LSCLUT`, `I:\LSCLUT`, `.BIN` +3 | `sprintf`, `GetDirectFileSize`, `AeDebugCopyDirectFsFile` | `AeDebugInit` |
| `801ce824` | `AeDebugGetDefectBin` | 544 | Testi: `C:\DEFECTIVEPIXEL`, `I:\DEFECTIVEPIXEL`, `C:\DEFECTIVEPIXVD` +15 | `sprintf`, `GetDirectFileSize`, `AeDebugCopyDirectFsFile` | `AeDebugInit` |
| `801cea44` | `AeDebugSetLogWriteFlag` | 12 | Imposta `aeDebugLogWriteFlag` | — | `AeDebugLogWrite` |
| `801cea50` | `AeDebugGetLogWriteFlag` | 12 | Restituisce `aeDebugLogWriteFlag` | — | `AeDebugLogWrite` |
| `801cea5c` | `AeDebugGetLSCTestEnable` | 12 | Restituisce `aeDebugLscTestEable` | — | `AeSetLensShadingPercent` |
| `801cea68` | `Aeitoa` | 72 |  | `sprintf` | `AeGetValueString` |
| `801ceab0` | `AeGetValueString` | 192 |  | `strstr`, `strlen`, `strtol`, `Aeitoa` | `AeDebugLSCTestFileRead` |
| `801ceb70` | `AeDebugLSCTestFileRead` | 152 | Testi: `i:\aelsctest.txt`, `file`, `percent`. Dati: `aeDebugLscFileIndex`, `aeDebugLscPercent` | `DirectFsFileOpen`, `DirectFsFileRead`, `DirectFsFileClose`, `AeGetValueString` | `AeDebugInit` |
| `801cec08` | `AeDebugInit` | 1432 | Attiva il debug dell'esposizione secondo i file `i:\ae….txt`. Testi: `i:\aedebug.txt`, `i:\aeiso100.txt`, `i:\aeblackshutter.txt` +45. Dati: `makeFlashTableEnable`, `makeFlashTableType` | `AeIsThereFileName`, `AeSetDebugModeEnable`, `AeHWScreenTextOut`, `AeDebugLSCTestFileRead`, `AeDebugSetLSCTestEnable` +20 | `AeSdicViewYUVManipulation` |
| `801cf1a0` | `FloatToInt` | 80 |  | `__gtsf2`, `__addsf3` | — |
| `801cf1f0` | `IntToFloat` | 48 | Breve; unica chiamata a `__subsf3` | `__subsf3` | — |
| `801cf220` | `fSQRT` | 48 | Dati: `ZSQRTTABLE` | — | — |
| `801cf250` | `AE_ConvLin2Log` | 296 | Dati: `ZSQRTTABLE`, `TextBuffer`, `LogConvTablex100` | `__subsf3`, `__gtsf2`, `__addsf3` | `AeAdjustGain2`, `AeAdjustIRIS`, `STW_AE_Get_LogConv`, `STW_AE_GetDeltaEV_Spot`, `STW_AE_GetDeltaEV_Center` +10 |
| `801cf378` | `AE_Log2x100` | 312 | Dati: `ZSQRTTABLE`, `LogConvTablex100` | `__subsf3`, `__gtsf2`, `__addsf3` | — |
| `801cf4b0` | `FastSqrtInt` | 576 | Dati: `fastsqrtinttable` | — | — |
| `801cf6f0` | `LensShadingForCapture_YUV` | 8 | Breve; unica chiamata a `AeLensShadingForCapture_YUVSdic` | `AeLensShadingForCapture_YUVSdic` | `HceCaptureYUVManipulation` |
| `801cf6f8` | `AeLensCornerShadingCheck_YUV` | 8 | Breve; unica chiamata a `AeLensCornerShadingCheck_YUVSdic` | `AeLensCornerShadingCheck_YUVSdic` | `HceCaptureYUVManipulation` |
| `801cf700` | `AeDramManipulationCapture` | 216 | Testi: `CaptureDRAM`. Dati: `sSysSet` | `AeDramManipulationCaptureSdic`, `AEMakerNoteWrite`, `ADSMakerNoteWrite`, `GetCurrentModeStatus`, `AeGetSystemPhotoStyler` +8 | `HceCaptureDramManipulation` |
| `801cf7d8` | `AeGatheringInOpenCalibration` | 16 | Breve; unica chiamata a `AeGetCaptureStatistcs`. Dati: `sAePatchCapture` | `AeGetCaptureStatistcs` | `OpenCalibration` |
| `801cf7e8` | `AeAwb1OpenProcessFrameCapture` | 40 |  | `AeSetStatisticsPointer`, `AeVDControl` | `Awb1OpenProcessFrameCapture` |
| `801cf810` | `AeAeOpenProcessFrame` | 8 | Vuota: non fa nulla | — | `AeOpenProcessFrame` |
| `801cf818` | `AeHistOpenProcessFrame` | 8 | Breve; unica chiamata a `AeSetHistogramPointer` | `AeSetHistogramPointer` | `HistOpenProcessFrame` |
| `801cf820` | `AeHceCaptureYUVManipulation` | 8 | Breve; unica chiamata a `AeCaptureYUVManipulation` | `AeCaptureYUVManipulation` | `HceCaptureYUVManipulation` |
| `801cf828` | `AEConvertAe2I43_IMAGE_PROCESSING_MODE` | 8 |  | — | `AeSetLumaCorrection`, `AeHWStatisticsInit` |
| `801cf830` | `AEConvertI43_IMAGE_PROCESSING_MODE2Ae` | 8 |  | — | `AwbSceneEffect`, `AwbPhotoStyler`, `ImageAdjust_Contrast_Preview`, `PB_SetFormatConvert`, `ImageAdjust_Contrast_Playback` |
| `801cf838` | `AeSeqControlPreFlash` | 240 | Testi: `seqNo : %d`. Dati: `sAePatchNonFlash`, `sAePatchPreFlash` | `AeDebugGetNewFlashSequenceTiming`, `TimingMarkF`, `AeGetStroboStatistcs`, `AeStoroboMainSet` | `AeSeqControlMain` |
| `801cf928` | `AeInterruptStart` | 88 | Dati: `ISR_TVSV_DELAY_FAF`, `ISR_TVSV_DELAY_HALF`, `ISR_TVSV_DELAY_FULL` +1 | `AeGetSensorMode`, `AeHWSetInterruptAvTvSv` | `AeSeqControlStop`, `AeSeqControlReadOnly`, `AeSeqControlStart`, `AeSeqControlMovie`, `AeSeqControlLock` +2 |
| `801cf980` | `AeSeqControlStop` | 312 | Dati: `SvSetEnable`, `TvSetEnable`, `AvSetEnable` +6 | `AeInterruptStart`, `AeGetParamInfo` | `AeSeqControlMain` |
| `801cfab8` | `AeSeqControlReadOnly` | 688 | Dati: `ReadEnable`, `CalcEnable`, `SvSetEnable` +8 | `AeDriverMS_GetMShutOn`, `AeInterruptStart`, `AeGetParamInfo`, `AeGetStatistcs`, `AeSetMShutterOpen` | `AeSeqControlMain` |
| `801cfd68` | `AeSeqControlStart` | 712 | Dati: `ReadEnable`, `CalcEnable`, `SvSetEnable` +9 | `AeInterruptStart`, `AeGetParamInfo`, `AeIrisType`, `AeSetParamInfo`, `AeGetOutInfoAE_OUTINFO_RESET` +5 | `AeSeqControlMain` |
| `801d0030` | `AeSeqControlMovie` | 668 | Dati: `first.2`, `AvSetEnable`, `SvSetEnable` +12 | `AeGetParamInfo`, `AeGetOutInfoAE_OUTINFO_AECV`, `AeInterruptStart`, `AeGetOutInfoAE_OUTINFO_IRISWAIT`, `AeGetOutInfoAE_OUTINFO_FASTCV` +5 | `AeSeqControlMain` |
| `801d02cc` | `AeSeqControlLock` | 388 | Dati: `ReadEnable`, `CalcEnable`, `SvSetEnable` +6 | `AeInterruptStart`, `AeGetParamInfo`, `AeCalclationLock` | `AeSeqControlMain` |
| `801d0450` | `AeSeqControlLiveview` | 628 | Dati: `first.4`, `AvSetEnable`, `SvSetEnable` +12 | `AeGetParamInfo`, `AeGetOutInfoAE_OUTINFO_AECV`, `AeInterruptStart`, `AeGetOutInfoAE_OUTINFO_IRISWAIT`, `AeGetOutInfoAE_OUTINFO_FASTCV` +6 | `AeSeqControlMain` |
| `801d06c4` | `AeSeqControlAF` | 428 | Dati: `ReadEnable`, `CalcEnable`, `SvSetEnable` +7 | `AeInterruptStart`, `AeGetParamInfo`, `AeIrisType`, `AeCalclationAF` | `AeSeqControlMain` |
| `801d0870` | `AeSeqAvInit` | 32 | Breve; unica chiamata a `AeSetIRIS`. Dati: `SetAvalue0`, `SetAvalue` | `AeSetIRIS` | `AeInterfaceSeqParamInit`, `AeInterfaceSeqAvInit` |
| `801d0890` | `AeSeqTvInit` | 28 | Breve; unica chiamata a `AeSetLiveviewEShutter`. Dati: `SetTvalue` | `AeSetLiveviewEShutter` | `AeInterfaceSeqParamInit`, `AeInterfaceSeqTvInit` |
| `801d08ac` | `AeSeqSvInit` | 32 | Breve; unica chiamata a `AeSetLiveviewGain`. Dati: `SetSvalue0`, `SetSvalue` | `AeSetLiveviewGain` | `AeInterfaceSeqParamInit`, `AeInterfaceSeqSvInit` |
| `801d08cc` | `Interrupt_TvSvSetting` | 768 | Dati: `SetSvalue`, `SetTvalue`, `SetSvalue0` +9 | `AeGetOutInfoAE_OUTINFO_CAPT`, `AeGetParamInfo`, `AeIrisType`, `AeSetParamInfo`, `GetNumberOfVD` +6 | via puntatore: `AeHWSetInterruptAvTvSv` |
| `801d0bcc` | `AeSeqControlMain` | 1020 | Dati: `SetAvalue`, `SetAvalue0`, `bIrisChange.5` +3 | `AeGetOutInfoAE_OUTINFO_IRISFIX`, `AeSetUndecidedIRISDrive`, `AeUpdateSysInfo`, `AeIrisType`, `AeGetOutInfoAE_OUTINFO_SEQNO` +21 | `AeVDControl` |
| `801d0fc8` | `Interrupt_IRISSetting` | 324 | Dati: `MSSetEnable`, `AvSetEnable`, `SetAvalue` +2 | `AeGetOutInfoAE_OUTINFO_CAPT`, `AeIrisType`, `AeSetIRISEnd`, `AeSetIRISStart`, `MShutAdjPWMStart` +4 | via puntatore: `AeHWSetInterruptAvTvSv` |
| `801d110c` | `AeGetAdjustGain2AValue` | 36 | Breve; unica chiamata a `AeGetCurrPlAv`. Dati: `AE_IRIS_STEP_OPEN` | `AeGetCurrPlAv` | `AeAdjustGain2` |
| `801d1130` | `AeGetAdjustGain2TValue` | 8 | Restituisce sempre 128 | — | `AeAdjustGain2` |
| `801d1138` | `AeGetAdjustGain2SValue` | 8 | Restituisce sempre 112 | — | `AeAdjustGain2` |
| `801d1140` | `AeGetTargetMulti` | 56 |  | `AeGetAGC_SMEAR_VALUE` | `AeGetDeltaEVMain` |
| `801d1178` | `AeGetTargetSpot` | 56 |  | `AeGetAGC_SMEAR_VALUE` | `AeGetDeltaEVMain` |
| `801d11b0` | `AeGetTargetCenter` | 56 |  | `AeGetAGC_SMEAR_VALUE` | `AeGetDeltaEVMain` |
| `801d11e8` | `AeGetTargetAfAll` | 56 |  | `AeGetAGC_SMEAR_VALUE` | `AeGetDeltaEVMain` |
| `801d1220` | `AeGetTargetFD` | 56 |  | `AeGetAGC_SMEAR_VALUE` | `AeGetDeltaEVMain` |
| `801d1258` | `AeGetTargetGain1` | 56 |  | `AeGetAGC_SMEAR_VALUE` | `STW_AE_Scene_Get_TargetLevel`, `AeGetDeltaEVMain` |
| `801d1290` | `AeGetTargetGain2` | 8 | Restituisce sempre 694 | — | `AeAdjustGain2` |
| `801d1298` | `AeGetTargetAfCenter` | 56 |  | `AeGetAGC_SMEAR_VALUE` | `AeGetDeltaEVMain` |
| `801d12d0` | `AeIsPostAEOn` | 8 | Restituisce sempre 1 | — | `AeSetCaptureGain`, `AeDramManipulationCaptureSdic` |
| `801d12d8` | `AeS1_NO_CHANGE_IRISDEFINED` | 8 | Restituisce sempre 1 | — | `AeDecisionLockAvalue`, `AeDecisionAFAvalue`, `TM_CaptureImage`, `CaptureImage1ofAEB`, `CaptureImage_Interface` |
| `801d12e0` | `AeUse60FPS_MOVIE` | 8 | Restituisce sempre 1 | — | `AeCalcAFProgram`, `AeCalcLockCommon`, `AeCalcMovieIRIS` |
| `801d12e8` | `AeLS_ERROR2_PASSDEFINED` | 8 | Restituisce sempre 1 | — | `TM_CheckLensShading` |
| `801d12f0` | `AeGetLSCRatioReference0` | 12 | Restituisce `AE_IRIS_STEP_OPEN` | — | `AeSetLensShading` |
| `801d12fc` | `AeGetLSCRatioReference1` | 12 | Restituisce `AE_IRIS_STEP_APT` | — | `AeSetLensShading` |
| `801d1308` | `AeUseLowLVDetect` | 8 | Restituisce sempre 1 | — | `AeDramManipulationCaptureSdic` |
| `801d1310` | `AeChangeIRISZoomposForAF` | 8 | Restituisce sempre 7 | — | `AeCalcS1NoChangeAv` |
| `801d1318` | `AeUseLargeIRISZoomposForMacro` | 8 | Restituisce sempre 7 | — | `AeCalcCaptureCommon` |
| `801d1320` | `AeAdjust_IrisMinAdjustStep` | 12 | Restituisce `aeAdjIrisMinAdjustStep` | — | `AeAdjustIRIS` |
| `801d132c` | `AeAdjust_IrisMaxAdjustStep` | 12 | Restituisce `aeAdjIrisMaxAdjustStep` | — | `AeAdjustIRIS` |
| `801d1338` | `AeAdjust_IrisAdjustGap` | 12 | Restituisce `aeAdjIrisAdjustGap` | — | `AeAdjustIRIS` |
| `801d1344` | `AeAdjust_MShutterStartIris` | 12 | Restituisce `aeAdjMShutterStartIris` | — | `AeAdjustMShutter` |
| `801d1350` | `AeAdjust_MShutterLastIris` | 12 | Restituisce `aeAdjMShutterLastIris` | — | `AeAdjustMShutter` |
| `801d135c` | `AeAdjust_MshutterIrisGap` | 12 | Restituisce `aeAdjMshutterIrisGap` | — | `AeAdjustMShutter` |
| `801d1368` | `AeUseLSC4Corner` | 8 | Restituisce sempre 0 | — | `AeAdjustLSC` |
| `801d1370` | `AeLscGetIndexZoom` | 144 | Dati: `aeLscIndexZoomStep` | `AeGetLSCAdjustTableCount` | `AeSetLensShading`, `AeAdjustLSCRatio`, `AeDebugFindLSCRatioS1`, `AeDebugFindLSCRatioWideReleaseKey` |
| `801d1400` | `AeSetLscLoadPercent` | 24 | Dati: `aeLSCLoadPercent` | — | `AeLscSetAllDefaultPercent`, `AeHWReadLensShadingLutFile` |
| `801d1418` | `AeGetLscLoadPercent` | 24 | Dati: `aeLSCLoadPercent` | — | `AeSetLensShading`, `AeDebugFindLSCRatioS1`, `AeDebugFindLSCRatioWideReleaseKey` |
| `801d1430` | `AeZoomInfoLSCInit` | 8 | Vuota: non fa nulla | — | `AeReadLensShading` |
| `801d1438` | `AeIsPreviewLSCEnable` | 8 | Restituisce sempre 0 | — | `AeLSCPreview` |
| `801d1440` | `AeUseLSCFIT` | 8 | Restituisce sempre 0 | — | `AeCheckLensShadingLut` |
| `801d1448` | `AeUseLDCCropLSC` | 8 | Restituisce sempre 1 | — | `AeAdjustCapture`, `TM_CheckLensShading`, `AeAdjustLSCRatio`, `AeCheckLensShadingLut` |
| `801d1450` | `AeLDCCropLSCSizeX` | 8 | Restituisce sempre 160 | — | `AeHWLDCCropSensorConfigforLSC`, `AeCheckLensShadingLut` |
| `801d1458` | `AeLDCCropLSCSizeY` | 8 | Restituisce sempre 72 | — | `AeHWLDCCropSensorConfigforLSC`, `AeCheckLensShadingLut` |
| `801d1460` | `AeSetLDCCropLSCFlag` | 12 | Imposta `aeLDCCropLSCFlag` | — | `TM_CheckLensShading` |
| `801d146c` | `AeGetLDCCropLSCFlag` | 12 | Restituisce `aeLDCCropLSCFlag` | — | `AeAdjustCapture`, `AeAdjustLSCRatio`, `AeCheckLensShadingLut` |
| `801d1478` | `AeUseLSCLUTSlopeCheck` | 8 | Restituisce sempre 1 | — | `TM_CheckLensShading`, `AeCheckLensShadingLut` |
| `801d1480` | `STW_AE_Scene_Get_PatchY_Address` | 28 | Breve; unica chiamata a `AeGetLiveviewPatch` | `AeGetLiveviewPatch` | `ADS_GetAePatchY`, `STW_AE_Scene_SceneDetect` |
| `801d149c` | `STW_AE_Scene_Get_PatchR_Address` | 32 | Breve; unica chiamata a `AeGetLiveviewPatch` | `AeGetLiveviewPatch` | `ADS_GetAePatchR` |
| `801d14bc` | `STW_AE_Scene_Get_PatchG_Address` | 32 | Breve; unica chiamata a `AeGetLiveviewPatch` | `AeGetLiveviewPatch` | `ADS_GetAePatchG` |
| `801d14dc` | `STW_AE_Scene_Get_PatchB_Address` | 32 | Breve; unica chiamata a `AeGetLiveviewPatch` | `AeGetLiveviewPatch` | `ADS_GetAePatchB` |
| `801d14fc` | `STW_AE_Scene_Get_PatchH_Address` | 32 | Breve; unica chiamata a `AeGetLiveviewPatch` | `AeGetLiveviewPatch` | `STW_AE_Scene_SceneDetect` |
| `801d151c` | `STW_AE_Scene_Get_WBRgain` | 36 | Breve; unica chiamata a `AwbGetPreviewRGain` | `AwbGetPreviewRGain` | `ADS_GetAePatchWBGain`, `ADS_DetectSunset` |
| `801d1540` | `STW_AE_Scene_Get_WBBgain` | 36 | Breve; unica chiamata a `AwbGetPreviewBGain` | `AwbGetPreviewBGain` | `ADS_GetAePatchWBGain`, `ADS_DetectSunset` |
| `801d1564` | `STW_AE_Scene_Get_AwbSumValid_R` | 8 | Breve; unica chiamata a `AwbGetSumLocalCastRPreview` | `AwbGetSumLocalCastRPreview` | `ADS_GetAwbSumValidR_Preview` |
| `801d156c` | `STW_AE_Scene_Get_AwbSumValid_G` | 8 | Breve; unica chiamata a `AwbGetSumLocalCastGPreview` | `AwbGetSumLocalCastGPreview` | `ADS_GetAwbSumValidG_Preview` |
| `801d1574` | `STW_AE_Scene_Get_AwbSumValid_B` | 8 | Breve; unica chiamata a `AwbGetSumLocalCastBPreview` | `AwbGetSumLocalCastBPreview` | `ADS_GetAwbSumValidB_Preview` |
| `801d157c` | `STW_AE_Scene_Get_AwbSumValid_Count` | 8 | Breve; unica chiamata a `AwbGetValidPatchCountPreview` | `AwbGetValidPatchCountPreview` | `ADS_GetAwbValidCount_Preview` |
| `801d1584` | `STW_AE_Scene_Get_TargetLevel` | 36 | Breve; unica chiamata a `AeGetTargetGain1` | `AeGetTargetGain1` | `ADS_GetAeTargetY`, `STW_AE_Scene_SceneDetect` |
| `801d15a8` | `STW_AE_Get_StroboMode` | 180 | Chiama tramite puntatore | `AeGetSysInfoFlashMode` | `STW_AE_Scene_Get_DetEnableInfo` |
| `801d165c` | `STW_AE_Scene_Get_CurrentApex` | 120 |  | `AeGetParamInfo`, `AeGetSysInfoAVZoom` | `ADS_AE_Scene_Get_CurrentApex`, `ADS_GetAeCurLvalue`, `STW_AE_Scene_SceneDetect` |
| `801d16d4` | `STW_AE_Scene_Get_FaceInfo` | 116 | Dati: `sAeFDInfo` | — | `STW_AE_Scene_SceneDetect`, `ADS_DetectMacroPortrait` |
| `801d1748` | `STW_AF_GetMacroDetect` | 8 | Breve; unica chiamata a `Af_Caf_Get_Macro_Flag` | `Af_Caf_Get_Macro_Flag` | `AeUpdateSysInfo`, `ADS_GetMacroDetectedWrap` |
| `801d1750` | `STW_AF_GetMacroPortraitDetect` | 8 | Breve; unica chiamata a `Af_Caf_Get_MacroPortrait_Flag` | `Af_Caf_Get_MacroPortrait_Flag` | `ADS_GetMacroPortraitDetectedWrap` |
| `801d1758` | `STW_AF_GetDistance` | 8 | Breve; unica chiamata a `Af_Get_CurDis` | `Af_Get_CurDis` | `ADS_MacroFcsPos2DisWrap` |
| `801d1760` | `STW_AF_GetS1AFResult` | 8 | Breve; unica chiamata a `Af_GetS1AFResult` | `Af_GetS1AFResult` | `AeUpdateSysInfo`, `ADS_Caf_GetS1AFResultWrap` |
| `801d1768` | `STW_AE_Scene_Get_DetEnableInfo` | 140 |  | `STW_AE_Get_StroboMode` | `STW_AE_Scene_SceneDetect` |
| `801d17f4` | `STW_AE_Scene_Get_TuningParam` | 368 |  | — | `STW_AE_Scene_Init` |
| `801d1964` | `STW_AE_Scene_Get_WhiteEVShift` | 44 |  | `ADS_DetectWhite`, `ADS_GetWhiteResult_AdjDEv` | `STW_AE_Scene_Get_EVShift` |
| `801d1990` | `STW_AE_Set_AutoSceneAe` | 12 | Imposta `AeAutoScene` | — | `AeGetDeltaEVMain` |
| `801d199c` | `STW_AE_Get_AutoSceneAe` | 12 | Restituisce `AeAutoScene` | — | `ADS_GetAeAutoScene` |
| `801d19a8` | `STW_AE_Get_LogConv` | 8 | Breve; unica chiamata a `AE_ConvLin2Log` | `AE_ConvLin2Log` | `ADS_GetLogConv` |
| `801d19b0` | `STW_AE_Get_AeCalcMask` | 20 | Dati: `ubAeAutoSceneMask` | — | `ADS_GetAeAutoSceneMask` |
| `801d19c4` | `STW_AE_Get_PatchNum` | 8 | Restituisce sempre 221 | — | `ADS_GetAePatchNum` |
| `801d19cc` | `STW_AE_GetNumOfVD` | 40 | Breve; unica chiamata a `GetNumberOfVD` | `GetNumberOfVD` | `OBJ_GetNumOfVD`, `ADS_DetectPreviewMain` |

## Hce/3A/AE/AeDriver/AeDriverDefect.c

1 funzioni, da `801bbf80` a `801bbf80`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801bbf80` | `AeModifyDefectBin` | 536 | Testi: `C:\DEFECTIVEPIXVD%d.BIN` | `AeGetSensorViewStartX`, `AeGetSensorViewStartY`, `AeGetSensorViewSizeX`, `AeGetSensorViewSizeY`, `sprintf` +7 | `AeAdjustCaptureForDP` |

## Hce/3A/AE/AeInterface/AeInterfaceGetSystemValue.c

1 funzioni, da `801c5f74` a `801c5f74`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801c5f74` | `AeDirectPoolFree` | 36 | Breve; unica chiamata a `DirectPoolFreeEx` | `DirectPoolFreeEx` | — |

## Hce/3A/AE/AeInterface/AeDebug.c

11 funzioni, da `801cc888` a `801ce4c0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801cc888` | `AeDebugProgramLine_SP` | 3516 | Testi: `Unknown`, `own`, `Zoom%d` +55. Dati: `pEVUp`, `aeDebugDrawProgramlineEnavle`, `aeszProjectName` +7 | `AeGetAeSysInfo`, `sprintf`, `DirectFsFileOpen`, `AeCalcLiveviewMain`, `DirectFsFileWrite` +4 | `AeDebugS1P1` |
| `801cd644` | `AeSdicViewYUVManipulationDrawProgramLinePart` | 756 | Dati: `pAVCapture`, `pTVCapture`, `pSVCapture` +6 | — | `AeSdicViewYUVManipulationDrawProgramLine` |
| `801cd938` | `AeDebugIsLSCPatchUpset` | 160 | Dati: `LS_PATCH` | — | `AeAdjustLSCRatio`, `AeDebugFindLSCRatioS1`, `AeDebugFindLSCRatioWideReleaseKey` |
| `801cd9d8` | `AeDebugIsLSCZeroPatch` | 60 | Dati: `LS_PATCH` | — | `AeDebugFindLSCRatioS1`, `AeDebugFindLSCRatioWideReleaseKey` |
| `801cda14` | `AeDebugLSCMinMaxRatio` | 92 | Dati: `LS_PATCH` | — | `AeDebugFindLSCRatioS1`, `AeDebugFindLSCRatioWideReleaseKey` |
| `801cda70` | `AeDebugFindLSCRatioS1` | 1128 | Testi: `i:\AeDebugLscRatio_Zoom%d.csv`, `AeDebugLscRatio,`, `bugLscRatio,` +12. Dati: `LSCADJ_RATIO_TVALUE`, `LSCADJ_RATIO_AVALUE`, `LSCADJ_RATIO_SVALUE` +1 | `AeGetSystemOZoomStep`, `AeLscGetIndexZoom`, `AeGetLscLoadPercent`, `AeGetSysInfoZoomPos`, `sprintf` +13 | `AeDebugS1P1` |
| `801cded8` | `AeDebugS1P1` | 196 |  | `AeGetDebugModeEnable`, `AeGetDrawPrgramLineOn`, `IsMakeFlashTable`, `AeGetLscFindEnable`, `AeGetIso100ConfirmEnable` +4 | `AeS1P1` |
| `801cdf9c` | `AeMoveZoomStep` | 48 |  | `sprintf`, `AfCmd_MoveZoomStep` | `AeDebugFindLSCRatioWideReleaseKey` |
| `801cdfcc` | `AeDebugFindLSCRatioWideReleaseKey` | 1196 | Testi: `i:\AeDebugLscRatio.csv`, `AeDebugLscRatio,`, `bugLscRatio,` +12. Dati: `LSCADJ_RATIO_AVALUE`, `LSCADJ_RATIO_TVALUE`, `LSCADJ_RATIO_SVALUE` | `AeGetSystemOZoomStep`, `AeLscGetIndexZoom`, `AeGetLscLoadPercent`, `DirectFsFileOpen`, `strlen` +16 | `AeDebug_WideRelease_Button` |
| `801ce478` | `AeDebug_WideRelease_Button` | 72 |  | `AeGetLscFindEnable`, `AeDebugFindLSCRatioWideReleaseKey` | — |
| `801ce4c0` | `AeDebugCopyDirectFsFile` | 284 |  | `GetDirectFileSize`, `DirectPoolAllocEx`, `DirectFsFileOpen`, `DirectFsFileRead`, `DirectFsDelete` +3 | `AeDebugSetLscBin`, `AeDebugGetLscBin`, `AeDebugGetDefectBin` |

## Anti-sfarfallio (gate rate)

34 funzioni, da `801e842c` a `801e8c00`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801e842c` | `GateRate05` | 8 |  | — | — |
| `801e8434` | `GateRate10` | 12 |  | — | — |
| `801e8440` | `GateRate15` | 16 |  | — | — |
| `801e8450` | `GateRate20` | 12 |  | — | — |
| `801e845c` | `GateRate25` | 16 |  | — | — |
| `801e846c` | `GateRate30` | 20 |  | — | — |
| `801e8480` | `GateRate35` | 16 |  | — | — |
| `801e8490` | `GateRate40` | 12 |  | — | — |
| `801e849c` | `GateRate45` | 16 |  | — | — |
| `801e84ac` | `GateRate50` | 20 |  | — | — |
| `801e84c0` | `GateRate55` | 24 |  | — | — |
| `801e84d8` | `GateRate60` | 20 |  | — | — |
| `801e84ec` | `GateRate65` | 24 |  | — | — |
| `801e8504` | `GateRate70` | 28 |  | — | — |
| `801e8520` | `GateRate75` | 32 |  | — | — |
| `801e8540` | `GateRate80` | 12 |  | — | — |
| `801e854c` | `GateRate85` | 16 |  | — | — |
| `801e855c` | `GateRate90` | 20 |  | — | — |
| `801e8570` | `GateRate95` | 24 |  | — | — |
| `801e8588` | `GateRate120` | 20 |  | — | — |
| `801e859c` | `GateRate160` | 12 |  | — | — |
| `801e85a8` | `GateRate320` | 12 |  | — | — |
| `801e85b4` | `GateRate640` | 12 |  | — | — |
| `801e85c0` | `GateRate1280` | 12 |  | — | — |
| `801e85cc` | `GateRate2560` | 12 |  | — | — |
| `801e85d8` | `NoGateRate` | 8 | Restituisce sempre 1 | — | via puntatore: `AwbMakePatchCapture` |
| `801e86dc` | `STW_AE_GetMiddlePoint` | 276 |  | — | `AeSetLensShading`, `AeUpdateSysInfo`, `AeAdjustMShutter`, `AeAdjustIRIS`, `STW_AE_GetBackLightCoef` +7 |
| `801e87f0` | `STW_AE_GetMiddlePointTableUnsignedshort` | 160 |  | — | `AeDriverSetCaptureOB` |
| `801e8890` | `STW_AE_GetMiddlePointTableXY` | 164 |  | — | `CalcRealDuration` |
| `801e8934` | `STW_AE_Limit` | 24 |  | — | `STW_AE_CalcEvalue`, `STW_AE_CalcLvalue`, `STW_AE_GetDeltaEV_Spot`, `STW_AE_GetDeltaEV_Center`, `STW_AE_GetDeltaEV_Gain1` +7 |
| `801e894c` | `STW_AE_CalcEvalue` | 72 |  | `STW_AE_Limit` | `AeGetMainDuration`, `AeCalcLockAV`, `AeCalcLockTV`, `AeCalcLockManual`, `AeCalcCaptureMain` +2 |
| `801e8994` | `STW_AE_CalcLvalue` | 104 |  | `STW_AE_Limit` | `AeS1P2`, `AeCalclationLiveview`, `AeCalclationMovie` |
| `801e89fc` | `STW_AE_CalcProgramLine` | 516 |  | — | `AeCalcMovieIRIS` |
| `801e8c00` | `STW_AE_CalcProgramLineTable` | 424 |  | — | `AeCalcProgramLine` |

## Esposizione per scena (STW\_AE)

96 funzioni, da `801e8da8` a `801f2a54`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801e8da8` | `STW_AE_GetDeltaEV_Spot` | 176 |  | `STW_AE_Limit`, `AE_ConvLin2Log` | `AeGetDeltaEVMain` |
| `801e8e58` | `STW_AE_GetDeltaEV_Center` | 356 | Dati: `ubAeCenterWeightWindowMask` | `STW_AE_Limit`, `AE_ConvLin2Log` | `AeGetDeltaEVMain` |
| `801e8fbc` | `STW_AE_GetDeltaEV_Gain1` | 316 |  | `STW_AE_Limit`, `AE_ConvLin2Log` | `AeGetDeltaEVMain` |
| `801e90f8` | `STW_AE_GetDeltaEV_FD` | 376 |  | `STW_AE_Limit`, `AE_ConvLin2Log` | `AeGetDeltaEVMain` |
| `801e9270` | `STW_AE_GetDeltaEV_AFCenter` | 320 |  | `STW_AE_Limit`, `AE_ConvLin2Log` | `AeGetDeltaEVMain` |
| `801e93b0` | `STW_AE_GetDeltaEV_AFAllArea` | 152 |  | `STW_AE_Limit`, `AE_ConvLin2Log` | `AeGetDeltaEVMain` |
| `801e9448` | `STW_AE_GetDeltaEV_OB` | 148 |  | `STW_AE_Limit`, `AE_ConvLin2Log` | — |
| `801e94dc` | `STW_AE_GetYData_For_AF` | 544 | Dati: `PowerConvTable` | `STW_AE_Limit` | — |
| `801e96fc` | `STW_AE_GetLowLimit` | 36 |  | — | `AeGetLowLimit` |
| `801e9720` | `STW_AE_GetBackLightCoef` | 684 | Dati: `ubAeCenterWeightWindowMask` | `AE_ConvLin2Log`, `STW_AE_GetMiddlePoint` | `AeGetBackLightCoef` |
| `801e99cc` | `CalcZnAMainY` | 804 | Dati: `lPatchLinY`, `lPatchLogY` | `AE_ConvLin2Log`, `STW_AE_GetMiddlePoint`, `STW_AE_Limit` | `STW_AE_GetDeltaEV_Multi` |
| `801e9cf0` | `STW_AE_GetDeltaEV_Multi` | 3828 | Dati: `wlogR_logG`, `wlogB_logG`, `PowerConvTable` +7 | `STW_AE_Limit`, `AE_ConvLin2Log`, `STW_AE_GetMiddlePoint`, `CalcZnAMainY` | `STW_AE_GetDeltaEV_Auto`, `AeGetDeltaEVMain` |
| `801eabe4` | `STW_AE_GetDeltaEV_Auto` | 8 | Breve; unica chiamata a `STW_AE_GetDeltaEV_Multi` | `STW_AE_GetDeltaEV_Multi` | `AeGetDeltaEVMain` |
| `801eabec` | `AeGetCenterRGBStroboPatch` | 248 |  | — | `AeGetStroboCaptureCenterRGBValue` |
| `801eace4` | `AeGetCenterRGBPatch` | 256 |  | — | `AeIso100AutoFindView`, `AeGetLiveviewCenterRGBValue`, `AeGetCaptureCenterRGBValue`, `AeIso100AutoCaptureProcess`, `AeAutoLinearityShutterCapt` +1 |
| `801eade4` | `AeGetYValueYUV` | 136 |  | — | `AeLensCornerShadingCheck_YUVSdic` |
| `801eae6c` | `AeGetDeltaEVMain` | 1008 | Dati: `GraphSendEvent`, `sAeFDInfo`, `sAeDebugInfoScene` | `AeGetAeSysInfo`, `AeInterfaceGetAwbRGain`, `AeInterfaceGetAwbBGain`, `AeGetOutInfoAE_OUTINFO_CURLV`, `AeGetOutInfoAE_OUTINFO_ADJMODE` +21 | `AePostProcess`, `AeCalclationLiveview`, `AeCalclationMovie` |
| `801eb25c` | `AeGetLowLimit` | 40 | Breve; unica chiamata a `STW_AE_GetLowLimit`. Dati: `sAePatchLiveview` | `STW_AE_GetLowLimit` | `AeCalclationLiveview` |
| `801eb284` | `AeGetBackLightCoef` | 64 | Dati: `sAePatchLiveview` | `AeGetbugInfo`, `STW_AE_GetBackLightCoef` | `AeCalclationLiveview` |
| `801eb2c4` | `AePostProcess` | 584 | Dati: `sAeSysInfoPostAE`, `sAePatchCapture`, `PostAeGainTable.0` +1 | `AeGetAeSysInfo`, `AeGetOutInfoAE_OUTINFO_FLON`, `AeGetDeltaEVMain`, `AeGetAGC_SMEAR_VALUE`, `AeGetFlashDebugInfo` +3 | `AeDramManipulationCaptureSdic` |
| `801eb50c` | `Calc_Sqrt` | 852 | Dati: `usSqrtTable` | — | `AeLimGorithm` |
| `801eb860` | `Calc_IncLum` | 56 | Dati: `sAePatchNonFlash`, `sAePatchPreFlash` | — | `AeLimGorithm` |
| `801eb898` | `Calc_BeforeDataLum` | 32 | Dati: `sAePatchNonFlash` | — | `AeLimGorithm` |
| `801eb8b8` | `SV_Compensation` | 240 | Dati: `MultipleOfLum`, `sAePatchPreFlash2`, `sAePatchPreFlash` +1 | `AeGetParamInfo` | `AeLimGorithm` |
| `801eb9a8` | `AeGetPatchAveData` | 404 | Dati: `sAeSysInfo` | — | `AeGetIndexCaptureLum`, `AeGetSelectdIndex`, `AeGetMainDuration` |
| `801ebb3c` | `GetOnePatchData` | 48 | Chiama tramite puntatore | — | `AeGetOneMainDuration`, `AeGetSelectdIndex`, `AeGetMainDuration` |
| `801ebb6c` | `AeGetOneMainDuration` | 316 | Dati: `TV_FL_ON_CAPT_COMMON`, `MultipleOfLum`, `PRE_DURATION_CALC` | `AeGetParamInfo`, `AeGetSysInfoTVZoomFL`, `GetOnePatchData` | `AeLimGorithm` |
| `801ebca8` | `AeGetSelectdIndex` | 1496 | Dati: `usSqrtTable`, `TV_FL_ON_CAPT_COMMON`, `MultipleOfLum` +1 | `AeGetParamInfo`, `AeGetSysInfoTVZoomFL`, `AeGetSysInfoMeter`, `GetOnePatchData`, `AeGetPatchAveData` | `AeLimGorithm` |
| `801ec280` | `AeLimGorithm` | 6440 | Dati: `usSqrtTable`, `Zone_Avg`, `REDUCED_DURATION` +14 | `memset`, `AeGetSysInfoMeter`, `SV_Compensation`, `Calc_IncLum`, `Calc_BeforeDataLum` +6 | `AeStoroboMainSet` |
| `801edba8` | `Calc_TargetLum` | 540 | Dati: `TV_FL_ON_CAPT_COMMON`, `MAX_TARGET_LUM_NORMAL`, `MIN_TARGET_LUM_NORMAL` +6 | `AeGetParamInfo`, `AeGetSysInfoEVCShift`, `AeGetSysInfoMeter`, `AeGetSysInfoTVZoomFL`, `AeGetAE_SMEAR_CHANGE` | via puntatore: `AeGetOneMainDuration`, `AeGetMainDuration` |
| `801eddc4` | `Calc_IncLum2` | 56 | Dati: `sAePatchNonFlash`, `sAePatchPreFlash2` | — | via puntatore: `AeGetOneMainDuration` |
| `801eddfc` | `AeGetMainDuration` | 1576 | Dati: `TV_FL_ON_CAPT_COMMON`, `CASE_OF_STRONG_PROBABILITY`, `PRESELECTED_INDEX` +13 | `AeGetParamInfo`, `AeGetSysInfoTVZoomFL`, `AeGetSysInfoMeter`, `AeGetPatchAveData`, `AeGetSysInfoSVSet` +8 | `AeStoroboMainSet` |
| `801ee424` | `AeGetFlashDebugInfo` | 12 | Dati: `sFlashDebugInfo` | — | `AeMakenoteReadWrite`, `AePostProcess` |
| `801ee430` | `STW_AE_Scene_Init` | 32 | Breve; unica chiamata a `STW_AE_Scene_Get_TuningParam`. Dati: `sASParam` | `STW_AE_Scene_Get_TuningParam` | `AeVDControl` |
| `801ee450` | `STW_AE_Scene_Get_EVShift` | 124 | Dati: `BLAEShift` | `STW_AE_Scene_Get_WhiteEVShift` | `AeGetDeltaEVMain` |
| `801ee4cc` | `STW_AE_Scene_GetMiddlePoint` | 276 |  | — | `STW_AE_Scene_SceneDetect` |
| `801ee5e0` | `STW_AE_Scene_SceneDetect` | 3448 | Dati: `YDataTop`, `HDataTop`, `CurLvalue` +17 | `STW_AE_Scene_Get_CurrentApex`, `STW_AE_Scene_Get_FaceInfo`, `STW_AE_Scene_Get_DetEnableInfo`, `STW_AE_Scene_Get_PatchY_Address`, `STW_AE_Scene_Get_PatchH_Address` +6 | `AeGetDeltaEVMain` |
| `801ef358` | `AeGetSVFixForAFEnable` | 12 | Restituisce `aeSVFixAfEnable` | — | `AeCalcAFProgram` |
| `801ef364` | `AeGetSVFixForAFSValue` | 12 | Restituisce `aeSVFixAfSValue` | — | `AeCalcAFProgram` |
| `801ef370` | `AeCalcAFProgram` | 516 | Dati: `PL_AF_Program` | `AeReadPLParam`, `AeDecisionAFAvalue`, `AeSetAVTo`, `AeGetSensorMode`, `AeGetSVFixForAFEnable` +8 | `AeCalcAFMain` |
| `801ef574` | `AeSetSVFixForAFEnable` | 16 | Dati: `aeSVFixAfEnable` | — | `Adj_Af_Etc` |
| `801ef584` | `AeSetSVFixForAFSValue` | 12 | Imposta `aeSVFixAfSValue` | — | `Adj_Af_Etc` |
| `801ef590` | `AeCalcCaptureCommon` | 1736 | Dati: `TV_MAX_FL`, `TV_FRAME_SUB`, `SV_MAX_FL` +2 | `AeGetOutInfoAE_OUTINFO_ADJIRISFIX`, `AeGetAeSysInfo`, `AeCalcProgramLine`, `AeGetOutInfoAE_OUTINFO_LOWLIMIT`, `AeSetOutInfoAE_OUTINFO_HAND` +3 | `AeCalcCaptureProgram`, `AeCalcCaptureBeauty`, `AeCalcCaptureAuto`, `AeCalcCaptureASR`, `AeCalcCaptureNight` +7 |
| `801efc58` | `AeCalcCaptureProgram` | 88 | Dati: `PL_Capt_Program` | `AeReadPLParam`, `AeCalcCaptureCommon` | `AeCalcCaptureMain` |
| `801efcb0` | `AeCalcCaptureBeauty` | 88 | Dati: `PL_Capt_Beauty` | `AeReadPLParam`, `AeCalcCaptureCommon` | `AeCalcCaptureMain` |
| `801efd08` | `AeCalcCaptureAuto` | 136 | Dati: `PL_Capt_Auto` | `AeReadPLParam`, `AeGetAeSysInfo`, `STW_AE_GetMiddlePoint`, `AeCalcCaptureCommon` | `AeCalcCaptureMain` |
| `801efd90` | `AeCalcCaptureASR` | 136 | Dati: `PL_Capt_ASR` | `AeReadPLParam`, `AeGetAeSysInfo`, `STW_AE_GetMiddlePoint`, `AeCalcCaptureCommon` | `AeCalcCaptureMain` |
| `801efe18` | `AeCalcCaptureNight` | 168 | Dati: `PL_Capt_Night_Redeye`, `PL_Capt_Night` | `AeGetAeSysInfo`, `AeReadPLParam`, `STW_AE_GetMiddlePoint`, `AeCalcCaptureCommon` | `AeCalcCaptureMain` |
| `801efec0` | `AeCalcCapturePortrait` | 88 | Dati: `PL_Capt_Portrait` | `AeReadPLParam`, `AeCalcCaptureCommon` | `AeCalcCaptureMain` |
| `801eff18` | `AeCalcCaptureAV` | 164 | Dati: `PL_Capt_Program` | `AeReadPLParam`, `AeGetAeSysInfo`, `AeCalcCaptureCommon` | `AeCalcCaptureMain` |
| `801effbc` | `AeCalcCaptureLTAV` | 164 | Dati: `PL_Capt_Night` | `AeReadPLParam`, `AeGetAeSysInfo`, `AeCalcCaptureCommon` | `AeCalcCaptureMain` |
| `801f0060` | `AeCalcCaptureTV` | 164 | Dati: `PL_Capt_Program` | `AeReadPLParam`, `AeGetAeSysInfo`, `AeCalcCaptureCommon` | `AeCalcCaptureMain` |
| `801f0104` | `AeCalcCaptureLTTV` | 184 | Dati: `PL_Capt_Night` | `AeReadPLParam`, `AeGetAeSysInfo`, `AeCalcCaptureCommon` | `AeCalcCaptureMain` |
| `801f01bc` | `AeCalcCaptureLTManual` | 320 | Dati: `TV_MAX_FL` | `AeGetAeSysInfo`, `AeGetSV_MIN_CAPT`, `AeSetOutInfoAE_OUTINFO_HAND` | `AeCalcCaptureMain` |
| `801f02fc` | `AeCalcCaptureManual` | 356 | Dati: `TV_MAX_FL` | `AeGetAeSysInfo`, `AeSetOutInfoAE_OUTINFO_HAND` | `AeCalcCaptureMain` |
| `801f0460` | `AeCalcCaptureFirework` | 104 | Dati: `PL_Capt_Firework` | `AeReadPLParam`, `AeCalcCaptureCommon`, `AeSetOutInfoAE_OUTINFO_HAND` | `AeCalcCaptureMain` |
| `801f04c8` | `AeCalcCaptureAutoScene` | 596 | Dati: `PL_Capt_SmartAuto` | `AeReadPLParam`, `AeGetOutInfoAE_OUTINFO_ADSCENE`, `AeGetAeSysInfo`, `STW_AE_GetMiddlePoint`, `AeCalcCaptureCommon` +1 | `AeCalcCaptureMain` |
| `801f071c` | `AeCalcMotionTvSv` | 468 |  | `AeGetMotionSuggestedTV`, `AeGetTV_MAX_CAPT`, `AeGetAeCaptureParam` | `AeReCalcTvSvByMotion` |
| `801f08f0` | `AeCalcTripodTvSv` | 8 | Vuota: non fa nulla | — | — |
| `801f08f8` | `AeGetAEB_WIDTH` | 8 | Restituisce sempre 8 | — | `AePostProcess` |
| `801f0900` | `AeCalcLiveviewCommon` | 652 | Dati: `AE_IRIS_STEP_OPEN`, `AE_IRIS_STEP_APT`, `AeAvInfo` +1 | `AeGetCurrPlAv`, `AeCalcProgramLine`, `AeGetOutInfoAE_OUTINFO_IRISFIX`, `AeGetIRISDrivingInfo`, `AeSetOutInfoAE_OUTINFO_IRISWAIT` +2 | `AeCalcLiveviewProgram`, `AeCalcLiveviewNight` |
| `801f0b8c` | `AeCalcLiveviewProgram` | 88 | Dati: `PL_Live_Program` | `AeReadPLParam`, `AeCalcLiveviewCommon` | `AeCalcLiveviewMain` |
| `801f0be4` | `AeCalcLiveviewNight` | 88 | Dati: `PL_Live_Night` | `AeReadPLParam`, `AeCalcLiveviewCommon` | `AeCalcLiveviewMain` |
| `801f0c3c` | `AeCalcLockCommon` | 440 |  | `AeDecisionLockAvalue`, `AeSetAVTo`, `AeGetSensorMode`, `AeCalcProgramLine`, `AeUse60FPS_MOVIE` +4 | `AeCalcLockProgram`, `AeCalcLockNight`, `AeCalcLockAV`, `AeCalcLockTV`, `AeCalcLockManual` |
| `801f0df4` | `AeCalcLockProgram` | 88 | Dati: `PL_Lock_Program` | `AeReadPLParam`, `AeCalcLockCommon` | `AeCalcLockMain` |
| `801f0e4c` | `AeCalcLockNight` | 88 | Dati: `PL_Lock_Night` | `AeReadPLParam`, `AeCalcLockCommon` | `AeCalcLockMain` |
| `801f0ea4` | `AeCalcLockAV` | 204 | Dati: `PL_Lock_Program` | `AeGetParamInfo`, `AeGetOutInfoAE_OUTINFO_S1DEV`, `AeReadPLParam`, `AeGetOutInfoAE_OUTINFO_S1EV`, `AeCalcLockCommon` +1 | — |
| `801f0f70` | `AeCalcLockTV` | 204 | Dati: `PL_Lock_Program` | `AeGetParamInfo`, `AeGetOutInfoAE_OUTINFO_S1DEV`, `AeReadPLParam`, `AeGetOutInfoAE_OUTINFO_S1EV`, `AeCalcLockCommon` +1 | — |
| `801f103c` | `AeCalcLockManual` | 204 | Dati: `PL_Lock_Program` | `AeGetParamInfo`, `AeGetOutInfoAE_OUTINFO_S1DEV`, `AeReadPLParam`, `AeGetOutInfoAE_OUTINFO_S1EV`, `AeCalcLockCommon` +1 | `AeCalcLockMain` |
| `801f1108` | `AeGetBkRsSV` | 12 | Restituisce `BkRsSV` | — | `AeSeqControlLiveview` |
| `801f1114` | `AeGetAePreviewParam` | 12 | Dati: `sPrevPrm` | — | — |
| `801f1120` | `AeGetAeCaptureParam` | 12 | Dati: `sCaptPrm` | — | `AeCalcMotionTvSv` |
| `801f112c` | `AeCalcLiveviewMain` | 164 | Dati: `sPrevPrm` | `AeGetAeSysInfo`, `AeCalcLiveviewProgram`, `AeCalcLiveviewNight` | `AeDebugProgramLine_SP`, `AeCalclationLiveview` |
| `801f11d0` | `AeCalcCaptureMain` | 508 | Dati: `sCaptPrm` | `AeGetAeSysInfo`, `AeCalcCaptureProgram`, `STW_AE_CalcEvalue`, `AeSetOutInfoAE_OUTINFO_S1DEV`, `AeSetNoiseSubtractionFlag` +13 | `AeS1P1`, `AeS1P2`, `AeDebugProgramLine_SP`, `AeCalclationLiveview` |
| `801f13cc` | `AeCalcAFMain` | 108 | Dati: `sPrevPrm` | `AeGetAeSysInfo`, `AeCalcAFProgram` | `AeCalclationAF` |
| `801f1438` | `AeCalcLockMain` | 180 | Dati: `sPrevPrm` | `AeGetAeSysInfo`, `AeCalcLockProgram`, `AeCalcLockNight`, `AeCalcLockManual` | `AeS1P2`, `AeCalclationLock` |
| `801f14ec` | `AeCalcMovieMain` | 20 | Breve; unica chiamata a `AeCalcMovieProgram`. Dati: `sPrevPrm` | `AeCalcMovieProgram` | `AeCalclationMovie` |
| `801f1500` | `AeReadPLInfo` | 496 | Dati: `PL_Live_Program`, `PL_Capt_Firework`, `PL_Capt_ASR` +11 | `AeGetCurrPlAv` | `AeDriverSetCaptureOB`, `AeAdjustCaptureForDP`, `AeSeqControlStart`, `AeCalcAFProgram`, `AeCalcCaptureCommon` +5 |
| `801f16f0` | `AeReadPLParam` | 340 |  | `memset`, `AeGetCurrPlAv`, `AeGetAeSysInfo` | `AeCalcAFProgram`, `AeCalcCaptureProgram`, `AeCalcCaptureBeauty`, `AeCalcCaptureAuto`, `AeCalcCaptureASR` +16 |
| `801f1844` | `AeCalcProgramLine` | 12 | Breve; unica chiamata a `STW_AE_CalcProgramLineTable` | `STW_AE_CalcProgramLineTable` | `AeCalcAFProgram`, `AeCalcCaptureCommon`, `AeCalcLiveviewCommon`, `AeCalcLockCommon`, `AeCalcMovieProgram` |
| `801f1850` | `AeFlickerReduce` | 412 | Dati: `sPrevPrm`, `NoBackIRIS`, `AeAvInfo` | `AeIrisType`, `AeGetIrisOpenAValue`, `AeGetPreviousAValue`, `AeGetParamInfo` | `AeCalcAFProgram`, `AeCalcLiveviewCommon`, `AeCalcLockCommon`, `AeCalcMovieProgram` |
| `801f19ec` | `AeConvAV2IDX` | 68 | Dati: `AeAvInfo` | — | `Af_Set_MultiIrisLevelInfo`, `Af_GetAeParam`, `AeSetCaptureMShutterClose`, `AeAdjustCapture`, `AeSeqControlMain` +1 |
| `801f1a30` | `AeConvIDX2AV` | 76 | Dati: `AeAvInfo`, `AE_IRIS_STEP_MIN` | — | `AeCalcMovieIRIS` |
| `801f1a7c` | `AeCalcMovieIRIS` | 908 | Dati: `IrisChangeSeq`, `SetAvalueIC`, `StartIndex.2` +3 | `AeGetParamInfo`, `AeConvAV2IDX`, `AeConvIDX2AV`, `AeUse60FPS_MOVIE`, `AeReadPLInfo` +2 | `AeCalclationMovie` |
| `801f1e08` | `AeGetIrisChangeSeq` | 12 | Restituisce `IrisChangeSeq` | — | — |
| `801f1e14` | `AeSetSVTo` | 40 |  | — | `AeCalcAFProgram` |
| `801f1e3c` | `AeSetAVTo` | 40 |  | — | `AeCalcAFProgram`, `AeCalcLockCommon` |
| `801f1e64` | `AeCalcStartReset` | 88 | Dati: `TV_FIX_START_RESET`, `SV_FIX_START_RESET`, `AV_FIX_START_RESET_INDEX` | `AeGetCurrPlAv` | `AeCalclationStart` |
| `801f1ebc` | `AeCalcStartCommon` | 168 | Dati: `SV_MAX_LIVE` | `AeGetParamInfo`, `AeGetPreviousAValue` | `AeCalclationStart` |
| `801f1f64` | `AeCalcMovieProgram` | 948 | Dati: `PL_Live_Movie`, `AE_IRIS_STEP_OPEN`, `AE_IRIS_STEP_APT` +2 | `AeReadPLParam`, `AeGetCurrPlAv`, `AeGetSensorMode`, `AeCalcProgramLine`, `AeGetOutInfoAE_OUTINFO_IRISFIX` +7 | `AeCalcMovieMain` |
| `801f2318` | `AeCalclationAF` | 88 |  | `AeGetParamInfo`, `AeGetOutInfoAE_OUTINFO_S1EV`, `AeCalcAFMain`, `AeDecisionFAF`, `AeSetParamInfo` | `AeSeqControlAF` |
| `801f2370` | `AeCalclationLiveview` | 1324 | Dati: `sAePatchLiveview` | `AeGetAeSysInfo`, `AeGetParamInfo`, `AeGetDeltaEVMain`, `STW_AE_CalcLvalue`, `STW_AE_CalcEvalue` +20 | `AeSeqControlLiveview` |
| `801f289c` | `AeGetParamSdiVideoInit` | 200 | Dati: `aeIsFirstSdiVideoInit`, `SV_FIX_START_RESET`, `TV_FIX_START_RESET` +1 | `AeGetCurrPlAv`, `AeGetParamInfo` | `SdiModeVideo` |
| `801f2964` | `AeCalclationLock` | 80 |  | `AeGetParamInfo`, `AeGetOutInfoAE_OUTINFO_S1EV`, `AeCalcLockMain`, `AeSetParamInfo` | `AeSeqControlLock` |
| `801f29b4` | `AeCalclationStart` | 160 |  | `AeGetParamInfo`, `AeCalcStartReset`, `AeSetParamInfo`, `AeCalcStartCommon` | `AeSeqControlStart` |
| `801f2a54` | `AeCalclationMovie` | 1192 | Dati: `sAePatchLiveview` | `AeGetParamInfo`, `AeGetAeSysInfo`, `AeGetDeltaEVMain`, `STW_AE_CalcLvalue`, `STW_AE_CalcEvalue` +16 | `AeSeqControlMovie` |
