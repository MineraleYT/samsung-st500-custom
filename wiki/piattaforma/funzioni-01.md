# Zoran platform services: functions, part 1 of 4

[Home](../README.md) · [Zoran platform services](README.md) · [next](funzioni-02.md)

## Zcam/Zprimary/Commands/AppGeneralPrimary.c

1 function, `8004aca4` to `8004aca4`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8004aca4` | `AppConvertClockValue` | 648 | Texts: `Failed assertion '%s' at line %d of '%s'.`, `time != (time_t)0xFFFFFFFF`. Data: `mon_lengths.0`, `year_lengths.1` | `RtcGetBaseYear`, `__assfail` | `AppSetClock`, `AppSetRtcWakeUpTime`, `AppSetRtcMaxClock` |

## Between Zcam/Zprimary/Commands/AppGeneralPrimary.c and Zcam/Zprimary/Commands/HceDirectPrimary.c

24 functions, `8004af2c` to `8004b7bc`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8004af2c` | `AppSetClock` | 64 |  | `AppConvertClockValue`, `RtcSetUserTime` | `I43_SetClock`, `OnSetClock` |
| `8004af6c` | `AppSetClockDelta` | 32 | Short; only call is to `RtcSetDelta` | `RtcSetDelta` | `I43_SetClockDelta` |
| `8004af8c` | `AppGetClock` | 264 |  | `RtcGetUserTime`, `gmtime`, `RtcGetBaseYear` | `I43_GetClock`, `ApsWavPrepareRiffFile`, `ApsAviOpenFileWrite`, `ApsExifCreateJpeg`, `ApsExifCreateTiff` +1 |
| `8004b094` | `AppGetClockDelta` | 52 |  | `RtcGetDelta` | `I43_GetClockDelta` |
| `8004b0c8` | `AppSetRtcWakeUpTime` | 68 |  | `AppConvertClockValue`, `RtcSetTimeOut` | — |
| `8004b10c` | `AppGetRtcWakeUpTime` | 336 |  | `RtcGetTimeOut`, `gmtime`, `RtcGetBaseYear` | — |
| `8004b25c` | `AppSetRtcWakeUpFlag` | 28 | Short; only call is to `RtcSetWakeUp` | `RtcSetWakeUp` | — |
| `8004b278` | `I43_SetClock` | 72 | Texts: `I43_SetClock` | `AppSetClock`, `Printf_B` | `Adj_SaveDefocus`, `PM_RTCCheckByManual`, `TM_ResetToFactory`, `HCE_CheckTime`, `HCE_SetupTestConstructor` +2 |
| `8004b2c0` | `I43_SetClockDelta` | 32 | Short; only call is to `AppSetClockDelta` | `AppSetClockDelta` | — |
| `8004b2e0` | `I43_GetClock` | 52 |  | `AppGetClock` | `LogFile_Type_Config`, `LogFile_Type_PowerOff`, `LogFile_Type_Booting`, `LogFile_Type_Mode`, `LogFile_Type_Record_Start` +19 |
| `8004b314` | `I43_GetClockDelta` | 32 | Short; only call is to `AppGetClockDelta` | `AppGetClockDelta` | — |
| `8004b334` | `I43_EnableISSPUBlock` | 32 | Short; only call is to `AppEnableIsspuBlock` | `AppEnableIsspuBlock` | — |
| `8004b354` | `DirectMotorConfig` | 32 | Short; only call is to `MotorConfig` | `MotorConfig` | `LCD_Backlight_Duty_Set`, `AeSetGpioMShutterOpen`, `AeSetGpioMShutterClose`, `ChargingStroboSet` |
| `8004b374` | `DirectMotorSet` | 100 |  | `MotorGetStatus`, `MotorSet` | `LCD_Backlight_Duty_Set`, `AeSetGpioMShutterOpen`, `AeSetGpioMShutterClose`, `ChargingStroboSet` |
| `8004b3d8` | `DirectMotorGo` | 176 |  | `MotorGetStatus`, `_tx_thread_interrupt_control`, `MotorGo`, `MotorNotifyHce` | `LCD_Backlight_Duty_Set`, `AeSetGpioMShutterOpen`, `AeSetGpioMShutterClose`, `ChargingStroboSet` |
| `8004b488` | `DirectMotorWait` | 28 | Short; only call is to `MotorWaitEvent` | `MotorWaitEvent` | `LCD_Backlight_Duty_Set`, `AeSetGpioMShutterOpen`, `AeSetGpioMShutterClose`, `ChargingStroboSet` |
| `8004b4a4` | `DirectMotorStop` | 28 | Short; only call is to `MotorStop` | `MotorStop` | `AeDirectMotorStop`, `CaptureImageContinuous`, `LCD_Backlight_Duty_Free`, `Flash_StopCharging` |
| `8004b4c0` | `DirectMotorGetAttributes` | 48 | Short; only call is to `MotorGetTransactionCounter` | `MotorGetTransactionCounter` | — |
| `8004b4f0` | `DirectGetMediaParam` | 120 |  | `AppGetMediaParamsNand`, `AppGetMediaParamsOneNand`, `AppGetMediaParamsLbaNand` | `NAND_ReadBlock`, `NAND_WriteBlock`, `NAND_ReadBlock_Test`, `NAND_IF_ReadPage`, `NAND_IF_WritePage` |
| `8004b568` | `DirectMediaAccess` | 252 | Calls through a pointer | `AppMediaDirectAccess` | `NAND_MarkBadBlock`, `NAND_CheckBlockOk`, `NAND_EraseBlock`, `SubNandRead_Block`, `SubNandWrite_Block` +2 |
| `8004b664` | `DirectCreateMediaHandle` | 72 |  | `AppCreateMediaHandleNand`, `AppCreateMediaHandleOneNand`, `AppCreateMediaHandleLbaNand` | `NAND_ReadBlock`, `NAND_WriteBlock`, `NAND_ReadBlock_Test`, `NAND_IF_ReadPage`, `NAND_IF_WritePage` |
| `8004b6ac` | `DirectDestroyMediaHandle` | 32 | Short; only call is to `AppDestroyMediaHandle` | `AppDestroyMediaHandle` | `NAND_ReadBlock`, `NAND_WriteBlock`, `NAND_ReadBlock_Test`, `NAND_IF_ReadPage`, `NAND_IF_WritePage` |
| `8004b6cc` | `DirectFastBootDisplayInit` | 240 |  | `AppGetDisplayId`, `DisplayOff`, `DisplayGetHandle`, `DisplayOn` | — |
| `8004b7bc` | `DirectFastBootLogoDrawEx` | 296 |  | `LayerGetHandle`, `DisplayGetCaps`, `LayerHold`, `LayerSetFrameBuffer`, `LayerShow` +2 | `DirectFastBootLogoDraw` |

## Zcam/Zprimary/Commands/HceDirectPrimary.c

23 functions, `8004b8e4` to `8004c164`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8004b8e4` | `DirectFastBootLogoDrawEx2` | 348 | Texts: `Logo geometry should be divisible by 2!` | `OsSysHaltEx`, `LayerGetHandle`, `LayerHold`, `LayerSetFrameBuffer`, `LayerMove` +3 | — |
| `8004ba40` | `DirectFastBootLogoRelease` | 164 |  | `PoolFreeEx`, `LayerGetHandle`, `LayerHold`, `LayerShow`, `LayerRelease` +1 | — |
| `8004bae4` | `DirectDDEGammaLoad` | 16 | Short; only call is to `DisplaySetCaps` | `DisplaySetCaps` | — |
| `8004baf4` | `DirectPoolAllocEx` | 36 | Short; only call is to `PoolAllocEx` | `PoolAllocEx` | `OIS_Download`, `NAND_ReadBlock`, `SubNandWrite_Block`, `NAND_WriteBlock`, `NAND_ReadBlock_Test` +80 |
| `8004bb18` | `DirectPoolReallocEx` | 52 |  | `PoolReallocEx` | — |
| `8004bb4c` | `DirectPoolFreeEx` | 44 | Short; only call is to `PoolFreeEx` | `PoolFreeEx` | `OIS_Download`, `NAND_ReadBlock`, `SubNandWrite_Block`, `NAND_WriteBlock`, `NAND_ReadBlock_Test` +85 |
| `8004bb78` | `DirectPoolCreateTypeEx` | 268 | Texts: `DirectPoolCreateTypeEx(): Pool Type is not suppo…` | `OsSysHaltEx`, `PoolCreateEx` | `DirectPoolCreateEx` |
| `8004bc84` | `DirectPoolCreateEx` | 16 | Short; only call is to `DirectPoolCreateTypeEx` | `DirectPoolCreateTypeEx` | `InitPreBootProc1`, `memory_alloc` |
| `8004bc94` | `ParsePuPdTable` | 64 |  | — | `HceDirectInitPins` |
| `8004bcd4` | `HceDirectInitPins` | 288 |  | `ParsePuPdTable`, `GpioWritePuPdGroups`, `GpioWritePuPdPins` | — |
| `8004bdf4` | `HceDirectModPuPdGroupRegister` | 180 | Texts: `Incorrect Pin Value` | `GpioReadPuPdGroups`, `GpioWritePuPdGroups`, `OsSysHaltEx` | — |
| `8004bea8` | `HceDirectModPuPdPinRegister` | 276 | Texts: `Incorrect Pin Value` | `GpioReadPuPdPins`, `GpioWritePuPdPins`, `OsSysHaltEx` | `S_InitializeGPIO`, `TSP_I2C_GPIO_Init` |
| `8004bfbc` | `DirectPwmTimerConfig` | 28 | Short; only call is to `PwmTimerConfig` | `PwmTimerConfig` | `OIS_Init`, `OIS_Booting_PWMHandler`, `AfZoomDrv_EnableZoomErrChk_ISR`, `AeHWMShutAdjPWMInit`, `AeHWMShutAdjPWMSet` +4 |
| `8004bfd8` | `DirectPwmTimerAdd` | 32 | Short; only call is to `PwmTimerAdd` | `PwmTimerAdd` | — |
| `8004bff8` | `DirectPwmTimerAddEx` | 32 | Short; only call is to `PwmTimerAdd` | `PwmTimerAdd` | `OIS_Init`, `OIS_Booting_PWMHandler`, `AfZoomDrv_EnableZoomErrChk_ISR`, `AeHWMShutAdjPWMInit`, `AeHWMShutAdjPWMSet` +4 |
| `8004c018` | `DirectPwmTimerStop` | 8 | Short; only call is to `PwmTimerStop` | `PwmTimerStop` | `OIS_Booting_PWMHandler`, `AfZoomDrv_DisableZoomErrChk_ISR`, `AeHWMShutAdjPWMInit`, `AeHWMShutAdjPWMSet`, `FirmwareUpgrade` +4 |
| `8004c020` | `DirectPwmTimerExecuteSeq` | 104 |  | `PwmTimerExecuteSeq`, `SensorShutterSetPwmTimerCapInt` | `AeHWMShutAdjPWMInit`, `AeHWMShutAdjPWMStart` |
| `8004c088` | `DirectPwmConfigCounter` | 28 | Short; only call is to `AppPwmConfigCounter` | `AppPwmConfigCounter` | — |
| `8004c0a4` | `DirectPwmSetCounter` | 28 | Short; only call is to `AppPwmSetCounter` | `AppPwmSetCounter` | — |
| `8004c0c0` | `DirectUsbIsConnected` | 108 |  | `CguUnitSetEnabled` | `InitPreBootProc1`, `IsUsbConnected`, `LogFile_Type_ForBootingParam`, `S_UpgradeFW` |
| `8004c12c` | `DirectAdcUnitEnable` | 28 | Short; only call is to `AdcUnitEnable` | `AdcUnitEnable` | — |
| `8004c148` | `DirectPwrcGetPowerOnSource` | 28 | Short; only call is to `PwrcGetPowerOnSource` | `PwrcGetPowerOnSource` | — |
| `8004c164` | `DirectAudioPlayBuffer` | 416 | Texts: `Cannot open audio!`, `Audio error!` | `AppGetAudioCompressionType`, `AudioSetVolume`, `AudioSetAttribute`, `AudioOpen`, `AudioPlay` +4 | — |

## Between Zcam/Zprimary/Commands/HceDirectPrimary.c and Zcam/Zprimary/Commands/AppParam.c

4 functions, `8004c304` to `8004c38c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8004c304` | `LowBatteryHandler` | 12 | Short; only call is to `HostPostMessage` | `HostPostMessage` | via pointer: `ApsPowerInit` |
| `8004c310` | `ApsPowerInit` | 68 | Data: `sIsr` | `_tx_isr_register`, `_tx_isr_unmask` | `AppInit` |
| `8004c354` | `ApsPowerOff` | 56 |  | `_tx_thread_interrupt_control`, `RtcPowerOff`, `PowerOff` | `I43_PowerOff`, `OnPowerOff` |
| `8004c38c` | `AppSensorPreInit` | 32 | Short; only call is to `SensorPreInit` | `SensorPreInit` | `AppInitSensorProc` |

## Zcam/Zprimary/Commands/AppParam.c

6 functions, `8004c3ac` to `80050674`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8004c3ac` | `AppSetParamLong` | 9956 | Texts: `Error: Not supported bits per pixel!`, `Enable Custom Sensor`, `Error: Sensor driver does not support this …` +12. Data: `guiAppMaxFileSizeInK`, `bResetFileNumberingMode`, `uiMaxNumberFilesInFolder` +134 | `SensorSetCaps`, `Printf_B`, `CProfileSetAttrib`, `CaptureSetCaps`, `BrowseAudioDumpInit` +128 | `AppSetParam`, `AppSetParamArray`, `I43_SetParamLong`, `OnSetParamLong` |
| `8004ea90` | `AppSetParam` | 32 | Short; only call is to `AppSetParamLong` | `AppSetParamLong` | `AppSetParamArray`, `I43_SetParam`, `PreviewInit`, `OnSetParam` |
| `8004eab0` | `AppGetParamLong` | 4716 | Data: `uiDefPixHighThresh`, `uiMaxNumOfDefPix`, `sAwb` +42 | `AppBootIsCopReady`, `AdcReadDirect`, `CaptureGetCaps`, `AppGpioXlGetInitial`, `AppDpofGetAndResetError` +43 | `AppGetParam`, `AppGetParamArray`, `I43_GetParamLong`, `OnGetParamLong` |
| `8004fd1c` | `AppGetParam` | 32 | Short; only call is to `AppGetParamLong` | `AppGetParamLong` | `AppGetParamArray`, `I43_GetParam`, `AppFoFileCopy`, `FileOperation`, `AppUartLibWrite` +3 |
| `8004fd3c` | `AppSetParamArray` | 2360 | Data: `sAeTables`, `szAccessFileName`, `acIndexErrorFilePicturePath` +9 | `memcpy`, `MovieGetCaps`, `PoolFreeEx`, `MovieSetCaps`, `AppDpsSetStringIfEnabled` +16 | `I43_SetParamArray`, `OnSetParamArray` |
| `80050674` | `AppGetParamArray` | 1424 | Texts: `Error getting CID info. pfxSdInfo = %x, uwSize =…`. Data: `uwAeRegionAverage`, `AppReadI2cBurst`, `szAccessFileName` +2 | `memcpy`, `AppGetParamLong`, `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `DcfGetRootHandle` +11 | `I43_GetParamArray`, `OnGetParamArray` |

## Between Zcam/Zprimary/Commands/AppParam.c and Zcam/Zprimary/Commands/AppMediaPrimary.c

3 functions, `80050c04` to `80050d0c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80050c04` | `AppGetCoachVersion` | 156 |  | `READ_HW_VER_C10`, `IpGetVersion`, `HceGetVersion` | `PowerStateParse`, `AppPrintVersion`, `AppInitVersion`, `I43_GetCOACHVersion`, `IPC_SaveDebugInfo` +3 |
| `80050ca0` | `AppGetPerforceChange` | 108 | Texts: `$Change: 84673 $`, `84673 $` | `strlen` | `AppPrintVersion` |
| `80050d0c` | `AppMediaGetDriverFunction` | 432 | Texts: `Unsupported media.` | `Printf_B` | `AppFbLoader`, `AppMediaDriverInit`, `GetFastBootResourceMedia`, `AppMediaRegister`, `AppGetMediaUniqueId` +5 |

## Zcam/Zprimary/Commands/AppMediaPrimary.c

1 function, `80050ebc` to `80050ebc`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80050ebc` | `AppGetExtMediaInfoBuffer` | 208 |  | `PoolCallocEx` | `AppPreInit` |

## Between Zcam/Zprimary/Commands/AppMediaPrimary.c and Zcam/Zprimary/Commands/AppPrimary.c

30 functions, `80050f8c` to `80051724`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80050f8c` | `AppSetNandEccMode` | 8 | Short; only call is to `FcuSetNandEccMode` | `FcuSetNandEccMode` | `AppSetParamLong` |
| `80050f94` | `AppSetNandWpMode` | 8 | Short; only call is to `FcuSetNandWpMode` | `FcuSetNandWpMode` | `AppPreInit`, `DirectNandWriteProtect` |
| `80050f9c` | `I43_SelectGPIOEx` | 32 | Short; only call is to `AppGpioSelect` | `AppGpioSelect` | `HceDlcdSetPins`, `AuoDlcdInit`, `S_InitializeGPIO`, `InitPreBootProc1`, `Btn_FuncDefinition_ShutterGPIO` +45 |
| `80050fbc` | `I43_ConfigGPIOEx` | 32 | Short; only call is to `AppGpioConfig` | `AppGpioConfig` | `HceDlcdSetPins`, `AuoDlcdInit`, `S_InitializeGPIO`, `InitPreBootProc1`, `Btn_FuncDefinition_ShutterGPIO` +57 |
| `80050fdc` | `I43_SetGPIOEx` | 32 | Short; only call is to `AppGpioSet` | `AppGpioSet` | `CasioDlcdSendData`, `SecSendData`, `SecSendData16b`, `AuoDlcdSendData`, `AuoDlcdInit` +99 |
| `80050ffc` | `I43_GetGPIOEx` | 32 | Short; only call is to `AppGpioGet` | `AppGpioGet` | `InitPreBootProc1`, `MonitorFocus`, `FlashChargeError`, `TSP_Reading_XY_Coordinate`, `TSP_I2C_Read_Byte` +3 |
| `8005101c` | `I43_ConfigCounter` | 32 | Short; only call is to `AppPwmConfigCounter` | `AppPwmConfigCounter` | `AF_SetOSCL`, `PWM_ZoomDrive`, `ImmVibeSPI_ForceOut_Set` |
| `8005103c` | `I43_SetCounter` | 40 | Short; only call is to `AppPwmSetCounter` | `AppPwmSetCounter` | `AF_SetOSCL`, `PWM_ZoomDrive`, `ZoomStop`, `AfZoomDrv_ZoomOff`, `ImmVibeSPI_ForceOut_AmpDisable` +2 |
| `80051064` | `I43_ConfigGPIOFunc` | 40 | Short; only call is to `AppGpioFunctionConfig` | `AppGpioFunctionConfig` | `Btn_FuncDefinition_ShutterGPIO`, `Focus_Open`, `Focus_CloseStart`, `Af_FcsDrv_Move_Direct`, `AfZoomDrv_EnableZPIBC_ISR` +3 |
| `8005108c` | `I43_SetGPIOFunc` | 40 | Short; only call is to `AppGpioFunctionEnable` | `AppGpioFunctionEnable` | `Btn_FuncDefinition_ShutterGPIO`, `Focus_Open`, `Focus_CloseStart`, `Af_FcsDrv_Move_Direct`, `Focus_Drv_ISR` +14 |
| `800510b4` | `I43_ConfigGpioThreshold` | 48 | Short; only call is to `AppGpioThresholdConfig` | `AppGpioThresholdConfig` | — |
| `800510e4` | `AppGpioSelect` | 44 | Short; only call is to `GpioGroupSelect` | `GpioGroupSelect` | `AppPreInit`, `I43_SelectGPIOEx`, `DirectNandWriteProtect`, `OnGpioSelect` |
| `80051110` | `AppGpioConfig` | 44 | Short; only call is to `GpioGroupConfig` | `GpioGroupConfig` | `AppPreInit`, `I43_ConfigGPIOEx`, `DirectNandWriteProtect`, `OnGpioConfig` |
| `8005113c` | `AppGpioSet` | 32 | Short; only call is to `GpioGroupSet` | `GpioGroupSet` | `AppPreInit`, `I43_SetGPIOEx`, `DirectNandWriteProtect`, `OnGpioSet` |
| `8005115c` | `AppGpioGet` | 44 | Short; only call is to `GpioGroupGet` | `GpioGroupGet` | `I43_GetGPIOEx`, `MonitorFocusHome`, `pfZoomStop`, `MonitorFocusTemp`, `OnGpioGet` |
| `80051188` | `AppGpioFunctionConfig` | 96 |  | `GpioGroupHandlerSet` | `I43_ConfigGPIOFunc`, `MoveZoomMotorProc` |
| `800511e8` | `AppGpioFunctionEnable` | 28 | Short; only call is to `GpioGroupHandlerEnable` | `GpioGroupHandlerEnable` | `I43_SetGPIOFunc` |
| `80051204` | `I43_SetBootEvent` | 28 | Short; only call is to `AppSetBootEvent` | `AppSetBootEvent` | `S_SetBootEvent` |
| `80051220` | `I43_GetBootEvent` | 28 | Short; only call is to `AppGetBootEvent` | `AppGetBootEvent` | — |
| `8005123c` | `I43_SetParam` | 36 | Short; only call is to `AppSetParam` | `AppSetParam` | `S_GetBattLevel`, `InitPreBootProc1`, `S_SetSize`, `PreviewDZoomOut`, `PreviewDZoomIn` +127 |
| `80051260` | `I43_SetParamLong` | 32 | Short; only call is to `AppSetParamLong` | `AppSetParamLong` | `PowerInitCfg`, `MonitorSetParam`, `MonitorSetMode`, `ViewModeInit`, `ConfigMJPEGCapture` +1 |
| `80051280` | `I43_GetParamLong` | 48 | Short; only call is to `AppGetParamLong` | `AppGetParamLong` | `GetStabilizerOnCoordinate`, `AeOpenProcessFrame`, `IPC_LoadDebugScript`, `MonitorGetParam`, `MonitorSetMode` +6 |
| `800512b0` | `I43_GetParam` | 48 | Short; only call is to `AppGetParam` | `AppGetParam` | `S_GetBattLevel`, `InitPreBootProc1`, `ReadSensorThermisterADCValue`, `AeAdjustCaptureForDP`, `AeHWGetCalibLSC` +25 |
| `800512e0` | `I43_PowerOff` | 32 | Short; only call is to `ApsPowerOff` | `ApsPowerOff` | `HceSysHaltHandler`, `S_CheckBattLevel`, `InitPreBootProc1`, `Cmd_PowerOFF`, `PowerOffCoach` |
| `80051300` | `AppMediaDirectAccessNand` | 300 | Calls through a pointer | `FcuNandOperationEx` | `AppMediaDirectAccess` |
| `8005142c` | `AppMediaDirectAccessLbaNand` | 276 | Calls through a pointer | `FcuLbaNandOperation` | `AppMediaDirectAccess` |
| `80051540` | `AppMediaDirectAccessOneNand` | 260 | Calls through a pointer | `FcuOneNandOperation` | `AppMediaDirectAccess` |
| `80051644` | `AppMediaDirectAccess` | 124 |  | `AppMediaDirectAccessLbaNand`, `AppMediaDirectAccessOneNand`, `AppMediaDirectAccessNand` | `DirectMediaAccess` |
| `800516c0` | `AppGetMediaParamsNand` | 100 |  | `FcuMediaInfoGet` | `DirectGetMediaParam` |
| `80051724` | `AppGetMediaParamsLbaNand` | 104 |  | `FcuMediaInfoGet` | `DirectGetMediaParam` |

## Zcam/Zprimary/Commands/AppPrimary.c

5 functions, `8005178c` to `80051b7c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8005178c` | `AppGetMediaParamsOneNand` | 476 |  | `PoolAllocEx`, `FcuOneNandOperation`, `PoolFreeEx` | `DirectGetMediaParam` |
| `80051968` | `AppCreateMediaHandleNand` | 176 |  | `PoolCallocEx`, `FcuMediaInfoGet` | `DirectCreateMediaHandle` |
| `80051a18` | `AppCreateMediaHandleLbaNand` | 180 |  | `PoolCallocEx`, `FcuMediaInfoGet` | `DirectCreateMediaHandle` |
| `80051acc` | `AppCreateMediaHandleOneNand` | 176 |  | `PoolCallocEx`, `FcuMediaInfoGet` | `DirectCreateMediaHandle` |
| `80051b7c` | `AppDestroyMediaHandle` | 48 | Short; only call is to `PoolFreeEx` | `PoolFreeEx` | `DirectDestroyMediaHandle` |

## Between Zcam/Zprimary/Commands/AppPrimary.c and Os/Z2c/Z2cHW.c

5 functions, `80051bac` to `80051fc4`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80051bac` | `AppGetDisplayId` | 700 | Calls through a pointer | — | `DirectFastBootDisplayInit`, `AppSelectDisplayOsdEx`, `AppSelectDisplayOsd`, `AppSelectDisplayEx` |
| `80051e68` | `AppPwmConfigCounter` | 48 | Short; only call is to `PwmConfig` | `PwmConfig` | `DirectPwmConfigCounter`, `I43_ConfigCounter`, `OnConfigCounter` |
| `80051e98` | `AppPwmSetCounter` | 68 |  | `PwmStop`, `PwmStart` | `DirectPwmSetCounter`, `I43_SetCounter`, `OnSetCounter` |
| `80051edc` | `AppGetAudioCompressionType` | 116 | Calls through a pointer | — | `DirectAudioPlayBuffer`, `AppConfigCapture` |
| `80051fc4` | `gmtime` | 92 | Data: `tm.0`, `_libc_storage_key_gmtime.1` | `_libc_private_storage` | `AppGetClock`, `AppGetRtcWakeUpTime`, `_fx_utility_get_time`, `AppMediaFormat`, `parse_date` |

## Focus commands (AppAf)

9 functions, `8015fa08` to `8015fd14`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8015fa08` | `AppAfStatGetEdges` | 8 | Short; only call is to `AfStatGetEdges` | `AfStatGetEdges` | `I43_GetSubWindowsAF`, `OnGetSubWindowsAf` |
| `8015fa10` | `AppAfWinSetDimensions` | 120 | Data: `bForceAfsMechanism`, `sAf`, `byForceAfsRoiMode` | `AfWinSetDimensions` | `I43_SetAFRectangle`, `MonitorSetAfSetWindowDimensions`, `OnConfigAf` |
| `8015fa88` | `AppAfSetThresholds` | 12 | Short; only call is to `AfSetThresholds` | `AfSetThresholds` | `I43_SetAFThresholds`, `OnConfigAf` |
| `8015fa94` | `AppAfSetMode` | 20 | Short; only call is to `AfSetMode` | `AfSetMode` | `I43_SetAFMode` |
| `8015faa8` | `AppAfWinGetValues` | 8 | Short; only call is to `AfWinGetEdgeValues` | `AfWinGetEdgeValues` | `I43_GetAFValues`, `MonitorSetAfGetWindowValues`, `MonitorFocusSearchProc`, `MonitorFocusManual`, `MonitorFocusTemp` +2 |
| `8015fab0` | `ApsButtonsMain` | 428 | Data: `uiInputDeviceCount`, `psInputDevices` | — | via pointer: `ApsButtonsInit` |
| `8015fc5c` | `ApsButtonsInit` | 132 | Texts: `Buttons`. Data: `sInputDeviceCtrlAdc`, `uiInputDeviceCount`, `sInputDeviceCtrlGpio` +2 | `TimerCreate` | `AppInit` |
| `8015fce0` | `ApsAgentsButtonsInit` | 52 | Data: `sInputDeviceCtrlFcu`, `sInputDeviceCtrlUsb` | — | `AppInitAgents` |
| `8015fd14` | `ApsButtonsSetCaps` | 612 | Data: `sInputDeviceAdc`, `sInputDeviceCtrlAdc`, `sInputDeviceGpio` +3 | `PwrcPowerOnEnable` | `AppButtonConfig` |

## Zcam/Services/Button/Adc.c

1 function, `8015ff78` to `8015ff78`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8015ff78` | `Init` | 632 | Texts: `A:\ADC.CamonG.BIN`, `DC.CamonG.BIN`, `amonG.BIN` +3. Data: `uwButtonEntriesNum`, `sInputDeviceCtrlAdc`, `sInputDeviceAdc` +2 | `HceIsCamonG`, `AppResourceRead`, `PoolAllocEx`, `AdcMode`, `AdcUnitEnable` | in a table: `sInputDeviceCtrlAdc` |

## Between Zcam/Services/Button/Adc.c and Zcam/Services/Pipe/ApsPipe.c

5 functions, `801601f0` to `801602d0`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `801601f0` | `Read` | 128 | Data: `uwButtonEntriesNum`, `puwButtonsMapTable` | `AdcRead` | in a table: `sInputDeviceCtrlAdc` |
| `80160270` | `SendMessage` | 20 | Short; only call is to `HostPostMessage` | `HostPostMessage` | in a table: `sInputDeviceCtrlAdc` |
| `80160284` | `StartRepeat` | 28 |  | — | in a table: `sInputDeviceCtrlAdc` |
| `801602a0` | `AdcButtonsMapTableSet` | 48 | Data: `uwButtonEntriesNum`, `puwButtonsMapTable` | — | `AppSetParamArray` |
| `801602d0` | `ApsPipeIgnoreErrors` | 16 | Data: `bIgnoreErrors` | — | `StillCaptureOnceMain` |

## Zcam/Services/Pipe/ApsPipe.c

5 functions, `801602e0` to `801605e4`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `801602e0` | `ApsPipeSysHalt` | 212 | Texts: `Pipe %d is not created in %s (message 0x%08X)`. Data: `bIgnoreErrors` | `OsSysDump`, `sprintf`, `OsSysHaltEx` | `ApsPipeBlock`, `ApsPipeSend`, `ApsPipePost`, `ApsPipeReceive` |
| `801603b4` | `ApsPipeInit` | 36 | Data: `sAppPipes` | — | `AppPreInit` |
| `801603d8` | `ApsPipeIsOpen` | 28 | Data: `sAppPipes` | — | `StillFileCompressorStart`, `StillStoreStart` |
| `801603f4` | `ApsPipeOpen` | 496 | Texts: `Pipe Receive`, `Pipe Send`, `Pipe Mutex`. Data: `sAppPipes` | `PoolAllocEx`, `_tx_queue_create`, `_tx_queue_delete`, `PoolFreeEx`, `_tx_mutex_create` | `BrowseServerInit`, `StillServerInit`, `StillMpeg4Start`, `BrowseMpeg4Start`, `StillFileCompressorStart` +5 |
| `801605e4` | `ApsPipeClose` | 160 | Data: `sAppPipes` | `_tx_queue_delete`, `PoolFreeEx`, `_tx_mutex_delete` | `StillMpeg4End`, `BrowseMpeg4End`, `StillFileCompressorStop`, `StillStoreStop`, `StillFileCreatorStop` |

## Between Zcam/Services/Pipe/ApsPipe.c and Zcam/Services/Ip/ApsIpMisc.c

13 functions, `80160684` to `801614c4`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80160684` | `ApsPipeBlock` | 92 | Texts: `ApsPipeBlock`. Data: `sAppPipes` | `ApsPipeSysHalt` | — |
| `801606e0` | `ApsPipeSend` | 236 | Texts: `ApsPipeSend`. Data: `sAppPipes` | `_tx_mutex_get`, `_tx_queue_send`, `_tx_mutex_put`, `ApsPipeSysHalt`, `_tx_queue_receive` | `AppSetParamLong`, `AppSetImageProcessing`, `AppSetImageProcessingEnable`, `AppGetImageProcessing`, `AppSetImageProcessingInputWindow` +54 |
| `801607cc` | `ApsPipePost` | 180 | Texts: `ApsPipePost`. Data: `sAppPipes` | `_tx_queue_send`, `ApsPipeSysHalt` | `AppSetParamLong`, `IndexDrawScreen`, `BrowseAaaStop`, `BrowseServer`, `BrowseServerInit` +72 |
| `80160880` | `ApsPipeBroadcast` | 172 | Data: `sAppPipes` | `_tx_queue_send` | — |
| `8016092c` | `ApsPipeReceive` | 216 | Texts: `ApsPipeReceive`. Data: `sAppPipes` | `_tx_queue_receive`, `ApsPipeSysHalt` | `BrowseServer`, `StillServer`, `StillMpeg4Main`, `BrowseMpeg4Main`, `StillFileCompressorMain` +5 |
| `80160a04` | `ApsIsImageTightAlloc` | 12 | Returns `bImageTightMemoryAlloc` | — | `ApsCompressYuvImageBuffer`, `EditImageScale`, `ApsJpegLoad`, `ApsJpegDecode`, `ApsTiffLoad` |
| `80160a10` | `ApsSetImageTightAlloc` | 12 | Sets `bImageTightMemoryAlloc` | — | `AppSetParamLong` |
| `80160a1c` | `ApsCleanYuvBuffer` | 56 | Data: `Get` | `CPU_FlushDCacheRegion` | `EditImageThumbCreate`, `BrowseImageRedraw`, `StillPreviewMain`, `ApsSnapshotImageThumbCreate`, `StillHandleQuickPreview` +3 |
| `80160a54` | `ApsIsImageOverlappedBufferEnable` | 12 | Returns `bImageOverlappedBufferEnable` | — | `ApsCompressYuvImageBuffer`, `EditImageScale`, `EditImageProcess`, `BrowseOnImageZoom`, `BrowseOnEditImageCrop` +1 |
| `80160a60` | `ApsPastePhotoSubImage` | 1100 | Data: `bPhotoFrameThresholdPolarity` | — | `ApsPastePhotoFrameOnImage` |
| `80160eac` | `ApsPastePhotoFrameOnImage` | 1548 | Texts: `PhotoFrame:Load jpg error!`, `MemLocationPtr with wrong ID` | `memset`, `ApsLoadObject`, `Printf_B`, `PoolAllocEx`, `PathCreate` +10 | `BrowseOnEditImagePhotoFrame`, `StillHandleQuickPreview`, `CaptureOnImageCompress` |
| `801614b8` | `ApsSetImageOverlappedBufferEnable` | 12 | Sets `bImageOverlappedBufferEnable` | — | `AppSetParamLong` |
| `801614c4` | `ApsSetImageOverlappedBuffer` | 212 | Data: `uiImageOverlappedTop`, `uiImageOverlappedLeft` | `PathGetOverlapGeometric` | `ApsCompressYuvImageBuffer`, `EditImageScale`, `ApsJpegLoad` |

## Zcam/Services/Ip/ApsIpMisc.c

1 function, `80161598` to `80161598`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80161598` | `ApsCompressYuvImageBuffer` | 524 |  | `ApsIsImageTightAlloc`, `ApsIsImageOverlappedBufferEnable`, `CPU_FlushDCacheRegion`, `PoolReallocEx`, `memcpy` +1 | `ApsProcessJpeg`, `BrowseImageUpdate` |

## Between Zcam/Services/Ip/ApsIpMisc.c and Zcam/Api/ApiInit.c

1 function, `801617a4` to `801617a4`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `801617a4` | `ApsGetImageOverlappedOffsets` | 28 | Data: `uiImageOverlappedLeft`, `uiImageOverlappedTop` | — | `EditImageProcessInPlace` |

## Zcam/Api/ApiInit.c

14 functions, `801617c0` to `80161eb8`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `801617c0` | `I43_GetImageDateTime` | 108 | Data: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppExifGetDateTime`, `OsSysHaltEx` | `get_date_time`, `M_DrawImageInfoOSD` |
| `8016182c` | `I43_ConfigBlackLevel` | 280 |  | `AppSetBle` | `AeHWSetBlackOffset` |
| `80161944` | `I43_SensorDisableVsync` | 32 | Short; only call is to `AppSensorDisableVsync` | `AppSensorDisableVsync` | — |
| `80161964` | `I43_SetMeanBlackNoise` | 40 | Short; only call is to `AppSetMeanBlackNoise` | `AppSetMeanBlackNoise` | — |
| `8016198c` | `I43_SetMeanBlackNoiseAuto` | 32 | Short; only call is to `AppSetMeanBlackNoise` | `AppSetMeanBlackNoise` | — |
| `801619ac` | `I43_InitSensor` | 32 | Short; only call is to `AppSensorInit` | `AppSensorInit` | — |
| `801619cc` | `I43_InitSensorWaitDone` | 32 | Short; only call is to `AppSensorInitWaitDone` | `AppSensorInitWaitDone` | — |
| `801619ec` | `I43_ReleaseSensor` | 32 | Short; only call is to `AppSensorRelease` | `AppSensorRelease` | — |
| `80161a0c` | `I43_SetImageEXIF` | 332 | Data: `uiApiMemSizes`, `pbyApiMemPtrs`, `pbyErrorMsg` | `AppSetDbExif`, `OsSysHaltEx` | `AeSetExifInfo`, `ImageEdit_Save`, `CaptureImage_Interface`, `ViewModeInit`, `Accel_SetOrientationInfo` |
| `80161b58` | `I43_UpdateImageEXIF` | 284 | Data: `uiApiMemSizes`, `pbyApiMemPtrs`, `pbyErrorMsg` | `AppUpdateImageExif`, `OsSysHaltEx` | `Rotate_Handler_Enter`, `FAVORITE_UpdateExifInfo`, `FR_UpdateExifInfo` |
| `80161c74` | `I43_GetImageEXIF` | 88 | Data: `pbyApiMemPtrs`, `uiApiMemSizes` | `AppGetImageExif` | `get_image_exif`, `ImageEdit_Save`, `Resize_Handler_Enter`, `Rotate_Handler_Enter`, `FAVORITE_ReadExifInfo` +11 |
| `80161ccc` | `I43_UpdateImageEXIFByName` | 284 | Data: `uiApiMemSizes`, `pbyApiMemPtrs`, `pbyErrorMsg` | `AppUpdateImageExifByName`, `OsSysHaltEx` | `get_image_exif`, `Resize_Handler_Enter` |
| `80161de8` | `I43_GetImageEXIFByName` | 208 | Data: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppGetImageExifByName`, `OsSysHaltEx` | `GetImageOrientationByName` |
| `80161eb8` | `I43_GetImageEXIFByNameEx` | 216 | Data: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppGetImageExifByNameEx`, `OsSysHaltEx` | — |

## Between Zcam/Api/ApiInit.c and Zcam/Services/Wav/ApsWav.c

8 functions, `80161f90` to `80162268`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80161f90` | `I43_GetImageAttributes` | 40 | Short; only call is to `AppGetImageAttributes` | `AppGetImageAttributes` | `ViewImage_DrawSingleImage`, `ViewImage_DrawScreen`, `modify_coordinate_by_ratio`, `ViewImage_GetCoordinate`, `draw_image` +8 |
| `80161fb8` | `I43_GetAudioFileAttr` | 40 | Short; only call is to `AppGetAudioFileAttributes` | `AppGetAudioFileAttributes` | `WavFile_UpdateAudioAttr`, `GetObjectPropertyValueWav` |
| `80161fe0` | `I43_ConfigUART` | 8 | Always returns 0 | — | — |
| `80161fe8` | `Init` | 200 | Data: `uiInputDeviceCount`, `sInputDeviceCtrlGpio`, `psInputDevices` +1 | — | in a table: `sInputDeviceCtrlGpio` |
| `801620b0` | `Read` | 136 |  | `GpioGroupGet` | in a table: `sInputDeviceCtrlGpio` |
| `80162138` | `SendMessage` | 276 | Data: `bLongHostMsgs` | `HostPostMessage`, `_tx_thread_interrupt_control` | in a table: `sInputDeviceCtrlGpio` |
| `8016224c` | `StartRepeat` | 28 |  | — | in a table: `sInputDeviceCtrlGpio` |
| `80162268` | `ApsWavSetExifEmdlPaddingSize` | 12 | Sets `gulExifEmdlPaddingSize` | — | `AppSetParamLong` |

## Zcam/Services/Wav/ApsWav.c

39 functions, `80162274` to `80165784`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80162274` | `ApsWavRiffSetChunkData` | 316 | Data: `psWavRiffChunkDataTable` | `strncmp`, `PoolCallocEx`, `memcpy`, `PoolFreeEx` | `ApsWavPrepareRiffFile` |
| `801623b0` | `ApsWavInit` | 132 | Texts: `Wav Semaphore`, `WavAudioEvents`. Data: `txWavSema`, `lWavSeekOffset`, `uiAudioRecordCompression` +6 | `_tx_semaphore_create`, `_tx_event_flags_create` | `AppInit` |
| `80162434` | `ApsWavSetEvent` | 20 | Short; only call is to `_tx_event_flags_set`. Data: `txWavAudioEvents` | `_tx_event_flags_set` | `ApsWavPlay` |
| `80162448` | `ApsWavGetEvent` | 72 | Data: `txWavAudioEvents` | `_tx_event_flags_get` | `BrowseOnAudio` |
| `80162490` | `ApsWavConvMillisecToBytes` | 152 |  | `AudioQuery` | `ApsWavSetSeekOffset` |
| `80162528` | `ApsWavSetSeekOffset` | 120 | Data: `lWavSeekOffset` | `ApsWavConvMillisecToBytes` | `BrowseAudioSeek` |
| `801625a0` | `ApsWavGetDataSize` | 12 | Returns `ulWavDataSize` | — | `AppGetParamLong` |
| `801625ac` | `ApsWavGetCurrOffset` | 12 | Returns `ulWavCurrOffset` | — | `AppGetParamLong` |
| `801625b8` | `ApsWavGetAudioCmpType` | 44 |  | — | `ApsWavPlay`, `ApsWavPlayPreloadedEx` |
| `801625e4` | `ApsAudioWavChangeDirection` | 12 | Sets `guiWavDirection` | — | `BrowseOnAudio` |
| `801625f0` | `ApsWavPlayGetAudioBufferSize` | 64 |  | — | `ApsWavPlay` |
| `80162630` | `AdpcmConvCalcOutSize` | 256 |  | — | `ApsWavPlayGetProcessingUnit` |
| `80162730` | `ApsWavPlayGetProcessingUnit` | 156 |  | `AdpcmConvCalcOutSize` | `ApsWavPlay`, `BrowseReaderMain` |
| `801627cc` | `ApsWavPlay` | 2580 | Texts: `\WAVE\fmt`, `\WAVE\exif\emnt`, `\WAVE\data` +2. Data: `lWavSeekOffset`, `ulWavDataSize`, `ulWavCurrOffset` +3 | `PoolAllocEx`, `_fx_file_open`, `PoolFreeEx`, `AppSetStatusInfo`, `HostPostMessage` +23 | `BrowseAudioPlayMain`, `MonitorWavPlay` |
| `801631e0` | `ApsWavSetAudioRecording` | 20 | Data: `bAudioRecording` | — | `AudioTimeout`, `ApsWavPrepareWavFile`, `ApsWavPrepareRiffFile`, `ApsWavOpenAudio`, `ApsWavDoRecording` +4 |
| `801631f4` | `AudioTimeout` | 44 | Texts: `Recording timed out!` | `Printf_B`, `AudioStop`, `ApsWavSetAudioRecording` | via pointer: `ApsWavDoRecording` |
| `80163220` | `ApsWavIsAudioRecording` | 16 | Data: `bAudioRecording` | — | `ApsWavOpenAudio`, `ApsWavDoRecording`, `AudioPrepareBuffers` |
| `80163230` | `ApsWavSetAudioPauseRecording` | 20 | Data: `bAudioPauseRecording` | — | `ApsWavRecord` |
| `80163244` | `ApsWavReadResourceWavExif` | 316 | Texts: `A:\WavExif.BIN`. Data: `guwWavRiffFlags` | `PoolAllocEx`, `AppResourceRead`, `strcpy`, `strlen`, `HceGetWavEmdlChunk` +1 | `ApsWavPrepareWavFile` |
| `80163380` | `ApsWavInitAdpcmFmt` | 312 |  | — | `ApsWavPrepareRiffFile`, `ApsAviOpenFileWrite` |
| `801634b8` | `ApsWavRecCheckMedia` | 200 | Texts: `No more space on device`. Data: `ulDpofFileSizeInK`, `uiAppMediaKeepFree` | `_fx_media_space_available`, `Printf_B`, `HostPostMessage`, `AppSetStatusEvent` | `ApsWavWriteChunk`, `ApsWavDoRecording` |
| `80163580` | `ApsWavHeader` | 444 |  | `AudioQuery` | `ApsWavPrepareRiffFile`, `ApsAviOpenFileWrite` |
| `8016373c` | `ApsBeep` | 328 |  | `PoolAllocEx`, `AudioOpen`, `AudioPlay`, `AudioSetBuffer`, `AudioWait` +3 | `AppBeep` |
| `80163884` | `ApsAudioPort` | 60 |  | `AudioSetAttribute` | `AppSetParamLong`, `BrowseOnAudioPort` |
| `801638c0` | `ApsWavInitState` | 76 | Data: `guiWavRecSingleBufSize` | — | `ApsWavPrepareWavFile` |
| `8016390c` | `ApsWavPrepareWavFile` | 260 |  | `ApsWavInitState`, `_fx_file_delete`, `_fx_file_create`, `ApsWavReadResourceWavExif`, `PoolAllocEx` +5 | `ApsWavRecord`, `AAFlushCurrentTask`, `AAFlushCurrentTaskConcurrently` |
| `80163a10` | `ApsWavWriteChunk` | 152 |  | `ApsWavRecCheckMedia`, `RiffChunkWrite` | `AAFlushCurrentTask`, `AAFlushCurrentTaskConcurrently` |
| `80163aa8` | `ApsWavPrepareRiffFile` | 1864 | Texts: `WAVE`, `fmt`, `fact` +10. Data: `gulExifEmntSize`, `guwWavRiffFlags`, `gszWavRiffInfoInam` +4 | `RiffChunkWrite`, `ApsWavHeader`, `HceModifyWavRiffDateTime`, `sprintf`, `strlen` +11 | `ApsWavRecord`, `AAFlushCurrentTask`, `AAFlushCurrentTaskConcurrently` |
| `801641f0` | `ApsWavCommitFile` | 1140 | Texts: `\WAVE`, `\WAVE\data`, `\WAVE\fact` +1. Data: `gulExifEmntSize`, `ulAudioRecTruncMS` | `_fx_file_tell`, `_fx_file_close`, `_fx_file_open`, `_fx_file_seek`, `RiffSetFile` +11 | `ApsWavRecord`, `AAFlushCurrentTask`, `AAFlushCurrentTaskConcurrently` |
| `80164664` | `ApsWavPreloadFile` | 688 | Texts: `\WAVE\fmt` | `PoolAllocEx`, `_fx_file_open`, `RiffOpenFile`, `RiffChunkOpen`, `RiffChunkRead` +4 | `AppPreloadWav` |
| `80164914` | `ApsWavPlayPreloadedEx` | 1188 | Data: `AudioStopPending` | `_tx_semaphore_get`, `ApsWavGetAudioCmpType`, `AudioGetCurrentSettings`, `AudioSwitchSettings`, `AppSetStatusInfo` +12 | `ApsWavPlayPreloaded`, `AppPlayPreloadedWavEx` |
| `80164db8` | `ApsWavPlayPreloaded` | 36 | Short; only call is to `ApsWavPlayPreloadedEx` | `ApsWavPlayPreloadedEx` | `DirectPlayWavBuffer`, `AppPlayPreloadedWav` |
| `80164ddc` | `ApsWavStopRepeat` | 36 | Data: `AudioStopPending` | `AudioStop` | `DirectStopPlayWavRepeat` |
| `80164e00` | `MsAdpcmGetBlockAlign` | 8 | Always returns 1024 | — | `AudioGetBlockAlign`, `AudioGetBytesPerSec` |
| `80164e08` | `IMAAdpcmGetBlockAlign` | 280 |  | `MovieGetCaps`, `ApsAviGetCaps` | `ApsWavRecGetProcessingUnit`, `StillVideoStart`, `AudioGetBlockAlign`, `AudioGetBytesPerSec` |
| `80164f20` | `ApsWavRecGetProcessingUnit` | 196 |  | `IMAAdpcmGetBlockAlign` | `ApsWavOpenAudio`, `StillVideoStart`, `BrowseMjpegTrim`, `ThreadRecord` |
| `80164fe4` | `ApsWavOpenAudio` | 256 | Data: `uiAudioRecordRate`, `uiAudioRecordChannels`, `uiAudioRecordCompression` | `ApsWavRecGetProcessingUnit`, `ApsWavIsAudioRecording`, `RiffClose`, `_fx_file_close`, `PoolFreeEx` +2 | `ApsWavRecord` |
| `801650e4` | `ApsWavDoRecording` | 1696 | Texts: `Capture buffer size %d`, `AudioTimer`, `Timer created %d ms` +3. Data: `guiWavCapBufSize`, `ulAudioRecordTime`, `bAudioPauseRecording` +1 | `PoolAllocEx`, `AudioSetBuffer`, `Printf_B`, `ApsWavIsAudioRecording`, `ApsWavRecCheckMedia` +16 | `ApsWavRecord` |
| `80165784` | `ApsWavRecord` | 408 | Texts: `buffer overflowed, WAV data overwritten`, `Dumped %d bytes to %s`. Data: `guiWavCapBufSize` | `ApsWavSetAudioRecording`, `ApsWavSetAudioPauseRecording`, `ApsWavPrepareWavFile`, `ApsWavOpenAudio`, `ApsWavPrepareRiffFile` +6 | `BrowseAudioRecordMain` |

## Between Zcam/Services/Wav/ApsWav.c and Zcam/Commands/AppOsd.c

12 functions, `8016591c` to `80165d60`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8016591c` | `ApsAudioWavSetRawBufSize` | 12 | Sets `guiWavCapBufSize` | — | `AppSetParamLong` |
| `80165928` | `ApsAudioWavSetRecSingleBufSize` | 12 | Sets `guiWavRecSingleBufSize` | — | `AppConfigCapture` |
| `80165934` | `ApsWavPlayPriority` | 212 | Data: `txWavSema` | `_tx_semaphore_get`, `AudioPlayPriority`, `_tx_semaphore_put`, `AppSetStatusInfo`, `HostPostMessage` +1 | `AppPlayPriorityWav` |
| `80165a08` | `AppOsdSetClut` | 156 |  | `LayerGetHandle`, `LayerSetPalette` | `GdiLoadPngEx`, `I43_SetOSDCLUTEx`, `OnSetOsdCLut` |
| `80165aa4` | `AppOsdFdSetClut` | 8 | Always returns 1 | — | `I43_SetFDCLUT` |
| `80165aac` | `AppOsdTextOutId` | 72 | Data: `hAppZst`, `hdcAppOsd` | `GdiTextOutId` | `I43_OSDTextOutID`, `OnOsdTextOutId` |
| `80165af4` | `AppOsdTextOut` | 64 | Data: `hdcAppOsd` | `GdiTextOut` | `I43_OSDTextOut`, `OnOsdTextOut` |
| `80165b34` | `AppDBTextOut` | 180 | Texts: `Invalid string structure`, `Database Font Unavailable`. Data: `hdcAppGr`, `hAppZst`, `sAppConvertTable` +1 | `Printf_B`, `GdiTextOutDB` | `I43_DBTextOut` |
| `80165be8` | `AppOsdDrawTextHelp` | 176 |  | — | `AppOsdDrawTextId`, `AppOsdDrawText` |
| `80165c98` | `AppOsdDrawTextId` | 104 | Data: `hAppZst`, `hdcAppOsd` | `AppOsdDrawTextHelp`, `GdiDrawTextId` | `I43_OSDDrawTextID`, `OnOsdDrawTextId` |
| `80165d00` | `AppOsdDrawText` | 96 | Data: `hdcAppOsd` | `AppOsdDrawTextHelp`, `GdiDrawText` | `I43_OSDDrawText`, `OnOsdDrawText` |
| `80165d60` | `AppOsdDrawShape` | 368 | Data: `hdcAppOsd` | `GdiDrawFilledRoundFrame`, `GdiGetBrushColor`, `GdiFillRect`, `GdiGetPenColor`, `GdiDrawFrame` +4 | `I43_OSDDrawShape`, `OnOsdDrawShape` |

## Zcam/Commands/AppOsd.c

4 functions, `80165ed0` to `801661f8`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80165ed0` | `AppOsdDrawFile` | 360 | Data: `hdcAppOsd` | `PoolAllocEx`, `AppResourceGetPath`, `PoolFreeEx`, `GdiDrawZbm`, `GdiDrawPng` | `I43_OSDDrawFile`, `OnOsdDrawFile` |
| `80166038` | `AppOsdSelectDisplayContext` | 160 |  | `LayerGetHandle`, `GdiGetDisplayMemoryBuffer`, `GdiGetDeviceCaps`, `LayerHold`, `LayerSetFrameBuffer` +2 | `AppOsdCleanup`, `AppOsdStretchToDisplay`, `AppOsdSetShowBuffer`, `AppOsdScaleSetMode`, `AppSelectDisplayOsdEx` |
| `801660d8` | `AppLoadFont` | 288 | Data: `hAppOsdFont`, `hAppGrFont`, `hdcAppOsd` +1 | `PoolAllocEx`, `AppResourceGetPath`, `GdiLoadFontEx`, `PoolFreeEx`, `GdiDeleteFont` +1 | `I43_LoadFontFile`, `OnLoadFontFile` |
| `801661f8` | `AppLoadStringFile` | 252 | Data: `hAppZst` | `GdiGetPreloadStatus`, `GdiFreeZst`, `PoolAllocEx`, `AppResourceGetPath`, `GdiLoadZstFile` +2 | `I43_LoadStringFile`, `OnLoadStringFile` |

## Between Zcam/Commands/AppOsd.c and Zcam/Commands/AppImageProcessing.c

33 functions, `801662f4` to `80167d44`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `801662f4` | `AppOsdSetFdHlRect` | 8 | Empty: does nothing | — | `I43_SetFDHLRect` |
| `801662fc` | `AppOsdShowFdHlRect` | 8 | Empty: does nothing | — | `I43_ShowFDHLRect` |
| `80166304` | `AppOsdCreateBufferEx` | 308 | Data: `psAppOsdInfo`, `sDcOsd8`, `hdcAppOsd` +1 | `DisplayResourceLock`, `DisplayResourceUnlock`, `GdiCreateDisplayContextEx`, `GdiCreateCompatibleBitmapEx`, `GdiSelectBitmap` +1 | `I43_OSDCreateBuffer`, `DirectOSDCreateBufferEx` |
| `80166438` | `AppOsdDestroyBufferEx` | 204 | Data: `psAppOsdInfo`, `hdcAppOsdShow`, `hdcAppOsd` | `DisplayResourceLock`, `GdiDeleteDisplayContext`, `DisplayResourceUnlock` | `I43_OSDDestroyBuffer`, `DirectOSDDestroyBufferEx` |
| `80166504` | `AppOsdAutoScaleModeIsOn` | 20 | Data: `bDisplayAutoScaleOSD` | — | `AppOsdSaveHlrContext`, `AppOsdCleanup`, `AppOsdAdjustAspectRatio`, `AppOsdMapHlrVitualCoord`, `AppOsdCommit` +3 |
| `80166518` | `AppOsdSaveHlrContext` | 204 | Data: `sRectangle`, `bRectangleActive`, `bShowRectangle` | `AppOsdAutoScaleModeIsOn` | `AppOsdShowHlRect`, `AppOsdConfigHlRect`, `AppOsdSetHlRect` |
| `801665e4` | `AppOsdSetDrawBuffer` | 148 | Data: `psAppOsdInfo`, `hdcAppOsd` | `DisplayResourceLock`, `DisplayResourceUnlock` | `AppSetParamLong` |
| `80166678` | `AppOsdGetShowBuffer` | 92 | Data: `hdcAppOsdShow`, `psAppOsdInfo` | `DisplayResourceLock`, `DisplayResourceUnlock` | `AppOsdScaleSetMode` |
| `801666d4` | `AppOsdGetDrawBuffer` | 92 | Data: `hdcAppOsd`, `psAppOsdInfo` | `DisplayResourceLock`, `DisplayResourceUnlock` | `AppOsdScaleSetMode` |
| `80166730` | `AppOsdGetNumOfBuffer` | 16 | Data: `psAppOsdInfo` | — | `AppGetParamArray` |
| `80166740` | `AppOsdDuplicateBuffer` | 328 | Data: `psAppOsdInfo` | `DisplayResourceLock`, `DisplayResourceUnlock`, `GdiGetDeviceCaps`, `GdiSetVirtualMode`, `GdiSelectFont` +2 | `I43_OSDDuplicateBuffer` |
| `80166888` | `AppOsdDuplicateAttr` | 216 | Data: `psAppOsdInfo` | `DisplayResourceLock`, `DisplayResourceUnlock`, `GdiSelectFont`, `GdiSelectPalette`, `GdiCopyDisplayContext` | `I43_OSDDuplicateAttr` |
| `80166960` | `AppOsdDeleteBuffers` | 160 | Data: `psAppOsdInfo`, `hdcAppOsdShow`, `hdcAppOsd` | `DisplayResourceLock`, `DisplayResourceUnlock`, `GdiDeleteDisplayContext` | `AppOsdScaleSetMode`, `AppSelectDisplayOsdEx` |
| `80166a00` | `AppOsdSetDefaultContext` | 80 | Data: `psAppOsdInfo`, `hdcAppOsd`, `hdcAppOsdShow` | `DisplayResourceLock`, `DisplayResourceUnlock` | `AppOsdScaleSetMode`, `AppSelectDisplayOsdEx`, `AppSelectDisplayOsd` |
| `80166a50` | `AppOsdCleanup` | 156 | Data: `hdcAppOsdDisplay` | `DisplayResourceLock`, `AppOsdAutoScaleModeIsOn`, `DisplayGetCaps`, `GdiFillRect`, `DisplayResourceUnlock` +1 | `AppOsdStretchToDisplay`, `AppOsdSetShowBuffer`, `I43_DisplayAction` |
| `80166aec` | `AppOsdGetEffectiveWindow` | 288 | Data: `sHlrEffectiveWindow`, `sOsdEffectiveWindow` | `DlcdGetHandle`, `DisplayGetCurrentDisplayId`, `DisplayGetHandle`, `DisplayGetCaps` | `AppOsdMapHlrVitualCoord`, `AppOsdStretchToDisplay` |
| `80166c0c` | `AppOsdGetVirtualWindow` | 112 | Data: `sOsdVirtualWindow` | — | `AppOsdEstimateDisplayWindow`, `AppOsdScaleSetMode`, `AppSelectDisplayOsd` |
| `80166c7c` | `AppOsdEstimateDisplayWindow` | 288 |  | `AppOsdGetVirtualWindow`, `DisplayGetCaps` | `AppOsdAdjustAspectRatio`, `I43_DisplayAction` |
| `80166d9c` | `AppOsdAdjustAspectRatio` | 104 | Data: `bAutoScaleOsdAutoAspectRatio` | `DisplayResourceLock`, `AppOsdAutoScaleModeIsOn`, `DisplayResourceUnlock`, `AppOsdEstimateDisplayWindow` | `AppOsdMapHlrVitualCoord`, `AppOsdStretchToDisplay` |
| `80166e04` | `AppOsdMapHlrVitualCoord` | 424 | Data: `uiHlrVirCoordHeight`, `uiHlrVirCoordWidth` | `DisplayResourceLock`, `AppOsdAutoScaleModeIsOn`, `AppOsdGetEffectiveWindow`, `AppOsdAdjustAspectRatio`, `DisplayGetInterlaced` +1 | `AppOsdShowHlRect`, `AppOsdConfigHlRect`, `AppOsdSetHlRect`, `AppOsdShowHlr` |
| `80166fac` | `AppOsdShowHlRect` | 152 |  | `DisplayResourceLock`, `AppOsdSaveHlrContext`, `AppOsdMapHlrVitualCoord`, `GdiShowHlRect`, `DisplayResourceUnlock` | `I43_ShowHLRect`, `OnShowHlRect` |
| `80167044` | `AppOsdConfigHlRect` | 136 |  | `DisplayResourceLock`, `AppOsdSaveHlrContext`, `AppOsdMapHlrVitualCoord`, `GdiConfigHlRect`, `DisplayResourceUnlock` | `I43_ConfigHLRect`, `OnConfigHlRect` |
| `801670cc` | `AppOsdSetHlRect` | 136 |  | `DisplayResourceLock`, `AppOsdSaveHlrContext`, `AppOsdMapHlrVitualCoord`, `GdiSetHlRect`, `DisplayResourceUnlock` | `I43_SetHLRect`, `OnSetHlRect` |
| `80167154` | `AppOsdStretchToDisplay` | 480 | Calls through a pointer | `LayerGetHandle`, `GdiSelectBitmap`, `AppOsdGetEffectiveWindow`, `AppOsdAdjustAspectRatio`, `GdiSelectFont` +5 | `AppOsdCommit`, `AppOsdSetShowBuffer`, `AppOsdScaleSetMode`, `AppSelectDisplayOsd` |
| `80167334` | `AppOsdCommit` | 92 | Data: `hdcAppOsdShow`, `hdcAppOsdDisplay` | `DisplayResourceLock`, `AppOsdAutoScaleModeIsOn`, `DisplayResourceUnlock`, `AppOsdStretchToDisplay` | `I43_DisplayAction` |
| `80167390` | `AppOsdSetShowBuffer` | 216 | Data: `psAppOsdInfo`, `hdcAppOsdShow`, `hdcAppOsdDisplay` | `DisplayResourceLock`, `AppOsdAutoScaleModeIsOn`, `AppOsdSelectDisplayContext`, `DisplayResourceUnlock`, `AppOsdCleanup` +1 | `AppSetParamLong` |
| `80167468` | `AppOsdScaleSetMode` | 1184 | Data: `psAppOsdInfo`, `uiPreviousSelectedOsdBuffer`, `sAppOsdInfo` +6 | `DisplayResourceLock`, `AppOsdAutoScaleModeIsOn`, `AppOsdGetShowBuffer`, `AppOsdGetDrawBuffer`, `DisplayResourceUnlock` +13 | `AppOsdSetAttribute` |
| `80167908` | `AppOsdSetAttribute` | 848 | Data: `hdcAppOsd`, `sDcOsd8`, `uiHlrVirCoordWidth` +6 | `DisplayResourceLock`, `AppOsdScaleSetMode`, `DisplayResourceUnlock`, `GdiSetInvisibleFrame`, `GdiSetVirtualMode` +14 | `GdiLoadPngEx`, `I43_SetOSDDisplayAttr`, `OnSetOsdDisplayAttr` |
| `80167c58` | `AppOsdShowHlr` | 196 | Data: `bRectangleActive`, `sRectangle`, `bShowRectangle` | `AppOsdMapHlrVitualCoord`, `GdiSetHlRect`, `GdiConfigHlRect`, `GdiShowHlRect` | `AppSelectDisplayOsd` |
| `80167d1c` | `AppOsdShowFdHlr` | 8 | Empty: does nothing | — | `AppSelectDisplayOsd` |
| `80167d24` | `AppOsdGetOsdDrawContext` | 24 | Data: `psAppOsdInfo` | — | `DirectOsdGetBuffer` |
| `80167d3c` | `AppOsdNumOfHighLightRectangle` | 8 | Always returns 2 | — | `AppSelectDisplayOsd` |
| `80167d44` | `AppImageProcessingCreate` | 476 | Texts: `Error in AppImageProcessingCreate() parameters`, `Luma correction version unsupported`, `Gamma correction version unsupported` +1 | `Printf_B`, `PathImageProcessingGetDataSize`, `PoolAllocEx` | `AppCreateImgProcLcLut`, `AppCreateImgProcGcLut`, `AppSetEdgeEnhancement`, `AppSetEdgeEnhancementLpf`, `AppSetEdgeEnhancementFilter` +3 |

## Zcam/Commands/AppImageProcessing.c

37 functions, `80167f20` to `801698c4`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80167f20` | `AppSetImageProcessing` | 176 | Texts: `Error: NULL pointer in AppSetImageProcessing()` | `PoolAllocEx`, `memcpy`, `StillOnSetImageProcessing`, `ApsPipeSend`, `Printf_B` | `AppSetParamLong`, `AppSetImageProcessingStillAllModes`, `AppLoadLcLutThruImgProc`, `AppLoadGammaLutThruImgProc`, `AppSetImageProcessingActiveServer` +6 |
| `80167fd0` | `AppSetImageProcessingEnable` | 176 |  | `PoolAllocEx`, `StillOnSetImageProcessingEnable`, `ApsPipeSend` | `AppSetImageProcessingEnableActiveServer`, `I43_SetImageProcessingEnable`, `OnSetImageProcessingEnable` |
| `80168080` | `AppGetImageProcessing` | 112 | Texts: `Error: NULL pointer in AppGetImageProcessing()` | `ApsPipeSend`, `Printf_B` | `AppGetImageProcessingFillIn`, `AppSetEdgeEnhancement`, `AppSetEdgeEnhancementLpf`, `AppSetEdgeEnhancementFilter` |
| `801680f0` | `AppGetImageProcessingFillIn` | 1076 |  | `AppGetImageProcessing`, `memcpy` | `I43_GetImageProcessing` |
| `80168524` | `AppSetImageProcessingStillAllModes` | 72 |  | `AppSetImageProcessing` | `AppSetImageProcessingActiveServer`, `OnSetFormatConvert` |
| `8016856c` | `AppCreateImgProcLcLut` | 232 |  | `AppImageProcessingCreate`, `GetLcLutSize`, `memcpy` | `AppSetParamLong`, `AppLoadLcLutThruImgProc` |
| `80168654` | `AppLoadLcLutThruImgProc` | 340 |  | `AppLoadLcLutResource`, `AppCreateImgProcLcLut`, `AppSetImageProcessing`, `PoolFreeEx` | `StillOnInitSensor`, `OnSetActiveTable` |
| `801687a8` | `AppCreateImgProcGcLut` | 236 |  | `AppImageProcessingCreate`, `GetGcLutSize`, `memcpy`, `AppLoadGammaLutResource`, `PoolFreeEx` | `AppSetParamLong`, `AppLoadGammaLutThruImgProc` |
| `80168894` | `AppLoadGammaLutThruImgProc` | 224 |  | `AppCreateImgProcGcLut`, `AppSetImageProcessing`, `PoolFreeEx` | `StillOnInitSensor`, `OnSetActiveTable` |
| `80168974` | `AppSetImageProcessingActiveServer` | 84 |  | `ServerGetActive`, `AppSetImageProcessingStillAllModes`, `AppSetImageProcessing` | `OnSetChromaCorrection`, `OnSetChromaEnhancement` |
| `801689c8` | `AppSetImageProcessingEnableActiveServer` | 140 |  | `ServerGetActive`, `AppSetImageProcessingEnable` | `StillPreviewInit`, `OnSetChromaCorrection`, `OnSetChromaEnhancement` |
| `80168a54` | `AppImageProcessingFreeDeGammaTableEntry` | 96 | Data: `pvDeGammaTable` | `PoolFreeEx` | `AppImageProcessingLoadDeGammaTable`, `AppImageProcessingFreeGammaTable`, `StillOnSetImageProcessing` |
| `80168ab4` | `AppImageProcessingGetDeGammaTableEntry` | 44 | Data: `pvDeGammaTable` | — | `AppImageProcessingDeGammaUpdate`, `AppImageProcessingLoadDeGammaTable`, `AppImageProcessingFreeGammaTable`, `StillImageTuneIpu`, `StillImageTuneIpuC10` |
| `80168ae0` | `AppImageProcessingDeGammaUpdate` | 88 | Data: `ulPrevIppGammaId` | `AppImageProcessingGetDeGammaTableEntry` | `AppImageProcessingLoadDeGammaTable` |
| `80168b38` | `AppImageProcessingLoadDeGammaTable` | 212 | Data: `ulPrevIppGammaId` | `AppImageProcessingDeGammaUpdate`, `AppImageProcessingGetDeGammaTableEntry`, `PathSetDeGamma`, `AppImageProcessingFreeDeGammaTableEntry` | `StillPreviewMain`, `RecorderProc`, `StillStreamMain` |
| `80168c0c` | `AppImageProcessingFreeGammaTable` | 200 | Data: `ulPrevIppGammaId` | `AppImageProcessingGetDeGammaTableEntry`, `AppImageProcessingFreeDeGammaTableEntry` | `StillPreviewMain`, `StillMpeg4Main`, `StillStreamMain` |
| `80168cd4` | `AppImageProcessingModeToDeGammaIndex` | 112 | Texts: `** Invalid image processing mode for IPP Gamma u…`, `Failed assertion '%s' at line %d of '%s'.` | `Printf_B`, `__assfail` | `StillOnSetImageProcessing` |
| `80168d44` | `AppImageProcessingStillModeToGammaTableIndex` | 108 | Texts: `** Invalid still mode for IPP Gamma update`, `Failed assertion '%s' at line %d of '%s'.` | `Printf_B`, `__assfail` | `AppImageProcessingSetIppGammaContext`, `StillPreviewMain`, `StillOnSetImageProcessing`, `RecorderProc`, `StillMpeg4Main` +1 |
| `80168db0` | `AppImageProcessingGetGammaTable` | 44 | Data: `pvDeGammaTable` | — | `AppImageProcessingSetIppGammaContext` |
| `80168ddc` | `AppImageProcessingSetIppGammaContext` | 320 | Data: `ulStillNextGammaId`, `ulPrevMode.3`, `ulPrevGammaId.2` +1 | `AppImageProcessingStillModeToGammaTable…`, `AppImageProcessingGetGammaTable`, `PoolAllocEx`, `AppConvertIppGc2IpsGc`, `SensorSetGammaWithId` +1 | `StillOnModeStart`, `StillCaptureImageTuneIpp` |
| `80168f1c` | `AppImageSetGammaTable` | 56 | Data: `ulStillNextGammaId`, `pvDeGammaTable` | — | `StillOnSetImageProcessing` |
| `80168f54` | `AppGetImageProcessingFilterType` | 56 |  | — | `EditImageGetImageProcessing`, `EditImageSetImageProcessing`, `EditImageSetImageProcessingEnable`, `DirectIPGetIPData`, `StillOnGetImageProcessing` +2 |
| `80168f8c` | `AppGetImageProcessingFilterIndex` | 60 |  | — | `EditImageGetImageProcessing`, `EditImageSetImageProcessing`, `PreviewInit`, `DirectIPGetIPData`, `PreviewReleaseIQFilters` +3 |
| `80168fc8` | `AppImageProcessingIsFilterEnabled` | 136 | Data: `uiStillImageProcessingEnableTouched`, `uiStillImageProcessingEnable` | — | `AppImageProcessingLoadLscForAnrTableToS…`, `AppImageProcessingLoadLscForAnrTable` |
| `80169050` | `AppIpuHqImageProcessingIsFilterEnabled` | 136 | Data: `uiIpuHqImageProcessingEnableTouched`, `uiIpuHqImageProcessingEnable` | — | `CaptureOnFileCreate` |
| `801690d8` | `AppImageProcessingStillModeToLscForAnrTableIndex` | 184 | Texts: `** Invalid still mode for IPU-LSC update`, `Failed assertion '%s' at line %d of '%s'.`. Data: `uiStillImageProcessingEnableTouched` | `Printf_B`, `__assfail` | `AppImageProcessingLoadLscForAnrTableToS…`, `AppImageProcessingSetLscForAnrContext`, `StillPreviewMain`, `StillOnSetImageProcessing`, `StillOnSetImageProcessingEnable` +3 |
| `80169190` | `AppImageProcessingGetLscForAnrTableEntry` | 36 | Data: `pvLscTable` | — | `AppImageProcessingLscForAnrUpdate`, `AppImageProcessingLoadLscForAnrTableToS…`, `AppImageProcessingLoadLscForAnrTable`, `AppImageProcessingFreeLscForAnrTable` |
| `801691b4` | `AppImageProcessingLscForAnrUpdate` | 88 | Data: `ulPrevLscId` | `AppImageProcessingGetLscForAnrTableEntry` | `AppImageProcessingLoadLscForAnrTable` |
| `8016920c` | `AppImageProcessingLoadLscForAnrTableToSensor` | 296 | Data: `ulNextLscId`, `ulPrevLscId` | `AppImageProcessingStillModeToLscForAnrT…`, `AppImageProcessingGetLscForAnrTableEntry`, `AppImageProcessingIsFilterEnabled`, `SensorSetLscForAnrWithIdEnable`, `SensorSetLscForAnrWithId` | `StillStartMode` |
| `80169334` | `AppImageProcessingFreeLscForAnrTableEntry` | 96 | Data: `pvLscTable` | `PoolFreeEx` | `AppImageProcessingLoadLscForAnrTable`, `AppImageProcessingFreeLscForAnrTable`, `StillOnSetImageProcessing` |
| `80169394` | `AppImageProcessingLoadLscForAnrTable` | 700 | Data: `uiStillMode`, `txStillImgMutex`, `uiStillImageProcessingEnable` +3 | `AppImageProcessingIsFilterEnabled`, `AppImageProcessingLscForAnrUpdate`, `_tx_mutex_get`, `_tx_mutex_put`, `StillMpeg4ImgProcessUpdate` +3 | `StillPreviewMain`, `RecorderProc`, `StillStreamMain` |
| `80169650` | `AppImageProcessingFreeLscForAnrTable` | 200 | Data: `ulPrevLscId` | `AppImageProcessingGetLscForAnrTableEntry`, `AppImageProcessingFreeLscForAnrTableEnt…` | `StillPreviewMain`, `StillMpeg4Main`, `StillStreamMain` |
| `80169718` | `AppImageProcessingGetLscForAnrTable` | 36 | Data: `pvLscTable` | — | `AppImageProcessingSetLscForAnrContext` |
| `8016973c` | `AppImageProcessingSetLscForAnrContext` | 204 | Data: `ulNextLscId`, `ulPrevMode.1`, `ulPrevLscIdLocal.0` +1 | `AppImageProcessingStillModeToLscForAnrT…`, `AppImageProcessingGetLscForAnrTable`, `SensorSetLscForAnrWithId` | `StillOnModeStart`, `StillCaptureImageTuneIpp` |
| `80169808` | `AppImageSetLscForAnrTable` | 56 | Data: `ulNextLscId`, `pvLscTable` | — | `StillOnSetImageProcessing` |
| `80169840` | `AppImageProcessingSetDigitalAmplification` | 132 | Data: `uiStillImageProcessingEnable`, `uiStillMode`, `pvIppImageProcessing` +1 | `SensorSetAmplification` | `StillOnModeStart` |
| `801698c4` | `AppSetImageProcessingInputWindow` | 148 |  | `PoolAllocEx`, `ApsPipeSend` | `I43_SetImageProcessingInputWindow` |

## Between Zcam/Commands/AppImageProcessing.c and Zcam/Servers/Browse/Image/EditImage.c

2 functions, `80169958` to `801699bc`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80169958` | `EditImageDrc` | 100 |  | `DrcSetEnableZLightCallback`, `DrcProcessImage` | `BrowseOnEditImageDrc` |
| `801699bc` | `EditImageRotate` | 256 | Data: `uiBrowseImageFormat` | `ApsRotate444ImageInplace`, `BrowseImageUpdate`, `ApsRotateYUV422Image` | `BrowseOnEditImageRotate`, `BrowseOnEditImageRotatePreProcess`, `BrowseOnEditImageRotateDisplay` |

## Zcam/Servers/Browse/Image/EditImage.c

15 functions, `80169abc` to `8016c30c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80169abc` | `EditImageScale` | 752 | Texts: `Can't reallocate buffer to fit final image. Old …`, `psImageBuffer: %d %d %d %d %d %d 0x%X`. Data: `uiBrowseImageFormat`, `_libc_data` | `PoolAllocEx`, `StretchBltImage`, `ApsIsImageTightAlloc`, `ApsIsImageOverlappedBufferEnable`, `PoolFreeEx` +5 | `BrowseOnEditImageScale`, `BrowseOnEditImageSave`, `ApsEditMovieCreateThm` |
| `80169dac` | `EditImageCrop` | 476 | Data: `uiBrowseImageFormat` | `StretchBltImage`, `BrowseImageUpdate` | `BrowseOnEditImageCrop` |
| `80169f88` | `EditImageFlip` | 84 | Data: `uiBrowseImageFormat` | `ApsFlipFrameBuffer` | `BrowseOnEditImageFlip` |
| `80169fdc` | `EditImageLdc` | 36 | Short; only call is to `LdcProcessImage`. Data: `pvBrowseAppImageProcessing` | `LdcProcessImage` | `BrowseOnEditImageLdc` |
| `8016a000` | `EditImageThumbCreate` | 500 |  | `PoolAllocEx`, `ApsCleanYuvBuffer`, `StretchBltImage`, `PoolFreeEx` | `EditImageSave` |
| `8016a1f4` | `EditImageSave` | 3288 | Texts: `EditImage - %d %d %d %d`, `EditImageSave - Using compression ratio %d`, `EditImageSave - Estimated file size=%d` +7. Data: `ulAppMakerNoteSize`, `uiBrowseImageFormat`, `bEditImageCustomProcessing` +24 | `Printf_B`, `AppTiffGetDbHandle`, `AppMediaGetCurrentIdFunc`, `AppGetCurrentObject`, `ApsDcfGetFilePath` +26 | `BrowseOnEditImageSave` |
| `8016aecc` | `EditImageSaveThm` | 1220 | Texts: `THM`, `EditImageSave - Using compression ratio %d`, `EditImageSave - Estimated file size=%d` +4. Data: `uiBrowseImageFormat`, `uwJpegCutThreshold`, `uiStillImageCrIndex` | `Printf_B`, `ApsCmpGetScaleFactor`, `ApsCmpGetCodeSizeByCr`, `PoolAllocEx`, `AppTiffGetDbHandle` +11 | `ApsEditMovieCreateThm` |
| `8016b390` | `EditImageSetCsprFilter` | 132 | Data: `txBrowseImgMutex`, `uiBrowseImgProcessUpdate`, `psBrowseCsprFilter` | `_tx_mutex_get`, `PoolFreeEx`, `_tx_mutex_put` | `BrowseServer` |
| `8016b414` | `EditImageGetImageProcessing` | 288 | Data: `pvBrowseImageProcessing`, `pvBrowseAppImageProcessing`, `pvBrowseIpuHqImageProcessing` +1 | `AppGetImageProcessingFilterType`, `AppGetImageProcessingFilterIndex` | `BrowseServer` |
| `8016b534` | `EditImageSetImageProcessing` | 1068 | Data: `txBrowseImgMutex`, `uiBrowseImgProcessUpdate`, `ulBrowseImgProcessConf` +4 | `AppGetImageProcessingFilterType`, `AppGetImageProcessingFilterIndex`, `_tx_mutex_get`, `PoolFreeEx`, `_tx_mutex_put` +4 | `BrowseServer` |
| `8016b960` | `EditImageSetImageProcessingEnable` | 688 | Data: `txBrowseImgMutex`, `uiBrowseImgProcessUpdate`, `ulBrowseImgProcessConf` +2 | `AppGetImageProcessingFilterType`, `_tx_mutex_get`, `PoolFreeEx`, `_tx_mutex_put` | `BrowseServer` |
| `8016bc10` | `ImgProcessUpdate` | 1032 | Data: `txBrowseImgMutex`, `pvBrowseImageProcessing` | `_tx_mutex_get`, `PathSetImageProcConf`, `_tx_mutex_put`, `PathSetImageProcessing` | `EditImageRunPath` |
| `8016c018` | `ImgProcessUpdateHq` | 336 | Data: `txBrowseImgMutex`, `pvBrowseIpuHqImageProcessing` | `_tx_mutex_get`, `PathImageProcessingEnable`, `_tx_mutex_put`, `PathSetImageProcessing` | `EditImageRunPath` |
| `8016c168` | `EditImageRunPath` | 420 |  | `PathCreate`, `PathSetBufferById`, `ImgProcessUpdate`, `ImgProcessUpdateHq`, `PathSubmit` +6 | `EditImageProcessInPlaceFcInc`, `EditImageProcessInPlace` |
| `8016c30c` | `EditImageProcessInPlaceFcInc` | 912 |  | `PoolAllocEx`, `memcpy`, `EditImageRunPath`, `PoolFreeEx` | `EditImageProcess` |

## Between Zcam/Servers/Browse/Image/EditImage.c and Zcam/Servers/Browse/Common/BrowseCommon.c

23 functions, `8016c69c` to `8016cde4`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8016c69c` | `EditImageOverlappedBufferCopy` | 140 |  | `DmaBlockCopyBottomUp` | `EditImageProcessInPlace` |
| `8016c728` | `EditImageProcessInPlace` | 368 | Texts: `Invalid OverlappedBuffer!!!`. Data: `ulBrowseImgProcessConfHq`, `uiBrowseImgProcessUpdate`, `uiBrowseImgProcessUpdateHq` +1 | `ApsGetImageOverlappedOffsets`, `Printf_B`, `EditImageOverlappedBufferCopy`, `EditImageRunPath` | `EditImageProcess` |
| `8016c898` | `EditImageProcess` | 476 | Texts: `%s`, `EditImageProcess: Enable PRMID_PLAYBACK_OVERLAPP…`. Data: `bEditImageCustomProcessing`, `HceEditImageCustomPostProcessing`, `HceFdtaResultCb` | `AppGetDramBlockBuffer`, `ApsIsImageOverlappedBufferEnable`, `EditImageProcessInPlace`, `AppSetStatusInfo`, `AppSetStatusEvent` +5 | `BrowseServer` |
| `8016ca74` | `I43_PipLayerCreate` | 40 | Short; only call is to `AppPipLayerCreate` | `AppPipLayerCreate` | `Animation_Create`, `temp_code`, `Test_Init`, `CreateAngleShot`, `DrawJPG` |
| `8016ca9c` | `I43_PipLayerCustomCreate` | 32 | Short; only call is to `AppPipLayerCustomCreate` | `AppPipLayerCustomCreate` | — |
| `8016cabc` | `I43_PipLayerDestroy` | 32 | Short; only call is to `AppPipLayerDestroy` | `AppPipLayerDestroy` | `temp_code`, `Animation_Destory_Normal`, `Animation_Destory_Fast`, `DestroyAngleshot`, `DestroyBG` |
| `8016cadc` | `I43_PipLayerShow` | 36 | Short; only call is to `AppPipLayerShow` | `AppPipLayerShow` | `Animation_Show`, `Animation_Create`, `temp_code`, `Animation_Destory_Normal`, `Animation_Destory_Fast` +6 |
| `8016cb00` | `I43_PipSetAttrib` | 56 |  | `AppPipSetAttrib` | `Animation_Create`, `temp_code`, `Test_Init`, `SetCaptureEffectAngleShot`, `CreateAngleShot` +1 |
| `8016cb38` | `I43_PipModeActivate` | 32 | Short; only call is to `AppPipModeActivate` | `AppPipModeActivate` | `Animation_Show`, `Animation_Pause`, `temp_code`, `Animation_Destory_Normal`, `Animation_Destory_Fast` +8 |
| `8016cb58` | `I43_PipAddPhotoFrame` | 44 | Short; only call is to `AppPipAddPhotoFrame` | `AppPipAddPhotoFrame` | `MonitorPhotoFrame`, `MonitorPframe` |
| `8016cb84` | `I43_PipSetPhotoFrameGeometry` | 40 | Short; only call is to `AppPipSetPhotoFrameGeometry` | `AppPipSetPhotoFrameGeometry` | `MonitorPfWindow` |
| `8016cbac` | `I43_PipUtilityLayerRender` | 40 | Short; only call is to `AppPipUtilityLayerRender` | `AppPipUtilityLayerRender` | `SlideEffect_ZoomResize`, `SlideEffect_DrawSlideImage`, `SlideEffect_DrawRotate`, `SlideShow_EffectDraw` |
| `8016cbd4` | `I43_PipUtilityEffectCreateAndRender` | 40 | Short; only call is to `AppPipUtilityEffectCreateAndRender` | `AppPipUtilityEffectCreateAndRender` | — |
| `8016cbfc` | `I43_PipUtilityEffectStepAndRender` | 40 | Short; only call is to `AppPipUtilityEffectStepAndRender` | `AppPipUtilityEffectStepAndRender` | — |
| `8016cc24` | `I43_PipUtilityEffectDestroy` | 32 | Short; only call is to `AppPipLayerDestroy` | `AppPipLayerDestroy` | — |
| `8016cc44` | `I43_ConfigButtonDrvEx` | 36 | Short; only call is to `AppButtonConfig` | `AppButtonConfig` | `Btn_ConfigFExtGPIOButtonDrv`, `Btn_ConfigPWMButtonDrv`, `Btn_ConfigUARTButtonDrv`, `ConfigButtonRepeatDelay`, `ButtonInit` |
| `8016cc68` | `I43_ButtonEnable` | 40 | Short; only call is to `AppButtonConfig` | `AppButtonConfig` | `Hce_ButtonEnable` |
| `8016cc90` | `ApsPipHceCallback` | 120 | Calls through a pointer | `HcePipEffectCustomHwDraw` | via pointer: `ApsPipInit` |
| `8016cd08` | `ApsPipHostPost` | 72 |  | `HostPostMessage` | via pointer: `ApsPipInit` |
| `8016cd50` | `ApsPipSetStatusEvent` | 12 | Short; only call is to `AppSetStatusEvent` | `AppSetStatusEvent` | via pointer: `ApsPipInit` |
| `8016cd5c` | `ApsPipInvertThesholdPolarity` | 16 | Data: `bPhotoFrameThresholdPolarity` | — | via pointer: `ApsPipInit` |
| `8016cd6c` | `ApsPipInit` | 120 | Data: `hAppGrFont`, `hdcAppGr` | `PipInit` | `AppInit` |
| `8016cde4` | `BrowseReduceHighResolution` | 232 |  | `DisplayGetCaps` | `BrowseIndexDisplayScreen` |

## Zcam/Servers/Browse/Common/BrowseCommon.c

1 function, `8016cecc` to `8016cecc`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8016cecc` | `BrowseGetMovieHandle` | 120 | Texts: `Unsupported option`. Data: `uiBrowseMode` | `OsSysHaltEx`, `BrowseMpeg4GetMovieHandle` | `ApsEditMovieRetreaveChapterList` |

## Between Zcam/Servers/Browse/Common/BrowseCommon.c and Zcam/Api/ApiSensor.c

32 functions, `8016cf44` to `8016e464`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8016cf44` | `AeCalculateLumaPercentThreshold` | 188 | Data: `sAe`, `uwAeHistogramSampleCount`, `uwAeHistogram` +1 | `Printf_B` | `AeProcessFrame` |
| `8016d000` | `AeCalculateWall` | 544 | Data: `sAe`, `uiAeRegionSum`, `uiAeRegionCount` +6 | `memset`, `Printf_B` | `AeProcessFrame` |
| `8016d220` | `AeGetConvergeThreshold` | 12 | Returns `uiConvergeThreshold` | — | `AeCalculateEvStep` |
| `8016d22c` | `AeCalculateEvStep` | 644 | Data: `sAe`, `iAeStepThreshold`, `wAeEvStep` +2 | `AeGetConvergeThreshold`, `Log2` | `AeProcessFrame` |
| `8016d4b0` | `AeVerdict` | 572 | Data: `sAe`, `wAeEvStep` | `HostPostMessage`, `AppSetStatusEvent`, `SensorStrobeEnable` | `AeProcessFrame` |
| `8016d6ec` | `AeProcessFrame` | 148 | Data: `uiAeWall`, `uiAeThreshold` | `AeCalculateWall`, `AeCalculateLumaPercentThreshold`, `AeCalculateEvStep`, `AeVerdict` | `AePreviewProcess` |
| `8016d780` | `AeSetConvergeThreshold` | 12 | Sets `uiConvergeThreshold` | — | `AppSetParamLong` |
| `8016d78c` | `AeGetWallBeforeGamma` | 12 | Returns `uiWallBeforeGamma` | — | `AppGetParamLong` |
| `8016d798` | `AfInit` | 280 | Texts: `A:\AF.BIN`, `F.BIN`. Data: `sAf`, `bForceAfsMechanism`, `byForceAfsRoiMode` | `HceGetResourceTable`, `memset`, `AppResourceRead`, `StatisticsUseAfs`, `StatisticsRegisterProcessFuncCapture` +1 | `StillOnInit` |
| `8016d8b0` | `AfStatPreviewOpen` | 156 | Data: `sAf`, `hAfStat` | `SensorSetAfmWindow`, `StatisticsAfSetThresholds`, `StatisticsAfSetMode`, `StatisticsOpen` | `StillAfMain`, `StatisticsAf` |
| `8016d94c` | `AfStatPreviewClose` | 12 | Short; only call is to `StatisticsClose`. Data: `hAfStat` | `StatisticsClose` | `StillAfMain`, `StatisticsAf` |
| `8016d958` | `AfStatGetSampleLine` | 280 | Data: `uiAfLinesReady`, `hAfStat`, `uiAfStatSubWindowsY` | `StatisticsRead`, `StatisticsGetCaps`, `SensorClearEvent` | `DspDrv_Zoran_Get_AfStat`, `AfStatProcessFrame` |
| `8016da70` | `AfStatProcessFrame` | 344 | Data: `pbyAfStatBuffer` | `AfStatGetSampleLine` | `AfStatPreviewProcess` |
| `8016dbc8` | `AfStatPreviewProcess` | 332 | Texts: `f - %d (%d)`. Data: `uiAfStatSubWindowsX`, `uiAfStatSubWindowsY`, `pbyAfStatBuffer` +5 | `AfStatProcessFrame`, `SensorGetCurrentFrame`, `AfStatOpenProcessFrame`, `StatisticsRelease`, `HostPostMessage` +2 | `StillAfMain`, `StillAaaMain`, `StatisticsAf` |
| `8016dd14` | `AfStatGetSampleLineCapture` | 336 | Data: `uiAfLinesReady`, `hAfStat`, `uiAfStatSubWindowsY` +1 | `StatisticsRead`, `StatisticsGetCaps`, `SensorClearEvent` | `AfStatOpenProcessFrameCapture` |
| `8016de64` | `AfStatSetRequestedDimensions` | 156 | Data: `sAf` | `SensorSetAfmWindow` | `AppConfigSubWindowsAF`, `AppAfSubWindowsSetDimensions` |
| `8016df00` | `AfSetMode` | 60 | Data: `sAf` | `StatisticsAfSetMode` | `AppConfigSubWindowsAF`, `AppAfSetMode` |
| `8016df3c` | `AfStatSetNoise` | 28 | Data: `sAf` | — | `AppConfigSubWindowsAF` |
| `8016df58` | `AfStatSetThresholds` | 8 | Empty: does nothing | — | `AppConfigSubWindowsAF` |
| `8016df60` | `AfStatGetEdges` | 80 | Data: `uiAfStatSubWindowsX`, `uiAfStatSubWindowsY`, `pbyAfStatTempBuffer` | — | `AppAfStatGetEdges` |
| `8016dfb0` | `AfWinSetDimensions` | 132 | Data: `bForceAfsMechanism`, `sAf`, `byForceAfsRoiMode` | `SensorSetAfsWindow` | `AppAfWinSetDimensions` |
| `8016e034` | `AfSetThresholds` | 72 | Data: `bForceAfsMechanism`, `sAf` | `StatisticsAfSetThresholds` | `AppAfSetThresholds` |
| `8016e07c` | `AfWinGetEdgeValues` | 72 | Data: `ulAfWinEdgeX2`, `ulAfWinEdgeY2`, `ulAfWinEdgeX4` | — | `AppAfWinGetValues` |
| `8016e0c4` | `AfWinOpen` | 256 | Data: `bForceAfsMechanism`, `sAf`, `ulAfWinEdgeX2` +4 | `SensorSetAfsWindow`, `StatisticsAfSetThresholds`, `StatisticsAfSetMode`, `StatisticsOpen` | — |
| `8016e1c4` | `AfWinPreviewProcess` | 348 | Texts: `fs - %05d (%d) : %010d %010d %010d`. Data: `bStatDebug`, `pbyAfWinBuffer`, `hAfWin` +3 | `StatisticsRead`, `StatisticsGetCaps`, `SensorClearEvent`, `Printf_B`, `StatisticsRelease` +2 | `StatisticsAf` |
| `8016e320` | `AfWinClose` | 12 | Short; only call is to `StatisticsClose`. Data: `hAfWin` | `StatisticsClose` | — |
| `8016e32c` | `AfCaptureProcessFrame` | 152 | Data: `uiAfStatSubWindowsX`, `uiAfStatSubWindowsY`, `uiAfLinesReady` | `SensorGetCurrentFrame`, `AfStatOpenProcessFrameCapture` | via pointer: `AfInit` |
| `8016e3c4` | `I43_SetPreviewExposure` | 40 | Short; only call is to `AppSetExposure` | `AppSetExposure` | `MonitorExposureManual` |
| `8016e3ec` | `I43_SetPreviewAgc` | 40 | Short; only call is to `AppSetExposure` | `AppSetExposure` | — |
| `8016e414` | `I43_SetCaptureExposure` | 40 | Short; only call is to `AppSetExposure` | `AppSetExposure` | — |
| `8016e43c` | `I43_SetCaptureAgc` | 40 | Short; only call is to `AppSetExposure` | `AppSetExposure` | — |
| `8016e464` | `I43_ConfigAEParams` | 40 | Short; only call is to `AppConfigAeParams` | `AppConfigAeParams` | `HceSensorInit`, `MonitorAeConfig` |

## Zcam/Api/ApiSensor.c

16 functions, `8016e48c` to `8016e7fc`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8016e48c` | `I43_SetCCD` | 152 | Data: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppSetCcd`, `OsSysHaltEx` | — |
| `8016e524` | `I43_GetPreviewExposure` | 48 | Short; only call is to `AppGetExposure` | `AppGetExposure` | `MonitorExposureManual` |
| `8016e554` | `I43_GetPreviewAgc` | 48 | Short; only call is to `AppGetExposure` | `AppGetExposure` | — |
| `8016e584` | `I43_GetCaptureExposure` | 48 | Short; only call is to `AppGetExposure` | `AppGetExposure` | — |
| `8016e5b4` | `I43_GetCaptureAgc` | 48 | Short; only call is to `AppGetExposure` | `AppGetExposure` | — |
| `8016e5e4` | `I43_SetPreviewExposureLimits` | 56 |  | `AppSetExpLimits` | — |
| `8016e61c` | `I43_SetCaptureExposureLimits` | 64 |  | `AppSetExpLimits` | — |
| `8016e65c` | `I43_SetAWBSpeed` | 8 | Always returns 0 | — | — |
| `8016e664` | `I43_SetAWBCTC` | 32 | Short; only call is to `AppSetAwbCtc` | `AppSetAwbCtc` | — |
| `8016e684` | `I43_LoadAwbCtLut` | 32 | Short; only call is to `AppSetAwbCtLut` | `AppSetAwbCtLut` | — |
| `8016e6a4` | `I43_SetAWBWeightLUTs` | 120 | Data: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppSetAwbWeightLuts`, `OsSysHaltEx` | — |
| `8016e71c` | `I43_SetSensorWindow` | 56 |  | `AppSetSensorWindow` | `SensorConfigCapture`, `SensorConfigView`, `SdiConfigVideo`, `AeHWSetSensorWindow`, `AeHWLDCCropSensorConfigforLSC` +1 |
| `8016e754` | `I43_GetSensorWindow` | 84 |  | `AppGetSensorWindow` | — |
| `8016e7a8` | `I43_SetStatisticsPattern` | 40 | Short; only call is to `AppSetStatisticsPattern` | `AppSetStatisticsPattern` | `AeHWSetStatisticsPattern`, `DspDrv_Set_AfResrc_Reback`, `DspDrv_Set_AfResrc`, `HceMain`, `Adj_IRCheck_Capture` +38 |
| `8016e7d0` | `I43_SensorShutterConfig` | 44 | Short; only call is to `SensorShutterConfig` | `SensorShutterConfig` | `AeHWSetShutterConfig` |
| `8016e7fc` | `I43_SetCustomExposure` | 188 | Data: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppSetCustomExposure`, `OsSysHaltEx` | — |

## Between Zcam/Api/ApiSensor.c and Zcam/Servers/Browse/Index/Index.c

4 functions, `8016e8b8` to `8016ea64`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8016e8b8` | `I43_ConfigSensorInterface` | 32 | Short; only call is to `AppSensorInterfaceConfig` | `AppSensorInterfaceConfig` | — |
| `8016e8d8` | `IndexGetLockedObjectsNumber` | 176 |  | `AppDcfGetCurrentHandle`, `DcfGetRootHandle`, `DcfGetInfo`, `AppDcfGetObjectInfo` | `IndexDrawScreen`, `BrowseIndexShift` |
| `8016e988` | `IndexGetDcfIndexByIndex` | 220 | Data: `sIndexCfg` | `AppDcfGetCurrentHandle`, `DcfGetRootHandle`, `DcfGetInfo`, `AppDcfGetObjectInfo` | `IndexDrawObject`, `BrowseIndexShift`, `BrowseIndexGetFirst` |
| `8016ea64` | `IndexGetIndexByDcfIndex` | 232 | Data: `sIndexCfg` | `AppDcfGetCurrentHandle`, `DcfGetRootHandle`, `DcfGetInfo`, `AppDcfGetObjectInfo` | `IndexDrawScreen`, `BrowseIndexSelectCurrentObject` |

## Zcam/Servers/Browse/Index/Index.c

10 functions, `8016eb4c` to `80170520`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8016eb4c` | `IndexDrawObject` | 2240 | Texts: `ConvertImgProcStructToPathParam()`. Data: `sIndexCfg`, `puwIndexStatusArray`, `acIndexErrorFilePicturePath` +4 | `IndexGetDcfIndexByIndex`, `AppDcfGetObjectInfo`, `ApsLoadObject`, `AppSetStatusInfo`, `PoolFreeEx` +12 | `IndexSelect`, `IndexDrawScreen` |
| `8016f40c` | `IndexSelect` | 604 | Data: `sIndexCfg`, `hIndexDc`, `uiIndexFirstObj` +1 | `GdiSetBorder`, `GdiSetRect`, `GdiOffsetRect`, `GdiGetDisplayMemoryBuffer`, `GdiGetRectWidth` +6 | `IndexDrawScreen`, `BrowseIndexSelectCurrentObject` |
| `8016f668` | `BrowseIndexDisplayScreen` | 1080 | Data: `hIndexDc`, `rcIndexScreen`, `uiIndexFbCurrent` +6 | `LayerGetHandle`, `_tx_mutex_get`, `GdiGetDisplayMemoryBuffer`, `GdiGetRectWidth`, `GdiGetRectHeight` +14 | `IndexDrawScreen`, `BrowseIndexSelectCurrentObject`, `BrowseIndexDoPip`, `BrowseOnDisplayWindow` |
| `8016faa0` | `IndexDrawScreen` | 1652 | Data: `sIndexCfg`, `puwIndexStatusArray`, `hIndexDc` +4 | `AppSetStatusMode`, `HostPostMessage`, `memset`, `AppDcfGetCurrentHandle`, `DcfGetRootHandle` +22 | `BrowseIndexSelectCurrentObject`, `BrowseIndexStart` |
| `80170114` | `BrowseIndexSelectCurrentObject` | 160 | Data: `uiIndexSelectedObj`, `uiIndexFirstObj`, `uiIndexLastObj` | `IndexSelect`, `AppGetCurrentObject`, `IndexGetIndexByDcfIndex`, `IndexDrawScreen`, `BrowseIndexDisplayScreen` | `BrowseIndexShift`, `BrowseOnIndexSetCurrentImage` |
| `801701b4` | `BrowseIndexShift` | 252 | Data: `sIndexCfg`, `uiIndexSelectedObj` | `AppDcfGetCurrentHandle`, `DcfGetRootHandle`, `DcfGetInfo`, `IndexGetDcfIndexByIndex`, `AppMediaGetCurrentIdFunc` +5 | `BrowseOnIndexShift` |
| `801702b0` | `BrowseIndexConfig` | 80 | Data: `sIndexCfg` | — | `BrowseOnIndexConfig` |
| `80170300` | `BrowseIndexGetFirst` | 12 | Short; only call is to `IndexGetDcfIndexByIndex`. Data: `uiIndexFirstObj` | `IndexGetDcfIndexByIndex` | `BrowseOnIndexQuery`, `BrowseOnIndexGetFirst` |
| `8017030c` | `BrowseIndexStart` | 532 | Data: `uiBrowseMode`, `sDcYuv`, `sIndexCfg` +4 | `IndexDrawScreen`, `GdiCreateDisplayContextEx`, `GdiCreateCompatibleBitmapEx`, `DisplayGetCaps`, `PoolAllocEx` +1 | `BrowseStartMode` |
| `80170520` | `BrowseIndexEnd` | 236 | Texts: `BrowseIndexEnd`. Data: `ptxIndexPip`, `hIndexDc`, `pbyIndexFb` +2 | `Printf_B`, `LayerGetHandle`, `LayerShow`, `GdiDeleteDisplayContext`, `PoolFreeEx` +2 | `BrowseEndMode` |
