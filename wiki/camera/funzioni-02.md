# Logica della fotocamera: funzioni, parte 2 di 3

[Inizio](../README.md) · [Logica della fotocamera](README.md) · [precedente](funzioni-01.md) · [successiva](funzioni-03.md)

## Stato del sistema (GetSys/SetSys)

362 funzioni, da `8072db8c` a `807305c4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8072db8c` | `SetDisplayMode` | 140 | Dati: `bOnLCD`, `gFullMode`, `gFuncOnScreen` +1 | `MenuOsdAttrib`, `SetDisplayOn`, `UpdateDateTime` | `HCE_PCConstructor`, `TM_MainFCTUpgradeFirmware`, `CaptureConstructor`, `AviCaptureConstructor` |
| `8072dc18` | `Display_SetVideoFormat` | 124 |  | `HceGetLcdType`, `I43_SetVideoFormat`, `ConfigGet`, `I43_SetVideoStd`, `I43_TuneDisplay` +1 | `SetDisplayOut` |
| `8072dc94` | `SetDisplayOut` | 264 | Dati: `gAdjControl`, `gSYSTEM`, `sOldButtons` +2 | `HCE_SetDisplayMode`, `MenuOsdAttrib`, `DualOSD_MousePadDestroy`, `Display_SetVideoFormat`, `AudioComm_SetOutPort` +3 | `Init_HmCreate`, `S_UpgradeFW`, `HCE_ChangeHCEMode` |
| `8072dd9c` | `DisplayIsFreeze` | 12 | Restituisce `IsDisplayFreeze` | — | `HceMain`, `HCE_WaitForMsg` |
| `8072dda8` | `DualOSD_MousePadDestroy` | 40 |  | `UI_Dual_State`, `UI_Clear_Dual_OSD` | `SetDisplayOut` |
| `8072ddd0` | `DualOSD_MousePadDisplay` | 84 | Dati: `sSysSet`, `gModeStatus` | `UI_Dual_State`, `UI_Draw_Dual_OSD` | `HCE_ChangeHCEMode`, `HCE_ChangeHCEMode4Bootup` |
| `8072de24` | `MonitorSecondOsdTest` | 8 | Vuota: non fa nulla | — | — |
| `8072de2c` | `DCF_SaveDCFKey` | 56 |  | `ConfigSet` | `Cmd_Set`, `DCF_SetDCFKeyToSys`, `DCF_RecalculateDCFKey` |
| `8072de64` | `DCF_SetDCFKeyToSys` | 232 | Dati: `gCurrentError`, `sSysSet` | `I43_GetParamLong`, `GetTotalPicNum`, `ConfigGet`, `DCF_SaveDCFKey` | `ImageEdit_Save`, `CopyToCard`, `Restoration`, `Avi_CancelEditMovie`, `AVI_Trimming` +5 |
| `8072df4c` | `DCF_RecalculateDCFKey` | 408 | Dati: `sSysSet`, `gCurrentError` | `I43_GetParamLong`, `GetTotalPicNum`, `ConfigGet`, `I43_SetNextDCFKey`, `DCF_SaveDCFKey` | `Delete_Finish`, `Adj_MainFct`, `Adj_Control`, `Adj_Sh_Close`, `Sub_Cmd_Delete_AllImage_ForBurnIn` +5 |
| `8072e0e4` | `DCF_SetScheme` | 76 |  | `ConfigGet`, `ConfigSet`, `DCF_RecalculateDCFKey` | `Adj_IRCheck_Capture`, `Cmd_Set`, `Adj_Af_Cmd_S2`, `Adj_Af_Cmd_FlickerTest`, `SetFileName` |
| `8072e130` | `DCF_Init` | 136 | Testi: `PHOTO`, `SAM_` | `I43_SetDCFFreeChars`, `DCF_RecalculateDCFKey` | `Recycle_CreateFolder`, `Recycle_Update_List`, `MountMedia` |
| `8072e1b8` | `GetHceStatus` | 12 | Restituisce `gSYSTEM+0x10` | — | `SensorConfigView`, `OIS_Shutter1Release`, `OIS_Shutter1PressVideo`, `AfZoomDrv_StartZoomTrack_STS`, `AfLensDrv_FocusTrackWhenZooming` +102 |
| `8072e1c4` | `GetPowerBtn` | 12 | Restituisce `gSYSTEM+0x14` | — | — |
| `8072e1d0` | `GetUserMsgParam` | 12 | Restituisce `gSYSTEM+0x16` | — | — |
| `8072e1dc` | `GetFirstShot` | 12 | Restituisce `gSYSTEM+0x1c` | — | — |
| `8072e1e8` | `GetBootupStatus` | 12 | Restituisce `gSYSTEM+0x20` | — | — |
| `8072e1f4` | `GetIsVideoOutChanged` | 12 | Restituisce `gSYSTEM+0x28` | — | — |
| `8072e200` | `GetIsOnTVOut` | 12 | Restituisce `gSYSTEM+0x2b` | — | `PB_set_display_window`, `HCE_OnNewMode`, `WidthBaseType` |
| `8072e20c` | `GetIsSoundFinished` | 12 | Restituisce `gSYSTEM+0x29` | — | `control_avi`, `wav_stop`, `WavFile_Control`, `FD_PlayAFSound`, `FD_SelfShotTimerHandler` +23 |
| `8072e218` | `GetIsMannerMode` | 12 | Restituisce `gSYSTEM+0x2c` | — | — |
| `8072e224` | `GetIsNin1SaveDone` | 12 | Restituisce `gSYSTEM+0x2d` | — | — |
| `8072e230` | `GetIsDZoomProcessing` | 12 | Restituisce `gSYSTEM+0x2f` | — | — |
| `8072e23c` | `GetIsPrevCardExist` | 12 | Restituisce `gSYSTEM+0x33` | — | — |
| `8072e248` | `GetIsCurrCardExist` | 12 | Restituisce `gSYSTEM+0x34` | — | — |
| `8072e254` | `GetIsUsbConnected` | 12 | Restituisce `gSYSTEM+0x35` | — | — |
| `8072e260` | `GetIsTVOutConnected` | 12 | Restituisce `gSYSTEM+0x37` | — | — |
| `8072e26c` | `GetIsPlaybackFormat` | 12 | Restituisce `gSYSTEM+0x38` | — | — |
| `8072e278` | `GetIsPowerOffAudioPlay` | 12 | Restituisce `gSYSTEM+0x3b` | — | — |
| `8072e284` | `GetIsLensCapOpened` | 12 | Restituisce `gSYSTEM+0x3c` | — | — |
| `8072e290` | `GetIsLensCapITRFall` | 12 | Restituisce `gSYSTEM+0x3d` | — | — |
| `8072e29c` | `GetIsLensCapInterrupt` | 12 | Restituisce `gSYSTEM+0x3e` | — | — |
| `8072e2a8` | `GetSysPictSelectImage` | 12 | Restituisce `sSysSet` | — | — |
| `8072e2b4` | `GetSysShootMode` | 12 | Restituisce `sSysSet+0x6` | — | `ChangeSizeAtDriveMode`, `HceMain`, `IPC_GetInfoMode`, `HceCaptureYUVManipulation`, `PlaySound_ShutterOnCapture` +15 |
| `8072e2c0` | `GetSysFocusZone` | 12 | Restituisce `sSysSet+0xa` | — | `UI_Check_FlashMode`, `UI_Check_Macro` |
| `8072e2cc` | `GetSysEVC` | 12 | Restituisce `sSysSet+0xc` | — | in tabella: `PreviewGetHandlerFunction` |
| `8072e2d8` | `GetSysRGBRed` | 12 | Restituisce `sSysSet+0xe` | — | in tabella: `PreviewGetHandlerFunction` |
| `8072e2e4` | `GetSysRGBGreen` | 12 | Restituisce `sSysSet+0x10` | — | in tabella: `PreviewGetHandlerFunction` |
| `8072e2f0` | `GetSysRGBBlue` | 12 | Restituisce `sSysSet+0x12` | — | in tabella: `PreviewGetHandlerFunction` |
| `8072e2fc` | `GetSysFlashMode` | 12 | Restituisce `sSysSet+0x14` | — | `HceCaptureYUVManipulation`, `CommonProcessForReleasedShutter1`, `Capture_FlashSetting`, `Shutter1_Process`, `CaptureImageSingle` +5 |
| `8072e308` | `GetSysFrame` | 12 | Restituisce `sSysSet+0x18` | — | `LoadImagePrint` |
| `8072e314` | `GetSysOutFocus` | 12 | Restituisce `sSysSet+0x1a` | — | — |
| `8072e320` | `GetSysPartshot` | 12 | Restituisce `sSysSet+0x1c` | — | — |
| `8072e32c` | `GetSysCartoon` | 12 | Restituisce `sSysSet+0x1e` | — | `LoadImagePrint` |
| `8072e338` | `GetSysColorMask` | 12 | Restituisce `sSysSet+0x20` | — | — |
| `8072e344` | `GetSysSaturation` | 12 | Restituisce `sSysSet+0x22` | — | `IPC_GetInfoSaturation` |
| `8072e350` | `GetSysSaturationLevel` | 12 | Restituisce `sSysSet+0x24` | — | `IPC_GetInfoSaturation` |
| `8072e35c` | `GetSysContrast` | 12 | Restituisce `sSysSet+0x26` | — | `IPC_GetInfoContrast` |
| `8072e368` | `GetSysShSpeedIndex` | 12 | Restituisce `sSysSet+0x28` | — | in tabella: `PreviewGetHandlerFunction` |
| `8072e374` | `GetSysIsLcdStatus` | 12 | Restituisce `sSysSet+0x2a` | — | — |
| `8072e380` | `GetSysTimeHour` | 12 | Restituisce `sSysSet+0x2c` | — | in tabella: `PreviewGetHandlerFunction` |
| `8072e38c` | `GetSysTimeMinute` | 12 | Restituisce `sSysSet+0x2e` | — | in tabella: `PreviewGetHandlerFunction` |
| `8072e398` | `GetSysTimeSec` | 12 | Restituisce `sSysSet+0x30` | — | — |
| `8072e3a4` | `GetSysTimeAMPM` | 12 | Restituisce `sSysSet+0x32` | — | in tabella: `PreviewGetHandlerFunction` |
| `8072e3b0` | `GetSysDateMonth` | 12 | Restituisce `sSysSet+0x36` | — | `HCE_SetupDestructor` |
| `8072e3bc` | `GetSysDateDay` | 12 | Restituisce `sSysSet+0x38` | — | in tabella: `PreviewGetHandlerFunction` |
| `8072e3c8` | `GetSysDateWeekDay` | 12 | Restituisce `sSysSet+0x3a` | — | — |
| `8072e3d4` | `GetSysFreeRecTimeHour` | 32 | Dati: `sSysSet` | — | — |
| `8072e3f4` | `GetSysFreeRecTimeMinute` | 32 | Dati: `sSysSet` | — | — |
| `8072e414` | `GetSysFreeRecTimeSec` | 12 | Restituisce `sSysSet+0x42` | — | — |
| `8072e420` | `GetSysFWVersion` | 12 | Restituisce `sSysSet+0x4c` | — | — |
| `8072e42c` | `GetSysFWBurnType` | 12 | Restituisce `sSysSet+0x50` | — | — |
| `8072e438` | `GetSysLcdOffLimit` | 12 | Restituisce `sSysSet+0x54` | — | — |
| `8072e444` | `GetSysSystemTimerTick` | 12 | Restituisce `sSysSet+0x58` | — | — |
| `8072e450` | `GetSysAutoPowerOffLimit` | 12 | Restituisce `sSysSet+0x60` | — | — |
| `8072e45c` | `GetSysRecAvailableTime` | 12 | Restituisce `sSysSet+0x64` | — | `OSD_Get_Data_Media_TotalTime`, `UI_Get_System_Info_TIME` |
| `8072e468` | `GetSysRecAvailableTimeForUI` | 12 | Restituisce `sSysSet+0x68` | — | `UI_Get_System_Info_TIME` |
| `8072e474` | `GetSysRecCurrentTime` | 12 | Restituisce `sSysSet+0x74` | — | `UI_Get_System_Info_TIME` |
| `8072e480` | `GetSysCFWVersion` | 12 | Restituisce `sSysSet+0x7c` | — | — |
| `8072e48c` | `GetSysCFWMinorVersion` | 12 | Restituisce `sSysSet+0x7e` | — | — |
| `8072e498` | `GetSysSize` | 12 | Restituisce `sSysSet+0x80` | — | `IPC_GetInfoResize`, `IPC_GetRectOnLDC`, `CreateAngleShot`, `UI_Check_Size` |
| `8072e4a4` | `GetSysQuality` | 12 | Restituisce `sSysSet+0x82` | — | in tabella: `PreviewGetHandlerFunction` |
| `8072e4b0` | `GetSysMeter` | 12 | Restituisce `sSysSet+0x84` | — | in tabella: `PreviewGetHandlerFunction` |
| `8072e4bc` | `GetSysEffect` | 12 | Restituisce `sSysSet+0x86` | — | `IPC_GetInfoEffect` |
| `8072e4c8` | `GetSysSharpness` | 12 | Restituisce `sSysSet+0x88` | — | `IPC_GetInfoSharp` |
| `8072e4d4` | `GetSysISO` | 12 | Restituisce `sSysSet+0x8a` | — | `UI_Check_ISO`, `UI_Check_Size` |
| `8072e4e0` | `GetSysWhiteBalance` | 12 | Restituisce `sSysSet+0x8c` | — | in tabella: `PreviewGetHandlerFunction` |
| `8072e4ec` | `GetSysSelfTimer` | 12 | Restituisce `sSysSet+0x8e` | — | `OIS_Shutter1Press_Preprocess`, `OIS_Shutter1PressStill`, `Af_GetSelfTimerOnOffInfo`, `Check_Sh1Press_Return_Condition`, `Sh1ButtonReleasedForVoideoMode` +25 |
| `8072e4f8` | `GetSysIsSelfTimerOutOK` | 12 | Restituisce `sSysSet+0xa6` | — | `SelfTimer_Common_Process` |
| `8072e504` | `GetSysVoiceMemo` | 12 | Restituisce `sSysSet+0x90` | — | `LogData_WriteRecord`, `HceCaptureYUVManipulation`, `CaptureImageContinuous`, `Capture_CheckError`, `Capture_Shutter2` +14 |
| `8072e510` | `GetSysCardSelect` | 12 | Restituisce `sSysSet+0x92` | — | — |
| `8072e51c` | `GetSysDCFError` | 12 | Restituisce `sSysSet+0x94` | — | — |
| `8072e528` | `GetSysPictSize` | 12 | Restituisce `sSysSet+0x96` | — | — |
| `8072e534` | `GetSysPictLayout` | 12 | Restituisce `sSysSet+0x98` | — | — |
| `8072e540` | `GetSysPictType` | 12 | Restituisce `sSysSet+0x9a` | — | — |
| `8072e54c` | `GetSysPictQuality` | 12 | Restituisce `sSysSet+0x9c` | — | — |
| `8072e558` | `GetSysPictDate` | 12 | Restituisce `sSysSet+0x9e` | — | — |
| `8072e564` | `GetSysPictFileName` | 12 | Restituisce `sSysSet+0xa0` | — | — |
| `8072e570` | `GetSysBatLevel` | 12 | Restituisce `sSysSet+0xa2` | — | in tabella: `PreviewGetHandlerFunction` |
| `8072e57c` | `GetSysBatCheckCount` | 12 | Restituisce `sSysSet+0xa4` | — | — |
| `8072e588` | `GetSysIrisIndex` | 12 | Restituisce `sSysSet+0xac` | — | in tabella: `PreviewGetHandlerFunction` |
| `8072e594` | `GetSysTestMode` | 12 | Restituisce `sSysSet+0xaa` | — | `IPC_GetInfoAdjMode` |
| `8072e5a0` | `GetSysIsTestModeChanged` | 12 | Restituisce `sSysSet+0xa7` | — | — |
| `8072e5ac` | `GetSysIsOISEnable` | 12 | Restituisce `sSysSet+0xb0` | — | `OIS_Shutter1Press_Preprocess`, `Af_GetOisOnOffFlag`, `SecondaryButtonHandler`, `TeleButtonReleasedForVideoMode`, `WideButtonReleasedForVideoMode` +4 |
| `8072e5b8` | `GetSysOISBootStatus` | 12 | Restituisce `sSysSet+0xbc` | — | — |
| `8072e5c4` | `GetSysFDOnPortrait` | 12 | Restituisce `sSysSet+0xc0` | — | — |
| `8072e5d0` | `GetSysFDOnChildren` | 12 | Restituisce `sSysSet+0xc2` | — | — |
| `8072e5dc` | `GetSysFDOnSelfShot` | 12 | Restituisce `sSysSet+0xc4` | — | — |
| `8072e5e8` | `GetSysFDOnHelpGuide` | 12 | Restituisce `sSysSet+0xc6` | — | — |
| `8072e5f4` | `GetSysFDOnBeautyShot` | 12 | Restituisce `sSysSet+0xc8` | — | — |
| `8072e600` | `GetSysFDRetouchLevel` | 12 | Restituisce `sSysSet+0xd2` | — | in tabella: `PreviewGetHandlerFunction` |
| `8072e60c` | `GetSysFDToneLevel` | 12 | Restituisce `sSysSet+0xd4` | — | in tabella: `PreviewGetHandlerFunction` |
| `8072e618` | `GetSysIsFlashChargeErr` | 12 | Restituisce `sSysSet+0xd9` | — | — |
| `8072e624` | `GetSysAutoFocus` | 12 | Restituisce `sSysSet+0xda` | — | `HceViewYUVManipulation`, `CommonProcessForReleasedShutter1`, `Sh2ButtonPressedForCaptureMode`, `AFSoundnMark`, `Capture_Shutter1_APart` +6 |
| `8072e630` | `GetSysPhotoStyler` | 12 | Restituisce `sSysSet+0xdc` | — | `IPC_GetInfoPssMode`, `SetRGB_Red`, `SetRGB_Green`, `SetRGB_Blue`, `UI_Check_Front_LCD_ColorStyle` |
| `8072e63c` | `GetSysOSDInfo` | 40 | Breve; unica chiamata a `ConfigGet`. Dati: `sSysSet` | `ConfigGet` | `HandleButtonMessage`, `DrawMotionTimerIcon`, `SelfTimer_Process`, `Capture_Shutter2`, `DisplayAvailableShoot` +13 |
| `8072e664` | `GetSysFrontDisplayInfo` | 12 | Restituisce `sSysSet+0xd6` | — | in tabella: `PreviewGetHandlerFunction` |
| `8072e670` | `GetSysLCDMode` | 12 | Restituisce `sSysSet+0xe0` | — | — |
| `8072e67c` | `GetSysHDMIOutStatus` | 8 | Restituisce sempre 0 | — | `LogFile_Type_Mode`, `calc_position`, `ViewImage_NextPage`, `ViewImage_PrevPage`, `Rotate_Handler_Enter` +5 |
| `8072e684` | `GetSysShutter1ID` | 12 | Restituisce `sSysSet+0xe2` | — | — |
| `8072e690` | `GetSysShutter2ID` | 12 | Restituisce `sSysSet+0xe4` | — | — |
| `8072e69c` | `GetSysShutter3ID` | 12 | Restituisce `sSysSet+0xe6` | — | — |
| `8072e6a8` | `GetSysIsPlayPowerOff` | 12 | Restituisce `sSysSet+0xe8` | — | — |
| `8072e6b4` | `GetSysIsPowerBtnOff` | 12 | Restituisce `sSysSet+0xe9` | — | — |
| `8072e6c0` | `GetSysIsProdInit` | 12 | Restituisce `sSysSet+0xea` | — | — |
| `8072e6cc` | `GetSysIsCSPowerOff` | 12 | Restituisce `sSysSet+0xeb` | — | — |
| `8072e6d8` | `GetSysLCDLocation` | 12 | Restituisce `sSysSet+0xee` | — | — |
| `8072e6e4` | `GetSysIsAviStart` | 12 | Restituisce `sSysSet+0xf1` | — | — |
| `8072e6f0` | `GetSysIsSetACB` | 12 | Restituisce `sSysSet+0xf2` | — | `UI_Check_ISO`, `UI_Check_ACB`, `UI_Check_Drive` |
| `8072e6fc` | `GetSysFnDescription` | 40 | Breve; unica chiamata a `ConfigGet`. Dati: `sSysSet` | `ConfigGet` | in tabella: `PreviewGetHandlerFunction` |
| `8072e724` | `GetSysPrevBatLevel` | 12 | Restituisce `sSysSet+0xf4` | — | — |
| `8072e730` | `GetSysPrevCaptureMode` | 12 | Restituisce `sSysSet+0xf6` | — | — |
| `8072e73c` | `GetSysTouchLockInitState` | 12 | Restituisce `sSysSet+0xd8` | — | `OSD_Get_Data_Touchlock_State` |
| `8072e748` | `GetSysVideoSize` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | in tabella: `PreviewGetHandlerFunction` |
| `8072e764` | `GetSysFrameRate` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | in tabella: `PreviewGetHandlerFunction` |
| `8072e780` | `GetSysStabilizer` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | in tabella: `PreviewGetHandlerFunction` |
| `8072e79c` | `GetSysVoiceMute` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | in tabella: `PreviewGetHandlerFunction` |
| `8072e7b8` | `GetSysVolume` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | in tabella: `PreviewGetHandlerFunction` |
| `8072e7d4` | `GetSysHapticStrength` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | in tabella: `PreviewGetHandlerFunction` |
| `8072e7f0` | `GetSysHapticSound` | 8 | Restituisce sempre 0 | — | — |
| `8072e7f8` | `GetSysBeepSound` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | in tabella: `PreviewGetHandlerFunction` |
| `8072e814` | `GetSysShutterSound` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | in tabella: `PreviewGetHandlerFunction` |
| `8072e830` | `GetSysStartsound` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | in tabella: `PreviewGetHandlerFunction` |
| `8072e84c` | `GetSysAFSound` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | in tabella: `PreviewGetHandlerFunction` |
| `8072e868` | `GetSysSelfShotSound` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | in tabella: `PreviewGetHandlerFunction` |
| `8072e884` | `GetSysLanguage` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | `HCE_SetupTestConstructor`, `OSDInitTextDPI`, `Reinitialize`, `OSDInit` |
| `8072e8a0` | `GetSysStartImage` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | `process_release_operation`, `UI_Setup_fh_handler` |
| `8072e8bc` | `GetSysGrid` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | in tabella: `PreviewGetHandlerFunction` |
| `8072e8d8` | `GetSysLCDBrightness` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | in tabella: `PreviewGetHandlerFunction` |
| `8072e8f4` | `GetSysQuickView` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | `HceCaptureYUVManipulation` |
| `8072e910` | `GetSysLCDSave` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | in tabella: `PreviewGetHandlerFunction` |
| `8072e92c` | `GetSysDateYear` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | in tabella: `PreviewGetHandlerFunction` |
| `8072e948` | `GetSysDateType` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | in tabella: `PreviewGetHandlerFunction` |
| `8072e964` | `GetSysWorldTime` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | `process_release_operation` |
| `8072e980` | `GetSysSummerTime` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | in tabella: `PreviewGetHandlerFunction` |
| `8072e99c` | `GetSysFileName` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | in tabella: `PreviewGetHandlerFunction` |
| `8072e9b8` | `GetSysImprint` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | in tabella: `PreviewGetHandlerFunction` |
| `8072e9d4` | `GetSysAutoPowerOff` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | in tabella: `PreviewGetHandlerFunction` |
| `8072e9f0` | `GetSysAFAux` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | in tabella: `PreviewGetHandlerFunction` |
| `8072ea0c` | `GetSysVideoOut` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | `init_scale`, `Refresh_TV_Coordinate` |
| `8072ea28` | `GetSysUSB` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | in tabella: `PreviewGetHandlerFunction` |
| `8072ea44` | `GetSysAutoRotate` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | `HceCaptureSequenceCB`, `CaptureImageSingle`, `Accel_SetOrientationInfo` |
| `8072ea60` | `GetSysBuiltinPC` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | in tabella: `PreviewGetHandlerFunction` |
| `8072ea7c` | `GetShootMode` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | `UI_Check_Drive` |
| `8072ea98` | `GetPreviousModeStatus` | 12 | Restituisce `gModeStatus+0x4` | — | `CheckPowerOff`, `Btn_TvButtonProcessKey`, `DirectionButtonPressedForMenuMode`, `EffectButtonPressedForMenu`, `DirectionButtonPressedForEffectMenuMode` +11 |
| `8072eaa4` | `GetCurrentModeStatus` | 12 | Restituisce `gModeStatus+0x6` | — | `LcdBrightness`, `PreviewDZoomOut`, `HceMain`, `IsValidPBKey`, `IPC_GetInfoMode` +75 |
| `8072eab0` | `GetNextModeStatus` | 12 | Restituisce `gModeStatus+0x8` | — | `IPC_GetInfoMode`, `HCE_PAviDestructor`, `TM_MainFCTCaptureVideoClip`, `Btn_PlayButtonProcessKey`, `Btn_Sh1OnPlaybackMode` +7 |
| `8072eabc` | `GetIsModeChangeDone` | 12 | Restituisce `gModeStatus+0xa` | — | `IsValidPBKey`, `HCE_OnPAviProcessKeys`, `HCE_OnPlaybackProcessKeys`, `HCE_OnThumbnailsProcessKeys`, `Btn_PlayButtonProcessKey` +5 |
| `8072eac8` | `GetIsChangeMode` | 12 | Restituisce `gModeStatus+0xb` | — | `ConnectComputer`, `HCE_PCConstructor`, `ImageDzoom_Trimming`, `AVI_Trimming`, `HCE_RestoreCurrentImage` +5 |
| `8072ead4` | `GetIsGoThroughIdle` | 12 | Restituisce `gModeStatus+0xc` | — | `HCE_ChangeHCEMode` |
| `8072eae0` | `GetIsPowerOff` | 12 | Restituisce `gModeStatus+0xd` | — | `HCE_PCDestructor`, `HCE_MsgBridge`, `SlideShow_EffectDraw`, `PM_Param_Err`, `PM_Load` +7 |
| `8072eaec` | `GetSceneMode` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | `change_mainmode_enum` |
| `8072eb08` | `GetIsResidentMemory` | 12 | Restituisce `sSMediaStatus` | — | — |
| `8072eb14` | `GetIsMounted` | 12 | Restituisce `sSMediaStatus+0x1` | — | `PictCardCheck`, `ConnectComputer`, `HCE_PCConstructor`, `HCE_OnViewImageProcessKeys`, `IsAbleToCopy` +16 |
| `8072eb20` | `GetIsMountOPEnd` | 12 | Restituisce `sSMediaStatus+0x2` | — | — |
| `8072eb2c` | `GetIsMountOPStarted` | 12 | Restituisce `sSMediaStatus+0x3` | — | — |
| `8072eb38` | `GetTotalPicNum` | 12 | Restituisce `sSMediaStatus+0xc` | — | `IsValidPBKey`, `PictCardCheck`, `ConnectPrinter`, `DCM_Create`, `DCM_Init` +87 |
| `8072eb44` | `GetPicsLeft` | 12 | Restituisce `sSMediaStatus+0x10` | — | `HceCaptureSequenceCB`, `SD_CaptureHandling`, `CaptureImageContinuous`, `CaptureImage1ofAEB`, `CaptureImageSingle` +15 |
| `8072eb50` | `GetBytesPerSector` | 12 | Restituisce `sSMediaStatus+0x14` | — | — |
| `8072eb5c` | `GetSectorsPerCluster` | 12 | Restituisce `sSMediaStatus+0x18` | — | — |
| `8072eb68` | `GetTotalClusters` | 12 | Restituisce `sSMediaStatus+0x1c` | — | — |
| `8072eb74` | `GetFreeClusters` | 12 | Restituisce `sSMediaStatus+0x20` | — | — |
| `8072eb80` | `GetSpaceLeft` | 16 | Dati: `sSMediaStatus` | — | `Menu_Restoration`, `IsCardAvailable`, `ReCalc_4_Max4GB_Limited`, `RemainTimeCalc` |
| `8072eb90` | `GetSizeMS` | 12 | Restituisce `sSMediaStatus+0x30` | — | — |
| `8072eb9c` | `GetSizeLS` | 12 | Restituisce `sSMediaStatus+0x34` | — | — |
| `8072eba8` | `GetPicLeft` | 12 | Restituisce `sSMediaStatus+0x38` | — | — |
| `8072ebb4` | `GetGSMSSuccess` | 12 | Restituisce `sSMediaStatus+0x40` | — | — |
| `8072ebc0` | `GetSpaceLeft4DPOF` | 16 | Dati: `sSMediaStatus` | — | `IsAbleToCopy`, `Menu_Restoration`, `IsCardAvailable` |
| `8072ebd0` | `GetMediaType` | 12 | Restituisce `sSMediaStatus+0x50` | — | in tabella: `PreviewGetHandlerFunction` |
| `8072ebdc` | `GetDriveType` | 12 | Restituisce `sSMediaStatus+0x52` | — | `ConnectComputer`, `HCE_PCConstructor`, `IsAbleToCopy`, `Recycle_CreateFolder`, `Recycle_EraseAll` +15 |
| `8072ebe8` | `GetSDLock` | 12 | Restituisce `sSMediaStatus+0x54` | — | `ui_pb_draft_delete` |
| `8072ebf4` | `GetMediaSuccess` | 12 | Restituisce `sSMediaStatus+0x58` | — | `Prepare_Mode_Change` |
| `8072ec00` | `GetIsMsgFIFOFlushed` | 12 | Restituisce `sMessageGlobal` | — | — |
| `8072ec0c` | `GetValidImage` | 12 | Restituisce `sMessageGlobal+0x2` | — | `display_image`, `Is_InvalidImage` |
| `8072ec18` | `GetAccessStatus` | 12 | Restituisce `sMessageGlobal+0x4` | — | — |
| `8072ec24` | `GetAccessCheckCount` | 12 | Restituisce `sMessageGlobal+0x6` | — | — |
| `8072ec30` | `GetIsStartAccess` | 12 | Restituisce `sMessageGlobal+0x8` | — | — |
| `8072ec3c` | `GetOpZoomToTalStep` | 28 | Dati: `gModeStatus` | — | in tabella: `PreviewGetHandlerFunction` |
| `8072ec58` | `GetOpZoomCurrentStep` | 48 | Dati: `gModeStatus`, `gZoomStatus` | — | in tabella: `PreviewGetHandlerFunction` |
| `8072ec88` | `GetDZoomTotalStep` | 8 | Restituisce sempre 40 | — | in tabella: `PreviewGetHandlerFunction` |
| `8072ec90` | `GetDZoomCurrentStep` | 12 | Restituisce `sSensorConfig` | — | `Front_LCD_Self_Shot_Action` |
| `8072ec9c` | `GetDZoomDisableFlag` | 200 | Dati: `gModeStatus`, `sSysSet` | `FD_FRStatus` | in tabella: `PreviewGetHandlerFunction` |
| `8072ed64` | `GetUseFWCountryFlag` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | in tabella: `PreviewGetHandlerFunction` |
| `8072ed80` | `GetChineseLanguageUseFlag` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | in tabella: `PreviewGetHandlerFunction` |
| `8072ed9c` | `GetUseWiFiCountryChanelFlag` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | in tabella: `PreviewGetHandlerFunction` |
| `8072edb8` | `GetFrontLcdDemoFlag` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | in tabella: `PreviewGetHandlerFunction` |
| `8072edd4` | `GetFaceDetectionBackup` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | in tabella: `PreviewGetHandlerFunction` |
| `8072edf0` | `GetShakeFreeStatus` | 28 | Breve; unica chiamata a `Get_ShakeFree_Status` | `Get_ShakeFree_Status` | in tabella: `PreviewGetHandlerFunction` |
| `8072ee0c` | `GetAFTargetColor` | 28 | Breve; unica chiamata a `TargetColorValue` | `TargetColorValue` | in tabella: `PreviewGetHandlerFunction` |
| `8072ee28` | `GetMultiAFPosition` | 28 | Breve; unica chiamata a `MultiAfPositionValue` | `MultiAfPositionValue` | in tabella: `PreviewGetHandlerFunction` |
| `8072ee44` | `GetAngleGuideState` | 232 | Testi: `%s :: %d %d`, `GetAngleGuideState` | `GetAngleShotStatus`, `Printf_B` | in tabella: `PreviewGetHandlerFunction` |
| `8072ef2c` | `GetCaptureMediaState` | 108 | Chiama tramite puntatore | `GetHceStatus` | `OSD_Get_Data_MediaState` |
| `8072ef98` | `GetGestureView` | 28 | Breve; unica chiamata a `ConfigGet` | `ConfigGet` | `Get_Gesture_View`, `Air_UI_Input_Event` |
| `8072efb4` | `InitializeHMQs` | 56 |  | `HMQ_Initialize` | `HceMain` |
| `8072efec` | `DequeueingHMQ` | 620 | Dati: `sSysSet`, `bUSBSuccess`, `gSYSTEM` +1 | `HMQ_IsEmpty`, `HMQ_GetMessage`, `HostGetMessage`, `IsTautology_Enable`, `Is_Tautology_Rec_Enable` +1 | `HceMain` |
| `8072f258` | `ViewModeInit` | 992 | Testi: `0220`, `COPYRIGHT, 2009`, `SAMSUNG ST500 / SAMSUNG ST510 / VLUU ST500 / SAM…` +2. Dati: `guwQuickViewTimeMSec`, `S_info`, `sSysSet` +5 | `I43_SetFileType`, `ConfigGet`, `I43_ConfigCapture`, `I43_SetParam`, `I43_SetParamLong` +5 | `Init_HmCreate` |
| `8072f638` | `HCE_CheckTime` | 248 | Dati: `sSysSet` | `I43_GetClock`, `ConfigGet`, `I43_GetParam`, `I43_SetClock` | `Init_CheckRTC` |
| `8072f730` | `SetSystemTimer` | 60 |  | `Btn_ResetTimerVariables`, `I43_SetTimer` | `HCE_PCDestructor`, `HCE_PCConstructor`, `PB_CopyToCard`, `Restoration`, `avi_pause` +42 |
| `8072f76c` | `ReCalc_4_Max4GB_Limited` | 172 |  | `ConfigGet`, `GetSpaceLeft`, `__udivdi3` | `CaptureVideoClip` |
| `8072f818` | `RemainTimeCalc` | 252 |  | `GetSpaceLeft`, `__udivdi3`, `__umoddi3` | `RemainVideoTimeCalc`, `RemainWaveTimeCalc` |
| `8072f914` | `RemainVideoTimeCalc` | 188 | Dati: `sSysSet` | `ConfigGet`, `RemainTimeCalc` | `CaptureVideoClip`, `FormatMedia`, `HCE_OnNewMode`, `HCE_OnBkgStoreComplete`, `HCE_ChangeHCEMode4Bootup` +2 |
| `8072f9d0` | `RemainWaveTimeCalc` | 76 |  | `RemainTimeCalc` | `HCE_OnWavOperationComplete`, `HCE_OnBkgStoreComplete`, `HCE_VoiceRECConstructor`, `VoiceSh1Pressed` |
| `8072fa1c` | `Count2Time` | 104 |  | — | `TimerHandler` |
| `8072fa84` | `WaitForInt` | 8 | Restituisce sempre 1 | — | `HCE_PCDestructor`, `HCE_TestConstructor`, `HCE_VoiceRECDestructor` |
| `8072fa8c` | `SetImagePrint` | 780 | Chiama tramite puntatore | `I43_ConfigCapture`, `CalcY`, `CalcU`, `CalcV`, `I43_SetGDA` +1 | `HCE_TestConstructor` |
| `8072fd98` | `SystemFlashOff` | 12 | Azzera `sSysSet+0x14` | — | `AeDebugInitShutterBlack` |
| `8072fda4` | `SystemIso100` | 16 | Dati: `sSysSet` | — | `AeDebugInitShutterBlack` |
| `8072fdb4` | `SetCoachMode` | 152 | Dati: `gCoachMode` | `I43_SetMode`, `HCE_WaitForCoachMode`, `I43_SetStatisticsPattern`, `I43_SendHCEMessage`, `OsThreadSleepMS` +1 | `HCE_PCConstructor`, `Recycle_EraseAll`, `Cmd_Usb`, `TM_MainFCTSelectTV`, `TM_MainFCTFormatResidentMem` +12 |
| `8072fe4c` | `SetConfigValue` | 8 | Breve; unica chiamata a `ConfigSet` | `ConfigSet` | — |
| `8072fe54` | `SetHceStatus` | 12 | Imposta `gSYSTEM+0x10` | — | `Adj_IRCheck_Capture`, `ConnectComputer`, `ConnectPrinter`, `HCE_PCConstructor`, `Restoration` +71 |
| `8072fe60` | `SetPowerBtn` | 12 | Imposta `gSYSTEM+0x14` | — | — |
| `8072fe6c` | `SetUserMsgParam` | 12 | Imposta `gSYSTEM+0x16` | — | — |
| `8072fe78` | `SetFirstShot` | 12 | Imposta `gSYSTEM+0x1c` | — | — |
| `8072fe84` | `SetBootupStatus` | 16 | Dati: `gSYSTEM` | — | — |
| `8072fe94` | `SetIsVideoOutChanged` | 12 | Imposta `gSYSTEM+0x28` | — | — |
| `8072fea0` | `SetIsOnTVOut` | 12 | Imposta `gSYSTEM+0x2b` | — | — |
| `8072feac` | `SetIsSoundFinished` | 12 | Imposta `gSYSTEM+0x29` | — | `OIS_Download`, `ProcessFor_UFI_COMMAND_Check`, `ConnectComputer`, `USBCommunication_PRINTER`, `HCE_PCConstructor` +25 |
| `8072feb8` | `SetIsMannerMode` | 12 | Imposta `gSYSTEM+0x2c` | — | — |
| `8072fec4` | `SetIsNin1SaveDone` | 12 | Imposta `gSYSTEM+0x2d` | — | `Init_HceVariables` |
| `8072fed0` | `SetIsDZoomProcessing` | 12 | Imposta `gSYSTEM+0x2f` | — | `PreviewDZoomOut`, `PreviewDZoomIn`, `Init_HceVariables` |
| `8072fedc` | `SetIsPrevCardExist` | 12 | Imposta `gSYSTEM+0x33` | — | — |
| `8072fee8` | `SetIsCurrCardExist` | 12 | Imposta `gSYSTEM+0x34` | — | — |
| `8072fef4` | `SetIsUsbConnected` | 12 | Imposta `gSYSTEM+0x35` | — | — |
| `8072ff00` | `SetIsTVOutConnected` | 12 | Imposta `gSYSTEM+0x37` | — | — |
| `8072ff0c` | `SetIsPlaybackFormat` | 12 | Imposta `gSYSTEM+0x38` | — | — |
| `8072ff18` | `SetIsPowerOffAudioPlay` | 12 | Imposta `gSYSTEM+0x3b` | — | — |
| `8072ff24` | `SetIsLensCapOpened` | 12 | Imposta `gSYSTEM+0x3c` | — | — |
| `8072ff30` | `SetIsLensCapITRFall` | 12 | Imposta `gSYSTEM+0x3d` | — | — |
| `8072ff3c` | `SetIsLensCapInterrupt` | 12 | Imposta `gSYSTEM+0x3e` | — | — |
| `8072ff48` | `SetSysPictSelectImage` | 12 | Imposta `sSysSet` | — | — |
| `8072ff54` | `SetSysChargingStrobo` | 12 | Imposta `sSysSet+0x4` | — | `TM_ParamSettingBatteryLevel`, `TM_CaptureImage`, `Capture_FlashCharge`, `Shutter1_Process`, `Flash_InitializeGPIO` +3 |
| `8072ff60` | `SetSysShootMode` | 12 | Breve; unica chiamata a `SetAdvancedShotToShot`. Dati: `sSysSet` | `SetAdvancedShotToShot` | `Btn_UsbConnection`, `Btn_PlayButtonProcessKey`, `Btn_Sh1OnPlaybackMode`, `CaptureImageMultiple`, `DisplayAvailableShootOSD` +5 |
| `8072ff6c` | `SetSysFocusZone` | 12 | Imposta `sSysSet+0xa` | — | — |
| `8072ff78` | `SetSysEVC` | 12 | Imposta `sSysSet+0xc` | — | — |
| `8072ff84` | `SetSysRGBRed` | 12 | Imposta `sSysSet+0xe` | — | `UI_Check_Front_LCD_ColorStyle` |
| `8072ff90` | `SetSysRGBGreen` | 12 | Imposta `sSysSet+0x10` | — | `UI_Check_Front_LCD_ColorStyle` |
| `8072ff9c` | `SetSysRGBBlue` | 12 | Imposta `sSysSet+0x12` | — | `UI_Check_Front_LCD_ColorStyle` |
| `8072ffa8` | `SetSysFlashMode` | 12 | Imposta `sSysSet+0x14` | — | `TM_CheckDefectPixel`, `StroboLevelTest`, `Cmd_Set`, `HCE_TestConstructor`, `TM_CaptureImage` +5 |
| `8072ffb4` | `SetSysFrame` | 12 | Imposta `sSysSet+0x18` | — | — |
| `8072ffc0` | `SetSysOutFocus` | 12 | Imposta `sSysSet+0x1a` | — | — |
| `8072ffcc` | `SetSysPartshot` | 12 | Imposta `sSysSet+0x1c` | — | — |
| `8072ffd8` | `SetSysCartoon` | 12 | Imposta `sSysSet+0x1e` | — | — |
| `8072ffe4` | `SetSysColorMask` | 12 | Imposta `sSysSet+0x20` | — | — |
| `8072fff0` | `SetSysSaturation` | 12 | Imposta `sSysSet+0x22` | — | `UI_Check_Front_LCD_ColorStyle` |
| `8072fffc` | `SetSysSaturationLevel` | 12 | Imposta `sSysSet+0x24` | — | `UI_Check_Front_LCD_ColorStyle` |
| `80730008` | `SetSysContrast` | 12 | Imposta `sSysSet+0x26` | — | — |
| `80730014` | `SetSysShSpeedIndex` | 12 | Imposta `sSysSet+0x28` | — | — |
| `80730020` | `SetSysIsLcdStatus` | 12 | Imposta `sSysSet+0x2a` | — | — |
| `8073002c` | `SetSysTimeHour` | 12 | Imposta `sSysSet+0x2c` | — | in tabella: `PreviewSetHandlerFunction` |
| `80730038` | `SetSysTimeMinute` | 12 | Imposta `sSysSet+0x2e` | — | in tabella: `PreviewSetHandlerFunction` |
| `80730044` | `SetSysTimeSec` | 12 | Imposta `sSysSet+0x30` | — | — |
| `80730050` | `SetSysTimeAMPM` | 12 | Imposta `sSysSet+0x32` | — | in tabella: `PreviewSetHandlerFunction` |
| `8073005c` | `SetSysDateYear` | 52 | Dati: `sSysSet` | `ConfigSet` | in tabella: `PreviewSetHandlerFunction` |
| `80730090` | `SetSysDateMonth` | 12 | Imposta `sSysSet+0x36` | — | in tabella: `PreviewSetHandlerFunction` |
| `8073009c` | `SetSysDateDay` | 12 | Imposta `sSysSet+0x38` | — | in tabella: `PreviewSetHandlerFunction` |
| `807300a8` | `SetSysDateWeekDay` | 12 | Imposta `sSysSet+0x3a` | — | — |
| `807300b4` | `SetSysDateType` | 12 | Imposta `sSysSet+0x3c` | — | — |
| `807300c0` | `SetSysFreeRecTimeHour` | 12 | Imposta `sSysSet+0x3e` | — | — |
| `807300cc` | `SetSysFreeRecTimeMinute` | 12 | Imposta `sSysSet+0x40` | — | — |
| `807300d8` | `SetSysFreeRecTimeSec` | 12 | Imposta `sSysSet+0x42` | — | in tabella: `PreviewSetHandlerFunction` |
| `807300e4` | `SetSysFWVersion` | 12 | Imposta `sSysSet+0x4c` | — | — |
| `807300f0` | `SetSysFWBurnType` | 12 | Imposta `sSysSet+0x50` | — | — |
| `807300fc` | `SetSysLcdOffLimit` | 12 | Imposta `sSysSet+0x54` | — | — |
| `80730108` | `SetSysSystemTimerTick` | 12 | Imposta `sSysSet+0x58` | — | — |
| `80730114` | `SetSysAutoPowerOffLimit` | 12 | Imposta `sSysSet+0x60` | — | — |
| `80730120` | `SetSysRecAvailableTime` | 12 | Imposta `sSysSet+0x64` | — | — |
| `8073012c` | `SetSysCFWVersion` | 12 | Imposta `sSysSet+0x7c` | — | — |
| `80730138` | `SetSysCFWMinorVersion` | 12 | Imposta `sSysSet+0x7e` | — | — |
| `80730144` | `SetSysSize` | 12 | Imposta `sSysSet+0x80` | — | `UI_Check_Drive` |
| `80730150` | `SetSysQuality` | 12 | Imposta `sSysSet+0x82` | — | — |
| `8073015c` | `SetSysMeter` | 12 | Imposta `sSysSet+0x84` | — | — |
| `80730168` | `SetSysEffect` | 12 | Imposta `sSysSet+0x86` | — | — |
| `80730174` | `SetSysSharpness` | 12 | Imposta `sSysSet+0x88` | — | — |
| `80730180` | `SetSysISO` | 12 | Imposta `sSysSet+0x8a` | — | `StroboLevelTest`, `UI_Check_ISO` |
| `8073018c` | `SetSysWhiteBalance` | 12 | Imposta `sSysSet+0x8c` | — | — |
| `80730198` | `SetSysIsOISEnable` | 16 | Dati: `sSysSet` | — | `BatteryStartLvlChk`, `SetSysSelfTimer`, `SetOISStatus`, `LoadSystemSet` |
| `807301a8` | `SetSysSelfTimer` | 84 | Dati: `sSysSet` | `GetSysIsOISEnable`, `GetSysSelfTimer`, `ConfigGet`, `SetSysIsOISEnable` | `SD_CaptureHandling`, `Init_HceVariables`, `SelfTimer_Process`, `Capture_Shutter2`, `SetSelfTimer` +4 |
| `807301fc` | `SetSysIsSelfTimerOutOK` | 12 | Imposta `sSysSet+0xa6` | — | `SelfTimer_Common_Process`, `TimerHandler` |
| `80730208` | `SetSysVoiceMemo` | 12 | Imposta `sSysSet+0x90` | — | `HCE_PlaybackConstructor`, `Init_HceVariables`, `SetVoiceMemo`, `HCE_OnNewMode`, `HCE_OnWavOperationComplete` +6 |
| `80730214` | `SetSysCardSelect` | 12 | Imposta `sSysSet+0x92` | — | — |
| `80730220` | `SetSysDCFError` | 12 | Imposta `sSysSet+0x94` | — | — |
| `8073022c` | `SetSysPictSize` | 12 | Imposta `sSysSet+0x96` | — | — |
| `80730238` | `SetSysPictLayout` | 12 | Imposta `sSysSet+0x98` | — | — |
| `80730244` | `SetSysPictType` | 12 | Imposta `sSysSet+0x9a` | — | — |
| `80730250` | `SetSysPictQuality` | 12 | Imposta `sSysSet+0x9c` | — | — |
| `8073025c` | `SetSysPictDate` | 12 | Imposta `sSysSet+0x9e` | — | — |
| `80730268` | `SetSysPictFileName` | 12 | Imposta `sSysSet+0xa0` | — | — |
| `80730274` | `SetSysBatLevel` | 12 | Imposta `sSysSet+0xa2` | — | in tabella: `PreviewSetHandlerFunction` |
| `80730280` | `SetSysBatCheckCount` | 12 | Imposta `sSysSet+0xa4` | — | — |
| `8073028c` | `SetSysIrisIndex` | 12 | Imposta `sSysSet+0xac` | — | — |
| `80730298` | `SetSysTestMode` | 12 | Imposta `sSysSet+0xaa` | — | — |
| `807302a4` | `SetSysIsTestModeChanged` | 12 | Imposta `sSysSet+0xa7` | — | — |
| `807302b0` | `SetSysOISBootStatus` | 16 | Dati: `sSysSet` | — | — |
| `807302c0` | `SetSysFDOnPortrait` | 12 | Imposta `sSysSet+0xc0` | — | — |
| `807302cc` | `SetSysFDOnChildren` | 12 | Imposta `sSysSet+0xc2` | — | — |
| `807302d8` | `SetSysFDOnSelfShot` | 12 | Imposta `sSysSet+0xc4` | — | — |
| `807302e4` | `SetSysFDOnHelpGuide` | 12 | Imposta `sSysSet+0xc6` | — | — |
| `807302f0` | `SetSysFDOnBeautyShot` | 12 | Imposta `sSysSet+0xc8` | — | — |
| `807302fc` | `SetSysFDRetouchLevel` | 12 | Imposta `sSysSet+0xd2` | — | — |
| `80730308` | `SetSysFDToneLevel` | 12 | Imposta `sSysSet+0xd4` | — | — |
| `80730314` | `SetSysIsFlashChargeErr` | 12 | Imposta `sSysSet+0xd9` | — | — |
| `80730320` | `SetSysAutoFocus` | 12 | Imposta `sSysSet+0xda` | — | `UI_Check_AutoFocus` |
| `8073032c` | `SetSysPhotoStyler` | 12 | Imposta `sSysSet+0xdc` | — | `UI_Check_Front_LCD_ColorStyle` |
| `80730338` | `SetSysOSDInfo` | 12 | Imposta `sSysSet+0xde` | — | — |
| `80730344` | `SetSysLCDMode` | 12 | Imposta `sSysSet+0xe0` | — | — |
| `80730350` | `SetSysShutter1ID` | 12 | Imposta `sSysSet+0xe2` | — | — |
| `8073035c` | `SetSysShutter2ID` | 12 | Imposta `sSysSet+0xe4` | — | — |
| `80730368` | `SetSysShutter3ID` | 12 | Imposta `sSysSet+0xe6` | — | — |
| `80730374` | `SetSysIsPlayPowerOff` | 12 | Imposta `sSysSet+0xe8` | — | `Prepare_Mode_Change` |
| `80730380` | `SetSysIsPowerBtnOff` | 12 | Imposta `sSysSet+0xe9` | — | — |
| `8073038c` | `SetSysIsProdInit` | 12 | Imposta `sSysSet+0xea` | — | — |
| `80730398` | `SetSysIsCSPowerOff` | 12 | Imposta `sSysSet+0xeb` | — | — |
| `807303a4` | `SetSysLCDLocation` | 12 | Imposta `sSysSet+0xee` | — | — |
| `807303b0` | `SetSysIsAviStart` | 12 | Imposta `sSysSet+0xf1` | — | — |
| `807303bc` | `SetSysIsSetACB` | 12 | Imposta `sSysSet+0xf2` | — | `UI_Check_ACB` |
| `807303c8` | `SetSysPrevBatLevel` | 12 | Imposta `sSysSet+0xf4` | — | — |
| `807303d4` | `SetSysPrevCaptureMode` | 12 | Imposta `sSysSet+0xf6` | — | — |
| `807303e0` | `SetSysTouchLockInitState` | 12 | Imposta `sSysSet+0xd8` | — | `UI_Front_LCD_Self_Shot_Normal_Mode_Acti…`, `Front_LCD_On_Off_Action`, `Front_LCD_Self_Timer_Action`, `UI_preview_main_handler` |
| `807303ec` | `SetPreviousModeStatus` | 12 | Imposta `gModeStatus+0x4` | — | `ProcessPowerBtnForUsbMode`, `CheckPowerOff`, `ProcessFor_UFI_COMMAND_Check`, `ConnectComputer`, `HCE_OnPCProcessKeys` +5 |
| `807303f8` | `SetCurrentModeStatus` | 12 | Imposta `gModeStatus+0x6` | — | `Cmd_Set`, `Cmd_Effect`, `AdjCheck_LockLevel`, `Btn_PlayButtonProcessKey`, `PowerOffCoach` +1 |
| `80730404` | `SetNextModeStatus` | 12 | Imposta `gModeStatus+0x8` | — | `Cmd_ModeChange`, `TM_MainFCTSelectTV`, `TM_MainFCTCaptureVideoClip`, `SaveDefocusValue`, `CheckScriptOnDisconnedUSB` +4 |
| `80730410` | `SetIsModeChangeDone` | 12 | Imposta `gModeStatus+0xa` | — | `DCM_Control_Error`, `FromWhereToPB`, `HCE_PlaybackConstructor`, `CheckDirectUsbConnected`, `HCE_TestConstructor` +3 |
| `8073041c` | `SetIsChangeMode` | 12 | Imposta `gModeStatus+0xb` | — | `ConnectPrinter`, `HCE_PCConstructor`, `Cmd_ModeChange`, `TM_MainFCTSelectTV`, `TM_MainFCTCaptureVideoClip` +5 |
| `80730428` | `SetIsGoThroughIdle` | 12 | Imposta `gModeStatus+0xc` | — | `DCM_Control_Error`, `Resize_Handler_Enter`, `Rotate_Handler_Enter`, `Menu_Copy`, `CopyToCard` +50 |
| `80730434` | `SetIsPowerOff` | 12 | Imposta `gModeStatus+0xd` | — | `BatteryStartLvlChk`, `Cmd_PowerOFF`, `HceCaptureSequenceCB`, `Af_DefocusWrite2E2PRom`, `BatteryExceptionHandler` +9 |
| `80730440` | `SetIsResidentMemory` | 12 | Imposta `sSMediaStatus` | — | — |
| `8073044c` | `SetIsMounted` | 12 | Imposta `sSMediaStatus+0x1` | — | — |
| `80730458` | `SetIsMountOPEnd` | 12 | Imposta `sSMediaStatus+0x2` | — | — |
| `80730464` | `SetIsMountOPStarted` | 12 | Imposta `sSMediaStatus+0x3` | — | — |
| `80730470` | `SetTotalPicNum` | 12 | Imposta `sSMediaStatus+0xc` | — | — |
| `8073047c` | `SetPicsLeft` | 12 | Imposta `sSMediaStatus+0x10` | — | `HceCaptureSequenceCB`, `CaptureImage1ofAEB`, `CaptureImageSingle` |
| `80730488` | `SetBytesPerSector` | 12 | Imposta `sSMediaStatus+0x14` | — | — |
| `80730494` | `SetSectorsPerCluster` | 12 | Imposta `sSMediaStatus+0x18` | — | — |
| `807304a0` | `SetTotalClusters` | 12 | Imposta `sSMediaStatus+0x1c` | — | — |
| `807304ac` | `SetFreeClusters` | 12 | Imposta `sSMediaStatus+0x20` | — | — |
| `807304b8` | `SetSpaceLeft` | 16 | Dati: `sSMediaStatus` | — | — |
| `807304c8` | `SetSizeMS` | 12 | Imposta `sSMediaStatus+0x30` | — | — |
| `807304d4` | `SetSizeLS` | 12 | Imposta `sSMediaStatus+0x34` | — | — |
| `807304e0` | `SetPicLeft` | 12 | Imposta `sSMediaStatus+0x38` | — | — |
| `807304ec` | `SetGSMSSuccess` | 12 | Imposta `sSMediaStatus+0x40` | — | — |
| `807304f8` | `SetSpaceLeft4DPOF` | 16 | Dati: `sSMediaStatus` | — | — |
| `80730508` | `SetMediaType` | 12 | Imposta `sSMediaStatus+0x50` | — | in tabella: `PreviewSetHandlerFunction` |
| `80730514` | `SetDriveType` | 12 | Imposta `sSMediaStatus+0x52` | — | `Cmd_Usb`, `Sub_MountMemory`, `MountMemory` |
| `80730520` | `SetSDLock` | 12 | Imposta `sSMediaStatus+0x54` | — | — |
| `8073052c` | `SetMediaSuccess` | 12 | Imposta `sSMediaStatus+0x58` | — | — |
| `80730538` | `SetIsMsgFIFOFlushed` | 12 | Imposta `sMessageGlobal` | — | `Init_HceVariables` |
| `80730544` | `SetValidImage` | 12 | Imposta `sMessageGlobal+0x2` | — | `HCE_RestoreCurrentImage`, `HCE_PlaybackConstructor`, `display_image`, `HCE_OnValidImage` |
| `80730550` | `SetAccessStatus` | 12 | Imposta `sMessageGlobal+0x4` | — | — |
| `8073055c` | `SetAccessCheckCount` | 12 | Imposta `sMessageGlobal+0x6` | — | — |
| `80730568` | `SetIsStartAccess` | 12 | Imposta `sMessageGlobal+0x8` | — | `HCE_PCDestructor`, `ConnectComputer`, `ConnectPrinter`, `HCE_PCConstructor` |
| `80730574` | `GetDirectFileSize` | 80 |  | `DirectFsFileOpen`, `DirectFsFileClose` | `AeDebugCopyDirectFsFile`, `AeDebugSetLscBin`, `AeDebugGetLscBin`, `AeDebugGetDefectBin`, `Adj_VertLog` +8 |
| `807305c4` | `SetFWVersion` | 12 | Restituisce `sSysSet+0x4c` | — | `Init_HceVariables` |

## Hce/System/Columbus/Common/SystemCommon.c

1 funzioni, da `807305d0` a `807305d0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `807305d0` | `ExtractMainSort` | 316 | Testi: `A:\Main.sort.txt`, `I:\Main.sort.txt` | `GetDirectFileSize`, `DirectPoolAllocEx`, `DirectFsFileOpen`, `DirectFsFileRead`, `MountMemory` +4 | `S_UpgradeFW` |
