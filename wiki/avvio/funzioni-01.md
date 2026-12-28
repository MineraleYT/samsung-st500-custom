# Avvio e accensione: funzioni, parte 1 di 1

[Inizio](../README.md) · [Avvio e accensione](README.md)

## Vettori ed entry point

3 funzioni, da `80000600` a `8000076c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80000600` | `_start` | 224 | Dati: `IPC_ProcForBoot`, `_sp` | `main` | — |
| `800006e0` | `tlb_map_zero` | 72 |  | — | `MonitorTlb` |
| `8000076c` | `main` | 372 | Dati: `TheUfiCmd`, `__bss_end`, `__sbss_start` +1 | `READ_HW_VER_C10`, `memset`, `DebugEnableAllPrints`, `CguInit`, `InitializeUnitPower` +4 | `_start`, `CopRtosDone` |

## Configurazione scheda e LCD all'accensione

41 funzioni, da `80000bb4` a `80002c78`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80000bb4` | `pthread_mutex_unlock` | 8 | Restituisce sempre 0 | — | `_ioballoc`, `atexit`, `exit` |
| `80000bbc` | `_libc_private_storage` | 8 |  | — | `gmtime`, `offtime`, `strtok`, `localtime`, `rand` +1 |
| `80000bc4` | `HceRegisterSensor` | 8 | Breve; unica chiamata a `SensorRegisterSony677_5140GG` | `SensorRegisterSony677_5140GG` | `AppInitSensorProc` |
| `80000bcc` | `HceRegisterAudioCodec` | 40 | Testi: `CODEC = ASC` | `AudioCodecRegisterAsc`, `Printf_B` | in tabella: `sSectionInit` |
| `80000bf4` | `HceGetExternalCardType` | 36 | Breve; unica chiamata a `Printf_B`. Testi: `EXT = SD` | `Printf_B` | `AppPreInit`, `DirectFastBootResourceWrite`, `DirectFastBootResourceLoadEx` |
| `80000c18` | `HceGetExternalSecondaryCardType` | 36 | Breve; unica chiamata a `Printf_B`. Testi: `EXT SEC. = SD` | `Printf_B` | `AppPreInit`, `DirectFastBootResourceWrite`, `DirectFastBootResourceLoadEx` |
| `80000c3c` | `HceGetResDriveInfo` | 8 | Restituisce sempre 2 | — | `FcuMediaInfoInit`, `AppFbLoader`, `AppMediaDriverInit`, `AppPreInit` |
| `80000c44` | `HceGetResidentMemoryType` | 36 | Breve; unica chiamata a `Printf_B`. Testi: `RES = NAND_NSR` | `Printf_B` | `AppFbLoader`, `AppLoadSecondarySegments`, `AppFcuInit`, `AppMediaDriverInit`, `AppBootSectionInit` +3 |
| `80000cfc` | `HceGetMonitorType` | 32 | Breve; unica chiamata a `DebugEnableAllPrints` | `DebugEnableAllPrints` | `UartGetActivePort`, `OpenUartPort`, `AppInitDebug`, `AppInitEnablePrints`, `AgentOnInit` +1 |
| `80000d1c` | `HceGetHostThreadsNumber` | 8 | Restituisce sempre 12 | — | `tx_application_define` |
| `80000d24` | `HceIsCamonG` | 8 | Restituisce sempre 0 | — | `HceCitizenEvfInitSerialPins`, `HceAuoA025BN02SerialPins`, `Init`, `MonitorPowerKillall`, `MonitorDlcd` +3 |
| `80000d2c` | `HceIsCamminiExt` | 8 | Restituisce sempre 0 | — | `AppMediaDetectCardStatus` |
| `80000d34` | `HceSecondaryBootDelay` | 8 | Restituisce sempre 0 | — | `AppBootPrimary` |
| `80000d3c` | `HceFastBootReturnTotalSections` | 8 | Restituisce sempre 4 | — | `AppPrintVersion`, `AppLoadFinish`, `AppFbLoader`, `AppAfbLoader`, `AppBootSectionInit` |
| `80000d44` | `HceGetSmallPoolSize` | 12 |  | — | `tx_application_define` |
| `80000d50` | `HceGetMaxVirBlocksPerZone` | 8 | Restituisce sempre 1000 | — | `FcuMediaInfoInit` |
| `80000d58` | `HceSysHaltHandler` | 80 | Dati: `S_info` | `I43_CECDumpDebugBuf`, `HCE_SetDisplayMode`, `I43_PowerOff`, `Display_LCDOff` | via puntatore: `AppInitSysCheck` |
| `80000da8` | `HceFastBootWaitEventRequest` | 116 | Dati: `gModeStatus`, `S_info` | — | `AppMediaSynch` |
| `80000e1c` | `HceFastBootQueryMountPartition` | 16 |  | — | `AppBootSectionInit` |
| `80000e2c` | `HceFastBootSectionMarkers` | 188 | Dati: `__fb_section_1_end`, `__fb_section_2_start`, `__fb_section_2_end` +4 | — | `AppPrintVersion`, `AppBootSectionInit` |
| `80000ee8` | `HceFastBootGetConfig` | 20 |  | — | `AppFbLoader`, `AppAfbLoader`, `AppBootSectionInit` |
| `80000efc` | `HceGetResourceTable` | 808 | Dati: `byBaseNlgf.31`, `byAe.0`, `byAwbcfg.1` +29 | — | `AfInit`, `AeInit`, `ConvertImgProcStructToPathParam`, `AwbLoadCtcTable`, `AwbInit` +2 |
| `80001224` | `HceConfigPins` | 8 | Restituisce sempre 0 | — | `AppInitPin` |
| `8000122c` | `HceThreadXStart` | 8 | Vuota: non fa nulla | — | `tx_application_define` |
| `80001234` | `HceNandSetWriteProtect` | 48 |  | — | `AppPreInit` |
| `80001264` | `HceDlcdSetPins` | 132 |  | `I43_SelectGPIOEx`, `I43_ConfigGPIOEx` | `TopplyDlcdInit`, `AuoDlcdInit`, `HceCitizenEvfSerial`, `HceAuoA025BN02Serial`, `HceDlcdInit` +2 |
| `800012e8` | `TopplyDlcdCSReset` | 8 | Vuota: non fa nulla | — | `MDSendCommand` |
| `800012f0` | `TopplyDlcdInit_SP` | 8 | Restituisce sempre 1 | — | `HceDlcdInit` |
| `800012f8` | `TopplyDlcdInit` | 44 | Testi: `TopplyDlcdInit ...` | `HceDlcdSetPins`, `Printf_B` | `HceDlcdInit` |
| `80001324` | `CasioDlcdSendData` | 260 |  | `I43_SetGPIOEx` | `HceDlcdInit` |
| `80001428` | `SecSendData` | 312 |  | `I43_SetGPIOEx` | `HceDlcdInit` |
| `80001560` | `SecSendData16b` | 304 |  | `I43_SetGPIOEx` | `HceDlcdInit` |
| `80001690` | `AuoDlcdSendData` | 308 |  | `I43_SetGPIOEx` | `AuoDlcdInit`, `HceAuoA025BN02Serial`, `HceAuoA025BN02SerialDirect` |
| `800017c4` | `AuoDlcdInit` | 232 |  | `HceDlcdSetPins`, `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `I43_SetGPIOEx`, `AuoDlcdSendData` | `HceDlcdInit` |
| `800018ac` | `CitizenDlcdSendData` | 308 |  | `I43_SetGPIOEx` | `HceCitizenEvfSerial`, `HceCitizenEvfSerialDirect` |
| `800019e0` | `HceCitizenEvfInitSerialPins` | 128 | Testi: `@@@ Please initialize GPIO pins for custom envir…`, `HceCitizenEvfInitSerialPins` | `HceIsCamonG`, `Printf_B` | `HceCitizenEvfSerial`, `HceCitizenEvfSerialDirect` |
| `80001a60` | `HceCitizenEvfSerial` | 420 |  | `HceCitizenEvfInitSerialPins`, `HceDlcdSetPins`, `CitizenDlcdSendData`, `I43_SetGPIOEx`, `OsThreadSleepMS` | `HceDlcdInit`, `HceDlcdUninit` |
| `80001c04` | `HceAuoA025BN02SerialPins` | 128 | Testi: `@@@ Please initialize GPIO pins for custom envir…`, `HceAuoA025BN02SerialPins` | `HceIsCamonG`, `Printf_B` | `HceAuoA025BN02Serial`, `HceAuoA025BN02SerialDirect` |
| `80001c84` | `HceAuoA025BN02Serial` | 240 |  | `HceAuoA025BN02SerialPins`, `HceDlcdSetPins`, `AuoDlcdSendData` | `HceDlcdInit`, `HceDlcdUninit` |
| `80001d74` | `HceDlcdInit` | 3844 | Testi: `SECLCD!!`, `SECLCD end!!`, `SEC LCD LTV236WQ-F07 Rev.003 !!` +1 | `TopplyDlcdInit_SP`, `TopplyDlcdInit`, `AuoDlcdInit`, `HceDlcdSetPins`, `HceAuoA025BN02Serial` +6 | `MonitorDlcd` |
| `80002c78` | `HceDlcdUninit` | 176 | Chiama tramite puntatore | `I43_SetGPIOEx`, `HceCitizenEvfSerial`, `HceAuoA025BN02Serial` | `MonitorNtsc`, `MonitorPal`, `MonitorHd` |

## Avvio rapido e batteria

16 funzioni, da `80002d28` a `8000395c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80002d28` | `HcePowerSensor` | 16 |  | — | `AppInitSensorProc` |
| `80002d38` | `HceGetSensorInitParams` | 80 |  | — | `AppInitSensorProc` |
| `80002d88` | `HceSensorSupportsFastBoot` | 8 | Restituisce sempre 1 | — | `AppInitSensorSupportFB`, `AppInitSensorNoSupportFB`, `HceGetSensorTables` |
| `80002d90` | `GetSF_Values` | 12 | Restituisce `ubSFOnflag` | — | `SdiModeStill`, `AeSetLensShading`, `AeSetExifInfo`, `AeIsSFValueLowlight`, `HceCaptureYUVManipulation` +4 |
| `80002d9c` | `S_InitializeLCD` | 44 |  | `LCD_PowerOn`, `HceAuoLcdInit` | `InitPreBootProc1` |
| `80002dc8` | `S_InitializeGPIO` | 388 | Dati: `LCD_SEL_ID` | `LCD_InitializeGPIO`, `CCD_InitializeGPIO`, `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `I43_SetGPIOEx` +6 | `InitPreBootProc1` |
| `80002f4c` | `S_CheckMode` | 372 | Sceglie il modo all'accensione (vedi [Modi](../modi.md)). Dati: `sSysSet`, `S_info`, `gModeStatus` +1 | `IsUsbConnected`, `ConfigGet`, `ConfigSet` | `InitPreBootProc1` |
| `800030c0` | `S_GetFastBootEvent` | 176 | Testi: `HcdBootEvent`. Dati: `hceboot_event_created`, `hceboot_event` | `_tx_event_flags_get`, `_tx_event_flags_create` | `SdiPreInit`, `InitPreBootProc2`, `Init_Osd`, `HceMain`, `TeleButtonPressedForCaptureMode` +4 |
| `80003170` | `S_SetFastBootEvent` | 156 | Testi: `HcdBootEvent`. Dati: `hceboot_event_created`, `hceboot_event` | `_tx_event_flags_set`, `_tx_event_flags_create` | `InitPreBootProc1`, `HcePreBootProc`, `S_ControlLcdon`, `Init_Osd`, `HceMain` +2 |
| `8000320c` | `S_SPI_SetCS` | 44 |  | `GpioGroupSet` | — |
| `80003238` | `S_GetBattLevel` | 84 |  | `I43_SetParam`, `I43_GetParam` | `S_CheckBattLevel` |
| `8000328c` | `S_CheckBattLevel` | 212 | Dati: `S_info` | `S_GetBattLevel`, `I43_SetGPIOEx`, `OsThreadSleepMS`, `AF_GetZoomOpenClose_Run_Flag`, `AF_Get_Saf_Run_Flag` +2 | `InitPreBootProc1` |
| `80003360` | `BatteryConfigGet` | 208 | Chiama tramite puntatore | `ConfigGet` | `InitPreBootProc1`, `BatteryStartLvlChk`, `TM_SetBatLevel_Check`, `AdjCheck_LockLevel`, `FirmwareUpgrade` +6 |
| `80003948` | `IsPrimaryBootDone` | 12 | Restituisce `S_info+0x1a` | — | `AeIsPrimaryBootDone` |
| `80003954` | `IsUsbConnected` | 8 | Breve; unica chiamata a `DirectUsbIsConnected` | `DirectUsbIsConnected` | `S_CheckMode`, `HceMain`, `CheckPowerOff`, `ProcessFor_UFI_COMMAND_Check`, `ConnectComputer` +15 |
| `8000395c` | `Btn_FuncDefinition_ShutterGPIO` | 176 |  | `I43_SelectGPIOEx`, `I43_ConfigGPIOEx`, `I43_ConfigGPIOFunc`, `I43_SetGPIOFunc` | `S_InitializeGPIO` |

## Hce/System/Columbus/Boot/fastbootP1.c

1 funzioni, da `80003430` a `80003430`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80003430` | `InitPreBootProc1` | 1304 | Testi: `ZoomOpen`. Dati: `gSYSTEM`, `gModeStatus`, `gSysPoolID` +2 | `S_InitializeGPIO`, `I43_SetParam`, `ConfigLoadAll`, `ConfigGet`, `ConfigSet` +21 | `HcePreBootProc` |

## Zcam/Zboot/Boot.c

48 funzioni, da `800476e4` a `80049488`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800476e4` | `AppResourceToMediaType` | 168 | Testi: `Illegal Media` | `OsSysHaltEx` | `AppLoadSecondarySegments`, `AppFcuInit`, `AppMediaDriverInit`, `AppBootSectionInit` |
| `8004778c` | `AppElfLoadFile` | 564 | Dati: `__spd3_end` | `_fx_file_read`, `_fx_file_seek` | `AppElfLoad` |
| `800479c0` | `AppElfLoad` | 228 |  | `memset`, `_fx_file_open`, `AppElfLoadFile`, `_fx_file_close` | `AppFbLoader` |
| `80047aa4` | `AppBootStartSectionProc` | 72 | Testi: `SectionInit` | `OsThreadCreateEx` | `AppLoadFinish`, `AppFbLoader`, `AppAfbLoader` |
| `80047aec` | `AppStartHcePreBootProc` | 72 | Testi: `HcePreBoot` | `OsThreadCreateEx` | `AppBootSectionInit` |
| `80047b34` | `OpenUartPort` | 108 |  | `HceGetMonitorType`, `UartGetActivePort`, `UartOpenFifo` | `AppInitUart` |
| `80047ba0` | `AppPrintVersion` | 492 | Testi: `fast`, `normal`, `Boot (%s) - VER: HW=0x%04X, FW=0x%04X.%04X.%04…` +5. Dati: `bFastBoot`, `gulChipFreq`, `__bss_end` +2 | `HceFastBootReturnTotalSections`, `AppGetCoachVersion`, `DmaCfgShadowRead`, `Printf_B`, `AppGetPerforceChange` +2 | `AppLoadFinish`, `MonitorVersion` |
| `80047d8c` | `AppInitVersion` | 52 |  | `AppGetCoachVersion`, `OsVersionSet` | in tabella: `sSectionInit` |
| `80047dc0` | `AppInitInterrupt` | 40 | Breve; unica chiamata a `_tx_isr_unmask` | `_tx_isr_unmask` | in tabella: `sSectionInit` |
| `80047de8` | `AppInitSysCheck` | 36 | Breve; unica chiamata a `OsSysCheckCreate` | `OsSysCheckCreate` | in tabella: `sSectionInit` |
| `80047e0c` | `AppInitUart` | 40 |  | `UartInitFifo`, `OpenUartPort` | in tabella: `sSectionInit` |
| `80047e34` | `AppInitDebug` | 40 |  | `HceGetMonitorType`, `DebugInit` | in tabella: `sSectionInit` |
| `80047e5c` | `AppInitAdc` | 44 |  | `AdcInit`, `AdcMode` | in tabella: `sSectionInit` |
| `80047e88` | `AppInitPin` | 188 |  | `HceConfigPins`, `GpioReadPuPdGroups`, `GpioReadPuPdPins` | in tabella: `sSectionInit` |
| `80047f44` | `AppInitSlotMachine` | 32 | Breve; unica chiamata a `SmdbSwitchToBootSlotMac` | `SmdbSwitchToBootSlotMac` | in tabella: `sSectionInit` |
| `80047f64` | `AppInitRegisterLcd` | 32 | Breve; unica chiamata a `HceRegisterLcd` | `HceRegisterLcd` | in tabella: `sSectionInit` |
| `80047f84` | `AppInitSensorSupportFB` | 108 |  | `HceSensorSupportsFastBoot`, `OsThreadCreateEx` | in tabella: `sSectionInit` |
| `80047ff0` | `AppInitSensorNoSupportFB` | 104 |  | `HceSensorSupportsFastBoot`, `OsThreadCreateEx` | in tabella: `sSectionInit` |
| `80048058` | `AppInitDcf` | 56 |  | `HceGetDcfMaxDirsNumber`, `HceGetDcfMaxFilesNumber`, `DcfInit` | in tabella: `sSectionInit` |
| `80048090` | `AppInitSensor` | 32 | Breve; unica chiamata a `AppSensorInit` | `AppSensorInit` | in tabella: `sSectionInit` |
| `800480b0` | `AppInitEnablePrints` | 68 |  | `HceGetMonitorType`, `DebugEnableAllPrints` | `BootMemoryViolationHandler` |
| `800480f4` | `BootMemoryViolationHandler` | 124 | Testi: `memory protection violation`, `current section`, `current init function` +1. Dati: `ulCurrSection`, `ulCurrInitFn` | `AppInitEnablePrints`, `Printf_FB` | via puntatore: `AppBootSectionInit` |
| `80048170` | `AppInitRegisterLCD2` | 32 | Breve; unica chiamata a `HceRegisterLcd` | `HceRegisterLcd` | in tabella: `sSectionInit` |
| `80048190` | `AppSetVopuMode` | 32 | Breve; unica chiamata a `VOPU_SetNormalMode` | `VOPU_SetNormalMode` | in tabella: `sSectionInit` |
| `800481b0` | `AppInitSelectDisplay` | 72 | Dati: `bFastBoot` | `AppSelectDisplay` | in tabella: `sSectionInit` |
| `800481f8` | `AppInitSensorProc` | 236 | Testi: `AGCCFG.BIN`, `TGCFG.BIN` | `HceRegisterSensor`, `HcePowerSensor`, `HceGetSensorInitParams`, `AppSensorPreInit`, `DirectFastBootResourceLoad` | via puntatore: `AppInitSensorSupportFB`, `AppInitSensorNoSupportFB` |
| `800482e4` | `AppGetBootEvent` | 80 | Dati: `txBootEvent` | `_tx_event_flags_get` | `AppWaitBootComplete`, `AppGetBootEventBySection`, `AppMediaSynch`, `AppBootSectionInit`, `I43_GetBootEvent` +2 |
| `80048334` | `AppWaitBootComplete` | 12 | Breve; unica chiamata a `AppGetBootEvent` | `AppGetBootEvent` | `AppBootPrimary`, `I43_WaitBootComplete` |
| `80048340` | `AppGetBootEventBySection` | 68 |  | `AppGetBootEvent` | `AppBootSectionInit` |
| `80048384` | `AppMediaSynch` | 72 |  | `HceFastBootWaitEventRequest`, `AppFastBootWaitEventRequest`, `AppGetBootEvent` | `AppFbLoader`, `AppAfbLoader` |
| `800483cc` | `AppCheckBootEvent` | 72 | Dati: `txBootEvent` | `_tx_event_flags_get` | `HandleAwbStatisticsFrame`, `AppSetMode` |
| `80048414` | `AppSetBootEvent` | 44 | Breve; unica chiamata a `_tx_event_flags_set`. Dati: `txBootEvent` | `_tx_event_flags_set` | `AppSetBootEventBySection`, `AppInitCop`, `AppLoadPartition`, `AppBootSectionInit`, `AppBootPrimary` +4 |
| `80048440` | `AppSetBootEventBySection` | 112 | Dati: `bFastBoot` | `AppSetBootEvent`, `HostPostMessage` | `AppLoadFinish`, `AppBootSectionInit` |
| `800484b0` | `AppLoadFinish` | 176 | Dati: `bFastBoot`, `_libc_data` | `AppPrintVersion`, `fputc`, `AppSetBootEventBySection`, `HceFastBootReturnTotalSections`, `AppBootStartSectionProc` | `AppFbLoader`, `AppAfbLoader`, `AppLoadSecondarySegments` |
| `80048560` | `AppFbLoader` | 680 | Testi: `[Load Segment] - Start`, `[Load Segment] - End`, `Cannot open resident media` | `HceFastBootReturnTotalSections`, `HceGetResidentMemoryType`, `HceGetResDriveInfo`, `PoolCallocEx`, `AppMediaSynch` +13 | `AppLoadSecondarySegments` |
| `80048808` | `AppAfbLoader` | 544 | Testi: `[Load Segment] - End` | `BootTlInit`, `FcuMediaInfoGet`, `PoolAllocEx`, `BootTlMediaRead`, `BootTlSetBadBlockMap` +9 | `AppLoadSecondarySegments` |
| `80048a28` | `AppLoadSecondarySegments` | 264 | Testi: `[Loader] - Start`, `Load failed`, `[Loader] - End` | `HceGetResourceLocation`, `AppLoadFinish`, `TimingMark`, `HceGetResidentMemoryType`, `AppResourceToMediaType` +4 | `AppBootPrimary` |
| `80048b30` | `AppInitCop` | 64 |  | `HceGetCopThreadsNumber`, `CopInit`, `AdcCreateInterProcessorMutex`, `AppSetBootEvent` | in tabella: `sSectionInit` |
| `80048b70` | `AppLoadPartition` | 480 | Testi: `Mount Error: NULL pointer media`, `Mount Error: media mount fail` | `AppSetBootEvent`, `_fx_partition_mount`, `OsSysHaltEx` | via puntatore: `AppBootSectionInit` |
| `80048d50` | `AppClearBootEvent` | 44 | Breve; unica chiamata a `_tx_event_flags_set`. Dati: `txBootEvent` | `_tx_event_flags_set` | `AppBootSectionInit` |
| `80048d7c` | `AppBootIsCopReady` | 60 | Dati: `txBootEvent` | `_tx_event_flags_get` | `AppGetParamLong` |
| `80048db8` | `AppFcuInit` | 68 |  | `HceGetResidentMemoryType`, `AppResourceToMediaType`, `FcuInit`, `FcuMediaInfoInit` | in tabella: `sSectionInit` |
| `80048dfc` | `AppMediaDriverInit` | 232 | Testi: `Init media failed`. Dati: `pfxMountTlMedia` | `HceGetResourceLocation`, `HceGetResidentMemoryType`, `AppResourceToMediaType`, `HceGetResDriveInfo`, `PoolCallocEx` +3 | in tabella: `sSectionInit` |
| `80048ee4` | `AppBootSectionInit` | 1008 | Testi: `Section Wait`, `[Section Init] - Start`, `[Section Init] - End` +1. Dati: `ulCurrSection`, `bAfb.0`, `sSectionInit` +4 | `HceFastBootReturnTotalSections`, `TimingMark`, `HceFastBootGetConfig`, `HceFastBootSectionMarkers`, `AppGetBootEvent` +17 | `AppBootPrimary` |
| `800492d4` | `AppBootPrimary` | 352 | Testi: `[Boot Prim] - Start`, `BootEvent`, `[Boot Prim] - End`. Dati: `txBootEvent` | `READ_HW_VER_C10`, `TimingMark`, `_tx_event_flags_create`, `AppSetBootEvent`, `AppBootSectionInit` +5 | via puntatore: `tx_application_define` |
| `80049434` | `AppInitMisc` | 48 |  | `MonitorInit`, `HceMonitorRegisterFunctions` | in tabella: `sSectionInit` |
| `80049464` | `AppInitAvCodec` | 36 |  | `AppSetLibLoaded`, `HceRegisterAvCodec` | in tabella: `sSectionInit` |
| `80049488` | `AppInitAvfCodec` | 52 |  | `AppSetLibLoaded`, `AppMediaGetCurrentIdFunc`, `AppMediaSetCurrentId` | in tabella: `sSectionInit` |

## Zcam/Zboot/Init.c

1 funzioni, da `800494bc` a `800494bc`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800494bc` | `AppPreInit` | 712 | Testi: `\DCIM`. Dati: `bSecondSensorTable`, `szDcfRootName`, `uiAppCurrentMedia` +1 | `ApsPipeInit`, `HostInit`, `AppDcfInit`, `PoolCallocEx`, `HceGetResidentMemoryType` +17 | in tabella: `sSectionInit` |

## Tra Zcam/Zboot/Init.c e Zcam/Zboot/Loader/BootTl.c

9 funzioni, da `80049784` a `80049df4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80049784` | `AppInit` | 232 | Dati: `uwImagePrescaleThresh`, `uiAppMediaKeepFree`, `ulDpofFileSizeInK` +2 | `AppCsInit`, `ApsPipInit`, `ApsTiffCreate`, `TiffStampSetDb`, `AppMediaDetectCardStatus` +5 | in tabella: `sSectionInit` |
| `8004986c` | `AppInitAgents` | 72 |  | `AgentServerInit`, `AppDpofInitFileNames`, `HceUsbInit`, `AppMediaDetectCardStatus`, `ApsAgentsButtonsInit` | in tabella: `sSectionInit` |
| `800498b4` | `AppInitLibLoaded` | 20 | Breve; unica chiamata a `_tx_event_flags_create`. Testi: `LibLoad`. Dati: `txLibLoadEvents` | `_tx_event_flags_create` | in tabella: `sSectionInit` |
| `800498c8` | `AppSetLibLoaded` | 172 | Dati: `txLibLoadEvents` | `_tx_event_flags_set` | `AppInitAvCodec`, `AppInitAvfCodec`, `AgentServerInit` |
| `80049974` | `AppGetLibLoaded` | 60 | Dati: `txLibLoadEvents` | `_tx_event_flags_get` | `AppSetParamLong`, `AppMediaSetCurrentId`, `AppMassStorageSetFsStatus`, `AppGetImageAttributes`, `AppSetMode` |
| `800499b0` | `AfbLoadElf` | 440 | Dati: `__spd3_end` | `memset`, `BootTlMediaRead` | `AppAfbLoader` |
| `80049b68` | `BootTlFcuOperation` | 244 |  | `FcuMediaInfoGet`, `FcuNandOperation`, `FcuOneNandOperation` | `BootTlIsBadBlock`, `BootTlGetCacheData`, `BootTlMediaRead` |
| `80049c5c` | `BootTlIsBadBlock` | 408 |  | `BootTlFcuOperation` | `BootTlMediaRead` |
| `80049df4` | `BootTlGetCacheData` | 344 |  | `DcuMemoryProtectionIsEnabled`, `memcpy`, `BootTlFcuOperation`, `DcuMemoryProtectionEnable` | `BootTlMediaRead` |

## Zcam/Zboot/Loader/BootTl.c

2 funzioni, da `80049f4c` a `8004a010`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80049f4c` | `BootTlInit` | 196 |  | `FcuMediaInfoGet`, `PoolCallocEx`, `PoolAllocEx` | `AppAfbLoader` |
| `8004a010` | `BootTlDestroy` | 96 |  | `PoolFreeEx` | `AppAfbLoader` |

## Tra Zcam/Zboot/Loader/BootTl.c e Zcam/Zboot/Main.c

2 funzioni, da `8004a070` a `8004a28c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8004a070` | `BootTlMediaRead` | 540 |  | `BootTlIsBadBlock`, `BootTlGetCacheData`, `BootTlFcuOperation` | `AppAfbLoader`, `AfbLoadElf` |
| `8004a28c` | `BootTlSetBadBlockMap` | 16 |  | — | `AppAfbLoader` |

## Zcam/Zboot/Main.c

1 funzioni, da `8004a29c` a `8004a29c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8004a29c` | `tx_application_define` | 480 | Testi: `AppBootPrimary`, `Failed assertion '%s' at line %d of '%s'.`, `FALSE`. Dati: `hGlobalPool` | `CpuInit`, `READ_HW_VER_C10`, `DcuSetAttr`, `DcuGetDramAttributes`, `HceThreadXStart` +11 | `_tx_initialize_kernel_enter` |

## Tra Zcam/Zboot/Main.c e Zcam/Zprimary/Commands/AppGeneralPrimary.c

2 funzioni, da `8004a47c` a `8004ac28`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8004a47c` | `InitializeUnitPower` | 64 |  | `CguUnitSetEnabled` | `main` |
| `8004ac28` | `AppEnableIsspuBlock` | 124 | Testi: `%s`, `I43_EnableISSPUBlock() doesn't accept this ID`, `ID = %d`. Dati: `ulCclkOut16Lsb` | `Printf_B`, `SensorSetCclkout` | `I43_EnableISSPUBlock`, `OnEnableIsspuBlock` |

## Codice in scratchpad (basso consumo)

23 funzioni, da `bfc08000` a `bfc09254`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `bfc08000` | `HceScratchpadModeHandler` = `__spc0_start` | 564 |  | `ScrpPwrcOnTrigRead`, `ScrpGpioGroupSelect`, `ScrpGpioGroupConfig`, `ScrpGpioGroupSet`, `ScrpDcuCoreFreqConfig` +4 | `ScratchpadModeThread` |
| `bfc08234` | `CguSleep` | 136 |  | — | `MonitorPowerCguSleep`, `HceScratchpadModeHandler` |
| `bfc082bc` | `ScrpDcuGetMaxFreq` | 48 |  | — | `ScrpDcuCoreFreqQuery`, `AppCpuChangeFrequency` |
| `bfc082ec` | `ScrpDcuCoreFreqQuery` | 112 |  | `ScrpDcuGetMaxFreq` | `ScrpDcuCoreFreqConfig` |
| `bfc0835c` | `ScrpDcuCoreFreqConfig` | 140 |  | `ScrpDcuCoreFreqQuery` | `HceScratchpadModeHandler`, `ScratchpadModeThread`, `AppCpuChangeFrequency` |
| `bfc083e8` | `ScrpGpioGroupSelect` | 172 | Dati: `__spd3_start` | — | `HceScratchpadModeHandler` |
| `bfc08494` | `ScrpGpioGroupConfig` | 272 | Dati: `__spd3_start` | — | `HceScratchpadModeHandler` |
| `bfc085a4` | `ScrpGpioGroupSet` | 124 | Dati: `__spd3_start` | — | `HceScratchpadModeHandler` |
| `bfc08620` | `ScrpGpioGroupGet` | 116 | Dati: `__spd3_start` | — | — |
| `bfc08694` | `ScrpRtcGetTime` | 92 |  | — | `HceScratchpadModeHandler` |
| `bfc086f0` | `ScrpRtcStatus` | 24 |  | — | `ScrpRtcSetTime` |
| `bfc08708` | `ScrpRtcSetTime` | 148 |  | `ScrpRtcStatus` | — |
| `bfc0879c` | `ScrpRtcSetTimeOut` | 156 |  | — | `HceScratchpadModeHandler`, `ScrpRtcSetWakeUp` |
| `bfc08838` | `ScrpRtcGetTimeOut` | 124 |  | — | — |
| `bfc088b4` | `ScrpRtcSetWakeUp` | 132 |  | `ScrpRtcSetTimeOut` | — |
| `bfc08938` | `ScrpRtcUserInfoRead` | 88 |  | — | — |
| `bfc08990` | `ScrpRtcUserInfoWrite` | 92 |  | — | — |
| `bfc089fc` | `ScratchpadModeThread` | 388 | Testi: `SPad`, `IDLE` | `SmdbModePhaseToId`, `_tx_thread_interrupt_control`, `SmdbSwitchToSlotMac`, `CguUnitGetEnabled`, `GpioStoreScrpInfo` +5 | via puntatore: `AppScratchpadMode` |
| `bfc08b80` | `PowerMeasureCpuThread` | 360 | Dati: `bCpuThrdDoSelfRefresh`, `bCpuThrdKillMmu`, `bCpuThrdDoWait` | `_tx_thread_interrupt_control` | via puntatore: `PowerEnterSpMode` |
| `bfc09200` | `DcuSelfRefreshMode` = `__spc2_start` | 44 |  | — | `MonitorLockedTestFunction`, `ScratchpadModeThread` |
| `bfc0922c` | `ScrpPwrcRead` | 20 |  | — | `HceScratchpadModeHandler` |
| `bfc09240` | `ScrpPwrcOnTrigRead` | 20 |  | — | `HceScratchpadModeHandler` |
| `bfc09254` | `AppCpuChangeFrequency` | 116 |  | `CguGetMainOscFrequency`, `ScrpDcuGetMaxFreq`, `ScrpDcuCoreFreqConfig` | — |
