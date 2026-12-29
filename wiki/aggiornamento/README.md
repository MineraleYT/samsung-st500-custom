# Firmware update

[Home](../README.md)

Reading the `.elf` file from the card, writing flash memory, and copying and restoring calibration data.

**70 functions**, 57 KB of code.

## Functions studied by hand

| Function | What it does | Page |
|---|---|---|
| `FirmwareUpgradeStandard` | Recognizes the update file by its name | [funzioni-01](funzioni-01.md) |
| `RestoreADJData` | **Restores the calibration from the card** | [funzioni-01](funzioni-01.md) |
| `DefectBin_Get` | Copies the camera's calibration to the card | [funzioni-01](funzioni-01.md) |

## Most called functions

`BlockIsBad` (5), `BurnGetSectionsMap` (5), `BlockIsBad` (5), `BlockIsBad` (5), `DefectBin_Get` (4), `BlockMarkBad` (3), `BlockBurn` (3), `BlockMarkBad` (3), `BlockBurn` (3), `BlockMarkBad` (3), `BlockBurn` (3), `SystemInfoDisplay` (3)

## Largest functions

`BurnNand` (6,192 bytes), `BurnOneNand` (6,084 bytes), `BurnLbaNand` (5,924 bytes), `fwup_show_diaglogue` (2,912 bytes), `BurnGetSectionsMap` (2,528 bytes), `SystemInfoDisplay` (2,336 bytes), `BurnGetDualMBRSectionsMap` (2,032 bytes), `FirmwareUpgradeStandard` (2,000 bytes), `BurnSdMmc` (1,660 bytes), `RestoreADJData` (1,348 bytes), `OneNandUserAreaBackup` (1,268 bytes), `LbaNandUserAreaBackup` (1,220 bytes)

## Contents

| Group | Origin | Functions | Addresses | Page |
|---|---|--:|---|---|
| Zburn/Download/Card/Card.c | certain | 4 | `802e24e4`–`802e2b18` | [funzioni-01](funzioni-01.md) |
| Between Zburn/Download/Card/Card.c and Zburn/Burn/Ide/Ide.c | deduced | 1 | `802e2d60`–`802e2d60` | [funzioni-01](funzioni-01.md) |
| Zburn/Burn/Ide/Ide.c | certain | 1 | `802e2d68`–`802e2d68` | [funzioni-01](funzioni-01.md) |
| Zburn/Burn/LbaNand/LbaNand.c | certain | 14 | `802e308c`–`802e5af8` | [funzioni-01](funzioni-01.md) |
| Between Zburn/Burn/LbaNand/LbaNand.c and Zburn/Burn/Burn.c | deduced | 6 | `802e5d0c`–`802e6fe4` | [funzioni-01](funzioni-01.md) |
| Zburn/Burn/Burn.c | certain | 2 | `802e70a4`–`802e72fc` | [funzioni-01](funzioni-01.md) |
| Between Zburn/Burn/Burn.c and Zburn/Burn/OneNand/OneNand.c | deduced | 2 | `802e7500`–`802e7538` | [funzioni-01](funzioni-01.md) |
| Zburn/Burn/OneNand/OneNand.c | certain | 10 | `802e7688`–`802e9e24` | [funzioni-01](funzioni-01.md) |
| Between Zburn/Burn/OneNand/OneNand.c and Zburn/Burn/Nand/Nand.c | deduced | 4 | `802ea038`–`802ea8dc` | [funzioni-01](funzioni-01.md) |
| Zburn/Burn/Nand/Nand.c | certain | 11 | `802eaa2c`–`802ed2dc` | [funzioni-01](funzioni-01.md) |
| Between Zburn/Burn/Nand/Nand.c and Zburn/Burn/Nor/Nor.c | deduced | 3 | `802ed4f0`–`802ed654` | [funzioni-01](funzioni-01.md) |
| Zburn/Burn/Nor/Nor.c | certain | 1 | `802ed6e0`–`802ed6e0` | [funzioni-01](funzioni-01.md) |
| Hce/System/Columbus/Common/Upgrade.c | certain | 4 | `803687d8`–`80369cb0` | [funzioni-01](funzioni-01.md) |
| Between Hce/System/Columbus/Common/Upgrade.c and Hce/ExModule/Face/FR/RedEyeReduction.c | deduced | 2 | `80369e8c`–`80369f10` | [funzioni-01](funzioni-01.md) |
| Update and calibration data | deduced | 5 | `8036a3a4`–`8036b01c` | [funzioni-01](funzioni-01.md) |
