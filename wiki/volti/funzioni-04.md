# Volti: funzioni, parte 4 di 4

[Inizio](../README.md) · [Volti](README.md) · [precedente](funzioni-03.md)

## Tra Hce/ExModule/Face/FR/FR\_Driver/FR\_preview\_driver.c e Hce/ExModule/DIS/STW\_DIS.c

53 funzioni, da `80718cdc` a `8071b08c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80718cdc` | `GetTouchUIPushStatus` | 12 | Restituisce `TouchUIPushStatus` | — | `SD_CaptureHandling` |
| `80718ce8` | `SetTouchUIPushStatus` | 16 | Dati: `TouchUIPushStatus` | — | `UI_preview_main_handler` |
| `80718cf8` | `FD_SetHceStatus` | 12 | Imposta `gFdHceStatus` | — | — |
| `80718d04` | `FD_GetHceStatus` | 12 | Restituisce `gFdHceStatus` | — | — |
| `80718d10` | `FR_SetAFStatus` | 12 | Imposta `gFRAfStatus` | — | `FD_PlayAFSound` |
| `80718d1c` | `FD_FRStatus` | 12 | Restituisce `gFD_FRStatus` | — | `PreviewDZoomIn`, `PreviewZoomIn`, `Af_Get_SysInfo`, `HceMain`, `AeGetFDInfo` +24 |
| `80718d28` | `FD_Get_AFCompleted` | 12 | Restituisce `gIsAFCompleted` | — | `FD_Get_AFState` |
| `80718d34` | `BD_Get_Blink_Capture_3Times_Status` | 12 | Restituisce `gBDCapture3times` | — | `BD_Postprocessing` |
| `80718d40` | `BD_Set_Blink_Capture_3Times_Status` | 12 | Imposta `gBDCapture3times` | — | `CaptureImageMultiple` |
| `80718d4c` | `BD_Get_Blink_Result` | 8 | Breve; unica chiamata a `For_UI_BD_Get_Blink_State` | `For_UI_BD_Get_Blink_State` | `BD_Postprocessing`, `CaptureImage_Interface` |
| `80718d54` | `FD_SelfShotTimer` | 96 | Dati: `gIsSelfFDTimerRunning` | `I43_SetTimer`, `GetHceStatus` | `FD_Process`, `FD_Thread_Control`, `FD_SetMode`, `FD_SelfShotTimerHandler`, `FD_FRExceptionForUI` +1 |
| `80718db4` | `FD_Process` | 116 | Dati: `gCurrentError` | `FD_FRStatus`, `FD_SelfShotTimer`, `For_UI_FD_Processing` | `HceViewYUVManipulation` |
| `80718e28` | `EnqueueSelfShotGudieMsg` | 212 |  | `HMQ_PutMessage` | `HCE_WaitForMsg` |
| `80718efc` | `FD_Thread_Create` | 80 | Dati: `once.2` | `For_UI_FD_Task_start`, `For_UI_FR_Task_start` | `HceMain`, `S_SetBootEvent`, `HCE_ChangeHCEMode4Bootup` |
| `80718f4c` | `BD_Postprocessing` | 132 | Dati: `gIsDrawBlinkErrorMessage` | `BD_Get_Blink_Capture_3Times_Status`, `FD_FRStatus`, `For_UI_BD_Postprocessing`, `BD_Get_Blink_Result`, `I43_SendHCEMessage` | `HceCaptureYUVManipulation` |
| `80718fd0` | `BD_DELAY_SHOW_BD_MSG` | 100 | Dati: `gIsDrawBlinkErrorMessage` | `I43_SendHCEMessage`, `OsThreadSleepMS`, `HCE_WaitForMsg` | `HCE_OnNewMode` |
| `80719034` | `FD_Set_AFCompleted` | 12 | Imposta `gIsAFCompleted` | — | `CommonProcessForReleasedShutter1`, `AFSoundnMark` |
| `80719040` | `FD_Set_AFSoundPlaying` | 12 | Imposta `gIsAFSoundPlaying` | — | — |
| `8071904c` | `FD_Get_AFSoundPlaying` | 12 | Restituisce `gIsAFSoundPlaying` | — | — |
| `80719058` | `FD_Get_AFState` | 136 | Dati: `sActionButtons`, `sCurrButtons` | `AeGetOutInfoAE_OUTINFO_SH1FLAG`, `FD_Get_AFCompleted`, `Af_Get_OutInfo` | `FD_DrawWindow`, `FD_PlayAFSound` |
| `807190e0` | `FD_AFSound` | 160 | Dati: `sActionButtons`, `sCurrButtons`, `bAfSoundStarted` | `ConfigGet`, `AudioComm_SoundOn`, `AudioComm_DirectPlayWav`, `HCE_WaitForMsg` | `FD_PlayAFSound` |
| `80719180` | `FD_PlayAFSound` | 336 | Dati: `Face_Info`, `sKeyBuff` | `FD_FRStatus`, `ConfigGet`, `GetIsSoundFinished`, `FD_Get_AFState`, `FD_AFSound` +1 | `AFSoundnMark` |
| `807192d0` | `SD_SetStatus` | 12 | Imposta `gIsSmileCapturing` | — | `SD_CaptureHandling` |
| `807192dc` | `SD_GetStatus` | 12 | Restituisce `gIsSmileCapturing` | — | `TeleButtonPressedForCaptureMode`, `WideButtonPressedForCaptureMode`, `Check_Sh1Press_Return_Condition` |
| `807192e8` | `SD_SetPermitToCapture` | 12 | Imposta `gSDPermitToCapture` | — | `TeleButtonPressedForCaptureMode`, `WideButtonPressedForCaptureMode`, `TeleButtonPressedForVideoMode`, `WideButtonPressedForVideoMode`, `CommonProcessForReleasedShutter1` +2 |
| `807192f4` | `SD_GetPermitToCapture` | 12 | Restituisce `gSDPermitToCapture` | — | `SD_CaptureHandling` |
| `80719300` | `SD_CaptureHandling` | 576 | Testi: `Not Idle %d`, `ce+w`. Dati: `gModeStatus`, `sCurrButtons`, `sKeyBuff` | `Check_Sh1Press_Return_Condition`, `GetPicsLeft`, `SD_GetPermitToCapture`, `AF_GetZoomStatus`, `GetHceStatus` +20 | `HceMain`, `HCE_OnUserMsg` |
| `80719540` | `FD_Initial` | 32 |  | `For_UI_FD_init_uninit_Control`, `For_UI_FR_init_uninit_Control` | `FD_Thread_Control`, `FD_SetMode`, `FdListEngineInit` |
| `80719560` | `FD_Thread_Control` | 140 | Dati: `bFDControlOnSelfShotSound` | `FD_FRStatus`, `FD_SelfShotTimer`, `FD_Initial`, `For_UI_FD_Control`, `For_UI_FR_Control` | `FuncButtonPressedForCaptureMode`, `CommonProcessForReleasedShutter1`, `DirectionButtonPressedForFunction`, `FuncButtonPressedForFunction`, `Sh1ButtonPressedForFuncMode` +5 |
| `807195ec` | `FD_UnInitial` | 88 | Dati: `frDeviceBusy` | `For_UI_Get_fd_running`, `OsThreadSleepMS`, `For_UI_FD_init_uninit_Control`, `For_UI_FR_init_uninit_Control` | `FD_SetMode` |
| `80719644` | `FD_SetMode` | 304 | Dati: `gFD_FRStatus`, `bFDControlOnSelfShotSound` | `FD_Initial`, `From_UI_Set_face_mode`, `For_UI_FD_Control`, `S_SetBootEvent`, `For_UI_FR_Control` +2 | `HCE_PCConstructor`, `HCE_PlaybackConstructor`, `HCE_TestConstructor`, `FD_FRSetStatus_ForUI`, `CaptureImageSingle` +9 |
| `80719774` | `FD_SelfShotTimerHandler` | 420 | Dati: `gIsAFSoundPlaying`, `gIsSelfFDTimerRunning`, `bSelfShotSound` +1 | `GetHceStatus`, `GetIsChangeMode`, `CheckADCPressedButton`, `IsPlayButtonPressed`, `IsSh1ButtonPressed` +9 | `TimerHandler` |
| `80719918` | `FD_SetSizeInfoForDrawingFDBOX` | 8 | Vuota: non fa nulla | — | `SetSize`, `HCE_ChangeHCEMode4Bootup` |
| `80719920` | `FB_BeautyProcess` | 8 | Breve; unica chiamata a `For_UI_Facebeauty_Postprocessing` | `For_UI_Facebeauty_Postprocessing` | — |
| `80719928` | `RF_RedeyeFixProcess` | 8 | Breve; unica chiamata a `For_UI_RedeyeFix_Postprocessing` | `For_UI_RedeyeFix_Postprocessing` | `HceCaptureYUVManipulation` |
| `80719930` | `FD_FRSetStatus_ForUI` | 24 |  | `FD_SetMode` | `FD_FRExceptionForUI` |
| `80719948` | `FD_FRExceptionForUI` | 748 | Dati: `gModeStatus`, `Fn_pause_step.0`, `preview_pause_step.1` | `UI_Get_Function_State`, `UI_Get_Preview_State`, `FD_FRStatus`, `UI_Get_Capture_State`, `For_UI_FD_Control` +5 | `HceMain`, `PrimaryButtonHandler` |
| `80719c34` | `FR_GetFRRectInfo` | 12 | Dati: `olaFRFaceDisplayInfo` | — | — |
| `80719c40` | `SetSF_Values` | 12 | Imposta `ubSFOnflag` | — | `AeSetNoSFMode`, `AeSetSFvalueHighlight`, `ASRBasicSet`, `AEDISDecide` |
| `80719c4c` | `ASRBasicSet` | 60 |  | `AeGetParamInfo`, `SetSF_Values` | `AeSetASRBasicSet` |
| `80719c88` | `AEDISDecide` | 76 |  | `AeGetSysInfoTVZoomFL`, `AeGetParamInfo`, `SetSF_Values` | — |
| `80719cd4` | `AEDISTValue` | 136 |  | `AeGetParamInfo`, `GetSF_Values`, `TvSvChangeForDIS_Single`, `DIS_Get_ResultTv`, `DIS_Get_ResultSv` +3 | — |
| `80719d5c` | `SFValueAccordingToLvAndSize` | 88 | Dati: `ubHandShakeWarning` | `AeSetOutInfoAE_OUTINFO_HAND` | — |
| `80719db4` | `MakeASRImage` | 32 | Breve; unica chiamata a `AD_SWDIS_MainFunc` | `AD_SWDIS_MainFunc` | `ASRCaptureDramManipulation` |
| `80719dd4` | `ASRCaptureDramManipulation` | 64 |  | `GetSF_Values`, `MakeASRImage` | `HceCaptureDramManipulation` |
| `80719e14` | `TvSvChangeForDIS_Single` | 108 | Dati: `AE_Tvalue`, `AE_Svalue`, `Temp_AE_Tvalue` +1 | — | `AEDISTValue` |
| `80719e80` | `DIS_Get_ResultTv` | 12 | Restituisce `Temp_AE_Tvalue` | — | `AEDISTValue` |
| `80719e8c` | `DIS_Get_ResultSv` | 12 | Restituisce `Temp_AE_Svalue` | — | `AEDISTValue` |
| `80719e98` | `Set_DIS_parameter` | 128 | Dati: `DIS_ImageWidth_Half`, `DIS_ImageHeight_Half`, `DIS_ImagePadding_Half` +7 | — | `AD_SWDIS_Main`, `AD_SWDIS_Main_Cop` |
| `80719f18` | `HandShakeReduction_LowISO` | 1556 | Dati: `DIS_ImageHeight_Half`, `DIS_ImageJump_Half`, `DIS_ImagePadding_Half` +1 | — | `AD_SWDIS_Main` |
| `8071a52c` | `HandShakeReduction_HighISO` | 1340 | Dati: `DIS_ImageHeight_Half`, `DIS_ImageJump_Half`, `DIS_ImagePadding_Half` +1 | — | `AD_SWDIS_Main` |
| `8071aa68` | `HandShakeReduction_HighISO_Cop` | 1572 | Dati: `DIS_ImageHeight_Quat`, `DIS_ImageJump_Half`, `DIS_ImagePadding_Half` +1 | — | `AD_SWDIS_Main_Cop` |
| `8071b08c` | `HandShakeReduction_LowISO_Cop` | 1352 | Dati: `DIS_ImageHeight_Quat`, `DIS_ImageJump_Half`, `DIS_ImagePadding_Half` +1 | — | `AD_SWDIS_Main_Cop` |
