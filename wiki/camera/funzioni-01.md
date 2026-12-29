# Camera logic: functions, part 1 of 3

[Home](../README.md) · [Camera logic](README.md) · [next](funzioni-02.md)

## Coach/OpenFW/10p/Custom.c

1 function, `80000c68` to `80000c68`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80000c68` | `HceGetResourceLocation` | 148 | Texts: `Booting Zcam from external media is forbidden. P…` | `OsSysHaltEx`, `DmaCfgShadowRead` | `AppLoadSecondarySegments`, `AppMediaDriverInit`, `AppBootSectionInit`, `AppPreInit`, `DirectFastBootResourceWrite` +1 |

## Camera hardware: LCD, FPGA, pins

37 functions, `80003a0c` to `80004ec8`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80003a0c` | `ReadGpioButton` | 36 | Short; only call is to `GpioGroupGet` | `GpioGroupGet` | `Cmd_Wait`, `IsSh1ButtonPressed`, `IsSh2ButtonPressed`, `IsTVConnected`, `IsPowerButtonPressed` +1 |
| `80003a30` | `SetAEBIndex` | 16 | Data: `ubAebCaptureNum` | — | `CaptureImage1ofAEB`, `CaptureImageMultiple` |
| `80003a40` | `GetAEBIndex` | 12 | Returns `ubAebCaptureNum` | — | `AeGetSystemAEBIndex`, `AwbAebNotFirstShot` |
| `80003a4c` | `IsLoadedDefect` | 12 | Returns `gbLoadDefect` | — | `AeIsLoadedDefect` |
| `80003a58` | `HCE_SetDisplayMode` | 240 | Data: `gModeStatus`, `gDispayMode`, `IsDisplayFreeze` | `I43_ShowHLRect`, `I43_SetDisplayMode` | `HceSysHaltHandler`, `ChangeSizeAtDriveMode`, `InitSensorWindow4VideoClip`, `HceMain`, `SetSensorMode` +64 |
| `80003b48` | `GetConfigValue` | 28 | Short; only call is to `ConfigGet` | `ConfigGet` | — |
| `80003b64` | `HcePreBootProc` | 228 | Texts: `preboot`. Data: `S_info` | `Printf_FB`, `I43_SendHCEMessage`, `InitPreBootProc1`, `InitPreBootProc2`, `S_SetFastBootEvent` | via pointer: `AppStartHcePreBootProc` |
| `80003c48` | `EEPROM_Read` | 8 | Empty: does nothing | — | — |
| `80003c50` | `HceAuoLcdSetPins` | 152 |  | `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `I43_SetGPIOEx` | `HceAuoLcdInit_AUO`, `HceAuoLcdInit_SMD`, `HceAuoLcdStandby`, `SystemTimer` |
| `80003ce8` | `AuoDlcdSendData` | 308 |  | `I43_SetGPIOEx` | `HceAuoLcdInit_AUO`, `HceAuoLcdInit_SMD`, `DlcdSendData`, `HceAuoLcdStandby`, `HceAuoLcdOff` +1 |
| `80003e1c` | `HceAuoLcdInit_AUO` | 576 |  | `HceAuoLcdSetPins`, `OsThreadSleepMS`, `AuoDlcdSendData` | `HceAuoLcdInit` |
| `8000405c` | `HceAuoLcdInit_SMD` | 540 |  | `HceAuoLcdSetPins`, `OsThreadSleepMS`, `AuoDlcdSendData` | `HceAuoLcdInit` |
| `80004278` | `HceAuoLcdInit` | 92 | Data: `LCD_SEL_ID` | `HceAuoLcdInit_AUO`, `HceAuoLcdInit_SMD` | `S_InitializeLCD`, `Display_LCDOn` |
| `800042d4` | `DlcdSendData` | 168 |  | `AuoDlcdSendData`, `OsThreadSleepMS` | `LcdBrightness`, `SystemTimer` |
| `8000437c` | `LcdBrightness` | 280 | Data: `sCurrButtons`, `sLcdAutoSet`, `gModeStatus` +2 | `GetCurrentModeStatus`, `DlcdSendData`, `LCD_Backlight_Duty_Set`, `AeGetOutInfoAE_OUTINFO_CURLV`, `LCD_AutoControl_PreviewMode` | `Display_LCDBacklightOn`, `HceMain`, `HandleButtonMessage`, `SetLCDBrightness` |
| `80004494` | `LCD_InitializeGPIO` | 176 |  | `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `I43_SetGPIOEx` | `S_InitializeGPIO` |
| `80004544` | `LCD_SetBacklightOn` | 16 | Short; only call is to `I43_SetGPIOEx` | `I43_SetGPIOEx` | — |
| `80004554` | `LCD_SetResetHigh` | 8 | Empty: does nothing | — | — |
| `8000455c` | `LCD_SetResetLow` | 8 | Empty: does nothing | — | — |
| `80004564` | `LCD_PowerOn` | 16 | Short; only call is to `I43_SetGPIOEx` | `I43_SetGPIOEx` | `S_InitializeLCD` |
| `80004574` | `LCDIsr` | 8 | Empty: does nothing | — | via pointer: `LCD_Backlight_Duty_Set` |
| `8000457c` | `LCD_Backlight_Duty_Set` | 456 | Texts: `LCD Semahpore`, `Config_fail`, `LCD_Set_TON_Err [1]`. Data: `LCD_sem_created`, `LCD_sem`, `sLcd_TON` +1 | `DirectMotorConfig`, `fwrite`, `DirectMotorSet`, `_tx_semaphore_create`, `DirectMotorGo` +2 | `LcdBrightness`, `LCD_AutoControl_PreviewMode`, `LCD_AutoControl_PreviewMode_SMD`, `SystemTimer` |
| `80004744` | `LCD_AutoControl_PreviewMode` | 224 | Data: `sLcdAutoSet`, `prevLcdAutoStep`, `LCD_SEL_ID` +1 | `LCD_Backlight_Duty_Set`, `LCD_AutoControl_PreviewMode_SMD` | `LcdBrightness`, `CaptureConstructor`, `SystemTimer` |
| `80004824` | `Display_LCDBacklightOn` | 48 | Data: `bOnLCD` | `ConfigGet`, `LcdBrightness` | `S_ControlLcdon`, `HCE_PCConstructor`, `FirmwareUpgradeStandard`, `Init_HmCreate`, `S_UpgradeFW` +3 |
| `80004854` | `LED_InitializeGPIO` | 80 |  | `I43_SelectGPIOEx`, `I43_ConfigGPIOEx` | — |
| `800048a4` | `TSP_I2C_GPIO_Init` | 208 |  | `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `I43_SetGPIOEx`, `OsThreadSleepMS`, `HceDirectModPuPdPinRegister` | `InitPreBootProc1`, `TSP_ControlThread` |
| `80004974` | `FpgaSetRESET` | 16 | Short; only call is to `I43_SetGPIOEx` | `I43_SetGPIOEx` | `FpgaGpioInit`, `FpgaSetPower`, `FpgaBmpWrite` |
| `80004984` | `FpgaSetCS` | 48 |  | `I43_SetGPIOEx`, `I43_ConfigGPIOEx` | `FpgaGpioInit`, `FpgaSetPower`, `FpgaWriteCmdData`, `FpgaSetIconview`, `FpgaCheckVersion` +11 |
| `800049b4` | `FpgaSetDCLK` | 16 | Short; only call is to `I43_SetGPIOEx` | `I43_SetGPIOEx` | `FpgaGpioInit`, `FpgaSetPower`, `FpgaSendByte`, `FpgaSendAddress`, `FpgaReadnByte` |
| `800049c4` | `FpgaGpioInit` | 240 |  | `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `I43_SetGPIOEx`, `FpgaSetRESET`, `FpgaSetCS` +1 | `S_InitializeGPIO` |
| `80004ab4` | `FrontLCDSetDCLK` | 16 | Short; only call is to `GpioGroupSet` | `GpioGroupSet` | `FrontLCDGpioInit`, `FrontLCDPower`, `FrontLCDSendByte` |
| `80004ac4` | `FrontLCDSetCS` | 16 | Short; only call is to `GpioGroupSet` | `GpioGroupSet` | `FrontLCDGpioInit`, `FrontLCDPower`, `FrontLCDSetData` |
| `80004ad4` | `FrontLCDGpioInit` | 240 |  | `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `I43_SetGPIOEx`, `FrontLCDSetCS`, `FrontLCDSetDCLK` | `S_InitializeGPIO` |
| `80004bc4` | `dp_dummy_gpio_init` | 112 |  | `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `I43_SetGPIOEx` | `S_InitializeGPIO` |
| `80004c38` | `SensorSetEvent` | 208 | Texts: `SensorSetEvent ERROR`, `SensorSetEvent cleared event`. Data: `txSensorEvent`, `_libc_data` | `_tx_event_flags_set`, `fwrite` | `SdiPreInit`, `SdiModeStill`, `SdiModeVideo`, `IsrVbs`, `IsrPathGo` +13 |
| `80004d74` | `SensorSetCclkout` | 340 |  | `_tx_thread_interrupt_control`, `CguClkGetEnabled`, `GpioGroupSelect`, `CguClkConfig`, `CguClkSetEnabled` | `AppEnableIsspuBlock`, `DirectSensorSetCclkout` |
| `80004ec8` | `SdiPreInit` | 364 | Data: `txSensorEvent` | `SpInit`, `SpOpen`, `S_GetFastBootEvent`, `CCD_InitSetting`, `SensorSetEvent` | via pointer: `SensorRegisterSony677_5140GG` |

## Configuration, flash and I2C

16 functions, `8005a57c` to `8005adb4`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8005a57c` | `ConfigReset` | 216 | Data: `gwE2PRomMap`, `records`, `gbConfigReset` +1 | — | `ConfigInit`, `ConfigLoadAll`, `TM_MainFCTUpgradeFirmware`, `FirmwareUpgrade`, `FirmwareUpgradeStandard` +1 |
| `8005a654` | `ConfigInit` | 8 | Short; only call is to `ConfigReset` | `ConfigReset` | — |
| `8005a65c` | `Config_WaitingResetDone` | 140 | Data: `gbConfigReset` | `OsThreadSleepMS` | — |
| `8005a6e8` | `ConfigRuntimeChange` | 80 | Data: `records` | — | `ConfigSet`, `InitPreBootProc2`, `SlideShow_Finish`, `TM_MainFCTCaptureVideoClip`, `HCE_TestConstructor` +10 |
| `8005a738` | `ConfigSet` | 256 | Data: `sSysSet`, `gSYSTEM`, `records` +1 | `ConfigRuntimeChange`, `LogFile_Type_Config` | `S_CheckMode`, `InitPreBootProc1`, `AeHWSetConfig`, `Zoom_Backlash_STS`, `InitPreBootProc2` +124 |
| `8005a838` | `SetFlashIOErrorStatus` | 40 | Data: `gCurrentError` | — | `HCE_FlashIOError` |
| `8005a860` | `GetFlashIOErrorStatus` | 20 | Data: `gCurrentError` | — | `ConfigSaveAll` |
| `8005a874` | `ConfigSaveAll` | 40 |  | `GetFlashIOErrorStatus`, `NAND_WriteBlock` | `Cmd_PowerOFF`, `Cmd_UserArea_Save`, `SaveOneCardStep`, `PM_ConfigSaveAll`, `TM_MainFCTUpgradeFirmware` +5 |
| `8005a89c` | `ConfigLoadAll` | 456 | Data: `gwE2PRomMap`, `records` | `NAND_ReadBlock`, `ConfigReset` | `InitPreBootProc1`, `Cmd_UserArea_Load` |
| `8005aa64` | `nops` | 36 |  | — | `i2c_start`, `i2c_stop`, `i2c_clock`, `Write_I2C_Byte`, `Read_I2C_Byte` |
| `8005aa88` | `i2c_init` | 112 |  | `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `I43_SetGPIOEx` | `i2c_start`, `OIS_PowerGpio_On` |
| `8005aaf8` | `i2c_start` | 72 |  | `i2c_init`, `nops`, `I43_SetGPIOEx` | `OIS_Run_Cmd`, `OIS_Run_Status`, `OIS_Read_Cmd`, `OIS_Read_Status`, `OIS_Write_Cmd` +10 |
| `8005ab40` | `i2c_stop` | 128 |  | `I43_ConfigGPIOEx`, `I43_SetGPIOEx`, `nops` | `OIS_Run_Cmd`, `OIS_Run_Status`, `OIS_Read_Cmd`, `OIS_Read_Status`, `OIS_Write_Cmd` +10 |
| `8005abc0` | `i2c_clock` | 56 |  | `I43_SetGPIOEx`, `nops` | `Read_I2C_Byte` |
| `8005abf8` | `Write_I2C_Byte` | 444 | Data: `ucNack` | `I43_ConfigGPIOEx`, `I43_SetGPIOEx`, `nops`, `GpioGroupGet` | `OIS_Run_Cmd`, `OIS_Run_Status`, `OIS_Read_Cmd`, `OIS_Read_Status`, `OIS_Write_Cmd` +10 |
| `8005adb4` | `Read_I2C_Byte` | 348 |  | `I43_SetGPIOEx`, `I43_ConfigGPIOEx`, `nops`, `GpioGroupGet`, `i2c_clock` | `OIS_Run_Status`, `OIS_Read_Status`, `OIS_Write_Status`, `I2C_ReadFromE2P` |

## Platform hooks (Hce)

142 functions, `80084b20` to `80700c44`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80084b20` | `HceRegisterTvs` | 32 |  | `DisplayRegisterPal`, `DisplayRegisterNtsc` | in a table: `sSectionInit` |
| `80084b40` | `HceRegisterLcd` | 44 | Texts: `LCD = UNIPAC_UPS051B 2.5in Interlaced` | `DisplayRegisterUnipacUps051b25i`, `Printf_B`, `HceSetLcdType` | `AppInitRegisterLcd`, `AppInitRegisterLCD2` |
| `80084b6c` | `HceGetHostQueueSize` | 8 | Always returns 500 | — | `HostDumpQueue`, `HostInit` |
| `80084b74` | `HceIsHostMessageDebugEnabled` | 8 | Always returns 0 | — | `HostPostMessage` |
| `80084b7c` | `HceGetDcfMaxDirsNumber` | 8 | Always returns 900 | — | `AppInitDcf` |
| `80084b84` | `HceGetDcfMaxFilesNumber` | 8 | Always returns 30000 | — | `AppInitDcf` |
| `80084b8c` | `HceGetDcfMaxObjectsNumber` | 8 | Always returns 10000 | — | `PtpDbGetDbSize`, `PtpDbSetDbSize` |
| `80084b94` | `HceGetHceHostStackSize` | 8 | Always returns 8000 | — | `HostInit` |
| `80084b9c` | `HceGetCopThreadsNumber` | 124 |  | `READ_HW_VER_C10` | `main`, `AppInitCop` |
| `80084c18` | `HceGetCopAdcSupport` | 8 | Always returns 0 | — | `CopPrimaryBoot` |
| `80084c20` | `HceViewDramManipulation` | 48 | Data: `previewraw` | `AeDramManipulationView` | `StillPreviewMain` |
| `80084c50` | `HceViewYUVManipulation` | 644 | Texts: `AD_OBJTracking_InIt`. Data: `S_info`, `gSYSTEM`, `gMotionDetectionActivated` +3 | `S_ControlLcdon`, `Af_Control_Main`, `Af_Get_OutInfo`, `I43_SendHCEMessage`, `GetSysAutoFocus` +17 | `StillPreviewLDCMain` |
| `80084ed4` | `HceEnableRgb2YuvPass` | 60 | Data: `StillNRisOn`, `bMovieRecording`, `bAeFreeze` | — | `StillPreviewMain` |
| `80084f10` | `HceEnableTVPreviewRgb2YuvPass` | 356 | Data: `byAe.0`, `S_info`, `sCurrButtons` +1 | `ConfigGet` | `StillPreviewMain` |
| `80085074` | `HceIsBufferLocked` | 8 | Always returns 0 | — | `StillPreviewLDCMain`, `StillPreviewMain`, `StillStreamMain`, `StillEncoderMain` |
| `8008507c` | `HceImageBufferManipulation` | 8 | Always returns 0 | — | `StillPreviewMain` |
| `80085084` | `HcePrePreview` | 8 | Always returns 0 | — | `StillPreviewMain` |
| `8008508c` | `HceGetLcdType` | 12 | Returns `guiHceCurrentDisplay` | — | `InitPreBootProc2`, `MonitorPowerKillall`, `MonitorDlcd`, `MonitorNtsc`, `MonitorPal` +4 |
| `80085098` | `HceSetLcdType` | 16 | Data: `guiHceCurrentDisplay` | — | `HceRegisterLcd` |
| `800850a8` | `HceSensorInit` | 40 |  | `READ_HW_VER_C10`, `I43_ConfigAEParams` | — |
| `800850d0` | `HceGetSensorTables` | 136 | Data: `byTg.3`, `byAgcCfg.0`, `byTgCfg.1` +1 | `HceSensorSupportsFastBoot` | `AppSensorLoadTables` |
| `80085158` | `FD_GetMode` | 12 | Returns `gFDStatus` | — | `AeIsFDBlinkDetection`, `LoadSystemSet` |
| `80085164` | `BatteryStartLvlChk` | 396 | Data: `gModeStatus`, `sSysSet`, `S_info` | `BatteryGetLevel`, `AF_GetZoomOpenClose_Run_Flag`, `BatteryConfigGet`, `SetIsPowerOff`, `ButtonHandlerEnable` +2 | `playback_construct`, `viewfinder_construct` |
| `800852f0` | `S_ConfigFD` | 12 | Sets `gFD_FRStatus` | — | `InitPreBootProc2` |
| `800852fc` | `S_GetFD` | 12 | Returns `gFD_FRStatus` | — | `InitPreBootProc2` |
| `80085308` | `S_ControlLcdon` | 240 | Data: `VD_count`, `gDispayMode`, `bOnLCD` | `AF_GetZoomOpenClose_Run_Flag`, `AeGetOutInfoAE_OUTINFO_LCDONWAIT`, `Display_LCDBacklightOn`, `S_SetFastBootEvent`, `OsThreadSleepMS` +1 | `HceViewYUVManipulation` |
| `800853f8` | `InitPreBootProc2` | 5460 | Texts: `Init_Osd`. Data: `gSYSTEM`, `gDispayMode`, `sUserImage` +9 | `GpioGroupGet`, `I43_SetParam`, `I43_SetDisplayMode`, `HceGetLcdType`, `I43_SetVideoFormat` +22 | `HcePreBootProc` |
| `8008694c` | `Init_Osd` | 144 | Texts: `[HCE] Init_Osd() start`, `[HCE] Init_Osd() End`. Data: `gOsdInitThread`, `gOsdLoaded` | `TimingMark`, `S_GetFastBootEvent`, `OSDInit`, `S_SetFastBootEvent`, `OSDSetInitialAttributes` +1 | via pointer: `InitPreBootProc2` |
| `800869dc` | `GetSysChargingStrobo` | 12 | Returns `sSysSet+0x4` | — | `AeIsSomethingMoving`, `TM_CaptureImage`, `BatteryCheckLevel`, `Capture_FlashCharge`, `Shutter1_Process` +3 |
| `800869e8` | `HceMain` | 4032 | Main loop: receives messages and dispatches them. Texts: `CheckBootupCapture`. Data: `gModeStatus`, `monitor_thread_flag`, `S_info` +9 | `I43_WaitBootComplete`, `fw_debug_add`, `Init_LoadResource`, `OSDInit`, `InitializeHMQs` +105 | via pointer: `HceProc` |
| `806ff66c` | `HceGetVersion` = `__ef_frame_end` | 100 | Texts: `Aug 24 2010`, `%s, %s`, `15:36:26` | `sprintf` | `AppGetCoachVersion` |
| `806ff6d0` | `HcePrintSensorType` | 12 | Short; only call is to `Printf_B`. Texts: `SENSOR - SONY677_5140GG` | `Printf_B` | — |
| `806ff6dc` | `HceRegisterSupportedCodecs` | 84 |  | `READ_HW_VER_C10`, `ApsAvCodecRegisterAudio72`, `ApsAvCodecRegisterVideo72`, `ApsAvCodecRegisterVideo82`, `ApsAvCodecRegisterAacEnc82` +1 | `ApsAvRegister` |
| `806ff730` | `HceIsMpegSupported` | 8 | Always returns 1 | — | `AppDcfGetFileType`, `ApsDcfGetAvInfo` |
| `806ff738` | `HceSetAudioCode` | 8 | Always returns 1 | — | `MonitorTapeRecorder` |
| `806ff88c` | `AgentPtpAddDescIfEnabled` | 8 | Short; only call is to `AgentPtpAddDesc` | `AgentPtpAddDesc` | `AgentConfigDescAddInterface` |
| `806ff894` | `AgentPtpInitIfEnabled` | 8 | Short; only call is to `AgentPtpInit` | `AgentPtpInit` | `AgentOnSetUsbMode` |
| `806ff89c` | `HceUsbWdmConfigEP2WRITE` | 8 | Always returns 0 | — | `AgentConfigDescAddInterface` |
| `806ff8a4` | `PtpCardDetectedIfEnabled` | 8 | Short; only call is to `PtpCardDetected` | `PtpCardDetected` | — |
| `806ff8ac` | `HceRegisterAvCodec` | 52 |  | `RegisterMpegLibs`, `ApsAvRegister`, `ApsAvRegisterDrmFileFuncs` | `AppInitAvCodec`, `HceMain`, `S_SetBootEvent`, `Init_HmCreate` |
| `806ff8e0` | `HceGetUtgBoardType` | 8 |  | — | `MonitorMoveIris`, `MonitorFocusHome` |
| `806ff8e8` | `HceGetScratchpadModeStackSize` | 8 | Always returns 496 | — | `PowerEnterSpMode` |
| `806ff8f0` | `HceGetScratchpadModeStackPointer` | 12 | Data: `__spd1_start` | — | `AppScratchpadMode`, `PowerEnterSpMode` |
| `806ff8fc` | `HceGetCppSupport` | 8 | Always returns 0 | — | `AppInit` |
| `806ff904` | `HceInitializeCppSupport` | 8 | Empty: does nothing | — | via pointer: `AppInit` |
| `806ff90c` | `HceRegisterSwJpegDecoder` | 8 | Empty: does nothing | — | in a table: `sSectionInit` |
| `806ff914` | `HceMonitorRegisterFunctions` | 8 | Empty: does nothing | — | `AppInitMisc` |
| `806ff91c` | `HceGetCardDetectSetting` | 8 | Always returns 1 | — | `AppMediaDetectCardStatus` |
| `806ff924` | `HceCecInit` | 8 | Short; only call is to `AppCecInitFuncs` | `AppCecInitFuncs` | in a table: `sSectionInit` |
| `806ff92c` | `HceIsAvfLibSupport` | 8 | Always returns 1 | — | via pointer: `AppSetLibLoaded` |
| `806ff934` | `HceIsAvLibSupport` | 8 | Always returns 1 | — | via pointer: `AppSetLibLoaded` |
| `806ff93c` | `RegisterAv` | 8 | Short; only call is to `AvLibRegister` | `AvLibRegister` | `RegisterMpegLibs` |
| `806ff944` | `RegisterAvf` | 8 | Short; only call is to `AvfLibRegister` | `AvfLibRegister` | `RegisterMpegLibs` |
| `806ff94c` | `AvzTablesInit` | 12 | Short; only call is to `AvzSetReadResourceCallback` | `AvzSetReadResourceCallback` | `RegisterMpegLibs` |
| `806ff958` | `DirectMovieRegister` | 8 | Short; only call is to `DirectMovieRegisterApi` | `DirectMovieRegisterApi` | `RegisterMpegLibs` |
| `806ff960` | `RegisterMpegLibs` | 44 |  | `RegisterAv`, `RegisterAvf`, `AvzTablesInit`, `DirectMovieRegister` | `HceRegisterAvCodec` |
| `806ff98c` | `HceCreateMakerNote` | 144 | Texts: `### HceCreateMakerNote`, `%s`, `### ulSize, ulOffset, ulParamNum, Array : 0x%x, …` | `Printf_B`, `Write_MakerNote` | `QvgaMakerNoteCreate`, `ApsExifCreateJpeg`, `ApsExifCreateTiff` |
| `806ffa1c` | `HceParseMakerNote` | 540 | Texts: `### HceParseMakerNote`, `%s`, `### pbyBuffer, ulSize, ulOffset, Array : 0x%x, 0…` | `Printf_B` | `ApsJpegLoad`, `ApsTiffLoad` |
| `806ffc38` | `HceCreateAPPn` | 8 | Always returns 0 | — | `ApsExifCreateJpeg` |
| `806ffc40` | `HceParseAPPn` | 8 | Always returns 1 | — | `ApsJpegLoadAppn` |
| `806ffc48` | `HcePreCaptureManipulation` | 20 | Data: `StillNRisOn` | — | `StillCaptureFrame` |
| `806ffc5c` | `HceCaptureDramManipulation` | 176 | Hook run at each shot on the data in memory: white balance, exposure, rendering. Texts: `---StillNRisOn TRUE---`, `[DramManipulation] Start`, `[DramManipulation] End`. Data: `gCaptureCount` | `TimingMark`, `OIS_CaptureEnd`, `IPC_VertLineComp`, `AwbDramManipulationCapture`, `ASRCaptureDramManipulation` +3 | `CaptureOnFileCreate` |
| `806ffd0c` | `HceCaptureFieldDramManipulation` | 8 | Empty: does nothing | — | `StillHandleQuickPreviewFirstField` |
| `806ffd14` | `HcePreIpuManipulation` | 8 | Empty: does nothing | — | `CaptureOnFileCreate` |
| `806ffd1c` | `HcePreDateImprintManipulation` | 8 | Always returns 1 | — | `PasteDateStamp`, `StillCaptureDrawDateStamp` |
| `806ffd24` | `HceScreennailManipulation` | 64 | Data: `color_score`, `color_id` | `dcm_extract_color` | `StillCreateThumbnails` |
| `806ffd64` | `HcePreDpcManipulation` | 8 | Empty: does nothing | — | `CaptureOnFileCreate` |
| `806ffd6c` | `HceCapturePreYUVManipulation` | 48 | Short; only call is to `TimingMark`. Texts: `---StillNRisOn FALSE---`. Data: `StillNRisOn` | `TimingMark` | `CaptureOnImageCompress` |
| `806ffd9c` | `HceCaptureYUVManipulation` | 872 | Texts: `[YUVManipulation] Start`, `[YUVManipulation] End`. Data: `gModeStatus`, `sSysSet` | `TimingMark`, `AeHceCaptureYUVManipulation`, `GetSysShootMode`, `AeGetOutInfoAE_OUTINFO_ADJMODE`, `IPC_IsAdjustMode` +25 | `CaptureOnImageCompress` |
| `80700104` | `HceQuickPreviewYUVManipulation` | 8 | Always returns 0 | — | `StillHandleQuickPreview` |
| `8070010c` | `HceCaptureJpgManipulation` | 8 | Always returns 0 | — | `StillCreateFile` |
| `80700114` | `HcePlaybackThumbnailManipulation` | 8 | Always returns 0 | — | — |
| `8070011c` | `OpenCalibration` | 40 |  | `AwbGatheringNonCapture`, `AeGatheringInOpenCalibration` | `StillCalibrationHandler` |
| `80700144` | `HceEnableVideoRgb2YuvPass` | 8 | Always returns 1 | — | `StillStreamMain` |
| `8070014c` | `HceContinueZLightProcessing` | 8 | Always returns 1 | — | via pointer: `EditImageDrc` |
| `80700154` | `HceBufferUnLock` | 8 | Short; only call is to `DirectBufferUnlock` | `DirectBufferUnlock` | — |
| `8070015c` | `HceExiffUpdateCB` | 8 | Always returns 1 | — | `ApsSnapshotImageCompress`, `StillCreateFile` |
| `80700164` | `HceExifUpdateBufferCB` | 8 | Always returns 1 | — | `ApsExifCreateJpeg` |
| `8070016c` | `HceEditImageExifUpdateCB` | 8 | Always returns 1 | — | `EditImageSave`, `ApsUpdateImageExif` |
| `80700174` | `HceSetJPGTimeCB` | 8 | Always returns 1 | — | `ApsExifCreateJpeg` |
| `8070017c` | `HceCaptureSequenceCB` | 396 | Data: `nShotCount.33`, `bFirstShot.32`, `sSysSet` | `GetSysAutoRotate`, `GetPicsLeft`, `SetPicsLeft`, `GetCaptureSequenceMode`, `I43_GetParam` +7 | `StillCaptureSequenceMain` |
| `80700308` | `HceCaptureSequenceExCB` | 8 | Always returns 1 | — | `StillCaptureSequenceAbort` |
| `80700310` | `HceDcfCreateFileCB` | 8 | Always returns 1 | — | `AppDcfCreateFile` |
| `80700318` | `HceEditImageSaveFileCB` | 8 | Always returns 1 | — | `EditImageSave`, `EditImageSaveThm` |
| `80700320` | `HceCreateWavMakerNote` | 8 | Always returns -1 | — | `ApsWavCommitFile` |
| `80700328` | `HceRetrieveWavMakerNote` | 8 | Empty: does nothing | — | `ApsWavPlay` |
| `80700330` | `HceModifyWavRiffDateTime` | 8 | Always returns 0 | — | `ApsWavPrepareRiffFile` |
| `80700338` | `HceGetWavEmdlChunk` | 8 | Always returns 0 | — | `ApsWavReadResourceWavExif` |
| `80700340` | `HceWavEmdlExtraPaddingSize` | 8 | Always returns 0 | — | — |
| `80700348` | `HceContinueUsingCustomQT` | 8 | Always returns 1 | — | `StillCaptureImageProcess` |
| `80700350` | `HceContinueUsingCustomQTEx` | 8 | Always returns 3 | — | — |
| `80700358` | `HcePrepareYuvBufferToStore` | 8 | Always returns 1 | — | `CaptureOnImageCompress` |
| `80700360` | `HceJpegAddCustomMarkers` | 8 | Always returns 0 | — | `ApsJpegCreateMarkers` |
| `80700368` | `HceJpegCustomMarkerFound` | 8 | Empty: does nothing | — | `AppGetImageFileAttributes` |
| `80700370` | `HcePreCalibManipulation` | 8 | Always returns 1 | — | `StillCalibrationMain` |
| `80700378` | `HcePipEffectCustomSwInit` | 8 | Always returns 0 | — | via pointer: `ApsPipHceCallback` |
| `80700380` | `HcePipEffectCustomSwDraw` | 8 | Always returns 0 | — | via pointer: `ApsPipHceCallback` |
| `80700388` | `HcePipEffectCustomHwInit` | 32 | Short; only call is to `Animation_Init` | `Animation_Init` | via pointer: `ApsPipHceCallback` |
| `807003a8` | `HcePipEffectCustomHwMix` | 8 | Always returns 0 | — | via pointer: `ApsPipHceCallback` |
| `807003b0` | `HcePipEffectCustomHwDraw` | 32 | Short; only call is to `Animation_Draw` | `Animation_Draw` | `ApsPipHceCallback` |
| `807003d0` | `HceCaptureNightMode` | 8 | Always returns 1 | — | `StillCaptureFrame` |
| `807003d8` | `HceAeStatProcessed` | 8 | Empty: does nothing | — | via pointer: `AePreviewProcess` |
| `807003e0` | `HceWindowAfReady` | 8 | Empty: does nothing | — | `AfWinPreviewProcess` |
| `807003e8` | `HceSubWindowAfReady` | 8 | Empty: does nothing | — | `AfStatPreviewProcess` |
| `807003f0` | `HceIndexChangeDimensions` | 8 | Always returns 0 | — | `IndexDrawObject` |
| `807003f8` | `HceVideoDramManipulation` | 8 | Always returns 0 | — | `StillStreamMain` |
| `80700400` | `HceVideoYUVManipulation` | 8 | Always returns 0 | — | `StillStreamMain` |
| `80700408` | `HceWavPlayback` | 8 | Always returns 0 | — | via pointer: `ApsWavPlay` |
| `80700410` | `HceCheckMPEGName` | 32 |  | — | — |
| `80700430` | `HceGsiuDirectIsr` | 8 | Always returns 0 | — | `IsrGsiuHwInt`, `IsrGsiuEnd` |
| `80700438` | `HceGsiuGenericTransmissionCB` | 8 | Always returns 0 | — | `GsiuGenericReadWrite` |
| `80700440` | `HceAviCustomRiffTagCreate` | 8 | Always returns 1 | — | `ApsAviOpenFileWrite` |
| `80700448` | `HceAviRiffTagUpdate` | 8 | Always returns 1 | — | — |
| `80700450` | `HceCaptureStoreDcfDelay` | 64 | Data: `gOsdLoaded` | `OsThreadSleepMS` | `StoreOnSave` |
| `80700490` | `HceWavRecSingleAudioBufferCB` | 8 | Always returns 1 | — | `ApsWavDoRecording` |
| `80700498` | `HceAviCustomRiffTagOpen` | 8 | Always returns 1 | — | `ApsAviOpenFileRead` |
| `807004a0` | `HceAviReadCustomThumbnail` | 8 | Always returns 0 | — | `AppGetImageAttributes`, `ApsAviLoad` |
| `807004a8` | `HceUsbGetDefaultAllowConnection` | 8 | Always returns 0 | — | `AgentOnInit` |
| `807004b0` | `HceQuickPreviewDramManipulation` | 8 | Empty: does nothing | — | `StillHandleQuickPreview` |
| `807004b8` | `HceAviCustomRiffCheck` | 8 | Always returns 1 | — | `ApsAviOpenFileRead` |
| `807004c0` | `HceMovieParserCallbackTest` | 80 | Texts: `riff tag problem`, `avix tag problem` | `Printf_B` | via pointer: `StillHandleQuickPreview` |
| `80700510` | `HceDcfNewObjectCB` | 8 | Empty: does nothing | — | `AppDcfCreateFile` |
| `80700518` | `HceCustomCaptureSwapBuffer` | 8 | Always returns 0 | — | — |
| `80700520` | `HceMovieFrameSnapshot` | 8 | Empty: does nothing | — | `Filter` |
| `80700528` | `HceDpsDateTimeManipulation` | 8 | Empty: does nothing | — | `DpsInitiateStartJob` |
| `80700530` | `HceEditImageCustomPreProcessing` | 8 | Always returns 1 | — | `EditImageSave`, `EditImageProcess` |
| `80700538` | `HceEditImageCustomPostProcessing` | 8 | Always returns 1 | — | `EditImageProcess` |
| `80700540` | `HceFdtaResultCb` | 132 |  | — | via pointer: `EditImageSave`, `EditImageProcess` |
| `807005c4` | `HceFdtaAbortCb` | 8 | Empty: does nothing | — | — |
| `807005cc` | `HceMediaMountCB` | 76 | Texts: `dir = %d , file = %d`, `fx_media_available_clusters = %d fx_media_bytes_…` | `Printf_B` | `ApsDcfMount`, `MediaMount` |
| `80700618` | `HceConfirmStillCaptureMode` | 8 | Always returns 1 | — | `StillCaptureMain` |
| `80700620` | `HceEnableVideoFilePlayback` | 588 | Texts: `vndr`, `ZORAN`, `HceEnableVideoFilePlayback: bIsZoranClip %d` +2 | `strncmp`, `Printf_B` | `IndexDrawObject`, `AppIsVideoFilePlaybackEnabled` |
| `8070086c` | `HceUsbSetupPacketHandler` | 8 | Always returns 0 | — | `CustomControlThread` |
| `80700874` | `HceUsbProtocolThread` | 8 | Empty: does nothing | — | `CustomUsbProtocolThread` |
| `807008c4` | `HceEnableStabilizerPass` | 8 | Always returns 0 | — | via pointer: `StillPreviewMain` |
| `807008cc` | `HceSetPlaybackStatistics` | 8 | Always returns 0 | — | `BrowseImageMain` |
| `807008d4` | `HceCitizenEvfSerialDirect` | 96 |  | `HceCitizenEvfInitSerialPins`, `HceDlcdSetPins`, `CitizenDlcdSendData` | — |
| `80700934` | `HceAuoA025BN02SerialDirect` | 96 |  | `HceAuoA025BN02SerialPins`, `HceDlcdSetPins`, `AuoDlcdSendData` | — |
| `80700994` | `InitDevicePropertiesMtpDevice` | 200 | Data: `DEVICE_PROPERTY_LIST`, `_ZN30_GLOBAL__N__ZNSt9type_infoD2Ev14adjust_pointerINS_13vtable_prefixEEEPKT_PKvl` | `initMtpDevPropDesc`, `setDefaultValueDevPropDescByPtr`, `setDevPropValuebyPtr` | `InitMtpDevice`, `InitPtpDevice` |
| `80700a5c` | `InitMtpDevice` | 332 |  | `I43_PtpInstallHandler`, `InitDevicePropertiesMtpDevice` | `HceMtpInit` |
| `80700ba8` | `DestroyDevicePropertiesMtpDevice` | 156 |  | `deInitMtpDevPropDesc` | `DestroyMtpDevice`, `DestroyPtpDevice` |
| `80700c44` | `DestroyMtpDevice` | 60 | Data: `pMtp_Device` | `DestroyDevicePropertiesMtpDevice` | `HceMtpExit` |

## Coach/OpenFW/10p/HceCallbacks.c

2 functions, `8070087c` to `80700894`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8070087c` | `HceUsbGetInterface` | 24 | Short; only call is to `OsSysHaltEx`. Texts: `HceUsbGetInterface: HCE USB mode is not implemen…` | `OsSysHaltEx` | `CustomGetInterface`, `CustomUsbAgent` |
| `80700894` | `HceDisplayFatalError` | 48 | Short; only call is to `OsSysHaltEx`. Texts: `Vopu unrecoverable, halting..` | `OsSysHaltEx` | via pointer: `AppSelectDisplayEx` |

## Interrupts and monitor

15 functions, `80707f98` to `80708a48`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80707f98` | `HceConfigExternalCodec` | 8 | Empty: does nothing | — | — |
| `80707fa0` | `HCEOnTimerIndex` | 116 | Data: `byLedToggle.0` | `HceIsCamonG`, `I43_SetGPIOEx` | — |
| `80708014` | `HceCaptureInterrupt` | 8 | Empty: does nothing | — | `MonitorMotorShutter` |
| `8070801c` | `HceIsTimerInterruptAvailable` | 16 | Data: `fnHceTimerIntHandler` | — | — |
| `8070802c` | `HceRegisterTimerInterrupt` | 12 | Sets `fnHceTimerIntHandler` | — | — |
| `80708038` | `HceUnRegisterTimerInterrupt` | 12 | Clears `fnHceTimerIntHandler` | — | — |
| `80708044` | `HceTimerInterrupt` | 8 | Empty: does nothing | — | via pointer: `AppCreateHCETimer` |
| `8070804c` | `HceUsbInit` | 8 | Empty: does nothing | — | `AppInitAgents` |
| `80708054` | `MonitorDummy` | 96 | Texts: `MonitorDummy`, `%d %d`, `First var is %d and the second %d` | `Printf_B`, `sscanf` | in a table: `sMonitorHceMain` |
| `807083d0` | `MonitorJpegRotateConfig` | 220 | Texts: `%s`, `Invalid setting`, `ClockWise 0` +3 | `sscanf`, `Printf_B`, `I43_ConfigCapture` | in a table: `sMonitorHceMain` |
| `807084ac` | `MonitorGdiDrawJpeg` | 288 | Texts: `A:\JPEG\`, `PEG\`, `Org szParam: "%s"` +3 | `memset`, `Printf_B`, `strlen`, `strcat`, `I43_DrawFile` | in a table: `sMonitorHceMain` |
| `807085cc` | `MonitorPframe` | 376 | Texts: `A:\Jpeg\`, `peg\`, `Pfrm02.jpg` +3 | `memset`, `strtok`, `sscanf`, `strlen`, `strcat` +2 | in a table: `sMonitorHceMain` |
| `80708744` | `MonitorPfWindow` | 152 | Texts: `%ld %ld %ld %ld`, `uiTop    = %4d`, `uiLeft   = %4d` +2 | `sscanf`, `Printf_B`, `I43_PipSetPhotoFrameGeometry` | in a table: `sMonitorHceMain` |
| `807087dc` | `MonitorOsdRegHwClut` | 620 | Texts: `Register OSD HW Color LUT!` | `Printf_B`, `I43_SetOSDCLUTEx` | in a table: `sMonitorHceMain` |
| `80708a48` | `MonitorOsdDrawText` | 236 | Texts: `uiSize = %d` | `strlen`, `Printf_B`, `I43_SetOSDDisplayAttr`, `I43_SetMemLocationPtr`, `I43_OSDDrawText` | in a table: `sMonitorHceMain` |

## Coach/OpenFW/10p/HceMain.c

4 functions, `807080b4` to `80708288`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807080b4` | `MonitorMediaID` | 136 | Texts: `Unique ID`, `FALSE`, `%s` | `AppMediaGetCurrentIdFunc`, `I43_GetMediaAttr`, `Printf_B`, `MemoryDump` | in a table: `sMonitorHceMain` |
| `8070813c` | `MonitorMediaType` | 232 | Texts: `%s`, `I43_MEDIA_TYPE_ERROR`, `I43_MEDIA_TYPE_MS_SERIAL` +4 | `AppMediaGetCurrentIdFunc`, `I43_GetMediaAttr`, `Printf_B` | in a table: `sMonitorHceMain` |
| `80708224` | `MonitorMediaWP` | 100 | Texts: `%s`, `FALSE`, `WP = %d` | `AppMediaGetCurrentIdFunc`, `I43_GetMediaAttr`, `Printf_B` | in a table: `sMonitorHceMain` |
| `80708288` | `MonitorMediaST` | 328 | Texts: `uiST = 0x%X`, `%s`, `I43_MEDIA_STATUS_ERROR` +8 | `AppMediaGetCurrentIdFunc`, `I43_GetMediaAttr`, `Printf_B` | in a table: `sMonitorHceMain` |

## Hce/System/Columbus/Button/ButtonCaptureProcess.c

1 function, `80726fe4` to `80726fe4`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80726fe4` | `StopVoiceRecording` | 160 | Texts: `StopVoiceRecording`. Data: `gRecordStatus`, `gExError` | `SetHceStatus`, `I43_SetTimer`, `_os_thread_sleep`, `AuidoComm_RecordStop`, `OSDDrawRecordingBar` +3 | `Sh2ButtonPressedForVoiceMode`, `Sh1ButtonPressedForVoiceMode` |
