# Aggiornamento del firmware

[Inizio](../README.md)

Lettura del file `.elf` dalla scheda, scrittura della memoria flash, copia e ripristino dei dati di taratura.

**70 funzioni**, 57 KB di codice.

## Funzioni studiate a mano

| Funzione | Cosa fa | Pagina |
|---|---|---|
| `FirmwareUpgradeStandard` | Riconosce il file di aggiornamento dal nome | [funzioni-01](funzioni-01.md) |
| `RestoreADJData` | **Ripristina la taratura dalla scheda** | [funzioni-01](funzioni-01.md) |
| `DefectBin_Get` | Copia sulla scheda la taratura della macchina | [funzioni-01](funzioni-01.md) |

## Funzioni più richiamate

`BlockIsBad` (5), `BurnGetSectionsMap` (5), `BlockIsBad` (5), `BlockIsBad` (5), `DefectBin_Get` (4), `BlockMarkBad` (3), `BlockBurn` (3), `BlockMarkBad` (3), `BlockBurn` (3), `BlockMarkBad` (3), `BlockBurn` (3), `SystemInfoDisplay` (3)

## Funzioni più grandi

`BurnNand` (6.192 byte), `BurnOneNand` (6.084 byte), `BurnLbaNand` (5.924 byte), `fwup_show_diaglogue` (2.912 byte), `BurnGetSectionsMap` (2.528 byte), `SystemInfoDisplay` (2.336 byte), `BurnGetDualMBRSectionsMap` (2.032 byte), `FirmwareUpgradeStandard` (2.000 byte), `BurnSdMmc` (1.660 byte), `RestoreADJData` (1.348 byte), `OneNandUserAreaBackup` (1.268 byte), `LbaNandUserAreaBackup` (1.220 byte)

## Contenuto

| Gruppo | Origine | Funzioni | Indirizzi | Pagina |
|---|---|--:|---|---|
| Zburn/Download/Card/Card.c | file certo | 4 | `802e24e4`–`802e2b18` | [funzioni-01](funzioni-01.md) |
| Tra Zburn/Download/Card/Card.c e Zburn/Burn/Ide/Ide.c | dedotto | 1 | `802e2d60`–`802e2d60` | [funzioni-01](funzioni-01.md) |
| Zburn/Burn/Ide/Ide.c | file certo | 1 | `802e2d68`–`802e2d68` | [funzioni-01](funzioni-01.md) |
| Zburn/Burn/LbaNand/LbaNand.c | file certo | 14 | `802e308c`–`802e5af8` | [funzioni-01](funzioni-01.md) |
| Tra Zburn/Burn/LbaNand/LbaNand.c e Zburn/Burn/Burn.c | dedotto | 6 | `802e5d0c`–`802e6fe4` | [funzioni-01](funzioni-01.md) |
| Zburn/Burn/Burn.c | file certo | 2 | `802e70a4`–`802e72fc` | [funzioni-01](funzioni-01.md) |
| Tra Zburn/Burn/Burn.c e Zburn/Burn/OneNand/OneNand.c | dedotto | 2 | `802e7500`–`802e7538` | [funzioni-01](funzioni-01.md) |
| Zburn/Burn/OneNand/OneNand.c | file certo | 10 | `802e7688`–`802e9e24` | [funzioni-01](funzioni-01.md) |
| Tra Zburn/Burn/OneNand/OneNand.c e Zburn/Burn/Nand/Nand.c | dedotto | 4 | `802ea038`–`802ea8dc` | [funzioni-01](funzioni-01.md) |
| Zburn/Burn/Nand/Nand.c | file certo | 11 | `802eaa2c`–`802ed2dc` | [funzioni-01](funzioni-01.md) |
| Tra Zburn/Burn/Nand/Nand.c e Zburn/Burn/Nor/Nor.c | dedotto | 3 | `802ed4f0`–`802ed654` | [funzioni-01](funzioni-01.md) |
| Zburn/Burn/Nor/Nor.c | file certo | 1 | `802ed6e0`–`802ed6e0` | [funzioni-01](funzioni-01.md) |
| Hce/System/Columbus/Common/Upgrade.c | file certo | 4 | `803687d8`–`80369cb0` | [funzioni-01](funzioni-01.md) |
| Tra Hce/System/Columbus/Common/Upgrade.c e Hce/ExModule/Face/FR/RedEyeReduction.c | dedotto | 2 | `80369e8c`–`80369f10` | [funzioni-01](funzioni-01.md) |
| Aggiornamento e dati di taratura | dedotto | 5 | `8036a3a4`–`8036b01c` | [funzioni-01](funzioni-01.md) |
