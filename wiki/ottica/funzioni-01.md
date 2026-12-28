# Stabilizzatore ottico e zoom: funzioni, parte 1 di 1

[Inizio](../README.md) · [Stabilizzatore ottico e zoom](README.md)

## CCD, generatore di tempi e zoom

58 funzioni, da `80054ebc` a `8005a3f4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80054ebc` | `SetDisplayWindow` | 684 | Dati: `gModeStatus`, `S_info` | `ConfigGet`, `IsWideSize_DZoom`, `I43_DisplayWindow`, `OsThreadSleepMS` | `SensorConfigView`, `InitSensorWindow4VideoClip` |
| `80055168` | `SensorConfigCapture` | 256 | Dati: `sSysSet`, `sCapResolutions`, `gModeStatus` +1 | `I43_SetSensorWindow`, `I43_SetImageSize` | `ChangeSizeAtDriveMode`, `S_SetSize`, `InitSensorWindow4VideoClip`, `SensorDZoomStep`, `AeAdjustCapture` +7 |
| `80055268` | `DZoomStep_12M_NormalSize` | 3832 | Dati: `gDZoomView`, `gDZoomCap` | `GetSensorMode` | `InitDZoomStep` |
| `80056160` | `InitAVIDZoomStep` | 668 | Dati: `gDZoomView` | — | — |
| `800563fc` | `GetStabilizerOnCoordinate` | 252 | Dati: `S_info`, `gDZoomView` | `I43_GetParamLong` | — |
| `800564f8` | `ReadSensorThermisterADCValue` | 36 | Breve; unica chiamata a `I43_GetParam` | `I43_GetParam` | `AeGetSystemThermisterADCValue` |
| `8005651c` | `InitDZoomStep` | 8004 | Testi: `::::: %s now sensormode is %d :::::`, `InitDZoomStep`. Dati: `gModeStatus`, `gDZoomView`, `gDZoomCap` +1 | `IsWideSize_DZoom`, `GetSensorMode`, `SetSensorMode`, `ConfigGet`, `Printf_B` +2 | `SensorConfigView`, `ChangeSizeAtDriveMode`, `InitSensorWindow4VideoClip`, `HceDZoomInit`, `InitPreBootProc2` +5 |
| `80058460` | `SensorConfigView` | 480 | Dati: `S_info`, `sCurrButtons`, `sOldButtons` +4 | `GetHceStatus`, `SetDisplayWindow`, `I43_SetSensorWindow`, `ConfigGet`, `InitDZoomStep` | `ChangeSizeAtDriveMode`, `S_SetSize`, `InitSensorWindow4VideoClip`, `HceDZoomInit`, `SensorDZoomStep` +10 |
| `80058640` | `ChangeSizeAtDriveMode` | 468 | Testi: `ConfigGet( CONFIG_IMG_SIZE ):%d`. Dati: `sSensorConfig`, `sCurrButtons` | `ConfigGet`, `Printf_B`, `SetNail`, `HCE_SetDisplayMode`, `SensorConfigView` +6 | — |
| `80058814` | `S_SetSize` | 300 | Dati: `gDZoomView`, `gDZoomCap`, `S_info` | `I43_SetParam`, `SensorConfigView`, `SensorConfigCapture`, `SetNail` | `InitPreBootProc2` |
| `80058940` | `InitSensorWindow4VideoClip` | 472 | Dati: `S_info`, `sSensorConfig`, `sCurrButtons` +3 | `SetDisplayWindow`, `ConfigGet`, `OsThreadSleepMS`, `HCE_SetDisplayMode`, `InitDZoomStep` +2 | `InitPreBootProc2`, `AviCaptureConstructor` |
| `80058b18` | `HceDZoomInit` | 292 | Dati: `gModeStatus`, `sSensorConfig`, `gCoachMode` | `InitDZoomStep`, `ConfigGet`, `SensorConfigView` | `CaptureConstructor` |
| `80058c3c` | `SensorDZoomStep` | 132 | Dati: `sSensorConfig` | `SensorConfigView`, `SensorConfigCapture` | `PreviewDZoomOut`, `PreviewDZoomIn`, `HCE_OnNewMode` |
| `80058cc0` | `CCD_InitializeGPIO` | 448 |  | `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `I43_SetGPIOEx` | `S_InitializeGPIO` |
| `80058e80` | `CCD_PowerOn` | 180 | Dati: `bCCD_On` | `I43_SetGPIOEx`, `OsThreadSleepMS` | `InitPreBootProc1`, `CCD_WakeUpMode` |
| `80058f34` | `CCD_PowerOff` | 180 | Dati: `bCCD_On` | `I43_SetGPIOEx`, `OsThreadSleepMS` | `CCD_SleepMode`, `Fpga_BMP_Write`, `PowerOffCoach`, `dp_get_device_info`, `dp_main` |
| `80058fe8` | `CCD_SleepMode` | 36 | Dati: `bCCD_On` | `CCD_PowerOff` | `HCE_PCConstructor`, `HCE_PlaybackConstructor`, `HCE_ChangeHCEMode`, `HCE_ChangeHCEMode4Bootup`, `HCE_SetupTestConstructor` |
| `8005900c` | `TG_ProgrammableAreaData_12M_15` | 120 |  | `SpWrite`, `SpSendImmediate` | `CCD_InitSetting` |
| `80059084` | `TG_ProgrammableAreaData_12M_14` | 120 |  | `SpWrite`, `SpSendImmediate` | `CCD_InitSetting` |
| `800590fc` | `TG_ProgrammableAreaData_12M_13` | 120 |  | `SpWrite`, `SpSendImmediate` | `CCD_InitSetting` |
| `80059174` | `TG_ProgrammableAreaData_12M_12` | 120 |  | `SpWrite`, `SpSendImmediate` | `CCD_InitSetting` |
| `800591ec` | `TG_ProgrammableAreaData_12M_11` | 120 |  | `SpWrite`, `SpSendImmediate` | `CCD_InitSetting` |
| `80059264` | `TG_ProgrammableAreaData_12M_10` | 120 |  | `SpWrite`, `SpSendImmediate` | `CCD_InitSetting` |
| `800592dc` | `TG_ProgrammableAreaData_12M_9` | 120 |  | `SpWrite`, `SpSendImmediate` | `CCD_InitSetting` |
| `80059354` | `TG_ProgrammableAreaData_12M_8` | 120 |  | `SpWrite`, `SpSendImmediate` | `CCD_InitSetting` |
| `800593cc` | `TG_ProgrammableAreaData_12M_7` | 120 |  | `SpWrite`, `SpSendImmediate` | `CCD_InitSetting` |
| `80059444` | `TG_ProgrammableAreaData_12M_6` | 120 |  | `SpWrite`, `SpSendImmediate` | `CCD_InitSetting` |
| `800594bc` | `TG_ProgrammableAreaData_12M_5` | 120 |  | `SpWrite`, `SpSendImmediate` | `CCD_InitSetting` |
| `80059534` | `TG_ProgrammableAreaData_12M_4` | 120 |  | `SpWrite`, `SpSendImmediate` | `CCD_InitSetting` |
| `800595ac` | `TG_ProgrammableAreaData_12M_3` | 120 |  | `SpWrite`, `SpSendImmediate` | `CCD_InitSetting` |
| `80059624` | `TG_ProgrammableAreaData_12M_2` | 120 |  | `SpWrite`, `SpSendImmediate` | `CCD_InitSetting` |
| `8005969c` | `TG_ProgrammableAreaData_12M_1` | 120 |  | `SpWrite`, `SpSendImmediate` | `CCD_InitSetting` |
| `80059714` | `CCD_AFESetting` | 124 |  | `SpWrite`, `SpSendImmediate` | `CCD_InitSetting` |
| `80059790` | `CCD_InitSetting_10` | 88 |  | `SpWrite`, `SpSendImmediate` | `CCD_InitSetting` |
| `800597e8` | `CCD_InitSetting_9` | 116 |  | `SpWrite`, `SpSendImmediate` | `CCD_InitSetting` |
| `8005985c` | `CCD_InitSetting_8` | 88 |  | `SpWrite`, `SpSendImmediate` | `CCD_InitSetting` |
| `800598b4` | `CCD_InitSetting_7` | 80 |  | `SpWrite`, `SpSendImmediate` | `CCD_InitSetting` |
| `80059904` | `CCD_InitSetting_6` | 88 |  | `SpWrite`, `SpSendImmediate` | `CCD_InitSetting` |
| `8005995c` | `CCD_InitSetting_5` | 88 |  | `SpWrite`, `SpSendImmediate` | `CCD_InitSetting` |
| `800599b4` | `CCD_InitSetting_4` | 80 |  | `SpWrite`, `SpSendImmediate` | `CCD_InitSetting` |
| `80059a04` | `CCD_InitSetting_3` | 160 |  | `SpWrite`, `SpSendImmediate` | `CCD_InitSetting` |
| `80059aa4` | `CCD_InitSetting_2` | 80 |  | `SpWrite`, `SpSendImmediate` | `CCD_InitSetting` |
| `80059af4` | `CCD_InitSetting_1` | 116 |  | `SpWrite`, `SpSendImmediate` | `CCD_InitSetting` |
| `80059b68` | `CCD_InitSetting` | 300 |  | `CCD_InitSetting_1`, `OsThreadSleepMS`, `CCD_InitSetting_2`, `CCD_InitSetting_3`, `CCD_InitSetting_4` +22 | `SdiPreInit`, `CCD_WakeUpMode`, `HCE_ChangeHCEMode4Bootup` |
| `80059c94` | `CCD_WakeUpMode` | 72 | Dati: `bCCD_On` | `OsThreadSleepMS`, `CCD_PowerOn`, `CCD_InitSetting` | `HCE_TestConstructor`, `CaptureConstructor`, `AviCaptureConstructor` |
| `80059cdc` | `TG_Mode_Setting` | 392 |  | `SpSendImmediate`, `SpWrite`, `I43_SetGPIOEx` | `SdiConfigVideo` |
| `80059e64` | `ZoomOpen` | 20 | Breve; unica chiamata a `Af_Control_Main`. Dati: `AF_bOpenFinish` | `Af_Control_Main` | `CheckZoomLensOpen`, `HCE_ChangeHCEMode4Bootup` |
| `80059e78` | `ZoomClose` | 104 | Dati: `gModeStatus`, `gZoomStatus`, `sSensorConfig` +1 | `Af_Control_Main`, `SetSize` | `FuncAf_Drv_MoveZoomStep_STS`, `HCE_PCConstructor`, `FR_FUN_TimerHandler`, `avi_play`, `FromWhereToPB` +8 |
| `80059ee0` | `CheckZoomLensOpen` | 148 | Dati: `gSYSTEM`, `AF_bOpenFinish`, `sSysSet` | `OsThreadSleepMS`, `ZoomOpen`, `Af_Control_Main`, `AeMotorInit` | `HCE_TestConstructor`, `CaptureConstructor`, `AviCaptureConstructor` |
| `80059f74` | `coach_ver_dzoom_ldc_fix` | 60 |  | `I43_GetCOACHVersion` | — |
| `80059fb0` | `PreviewAviDZoomOut` | 8 | Vuota: non fa nulla | — | — |
| `80059fb8` | `ZoomIF_ControlMessageTimer` | 8 | Vuota: non fa nulla | — | — |
| `80059fc0` | `ZoomIF_SendHceMessage` | 36 | Dati: `S_info` | `I43_SendHCEMessage` | `PreviewDZoomOut`, `PreviewDZoomIn`, `DspDrv_Zoran_VdMsg_Send` |
| `80059fe4` | `CheckDZoomLongKeyBtn` | 192 |  | `OsThreadSleepMS`, `IsTeleButtonPressed`, `IsWideButtonPressed` | `PreviewDZoomOut`, `PreviewDZoomIn` |
| `8005a0a4` | `PreviewDZoomOut` | 252 | Dati: `sSensorConfig` | `GetCurrentModeStatus`, `I43_SetParam`, `SetIsDZoomProcessing`, `ZoomIF_SendHceMessage`, `SensorDZoomStep` +6 | `PreviewZoomOut` |
| `8005a1a0` | `PreviewZoomOut` | 140 | Dati: `gZoomStatus`, `sSensorConfig` | `CaptureVideoClip_ZoomMute`, `Af_Control_Main`, `PreviewDZoomOut`, `UI_Display_Zoom_Indicator`, `OsThreadSleepMS` | `WideButtonPressedForCaptureMode`, `WideButtonPressedForVideoMode` |
| `8005a22c` | `PreviewDZoomIn` | 456 | Dati: `gModeStatus`, `sSysSet`, `sSensorConfig` | `FD_FRStatus`, `I43_SetParam`, `SetIsDZoomProcessing`, `ZoomIF_SendHceMessage`, `SensorDZoomStep` +6 | `PreviewZoomIn` |
| `8005a3f4` | `PreviewZoomIn` | 392 | Dati: `gZoomStatus`, `gModeStatus`, `sSysSet` +1 | `FD_FRStatus`, `CaptureVideoClip_ZoomMute`, `Af_Control_Main`, `UI_Display_Zoom_Indicator`, `OsThreadSleepMS` +1 | `TeleButtonPressedForCaptureMode`, `TeleButtonPressedForVideoMode` |

## Stabilizzatore ottico (OIS)

68 funzioni, da `8005af10` a `8005c760`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8005af10` | `OIS_ZReset_On` | 16 | Breve; unica chiamata a `I43_SetGPIOEx` | `I43_SetGPIOEx` | `OIS_Booting_PWMHandler` |
| `8005af20` | `OIS_ZReset_Off` | 16 | Breve; unica chiamata a `I43_SetGPIOEx` | `I43_SetGPIOEx` | — |
| `8005af30` | `OIS_VCC_On` | 16 | Breve; unica chiamata a `I43_SetGPIOEx` | `I43_SetGPIOEx` | `OIS_Booting_PWMHandler` |
| `8005af40` | `OIS_Vcc_Off` | 16 | Breve; unica chiamata a `I43_SetGPIOEx` | `I43_SetGPIOEx` | `OIS_Booting_PWMHandler` |
| `8005af50` | `OIS_PDMode_On` | 16 | Breve; unica chiamata a `I43_SetGPIOEx` | `I43_SetGPIOEx` | `OIS_Booting_PWMHandler` |
| `8005af60` | `OIS_GpioInit` | 192 |  | `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `I43_SetGPIOEx`, `OsThreadSleepMS` | — |
| `8005b020` | `OIS_GpioInit_Minimal` | 112 |  | `I43_SelectGPIOEx`, `I43_ConfigGPIOEx` | `OIS_Booting_PWMHandler` |
| `8005b090` | `OIS_PowerGpio_Off` | 104 |  | `I43_SetGPIOEx`, `OsThreadSleepMS` | `OIS_PowerOff`, `OIS_PCStart` |
| `8005b0f8` | `OIS_ZReset` | 72 |  | `I43_SetGPIOEx`, `OsThreadSleepMS` | `OIS_PowerGpio_On`, `OIS_DownloadFW`, `PM_OIS_Download`, `Adj_OIS`, `FirmwareUpgradeStandard` |
| `8005b140` | `OIS_PowerGpio_On` | 96 |  | `i2c_init`, `OsThreadSleepMS`, `I43_SetGPIOEx`, `OIS_ZReset` | — |
| `8005b1a0` | `OIS_Mode_Run` | 16 | Breve; unica chiamata a `I43_SetGPIOEx` | `I43_SetGPIOEx` | `Adj_OIS` |
| `8005b1b0` | `OIS_Mode_Download` | 16 | Breve; unica chiamata a `I43_SetGPIOEx` | `I43_SetGPIOEx` | `OIS_DownloadFW`, `PM_OIS_Download`, `Adj_OIS`, `FirmwareUpgradeStandard` |
| `8005b1c0` | `OIS_Run_Cmd` | 88 |  | `i2c_start`, `Write_I2C_Byte`, `i2c_stop` | `OIS_Centering`, `OIS_Stop_Centering`, `OIS_ReturntoCenter_1`, `OIS_ReturntoCenterWithoutDelay`, `OIS_ReturntoCenter_2` +17 |
| `8005b218` | `OIS_Run_Status` | 108 |  | `i2c_start`, `Write_I2C_Byte`, `Read_I2C_Byte`, `i2c_stop` | `OIS_Centering`, `OIS_Stop_Centering`, `OIS_ReturntoCenter_1`, `OIS_ReturntoCenter_2`, `OIS_ReturntoCenter_3` +17 |
| `8005b284` | `OIS_Read_Cmd` | 88 |  | `i2c_start`, `Write_I2C_Byte`, `i2c_stop` | `OIS_Centering`, `OIS_GetVersion`, `Sub_OIS_ReadStatus`, `PM_OIS_write_hallcenter`, `Adj_OIS` |
| `8005b2dc` | `OIS_Read_Status` | 172 | Dati: `sSysSet`, `HallValue` | `i2c_start`, `Write_I2C_Byte`, `Read_I2C_Byte`, `i2c_stop` | `OIS_Centering`, `OIS_GetVersion`, `Sub_OIS_ReadStatus`, `PM_OIS_write_hallcenter`, `Adj_OIS` |
| `8005b388` | `OIS_Write_Cmd` | 88 |  | `i2c_start`, `Write_I2C_Byte`, `i2c_stop` | `Adj_OIS` |
| `8005b3e0` | `OIS_Write_Data_2` | 136 |  | `i2c_start`, `Write_I2C_Byte`, `i2c_stop` | `OIS_PM_MarKWrite` |
| `8005b468` | `OIS_Write_Data_3` | 180 |  | `i2c_start`, `Write_I2C_Byte`, `i2c_stop` | — |
| `8005b51c` | `OIS_Write_Data_4` | 200 |  | `i2c_start`, `Write_I2C_Byte`, `i2c_stop` | — |
| `8005b5e4` | `OIS_Write_Data_6` | 284 | Testi: `nData[ %d ] : 0x%x` | `Printf_B`, `i2c_start`, `Write_I2C_Byte`, `i2c_stop` | — |
| `8005b700` | `OIS_Write_Data_8` | 264 |  | `i2c_start`, `Write_I2C_Byte`, `i2c_stop` | — |
| `8005b808` | `OIS_Write_Status` | 68 |  | `i2c_start`, `Write_I2C_Byte`, `Read_I2C_Byte`, `i2c_stop` | `Adj_OIS` |
| `8005b84c` | `OIS_Centering` | 464 | Testi: `OIS Centering`, `CENTERING NG`, `ERING NG` +6 | `memset`, `OSDClearScreen`, `OSDTextMsg`, `OsThreadSleepMS`, `OIS_Run_Cmd` +4 | — |
| `8005ba1c` | `OIS_GetOISStatus` | 12 | Restituisce `gOIS_Status` | — | `OIS_Stop_Centering`, `OIS_ReturntoCenter_1`, `OIS_ReturntoCenterWithoutDelay`, `OIS_GyroLimit`, `OIS_Shutter1Release` +4 |
| `8005ba28` | `OIS_SetOISStatus` | 12 | Imposta `gOIS_Status` | — | `OIS_Stop_Centering`, `OIS_ReturntoCenter_1`, `OIS_ReturntoCenterWithoutDelay`, `OIS_ReturntoCenter_2`, `OIS_ReturntoCenter_3` +9 |
| `8005ba34` | `OIS_Stop_Centering` | 88 |  | `OIS_GetOISStatus`, `OIS_Run_Cmd`, `OsThreadSleepMS`, `OIS_Run_Status`, `OIS_SetOISStatus` | `OIS_PowerOff`, `OIS_VoiceMemoStart`, `OIS_VoiceRecStart`, `OIS_PCStart`, `OIS_AutoZoomCloseInPBMode` +2 |
| `8005ba8c` | `OIS_ReturntoCenter_1` | 80 |  | `OIS_GetOISStatus`, `OIS_Run_Cmd`, `OsThreadSleepMS`, `OIS_Run_Status`, `OIS_SetOISStatus` | `OIS_Booting_1`, `OIS_Shutter1Release`, `OIS_VoiceMemoEnd`, `OIS_VoiceRecEnd`, `OIS_Restore_FromMultimedia` +5 |
| `8005badc` | `OIS_Booting_1` | 8 | Breve; unica chiamata a `OIS_ReturntoCenter_1` | `OIS_ReturntoCenter_1` | `OIS_Restore_FromMultimedia` |
| `8005bae4` | `OIS_ReturntoCenterWithoutDelay` | 76 | Dati: `bOIS_Voicememo` | `OIS_GetOISStatus`, `OIS_Run_Cmd`, `OIS_SetOISStatus` | — |
| `8005bb30` | `OIS_ReturntoCenter_2` | 168 | Testi: `Return to Center2 NG : 0x%x`. Dati: `sSysSet` | `OIS_Run_Cmd`, `OsThreadSleepMS`, `OIS_Run_Status`, `OIS_SetOISStatus`, `sprintf` +3 | `Adj_OIS` |
| `8005bbd8` | `OIS_ReturntoCenter_3` | 48 |  | `OIS_Run_Cmd`, `OsThreadSleepMS`, `OIS_Run_Status`, `OIS_SetOISStatus` | `OIS_Shutter2Press` |
| `8005bc08` | `OIS_GyroLimit` | 64 |  | `OIS_GetOISStatus`, `OIS_Run_Cmd`, `OIS_SetOISStatus` | — |
| `8005bc48` | `OIS_Enable` | 88 | Dati: `bOIS_Voicememo` | `AF_GetZoomLevel`, `OIS_Run_Cmd`, `OsThreadSleepMS`, `OIS_Run_Status`, `OIS_SetOISStatus` | `OIS_Shutter1PressStill`, `OIS_Restore_FromMultimedia`, `OIS_HPS_for_Seq`, `SetSelfTimer` |
| `8005bca0` | `OIS_Enable_Movie` | 60 |  | `AF_GetZoomLevel`, `OIS_Run_Cmd`, `OsThreadSleepMS`, `OIS_Run_Status`, `OIS_SetOISStatus` | `OIS_Shutter2Press`, `SecondaryButtonHandler`, `TeleButtonReleasedForVideoMode`, `WideButtonReleasedForVideoMode` |
| `8005bcdc` | `OIS_Movie_Zoom_Button` | 36 |  | `OIS_Run_Cmd`, `OsThreadSleepMS`, `OIS_Run_Status` | `TeleButtonPressedForVideoMode`, `WideButtonPressedForVideoMode` |
| `8005bd00` | `OIS_GetBatteryLevel` | 12 | Restituisce `sSysSet+0xa2` | — | `OIS_Shutter1Press_Preprocess` |
| `8005bd0c` | `OIS_Shutter1Press_Preprocess` | 272 | Testi: `OIS_HPS_for_Seq`. Dati: `gModeStatus` | `GetSysIsOISEnable`, `GetSysSelfTimer`, `OIS_GetBatteryLevel`, `ConfigGet`, `OsThreadCreateEx` | `Capture_Shutter1_APart` |
| `8005be1c` | `OIS_HPS` | 32 |  | `OIS_Run_Cmd`, `OIS_SetOISStatus` | — |
| `8005be3c` | `OIS_HPS_Status` | 8 | Vuota: non fa nulla | — | `Capture_Shutter1_APart` |
| `8005be44` | `OIS_Shutter1Press` | 8 | Vuota: non fa nulla | — | `Capture_Shutter1_APart` |
| `8005be4c` | `OIS_Shutter1Release` | 80 |  | `OIS_GetOISStatus`, `GetHceStatus`, `OIS_ReturntoCenter_1` | `Sh1ButtonReleasedForVoideoMode`, `Sh1ButtonReleasedForCaptureMode` |
| `8005be9c` | `OIS_Shutter1PressVideo` | 28 | Breve; unica chiamata a `GetHceStatus` | `GetHceStatus` | — |
| `8005beb8` | `OIS_Shutter2Press` | 156 | Dati: `gModeStatus` | `OIS_GetOISStatus`, `OsThreadSleepMS`, `OIS_ReturntoCenter_3`, `OIS_Run_Cmd`, `OIS_Enable_Movie` | `Sh2ButtonPressedForCaptureMode`, `CaptureVideoClip` |
| `8005bf54` | `OIS_CaptureEnd` | 60 |  | `ConfigGet`, `OIS_Run_Cmd`, `_tx_time_set` | `HceCaptureDramManipulation` |
| `8005bf90` | `OIS_CaptureEnd_RunStatus` | 56 |  | `ConfigGet`, `OIS_Run_Status`, `OIS_SetOISStatus` | `HceCaptureYUVManipulation` |
| `8005bfc8` | `OIS_VideoClip_End` | 48 |  | `OIS_Run_Cmd`, `OsThreadSleepMS`, `OIS_Run_Status`, `OIS_SetOISStatus` | `CaptureVideoClip` |
| `8005bff8` | `OIS_PowerOff` | 28 |  | `OIS_Stop_Centering`, `OIS_PowerGpio_Off` | — |
| `8005c014` | `OIS_VoiceMemoStart` | 16 | Breve; unica chiamata a `OIS_Stop_Centering`. Dati: `bOIS_Voicememo` | `OIS_Stop_Centering` | `VoiceMemo` |
| `8005c024` | `OIS_VoiceMemoEnd` | 56 | Dati: `bOIS_Voicememo` | `OIS_ReturntoCenter_1`, `OsThreadSleepMS` | `HCE_OnNewMode` |
| `8005c05c` | `OIS_VoiceRecStart` | 8 | Breve; unica chiamata a `OIS_Stop_Centering` | `OIS_Stop_Centering` | `HCE_VoiceRECConstructor` |
| `8005c064` | `OIS_VoiceRecEnd` | 8 | Breve; unica chiamata a `OIS_ReturntoCenter_1` | `OIS_ReturntoCenter_1` | `HCE_VoiceRECDestructor` |
| `8005c06c` | `OIS_PCStart` | 28 |  | `OIS_Stop_Centering`, `OIS_PowerGpio_Off` | `HCE_PCConstructor` |
| `8005c088` | `OIS_AutoZoomCloseInPBMode` | 8 | Breve; unica chiamata a `OIS_Stop_Centering` | `OIS_Stop_Centering` | `SystemTimer` |
| `8005c090` | `OIS_Init` | 60 |  | `OIS_SetOISStatus`, `DirectPwmTimerConfig`, `DirectPwmTimerAddEx` | `InitPreBootProc1`, `HCE_TestConstructor`, `CaptureConstructor`, `AviCaptureConstructor` |
| `8005c0cc` | `OIS_Booting_PWMHandler` | 536 | Dati: `state.1`, `sSysSet`, `boot_count.0` +1 | `DirectPwmTimerStop`, `_tx_time_get`, `_tx_time_set`, `OIS_GpioInit_Minimal`, `OIS_VCC_On` +7 | via puntatore: `OIS_Init` |
| `8005c2e4` | `IsOISEnbledShutterSpeed` | 180 | Dati: `gZoomStatus` | `AeGetParamInfo_AE_CAPT_PARAM_Tvalue` | `OIS_Shutter1PressStill`, `OIS_HPS_for_Seq` |
| `8005c398` | `OIS_Shutter1PressStill` | 164 | Dati: `gModeStatus`, `sSysSet`, `sCurrButtons` +1 | `GetSysSelfTimer`, `IsOISEnbledShutterSpeed`, `OIS_Enable` | — |
| `8005c43c` | `OIS_GetVersion` | 56 |  | `OIS_Run_Status`, `OIS_Read_Cmd`, `OsThreadSleepMS`, `OIS_Read_Status` | `LogFile_GetOISVersion`, `fwup_show_diaglogue`, `SystemInfoDisplay` |
| `8005c474` | `I2C_WriteToE2P` | 72 |  | `i2c_start`, `Write_I2C_Byte`, `i2c_stop` | `OIS_WriteToE2P` |
| `8005c4bc` | `OIS_WriteToE2P` | 100 |  | `I2C_WriteToE2P`, `OsThreadSleepMS` | `PM_OIS_Cent4Resol_E2PWrt`, `Sub_OIS_WriteDataFromLSItoE2P`, `PM_OIS_Centering`, `Adj_OIS` |
| `8005c520` | `OIS_WriteToLSI` | 172 |  | `i2c_start`, `Write_I2C_Byte`, `i2c_stop` | `Sub_OIS_WriteDataFromE2PtoLSI` |
| `8005c5cc` | `OIS_PM_MarKWrite` | 32 |  | `OIS_Write_Data_2`, `OIS_Run_Status` | `PM_OIS_WriteDataFromE2PtoLSI` |
| `8005c5ec` | `I2C_ReadFromE2P` | 96 |  | `i2c_start`, `Write_I2C_Byte`, `i2c_stop`, `Read_I2C_Byte` | `OIS_ReadFromE2P`, `OIS_ReadFromE2PForPm` |
| `8005c64c` | `OIS_ReadFromE2P` | 152 |  | `I2C_ReadFromE2P`, `OsThreadSleepMS` | `Sub_GetStoredStepValue`, `PM_OIS_CheckE2PAdjust`, `Sub_OIS_WriteDataFromE2PtoLSI`, `PM_OIS_Centering`, `Adj_OIS` |
| `8005c6e4` | `OIS_Restore_FromMultimedia` | 96 | Dati: `sSysSet` | `OIS_GetOISStatus`, `OIS_Booting_1`, `OIS_ReturntoCenter_1`, `OIS_Enable` | — |
| `8005c744` | `OIS_ReadFromE2PForPm` | 28 | Breve; unica chiamata a `I2C_ReadFromE2P` | `I2C_ReadFromE2P` | `PM_OIS_EEPROMRead` |
| `8005c760` | `OIS_HPS_for_Seq` | 120 | Dati: `gModeStatus` | `OIS_Run_Cmd`, `OsThreadSleepMS`, `OIS_Run_Status`, `IsOISEnbledShutterSpeed`, `OIS_Enable` +1 | via puntatore: `OIS_Shutter1Press_Preprocess` |

## Hce/System/Columbus/OIS/OIS.c

1 funzioni, da `8005c7d8` a `8005c7d8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8005c7d8` | `OIS_Download` | 664 | Testi: `i:\C_IELOIS.HEX`, `NO Columbus_OIS FW !!!` | `GetBatLevel`, `ConfigGet`, `DirectPoolAllocEx`, `DirectFsFileOpen`, `DirectFsFileRead` +14 | `OIS_DownloadFW`, `PM_OIS_Download`, `FirmwareUpgradeStandard` |

## Tra Hce/System/Columbus/OIS/OIS.c e Hce/System/Columbus/UserArea/UserAreaInterface.c

5 funzioni, da `8005ca70` a `8005cca4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8005ca70` | `OIS_DownloadFW` | 80 |  | `I43_MountStorageMedia`, `OIS_Mode_Download`, `OsThreadSleepMS`, `OIS_ZReset`, `OIS_Download` +1 | `Init_HmCreate` |
| `8005cac0` | `NAND_MarkBadBlock` | 168 |  | `DirectMediaAccess` | `NAND_CheckBlockOk`, `NAND_EraseBlock`, `SubNandRead_Block`, `SubNandWrite_Block`, `NAND_IF_ReadPage` +1 |
| `8005cb68` | `NAND_CheckBlockOk` | 184 |  | `DirectMediaAccess`, `NAND_MarkBadBlock` | `SubNandRead_Block`, `SubNandWrite_Block`, `NAND_IF_WritePage` |
| `8005cc20` | `NAND_EraseBlock` | 132 |  | `DirectMediaAccess`, `NAND_MarkBadBlock` | `SubNandWrite_Block`, `NAND_IF_WritePage` |
| `8005cca4` | `SubNandRead_Block` | 276 |  | `NAND_CheckBlockOk`, `DirectMediaAccess`, `NAND_MarkBadBlock` | `NAND_ReadBlock`, `NAND_ReadBlock_Test` |
