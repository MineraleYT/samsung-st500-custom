# Scene, inseguimento e stabilizzazione digitale: funzioni, parte 1 di 1

[Inizio](../README.md) · [Scene, inseguimento e stabilizzazione digitale](README.md)

## Funzioni sparse

66 funzioni, da `801d19f4` a `808a1a8c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801d19f4` | `ADS_GetMacroDetectedWrap` | 28 | Breve; unica chiamata a `STW_AF_GetMacroDetect` | `STW_AF_GetMacroDetect` | `ADS_InitializeScene`, `ADS_DetectS1Main` |
| `801d1a10` | `ADS_GetMacroPortraitDetectedWrap` | 28 | Breve; unica chiamata a `STW_AF_GetMacroPortraitDetect` | `STW_AF_GetMacroPortraitDetect` | `ADS_SetMacroPortraitDebug`, `ADS_DetectMacroPortrait` |
| `801d1a2c` | `ADS_MacroFcsPos2DisWrap` | 8 | Breve; unica chiamata a `STW_AF_GetDistance` | `STW_AF_GetDistance` | — |
| `801d1a34` | `ADS_Caf_GetS1AFResultWrap` | 28 | Breve; unica chiamata a `STW_AF_GetS1AFResult` | `STW_AF_GetS1AFResult` | `ADS_DetectS1Main` |
| `801d1a50` | `ADS_Initialize` | 32 | Dati: `sADSCurrScene` | — | `ADS_StartSceneDetection`, `ADS_Tripod_StartPreview`, `ADS_Tripod_EndPreview` |
| `801d1a70` | `ADS_GetPreviewScene_GUI` | 8 | Breve; unica chiamata a `ADS_GetDetectedResult_UI` | `ADS_GetDetectedResult_UI` | `SmartAuto_SetScene_OnPreview` |
| `801d1a78` | `ADS_GetPreviewAddScene_GUI` | 8 | Breve; unica chiamata a `ADS_GetDetectedResult_UI` | `ADS_GetDetectedResult_UI` | `SmartAuto_SetScene_ForActionByMsg`, `SmartAuto_SetScene_ForTripodByMsg`, `SmartAuto_SetScene_ForAction`, `SmartAuto_SetScene_ForTripod` |
| `801d1a80` | `ADS_GetS1Scene_GUI` | 8 | Breve; unica chiamata a `ADS_GetDetectedResult_UI` | `ADS_GetDetectedResult_UI` | `ADS_GetDebuggingData`, `AeMakenoteReadWrite`, `HceCaptureYUVManipulation`, `CaptureImageSingle`, `SmartAuto_SetScene_OnSh1` |
| `801d1a88` | `ADS_GetS1AddScene_GUI` | 8 | Breve; unica chiamata a `ADS_GetDetectedResult_UI` | `ADS_GetDetectedResult_UI` | `ADS_GetDebuggingData`, `SmartAuto_SetScene_ForActionByMsg`, `SmartAuto_SetScene_ForTripodByMsg`, `SmartAuto_SetScene_ForAction`, `SmartAuto_SetScene_ForTripod` |
| `801d1a90` | `ADS_GetS2Scene_GUI` | 8 | Breve; unica chiamata a `ADS_GetDetectedResult_UI` | `ADS_GetDetectedResult_UI` | `AeReCalcTvSvByMotion`, `ADS_GetDebuggingData`, `AeMakenoteReadWrite`, `SmartAuto_SetScene_ForAction` |
| `801d1a98` | `ADS_GetPreviewScene_3A` | 8 | Breve; unica chiamata a `ADS_GetDetectedResult_3A` | `ADS_GetDetectedResult_3A` | `Af_GetSmartAutoSceneMode`, `AeGetADSSceneMode`, `ADS_GetDebuggingData` |
| `801d1aa0` | `ADS_GetPreviewAddScene_3A` | 8 | Breve; unica chiamata a `ADS_GetDetectedResult_3A` | `ADS_GetDetectedResult_3A` | `ADS_GetDebuggingData` |
| `801d1aa8` | `ADS_GetS1Scene_3A` | 8 | Breve; unica chiamata a `ADS_GetDetectedResult_3A` | `ADS_GetDetectedResult_3A` | `AeGetADSSceneMode`, `ADS_GetDebuggingData`, `AwbSetSmartMode_Satruation`, `Awb_GetInfoSV` |
| `8089f594` | `ADS_ACTION_SetTuneParams` | 64 | Dati: `iActionPreviewOnOff`, `iActionSumPercent`, `iActionBlurPixel` | `ADS_GetDetectTuningParam` | `ADS_ACTION_DetectPreview`, `ADS_DetectActionCapture` |
| `8089f5d4` | `ADS_ACTION_DetectPreview` | 1356 | Dati: `ActionWidth`, `ActionHeight`, `ADS_ActionBuff2` +10 | `memset`, `ADS_ACTION_SetTuneParams` | `ADS_Action_Preview_Detect` |
| `8089fb20` | `ADS_DetectActionCapture` | 1364 | Dati: `ActionWidth`, `ActionHeight`, `ADS_ActionBuff1` +11 | `memset`, `ADS_ACTION_SetTuneParams` | `ADS_DetectActionS2` |
| `808a0074` | `ADS_Action_S1_Press` | 16 | Dati: `ADS_Action_S1_Press_Flag` | — | `ADS_ActionTripod_S1_Press` |
| `808a0084` | `ADS_Action_S1_Release` | 12 | Azzera `ADS_Action_S1_Press_Flag` | — | `ADS_ActionTripod_S1_Release` |
| `808a0090` | `ADS_Action_Preview_Process` | 176 | Dati: `ADS_ActionBuff1`, `ADS_ActionBuff2`, `ADS_ActionBufferPage` +4 | `ADS_ScaleYUV` | `ADS_ActionTripod_Preview_Process` |
| `808a0140` | `ADS_Set_ActionResultUI` | 12 | Imposta `ADS_ActionResult_UI` | — | `ADS_Action_Preview_Detect`, `ADS_DetectActionS2` |
| `808a014c` | `ADS_Get_ActionResultUI` | 12 | Restituisce `ADS_ActionResult_UI` | — | `ADS_Action_Preview_Detect`, `ADS_DetectActionS2` |
| `808a0158` | `ADS_Action_Preview_Detect` | 196 | Dati: `ADS_Action_S1_Press_Flag`, `ADS_ActionBuff1`, `ADS_ActionBuff2` +2 | `ADS_Set_ActionResultUI`, `ADS_Get_ActionResultUI`, `ADS_SetCurrentScene`, `ADS_ACTION_DetectPreview` | `ADS_DetectPreviewMain` |
| `808a021c` | `ADS_DetectActionS2` | 168 | Dati: `ADS_ActionBuff1`, `ADS_ActionBuff2`, `ADS_ActionBuff1OK` +1 | `ADS_Set_ActionResultUI`, `ADS_Get_ActionResultUI`, `ADS_SetCurrentScene`, `ADS_DetectActionCapture` | `ADS_DetectS2Main` |
| `808a02c4` | `ADS_ActionTripod_S1_Press` | 40 |  | `ADS_GetPreviewNightState`, `ADS_Tripod_S1_Press`, `ADS_Action_S1_Press` | `SmartAuto_ActionTripodOnSh1Press` |
| `808a02ec` | `ADS_ActionTripod_S1_Release` | 28 |  | `ADS_Tripod_S1_Release`, `ADS_Action_S1_Release` | `SmartAuto_ActionTripodOnSh1Release` |
| `808a0308` | `ADS_ActionTripod_Preview_Process` | 60 |  | `ADS_GetPreviewNightState`, `ADS_Tripod_Preview_Process`, `ADS_Action_Preview_Process` | `SmartAuto_ActionTripod_ProcessOnPreview` |
| `808a0344` | `ADS_ActionTripod_S2_Process` | 40 |  | `ADS_GetNightState`, `ADS_DetectS2Main` | `SmartAuto_ActionTripod_ProcessOnSh2` |
| `808a036c` | `ADS_Get_ActionResult` | 12 | Restituisce `ADS_ActionResult` | — | `ADS_TextCondition` |
| `808a0378` | `ADS_Get_ActionResultTv` | 12 | Restituisce `iActionResultTv` | — | `AeHWGetADSActionResultTV` |
| `808a0384` | `ADS_Set_ActionPercentage` | 12 | Imposta `iActionSumPercent` | — | — |
| `808a0390` | `ADS_Set_ActionBlurPixel` | 12 | Imposta `iActionBlurPixel` | — | — |
| `808a039c` | `ADS_GetBlueSkyDetectResult` | 12 | Restituisce `gBSResult` | — | `ADS_DetectPreviewMain` |
| `808a03a8` | `ADS_GetBlueSkyDetectProb` | 12 | Restituisce `gBSResult+0x4` | — | `ADS_DetectPreviewMain` |
| `808a03b4` | `ADS_GetBlueSkyApplyResult` | 12 | Restituisce `gBSResult+0x8` | — | `ADS_DetectPreviewMain` |
| `808a03c0` | `ADS_GetBlueSkyDetectPatchAveY` | 12 | Restituisce `gBSResult+0xc` | — | `ADS_DetectPreviewMain` |
| `808a03cc` | `ADS_DecideBlueSky` | 40 | Dati: `gBSResult` | `ADS_SetCurrentScene` | `ADS_DetectPreviewMain` |
| `808a03f4` | `ADS_DetectBlueSky` | 1484 | Dati: `gBSDebug`, `gBSData`, `gBSResult` | `memset`, `ADS_GetDetectTuningParam`, `ADS_GetAePatchNum`, `ADS_GetAePatchY`, `ADS_SetPatchRGBxWBGain` +8 | `ADS_DetectPreviewMain` |
| `808a09c0` | `ADS_GetColorDetectResult` | 12 | Restituisce `sColorResult` | — | `ADS_DetectPreviewMain` |
| `808a09cc` | `ADS_GetColorDetectProb` | 12 | Restituisce `sColorResult+0x4` | — | `ADS_DetectPreviewMain` |
| `808a09d8` | `ADS_GetColorSaturation` | 12 | Restituisce `sColorResult+0x8` | — | `ADS_DetectPreviewMain` |
| `808a09e4` | `ADS_GetColorValidPatchNum` | 12 | Restituisce `sColorResult+0xc` | — | `ADS_DetectPreviewMain` |
| `808a09f0` | `ADS_GetColorIndex` | 12 | Restituisce `sColorResult+0x10` | — | `ADS_DetectPreviewMain` |
| `808a09fc` | `ADS_GetColorMagentaDetectResult` | 12 | Restituisce `sColorResult+0x14` | — | `ADS_DetectPreviewMain` |
| `808a0a08` | `ADS_GetColorMagentaPatchNum` | 12 | Restituisce `sColorResult+0x18` | — | `ADS_DetectPreviewMain` |
| `808a0a14` | `ADS_GetColorMagentaProb` | 12 | Restituisce `sColorResult+0x1c` | — | `ADS_DetectPreviewMain` |
| `808a0a20` | `ADS_GetColorMagentaSaturation` | 12 | Restituisce `sColorResult+0x20` | — | `ADS_DetectPreviewMain` |
| `808a0a2c` | `ADS_GetColorMask` | 72 | Dati: `sColorData`, `stwColorMask`, `odmColorMask` | — | `ADS_DetectColor` |
| `808a0a74` | `ADS_DetectColor` | 1284 | Testi: `!!!!Warning-----ADScene_Color Block Num : 0 !!!…`. Dati: `sColorResult`, `sColorData`, `sColorDebug` | `ADS_GetDetectTuningParam`, `ADS_GetAePatchNum`, `ADS_SetPatchRGBxWBGain`, `ADS_RGB2HSB_GetSaturation`, `ADS_GetColorMask` +5 | `ADS_DetectPreviewMain`, `ADS_DetectS1Main` |
| `808a0f78` | `ADS_GetCurrentSceneProb` | 156 | Dati: `sADSResult` | `Printf_B` | — |
| `808a1014` | `ADS_InitializeScene` | 208 | Testi: `ERROR!!-----------------------ADS_InitializeSce…`. Dati: `sADSCurrScene` | `Printf_B`, `ADS_GetMacroDetectedWrap` | `ADS_DetectPreviewMain`, `ADS_DetectS1Main`, `ADS_DetectS2Main` |
| `808a10e4` | `ADS_SetCurrentScene` | 108 | Testi: `ERROR!!-----------------------ADS_SetCurrentSce…`. Dati: `sADSCurrScene` | `Printf_B` | `ADS_Text_YUV`, `ADS_GetAeAutoScene`, `ADS_Action_Preview_Detect`, `ADS_DetectActionS2`, `ADS_DecideBlueSky` +10 |
| `808a1150` | `ADS_SetCurrentScene_Color` | 12 | Imposta `sADSResult+0x2c` | — | `ADS_DetectColor` |
| `808a115c` | `ADS_GetCurrentScene_Color` | 12 | Restituisce `sADSResult+0x2c` | — | `ADS_GetS1Scene_MColor_3A` |
| `808a1168` | `ADS_GetCurrentScene` | 172 | Testi: `ERROR!!-----------------------ADS_GetCurrentSce…`. Dati: `sADSCurrScene` | `Printf_B` | `IS_CurrSceneBLPortrait`, `ADS_Text_YUV`, `ADS_GetAeAutoScene`, `ADS_GetNightState`, `ADS_GetPreviewNightState` +6 |
| `808a1214` | `ADS_GetDetectedResult_UI` | 172 | Testi: `ERROR!!-----------------------ADS_GetDetectedRe…`. Dati: `sADSResult` | `Printf_B` | `ADS_GetPreviewScene_GUI`, `ADS_GetPreviewAddScene_GUI`, `ADS_GetS1Scene_GUI`, `ADS_GetS1AddScene_GUI`, `ADS_GetS2Scene_GUI` |
| `808a12c0` | `ADS_GetDetectedResult_3A` | 172 | Testi: `ERROR!!-----------------------ADS_GetDetectedRe…`. Dati: `sADSResult` | `Printf_B` | `ADS_GetPreviewScene_3A`, `ADS_GetPreviewAddScene_3A`, `ADS_GetS1Scene_3A`, `ADS_GetS1AddScene_3A`, `ADS_GetS2Scene_3A` |
| `808a136c` | `ADS_GetLastResult` | 12 | Restituisce `sADSResult+0x28` | — | `ADS_GetConverged` |
| `808a1378` | `ADS_GetConverged` | 112 | Dati: `cnt` | `ADS_GetCurrentScene`, `ADS_GetLastResult` | — |
| `808a13e8` | `ADS_DecideUI` | 216 | Testi: `ERROR!!-----------------------ADS_DecideUI`. Dati: `sADSResult` | `Printf_B`, `ADS_GetCurrentScene` | `ADS_DetectPreviewMain`, `ADS_DetectS1Main`, `ADS_DetectS2Main` |
| `808a14c0` | `ADS_Decide3A` | 220 | Testi: `ERROR!!-----------------------ADS_Decide3A`. Dati: `sADSResult` | `Printf_B`, `ADS_GetCurrentScene` | `ADS_DetectPreviewMain`, `ADS_DetectS1Main`, `ADS_DetectS2Main` |
| `808a159c` | `ADS_DetectPreviewMain` | 752 | Dati: `sADSResult`, `ADS_Text_Height`, `ADS_Text_Width` +2 | `ADS_InitializeScene`, `ADS_GetAeAutoScene`, `ADS_GetCurrentScene`, `ADS_DecideUI`, `ADS_Decide3A` +34 | `SmartAuto_SceneDetectOnPreview` |
| `808a188c` | `ADS_DetectS1Main` | 384 | Dati: `ADS_Text_Width`, `TextBuffer`, `Text_pre_s1` | `ADS_InitializeScene`, `ADS_GetCurrentScene`, `ADS_Caf_GetS1AFResultWrap`, `ADS_DecideUI`, `ADS_Decide3A` +7 | `SmartAuto_SceneDetectOnSh1` |
| `808a1a0c` | `ADS_DetectS2Main` | 48 |  | `ADS_InitializeScene`, `ADS_DetectActionS2`, `ADS_DecideUI`, `ADS_Decide3A` | `ADS_ActionTripod_S2_Process` |
| `808a1a3c` | `ADS_SearchMaxValue` | 40 |  | — | `ADS_DetectColor` |
| `808a1a64` | `ADS_SearchMinValue` | 40 |  | — | — |
| `808a1a8c` | `ADS_GetMiddlePoint` | 276 |  | — | `ADS_DetectBlueSky`, `ADS_DetectLandscape`, `ADS_DetectSunset`, `ADS_DetectWhite` |

## Riconoscimento scena (ADScene)

120 funzioni, da `801d1ab0` a `808a629c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801d1ab0` | `ADS_GetS1AddScene_3A` | 8 | Breve; unica chiamata a `ADS_GetDetectedResult_3A` | `ADS_GetDetectedResult_3A` | `ADS_GetDebuggingData` |
| `801d1ab8` | `ADS_GetS2Scene_3A` | 8 | Breve; unica chiamata a `ADS_GetDetectedResult_3A` | `ADS_GetDetectedResult_3A` | `ADS_GetDebuggingData` |
| `801d1ac0` | `ADS_GetSceneProb` | 48 | Dati: `sADSResult` | — | — |
| `801d1af0` | `ADS_GetSceneInfo_3A` | 84 | Dati: `sADSResult` | — | `AwbSetSmartMode_Satruation` |
| `801d1b44` | `ADS_GetS1Scene_MColor_3A` | 8 | Breve; unica chiamata a `ADS_GetCurrentScene_Color` | `ADS_GetCurrentScene_Color` | — |
| `801d1b4c` | `ADS_GetMColorInfo` | 80 | Dati: `sColorResult` | — | — |
| `801d1b9c` | `ADS_AE_Scene_Get_CurrentApex` | 32 | Breve; unica chiamata a `STW_AE_Scene_Get_CurrentApex` | `STW_AE_Scene_Get_CurrentApex` | `ADS_TextCondition` |
| `801d1bbc` | `ADS_TextCheckMemory` | 12 | Restituisce `gIsInitForSmartAuto` | — | `ADS_TextCondition` |
| `801d1bc8` | `ADS_Text_YUV` | 128 | Dati: `ADS_Text_Width`, `ADS_Text_Height`, `tempTextbuffer` | `ADS_GetCurrentScene`, `ADS_SetCurrentScene`, `DirectScaleYUV` | `HceViewYUVManipulation` |
| `801d1dc0` | `ADS_EndSceneDetection` | 28 |  | `ADS_Tripod_EndPreview`, `ADS_SetYDeletebuffer` | `SmartAuto_Uninit` |
| `801d1ddc` | `ADS_SetY` | 96 | Dati: `ADS_Text_Height`, `ADS_Text_Width`, `tempTextbuffer` +3 | — | `ADS_DetectText`, `ADS_S1DetectText` |
| `801d1e3c` | `ADS_GetTextMode_Probability` | 12 | Breve; unica chiamata a `ADS_Probability`. Dati: `Get_Probability` | `ADS_Probability` | `ADS_DetectPreviewMain` |
| `801d1e48` | `ADS_ScaleYUV` | 8 | Breve; unica chiamata a `DirectScaleYUV` | `DirectScaleYUV` | `ADS_Action_Preview_Process`, `ADS_Tripod_Preview_Process` |
| `801d1e50` | `ADS_GetDetectTuningParam` | 488 |  | — | `ADS_ACTION_SetTuneParams`, `ADS_DetectBlueSky`, `ADS_DetectColor`, `ADS_DetectLandscape`, `ADS_DetectMacroPortrait` +5 |
| `801d2038` | `ADS_GetDebuggingData` | 884 | Dati: `sColorDebug`, `sLandscapeDebug`, `gWhiteDebug` +4 | `ADS_GetS1Scene_GUI`, `ADS_GetS1AddScene_GUI`, `ADS_GetS2Scene_GUI`, `ADS_GetPreviewScene_3A`, `ADS_GetPreviewAddScene_3A` +3 | `AeS1P2`, `ADSMakerNoteReadWrite` |
| `801d23ac` | `ADS_GetAeAutoScene` | 200 | Chiama tramite puntatore | `STW_AE_Get_AutoSceneAe`, `ADS_GetCurrentScene`, `ADS_SetCurrentScene` | `ADS_DetectPreviewMain` |
| `801d2474` | `ADS_GetNightState` | 64 |  | `ADS_GetCurrentScene` | `ADS_ActionTripod_S2_Process` |
| `801d24b4` | `ADS_GetPreviewNightState` | 64 |  | `ADS_GetCurrentScene` | `AF_check_SCEAN_NIGHT`, `Af_Get_SysInfo`, `Af_Preparation`, `ADS_ActionTripod_S1_Press`, `ADS_ActionTripod_Preview_Process` |
| `801d24f4` | `ADS_GetAePatchY` | 8 | Breve; unica chiamata a `STW_AE_Scene_Get_PatchY_Address` | `STW_AE_Scene_Get_PatchY_Address` | `ADS_DetectBlueSky`, `ADS_SetGreyHistogram`, `ADS_SetHistogram`, `ADS_DetectSunset` |
| `801d24fc` | `ADS_GetAePatchR` | 8 | Breve; unica chiamata a `STW_AE_Scene_Get_PatchR_Address` | `STW_AE_Scene_Get_PatchR_Address` | `ADS_SetPatchRGBxWBGain` |
| `801d2504` | `ADS_GetAePatchG` | 8 | Breve; unica chiamata a `STW_AE_Scene_Get_PatchG_Address` | `STW_AE_Scene_Get_PatchG_Address` | `ADS_SetPatchRGBxWBGain` |
| `801d250c` | `ADS_GetAePatchB` | 8 | Breve; unica chiamata a `STW_AE_Scene_Get_PatchB_Address` | `STW_AE_Scene_Get_PatchB_Address` | `ADS_SetPatchRGBxWBGain` |
| `801d2514` | `ADS_GetAePatchWBGain` | 60 |  | `STW_AE_Scene_Get_WBRgain`, `STW_AE_Scene_Get_WBBgain` | — |
| `801d2550` | `ADS_GetAeCurLvalue` | 60 |  | `STW_AE_Scene_Get_CurrentApex` | `ADS_GetLValue`, `ADS_DetectBlueSky`, `ADS_DetectSunset`, `ADS_DetectWhite` |
| `801d258c` | `ADS_GetLValue` | 48 | Breve; unica chiamata a `ADS_GetAeCurLvalue` | `ADS_GetAeCurLvalue` | `ADS_DetectLandscape`, `ADS_TextCondition` |
| `801d25bc` | `ADS_GetLogConv` | 8 | Breve; unica chiamata a `STW_AE_Get_LogConv` | `STW_AE_Get_LogConv` | `ADS_DetectBlueSky`, `ADS_SetGreyHistogram`, `ADS_SetHistogram`, `ADS_DetectSunset` |
| `801d25c4` | `ADS_GetAeAutoSceneMask` | 8 | Breve; unica chiamata a `STW_AE_Get_AeCalcMask` | `STW_AE_Get_AeCalcMask` | `ADS_DetectBlueSky`, `ADS_SetGreyHistogram`, `ADS_DetectSunset`, `ADS_DetectWhite` |
| `801d25cc` | `ADS_GetAeTargetY` | 28 | Breve; unica chiamata a `STW_AE_Scene_Get_TargetLevel` | `STW_AE_Scene_Get_TargetLevel` | `ADS_DetectBlueSky`, `ADS_DetectWhite` |
| `801d25e8` | `ADS_GetAwbSumValidR_Preview` | 8 | Breve; unica chiamata a `STW_AE_Scene_Get_AwbSumValid_R` | `STW_AE_Scene_Get_AwbSumValid_R` | `ADS_GetWBGain` |
| `801d25f0` | `ADS_GetAwbSumValidG_Preview` | 8 | Breve; unica chiamata a `STW_AE_Scene_Get_AwbSumValid_G` | `STW_AE_Scene_Get_AwbSumValid_G` | `ADS_GetWBGain` |
| `801d25f8` | `ADS_GetAwbSumValidB_Preview` | 8 | Breve; unica chiamata a `STW_AE_Scene_Get_AwbSumValid_B` | `STW_AE_Scene_Get_AwbSumValid_B` | `ADS_GetWBGain` |
| `801d2600` | `ADS_GetAwbValidCount_Preview` | 8 | Breve; unica chiamata a `STW_AE_Scene_Get_AwbSumValid_Count` | `STW_AE_Scene_Get_AwbSumValid_Count` | `ADS_GetWBGain` |
| `801d2608` | `ADS_GetWBGain` | 204 |  | `ADS_GetAwbSumValidR_Preview`, `ADS_GetAwbSumValidG_Preview`, `ADS_GetAwbSumValidB_Preview`, `ADS_GetAwbValidCount_Preview` | `ADS_GetWBGainLPF` |
| `801d26d4` | `ADS_GetAePatchNum` | 28 | Breve; unica chiamata a `STW_AE_Get_PatchNum` | `STW_AE_Get_PatchNum` | `ADS_DetectBlueSky`, `ADS_DetectColor`, `ADS_DetectLandscape`, `ADS_DetectNaturalGreen`, `ADS_DetectSunset` +1 |
| `801d26f0` | `AStarWriteMakerNote` | 100 | Dati: `AStarMakerNoteBaseBuffer`, `awbGbBuffer` | — | — |
| `801d2754` | `GetAwb01MakerNoteBuffer` | 12 | Dati: `AStarMakerNoteBaseBuffer` | — | `Write_MakerNote` |
| `801d2760` | `GetAwb02MakerNoteBuffer` | 12 | Dati: `AStarMakerNoteBaseBuffer` | — | `Write_MakerNote` |
| `801d276c` | `GetAeMakerNoteBuffer` | 12 | Dati: `AStarMakerNoteBaseBuffer` | — | `Write_MakerNote` |
| `801d2778` | `GetAfMakerNoteBuffer` | 12 | Dati: `AStarMakerNoteBaseBuffer` | — | `Af_Dbg_DataSet_SafFinal`, `Write_MakerNote` |
| `801d2784` | `GetIPCMakerNoteBuffer` | 12 | Dati: `AStarMakerNoteBaseBuffer` | — | `IPC_SaveDebugInfo`, `Write_MakerNote` |
| `801d2790` | `GetAsdMakerNoteBuffer` | 12 | Dati: `AStarMakerNoteBaseBuffer` | — | `Write_MakerNote` |
| `801d279c` | `GetAwb01MakerNoteCount` | 8 | Restituisce sempre 2200 | — | `Write_MakerNote` |
| `801d27a4` | `GetAwb02MakerNoteCount` | 8 | Restituisce sempre 2200 | — | `Write_MakerNote` |
| `801d27ac` | `GetAeMakerNoteCount` | 8 | Restituisce sempre 7000 | — | `Write_MakerNote` |
| `801d27b4` | `GetAfMakerNoteCount` | 8 | Restituisce sempre 4000 | — | `Write_MakerNote` |
| `801d27bc` | `GetIPCMakerNoteCount` | 8 | Restituisce sempre 512 | — | `Write_MakerNote` |
| `801d27c4` | `GetAsdMakerNoteCount` | 8 | Restituisce sempre 200 | — | `Write_MakerNote` |
| `801d27cc` | `AEMakerNoteSerialize` | 188 | Dati: `aeSerialMode` | `memcpy` | `AeInitMakerNoteBuffer`, `AeMakenoteReadWrite` |
| `801d2888` | `AeInitMakerNoteBuffer` | 200 | Dati: `aeSerialMode`, `AStarMakerNoteBaseBuffer`, `pbyMakerMakerNoteAeBuffer` | `strstr`, `strlen`, `memset`, `AEMakerNoteSerialize` | `AeMakenoteReadWrite` |
| `801d2950` | `AeMakenoteReadWrite` | 232 | Dati: `aeSerialMode`, `strAeMakerNoteIndex`, `AeParamArray` +6 | `AeInitMakerNoteBuffer`, `AEMakerNoteSerialize`, `AeGetOutInfoAE_OUTINFO_FLON`, `AeGetFlashDebugInfo`, `ADS_GetS1Scene_GUI` +1 | `AEMakerNoteWrite`, `AEMakerNoteRead` |
| `801d2a38` | `AEMakerNoteWrite` | 8 | Breve; unica chiamata a `AeMakenoteReadWrite` | `AeMakenoteReadWrite` | `AeDramManipulationCapture` |
| `801d2a40` | `AEMakerNoteRead` | 8 | Breve; unica chiamata a `AeMakenoteReadWrite` | `AeMakenoteReadWrite` | — |
| `801d2a48` | `ADSMakerNoteSerialize` | 188 | Dati: `adsSerialMode` | `memcpy` | `ADSInitMakerNoteBuffer`, `ADSMakerNoteReadWrite` |
| `801d2b04` | `ADSInitMakerNoteBuffer` | 200 | Dati: `adsSerialMode`, `AStarMakerNoteBaseBuffer`, `pbyMakerMakerNoteADSBuffer` | `strstr`, `strlen`, `memset`, `ADSMakerNoteSerialize` | `ADSMakerNoteReadWrite` |
| `801d2bcc` | `ADSMakerNoteReadWrite` | 112 | Dati: `adsSerialMode`, `strADSMakerNoteIndex`, `sADSDebugInfo` +1 | `ADSInitMakerNoteBuffer`, `ADS_GetDebuggingData`, `ADSMakerNoteSerialize` | `ADSMakerNoteWrite`, `ADSMakerNoteRead` |
| `801d2c3c` | `ADSMakerNoteWrite` | 8 | Breve; unica chiamata a `ADSMakerNoteReadWrite` | `ADSMakerNoteReadWrite` | `AeDramManipulationCapture` |
| `801d2c44` | `ADSMakerNoteRead` | 8 | Breve; unica chiamata a `ADSMakerNoteReadWrite` | `ADSMakerNoteReadWrite` | — |
| `808a1ba0` | `ADS_SetGreyHistogram` | 260 |  | `ADS_GetAePatchY`, `ADS_GetLogConv`, `ADS_GetAeAutoSceneMask` | `ADS_DetectWhite` |
| `808a1ca4` | `ADS_SetHistogram` | 196 |  | `ADS_GetAePatchY`, `ADS_GetLogConv` | — |
| `808a1d68` | `ADS_GetWBGainLPF` | 296 | Dati: `previous_RGain.3`, `previous_BGain.4`, `index.0` +2 | `ADS_GetWBGain` | `ADS_SetPatchRGBxWBGain` |
| `808a1e90` | `ADS_SetPatchRGBxWBGain` | 304 |  | `ADS_GetAePatchR`, `ADS_GetAePatchG`, `ADS_GetAePatchB`, `ADS_GetWBGainLPF` | `ADS_DetectBlueSky`, `ADS_DetectColor`, `ADS_DetectNaturalGreen`, `ADS_DetectSunset`, `ADS_DetectWhite` |
| `808a1fc0` | `ADS_RGB2HSB` | 328 | Dati: `PtpCheckFileMatch` | — | — |
| `808a2108` | `ADS_RGB2HSB_GetHue` | 252 |  | — | `ADS_DetectBlueSky`, `ADS_DetectColor`, `ADS_DetectNaturalGreen`, `ADS_DetectSunset` |
| `808a2204` | `ADS_RGB2HSB_GetSaturation` | 116 |  | — | `ADS_DetectBlueSky`, `ADS_DetectColor`, `ADS_DetectSunset`, `ADS_DetectWhite` |
| `808a2278` | `ADS_RGB2HSB_GetBrightness` | 144 | Dati: `PtpCheckFileMatch` | — | `ADS_DetectBlueSky`, `ADS_DetectSunset` |
| `808a2308` | `ADS_DetectLandscape` | 268 | Dati: `sLandscapeData`, `sLandscapeDebug` | `ADS_GetDetectTuningParam`, `ADS_GetAePatchNum`, `ADS_GetLValue`, `ADS_GetMiddlePoint`, `ADS_SetCurrentScene` | `ADS_DetectPreviewMain` |
| `808a2414` | `ADS_InitMacroPortraitDebug` | 24 | Dati: `_gMacroPortraitDebug` | — | `ADS_DetectMacroPortrait` |
| `808a242c` | `ADS_SetMacroPortraitDebug` | 68 | Dati: `_gMacroPortraitDetect`, `_gMacroPortraitDebug`, `_gCurFDSize` | `ADS_GetMacroPortraitDetectedWrap` | `ADS_DetectMacroPortrait` |
| `808a2470` | `ADS_DetectMacroPortrait` | 164 | Dati: `_gCurFDSize`, `_gMacroPortraitDetect` | `STW_AE_Scene_Get_FaceInfo`, `ADS_GetDetectTuningParam`, `ADS_InitMacroPortraitDebug`, `ADS_GetMacroPortraitDetectedWrap`, `ADS_SetMacroPortraitDebug` +1 | `ADS_DetectPreviewMain`, `ADS_DetectS1Main` |
| `808a2514` | `ADS_GetMacroPortraitInfo` | 12 | Restituisce `_gMacroPortraitDetect` | — | `ADS_DetectS1Main` |
| `808a2520` | `ADS_SetNaturalGreenScene` | 28 |  | `ADS_SetCurrentScene` | `ADS_DetectNaturalGreen` |
| `808a253c` | `ADS_GetNaturalGreenDetectResult` | 12 | Restituisce `sNaturalGreenResult` | — | — |
| `808a2548` | `ADS_GetNaturalGreenProb` | 12 | Restituisce `sNaturalGreenResult+0x4` | — | `ADS_DetectPreviewMain` |
| `808a2554` | `ADS_DetectNaturalGreen` | 868 | Testi: `Error-------ADS_EstimateGreenProb() - Patch Cnt…`. Dati: `sNaturalGreenData`, `PtpCheckFileMatch`, `sNaturalGreenResult` | `ADS_GetDetectTuningParam`, `ADS_GetAePatchNum`, `ADS_SetPatchRGBxWBGain`, `ADS_SetNaturalGreenScene`, `ADS_RGB2HSB_GetHue` +1 | `ADS_DetectPreviewMain` |
| `808a28b8` | `ADS_GetSunsetDetectResult` | 12 | Restituisce `gSunsetResult` | — | `ADS_DetectPreviewMain` |
| `808a28c4` | `ADS_GetSunsetDetectProb` | 12 | Restituisce `gSunsetResult+0x4` | — | `ADS_DetectPreviewMain` |
| `808a28d0` | `ADS_GetSunsetApplyResult` | 12 | Restituisce `gSunsetResult+0x8` | — | `ADS_DetectPreviewMain` |
| `808a28dc` | `ADS_GetSunsetDetectPatchAveY` | 12 | Restituisce `gSunsetResult+0xc` | — | `ADS_DetectPreviewMain` |
| `808a28e8` | `ADS_DecideSunset` | 40 | Dati: `gSunsetResult` | `ADS_SetCurrentScene` | `ADS_DetectPreviewMain` |
| `808a2910` | `ADS_DetectSunset` | 1824 | Dati: `gSunsetData`, `gSunsetDebug`, `gSunsetResult` | `ADS_GetDetectTuningParam`, `ADS_GetAePatchNum`, `ADS_GetAeCurLvalue`, `ADS_GetAePatchY`, `ADS_SetPatchRGBxWBGain` +9 | `ADS_DetectPreviewMain` |
| `808a3030` | `Binarize_Gray_Edge_map` | 588 | Dati: `Text_pre_s1` | — | `ADS_DetectText`, `ADS_S1DetectText` |
| `808a327c` | `Gray_Histogram` | 108 |  | — | `ADS_DetectText`, `ADS_S1DetectText` |
| `808a32e8` | `Histogram_Normalize` | 316 |  | `__floatsisf`, `__subsf3`, `__mulsf3`, `__divsf3`, `__fixsfsi` | `ADS_DetectText`, `ADS_S1DetectText` |
| `808a3424` | `ADS_SetTextScene` | 64 |  | `ADS_SetCurrentScene` | `ADS_DetectText`, `ADS_S1DetectText`, `ADS_TextCondition` |
| `808a3464` | `ADS_DetectText` | 1416 | Dati: `text_part_vd`, `pro`, `block_num_y` +7 | `ADS_SetY`, `ADS_SetTextScene`, `DirectPoolAllocEx`, `Binarize_Gray_Edge_map`, `__floatsisf` +7 | `ADS_DetectPreviewMain` |
| `808a39ec` | `ADS_S1DetectText` | 1348 | Dati: `sTextTuneParam`, `pro`, `Get_Probability` +1 | `ADS_SetY`, `DirectPoolAllocEx`, `Binarize_Gray_Edge_map`, `__floatsisf`, `__mulsf3` +7 | `ADS_DetectS1Main` |
| `808a3f30` | `ADS_Probability` | 16 | Dati: `Get_Pro` | — | `ADS_GetTextMode_Probability` |
| `808a3f40` | `ADS_SetTextTuneParams` | 92 | Dati: `sTextTuneParam` | `ADS_GetDetectTuningParam` | `ADS_TextCondition` |
| `808a3f9c` | `ADS_TextCondition` | 152 | Dati: `sTextTuneParam`, `pro` | `ADS_GetLValue`, `ADS_AE_Scene_Get_CurrentApex`, `ADS_Get_ActionResult`, `ADS_SetTextTuneParams`, `ADS_TextCheckMemory` +1 | `ADS_DetectPreviewMain`, `ADS_DetectS1Main` |
| `808a4034` | `ADS_TEXT_YUVSAVE` | 152 | Testi: `i:\ADS_TEXT%d_%d.raw` | `ConfigGet`, `sprintf`, `DirectFsFileOpen`, `DirectFsFileClose`, `DirectFsFileWrite` | — |
| `808a40cc` | `MA_ABS` | 48 |  | — | `BlockAnalyzer`, `BlockAnalyzerCenter`, `ADS_TRIPOD_BlockSSD` |
| `808a40fc` | `CropBlockImg` | 112 |  | — | — |
| `808a416c` | `ADS_TRPOD_SetTuneParams` | 52 | Dati: `CountTHR`, `PercentTHR` | `ADS_GetDetectTuningParam` | `ADS_Tripod_StartPreview` |
| `808a41a0` | `BlockAnalyzer` | 508 | Dati: `ImageWidth`, `WindowNum`, `SampledBlockWidth` +3 | `MA_ABS` | `ADS_TripodDetect2` |
| `808a439c` | `BlockAnalyzerCenter` | 488 | Dati: `BlockHeight`, `BlockWidth`, `ImageWidth` | `MA_ABS` | — |
| `808a4584` | `ADS_TRIPOD_BlockSSD` | 248 | Dati: `BlockWidth`, `BlockHeight`, `TripodWidth` | `MA_ABS` | `ADS_TripodDetect2` |
| `808a467c` | `ADS_TripodDetect2` | 1660 | Dati: `Tripod_bufferSch`, `ImageWidth`, `ADS_TripodBuff1` +12 | `BlockAnalyzer`, `ADS_TRIPOD_BlockSSD` | `ADS_Tripod_Preview_Detect` |
| `808a4cf8` | `ADS_Tripod_Set_NumOfVD` | 12 | Imposta `ADS_Tripod_NumOfVD` | — | `ADS_DetectPreviewMain` |
| `808a4d04` | `ADS_Tripod_S1_Press` | 40 | Dati: `ADS_Tripod_S1_Press_Flag`, `ADS_TripodBuff1OK`, `ADS_TripodBuff2OK` +1 | — | `ADS_ActionTripod_S1_Press` |
| `808a4d2c` | `ADS_Tripod_S1_Release` | 52 | Dati: `ADS_Tripod_S1_Press_Flag`, `ADS_TripodBuff1OK`, `ADS_TripodBuff2OK` +3 | — | `ADS_ActionTripod_S1_Release` |
| `808a4f2c` | `ADS_Tripod_Preview_Process` | 272 | Dati: `ADS_Tripod_S1_Press_Flag`, `Tripod_bufferSch`, `ADS_TripodBuff1` +7 | `ADS_ScaleYUV` | `ADS_ActionTripod_Preview_Process` |
| `808a503c` | `ADS_Tripod_Preview_Detect` | 236 | Dati: `ADS_Tripod_S1_Press_Flag`, `ADS_TripodBuff1`, `ADS_TripodBuff2` +6 | `ADS_SetCurrentScene`, `ADS_TripodDetect2` | `ADS_DetectPreviewMain` |
| `808a5128` | `ADS_Get_TripodResult` | 12 | Restituisce `ADS_SYS_TripodResultUI` | — | `AeCalcCaptureAutoScene` |
| `808a5134` | `ADS_Set_3A_TripodResult` | 48 | Dati: `ADS_TripodResultUI`, `ADS_SYS_TripodResultUI` | `ADS_SetCurrentScene` | `AeADS_Set_3A_TripodResult` |
| `808a5164` | `ADS_GetWhiteResult_Prob` | 12 | Restituisce `gWhiteResult` | — | — |
| `808a5170` | `ADS_GetWhiteResult_AdjDEv` | 12 | Restituisce `gWhiteResult+0x4` | — | `STW_AE_Scene_Get_WhiteEVShift` |
| `808a517c` | `ADS_GetWhiteResult_DetectResult` | 12 | Restituisce `gWhiteResult+0x8` | — | — |
| `808a5188` | `ADS_GetLog2dataByDEv` | 48 |  | — | `ADS_DetectWhite` |
| `808a51b8` | `ADS_DecideWhite` | 72 | Dati: `gWhiteResult` | `ADS_GetCurrentScene`, `ADS_SetCurrentScene` | `ADS_DetectPreviewMain` |
| `808a5200` | `ADS_DetectWhite` | 2176 | Dati: `gWhiteDebug`, `gWhiteData`, `loop_cnt.0` +3 | `ADS_GetDetectTuningParam`, `ADS_GetAePatchNum`, `ADS_SetPatchRGBxWBGain`, `ADS_GetAeAutoSceneMask`, `ADS_GetMiddlePoint` +5 | `STW_AE_Scene_Get_WhiteEVShift` |
| `808a5a80` | `OBJ_YUYV` | 28 |  | — | `OBJ_DrawRectangle`, `OBJ_DrawRectangleTracking`, `OBJ_DrawRectangleforAF` |
| `808a5a9c` | `OBJ_Set_BoxColor` | 12 | Imposta `OBJT_BOX_COLOR` | — | `Object_Tracking_LK_Cop`, `AD_OBJTracking` |
| `808a5aa8` | `OBJ_Get_BoxColor` | 12 | Restituisce `OBJT_BOX_COLOR` | — | — |
| `808a5ab4` | `OBJ_Draw_BoxColor` | 28 | Dati: `OBJT_NowTracking_Box`, `OBJT_CanNotCatch_Box`, `OBJT_ReadyTracking` | — | — |
| `808a5ad0` | `OBJ_DrawLineH` | 100 |  | — | `OBJ_DrawRectangle`, `OBJ_DrawRectangleTracking`, `OBJ_DrawRectangleforAF` |
| `808a5b34` | `OBJ_DrawLineV` | 64 |  | — | `OBJ_DrawRectangle`, `OBJ_DrawRectangleTracking`, `OBJ_DrawRectangleforAF` |
| `808a5b74` | `OBJ_DrawRectangle` | 544 | Dati: `PreviewWidth`, `PreviewHeight`, `resultBlkWidth` +1 | `OBJ_YUYV`, `OBJ_DrawLineH`, `OBJ_DrawLineV` | `Object_Tracking_LK_Cop`, `AD_OBJTracking` |
| `808a5d94` | `OBJ_DrawRectangleTracking` | 832 | Dati: `PreviewWidth`, `resultBlkHeight`, `resultBlkWidth` +1 | `OBJ_YUYV`, `OBJ_DrawLineH`, `OBJ_DrawLineV` | `Object_Tracking_LK_Cop` |
| `808a60d4` | `OBJ_DrawRectangleforAF` | 456 | Dati: `PreviewWidth`, `_1P_ImgWidth`, `PreviewHeight` +1 | `OBJ_YUYV`, `OBJ_DrawLineH`, `OBJ_DrawLineV` | — |
| `808a629c` | `CropImageData` | 132 |  | — | `BlockImageCalc_TOP_Cop`, `BlockImageCalc_Top`, `Object_Tracking_LK_Cop` |

## Hce/3A/ADScene/ADScene\_Open\_Interface.c

3 funzioni, da `801d1c48` a `801d1d34`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801d1c48` | `ADS_SetYbuffer` | 200 | Dati: `tempTextbuffer`, `BinaryEdgeMap` | `DirectPoolAllocEx` | `ADS_StartSceneDetection` |
| `801d1d10` | `ADS_StartSceneDetection` | 36 |  | `ADS_Initialize`, `ADS_Tripod_StartPreview`, `ADS_SetYbuffer` | `SmartAuto_Init` |
| `801d1d34` | `ADS_SetYDeletebuffer` | 140 | Dati: `tempTextbuffer`, `BinaryEdgeMap` | `DirectPoolFreeEx` | `ADS_EndSceneDetection` |

## Hce/ExModule/DIS/STW\_DIS.c

2 funzioni, da `8071b5d4` a `8071b700`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8071b5d4` | `AD_SWDIS_Main` | 300 | Dati: `GrDiffLUT_alpha1`, `DIS_ImageWidth`, `AE_Tvalue` | `Set_DIS_parameter`, `DirectPoolAllocEx`, `HandShakeReduction_LowISO`, `DirectPoolFreeEx`, `HandShakeReduction_HighISO` | `AD_SWDIS_MainFunc` |
| `8071b700` | `AD_SWDIS_Main_Cop` | 540 | Dati: `GrDiffLUT_alpha1`, `DIS_ImageWidth`, `DIS_ImageHeight` +2 | `Set_DIS_parameter`, `DirectPoolAllocEx`, `RunThreadOnCopNB`, `HandShakeReduction_HighISO_Cop`, `READ_HW_VER_C10` +3 | — |

## Stabilizzazione digitale e inseguimento

34 funzioni, da `8071b91c` a `8071c004`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8071b91c` | `AD_SWDIS_MainFunc` | 8 | Breve; unica chiamata a `AD_SWDIS_Main` | `AD_SWDIS_Main` | `MakeASRImage` |
| `8071b924` | `OBJTracking_UseCoprocessor` | 8 | Breve; unica chiamata a `AD_OBJTracking_SetCoprocessor` | `AD_OBJTracking_SetCoprocessor` | `OBJTracking_Create` |
| `8071b92c` | `OBJTracking_GetStatus` | 12 | Restituisce `OBJTracking_Running` | — | `Af_Get_SysInfo`, `HceViewYUVManipulation`, `OBJTracking_SetCoordination`, `DirectionButtonPressedForCaptureMode`, `FuncButtonPressedForCaptureMode` +10 |
| `8071b938` | `OBJTracking_SetStatus` | 64 | Testi: `%s :: %d`, `OBJTracking_SetStatus`. Dati: `OBJTracking_Running` | `Printf_B` | `OBJTracking_Destroy`, `OBJTracking_Create`, `OBJTracking_SetCoordination`, `DirectionButtonPressedForCaptureMode`, `FuncButtonPressedForCaptureMode` +1 |
| `8071b978` | `OBJTracking_SetCenterAF` | 12 | Imposta `OBJTracking_CenterAF` | — | `OBJTracking_Destroy`, `Sh1ButtonReleasedForCaptureMode`, `Sh2ButtonPressedForCaptureMode`, `Capture_Shutter2` |
| `8071b984` | `OBJTracking_GetCenterAF` | 12 | Restituisce `OBJTracking_CenterAF` | — | — |
| `8071b990` | `OBJTracking_Process` | 8 | Breve; unica chiamata a `AD_OBJTracking` | `AD_OBJTracking` | `HceViewYUVManipulation` |
| `8071b998` | `OBJTracking_Track_Start_OnSh1` | 8 | Breve; unica chiamata a `AD_OBJTracking_S1_Process` | `AD_OBJTracking_S1_Process` | — |
| `8071b9a0` | `OBJTracking_Track_Start_Touch` | 8 | Breve; unica chiamata a `AD_OBJTracking_TouchS1_Process` | `AD_OBJTracking_TouchS1_Process` | `OBJTracking_SetCoordination` |
| `8071b9a8` | `OBJTracking_Track_Do_OnSh1` | 8 | Breve; unica chiamata a `AD_OBJTracking_S1_DrawAFWIND` | `AD_OBJTracking_S1_DrawAFWIND` | `Capture_Shutter1_APart` |
| `8071b9b0` | `OBJTracking_Track_Stop_OnSh1` | 8 | Breve; unica chiamata a `AD_OBJTracking_S1_Release` | `AD_OBJTracking_S1_Release` | `Capture_Shutter2` |
| `8071b9b8` | `OBJTracking_Destroy` | 68 | Dati: `OBJTracking_IsCreated` | `OBJTracking_SetCenterAF`, `AD_OBJTracking_SetOFF`, `OBJTracking_SetStatus` | `HceViewYUVManipulation`, `OBJTracking_Track_Start_AfterS1Rel`, `DirectionButtonPressedForCaptureMode`, `FuncButtonPressedForCaptureMode`, `Sh2ButtonPressedForCaptureMode` +5 |
| `8071b9fc` | `OBJTracking_Create` | 72 | Dati: `OBJTracking_IsCreated` | `OBJTracking_UseCoprocessor`, `AD_OBJTracking_SetOFF`, `OBJTracking_SetStatus` | `HceViewYUVManipulation`, `OBJTracking_Track_Start_AfterS1Rel`, `Capture_Shutter2`, `SetAutoFocus`, `HCE_ChangeHCEMode4Bootup` +4 |
| `8071ba44` | `OBJTracking_Track_Start_AfterS1Rel` | 60 | Dati: `OBJTracking_AUXStatus` | `AD_OBJTracking_S1_Process_AfterS1Release`, `OBJTracking_Destroy`, `OBJTracking_Create` | `Sh1ButtonReleasedForCaptureMode` |
| `8071ba80` | `OBJTracking_GetTrackingStatus` | 28 | Breve; unica chiamata a `AD_OBJTracking_GetTrackingStatusFlag` | `AD_OBJTracking_GetTrackingStatusFlag` | — |
| `8071ba9c` | `OBJTracking_IsObjectExist` | 28 | Breve; unica chiamata a `AD_OBJTracking_GetSuccessFlag` | `AD_OBJTracking_GetSuccessFlag` | `Af_Get_SysInfo`, `Af_Get_AreaInfo` |
| `8071bab8` | `OBJTracking_GetObjCoordInfo` | 8 | Breve; unica chiamata a `AD_OBJTracking_GetMotionInfo` | `AD_OBJTracking_GetMotionInfo` | `Af_Get_AreaInfo` |
| `8071bac0` | `OBJTracking_SetUIMode` | 8 | Breve; unica chiamata a `AD_OBJTracking_SetUIMode` | `AD_OBJTracking_SetUIMode` | `HCE_ChangeHCEMode4Bootup` |
| `8071bac8` | `OBJTracking_SetCoordinates` | 12 | Breve; unica chiamata a `AD_OBJTracking_SetCoordinates_forTouchUI` | `AD_OBJTracking_SetCoordinates_forTouchUI` | `OBJTracking_SetCoordination` |
| `8071bad4` | `OBJTracking_SetAFInfo` | 8 | Breve; unica chiamata a `AD_OBJTracking_SetAFInfo` | `AD_OBJTracking_SetAFInfo` | `OBJTracking_SetCoordination` |
| `8071badc` | `OBJTracking_IsObjectExistSystem` | 28 | Breve; unica chiamata a `AD_OBJTracking_GetSuccessFlagUI` | `AD_OBJTracking_GetSuccessFlagUI` | `OBJTracking_SetCoordination` |
| `8071baf8` | `OBJTracking_GetS1AuxStatus` | 108 | Dati: `af_sys_info`, `OBJTracking_AUXStatus`, `af_ae_info` +2 | — | `OBJTracking_SetCoordination`, `AFSoundnMark` |
| `8071bb64` | `OBJTracking_GetLCDSize` | 88 |  | `ConfigGet` | `OBJTracking_SetCoordination` |
| `8071bbbc` | `OBJTracking_GetTVSize` | 76 |  | `ConfigGet` | `OBJTracking_SetCoordination` |
| `8071bc08` | `OBJTracking_SetCoordination` | 844 | Testi: `OBJTracking_GetS1AuxStatus %d`, `af_status %d`, `obj_object_status %d` +5. Dati: `gSYSTEM`, `doing_af.0`, `gLiveviewSizeX` +3 | `OBJTracking_GetTVSize`, `OBJTracking_GetStatus`, `OBJTracking_GetLCDSize`, `OBJTracking_SetCoordinates`, `OBJTracking_SetStatus` +15 | `UI_preview_main_handler` |
| `8071bf54` | `OBJTracking_GetTouchInputX` | 12 | Restituisce `gTouchInputX` | — | `Af_Get_AreaInfo` |
| `8071bf60` | `OBJTracking_GetTouchInputY` | 12 | Restituisce `gTouchInputY` | — | `Af_Get_AreaInfo` |
| `8071bf6c` | `OBJ_GetNumOfVD` | 28 | Breve; unica chiamata a `STW_AE_GetNumOfVD` | `STW_AE_GetNumOfVD` | `Object_Tracking_LK_Cop` |
| `8071bf88` | `OBJ_GetZoomStep` | 28 | Breve; unica chiamata a `AF_GetZoomLevel` | `AF_GetZoomLevel` | `Object_Tracking_LK_Cop` |
| `8071bfa4` | `OBJ_Set_Light_Info` | 12 | Imposta `OBJ_LIGHT_OnOff` | — | `OBJTracking_SetCoordination` |
| `8071bfb0` | `OBJ_Get_Light_Info` | 12 | Restituisce `OBJ_LIGHT_OnOff` | — | — |
| `8071bfbc` | `OBJ_Get_StateButtonTele` | 36 | Breve; unica chiamata a `CheckButtonPressed` | `CheckButtonPressed` | `Object_Tracking_LK_Cop` |
| `8071bfe0` | `OBJ_Get_StateButtonWide` | 36 | Breve; unica chiamata a `CheckButtonPressed` | `CheckButtonPressed` | `Object_Tracking_LK_Cop` |
| `8071c004` | `OBJ_SleepMS` | 8 | Breve; unica chiamata a `OsThreadSleepMS` | `OsThreadSleepMS` | `AD_OBJTracking_S1_DrawAFWIND` |

## Hce/3A/ADScene/ADScene\_Tripod.c

2 funzioni, da `808a4d60` a `808a4e6c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808a4d60` | `ADS_Tripod_StartPreview` | 268 | Dati: `ADS_TripodBuff1`, `ADS_TripodBuff2`, `ADS_Tripod_S1_Press_Flag` +3 | `ADS_Initialize`, `ADS_TRPOD_SetTuneParams`, `DirectPoolAllocEx` | `ADS_StartSceneDetection` |
| `808a4e6c` | `ADS_Tripod_EndPreview` | 192 | Dati: `ADS_TripodBuff1`, `ADS_TripodBuff2`, `ADS_Tripod_S1_Press_Flag` +3 | `ADS_Initialize`, `DirectPoolFreeEx` | `ADS_EndSceneDetection` |

## Inseguimento soggetto

29 funzioni, da `808a6320` a `808a9708`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808a6320` | `gradientX_Y` | 256 | Dati: `resultBlkWidth`, `resultBlkHeight`, `BlkWidth` | — | `Object_Tracking_LK_Cop` |
| `808a6420` | `gradientX_U` | 204 | Dati: `resultBlkWidth`, `resultBlkHeight`, `BlkWidth` | — | `Object_Tracking_LK_Cop` |
| `808a64ec` | `gradientX_V` | 204 | Dati: `resultBlkWidth`, `resultBlkHeight`, `BlkWidth` | — | `Object_Tracking_LK_Cop` |
| `808a65b8` | `gradientY_Y` | 188 | Dati: `resultBlkWidth`, `resultBlkHeight`, `BlkWidth` | — | `Object_Tracking_LK_Cop` |
| `808a6674` | `gradientY_U` | 176 | Dati: `resultBlkWidth`, `resultBlkHeight`, `BlkWidth` | — | `Object_Tracking_LK_Cop` |
| `808a6724` | `gradientY_V` | 176 | Dati: `resultBlkWidth`, `resultBlkHeight`, `BlkWidth` | — | `Object_Tracking_LK_Cop` |
| `808a67d4` | `HessianMatrix` | 548 | Dati: `resultBlkWidth`, `resultBlkHeight` | — | `Object_Tracking_LK_Cop` |
| `808a69f8` | `InverseHessian` | 632 | Testi: `vH7B` | `__floatdidf`, `__muldf3`, `__divdf3`, `__fixdfdi` | `Object_Tracking_LK_Cop` |
| `808a6c70` | `ErrorImageSum` | 432 | Dati: `resultBlkHeight`, `resultBlkWidth`, `BlkWidth` | — | `BlockImageCalc_TOP_Cop`, `BlockImageCalc_Top`, `Object_Tracking_LK_Cop` |
| `808a6e20` | `ErrorImageCount` | 292 | Dati: `resultBlkWidth`, `resultBlkHeight`, `BlkWidth` | — | `BlockImageCalc_TOP_Cop`, `BlockImageCalc_Top`, `Object_Tracking_LK_Cop` |
| `808a6f44` | `BlockImageCalc_TOP_Cop` | 1316 | Dati: `OBJClockVD`, `sMotionPointX_Cop`, `sMotionPointY_Cop` +10 | `ErrorImageCount`, `CropImageData`, `ErrorImageSum`, `__divdi3` | `Object_Tracking_LK_Cop` |
| `808a7468` | `BlockImageCalc_Top` | 1256 | Dati: `OBJClockVD`, `sMotionPointX_nCop`, `sMotionPointY_nCop` +11 | `ErrorImageCount`, `CropImageData`, `ErrorImageSum`, `__divdi3` | — |
| `808a7950` | `AD_OBJTracking_S1_Release` | 68 | Dati: `OBJ_Start`, `OBJVDCount`, `OBJClockVD` +5 | — | `OBJTracking_Track_Stop_OnSh1`, `Object_Tracking_LK_Cop`, `AD_OBJTracking`, `AD_OBJTracking_SetOFF` |
| `808a90d8` | `AD_OBJTracking_SetAFInfo` | 12 | Imposta `af_Success` | — | `OBJTracking_SetAFInfo`, `AD_OBJTracking_S1_DrawAFWIND` |
| `808a90e4` | `AD_OBJTracking_S1_DrawAFWIND` | 52 | Dati: `OBJT_SYSTEM_S1STATE` | `Af_Get_OutInfo`, `AD_OBJTracking_SetAFInfo`, `OBJ_SleepMS` | `OBJTracking_Track_Do_OnSh1` |
| `808a9118` | `AD_OBJTracking_S1_Process` | 64 | Dati: `OBJ_Start`, `OBJVDCount`, `OBJClockVD` +4 | — | `OBJTracking_Track_Start_OnSh1` |
| `808a9158` | `AD_OBJTracking_TouchS1_Process` | 80 | Dati: `OBJT_SYSTEM_TOUCH_START`, `OBJ_Start`, `OBJVDCount` +6 | — | `OBJTracking_Track_Start_Touch` |
| `808a91a8` | `AD_OBJTracking_S1_Process_AfterS1Release` | 196 | Dati: `Textureless`, `OBJVDCount`, `OBJ_Start` +9 | — | `OBJTracking_Track_Start_AfterS1Rel` |
| `808a926c` | `AD_OBJTracking` | 940 | Dati: `OBJ_OFF`, `OBJ_LIGHT_OnOff`, `PreviewWidth` +24 | `AD_OBJTracking_S1_Release`, `OBJ_Set_BoxColor`, `OBJ_DrawRectangle`, `Object_Tracking_LK_Cop` | `OBJTracking_Process` |
| `808a9618` | `AD_OBJTracking_SetOFF` | 36 | Dati: `OBJ_OFF` | `AD_OBJTracking_S1_Release` | `OBJTracking_Destroy`, `OBJTracking_Create` |
| `808a963c` | `AD_OBJTracking_SetCoprocessor` | 12 | Imposta `OBJ_USE_COPROCESSOR` | — | `OBJTracking_UseCoprocessor` |
| `808a9648` | `AD_OBJTracking_SetDebugMode` | 12 | Imposta `OBJ_DEBUG_TRACKING` | — | — |
| `808a9654` | `AD_OBJTracking_GetSuccessFlag` | 12 | Restituisce `OBJTrackingSuccessFlag` | — | `OBJTracking_IsObjectExist` |
| `808a9660` | `AD_OBJTracking_GetSuccessFlagUI` | 40 | Dati: `OBJ_USE_TOUCHUI`, `OBJTrackingSuccessFlag`, `OBJT_BOX_COLOR` | — | `OBJTracking_IsObjectExistSystem` |
| `808a9688` | `AD_OBJTracking_GetTrackingStatusFlag` | 12 | Restituisce `RedefineTemplate` | — | `OBJTracking_GetTrackingStatus` |
| `808a9694` | `AD_OBJTracking_GetMotionInfo` | 52 | Dati: `_1P_ImgWidth`, `ullOBJmotion`, `_1P_ImgHeight` | — | `OBJTracking_GetObjCoordInfo` |
| `808a96c8` | `AD_OBJTracking_SetUIMode` | 12 | Imposta `OBJ_USE_TOUCHUI` | — | `OBJTracking_SetUIMode` |
| `808a96d4` | `AD_OBJTracking_SetCoordinates_forTouchUI` | 52 | Dati: `_3P_TouchUIX`, `_3P_TouchUIY`, `_1P_TouchUIX` +1 | — | `OBJTracking_SetCoordinates` |
| `808a9708` | `AD_OBJTracking_InIt` | 12 | Restituisce `OBJ_INIT` | — | `HceViewYUVManipulation` |

## Hce/ExModule/OBJTracking/AD\_OBJTracking.c

1 funzioni, da `808a7994` a `808a7994`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `808a7994` | `Object_Tracking_LK_Cop` | 5956 | Testi: `.prl`. Dati: `OBJ_LIGHT_OnOff`, `OBJ_FrameRateCnt`, `RedefineTemplate` +58 | `OBJ_GetNumOfVD`, `OBJ_Set_BoxColor`, `AD_OBJTracking_S1_Release`, `OBJ_GetZoomStep`, `DirectPoolAllocEx` +28 | `AD_OBJTracking` |
