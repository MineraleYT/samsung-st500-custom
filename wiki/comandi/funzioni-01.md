# Tasti, tocco, movimento e vibrazione: funzioni, parte 1 di 3

[Inizio](../README.md) · [Tasti, tocco, movimento e vibrazione](README.md) · [successiva](funzioni-02.md)

## Funzioni sparse

7 funzioni, da `8071d29c` a `8071f314`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8071d29c` | `HapticSound_StopWav` | 84 |  | `GetIsSoundFinished`, `AudioComm_SoundOff`, `AudioComm_SoundOn`, `I43_PlaybackClipCmd`, `HCE_WaitForMsg` | `PlaySound_MenuInOut`, `PlaySound_UpDown`, `PlaySound_Gesture`, `PlaySound_MultiMedia`, `PlaySound_MenuBack` +22 |
| `8071ed90` | `HapticSound_SetWaitCompleteMsg` | 12 | Imposta `bWaitCompleteMsg` | — | — |
| `8071ed9c` | `HapticSound_GetWaitCompleteMsg` | 12 | Restituisce `bWaitCompleteMsg` | — | `HCE_WaitForMsg` |
| `8071eda8` | `HapticSound_Play` | 1364 | Testi: `B:\wave\`. Dati: `HapticSoundState`, `first_load.0`, `gWavID.1` +5 | `GetHceStatus`, `Get_soundnhaptic_use_tmp_setting`, `ConfigGet`, `S_SetBootEvent`, `AudioComm_SoundOn` +14 | `ViewImage_ShiftPrev`, `ViewImage_ShiftNext`, `Animation_Ready`, `Animation_Move`, `Animation_Destory_Fast` +22 |
| `8071f2fc` | `HapticSound_PlaySecond` | 12 | Breve; unica chiamata a `HapticSound_Play`. Dati: `gSoundId` | `HapticSound_Play` | — |
| `8071f308` | `HapticSound_GetWaitMsg` | 12 | Restituisce `gSoundWaitMsg` | — | — |
| `8071f314` | `HapticSound_SetWaitMsg` | 12 | Imposta `gSoundWaitMsg` | — | `HCE_WaitForMsg` |

## Pulsanti

143 funzioni, da `80721740` a `80728260`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80721740` | `BatteryGetLevel` | 36 | Breve; unica chiamata a `I43_GetParam` | `I43_GetParam` | `BatteryStartLvlChk`, `TM_SetBatLevel_Check`, `AdjCheck_LockLevel`, `PM_DisplayBatValue`, `FirmwareUpgrade` +5 |
| `80721764` | `BatteryCheck_PB` | 160 | Dati: `sSysSet`, `pTXCardCheckModule` | `BatteryGetLevel`, `BatteryConfigGet`, `GetHceStatus`, `HCE_SetVirtualHCEMode`, `_tx_thread_terminate` | `PB_CopyFile`, `Restoration`, `editmovie_status`, `AVI_Trimming` |
| `80721804` | `BatteryExceptionHandler` | 228 | Dati: `sSysSet`, `gModeStatus`, `sKeyBuff` | `BatteryGetLevel`, `AudioComm_CtrlMicPower`, `SetIsPowerOff`, `BatteryConfigGet`, `Power_Dial_Playback_OnWiseShot` | `HceCaptureYUVManipulation` |
| `807218e8` | `BatterySetTimer` | 40 | Dati: `sSysSet` | `I43_SetTimer` | `BatteryCheckLevel` |
| `80721910` | `BatteryCheckLevel` | 364 | Dati: `sSysSet` | `BatteryGetLevel`, `GetSysChargingStrobo`, `BatteryConfigGet`, `BatterySetTimer` | `HceMain`, `HCE_WaitForMsg` |
| `80721a7c` | `S_SetBootEvent` | 300 | Testi: `Load ELF4(%d)...`. Dati: `S_info`, `garbage_loading_start.0`, `_libc_data` +1 | `TSP_ThreadGetState`, `TSP_ThreadPause`, `fprintf`, `I43_SetBootEvent`, `HCE_WaitForMsg` +5 | `HCE_PCConstructor`, `HCE_TestConstructor`, `FD_SetMode`, `HapticSound_Play`, `Tautology_StartThread` +15 |
| `80721ba8` | `Init_CheckRTC` | 8 | Breve; unica chiamata a `HCE_CheckTime` | `HCE_CheckTime` | via puntatore: `Init_HmCreate` |
| `80721bb0` | `Init_CheckBattLv` | 68 | Dati: `sSysSet` | `I43_GetParam` | `HCE_ChangeHCEMode4Bootup`, `CaptureConstructor`, `AviCaptureConstructor` |
| `80721bf4` | `HostGetMsgAccelerator` | 120 |  | `OsThreadSleepMS`, `I43_SendHCEMessage` | via puntatore: `HceMain` |
| `80721c6c` | `Init_Skip1stButtonMsg` | 352 | Dati: `sCurrButtons` | — | `HceMain`, `HCE_WaitForMsg` |
| `80721dcc` | `CheckBootupCapture` | 132 | Dati: `gOsdLoaded`, `gBootCaptureEnable` | `IsSh2ButtonPressed`, `OsThreadSleepMS`, `I43_SendHCEMessage` | — |
| `80721e50` | `Init_HceVariables` | 908 | Dati: `sSysSet`, `gSYSTEM`, `S_info` +13 | `I43_GetCOACHVersion`, `SetFWVersion`, `SetIsDZoomProcessing`, `SetIsNin1SaveDone`, `SetIsSoundFinished` +11 | `Init_HceProc`, `Init_HmCreate` |
| `807221dc` | `Init_HceProc` | 144 | Dati: `S_info`, `gAdjControl` | `Init_HceVariables`, `OTS_SetOtsUnintEnabled`, `OTS_SetStatus`, `OTS_SetCountMode`, `OTS_SetInitPostion` +3 | `HceMain` |
| `8072226c` | `Init_LoadResource` | 408 | Testi: `c:\LSCLUT%d.BIN`, `c:\DEFECTIVEPIXEL0.BIN`, `c:\DEFECTIVEPIXEL1.BIN` +2. Dati: `gbLoadLSCT`, `gbLoadDefect` | `AeHWGetConfig`, `AeSetLSCAdjustTableCount`, `sprintf`, `GetDirectFileSize`, `AeReadLensShading` +4 | `HceMain` |
| `80722404` | `DrawStartImage` | 188 | Testi: `B:\JPEG\STARTIMG2.JPG`, `B:\IMG01234.JPG`. Dati: `sUserImage` | `I43_SetParam`, `set_start_image_info`, `I43_DrawFile` | `Init_HmCreate` |
| `807224c0` | `Init_HmCreate` | 2124 | Testi: `FB off(%d)`, `Init_CheckRTC`, `i:\C_IELOIS.HEX` +2. Dati: `S_info`, `gSYSTEM`, `gBootCaptureEnable` +8 | `HostGetMessage`, `HceRegisterAvCodec`, `Init_HceVariables`, `fprintf`, `PowerOffCoach` +38 | `HceMain`, `HCE_OnCreate` |
| `80722d0c` | `Btn_ConfigXLGPIOButtonDrv` | 8 | Vuota: non fa nulla | — | — |
| `80722d14` | `Btn_ConfigSFGPIOButtonDrv` | 8 | Vuota: non fa nulla | — | — |
| `80722d1c` | `Btn_ConfigFGPIOButtonDrv` | 8 | Vuota: non fa nulla | — | — |
| `80722d24` | `Btn_ConfigFExtGPIOButtonDrv` | 16 | Breve; unica chiamata a `I43_ConfigButtonDrvEx` | `I43_ConfigButtonDrvEx` | `ButtonInit` |
| `80722d34` | `Btn_ConfigPWMButtonDrv` | 16 | Breve; unica chiamata a `I43_ConfigButtonDrvEx` | `I43_ConfigButtonDrvEx` | `ButtonInit` |
| `80722d44` | `Btn_ConfigAUDButtonDrv` | 8 | Vuota: non fa nulla | — | — |
| `80722d4c` | `Btn_ConfigUARTButtonDrv` | 16 | Breve; unica chiamata a `I43_ConfigButtonDrvEx` | `I43_ConfigButtonDrvEx` | `ButtonInit` |
| `80722d5c` | `GetADC_Port` | 44 |  | — | `ConfigButtonRepeatDelay`, `IsFnButtonPressed`, `IsEffectButtonPressed`, `IsLeftButtonPressed`, `IsRightButtonPressed` +5 |
| `80722d88` | `ConfigButtonRepeatDelay` | 268 | Dati: `gModeStatus` | `GetADC_Port`, `I43_ConfigButtonDrvEx` | `HCE_PZoomConstructor`, `HCE_PAviConstructor`, `HCE_PlaybackConstructor`, `HCE_ThumbnailsConstructor`, `CaptureConstructor` +3 |
| `80722e94` | `GetModeDialValue` | 28 | Breve; unica chiamata a `GetAdcValue` | `GetAdcValue` | — |
| `80722eb0` | `GetBatLevel` | 36 | Breve; unica chiamata a `I43_GetParam` | `I43_GetParam` | `OIS_Download`, `BatReCheck`, `FlashCharge`, `TimerRecording_CheckBat`, `TimerHandler` +1 |
| `80722ed4` | `ButtonHandlerEnable` | 24 | Dati: `sKeyBuff` | — | `CHK_Zoom_Error`, `BatteryStartLvlChk`, `HceMain`, `HceCaptureSequenceCB`, `Af_DefocusWrite2E2PRom` +6 |
| `80722eec` | `BatReCheck` | 296 | Dati: `sSysSet`, `gModeStatus` | `GetBatLevel`, `ConfigGet`, `SetIsPowerOff`, `ButtonHandlerEnable`, `OSDClearScreen` +2 | `CaptureImageContinuous` |
| `80723014` | `Btn_ModeDialProcessKey` | 8 | Vuota: non fa nulla | — | — |
| `8072301c` | `Btn_LcdOn_inSaveMode` | 448 | Dati: `fLcdauto_dark`, `sSysSet`, `sCurrButtons` +1 | `PwmTimerLedDisable`, `TSP_ThreadPause`, `TSP_ThreadChangeInterval`, `Display_LCDOn`, `TSP_ThreadResume` +1 | `HandleButtonMessage` |
| `807231dc` | `Btn_UsbConnection` | 152 | Dati: `gAdjControl`, `gSYSTEM`, `gModeStatus` | `PowerOffCoach`, `SetIsGoThroughIdle`, `HCE_SetVirtualHCEMode`, `ButtonHandlerEnable`, `SetSysShootMode` | `PM_Load`, `HandleButtonMessage` |
| `80723274` | `Btn_PlayButtonProcessKey` | 936 | Dati: `sSysSet`, `sCurrButtons`, `gSYSTEM` +8 | `GetHceStatus`, `GetIsModeChangeDone`, `SetCurrentModeStatus`, `GetNextCaptureMode`, `SetNextModeStatus` +9 | `HandleButtonMessage` |
| `8072361c` | `Btn_HdmiButtonProcessKey` | 8 | Vuota: non fa nulla | — | — |
| `80723624` | `Btn_TvButtonProcessKey` | 180 | Dati: `gAdjControl`, `gModeStatus`, `uwFromWhereToPB` +1 | `HCE_SetVirtualHCEMode`, `GetCurrentModeStatus`, `GetPreviousModeStatus`, `SetIsModeChangeDone` | `HandleButtonMessage`, `HCE_ChangeHCEMode4Bootup` |
| `807236d8` | `Btn_PowerButtonProcessKey` | 448 | Dati: `gModeStatus`, `skip_powerbtn.0`, `gSYSTEM` +2 | `LogFile_Type_PowerOff`, `Flash_StopCharging`, `GetAngleShotStatus`, `SetNextModeStatus`, `PowerOffCoach` +10 | `HandleButtonMessage` |
| `80723898` | `Btn_ShutterButtonProcessKey` | 380 | Dati: `sActionButtons`, `sCurrButtons`, `CalibrationModeOn` +2 | — | `HandleButtonMessage` |
| `80723a14` | `Btn_Sh1OnPlaybackMode` | 416 | Testi: `%s`, `playback gMenuOnScreen = TRUE`. Dati: `gModeStatus`, `gPb_state`, `gSlideShow` +5 | `GetHceStatus`, `GetNextCaptureMode`, `HCE_SetVirtualHCEMode`, `SetSysShootMode`, `GetNextModeStatus` +3 | `HandleButtonMessage` |
| `80723bb4` | `Btn_ResetTimerVariables` | 104 | Dati: `sSysSet`, `gulAutoPowerOffTimeSec` | `ConfigGet` | `HceMain`, `HandleButtonMessage`, `SetSystemTimer` |
| `80723c1c` | `ResetButtonBuff` | 52 | Breve; unica chiamata a `ButtonHandlerEnable`. Dati: `sCurrButtons` | `ButtonHandlerEnable` | `PostProcessStopQP`, `HCE_SetVirtualHCEMode` |
| `80723c50` | `CheckADCPressedButton` | 76 |  | `GetAdcValue` | `PreviewDZoomOut`, `PreviewDZoomIn`, `Check_LongKey`, `FD_SelfShotTimerHandler` |
| `80723c9c` | `IsOisButtonPressed` | 8 | Restituisce sempre 0 | — | — |
| `80723ca4` | `IsFdButtonPressed` | 8 | Restituisce sempre 0 | — | — |
| `80723cac` | `IsFnButtonPressed` | 44 |  | `GetADC_Port`, `GetAdcValue` | — |
| `80723cd8` | `IsEffectButtonPressed` | 44 |  | `GetADC_Port`, `GetAdcValue` | — |
| `80723d04` | `IsLeftButtonPressed` | 44 |  | `GetADC_Port`, `GetAdcValue` | `PM_WavInteractiveTest` |
| `80723d30` | `IsRightButtonPressed` | 44 |  | `GetADC_Port`, `GetAdcValue` | `PM_WavInteractiveTest` |
| `80723d5c` | `IsUpButtonPressed` | 44 |  | `GetADC_Port`, `GetAdcValue` | — |
| `80723d88` | `IsDownButtonPressed` | 44 |  | `GetADC_Port`, `GetAdcValue` | — |
| `80723db4` | `IsEnterButtonPressed` | 44 |  | `GetADC_Port`, `GetAdcValue` | `PM_WavInteractiveTest` |
| `80723de0` | `IsTeleButtonPressed` | 104 | Dati: `sSysSet`, `sCurrButtons` | `Get_TestProc_Capture_Enable`, `GetADC_Port`, `GetAdcValue` | `CheckDZoomLongKeyBtn`, `HCE_PZoomConstructor`, `SD_CaptureHandling`, `is_not_s1_exception`, `OTS_ControlThread` +6 |
| `80723e48` | `IsWideButtonPressed` | 104 | Dati: `sSysSet`, `sCurrButtons` | `Get_TestProc_Capture_Enable`, `GetADC_Port`, `GetAdcValue` | `CheckDZoomLongKeyBtn`, `SD_CaptureHandling`, `is_not_s1_exception`, `OTS_ControlThread`, `CheckAdjData` +4 |
| `80723eb0` | `IsSh1ButtonPressed` | 36 | Breve; unica chiamata a `ReadGpioButton` | `ReadGpioButton` | `Sub_Wait_Key`, `FirmwareUpgradeStandard`, `SD_CaptureHandling`, `FD_SelfShotTimerHandler`, `PostProcessStopQP` +11 |
| `80723ed4` | `IsSh2ButtonPressed` | 36 | Breve; unica chiamata a `ReadGpioButton` | `ReadGpioButton` | `Sub_Wait_Key`, `HceCaptureSequenceCB`, `SD_CaptureHandling`, `CheckBootupCapture`, `PostProcessStopQP` +3 |
| `80723ef8` | `IsTVConnected` | 36 | Breve; unica chiamata a `ReadGpioButton` | `ReadGpioButton` | `AeHWScreenTextOut`, `FR_DCM_draw_bar`, `config_layout`, `ViewImage_SetLayout`, `modify_coordinate_by_ratio` +44 |
| `80723f1c` | `IsHDMI_HPDConnected` | 8 | Restituisce sempre 0 | — | `FR_DCM_draw_bar`, `modify_coordinate_by_ratio`, `ViewImage_GetCoordinate`, `draw_image`, `Animation_Move` +3 |
| `80723f24` | `IsHPConnected` | 8 | Restituisce sempre 0 | — | `Audio_CheckGPIOPort`, `AudioComm_SetOutPort`, `AudioComm_SetOutPort4BootUp`, `PlaySound_StartUpOnBoot` |
| `80723f2c` | `IsPowerButtonPressed` | 36 | Breve; unica chiamata a `ReadGpioButton` | `ReadGpioButton` | `Sub_Wait_Touch`, `Cmd_RTCCheckByManual`, `Cmd_RtcCheck`, `Cmd_RTCCheck`, `Cmd_Wait` +13 |
| `80723f50` | `IsPlayButtonPressed` | 68 |  | `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `ReadGpioButton` | `HCE_PlaybackConstructor`, `Sub_Wait_Touch`, `SD_CaptureHandling`, `FD_SelfShotTimerHandler`, `TestProc` +6 |
| `80723f94` | `Btn_PlayButtonRepetition` | 124 |  | `IsValidPBKey`, `OsThreadSleepMS`, `IsPlayButtonPressed` | — |
| `80724010` | `IsSlideButtonPressed` | 8 | Restituisce sempre 0 | — | — |
| `80724018` | `Btn_Sh1KeyPushIsr` | 64 | Dati: `gCoachMode`, `uiErasesound`, `gRecordStatus` | — | via puntatore: `Btn_FuncDefinition_ShutterGPIO` |
| `80724058` | `Btn_Sh2KeyPushIsr` | 56 | Dati: `gCoachMode`, `gRecordStatus`, `uiErasesound` | — | via puntatore: `Btn_FuncDefinition_ShutterGPIO` |
| `80724090` | `Btn_EnableSh1KeyPushInterrupt` | 16 | Breve; unica chiamata a `I43_SetGPIOFunc` | `I43_SetGPIOFunc` | `CaptureVideoClip` |
| `807240a0` | `Btn_EnableSh2KeyPushInterrupt` | 16 | Breve; unica chiamata a `I43_SetGPIOFunc` | `I43_SetGPIOFunc` | `CaptureVideoClip` |
| `807240b0` | `Btn_DisableSh1KeyPushInterrupt` | 16 | Breve; unica chiamata a `I43_SetGPIOFunc` | `I43_SetGPIOFunc` | `CaptureVideoClip` |
| `807240c0` | `Btn_DisableSh2KeyPushInterrupt` | 16 | Breve; unica chiamata a `I43_SetGPIOFunc` | `I43_SetGPIOFunc` | `CaptureVideoClip` |
| `807240d0` | `CheckButtonPressed` | 60 | Dati: `sCurrButtons` | — | `OBJ_Get_StateButtonTele`, `OBJ_Get_StateButtonWide`, `CheckTouchInputExcetption` |
| `8072410c` | `CheckTouchInputExcetption` | 88 |  | `UI_Get_Touch_Status`, `CheckButtonPressed`, `GetHceStatus` | `HceMain` |
| `80724164` | `Hce_ButtonEnable` | 20 | Breve; unica chiamata a `I43_ButtonEnable`. Dati: `gButtonEnable` | `I43_ButtonEnable` | `AfZoomDrv_WaitZoomRelease_STS`, `AfZoomDrv_SMacroZoomMoveWide`, `Zoom_Shifting`, `AfLensDrv_ZoomTrack_STS`, `ConnectPrinter` +10 |
| `80724178` | `ButtonInit` | 192 | Dati: `S_info`, `sOldButtons`, `sCurrButtons` | `Hce_ButtonEnable`, `I43_ConfigButtonDrvEx`, `Btn_ConfigPWMButtonDrv`, `Btn_ConfigFExtGPIOButtonDrv`, `Btn_ConfigUARTButtonDrv` | `Cmd_RTCCheck`, `PM_SerialCheck`, `Init_HmCreate` |
| `80724238` | `GetAdcValue` | 204 | Chiama tramite puntatore | `I43_GetParam` | `GetModeDialValue`, `CheckADCPressedButton`, `IsFnButtonPressed`, `IsEffectButtonPressed`, `IsLeftButtonPressed` +6 |
| `80724304` | `Btn_ResetMultiButton` | 40 | Dati: `sActionButtons`, `sKeyBuff` | — | `HandleButtonMessage` |
| `8072432c` | `HandleButtonMessage` | 2940 | Testi: `Go HCE_PowerOff`, `PM END...POWER OFF`. Dati: `sSysSet`, `fLcdauto_dark`, `gModeStatus` +13 | `Flash_StopCharging`, `Btn_ResetTimerVariables`, `GetSysOSDInfo`, `UI_fn_timer_control`, `GetHceStatus` +28 | `HceMain`, `HCE_SecOnButtonNotification` |
| `80724ea8` | `CaptureModeProcessKeys` | 720 | Dati: `sActionButtons`, `sCurrButtons`, `sKeyBuff` +1 | `Sh2ButtonPressedForCaptureMode`, `Sh1ButtonPressedForCaptureMode`, `EffectButtonPressedForCaptureMode`, `Sh1ButtonReleasedForCaptureMode`, `Sh2ButtonReleasedForCaptureMode` +8 | `SpecialFRModeProcessKeys`, `PrimaryButtonHandler` |
| `80725178` | `SpecialFRModeProcessKeys` | 8 | Breve; unica chiamata a `CaptureModeProcessKeys` | `CaptureModeProcessKeys` | `PrimaryButtonHandler` |
| `80725180` | `MenuProcessKeys` | 276 | Dati: `sActionButtons`, `sCurrButtons`, `isMenuButtonPass` | `DirectionButtonPressedForMenuMode`, `Sh1ButtonPressedForMenuMode`, `EffectButtonPressedForMenu` | `PrimaryButtonHandler` |
| `80725294` | `ProdInitProcessKeys` | 196 | Dati: `sActionButtons`, `sCurrButtons` | `DirectionButtonPressedForProdInitMode` | `PrimaryButtonHandler` |
| `80725358` | `FunctionProcessKeys` | 304 | Dati: `sActionButtons`, `sCurrButtons` | `DirectionButtonPressedForFunction`, `Sh1ButtonPressedForFuncMode`, `FuncButtonPressedForFunction`, `EffectButtonPressedForFunction` | `PrimaryButtonHandler` |
| `80725488` | `EffectMenuProcessKeys` | 268 | Dati: `sActionButtons`, `sCurrButtons` | `EffectButtonPressedForEffectMenuMode`, `Sh1ButtonPressedForEffectMenuMode`, `DirectionButtonPressedForEffectMenuMode` | `PrimaryButtonHandler` |
| `80725594` | `VideoModeProcessKeys` | 628 | Dati: `sActionButtons`, `sCurrButtons`, `sKeyBuff` | `Sh2ButtonPressedForVideoMode`, `Sh1ButtonPressedForVideoMode`, `EffectButtonPressedForVideoMode`, `Sh1ButtonReleasedForVoideoMode`, `Sh2ButtonReleasedForVoideoMode` +8 | `PrimaryButtonHandler` |
| `80725808` | `VoiceModeProcessKeys` | 244 | Dati: `sActionButtons`, `sCurrButtons`, `sKeyBuff` | `Sh2ButtonPressedForVoiceMode`, `Sh1ButtonPressedForVoiceMode`, `DirectionButtonPressedForVoiceMode`, `Sh1ButtonReleasedForVoiceMode`, `Sh2ButtonReleasedForVoiceMode` | `PrimaryButtonHandler` |
| `807258fc` | `PostProcessStopQP` | 228 | Dati: `gQuickViewStopByBtn`, `sActionButtons`, `sCurrButtons` | `SetHceStatus`, `IsSh2ButtonPressed`, `ResetButtonBuff`, `I43_SendHCEMessage`, `IsSh1ButtonPressed` | `HceMain`, `HCE_WaitForMsg` |
| `807259e0` | `SetQuickViewStatus` | 12 | Imposta `gGuickPreviewStop` | — | `HceMain`, `HCE_WaitForMsg` |
| `807259ec` | `GetQuickViewStatus` | 12 | Restituisce `gGuickPreviewStop` | — | `SecondaryButtonHandler` |
| `807259f8` | `SecondaryButtonHandler` | 520 | Dati: `sActionButtons`, `sCurrButtons`, `sKeyBuff` +2 | `GetHceStatus`, `FrontLCD_GetQuickViewWaitFlag`, `GetQuickViewStatus`, `FrontLCD_DrawPreviewOSD`, `OSDButtonEvent` +7 | `HCE_OnBeautyShotSecondaryKeys`, `HCE_OnEasySecondaryKeys`, `HCE_OnProgramSecondaryKeys`, `HCE_OnManualSecondaryKeys`, `HCE_OnBacklightSecondaryKeys` +17 |
| `80725c00` | `PrimaryButtonHandler` | 984 | Dati: `sActionButtons`, `gFuncOnScreen`, `gModeStatus` +4 | `UI_Get_Capture_State`, `UI_Get_Preview_State`, `UI_Get_Function_Item`, `UI_Get_Function_State`, `UI_Capture_State_Reset` +18 | `HCE_OnBeautyShotProcessKeys`, `HCE_OnEasyProcessKeys`, `HCE_OnGuideProcessKeys`, `HCE_OnProgramProcessKeys`, `HCE_OnManualProcessKeys` +20 |
| `80725fd8` | `Check_Sh2Press_Return_Condition` | 84 |  | `GetHceStatus` | `Sh2ButtonPressedForVideoMode`, `Sh2ButtonPressedForCaptureMode` |
| `8072602c` | `DirectionButtonPressedForCaptureMode` | 208 | Chiama tramite puntatore | `GetHceStatus`, `OBJTracking_GetStatus`, `OSDButtonEvent`, `OBJTracking_SetStatus`, `OBJTracking_Destroy` | `CaptureModeProcessKeys` |
| `807260fc` | `TeleButtonPressedForCaptureMode` | 232 | Dati: `gOsdInitThread`, `sSysSet`, `gFullMode` | `UI_Get_Touch_Status`, `UI_Set_Button_Status`, `SD_GetStatus`, `GetHceStatus`, `SD_SetPermitToCapture` +4 | `CaptureModeProcessKeys` |
| `807261e4` | `TeleButtonReleasedForCaptureMode` | 116 | Dati: `gFullMode` | `UI_Check_fn_timer_Condition`, `GetHceStatus`, `SmartAuto_MacroDetection_Botton_Proc` | `CaptureModeProcessKeys` |
| `80726258` | `WideButtonPressedForCaptureMode` | 224 | Dati: `gOsdInitThread`, `gFullMode` | `UI_Get_Touch_Status`, `UI_Set_Button_Status`, `SD_GetStatus`, `GetHceStatus`, `SD_SetPermitToCapture` +4 | `CaptureModeProcessKeys` |
| `80726338` | `WideButtonReleasedForCaptureMode` | 116 | Dati: `gFullMode` | `UI_Check_fn_timer_Condition`, `GetHceStatus`, `SmartAuto_MacroDetection_Botton_Proc` | `CaptureModeProcessKeys` |
| `807263ac` | `EffectButtonPressedForCaptureMode` | 60 |  | `GetHceStatus`, `S_SetBootEvent`, `OSDButtonEvent` | `CaptureModeProcessKeys` |
| `807263e8` | `FuncButtonPressedForCaptureMode` | 140 |  | `GetHceStatus`, `FD_FRStatus`, `OBJTracking_GetStatus`, `OSDButtonEvent`, `FD_Thread_Control` +2 | `CaptureModeProcessKeys` |
| `80726474` | `OISButtonPressedForCaptureMode` | 8 | Vuota: non fa nulla | — | — |
| `8072647c` | `DirectionButtonPressedForVideoMode` | 124 |  | `GetHceStatus`, `OSDButtonEvent`, `CapturePauseAVI` | `VideoModeProcessKeys` |
| `807264f8` | `TeleButtonPressedForVideoMode` | 184 | Dati: `gZoomStatus` | `UI_Get_Touch_Status`, `UI_Set_Button_Status`, `UI_Display_Zoom_Indicator`, `OsThreadSleepMS`, `GetHceStatus` +4 | `VideoModeProcessKeys` |
| `807265b0` | `TeleButtonReleasedForVideoMode` | 68 |  | `UI_Check_fn_timer_Condition`, `GetHceStatus`, `GetSysIsOISEnable`, `OIS_Enable_Movie` | `VideoModeProcessKeys` |
| `807265f4` | `WideButtonPressedForVideoMode` | 132 |  | `UI_Get_Touch_Status`, `UI_Set_Button_Status`, `GetHceStatus`, `SD_SetPermitToCapture`, `PreviewZoomOut` +2 | `VideoModeProcessKeys` |
| `80726678` | `WideButtonReleasedForVideoMode` | 68 |  | `UI_Check_fn_timer_Condition`, `GetHceStatus`, `GetSysIsOISEnable`, `OIS_Enable_Movie` | `VideoModeProcessKeys` |
| `807266bc` | `EffectButtonPressedForVideoMode` | 48 |  | `GetHceStatus`, `OSDButtonEvent` | `VideoModeProcessKeys` |
| `807266ec` | `FuncButtonPressedForVideoMode` | 52 |  | `GetHceStatus`, `OSDButtonEvent` | `VideoModeProcessKeys` |
| `80726720` | `OISButtonPressedForVideoMode` | 8 | Vuota: non fa nulla | — | — |
| `80726728` | `Sh1ButtonReleasedForVoiceMode` | 52 |  | `GetHceStatus`, `SetHceStatus` | `VoiceModeProcessKeys` |
| `8072675c` | `Sh2ButtonReleasedForVoiceMode` | 52 |  | `GetHceStatus`, `SetHceStatus` | `VoiceModeProcessKeys` |
| `80726790` | `DirectionButtonPressedForVoiceMode` | 460 | Dati: `sSysSet`, `sCurrButtons`, `gRecordStatus` | `GetHceStatus`, `HCE_SetVirtualHCEMode`, `Hce_ButtonEnable`, `SetHceStatus`, `OSDDrawRecordingBar` +4 | `VoiceModeProcessKeys` |
| `8072695c` | `Check_Sh1Press_Return_Condition` | 196 | Dati: `gCurrentError` | `M_DrawErrorMsg`, `SD_GetStatus`, `GetSysSelfTimer`, `UI_Check_OTS_Enabled`, `OTS_GetStatus` +3 | `SD_CaptureHandling`, `Sh1ButtonPressedForVideoMode`, `Sh1ButtonPressedForCaptureMode` |
| `80726a20` | `CommonProcessForPressedShutter2` | 56 |  | `FrontLCD_SetFrontLCD_VideoOut_ShutterIn…`, `AwbButtonEventControl_S2Pressed`, `PwmTimerLedDisable`, `FunctionLEDOff`, `OSDButtonEvent` | `Sh2ButtonPressedForVideoMode`, `Sh2ButtonPressedForCaptureMode` |
| `80726a58` | `CommonProcessForReleasedShutter1` | 472 | Dati: `gModeStatus`, `gCurrentError` | `AwbSetPreviewLock`, `GetHceStatus`, `GetSysAutoFocus`, `FrontLCD_SetFrontLCD_VideoOut_ShutterIn…`, `FD_FRStatus` +14 | `Sh1ButtonReleasedForVoideoMode`, `Sh1ButtonReleasedForCaptureMode`, `OTS_DoAction` |
| `80726c30` | `Sh1ButtonReleasedForVoideoMode` | 56 |  | `GetSysSelfTimer`, `CommonProcessForReleasedShutter1`, `OIS_Shutter1Release` | `VideoModeProcessKeys`, `Sh2ButtonReleasedForVoideoMode` |
| `80726c68` | `Sh2ButtonReleasedForVoideoMode` | 84 | Dati: `sCurrButtons`, `sKeyBuff` | `GetSysSelfTimer`, `OSDButtonEvent`, `Sh1ButtonReleasedForVoideoMode` | `VideoModeProcessKeys`, `Sh2ButtonPressedForVideoMode` |
| `80726cbc` | `Sh2ButtonPressedForVideoMode` | 144 | Dati: `sKeyBuff`, `sCurrButtons`, `sSysSet` | `Check_Sh2Press_Return_Condition`, `CommonProcessForPressedShutter2`, `GetHceStatus`, `Sh2ButtonReleasedForVoideoMode`, `M_DrawErrorMsg` +3 | `VideoModeProcessKeys` |
| `80726d4c` | `Sh1ButtonReleasedForCaptureMode` | 244 | Testi: `[Shutter2] End`. Dati: `gModeStatus` | `OBJTracking_GetStatus`, `GetSysSelfTimer`, `CommonProcessForReleasedShutter1`, `SmartAuto_MacroDetection_Botton_Proc`, `OSDButtonEvent` +7 | `CaptureModeProcessKeys`, `Sh2ButtonReleasedForCaptureMode`, `CommonProcessForPressedShutter1`, `Shutter1_Process`, `CaptureDestructor` |
| `80726e40` | `Sh2ButtonReleasedForCaptureMode` | 116 | Dati: `sKeyBuff`, `sCurrButtons` | `GetSysSelfTimer`, `OSDButtonEvent`, `OSDShowHandOff`, `SmartAuto_MacroDetection_Botton_Proc`, `Sh1ButtonReleasedForCaptureMode` | `CaptureModeProcessKeys`, `Sh2ButtonPressedForCaptureMode` |
| `80726eb4` | `Sh2ButtonPressedForCaptureMode` | 304 | Testi: `[Shutter2] Start`, `[Shutter2] End`. Dati: `sKeyBuff`, `sCurrButtons` | `TimingMark`, `Check_Sh2Press_Return_Condition`, `CommonProcessForPressedShutter2`, `GetHceStatus`, `Sh2ButtonReleasedForCaptureMode` +7 | `CaptureModeProcessKeys` |
| `80727084` | `Sh2ButtonPressedForVoiceMode` | 336 | Dati: `sKeyBuff`, `gRecordStatus`, `gExError` +1 | `HapticSound_StopWav`, `GetHceStatus`, `StopVoiceRecording`, `SetHceStatus`, `SetSystemTimer` +8 | `VoiceModeProcessKeys` |
| `807271d4` | `Sh1ButtonPressedForVoiceMode` | 144 | Dati: `gRecordStatus` | `GetHceStatus`, `GetIsMounted`, `Capture_CheckError`, `SetHceStatus`, `StopVoiceRecording` +1 | `VoiceModeProcessKeys` |
| `80727264` | `Sh1Press_OSD_Handling` | 44 | Dati: `gTestInfo` | `TM_DisplayAE_LV` | `CommonProcessForPressedShutter1` |
| `80727290` | `CommonProcessForPressedShutter1` | 152 | Dati: `AF_bOpenFinish`, `sCurrButtons`, `sKeyBuff` | `Sh1Press_OSD_Handling`, `AwbSetPreviewLock`, `SmartAuto_MacroDetection_Botton_Proc`, `FrontLCD_SetFrontLCD_VideoOut_ShutterIn…`, `Capture_Shutter1` +1 | `Sh1ButtonPressedForVideoMode`, `Sh1ButtonPressedForCaptureMode` |
| `80727328` | `Sh1ButtonPressedForVideoMode` | 104 |  | `GetHceStatus`, `CaptureVideoClip`, `Check_Sh1Press_Return_Condition`, `AwbMakerNoteWritePreview`, `CommonProcessForPressedShutter1` | `VideoModeProcessKeys` |
| `80727390` | `Sh1ButtonPressedForCaptureMode` | 92 | Testi: `[Shutter1] Start`, `[Shutter1] End` | `TimingMark`, `Check_Sh1Press_Return_Condition`, `AwbSetPreviewLock`, `AwbMakerNoteWritePreview`, `CommonProcessForPressedShutter1` | `CaptureModeProcessKeys` |
| `807273ec` | `DirectionButtonPressedForMenuMode` | 244 | Dati: `gFormatCompleted`, `sCurrButtons`, `wPictbridge` +1 | `GetPreviousModeStatus`, `OSDButtonEvent` | `MenuProcessKeys` |
| `807274e0` | `EffectButtonPressedForMenu` | 192 | Dati: `gFormatCompleted`, `sCurrButtons`, `wPictbridge` +1 | `GetPreviousModeStatus` | `MenuProcessKeys` |
| `807275a0` | `DirectionButtonPressedForProdInitMode` | 12 | Breve; unica chiamata a `OSDButtonEvent` | `OSDButtonEvent` | `ProdInitProcessKeys` |
| `807275ac` | `DirectionButtonPressedForEffectMenuMode` | 224 | Dati: `uwCurrMenu`, `wPictbridge` | `GetPreviousModeStatus`, `OSDButtonEvent` | `EffectMenuProcessKeys` |
| `8072768c` | `EffectButtonPressedForEffectMenuMode` | 8 | Breve; unica chiamata a `OSDButtonEvent` | `OSDButtonEvent` | `EffectMenuProcessKeys` |
| `80727694` | `DirectionButtonPressedForFunction` | 116 | Chiama tramite puntatore | `FD_FRStatus`, `FD_Thread_Control`, `OSDButtonEvent` | `FunctionProcessKeys` |
| `80727708` | `EffectButtonPressedForFunction` | 8 | Breve; unica chiamata a `OSDButtonEvent` | `OSDButtonEvent` | `FunctionProcessKeys` |
| `80727710` | `FuncButtonPressedForFunction` | 64 |  | `FD_FRStatus`, `OSDButtonEvent`, `FD_Thread_Control` | `FunctionProcessKeys` |
| `80727750` | `Sh1ProcessChangeMode` | 184 | Dati: `wPictbridge`, `sSysSet`, `wPictbridgeMenuStatus` | `GetPreviousModeStatus`, `HCE_CtrlOsdInfo`, `GetNextCaptureMode`, `HCE_SetVirtualHCEMode`, `SetIsGoThroughIdle` | `Sh1ButtonPressedForEffectMenuMode`, `Sh1ButtonPressedForMenuMode` |
| `80727808` | `Sh1ButtonPressedForEffectMenuMode` | 8 | Breve; unica chiamata a `Sh1ProcessChangeMode` | `Sh1ProcessChangeMode` | `EffectMenuProcessKeys` |
| `80727810` | `Sh1ButtonPressedForMenuMode` | 8 | Breve; unica chiamata a `Sh1ProcessChangeMode` | `Sh1ProcessChangeMode` | `MenuProcessKeys` |
| `80727818` | `Sh1ButtonPressedForFuncMode` | 476 | Dati: `bCWBState`, `gModeStatus`, `bMovieCWBCapture` | `UI_Get_Fr_List_State`, `dispatch`, `FD_FRStatus`, `HCE_SetDisplayMode`, `ConfigGet` +10 | `FunctionProcessKeys` |
| `807279f4` | `CaptureImage` | 120 | Testi: `<capture_sh2>10`, `<capture_sh2>11`, `<capture_sh2>12` +2 | `TimingMark`, `SetHceStatus`, `AeDefectPixelSetting`, `CaptureImage_Interface` | `Adj_IRCheck_Capture`, `Adj_VertLineDetectCapture`, `Adj_Af_Cmd_S2`, `Adj_Af_Cmd_FlickerTest`, `Capture_Shutter2` |
| `80727a6c` | `CaptureVideoClip` | 1172 | Testi: `ce+w`, `ce+w+f`. Dati: `gRecordStatus`, `gModeStatus`, `uiErasesound` +3 | `ConfigGet`, `GetCurrentModeStatus`, `Card_GetExistence`, `LogFile_Type_Record_Start`, `SetSystemTimer` +39 | `HceMain`, `TM_MainFCTCaptureVideoClip`, `HandleButtonMessage`, `Sh2ButtonPressedForVideoMode`, `Sh1ButtonPressedForVideoMode` +2 |
| `80727f00` | `CapturePauseAVI` | 292 | Dati: `gRecordStatus` | `GetHceStatus`, `SetHceStatus`, `I43_ConfigCapture`, `HCE_WaitForMsg`, `OsThreadSleepMS` +3 | `DirectionButtonPressedForVideoMode`, `UI_preview_main_handler` |
| `80728024` | `GetCaptureSequenceMode` | 12 | Restituisce `csMode` | — | `HceCaptureSequenceCB` |
| `80728030` | `SetCaptureSequenceMode` | 16 | Dati: `csMode` | — | `CaptureImageMultiple`, `CaptureImage_Interface` |
| `80728040` | `SetNumOfImageForCS` | 16 | Dati: `numOfImageForCS` | — | `CaptureImageContinuous` |
| `80728050` | `GetNumOfImageForCS` | 12 | Restituisce `numOfImageForCS` | — | `HceCaptureSequenceCB` |
| `8072805c` | `CaptureImageContinuous` | 516 | Dati: `gSYSTEM`, `gCaptureDelay`, `sSysSet` +2 | `AwbSetFirstShotOnContinuous`, `BatReCheck`, `AeStoroboPreSet`, `I43_SetParam`, `I43_ConfigCapture` +18 | `CaptureImageMultiple`, `CaptureImage_Interface` |
| `80728260` | `CaptureImage1ofAEB` | 432 | Testi: `ce+w`. Dati: `sSensorConfig` | `AeS1_NO_CHANGE_IRISDEFINED`, `TempIPC_NR_FilterON`, `SetAEBIndex`, `AeS1P2`, `AeSetExifInfo` +15 | `CaptureImageMultiple` |

## Vibrazione (VibeTonz) e prove tasti

35 funzioni, da `8073f268` a `8073ffa8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8073f268` | `Haptic_Pattern_ID` | 296 | Testi: `WAV_SOUND_HAPTIC_UP_RIGHT===>press_ivt`, `WAV_SOUND_HAPTIC_UP_RIGHT===>else =>press_ivt`, `release_ivt` +5. Dati: `gHapticPatternID`, `touch_released`, `release_ivt` +5 | `Printf_B` | `Haptic_Control` |
| `8073f390` | `Haptic_Control` | 156 | Testi: `gHapticStrength = %d`. Dati: `g_nInit`, `pIVT`, `g_hEffect` | `Haptic_Pattern_ID`, `ImmVibeStopAllPlayingEffects`, `ImmVibeSetDevicePropertyInt32`, `Printf_B`, `ImmVibePlayIVTEffectRepeat` | `Haptic_Operation` |
| `8073f42c` | `Haptic_Operation` | 116 | Testi: `HAPTIC_LOW`, `HAPTIC_MEDIUM`, `HAPTIC_HIGH`. Dati: `gHapticPatternID`, `gHapticStrength` | `Haptic_Control`, `Printf_B` | `Adj_HAPTIC`, `Sub_Wait_Touch`, `PlaySound_UpDown`, `PlaySound_Gesture`, `PlaySound_MultiMedia` +11 |
| `8073f4a0` | `Haptic_Init` | 112 |  | `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `I43_SetGPIOEx` | — |
| `8073f510` | `Haptic_Control_Diable` | 16 | Breve; unica chiamata a `I43_SetGPIOEx` | `I43_SetGPIOEx` | `FirmwareUpgradeStandard` |
| `8073f520` | `ImmVibeSPI_Diag_BufPktAlloc` | 8 | Restituisce sempre 0 | — | — |
| `8073f528` | `ImmVibeSPI_ForceOut_AmpDisable` | 84 |  | `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `I43_SetGPIOEx`, `I43_SetCounter` | `ImmVibeSPI_ForceOut_Initialize`, `ImmVibeSPI_ForceOut_Terminate`, `VibeDFFSetDeviceState` |
| `8073f57c` | `ImmVibeSPI_ForceOut_AmpEnable` | 84 |  | `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `I43_SetGPIOEx`, `I43_SetCounter` | `VibeDFFSetDeviceState` |
| `8073f5d0` | `ImmVibeSPI_ForceOut_Initialize` | 32 | Breve; unica chiamata a `ImmVibeSPI_ForceOut_AmpDisable` | `ImmVibeSPI_ForceOut_AmpDisable` | `VibeDFFInitialize` |
| `8073f5f0` | `ImmVibeSPI_ForceOut_Terminate` | 32 | Breve; unica chiamata a `ImmVibeSPI_ForceOut_AmpDisable` | `ImmVibeSPI_ForceOut_AmpDisable` | `VibeDFFTerminate` |
| `8073f610` | `ImmVibeSPI_ForceOut_Set` | 136 |  | `I43_SetCounter`, `I43_ConfigCounter` | `VibeDFFSendComputedForceOutput` |
| `8073f698` | `ImmVibeSPI_IVTFile_Save` | 8 | Restituisce sempre 0 | — | `ImmVibeSaveIVTFile` |
| `8073f6a0` | `ImmVibeSPI_IVTFile_Delete` | 8 | Restituisce sempre 0 | — | `ImmVibeDeleteIVTFile` |
| `8073f6a8` | `ImmVibeSPI_Device_GetName` | 8 | Restituisce sempre 0 | — | `VibeDFFGetDeviceCapabilities` |
| `8073f6b0` | `VibeOSCreateMutex` | 68 | Dati: `g_mutex` | — | `VibeDriverInitialize` |
| `8073f6f4` | `VibeOSDestroyMutex` | 12 |  | — | `VibeDriverInitialize`, `VibeDriverTerminate` |
| `8073f700` | `VibeOSAcquireMutex` | 32 |  | — | `VibeDriverInitialize`, `VibeDriverTerminate`, `VibeDriverModifyBasisEffect`, `VibeDriverStopEffect`, `VibeDriverStopAllEffects` +14 |
| `8073f720` | `VibeOSAcquireMutexNoWait` | 32 |  | — | — |
| `8073f740` | `VibeOSReleaseMutex` | 8 |  | — | `VibeDriverInitialize`, `VibeDriverTerminate`, `VibeDriverModifyBasisEffect`, `VibeDriverStopEffect`, `VibeDriverStopAllEffects` +14 |
| `8073f748` | `TX_TimerProc` | 8 | Breve; unica chiamata a `VibeDriverUpdate` | `VibeDriverUpdate` | via puntatore: `VibeOSStartTimer` |
| `8073f750` | `VibeOSStartTimer` | 176 | Testi: `VibeTimer`. Dati: `g_timer_init`, `g_Timer`, `g_timer_activate` | `_tx_timer_activate_api`, `_tx_timer_create` | `VibeDriverPlayBasisEffect`, `VibeDriverPlayEffect`, `VibeDriverPlayStreamingSample`, `VibeDriverResumePausedEffect` |
| `8073f800` | `VibeOSRestartTimer` | 8 | Restituisce sempre 0 | — | — |
| `8073f808` | `VibeOSStopTimer` | 84 | Dati: `g_timer_activate`, `g_Timer` | `_tx_timer_deactivate_api` | `VibeDriverTerminate`, `VibeDriverUpdateMutex` |
| `8073f85c` | `VibeOSGetTimeMs` | 8 | Breve; unica chiamata a `_tx_time_get` | `_tx_time_get` | `ImmVibePlayIVTEffectRepeat`, `ImmVibePlayStreamingSampleWithOffset`, `ImmVibeResumePausedEffect`, `VibeAPIInternalPlaySimpleEffect`, `VibeDriverTerminate` +11 |
| `8073f864` | `VTMInitializeAPI` | 156 | Dati: `g_nInit`, `g_hDevice`, `g_szLicenkeKey` +2 | `ImmVibeInitialize`, `ImmVibeOpenDevice`, `ImmVibeSetDevicePropertyString`, `ImmVibeGetDeviceCapabilityInt32` | `HCE_ChangeHCEMode4Bootup`, `TestHandleKey` |
| `8073f900` | `VTMPlayMagSweepEffect` | 176 | Testi: `void ImmVibePlayMagSweepEffect+++++++ret = %d`. Dati: `g_nInit`, `g_nStyle`, `g_nStyles` +3 | `ImmVibeStopAllPlayingEffects`, `ImmVibePlayMagSweepEffect`, `Printf_B` | `TestHandleKey` |
| `8073f9b0` | `VTMPlayPeriodicEffect` | 168 | Dati: `g_nInit`, `g_nStyle`, `g_nStyles` +4 | `ImmVibeStopAllPlayingEffects`, `ImmVibePlayPeriodicEffect` | `TestHandleKey` |
| `8073fa58` | `VTMPlayTimelineEffect` | 112 | Dati: `g_nInit`, `g_nBuiltinIndex`, `g_pVibeIVTBuiltInEffects` +2 | `ImmVibeStopAllPlayingEffects`, `ImmVibePlayIVTEffect` | `TestHandleKey` |
| `8073fac8` | `VTMModifyMagnitude` | 300 | Dati: `g_nInit`, `g_nMagnitude`, `g_nEffectType` +5 | `ImmVibeModifyPlayingMagSweepEffect`, `ImmVibeModifyPlayingPeriodicEffect` | `TestHandleKey` |
| `8073fbf4` | `VTMModifyFrequency` | 328 | Dati: `g_nInit`, `g_nPeriod`, `g_nPeriodMin` +7 | `ImmVibeModifyPlayingPeriodicEffect` | `TestHandleKey` |
| `8073fd3c` | `VTMCycleBuiltinEffect` | 176 | Dati: `g_nInit`, `g_pVibeIVTBuiltInEffects`, `g_hEffect` +1 | `ImmVibeStopAllPlayingEffects`, `ImmVibePlayIVTEffect` | `TestHandleKey` |
| `8073fdec` | `VTMCycleStyle` | 272 | Dati: `g_nInit`, `g_nStyle`, `g_nEffectType` +5 | `ImmVibeModifyPlayingPeriodicEffect`, `ImmVibeModifyPlayingMagSweepEffect` | `TestHandleKey` |
| `8073fefc` | `VTMStopAll` | 68 | Dati: `g_nInit`, `g_hDevice`, `g_nEffectType` | `ImmVibeStopAllPlayingEffects` | `VTMTerminateAPI`, `TestHandleKey` |
| `8073ff40` | `VTMTerminateAPI` | 104 | Dati: `g_nInit` | `VTMStopAll`, `ImmVibeCloseDevice`, `ImmVibeTerminate` | `TestHandleKey` |
| `8073ffa8` | `TestHandleKey` | 292 | Testi: `void TestHandleKey+++++++nkey = %d` | `Printf_B`, `VTMTerminateAPI`, `VTMInitializeAPI`, `VTMCycleStyle`, `VTMModifyFrequency` +6 | — |

## Touch screen

30 funzioni, da `807431c0` a `807463b8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807431c0` | `TSP_GetToUI` | 92 | Dati: `sTSP_GetFromUI` | — | `Animation_NextShift_Long`, `Animation_PrevShift_Long`, `FR_ChangeMain_byTouch`, `OTS_GetTouchType`, `OTS_ControlThread` +6 |
| `8074321c` | `TSP_SetFromTSP` | 12 | Restituisce `gTspNewTouchOn` | — | — |
| `80743228` | `TSP_ClearFromUI` | 12 | Azzera `gTspNewTouchOn` | — | `Animation_NextShift_Long`, `Animation_PrevShift_Long` |
| `80743234` | `TSP_ThreadCreate` | 92 | Testi: `TSP_ControlThread`. Dati: `gTspState`, `ptxTspThread` | `OsThreadCreateEx` | `HCE_ChangeHCEMode4Bootup` |
| `80743290` | `TSP_ThreadSuspend` | 20 | Breve; unica chiamata a `_tx_thread_suspend_api`. Dati: `ptxTspThread`, `gTspState` | `_tx_thread_suspend_api` | — |
| `807432a4` | `TSP_ThreadPause` | 16 | Dati: `gTspState` | — | `shift_image`, `Animation_NextShift`, `Animation_PrevShift`, `Animation_NextShift_Long`, `Animation_PrevShift_Long` +11 |
| `807432b4` | `TSP_ThreadResume` | 84 | Dati: `gTspState`, `ptxTspThread` | `_tx_thread_resume_api` | `HceMain`, `shift_image`, `Animation_NextShift`, `Animation_PrevShift`, `Animation_NextShift_Long` +14 |
| `80743308` | `TSP_ThreadChangeInterval` | 12 | Imposta `gTspInterval` | — | `Btn_LcdOn_inSaveMode`, `HCE_ChangeHCEMode`, `SystemTimer` |
| `80743314` | `TSP_ThreadGetState` | 12 | Restituisce `gTspState` | — | `HceMain`, `Sub_Wait_Touch`, `S_SetBootEvent`, `HCE_ChangeHCEMode`, `UI_Input_TouchScreen` |
| `80743548` | `TSP_Reading_XY_Coordinate` | 716 | Dati: `alpha_x`, `beta_x`, `delta_x` +6 | `I43_GetGPIOEx`, `TSP_I2C_ReStart`, `TSP_I2C_Write_Byte`, `TSP_I2C_Read_Byte`, `TSP_I2C_Stop` +4 | `TSP_Input_Check` |
| `80743814` | `TSP_Input_Check` | 1576 | Dati: `CurrentDataX`, `CurrentDataY`, `sTSP_TouchArea` +15 | `TSP_Reading_XY_Coordinate`, `TSP_GestureJudge`, `IsTVConnected`, `TSP_ThreadPause`, `TSP_PostMessage` +1 | `TSP_ControlThread` |
| `80743e3c` | `TSP_ConfigSet_Calibraion` | 2668 | Dati: `alpha_x`, `beta_x`, `delta_x` +3 | `__gtdf2`, `__fixdfsi`, `ConfigSet`, `__muldf3`, `__fixunsdfsi` +1 | `TSP_Calibration` |
| `807448a8` | `TSP_Calibration` | 3384 | Dati: `gTouchPosition` | `__muldf3`, `__subdf3`, `__floatsidf`, `__divdf3`, `__adddf3` +2 | `UI_Setup_fh_handler` |
| `807455e0` | `TSP_ConfigGet_Calibraion` | 1384 | Dati: `alpha_x`, `beta_x`, `delta_x` +3 | `ConfigGet`, `__floatsidf`, `__divdf3`, `__adddf3` | `TSP_ControlThread` |
| `80745b48` | `TSP_RegisterSet` | 172 |  | `TSP_I2C_Start`, `TSP_I2C_Write_Byte`, `TSP_I2C_Stop` | `TSP_ControlThread` |
| `80745bf4` | `TSP_ControlThread` | 188 | Dati: `gModeStatus`, `sSysSet`, `resetCnt` +2 | `TSP_RegisterSet`, `TSP_ConfigGet_Calibraion`, `OsThreadSleepMS`, `TSP_Input_Check`, `TSP_I2C_GPIO_Init` | via puntatore: `TSP_ThreadCreate` |
| `80745cb0` | `GetGestureID` | 76 | Dati: `_GesMapping` | — | `TSP_GestureJudge` |
| `80745cfc` | `GetGestureMinMax` | 236 |  | `dioHwrGetInkCount`, `dioHwrGetInkPoint` | `TSP_GestureJudge` |
| `80745de8` | `TSP_GestureJudge` | 776 | Dati: `_GesMapping`, `sTSP_GestureInfo`, `gCrossDetCnt` +6 | `dioHwrSetUserCharSet`, `dioHwrEndStroke`, `dioHwrInkClear`, `dioHwrFreeState4MultiStroke`, `dioHwrAddPoint` +6 | `TSP_Input_Check` |
| `807460f0` | `Tsp_I2C_SCL_Low` | 48 |  | `I43_ConfigGPIOEx`, `I43_SetGPIOEx` | `TSP_I2C_ReStart`, `TSP_I2C_Stop`, `TSP_I2C_AckReading`, `TSP_I2C_Write_Byte`, `TSP_I2C_Read_Byte` |
| `80746120` | `Tsp_I2C_SCL_High` | 16 | Breve; unica chiamata a `I43_ConfigGPIOEx` | `I43_ConfigGPIOEx` | `TSP_I2C_ReStart`, `TSP_I2C_Stop`, `TSP_I2C_AckReading`, `TSP_I2C_Write_Byte`, `TSP_I2C_Read_Byte` |
| `80746130` | `Tsp_I2C_SDA_Low` | 48 |  | `I43_ConfigGPIOEx`, `I43_SetGPIOEx` | `TSP_I2C_Start`, `TSP_I2C_ReStart`, `TSP_I2C_Stop`, `TSP_I2C_AckReading`, `TSP_I2C_Write_Byte` +1 |
| `80746160` | `Tsp_I2C_SDA_High` | 16 | Breve; unica chiamata a `I43_ConfigGPIOEx` | `I43_ConfigGPIOEx` | `TSP_I2C_Stop`, `TSP_I2C_Write_Byte` |
| `80746170` | `Tsp_I2C_SCL_Delay` | 40 |  | — | `TSP_I2C_Start`, `TSP_I2C_ReStart`, `TSP_I2C_Stop`, `TSP_I2C_AckReading`, `TSP_I2C_Write_Byte` +1 |
| `80746198` | `TSP_I2C_Start` | 32 |  | `Tsp_I2C_SDA_Low`, `Tsp_I2C_SCL_Delay` | `TSP_RegisterSet` |
| `807461b8` | `TSP_I2C_ReStart` | 64 |  | `Tsp_I2C_SCL_Low`, `Tsp_I2C_SCL_Delay`, `Tsp_I2C_SCL_High`, `Tsp_I2C_SDA_Low` | `TSP_Reading_XY_Coordinate` |
| `807461f8` | `TSP_I2C_Stop` | 60 |  | `Tsp_I2C_SDA_Low`, `Tsp_I2C_SCL_Low`, `Tsp_I2C_SCL_Delay`, `Tsp_I2C_SCL_High`, `Tsp_I2C_SDA_High` | `TSP_Reading_XY_Coordinate`, `TSP_RegisterSet` |
| `80746234` | `TSP_I2C_AckReading` | 152 |  | `Tsp_I2C_SCL_Delay`, `Tsp_I2C_SCL_High`, `OsThreadSleepMS`, `GpioGroupGet`, `Tsp_I2C_SCL_Low` +1 | — |
| `807462cc` | `TSP_I2C_Write_Byte` | 236 |  | `Tsp_I2C_SCL_Low`, `Tsp_I2C_SDA_Low`, `Tsp_I2C_SCL_Delay`, `Tsp_I2C_SCL_High`, `Tsp_I2C_SDA_High` +1 | `TSP_Reading_XY_Coordinate`, `TSP_RegisterSet` |
| `807463b8` | `TSP_I2C_Read_Byte` | 300 |  | `I43_ConfigGPIOEx`, `Tsp_I2C_SCL_Low`, `Tsp_I2C_SCL_Delay`, `Tsp_I2C_SCL_High`, `I43_GetGPIOEx` +2 | `TSP_Reading_XY_Coordinate` |

## Accelerometro

28 funzioni, da `807464e4` a `807483b4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807464e4` | `Accel_IRQHandler_2` | 8 | Vuota: non fa nulla | — | via puntatore: `Accel_SPIInit` |
| `807464ec` | `Accel_GetAxisStatu` | 212 | Dati: `_GesMapping` | — | `Accel_GetRotatePos`, `Accel_CheckShortCutEnable`, `Accel_GetAxisData` |
| `807465c0` | `Accel_GetSortingValue` | 112 |  | — | `Accel_GetAxisData` |
| `80746630` | `Accel_GetRotatePos` | 344 | Testi: `%s %d %d %d`, `Accel_GetRotatePos`, `ROTATE_TAG_NORMAL` +4 | `Accel_GetAxisStatu`, `Printf_B` | `Accel_GetRotateInfo` |
| `80746788` | `Accel_GetAccelMode` | 260 | Dati: `gModeStatus`, `old_x_status`, `gAccelOldValueZ` +6 | `Air_UI_Get_Action_State`, `GetTotalPicNum` | `Accel_MessageHandler`, `Accel_GetAxisData` |
| `8074688c` | `Accel_PostMessage` | 88 | Dati: `AccelInfoToHost`, `CmdDelay_1` | `memcpy`, `I43_SendHCEMessage`, `OsThreadSleepMS` | `Accel_IRQHandler_1`, `Accel_GetAxisData` |
| `807468e4` | `Accel_SetThreadStatus` | 12 | Imposta `gAccelThreadStatus` | — | `HCE_PCDestructor`, `HCE_PCConstructor`, `Accel_GetAxisData` |
| `807468f0` | `Accel_GetThreadStatus` | 12 | Restituisce `gAccelThreadStatus` | — | `Accel_InterruptEnable`, `Accel_GetRotateInfo`, `Accel_CreateThread`, `Accel_CheckShortCutEnable`, `Accel_GetAxisData` |
| `807468fc` | `Accel_SetInterrupt` | 168 |  | `Accel_SingleByteRead`, `Accel_SingleByteWrite` | `Accel_MessageHandler`, `Accel_IRQHandler_1`, `Accel_InterruptEnable`, `Accel_GetAxisData` |
| `807469a4` | `Accel_MessageHandler` | 324 | Testi: `Active Not Detected :: %d`. Dati: `AccelInfo`, `gAccelIRQDoing`, `gModeStatus` +1 | `memcpy`, `Accel_GetAccelMode`, `Air_UI_Input_Event`, `Printf_B`, `OsThreadSleepMS` +1 | `HceMain`, `HCE_WaitForMsg` |
| `80746ae8` | `Accel_IRQHandler_1` | 692 | Dati: `gAccelIRQDoing`, `cnt`, `gModeStatus` +2 | `Accel_SingleByteRead`, `Accel_SetInterrupt`, `I43_SetGPIOFunc`, `Accel_MultiByteRead`, `Accel_PostMessage` +1 | via puntatore: `Accel_SPIInit` |
| `80746d9c` | `Accel_InterruptEnable` | 140 | Testi: `Accel Interrupt enabled!!`, `Accel Interrupt disabled!!` | `Accel_GetThreadStatus`, `Accel_SingleByteRead`, `Accel_SetInterrupt`, `Printf_B` | `CaptureConstructor`, `CaptureDestructor`, `HCE_SetupDestructor`, `HCE_SetupConstructor`, `Accel_GetAxisData` |
| `80746e28` | `Accel_GetRotateInfo` | 344 | Testi: `Accelermeter is not enabled!!`. Dati: `gAccelRotatePos` | `Accel_GetThreadStatus`, `Accel_MultiByteRead`, `ConfigGet`, `Accel_GetRotatePos`, `Printf_B` | `HceCaptureSequenceCB`, `CaptureImageSingle`, `Accel_SetOrientationInfo` |
| `80746f80` | `Accel_SetDataReadCycle` | 12 | Imposta `gReadCycle` | — | — |
| `80746f8c` | `Accel_CreateThread` | 96 | Testi: `Accel_GetAxisData` | `Accel_GetThreadStatus`, `OsThreadCreateEx` | `HCE_ChangeHCEMode4Bootup` |
| `80746fec` | `Accel_GetLongKeyStatus` | 12 | Restituisce `gAccelLongKeyStatus` | — | `check_accel_state` |
| `80746ff8` | `Accel_SetOrientationInfo` | 216 | Dati: `gAccelRotatePos` | `GetSysAutoRotate`, `I43_SetMemLocationPtr`, `I43_SetImageEXIF`, `GetSysShootMode`, `Accel_GetRotateInfo` | `HceCaptureDramManipulation` |
| `807470d0` | `Accel_SetGetheringShortCutData` | 12 | Imposta `ShortCutGetData` | — | `Air_UI_Set_Push_Operation`, `Air_UI_Set_Release_Operation`, `Air_UI_Set_Gesture_Operation` |
| `807470dc` | `Accel_CheckShortCutEnable` | 292 |  | `Accel_GetThreadStatus`, `OsThreadSleepMS`, `Accel_MultiByteRead`, `ConfigGet`, `Accel_GetAxisStatu` | `Air_UI_Set_Push_Operation` |
| `80747200` | `Accel_ShowAxisData` | 328 | Testi: `X : %d`, `Y : %d`, `Z : %d`. Dati: `cnt.0`, `sAccelData` | `sprintf`, `OSDTextMsg` | `Accel_GetAxisData` |
| `80747348` | `Accel_GetAxisData` | 3068 | Testi: `sAccelData.event :: %d`, `Accel_GetAxisData`, `3-2. back` +7. Dati: `gModeStatus`, `gReadCycle`, `gSYSTEM` +15 | `Accel_SPIInit`, `Accel_SingleByteRead`, `OsThreadSleepMS`, `Accel_SingleByteWrite`, `Accel_SetInterrupt` +13 | via puntatore: `Accel_CreateThread` |
| `80747f44` | `nops` | 36 |  | — | `Accel_SingleByteRead`, `Accel_MultiByteRead`, `Accel_SingleByteWrite` |
| `80747f68` | `Accel_SetSPI_DCLK` | 16 | Breve; unica chiamata a `I43_SetGPIOEx` | `I43_SetGPIOEx` | `Accel_SingleByteRead`, `Accel_MultiByteRead`, `Accel_SingleByteWrite` |
| `80747f78` | `Accel_SetSPI_CS` | 16 | Breve; unica chiamata a `I43_SetGPIOEx` | `I43_SetGPIOEx` | `Accel_SingleByteRead`, `Accel_MultiByteRead`, `Accel_SingleByteWrite` |
| `80747f88` | `Accel_SPIInit` | 320 |  | `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `I43_SetGPIOEx`, `I43_ConfigGPIOFunc`, `I43_SetGPIOFunc` | `Sub_Accel_SensitivityGet`, `Adj_AccelSelfTest`, `Sub_Accel_Check`, `Sub_Accel_CalibrationOffset`, `Accel_GetAxisData` |
| `807480c8` | `Accel_SingleByteRead` | 352 |  | `Accel_SetSPI_CS`, `nops`, `Accel_SetSPI_DCLK`, `I43_SetGPIOEx`, `I43_ConfigGPIOEx` +1 | `Sub_Accel_SensitivityGet`, `Adj_AccelSelfTest`, `Sub_Accel_Check`, `Sub_Accel_CalibrationOffset`, `Accel_SetInterrupt` +3 |
| `80748228` | `Accel_MultiByteRead` | 396 |  | `Accel_SetSPI_CS`, `nops`, `Accel_SetSPI_DCLK`, `I43_SetGPIOEx`, `I43_ConfigGPIOEx` +1 | `Sub_Accel_SensitivityGet`, `Adj_AccelSelfTest`, `Sub_Accel_Check`, `Sub_Accel_CalibrationOffset`, `Accel_IRQHandler_1` +3 |
| `807483b4` | `Accel_SingleByteWrite` | 208 |  | `Accel_SetSPI_CS`, `nops`, `Accel_SetSPI_DCLK`, `I43_SetGPIOEx` | `Sub_Accel_SensitivityGet`, `Adj_AccelSelfTest`, `Sub_Accel_Check`, `Sub_Accel_CalibrationOffset`, `Accel_SetInterrupt` +1 |
