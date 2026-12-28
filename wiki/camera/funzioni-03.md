# Logica della fotocamera: funzioni, parte 3 di 3

[Inizio](../README.md) · [Logica della fotocamera](README.md) · [precedente](funzioni-02.md)

## Impostazioni e configurazione

160 funzioni, da `8073070c` a `80736678`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8073070c` | `TextDraw` | 260 |  | `HCE_OSDDefaultFontSizeSet`, `OSDTextCLUTColor`, `strlen`, `I43_SetMemLocationPtr`, `I43_OSDDrawText` | `AeHWScreenTextOut`, `TM_DrawMessagePos`, `TM_DrawMessage`, `SystemInfoDisplay`, `Adj_Tilt_Cmd_Script_Run` |
| `80730810` | `ErrorInit` | 24 | Dati: `sSysSet`, `gCurrentError` | — | `Init_HceVariables`, `MountMedia` |
| `80730828` | `ClearAllError` | 100 | Dati: `gCurrentError`, `gFullMode` | `GetCurrentModeStatus`, `M_DrawErrorMsg` | `Adj_MainFct`, `Check_FullError`, `Capture_CheckError`, `VoiceSh1Pressed` |
| `8073088c` | `UpdateDateTime` | 240 | Dati: `gModeStatus`, `sSysSet`, `bLCD_show` | `GetHceStatus`, `Get_DateTime`, `GetIsChangeMode`, `ConfigGet`, `UI_Get_Function_State` +2 | `CaptureImage_Interface`, `SetDisplayMode`, `ErrorHandling`, `HCE_OnNewMode`, `HCE_OnWavOperationComplete` +5 |
| `8073097c` | `ErrorHandling` | 364 | Dati: `gModeStatus`, `gFullMode`, `gCurrentError` | `M_DrawErrorMsg`, `ConfigGet`, `UpdateDateTime`, `OsThreadSleepMS`, `I43_SendHCEMessage` +1 | `PictCardCheck`, `HCE_TestConstructor`, `Check_Sh1Press_Return_Condition`, `Sh1ButtonPressedForVoiceMode`, `Capture_Shutter1` +7 |
| `80730ae8` | `GetAVInfo` | 120 |  | `AeGetParamInfo`, `AeGetIrisOpenAValue`, `GetCurrentModeStatus` | in tabella: `PreviewGetHandlerFunction` |
| `80730b60` | `GetTVInfo` | 100 | Dati: `sSysSet` | `AeGetParamInfo`, `GetCurrentModeStatus` | in tabella: `PreviewGetHandlerFunction` |
| `80730bc4` | `GetAVTVColorStatus` | 108 |  | `AeGetParamInfo` | — |
| `80730c30` | `GetFDStaus` | 476 | Dati: `gModeStatus`, `gSYSTEM`, `sSysSet` | `ConfigGet`, `FD_FRStatus`, `FD_SetMode`, `ConfigSet` | `CaptureImageSingle`, `OTS_MainHandler`, `LoadSystemSet`, `UI_Check_FlashMode_For_FD`, `UI_Check_ColorStyle` +7 |
| `80730e0c` | `DisplayAvailableShootOSD` | 444 | Dati: `gModeStatus`, `sSysSet` | `ConfigGet`, `M_DrawErrorMsg`, `ConfigRuntimeChange`, `SetSysShootMode`, `SetSize` +1 | — |
| `80730fc8` | `DisplayAvailableShoot` | 736 | Dati: `gFullMode`, `gMenuOnScreen`, `gSYSTEM` +4 | `GetNextModeStatus`, `UI_Get_CWB_State`, `GetSysOSDInfo`, `OBJTracking_GetStatus`, `UI_Draw_Capture` +13 | `StopVoiceRecording`, `CaptureVideoClip`, `CaptureImageSingle`, `CaptureImageMultiple`, `CaptureImage_Interface` +7 |
| `807312a8` | `ExceptionErrorInCard` | 488 | Dati: `gSlideShow`, `gExError`, `movie_info` | `GetHceStatus`, `LogFile_Type_PowerOff`, `PowerOffCoach`, `GetIsPowerOff`, `AudioComm_SoundOff` +7 | `HCE_FlashCardDetect` |
| `80731490` | `CheckUSBConnetion` | 128 | Testi: `check usb`. Dati: `sSysSet`, `S_info`, `gSYSTEM` | `IsUsbConnected`, `Printf_B` | `HceMain`, `HCE_WaitForMsg` |
| `80731510` | `BIT_Reverse_Logic` | 112 |  | — | — |
| `80731580` | `StringConvert` | 152 |  | `strlen`, `tolower` | `PM_Load`, `SetElfParsedName`, `MountMedia` |
| `80731618` | `ClearPrint` | 8 | Breve; unica chiamata a `PWTouchClearScreen` | `PWTouchClearScreen` | `CheckAdjData` |
| `80731620` | `CheckAdjData` | 1064 | Testi: `%d enter btn pressed!!`, `Please release the Tele button`, `Tele : Back up` +9. Dati: `ulFontDefault`, `gwE2PRomMap`, `ZoomCtrlCheck` | `ConfigGet`, `OsThreadSleepMS`, `Printf_B`, `IsTeleButtonPressed`, `Card_Reset_HW` +16 | `S_UpgradeFW` |
| `80731a48` | `S_UpgradeFW` | 2432 | Testi: `Shutter1 - Initialize`, `One Card Step %d`, `Wide - Reduce` +31. Dati: `bOnLCD`, `sSysSet`, `prev_power_btn_rel.0` +5 | `SetSystemTimer`, `S_SetBootEvent`, `ConfigRuntimeChange`, `MenuOsdAttrib`, `ConfigSet` +42 | `Init_HmCreate`, `CheckUpgradeFW` |
| `807323c8` | `CheckUpgradeFW` | 56 |  | `IsWideButtonPressed`, `IsSh1ButtonPressed`, `S_UpgradeFW` | — |
| `80732400` | `SetSize` | 672 | Dati: `gModeStatus`, `gCoachMode`, `sSysSet` +4 | `ConfigSet`, `ReCalcMediaStatus`, `SetAdvancedShotToShot`, `InitDZoomStep`, `Set_Define_Cap_Resolution` +11 | `ZoomClose`, `Cmd_Set`, `HCE_TestConstructor`, `DisplayAvailableShootOSD`, `DisplayAvailableShoot` +3 |
| `807326a0` | `SetCompression` | 28 | Breve; unica chiamata a `I43_SetCompressionRatio`. Dati: `wCompRatio.1` | `I43_SetCompressionRatio` | `SetQuality` |
| `807326bc` | `SetQuality` | 192 | Dati: `sSysSet`, `gSYSTEM` | `I43_ConfigCapture`, `SetCompression`, `SetAdvancedShotToShot`, `UI_Get_Capture_State`, `ReCalcMediaStatus` +1 | `Cmd_Set`, `HCE_TestConstructor`, `CaptureConstructor` |
| `8073277c` | `SetMeter` | 76 | Dati: `sSysSet` | `ConfigSet` | `Cmd_AE`, `Adj_Af_ResolCaptureDefaultSetting` |
| `807327c8` | `SetFocusZone` | 188 | Dati: `gModeStatus`, `sSysSet` | `UI_Check_FlashMode`, `Af_Control_Main`, `ConfigSet` | `UI_Check_Macro` |
| `80732884` | `SetSharpness` | 52 | Dati: `sSysSet` | `ConfigSet` | `Cmd_Set` |
| `807328b8` | `SetISO` | 52 | Dati: `sSysSet` | `ConfigSet` | `Cmd_AE`, `Adj_Af_ResolCaptureDefaultSetting` |
| `807328ec` | `SetWhiteBalance` | 24 | Breve; unica chiamata a `ConfigSet`. Dati: `sSysSet` | `ConfigSet` | `Cmd_Set` |
| `80732904` | `SetExposure` | 168 | Testi: `previous_exposure_%ld`, `exposure_%ld`, `%ld` +1. Dati: `sSysSet` | `ConfigGet`, `Printf_B`, `HapticSound_Play`, `ConfigSet` | `Cmd_AE`, `Adj_Af_ResolCaptureDefaultSetting` |
| `807329ac` | `SetFlashMode` | 224 | Dati: `gModeStatus` | `SetSysFlashMode`, `GetSysFlashMode`, `ConfigSet`, `S_SetBootEvent` | `UI_Check_FlashMode`, `UI_Check_FlashMode_For_FD` |
| `80732a8c` | `SetSelfTimer` | 76 |  | `SetSysSelfTimer`, `GetSysIsOISEnable`, `GetSysSelfTimer`, `OIS_ReturntoCenter_1`, `OIS_Enable` | `CaptureImage_MotionTimer` |
| `80732ad8` | `SetVoiceMemo` | 196 | Dati: `gFrontLcdFlag` | `S_SetBootEvent`, `GetCurrentModeStatus`, `ConfigGet`, `ConfigSet`, `SetSysVoiceMemo` +1 | `HCE_OnNewMode`, `HCE_OnWavOperationComplete` |
| `80732b9c` | `SetOISStatus` | 108 | Dati: `gModeStatus` | `GetSysIsOISEnable`, `SetSysIsOISEnable`, `LogFile_Type_OIS_Status`, `ConfigSet` | in tabella: `PreviewSetHandlerFunction` |
| `80732c08` | `SetFileName` | 64 | Dati: `IsFRDB_refreshed` | `ConfigGet`, `DCF_SetScheme` | in tabella: `PreviewSetHandlerFunction` |
| `80732c48` | `SetAutoPowerOff` | 16 | Breve; unica chiamata a `ConfigSet` | `ConfigSet` | `AeDebugInit`, `Cmd_Set` |
| `80732c58` | `SetLanguage` | 16 | Breve; unica chiamata a `ConfigSet` | `ConfigSet` | `Cmd_Set`, `TM_ResetToFactory`, `SetResetAll` |
| `80732c68` | `SetDateType` | 16 | Breve; unica chiamata a `ConfigSet` | `ConfigSet` | in tabella: `PreviewSetHandlerFunction` |
| `80732c78` | `SetImprint` | 160 | Dati: `sSysSet` | `ConfigGet`, `ConfigSet`, `ConfigImagePrint`, `SetAdvancedShotToShot` | `Cmd_Set`, `SetResetAll` |
| `80732d18` | `SetHapticStrength` | 16 | Breve; unica chiamata a `ConfigSet` | `ConfigSet` | in tabella: `PreviewSetHandlerFunction` |
| `80732d28` | `SetHapticSound` | 8 | Vuota: non fa nulla | — | — |
| `80732d30` | `SetSound` | 36 | Breve; unica chiamata a `ConfigSet` | `ConfigSet` | `Cmd_Set` |
| `80732d54` | `SetLCDBrightness` | 48 |  | `LcdBrightness`, `ConfigSet` | `Cmd_Set`, `SetResetAll` |
| `80732d84` | `SetSummerTime` | 16 | Breve; unica chiamata a `ConfigSet` | `ConfigSet` | `SetResetAll` |
| `80732d94` | `SetAFSound` | 16 | Breve; unica chiamata a `ConfigSet` | `ConfigSet` | `SetResetAll` |
| `80732da4` | `SetQuickView` | 100 | Dati: `guwQuickViewTimeMSec` | `ConfigGet`, `ConfigSet`, `SetAdvancedShotToShot`, `I43_ConfigCapture` | `Cmd_Set`, `TestProc`, `SetResetAll` |
| `80732e08` | `SetFrontDisplayInfo` | 12 | Imposta `sSysSet+0xd6` | — | `SetResetAll`, `Front_LCD_Reset_Setting_Info` |
| `80732e14` | `SetgGrideLine` | 16 | Breve; unica chiamata a `ConfigSet` | `ConfigSet` | in tabella: `PreviewSetHandlerFunction` |
| `80732e24` | `SetStartUpImage` | 16 | Breve; unica chiamata a `ConfigSet` | `ConfigSet` | `Cmd_Set` |
| `80732e34` | `SetStartUpSound` | 80 | Dati: `sSysSet` | `ConfigSet`, `PlaySound_StartUp` | `Cmd_Set` |
| `80732e84` | `SetPowerOffSound` | 12 | Breve; unica chiamata a `PlaySound_PowerOff` | `PlaySound_PowerOff` | `HCE_PowerOff` |
| `80732e90` | `SetShutterSound` | 80 | Dati: `sSysSet` | `ConfigSet`, `PlaySound_Shutter` | `Cmd_Set` |
| `80732ee0` | `SetBeepSound` | 16 | Breve; unica chiamata a `ConfigSet` | `ConfigSet` | in tabella: `PreviewSetHandlerFunction` |
| `80732ef0` | `SetSelfShotSound` | 16 | Breve; unica chiamata a `ConfigSet` | `ConfigSet` | in tabella: `PreviewSetHandlerFunction` |
| `80732f00` | `SetAutoFocus` | 144 | Dati: `sSysSet` | `ConfigSet`, `OBJTracking_GetStatus`, `OBJTracking_Destroy`, `AeSetOutInfoAE_OUTINFO_SH1FLAG`, `AeS1Rel` +1 | in tabella: `PreviewSetHandlerFunction` |
| `80732f90` | `SetDCFInfo` | 56 |  | `ConfigSet` | `TM_ResetToFactory`, `HCE_PowerOff` |
| `80732fc8` | `SetSceneMode` | 16 | Breve; unica chiamata a `ConfigSet` | `ConfigSet` | in tabella: `PreviewSetHandlerFunction` |
| `80732fd8` | `SetVideoSize` | 260 | Dati: `sSysSet`, `sSensorConfig`, `bMovieCWBCapture` +2 | `ConfigGet`, `ConfigSet`, `InitDZoomStep`, `ConfigMPEGCapture`, `Af_Control_Main` | `Cmd_Set`, `Sh1ButtonPressedForFuncMode` |
| `807330dc` | `SetFrameRate` | 208 | Dati: `uVideoFrameRateValue` | `ConfigGet`, `ConfigSet`, `ConfigMPEGCapture`, `InitDZoomStep`, `SensorConfigView` +2 | `Cmd_Set`, `Sh1ButtonPressedForFuncMode` |
| `807331ac` | `Set_Contrast` | 60 | Dati: `sSysSet` | `ConfigSet`, `UI_Check_ColorStyle`, `ImageAdjust_Contrast_Preview` | `UI_Check_Contrast` |
| `807331e8` | `SetRGB_Red` | 56 | Dati: `sSysSet` | `ConfigSet`, `GetSysPhotoStyler`, `AwbPhotoStyler` | `SetPhotoStylePicker`, `SetEffect` |
| `80733220` | `SetRGB_Green` | 56 | Dati: `sSysSet` | `ConfigSet`, `GetSysPhotoStyler`, `AwbPhotoStyler` | `SetPhotoStylePicker`, `SetEffect` |
| `80733258` | `SetRGB_Blue` | 56 | Dati: `sSysSet` | `ConfigSet`, `GetSysPhotoStyler`, `AwbPhotoStyler` | `SetPhotoStylePicker`, `SetEffect` |
| `80733290` | `SetIrisIndex` | 56 | Dati: `sSysSet` | `ConfigSet`, `ConfigGet` | `Cmd_Set` |
| `807332c8` | `SetFaceDetectionBackup` | 16 | Breve; unica chiamata a `ConfigSet` | `ConfigSet` | in tabella: `PreviewSetHandlerFunction` |
| `807332d8` | `SetAFAux` | 16 | Breve; unica chiamata a `ConfigSet` | `ConfigSet` | `Cmd_Set` |
| `807332e8` | `SetUSB` | 16 | Breve; unica chiamata a `ConfigSet` | `ConfigSet` | `Cmd_Set` |
| `807332f8` | `SetAutoRotate` | 16 | Breve; unica chiamata a `ConfigSet` | `ConfigSet` | in tabella: `PreviewSetHandlerFunction` |
| `80733308` | `SetBuiltinPC` | 16 | Breve; unica chiamata a `ConfigSet` | `ConfigSet` | in tabella: `PreviewSetHandlerFunction` |
| `80733318` | `SetStabilizer` | 164 | Dati: `sSensorConfig` | `ConfigGet`, `ConfigSet`, `ConfigMPEGCapture`, `SensorConfigView`, `InitDZoomStep` | in tabella: `PreviewSetHandlerFunction` |
| `807333bc` | `SetOSDMode` | 24 | Breve; unica chiamata a `ConfigSet`. Dati: `sSysSet` | `ConfigSet` | `Cmd_Set` |
| `807333d4` | `SetLCDSave` | 16 | Breve; unica chiamata a `ConfigSet` | `ConfigSet` | in tabella: `PreviewSetHandlerFunction` |
| `807333e4` | `SetModeLocation` | 88 | Dati: `gModeStatus` | `ConfigSet` | — |
| `8073343c` | `GetModeLocation` | 132 | Dati: `gModeStatus` | `ConfigGet` | — |
| `807334c0` | `SetShootMode` | 356 | Dati: `gModeStatus`, `sSysSet` | `ConfigSet`, `GetSysShootMode`, `SetSysShootMode`, `SetAdvancedShotToShot`, `UI_Check_FlashMode` +9 | `UI_Check_Drive` |
| `80733624` | `SetMacroForSelfShotGuide` | 376 | Dati: `gModeStatus`, `sSysSet` | `ConfigGet` | `Set_FDMode`, `FrontLCD_SetSelfFD` |
| `8073379c` | `Set_FDMode` | 464 | Dati: `gModeStatus`, `sSysSet` | `ConfigSet`, `FD_SetMode`, `SetMacroForSelfShotGuide`, `UI_Check_VoiceMemo_For_FD`, `UI_Check_AutoFocus` +5 | `UI_Check_FD` |
| `8073396c` | `Set_FD_Retouch_Level` | 16 | Dati: `sSysSet` | — | in tabella: `PreviewSetHandlerFunction` |
| `8073397c` | `Set_FD_Tone_Level` | 16 | Dati: `sSysSet` | — | in tabella: `PreviewSetHandlerFunction` |
| `8073398c` | `SetFnDescription` | 56 | Dati: `sSysSet` | `ConfigSet`, `ConfigGet` | in tabella: `PreviewSetHandlerFunction` |
| `807339c4` | `SetACB` | 44 | Dati: `sSysSet` | `ConfigSet`, `UI_Check_Drive` | in tabella: `PreviewSetHandlerFunction` |
| `807339f0` | `SetPhotoStylePicker` | 128 | Salva lo stile scelto e riporta al centro RGB, saturazione ed effetto. Dati: `sSysSet` | `ConfigSet`, `UI_Check_Saturation`, `UI_Check_Contrast`, `SetRGB_Red`, `SetRGB_Green` +5 | `SetSEModeLocation`, `UI_Check_ColorStyle` |
| `80733a70` | `SetSEModeLocation` | 112 | Dati: `gModeStatus` | `ConfigSet`, `SetPhotoStylePicker` | — |
| `80733ae0` | `SetWorldTime` | 88 |  | `ConfigGet`, `LogFile_Type_Set_TimeZone`, `ConfigSet` | `SetResetAll` |
| `80733b38` | `SetVoiceMute` | 68 |  | `ConfigGet`, `ConfigSet` | in tabella: `PreviewSetHandlerFunction` |
| `80733b7c` | `SetCaptureMode` | 16 | Breve; unica chiamata a `ConfigSet` | `ConfigSet` | `FirmwareUpgrade`, `FirmwareUpgradeStandard`, `CaptureConstructor`, `AviCaptureConstructor` |
| `80733b8c` | `SetShSpeedIndex` | 56 | Dati: `sSysSet` | `ConfigSet`, `ConfigGet` | in tabella: `PreviewSetHandlerFunction` |
| `80733bc4` | `HCE_CtrlOsdInfo` | 256 | Dati: `gModeStatus`, `sSysSet`, `gCurrentError` | `GetHceStatus`, `ErrorHandling`, `OSDClearScreen`, `OsThreadSleepMS`, `M_DrawErrorMsg` | `Prepare_Mode_Change`, `Sh1ProcessChangeMode`, `SetVideoOut`, `SetResetAll`, `HCE_CtrlModeChangeInMenu` |
| `80733cc4` | `SetVideoOut` | 360 | Dati: `sCurrButtons`, `gModeStatus`, `uwFromWhereToPB` +1 | `ConfigGet`, `ConfigSet`, `HCE_SetVirtualHCEMode`, `HCE_SetDisplayMode`, `DestroyBG` +8 | `Cmd_Set`, `TM_ResetToFactory`, `SetResetAll` |
| `80733e2c` | `SetResetAll` | 684 | Testi: `B:\IMG01234.JPG`. Dati: `sSysSet`, `gSYSTEM`, `sUserImage` +4 | `PwmTimerLedEnable`, `S_SetBootEvent`, `I43_SetParam`, `ConfigGet`, `ConfigReset` +30 | `Cmd_Set`, `TM_ResetToFactory`, `TestForte_Btn_Handle`, `Tautology_MsgHandle`, `HCE_PowerOff` |
| `807340d8` | `FormatMedia` | 424 | Dati: `sSMediaStatus`, `gCurrentError`, `gModeStatus` +1 | `Card_GetExistence`, `LogFile_Type_Format`, `I43_FormatStorageMedia`, `MountMedia`, `I43_SendHCEMessage` +4 | `SetFormat` |
| `80734280` | `SetFormat` | 612 | Testi: `B:\JPEG\BLACK.JPG`. Dati: `sSMediaStatus`, `gDPOFState`, `gModeStatus` +2 | `DCM_Destroy`, `Card_GetExistence`, `SetHceStatus`, `S_SetBootEvent`, `DPOF_Save` +15 | `Tautology_MsgHandle` |
| `807344e4` | `SetGestureView` | 16 | Breve; unica chiamata a `ConfigSet` | `ConfigSet` | in tabella: `PBProcessHandlerFunction` |
| `807344f4` | `SetSaturation` | 56 | Dati: `sSysSet` | `ConfigSet`, `ConfigGet` | `SetPhotoStylePicker`, `SetSaturation_Level`, `SetEffect` |
| `8073452c` | `SetSaturation_Level` | 128 | Dati: `sSysSet` | `ConfigSet`, `ConfigGet`, `UI_Check_ColorStyle`, `UI_Check_FD`, `SetSaturation` +1 | `SetPhotoStylePicker`, `SetEffect`, `ImageAdjust_Saturation_Preview`, `UI_Check_Saturation` |
| `807345ac` | `SetEffect` | 312 | Dati: `sSysSet` | `ConfigSet`, `ConfigGet`, `SetRGB_Red`, `SetRGB_Green`, `SetRGB_Blue` +4 | `Cmd_Effect`, `SetPhotoStylePicker` |
| `807346e4` | `ReadE2PRomMap` | 8 | Vuota: non fa nulla | — | — |
| `807346ec` | `WriteE2PRomMap` | 8 | Vuota: non fa nulla | — | — |
| `807346f4` | `UpdateE2PRomMap` | 8 | Vuota: non fa nulla | — | — |
| `807346fc` | `InitSysSet` | 8 | Vuota: non fa nulla | — | — |
| `80734704` | `ResetE2PRomMap` | 8 | Breve; unica chiamata a `OsThreadSleepMS` | `OsThreadSleepMS` | — |
| `8073470c` | `DEBUG_SLEEP` | 60 | Dati: `sCurrButtons` | `OsThreadSleepMS` | `AeHWDebugSleep`, `Adj_IRCheck_Capture`, `PM_AECONVERGE`, `Adj_Af_Cmd_S2`, `Adj_Af_Cmd_FlickerTest` +4 |
| `80734748` | `DebugTimeStart` | 36 | Breve; unica chiamata a `_tx_counter_get`. Dati: `time_start` | `_tx_counter_get` | — |
| `8073476c` | `DebugTimeEnd` | 36 | Breve; unica chiamata a `_tx_counter_get`. Dati: `time_end` | `_tx_counter_get` | — |
| `80734790` | `fw_debug_add` | 8 | Vuota: non fa nulla | — | `HceMain`, `HCE_TestConstructor` |
| `80734798` | `fw_debug_remove` | 8 | Vuota: non fa nulla | — | — |
| `807347a0` | `DebugCheckPwrOff` | 8 | Vuota: non fa nulla | — | `PowerOffCoach` |
| `807347a8` | `EEPROM_ReadByte` | 8 | Vuota: non fa nulla | — | — |
| `807347b0` | `EEPROM_Write` | 8 | Vuota: non fa nulla | — | — |
| `807347b8` | `EEPROM_WriteByte` | 8 | Vuota: non fa nulla | — | — |
| `807347c0` | `HceAuoLcdStandby` | 100 |  | `HceAuoLcdSetPins`, `AuoDlcdSendData` | — |
| `80734824` | `HceAuoLcdOff` | 116 | Dati: `LCD_SEL_ID` | `AuoDlcdSendData` | `Display_LCDOff` |
| `80734898` | `LCD_PowerOff` | 16 | Breve; unica chiamata a `I43_SetGPIOEx` | `I43_SetGPIOEx` | — |
| `807348a8` | `LCD_Backlight_Duty_Free` | 8 | Breve; unica chiamata a `DirectMotorStop` | `DirectMotorStop` | `LCD_SetBacklightOff` |
| `807348b0` | `LCD_SetBacklightOff` | 40 |  | `LCD_Backlight_Duty_Free`, `I43_SetGPIOEx` | `Display_LCDOff` |
| `807348d8` | `LCD_AutoControl_PreviewMode_SMD` | 80 |  | `LCD_Backlight_Duty_Set` | `LCD_AutoControl_PreviewMode` |
| `80734928` | `LCD_AutoControl_Playback` | 8 | Vuota: non fa nulla | — | — |
| `80734930` | `Display_LCDOn` | 72 |  | `HceGetLcdType`, `I43_SetVideoFormat`, `OsThreadSleepMS`, `HceAuoLcdInit`, `Display_LCDBacklightOn` | `Btn_LcdOn_inSaveMode`, `Hce_OnMSMediaEjected`, `SetDisplayOn`, `SetDisplayOut` |
| `80734978` | `Display_LCDOff` | 56 |  | `LCD_SetBacklightOff`, `HceAuoLcdOff` | `HceSysHaltHandler`, `SetDisplayOn`, `SetDisplayOut`, `SystemTimer` |
| `807349b0` | `PwmTimerLedEnable` | 472 | Testi: `LED Semahpore`. Dati: `LED_sem_created`, `LED_sem`, `CurrentLEDList` +4 | `_tx_semaphore_create`, `_tx_semaphore_get`, `_tx_semaphore_put`, `DirectPwmTimerConfig`, `DirectPwmTimerAddEx` | `TM_CheckDefectPixel`, `PictCardCheck`, `ConnectComputer`, `ConnectPrinter`, `HCE_PCConstructor` +30 |
| `80734b88` | `PwmTimerLedDisable` | 276 | Testi: `LED Semahpore`. Dati: `LED_sem_created`, `LED_sem`, `CurrentLEDList` +3 | `_tx_semaphore_get`, `_tx_semaphore_put`, `_tx_semaphore_create`, `DirectPwmTimerStop` | `HceMain`, `TM_CheckDefectPixel`, `PictCardCheck`, `ProcessPowerBtnForUsbMode`, `CheckPowerOff` +46 |
| `80734c9c` | `PwmTimerLedHandler` | 832 | Dati: `CurrentLEDList`, `CurrentLEDCount`, `CurrentLEDStatus` +3 | `DirectPwmTimerStop` | via puntatore: `PwmTimerLedEnable` |
| `80734fdc` | `LED_function_on` | 8 | Breve; unica chiamata a `FunctionLEDOn` | `FunctionLEDOn` | in tabella: `LED_FUNCTION_ON` |
| `80734fe4` | `LED_function_off` | 8 | Breve; unica chiamata a `FunctionLEDOff` | `FunctionLEDOff` | in tabella: `LED_FUNCTION_OFF` |
| `80734fec` | `LED_10s_self_on` | 36 |  | `FrontLCD_Draw10sSelfTimerCountOSD`, `FunctionLEDOn`, `AuxLEDOn` | in tabella: `LED_FUNCTION_ON` |
| `80735010` | `LED_2s_self_on` | 36 |  | `FrontLCD_Draw2sSelfTimerCountOSD`, `FunctionLEDOn`, `AuxLEDOn` | in tabella: `LED_FUNCTION_ON` |
| `80735034` | `LED_self_off` | 28 |  | `FunctionLEDOff`, `AuxLEDOff` | in tabella: `LED_FUNCTION_OFF` |
| `80735050` | `LED_aux_on` | 8 | Breve; unica chiamata a `AuxLEDOn` | `AuxLEDOn` | in tabella: `LED_FUNCTION_ON` |
| `80735058` | `LED_aux_off` | 8 | Breve; unica chiamata a `AuxLEDOff` | `AuxLEDOff` | in tabella: `LED_FUNCTION_OFF` |
| `80735060` | `AuxLEDOn` | 44 |  | `I43_SetGPIOEx`, `GetSysSelfTimer` | `Adj_Led_Cmd_Test`, `CaptureImage_MotionTimer`, `LED_10s_self_on`, `LED_2s_self_on`, `LED_aux_on` |
| `8073508c` | `AuxLEDOff` | 44 |  | `I43_SetGPIOEx`, `GetSysSelfTimer` | `Adj_Led_Cmd_Test`, `CaptureImage_MotionTimer`, `LED_self_off`, `LED_aux_off` |
| `807350b8` | `FunctionLEDOn` | 16 | Breve; unica chiamata a `I43_SetGPIOEx` | `I43_SetGPIOEx` | `Adj_IRCheck_Capture`, `Adj_VertLineDetectCapture`, `MassStorageMsg`, `ProcessFor_UFI_COMMAND_Check`, `ConnectComputer` +13 |
| `807350c8` | `FunctionLEDOff` | 16 | Breve; unica chiamata a `I43_SetGPIOEx` | `I43_SetGPIOEx` | `Adj_IRCheck_Capture`, `Adj_VertLineDetectCapture`, `ProcessFor_UFI_COMMAND_Check`, `SystemInfoDisplay`, `RestoreADJData` +17 |
| `807350d8` | `PowerLedInit` | 8 | Vuota: non fa nulla | — | — |
| `807350e0` | `PowerLEDOn` | 8 | Vuota: non fa nulla | — | — |
| `807350e8` | `PowerLEDOff` | 8 | Vuota: non fa nulla | — | — |
| `807350f0` | `HMQ_IsEmpty` | 32 | Dati: `gHostMsgQueue` | — | `DequeueingHMQ`, `HMQ_GetMessage` |
| `80735110` | `HMQ_Initialize` | 60 | Dati: `gHostMsgQueue` | — | `InitializeHMQs`, `HMQ_PutMessage`, `HMQ_GetMessage`, `HMQ_Reset` |
| `8073514c` | `HMQ_PutMessage` | 160 | Dati: `gHostMsgQueue` | `HMQ_Initialize` | `DCM_Control_Error`, `EnqueueSelfShotGudieMsg`, `HCE_WaitForMsg` |
| `807351ec` | `HMQ_GetMessage` | 160 | Dati: `gHostMsgQueue` | `HMQ_Initialize`, `HMQ_IsEmpty` | `DequeueingHMQ` |
| `8073528c` | `HMQ_Reset` | 28 | Breve; unica chiamata a `HMQ_Initialize`. Dati: `gHostMsgQueue` | `HMQ_Initialize` | — |
| `807352a8` | `HCE_OnUsbModeChange` | 220 | Dati: `gModeStatus` | `GetCurrentModeStatus`, `OSDClearScreen`, `OsThreadSleepMS`, `HCE_SetDisplayMode`, `LogFile_Type_PowerOff` +1 | `HceMain`, `HCE_WaitForMsg` |
| `80735384` | `HCE_UIMsgHandler` | 76 |  | `OSDDrawTargetBox`, `M_DrawErrorMsg`, `UI_Draw_Smartauto_Mode_Icon` | `HceMain`, `HCE_WaitForMsg` |
| `807353d0` | `HCE_SendUIMsg` | 12 | Breve; unica chiamata a `I43_SendHCEMessage` | `I43_SendHCEMessage` | `HceViewYUVManipulation`, `SmartAuto_SetScene_OnPreview`, `SmartAuto_SetSubSmartModeByMsg` |
| `807353dc` | `HCE_OnCreate` | 8 | Breve; unica chiamata a `Init_HmCreate` | `Init_HmCreate` | — |
| `807353e4` | `HCE_OnNewMode` | 1360 | Testi: `ce+w`. Dati: `gCoachMode`, `gModeStatus`, `gSYSTEM` +4 | `GetHceStatus`, `I43_SetParam`, `I43_SetStatisticsPattern`, `FunctionLEDOff`, `GetCurrentModeStatus` +31 | `HceMain`, `HCE_WaitForMsg` |
| `80735934` | `HCE_PrimOnButtonNotification` | 56 | Dati: `sSysSet`, `sKeyBuff`, `gModeStatus` | `HCE_Call` | `HceMain` |
| `8073596c` | `HCE_SecOnButtonNotification` | 260 | Dati: `gSYSTEM`, `gModeStatus`, `sSysSet` | `HandleButtonMessage`, `HCE_Call`, `GetIsPowerOff` | `HCE_WaitForMsg` |
| `80735a70` | `HCE_FlashIOError` | 8 | Breve; unica chiamata a `SetFlashIOErrorStatus` | `SetFlashIOErrorStatus` | `HceMain`, `HCE_WaitForMsg` |
| `80735a78` | `HCE_FlashCardDetect` | 132 | Dati: `gModeStatus` | `I43_SetParam`, `ExceptionErrorInCard`, `LogFile_Type_PowerOff`, `HCE_SetVirtualHCEMode`, `PowerOffCoach` | `HceMain`, `ProcessFor_UFI_COMMAND_Check`, `ConnectComputer`, `USBCommunication_PRINTER`, `HCE_PCConstructor` +1 |
| `80735afc` | `HCE_OnStoreComplete` | 8 | Vuota: non fa nulla | — | `HceMain`, `HCE_WaitForMsg` |
| `80735b04` | `HCE_OnValidImage` | 8 | Breve; unica chiamata a `SetValidImage` | `SetValidImage` | `HceMain`, `HCE_WaitForMsg` |
| `80735b0c` | `HCE_OnValidAudio` | 308 | Dati: `gModeStatus`, `gSYSTEM`, `gFileDef` +1 | `SetIsSoundFinished`, `AudioComm_PowerCtrl`, `OsThreadSleepMS`, `SetHceStatus`, `I43_SetTimer` +5 | `HceMain`, `HCE_WaitForMsg` |
| `80735c40` | `HCE_OnWavOperationComplete` | 444 | Dati: `gSlideShow`, `gModeStatus`, `gExError` +2 | `SetIsSoundFinished`, `GetHceStatus`, `GetMediaStatus`, `RemainWaveTimeCalc`, `DisplayAvailableShoot` +15 | `HceMain`, `HCE_WaitForMsg` |
| `80735dfc` | `OnMpegCatpureComplete` | 48 | Breve; unica chiamata a `SetIsSoundFinished`. Dati: `gExError` | `SetIsSoundFinished` | `HceMain`, `HCE_WaitForMsg` |
| `80735e2c` | `HCE_OnUFICommand` | 100 | Dati: `bstartBuiltinpcsw_computer` | `FunctionLEDOn`, `I43_SetTimer`, `I43_SetParam`, `PwmTimerLedDisable` | `HceMain`, `HCE_WaitForMsg` |
| `80735e90` | `HCE_OnBkgStoreComplete` | 1220 | Dati: `sCurrButtons`, `gExError`, `gModeStatus` +9 | `GetIsMounted`, `GetNextModeStatus`, `GetCurrentModeStatus`, `GetMediaStatus_forCapture`, `DCF_SetDCFKeyToSys` +26 | `HceMain`, `HCE_WaitForMsg` |
| `80736354` | `HCE_OnUserMsg` | 768 | Testi: `ce+w`. Dati: `gSYSTEM`, `gModeStatus`, `sSysSet` +5 | `UI_Display_Zoom_Indicator`, `AeCkIrisDriving`, `AfLensDrv_FocusTrackWhenZooming`, `OTS_GetStatus`, `OTS_UI_Draw` +15 | `HceMain`, `HCE_WaitForMsg` |
| `80736654` | `Escape_MessageLoop` | 12 | Imposta `bExitSecondaryLoop` | — | `HceMain`, `HceCaptureSequenceCB`, `SoundTimerExpiration`, `HCE_WaitForMsg`, `TimerHandler` |
| `80736660` | `SetCNTSound` | 16 | Dati: `cnt_sound` | — | `HCE_WaitForMsg` |
| `80736670` | `DebugPrintUserMsg` | 8 | Vuota: non fa nulla | — | — |
| `80736678` | `HCE_WaitForMsg` | 4988 | Testi: `%s`, `HW decoding error, please reboot!!`, `ce+w` +1. Dati: `msg_id_buffer.0`, `gSYSTEM`, `gMotionDetectionActivated` +18 | `Escape_MessageLoop`, `SetCNTSound`, `HostGetMessage`, `IsTautology_Enable`, `GetHceStatus` +96 | `PreviewDZoomOut`, `PreviewDZoomIn`, `DspDrv_Wait_VSub`, `DspDrv_Wait_AfVal`, `AfZoomDrv_WaitZoomRelease_STS` +101 |

## Hce/System/Columbus/Mode/ModeInterface/M\_ShakeFree.c

1 funzioni, da `8073dc5c` a `8073dc5c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8073dc5c` | `FreeWiseShotMemory` | 120 | Dati: `pbyNin1Buffer`, `uiNin1SizeX`, `uiNin1SizeY` | `DirectPoolFreeEx` | — |

## Hce/System/Columbus/Mode/ModeInterface/M\_VoiceREC.c

1 funzioni, da `8073eb68` a `8073eb68`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8073eb68` | `stop_voice_recording` | 164 | Testi: `stop_voice_recording`. Dati: `gRecordStatus`, `sSysSet`, `gExError` | `SetHceStatus`, `I43_SetTimer`, `_os_thread_sleep`, `AuidoComm_RecordStop`, `OSDDrawRecordingBar` +3 | `HCE_OnVoiceRECProcessKeys` |

## Scheda, flash e temporizzatori

32 funzioni, da `807400cc` a `807424e8`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807400cc` | `GetMediaStatus_forCapture` | 56 | Dati: `sSMediaStatus` | `I43_GetStorageMediaStatusEx` | `HCE_OnNewMode`, `HCE_OnBkgStoreComplete` |
| `80740104` | `GetAvailableShot` | 612 | Dati: `gulImgSize`, `sSysSet` | `I43_GetStorageMediaGeometryEx`, `__udivdi3` | `ReCalcMediaStatus`, `get_picsleft_for_motion` |
| `80740368` | `ReCalcVideoTime` | 72 | Dati: `sSysSet`, `gCurrentError` | `RemainVideoTimeCalc` | `ConfigMJPEGCapture`, `ConfigMPEGCapture` |
| `807403b0` | `ReCalcMediaStatus` | 208 | Dati: `sSysSet`, `sSMediaStatus`, `gCurrentError` | `GetSysShootMode`, `GetAvailableShot` | `DisplayAvailableShoot`, `SetSize`, `SetQuality`, `HCE_OnBkgStoreComplete`, `GetMediaStatus` +1 |
| `80740480` | `GetMediaStatus` | 104 | Dati: `sSMediaStatus` | `ReCalcMediaStatus`, `I43_GetStorageMediaStatusEx` | `ConnectPrinter`, `HCE_PCConstructor`, `ImageEdit_Save`, `IsAbleToCopy`, `PB_CopyFile` +22 |
| `807404e8` | `HCE_ReloadFileSystem` | 164 | Dati: `sSMediaStatus`, `sSysSet`, `gCurrentError` | `GetIsMounted` | `HCE_PCDestructor`, `Prepare_Mode_Change`, `SetResetAll` |
| `8074058c` | `Card_InitializeGPIO` | 48 |  | `I43_SelectGPIOEx`, `I43_ConfigGPIOEx` | `Init_HmCreate` |
| `807405bc` | `Card_Reset_HW` | 376 |  | `I43_SetGPIOEx`, `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `OsThreadSleepMS` | `CheckScriptOnDisconnedUSB`, `MountMemory`, `CheckAdjData`, `MountMedia` |
| `80740734` | `Card_GetExistence` | 60 | Dati: `sSMediaStatus` | `GpioGroupGet` | `Category_Process`, `check_copy_card`, `card_check_move`, `CheckScriptOnDisconnedUSB`, `HceCaptureYUVManipulation` +10 |
| `80740770` | `Card_Mount` | 152 | Dati: `sSMediaStatus` | `I43_MountStorageMediaEx` | `IsAbleToCopy`, `PB_CopyFile`, `PB_CopyToCard`, `Recycle_CreateFolder`, `Recycle_EraseAll` +5 |
| `80740808` | `Card_CheckLock` | 12 | Azzera `sSMediaStatus+0x54` | — | `Capture_CheckError`, `MountMedia` |
| `80740814` | `Card_CheckADJscript` | 136 | Testi: `i:\COLUMBUS_IEL_ADJ.TXT`, `i:\CHECK_AFSTEP.TXT`. Dati: `gTestInfo`, `sSysSet` | `DirectFsFileOpen`, `S_SetBootEvent`, `DirectFsFileClose` | `Card_MountInternalDrive`, `MountMedia` |
| `8074089c` | `Card_MountInternalDrive` | 460 | Dati: `gSYSTEM` | `PwmTimerLedEnable`, `I43_MountStorageMedia`, `PwmTimerLedDisable`, `IsTeleButtonPressed`, `IsWideButtonPressed` +7 | `MountMedia` |
| `80740a68` | `MountMedia` | 1532 | Monta la scheda e controlla i file speciali (vedi [File sulla scheda](../file-su-scheda.md)). Testi: `i:\SampleProductOn.txt`, `i:\ANI_UPGRADE.TXT`, `i:\FWUP.TXT` +10. Dati: `gSYSTEM`, `gCurrentError`, `sSMediaStatus` +3 | `Card_GetExistence`, `PowerOffCoach`, `I43_SetParam`, `Card_MountInternalDrive`, `PwmTimerLedEnable` +29 | `PB_CopyToCard`, `Restoration`, `S_UpgradeFW`, `FormatMedia`, `HCE_ChangeHCEMode4Bootup` +2 |
| `80741064` | `Card_VerifyMount` | 176 | Dati: `gSYSTEM`, `sSMediaStatus` | `GetIsMounted`, `MountMedia`, `OsThreadSleepMS` | `HCE_PCConstructor`, `HCE_TestConstructor` |
| `80741114` | `Flash_InitializeGPIO` | 152 |  | `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `I43_SetGPIOEx`, `SetSysChargingStrobo`, `I43_ConfigGPIOFunc` +1 | `Init_HmCreate` |
| `807411ac` | `StroboIsr` | 8 | Vuota: non fa nulla | — | via puntatore: `ChargingStroboSet` |
| `807411b4` | `ChargingStroboSet` | 444 | Testi: `Config_fail`, `sStrobo_Charge_Err [1]`. Dati: `sStrobo_Charge`, `_libc_data` | `MotorGetStatus`, `DirectMotorConfig`, `fwrite`, `DirectMotorSet`, `DirectMotorWait` +1 | `Flash_StartCharging` |
| `80741370` | `Flash_StartCharging` | 124 | Dati: `sSysSet`, `bStartChargingStrobo`, `bFlashChargingDone` +1 | `SetSysChargingStrobo`, `I43_SetGPIOFunc`, `ChargingStroboSet` | `Adj_FlashCheck`, `TM_ParamSettingBatteryLevel`, `TM_CaptureImage`, `Capture_FlashCharge`, `Shutter1_Process` +1 |
| `807413ec` | `Flash_StopCharging` | 72 | Dati: `bStartChargingStrobo` | `DirectMotorStop` | `Btn_PowerButtonProcessKey`, `HandleButtonMessage`, `HCE_ChangeHCEMode`, `FlashChargeDone`, `FlashCharge` +1 |
| `80741434` | `FlashChargeDone` | 68 | Dati: `bFlashChargingDone` | `SetSysChargingStrobo`, `Flash_StopCharging`, `I43_SetTimer`, `I43_SendHCEMessage` | `FlashCharge`, `FlashChargeError` |
| `80741478` | `FlashCharge` | 236 | Dati: `sSysSet`, `bFlashChargingDone`, `sKeyBuff` | `Flash_StopCharging`, `SetSysChargingStrobo`, `FlashChargeDone`, `GetBatLevel`, `ConfigGet` +3 | `TM_ParamSettingBatteryLevel`, `TM_CaptureImage`, `Capture_FlashCharge`, `Shutter1_Process` |
| `80741564` | `IsFlashCharged` | 108 | Dati: `sSysSet` | `GetSysChargingStrobo`, `GetIsPowerOff` | `TM_ParamSettingBatteryLevel`, `TM_CaptureImage`, `Capture_FlashCharge`, `Shutter1_Process` |
| `807415d0` | `FlashChargeError` | 76 | Dati: `sSysSet` | `FlashChargeDone`, `OSDDrawBlinkFlashIcon`, `I43_GetGPIOEx` | `TimerHandler` |
| `8074161c` | `FlashChargeTimerStart` | 40 |  | `I43_SetTimer`, `OSDDrawBlinkFlashIcon` | `TM_CaptureImage`, `Capture_FlashCharge`, `Shutter1_Process` |
| `80741644` | `FlashChargeTimerStop` | 124 | Dati: `gulTick`, `sCurrButtons`, `sKeyBuff` +1 | `I43_SetTimer`, `Flash_StopCharging`, `OSDDrawBlinkFlashIcon`, `FunctionLEDOff` | `TM_CaptureImage`, `Capture_FlashCharge`, `Shutter1_Process` |
| `807416c0` | `PM_PrintfDelay` | 48 | Testi: `SystemTimer_%d`. Dati: `sSysSet`, `_libc_data` | `fprintf` | `SystemTimer` |
| `807416f0` | `PowerOffBatteryLock` | 172 | Dati: `sSysSet`, `gModeStatus`, `sKeyBuff` | `GetCurrentModeStatus`, `SetIsPowerOff`, `Power_Dial_Playback_OnWiseShot`, `AudioComm_CtrlMicPower` | `TimerHandler` |
| `8074179c` | `DrawBatterICon` | 120 | Dati: `sSysSet`, `gModeStatus` | `I43_SetTimer`, `OSDDrawCurrentBattery`, `IsBatteryIconUpdateCondition`, `draw_OIS_disable_icon` | `TimerHandler` |
| `80741814` | `TimerRecording_CheckBat` | 416 | Dati: `gModeStatus`, `sSysSet`, `sKeyBuff` | `GetBatLevel`, `GetSysChargingStrobo`, `ConfigGet`, `SetHceStatus`, `I43_SetTimer` +15 | `TimerHandler` |
| `807419b4` | `SystemTimer` | 2868 | Dati: `sSysSet`, `gFrontLCD_DEMO_Status`, `flag.5` +18 | `Bitmap_GetConvertStatus`, `PM_PrintfDelay`, `ConfigGet`, `FpgaSetIconview`, `GetHceStatus` +42 | `TimerHandler` |
| `807424e8` | `TimerHandler` | 3288 | Testi: `ce+w`. Dati: `uwCurrTimerId`, `sSysSet`, `gulTick` +17 | `ConfigGet`, `GetBatLevel`, `I43_SetTimer`, `OIS_ReturntoCenter_1`, `GetCurrentModeStatus` +80 | `HCE_PrimOnTimer`, `HCE_SecOnTimer` |

## Hce/System/Columbus/Tsp/TspControl.c

8 funzioni, da `80743320` a `807434b8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80743320` | `TSP_PostMessage` | 104 | Dati: `g_pTspInfo` | `DirectPoolAllocEx`, `memcpy`, `I43_SendHCEMessage` | `SendTSPMsg`, `TSP_PostMessageRelease`, `TSP_Input_Check`, `TSP_GestureJudge` |
| `80743388` | `TSP_PostMessageRelease` | 124 | Dati: `sTSP_TouchArea`, `sTSP_ToUI`, `sTSP_GetFromUI` | `TSP_PostMessage` | — |
| `80743404` | `TSP_MessagePoolFree` | 32 |  | `DirectPoolFreeEx` | `HceMain`, `Tautology_ReceiveMsg_ForRecording`, `HCE_WaitForMsg` |
| `80743424` | `TSP_Enable` | 16 | Dati: `gTspEnable` | — | — |
| `80743434` | `TSP_Disable` | 12 | Azzera `gTspEnable` | — | — |
| `80743440` | `TSP_Get_TSP_Enable` | 12 | Restituisce `gTspEnable` | — | `TSP_Input_Check`, `TSP_GestureJudge` |
| `8074344c` | `TSP_GetCoordinateToUI` | 108 |  | — | `HCE_WaitForMsg`, `TSP_EventHandler`, `UI_Input_TouchScreen` |
| `807434b8` | `TSP_EventHandler` | 144 |  | `TSP_GetCoordinateToUI`, `DirectPoolFreeEx` | — |
