# Firmware update: functions, part 1 of 1

[Home](../README.md) · [Firmware update](README.md)

## Zburn/Download/Card/Card.c

4 functions, `802e24e4` to `802e2b18`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802e24e4` | `SetFilePath` | 180 | Data: `szUfcFilePath` | `strlen`, `PoolAllocEx`, `strcpy`, `PoolFreeEx` | `SetUfcFilePath` |
| `802e2598` | `CloseAndFree` | 192 | Data: `pfxFile` | `_fx_file_close`, `_fx_media_close`, `PoolFreeEx` | `DownloadCard` |
| `802e2658` | `DownloadCard` | 1216 | Texts: `Downloading from MS (SFCU).`, `Downloading from MSPRO (SFCU).`, `Downloading from SD.` +10. Data: `szUfcFilePath`, `pfxFile`, `sCardFunc` +2 | `memset`, `Printf_B`, `PoolCallocEx`, `PoolAllocEx`, `_fx_media_open` +16 | `BurnUfcMain` |
| `802e2b18` | `Read` | 584 | Texts: `Failed to read after 2 retries`, `Failed comparing at %d: 0x%X 0x%X`, `Failed on first seek back` +4. Data: `pfxFile` | `PoolAllocEx`, `CPU_InvalidateDCacheRegion`, `_fx_file_read`, `_fx_file_relative_seek`, `PoolFreeEx` +1 | in a table: `sCardFunc` |

## Between Zburn/Download/Card/Card.c and Zburn/Burn/Ide/Ide.c

1 function, `802e2d60` to `802e2d60`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802e2d60` | `HostAck` | 8 | Always returns 1 | — | in a table: `sCardFunc` |

## Zburn/Burn/Ide/Ide.c

1 function, `802e2d68` to `802e2d68`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802e2d68` | `BurnIde` | 804 | Texts: `Burn IDE`, `Failed to receive data`, `Compare failed at byte %d` +1 | `Printf_B`, `BurnGetSectionsMap`, `PoolFreeEx`, `FcuCfOperation`, `PoolAllocEx` | via pointer: `BurnGetHandle` |

## Zburn/Burn/LbaNand/LbaNand.c

14 functions, `802e308c` to `802e5af8`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802e308c` | `BlockGetRedundant` | 244 |  | `PoolAllocEx`, `FcuLbaNandOperation`, `PoolFreeEx` | `BlockIsBad`, `BlockIsProtected` |
| `802e3180` | `BlockIsBad` | 132 | Texts: `BlockIsBad: Unit %d status is bad` | `BlockGetRedundant`, `Printf_B` | `LbaNandGetBootHeader`, `LbaNandUserAreaBackup`, `LbaNandUserAreaRestore`, `BurnLbaNand`, `LbaNandReadSectors` |
| `802e3204` | `BlockAddrToRedundant` | 140 |  | `memset` | `BurnLbaNand` |
| `802e3290` | `LbaNandGetBootHeader` | 340 | Texts: `on burn: unit %d is bad`, `LbaNandGetBootHeader Found Psect %d`, `LbaNandGetBootHeader Fail %d` | `PoolAllocEx`, `BlockIsBad`, `FcuLbaNandOperation`, `Printf_B` | `BurnLbaNand` |
| `802e33e4` | `LbaBlockUserArea` | 120 | Texts: `User Area Block: %d` | `Printf_B` | `BlockIsProtected`, `BurnLbaNand` |
| `802e345c` | `BlockIsProtected` | 640 | Texts: `ERROR`, `The block %d is protected`, `The block %d is User Area Protected` | `LbaBlockUserArea`, `BlockGetRedundant`, `Printf_B` | `BurnLbaNand` |
| `802e36dc` | `BlockMarkBad` | 396 | Texts: `On BlockMarkBad` | `PoolAllocEx`, `memset`, `Printf_B`, `FcuLbaNandOperation`, `FcuLbaNandFlush` +1 | `LbaNandUserAreaBackup`, `LbaNandUserAreaRestore`, `BurnLbaNand` |
| `802e3868` | `BlockBurn` | 420 | Texts: `Block %d: Compare failed at byte %d` | `FcuLbaNandOperation`, `FcuLbaNandFlush`, `FcuLbaNandRwTerminate`, `Printf_B` | `LbaNandUserAreaBackup`, `LbaNandUserAreaRestore`, `BurnLbaNand` |
| `802e3a0c` | `LbaNandUserAreaBackup` | 1220 | Texts: `Backup failed` | `BlockIsBad`, `FcuLbaNandOperation`, `PoolAllocEx`, `Printf_B`, `BlockBurn` +4 | `BurnLbaNand` |
| `802e3ed0` | `LbaNandUserAreaRestore` | 720 | Texts: `restore failed`. Data: `crc_table` | `PoolAllocEx`, `BlockIsBad`, `FcuLbaNandOperation`, `FcuLbaNandRwTerminate`, `Printf_B` +2 | `BurnLbaNand` |
| `802e41a0` | `LbaNandInit` | 184 | Texts: `Unable to parse ID2!`, `Unable to switch to LBA Partition!` | `FcuLbaNandOperation`, `Printf_B`, `FcuLbaNandParseId2`, `FcuLbaNandSwitchToLbaMode` | `BurnLbaNand`, `LbaNandReadSectors` |
| `802e4258` | `BurnLbaNand` | 5924 | Texts: `Sectors per block %d`, `Initializing the LBA NAND DRIVER`, `LBA NAND Size in sectors = %d` +30. Data: `uiCurrZone.0`, `uiBlock.1` | `Printf_B`, `LbaNandInit`, `BurnGetSectionsMap`, `PoolFreeEx`, `LbaNandGetBootHeader` +18 | via pointer: `BurnGetHandle` |
| `802e597c` | `LbaNandReadSectors` | 380 |  | `LbaNandInit`, `BlockIsBad`, `FcuLbaNandOperation` | `LbaNandReadElfCode` |
| `802e5af8` | `LbaNandReadElfCode` | 532 | Texts: `Addr 0x%X Size %d`, `Elf code read error` | `PoolAllocEx`, `LbaNandReadSectors`, `Printf_B`, `PoolFreeEx` | — |

## Between Zburn/Burn/LbaNand/LbaNand.c and Zburn/Burn/Burn.c

6 functions, `802e5d0c` to `802e6fe4`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802e5d0c` | `BurnUfcMain` | 32 | Short; only call is to `DownloadCard` | `DownloadCard` | `AppUpgradeFlashFromCard` |
| `802e5d2c` | `SetUfcFilePath` | 8 | Short; only call is to `SetFilePath` | `SetFilePath` | `AppSetParamArray`, `AppSetUpgradeFlashFromCardPath` |
| `802e5d34` | `BurnSetUniqueId` | 224 |  | `RtcTimer`, `OsThreadSleepMS`, `_tx_counter_get`, `RtcGetTime`, `srand` +1 | — |
| `802e5e14` | `BurnGetSectionsMap` | 2528 | Texts: `On BurnSectionsInit`, `Total sectors           %d`, `ulResourceAFileSize     %d` +23. Data: `psBurn` | `Printf_B`, `RtcTimer`, `OsThreadSleepMS`, `_tx_counter_get`, `RtcGetTime` +2 | `BurnIde`, `BurnLbaNand`, `BurnOneNand`, `BurnNand`, `BurnNor` |
| `802e67f4` | `BurnGetDualMBRSectionsMap` | 2032 | Texts: `On BurnSectionsInit`, `Total sectors           %d`, `ulResourceAFileSize     %d` +22. Data: `psBurn` | `Printf_B`, `RtcTimer`, `OsThreadSleepMS`, `_tx_counter_get`, `RtcGetTime` +2 | `BurnSdMmc` |
| `802e6fe4` | `BurnUpdateResourcesMBR` | 192 |  | — | `BurnSdMmc` |

## Zburn/Burn/Burn.c

2 functions, `802e70a4` to `802e72fc`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802e70a4` | `BurnGetHandle` | 600 | Texts: `Burn to NAND.`, `Burn to NOR.`, `Burn to NAND (NSR).` +4. Data: `psBurn`, `BurnIde` | `FcuMediaInfoSetVirBlocksPerZone`, `PoolCallocEx`, `Printf_B` | `DownloadCard` |
| `802e72fc` | `Burn` | 516 | Texts: `Open media fail` | `PoolCallocEx`, `_fx_media_open`, `Printf_B`, `PoolFreeEx`, `_fx_media_information_get` +2 | `DownloadCard` |

## Between Zburn/Burn/Burn.c and Zburn/Burn/OneNand/OneNand.c

2 functions, `802e7500` to `802e7538`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802e7500` | `BlockGetRedundant` | 56 |  | `FcuOneNandOperation` | `BlockIsBad`, `BlockIsProtected` |
| `802e7538` | `BlockIsBad` | 336 | Texts: `BlockIsBad: Unit %d status is bad (get redundant…`, `BlockIsBad: Unit %d status is bad (redundant sig…` | `BlockGetRedundant`, `Printf_B` | `OneNandGetBootHeader`, `OneNandUserAreaBackup`, `OneNandUserAreaRestore`, `BurnOneNand`, `OneNandReadSectors` |

## Zburn/Burn/OneNand/OneNand.c

10 functions, `802e7688` to `802e9e24`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802e7688` | `OneNandGetBootHeader` | 300 | Texts: `on burn: unit %d is bad`, `OneNandGetBootHeader Found Psect %d`, `OneNandGetBootHeader Fail %d` | `PoolAllocEx`, `BlockIsBad`, `FcuOneNandOperation`, `Printf_B` | `BurnOneNand` |
| `802e77b4` | `OneNandBlockUserArea` | 120 | Texts: `User Area Block: %d` | `Printf_B` | `BlockIsProtected`, `BurnOneNand` |
| `802e782c` | `BlockIsProtected` | 480 | Texts: `The block %d is protected`, `The block %d is User Area Protected` | `OneNandBlockUserArea`, `BlockGetRedundant`, `Printf_B` | `BurnOneNand` |
| `802e7a0c` | `BlockMarkBad` | 240 | Texts: `On BlockMarkBad` | `Printf_B`, `FcuOneNandOperation` | `OneNandUserAreaBackup`, `OneNandUserAreaRestore`, `BurnOneNand` |
| `802e7afc` | `BlockBurn` | 344 | Texts: `Compare failed at byte %d` | `FcuOneNandOperation`, `Printf_B` | `OneNandUserAreaBackup`, `OneNandUserAreaRestore`, `BurnOneNand` |
| `802e7c54` | `OneNandUserAreaBackup` | 1268 | Texts: `Backup failed`, `on backup: unit %d is bad` | `BlockIsBad`, `FcuOneNandOperation`, `OsThreadSleepMS`, `PoolAllocEx`, `Printf_B` +4 | `BurnOneNand` |
| `802e8148` | `OneNandUserAreaRestore` | 840 | Texts: `restore failed`, `on backup: unit %d is bad` | `OsThreadSleepMS`, `PoolAllocEx`, `BlockIsBad`, `FcuOneNandOperation`, `Printf_B` +3 | `BurnOneNand` |
| `802e8490` | `BurnOneNand` | 6084 | Texts: `Sectors per block %d`, `Total physical blocks:  %d`, `Skip block` +26. Data: `latin1_encoding`, `uiCurrZone.0`, `uiBlock.1` | `Printf_B`, `BurnGetSectionsMap`, `PoolFreeEx`, `PoolAllocEx`, `memset` +10 | via pointer: `BurnGetHandle` |
| `802e9c54` | `OneNandReadSectors` | 464 |  | `FcuOneNandOperation`, `TlOneNandParseId`, `BlockIsBad`, `Printf_B` | `OneNandReadElfCode` |
| `802e9e24` | `OneNandReadElfCode` | 532 | Texts: `Addr 0x%X Size %d`, `Elf code read error` | `PoolAllocEx`, `OneNandReadSectors`, `Printf_B`, `PoolFreeEx` | — |

## Between Zburn/Burn/OneNand/OneNand.c and Zburn/Burn/Nand/Nand.c

4 functions, `802ea038` to `802ea8dc`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802ea038` | `BurnSdMmc` | 1660 | Texts: `Burn SD/MMC`, `Failed to receive data`, `Erasing Fs/Res %d %d` +3. Data: `latin1_encoding` | `Printf_B`, `PoolAllocEx`, `BurnGetDualMBRSectionsMap`, `FcuSdOperation`, `PoolFreeEx` +3 | via pointer: `BurnGetHandle` |
| `802ea6b4` | `DoReboot` | 496 | Texts: `HW Reboot`, `SW Reboot`, `DoReboot - Resident Size: %d bytes` +10 | `Printf_B`, `RtcUse`, `RtcGetTime`, `RtcSetTimeOut`, `RtcSetWakeUp` +3 | `DownloadCard` |
| `802ea8a4` | `BlockGetRedundant` | 56 |  | `FcuNandOperation` | `BlockIsBad`, `BlockIsProtected` |
| `802ea8dc` | `BlockIsBad` | 336 | Texts: `BlockIsBad: Unit %d status is bad (%d)` | `BlockGetRedundant`, `Printf_B` | `NandGetBootHeader`, `NandUserAreaBackup`, `NandUserAreaRestore`, `BurnNand`, `NandReadSectors` |

## Zburn/Burn/Nand/Nand.c

11 functions, `802eaa2c` to `802ed2dc`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802eaa2c` | `NandGetBootHeader` | 300 | Texts: `on burn: unit %d is bad`, `NandGetBootHeader Found Psect %d`, `NandGetBootHeader Fail %d` | `PoolAllocEx`, `BlockIsBad`, `FcuNandOperation`, `Printf_B` | `BurnNand` |
| `802eab58` | `BlockUserArea` | 120 | Texts: `User Area Block: %d` | `Printf_B` | `BlockIsProtected`, `BurnNand` |
| `802eabd0` | `BlockIsProtected` | 616 | Texts: `ERROR`, `The block %d is protected`, `The block %d is User Area Protected` | `BlockUserArea`, `BlockGetRedundant`, `Printf_B`, `FcuMediaInfoGetVirBlocksPerZone` | `BurnNand` |
| `802eae38` | `BlockMarkBad` | 256 | Texts: `On BlockMarkBad` | `Printf_B`, `FcuNandOperation` | `NandUserAreaBackup`, `NandUserAreaRestore`, `BurnNand` |
| `802eaf38` | `BlockBurn` | 344 | Texts: `Compare failed at byte %d` | `FcuNandOperation`, `Printf_B` | `NandUserAreaBackup`, `NandUserAreaRestore`, `BurnNand` |
| `802eb090` | `NandUserAreaVerifyHeader` | 224 |  | `FcuMediaInfoGetTotalPhyBlocks` | `BurnNand` |
| `802eb170` | `NandUserAreaBackup` | 1156 | Texts: `Backup failed`, `on backup: unit %d is bad` | `FcuMediaInfoGetTotalPhyBlocks`, `BlockIsBad`, `FcuNandOperation`, `PoolAllocEx`, `Printf_B` +3 | `BurnNand` |
| `802eb5f4` | `NandUserAreaRestore` | 736 | Texts: `restore failed`, `on backup: unit %d is bad` | `PoolAllocEx`, `FcuMediaInfoGetTotalPhyBlocks`, `BlockIsBad`, `FcuNandOperation`, `Printf_B` +2 | `BurnNand` |
| `802eb8d4` | `BurnNand` | 6192 | Texts: `Sectors per block %d`, `Virutal blocks per zone %d`, `User area backup of %d blocks` +25. Data: `uiCurrZone.0`, `uiBlock.1` | `FcuMediaInfoGetVirBlocksPerZone`, `Printf_B`, `NandUserAreaVerifyHeader`, `BurnGetSectionsMap`, `PoolFreeEx` +13 | via pointer: `BurnGetHandle` |
| `802ed104` | `NandReadSectors` | 472 |  | `FcuNandOperation`, `TlNandParseId`, `BlockIsBad`, `Printf_B` | `NandReadElfCode` |
| `802ed2dc` | `NandReadElfCode` | 532 | Texts: `Addr 0x%X Size %d`, `Elf code read error` | `PoolAllocEx`, `NandReadSectors`, `Printf_B`, `PoolFreeEx` | `DirectNandReadElfCode` |

## Between Zburn/Burn/Nand/Nand.c and Zburn/Burn/Nor/Nor.c

3 functions, `802ed4f0` to `802ed654`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802ed4f0` | `LedBlink` | 196 | Data: `bLedBlink`, `uiLedGpioGroup`, `uiLedGpioPin` +1 | `GpioGroupSet`, `OsThreadSleepMS` | via pointer: `LedStart` |
| `802ed5b4` | `LedStart` | 160 | Texts: `Led blink`. Data: `uiLedGpioPin`, `bLedBlink`, `uiLedGpioGroup` | `GpioGroupSelect`, `GpioGroupConfig`, `OsThreadCreateEx` | `DownloadCard` |
| `802ed654` | `LedStop` | 140 | Texts: `Burning succeeded.`, `Burning failed.`. Data: `uiEndVal`, `bLedBlink` | `Printf_B`, `OsThreadSleepMS`, `PowerOff` | `DownloadCard` |

## Zburn/Burn/Nor/Nor.c

1 function, `802ed6e0` to `802ed6e0`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `802ed6e0` | `BurnNor` | 988 | Texts: `Burn nor`, `Failed to receive data`, `Erasing NOR memory...` +2 | `Printf_B`, `BurnGetSectionsMap`, `PoolFreeEx`, `FcuNorOperation`, `PoolAllocEx` +1 | via pointer: `BurnGetHandle` |

## Hce/System/Columbus/Common/Upgrade.c

4 functions, `803687d8` to `80369cb0`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `803687d8` | `fwup_load_version` | 88 | Texts: `%ld`. Data: `sSysSet` | `DirectPoolAllocEx`, `snprintf` | `fwup_show_diaglogue` |
| `80368830` | `fwup_show_diaglogue` | 2912 | Texts: `< FIRMWARE VERSION >`, `%s %s %s %s`, `COLUMBUS_IE_LIGHT` +31. Data: `ulFontDefault`, `sSysSet`, `gSerialFalshRegisters` | `memset`, `OSDTextOut`, `sprintf`, `snprintf`, `AppGetCoachVersion` +13 | `FirmwareUpgradeStandard` |
| `80369390` | `SystemInfoDisplay` | 2336 | Texts: `FW VER:%07ld-G(%04x.%04x.%04x)`, `FPGA Ver : %d.%d -`, `%s OIS_Ver :%d.%d` +22. Data: `sSysSet`, `gSerialFalshRegisters` | `FunctionLEDOff`, `PWTouchClearScreen`, `SetCoachMode`, `AppGetCoachVersion`, `sprintf` +8 | `FirmwareUpgrade`, `FirmwareUpgradeStandard`, `S_UpgradeFW` |
| `80369cb0` | `CopyDirectFsFile` | 476 | Texts: `C:\DEFECTIVEPIXEL0.BIN`, `I:\DEFECTIVEPIXEL0.BIN`, `C:\DEFECTIVEPIXEL1.BIN` +3 | `strcmp`, `GetDirectFileSize`, `DirectPoolAllocEx`, `DirectFsFileOpen`, `DirectFsFileRead` +4 | `LscLutBinFileSave`, `DefectBin_Get`, `DefectBin_Set` |

## Between Hce/System/Columbus/Common/Upgrade.c and Hce/ExModule/Face/FR/RedEyeReduction.c

2 functions, `80369e8c` to `80369f10`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80369e8c` | `LscLutBinFileSave` | 132 | Texts: `C:\LSCLUT0.BIN`, `I:\LSCLUT%d.BIN` | `ConfigGet`, `sprintf`, `ConfigSet`, `CopyDirectFsFile` | — |
| `80369f10` | `DefectBin_Get` | 1172 | Copies the camera's calibration to the card. Texts: `C:\DEFECTIVEPIXEL0.BIN`, `I:\DEFECTIVEPIXEL0.BIN`, `C:\DEFECTIVEPIXEL1.BIN` +8. Data: `ulFontDefault` | `CopyDirectFsFile`, `OSDTextCLUTColor`, `OSDTextOut`, `ui_osd_fw_upgrade_message`, `ConfigSet` +1 | `Cmd_Upgrade_FirmWare`, `FirmwareUpgrade`, `FirmwareUpgradeStandard`, `CheckAdjData` |

## Update and calibration data

5 functions, `8036a3a4` to `8036b01c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8036a3a4` | `FirmwareUpgrade` | 1016 | Texts: `Forced FW UP`, `i:\COLUMBUS_IELF.ELF`, `File Name ERR` +4. Data: `is_gui_resource_loaded.1`, `ulFontDefault`, `gSWInstance` | `HCE_OSDDefaultFontSizeSet`, `OSDTextCLUTColor`, `OSDTextOut`, `ui_osd_ani_resource_up`, `DirectPwmTimerConfig` +21 | `S_UpgradeFW`, `MountMedia` |
| `8036a79c` | `DefectBin_Set` | 680 | Texts: `I:\DEFECTIVEPIXEL0.BIN`, `C:\DEFECTIVEPIXEL0.BIN`, `I:\DEFECTIVEPIXEL1.BIN` +12. Data: `ulFontDefault` | `CopyDirectFsFile`, `OsThreadSleepMS`, `ConfigSet`, `OSDTextCLUTColor`, `OSDTextOut` | `Cmd_Upgrade_FirmWare`, `RestoreADJData` |
| `8036aa44` | `MountMemory` | 148 |  | `I43_MountStorageMedia`, `Card_Reset_HW`, `SetDriveType`, `OsThreadSleepMS` | `RestoreADJData`, `ExtractMainSort` |
| `8036aad8` | `RestoreADJData` | 1348 | **Restores the calibration from the card**. Texts: `I:\DEFECTIVEPIXVD0.BIN`, `I:\DEFECTIVEPIXVD2.BIN`, `ACCESS CARD ERROR` +5. Data: `ulFontDefault` | `FunctionLEDOn`, `PWTouchClearScreen`, `MountMemory`, `OSDTextOut`, `GetDirectFileSize` +10 | `FirmwareUpgradeStandard`, `S_UpgradeFW`, `MountMedia` |
| `8036b01c` | `FirmwareUpgradeStandard` | 2000 | Recognizes the update file by its name. Texts: `.elf`, `dsp`, `ois` +9. Data: `gSWInstance`, `ulFontDefault` | `FwUp_SetFwType`, `memset`, `DirectFsDirectoryChange`, `DirectFsDirectoryEntryGetEx2`, `strstr` +47 | `MountMedia` |
