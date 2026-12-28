# Resa immagine (IPC): funzioni, parte 1 di 1

[Inizio](../README.md) · [Resa immagine (IPC)](README.md)

## IPC: resa immagine (parte 1)

63 funzioni, da `800879a8` a `800937d8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800879a8` | `HceProc` | 76 | Testi: `HceMain` | `OsThreadCreateStatic` | via puntatore: `HostInit` |
| `800879f4` | `GetSaturationOn_Off` | 12 | Restituisce `sSysSet+0x22` | — | `AwbGetSaturationParam` |
| `80087a00` | `GetSaturationLevel` | 12 | Restituisce `sSysSet+0x24` | — | `AwbGetSaturationParam` |
| `80087a4c` | `IsPrintSize_DZoom` | 208 | Dati: `gModeStatus` | `ConfigGet` | `InitDZoomStep` |
| `80087b1c` | `IsWideSize_DZoom` | 284 | Dati: `gModeStatus` | `ConfigGet` | `SetDisplayWindow`, `InitDZoomStep` |
| `80087c38` | `GetSensorMode` | 12 | Restituisce `gSensorStatus` | — | `AeGetSensorMode`, `DZoomStep_12M_NormalSize`, `InitDZoomStep`, `Af_GetFastAfSensorMode`, `sdiconfigvideo_update` |
| `80087c44` | `Set_Define_Cap_Resolution` | 152 | Dati: `sCapResolutions` | — | `InitPreBootProc2`, `SetSize`, `LoadSystemSet` |
| `80087cdc` | `GetSensorModeSyncFlag` | 12 | Restituisce `gSensorModeSyncFlag` | — | `WaitSensorModeSyncFlag` |
| `80087ce8` | `SetSensorModeSyncFlag` | 12 | Imposta `gSensorModeSyncFlag` | — | `WaitSensorModeSyncFlag`, `sdiconfigvideo_update` |
| `80087cf4` | `WaitSensorModeSyncFlag` | 88 | Dati: `sSysSet` | `GetModeVideoRunFlag`, `OsThreadSleepMS`, `GetSensorModeSyncFlag`, `SetSensorModeSyncFlag` | `SetSensorMode` |
| `80087d4c` | `SetSensorMode` | 144 | Dati: `cur_ccd_mode.0`, `S_info`, `gSensorStatus` | `WaitSensorModeSyncFlag`, `HCE_SetDisplayMode` | `InitDZoomStep` |
| `80087ddc` | `AeGetSystemSceneMode` | 12 | Restituisce `aeSystemSceneMode` | — | `AeAeGetSceneMode`, `AwbStart` |
| `80087de8` | `AeSetSystemSceneMode` | 16 | Dati: `aeSystemSceneMode` | — | `InitPreBootProc2`, `AeSystemBasicSetting`, `HCE_TestConstructor`, `HCE_BeautyShotConstructor`, `HCE_EasyConstructor` +21 |
| `80087df8` | `IsValidPBKey` | 384 | Dati: `S_info`, `gFileDef`, `gSlideShow` +3 | `GetIsModeChangeDone`, `GetTotalPicNum`, `GetCurrentModeStatus`, `GetHceStatus` | `Btn_PlayButtonRepetition` |
| `80087f78` | `IPC_SettingForPreview` | 8 | Breve; unica chiamata a `IPC_ProcForBoot` | `IPC_ProcForBoot` | `InitPreBootProc2` |
| `80087f80` | `IPC_EdgeEnhancement_10Up` | 8 | Vuota: non fa nulla | — | — |
| `80087f88` | `IPC_forPhotoStyler_Soft` | 8 | Vuota: non fa nulla | — | — |
| `80087f90` | `IPC_InitParams` | 108 |  | `IPC_InitBayerNoise`, `IPC_InitBayerPeak`, `IPC_InitBayerCorrection`, `IPC_InitDemosaic`, `IPC_InitYuvNoise` +7 | `IPC_ProcForBoot` |
| `80087ffc` | `IPC_ProcForBoot` | 148 |  | `IPC_SetBayerNoiseForBoot`, `IPC_SetBayerPeakForBoot`, `IPC_SetEdgeEnhanceForBoot`, `IPC_SetYuvNoiseForBoot`, `IPC_SetChromaSuppForBoot` +2 | `IPC_SettingForPreview`, `IPC_ProcForDraft` |
| `80088090` | `IPC_ProcForDraft` | 168 |  | `IPC_PreBootDone`, `IPC_GetInfoMode`, `IPC_SetDebugMode`, `IPC_ProcForBoot`, `IPC_PreProc` +2 | `AwbOpenProcessFrame` |
| `80088138` | `IPC_PreBootDone` | 12 | Restituisce `S_info+0x1a` | — | `IPC_ProcForDraft`, `IPC_GetInfoMode`, `IPC_GetInfoSv`, `initVertLine` |
| `80088144` | `IPC_BootSeqDone` | 20 | Dati: `gSYSTEM` | — | `IPC_SetDebugMode` |
| `80088158` | `IPC_GetInfoMode` | 344 | Dati: `gModeStatus` | `IPC_PreBootDone`, `GetHceStatus`, `GetCurrentModeStatus`, `GetNextModeStatus`, `GetSysShootMode` +1 | `IPC_ProcForDraft`, `IPC_GetLensDistortionIndexForBoot`, `IPC_GetLDCState`, `IPC_DisableLDC`, `IPC_ResetLDC` +1 |
| `800882b0` | `IPC_GetInfoLv` | 28 | Breve; unica chiamata a `AeGetOutInfoAE_OUTINFO_CURLV` | `AeGetOutInfoAE_OUTINFO_CURLV` | `IPC_GetYuvNoiseIndexForBoot`, `IPC_GetBayerNoiseIndexForBoot`, `IPC_GetBayerPeakIndexForBoot`, `IPC_GetEdgeEnhanceIndexForBoot`, `IPC_SetCamInfo` |
| `800882cc` | `IPC_GetInfoSv` | 132 | Dati: `tCurAEParam` | `IPC_PreBootDone`, `IPC_GetInfoAutoScene`, `AeGetParamInfo`, `AeGetOutInfoAE_OUTINFO_IPCSVSHIFT` | `IPC_GetYuvNoiseIndexForBoot`, `IPC_GetChromaSuppIndexForBoot`, `IPC_GetBayerNoiseIndexForBoot`, `IPC_GetBayerPeakIndexForBoot`, `IPC_GetEdgeEnhanceIndexForBoot` +1 |
| `80088350` | `IPC_SetI43Header` | 20 |  | — | `IPC_InitBayerNoise`, `IPC_InitBayerPeak`, `IPC_InitBayerCorrection`, `IPC_InitDemosaic`, `IPC_InitYuvNoise` +7 |
| `80088364` | `IPC_SetI43Param` | 600 | Testi: `!!! Error in I43 Parameter Set !!!`, `***Update state: %d`, `***Filter type: %d` +5. Dati: `_libc_data` | `fwrite`, `fprintf`, `I43_SetImageProcessingEnable`, `I43_SetImageProcessing` | `IPC_SetYuvNoiseForBoot`, `IPC_SetLensDistortionForBoot`, `IPC_SetChromaSuppForBoot`, `IPC_SetBayerNoiseForBoot`, `IPC_SetBayerPeakForBoot` +6 |
| `800885bc` | `IPC_InitBayerNoise` | 24 | Breve; unica chiamata a `IPC_SetI43Header`. Dati: `tI43BayerNR` | `IPC_SetI43Header` | `IPC_InitParams` |
| `800885d4` | `IPC_InitBayerPeak` | 24 | Breve; unica chiamata a `IPC_SetI43Header`. Dati: `tI43BayerPeak` | `IPC_SetI43Header` | `IPC_InitParams` |
| `800885ec` | `IPC_InitBayerCorrection` | 24 | Breve; unica chiamata a `IPC_SetI43Header`. Dati: `tI43BayerCorr` | `IPC_SetI43Header` | `IPC_InitParams` |
| `80088604` | `IPC_InitDemosaic` | 24 | Breve; unica chiamata a `IPC_SetI43Header`. Dati: `tI43Demosaic` | `IPC_SetI43Header` | `IPC_InitParams` |
| `8008861c` | `IPC_InitYuvNoise` | 24 | Breve; unica chiamata a `IPC_SetI43Header`. Dati: `tI43YuvNR` | `IPC_SetI43Header` | `IPC_InitParams` |
| `80088634` | `IPC_InitYuvPeak` | 24 | Breve; unica chiamata a `IPC_SetI43Header`. Dati: `tI43YuvPeak` | `IPC_SetI43Header` | `IPC_InitParams` |
| `8008864c` | `IPC_InitChromaAberration` | 24 | Breve; unica chiamata a `IPC_SetI43Header`. Dati: `tI43ChromaAbrr` | `IPC_SetI43Header` | `IPC_InitParams` |
| `80088664` | `IPC_InitChromaGreyEdge` | 24 | Breve; unica chiamata a `IPC_SetI43Header`. Dati: `tI43ChromaGre` | `IPC_SetI43Header` | `IPC_InitParams` |
| `8008867c` | `IPC_InitChromaSuppression` | 24 | Breve; unica chiamata a `IPC_SetI43Header`. Dati: `tI43ChromaSupp` | `IPC_SetI43Header` | `IPC_InitParams` |
| `80088694` | `IPC_InitEdgeEnhancement` | 96 | Dati: `tI43EdgeEnhan` | `IPC_SetI43Header` | `IPC_InitParams` |
| `800886f4` | `IPC_InitZLight` | 24 | Breve; unica chiamata a `IPC_SetI43Header`. Dati: `tI43ZLight` | `IPC_SetI43Header` | `IPC_InitParams` |
| `8008870c` | `IPC_InitLensDistortion` | 24 | Breve; unica chiamata a `IPC_SetI43Header`. Dati: `tI43LDC` | `IPC_SetI43Header` | `IPC_InitParams` |
| `80088724` | `IPC_SetYuvNoiseForBoot` | 132 | Dati: `tI43YuvNR` | `IPC_SetYuvNoiseParamForBoot`, `IPC_GetParamIndexForBoot`, `I43_SetParam`, `IPC_SetI43Param`, `IPC_SetParamIndexForBoot` | `IPC_ProcForBoot` |
| `800887a8` | `IPC_SetLensDistortionForBoot` | 136 | Dati: `tI43LDC` | `IPC_SetLensDistortionParamForBoot`, `IPC_GetParamIndexForBoot`, `IPC_SetI43Param`, `IPC_SetParamIndexForBoot` | `IPC_ProcForBoot` |
| `80088830` | `IPC_SetChromaSuppForBoot` | 116 | Dati: `tI43ChromaSupp` | `IPC_SetChromaSuppParamForBoot`, `IPC_GetParamIndexForBoot`, `IPC_SetI43Param`, `IPC_SetParamIndexForBoot` | `IPC_ProcForBoot` |
| `800888a4` | `IPC_SetBayerNoiseForBoot` | 116 | Dati: `tI43BayerNR` | `IPC_SetBayerNoiseParamForBoot`, `IPC_GetParamIndexForBoot`, `IPC_SetI43Param`, `IPC_SetParamIndexForBoot` | `IPC_ProcForBoot` |
| `80088918` | `IPC_SetBayerPeakForBoot` | 116 | Dati: `tI43BayerPeak` | `IPC_SetBayerPeakParamForBoot`, `IPC_GetParamIndexForBoot`, `IPC_SetI43Param`, `IPC_SetParamIndexForBoot` | `IPC_ProcForBoot` |
| `8008898c` | `IPC_SetEdgeEnhanceForBoot` | 116 | Dati: `tI43EdgeEnhan` | `IPC_SetEdgeEnhanceParamForBoot`, `IPC_GetParamIndexForBoot`, `IPC_SetI43Param`, `IPC_SetParamIndexForBoot` | `IPC_ProcForBoot` |
| `80088a00` | `IPC_GetISOIndex` | 40 |  | — | `IPC_GetChromaSuppIndexForBoot`, `IPC_GetBayerNoiseIndexForBoot`, `IPC_GetBayerPeakIndexForBoot`, `IPC_GetBayerNoiseIndex`, `IPC_GetBayerPeakIndex` +6 |
| `80088a28` | `IPC_GetLvIndex` | 44 |  | — | `IPC_GetYuvNoiseIndexForBoot`, `IPC_GetBayerNoiseIndexForBoot`, `IPC_GetBayerPeakIndexForBoot`, `IPC_GetEdgeEnhanceIndexForBoot`, `IPC_GetBayerNoiseIndex` +4 |
| `80088a54` | `IPC_SetParamIndexForBoot` | 124 | Dati: `tLiveviewParamID` | — | `IPC_SetYuvNoiseForBoot`, `IPC_SetLensDistortionForBoot`, `IPC_SetChromaSuppForBoot`, `IPC_SetBayerNoiseForBoot`, `IPC_SetBayerPeakForBoot` +1 |
| `80088ad0` | `IPC_GetParamIndexForBoot` | 148 | Dati: `tLiveviewParamID` | — | `IPC_SetYuvNoiseForBoot`, `IPC_SetLensDistortionForBoot`, `IPC_SetChromaSuppForBoot`, `IPC_SetBayerNoiseForBoot`, `IPC_SetBayerPeakForBoot` +1 |
| `80088b64` | `IPC_GetYuvNoiseIndexForBoot` | 136 | Dati: `ucIndexViewYuvNoiseClpf`, `ucIndexViewYuvNoiseYlpf`, `ucIndexViewYuvNoiseThr` +1 | `IPC_GetInfoSv`, `IPC_GetInfoLv`, `IPC_GetLvIndex` | `IPC_SetYuvNoiseParamForBoot` |
| `80088bec` | `IPC_GetLensDistortionIndexForBoot` | 44 | Breve; unica chiamata a `IPC_GetInfoMode` | `IPC_GetInfoMode` | `IPC_SetLensDistortionParamForBoot` |
| `80088c18` | `IPC_GetChromaSuppIndexForBoot` | 96 | Dati: `ucIndexViewChromaSupp` | `IPC_GetInfoSv`, `IPC_GetISOIndex` | `IPC_SetChromaSuppParamForBoot` |
| `80088c78` | `IPC_GetBayerNoiseIndexForBoot` | 152 | Dati: `ucIndexViewBayerNoiseGnf`, `ucIndexViewBayerNoiseBnf` | `IPC_GetInfoSv`, `IPC_GetISOIndex`, `IPC_GetInfoLv`, `IPC_GetLvIndex` | `IPC_SetBayerNoiseParamForBoot` |
| `80088d10` | `IPC_GetBayerPeakIndexForBoot` | 128 | Dati: `ucIndexViewBayerPeak` | `IPC_GetInfoSv`, `IPC_GetISOIndex`, `IPC_GetInfoLv`, `IPC_GetLvIndex` | `IPC_SetBayerPeakParamForBoot` |
| `80088d90` | `IPC_GetEdgeEnhanceIndexForBoot` | 108 | Dati: `ucIndexViewEdgeNlgf`, `ucIndexViewEdgeHpf`, `ucIndexEdgeSharpness` | `IPC_GetInfoSv`, `IPC_GetInfoLv`, `IPC_GetLvIndex` | `IPC_SetEdgeEnhanceParamForBoot` |
| `80088dfc` | `IPC_SetYuvNoiseParamForBoot` | 368 | Dati: `tParamYuv_Clpf`, `tParamYuv_Ylpf`, `tParamYuv_Thr` +1 | `IPC_GetYuvNoiseIndexForBoot`, `memcpy` | `IPC_SetYuvNoiseForBoot` |
| `80088f6c` | `IPC_SetLensDistortionParamForBoot` | 336 | Dati: `wParamLDCTable`, `tParamLDC`, `ulParamLDCRatio` | `IPC_GetLensDistortionIndexForBoot`, `memcpy` | `IPC_SetLensDistortionForBoot` |
| `800890bc` | `IPC_SetChromaSuppParamForBoot` | 264 | Dati: `tParamChromaSupp` | `IPC_GetChromaSuppIndexForBoot` | `IPC_SetChromaSuppForBoot` |
| `800891c4` | `IPC_SetBayerNoiseParamForBoot` | 392 | Dati: `tParamBnr_Bnf`, `tParamBnr_Gnf` | `IPC_GetBayerNoiseIndexForBoot` | `IPC_SetBayerNoiseForBoot` |
| `8008934c` | `IPC_SetBayerPeakParamForBoot` | 192 | Dati: `tParamBpf` | `IPC_GetBayerPeakIndexForBoot` | `IPC_SetBayerPeakForBoot` |
| `8008940c` | `IPC_SetEdgeEnhanceParamForBoot` | 328 | Dati: `tParamHpf`, `ucParamNlgfTable`, `uiParamSharpness` +1 | `IPC_GetEdgeEnhanceIndexForBoot`, `memcpy` | `IPC_SetEdgeEnhanceForBoot` |
| `80089554` | `IPC_Defined` | 60 |  | — | `IPC_PostProc`, `IPC_LoadDebugScript` |
| `800937d8` | `IsrCop` | 1032 | Dati: `bCopMultiThreaded`, `psCopRequest`, `txCpuCopThreadsEvents` +7 | `READ_HW_VER_C10`, `_tx_event_flags_set`, `_tx_thread_create` | via puntatore: `CopInit`, `CopPrimaryBoot` |

## Funzioni sparse

19 funzioni, da `801ff754` a `801ffeec`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801ff754` | `IPC_Setting` | 68 | Impostazioni di resa a ogni scatto; passa anche dalla modalità RAW | `IPC_ProcForStill`, `IPC_PostProc`, `IPC_DebugProc` | `HceCaptureDramManipulation` |
| `801ff798` | `IPC_Except_Setting` | 8 | Vuota: non fa nulla | — | — |
| `801ff7a8` | `IPC_SettingForVideo` | 8 | Vuota: non fa nulla | — | — |
| `801ff7b0` | `IPC_GetLDCState` | 72 |  | `IPC_GetInfoMode`, `IPC_GetParamIndex` | `IPC_DisableLDC`, `IPC_ResetLDC` |
| `801ff7f8` | `IPC_DisableLDC` | 180 |  | `IPC_GetLDCState`, `I43_SetImageProcessingEnable`, `IPC_SetParamIndex`, `IPC_GetInfoMode`, `IPC_SetUpdateState` +1 | — |
| `801ff8ac` | `IPC_ResetLDC` | 128 |  | `IPC_GetLDCState`, `IPC_GetInfoMode`, `IPC_SetParamIndex`, `IPC_SetUpdateState`, `IPC_UpdateParam` +1 | — |
| `801ff92c` | `IPC_PreProc` | 56 |  | `IPC_SetCamInfo`, `IPC_SetParam`, `IPC_UpdateParam` | `IPC_ProcForDraft`, `TempIPC_NR_FilterON` |
| `801ff964` | `IPC_PostProc` | 156 |  | `IPC_GetStatisticData`, `IPC_Defined`, `IPC_SubtractionNR`, `IPC_BlackOffset`, `IPC_MazeNoiseReduction` +1 | `IPC_Setting` |
| `801ffa00` | `IPC_SetParams` | 104 |  | `IPC_SetParam` | `IPC_MainProc` |
| `801ffa68` | `IPC_UpdateParams` | 104 |  | `IPC_UpdateParam` | `IPC_MainProc` |
| `801ffad0` | `IPC_MainProc` | 56 |  | `IPC_SetCamInfo`, `IPC_SetParams`, `IPC_UpdateParams` | `IPC_ProcForDraft`, `IPC_ProcForStill` |
| `801ffb08` | `IPC_ProcForStill` | 8 | Breve; unica chiamata a `IPC_MainProc` | `IPC_MainProc` | `IPC_Setting` |
| `801ffb10` | `IPC_GetInfoDebug` | 8 | Punto da cui parte il controllo della modalità RAW. Breve; unica chiamata a `IPC_LoadDebugScript` | `IPC_LoadDebugScript` | `IPC_SetDebugMode` |
| `801ffb18` | `IPC_GetInfoState` | 108 |  | `GetCurrentModeStatus`, `GetHceStatus` | `IPC_ProcForDraft` |
| `801ffb84` | `IPC_GetInfoAdjMode` | 188 | Dati: `gTestInfo`, `AwbConstTotalPatchCount` | `GetSysTestMode` | `IPC_SetCamInfo` |
| `801ffc40` | `IPC_GetInfoScene` | 380 | Dati: `AwbConstTotalPatchCount` | `GetCurrentModeStatus` | `IPC_SetCamInfo` |
| `801ffdbc` | `IPC_GetInfoContrast` | 160 | Dati: `AwbConstTotalPatchCount` | `GetSysContrast` | `IPC_SetCamInfo` |
| `801ffe5c` | `IPC_GetInfoSaturation` | 144 | Dati: `AwbConstTotalPatchCount` | `GetSysSaturation`, `GetSysSaturationLevel` | `IPC_SetCamInfo` |
| `801ffeec` | `IPC_GetInfoSharp` | 160 | Dati: `AwbConstTotalPatchCount` | `GetSysSharpness` | `IPC_SetCamInfo` |

## IPC: resa immagine (parte 2)

104 funzioni, da `801fff8c` a `80208138`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801fff8c` | `IPC_GetAeInfo` | 68 | Dati: `tCurAEParam` | `AeGetParamInfo` | `IPC_SetCamInfo` |
| `801fffd0` | `IPC_GetInfoTv` | 12 | Restituisce `tCurAEParam` | — | `IPC_SetCamInfo` |
| `801fffdc` | `IPC_GetInfoAv` | 12 | Restituisce `tCurAEParam+0x2` | — | `IPC_SetCamInfo` |
| `801fffe8` | `IPC_GetInfoResize` | 108 | Dati: `sCapResolutions` | `GetSysSize` | `IPC_SetCamInfo` |
| `80200054` | `IPC_GetZoomPulse` | 28 | Breve; unica chiamata a `AF_GetZoomPulse` | `AF_GetZoomPulse` | `IPC_GetInfoZoom` |
| `80200070` | `IPC_GetInfoZoom` | 676 |  | `Af_Get_ZoomStopAddr`, `IPC_GetZoomPulse`, `AF_GetZoomLevel`, `Af_Get_ZoomMaxLevel`, `Af_Get_ZooomDirectionFlag` | `IPC_SetCamInfo`, `IPC_GetRectOnLDC` |
| `80200314` | `IPC_GetInfoMinZoomForMovie` | 8 | Breve; unica chiamata a `Af_Get_MovieModeMinZoomLevelEscapingLDC` | `Af_Get_MovieModeMinZoomLevelEscapingLDC` | `IPC_GetLensDistrIndex` |
| `8020031c` | `IPC_GetInfoDZoom` | 12 | Restituisce `sSensorConfig` | — | `IPC_SetCamInfo` |
| `80200328` | `IPC_GetInfoBackLight` | 156 | Dati: `tCurAEParam` | `GetCurrentModeStatus`, `AeGetOutInfoAE_OUTINFO_IPCACB`, `ConfigGet` | `IPC_SetCamInfo` |
| `802003c4` | `IPC_GetInfoFrameSub` | 32 | Breve; unica chiamata a `AeGetOutInfoAE_OUTINFO_NIGHTF` | `AeGetOutInfoAE_OUTINFO_NIGHTF` | `IPC_SetCamInfo` |
| `802003e4` | `IPC_GetInfoFlash` | 12 | Restituisce `tCurAEParam+0x9` | — | `IPC_SetCamInfo` |
| `802003f0` | `IPC_GetInfoPssMode` | 204 | Dati: `AwbConstTotalPatchCount` | `GetSysPhotoStyler` | `IPC_SetCamInfo` |
| `802004bc` | `IPC_GetInfoEffect` | 188 | Dati: `AwbConstTotalPatchCount` | `GetSysEffect` | `IPC_SetCamInfo` |
| `80200578` | `IPC_GetInfoAutoScene` | 208 | Dati: `AwbConstTotalPatchCount` | `GetCurrentModeStatus`, `AeGetOutInfoAE_OUTINFO_ADSCENES1` | `IPC_GetInfoSv`, `IPC_SetCamInfo`, `IPC_ChartDetect` |
| `80200648` | `IPC_GetInfoAcbLow` | 56 |  | `AeGetOutInfoAE_OUTINFO_ACBL` | `IPC_SetCamInfo` |
| `80200680` | `IPC_GetInfoAcbHigh` | 56 |  | `AeGetOutInfoAE_OUTINFO_ACBH` | `IPC_SetCamInfo` |
| `802006b8` | `IPC_GetInfoNoLight` | 28 | Breve; unica chiamata a `AeGetOutInfoAE_OUTINFO_LVLOW` | `AeGetOutInfoAE_OUTINFO_LVLOW` | `IPC_SetCamInfo` |
| `802006d4` | `IPC_GetSensorWindow` | 48 | Dati: `sSensorMode` | — | — |
| `80200704` | `IPC_GetSensorWindowEx` | 104 | Dati: `sSensorMode` | — | `IPC_GetRectOnLDC`, `IPC_GetPosition`, `IPC_VertLineComp` |
| `8020076c` | `IPC_GetUpdateState` | 232 | Dati: `tUpdateState` | — | `IPC_GetI43ParamState`, `IPC_UpdateParam` |
| `80200854` | `IPC_GetI43ParamState` | 84 | Dati: `tCamInfo` | `IPC_GetParamIndex`, `IPC_GetUpdateState` | `IPC_UpdateParam` |
| `802008a8` | `IPC_SetUpdateState` | 328 | Dati: `tUpdateState` | — | `IPC_DisableLDC`, `IPC_ResetLDC`, `IPC_UpdateParam`, `IPC_MazeNoiseReduction`, `IPC_GetBayerNoiseParam` +11 |
| `802009f0` | `IPC_UpdateParam` | 308 | Testi: `!!!Not suported parameter update request!!!…`. Dati: `_libc_data`, `tI43LDC`, `tI43ZLight` +10 | `IPC_GetUpdateState`, `IPC_GetI43ParamState`, `fwrite`, `IPC_SetI43Param`, `IPC_SetUpdateState` | `IPC_DisableLDC`, `IPC_ResetLDC`, `IPC_PreProc`, `IPC_UpdateParams` |
| `80200b24` | `IPC_SetCamInfo` | 232 | Dati: `tCamInfo` | `IPC_GetAeInfo`, `IPC_GetInfoSv`, `IPC_GetInfoTv`, `IPC_GetInfoAv`, `IPC_GetInfoFlash` +17 | `IPC_PreProc`, `IPC_MainProc` |
| `80200c0c` | `IPC_SetDebugMode` | 96 | Dati: `bInitialized.0`, `tCamInfo` | `IPC_BootSeqDone`, `IPC_GetInfoDebug` | `IPC_ProcForDraft` |
| `80200c6c` | `IPC_GetDebugMode` | 12 | Restituisce `tCamInfo` | — | `IPC_DebugProc` |
| `80200c78` | `IPC_GetCamInfo` | 12 | Dati: `tCamInfo` | — | `IPC_BlackOffset`, `IPC_SubtractionNR`, `IPC_GetStatisticData`, `IPC_ChartDetect`, `IPC_MazeNoiseReduction` +2 |
| `80200c84` | `IPC_SetBayerNoise` | 404 | Dati: `tCamInfo`, `tI43BayerNR` | `IPC_GetBayerNoiseParam`, `IPC_GetI43IpMode` | `IPC_SetParam` |
| `80200e18` | `IPC_SetBayerPeak` | 204 | Dati: `tCamInfo`, `tI43BayerPeak` | `IPC_GetBayerPeakParam`, `IPC_GetI43IpMode` | `IPC_SetParam` |
| `80200ee4` | `IPC_SetBayerCorrection` | 124 | Dati: `tCamInfo`, `tI43BayerCorr` | `IPC_GetBayerCorrParam`, `IPC_GetI43IpMode` | `IPC_SetParam` |
| `80200f60` | `IPC_SetDemosaic` | 220 | Dati: `tCamInfo`, `tI43Demosaic` | `IPC_GetDemosaicParam`, `IPC_GetI43IpMode` | `IPC_SetParam` |
| `8020103c` | `IPC_SetYuvNoise` | 384 | Dati: `tCamInfo`, `tI43YuvNR` | `IPC_GetYuvNoiseParam`, `IPC_GetI43IpMode`, `memcpy`, `IPC_GetParamIndex`, `IPC_SetParamIndex` | `IPC_SetParam` |
| `802011bc` | `IPC_SetYuvPeak` | 156 | Dati: `tCamInfo`, `tI43YuvPeak` | `IPC_GetYuvPeakParam`, `IPC_GetI43IpMode` | `IPC_SetParam` |
| `80201258` | `IPC_SetChromaAberration` | 172 | Dati: `tCamInfo`, `tI43ChromaAbrr` | `IPC_GetChromaAbrrParam`, `IPC_GetI43IpMode`, `memcpy` | `IPC_SetParam` |
| `80201304` | `IPC_SetChromaGreyEdge` | 224 | Dati: `tCamInfo`, `tI43ChromaGre` | `IPC_GetGreyEdgeParam`, `IPC_GetI43IpMode`, `memcpy` | `IPC_SetParam` |
| `802013e4` | `IPC_SetChromaSuppression` | 252 | Dati: `tCamInfo`, `tI43ChromaSupp` | `IPC_GetChromaSuppParam`, `IPC_GetI43IpMode` | `IPC_SetParam` |
| `802014e0` | `IPC_SetEdgeEnhancement` | 216 | Dati: `tCamInfo`, `tI43EdgeEnhan` | `IPC_GetEdgeEnhanceParam`, `IPC_GetI43IpMode`, `memcpy` | `IPC_SetParam` |
| `802015b8` | `IPC_SetZLight` | 388 | Dati: `tCamInfo`, `tI43ZLight` | `IPC_GetZLightParam`, `IPC_GetI43IpMode`, `memcpy` | `IPC_SetParam` |
| `8020173c` | `IPC_SetLensDistortion` | 344 | Dati: `tCamInfo`, `tI43LDC` | `IPC_GetLensDistrParam`, `IPC_GetI43IpMode`, `memcpy` | `IPC_SetParam` |
| `80201894` | `IPC_SetParam` | 164 | Testi: `!!!Not suported parameter setting request!!…`. Dati: `_libc_data` | `fwrite`, `IPC_SetLensDistortion`, `IPC_SetBayerNoise`, `IPC_SetBayerPeak`, `IPC_SetBayerCorrection` +8 | `IPC_ResetLDC`, `IPC_PreProc`, `IPC_SetParams`, `IPC_SetMazeNoiseParam` |
| `80201938` | `IPC_BlackOffset` | 408 |  | `IPC_GetCamInfo`, `IPC_GetBlackOffset`, `IPC_SetI43Param` | `IPC_PostProc` |
| `80201ad0` | `IPC_SubtractionNR` | 212 | Dati: `tI43YuvNR` | `IPC_GetCamInfo`, `IPC_GetSubtractionNR`, `IPC_GetParamIndex`, `IPC_SetParamIndex`, `IPC_SetI43Param` | `IPC_PostProc` |
| `80201ba4` | `IPC_DetectMBC` | 540 | Dati: `ucMBC_MeanDistRatio`, `ucMBC_ColorCnt`, `ucMBC_VarPCbRatio` +3 | `IPC_GetCHistogram` | `IPC_GetStatisticData` |
| `80201dc0` | `IPC_DetectSGC` | 540 | Dati: `ucSGC_MeanDistRatio`, `ucSGC_ColorCnt`, `ucSGC_VarPCbRatio` +3 | `IPC_GetCHistogram` | `IPC_GetStatisticData` |
| `80201fdc` | `IPC_DetectRC` | 672 | Dati: `ucRC_MeanPCbRatio`, `ucRC_MeanPCrRatio`, `ucRC_VarPCbRatio` +5 | `IPC_GetYHistogram` | `IPC_GetStatisticData` |
| `8020227c` | `IPC_GetStatisticData` | 4024 | Dati: `awbRGB2RGB_Capture`, `awbRGB2YUV_Normal`, `ucMBC_MeanDistRatio` +7 | `AwbGetCapturePatch`, `IPC_GetCamInfo`, `IPC_GetYHistogram`, `IPC_GetCHistogram`, `memset` +3 | `IPC_PostProc` |
| `80203234` | `IPC_ChartDetect` | 608 | Dati: `tI43EdgeEnhan`, `tI43YuvNR` | `IPC_GetCamInfo`, `AwbChartDetectAction`, `IPC_SetI43Param`, `IPC_SetParamIndex`, `IPC_GetParamIndex` +1 | `IPC_PostProc` |
| `80203494` | `IPC_SetMazeNoiseParam` | 840 | Dati: `ucMBC_MeanDistRatio` | `IPC_SetParamIndex`, `IPC_SetParam` | `IPC_MazeNoiseReduction` |
| `802037dc` | `IPC_MazeNoiseReduction` | 156 | Dati: `tI43BayerNR` | `IPC_GetCamInfo`, `IPC_SetMazeNoiseParam`, `IPC_GetParamIndex`, `IPC_SetParamIndex`, `IPC_SetI43Param` +1 | `IPC_PostProc` |
| `80203878` | `IPC_GetYHistogram` | 12 | Dati: `tDebugInfo` | — | `IPC_DetectRC`, `IPC_GetStatisticData` |
| `80203884` | `IPC_GetCHistogram` | 12 | Dati: `tDebugInfo` | — | `IPC_DetectMBC`, `IPC_DetectSGC`, `IPC_GetStatisticData` |
| `80203890` | `IPC_FileSave` | 144 |  | `DirectFsFileOpen`, `DirectFsFileClose`, `DirectFsFileWrite` | — |
| `80203920` | `IPC_FileLoad` | 220 |  | `DirectFsFileOpen`, `DirectFsFileClose`, `DirectFsFileRelSeek`, `DirectFsFileTell`, `DirectFsFileRead` | `IPC_LoadDebugScript` |
| `802039fc` | `IPC_DisplayText` | 8 | Vuota: non fa nulla | — | — |
| `80203a04` | `IPC_SaveDebugInfo` | 764 | Testi: `IPCD`, `COLUMBUSIE`, `MBUSIE`. Dati: `bInit.0`, `tDebugInfo`, `dioRes` | `IPC_GetCamInfo`, `IPC_GetCurrentParamIndex`, `GetIPCMakerNoteBuffer`, `DirectFsFileWrite`, `AppGetCoachVersion` | `IPC_RawLoad`, `IPC_RawSave`, `IPC_DebugProc` |
| `80203d00` | `IPC_LoadDebugInfo` | 436 | Testi: `IPCD`, `*** IPC debug information load fail!!! *** …`, `*** IPC debug Info. version different!!! **…` +1. Dati: `tDebugInfo`, `_libc_data`, `ulParamZLightLTable` | `DirectFsFileRelSeek`, `DirectFsFileRead`, `memcmp`, `fwrite` | `IPC_RawLoad` |
| `80203eb4` | `IPC_RawLoad` | 1044 | Testi: `i:\test.raw`, `raw`, `est.raw` +2. Dati: `tDebugInfo`, `_libc_data` | `memset`, `DirectFsFileOpen`, `IPC_LoadDebugInfo`, `fprintf`, `DirectFsFileClose` +4 | `IPC_DebugProc` |
| `802042c8` | `IPC_RawSave` | 568 | Scrive `RAW_nnnn.srw` con dati a 16 bit. Testi: `i:\DCIM\%03d%5s\RAW_%04d.srw`, `PHOTO`, `IPC info write error!:%s` +3. Dati: `_libc_data` | `memset`, `ConfigGet`, `DirectDcfDirectoryCreate`, `DirectDcfGetDirInfo`, `sprintf` +6 | `IPC_DebugProc` |
| `80204500` | `IPC_DebugProc` | 164 |  | `IPC_GetDebugMode`, `IPC_RawSave`, `IPC_RawLoad`, `IPC_SaveDebugInfo` | `IPC_Setting` |
| `802045a4` | `IPC_LoadDebugScript` | 248 | Legge `i:\ipc_d`: `save raw mode` attiva il RAW, `load raw mode` carica `i:\test.raw`. Testi: `i:\ipc_d`, `save raw mode`, `load raw mode` | `IPC_Defined`, `IPC_FileLoad`, `strcmp`, `I43_GetParamLong`, `DirectDcfDirectoryCreate` | `IPC_GetInfoDebug` |
| `8020469c` | `IPC_GetScaleIndex` | 32 |  | — | `IPC_GetEdgeEnhanceIndex` |
| `802046bc` | `IPC_GetLDCOffset` | 176 | Dati: `ucIndexLDCParam`, `ucIndexLDCTable`, `tParamLDC` +1 | — | `AeGetLDCOffset` |
| `8020476c` | `IPC_GetCurrentParamIndex` | 88 | Dati: `tParamBcf`, `tMovieParamID`, `tStillParamID` +1 | — | `IPC_SaveDebugInfo`, `IPC_GetParamIndex`, `IPC_SetParamIndex` |
| `802047c4` | `IPC_GetI43IpMode` | 68 | Dati: `tParamBcf` | — | `IPC_SetBayerNoise`, `IPC_SetBayerPeak`, `IPC_SetBayerCorrection`, `IPC_SetDemosaic`, `IPC_SetYuvNoise` +7 |
| `80204808` | `IPC_GetParamIndex` | 240 | Dati: `tParamBcf` | `IPC_GetCurrentParamIndex` | `IPC_GetLDCState`, `IPC_GetI43ParamState`, `IPC_SetYuvNoise`, `IPC_SubtractionNR`, `IPC_ChartDetect` +13 |
| `802048f8` | `IPC_SetParamIndex` | 300 | Dati: `tParamBcf` | `IPC_GetCurrentParamIndex` | `IPC_DisableLDC`, `IPC_ResetLDC`, `IPC_SetYuvNoise`, `IPC_SubtractionNR`, `IPC_ChartDetect` +14 |
| `80204a24` | `IPC_GetBayerNoiseIndex` | 488 | Dati: `tParamBcf`, `ucIndexMovieBayerNoiseBnf`, `ucIndexMovieBayerNoiseGnf` +4 | `IPC_GetISOIndex`, `IPC_GetLvIndex` | `IPC_GetBayerNoiseParam` |
| `80204c0c` | `IPC_GetBayerNoiseParam` | 232 | Dati: `tParamBnr_Gnf`, `tParamBnr_Bnf`, `tBayerNR` | `IPC_GetBayerNoiseIndex`, `IPC_GetParamIndex`, `IPC_SetUpdateState`, `IPC_SetParamIndex` | `IPC_SetBayerNoise` |
| `80204cf4` | `IPC_GetBayerPeakIndex` | 316 | Dati: `tParamBcf`, `ucIndexCapBayerPeak`, `ucIndexMovieBayerPeak` +1 | `IPC_GetISOIndex`, `IPC_GetLvIndex` | `IPC_GetBayerPeakParam` |
| `80204e30` | `IPC_GetBayerPeakParam` | 164 | Dati: `tParamBpf` | `IPC_GetBayerPeakIndex`, `IPC_GetParamIndex`, `IPC_SetUpdateState`, `IPC_SetParamIndex` | `IPC_SetBayerPeak` |
| `80204ed4` | `IPC_GetBayerCorrIndex` | 132 | Dati: `tParamBcf`, `ucIndexCapBayerCorr`, `ucIndexMovieBayerCorr` +1 | — | `IPC_GetBayerCorrParam` |
| `80204f58` | `IPC_GetBayerCorrParam` | 156 | Dati: `tParamBcf` | `IPC_GetBayerCorrIndex`, `IPC_GetParamIndex`, `IPC_SetUpdateState`, `IPC_SetParamIndex` | `IPC_SetBayerCorrection` |
| `80204ff4` | `IPC_GetDemosaicIndex` | 132 | Dati: `tParamBcf`, `ucIndexCapDemosaic`, `ucIndexMovieDemosaic` +1 | — | `IPC_GetDemosaicParam` |
| `80205078` | `IPC_GetDemosaicParam` | 156 | Dati: `tParamDemosaic` | `IPC_GetDemosaicIndex`, `IPC_GetParamIndex`, `IPC_SetUpdateState`, `IPC_SetParamIndex` | `IPC_SetDemosaic` |
| `80205114` | `IPC_GetYuvNoiseIndex` | 576 | Dati: `tParamBcf`, `ucIndexCapYuvNoiseClpf`, `ucIndexCapYuvNoiseYlpf` +10 | `IPC_GetISOIndex`, `IPC_GetLvIndex` | `IPC_GetYuvNoiseParam` |
| `80205354` | `IPC_GetYuvNoiseParam` | 360 | Dati: `tParamYuv_Thr`, `tParamYuv_Clpf`, `tParamYuv_Ylpf` +2 | `IPC_GetYuvNoiseIndex`, `IPC_GetParamIndex`, `IPC_SetUpdateState`, `IPC_SetParamIndex` | `IPC_SetYuvNoise` |
| `802054bc` | `IPC_GetYuvPeakIndex` | 316 | Dati: `tParamBcf`, `ucIndexCapYuvPeak`, `ucIndexMovieYuvPeak` +1 | `IPC_GetISOIndex`, `IPC_GetLvIndex` | `IPC_GetYuvPeakParam` |
| `802055f8` | `IPC_GetYuvPeakParam` | 164 | Dati: `tParamYuvPeak` | `IPC_GetYuvPeakIndex`, `IPC_GetParamIndex`, `IPC_SetUpdateState`, `IPC_SetParamIndex` | `IPC_SetYuvPeak` |
| `8020569c` | `IPC_GetChromaAbrrIndex` | 80 | Dati: `ucIndexCapChromaAbrr` | — | `IPC_GetChromaAbrrParam` |
| `802056ec` | `IPC_GetChromaAbrrParam` | 160 | Dati: `tParamCATable` | `IPC_GetChromaAbrrIndex`, `IPC_GetParamIndex`, `IPC_SetUpdateState`, `IPC_SetParamIndex` | `IPC_SetChromaAberration` |
| `8020578c` | `IPC_GetGreyEdgeIndex` | 292 | Dati: `tParamBcf`, `ucIndexCapGreyEdgeTh`, `ucIndexCapGreyEdgeMD` +4 | `IPC_GetISOIndex` | `IPC_GetGreyEdgeParam` |
| `802058b0` | `IPC_GetGreyEdgeParam` | 220 | Dati: `tParamGreyEdgeMD`, `tParamGreyEdgeTh`, `tChromaGre` | `IPC_GetGreyEdgeIndex`, `IPC_GetParamIndex`, `IPC_SetUpdateState`, `IPC_SetParamIndex` | `IPC_SetChromaGreyEdge` |
| `8020598c` | `IPC_GetChromaSuppIndex` | 232 | Dati: `tParamBcf`, `ucIndexViewChromaSupp`, `ucIndexMovieChromaSupp` +1 | `IPC_GetISOIndex` | `IPC_GetChromaSuppParam` |
| `80205a74` | `IPC_GetChromaSuppParam` | 164 | Dati: `tParamChromaSupp` | `IPC_GetChromaSuppIndex`, `IPC_GetParamIndex`, `IPC_SetUpdateState`, `IPC_SetParamIndex` | `IPC_SetChromaSuppression` |
| `80205b18` | `IPC_GetEdgeEnhanceIndex` | 548 | Dati: `ucIndexEdgeSharpness`, `ucIndexEdgeScale`, `tParamBcf` +6 | `IPC_GetScaleIndex`, `IPC_GetISOIndex`, `IPC_GetLvIndex` | `IPC_GetEdgeEnhanceParam` |
| `80205d3c` | `IPC_GetEdgeEnhanceParam` | 316 | Dati: `ucParamNlgfTable`, `uiParamSharpness`, `uwParamFactor` +2 | `IPC_GetEdgeEnhanceIndex`, `IPC_GetParamIndex`, `IPC_SetUpdateState`, `IPC_SetParamIndex` | `IPC_SetEdgeEnhancement` |
| `80205e78` | `IPC_GetZLightIndex` | 652 | Dati: `ucIndexCapZLightHlr`, `ucIndexCapZLightL`, `ucIndexCapZLight` | — | `IPC_GetZLightParam` |
| `80206104` | `IPC_GetZLightParam` | 368 | Dati: `ulParamZLightLTable`, `tParamZLight`, `ulParamZLightHlrTable` +1 | `IPC_GetZLightIndex`, `IPC_GetParamIndex`, `IPC_SetUpdateState`, `IPC_SetParamIndex` | `IPC_SetZLight` |
| `80206274` | `IPC_GetLensDistrIndex` | 344 | Dati: `ucIndexLDCParam`, `ucIndexLDCTable`, `ucIndexLDCRatio` | `IPC_GetInfoMode`, `IPC_GetInfoMinZoomForMovie` | `IPC_GetLensDistrParam` |
| `802063cc` | `IPC_GetLensDistrParam` | 276 | Dati: `ulParamLDCRatio`, `tParamLDC`, `wParamLDCTable` +1 | `IPC_GetLensDistrIndex`, `IPC_GetParamIndex`, `IPC_SetUpdateState`, `IPC_SetParamIndex` | `IPC_SetLensDistortion` |
| `802064e0` | `IPC_GetBlackOffset` | 80 | Dati: `lParamBLE` | `IPC_GetISOIndex` | `IPC_BlackOffset` |
| `80206530` | `IPC_GetSubtractionNR` | 8 | Restituisce sempre 0 | — | `IPC_SubtractionNR` |
| `80206538` | `IPC_GetZoomLDCOff` | 28 | Dati: `ucIndexLDCParam` | — | `IPC_GetRectOnLDC` |
| `80206554` | `IPC_GetRectOnLDC` | 2840 | Dati: `ucIndexLDCParam`, `tParamLDC`, `wParamLDCTable` | `IPC_GetInfoZoom`, `IPC_GetZoomLDCOff`, `IPC_GetSensorWindowEx`, `GetSysSize` | `AeGetFaceDetectionInfo` |
| `8020706c` | `initVertLine` | 280 | Dati: `init.0`, `tVertLines` | `IPC_PreBootDone`, `ConfigGet` | `AwbOpenProcessFrame` |
| `80207184` | `InsertionSort` | 96 |  | — | `GetError` |
| `802071e4` | `GetError` | 428 |  | `InsertionSort` | `IPC_GetPosition` |
| `80207390` | `Adj_VertLog` | 380 | Testi: `i:\COLUMBUS_IEL_VERT.CSV`, `MaxCount,MinThres,MaxThres,AdjCount,Result`, `unt,Result` +8. Dati: `gAdjControl`, `nMaxThreshold`, `tVertLines` +3 | `memset`, `GetDirectFileSize`, `DirectFsFileOpen`, `strlen`, `DirectFsFileWrite` +2 | `IPC_AdjError`, `Adj_VertLine` |
| `8020750c` | `IPC_AdjError` | 56 | Dati: `gTestInfo` | `TM_DrawMessagePos`, `Adj_VertLog`, `PM_ControlInspectionMark` | `IPC_GetPosition`, `IPC_VertLineComp` |
| `80207544` | `IPC_GetPosition` | 624 | Testi: `ADJ NG: OFFSET:%d`. Dati: `nAdjCapCnt`, `wSvBuffer`, `uwOutScale` +4 | `memset`, `IPC_GetSensorWindowEx`, `sprintf`, `IPC_AdjError`, `GetError` | `IPC_VertLineComp` |
| `802077b4` | `IPC_VertLineComp` | 1516 | Testi: `ADJ OK: COUNT:%ld`, `ADJ NG: COUNT:%ld`. Dati: `gTestInfo`, `uwOutScale`, `tVertLines` +4 | `IPC_GetCamInfo`, `AeGetParamInfo`, `IPC_GetSensorWindowEx`, `memset`, `IPC_GetPosition` +3 | `HceCaptureDramManipulation` |
| `80207da0` | `Adj_VertLineDetectCapture` | 196 | Testi: `ce+w` | `I43_SetStatisticsPattern`, `FunctionLEDOn`, `TM_UserDelay`, `AeSetOutInfoAE_OUTINFO_NIGHTF`, `PM_ShutterClose` +6 | `Adj_VertLine` |
| `80207e64` | `Adj_VertLine` | 724 | Testi: `***VERT LINE ADJ INFO***`, `Count:%d`, `Position:%d offset:%d` +1. Dati: `gTestInfo`, `tVertLines`, `nMinThreshold` +3 | `PM_ControlInspectionMark`, `StringCmp_ParamValue`, `Adj_VertLog`, `TM_DrawMessagePos`, `sprintf` +3 | in tabella: `CallBack` |
| `80208138` | `IPC_IsAdjustMode` | 20 | Dati: `gTestInfo` | — | `HceCaptureYUVManipulation` |
