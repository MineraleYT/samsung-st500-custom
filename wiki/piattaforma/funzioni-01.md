# Servizi della piattaforma Zoran: funzioni, parte 1 di 4

[Inizio](../README.md) · [Servizi della piattaforma Zoran](README.md) · [successiva](funzioni-02.md)

## Zcam/Zprimary/Commands/AppGeneralPrimary.c

1 funzioni, da `8004aca4` a `8004aca4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8004aca4` | `AppConvertClockValue` | 648 | Testi: `Failed assertion '%s' at line %d of '%s'.`, `time != (time_t)0xFFFFFFFF`. Dati: `mon_lengths.0`, `year_lengths.1` | `RtcGetBaseYear`, `__assfail` | `AppSetClock`, `AppSetRtcWakeUpTime`, `AppSetRtcMaxClock` |

## Tra Zcam/Zprimary/Commands/AppGeneralPrimary.c e Zcam/Zprimary/Commands/HceDirectPrimary.c

24 funzioni, da `8004af2c` a `8004b7bc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8004af2c` | `AppSetClock` | 64 |  | `AppConvertClockValue`, `RtcSetUserTime` | `I43_SetClock`, `OnSetClock` |
| `8004af6c` | `AppSetClockDelta` | 32 | Breve; unica chiamata a `RtcSetDelta` | `RtcSetDelta` | `I43_SetClockDelta` |
| `8004af8c` | `AppGetClock` | 264 |  | `RtcGetUserTime`, `gmtime`, `RtcGetBaseYear` | `I43_GetClock`, `ApsWavPrepareRiffFile`, `ApsAviOpenFileWrite`, `ApsExifCreateJpeg`, `ApsExifCreateTiff` +1 |
| `8004b094` | `AppGetClockDelta` | 52 |  | `RtcGetDelta` | `I43_GetClockDelta` |
| `8004b0c8` | `AppSetRtcWakeUpTime` | 68 |  | `AppConvertClockValue`, `RtcSetTimeOut` | — |
| `8004b10c` | `AppGetRtcWakeUpTime` | 336 |  | `RtcGetTimeOut`, `gmtime`, `RtcGetBaseYear` | — |
| `8004b25c` | `AppSetRtcWakeUpFlag` | 28 | Breve; unica chiamata a `RtcSetWakeUp` | `RtcSetWakeUp` | — |
| `8004b278` | `I43_SetClock` | 72 | Testi: `I43_SetClock` | `AppSetClock`, `Printf_B` | `Adj_SaveDefocus`, `PM_RTCCheckByManual`, `TM_ResetToFactory`, `HCE_CheckTime`, `HCE_SetupTestConstructor` +2 |
| `8004b2c0` | `I43_SetClockDelta` | 32 | Breve; unica chiamata a `AppSetClockDelta` | `AppSetClockDelta` | — |
| `8004b2e0` | `I43_GetClock` | 52 |  | `AppGetClock` | `LogFile_Type_Config`, `LogFile_Type_PowerOff`, `LogFile_Type_Booting`, `LogFile_Type_Mode`, `LogFile_Type_Record_Start` +19 |
| `8004b314` | `I43_GetClockDelta` | 32 | Breve; unica chiamata a `AppGetClockDelta` | `AppGetClockDelta` | — |
| `8004b334` | `I43_EnableISSPUBlock` | 32 | Breve; unica chiamata a `AppEnableIsspuBlock` | `AppEnableIsspuBlock` | — |
| `8004b354` | `DirectMotorConfig` | 32 | Breve; unica chiamata a `MotorConfig` | `MotorConfig` | `LCD_Backlight_Duty_Set`, `AeSetGpioMShutterOpen`, `AeSetGpioMShutterClose`, `ChargingStroboSet` |
| `8004b374` | `DirectMotorSet` | 100 |  | `MotorGetStatus`, `MotorSet` | `LCD_Backlight_Duty_Set`, `AeSetGpioMShutterOpen`, `AeSetGpioMShutterClose`, `ChargingStroboSet` |
| `8004b3d8` | `DirectMotorGo` | 176 |  | `MotorGetStatus`, `_tx_thread_interrupt_control`, `MotorGo`, `MotorNotifyHce` | `LCD_Backlight_Duty_Set`, `AeSetGpioMShutterOpen`, `AeSetGpioMShutterClose`, `ChargingStroboSet` |
| `8004b488` | `DirectMotorWait` | 28 | Breve; unica chiamata a `MotorWaitEvent` | `MotorWaitEvent` | `LCD_Backlight_Duty_Set`, `AeSetGpioMShutterOpen`, `AeSetGpioMShutterClose`, `ChargingStroboSet` |
| `8004b4a4` | `DirectMotorStop` | 28 | Breve; unica chiamata a `MotorStop` | `MotorStop` | `AeDirectMotorStop`, `CaptureImageContinuous`, `LCD_Backlight_Duty_Free`, `Flash_StopCharging` |
| `8004b4c0` | `DirectMotorGetAttributes` | 48 | Breve; unica chiamata a `MotorGetTransactionCounter` | `MotorGetTransactionCounter` | — |
| `8004b4f0` | `DirectGetMediaParam` | 120 |  | `AppGetMediaParamsNand`, `AppGetMediaParamsOneNand`, `AppGetMediaParamsLbaNand` | `NAND_ReadBlock`, `NAND_WriteBlock`, `NAND_ReadBlock_Test`, `NAND_IF_ReadPage`, `NAND_IF_WritePage` |
| `8004b568` | `DirectMediaAccess` | 252 | Chiama tramite puntatore | `AppMediaDirectAccess` | `NAND_MarkBadBlock`, `NAND_CheckBlockOk`, `NAND_EraseBlock`, `SubNandRead_Block`, `SubNandWrite_Block` +2 |
| `8004b664` | `DirectCreateMediaHandle` | 72 |  | `AppCreateMediaHandleNand`, `AppCreateMediaHandleOneNand`, `AppCreateMediaHandleLbaNand` | `NAND_ReadBlock`, `NAND_WriteBlock`, `NAND_ReadBlock_Test`, `NAND_IF_ReadPage`, `NAND_IF_WritePage` |
| `8004b6ac` | `DirectDestroyMediaHandle` | 32 | Breve; unica chiamata a `AppDestroyMediaHandle` | `AppDestroyMediaHandle` | `NAND_ReadBlock`, `NAND_WriteBlock`, `NAND_ReadBlock_Test`, `NAND_IF_ReadPage`, `NAND_IF_WritePage` |
| `8004b6cc` | `DirectFastBootDisplayInit` | 240 |  | `AppGetDisplayId`, `DisplayOff`, `DisplayGetHandle`, `DisplayOn` | — |
| `8004b7bc` | `DirectFastBootLogoDrawEx` | 296 |  | `LayerGetHandle`, `DisplayGetCaps`, `LayerHold`, `LayerSetFrameBuffer`, `LayerShow` +2 | `DirectFastBootLogoDraw` |

## Zcam/Zprimary/Commands/HceDirectPrimary.c

23 funzioni, da `8004b8e4` a `8004c164`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8004b8e4` | `DirectFastBootLogoDrawEx2` | 348 | Testi: `Logo geometry should be divisible by 2!` | `OsSysHaltEx`, `LayerGetHandle`, `LayerHold`, `LayerSetFrameBuffer`, `LayerMove` +3 | — |
| `8004ba40` | `DirectFastBootLogoRelease` | 164 |  | `PoolFreeEx`, `LayerGetHandle`, `LayerHold`, `LayerShow`, `LayerRelease` +1 | — |
| `8004bae4` | `DirectDDEGammaLoad` | 16 | Breve; unica chiamata a `DisplaySetCaps` | `DisplaySetCaps` | — |
| `8004baf4` | `DirectPoolAllocEx` | 36 | Breve; unica chiamata a `PoolAllocEx` | `PoolAllocEx` | `OIS_Download`, `NAND_ReadBlock`, `SubNandWrite_Block`, `NAND_WriteBlock`, `NAND_ReadBlock_Test` +80 |
| `8004bb18` | `DirectPoolReallocEx` | 52 |  | `PoolReallocEx` | — |
| `8004bb4c` | `DirectPoolFreeEx` | 44 | Breve; unica chiamata a `PoolFreeEx` | `PoolFreeEx` | `OIS_Download`, `NAND_ReadBlock`, `SubNandWrite_Block`, `NAND_WriteBlock`, `NAND_ReadBlock_Test` +85 |
| `8004bb78` | `DirectPoolCreateTypeEx` | 268 | Testi: `DirectPoolCreateTypeEx(): Pool Type is not suppo…` | `OsSysHaltEx`, `PoolCreateEx` | `DirectPoolCreateEx` |
| `8004bc84` | `DirectPoolCreateEx` | 16 | Breve; unica chiamata a `DirectPoolCreateTypeEx` | `DirectPoolCreateTypeEx` | `InitPreBootProc1`, `memory_alloc` |
| `8004bc94` | `ParsePuPdTable` | 64 |  | — | `HceDirectInitPins` |
| `8004bcd4` | `HceDirectInitPins` | 288 |  | `ParsePuPdTable`, `GpioWritePuPdGroups`, `GpioWritePuPdPins` | — |
| `8004bdf4` | `HceDirectModPuPdGroupRegister` | 180 | Testi: `Incorrect Pin Value` | `GpioReadPuPdGroups`, `GpioWritePuPdGroups`, `OsSysHaltEx` | — |
| `8004bea8` | `HceDirectModPuPdPinRegister` | 276 | Testi: `Incorrect Pin Value` | `GpioReadPuPdPins`, `GpioWritePuPdPins`, `OsSysHaltEx` | `S_InitializeGPIO`, `TSP_I2C_GPIO_Init` |
| `8004bfbc` | `DirectPwmTimerConfig` | 28 | Breve; unica chiamata a `PwmTimerConfig` | `PwmTimerConfig` | `OIS_Init`, `OIS_Booting_PWMHandler`, `AfZoomDrv_EnableZoomErrChk_ISR`, `AeHWMShutAdjPWMInit`, `AeHWMShutAdjPWMSet` +4 |
| `8004bfd8` | `DirectPwmTimerAdd` | 32 | Breve; unica chiamata a `PwmTimerAdd` | `PwmTimerAdd` | — |
| `8004bff8` | `DirectPwmTimerAddEx` | 32 | Breve; unica chiamata a `PwmTimerAdd` | `PwmTimerAdd` | `OIS_Init`, `OIS_Booting_PWMHandler`, `AfZoomDrv_EnableZoomErrChk_ISR`, `AeHWMShutAdjPWMInit`, `AeHWMShutAdjPWMSet` +4 |
| `8004c018` | `DirectPwmTimerStop` | 8 | Breve; unica chiamata a `PwmTimerStop` | `PwmTimerStop` | `OIS_Booting_PWMHandler`, `AfZoomDrv_DisableZoomErrChk_ISR`, `AeHWMShutAdjPWMInit`, `AeHWMShutAdjPWMSet`, `FirmwareUpgrade` +4 |
| `8004c020` | `DirectPwmTimerExecuteSeq` | 104 |  | `PwmTimerExecuteSeq`, `SensorShutterSetPwmTimerCapInt` | `AeHWMShutAdjPWMInit`, `AeHWMShutAdjPWMStart` |
| `8004c088` | `DirectPwmConfigCounter` | 28 | Breve; unica chiamata a `AppPwmConfigCounter` | `AppPwmConfigCounter` | — |
| `8004c0a4` | `DirectPwmSetCounter` | 28 | Breve; unica chiamata a `AppPwmSetCounter` | `AppPwmSetCounter` | — |
| `8004c0c0` | `DirectUsbIsConnected` | 108 |  | `CguUnitSetEnabled` | `InitPreBootProc1`, `IsUsbConnected`, `LogFile_Type_ForBootingParam`, `S_UpgradeFW` |
| `8004c12c` | `DirectAdcUnitEnable` | 28 | Breve; unica chiamata a `AdcUnitEnable` | `AdcUnitEnable` | — |
| `8004c148` | `DirectPwrcGetPowerOnSource` | 28 | Breve; unica chiamata a `PwrcGetPowerOnSource` | `PwrcGetPowerOnSource` | — |
| `8004c164` | `DirectAudioPlayBuffer` | 416 | Testi: `Cannot open audio!`, `Audio error!` | `AppGetAudioCompressionType`, `AudioSetVolume`, `AudioSetAttribute`, `AudioOpen`, `AudioPlay` +4 | — |

## Tra Zcam/Zprimary/Commands/HceDirectPrimary.c e Zcam/Zprimary/Commands/AppParam.c

4 funzioni, da `8004c304` a `8004c38c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8004c304` | `LowBatteryHandler` | 12 | Breve; unica chiamata a `HostPostMessage` | `HostPostMessage` | via puntatore: `ApsPowerInit` |
| `8004c310` | `ApsPowerInit` | 68 | Dati: `sIsr` | `_tx_isr_register`, `_tx_isr_unmask` | `AppInit` |
| `8004c354` | `ApsPowerOff` | 56 |  | `_tx_thread_interrupt_control`, `RtcPowerOff`, `PowerOff` | `I43_PowerOff`, `OnPowerOff` |
| `8004c38c` | `AppSensorPreInit` | 32 | Breve; unica chiamata a `SensorPreInit` | `SensorPreInit` | `AppInitSensorProc` |

## Zcam/Zprimary/Commands/AppParam.c

6 funzioni, da `8004c3ac` a `80050674`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8004c3ac` | `AppSetParamLong` | 9956 | Testi: `Error: Not supported bits per pixel!`, `Enable Custom Sensor`, `Error: Sensor driver does not support this …` +12. Dati: `guiAppMaxFileSizeInK`, `bResetFileNumberingMode`, `uiMaxNumberFilesInFolder` +134 | `SensorSetCaps`, `Printf_B`, `CProfileSetAttrib`, `CaptureSetCaps`, `BrowseAudioDumpInit` +128 | `AppSetParam`, `AppSetParamArray`, `I43_SetParamLong`, `OnSetParamLong` |
| `8004ea90` | `AppSetParam` | 32 | Breve; unica chiamata a `AppSetParamLong` | `AppSetParamLong` | `AppSetParamArray`, `I43_SetParam`, `PreviewInit`, `OnSetParam` |
| `8004eab0` | `AppGetParamLong` | 4716 | Dati: `uiDefPixHighThresh`, `uiMaxNumOfDefPix`, `sAwb` +42 | `AppBootIsCopReady`, `AdcReadDirect`, `CaptureGetCaps`, `AppGpioXlGetInitial`, `AppDpofGetAndResetError` +43 | `AppGetParam`, `AppGetParamArray`, `I43_GetParamLong`, `OnGetParamLong` |
| `8004fd1c` | `AppGetParam` | 32 | Breve; unica chiamata a `AppGetParamLong` | `AppGetParamLong` | `AppGetParamArray`, `I43_GetParam`, `AppFoFileCopy`, `FileOperation`, `AppUartLibWrite` +3 |
| `8004fd3c` | `AppSetParamArray` | 2360 | Dati: `sAeTables`, `szAccessFileName`, `acIndexErrorFilePicturePath` +9 | `memcpy`, `MovieGetCaps`, `PoolFreeEx`, `MovieSetCaps`, `AppDpsSetStringIfEnabled` +16 | `I43_SetParamArray`, `OnSetParamArray` |
| `80050674` | `AppGetParamArray` | 1424 | Testi: `Error getting CID info. pfxSdInfo = %x, uwSize =…`. Dati: `uwAeRegionAverage`, `AppReadI2cBurst`, `szAccessFileName` +2 | `memcpy`, `AppGetParamLong`, `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `DcfGetRootHandle` +11 | `I43_GetParamArray`, `OnGetParamArray` |

## Tra Zcam/Zprimary/Commands/AppParam.c e Zcam/Zprimary/Commands/AppMediaPrimary.c

3 funzioni, da `80050c04` a `80050d0c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80050c04` | `AppGetCoachVersion` | 156 |  | `READ_HW_VER_C10`, `IpGetVersion`, `HceGetVersion` | `PowerStateParse`, `AppPrintVersion`, `AppInitVersion`, `I43_GetCOACHVersion`, `IPC_SaveDebugInfo` +3 |
| `80050ca0` | `AppGetPerforceChange` | 108 | Testi: `$Change: 84673 $`, `84673 $` | `strlen` | `AppPrintVersion` |
| `80050d0c` | `AppMediaGetDriverFunction` | 432 | Testi: `Unsupported media.` | `Printf_B` | `AppFbLoader`, `AppMediaDriverInit`, `GetFastBootResourceMedia`, `AppMediaRegister`, `AppGetMediaUniqueId` +5 |

## Zcam/Zprimary/Commands/AppMediaPrimary.c

1 funzioni, da `80050ebc` a `80050ebc`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80050ebc` | `AppGetExtMediaInfoBuffer` | 208 |  | `PoolCallocEx` | `AppPreInit` |

## Tra Zcam/Zprimary/Commands/AppMediaPrimary.c e Zcam/Zprimary/Commands/AppPrimary.c

30 funzioni, da `80050f8c` a `80051724`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80050f8c` | `AppSetNandEccMode` | 8 | Breve; unica chiamata a `FcuSetNandEccMode` | `FcuSetNandEccMode` | `AppSetParamLong` |
| `80050f94` | `AppSetNandWpMode` | 8 | Breve; unica chiamata a `FcuSetNandWpMode` | `FcuSetNandWpMode` | `AppPreInit`, `DirectNandWriteProtect` |
| `80050f9c` | `I43_SelectGPIOEx` | 32 | Breve; unica chiamata a `AppGpioSelect` | `AppGpioSelect` | `HceDlcdSetPins`, `AuoDlcdInit`, `S_InitializeGPIO`, `InitPreBootProc1`, `Btn_FuncDefinition_ShutterGPIO` +45 |
| `80050fbc` | `I43_ConfigGPIOEx` | 32 | Breve; unica chiamata a `AppGpioConfig` | `AppGpioConfig` | `HceDlcdSetPins`, `AuoDlcdInit`, `S_InitializeGPIO`, `InitPreBootProc1`, `Btn_FuncDefinition_ShutterGPIO` +57 |
| `80050fdc` | `I43_SetGPIOEx` | 32 | Breve; unica chiamata a `AppGpioSet` | `AppGpioSet` | `CasioDlcdSendData`, `SecSendData`, `SecSendData16b`, `AuoDlcdSendData`, `AuoDlcdInit` +99 |
| `80050ffc` | `I43_GetGPIOEx` | 32 | Breve; unica chiamata a `AppGpioGet` | `AppGpioGet` | `InitPreBootProc1`, `MonitorFocus`, `FlashChargeError`, `TSP_Reading_XY_Coordinate`, `TSP_I2C_Read_Byte` +3 |
| `8005101c` | `I43_ConfigCounter` | 32 | Breve; unica chiamata a `AppPwmConfigCounter` | `AppPwmConfigCounter` | `AF_SetOSCL`, `PWM_ZoomDrive`, `ImmVibeSPI_ForceOut_Set` |
| `8005103c` | `I43_SetCounter` | 40 | Breve; unica chiamata a `AppPwmSetCounter` | `AppPwmSetCounter` | `AF_SetOSCL`, `PWM_ZoomDrive`, `ZoomStop`, `AfZoomDrv_ZoomOff`, `ImmVibeSPI_ForceOut_AmpDisable` +2 |
| `80051064` | `I43_ConfigGPIOFunc` | 40 | Breve; unica chiamata a `AppGpioFunctionConfig` | `AppGpioFunctionConfig` | `Btn_FuncDefinition_ShutterGPIO`, `Focus_Open`, `Focus_CloseStart`, `Af_FcsDrv_Move_Direct`, `AfZoomDrv_EnableZPIBC_ISR` +3 |
| `8005108c` | `I43_SetGPIOFunc` | 40 | Breve; unica chiamata a `AppGpioFunctionEnable` | `AppGpioFunctionEnable` | `Btn_FuncDefinition_ShutterGPIO`, `Focus_Open`, `Focus_CloseStart`, `Af_FcsDrv_Move_Direct`, `Focus_Drv_ISR` +14 |
| `800510b4` | `I43_ConfigGpioThreshold` | 48 | Breve; unica chiamata a `AppGpioThresholdConfig` | `AppGpioThresholdConfig` | — |
| `800510e4` | `AppGpioSelect` | 44 | Breve; unica chiamata a `GpioGroupSelect` | `GpioGroupSelect` | `AppPreInit`, `I43_SelectGPIOEx`, `DirectNandWriteProtect`, `OnGpioSelect` |
| `80051110` | `AppGpioConfig` | 44 | Breve; unica chiamata a `GpioGroupConfig` | `GpioGroupConfig` | `AppPreInit`, `I43_ConfigGPIOEx`, `DirectNandWriteProtect`, `OnGpioConfig` |
| `8005113c` | `AppGpioSet` | 32 | Breve; unica chiamata a `GpioGroupSet` | `GpioGroupSet` | `AppPreInit`, `I43_SetGPIOEx`, `DirectNandWriteProtect`, `OnGpioSet` |
| `8005115c` | `AppGpioGet` | 44 | Breve; unica chiamata a `GpioGroupGet` | `GpioGroupGet` | `I43_GetGPIOEx`, `MonitorFocusHome`, `pfZoomStop`, `MonitorFocusTemp`, `OnGpioGet` |
| `80051188` | `AppGpioFunctionConfig` | 96 |  | `GpioGroupHandlerSet` | `I43_ConfigGPIOFunc`, `MoveZoomMotorProc` |
| `800511e8` | `AppGpioFunctionEnable` | 28 | Breve; unica chiamata a `GpioGroupHandlerEnable` | `GpioGroupHandlerEnable` | `I43_SetGPIOFunc` |
| `80051204` | `I43_SetBootEvent` | 28 | Breve; unica chiamata a `AppSetBootEvent` | `AppSetBootEvent` | `S_SetBootEvent` |
| `80051220` | `I43_GetBootEvent` | 28 | Breve; unica chiamata a `AppGetBootEvent` | `AppGetBootEvent` | — |
| `8005123c` | `I43_SetParam` | 36 | Breve; unica chiamata a `AppSetParam` | `AppSetParam` | `S_GetBattLevel`, `InitPreBootProc1`, `S_SetSize`, `PreviewDZoomOut`, `PreviewDZoomIn` +127 |
| `80051260` | `I43_SetParamLong` | 32 | Breve; unica chiamata a `AppSetParamLong` | `AppSetParamLong` | `PowerInitCfg`, `MonitorSetParam`, `MonitorSetMode`, `ViewModeInit`, `ConfigMJPEGCapture` +1 |
| `80051280` | `I43_GetParamLong` | 48 | Breve; unica chiamata a `AppGetParamLong` | `AppGetParamLong` | `GetStabilizerOnCoordinate`, `AeOpenProcessFrame`, `IPC_LoadDebugScript`, `MonitorGetParam`, `MonitorSetMode` +6 |
| `800512b0` | `I43_GetParam` | 48 | Breve; unica chiamata a `AppGetParam` | `AppGetParam` | `S_GetBattLevel`, `InitPreBootProc1`, `ReadSensorThermisterADCValue`, `AeAdjustCaptureForDP`, `AeHWGetCalibLSC` +25 |
| `800512e0` | `I43_PowerOff` | 32 | Breve; unica chiamata a `ApsPowerOff` | `ApsPowerOff` | `HceSysHaltHandler`, `S_CheckBattLevel`, `InitPreBootProc1`, `Cmd_PowerOFF`, `PowerOffCoach` |
| `80051300` | `AppMediaDirectAccessNand` | 300 | Chiama tramite puntatore | `FcuNandOperationEx` | `AppMediaDirectAccess` |
| `8005142c` | `AppMediaDirectAccessLbaNand` | 276 | Chiama tramite puntatore | `FcuLbaNandOperation` | `AppMediaDirectAccess` |
| `80051540` | `AppMediaDirectAccessOneNand` | 260 | Chiama tramite puntatore | `FcuOneNandOperation` | `AppMediaDirectAccess` |
| `80051644` | `AppMediaDirectAccess` | 124 |  | `AppMediaDirectAccessLbaNand`, `AppMediaDirectAccessOneNand`, `AppMediaDirectAccessNand` | `DirectMediaAccess` |
| `800516c0` | `AppGetMediaParamsNand` | 100 |  | `FcuMediaInfoGet` | `DirectGetMediaParam` |
| `80051724` | `AppGetMediaParamsLbaNand` | 104 |  | `FcuMediaInfoGet` | `DirectGetMediaParam` |

## Zcam/Zprimary/Commands/AppPrimary.c

5 funzioni, da `8005178c` a `80051b7c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8005178c` | `AppGetMediaParamsOneNand` | 476 |  | `PoolAllocEx`, `FcuOneNandOperation`, `PoolFreeEx` | `DirectGetMediaParam` |
| `80051968` | `AppCreateMediaHandleNand` | 176 |  | `PoolCallocEx`, `FcuMediaInfoGet` | `DirectCreateMediaHandle` |
| `80051a18` | `AppCreateMediaHandleLbaNand` | 180 |  | `PoolCallocEx`, `FcuMediaInfoGet` | `DirectCreateMediaHandle` |
| `80051acc` | `AppCreateMediaHandleOneNand` | 176 |  | `PoolCallocEx`, `FcuMediaInfoGet` | `DirectCreateMediaHandle` |
| `80051b7c` | `AppDestroyMediaHandle` | 48 | Breve; unica chiamata a `PoolFreeEx` | `PoolFreeEx` | `DirectDestroyMediaHandle` |

## Tra Zcam/Zprimary/Commands/AppPrimary.c e Os/Z2c/Z2cHW.c

5 funzioni, da `80051bac` a `80051fc4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80051bac` | `AppGetDisplayId` | 700 | Chiama tramite puntatore | — | `DirectFastBootDisplayInit`, `AppSelectDisplayOsdEx`, `AppSelectDisplayOsd`, `AppSelectDisplayEx` |
| `80051e68` | `AppPwmConfigCounter` | 48 | Breve; unica chiamata a `PwmConfig` | `PwmConfig` | `DirectPwmConfigCounter`, `I43_ConfigCounter`, `OnConfigCounter` |
| `80051e98` | `AppPwmSetCounter` | 68 |  | `PwmStop`, `PwmStart` | `DirectPwmSetCounter`, `I43_SetCounter`, `OnSetCounter` |
| `80051edc` | `AppGetAudioCompressionType` | 116 | Chiama tramite puntatore | — | `DirectAudioPlayBuffer`, `AppConfigCapture` |
| `80051fc4` | `gmtime` | 92 | Dati: `tm.0`, `_libc_storage_key_gmtime.1` | `_libc_private_storage` | `AppGetClock`, `AppGetRtcWakeUpTime`, `_fx_utility_get_time`, `AppMediaFormat`, `parse_date` |

## Comandi fuoco (AppAf)

9 funzioni, da `8015fa08` a `8015fd14`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8015fa08` | `AppAfStatGetEdges` | 8 | Breve; unica chiamata a `AfStatGetEdges` | `AfStatGetEdges` | `I43_GetSubWindowsAF`, `OnGetSubWindowsAf` |
| `8015fa10` | `AppAfWinSetDimensions` | 120 | Dati: `bForceAfsMechanism`, `sAf`, `byForceAfsRoiMode` | `AfWinSetDimensions` | `I43_SetAFRectangle`, `MonitorSetAfSetWindowDimensions`, `OnConfigAf` |
| `8015fa88` | `AppAfSetThresholds` | 12 | Breve; unica chiamata a `AfSetThresholds` | `AfSetThresholds` | `I43_SetAFThresholds`, `OnConfigAf` |
| `8015fa94` | `AppAfSetMode` | 20 | Breve; unica chiamata a `AfSetMode` | `AfSetMode` | `I43_SetAFMode` |
| `8015faa8` | `AppAfWinGetValues` | 8 | Breve; unica chiamata a `AfWinGetEdgeValues` | `AfWinGetEdgeValues` | `I43_GetAFValues`, `MonitorSetAfGetWindowValues`, `MonitorFocusSearchProc`, `MonitorFocusManual`, `MonitorFocusTemp` +2 |
| `8015fab0` | `ApsButtonsMain` | 428 | Dati: `uiInputDeviceCount`, `psInputDevices` | — | via puntatore: `ApsButtonsInit` |
| `8015fc5c` | `ApsButtonsInit` | 132 | Testi: `Buttons`. Dati: `sInputDeviceCtrlAdc`, `uiInputDeviceCount`, `sInputDeviceCtrlGpio` +2 | `TimerCreate` | `AppInit` |
| `8015fce0` | `ApsAgentsButtonsInit` | 52 | Dati: `sInputDeviceCtrlFcu`, `sInputDeviceCtrlUsb` | — | `AppInitAgents` |
| `8015fd14` | `ApsButtonsSetCaps` | 612 | Dati: `sInputDeviceAdc`, `sInputDeviceCtrlAdc`, `sInputDeviceGpio` +3 | `PwrcPowerOnEnable` | `AppButtonConfig` |

## Zcam/Services/Button/Adc.c

1 funzioni, da `8015ff78` a `8015ff78`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8015ff78` | `Init` | 632 | Testi: `A:\ADC.CamonG.BIN`, `DC.CamonG.BIN`, `amonG.BIN` +3. Dati: `uwButtonEntriesNum`, `sInputDeviceCtrlAdc`, `sInputDeviceAdc` +2 | `HceIsCamonG`, `AppResourceRead`, `PoolAllocEx`, `AdcMode`, `AdcUnitEnable` | in tabella: `sInputDeviceCtrlAdc` |

## Tra Zcam/Services/Button/Adc.c e Zcam/Services/Pipe/ApsPipe.c

5 funzioni, da `801601f0` a `801602d0`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801601f0` | `Read` | 128 | Dati: `uwButtonEntriesNum`, `puwButtonsMapTable` | `AdcRead` | in tabella: `sInputDeviceCtrlAdc` |
| `80160270` | `SendMessage` | 20 | Breve; unica chiamata a `HostPostMessage` | `HostPostMessage` | in tabella: `sInputDeviceCtrlAdc` |
| `80160284` | `StartRepeat` | 28 |  | — | in tabella: `sInputDeviceCtrlAdc` |
| `801602a0` | `AdcButtonsMapTableSet` | 48 | Dati: `uwButtonEntriesNum`, `puwButtonsMapTable` | — | `AppSetParamArray` |
| `801602d0` | `ApsPipeIgnoreErrors` | 16 | Dati: `bIgnoreErrors` | — | `StillCaptureOnceMain` |

## Zcam/Services/Pipe/ApsPipe.c

5 funzioni, da `801602e0` a `801605e4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801602e0` | `ApsPipeSysHalt` | 212 | Testi: `Pipe %d is not created in %s (message 0x%08X)`. Dati: `bIgnoreErrors` | `OsSysDump`, `sprintf`, `OsSysHaltEx` | `ApsPipeBlock`, `ApsPipeSend`, `ApsPipePost`, `ApsPipeReceive` |
| `801603b4` | `ApsPipeInit` | 36 | Dati: `sAppPipes` | — | `AppPreInit` |
| `801603d8` | `ApsPipeIsOpen` | 28 | Dati: `sAppPipes` | — | `StillFileCompressorStart`, `StillStoreStart` |
| `801603f4` | `ApsPipeOpen` | 496 | Testi: `Pipe Receive`, `Pipe Send`, `Pipe Mutex`. Dati: `sAppPipes` | `PoolAllocEx`, `_tx_queue_create`, `_tx_queue_delete`, `PoolFreeEx`, `_tx_mutex_create` | `BrowseServerInit`, `StillServerInit`, `StillMpeg4Start`, `BrowseMpeg4Start`, `StillFileCompressorStart` +5 |
| `801605e4` | `ApsPipeClose` | 160 | Dati: `sAppPipes` | `_tx_queue_delete`, `PoolFreeEx`, `_tx_mutex_delete` | `StillMpeg4End`, `BrowseMpeg4End`, `StillFileCompressorStop`, `StillStoreStop`, `StillFileCreatorStop` |

## Tra Zcam/Services/Pipe/ApsPipe.c e Zcam/Services/Ip/ApsIpMisc.c

13 funzioni, da `80160684` a `801614c4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80160684` | `ApsPipeBlock` | 92 | Testi: `ApsPipeBlock`. Dati: `sAppPipes` | `ApsPipeSysHalt` | — |
| `801606e0` | `ApsPipeSend` | 236 | Testi: `ApsPipeSend`. Dati: `sAppPipes` | `_tx_mutex_get`, `_tx_queue_send`, `_tx_mutex_put`, `ApsPipeSysHalt`, `_tx_queue_receive` | `AppSetParamLong`, `AppSetImageProcessing`, `AppSetImageProcessingEnable`, `AppGetImageProcessing`, `AppSetImageProcessingInputWindow` +54 |
| `801607cc` | `ApsPipePost` | 180 | Testi: `ApsPipePost`. Dati: `sAppPipes` | `_tx_queue_send`, `ApsPipeSysHalt` | `AppSetParamLong`, `IndexDrawScreen`, `BrowseAaaStop`, `BrowseServer`, `BrowseServerInit` +72 |
| `80160880` | `ApsPipeBroadcast` | 172 | Dati: `sAppPipes` | `_tx_queue_send` | — |
| `8016092c` | `ApsPipeReceive` | 216 | Testi: `ApsPipeReceive`. Dati: `sAppPipes` | `_tx_queue_receive`, `ApsPipeSysHalt` | `BrowseServer`, `StillServer`, `StillMpeg4Main`, `BrowseMpeg4Main`, `StillFileCompressorMain` +5 |
| `80160a04` | `ApsIsImageTightAlloc` | 12 | Restituisce `bImageTightMemoryAlloc` | — | `ApsCompressYuvImageBuffer`, `EditImageScale`, `ApsJpegLoad`, `ApsJpegDecode`, `ApsTiffLoad` |
| `80160a10` | `ApsSetImageTightAlloc` | 12 | Imposta `bImageTightMemoryAlloc` | — | `AppSetParamLong` |
| `80160a1c` | `ApsCleanYuvBuffer` | 56 | Dati: `Get` | `CPU_FlushDCacheRegion` | `EditImageThumbCreate`, `BrowseImageRedraw`, `StillPreviewMain`, `ApsSnapshotImageThumbCreate`, `StillHandleQuickPreview` +3 |
| `80160a54` | `ApsIsImageOverlappedBufferEnable` | 12 | Restituisce `bImageOverlappedBufferEnable` | — | `ApsCompressYuvImageBuffer`, `EditImageScale`, `EditImageProcess`, `BrowseOnImageZoom`, `BrowseOnEditImageCrop` +1 |
| `80160a60` | `ApsPastePhotoSubImage` | 1100 | Dati: `bPhotoFrameThresholdPolarity` | — | `ApsPastePhotoFrameOnImage` |
| `80160eac` | `ApsPastePhotoFrameOnImage` | 1548 | Testi: `PhotoFrame:Load jpg error!`, `MemLocationPtr with wrong ID` | `memset`, `ApsLoadObject`, `Printf_B`, `PoolAllocEx`, `PathCreate` +10 | `BrowseOnEditImagePhotoFrame`, `StillHandleQuickPreview`, `CaptureOnImageCompress` |
| `801614b8` | `ApsSetImageOverlappedBufferEnable` | 12 | Imposta `bImageOverlappedBufferEnable` | — | `AppSetParamLong` |
| `801614c4` | `ApsSetImageOverlappedBuffer` | 212 | Dati: `uiImageOverlappedTop`, `uiImageOverlappedLeft` | `PathGetOverlapGeometric` | `ApsCompressYuvImageBuffer`, `EditImageScale`, `ApsJpegLoad` |

## Zcam/Services/Ip/ApsIpMisc.c

1 funzioni, da `80161598` a `80161598`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80161598` | `ApsCompressYuvImageBuffer` | 524 |  | `ApsIsImageTightAlloc`, `ApsIsImageOverlappedBufferEnable`, `CPU_FlushDCacheRegion`, `PoolReallocEx`, `memcpy` +1 | `ApsProcessJpeg`, `BrowseImageUpdate` |

## Tra Zcam/Services/Ip/ApsIpMisc.c e Zcam/Api/ApiInit.c

1 funzioni, da `801617a4` a `801617a4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801617a4` | `ApsGetImageOverlappedOffsets` | 28 | Dati: `uiImageOverlappedLeft`, `uiImageOverlappedTop` | — | `EditImageProcessInPlace` |

## Zcam/Api/ApiInit.c

14 funzioni, da `801617c0` a `80161eb8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801617c0` | `I43_GetImageDateTime` | 108 | Dati: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppExifGetDateTime`, `OsSysHaltEx` | `get_date_time`, `M_DrawImageInfoOSD` |
| `8016182c` | `I43_ConfigBlackLevel` | 280 |  | `AppSetBle` | `AeHWSetBlackOffset` |
| `80161944` | `I43_SensorDisableVsync` | 32 | Breve; unica chiamata a `AppSensorDisableVsync` | `AppSensorDisableVsync` | — |
| `80161964` | `I43_SetMeanBlackNoise` | 40 | Breve; unica chiamata a `AppSetMeanBlackNoise` | `AppSetMeanBlackNoise` | — |
| `8016198c` | `I43_SetMeanBlackNoiseAuto` | 32 | Breve; unica chiamata a `AppSetMeanBlackNoise` | `AppSetMeanBlackNoise` | — |
| `801619ac` | `I43_InitSensor` | 32 | Breve; unica chiamata a `AppSensorInit` | `AppSensorInit` | — |
| `801619cc` | `I43_InitSensorWaitDone` | 32 | Breve; unica chiamata a `AppSensorInitWaitDone` | `AppSensorInitWaitDone` | — |
| `801619ec` | `I43_ReleaseSensor` | 32 | Breve; unica chiamata a `AppSensorRelease` | `AppSensorRelease` | — |
| `80161a0c` | `I43_SetImageEXIF` | 332 | Dati: `uiApiMemSizes`, `pbyApiMemPtrs`, `pbyErrorMsg` | `AppSetDbExif`, `OsSysHaltEx` | `AeSetExifInfo`, `ImageEdit_Save`, `CaptureImage_Interface`, `ViewModeInit`, `Accel_SetOrientationInfo` |
| `80161b58` | `I43_UpdateImageEXIF` | 284 | Dati: `uiApiMemSizes`, `pbyApiMemPtrs`, `pbyErrorMsg` | `AppUpdateImageExif`, `OsSysHaltEx` | `Rotate_Handler_Enter`, `FAVORITE_UpdateExifInfo`, `FR_UpdateExifInfo` |
| `80161c74` | `I43_GetImageEXIF` | 88 | Dati: `pbyApiMemPtrs`, `uiApiMemSizes` | `AppGetImageExif` | `get_image_exif`, `ImageEdit_Save`, `Resize_Handler_Enter`, `Rotate_Handler_Enter`, `FAVORITE_ReadExifInfo` +11 |
| `80161ccc` | `I43_UpdateImageEXIFByName` | 284 | Dati: `uiApiMemSizes`, `pbyApiMemPtrs`, `pbyErrorMsg` | `AppUpdateImageExifByName`, `OsSysHaltEx` | `get_image_exif`, `Resize_Handler_Enter` |
| `80161de8` | `I43_GetImageEXIFByName` | 208 | Dati: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppGetImageExifByName`, `OsSysHaltEx` | `GetImageOrientationByName` |
| `80161eb8` | `I43_GetImageEXIFByNameEx` | 216 | Dati: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppGetImageExifByNameEx`, `OsSysHaltEx` | — |

## Tra Zcam/Api/ApiInit.c e Zcam/Services/Wav/ApsWav.c

8 funzioni, da `80161f90` a `80162268`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80161f90` | `I43_GetImageAttributes` | 40 | Breve; unica chiamata a `AppGetImageAttributes` | `AppGetImageAttributes` | `ViewImage_DrawSingleImage`, `ViewImage_DrawScreen`, `modify_coordinate_by_ratio`, `ViewImage_GetCoordinate`, `draw_image` +8 |
| `80161fb8` | `I43_GetAudioFileAttr` | 40 | Breve; unica chiamata a `AppGetAudioFileAttributes` | `AppGetAudioFileAttributes` | `WavFile_UpdateAudioAttr`, `GetObjectPropertyValueWav` |
| `80161fe0` | `I43_ConfigUART` | 8 | Restituisce sempre 0 | — | — |
| `80161fe8` | `Init` | 200 | Dati: `uiInputDeviceCount`, `sInputDeviceCtrlGpio`, `psInputDevices` +1 | — | in tabella: `sInputDeviceCtrlGpio` |
| `801620b0` | `Read` | 136 |  | `GpioGroupGet` | in tabella: `sInputDeviceCtrlGpio` |
| `80162138` | `SendMessage` | 276 | Dati: `bLongHostMsgs` | `HostPostMessage`, `_tx_thread_interrupt_control` | in tabella: `sInputDeviceCtrlGpio` |
| `8016224c` | `StartRepeat` | 28 |  | — | in tabella: `sInputDeviceCtrlGpio` |
| `80162268` | `ApsWavSetExifEmdlPaddingSize` | 12 | Imposta `gulExifEmdlPaddingSize` | — | `AppSetParamLong` |

## Zcam/Services/Wav/ApsWav.c

39 funzioni, da `80162274` a `80165784`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80162274` | `ApsWavRiffSetChunkData` | 316 | Dati: `psWavRiffChunkDataTable` | `strncmp`, `PoolCallocEx`, `memcpy`, `PoolFreeEx` | `ApsWavPrepareRiffFile` |
| `801623b0` | `ApsWavInit` | 132 | Testi: `Wav Semaphore`, `WavAudioEvents`. Dati: `txWavSema`, `lWavSeekOffset`, `uiAudioRecordCompression` +6 | `_tx_semaphore_create`, `_tx_event_flags_create` | `AppInit` |
| `80162434` | `ApsWavSetEvent` | 20 | Breve; unica chiamata a `_tx_event_flags_set`. Dati: `txWavAudioEvents` | `_tx_event_flags_set` | `ApsWavPlay` |
| `80162448` | `ApsWavGetEvent` | 72 | Dati: `txWavAudioEvents` | `_tx_event_flags_get` | `BrowseOnAudio` |
| `80162490` | `ApsWavConvMillisecToBytes` | 152 |  | `AudioQuery` | `ApsWavSetSeekOffset` |
| `80162528` | `ApsWavSetSeekOffset` | 120 | Dati: `lWavSeekOffset` | `ApsWavConvMillisecToBytes` | `BrowseAudioSeek` |
| `801625a0` | `ApsWavGetDataSize` | 12 | Restituisce `ulWavDataSize` | — | `AppGetParamLong` |
| `801625ac` | `ApsWavGetCurrOffset` | 12 | Restituisce `ulWavCurrOffset` | — | `AppGetParamLong` |
| `801625b8` | `ApsWavGetAudioCmpType` | 44 |  | — | `ApsWavPlay`, `ApsWavPlayPreloadedEx` |
| `801625e4` | `ApsAudioWavChangeDirection` | 12 | Imposta `guiWavDirection` | — | `BrowseOnAudio` |
| `801625f0` | `ApsWavPlayGetAudioBufferSize` | 64 |  | — | `ApsWavPlay` |
| `80162630` | `AdpcmConvCalcOutSize` | 256 |  | — | `ApsWavPlayGetProcessingUnit` |
| `80162730` | `ApsWavPlayGetProcessingUnit` | 156 |  | `AdpcmConvCalcOutSize` | `ApsWavPlay`, `BrowseReaderMain` |
| `801627cc` | `ApsWavPlay` | 2580 | Testi: `\WAVE\fmt`, `\WAVE\exif\emnt`, `\WAVE\data` +2. Dati: `lWavSeekOffset`, `ulWavDataSize`, `ulWavCurrOffset` +3 | `PoolAllocEx`, `_fx_file_open`, `PoolFreeEx`, `AppSetStatusInfo`, `HostPostMessage` +23 | `BrowseAudioPlayMain`, `MonitorWavPlay` |
| `801631e0` | `ApsWavSetAudioRecording` | 20 | Dati: `bAudioRecording` | — | `AudioTimeout`, `ApsWavPrepareWavFile`, `ApsWavPrepareRiffFile`, `ApsWavOpenAudio`, `ApsWavDoRecording` +4 |
| `801631f4` | `AudioTimeout` | 44 | Testi: `Recording timed out!` | `Printf_B`, `AudioStop`, `ApsWavSetAudioRecording` | via puntatore: `ApsWavDoRecording` |
| `80163220` | `ApsWavIsAudioRecording` | 16 | Dati: `bAudioRecording` | — | `ApsWavOpenAudio`, `ApsWavDoRecording`, `AudioPrepareBuffers` |
| `80163230` | `ApsWavSetAudioPauseRecording` | 20 | Dati: `bAudioPauseRecording` | — | `ApsWavRecord` |
| `80163244` | `ApsWavReadResourceWavExif` | 316 | Testi: `A:\WavExif.BIN`. Dati: `guwWavRiffFlags` | `PoolAllocEx`, `AppResourceRead`, `strcpy`, `strlen`, `HceGetWavEmdlChunk` +1 | `ApsWavPrepareWavFile` |
| `80163380` | `ApsWavInitAdpcmFmt` | 312 |  | — | `ApsWavPrepareRiffFile`, `ApsAviOpenFileWrite` |
| `801634b8` | `ApsWavRecCheckMedia` | 200 | Testi: `No more space on device`. Dati: `ulDpofFileSizeInK`, `uiAppMediaKeepFree` | `_fx_media_space_available`, `Printf_B`, `HostPostMessage`, `AppSetStatusEvent` | `ApsWavWriteChunk`, `ApsWavDoRecording` |
| `80163580` | `ApsWavHeader` | 444 |  | `AudioQuery` | `ApsWavPrepareRiffFile`, `ApsAviOpenFileWrite` |
| `8016373c` | `ApsBeep` | 328 |  | `PoolAllocEx`, `AudioOpen`, `AudioPlay`, `AudioSetBuffer`, `AudioWait` +3 | `AppBeep` |
| `80163884` | `ApsAudioPort` | 60 |  | `AudioSetAttribute` | `AppSetParamLong`, `BrowseOnAudioPort` |
| `801638c0` | `ApsWavInitState` | 76 | Dati: `guiWavRecSingleBufSize` | — | `ApsWavPrepareWavFile` |
| `8016390c` | `ApsWavPrepareWavFile` | 260 |  | `ApsWavInitState`, `_fx_file_delete`, `_fx_file_create`, `ApsWavReadResourceWavExif`, `PoolAllocEx` +5 | `ApsWavRecord`, `AAFlushCurrentTask`, `AAFlushCurrentTaskConcurrently` |
| `80163a10` | `ApsWavWriteChunk` | 152 |  | `ApsWavRecCheckMedia`, `RiffChunkWrite` | `AAFlushCurrentTask`, `AAFlushCurrentTaskConcurrently` |
| `80163aa8` | `ApsWavPrepareRiffFile` | 1864 | Testi: `WAVE`, `fmt`, `fact` +10. Dati: `gulExifEmntSize`, `guwWavRiffFlags`, `gszWavRiffInfoInam` +4 | `RiffChunkWrite`, `ApsWavHeader`, `HceModifyWavRiffDateTime`, `sprintf`, `strlen` +11 | `ApsWavRecord`, `AAFlushCurrentTask`, `AAFlushCurrentTaskConcurrently` |
| `801641f0` | `ApsWavCommitFile` | 1140 | Testi: `\WAVE`, `\WAVE\data`, `\WAVE\fact` +1. Dati: `gulExifEmntSize`, `ulAudioRecTruncMS` | `_fx_file_tell`, `_fx_file_close`, `_fx_file_open`, `_fx_file_seek`, `RiffSetFile` +11 | `ApsWavRecord`, `AAFlushCurrentTask`, `AAFlushCurrentTaskConcurrently` |
| `80164664` | `ApsWavPreloadFile` | 688 | Testi: `\WAVE\fmt` | `PoolAllocEx`, `_fx_file_open`, `RiffOpenFile`, `RiffChunkOpen`, `RiffChunkRead` +4 | `AppPreloadWav` |
| `80164914` | `ApsWavPlayPreloadedEx` | 1188 | Dati: `AudioStopPending` | `_tx_semaphore_get`, `ApsWavGetAudioCmpType`, `AudioGetCurrentSettings`, `AudioSwitchSettings`, `AppSetStatusInfo` +12 | `ApsWavPlayPreloaded`, `AppPlayPreloadedWavEx` |
| `80164db8` | `ApsWavPlayPreloaded` | 36 | Breve; unica chiamata a `ApsWavPlayPreloadedEx` | `ApsWavPlayPreloadedEx` | `DirectPlayWavBuffer`, `AppPlayPreloadedWav` |
| `80164ddc` | `ApsWavStopRepeat` | 36 | Dati: `AudioStopPending` | `AudioStop` | `DirectStopPlayWavRepeat` |
| `80164e00` | `MsAdpcmGetBlockAlign` | 8 | Restituisce sempre 1024 | — | `AudioGetBlockAlign`, `AudioGetBytesPerSec` |
| `80164e08` | `IMAAdpcmGetBlockAlign` | 280 |  | `MovieGetCaps`, `ApsAviGetCaps` | `ApsWavRecGetProcessingUnit`, `StillVideoStart`, `AudioGetBlockAlign`, `AudioGetBytesPerSec` |
| `80164f20` | `ApsWavRecGetProcessingUnit` | 196 |  | `IMAAdpcmGetBlockAlign` | `ApsWavOpenAudio`, `StillVideoStart`, `BrowseMjpegTrim`, `ThreadRecord` |
| `80164fe4` | `ApsWavOpenAudio` | 256 | Dati: `uiAudioRecordRate`, `uiAudioRecordChannels`, `uiAudioRecordCompression` | `ApsWavRecGetProcessingUnit`, `ApsWavIsAudioRecording`, `RiffClose`, `_fx_file_close`, `PoolFreeEx` +2 | `ApsWavRecord` |
| `801650e4` | `ApsWavDoRecording` | 1696 | Testi: `Capture buffer size %d`, `AudioTimer`, `Timer created %d ms` +3. Dati: `guiWavCapBufSize`, `ulAudioRecordTime`, `bAudioPauseRecording` +1 | `PoolAllocEx`, `AudioSetBuffer`, `Printf_B`, `ApsWavIsAudioRecording`, `ApsWavRecCheckMedia` +16 | `ApsWavRecord` |
| `80165784` | `ApsWavRecord` | 408 | Testi: `buffer overflowed, WAV data overwritten`, `Dumped %d bytes to %s`. Dati: `guiWavCapBufSize` | `ApsWavSetAudioRecording`, `ApsWavSetAudioPauseRecording`, `ApsWavPrepareWavFile`, `ApsWavOpenAudio`, `ApsWavPrepareRiffFile` +6 | `BrowseAudioRecordMain` |

## Tra Zcam/Services/Wav/ApsWav.c e Zcam/Commands/AppOsd.c

12 funzioni, da `8016591c` a `80165d60`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8016591c` | `ApsAudioWavSetRawBufSize` | 12 | Imposta `guiWavCapBufSize` | — | `AppSetParamLong` |
| `80165928` | `ApsAudioWavSetRecSingleBufSize` | 12 | Imposta `guiWavRecSingleBufSize` | — | `AppConfigCapture` |
| `80165934` | `ApsWavPlayPriority` | 212 | Dati: `txWavSema` | `_tx_semaphore_get`, `AudioPlayPriority`, `_tx_semaphore_put`, `AppSetStatusInfo`, `HostPostMessage` +1 | `AppPlayPriorityWav` |
| `80165a08` | `AppOsdSetClut` | 156 |  | `LayerGetHandle`, `LayerSetPalette` | `GdiLoadPngEx`, `I43_SetOSDCLUTEx`, `OnSetOsdCLut` |
| `80165aa4` | `AppOsdFdSetClut` | 8 | Restituisce sempre 1 | — | `I43_SetFDCLUT` |
| `80165aac` | `AppOsdTextOutId` | 72 | Dati: `hAppZst`, `hdcAppOsd` | `GdiTextOutId` | `I43_OSDTextOutID`, `OnOsdTextOutId` |
| `80165af4` | `AppOsdTextOut` | 64 | Dati: `hdcAppOsd` | `GdiTextOut` | `I43_OSDTextOut`, `OnOsdTextOut` |
| `80165b34` | `AppDBTextOut` | 180 | Testi: `Invalid string structure`, `Database Font Unavailable`. Dati: `hdcAppGr`, `hAppZst`, `sAppConvertTable` +1 | `Printf_B`, `GdiTextOutDB` | `I43_DBTextOut` |
| `80165be8` | `AppOsdDrawTextHelp` | 176 |  | — | `AppOsdDrawTextId`, `AppOsdDrawText` |
| `80165c98` | `AppOsdDrawTextId` | 104 | Dati: `hAppZst`, `hdcAppOsd` | `AppOsdDrawTextHelp`, `GdiDrawTextId` | `I43_OSDDrawTextID`, `OnOsdDrawTextId` |
| `80165d00` | `AppOsdDrawText` | 96 | Dati: `hdcAppOsd` | `AppOsdDrawTextHelp`, `GdiDrawText` | `I43_OSDDrawText`, `OnOsdDrawText` |
| `80165d60` | `AppOsdDrawShape` | 368 | Dati: `hdcAppOsd` | `GdiDrawFilledRoundFrame`, `GdiGetBrushColor`, `GdiFillRect`, `GdiGetPenColor`, `GdiDrawFrame` +4 | `I43_OSDDrawShape`, `OnOsdDrawShape` |

## Zcam/Commands/AppOsd.c

4 funzioni, da `80165ed0` a `801661f8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80165ed0` | `AppOsdDrawFile` | 360 | Dati: `hdcAppOsd` | `PoolAllocEx`, `AppResourceGetPath`, `PoolFreeEx`, `GdiDrawZbm`, `GdiDrawPng` | `I43_OSDDrawFile`, `OnOsdDrawFile` |
| `80166038` | `AppOsdSelectDisplayContext` | 160 |  | `LayerGetHandle`, `GdiGetDisplayMemoryBuffer`, `GdiGetDeviceCaps`, `LayerHold`, `LayerSetFrameBuffer` +2 | `AppOsdCleanup`, `AppOsdStretchToDisplay`, `AppOsdSetShowBuffer`, `AppOsdScaleSetMode`, `AppSelectDisplayOsdEx` |
| `801660d8` | `AppLoadFont` | 288 | Dati: `hAppOsdFont`, `hAppGrFont`, `hdcAppOsd` +1 | `PoolAllocEx`, `AppResourceGetPath`, `GdiLoadFontEx`, `PoolFreeEx`, `GdiDeleteFont` +1 | `I43_LoadFontFile`, `OnLoadFontFile` |
| `801661f8` | `AppLoadStringFile` | 252 | Dati: `hAppZst` | `GdiGetPreloadStatus`, `GdiFreeZst`, `PoolAllocEx`, `AppResourceGetPath`, `GdiLoadZstFile` +2 | `I43_LoadStringFile`, `OnLoadStringFile` |

## Tra Zcam/Commands/AppOsd.c e Zcam/Commands/AppImageProcessing.c

33 funzioni, da `801662f4` a `80167d44`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `801662f4` | `AppOsdSetFdHlRect` | 8 | Vuota: non fa nulla | — | `I43_SetFDHLRect` |
| `801662fc` | `AppOsdShowFdHlRect` | 8 | Vuota: non fa nulla | — | `I43_ShowFDHLRect` |
| `80166304` | `AppOsdCreateBufferEx` | 308 | Dati: `psAppOsdInfo`, `sDcOsd8`, `hdcAppOsd` +1 | `DisplayResourceLock`, `DisplayResourceUnlock`, `GdiCreateDisplayContextEx`, `GdiCreateCompatibleBitmapEx`, `GdiSelectBitmap` +1 | `I43_OSDCreateBuffer`, `DirectOSDCreateBufferEx` |
| `80166438` | `AppOsdDestroyBufferEx` | 204 | Dati: `psAppOsdInfo`, `hdcAppOsdShow`, `hdcAppOsd` | `DisplayResourceLock`, `GdiDeleteDisplayContext`, `DisplayResourceUnlock` | `I43_OSDDestroyBuffer`, `DirectOSDDestroyBufferEx` |
| `80166504` | `AppOsdAutoScaleModeIsOn` | 20 | Dati: `bDisplayAutoScaleOSD` | — | `AppOsdSaveHlrContext`, `AppOsdCleanup`, `AppOsdAdjustAspectRatio`, `AppOsdMapHlrVitualCoord`, `AppOsdCommit` +3 |
| `80166518` | `AppOsdSaveHlrContext` | 204 | Dati: `sRectangle`, `bRectangleActive`, `bShowRectangle` | `AppOsdAutoScaleModeIsOn` | `AppOsdShowHlRect`, `AppOsdConfigHlRect`, `AppOsdSetHlRect` |
| `801665e4` | `AppOsdSetDrawBuffer` | 148 | Dati: `psAppOsdInfo`, `hdcAppOsd` | `DisplayResourceLock`, `DisplayResourceUnlock` | `AppSetParamLong` |
| `80166678` | `AppOsdGetShowBuffer` | 92 | Dati: `hdcAppOsdShow`, `psAppOsdInfo` | `DisplayResourceLock`, `DisplayResourceUnlock` | `AppOsdScaleSetMode` |
| `801666d4` | `AppOsdGetDrawBuffer` | 92 | Dati: `hdcAppOsd`, `psAppOsdInfo` | `DisplayResourceLock`, `DisplayResourceUnlock` | `AppOsdScaleSetMode` |
| `80166730` | `AppOsdGetNumOfBuffer` | 16 | Dati: `psAppOsdInfo` | — | `AppGetParamArray` |
| `80166740` | `AppOsdDuplicateBuffer` | 328 | Dati: `psAppOsdInfo` | `DisplayResourceLock`, `DisplayResourceUnlock`, `GdiGetDeviceCaps`, `GdiSetVirtualMode`, `GdiSelectFont` +2 | `I43_OSDDuplicateBuffer` |
| `80166888` | `AppOsdDuplicateAttr` | 216 | Dati: `psAppOsdInfo` | `DisplayResourceLock`, `DisplayResourceUnlock`, `GdiSelectFont`, `GdiSelectPalette`, `GdiCopyDisplayContext` | `I43_OSDDuplicateAttr` |
| `80166960` | `AppOsdDeleteBuffers` | 160 | Dati: `psAppOsdInfo`, `hdcAppOsdShow`, `hdcAppOsd` | `DisplayResourceLock`, `DisplayResourceUnlock`, `GdiDeleteDisplayContext` | `AppOsdScaleSetMode`, `AppSelectDisplayOsdEx` |
| `80166a00` | `AppOsdSetDefaultContext` | 80 | Dati: `psAppOsdInfo`, `hdcAppOsd`, `hdcAppOsdShow` | `DisplayResourceLock`, `DisplayResourceUnlock` | `AppOsdScaleSetMode`, `AppSelectDisplayOsdEx`, `AppSelectDisplayOsd` |
| `80166a50` | `AppOsdCleanup` | 156 | Dati: `hdcAppOsdDisplay` | `DisplayResourceLock`, `AppOsdAutoScaleModeIsOn`, `DisplayGetCaps`, `GdiFillRect`, `DisplayResourceUnlock` +1 | `AppOsdStretchToDisplay`, `AppOsdSetShowBuffer`, `I43_DisplayAction` |
| `80166aec` | `AppOsdGetEffectiveWindow` | 288 | Dati: `sHlrEffectiveWindow`, `sOsdEffectiveWindow` | `DlcdGetHandle`, `DisplayGetCurrentDisplayId`, `DisplayGetHandle`, `DisplayGetCaps` | `AppOsdMapHlrVitualCoord`, `AppOsdStretchToDisplay` |
| `80166c0c` | `AppOsdGetVirtualWindow` | 112 | Dati: `sOsdVirtualWindow` | — | `AppOsdEstimateDisplayWindow`, `AppOsdScaleSetMode`, `AppSelectDisplayOsd` |
| `80166c7c` | `AppOsdEstimateDisplayWindow` | 288 |  | `AppOsdGetVirtualWindow`, `DisplayGetCaps` | `AppOsdAdjustAspectRatio`, `I43_DisplayAction` |
| `80166d9c` | `AppOsdAdjustAspectRatio` | 104 | Dati: `bAutoScaleOsdAutoAspectRatio` | `DisplayResourceLock`, `AppOsdAutoScaleModeIsOn`, `DisplayResourceUnlock`, `AppOsdEstimateDisplayWindow` | `AppOsdMapHlrVitualCoord`, `AppOsdStretchToDisplay` |
| `80166e04` | `AppOsdMapHlrVitualCoord` | 424 | Dati: `uiHlrVirCoordHeight`, `uiHlrVirCoordWidth` | `DisplayResourceLock`, `AppOsdAutoScaleModeIsOn`, `AppOsdGetEffectiveWindow`, `AppOsdAdjustAspectRatio`, `DisplayGetInterlaced` +1 | `AppOsdShowHlRect`, `AppOsdConfigHlRect`, `AppOsdSetHlRect`, `AppOsdShowHlr` |
| `80166fac` | `AppOsdShowHlRect` | 152 |  | `DisplayResourceLock`, `AppOsdSaveHlrContext`, `AppOsdMapHlrVitualCoord`, `GdiShowHlRect`, `DisplayResourceUnlock` | `I43_ShowHLRect`, `OnShowHlRect` |
| `80167044` | `AppOsdConfigHlRect` | 136 |  | `DisplayResourceLock`, `AppOsdSaveHlrContext`, `AppOsdMapHlrVitualCoord`, `GdiConfigHlRect`, `DisplayResourceUnlock` | `I43_ConfigHLRect`, `OnConfigHlRect` |
| `801670cc` | `AppOsdSetHlRect` | 136 |  | `DisplayResourceLock`, `AppOsdSaveHlrContext`, `AppOsdMapHlrVitualCoord`, `GdiSetHlRect`, `DisplayResourceUnlock` | `I43_SetHLRect`, `OnSetHlRect` |
| `80167154` | `AppOsdStretchToDisplay` | 480 | Chiama tramite puntatore | `LayerGetHandle`, `GdiSelectBitmap`, `AppOsdGetEffectiveWindow`, `AppOsdAdjustAspectRatio`, `GdiSelectFont` +5 | `AppOsdCommit`, `AppOsdSetShowBuffer`, `AppOsdScaleSetMode`, `AppSelectDisplayOsd` |
| `80167334` | `AppOsdCommit` | 92 | Dati: `hdcAppOsdShow`, `hdcAppOsdDisplay` | `DisplayResourceLock`, `AppOsdAutoScaleModeIsOn`, `DisplayResourceUnlock`, `AppOsdStretchToDisplay` | `I43_DisplayAction` |
| `80167390` | `AppOsdSetShowBuffer` | 216 | Dati: `psAppOsdInfo`, `hdcAppOsdShow`, `hdcAppOsdDisplay` | `DisplayResourceLock`, `AppOsdAutoScaleModeIsOn`, `AppOsdSelectDisplayContext`, `DisplayResourceUnlock`, `AppOsdCleanup` +1 | `AppSetParamLong` |
| `80167468` | `AppOsdScaleSetMode` | 1184 | Dati: `psAppOsdInfo`, `uiPreviousSelectedOsdBuffer`, `sAppOsdInfo` +6 | `DisplayResourceLock`, `AppOsdAutoScaleModeIsOn`, `AppOsdGetShowBuffer`, `AppOsdGetDrawBuffer`, `DisplayResourceUnlock` +13 | `AppOsdSetAttribute` |
| `80167908` | `AppOsdSetAttribute` | 848 | Dati: `hdcAppOsd`, `sDcOsd8`, `uiHlrVirCoordWidth` +6 | `DisplayResourceLock`, `AppOsdScaleSetMode`, `DisplayResourceUnlock`, `GdiSetInvisibleFrame`, `GdiSetVirtualMode` +14 | `GdiLoadPngEx`, `I43_SetOSDDisplayAttr`, `OnSetOsdDisplayAttr` |
| `80167c58` | `AppOsdShowHlr` | 196 | Dati: `bRectangleActive`, `sRectangle`, `bShowRectangle` | `AppOsdMapHlrVitualCoord`, `GdiSetHlRect`, `GdiConfigHlRect`, `GdiShowHlRect` | `AppSelectDisplayOsd` |
| `80167d1c` | `AppOsdShowFdHlr` | 8 | Vuota: non fa nulla | — | `AppSelectDisplayOsd` |
| `80167d24` | `AppOsdGetOsdDrawContext` | 24 | Dati: `psAppOsdInfo` | — | `DirectOsdGetBuffer` |
| `80167d3c` | `AppOsdNumOfHighLightRectangle` | 8 | Restituisce sempre 2 | — | `AppSelectDisplayOsd` |
| `80167d44` | `AppImageProcessingCreate` | 476 | Testi: `Error in AppImageProcessingCreate() parameters`, `Luma correction version unsupported`, `Gamma correction version unsupported` +1 | `Printf_B`, `PathImageProcessingGetDataSize`, `PoolAllocEx` | `AppCreateImgProcLcLut`, `AppCreateImgProcGcLut`, `AppSetEdgeEnhancement`, `AppSetEdgeEnhancementLpf`, `AppSetEdgeEnhancementFilter` +3 |

## Zcam/Commands/AppImageProcessing.c

37 funzioni, da `80167f20` a `801698c4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80167f20` | `AppSetImageProcessing` | 176 | Testi: `Error: NULL pointer in AppSetImageProcessing()` | `PoolAllocEx`, `memcpy`, `StillOnSetImageProcessing`, `ApsPipeSend`, `Printf_B` | `AppSetParamLong`, `AppSetImageProcessingStillAllModes`, `AppLoadLcLutThruImgProc`, `AppLoadGammaLutThruImgProc`, `AppSetImageProcessingActiveServer` +6 |
| `80167fd0` | `AppSetImageProcessingEnable` | 176 |  | `PoolAllocEx`, `StillOnSetImageProcessingEnable`, `ApsPipeSend` | `AppSetImageProcessingEnableActiveServer`, `I43_SetImageProcessingEnable`, `OnSetImageProcessingEnable` |
| `80168080` | `AppGetImageProcessing` | 112 | Testi: `Error: NULL pointer in AppGetImageProcessing()` | `ApsPipeSend`, `Printf_B` | `AppGetImageProcessingFillIn`, `AppSetEdgeEnhancement`, `AppSetEdgeEnhancementLpf`, `AppSetEdgeEnhancementFilter` |
| `801680f0` | `AppGetImageProcessingFillIn` | 1076 |  | `AppGetImageProcessing`, `memcpy` | `I43_GetImageProcessing` |
| `80168524` | `AppSetImageProcessingStillAllModes` | 72 |  | `AppSetImageProcessing` | `AppSetImageProcessingActiveServer`, `OnSetFormatConvert` |
| `8016856c` | `AppCreateImgProcLcLut` | 232 |  | `AppImageProcessingCreate`, `GetLcLutSize`, `memcpy` | `AppSetParamLong`, `AppLoadLcLutThruImgProc` |
| `80168654` | `AppLoadLcLutThruImgProc` | 340 |  | `AppLoadLcLutResource`, `AppCreateImgProcLcLut`, `AppSetImageProcessing`, `PoolFreeEx` | `StillOnInitSensor`, `OnSetActiveTable` |
| `801687a8` | `AppCreateImgProcGcLut` | 236 |  | `AppImageProcessingCreate`, `GetGcLutSize`, `memcpy`, `AppLoadGammaLutResource`, `PoolFreeEx` | `AppSetParamLong`, `AppLoadGammaLutThruImgProc` |
| `80168894` | `AppLoadGammaLutThruImgProc` | 224 |  | `AppCreateImgProcGcLut`, `AppSetImageProcessing`, `PoolFreeEx` | `StillOnInitSensor`, `OnSetActiveTable` |
| `80168974` | `AppSetImageProcessingActiveServer` | 84 |  | `ServerGetActive`, `AppSetImageProcessingStillAllModes`, `AppSetImageProcessing` | `OnSetChromaCorrection`, `OnSetChromaEnhancement` |
| `801689c8` | `AppSetImageProcessingEnableActiveServer` | 140 |  | `ServerGetActive`, `AppSetImageProcessingEnable` | `StillPreviewInit`, `OnSetChromaCorrection`, `OnSetChromaEnhancement` |
| `80168a54` | `AppImageProcessingFreeDeGammaTableEntry` | 96 | Dati: `pvDeGammaTable` | `PoolFreeEx` | `AppImageProcessingLoadDeGammaTable`, `AppImageProcessingFreeGammaTable`, `StillOnSetImageProcessing` |
| `80168ab4` | `AppImageProcessingGetDeGammaTableEntry` | 44 | Dati: `pvDeGammaTable` | — | `AppImageProcessingDeGammaUpdate`, `AppImageProcessingLoadDeGammaTable`, `AppImageProcessingFreeGammaTable`, `StillImageTuneIpu`, `StillImageTuneIpuC10` |
| `80168ae0` | `AppImageProcessingDeGammaUpdate` | 88 | Dati: `ulPrevIppGammaId` | `AppImageProcessingGetDeGammaTableEntry` | `AppImageProcessingLoadDeGammaTable` |
| `80168b38` | `AppImageProcessingLoadDeGammaTable` | 212 | Dati: `ulPrevIppGammaId` | `AppImageProcessingDeGammaUpdate`, `AppImageProcessingGetDeGammaTableEntry`, `PathSetDeGamma`, `AppImageProcessingFreeDeGammaTableEntry` | `StillPreviewMain`, `RecorderProc`, `StillStreamMain` |
| `80168c0c` | `AppImageProcessingFreeGammaTable` | 200 | Dati: `ulPrevIppGammaId` | `AppImageProcessingGetDeGammaTableEntry`, `AppImageProcessingFreeDeGammaTableEntry` | `StillPreviewMain`, `StillMpeg4Main`, `StillStreamMain` |
| `80168cd4` | `AppImageProcessingModeToDeGammaIndex` | 112 | Testi: `** Invalid image processing mode for IPP Gamma u…`, `Failed assertion '%s' at line %d of '%s'.` | `Printf_B`, `__assfail` | `StillOnSetImageProcessing` |
| `80168d44` | `AppImageProcessingStillModeToGammaTableIndex` | 108 | Testi: `** Invalid still mode for IPP Gamma update`, `Failed assertion '%s' at line %d of '%s'.` | `Printf_B`, `__assfail` | `AppImageProcessingSetIppGammaContext`, `StillPreviewMain`, `StillOnSetImageProcessing`, `RecorderProc`, `StillMpeg4Main` +1 |
| `80168db0` | `AppImageProcessingGetGammaTable` | 44 | Dati: `pvDeGammaTable` | — | `AppImageProcessingSetIppGammaContext` |
| `80168ddc` | `AppImageProcessingSetIppGammaContext` | 320 | Dati: `ulStillNextGammaId`, `ulPrevMode.3`, `ulPrevGammaId.2` +1 | `AppImageProcessingStillModeToGammaTable…`, `AppImageProcessingGetGammaTable`, `PoolAllocEx`, `AppConvertIppGc2IpsGc`, `SensorSetGammaWithId` +1 | `StillOnModeStart`, `StillCaptureImageTuneIpp` |
| `80168f1c` | `AppImageSetGammaTable` | 56 | Dati: `ulStillNextGammaId`, `pvDeGammaTable` | — | `StillOnSetImageProcessing` |
| `80168f54` | `AppGetImageProcessingFilterType` | 56 |  | — | `EditImageGetImageProcessing`, `EditImageSetImageProcessing`, `EditImageSetImageProcessingEnable`, `DirectIPGetIPData`, `StillOnGetImageProcessing` +2 |
| `80168f8c` | `AppGetImageProcessingFilterIndex` | 60 |  | — | `EditImageGetImageProcessing`, `EditImageSetImageProcessing`, `PreviewInit`, `DirectIPGetIPData`, `PreviewReleaseIQFilters` +3 |
| `80168fc8` | `AppImageProcessingIsFilterEnabled` | 136 | Dati: `uiStillImageProcessingEnableTouched`, `uiStillImageProcessingEnable` | — | `AppImageProcessingLoadLscForAnrTableToS…`, `AppImageProcessingLoadLscForAnrTable` |
| `80169050` | `AppIpuHqImageProcessingIsFilterEnabled` | 136 | Dati: `uiIpuHqImageProcessingEnableTouched`, `uiIpuHqImageProcessingEnable` | — | `CaptureOnFileCreate` |
| `801690d8` | `AppImageProcessingStillModeToLscForAnrTableIndex` | 184 | Testi: `** Invalid still mode for IPU-LSC update`, `Failed assertion '%s' at line %d of '%s'.`. Dati: `uiStillImageProcessingEnableTouched` | `Printf_B`, `__assfail` | `AppImageProcessingLoadLscForAnrTableToS…`, `AppImageProcessingSetLscForAnrContext`, `StillPreviewMain`, `StillOnSetImageProcessing`, `StillOnSetImageProcessingEnable` +3 |
| `80169190` | `AppImageProcessingGetLscForAnrTableEntry` | 36 | Dati: `pvLscTable` | — | `AppImageProcessingLscForAnrUpdate`, `AppImageProcessingLoadLscForAnrTableToS…`, `AppImageProcessingLoadLscForAnrTable`, `AppImageProcessingFreeLscForAnrTable` |
| `801691b4` | `AppImageProcessingLscForAnrUpdate` | 88 | Dati: `ulPrevLscId` | `AppImageProcessingGetLscForAnrTableEntry` | `AppImageProcessingLoadLscForAnrTable` |
| `8016920c` | `AppImageProcessingLoadLscForAnrTableToSensor` | 296 | Dati: `ulNextLscId`, `ulPrevLscId` | `AppImageProcessingStillModeToLscForAnrT…`, `AppImageProcessingGetLscForAnrTableEntry`, `AppImageProcessingIsFilterEnabled`, `SensorSetLscForAnrWithIdEnable`, `SensorSetLscForAnrWithId` | `StillStartMode` |
| `80169334` | `AppImageProcessingFreeLscForAnrTableEntry` | 96 | Dati: `pvLscTable` | `PoolFreeEx` | `AppImageProcessingLoadLscForAnrTable`, `AppImageProcessingFreeLscForAnrTable`, `StillOnSetImageProcessing` |
| `80169394` | `AppImageProcessingLoadLscForAnrTable` | 700 | Dati: `uiStillMode`, `txStillImgMutex`, `uiStillImageProcessingEnable` +3 | `AppImageProcessingIsFilterEnabled`, `AppImageProcessingLscForAnrUpdate`, `_tx_mutex_get`, `_tx_mutex_put`, `StillMpeg4ImgProcessUpdate` +3 | `StillPreviewMain`, `RecorderProc`, `StillStreamMain` |
| `80169650` | `AppImageProcessingFreeLscForAnrTable` | 200 | Dati: `ulPrevLscId` | `AppImageProcessingGetLscForAnrTableEntry`, `AppImageProcessingFreeLscForAnrTableEnt…` | `StillPreviewMain`, `StillMpeg4Main`, `StillStreamMain` |
| `80169718` | `AppImageProcessingGetLscForAnrTable` | 36 | Dati: `pvLscTable` | — | `AppImageProcessingSetLscForAnrContext` |
| `8016973c` | `AppImageProcessingSetLscForAnrContext` | 204 | Dati: `ulNextLscId`, `ulPrevMode.1`, `ulPrevLscIdLocal.0` +1 | `AppImageProcessingStillModeToLscForAnrT…`, `AppImageProcessingGetLscForAnrTable`, `SensorSetLscForAnrWithId` | `StillOnModeStart`, `StillCaptureImageTuneIpp` |
| `80169808` | `AppImageSetLscForAnrTable` | 56 | Dati: `ulNextLscId`, `pvLscTable` | — | `StillOnSetImageProcessing` |
| `80169840` | `AppImageProcessingSetDigitalAmplification` | 132 | Dati: `uiStillImageProcessingEnable`, `uiStillMode`, `pvIppImageProcessing` +1 | `SensorSetAmplification` | `StillOnModeStart` |
| `801698c4` | `AppSetImageProcessingInputWindow` | 148 |  | `PoolAllocEx`, `ApsPipeSend` | `I43_SetImageProcessingInputWindow` |

## Tra Zcam/Commands/AppImageProcessing.c e Zcam/Servers/Browse/Image/EditImage.c

2 funzioni, da `80169958` a `801699bc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80169958` | `EditImageDrc` | 100 |  | `DrcSetEnableZLightCallback`, `DrcProcessImage` | `BrowseOnEditImageDrc` |
| `801699bc` | `EditImageRotate` | 256 | Dati: `uiBrowseImageFormat` | `ApsRotate444ImageInplace`, `BrowseImageUpdate`, `ApsRotateYUV422Image` | `BrowseOnEditImageRotate`, `BrowseOnEditImageRotatePreProcess`, `BrowseOnEditImageRotateDisplay` |

## Zcam/Servers/Browse/Image/EditImage.c

15 funzioni, da `80169abc` a `8016c30c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80169abc` | `EditImageScale` | 752 | Testi: `Can't reallocate buffer to fit final image. Old …`, `psImageBuffer: %d %d %d %d %d %d 0x%X`. Dati: `uiBrowseImageFormat`, `_libc_data` | `PoolAllocEx`, `StretchBltImage`, `ApsIsImageTightAlloc`, `ApsIsImageOverlappedBufferEnable`, `PoolFreeEx` +5 | `BrowseOnEditImageScale`, `BrowseOnEditImageSave`, `ApsEditMovieCreateThm` |
| `80169dac` | `EditImageCrop` | 476 | Dati: `uiBrowseImageFormat` | `StretchBltImage`, `BrowseImageUpdate` | `BrowseOnEditImageCrop` |
| `80169f88` | `EditImageFlip` | 84 | Dati: `uiBrowseImageFormat` | `ApsFlipFrameBuffer` | `BrowseOnEditImageFlip` |
| `80169fdc` | `EditImageLdc` | 36 | Breve; unica chiamata a `LdcProcessImage`. Dati: `pvBrowseAppImageProcessing` | `LdcProcessImage` | `BrowseOnEditImageLdc` |
| `8016a000` | `EditImageThumbCreate` | 500 |  | `PoolAllocEx`, `ApsCleanYuvBuffer`, `StretchBltImage`, `PoolFreeEx` | `EditImageSave` |
| `8016a1f4` | `EditImageSave` | 3288 | Testi: `EditImage - %d %d %d %d`, `EditImageSave - Using compression ratio %d`, `EditImageSave - Estimated file size=%d` +7. Dati: `ulAppMakerNoteSize`, `uiBrowseImageFormat`, `bEditImageCustomProcessing` +24 | `Printf_B`, `AppTiffGetDbHandle`, `AppMediaGetCurrentIdFunc`, `AppGetCurrentObject`, `ApsDcfGetFilePath` +26 | `BrowseOnEditImageSave` |
| `8016aecc` | `EditImageSaveThm` | 1220 | Testi: `THM`, `EditImageSave - Using compression ratio %d`, `EditImageSave - Estimated file size=%d` +4. Dati: `uiBrowseImageFormat`, `uwJpegCutThreshold`, `uiStillImageCrIndex` | `Printf_B`, `ApsCmpGetScaleFactor`, `ApsCmpGetCodeSizeByCr`, `PoolAllocEx`, `AppTiffGetDbHandle` +11 | `ApsEditMovieCreateThm` |
| `8016b390` | `EditImageSetCsprFilter` | 132 | Dati: `txBrowseImgMutex`, `uiBrowseImgProcessUpdate`, `psBrowseCsprFilter` | `_tx_mutex_get`, `PoolFreeEx`, `_tx_mutex_put` | `BrowseServer` |
| `8016b414` | `EditImageGetImageProcessing` | 288 | Dati: `pvBrowseImageProcessing`, `pvBrowseAppImageProcessing`, `pvBrowseIpuHqImageProcessing` +1 | `AppGetImageProcessingFilterType`, `AppGetImageProcessingFilterIndex` | `BrowseServer` |
| `8016b534` | `EditImageSetImageProcessing` | 1068 | Dati: `txBrowseImgMutex`, `uiBrowseImgProcessUpdate`, `ulBrowseImgProcessConf` +4 | `AppGetImageProcessingFilterType`, `AppGetImageProcessingFilterIndex`, `_tx_mutex_get`, `PoolFreeEx`, `_tx_mutex_put` +4 | `BrowseServer` |
| `8016b960` | `EditImageSetImageProcessingEnable` | 688 | Dati: `txBrowseImgMutex`, `uiBrowseImgProcessUpdate`, `ulBrowseImgProcessConf` +2 | `AppGetImageProcessingFilterType`, `_tx_mutex_get`, `PoolFreeEx`, `_tx_mutex_put` | `BrowseServer` |
| `8016bc10` | `ImgProcessUpdate` | 1032 | Dati: `txBrowseImgMutex`, `pvBrowseImageProcessing` | `_tx_mutex_get`, `PathSetImageProcConf`, `_tx_mutex_put`, `PathSetImageProcessing` | `EditImageRunPath` |
| `8016c018` | `ImgProcessUpdateHq` | 336 | Dati: `txBrowseImgMutex`, `pvBrowseIpuHqImageProcessing` | `_tx_mutex_get`, `PathImageProcessingEnable`, `_tx_mutex_put`, `PathSetImageProcessing` | `EditImageRunPath` |
| `8016c168` | `EditImageRunPath` | 420 |  | `PathCreate`, `PathSetBufferById`, `ImgProcessUpdate`, `ImgProcessUpdateHq`, `PathSubmit` +6 | `EditImageProcessInPlaceFcInc`, `EditImageProcessInPlace` |
| `8016c30c` | `EditImageProcessInPlaceFcInc` | 912 |  | `PoolAllocEx`, `memcpy`, `EditImageRunPath`, `PoolFreeEx` | `EditImageProcess` |

## Tra Zcam/Servers/Browse/Image/EditImage.c e Zcam/Servers/Browse/Common/BrowseCommon.c

23 funzioni, da `8016c69c` a `8016cde4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8016c69c` | `EditImageOverlappedBufferCopy` | 140 |  | `DmaBlockCopyBottomUp` | `EditImageProcessInPlace` |
| `8016c728` | `EditImageProcessInPlace` | 368 | Testi: `Invalid OverlappedBuffer!!!`. Dati: `ulBrowseImgProcessConfHq`, `uiBrowseImgProcessUpdate`, `uiBrowseImgProcessUpdateHq` +1 | `ApsGetImageOverlappedOffsets`, `Printf_B`, `EditImageOverlappedBufferCopy`, `EditImageRunPath` | `EditImageProcess` |
| `8016c898` | `EditImageProcess` | 476 | Testi: `%s`, `EditImageProcess: Enable PRMID_PLAYBACK_OVERLAPP…`. Dati: `bEditImageCustomProcessing`, `HceEditImageCustomPostProcessing`, `HceFdtaResultCb` | `AppGetDramBlockBuffer`, `ApsIsImageOverlappedBufferEnable`, `EditImageProcessInPlace`, `AppSetStatusInfo`, `AppSetStatusEvent` +5 | `BrowseServer` |
| `8016ca74` | `I43_PipLayerCreate` | 40 | Breve; unica chiamata a `AppPipLayerCreate` | `AppPipLayerCreate` | `Animation_Create`, `temp_code`, `Test_Init`, `CreateAngleShot`, `DrawJPG` |
| `8016ca9c` | `I43_PipLayerCustomCreate` | 32 | Breve; unica chiamata a `AppPipLayerCustomCreate` | `AppPipLayerCustomCreate` | — |
| `8016cabc` | `I43_PipLayerDestroy` | 32 | Breve; unica chiamata a `AppPipLayerDestroy` | `AppPipLayerDestroy` | `temp_code`, `Animation_Destory_Normal`, `Animation_Destory_Fast`, `DestroyAngleshot`, `DestroyBG` |
| `8016cadc` | `I43_PipLayerShow` | 36 | Breve; unica chiamata a `AppPipLayerShow` | `AppPipLayerShow` | `Animation_Show`, `Animation_Create`, `temp_code`, `Animation_Destory_Normal`, `Animation_Destory_Fast` +6 |
| `8016cb00` | `I43_PipSetAttrib` | 56 |  | `AppPipSetAttrib` | `Animation_Create`, `temp_code`, `Test_Init`, `SetCaptureEffectAngleShot`, `CreateAngleShot` +1 |
| `8016cb38` | `I43_PipModeActivate` | 32 | Breve; unica chiamata a `AppPipModeActivate` | `AppPipModeActivate` | `Animation_Show`, `Animation_Pause`, `temp_code`, `Animation_Destory_Normal`, `Animation_Destory_Fast` +8 |
| `8016cb58` | `I43_PipAddPhotoFrame` | 44 | Breve; unica chiamata a `AppPipAddPhotoFrame` | `AppPipAddPhotoFrame` | `MonitorPhotoFrame`, `MonitorPframe` |
| `8016cb84` | `I43_PipSetPhotoFrameGeometry` | 40 | Breve; unica chiamata a `AppPipSetPhotoFrameGeometry` | `AppPipSetPhotoFrameGeometry` | `MonitorPfWindow` |
| `8016cbac` | `I43_PipUtilityLayerRender` | 40 | Breve; unica chiamata a `AppPipUtilityLayerRender` | `AppPipUtilityLayerRender` | `SlideEffect_ZoomResize`, `SlideEffect_DrawSlideImage`, `SlideEffect_DrawRotate`, `SlideShow_EffectDraw` |
| `8016cbd4` | `I43_PipUtilityEffectCreateAndRender` | 40 | Breve; unica chiamata a `AppPipUtilityEffectCreateAndRender` | `AppPipUtilityEffectCreateAndRender` | — |
| `8016cbfc` | `I43_PipUtilityEffectStepAndRender` | 40 | Breve; unica chiamata a `AppPipUtilityEffectStepAndRender` | `AppPipUtilityEffectStepAndRender` | — |
| `8016cc24` | `I43_PipUtilityEffectDestroy` | 32 | Breve; unica chiamata a `AppPipLayerDestroy` | `AppPipLayerDestroy` | — |
| `8016cc44` | `I43_ConfigButtonDrvEx` | 36 | Breve; unica chiamata a `AppButtonConfig` | `AppButtonConfig` | `Btn_ConfigFExtGPIOButtonDrv`, `Btn_ConfigPWMButtonDrv`, `Btn_ConfigUARTButtonDrv`, `ConfigButtonRepeatDelay`, `ButtonInit` |
| `8016cc68` | `I43_ButtonEnable` | 40 | Breve; unica chiamata a `AppButtonConfig` | `AppButtonConfig` | `Hce_ButtonEnable` |
| `8016cc90` | `ApsPipHceCallback` | 120 | Chiama tramite puntatore | `HcePipEffectCustomHwDraw` | via puntatore: `ApsPipInit` |
| `8016cd08` | `ApsPipHostPost` | 72 |  | `HostPostMessage` | via puntatore: `ApsPipInit` |
| `8016cd50` | `ApsPipSetStatusEvent` | 12 | Breve; unica chiamata a `AppSetStatusEvent` | `AppSetStatusEvent` | via puntatore: `ApsPipInit` |
| `8016cd5c` | `ApsPipInvertThesholdPolarity` | 16 | Dati: `bPhotoFrameThresholdPolarity` | — | via puntatore: `ApsPipInit` |
| `8016cd6c` | `ApsPipInit` | 120 | Dati: `hAppGrFont`, `hdcAppGr` | `PipInit` | `AppInit` |
| `8016cde4` | `BrowseReduceHighResolution` | 232 |  | `DisplayGetCaps` | `BrowseIndexDisplayScreen` |

## Zcam/Servers/Browse/Common/BrowseCommon.c

1 funzioni, da `8016cecc` a `8016cecc`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8016cecc` | `BrowseGetMovieHandle` | 120 | Testi: `Unsupported option`. Dati: `uiBrowseMode` | `OsSysHaltEx`, `BrowseMpeg4GetMovieHandle` | `ApsEditMovieRetreaveChapterList` |

## Tra Zcam/Servers/Browse/Common/BrowseCommon.c e Zcam/Api/ApiSensor.c

32 funzioni, da `8016cf44` a `8016e464`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8016cf44` | `AeCalculateLumaPercentThreshold` | 188 | Dati: `sAe`, `uwAeHistogramSampleCount`, `uwAeHistogram` +1 | `Printf_B` | `AeProcessFrame` |
| `8016d000` | `AeCalculateWall` | 544 | Dati: `sAe`, `uiAeRegionSum`, `uiAeRegionCount` +6 | `memset`, `Printf_B` | `AeProcessFrame` |
| `8016d220` | `AeGetConvergeThreshold` | 12 | Restituisce `uiConvergeThreshold` | — | `AeCalculateEvStep` |
| `8016d22c` | `AeCalculateEvStep` | 644 | Dati: `sAe`, `iAeStepThreshold`, `wAeEvStep` +2 | `AeGetConvergeThreshold`, `Log2` | `AeProcessFrame` |
| `8016d4b0` | `AeVerdict` | 572 | Dati: `sAe`, `wAeEvStep` | `HostPostMessage`, `AppSetStatusEvent`, `SensorStrobeEnable` | `AeProcessFrame` |
| `8016d6ec` | `AeProcessFrame` | 148 | Dati: `uiAeWall`, `uiAeThreshold` | `AeCalculateWall`, `AeCalculateLumaPercentThreshold`, `AeCalculateEvStep`, `AeVerdict` | `AePreviewProcess` |
| `8016d780` | `AeSetConvergeThreshold` | 12 | Imposta `uiConvergeThreshold` | — | `AppSetParamLong` |
| `8016d78c` | `AeGetWallBeforeGamma` | 12 | Restituisce `uiWallBeforeGamma` | — | `AppGetParamLong` |
| `8016d798` | `AfInit` | 280 | Testi: `A:\AF.BIN`, `F.BIN`. Dati: `sAf`, `bForceAfsMechanism`, `byForceAfsRoiMode` | `HceGetResourceTable`, `memset`, `AppResourceRead`, `StatisticsUseAfs`, `StatisticsRegisterProcessFuncCapture` +1 | `StillOnInit` |
| `8016d8b0` | `AfStatPreviewOpen` | 156 | Dati: `sAf`, `hAfStat` | `SensorSetAfmWindow`, `StatisticsAfSetThresholds`, `StatisticsAfSetMode`, `StatisticsOpen` | `StillAfMain`, `StatisticsAf` |
| `8016d94c` | `AfStatPreviewClose` | 12 | Breve; unica chiamata a `StatisticsClose`. Dati: `hAfStat` | `StatisticsClose` | `StillAfMain`, `StatisticsAf` |
| `8016d958` | `AfStatGetSampleLine` | 280 | Dati: `uiAfLinesReady`, `hAfStat`, `uiAfStatSubWindowsY` | `StatisticsRead`, `StatisticsGetCaps`, `SensorClearEvent` | `DspDrv_Zoran_Get_AfStat`, `AfStatProcessFrame` |
| `8016da70` | `AfStatProcessFrame` | 344 | Dati: `pbyAfStatBuffer` | `AfStatGetSampleLine` | `AfStatPreviewProcess` |
| `8016dbc8` | `AfStatPreviewProcess` | 332 | Testi: `f - %d (%d)`. Dati: `uiAfStatSubWindowsX`, `uiAfStatSubWindowsY`, `pbyAfStatBuffer` +5 | `AfStatProcessFrame`, `SensorGetCurrentFrame`, `AfStatOpenProcessFrame`, `StatisticsRelease`, `HostPostMessage` +2 | `StillAfMain`, `StillAaaMain`, `StatisticsAf` |
| `8016dd14` | `AfStatGetSampleLineCapture` | 336 | Dati: `uiAfLinesReady`, `hAfStat`, `uiAfStatSubWindowsY` +1 | `StatisticsRead`, `StatisticsGetCaps`, `SensorClearEvent` | `AfStatOpenProcessFrameCapture` |
| `8016de64` | `AfStatSetRequestedDimensions` | 156 | Dati: `sAf` | `SensorSetAfmWindow` | `AppConfigSubWindowsAF`, `AppAfSubWindowsSetDimensions` |
| `8016df00` | `AfSetMode` | 60 | Dati: `sAf` | `StatisticsAfSetMode` | `AppConfigSubWindowsAF`, `AppAfSetMode` |
| `8016df3c` | `AfStatSetNoise` | 28 | Dati: `sAf` | — | `AppConfigSubWindowsAF` |
| `8016df58` | `AfStatSetThresholds` | 8 | Vuota: non fa nulla | — | `AppConfigSubWindowsAF` |
| `8016df60` | `AfStatGetEdges` | 80 | Dati: `uiAfStatSubWindowsX`, `uiAfStatSubWindowsY`, `pbyAfStatTempBuffer` | — | `AppAfStatGetEdges` |
| `8016dfb0` | `AfWinSetDimensions` | 132 | Dati: `bForceAfsMechanism`, `sAf`, `byForceAfsRoiMode` | `SensorSetAfsWindow` | `AppAfWinSetDimensions` |
| `8016e034` | `AfSetThresholds` | 72 | Dati: `bForceAfsMechanism`, `sAf` | `StatisticsAfSetThresholds` | `AppAfSetThresholds` |
| `8016e07c` | `AfWinGetEdgeValues` | 72 | Dati: `ulAfWinEdgeX2`, `ulAfWinEdgeY2`, `ulAfWinEdgeX4` | — | `AppAfWinGetValues` |
| `8016e0c4` | `AfWinOpen` | 256 | Dati: `bForceAfsMechanism`, `sAf`, `ulAfWinEdgeX2` +4 | `SensorSetAfsWindow`, `StatisticsAfSetThresholds`, `StatisticsAfSetMode`, `StatisticsOpen` | — |
| `8016e1c4` | `AfWinPreviewProcess` | 348 | Testi: `fs - %05d (%d) : %010d %010d %010d`. Dati: `bStatDebug`, `pbyAfWinBuffer`, `hAfWin` +3 | `StatisticsRead`, `StatisticsGetCaps`, `SensorClearEvent`, `Printf_B`, `StatisticsRelease` +2 | `StatisticsAf` |
| `8016e320` | `AfWinClose` | 12 | Breve; unica chiamata a `StatisticsClose`. Dati: `hAfWin` | `StatisticsClose` | — |
| `8016e32c` | `AfCaptureProcessFrame` | 152 | Dati: `uiAfStatSubWindowsX`, `uiAfStatSubWindowsY`, `uiAfLinesReady` | `SensorGetCurrentFrame`, `AfStatOpenProcessFrameCapture` | via puntatore: `AfInit` |
| `8016e3c4` | `I43_SetPreviewExposure` | 40 | Breve; unica chiamata a `AppSetExposure` | `AppSetExposure` | `MonitorExposureManual` |
| `8016e3ec` | `I43_SetPreviewAgc` | 40 | Breve; unica chiamata a `AppSetExposure` | `AppSetExposure` | — |
| `8016e414` | `I43_SetCaptureExposure` | 40 | Breve; unica chiamata a `AppSetExposure` | `AppSetExposure` | — |
| `8016e43c` | `I43_SetCaptureAgc` | 40 | Breve; unica chiamata a `AppSetExposure` | `AppSetExposure` | — |
| `8016e464` | `I43_ConfigAEParams` | 40 | Breve; unica chiamata a `AppConfigAeParams` | `AppConfigAeParams` | `HceSensorInit`, `MonitorAeConfig` |

## Zcam/Api/ApiSensor.c

16 funzioni, da `8016e48c` a `8016e7fc`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8016e48c` | `I43_SetCCD` | 152 | Dati: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppSetCcd`, `OsSysHaltEx` | — |
| `8016e524` | `I43_GetPreviewExposure` | 48 | Breve; unica chiamata a `AppGetExposure` | `AppGetExposure` | `MonitorExposureManual` |
| `8016e554` | `I43_GetPreviewAgc` | 48 | Breve; unica chiamata a `AppGetExposure` | `AppGetExposure` | — |
| `8016e584` | `I43_GetCaptureExposure` | 48 | Breve; unica chiamata a `AppGetExposure` | `AppGetExposure` | — |
| `8016e5b4` | `I43_GetCaptureAgc` | 48 | Breve; unica chiamata a `AppGetExposure` | `AppGetExposure` | — |
| `8016e5e4` | `I43_SetPreviewExposureLimits` | 56 |  | `AppSetExpLimits` | — |
| `8016e61c` | `I43_SetCaptureExposureLimits` | 64 |  | `AppSetExpLimits` | — |
| `8016e65c` | `I43_SetAWBSpeed` | 8 | Restituisce sempre 0 | — | — |
| `8016e664` | `I43_SetAWBCTC` | 32 | Breve; unica chiamata a `AppSetAwbCtc` | `AppSetAwbCtc` | — |
| `8016e684` | `I43_LoadAwbCtLut` | 32 | Breve; unica chiamata a `AppSetAwbCtLut` | `AppSetAwbCtLut` | — |
| `8016e6a4` | `I43_SetAWBWeightLUTs` | 120 | Dati: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppSetAwbWeightLuts`, `OsSysHaltEx` | — |
| `8016e71c` | `I43_SetSensorWindow` | 56 |  | `AppSetSensorWindow` | `SensorConfigCapture`, `SensorConfigView`, `SdiConfigVideo`, `AeHWSetSensorWindow`, `AeHWLDCCropSensorConfigforLSC` +1 |
| `8016e754` | `I43_GetSensorWindow` | 84 |  | `AppGetSensorWindow` | — |
| `8016e7a8` | `I43_SetStatisticsPattern` | 40 | Breve; unica chiamata a `AppSetStatisticsPattern` | `AppSetStatisticsPattern` | `AeHWSetStatisticsPattern`, `DspDrv_Set_AfResrc_Reback`, `DspDrv_Set_AfResrc`, `HceMain`, `Adj_IRCheck_Capture` +38 |
| `8016e7d0` | `I43_SensorShutterConfig` | 44 | Breve; unica chiamata a `SensorShutterConfig` | `SensorShutterConfig` | `AeHWSetShutterConfig` |
| `8016e7fc` | `I43_SetCustomExposure` | 188 | Dati: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppSetCustomExposure`, `OsSysHaltEx` | — |

## Tra Zcam/Api/ApiSensor.c e Zcam/Servers/Browse/Index/Index.c

4 funzioni, da `8016e8b8` a `8016ea64`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8016e8b8` | `I43_ConfigSensorInterface` | 32 | Breve; unica chiamata a `AppSensorInterfaceConfig` | `AppSensorInterfaceConfig` | — |
| `8016e8d8` | `IndexGetLockedObjectsNumber` | 176 |  | `AppDcfGetCurrentHandle`, `DcfGetRootHandle`, `DcfGetInfo`, `AppDcfGetObjectInfo` | `IndexDrawScreen`, `BrowseIndexShift` |
| `8016e988` | `IndexGetDcfIndexByIndex` | 220 | Dati: `sIndexCfg` | `AppDcfGetCurrentHandle`, `DcfGetRootHandle`, `DcfGetInfo`, `AppDcfGetObjectInfo` | `IndexDrawObject`, `BrowseIndexShift`, `BrowseIndexGetFirst` |
| `8016ea64` | `IndexGetIndexByDcfIndex` | 232 | Dati: `sIndexCfg` | `AppDcfGetCurrentHandle`, `DcfGetRootHandle`, `DcfGetInfo`, `AppDcfGetObjectInfo` | `IndexDrawScreen`, `BrowseIndexSelectCurrentObject` |

## Zcam/Servers/Browse/Index/Index.c

10 funzioni, da `8016eb4c` a `80170520`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8016eb4c` | `IndexDrawObject` | 2240 | Testi: `ConvertImgProcStructToPathParam()`. Dati: `sIndexCfg`, `puwIndexStatusArray`, `acIndexErrorFilePicturePath` +4 | `IndexGetDcfIndexByIndex`, `AppDcfGetObjectInfo`, `ApsLoadObject`, `AppSetStatusInfo`, `PoolFreeEx` +12 | `IndexSelect`, `IndexDrawScreen` |
| `8016f40c` | `IndexSelect` | 604 | Dati: `sIndexCfg`, `hIndexDc`, `uiIndexFirstObj` +1 | `GdiSetBorder`, `GdiSetRect`, `GdiOffsetRect`, `GdiGetDisplayMemoryBuffer`, `GdiGetRectWidth` +6 | `IndexDrawScreen`, `BrowseIndexSelectCurrentObject` |
| `8016f668` | `BrowseIndexDisplayScreen` | 1080 | Dati: `hIndexDc`, `rcIndexScreen`, `uiIndexFbCurrent` +6 | `LayerGetHandle`, `_tx_mutex_get`, `GdiGetDisplayMemoryBuffer`, `GdiGetRectWidth`, `GdiGetRectHeight` +14 | `IndexDrawScreen`, `BrowseIndexSelectCurrentObject`, `BrowseIndexDoPip`, `BrowseOnDisplayWindow` |
| `8016faa0` | `IndexDrawScreen` | 1652 | Dati: `sIndexCfg`, `puwIndexStatusArray`, `hIndexDc` +4 | `AppSetStatusMode`, `HostPostMessage`, `memset`, `AppDcfGetCurrentHandle`, `DcfGetRootHandle` +22 | `BrowseIndexSelectCurrentObject`, `BrowseIndexStart` |
| `80170114` | `BrowseIndexSelectCurrentObject` | 160 | Dati: `uiIndexSelectedObj`, `uiIndexFirstObj`, `uiIndexLastObj` | `IndexSelect`, `AppGetCurrentObject`, `IndexGetIndexByDcfIndex`, `IndexDrawScreen`, `BrowseIndexDisplayScreen` | `BrowseIndexShift`, `BrowseOnIndexSetCurrentImage` |
| `801701b4` | `BrowseIndexShift` | 252 | Dati: `sIndexCfg`, `uiIndexSelectedObj` | `AppDcfGetCurrentHandle`, `DcfGetRootHandle`, `DcfGetInfo`, `IndexGetDcfIndexByIndex`, `AppMediaGetCurrentIdFunc` +5 | `BrowseOnIndexShift` |
| `801702b0` | `BrowseIndexConfig` | 80 | Dati: `sIndexCfg` | — | `BrowseOnIndexConfig` |
| `80170300` | `BrowseIndexGetFirst` | 12 | Breve; unica chiamata a `IndexGetDcfIndexByIndex`. Dati: `uiIndexFirstObj` | `IndexGetDcfIndexByIndex` | `BrowseOnIndexQuery`, `BrowseOnIndexGetFirst` |
| `8017030c` | `BrowseIndexStart` | 532 | Dati: `uiBrowseMode`, `sDcYuv`, `sIndexCfg` +4 | `IndexDrawScreen`, `GdiCreateDisplayContextEx`, `GdiCreateCompatibleBitmapEx`, `DisplayGetCaps`, `PoolAllocEx` +1 | `BrowseStartMode` |
| `80170520` | `BrowseIndexEnd` | 236 | Testi: `BrowseIndexEnd`. Dati: `ptxIndexPip`, `hIndexDc`, `pbyIndexFb` +2 | `Printf_B`, `LayerGetHandle`, `LayerShow`, `GdiDeleteDisplayContext`, `PoolFreeEx` +2 | `BrowseEndMode` |
