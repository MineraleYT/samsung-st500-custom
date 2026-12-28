# File e memorie: funzioni, parte 1 di 1

[Inizio](../README.md) · [File e memorie](README.md)

## Tra Os/Dma/FastCopy.c e Os/Fs/Fcu/FcuMediaInfo.c

31 funzioni, da `80018824` a `8001af4c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80018824` | `FcuSetSectors` | 36 | Dati: `sUnitStatus` | — | `FcuLbaNandOperationEx`, `FcuNandOperationEx`, `FcuCfOperation`, `FcuOneNandOperation`, `FcuNorSingleOperation` +4 |
| `80018848` | `FcuLock` | 124 | Dati: `sUnitStatus`, `gUnitParams` | `_tx_mutex_get`, `CguUnitSetEnabled` | `FcuLbaNandOperationEx`, `FcuNandOperationEx`, `FcuCfOperation`, `FcuOneNandOperation`, `FcuNorSingleOperation` +9 |
| `800188c4` | `FcuUnlock` | 100 | Dati: `gUnitParams`, `sUnitStatus` | `CguUnitSetEnabled`, `_tx_mutex_put` | `FcuLbaNandOperationEx`, `FcuNandOperationEx`, `FcuCfOperation`, `FcuOneNandOperation`, `FcuNorSingleOperation` +9 |
| `80018928` | `FcuIsLocked` | 128 | Dati: `sUnitStatus` | `_tx_mutex_info_get`, `_tx_thread_identify` | `_fx_media_abort`, `_fx_file_truncate`, `_fx_file_tell`, `_fx_file_burst_tell`, `_fx_directory_name_test` +39 |
| `800189a8` | `FcuGetSectorCount` | 32 | Dati: `sUnitStatus` | — | `FcuNandOperationEx`, `TlFcuOperation` |
| `800189c8` | `FcuWriteReg` | 40 | Dati: `gUnitParams` | — | `FcuSdOperation`, `FcuMsProOperation` |
| `800189f0` | `FcuGetProgramCode` | 64 | Dati: `guiProgramSize`, `guiProgramStart`, `gbyProgram` | — | `FcuOperation`, `FcuInit` |
| `80018a30` | `FcuLoadCodeToRAM` | 76 | Dati: `gUnitParams` | — | `FcuOperation`, `FcuInit` |
| `80018a7c` | `FcuOperationFailHandle` | 720 | Testi: `%s failed: ECC/CRC error!`, `Code ID: 0x%04X, Operation type: 0x%X`, `V8 Addr 0x%X, V8 Status: 0x%X, Gap Count: %d, Er…` +4. Dati: `gUnitParams`, `sUnitStatus` | `Printf_B` | `FcuOperationFail`, `FcuOperation` |
| `80018d4c` | `FcuOperationFail` | 276 | Dati: `sUnitStatus`, `gUnitParams` | `TimerDeactivate`, `DcuClientStop`, `DcuClientClose`, `DcuSetClientControls`, `FcuOperationFailHandle` | `FcuOperation` |
| `80018e60` | `FcuOperation` | 3344 | Testi: `WRITE`, `READ`, `occured during ongoing WRITE-BURST operation` +2. Dati: `gUnitParams`, `sUnitStatus`, `delete_image` | `_tx_event_flags_set`, `FcuOperationFail`, `DcuClientOpen`, `DcuClientSubmit`, `DcuClientStart` +15 | `FcuLbaNandPostOperation`, `FcuLbaNandOperationEx`, `FcuNandPostOperation`, `FcuNandOperationEx`, `FcuCfOperation` +7 |
| `80019c38` | `FcuInit` | 664 | Dati: `sUnitStatus`, `gUnitParams` | `_tx_event_flags_create`, `_tx_mutex_create`, `CguUnitSetEnabled`, `_tx_isr_register`, `FcuGetProgramCode` +4 | `AppFcuInit` |
| `8001a05c` | `FcuSetTimeout` | 32 | Dati: `sUnitStatus` | — | `AppSetParamLong` |
| `8001a07c` | `FcuGetMediaId` | 32 | Dati: `sUnitStatus` | — | — |
| `8001a09c` | `FcuReadDataRAMExtraBytes` | 92 | Dati: `gUnitParams` | — | `FcuNandOperationEx`, `FcuSdOperation`, `FcuSsfdcOperationEx`, `FcuMsOperation` |
| `8001a0f8` | `FcuWriteDataRAMExtraBytes` | 88 | Dati: `gUnitParams` | — | `FcuSsfdcOperationEx`, `FcuMsOperation` |
| `8001a150` | `FcuLbaNandPostOperation` | 92 | Dati: `bLbaNandPostOperation` | `FcuOperation` | `FcuLbaNandOperationEx` |
| `8001a1ac` | `FcuLbaNandOperationEx` | 1356 | Chiama tramite puntatore | `memset`, `FcuClockGetFrequency`, `FcuLock`, `FcuUnlock`, `FcuSetSectors` +3 | `FcuLbaNandOperation` |
| `8001a6f8` | `FcuLbaNandOperation` | 96 |  | `FcuLbaNandOperationEx` | `FcuLbaNandSwitchToLbaMode`, `FcuLbaNandFlush`, `FcuLbaNandReboot`, `FcuLbaNandSwitchToCmMode`, `FcuLbaNandRwTerminate` +12 |
| `8001a758` | `FcuLbaNandParseId2` | 160 |  | — | `FcuLbaNandSwitchToLbaMode`, `FcuLbaNandReboot`, `FcuLbaNandSwitchToCmMode`, `FcuMediaInfoInit`, `_fx_lbanand_driver_ex` +1 |
| `8001a7f8` | `FcuLbaNandSwitchToLbaMode` | 160 |  | `FcuLbaNandOperation`, `FcuLbaNandParseId2` | `FcuMediaInfoInit`, `_fx_lbanand_driver_ex`, `LbaNandInit`, `BurnLbaNand` |
| `8001a898` | `FcuLbaNandFlush` | 48 | Breve; unica chiamata a `FcuLbaNandOperation` | `FcuLbaNandOperation` | `_fx_lbanand_driver_ex`, `BlockMarkBad`, `BlockBurn`, `LbaNandUserAreaBackup`, `BurnLbaNand` |
| `8001a8c8` | `FcuLbaNandReboot` | 156 |  | `FcuLbaNandOperation`, `FcuLbaNandParseId2` | `BurnLbaNand` |
| `8001a964` | `FcuLbaNandSwitchToCmMode` | 180 |  | `FcuLbaNandOperation`, `FcuLbaNandParseId2` | `BurnLbaNand` |
| `8001aa18` | `FcuLbaNandRwTerminate` | 88 |  | `FcuLbaNandOperation` | `_fx_lbanand_driver_ex`, `BlockBurn`, `LbaNandUserAreaBackup`, `LbaNandUserAreaRestore`, `BurnLbaNand` |
| `8001aa70` | `FcuMediaInfoSetVirBlocksPerZone` | 40 | Dati: `uiMaxVirBlocksPerZone` | — | `FcuMediaInfoInit`, `BurnGetHandle` |
| `8001aa98` | `FcuMediaInfoGetVirBlocksPerZone` | 12 | Restituisce `uiMaxVirBlocksPerZone` | — | `FcuMediaInfoCalTotalSize`, `FcuMediaInfoGetTotalPhyBlocks`, `TlBurnedSectionToZone`, `TlDriverInit`, `BlockIsProtected` +1 |
| `8001aaa4` | `FcuMediaInfoCalTotalSize` | 180 |  | `FcuMediaInfoGetVirBlocksPerZone` | `FcuNandParseId` |
| `8001ab58` | `FcuMediaInfoGetTotalPhyBlocks` | 84 |  | `FcuMediaInfoGetVirBlocksPerZone` | `FcuNandOperationEx`, `NandUserAreaVerifyHeader`, `NandUserAreaBackup`, `NandUserAreaRestore`, `BurnNand` |
| `8001abac` | `FcuNandParseId` | 928 | Chiama tramite puntatore | `FcuMediaInfoCalTotalSize` | `FcuMediaInfoInit`, `TlNandParseId` |
| `8001af4c` | `FcuOneNandParseId` | 104 |  | — | `FcuMediaInfoInit`, `TlOneNandParseId` |

## Os/Fs/Fcu/FcuMediaInfo.c

3 funzioni, da `8001afb4` a `8001b69c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8001afb4` | `FcuMediaInfoInit` | 1496 | Testi: `FcuMediaInfo: Unsupported media type`, `Media Info Mutex`. Dati: `ptxMediaInfoMutex`, `psFcuMediaInfo` | `_tx_mutex_get`, `HceGetMaxVirBlocksPerZone`, `FcuMediaInfoSetVirBlocksPerZone`, `PoolCallocEx`, `OsSysHaltEx` +13 | `AppFcuInit` |
| `8001b58c` | `FcuMediaInfoRelease` | 272 | Testi: `Media Info Not Initizlized`. Dati: `ptxMediaInfoMutex`, `psFcuMediaInfo` | `_tx_mutex_get`, `PoolFreeEx`, `_tx_mutex_put`, `OsSysHaltEx` | — |
| `8001b69c` | `FcuMediaInfoGet` | 172 | Testi: `Media Info Not Initizlized`. Dati: `ptxMediaInfoMutex`, `psFcuMediaInfo` | `_tx_mutex_get`, `_tx_mutex_put`, `OsSysHaltEx` | `AppAfbLoader`, `AppLoadSecondarySegments`, `AppBootSectionInit`, `BootTlFcuOperation`, `BootTlInit` +7 |

## Tra Os/Fs/Fcu/FcuMediaInfo.c e Os/Fs/Fcu/Nand\_/Fcu\_nand.c

2 funzioni, da `8001b748` a `8001b768`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8001b748` | `FcuNandSupportEcc` | 32 | Dati: `bNandUseNativeEcc` | — | `FcuNandOperationEx` |
| `8001b768` | `FcuNandPostOperation` | 92 | Dati: `bNandPostOperation` | `FcuOperation` | `FcuNandOperationEx`, `FcuSsfdcOperationEx` |

## Os/Fs/Fcu/Nand\_/Fcu\_nand.c

3 funzioni, da `8001b7c4` a `8001c55c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8001b7c4` | `FcuNandOperationEx` | 3312 | Testi: `Sector offset at one block exceeds block boundar…`, `Blocks arguments exceed maximum %d`. Dati: `uiWpGpioPin`, `uiWpGpioGroup`, `bNandUseNativeEcc` | `memset`, `FcuClockGetFrequency`, `FcuLock`, `GpioGroupSelect`, `GpioGroupConfig` +17 | `FcuNandOperation`, `FcuSsfdcOperation`, `AppMediaDirectAccessNand` |
| `8001c4b4` | `FcuNandOperation` | 168 | Dati: `bNandReadAsSsfdc` | `FcuSsfdcOperationEx`, `FcuNandOperationEx` | `FcuMediaInfoInit`, `BootTlFcuOperation`, `TlFcuOperation`, `TlMediaInit`, `TlBootInitRedundant` +14 |
| `8001c55c` | `FcuSetNandEccMode` | 104 | Testi: `Invalid NAND Ecc mode!`. Dati: `bNandReadAsSsfdc`, `bNandUseNativeEcc` | `OsSysHaltEx` | `FcuMediaInfoInit`, `AppSetNandEccMode` |

## Tra Os/Fs/Fcu/Nand\_/Fcu\_nand.c e Os/Misc/Debug.c

40 funzioni, da `8001c5c4` a `800292c4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8001c5c4` | `FcuSetNandWpMode` | 28 | Dati: `bWpEnabled`, `uiWpGpioPin`, `uiWpGpioGroup` | — | `AppSetNandWpMode` |
| `8001c5e0` | `FcuCfOperation` | 1056 | Chiama tramite puntatore | `FcuClockGetFrequency`, `FcuSetSectors`, `FcuOperation`, `FcuUnlock`, `FcuLock` | `_fx_all_ata_driver`, `_fx_cf_go_idle`, `AppGetMediaUniqueId`, `BurnIde`, `MonitorCfAllWrite` |
| `8001ca00` | `FcuClockSetClockMode` | 100 | Dati: `gUnitParams` | — | `FcuClockSetSerialClock`, `FcuMsProOperation` |
| `8001ca64` | `FcuClockGetFrequency` | 28 | Breve; unica chiamata a `CguGetFrequency`. Dati: `gUnitParams` | `CguGetFrequency` | `FcuOperation`, `FcuLbaNandOperationEx`, `FcuNandOperationEx`, `FcuCfOperation`, `FcuClockSetSerialClock` +4 |
| `8001ca80` | `FcuClockSetSerialClock` | 96 |  | `FcuClockGetFrequency`, `FcuClockSetClockMode` | `FcuSdOperation`, `FcuSdioOperation`, `FcuMsProOperation`, `FcuMsOperation` |
| `8001cae0` | `FcuClockSetFrequency` | 88 |  | `CguClkConfig`, `FcuClockGetFrequency` | `FcuNandOperationEx`, `FcuOneNandOperation`, `FcuSdOperation` |
| `8001cb38` | `FcuOneNandOperation` | 900 |  | `FcuLock`, `FcuUnlock`, `memset`, `memcpy`, `FcuSetSectors` +3 | `FcuMediaInfoInit`, `BootTlFcuOperation`, `AppMediaDirectAccessOneNand`, `AppGetMediaParamsOneNand`, `TlFcuOperation` +8 |
| `8001cebc` | `FcuNorSingleOperation` | 620 | Chiama tramite puntatore | `FcuLock`, `FcuSetSectors`, `FcuOperation`, `FcuUnlock` | `FcuNorOperation` |
| `8001d128` | `FcuNorOperation` | 168 |  | `FcuLock`, `FcuNorSingleOperation`, `FcuUnlock` | `NorTlReadSectors`, `NorTlEraseSectors`, `NorTlWriteSectors`, `NorTlFlush`, `_fx_nor_driver` +2 |
| `8001d1d0` | `FcuSdOperation` | 3068 | Dati: `bFcuBlocked`, `byFcuReadRetriesSD`, `bRevertBackFcuFreq.0` +1 | `FcuUnlock`, `FcuSetSectors`, `FcuOperation`, `FcuLock`, `OsThreadSleepMS` +5 | `_fx_sd_driver_ex`, `_fx_sd_go_idle`, `_fx_resident_sd_mmc_driver_ex`, `BurnSdMmc` |
| `8001ddcc` | `FcuSetSdClockCount` | 12 | Imposta `byFcuClockCountSD` | — | `AppSetParamLong` |
| `8001ddd8` | `FcuSetMmcClockCount` | 12 | Imposta `byFcuClockCountMMC` | — | `AppSetParamLong` |
| `8001dde4` | `FcuSetReadRetriesCount` | 12 | Imposta `byFcuReadRetriesSD` | — | `AppSetParamLong` |
| `8001ddf0` | `FcuSdioOperation` | 1052 | Testi: `Byte count is not supportive!`, `Block size is not supportive!`, `SDIO Card Operation Fail` +1 | `Printf_B`, `FcuLock`, `FcuOperation`, `FcuUnlock`, `FcuClockSetSerialClock` | `SdioInit`, `SdioWriteRegister`, `SdioReadRegister`, `SdioWriteMultiRegisters`, `SdioReadMultiRegisters` |
| `8001e20c` | `SdioIsrFcu` | 48 | Dati: `sSdioFcuTable` | `_tx_event_flags_set`, `_tx_isr_mask` | in tabella: `sSdioFcuTable` |
| `8001e23c` | `SdioIsrSfcu` | 52 | Dati: `sSdioFcuTable` | `_tx_event_flags_set`, `_tx_isr_mask` | in tabella: `sSdioFcuTable` |
| `8001e270` | `SdioSetProtocol` | 36 | Dati: `sSdioFcuTable` | — | `MonitorSdioSwitchBus` |
| `8001e294` | `SdioInit` | 192 | Testi: `Sdio Event`. Dati: `sSdioFcuTable` | `_tx_event_flags_create`, `_tx_isr_register`, `FcuSdioOperation` | `MonitorSdioInit` |
| `8001e354` | `SdioExit` | 32 | Breve; unica chiamata a `_tx_isr_mask`. Dati: `sSdioFcuTable` | `_tx_isr_mask` | — |
| `8001e374` | `SdioWriteRegister` | 100 | Dati: `sSdioFcuTable` | `FcuSdioOperation` | `SdioSetBlockSize`, `MonitorSdioInit`, `MonitorSdioSwitchBus`, `MonitorSdioWriteRegister` |
| `8001e3d8` | `SdioReadRegister` | 120 | Dati: `sSdioFcuTable` | `FcuSdioOperation` | `SdioGetBlockSize`, `MonitorSdioReadInfo`, `MonitorSdioReadCIS`, `MonitorSdioReadRegister`, `MonitorSdioWait` |
| `8001e450` | `SdioGetBufferSize` | 16 |  | — | `SdioWriteMultiRegisters`, `SdioReadMultiRegisters`, `MonitorSdioReadCIS`, `MonitorSdioWriteMultiBytes`, `MonitorSdioReadMultiBytes` +2 |
| `8001e460` | `SdioWriteMultiRegisters` | 336 | Dati: `sSdioFcuTable` | `SdioGetBufferSize`, `FcuSdioOperation` | `MonitorSdioWriteMultiBytes`, `MonitorSdioWriteMultiBlocks` |
| `8001e5b0` | `SdioReadMultiRegisters` | 336 | Dati: `sSdioFcuTable` | `SdioGetBufferSize`, `FcuSdioOperation` | `MonitorSdioReadCIS`, `MonitorSdioReadMultiBytes`, `MonitorSdioReadMultiBlocks` |
| `8001e700` | `SdioWait` | 208 | Dati: `sSdioFcuTable` | `_tx_event_flags_get`, `_tx_isr_clear`, `_tx_isr_unmask` | `MonitorSdioWait` |
| `8001e8ac` | `FcuMsproSetExternalCardStatus` | 12 | Azzera `uiCardBusWidth` | — | `FsSetExternalCardStatus` |
| `8001e8b8` | `FcuMsproSetFormatMode` | 12 | Imposta `uiFormatMode` | — | `_fx_ms_driver_ex` |
| `8001e8c4` | `FcuMsProOperation` | 1588 | Dati: `uiCardBusWidth`, `bMsProInSleep`, `ulMsproBurstSectorsWritten` +3 | `FcuClockGetFrequency`, `FcuSetSectors`, `FcuOperation`, `FcuUnlock`, `FcuLock` +3 | `_fx_ms_driver_ex`, `DirectMsSleep`, `DirectMsSleepWakeup` |
| `8001eef8` | `FcuSsfdcOperationEx` | 1192 | Dati: `gUnitParams` | `FcuLock`, `FcuSetSectors`, `FcuOperation`, `FcuNandPostOperation`, `FcuUnlock` +2 | `FcuNandOperation`, `FcuSsfdcOperation` |
| `8001f3a0` | `FcuSsfdcOperation` | 180 | Dati: `bSsfdcAsNand` | `FcuSsfdcOperationEx`, `FcuNandOperationEx` | `TlFcuOperation`, `MonitorSsfdcErase`, `MonitorExtraFlush`, `MonitorNandSsfdcReadPhysical`, `MonitorNandSsfdcWritePhysical` +1 |
| `8001f454` | `FcuMsOperation` | 1168 | Dati: `bMsInSleep`, `gUnitParams` | `FcuClockGetFrequency`, `FcuLock`, `FcuWriteDataRAMExtraBytes`, `FcuUnlock`, `FcuSetSectors` +3 | `TlFcuOperation`, `_fx_ms_driver_ex`, `DirectMsSleep`, `DirectMsSleepWakeup`, `MonitorMsFlushPhysical` +2 |
| `80028eec` | `strupr` | 100 |  | `strlen` | `DcfFilterMatch`, `DcfRemoveExcluded`, `DcfCreate`, `MonitorGetSymbol`, `PtpFilenameToType` +1 |
| `80028f50` | `Random` | 84 |  | `_tx_counter_get` | — |
| `80028fa4` | `_mon_printf` | 8 | Vuota: non fa nulla | — | — |
| `80028fac` | `_mon_getc` | 8 | Vuota: non fa nulla | — | — |
| `80028fb4` | `_mon_write` | 8 | Vuota: non fa nulla | — | — |
| `80029024` | `EmptyFunc` | 8 | Vuota: non fa nulla | — | — |
| `8002902c` | `DebugPrint` | 240 | Testi: `Debug Blocking`. Dati: `bPrintEnabled`, `bMutexCreated.0`, `txBlockingMutex` | `_tx_mutex_get`, `vprintf`, `_tx_mutex_put`, `_tx_mutex_create` | — |
| `8002911c` | `BlockingPrint` | 424 | Dati: `uiMonitorType`, `bPrintEnabled`, `txBlockingMutex` +3 | `_tx_mutex_get`, `strncpy`, `_tx_mutex_put`, `UsbDeviceWrite`, `CguUnitGetEnabled` +3 | `read`, `Printf_B`, `NotBlockingMain` |
| `800292c4` | `Printf_B` | 444 | Dati: `bDebugInitiated`, `bPrintEnabled`, `_libc_data` | `READ_HW_VER_C10`, `vsnprintf`, `strlen`, `_tx_is_in_isr_handling`, `BlockingPrint` +2 | `HceRegisterAudioCodec`, `HceGetExternalCardType`, `HceGetExternalSecondaryCardType`, `HceGetResidentMemoryType`, `TopplyDlcdInit` +1005 |

## Hce/System/Columbus/UserArea/UserAreaInterface.c

4 funzioni, da `8005cdb8` a `8005d900`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8005cdb8` | `NAND_ReadBlock` | 1256 | Dati: `gwE2PRomMap`, `gConfigBackupBuff`, `LogFile_Type_Header` +1 | `DirectCreateMediaHandle`, `DirectGetMediaParam`, `DirectPoolAllocEx`, `memset`, `SubNandRead_Block` +2 | `ConfigLoadAll`, `Cmd_UserArea_CompareFile` |
| `8005d2a0` | `SubNandWrite_Block` | 532 |  | `NAND_EraseBlock`, `NAND_MarkBadBlock`, `DirectPoolAllocEx`, `memset`, `NAND_CheckBlockOk` +3 | `NAND_WriteBlock` |
| `8005d4b4` | `NAND_WriteBlock` | 1100 | Dati: `gConfigBackupBuff`, `gwE2PRomMap`, `gMustWriteUserArea` | `DirectCreateMediaHandle`, `DirectGetMediaParam`, `DirectPoolAllocEx`, `memset`, `SubNandWrite_Block` +2 | `ConfigSaveAll` |
| `8005d900` | `NAND_ReadBlock_Test` | 944 | Dati: `gwE2PRomMap`, `gConfigBackupBuff`, `LogFile_Type_Header` +1 | `DirectCreateMediaHandle`, `DirectGetMediaParam`, `DirectPoolAllocEx`, `memset`, `SubNandRead_Block` +2 | `NAND_DumpMirroredBlock` |

## Tra Ip/Vopu/VOPUExcelFixPt.c e Os/Fs/Fx/fx\_fwb.c

21 funzioni, da `800be458` a `800c0b10`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800be458` | `_fx_media_abort` | 344 | Dati: `_fx_system_media_opened_ptr`, `_fx_system_media_opened_count` | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_tx_semaphore_delete` | `_fx_media_close`, `AppMediaDismount` |
| `800be5b0` | `_fx_file_truncate` | 536 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_utility_FAT_entry_read` | `ApsWavCommitFile`, `ApsAviReadResumeIndexTable`, `ApsUpdateImageExif`, `ApsMultiSaveCloseFile` |
| `800be7c8` | `_fx_utility_FAT_flush` | 1252 |  | `_fx_utility_log_sector_read`, `_fx_utility_log_sector_write`, `_fx_utility_16_unsigned_write`, `_fx_utility_32_unsigned_write` | `_fx_utility_FAT_entry_read_ex`, `_fx_media_flush`, `_fx_utility_FAT_entry_write`, `_fx_media_close`, `_fx_media_cache_invalidate` |
| `800becac` | `_fx_file_tell` | 168 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked` | `ApsWavCommitFile`, `DirectFsFileTell`, `ApsAviAudioMuteEnd`, `ApsAviGetLastStreamChunkPos`, `ApsAviOpenFileWrite` +4 |
| `800bed54` | `_fx_file_burst_tell` | 212 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked` | — |
| `800bee28` | `_fx_ssfdc_get_geometry` | 508 |  | — | `_fx_ssfdc_driver` |
| `800bf024` | `_fx_ssfdc_driver` | 480 | Dati: `hSsfdcTlInfo` | `TlMediaInit`, `TlDriverInit`, `_fx_ssfdc_get_geometry`, `TlFormatMedia`, `TlAbort` +4 | via puntatore: `AppMediaGetDriverFunction`, `DownloadCard` |
| `800bf204` | `_fx_media_driver_init` | 252 | Testi: `FileX Media Semaphore` | `_fx_utility_memory_set`, `_tx_semaphore_create` | `AppMediaDriverInit` |
| `800bf300` | `_fx_directory_name_test` | 256 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_directory_search` | `DirectFsDelete`, `DirectFsRename`, `AppDcfCheckNewObject` |
| `800bf400` | `_fx_utility_FAT_entry_log_read` | 676 |  | `_fx_utility_log_sector_read`, `_fx_utility_16_unsigned_read`, `_fx_utility_32_unsigned_read` | `_fx_utility_FAT_entry_read_ex`, `_fx_utility_FAT_map_compare` |
| `800bf6a4` | `_fx_utility_FAT_entry_read_ex` | 324 |  | `_fx_utility_FAT_entry_log_read`, `_fx_utility_FAT_flush` | `_fx_utility_FAT_entry_read`, `_fx_utility_FAT_entry_read_nocache` |
| `800bf7e8` | `_fx_utility_FAT_entry_read` | 8 | Breve; unica chiamata a `_fx_utility_FAT_entry_read_ex` | `_fx_utility_FAT_entry_read_ex` | `_fx_file_truncate`, `_fx_directory_free_search`, `_fx_media_open_ex`, `_fx_file_write_burst`, `_fx_file_close_burst` +19 |
| `800bf7f0` | `_fx_utility_FAT_entry_read_nocache` | 8 | Breve; unica chiamata a `_fx_utility_FAT_entry_read_ex` | `_fx_utility_FAT_entry_read_ex` | `_fx_media_open_ex` |
| `800bf7f8` | `_fx_utility_FAT_get_free_index` | 212 | Dati: `starting_point.0` | — | `_fx_file_write_burst`, `_fx_file_write` |
| `800bf8cc` | `_fx_media_additional_info_update` | 404 | Chiama tramite puntatore | `_fx_utility_16_unsigned_read`, `_fx_utility_32_unsigned_read`, `_fx_utility_32_unsigned_write` | `_fx_media_flush`, `_fx_media_close`, `_fx_partition_format` |
| `800bfa60` | `_fx_media_flush` | 784 | Dati: `_fx_system_date`, `_fx_system_time` | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_tx_thread_interrupt_control` +5 | `TimingDumpFile`, `TimingCreateTimeScript`, `LightLogDump`, `PowerStateTime`, `_fx_media_check` +62 |
| `800bfd70` | `_fx_directory_free_search` | 1664 | Chiama tramite puntatore | `_fx_directory_entry_read`, `_fx_utility_FAT_entry_read`, `_tx_thread_interrupt_control`, `_fx_utility_get_time`, `_fx_directory_entry_write` +3 | `_fx_directory_create`, `_fx_directory_rename`, `_fx_file_rename`, `_fx_file_create` |
| `800c03f0` | `_fx_media_open_ex` | 1716 | Testi: `FileX Media Semaphore`, `O 100`, `:1/16 SEC`. Dati: `_fx_system_media_opened_ptr`, `_fx_system_media_opened_count` | `_fx_utility_memory_set`, `_tx_semaphore_create`, `_fx_media_boot_info_extract`, `_fx_utility_FAT_entry_read`, `_fx_media_close` +2 | `_fx_media_open`, `_fx_media_open_direct` |
| `800c0aa4` | `_fx_media_open` | 52 |  | `_fx_media_open_ex` | `AppFbLoader`, `_fx_media_quick_format`, `DirectNandReadElfCode`, `GetFastBootResourceMedia`, `AppResourceMediaRegister` +15 |
| `800c0ad8` | `_fx_media_open_direct` | 56 |  | `_fx_media_open_ex` | `MassStorageSetMedia` |
| `800c0b10` | `_fx_media_invalidate` | 56 |  | `_tx_semaphore_delete` | `AppMediaRefresh` |

## Os/Fs/Fx/fx\_fwb.c

3 funzioni, da `800c0b48` a `800c1500`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800c0b48` | `_fx_file_open_burst` | 240 | Chiama tramite puntatore | `PoolAllocEx`, `_fx_media_get_burst_size` | `_fx_file_open_ex` |
| `800c0c38` | `_fx_file_write_burst` | 2248 | Chiama tramite puntatore | `_fx_utility_FAT_entry_read`, `_fx_utility_memory_copy`, `_fx_utility_FAT_entry_write`, `_fx_utility_FAT_get_free_index` | `_fx_file_write` |
| `800c1500` | `_fx_file_close_burst` | 912 | Chiama tramite puntatore | `_fx_utility_FAT_entry_read`, `_fx_utility_FAT_entry_write`, `PoolFreeEx` | `_fx_file_close_ex` |

## Tra Os/Fs/Fx/fx\_fwb.c e Os/Fs/Fx/fx\_fc.c

1 funzioni, da `800c1890` a `800c1890`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800c1890` | `_fx_file_close_ex` | 412 | Dati: `_fx_system_date`, `_fx_system_time` | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_utility_log_sector_flush` +4 | `_fx_file_close` |

## Os/Fs/Fx/fx\_fc.c

1 funzioni, da `800c1a2c` a `800c1a2c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800c1a2c` | `_fx_file_close` | 108 |  | `_fx_file_close_ex`, `PoolFreeEx` | `TimingDumpFile`, `TimingCreateTimeScript`, `LightLogDump`, `PowerStateTime`, `AppElfLoad` +63 |

## Tra Os/Fs/Fx/fx\_fc.c e Os/Fs/Media/Sd/Fx\_sd.c

1 funzioni, da `800c1a98` a `800c1a98`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800c1a98` | `_fx_directory_default_set` | 1032 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_directory_search` | `DcfFsGetFirst`, `DirectFsDirectoryChange`, `MediaMount`, `AppSetCurrentPath`, `PCDir::Create(char const*)` +3 |

## Os/Fs/Media/Sd/Fx\_sd.c

10 funzioni, da `800c1ea0` a `800c34dc`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800c1ea0` | `_fx_all_ata_driver` | 1844 | Testi: `Speed test shows SLOW card.`, `Speed test shows FAST card.`, `ocol version %d`. Dati: `DrawThickLine`, `bAtaUseUltraDma` | `FcuCfOperation`, `_fx_partition_offset_calculate`, `PoolAllocEx`, `Printf_B`, `_fx_utility_16_unsigned_read` +1 | `_fx_cf_driver`, `_fx_cf_16bit_driver`, `_fx_ide_driver`, `_fx_ata_driver` |
| `800c25d4` | `_fx_cf_driver` | 8 | Breve; unica chiamata a `_fx_all_ata_driver` | `_fx_all_ata_driver` | via puntatore: `AppMediaGetDriverFunction`, `DownloadCard` |
| `800c25dc` | `_fx_cf_16bit_driver` | 8 | Breve; unica chiamata a `_fx_all_ata_driver` | `_fx_all_ata_driver` | via puntatore: `AppMediaGetDriverFunction` |
| `800c25e4` | `_fx_ide_driver` | 8 | Breve; unica chiamata a `_fx_all_ata_driver` | `_fx_all_ata_driver` | via puntatore: `AppMediaGetDriverFunction`, `BurnGetHandle` |
| `800c25ec` | `_fx_ata_driver` | 8 | Breve; unica chiamata a `_fx_all_ata_driver` | `_fx_all_ata_driver` | via puntatore: `AppMediaGetDriverFunction` |
| `800c25f4` | `_fx_cf_go_idle` | 52 |  | `FcuCfOperation` | — |
| `800c2628` | `_fx_directory_create` | 1584 | Dati: `_fx_system_date`, `_fx_system_time` | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_directory_search` +9 | `DirectFsDirectoryCreate`, `AppDcfCreateNewDir`, `AppDcfCreateFile`, `AppDcfCreateNewDirNumber`, `AppFoFileCopy` +9 |
| `800c2c58` | `_fx_sd_get_geometry` | 1216 |  | — | `_fx_sd_driver_ex` |
| `800c3118` | `_fx_sd_get_csd_info` | 964 |  | — | `_fx_sd_driver_ex` |
| `800c34dc` | `_fx_sd_driver_ex` | 3240 | Testi: `Card Protocol: MMC 1bit mode`, `MMC Protocol version %d`, `Card Protocol: MMC 4.0 4bit mode` +4. Dati: `uiMediaType`, `gulChipFreq`, `bSdQuickFormat` +2 | `FcuLock`, `FcuSdOperation`, `FcuUnlock`, `_fx_partition_offset_calculate`, `PoolFreeEx` +8 | `_fx_resident_sd_mmc_driver_ex`, `_fx_sd_driver`, `_fx_sd_driver_sfcu` |

## Tra Os/Fs/Media/Sd/Fx\_sd.c e Os/Fs/Media/Nor/Tl\_nor.c

34 funzioni, da `800c4184` a `800c7430`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800c4184` | `_fx_sd_go_idle` | 44 | Breve; unica chiamata a `FcuSdOperation` | `FcuSdOperation` | `Reboot` |
| `800c41b0` | `_fx_sd_get_media_type` | 12 | Restituisce `uiMediaType` | — | `AppGetParamLong` |
| `800c41bc` | `_fx_resident_sd_mmc_driver_ex` | 164 | Testi: `Cannot locate resources MBR` | `_fx_sd_driver_ex`, `FcuSdOperation`, `Printf_B` | `_fx_resident_sd_mmc_driver`, `_fx_resident_sd_mmc_driver_sfcu` |
| `800c4260` | `_fx_sd_driver` | 8 | Breve; unica chiamata a `_fx_sd_driver_ex` | `_fx_sd_driver_ex` | via puntatore: `AppMediaGetDriverFunction`, `DownloadCard`, `BurnGetHandle` +1 |
| `800c4268` | `_fx_resident_sd_mmc_driver` | 8 | Breve; unica chiamata a `_fx_resident_sd_mmc_driver_ex` | `_fx_resident_sd_mmc_driver_ex` | via puntatore: `AppMediaGetDriverFunction` |
| `800c4270` | `_fx_sd_driver_sfcu` | 8 | Breve; unica chiamata a `_fx_sd_driver_ex` | `_fx_sd_driver_ex` | via puntatore: `AppMediaGetDriverFunction`, `DownloadCard` |
| `800c4278` | `_fx_resident_sd_mmc_driver_sfcu` | 8 | Breve; unica chiamata a `_fx_resident_sd_mmc_driver_ex` | `_fx_resident_sd_mmc_driver_ex` | via puntatore: `AppMediaGetDriverFunction` |
| `800c4280` | `_fx_utility_FAT_entry_write` | 424 | Chiama tramite puntatore | `_fx_utility_FAT_flush` | `_fx_directory_free_search`, `_fx_file_write_burst`, `_fx_file_close_burst`, `_fx_directory_create`, `_fx_file_truncate_release` +7 |
| `800c4428` | `_fx_directory_next_full_entry_find` | 904 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_directory_entry_read_ex` +2 | `_fx_directory_first_full_entry_find`, `DcfFsGetNext`, `DirectFsDirectoryEntryGet`, `DirectFsDirectoryEntryGetEx`, `DirectFsDirectoryEntryGetEx2` +4 |
| `800c47b0` | `_fx_media_space_available` | 172 |  | `_tx_semaphore_get`, `_tx_semaphore_put` | `ApsWavRecCheckMedia`, `AppMediaGetStatus`, `AppOtherMediaGetStatus`, `MonitorDir`, `MemoryWriterToFile` |
| `800c485c` | `_fx_utility_32_unsigned_read` | 44 |  | — | `_fx_utility_FAT_entry_log_read`, `_fx_media_additional_info_update`, `_fx_directory_entry_read_ex`, `_fx_media_boot_info_extract`, `_fx_directory_unicode_entry_read` |
| `800c4888` | `_fx_file_truncate_release` | 964 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_directory_entry_write` +2 | `ApsAviCloseWrite`, `ApsEditMovieUpdateFileSize`, `PCFile::Truncate(unsigned long)` |
| `800c4c4c` | `_fx_directory_delete` | 956 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_directory_search` +5 | `_fx_directory_unicode_delete`, `DirectFsDelete`, `AppFoDirErase`, `AppFoFileErase`, `ApsDcfDeleteAll` +3 |
| `800c5008` | `_fx_media_get_burst_size` | 68 |  | — | `_fx_file_open_burst`, `_fx_media_open_burst`, `_fx_media_write_burst`, `_fx_media_quick_format` |
| `800c504c` | `_fx_media_open_burst` | 268 | Chiama tramite puntatore | `_fx_media_get_burst_size`, `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked` | `_fx_media_quick_format`, `UfiCmdHandler` |
| `800c5158` | `_fx_media_write_burst` | 608 | Chiama tramite puntatore | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_media_get_burst_size` | `_fx_media_quick_format`, `UfiCmdHandler` |
| `800c53b8` | `_fx_media_close_burst` | 276 | Chiama tramite puntatore | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked` | `_fx_media_quick_format`, `UfiCmdHandler` |
| `800c54cc` | `_fx_file_delete` | 684 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_directory_search` +4 | `TimingDumpFile`, `TimingCreateTimeScript`, `LightLogDump`, `PowerStateTime`, `DcfMount` +26 |
| `800c5778` | `_fx_current_file_delete` | 656 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_directory_entry_read` +4 | `DcfDeleteAll`, `DcfCheckFilesForDelete` |
| `800c5a08` | `_fx_utility_FAT_map_flush` | 344 |  | `_fx_utility_log_sector_read`, `_fx_utility_log_sector_write` | `_fx_media_flush`, `_fx_media_close`, `_fx_media_cache_invalidate` |
| `800c5b60` | `_fx_utility_FAT_rewrite` | 500 | Chiama tramite puntatore | — | `_fx_utility_FAT_map_compare`, `TlReadSectors` |
| `800c5d54` | `_fx_utility_FAT_map_compare` | 348 |  | `_fx_utility_FAT_entry_log_read`, `_fx_utility_FAT_rewrite` | `_fx_media_open_ex` |
| `800c5eb0` | `_fx_media_check_lost_cluster_check` | 292 |  | `_fx_utility_FAT_entry_read`, `_fx_utility_FAT_entry_write` | `_fx_media_check` |
| `800c5fd4` | `_fx_directory_entry_read_ex` | 1936 |  | `_fx_utility_FAT_entry_read`, `_fx_utility_log_sector_read`, `_fx_utility_16_unsigned_read`, `_fx_utility_32_unsigned_read` | `_fx_directory_next_full_entry_find`, `_fx_directory_entry_read` |
| `800c6764` | `_fx_directory_entry_read` | 8 | Breve; unica chiamata a `_fx_directory_entry_read_ex` | `_fx_directory_entry_read_ex` | `_fx_directory_free_search`, `_fx_directory_delete`, `_fx_current_file_delete`, `_fx_directory_rename`, `_fx_file_rename` +3 |
| `800c676c` | `_fx_utility_log_sector_read` | 672 | Chiama tramite puntatore | — | `_fx_utility_FAT_flush`, `_fx_utility_FAT_entry_log_read`, `_fx_directory_free_search`, `_fx_directory_create`, `_fx_utility_FAT_map_flush` +7 |
| `800c6a0c` | `_fx_dram_driver` | 444 | Chiama tramite puntatore | `_fx_utility_memory_copy`, `_fx_partition_offset_calculate` | via puntatore: `AppMediaGetDriverFunction`, `DownloadCard` |
| `800c6bc8` | `_fx_media_close` | 820 | Dati: `_fx_system_date`, `_fx_system_time`, `_fx_system_media_opened_ptr` +1 | `_tx_thread_interrupt_control`, `_fx_utility_get_time`, `_fx_directory_entry_write`, `_fx_utility_FAT_flush`, `_fx_utility_FAT_map_flush` +3 | `AppFbLoader`, `AppBootSectionInit`, `_fx_media_open_ex`, `_fx_media_quick_format`, `GetFastBootResourceMedia` +21 |
| `800c6efc` | `_fx_directory_default_get` | 148 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked` | `DirectFsDirectoryChange`, `AppFoDirErase`, `FileOperation`, `MonitorMount`, `MonitorMountX` +3 |
| `800c6f90` | `_fx_file_attributes_read` | 276 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_directory_search` | `AppFbLoader`, `DirectFsAttributesRead`, `AppFoFileCopy`, `AppGetImageFileAttributes`, `AppGetImageAttributes` +1 |
| `800c70a4` | `_fx_file_date_time_read` | 316 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_directory_search` | `DirectFsFileDateTimeRead`, `AppFoFileCopy` |
| `800c71e0` | `_fx_onenand_get_geometry` | 148 |  | — | `_fx_onenand_driver` |
| `800c7274` | `_fx_onenand_driver` | 444 | Dati: `hOneNandTlInfo` | `TlFormatPartition`, `_fx_onenand_get_geometry`, `TlAbort`, `TlBootRead`, `TlFlush` +4 | via puntatore: `AppMediaGetDriverFunction`, `BurnGetHandle`, `_fs_mount` |
| `800c7430` | `_fx_utility_32_unsigned_write` | 32 |  | — | `_fx_utility_FAT_flush`, `_fx_media_additional_info_update`, `_fx_directory_entry_write`, `_fx_partition_format`, `_fx_utility_create_boot_sector` +1 |

## Os/Fs/Media/Nor/Tl\_nor.c

1 funzioni, da `800c7450` a `800c7450`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800c7450` | `NorTlInit` | 104 | Dati: `pbyNorTlWorkBlock` | `PoolFreeEx`, `PoolAllocEx` | `_fx_nor_driver` |

## Tra Os/Fs/Media/Nor/Tl\_nor.c e Os/Fs/Media/MassStorage/Fx\_mass\_storage.c

26 funzioni, da `800c74b8` a `800cadc4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800c74b8` | `NorTlReadSectors` | 444 | Dati: `ulNorTlCachedBlock`, `pbyNorTlWorkBlock` | `FcuNorOperation`, `_fx_utility_memory_copy` | `_fx_nor_driver` |
| `800c7674` | `NorTlEraseSectors` | 376 |  | `FcuNorOperation`, `_tx_counter_get` | `NorTlWriteSectors`, `NorTlFlush`, `_fx_nor_driver`, `BurnNor`, `MonitorNorErase` |
| `800c77ec` | `NorTlWriteSectors` | 452 | Dati: `ulNorTlCachedBlock`, `pbyNorTlWorkBlock` | `NorTlEraseSectors`, `FcuNorOperation`, `_fx_utility_memory_copy` | `_fx_nor_driver` |
| `800c79b0` | `NorTlFlush` | 172 | Dati: `ulNorTlCachedBlock`, `pbyNorTlWorkBlock` | `NorTlEraseSectors`, `FcuNorOperation` | `_fx_nor_driver` |
| `800c7a5c` | `_fx_directory_attributes_read` | 276 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_directory_search` | `DirectFsAttributesRead`, `FileOperation` |
| `800c7b70` | `_fx_file_read` | 1308 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_utility_log_sector_read` +3 | `AppElfLoadFile`, `_fx_file_get_line`, `_fx_file_unicode_copy`, `GdiLoadZbmEx`, `GdiLoadZstFile` +32 |
| `800c808c` | `_fx_file_get_line` | 276 |  | `_fx_file_read`, `_fx_file_relative_seek` | `DirectFsFileGetLine` |
| `800c81a0` | `_fx_directory_entry_write` | 2568 |  | `_fx_utility_log_sector_read`, `_fx_utility_16_unsigned_write`, `_fx_utility_32_unsigned_write`, `_fx_utility_log_sector_write`, `_fx_utility_FAT_entry_read` | `_fx_media_flush`, `_fx_directory_free_search`, `_fx_file_close_ex`, `_fx_directory_create`, `_fx_file_truncate_release` +13 |
| `800c8ba8` | `_fx_utility_log_sector_write` | 520 | Chiama tramite puntatore | `_fx_utility_memory_copy` | `_fx_utility_FAT_flush`, `_fx_utility_FAT_map_flush`, `_fx_directory_entry_write`, `_fx_directory_unicode_entry_change`, `_fx_file_write` +1 |
| `800c8db0` | `_fx_media_boot_info_extract` | 416 |  | `_fx_utility_16_unsigned_read`, `_fx_utility_32_unsigned_read` | `_fx_media_open_ex`, `_fx_media_quick_format` |
| `800c8f50` | `_fx_unicode_length` | 60 |  | — | — |
| `800c8f8c` | `_fx_directory_unicode_entry_read` | 1904 |  | `_fx_utility_FAT_entry_read`, `_fx_utility_log_sector_read`, `_fx_utility_16_unsigned_read`, `_fx_utility_32_unsigned_read` | `_fx_directory_unicode_search` |
| `800c96fc` | `_fx_directory_unicode_search` | 688 |  | `_fx_utility_FAT_entry_read`, `_fx_directory_unicode_entry_read` | `_fx_file_unicode_delete`, `_fx_directory_unicode_delete`, `_fx_file_unicode_copy`, `_fx_directory_unicode_name_test` |
| `800c99ac` | `_fx_file_unicode_delete` | 712 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_directory_unicode_search` +3 | `DirectFsUnicodeDelete` |
| `800c9c74` | `_fx_directory_unicode_delete` | 320 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_directory_unicode_search` +1 | `DirectFsUnicodeDelete` |
| `800c9db4` | `_fx_directory_unicode_entry_change` | 784 |  | `_fx_utility_log_sector_read`, `_fx_utility_log_sector_write`, `_fx_utility_FAT_entry_read` | `_fx_file_unicode_copy` |
| `800ca0c4` | `_fx_file_unicode_copy` | 1016 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_directory_unicode_search` +7 | — |
| `800ca4bc` | `_fx_directory_unicode_name_test` | 268 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_directory_unicode_search` | `DirectFsUnicodeDelete` |
| `800ca5c8` | `_fx_media_cache_invalidate` | 104 |  | `_fx_utility_FAT_flush`, `_fx_utility_FAT_map_flush` | `_fx_media_check` |
| `800ca630` | `_fx_system_initialize` | 40 | Dati: `_fx_system_date`, `_fx_system_media_opened_ptr`, `_fx_system_media_opened_count` +1 | — | in tabella: `sSectionInit` |
| `800ca658` | `_fx_utility_memory_copy` | 16 | Breve; unica chiamata a `memcpy` | `memcpy` | `_fx_file_write_burst`, `_fx_dram_driver`, `NorTlReadSectors`, `NorTlWriteSectors`, `_fx_file_read` +5 |
| `800ca668` | `_fx_utility_memory_set` | 8 | Breve; unica chiamata a `memset` | `memset` | `_fx_media_driver_init`, `_fx_media_open_ex`, `_fx_partition_create`, `_fx_media_quick_format`, `_fx_partition_format` +11 |
| `800ca670` | `_fx_directory_rename` | 1168 | Dati: `_fx_system_date`, `_fx_system_time` | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_directory_search` +7 | `DirectFsRename`, `FileOperation`, `PCDir::Rename(char const*, char const*)`, `PtpDbUpdateObjectFileName` |
| `800cab00` | `_fx_directory_first_full_entry_find` | 272 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_directory_next_full_entry_find` | `DcfFsGetFirst`, `DirectFsDirectoryEntryGet`, `DirectFsDirectoryEntryGetEx`, `DirectFsDirectoryEntryGetEx2`, `AppFileGetAttributes` +3 |
| `800cac10` | `_fx_media_check_FAT_chain_check` | 436 |  | `_fx_utility_FAT_entry_read` | `_fx_media_check` |
| `800cadc4` | `MassStorageDoReadWrite10` | 532 | Dati: `psCbw`, `byLun`, `hBulkOut` +2 | `memset`, `UsbHostSend`, `UsbHostGetTransferStatus`, `UsbHostReceive` | `_fx_mass_storage_driver` |

## Os/Fs/Media/MassStorage/Fx\_mass\_storage.c

1 funzioni, da `800cafd8` a `800cafd8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800cafd8` | `_fx_mass_storage_driver` | 1808 | Dati: `psCbw`, `psCsw`, `hCtrl` +3 | `MassStorageDoReadWrite10`, `_fx_partition_offset_calculate`, `PoolFreeEx`, `PoolAllocEx`, `memset` +4 | via puntatore: `AppMediaGetDriverFunction` |

## Tra Os/Fs/Media/MassStorage/Fx\_mass\_storage.c e Os/Fs/Fx/fx\_mfmt.c

2 funzioni, da `800cb6e8` a `800cb794`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800cb6e8` | `_fx_utility_get_time` | 172 |  | `RtcGetUserTime`, `gmtime`, `RtcGetBaseYear` | `_fx_media_flush`, `_fx_directory_free_search`, `_fx_file_close_ex`, `_fx_directory_create`, `_fx_media_close` +3 |
| `800cb794` | `_fx_file_relative_seek` | 68 |  | `_fx_file_seek` | `_fx_file_get_line`, `DirectFsFileRelSeek`, `Read`, `PCFile::Seek(long*, int)`, `PCFile::Read(void*, unsigned long*)` +2 |

## Os/Fs/Fx/fx\_mfmt.c

3 funzioni, da `800cb7d8` a `800cc39c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800cb7d8` | `_fx_partition_create` | 1264 | Chiama tramite puntatore | `PoolCallocEx`, `PoolFreeEx`, `_fx_utility_memory_set`, `_fx_utility_create_mbr_sector` | `AppMediaFormat` |
| `800cbcc8` | `_fx_media_quick_format` | 1748 | Chiama tramite puntatore | `_fx_media_get_burst_size`, `PoolAllocEx`, `_fx_media_close`, `PoolFreeEx`, `_tx_semaphore_put` +9 | `_fx_partition_format` |
| `800cc39c` | `_fx_partition_format` | 2592 | Testi: `FileX Media Semaphore` | `PoolCallocEx`, `_tx_semaphore_create`, `_tx_semaphore_delete`, `PoolFreeEx`, `_fx_utility_get_geometry` +8 | `AppMediaFormat` |

## Tra Os/Fs/Fx/fx\_mfmt.c e Os/Fs/Media/Nor/Fx\_nor.c

13 funzioni, da `800ccdbc` a `800ce5e0`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800ccdbc` | `_fx_partition_mount` | 196 | Chiama tramite puntatore | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked` | `AppLoadPartition` |
| `800cce80` | `_fx_file_write` | 1912 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_utility_FAT_entry_read` +6 | `TimingFprintf`, `PowerStatePrintf`, `_fx_file_unicode_copy`, `DirectFsFileWrite`, `DirectFastBootResourceWrite` +27 |
| `800cd5f8` | `_fx_file_rename` | 1288 | Dati: `_fx_system_date`, `_fx_system_time` | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_directory_search` +7 | `DirectFsRename`, `AppFoFileCopy`, `PCFile::Rename(char const*, char const*)`, `PtpDbUpdateObjectFileName` |
| `800cdb00` | `_fx_nand_get_geometry` | 508 |  | — | `_fx_nand_driver` |
| `800cdcfc` | `_fx_nand_driver` | 496 | Dati: `hNandTlInfo` | `TlFormatPartition`, `_fx_nand_get_geometry`, `TlAbort`, `TlBootRead`, `TlFlush` +5 | `_fx_nand_seq_read_driver`, `_fx_nand_non_seq_read_driver` |
| `800cdeec` | `_fx_nand_seq_read_driver` | 8 | Breve; unica chiamata a `_fx_nand_driver` | `_fx_nand_driver` | via puntatore: `AppMediaGetDriverFunction`, `BurnGetHandle`, `UfiCmdHandler` |
| `800cdef4` | `_fx_nand_non_seq_read_driver` | 8 | Breve; unica chiamata a `_fx_nand_driver` | `_fx_nand_driver` | via puntatore: `AppMediaGetDriverFunction`, `BurnGetHandle`, `UfiCmdHandler` |
| `800cdefc` | `_fx_file_attributes_set` | 432 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_directory_search` +2 | `DirectFsAttributesSet`, `AppFoFileCopy`, `FileOperation`, `AppMediaPostFormat`, `PtpDbSetProtected` +1 |
| `800ce0ac` | `_fx_file_date_time_set` | 508 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_directory_search` +2 | `DirectFsFileDateTimeSet`, `AppFoFileCopy` |
| `800ce2a8` | `_fx_current_file_attributes_set` | 456 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_directory_entry_read` +2 | `DcfLockAll` |
| `800ce470` | `_fx_directory_name_extract` | 216 |  | — | `_fx_directory_create`, `_fx_directory_rename`, `_fx_file_rename`, `_fx_file_create`, `_fx_directory_search` |
| `800ce548` | `_fx_utility_log_sector_flush` | 152 | Chiama tramite puntatore | — | `_fx_file_close_ex`, `_fx_directory_create`, `_fx_directory_delete`, `_fx_file_delete`, `_fx_current_file_delete` +7 |
| `800ce5e0` | `NorGetExtMediaInfo` | 96 |  | — | `_fx_nor_driver` |

## Os/Fs/Media/Nor/Fx\_nor.c

1 funzioni, da `800ce640` a `800ce640`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800ce640` | `_fx_nor_driver` | 1168 | Testi: `Unsupported Nor Vendor 0x%x`. Dati: `DrawThickLine` | `Printf_B`, `NorTlReadSectors`, `_fx_partition_offset_calculate`, `FcuNorOperation`, `NorGetExtMediaInfo` +6 | `MonitorNorReadPhysical` |

## Tra Os/Fs/Media/Nor/Fx\_nor.c e Os/Fs/Media/Common/Tl.c

20 funzioni, da `800cead0` a `800cf31c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800cead0` | `_fx_utility_partition_get` | 220 |  | — | `_fx_partition_offset_calculate` |
| `800cebac` | `_fx_partition_offset_calculate` | 444 |  | `_fx_utility_partition_get` | `_fx_all_ata_driver`, `_fx_sd_driver_ex`, `_fx_dram_driver`, `_fx_mass_storage_driver`, `_fx_partition_format` +6 |
| `800ced68` | `TlReadWriteRedundantData` | 248 | Dati: `sTlResBlockRddt` | `_tx_mutex_get`, `memcpy`, `_tx_mutex_put` | `TlFcuOperation`, `TlGetUnitRedundant` |
| `800cee60` | `TlSectorToUnit` | 20 |  | — | `TlMediaOperation`, `TlFormatPartition`, `TlReadWriteSectors`, `TlVirtualSectorToPhysicalSector` |
| `800cee74` | `TlVirtualUnitToPhysicalUnit` | 132 | Testi: `Returning NO_UNIT from TlVirtualUnitToPhysicalUn…`. Dati: `bDebugPrint` | `Printf_B` | `TlMountUnits`, `TlFormatMedia`, `TlGetCachedUnitBuffer`, `TlVirtualSectorToPhysicalSector` |
| `800ceef8` | `TlSectorToOffsetSector` | 24 |  | — | `TlReadWriteSectors`, `TlVirtualSectorToPhysicalSector` |
| `800cef10` | `TlMsUnitInZoneCorrection` | 40 |  | — | `TlVirtualUnitToZone`, `TlVirtualUnitToOffsetUnit` |
| `800cef38` | `TlVirtualUnitToZone` | 56 |  | `TlMsUnitInZoneCorrection` | `TlMountUnits`, `TlWriteBackCachedEntry`, `TlFormatMedia` |
| `800cef70` | `TlVirtualUnitToOffsetUnit` | 52 |  | `TlMsUnitInZoneCorrection` | `TlPrepareRedundantForWrite`, `TlMarkSector` |
| `800cefa4` | `TlPhysicalUnitToZone` | 24 |  | — | `TlParseRedundant`, `TlBadUnitsInZones`, `TlMarkUnitBad`, `TlMountUnits`, `TlFormatPartition` |
| `800cefbc` | `TlUnitToStartSector` | 12 |  | — | `TlMarkUnit`, `TlGetUnitRedundant`, `TlReadSectorsInUnit`, `TlMountUnits`, `TlWriteBackCachedEntry` +3 |
| `800cefc8` | `TlMsUpdateBadBlockCounter` | 72 |  | — | `TlMarkSector`, `TlMountUnits` |
| `800cf010` | `TlGetNumberOfSetBits` | 40 |  | — | `TlGetSsfdcAddressParity`, `TlIsUnitGood`, `TlMediaOperation`, `TlBootRead` |
| `800cf038` | `TlGetSsfdcAddressParity` | 36 | Breve; unica chiamata a `TlGetNumberOfSetBits` | `TlGetNumberOfSetBits` | `TlSsfdcAddressToBytes`, `TlParseRedundant` |
| `800cf05c` | `TlSsfdcAddressToBytes` | 84 |  | `TlGetSsfdcAddressParity` | `TlPrepareRedundantForWrite`, `TlMarkSector` |
| `800cf0b0` | `TlCreateSsfdcAddress` | 44 |  | — | `TlParseRedundant` |
| `800cf0dc` | `TlPrepareRedundantForWrite` | 256 |  | `_fx_utility_memory_set`, `TlVirtualUnitToOffsetUnit`, `TlSsfdcAddressToBytes` | `TlWriteBackCachedEntry`, `TlFormatMedia` |
| `800cf1dc` | `TlSetLastErrorStatus` | 300 | Dati: `gulTlErrorStatus`, `fnTlTooManyBadUnitsCb`, `fnTlUserDataErrorCb` +3 | — | `TlFcuOperation`, `TlMediaOperation`, `TlMarkUnitBad`, `TlNandParseId`, `TlOneNandParseId` +5 |
| `800cf308` | `TlSetWpStatus` | 20 |  | — | `TlMarkUnitBad`, `TlMountUnits`, `TlFormatMedia`, `TlFormatPartition`, `_fx_ms_driver_ex` |
| `800cf31c` | `TlIsUnitGood` | 340 |  | `TlGetNumberOfSetBits` | `TlGetUnitRedundant`, `TlMountUnits` |

## Os/Fs/Media/Common/Tl.c

54 funzioni, da `800cf470` a `800d5a14`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800cf470` | `TlInitCache` | 228 |  | `PoolAllocEx` | `TlFlushCache`, `TlDriverInit` |
| `800cf554` | `TlParseRedundant` | 556 | Testi: `Parity for vu=0x%X (pu=0x%X) is bad: 0x%X 0x%X 0…`, `Parity for vu=0x%X (pu=0x%X) is bad: 0x%X 0x%X` | `TlCreateSsfdcAddress`, `TlGetSsfdcAddressParity`, `Printf_B`, `TlPhysicalUnitToZone` | `TlIsPhysicalUnitValid`, `TlMountUnits` |
| `800cf780` | `TlRemapUnit` | 264 | Testi: `Remapping VUNIT=%hd: OLD PUNIT=%hd, NEW PUNIT=%h…` | `Printf_B` | `TlMountUnits` |
| `800cf888` | `TlFreeMemory` | 284 |  | `PoolFreeEx`, `_tx_semaphore_put`, `_tx_semaphore_delete` | `TlAbort`, `TlDriverInit` |
| `800cf9a4` | `TlBadUnitsInZones` | 292 |  | `PoolCallocEx`, `TlPhysicalUnitToZone` | `TlMarkUnitBad`, `TlMountUnits`, `TlFormatMedia`, `TlFormatPartition` |
| `800cfac8` | `TlMsReservedSectors` | 88 |  | — | `TlMediaInit`, `TlDriverInit` |
| `800cfb20` | `TlFcuOperation` | 820 |  | `FcuNandOperation`, `FsGetExternalCardStatus`, `FcuSsfdcOperation`, `FcuGetSectorCount`, `EccCheckAndFix` +4 | `TlMediaOperation`, `TlMsReadBootSector`, `TlMediaInit`, `TlMountUnits` |
| `800cfe54` | `TlMediaOperation` | 1476 | Testi: `Failed in TlEvacuateSectors`, `Evacuating sectors 0x%x--0x%x`, `Failed while trying to destroy (%d) the CIS unit…`. Dati: `bDebugPrint` | `FsGetExternalCardStatus`, `TlFcuOperation`, `Printf_B`, `_fx_utility_memory_set`, `TlMarkSector` +3 | `TlMarkSector`, `TlGetUnitRedundant`, `TlErasePhysicalUnit`, `TlIsPhysicalUnitValid`, `TlReadSectorsInUnit` +5 |
| `800d0418` | `TlMarkSector` | 1124 | Testi: `Failed in TlMsMarkSector (2) 0x%X`, `Failed in TlSsfdcMarkSector (1) 0x%X`, `Failed in TlMsMarkSector (1) 0x%X` +1. Dati: `bDebugPrint` | `TlMediaOperation`, `Printf_B`, `TlVirtualUnitToOffsetUnit`, `TlSsfdcAddressToBytes`, `TlMsUpdateBadBlockCounter` +1 | `TlMediaOperation`, `TlMarkUnit`, `TlWriteBackCachedEntry` |
| `800d087c` | `TlMarkUnit` | 116 |  | `TlUnitToStartSector`, `TlMarkSector` | `TlMarkUnitBad`, `TlMountUnits` |
| `800d08f0` | `TlMarkUnitBad` | 484 | Testi: `Marking the unit as bad 0x%X`, `Trying to mark a boot block %d!`. Dati: `bDebugPrint`, `gbTlDebugMode` | `TlBadUnitsInZones`, `TlPhysicalUnitToZone`, `PoolFreeEx`, `Printf_B`, `TlSetLastErrorStatus` +2 | `TlGetUnitRedundant`, `TlErasePhysicalUnit`, `TlWriteBackCachedEntry`, `TlFormatMedia` |
| `800d0ad4` | `TlGetUnitRedundant` | 668 |  | `TlUnitToStartSector`, `TlMediaOperation`, `TlIsUnitGood`, `PoolFreeEx`, `PoolAllocEx` +2 | `TlMountUnits` |
| `800d0d70` | `TlErasePhysicalUnit` | 384 | Testi: `Failed while trying to erase the CIS unit`. Dati: `bDebugPrint` | `TlMediaOperation`, `Printf_B`, `TlMarkUnitBad` | `TlMountUnits`, `TlFindFreeUnit`, `TlWriteBackCachedEntry`, `TlFormatMedia`, `TlFormatPartition` |
| `800d0ef0` | `TlIsPhysicalUnitValid` | 212 |  | `TlMediaOperation`, `TlParseRedundant` | `TlMountUnits` |
| `800d0fc4` | `TlReadSectorsInUnit` | 364 | Testi: `Failed in TlReadSectorsInUnit 0x%X`. Dati: `bDebugPrint` | `TlUnitToStartSector`, `FsGetExternalCardStatus`, `TlMediaOperation`, `Printf_B` | `TlGetCachedUnitBuffer` |
| `800d1130` | `TlLock` | 12 | Breve; unica chiamata a `_tx_semaphore_get` | `_tx_semaphore_get` | `TlAbort`, `TlFlush`, `TlFormatMedia`, `TlFormatPartition`, `TlDriverInit` +3 |
| `800d113c` | `TlUnlock` | 8 | Breve; unica chiamata a `_tx_semaphore_put` | `_tx_semaphore_put` | `TlAbort`, `TlFlush`, `TlFormatMedia`, `TlFormatPartition`, `TlDriverInit` +3 |
| `800d1144` | `TlNandParseId` | 96 |  | `FcuNandParseId`, `TlSetLastErrorStatus` | `TlMediaInit`, `NandReadSectors`, `MonitorSsfdcErase`, `MonitorNandErase`, `MonitorNandSsfdcReadPhysical` +2 |
| `800d11a4` | `TlOneNandParseId` | 72 |  | `FcuOneNandParseId`, `TlSetLastErrorStatus` | `TlMediaInit`, `OneNandReadSectors` |
| `800d11ec` | `TlMsReadBootSector` | 364 |  | `PoolAllocEx`, `TlFcuOperation`, `PoolFreeEx` | `TlMediaInit`, `_fx_ms_driver_ex` |
| `800d1358` | `TlAbort` | 324 | Dati: `bDebugPrint`, `sTlResBlockRddt` | `TlLock`, `TlFreeMemory`, `TlUnlock`, `_tx_mutex_get`, `_tx_mutex_put` +2 | `_fx_ssfdc_driver`, `_fx_onenand_driver`, `_fx_nand_driver`, `_fx_ms_driver_ex` |
| `800d149c` | `TlMediaInit` | 1800 | Testi: `Read ID failed`, `Read CIS failed`, `BAD BLOCK: Unit %d sector 0` +3. Dati: `bDebugPrint`, `DrawThickLine`, `GdiDrawLine` +1 | `TlSetLastErrorStatus`, `_fx_utility_memory_set`, `TlFcuOperation`, `Printf_B`, `TlOneNandParseId` +7 | `_fx_ssfdc_driver`, `_fx_onenand_driver`, `_fx_nand_driver`, `_fx_ms_driver_ex` |
| `800d1ba4` | `TlTurnQuickFormat` | 12 | Imposta `gbQuickFormat` | — | `AppSetParamLong` |
| `800d1bb0` | `TlIsQuickFormat` | 12 | Restituisce `gbQuickFormat` | — | `_fx_ms_driver_ex` |
| `800d1bbc` | `TlTurnMsFormatLogicSet` | 12 | Imposta `gbMsFormatLogicSet` | — | `AppSetParamLong`, `_fx_ms_driver_ex` |
| `800d1bc8` | `TlGetLastErrorStatus` | 28 | Dati: `gulTlErrorStatus` | — | `AppGetParamLong` |
| `800d1be4` | `TlTurnQuickMount` | 12 | Imposta `bQuickMount` | — | `AppSetParamLong` |
| `800d1bf0` | `TlFlushOnWrite` | 12 | Imposta `bFlushOnWrite` | — | `AppSetParamLong` |
| `800d1bfc` | `TlInstallCallback` | 84 | Dati: `fnTlTooManyBadUnitsCb`, `fnTlUserDataErrorCb`, `fnTlAccessTimeOut` +1 | — | `AppSetParamLong` |
| `800d1c50` | `TlInitUserPartitionBlocks` | 320 |  | `FcuMediaInfoGet` | `TlDriverInit` |
| `800d1d90` | `TlZoneToPhysicalBlocks` | 20 |  | — | `TlBootInitZones` |
| `800d1da4` | `TlBurnedSectionToZone` | 160 |  | `FcuMediaInfoGetVirBlocksPerZone` | `TlBootMountPartition` |
| `800d1e44` | `TlMarkZoneAsMounted` | 52 |  | — | `TlBootInitZones` |
| `800d1e78` | `TlBootInitRedundant` | 244 | Dati: `sTlResBlockRddt` | `_tx_mutex_get`, `FcuNandOperation`, `_tx_mutex_put` | `TlBootInitZones` |
| `800d1f6c` | `TlBootInitZones` | 328 |  | `TlZoneToPhysicalBlocks`, `TlBootInitRedundant`, `TlMarkZoneAsMounted`, `TlBootInitUnits` | `TlBootInitAllZones`, `TlBootMountPartition` |
| `800d20b4` | `TlBootInitAllZones` | 188 |  | `TlBootInitZones` | `TlMountUnits`, `TlBootMountPartition` |
| `800d2170` | `TlMountUnits` | 3668 | Testi: `TL ERROR: virtual address is out of range!!!`, `OLYMPUS`, `MPUS` +2. Dati: `bDebugPrint`, `gbyMsCisData`, `DrawThickLine` +1 | `FsGetExternalCardStatus`, `TlIsPhysicalUnitValid`, `TlPhysicalUnitToZone`, `TlBadUnitsInZones`, `PoolFreeEx` +21 | `TlMountAllUnits`, `TlBootInitUnits`, `TlFindFreeUnit`, `TlDriverInit`, `TlMountVirtualUnit` |
| `800d2fc4` | `TlMountAllUnits` | 40 | Breve; unica chiamata a `TlMountUnits` | `TlMountUnits` | `TlBootInitUnits`, `TlFormatMedia`, `TlFormatPartition`, `TlDriverInit` |
| `800d2fec` | `TlBootInitUnits` | 60 |  | `TlMountAllUnits`, `TlMountUnits` | `TlBootInitZones` |
| `800d3028` | `TlFindFreeUnit` | 584 | Dati: `bDebugPrint` | `TlErasePhysicalUnit`, `FsGetExternalCardStatus`, `TlMountUnits`, `Printf_B` | `TlMountUnits`, `TlWriteBackCachedEntry`, `TlFormatMedia` |
| `800d3270` | `TlWriteBackCachedEntry` | 1392 | Testi: `Failed in TlWriteBackCachedEntry (3)`, `Failed while trying to overwrite the CIS unit 0x…`, `Failed in TlWriteSectorsInUnit 0x%X` +1. Dati: `bDebugPrint`, `DrawThickLine` | `TlVirtualUnitToZone`, `TlFindFreeUnit`, `TlUnitToStartSector`, `FsGetExternalCardStatus`, `TlPrepareRedundantForWrite` +6 | `TlFlushCache`, `TlGetCachedUnitBuffer` |
| `800d37e0` | `TlFlushCache` | 116 |  | `TlWriteBackCachedEntry`, `TlInitCache` | `TlFlush`, `TlWriteSectors`, `TlReadSectors` |
| `800d3854` | `TlFlush` | 104 | Dati: `bDebugPrint` | `TlLock`, `TlFlushCache`, `TlUnlock` | `_fx_ssfdc_driver`, `_fx_onenand_driver`, `_fx_nand_driver`, `TlFormatMedia`, `TlFormatPartition` +1 |
| `800d38bc` | `TlFormatMedia` | 1760 | Testi: `Failed inside TlWriteCisIdiBlock (2)`, `Failed in TlFormatMedia`, `TL is not initialized (6)`. Dati: `bDebugPrint`, `gbQuickFormat`, `gbMsFormatLogicSet` +2 | `TlFlush`, `TlLock`, `TlUnlock`, `TlVirtualUnitToPhysicalUnit`, `TlPrepareRedundantForWrite` +15 | `_fx_ssfdc_driver`, `_fx_ms_driver_ex` |
| `800d3f9c` | `TlFormatPartition` | 724 | Testi: `TL is not initialized (5)`. Dati: `bDebugPrint`, `gbQuickFormat` | `TlFlush`, `TlLock`, `TlMountAllUnits`, `TlSetWpStatus`, `TlSectorToUnit` +7 | `_fx_onenand_driver`, `_fx_nand_driver` |
| `800d4270` | `TlDriverInit` | 1784 | Testi: `TL Semaphore`, `TlInit called with uwNumberOfPhysicalUnits = 0`, `TL RBRD Mutex` +1. Dati: `bDebugPrint`, `bQuickMount`, `sTlResBlockRddt` | `TlLock`, `TlUnlock`, `PoolCallocEx`, `_tx_semaphore_create`, `PoolAllocEx` +16 | `_fx_ssfdc_driver`, `_fx_onenand_driver`, `_fx_nand_driver`, `_fx_ms_driver_ex` |
| `800d4968` | `TlMountVirtualUnit` | 36 | Breve; unica chiamata a `TlMountUnits` | `TlMountUnits` | `TlGetCachedUnitBuffer`, `TlVirtualSectorToPhysicalSector` |
| `800d498c` | `TlGetCachedUnitBuffer` | 924 | Testi: `Failed in TlGetCachedUnitBuffer (1) 0x%X 0x%X`, `Failed in TlGetCachedUnitBuffer (2) 0x%X`, `Failed in TlGetCachedUnitBuffer (3) 0x%X` +1. Dati: `bDebugPrint`, `DrawThickLine` | `TlMountVirtualUnit`, `TlVirtualUnitToPhysicalUnit`, `TlReadSectorsInUnit`, `Printf_B`, `TlWriteBackCachedEntry` +1 | `TlReadWriteSectors` |
| `800d4d28` | `TlReadWriteSectors` | 1132 | Testi: `Failed in TlReadWriteSectors (1) - 0x%X 0x%X 0x%…`, `Failed in TlWriteVirtualUnit (2) 0x%X`, `Failed in TlReadWriteSectors (2) - 0x%X 0x%X 0x%…` +4. Dati: `bDebugPrint` | `TlSectorToUnit`, `TlSectorToOffsetSector`, `TlGetCachedUnitBuffer`, `_fx_utility_memory_copy`, `TlUnitToStartSector` +2 | `TlWriteSectors`, `TlReadSectors` |
| `800d5194` | `TlWriteSectors` | 200 | Testi: `TL is not initialized (3)`. Dati: `bDebugPrint`, `bFlushOnWrite` | `TlLock`, `TlReadWriteSectors`, `TlUnlock`, `TlFlushCache`, `Printf_B` | `_fx_ssfdc_driver`, `_fx_onenand_driver`, `_fx_nand_driver`, `_fx_ms_driver_ex` |
| `800d525c` | `TlVirtualSectorToPhysicalSector` | 140 |  | `TlSectorToUnit`, `TlMountVirtualUnit`, `TlVirtualUnitToPhysicalUnit`, `TlUnitToStartSector`, `TlSectorToOffsetSector` | `TlReadSectors` |
| `800d52e8` | `TlReadSectors` | 788 | Testi: `TL is not initialized (4)`. Dati: `bDebugPrint` | `TlLock`, `TlReadWriteSectors`, `_fx_utility_FAT_rewrite`, `TlSetLastErrorStatus`, `TlUnlock` +4 | `_fx_ssfdc_driver`, `_fx_onenand_driver`, `_fx_nand_driver`, `TlBootRead`, `_fx_ms_driver_ex` |
| `800d55fc` | `TlBootRead` | 1048 | Testi: `MBR verification failed - 0x%X, 0x%X`, `PBR verification failed - 0x%X %d %d %d 0x%X`, `TL is not initialized (7)`. Dati: `bDebugPrint` | `TlMediaOperation`, `_fx_partition_offset_calculate`, `TlReadSectors`, `TlSetLastErrorStatus`, `Printf_B` +2 | `_fx_ssfdc_driver`, `_fx_onenand_driver`, `_fx_nand_driver`, `_fx_ms_driver_ex` |
| `800d5a14` | `TlBootMountPartition` | 448 |  | `TlLock`, `TlUnlock`, `FcuMediaInfoGet`, `TlBurnedSectionToZone`, `TlBootInitZones` +2 | `_fx_nand_driver` |

## Tra Os/Fs/Media/Common/Tl.c e Os/Fs/Media/Ms/Fx\_ms.c

5 funzioni, da `800d5bd4` a `800d6180`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800d5bd4` | `_fx_directory_attributes_set` | 332 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_directory_search` +2 | `DirectFsAttributesSet`, `FileOperation`, `PtpDbSetProtected` |
| `800d5d20` | `_fx_file_seek` | 716 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_utility_FAT_entry_read` | `AppElfLoadFile`, `_fx_file_read`, `_fx_file_relative_seek`, `ApsWavCommitFile`, `DirectFsFileSeek` +22 |
| `800d5fec` | `_fx_utility_16_unsigned_read` | 20 |  | — | `_fx_utility_FAT_entry_log_read`, `_fx_media_additional_info_update`, `_fx_all_ata_driver`, `_fx_sd_driver_ex`, `_fx_directory_entry_read_ex` +4 |
| `800d6000` | `_fx_directory_information_get` | 384 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_directory_search` | `GdiLoadZbmEx`, `GdiLoadZstFile`, `GdiCreateFont`, `GdiLoadPngEx`, `FileOperation` +19 |
| `800d6180` | `_fx_ms_get_geometry` | 292 |  | — | `_fx_ms_driver_ex` |

## Os/Fs/Media/Ms/Fx\_ms.c

1 funzioni, da `800d62a4` a `800d62a4`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800d62a4` | `_fx_ms_driver_ex` | 2672 | Testi: `FCU_OP_READ_ID error, status = %d`. Dati: `hMsTlInfo`, `GdiDrawLine`, `FntDrawText` | `FcuMsProOperation`, `Printf_B`, `PoolFreeEx`, `TlReadSectors`, `TlFlush` +15 | `_fx_ms_driver`, `_fx_ms_driver_sfcu` |

## Tra Os/Fs/Media/Ms/Fx\_ms.c e Os/Fs/Media/LbaNand/Fx\_lba\_nand.c

12 funzioni, da `800d6d14` a `800d8010`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800d6d14` | `_fx_ms_driver` | 8 | Breve; unica chiamata a `_fx_ms_driver_ex` | `_fx_ms_driver_ex` | `AppGetParamLong` |
| `800d6d1c` | `_fx_ms_driver_sfcu` | 8 | Breve; unica chiamata a `_fx_ms_driver_ex` | `_fx_ms_driver_ex` | via puntatore: `AppMediaGetDriverFunction`, `DownloadCard` |
| `800d6d24` | `_fx_force_format_FAT_type` | 72 | Dati: `byForcedFatType` | — | `AppSetParamLong` |
| `800d6d6c` | `_fx_get_FAT_type_by_size` | 60 |  | — | `_fx_utility_get_geometry`, `_fx_utility_create_mbr_sector` |
| `800d6da8` | `_fx_get_forced_FAT_type` | 20 | Dati: `byForcedFatType` | — | `_fx_utility_get_geometry`, `_fx_utility_create_mbr_sector` |
| `800d6dbc` | `_fx_utility_get_geometry` | 960 | Dati: `byForcedFatType`, `DskTableFAT16`, `DskTableFAT32` | `_fx_get_forced_FAT_type`, `_fx_get_FAT_type_by_size` | `_fx_partition_format` |
| `800d717c` | `_fx_utility_create_boot_sector` | 1124 | Testi: `FAT12   NO NAME`, `FAT12   NO NAME`, `NO NAME` +8 | `strlen`, `_fx_utility_memory_copy`, `_fx_utility_memory_set`, `_fx_utility_16_unsigned_write`, `_fx_utility_32_unsigned_write` | `_fx_partition_format` |
| `800d75e0` | `_fx_utility_create_mbr_sector` | 532 |  | `_fx_utility_memory_set`, `_fx_get_FAT_type_by_size`, `_fx_get_forced_FAT_type`, `_fx_utility_32_unsigned_write` | `_fx_partition_create`, `_fx_partition_format` |
| `800d77f4` | `_fx_file_create` | 440 | Dati: `_fx_system_date`, `_fx_system_time` | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_directory_search` +6 | `TimingDumpFile`, `TimingCreateTimeScript`, `LightLogDump`, `PowerStateTime`, `_fx_file_unicode_copy` +25 |
| `800d79ac` | `_fx_media_read` | 192 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_utility_log_sector_read` | `MonitorFlashRead`, `MonitorFlashFlush2`, `UfiCmdHandler`, `AppSetMemMedia`, `AppGetMemMedia` |
| `800d7a6c` | `_fx_directory_search` | 1444 |  | `_fx_directory_name_extract`, `_fx_utility_FAT_entry_read`, `_fx_directory_entry_read` | `_fx_directory_name_test`, `_fx_directory_default_set`, `_fx_directory_create`, `_fx_directory_delete`, `_fx_file_delete` +12 |
| `800d8010` | `_fx_lbanand_get_geometry` | 248 |  | — | `_fx_lbanand_driver_ex` |

## Os/Fs/Media/LbaNand/Fx\_lba\_nand.c

1 funzioni, da `800d8108` a `800d8108`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800d8108` | `_fx_lbanand_driver_ex` | 1132 | Testi: `lba_nand_driver: failed to read ID 2`, `lba_nand_driver: failed to parse ID 2`, `lba_nand_driver: failed to read Boot Sector` +1 | `FcuLbaNandOperation`, `_fx_partition_offset_calculate`, `_fx_utility_memory_set`, `FcuLbaNandParseId2`, `FcuLbaNandSwitchToLbaMode` +6 | `_fx_lbanand_driver` |

## Tra Os/Fs/Media/LbaNand/Fx\_lba\_nand.c e Os/Fs/Fx/fx\_fo.c

2 funzioni, da `800d8574` a `800d8580`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800d8574` | `_fx_lbanand_get_media_type` | 12 | Restituisce `uiMediaType` | — | — |
| `800d8580` | `_fx_lbanand_driver` | 8 | Breve; unica chiamata a `_fx_lbanand_driver_ex` | `_fx_lbanand_driver_ex` | via puntatore: `AppMediaGetDriverFunction`, `BurnGetHandle` |

## Os/Fs/Fx/fx\_fo.c

1 funzioni, da `800d8588` a `800d8588`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800d8588` | `_fx_file_open_ex` | 1544 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_directory_search` +3 | `_fx_file_open` |

## Tra Os/Fs/Fx/fx\_fo.c e Os/Fs/Fx/fx\_mig.c

4 funzioni, da `800d8b90` a `800d91ac`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800d8b90` | `_fx_file_open` | 8 | Breve; unica chiamata a `_fx_file_open_ex` | `_fx_file_open_ex` | `TimingDumpFile`, `TimingCreateTimeScript`, `LightLogDump`, `PowerStateTime`, `AppElfLoad` +60 |
| `800d8b98` | `_fx_media_check` | 1540 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_media_cache_invalidate` +6 | `DirectFsMediaCheck` |
| `800d919c` | `_fx_utility_16_unsigned_write` | 16 |  | — | `_fx_utility_FAT_flush`, `_fx_sd_driver_ex`, `_fx_directory_entry_write`, `_fx_utility_create_boot_sector` |
| `800d91ac` | `_fx_media_information_get` | 292 |  | `_tx_semaphore_get`, `_tx_semaphore_put` | `AppMediaGetGeometry`, `AppMediaGetStatus`, `Filter`, `Burn`, `ApsAviOpenFileWrite` +6 |

## Os/Fs/Fx/fx\_mig.c

1 funzioni, da `800d92d0` a `800d92d0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800d92d0` | `_fx_media_partition_bso_get` | 616 | Chiama tramite puntatore | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `PoolCallocEx` +2 | `MassStorageSetMedia`, `UfiMlunSetMedia`, `UfiSetMedia` |

## Tra Os/Fs/Fx/fx\_mig.c e Os/Gdi/FileFormat/Zbm.c

1 funzioni, da `800d9538` a `800d9538`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `800d9538` | `_fx_media_write` | 216 |  | `_tx_semaphore_put`, `OsThreadSleepMS`, `_tx_semaphore_get`, `FcuIsLocked`, `_fx_utility_log_sector_write` | `MonitorCfErase`, `AppSetMemMedia` |

## Tra Os/Effect/PipData.c e Os/Dcf/Utils.c

9 funzioni, da `8015b158` a `8015bcfc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8015b158` | `DcfIsDir` | 24 |  | — | `ApsDcfRemove` |
| `8015b170` | `DcfMatchExtension` | 240 |  | `strncasecmp` | `DcfRemoveExcluded` |
| `8015b260` | `DcfGetExtensionCode` | 184 |  | `strcasecmp`, `strcpy` | `DcfParseName`, `DcfAdd` |
| `8015b318` | `DcfParseName` | 708 |  | `strlen`, `DcfGetExtensionCode` | `DcfLockAll`, `DcfDeleteAll`, `DcfScanDir`, `DcfMount`, `ApsDcfGetPathByName` |
| `8015b5dc` | `DcfFilterMatch` | 820 | Testi: `THM`. Dati: `ulParamZLightLTable` | `DcfGetDcfFlags`, `strlen`, `strcasecmp`, `strncasecmp`, `DcfGetObjFlags` +2 | `DcfGetNext`, `DcfGetFirst`, `DcfGetPrev`, `DcfGetLast` |
| `8015b910` | `DcfIsStandardName` | 60 |  | — | `DcfLockAll`, `DcfDeleteAll`, `DcfScanDir`, `DcfMount` |
| `8015b94c` | `DcfRemoveExcluded` | 920 | Testi: `AVI` | `DcfGetRootHandle`, `DcfGetFirst`, `DcfGetInfo`, `strupr`, `strstr` +4 | `DcfMount` |
| `8015bce4` | `DcfIsDirectoryMounted` | 24 |  | — | `DcfLockAll`, `DcfDeleteAll`, `DcfDismountByDirection`, `ApsDcfStartScan`, `ApsDcfMakeWindow` +2 |
| `8015bcfc` | `DcfSetDirectoryMountedSign` | 68 |  | — | `DcfLockAll`, `DcfDeleteAll`, `DcfDismountByDirection`, `AppDcfCreateFile`, `ApsDcfMakeWindow` +2 |

## Os/Dcf/Utils.c

28 funzioni, da `8015bd40` a `8015d68c`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8015bd40` | `DcfLockAll` | 1044 |  | `DcfGetRootHandle`, `memset`, `DcfIsDirectoryMounted`, `DcfMount`, `DcfSetDirectoryMountedSign` +15 | `AppDcfSetLockStatusAllinDirNumber`, `ApsDcfSetLockStatusAll` |
| `8015c154` | `DcfDebugPrint` | 16 |  | — | `DcfMount`, `DcfAdd`, `DcfRemoveEx`, `AppDcfSetSearchChars`, `AppDcfSetFreeChars` +21 |
| `8015c164` | `DcfDeleteAll` | 836 |  | `DcfGetRootHandle`, `memset`, `DcfIsDirectoryMounted`, `DcfMount`, `DcfSetDirectoryMountedSign` +13 | `AppDcfDeleteAllinDirNumber`, `ApsDcfDeleteAll`, `ApsDcfRemoveAllFromDirectory` |
| `8015c4a8` | `DcfGetAttributes` | 112 |  | — | `ApsDcfGetFileAttributes`, `get_dcf_info(int, unsigned short*, unsi…` |
| `8015c518` | `DcfSetAttributes` | 72 |  | — | `DirectDCFInvalidateCurrentObjectAttribu…`, `ApsDcfGetFileAttributes` |
| `8015c560` | `DcfGetNumberOfFiles` | 8 |  | — | `DcfDismountByDirection`, `AppDcfCheckSequence`, `ApsDcfStartScan`, `ApsDcfMakeWindow`, `ApsDcfSeek` +1 |
| `8015c568` | `DcfGetNumberOfListFiles` | 8 |  | — | `ApsDcfMount` |
| `8015c570` | `DcfSetCurrentDirHandle` | 12 |  | — | `ApsDcfMount` |
| `8015c57c` | `DcfIsDirectoryScanned` | 28 |  | — | `DcfAdd`, `ApsDcfWaitFolderScan` |
| `8015c598` | `DcfSetDirectoryScannedSign` | 68 |  | — | `AppDcfCreateFile`, `ApsDcfStartScan` |
| `8015c5dc` | `DcfScanDir` | 776 | Dati: `isAbortActivated`, `hDcfFilesPool` | `DcfGetRootHandle`, `memset`, `ListReset`, `DcfMakePath`, `PoolAllocEx` +10 | `ApsDcfStartScan` |
| `8015c8e4` | `DcfCheckMountingNecessity` | 20 | Dati: `uiDcfWindowSize` | — | `DcfDismountByDirection`, `ApsDcfMakeWindow` |
| `8015c8f8` | `DcfDismountByDirection` | 292 |  | `DcfGetRootHandle`, `DcfGetPrev`, `DcfGetNumberOfFiles`, `DcfCheckMountingNecessity`, `DcfIsDirectoryMounted` +4 | `DcfCleanFilesPool` |
| `8015ca1c` | `DcfCleanFilesPool` | 72 |  | `DcfDismountByDirection` | `DcfMount` |
| `8015ca64` | `DcfRemoveDirectory` | 176 |  | `DcfGetFirst`, `DcfGetNext`, `DcfRemove` | `DcfRemoveDuplicate`, `ApsDcfRemoveDirectory`, `ApsDcfDeleteAll` |
| `8015cb14` | `DcfRemoveDuplicate` | 1212 | Dati: `bDcfAllowDirDuplication`, `ulParamZLightLTable` | `DcfGetRootHandle`, `DcfGetInfo`, `PoolAllocEx`, `DcfGetFirst`, `DcfGetNext` +5 | `DcfMount`, `ApsDcfMount` |
| `8015cfd0` | `DcfEnableDebugPrint` | 24 | Breve; unica chiamata a `OsSysHaltEx`. Testi: `DCF debug disabled` | `OsSysHaltEx` | — |
| `8015cfe8` | `DcfDisableDebugPrint` | 8 | Vuota: non fa nulla | — | `ApsDcfInit` |
| `8015cff0` | `DcfGetDirByName` | 212 |  | `DcfGetRootHandle`, `DcfGetFirst`, `DcfMakePath`, `strcmp`, `DcfGetNext` | `ApsDcfGetDirByName` |
| `8015d0c4` | `DcfRenameDir` | 144 |  | `DcfGetRootHandle`, `ListRemove`, `DcfListFind`, `ListInsert` | `ApsDcfRenameDir` |
| `8015d154` | `DcfSetSendMessageFunction` | 16 | Dati: `pfDcfSendMessage` | — | `ApsDcfInit` |
| `8015d164` | `DcfSetAbortActivation` | 12 | Imposta `isAbortActivated` | — | `ApsDcfAbort`, `DcfEventManager` |
| `8015d170` | `DcfSetWindowSize` | 12 | Imposta `uiDcfWindowSize` | — | `AppSetParamLong` |
| `8015d17c` | `DcfGetWindowSize` | 12 | Restituisce `uiDcfWindowSize` | — | `ApsDcfMakeWindow` |
| `8015d188` | `DcfCheckFilesForDelete` | 716 |  | `DcfGetRootHandle`, `memset`, `PoolAllocEx`, `DcfMakePath`, `DcfFsGetFirst` +10 | `ApsDcfRemoveFilesList` |
| `8015d454` | `DcfNameCompare` | 204 |  | — | `DcfNameExistsTest` |
| `8015d520` | `DcfNameExistsTest` | 364 |  | `DcfGetRootHandle`, `ListGetHead`, `DcfNameCompare`, `ListGetNext`, `DcfMakePath` | — |
| `8015d68c` | `DcfNumberExistsTest` | 680 |  | `PoolCallocEx`, `DcfGetRootHandle`, `ListGetHead`, `ListGetNext`, `DcfGetInfo` +2 | `ApsDcfGetCurrDir`, `ApsDcfGetCurrFile` |

## Tra Os/Dcf/Utils.c e Os/Dcf/Mount.c

3 funzioni, da `8015d934` a `8015dd94`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8015d934` | `DcfDump` | 1072 | Testi: `**************************************`, `*      D C F   D A T A B A S E       *`, `**************************************` +1 | `Printf_B`, `DcfGetRootHandle`, `DcfMakePath`, `DcfGetInfo`, `DcfGetLast` +2 | `MonitorDcfDump` |
| `8015dd64` | `DcfLock` | 48 |  | — | `ApsDcfLock`, `PtpDbSetProtected` |
| `8015dd94` | `DcfMakePath` | 292 | Testi: `%03d`, `%04d.%s` | `strcpy`, `strlen`, `sprintf` | `DcfLockAll`, `DcfDeleteAll`, `DcfScanDir`, `DcfGetDirByName`, `DcfCheckFilesForDelete` +40 |

## Os/Dcf/Mount.c

1 funzioni, da `8015deb8` a `8015deb8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8015deb8` | `DcfMount` | 1596 | Testi: `DCFMount 2 Flags=%d`, `DCFMount 2 NULL`, `1=%s` +10. Dati: `isAbortActivated`, `uiAppDcfFilterByDate`, `pfDcfSendMessage` +1 | `DcfGetRootHandle`, `memset`, `DcfDebugPrint`, `DcfMakePath`, `PoolAllocEx` +12 | `DcfLockAll`, `DcfDeleteAll`, `ApsDcfMakeWindow`, `ApsDcfMount`, `ApsDcfSeek` |

## Tra Os/Dcf/Mount.c e Os/Dcf/DcfList.c

16 funzioni, da `8015e4f4` a `8015eea4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8015e4f4` | `DcfDismount` | 280 | Dati: `hDcfFilesPool`, `hDcfDirsPool` | `ListGetHead`, `DcfListDelete`, `ListGetNext` | `DcfDismountByDirection`, `DcfDestroy`, `ApsDcfMount` |
| `8015e60c` | `DcfSetMountFilterContent` | 68 | Dati: `uiAppDcfFilterByDate` | — | `AppSetParamArray` |
| `8015e650` | `DcfGetMountFilterContent` | 68 | Dati: `uiAppDcfFilterByDate` | — | `AppGetParamArray` |
| `8015e694` | `DcfFsGetFirst` | 208 |  | `_fx_directory_default_set`, `_fx_directory_first_full_entry_find` | `DcfLockAll`, `DcfDeleteAll`, `DcfScanDir`, `DcfCheckFilesForDelete`, `DcfMount` |
| `8015e764` | `DcfFsGetNext` | 112 |  | `_fx_directory_next_full_entry_find` | `DcfLockAll`, `DcfDeleteAll`, `DcfScanDir`, `DcfCheckFilesForDelete`, `DcfMount` |
| `8015e7d4` | `DcfGetRootHandle` | 8 |  | — | `AppGetParamLong`, `AppGetParamArray`, `DcfRemoveExcluded`, `DcfLockAll`, `DcfDeleteAll` +47 |
| `8015e7dc` | `DcfGetNext` | 240 |  | `ListGetNext`, `DcfFilterMatch` | `DcfRemoveExcluded`, `DcfDismountByDirection`, `DcfRemoveDirectory`, `DcfRemoveDuplicate`, `DcfGetDirByName` +26 |
| `8015e8cc` | `DcfGetFirst` | 164 |  | `ListGetHead`, `DcfFilterMatch`, `DcfGetNext` | `DcfRemoveExcluded`, `DcfRemoveDirectory`, `DcfRemoveDuplicate`, `DcfGetDirByName`, `DcfDump` +21 |
| `8015e970` | `DcfGetPrev` | 240 |  | `ListGetPrev`, `DcfFilterMatch` | `DcfDismountByDirection`, `DcfGetLast`, `ApsDcfMakeWindow`, `ApsDcfMount`, `ApsDcfSeek` |
| `8015ea60` | `DcfGetLast` | 164 |  | `ListGetTail`, `DcfFilterMatch`, `DcfGetPrev` | `AppGetParamLong`, `AppGetParamArray`, `DcfDismountByDirection`, `DcfDump`, `DirectDcfGetDirInfo` +11 |
| `8015eb04` | `DcfGetInfo` | 712 | Chiama tramite puntatore | `ListGetNext`, `ListGetPrev`, `strncpy` | `AppGetParamLong`, `AppGetParamArray`, `DcfFilterMatch`, `DcfRemoveExcluded`, `DcfRemoveDuplicate` +31 |
| `8015edcc` | `DcfGetCurrentDirHandle` | 8 |  | — | `ApsDcfMakeWindow` |
| `8015edd4` | `DcfGetObjFlags` | 8 |  | — | `DcfFilterMatch`, `DcfMount`, `DcfHiddenObjectStatus`, `DirectDcfGetDirInfo` |
| `8015eddc` | `DcfGetDcfFlags` | 8 |  | — | `DcfFilterMatch`, `DcfScanDir`, `DcfMount`, `DcfAdd`, `DcfRemoveEx` +1 |
| `8015ede4` | `DcfListFindForDirInsert` | 192 |  | `ListGetTail`, `ListGetPrev`, `strncasecmp` | `DcfAdd` |
| `8015eea4` | `DcfListFind` | 204 |  | `ListGetTail`, `ListGetPrev` | `DcfScanDir`, `DcfRenameDir`, `DcfAdd` |

## Os/Dcf/DcfList.c

1 funzioni, da `8015ef70` a `8015ef70`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8015ef70` | `DcfListDelete` | 148 |  | `ListGetHead`, `ListGetNext`, `ListRemove`, `PoolFreeEx`, `ListReset` | `DcfScanDir`, `DcfDismount` |

## Os/Dcf/Create.c

3 funzioni, da `8015f004` a `8015f1e8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8015f004` | `DcfCreate` | 372 |  | `PoolCallocEx`, `strcpy`, `ListReset`, `strlen`, `PoolAllocEx` +1 | `ApsDcfCreate` |
| `8015f178` | `DcfDestroy` | 112 |  | `DcfDismount`, `PoolFreeEx` | `ApsDcfDestroy`, `AppMediaDcfDismount` |
| `8015f1e8` | `DcfInit` | 284 | Dati: `hGlobalPool`, `hDcfDirsPool`, `hDcfFilesPool` +1 | `PoolCreateEx`, `PoolDestroy` | `AppInitDcf` |

## Tra Os/Dcf/Create.c e Os/Dcf/Add.c

1 funzioni, da `8015f304` a `8015f304`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8015f304` | `DcfHiddenObjectStatus` | 372 |  | `DcfGetObjFlags` | `DcfAdd`, `DcfRemoveEx` |

## Os/Dcf/Add.c

2 funzioni, da `8015f478` a `8015f6e0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8015f478` | `DcfAdd` | 616 | Testi: `Add new FILE`, `Add new DIR`. Dati: `hDcfFilesPool`, `hDcfDirsPool`, `bDcfAllowDirDuplication` | `PoolCallocEx`, `DcfDebugPrint`, `strncpy`, `DcfGetExtensionCode`, `DcfListFind` +6 | `DcfMount`, `AppDcfCreateNewDir`, `AppDcfCreateFile`, `ApsDcfAdd` |
| `8015f6e0` | `DcfRemoveEx` | 508 | Testi: `Mark file DCF_FILE_INVALID`. Dati: `hDcfFilesPool`, `hDcfDirsPool` | `DcfGetDcfFlags`, `DcfHiddenObjectStatus`, `ListRemove`, `PoolFreeEx`, `DcfDebugPrint` +1 | `DcfRemove`, `DcfRemoveInvalid` |

## Tra Os/Dcf/Add.c e Zcam/Services/Button/Adc.c

4 funzioni, da `8015f8dc` a `8015f9dc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8015f8dc` | `DcfRemove` | 28 | Breve; unica chiamata a `DcfRemoveEx` | `DcfRemoveEx` | `DcfRemoveDirectory`, `AppDcfCreateNewDir`, `AppDcfCreateFile`, `ApsDcfRemove`, `PtpDbPhysicallyDeleteObject` |
| `8015f8f8` | `DcfRemoveInvalid` | 28 | Breve; unica chiamata a `DcfRemoveEx` | `DcfRemoveEx` | `DcfRemoveExcluded`, `DcfRemoveDuplicate`, `ApsRemoveDuplicated` |
| `8015f92c` | `AppConfigSubWindowsAF` | 176 |  | `AfStatSetRequestedDimensions`, `AfSetMode`, `AfStatSetNoise`, `AfStatSetThresholds` | `I43_ConfigSubWindowsAF`, `OnConfigSubWindowsAf` |
| `8015f9dc` | `AppAfSubWindowsSetDimensions` | 44 | Breve; unica chiamata a `AfStatSetRequestedDimensions` | `AfStatSetRequestedDimensions` | `I43_SetSubWindowsAFRectangle` |
