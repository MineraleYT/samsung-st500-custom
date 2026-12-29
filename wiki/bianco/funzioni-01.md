# White balance and color: functions, part 1 of 1

[Home](../README.md) · [White balance and color](README.md)

## Scattered functions

14 functions, `801b1ca0` to `801e85e0`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `801b1ca0` | `AwbOpenProcessFrame` | 72 |  | `IPC_ProcForDraft`, `initVertLine`, `AwbDramManipulationPreview` | `AwbPreviewProcess` |
| `801b1ce8` | `AwbOpenProcessFrameCapture` | 564 |  | `AwbPreviewGetSampleLine` | `AwbCaptureProcessFrame` |
| `801b1f1c` | `Awb1OpenProcessFrame` | 140 |  | `Awb1PreviewGetSampleLine`, `AeAwb1OpenProcessFrame` | `Awb1PreviewProcess` |
| `801b1fa8` | `Awb1OpenProcessFrameCapture` | 236 | Texts: `Awb1Open-start`, `AWB RETURN` | `AeDebugGetNewFlashSequenceTiming`, `Awb1PreviewGetSampleLine`, `AeHWTimingMark_TIMING_GROUP_STROBO`, `AeAwb1OpenProcessFrameCapture` | `Awb1CaptureProcessFrame` |
| `801d2c4c` | `AwbMakerNoteSerializePreview` | 144 | Data: `awbSerialModePreview` | `memcpy` | `AwbInitMakerNoteBufferPreview`, `AwbMakerNotePreviewSerialize` |
| `801d2cdc` | `AwbInitMakerNoteBufferPreview` | 200 | Data: `awbSerialModePreview`, `AStarMakerNoteBaseBuffer`, `pbyMakerMakerNoteAwbPreviewBuffer` | `strstr`, `strlen`, `memset`, `AwbMakerNoteSerializePreview` | `AwbMakerNoteReadPreview`, `AwbMakerNoteWritePreview` |
| `801d2da4` | `AwbMakerNoteSerializeCapture` | 144 | Data: `awbSerialModeCapture` | `memcpy` | `AwbInitMakerNoteBufferCapture`, `AwbMakerNoteCaptureSerialize` |
| `801d2e34` | `AwbInitMakerNoteBufferCapture` | 200 | Data: `awbSerialModeCapture`, `AStarMakerNoteBaseBuffer`, `pbyMakerMakerNoteAwbCaptureBuffer` | `strstr`, `strlen`, `memset`, `AwbMakerNoteSerializeCapture` | `AwbMakerNoteReadCapture`, `AwbMakerNoteWriteCapture` |
| `801d2efc` | `AwbFindIndexHeader` | 148 |  | `strlen`, `strncmp` | — |
| `801d2f90` | `AwbMakerNoteCaptureSerialize` | 908 | Texts: `%s %s`, `15:30:41`, `Aug 24 2010`. Data: `awbSerialModeCapture`, `pawb_mn_cap`, `pCap` +12 | `AwbMakerNoteSerializeCapture`, `sprintf` | `AwbMakerNoteReadCapture`, `AwbMakerNoteWriteCapture` |
| `801d331c` | `AwbMakerNoteReadCapture` | 48 | Data: `strAwbMakerNoteIndexCapture`, `awbSerialModeCapture` | `AwbInitMakerNoteBufferCapture`, `AwbMakerNoteCaptureSerialize` | — |
| `801d334c` | `AwbMakerNoteWriteCapture` | 52 | Data: `strAwbMakerNoteIndexCapture`, `awbSerialModeCapture` | `AwbInitMakerNoteBufferCapture`, `AwbMakerNoteCaptureSerialize` | `AwbMainCapture`, `AwbPostProcedureCapture` |
| `801e80ac` | `AwbGetJustOnePatchCaptureGateRate` | 896 | Data: `awbGateRateMax`, `awbMaxDiffGrGb`, `awbMaxGr` +1 | — | — |
| `801e85e0` | `AwbGetGbBuffer` | 12 | Data: `awbGbBuffer` | — | — |

## White balance (AWB)

132 functions, `801d3380` to `801e7e44`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `801d3380` | `AwbMakerNotePreviewSerialize` | 956 | Texts: `%s %s`, `15:30:41`, `Aug 24 2010`. Data: `awbSerialModePreview`, `pawb_mn_prv`, `awbPreviewLV` +15 | `AwbMakerNoteSerializePreview`, `sprintf` | `AwbMakerNoteReadPreview`, `AwbMakerNoteWritePreview` |
| `801d373c` | `AwbMakerNoteReadPreview` | 48 | Data: `strAwbMakerNoteIndexPreview`, `awbSerialModePreview` | `AwbInitMakerNoteBufferPreview`, `AwbMakerNotePreviewSerialize` | — |
| `801d376c` | `AwbMakerNoteWritePreview` | 80 | Data: `awbNextPreviewcountAfterCapture`, `strAwbMakerNoteIndexPreview`, `awbSerialModePreview` | `AwbInitMakerNoteBufferPreview`, `AwbMakerNotePreviewSerialize` | `Sh1ButtonPressedForVideoMode`, `Sh1ButtonPressedForCaptureMode` |
| `801e32cc` | `AwbSetColorMatchingEnable` | 72 |  | `I43_SetImageProcessing`, `I43_SetImageProcessingEnable` | `AwbSetColorMatching` |
| `801e3314` | `AwbSetColorMatching` | 212 |  | `AwbSetColorMatchingEnable` | `FlashColorConversion`, `AwbHighISOColorReproduction`, `AwbSetColorMatrixRealTime`, `AwbSetFnacColorMatrix`, `AwbGetRGB2YUV_CCGaimMatrixFromSDCard` +1 |
| `801e33e8` | `AwbSetFormatConvertEnable` | 72 |  | `I43_SetImageProcessing`, `I43_SetImageProcessingEnable` | `AwbSetFormatConvert` |
| `801e3430` | `AwbSetFormatConvert` | 228 |  | `AwbSetFormatConvertEnable` | `AwbSetColorConvert`, `AwbGetRGB2YUV_CCGaimMatrixFromSDCard` |
| `801e3514` | `AwbSetChromaCorrectionEnable` | 96 |  | `I43_SetImageProcessingEnable`, `I43_SetImageProcessing` | `AwbSetChromaCorrection` |
| `801e3574` | `AwbSetChromaCorrection` | 180 |  | `AwbSetChromaCorrectionEnable` | `AwbSetChromaCorrect` |
| `801e3628` | `AwbSetChromaEnhancementEnable` | 96 |  | `I43_SetImageProcessingEnable`, `I43_SetImageProcessing` | `AwbSetChromaEnhancement` |
| `801e3688` | `AwbSetChromaEnhancement` | 192 |  | `AwbSetChromaEnhancementEnable` | `AwbPhotoStyler`, `FlashColorConversion`, `AwbSmartModeColorEnhance`, `AwbHighISOColorReproduction`, `AwbSetColorMatrixRealTime` +2 |
| `801e3748` | `AwbSetColorConvert` | 936 | Applies color matrix, saturation and RGB shift. Data: `awbsColorConversion`, `awbCbCrOffset`, `rnd_table` | `AwbGetSystemRGBShift`, `AwbGetSaturationParam`, `AwbSetPS_Saturation`, `AwbGetButtonS2PressSignal`, `AwbSetSmartMode_Satruation` +2 | `AwbRgbShift`, `AwbSceneEffect`, `AwbPhotoStyler`, `FlashColorConversion`, `AwbHighISOColorReproduction` +2 |
| `801e3af0` | `AwbSetChromaCorrect` | 92 | Data: `awbsChromaCorrection` | `AwbSetChromaCorrection` | `FlashColorConversion`, `AwbHighISOColorReproduction`, `AwbSetFnacColorMatrix` |
| `801e3b4c` | `AwbGetSystemRGBShiftR` | 12 | Returns `sSysSet+0xe` | — | `AwbGetSystemRGBShift` |
| `801e3b58` | `AwbGetSystemRGBShiftG` | 12 | Returns `sSysSet+0x10` | — | `AwbGetSystemRGBShift` |
| `801e3b64` | `AwbGetSystemRGBShiftB` | 12 | Returns `sSysSet+0x12` | — | `AwbGetSystemRGBShift` |
| `801e3b70` | `AwbGetSystemRGBShift` | 92 |  | `AwbGetSystemRGBShiftR`, `AwbGetSystemRGBShiftG`, `AwbGetSystemRGBShiftB` | `AwbSetColorConvert` |
| `801e3bcc` | `AwbRgbShift` | 124 | Data: `awbsColorConversionParam` | `AwbSetColorConvert` | — |
| `801e3c48` | `AwbSceneEffect` | 628 | Data: `sSysSet`, `gContrastLevel`, `awbsColorConversionParam` | `AwbSetChromaChanged`, `AeSetPhotoStylerGamma`, `AEConvertI43_IMAGE_PROCESSING_MODE2Ae`, `AeSetLumaCorrection`, `AwbSetColorConvert` | `AwbStart`, `Cmd_Effect`, `SetEffect`, `ImageAdjust_Saturation_Preview` |
| `801e3ebc` | `AwbGetPhotoStylerMode` | 12 | Returns `sSysSet+0xdc` | — | `FlashColorConversion`, `AwbISOColorReproduction`, `AwbSetFnacColorMatrix`, `AwbSetColorMat_ButtonS2Pressed`, `AwbColorGainCoeff` |
| `801e3ec8` | `AwbPhotoStyler` | 1816 | Applies curve, contrast, matrix, shift and boost for the chosen style (see [Styles and color](../stili-colore.md)). Data: `sSysSet`, `gContrastLevel`, `awbsColorConversionParam` +3 | `AwbSetChromaChanged`, `AeSetPhotoStylerGamma`, `AEConvertI43_IMAGE_PROCESSING_MODE2Ae`, `AeSetLumaCorrection`, `AwbSetColorConvert` +1 | `AwbStart`, `SetRGB_Red`, `SetRGB_Green`, `SetRGB_Blue`, `SetPhotoStylePicker` +2 |
| `801e45e0` | `AwbGetSystemEffectValue` | 12 | Returns `sSysSet+0x86` | — | `AwbColorGainCoeff` |
| `801e45ec` | `AwbGetSaturationParam` | 160 | Calls through a pointer | `GetSaturationOn_Off`, `GetSaturationLevel` | `AwbSetColorConvert` |
| `801e468c` | `AwbSetPS_Saturation` | 108 | Data: `sSysSet` | — | `AwbSetColorConvert` |
| `801e46f8` | `AwbSetSmartMode_Satruation` | 244 | Data: `sSmartModeValue` | `ADS_GetSceneInfo_3A`, `ADS_GetS1Scene_3A` | `AwbSetColorConvert` |
| `801e47ec` | `AwbSetButtonS2PressSignal` | 12 | Sets `awbCaptureSignal` | — | `AwbSetColorConvert`, `AwbSetColorMat_ButtonS2Pressed` |
| `801e47f8` | `AwbGetButtonS2PressSignal` | 12 | Returns `awbCaptureSignal` | — | `AwbSetColorConvert` |
| `801e4804` | `Awb_GetInfoSV` | 104 |  | `ADS_GetS1Scene_3A`, `AeGetParamInfo`, `AeGetOutInfoAE_OUTINFO_IPCSVSHIFT` | `FlashColorConversion`, `AwbHighISOColorReproduction` |
| `801e486c` | `FlashColorConversion` | 756 | Data: `awbsColorConversionParam`, `awbRGB2RGB_Offset`, `awbRGB2RGB_ISO_800` +8 | `AwbGetPhotoStylerMode`, `Awb_GetInfoSV`, `AwbSetColorMatching`, `AwbSetColorConvert`, `AwbSetChromaCorrect` +1 | `AwbISOColorReproduction` |
| `801e4b60` | `AwbSmartModeColorEnhance` | 196 | Data: `sSmartModeValue`, `awbChromaEnhance_NaturalGreen`, `awbChromaEnhance_BlueSky` | `AwbSetChromaEnhancement` | `AwbHighISOColorReproduction` |
| `801e4c24` | `AwbHighISOColorReproduction` | 680 | Data: `awbRGB2RGB_Offset`, `awbRGB2RGB_ISO_1600`, `awbsColorConversionParam` +8 | `Awb_GetInfoSV`, `AwbSetColorMatching`, `AwbSetColorConvert`, `AwbSetChromaCorrect`, `AwbSetChromaEnhancement` +1 | `AwbISOColorReproduction` |
| `801e4ecc` | `AwbISOColorReproduction` | 80 | Data: `awbFlashOn` | `AwbGetPhotoStylerMode`, `AwbHighISOColorReproduction`, `FlashColorConversion` | `AwbDramManipulationCapture` |
| `801e4f1c` | `AwbSetColorMatrixRealTime` | 296 | Data: `awbRGB2RGB_Offset`, `awbRGB2RGB_Preview`, `awbRGB2RGB_Mpeg` +3 | `AwbSetColorMatching`, `AwbSetColorConvert`, `AwbSetChromaEnhancement` | `AwbViewYUVManipulation` |
| `801e5044` | `AwbGetColorConversionTable` | 12 | Data: `awbsColorConversion` | — | — |
| `801e5050` | `AwbSetFnacColorMatrix` | 304 | Data: `awbFlashOn`, `awbRGB2RGB_Fnac`, `awbsColorConversionParam` +2 | `AeGetParamInfo`, `AeGetOutInfoAE_OUTINFO_CURLV`, `AwbGetPhotoStylerMode`, `AwbSetColorMatching`, `AwbSetColorConvert` +1 | `AwbChartDetectAction` |
| `801e5180` | `AwbChartDetectAction` | 32 |  | `AwbSetFnacColorMatrix` | `IPC_ChartDetect` |
| `801e51a0` | `AwbSetColorMat_ButtonS2Pressed` | 64 |  | `AwbGetPhotoStylerMode`, `AwbSetButtonS2PressSignal` | `AwbButtonEventControl_S2Pressed` |
| `801e51e0` | `AwbGetRGB2YUV_CCGaimMatrixFromSDCard` | 964 | Reads the color matrix from `i:\AWBRGB2YUV.txt`; **no caller found**. Texts: `i:\AWBRGB2YUV.txt`, `iRGB2RGB`, `wRgb2YuvDefault` +2. Data: `awbRGB2RGB_Capture`, `awbsColorConversion`, `awbRGB2YUV_Normal` | `AwbIsThereFileName`, `DirectFsFileOpen`, `DirectFsFileRead`, `GetValueString`, `AwbSetColorMatching` +3 | — |
| `801e55a4` | `GetMiddlePoint` | 64 |  | — | `GetMiddlePointNum`, `GetMiddlePointNumArray` |
| `801e55e4` | `GetMiddlePointNum` | 264 |  | `GetMiddlePoint` | `AwbMakePatchCapture`, `AwbVarianceCapture`, `AwbRgb2TspaceCapture`, `AwbVariablesInitCapture`, `AwbGetConditionalWbInfoCapture` +21 |
| `801e56ec` | `GetMiddlePointNumArray` | 172 |  | `GetMiddlePoint` | `AwbParameterInitial`, `AwbVariablesInitCapture`, `AwbGetTotalWbGainCapture`, `AwbFinalGainCapture`, `FlashGainMixingForCapture` +1 |
| `801e5798` | `IsNumber` | 16 |  | — | `GetPreviousNumberStart`, `GetNextNumberStart` |
| `801e57a8` | `GetPreviousNumberStart` | 160 |  | `IsNumber` | — |
| `801e5848` | `GetNextNumberStart` | 52 |  | `IsNumber` | — |
| `801e587c` | `_itoa` | 72 |  | `sprintf` | `GetValueString` |
| `801e58c4` | `GetValueString` | 192 |  | `strstr`, `strlen`, `strtol`, `_itoa` | `AwbGetRGB2YUV_CCGaimMatrixFromSDCard` |
| `801e5984` | `GetXYtoDegree` | 672 | Data: `uwDegreeConvTlb.0` | — | `AwbVarianceCapture`, `AwbRgb2TspaceCapture`, `AwbRgb2TspacePreview` |
| `801e5c24` | `ConvertRGB2YUV` | 264 |  | — | — |
| `801e5d2c` | `IsDegreeInside` | 60 |  | — | — |
| `801e5d68` | `GetMiddlePointScaled` | 60 |  | — | `GetMiddlePointNumScaled` |
| `801e5da4` | `GetMiddlePointNumScaled` | 300 |  | `GetMiddlePointScaled` | `GetHueThd2`, `GetHueThd3`, `AwbRgb2TspaceCapture`, `AwbVariablesInitCapture`, `AwbGetConditionalWbInfoCapture` +2 |
| `801e5ed0` | `IRCheckAdjustFileWriting` | 532 | Texts: `i:\%s_IRcheck.CSV`, `IRcheck,R,G,B,Rgain,B gain`, `%s,%10d,%10d,%10d,%10d,%10d` +5. Data: `awbszProjectString` | `sprintf`, `DirectFsFileOpen`, `strlen`, `DirectFsFileWrite`, `DirectFsFileClose` +1 | `IRLevelCheck` |
| `801e60e4` | `IRLevelCheck` | 548 | Texts: `RScale: %d (%d-%d)`, `BScale: %d (%d-%d)`, `AWB   OK!` +5. Data: `pCap`, `awbCenterAverageRCapture`, `awbCenterAverageGCapture` +1 | `AeHWScreenTextOut`, `IRCheckAdjustFileWriting` | `Adj_IRCheck_Capture` |
| `801e6308` | `Adj_IRCheck_Capture` | 332 | Texts: `ce+w`. Data: `gTestInfo` | `DCF_SetScheme`, `I43_SetStatisticsPattern`, `DEBUG_SLEEP`, `FunctionLEDOn`, `TM_UserDelay` +13 | `Adj_IR_Check` |
| `801e6454` | `Adj_IR_Check` | 308 | Texts: `b_gain`, `AWB_adj_IR filter : 1`, `%d %d %d %d`. Data: `__fb_section_2_end`, `ircheckinfo.0` | `StringCmp_ParamValue`, `Printf_FB`, `sscanf`, `Adj_IRCheck_Capture` | in a table: `CallBack` |
| `801e6588` | `AwbGetCenterAverageRCapture` | 12 | Returns `awbCenterAverageRCapture` | — | — |
| `801e6594` | `AwbGetCenterAverageGCapture` | 12 | Returns `awbCenterAverageGCapture` | — | — |
| `801e65a0` | `AwbGetCenterAverageBCapture` | 12 | Returns `awbCenterAverageBCapture` | — | — |
| `801e65ac` | `AwbGetValidPatchCountPreview` | 12 | Returns `awbPrvValidPatchCount` | — | `STW_AE_Scene_Get_AwbSumValid_Count` |
| `801e65b8` | `AwbGetSumLocalCastRPreview` | 12 | Returns `awbPrvSumLocalCastR` | — | `STW_AE_Scene_Get_AwbSumValid_R` |
| `801e65c4` | `AwbGetSumLocalCastGPreview` | 12 | Returns `awbPrvSumLocalCastG` | — | `STW_AE_Scene_Get_AwbSumValid_G` |
| `801e65d0` | `AwbGetSumLocalCastBPreview` | 12 | Returns `awbPrvSumLocalCastB` | — | `STW_AE_Scene_Get_AwbSumValid_B` |
| `801e65dc` | `AwbConvertCommonRawInfoCapture` | 48 |  | — | `AwbGatheringNonCapture`, `AwbDramManipulationCapture` |
| `801e660c` | `AwbGatheringNonCapture` | 100 | Data: `pawb_mn_cap` | `AwbSetGatheringMode`, `AwbConvertCommonRawInfoCapture`, `AwbMakePatchCapture`, `AwbGetCenterAverageRGBCapture` | `OpenCalibration` |
| `801e6670` | `AwbConvertCommonYuvInfo` | 60 |  | — | `AwbHceViewYUVManipulation`, `AwbHceCaptureYUVManipulation` |
| `801e66ac` | `AwbHceViewYUVManipulation` | 40 |  | `AwbConvertCommonYuvInfo`, `AwbViewYUVManipulation` | `HceViewYUVManipulation` |
| `801e66d4` | `AwbHceCaptureYUVManipulation` | 40 |  | `AwbConvertCommonYuvInfo`, `AwbCaptureYUVManipulation` | — |
| `801e66fc` | `AwbClearOsd` | 8 | Short; only call is to `OSDClearScreen` | `OSDClearScreen` | — |
| `801e6704` | `AwbConvertCommonRawInfoPreview` | 48 |  | — | — |
| `801e6734` | `AwbGetSensorFisrtColor` | 92 |  | — | `AwbMakePatchCapture` |
| `801e6790` | `AWB_DefaultCWBGainWrite` | 64 |  | `ConfigSet` | — |
| `801e67d0` | `AwbIsMwbMode` | 12 |  | — | `AwbMainCapture` |
| `801e67dc` | `AwbReadE2prom` | 392 | Data: `awbCustomRGainPreview`, `awbCustomBGainPreview`, `awbCustomRGainCapture` +4 | `ConfigGet` | `AwbInitial` |
| `801e6964` | `AwbGetLvFromAE` | 120 | Data: `sSysSet` | `AeGetOutInfoAE_OUTINFO_AF2LV`, `AeGetSysInfoAVZoom` | `AwbGetPreviewVariablesFromOtherPart` |
| `801e69dc` | `AwbGetCaptureLvFromAE` | 120 | Data: `sSysSet` | `AeGetOutInfoAE_OUTINFO_AF2LV`, `AeGetSysInfoAVZoom` | `AwbGetCaptureVariablesFromOtherPart` |
| `801e6a54` | `AwbGetSyssetIso` | 28 | Short; only call is to `ConfigGet` | `ConfigGet` | `AwbGetPreviewVariablesFromOtherPart` |
| `801e6a70` | `AwbOSDMultiTextOut` | 28 | Short; only call is to `OSDMultiTextOut` | `OSDMultiTextOut` | — |
| `801e6a8c` | `AwbOSDClearPart` | 20 | Short; only call is to `OSDClearPart` | `OSDClearPart` | — |
| `801e6aa0` | `AwbOSDTextCLUTColor` | 20 | Short; only call is to `OSDTextCLUTColor` | `OSDTextCLUTColor` | — |
| `801e6ab4` | `AwbPreviewProhibitionStatusFromOtherPart` | 8 | Always returns 0 | — | `AwbPreviewProhibitionStatus` |
| `801e6abc` | `AwbDirectScaleYUV` | 84 |  | `DirectScaleYUV` | — |
| `801e6b10` | `AwbGetSyssetShootMode` | 12 | Returns `sSysSet+0x6` | — | `AwbContinuousShotNotFirstShot` |
| `801e6b1c` | `AwbIsSceneMode` | 24 | Data: `gModeStatus` | — | `AwbColorGainCoeff` |
| `801e6b34` | `AwbIsASRMode` | 20 | Data: `gModeStatus` | — | — |
| `801e6b48` | `AwbGetCaptureExposure` | 36 | Short; only call is to `AeGetParamInfo` | `AeGetParamInfo` | `AwbGetCaptureVariablesFromOtherPart` |
| `801e6b6c` | `AwbGetCaptureAgc` | 36 | Short; only call is to `AeGetParamInfo` | `AeGetParamInfo` | `AwbGetCaptureVariablesFromOtherPart` |
| `801e6b90` | `AwbGetEVC` | 56 | Data: `sSysSet` | — | `AwbGetCaptureVariablesFromOtherPart` |
| `801e6bc8` | `AwbIsThereFileName` | 80 |  | `DirectFsFileOpen`, `DirectFsFileClose` | `AwbGetRGB2YUV_CCGaimMatrixFromSDCard` |
| `801e6c18` | `AwbAebNotFirstShot` | 36 | Short; only call is to `GetAEBIndex` | `GetAEBIndex` | `AwbCaptureProhibitionStatus` |
| `801e6c3c` | `AwbInitial` | 64 | Data: `bAwbInitialDone.0` | `AwbReadE2prom`, `AwbPowerOnReset`, `AwbParameterInitial` | `InitPreBootProc2`, `AeStart_Adj`, `AwbManualWB`, `OIS_Centering_Init`, `HCE_ChangeHCEMode4Bootup` +2 |
| `801e6c7c` | `AwbWaitForAwbInitDone` | 132 | Texts: `wait for AwbWaitForAwbInitDone`. Data: `_libc_data` | `AwbIsInitDone`, `fwrite`, `I43_SendHCEMessage`, `OsThreadSleepMS`, `HCE_WaitForMsg` | — |
| `801e6d00` | `AwbManualWB` | 972 | Data: `awbCustomRGainCapture`, `uwExif_WB`, `uwExif_LightSource` +19 | `AwbSetPreviewLock`, `AwbInitial` | `AeSystemBasicSetting`, `AwbStart`, `AwbGetWbGainCaptureCwb`, `AwbGetWbGainCaptureMwb`, `AwbGetWbGainPreviewMwb` +4 |
| `801e70cc` | `AwbStart` | 116 | Data: `sSysSet` | `AeGetSystemSceneMode`, `AwbPhotoStyler`, `AwbGetSystemWbValue`, `AwbManualWB`, `AwbSceneEffect` | `InitPreBootProc2`, `HCE_ChangeHCEMode4Bootup`, `CaptureConstructor`, `AviCaptureConstructor` |
| `801e7140` | `AwbSetGatheringMode` | 16 | Data: `awbGatheringMode` | — | `TM_CheckLensShading`, `AwbGatheringNonCapture`, `AwbParameterInitial`, `AwbCwbCapturemode`, `TM_ParamSettingSTROBOadj` |
| `801e7150` | `AwbParameterInitial` | 464 | Data: `awbRGB2RGB_Offset`, `awbRGB2RGB_Capture`, `awbRGB2RGB_Preview` +22 | `AwbSetColorMatching`, `AwbSetChromaEnhancement`, `I43_SetImageProcessingEnable`, `GetMiddlePointNumArray`, `AwbSetGatheringMode` +1 | `AwbInitial` |
| `801e7320` | `AwbEngineerFunctionCapture` | 8 | Always returns 0 | — | `AwbMainCapture` |
| `801e7328` | `AwbSetWbGainCapture` | 36 | Data: `pCap` | — | `AwbMainCapture` |
| `801e734c` | `AwbGetZoomStatus` | 28 | Short; only call is to `AF_GetZoomLevel` | `AF_GetZoomLevel` | `AwbGetCaptureVariablesFromOtherPart`, `FlashGainMixingForCapture` |
| `801e7368` | `AwbGetFocusZone` | 12 | Returns `sSysSet+0xa` | — | `AwbGetCaptureVariablesFromOtherPart` |
| `801e7374` | `AwbGetSystemWbValue` | 12 | Returns `sSysSet+0x8c` | — | `AwbStart`, `AwbSetWbGainPreview`, `AwbCwbCapture`, `AwbGetCaptureVariablesFromOtherPart`, `AwbGetPreviewVariablesFromOtherPart` |
| `801e7380` | `AwbIsCaptureFlashOn` | 32 | Short; only call is to `AeGetOutInfoAE_OUTINFO_AWBFLON` | `AeGetOutInfoAE_OUTINFO_AWBFLON` | `AwbMakePatchCapture`, `AwbGetCaptureVariablesFromOtherPart` |
| `801e73a0` | `AwbGetAeOutInfoFlashOn` | 28 | Short; only call is to `AeGetOutInfoAE_OUTINFO_FLON` | `AeGetOutInfoAE_OUTINFO_FLON` | — |
| `801e73bc` | `AwbViewYUVManipulation` | 68 |  | `AwbGetChromaChanged`, `AwbSetChromaChanged`, `AwbGetPreviewLock`, `AwbSetColorMatrixRealTime` | `AwbHceViewYUVManipulation` |
| `801e7400` | `AwbCaptureYUVManipulation` | 8 | Empty: does nothing | — | `AwbHceCaptureYUVManipulation` |
| `801e7408` | `AwbGetFirstShotOnContinuous` | 12 | Returns `awbIsFirstShotOnContinuousShot` | — | `AwbContinuousShotNotFirstShot` |
| `801e7414` | `AwbSetFirstShotOnContinuous` | 16 | Data: `awbIsFirstShotOnContinuousShot` | — | `AwbContinuousShotNotFirstShot`, `CaptureImageContinuous` |
| `801e7424` | `AwbContinuousShotNotFirstShot` | 120 |  | `AwbGetSyssetShootMode`, `AwbGetFirstShotOnContinuous`, `AwbSetFirstShotOnContinuous` | `AwbCaptureProhibitionStatus` |
| `801e749c` | `AwbCaptureProhibitionStatus` | 88 |  | `AwbAebNotFirstShot`, `AwbContinuousShotNotFirstShot` | `AwbGetWbGainCaptureAuto` |
| `801e74f4` | `AwbEngineerFunctionPreview` | 8 | Always returns 0 | — | — |
| `801e74fc` | `AwbGetWbGainPreviewAuto` | 8 | Empty: does nothing | — | — |
| `801e7504` | `AwbSetWbGainPreview` | 596 | Data: `pPrv`, `awbBootFrameCount`, `awbPrvBeforeRgain` +3 | `AwbGetSystemWbValue` | `AwbMainPreview` |
| `801e7758` | `AwbMainPreview` | 8 | Short; only call is to `AwbSetWbGainPreview` | `AwbSetWbGainPreview` | `AwbDramManipulationPreview` |
| `801e7760` | `AwbDramManipulationPreview` | 120 |  | `AwbMainPreview` | `AwbOpenProcessFrame` |
| `801e77d8` | `AwbGetWbGainCaptureCwb` | 12 | Short; only call is to `AwbManualWB`. Data: `awbSystemWbModeCapture` | `AwbManualWB` | `AwbMainCapture` |
| `801e77e4` | `AwbGetWbGainCaptureMwb` | 12 | Short; only call is to `AwbManualWB`. Data: `awbSystemWbModeCapture` | `AwbManualWB` | `AwbMainCapture` |
| `801e77f0` | `AwbGetWbGainPreviewMwb` | 12 | Short; only call is to `AwbManualWB`. Data: `awbSystemWbModePreview` | `AwbManualWB` | — |
| `801e77fc` | `AwbGetWbGainPreviewCwb` | 12 | Short; only call is to `AwbManualWB`. Data: `awbSystemWbModePreview` | `AwbManualWB` | — |
| `801e7808` | `AwbGetGatheringMode` | 12 | Returns `awbGatheringMode` | — | `AwbMakePatchCapture` |
| `801e7814` | `AwbHceCaptureYUVManipulationMakeUVImage` | 8 | Empty: does nothing | — | — |
| `801e781c` | `AwbWriteE2promCwbGain` | 128 |  | `AwbGetPreviewCwbRGain`, `AwbGetPreviewCwbBGain`, `AwbGetCaptureCwbRGain`, `AwbGetCaptureCwbBGain`, `ConfigSet` | `AwbGetCwbGain` |
| `801e789c` | `AwbReturnViewMode` | 40 |  | `I43_SetMode`, `HCE_WaitForCoachMode` | `AwbCwbCapture` |
| `801e78c4` | `AwbCwbCapturemode` | 236 | Texts: `ce+w` | `AwbSetGatheringMode`, `I43_SetParam`, `I43_SetStatisticsPattern`, `I43_SendHCEMessage`, `OsThreadSleepMS` +6 | `AwbCwbCapture` |
| `801e79b0` | `AwbButtonEventControl_S1Pressed` | 8 | Empty: does nothing | — | — |
| `801e79b8` | `AwbButtonEventControl_S1Release` | 8 | Empty: does nothing | — | — |
| `801e79c0` | `AwbButtonEventControl_S2Pressed` | 8 | Short; only call is to `AwbSetColorMat_ButtonS2Pressed` | `AwbSetColorMat_ButtonS2Pressed` | `CommonProcessForPressedShutter2` |
| `801e79c8` | `AwbButtonEventControl_S2Release` | 8 | Empty: does nothing | — | — |
| `801e79d0` | `AwbGetDcfFileNum` | 28 | Short; only call is to `ConfigGet` | `ConfigGet` | — |
| `801e79ec` | `AwbMakePatchCapture` | 664 | Data: `awbMaxDiffGrGb`, `awbCaptureLV`, `awbGateRateMin` +5 | `AwbGetGatheringMode`, `AwbIsCaptureFlashOn`, `GetMiddlePointNum`, `AwbGetAverageRGBPreview`, `AwbGetSensorFisrtColor` | `AwbGatheringNonCapture`, `AwbGetWbGainCaptureAuto` |
| `801e7c84` | `AwbGetWbGainCaptureAuto` | 84 | Data: `pawb_mn_cap` | `AwbCaptureProhibitionStatus`, `AwbMakePatchCapture`, `AwbGetCenterAverageRGBCapture`, `AwbCaptureProcedure` | `AwbMainCapture` |
| `801e7cd8` | `AwbMainCapture` | 232 | Data: `awbPrvWbLock`, `awbSystemWbModeCapture`, `awbFlashOn` | `AwbEngineerFunctionCapture`, `AwbSetWbGainCapture`, `AwbGetCaptureVariablesFromOtherPart`, `AwbIsMwbMode`, `AwbGetWbGainCaptureAuto` +3 | `AwbDramManipulationCapture` |
| `801e7dc0` | `AwbDramManipulationCapture` | 132 |  | `AwbConvertCommonRawInfoCapture`, `AwbMainCapture`, `AwbISOColorReproduction` | `HceCaptureDramManipulation` |
| `801e7e44` | `AwbGetJustOnePatchCaptureDefault` | 616 | Data: `awbGbTemp`, `awbMaxDiffGrGb`, `awbMaxGr` +1 | — | via pointer: `AwbMakePatchCapture` |

## White balance: calculation

82 functions, `801f3eb0` to `801ff7a0`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `801f3eb0` | `AwbPowerOnReset` | 128 | Data: `pAwb`, `pPrv`, `pCap` | `memset` | `AwbInitial` |
| `801f3f30` | `GetLumaAvgFromAWB` | 16 | Data: `pAwb` | — | — |
| `801f3f40` | `AwbGetPreviewLock` | 16 | Returns `awbPreviewLock` | — | `AePatch2AwbPatchPreview`, `AwbViewYUVManipulation`, `AwbPreviewProhibitionStatus` |
| `801f3f50` | `AwbSetPreviewLock` | 16 | Sets `awbPreviewLock` | — | `AwbManualWB`, `TM_CaptureImage`, `CommonProcessForReleasedShutter1`, `Sh2ButtonPressedForVideoMode`, `CommonProcessForPressedShutter1` +2 |
| `801f3f60` | `AwbPrvToCapGainR` | 36 | Data: `awbSolaxRGainCapture`, `awbSolaxRGainPreview` | — | `TypicalGainMixingForCapture` |
| `801f3f84` | `AwbPrvToCapGainB` | 36 | Data: `awbSolaxBGainCapture`, `awbSolaxBGainPreview` | — | `TypicalGainMixingForCapture` |
| `801f3fa8` | `AwbCapToPrvGainB` | 36 | Data: `awbSolaxBGainPreview`, `awbSolaxBGainCapture` | — | — |
| `801f3fcc` | `AwbCapToPrvGainR` | 36 | Data: `awbSolaxRGainPreview`, `awbSolaxRGainCapture` | — | — |
| `801f3ff0` | `GetHueThd2` | 140 |  | `GetMiddlePointNumScaled` | `AwbGetTotalWbInfoCapture`, `AwbGetTotalWbInfoPreview` |
| `801f407c` | `GetHueThd3` | 140 |  | `GetMiddlePointNumScaled` | `AwbGetTotalWbInfoCapture`, `AwbGetTotalWbInfoPreview` |
| `801f4108` | `AwbPreviewProcedureSimul` | 8 | Empty: does nothing | — | — |
| `801f4110` | `AwbPreviewProcedure` | 268 | Data: `awbPrvWbLock`, `pawb_mn_prv`, `awbAeWritePrvPatch` +1 | `AwbPreviewProhibitionStatus`, `AwbGetPreviewVariablesFromOtherPart`, `AwbRgb2TspacePreview`, `AwbVariablesInitPreview`, `AwbValidDataGatheringPreview` +5 | `AeSeqControlMain` |
| `801f421c` | `AwbMake9LocalAverage` | 356 |  | — | — |
| `801f4380` | `AwbCaptureProcedure` | 60 |  | `AwbRgb2TspaceCapture`, `AwbVariablesInitCapture`, `AwbValidDataGatheringCapture`, `AwbFinalGainCapture`, `AwbGainLimitCapture` +1 | `AwbGetWbGainCaptureAuto` |
| `801f43bc` | `AwbSubPatchByConst` | 204 |  | — | — |
| `801f4488` | `AwbGetUserLocation` | 48 |  | — | `AwbGetPreviewVariablesFromOtherPart` |
| `801f44b8` | `AwbPatchMinMaxGab` | 228 | Data: `pawb_mn_prv`, `awbPreviewTPatch`, `AwbConstTotalPatchCount` +5 | — | `AwbBlackCondtionCompensation` |
| `801f459c` | `AwbGetChromaChanged` | 12 | Returns `awbChangedChroma` | — | `AwbViewYUVManipulation` |
| `801f45a8` | `AwbSetChromaChanged` | 12 | Sets `awbChangedChroma` | — | `AwbSceneEffect`, `AwbPhotoStyler`, `AwbViewYUVManipulation`, `AwbColorGainCoeff` |
| `801f45b4` | `AwbGetPatchAverageG` | 68 |  | — | — |
| `801f45f8` | `AwbGetCwbGain` | 284 | Data: `awbCenterAverageRCapture`, `awbCenterAverageGCapture`, `awbCenterAverageBCapture` +10 | `AwbWriteE2promCwbGain` | `AwbCwbCapture` |
| `801f4714` | `AwbGetPreviewCwbRGain` | 12 | Returns `awbCustomRGainPreview` | — | `AwbWriteE2promCwbGain` |
| `801f4720` | `AwbGetPreviewCwbBGain` | 12 | Returns `awbCustomBGainPreview` | — | `AwbWriteE2promCwbGain` |
| `801f472c` | `AwbGetCaptureCwbRGain` | 12 | Returns `awbCustomRGainCapture` | — | `AwbWriteE2promCwbGain` |
| `801f4738` | `AwbGetCaptureCwbBGain` | 12 | Returns `awbCustomBGainCapture` | — | `AwbWriteE2promCwbGain` |
| `801f4744` | `AwbGetPreviewRGain` | 16 | Data: `pPrv` | — | `AeGetStatistcs`, `AeGetCaptureStatistcs`, `AeInterfaceGetAwbRGain`, `STW_AE_Scene_Get_WBRgain` |
| `801f4754` | `AwbGetPreviewBGain` | 16 | Data: `pPrv` | — | `AeGetStatistcs`, `AeGetCaptureStatistcs`, `AeInterfaceGetAwbBGain`, `STW_AE_Scene_Get_WBBgain` |
| `801f4764` | `AwbGetCaptureRGain` | 16 | Data: `pCap` | — | — |
| `801f4774` | `AwbGetCaptureBGain` | 16 | Data: `pCap` | — | — |
| `801f4784` | `AwbGetCenterAverageRGBCapture` | 528 | Data: `pawb_mn_cap`, `awbCenterAverageBCapture`, `awbCenterAverageRCapture` +2 | — | `Adj_IRCheck_Capture`, `AwbGatheringNonCapture`, `AwbGetWbGainCaptureAuto` |
| `801f4994` | `AwbGetCenterAverageRGBPreview` | 348 | Data: `pawb_mn_prv`, `pPrv` | — | — |
| `801f4af0` | `AwbGetAverageRGBPreview` | 156 | Data: `pawb_mn_prv`, `pPrv` | — | `AwbMakePatchCapture` |
| `801f4b8c` | `AwbCwbCapture` | 52 |  | `AwbCwbCapturemode`, `AwbGetCwbGain`, `AwbGetSystemWbValue`, `AwbManualWB`, `AwbReturnViewMode` | `Sh1ButtonPressedForFuncMode` |
| `801f4bc0` | `AwbGetPreviewPatch` | 12 | Data: `awbAeWritePrvPatch` | — | `AePatch2AwbPatchPreview` |
| `801f4bcc` | `AwbGetCapturePatch` | 16 | Data: `pawb_mn_cap` | — | `IPC_GetStatisticData` |
| `801f4bdc` | `AwbIsInitDone` | 12 | Returns `awbInitDoneFlag` | — | `AwbWaitForAwbInitDone` |
| `801f4be8` | `AwbSetInitDone` | 16 | Data: `awbInitDoneFlag` | — | `AwbParameterInitial` |
| `801f4bf8` | `AwbGetCaptureVariablesFromOtherPart` | 160 | Data: `awbEVC`, `awbCaptureLV`, `awbCaptureBV` +10 | `AwbGetEVC`, `AwbGetCaptureLvFromAE`, `AwbGetCaptureAgc`, `AwbGetCaptureExposure`, `AwbGetSystemWbValue` +3 | `AwbMainCapture` |
| `801f4c98` | `AwbVarianceCapture` | 1860 | Data: `pawb_mn_cap`, `rnd_table`, `AwbConstTotalPatchCount` +11 | `GetXYtoDegree`, `GetMiddlePointNum` | `AwbRgb2TspaceCapture` |
| `801f53dc` | `AwbRgb2TspaceCapture` | 2468 | Data: `AwbConstTotalPatchCount`, `pawb_mn_prv`, `pawb_mn_cap` +16 | `memset`, `GetXYtoDegree`, `GetMiddlePointNumScaled`, `GetMiddlePointNum`, `AwbVarianceCapture` | `AwbCaptureProcedure` |
| `801f5d80` | `AwbGetHighCtThd2Capture` | 16 |  | — | `AwbVariablesInitCapture` |
| `801f5d90` | `AwbGetLowCtThd2Capture` | 16 |  | — | `AwbVariablesInitCapture` |
| `801f5da0` | `AwbVariablesInitCapture` | 2140 | Data: `awbSolaxRGainCapture`, `awbSkinDegreeThd`, `awbNoIncNum` +50 | `GetMiddlePointNum`, `GetMiddlePointNumScaled`, `GetMiddlePointNumArray`, `AwbGetHighCtThd2Capture`, `AwbGetLowCtThd2Capture` | `AwbCaptureProcedure` |
| `801f65fc` | `AwbSelectLightCapture` | 116 | Data: `awbLightDegreeRangeCapture` | — | `AwbGetConditionalWbInfoCapture` |
| `801f6670` | `AwbHeightInsideCapture` | 1864 | Data: `awbSkinDegreeThd`, `awbLightDegreeRangeCapture`, `awbColorTprLength` +15 | — | `AwbGetConditionalWbInfoCapture` |
| `801f6db8` | `AwbGetConditionalWbInfoCapture` | 2988 | Data: `pawb_mn_cap`, `awbFlashOn`, `pAwb` +27 | `GetMiddlePointNum`, `AwbSelectLightCapture`, `AwbHeightInsideCapture`, `GetMiddlePointNumScaled` | `AwbValidDataGatheringCapture` |
| `801f7964` | `AwbGetTotalWbInfoCapture` | 624 | Data: `pawb_mn_cap`, `awbMiddleYBgain`, `awbIncRatio` +5 | `BrownSceneDetectForCapture`, `GetHueThd2`, `GetHueThd3`, `GetMiddlePointNum` | `AwbValidDataGatheringCapture` |
| `801f7bd4` | `AwbValidDataGatheringCapture` | 28 |  | `AwbGetConditionalWbInfoCapture`, `AwbGetTotalWbInfoCapture` | `AwbCaptureProcedure` |
| `801f7bf0` | `IsoCompensation` | 364 | Data: `awbCaptureISO`, `pCap`, `pawb_mn_cap` | `GetMiddlePointNum` | `AwbFinalGainCapture` |
| `801f7d5c` | `AwbGetOutDoorRefGain` | 456 | Data: `pAwb`, `awbCaptureLV` | `GetMiddlePointNum` | `AwbGetTotalWbGainCapture`, `TypicalGainMixingForCapture` |
| `801f7f24` | `AwbGetTotalWbGainCapture` | 1248 | Data: `pCap`, `awbGreenRatio`, `awbGreenTotal` +14 | `GetMiddlePointNum`, `GetMiddlePointNumArray`, `AwbGetOutDoorRefGain` | `AwbFinalGainCapture` |
| `801f8404` | `AwbFinalGainCapture` | 1396 | Data: `pCap`, `awbSolaxBGainCapture`, `awbSolaxRGainCapture` +11 | `TypicalGainMixingForCapture`, `GetMiddlePointNum`, `GetMiddlePointNumArray`, `AwbGetTotalWbGainCapture`, `BrownSceneandINCForCapture` +3 | `AwbCaptureProcedure` |
| `801f8978` | `AwbGainLimitCapture` | 164 | Data: `pCap`, `pawb_mn_cap` | — | `AwbCaptureProcedure` |
| `801f8a1c` | `AwbBlackCondtionCompensation` | 200 | Data: `awbCaptureLV`, `pCap` | `AwbPatchMinMaxGab`, `GetMiddlePointNum` | — |
| `801f8ae4` | `AwbPostProcedureCapture` | 104 | Data: `pPrv`, `pawb_mn_prv`, `awbNextPreviewcountAfterCapture` +2 | `AwbMakerNoteWriteCapture` | `AwbCaptureProcedure` |
| `801f8b4c` | `BrownSceneDetectForCapture` | 1784 | Data: `rnd_table`, `awbLumHist`, `awbLumHistAvgG` +8 | `GetMiddlePointNum` | `AwbGetTotalWbInfoCapture` |
| `801f9244` | `TypicalGainMixingForCapture` | 1716 | Data: `pPrv`, `awbMiddleYBgain`, `awbMiddleChangeYBgain` +13 | `AwbPrvToCapGainR`, `AwbPrvToCapGainB`, `GetMiddlePointNum`, `AwbGetOutDoorRefGain` | `AwbFinalGainCapture` |
| `801f98f8` | `BrownSceneandINCForCapture` | 2416 | Data: `pAwb`, `awbFluLThd`, `awbIncRatio` +11 | `GetMiddlePointNum` | `AwbFinalGainCapture` |
| `801fa268` | `FlashGainMixingForCapture` | 1596 | Data: `awbZoomStep`, `awbCaptureLV`, `awbMaxDeltaY` +10 | `AwbGetZoomStatus`, `GetMiddlePointNum`, `AeFlashGetSelectedIncLum`, `GetMiddlePointNumArray` | `AwbFinalGainCapture` |
| `801fa8a4` | `MultiLightSourceForCapture` | 1672 | Data: `pAwb`, `awbDegreeAvg`, `awbCtprHistNum` +12 | `GetMiddlePointNum` | `AwbFinalGainCapture` |
| `801faf2c` | `AwbPreviewLVBuffering` | 136 | Data: `index.10`, `lvBuffer.11` | — | `AwbGetPreviewVariablesFromOtherPart` |
| `801fafb4` | `AwbGetPreviewVariablesFromOtherPart` | 100 | Data: `awbPreviewLV`, `awbSystemISO`, `awbUserLocation` +1 | `AwbGetLvFromAE`, `AwbPreviewLVBuffering`, `AwbGetSyssetIso`, `AwbGetSystemWbValue`, `AwbGetUserLocation` | `AwbPreviewProcedure` |
| `801fb018` | `AwbRgb2TspacePreview` | 2248 | Data: `awbLightDegreeRangeCapture`, `AwbConstTotalPatchCount`, `pawb_mn_prv` +16 | `memset`, `GetXYtoDegree`, `GetMiddlePointNumScaled`, `GetMiddlePointNum` | `AwbPreviewProcedure` |
| `801fb8e0` | `AwbVariablesInitPreview` | 1096 | Data: `awbSolaxRGainPreview`, `awbSkinDegreeThd`, `awbNoIncNum` +36 | `GetMiddlePointNum`, `GetMiddlePointNumArray` | `AwbPreviewProcedure` |
| `801fbd28` | `AwbSelectLightPreview` | 116 | Data: `awbLightDegreeRangePreview` | — | `AwbGetConditionalWbInfoPreview` |
| `801fbd9c` | `AwbHeightInsidePreview` | 1288 | Data: `awbSkinDegreeThd`, `awbLightDegreeRangePreview`, `awbColorTprLength` +5 | — | `AwbGetConditionalWbInfoPreview` |
| `801fc2a4` | `AwbGetConditionalWbInfoPreview` | 2652 | Data: `pAwb`, `pawb_mn_prv`, `awbPreviewLV` +27 | `GetMiddlePointNum`, `AwbSelectLightPreview`, `AwbHeightInsidePreview`, `GetMiddlePointNumScaled` | `AwbValidDataGatheringPreview` |
| `801fcd00` | `AwbGetTotalWbInfoPreview` | 640 | Data: `pawb_mn_prv`, `awbIncRatio`, `awbMiddleYBgain` +6 | `BrownSceneDetectForPreview`, `GetHueThd2`, `GetHueThd3`, `GetMiddlePointNum` | `AwbValidDataGatheringPreview` |
| `801fcf80` | `AwbValidDataGatheringPreview` | 28 |  | `AwbGetConditionalWbInfoPreview`, `AwbGetTotalWbInfoPreview` | `AwbPreviewProcedure` |
| `801fcf9c` | `AwbAdjustDaylightGainMixRatioPreview` | 200 | Data: `pPrv`, `awbPreviewLV` | `GetMiddlePointNum` | `AwbFinalGainPreview` |
| `801fd064` | `AwbGetTotalWbGainPreview` | 940 | Data: `pPrv`, `awbPreviewLV`, `awbGreenTotal` +3 | `GetMiddlePointNum` | `AwbFinalGainPreview` |
| `801fd410` | `AwbFinalGainPreview` | 1032 | Data: `pAwb`, `awbLumHist`, `pPrv` +6 | `GetMiddlePointNum`, `AwbAdjustDaylightGainMixRatioPreview`, `AwbGetTotalWbGainPreview`, `GetPreviewGain1Frame`, `MultiLightSourceForPreview` | `AwbPreviewProcedure` |
| `801fd818` | `AwbColorGainLPF` | 368 | Data: `awbPreviewRGain1Frame`, `awbPreviewBGain1Frame`, `pawb_mn_prv` +9 | — | `AwbPreviewProcedure` |
| `801fd988` | `AwbColorGainCoeff` | 368 | Data: `index.3`, `staticColorTprCount.5`, `staticColorTprInfo.4` +3 | `AwbIsSceneMode`, `AwbGetSystemEffectValue`, `AwbGetPhotoStylerMode`, `AwbSetChromaChanged` | `AwbSaturationAdjust` |
| `801fdaf8` | `AwbPreviewProhibitionStatus` | 116 | Data: `firstTime.2` | `AwbGetPreviewLock`, `AwbPreviewProhibitionStatusFromOtherPart` | `AwbPreviewProcedure` |
| `801fdb6c` | `AwbPreviewShowDebugInfo` | 32 | Data: `bootcount.1` | — | `AwbPostProcedurePreview` |
| `801fdb8c` | `AwbSaturationAdjust` | 80 | Data: `index.0` | `AwbColorGainCoeff` | `AwbPreviewProcedure` |
| `801fdbdc` | `AwbPostProcedurePreview` | 8 | Short; only call is to `AwbPreviewShowDebugInfo` | `AwbPreviewShowDebugInfo` | `AwbPreviewProcedure` |
| `801fdbe4` | `BrownSceneDetectForPreview` | 1276 | Data: `rnd_table`, `awbLumHist`, `awbLumHistAvgG` +5 | `GetMiddlePointNum` | `AwbGetTotalWbInfoPreview` |
| `801fe0e0` | `GetPreviewGain1Frame` | 1020 | Data: `awbDegreeAvg`, `awbFluHThd`, `awbFluLThd` +10 | `GetMiddlePointNum` | `AwbFinalGainPreview` |
| `801fe4dc` | `MultiLightSourceForPreview` | 1060 | Data: `pAwb`, `awbCtprHistNum`, `awbCtprHistBgain` +13 | `GetMiddlePointNum` | `AwbFinalGainPreview` |
| `801ff7a0` | `TempIPC_NR_FilterON` | 8 | Short; only call is to `IPC_PreProc` | `IPC_PreProc` | `AeAdjustCapture`, `SeqforFlashTable`, `HCE_TestConstructor`, `CaptureImageContinuous`, `CaptureImage1ofAEB` +1 |
