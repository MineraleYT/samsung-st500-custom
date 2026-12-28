# Aggiornamento del firmware: funzioni, parte 1 di 1

[Inizio](../README.md) · [Aggiornamento del firmware](README.md)

## Zburn/Download/Card/Card.c

4 funzioni, da `802e24e4` a `802e2b18`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802e24e4` | `SetFilePath` | 180 | Dati: `szUfcFilePath` | `strlen`, `PoolAllocEx`, `strcpy`, `PoolFreeEx` | `SetUfcFilePath` |
| `802e2598` | `CloseAndFree` | 192 | Dati: `pfxFile` | `_fx_file_close`, `_fx_media_close`, `PoolFreeEx` | `DownloadCard` |
| `802e2658` | `DownloadCard` | 1216 | Testi: `Downloading from MS (SFCU).`, `Downloading from MSPRO (SFCU).`, `Downloading from SD.` +10. Dati: `szUfcFilePath`, `pfxFile`, `sCardFunc` +2 | `memset`, `Printf_B`, `PoolCallocEx`, `PoolAllocEx`, `_fx_media_open` +16 | `BurnUfcMain` |
| `802e2b18` | `Read` | 584 | Testi: `Failed to read after 2 retries`, `Failed comparing at %d: 0x%X 0x%X`, `Failed on first seek back` +4. Dati: `pfxFile` | `PoolAllocEx`, `CPU_InvalidateDCacheRegion`, `_fx_file_read`, `_fx_file_relative_seek`, `PoolFreeEx` +1 | in tabella: `sCardFunc` |

## Tra Zburn/Download/Card/Card.c e Zburn/Burn/Ide/Ide.c

1 funzioni, da `802e2d60` a `802e2d60`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802e2d60` | `HostAck` | 8 | Restituisce sempre 1 | — | in tabella: `sCardFunc` |

## Zburn/Burn/Ide/Ide.c

1 funzioni, da `802e2d68` a `802e2d68`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802e2d68` | `BurnIde` | 804 | Testi: `Burn IDE`, `Failed to receive data`, `Compare failed at byte %d` +1 | `Printf_B`, `BurnGetSectionsMap`, `PoolFreeEx`, `FcuCfOperation`, `PoolAllocEx` | via puntatore: `BurnGetHandle` |

## Zburn/Burn/LbaNand/LbaNand.c

14 funzioni, da `802e308c` a `802e5af8`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802e308c` | `BlockGetRedundant` | 244 |  | `PoolAllocEx`, `FcuLbaNandOperation`, `PoolFreeEx` | `BlockIsBad`, `BlockIsProtected` |
| `802e3180` | `BlockIsBad` | 132 | Testi: `BlockIsBad: Unit %d status is bad` | `BlockGetRedundant`, `Printf_B` | `LbaNandGetBootHeader`, `LbaNandUserAreaBackup`, `LbaNandUserAreaRestore`, `BurnLbaNand`, `LbaNandReadSectors` |
| `802e3204` | `BlockAddrToRedundant` | 140 |  | `memset` | `BurnLbaNand` |
| `802e3290` | `LbaNandGetBootHeader` | 340 | Testi: `on burn: unit %d is bad`, `LbaNandGetBootHeader Found Psect %d`, `LbaNandGetBootHeader Fail %d` | `PoolAllocEx`, `BlockIsBad`, `FcuLbaNandOperation`, `Printf_B` | `BurnLbaNand` |
| `802e33e4` | `LbaBlockUserArea` | 120 | Testi: `User Area Block: %d` | `Printf_B` | `BlockIsProtected`, `BurnLbaNand` |
| `802e345c` | `BlockIsProtected` | 640 | Testi: `ERROR`, `The block %d is protected`, `The block %d is User Area Protected` | `LbaBlockUserArea`, `BlockGetRedundant`, `Printf_B` | `BurnLbaNand` |
| `802e36dc` | `BlockMarkBad` | 396 | Testi: `On BlockMarkBad` | `PoolAllocEx`, `memset`, `Printf_B`, `FcuLbaNandOperation`, `FcuLbaNandFlush` +1 | `LbaNandUserAreaBackup`, `LbaNandUserAreaRestore`, `BurnLbaNand` |
| `802e3868` | `BlockBurn` | 420 | Testi: `Block %d: Compare failed at byte %d` | `FcuLbaNandOperation`, `FcuLbaNandFlush`, `FcuLbaNandRwTerminate`, `Printf_B` | `LbaNandUserAreaBackup`, `LbaNandUserAreaRestore`, `BurnLbaNand` |
| `802e3a0c` | `LbaNandUserAreaBackup` | 1220 | Testi: `Backup failed` | `BlockIsBad`, `FcuLbaNandOperation`, `PoolAllocEx`, `Printf_B`, `BlockBurn` +4 | `BurnLbaNand` |
| `802e3ed0` | `LbaNandUserAreaRestore` | 720 | Testi: `restore failed`. Dati: `crc_table` | `PoolAllocEx`, `BlockIsBad`, `FcuLbaNandOperation`, `FcuLbaNandRwTerminate`, `Printf_B` +2 | `BurnLbaNand` |
| `802e41a0` | `LbaNandInit` | 184 | Testi: `Unable to parse ID2!`, `Unable to switch to LBA Partition!` | `FcuLbaNandOperation`, `Printf_B`, `FcuLbaNandParseId2`, `FcuLbaNandSwitchToLbaMode` | `BurnLbaNand`, `LbaNandReadSectors` |
| `802e4258` | `BurnLbaNand` | 5924 | Testi: `Sectors per block %d`, `Initializing the LBA NAND DRIVER`, `LBA NAND Size in sectors = %d` +30. Dati: `uiCurrZone.0`, `uiBlock.1` | `Printf_B`, `LbaNandInit`, `BurnGetSectionsMap`, `PoolFreeEx`, `LbaNandGetBootHeader` +18 | via puntatore: `BurnGetHandle` |
| `802e597c` | `LbaNandReadSectors` | 380 |  | `LbaNandInit`, `BlockIsBad`, `FcuLbaNandOperation` | `LbaNandReadElfCode` |
| `802e5af8` | `LbaNandReadElfCode` | 532 | Testi: `Addr 0x%X Size %d`, `Elf code read error` | `PoolAllocEx`, `LbaNandReadSectors`, `Printf_B`, `PoolFreeEx` | — |

## Tra Zburn/Burn/LbaNand/LbaNand.c e Zburn/Burn/Burn.c

6 funzioni, da `802e5d0c` a `802e6fe4`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802e5d0c` | `BurnUfcMain` | 32 | Breve; unica chiamata a `DownloadCard` | `DownloadCard` | `AppUpgradeFlashFromCard` |
| `802e5d2c` | `SetUfcFilePath` | 8 | Breve; unica chiamata a `SetFilePath` | `SetFilePath` | `AppSetParamArray`, `AppSetUpgradeFlashFromCardPath` |
| `802e5d34` | `BurnSetUniqueId` | 224 |  | `RtcTimer`, `OsThreadSleepMS`, `_tx_counter_get`, `RtcGetTime`, `srand` +1 | — |
| `802e5e14` | `BurnGetSectionsMap` | 2528 | Testi: `On BurnSectionsInit`, `Total sectors           %d`, `ulResourceAFileSize     %d` +23. Dati: `psBurn` | `Printf_B`, `RtcTimer`, `OsThreadSleepMS`, `_tx_counter_get`, `RtcGetTime` +2 | `BurnIde`, `BurnLbaNand`, `BurnOneNand`, `BurnNand`, `BurnNor` |
| `802e67f4` | `BurnGetDualMBRSectionsMap` | 2032 | Testi: `On BurnSectionsInit`, `Total sectors           %d`, `ulResourceAFileSize     %d` +22. Dati: `psBurn` | `Printf_B`, `RtcTimer`, `OsThreadSleepMS`, `_tx_counter_get`, `RtcGetTime` +2 | `BurnSdMmc` |
| `802e6fe4` | `BurnUpdateResourcesMBR` | 192 |  | — | `BurnSdMmc` |

## Zburn/Burn/Burn.c

2 funzioni, da `802e70a4` a `802e72fc`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802e70a4` | `BurnGetHandle` | 600 | Testi: `Burn to NAND.`, `Burn to NOR.`, `Burn to NAND (NSR).` +4. Dati: `psBurn`, `BurnIde` | `FcuMediaInfoSetVirBlocksPerZone`, `PoolCallocEx`, `Printf_B` | `DownloadCard` |
| `802e72fc` | `Burn` | 516 | Testi: `Open media fail` | `PoolCallocEx`, `_fx_media_open`, `Printf_B`, `PoolFreeEx`, `_fx_media_information_get` +2 | `DownloadCard` |

## Tra Zburn/Burn/Burn.c e Zburn/Burn/OneNand/OneNand.c

2 funzioni, da `802e7500` a `802e7538`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802e7500` | `BlockGetRedundant` | 56 |  | `FcuOneNandOperation` | `BlockIsBad`, `BlockIsProtected` |
| `802e7538` | `BlockIsBad` | 336 | Testi: `BlockIsBad: Unit %d status is bad (get redundant…`, `BlockIsBad: Unit %d status is bad (redundant sig…` | `BlockGetRedundant`, `Printf_B` | `OneNandGetBootHeader`, `OneNandUserAreaBackup`, `OneNandUserAreaRestore`, `BurnOneNand`, `OneNandReadSectors` |

## Zburn/Burn/OneNand/OneNand.c

10 funzioni, da `802e7688` a `802e9e24`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802e7688` | `OneNandGetBootHeader` | 300 | Testi: `on burn: unit %d is bad`, `OneNandGetBootHeader Found Psect %d`, `OneNandGetBootHeader Fail %d` | `PoolAllocEx`, `BlockIsBad`, `FcuOneNandOperation`, `Printf_B` | `BurnOneNand` |
| `802e77b4` | `OneNandBlockUserArea` | 120 | Testi: `User Area Block: %d` | `Printf_B` | `BlockIsProtected`, `BurnOneNand` |
| `802e782c` | `BlockIsProtected` | 480 | Testi: `The block %d is protected`, `The block %d is User Area Protected` | `OneNandBlockUserArea`, `BlockGetRedundant`, `Printf_B` | `BurnOneNand` |
| `802e7a0c` | `BlockMarkBad` | 240 | Testi: `On BlockMarkBad` | `Printf_B`, `FcuOneNandOperation` | `OneNandUserAreaBackup`, `OneNandUserAreaRestore`, `BurnOneNand` |
| `802e7afc` | `BlockBurn` | 344 | Testi: `Compare failed at byte %d` | `FcuOneNandOperation`, `Printf_B` | `OneNandUserAreaBackup`, `OneNandUserAreaRestore`, `BurnOneNand` |
| `802e7c54` | `OneNandUserAreaBackup` | 1268 | Testi: `Backup failed`, `on backup: unit %d is bad` | `BlockIsBad`, `FcuOneNandOperation`, `OsThreadSleepMS`, `PoolAllocEx`, `Printf_B` +4 | `BurnOneNand` |
| `802e8148` | `OneNandUserAreaRestore` | 840 | Testi: `restore failed`, `on backup: unit %d is bad` | `OsThreadSleepMS`, `PoolAllocEx`, `BlockIsBad`, `FcuOneNandOperation`, `Printf_B` +3 | `BurnOneNand` |
| `802e8490` | `BurnOneNand` | 6084 | Testi: `Sectors per block %d`, `Total physical blocks:  %d`, `Skip block` +26. Dati: `latin1_encoding`, `uiCurrZone.0`, `uiBlock.1` | `Printf_B`, `BurnGetSectionsMap`, `PoolFreeEx`, `PoolAllocEx`, `memset` +10 | via puntatore: `BurnGetHandle` |
| `802e9c54` | `OneNandReadSectors` | 464 |  | `FcuOneNandOperation`, `TlOneNandParseId`, `BlockIsBad`, `Printf_B` | `OneNandReadElfCode` |
| `802e9e24` | `OneNandReadElfCode` | 532 | Testi: `Addr 0x%X Size %d`, `Elf code read error` | `PoolAllocEx`, `OneNandReadSectors`, `Printf_B`, `PoolFreeEx` | — |

## Tra Zburn/Burn/OneNand/OneNand.c e Zburn/Burn/Nand/Nand.c

4 funzioni, da `802ea038` a `802ea8dc`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802ea038` | `BurnSdMmc` | 1660 | Testi: `Burn SD/MMC`, `Failed to receive data`, `Erasing Fs/Res %d %d` +3. Dati: `latin1_encoding` | `Printf_B`, `PoolAllocEx`, `BurnGetDualMBRSectionsMap`, `FcuSdOperation`, `PoolFreeEx` +3 | via puntatore: `BurnGetHandle` |
| `802ea6b4` | `DoReboot` | 496 | Testi: `HW Reboot`, `SW Reboot`, `DoReboot - Resident Size: %d bytes` +10 | `Printf_B`, `RtcUse`, `RtcGetTime`, `RtcSetTimeOut`, `RtcSetWakeUp` +3 | `DownloadCard` |
| `802ea8a4` | `BlockGetRedundant` | 56 |  | `FcuNandOperation` | `BlockIsBad`, `BlockIsProtected` |
| `802ea8dc` | `BlockIsBad` | 336 | Testi: `BlockIsBad: Unit %d status is bad (%d)` | `BlockGetRedundant`, `Printf_B` | `NandGetBootHeader`, `NandUserAreaBackup`, `NandUserAreaRestore`, `BurnNand`, `NandReadSectors` |

## Zburn/Burn/Nand/Nand.c

11 funzioni, da `802eaa2c` a `802ed2dc`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802eaa2c` | `NandGetBootHeader` | 300 | Testi: `on burn: unit %d is bad`, `NandGetBootHeader Found Psect %d`, `NandGetBootHeader Fail %d` | `PoolAllocEx`, `BlockIsBad`, `FcuNandOperation`, `Printf_B` | `BurnNand` |
| `802eab58` | `BlockUserArea` | 120 | Testi: `User Area Block: %d` | `Printf_B` | `BlockIsProtected`, `BurnNand` |
| `802eabd0` | `BlockIsProtected` | 616 | Testi: `ERROR`, `The block %d is protected`, `The block %d is User Area Protected` | `BlockUserArea`, `BlockGetRedundant`, `Printf_B`, `FcuMediaInfoGetVirBlocksPerZone` | `BurnNand` |
| `802eae38` | `BlockMarkBad` | 256 | Testi: `On BlockMarkBad` | `Printf_B`, `FcuNandOperation` | `NandUserAreaBackup`, `NandUserAreaRestore`, `BurnNand` |
| `802eaf38` | `BlockBurn` | 344 | Testi: `Compare failed at byte %d` | `FcuNandOperation`, `Printf_B` | `NandUserAreaBackup`, `NandUserAreaRestore`, `BurnNand` |
| `802eb090` | `NandUserAreaVerifyHeader` | 224 |  | `FcuMediaInfoGetTotalPhyBlocks` | `BurnNand` |
| `802eb170` | `NandUserAreaBackup` | 1156 | Testi: `Backup failed`, `on backup: unit %d is bad` | `FcuMediaInfoGetTotalPhyBlocks`, `BlockIsBad`, `FcuNandOperation`, `PoolAllocEx`, `Printf_B` +3 | `BurnNand` |
| `802eb5f4` | `NandUserAreaRestore` | 736 | Testi: `restore failed`, `on backup: unit %d is bad` | `PoolAllocEx`, `FcuMediaInfoGetTotalPhyBlocks`, `BlockIsBad`, `FcuNandOperation`, `Printf_B` +2 | `BurnNand` |
| `802eb8d4` | `BurnNand` | 6192 | Testi: `Sectors per block %d`, `Virutal blocks per zone %d`, `User area backup of %d blocks` +25. Dati: `uiCurrZone.0`, `uiBlock.1` | `FcuMediaInfoGetVirBlocksPerZone`, `Printf_B`, `NandUserAreaVerifyHeader`, `BurnGetSectionsMap`, `PoolFreeEx` +13 | via puntatore: `BurnGetHandle` |
| `802ed104` | `NandReadSectors` | 472 |  | `FcuNandOperation`, `TlNandParseId`, `BlockIsBad`, `Printf_B` | `NandReadElfCode` |
| `802ed2dc` | `NandReadElfCode` | 532 | Testi: `Addr 0x%X Size %d`, `Elf code read error` | `PoolAllocEx`, `NandReadSectors`, `Printf_B`, `PoolFreeEx` | `DirectNandReadElfCode` |

## Tra Zburn/Burn/Nand/Nand.c e Zburn/Burn/Nor/Nor.c

3 funzioni, da `802ed4f0` a `802ed654`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802ed4f0` | `LedBlink` | 196 | Dati: `bLedBlink`, `uiLedGpioGroup`, `uiLedGpioPin` +1 | `GpioGroupSet`, `OsThreadSleepMS` | via puntatore: `LedStart` |
| `802ed5b4` | `LedStart` | 160 | Testi: `Led blink`. Dati: `uiLedGpioPin`, `bLedBlink`, `uiLedGpioGroup` | `GpioGroupSelect`, `GpioGroupConfig`, `OsThreadCreateEx` | `DownloadCard` |
| `802ed654` | `LedStop` | 140 | Testi: `Burning succeeded.`, `Burning failed.`. Dati: `uiEndVal`, `bLedBlink` | `Printf_B`, `OsThreadSleepMS`, `PowerOff` | `DownloadCard` |

## Zburn/Burn/Nor/Nor.c

1 funzioni, da `802ed6e0` a `802ed6e0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `802ed6e0` | `BurnNor` | 988 | Testi: `Burn nor`, `Failed to receive data`, `Erasing NOR memory...` +2 | `Printf_B`, `BurnGetSectionsMap`, `PoolFreeEx`, `FcuNorOperation`, `PoolAllocEx` +1 | via puntatore: `BurnGetHandle` |

## Hce/System/Columbus/Common/Upgrade.c

4 funzioni, da `803687d8` a `80369cb0`. File sorgente certo.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `803687d8` | `fwup_load_version` | 88 | Testi: `%ld`. Dati: `sSysSet` | `DirectPoolAllocEx`, `snprintf` | `fwup_show_diaglogue` |
| `80368830` | `fwup_show_diaglogue` | 2912 | Testi: `< FIRMWARE VERSION >`, `%s %s %s %s`, `COLUMBUS_IE_LIGHT` +31. Dati: `ulFontDefault`, `sSysSet`, `gSerialFalshRegisters` | `memset`, `OSDTextOut`, `sprintf`, `snprintf`, `AppGetCoachVersion` +13 | `FirmwareUpgradeStandard` |
| `80369390` | `SystemInfoDisplay` | 2336 | Testi: `FW VER:%07ld-G(%04x.%04x.%04x)`, `FPGA Ver : %d.%d -`, `%s OIS_Ver :%d.%d` +22. Dati: `sSysSet`, `gSerialFalshRegisters` | `FunctionLEDOff`, `PWTouchClearScreen`, `SetCoachMode`, `AppGetCoachVersion`, `sprintf` +8 | `FirmwareUpgrade`, `FirmwareUpgradeStandard`, `S_UpgradeFW` |
| `80369cb0` | `CopyDirectFsFile` | 476 | Testi: `C:\DEFECTIVEPIXEL0.BIN`, `I:\DEFECTIVEPIXEL0.BIN`, `C:\DEFECTIVEPIXEL1.BIN` +3 | `strcmp`, `GetDirectFileSize`, `DirectPoolAllocEx`, `DirectFsFileOpen`, `DirectFsFileRead` +4 | `LscLutBinFileSave`, `DefectBin_Get`, `DefectBin_Set` |

## Tra Hce/System/Columbus/Common/Upgrade.c e Hce/ExModule/Face/FR/RedEyeReduction.c

2 funzioni, da `80369e8c` a `80369f10`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `80369e8c` | `LscLutBinFileSave` | 132 | Testi: `C:\LSCLUT0.BIN`, `I:\LSCLUT%d.BIN` | `ConfigGet`, `sprintf`, `ConfigSet`, `CopyDirectFsFile` | — |
| `80369f10` | `DefectBin_Get` | 1172 | Copia sulla scheda la taratura della macchina. Testi: `C:\DEFECTIVEPIXEL0.BIN`, `I:\DEFECTIVEPIXEL0.BIN`, `C:\DEFECTIVEPIXEL1.BIN` +8. Dati: `ulFontDefault` | `CopyDirectFsFile`, `OSDTextCLUTColor`, `OSDTextOut`, `ui_osd_fw_upgrade_message`, `ConfigSet` +1 | `Cmd_Upgrade_FirmWare`, `FirmwareUpgrade`, `FirmwareUpgradeStandard`, `CheckAdjData` |

## Aggiornamento e dati di taratura

5 funzioni, da `8036a3a4` a `8036b01c`. Raggruppamento dedotto.

| Indirizzo | Funzione | Byte | Cosa si vede nel codice | Chiama | Chiamata da |
|---|---|--:|---|---|---|
| `8036a3a4` | `FirmwareUpgrade` | 1016 | Testi: `Forced FW UP`, `i:\COLUMBUS_IELF.ELF`, `File Name ERR` +4. Dati: `is_gui_resource_loaded.1`, `ulFontDefault`, `gSWInstance` | `HCE_OSDDefaultFontSizeSet`, `OSDTextCLUTColor`, `OSDTextOut`, `ui_osd_ani_resource_up`, `DirectPwmTimerConfig` +21 | `S_UpgradeFW`, `MountMedia` |
| `8036a79c` | `DefectBin_Set` | 680 | Testi: `I:\DEFECTIVEPIXEL0.BIN`, `C:\DEFECTIVEPIXEL0.BIN`, `I:\DEFECTIVEPIXEL1.BIN` +12. Dati: `ulFontDefault` | `CopyDirectFsFile`, `OsThreadSleepMS`, `ConfigSet`, `OSDTextCLUTColor`, `OSDTextOut` | `Cmd_Upgrade_FirmWare`, `RestoreADJData` |
| `8036aa44` | `MountMemory` | 148 |  | `I43_MountStorageMedia`, `Card_Reset_HW`, `SetDriveType`, `OsThreadSleepMS` | `RestoreADJData`, `ExtractMainSort` |
| `8036aad8` | `RestoreADJData` | 1348 | **Ripristina la taratura dalla scheda**. Testi: `I:\DEFECTIVEPIXVD0.BIN`, `I:\DEFECTIVEPIXVD2.BIN`, `ACCESS CARD ERROR` +5. Dati: `ulFontDefault` | `FunctionLEDOn`, `PWTouchClearScreen`, `MountMemory`, `OSDTextOut`, `GetDirectFileSize` +10 | `FirmwareUpgradeStandard`, `S_UpgradeFW`, `MountMedia` |
| `8036b01c` | `FirmwareUpgradeStandard` | 2000 | Riconosce il file di aggiornamento dal nome. Testi: `.elf`, `dsp`, `ois` +9. Dati: `gSWInstance`, `ulFontDefault` | `FwUp_SetFwType`, `memset`, `DirectFsDirectoryChange`, `DirectFsDirectoryEntryGetEx2`, `strstr` +47 | `MountMedia` |
