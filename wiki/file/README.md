# File e memorie

[Inizio](../README.md)

File system, scheda SD, memoria interna NAND, traduzione dei settori, cartelle DCIM e area utente.

**371 funzioni**, 159 KB di codice.

## Funzioni più richiamate

`Printf_B` (1010), `_fx_file_close` (68), `_fx_media_flush` (67), `_fx_file_open` (65), `DcfGetRootHandle` (52), `DcfMakePath` (45), `FcuIsLocked` (44), `_fx_file_read` (37), `DcfGetInfo` (36), `_fx_file_write` (32), `_fx_file_delete` (31), `DcfGetNext` (31)

## Funzioni più grandi

`TlMountUnits` (3.668 byte), `FcuOperation` (3.344 byte), `FcuNandOperationEx` (3.312 byte), `_fx_sd_driver_ex` (3.240 byte), `FcuSdOperation` (3.068 byte), `_fx_ms_driver_ex` (2.672 byte), `_fx_partition_format` (2.592 byte), `_fx_directory_entry_write` (2.568 byte), `_fx_file_write_burst` (2.248 byte), `_fx_directory_entry_read_ex` (1.936 byte), `_fx_file_write` (1.912 byte), `_fx_directory_unicode_entry_read` (1.904 byte)

## Contenuto

| Gruppo | Origine | Funzioni | Indirizzi | Pagina |
|---|---|--:|---|---|
| Tra Os/Dma/FastCopy.c e Os/Fs/Fcu/FcuMediaInfo.c | dedotto | 31 | `80018824`–`8001af4c` | [funzioni-01](funzioni-01.md) |
| Os/Fs/Fcu/FcuMediaInfo.c | file certo | 3 | `8001afb4`–`8001b69c` | [funzioni-01](funzioni-01.md) |
| Tra Os/Fs/Fcu/FcuMediaInfo.c e Os/Fs/Fcu/Nand\_/Fcu\_nand.c | dedotto | 2 | `8001b748`–`8001b768` | [funzioni-01](funzioni-01.md) |
| Os/Fs/Fcu/Nand\_/Fcu\_nand.c | file certo | 3 | `8001b7c4`–`8001c55c` | [funzioni-01](funzioni-01.md) |
| Tra Os/Fs/Fcu/Nand\_/Fcu\_nand.c e Os/Misc/Debug.c | dedotto | 40 | `8001c5c4`–`800292c4` | [funzioni-01](funzioni-01.md) |
| Hce/System/Columbus/UserArea/UserAreaInterface.c | file certo | 4 | `8005cdb8`–`8005d900` | [funzioni-01](funzioni-01.md) |
| Tra Ip/Vopu/VOPUExcelFixPt.c e Os/Fs/Fx/fx\_fwb.c | dedotto | 21 | `800be458`–`800c0b10` | [funzioni-01](funzioni-01.md) |
| Os/Fs/Fx/fx\_fwb.c | file certo | 3 | `800c0b48`–`800c1500` | [funzioni-01](funzioni-01.md) |
| Tra Os/Fs/Fx/fx\_fwb.c e Os/Fs/Fx/fx\_fc.c | dedotto | 1 | `800c1890`–`800c1890` | [funzioni-01](funzioni-01.md) |
| Os/Fs/Fx/fx\_fc.c | file certo | 1 | `800c1a2c`–`800c1a2c` | [funzioni-01](funzioni-01.md) |
| Tra Os/Fs/Fx/fx\_fc.c e Os/Fs/Media/Sd/Fx\_sd.c | dedotto | 1 | `800c1a98`–`800c1a98` | [funzioni-01](funzioni-01.md) |
| Os/Fs/Media/Sd/Fx\_sd.c | file certo | 10 | `800c1ea0`–`800c34dc` | [funzioni-01](funzioni-01.md) |
| Tra Os/Fs/Media/Sd/Fx\_sd.c e Os/Fs/Media/Nor/Tl\_nor.c | dedotto | 34 | `800c4184`–`800c7430` | [funzioni-01](funzioni-01.md) |
| Os/Fs/Media/Nor/Tl\_nor.c | file certo | 1 | `800c7450`–`800c7450` | [funzioni-01](funzioni-01.md) |
| Tra Os/Fs/Media/Nor/Tl\_nor.c e Os/Fs/Media/MassStorage/Fx\_mass\_storage.c | dedotto | 26 | `800c74b8`–`800cadc4` | [funzioni-01](funzioni-01.md) |
| Os/Fs/Media/MassStorage/Fx\_mass\_storage.c | file certo | 1 | `800cafd8`–`800cafd8` | [funzioni-01](funzioni-01.md) |
| Tra Os/Fs/Media/MassStorage/Fx\_mass\_storage.c e Os/Fs/Fx/fx\_mfmt.c | dedotto | 2 | `800cb6e8`–`800cb794` | [funzioni-01](funzioni-01.md) |
| Os/Fs/Fx/fx\_mfmt.c | file certo | 3 | `800cb7d8`–`800cc39c` | [funzioni-01](funzioni-01.md) |
| Tra Os/Fs/Fx/fx\_mfmt.c e Os/Fs/Media/Nor/Fx\_nor.c | dedotto | 13 | `800ccdbc`–`800ce5e0` | [funzioni-01](funzioni-01.md) |
| Os/Fs/Media/Nor/Fx\_nor.c | file certo | 1 | `800ce640`–`800ce640` | [funzioni-01](funzioni-01.md) |
| Tra Os/Fs/Media/Nor/Fx\_nor.c e Os/Fs/Media/Common/Tl.c | dedotto | 20 | `800cead0`–`800cf31c` | [funzioni-01](funzioni-01.md) |
| Os/Fs/Media/Common/Tl.c | file certo | 54 | `800cf470`–`800d5a14` | [funzioni-01](funzioni-01.md) |
| Tra Os/Fs/Media/Common/Tl.c e Os/Fs/Media/Ms/Fx\_ms.c | dedotto | 5 | `800d5bd4`–`800d6180` | [funzioni-01](funzioni-01.md) |
| Os/Fs/Media/Ms/Fx\_ms.c | file certo | 1 | `800d62a4`–`800d62a4` | [funzioni-01](funzioni-01.md) |
| Tra Os/Fs/Media/Ms/Fx\_ms.c e Os/Fs/Media/LbaNand/Fx\_lba\_nand.c | dedotto | 12 | `800d6d14`–`800d8010` | [funzioni-01](funzioni-01.md) |
| Os/Fs/Media/LbaNand/Fx\_lba\_nand.c | file certo | 1 | `800d8108`–`800d8108` | [funzioni-01](funzioni-01.md) |
| Tra Os/Fs/Media/LbaNand/Fx\_lba\_nand.c e Os/Fs/Fx/fx\_fo.c | dedotto | 2 | `800d8574`–`800d8580` | [funzioni-01](funzioni-01.md) |
| Os/Fs/Fx/fx\_fo.c | file certo | 1 | `800d8588`–`800d8588` | [funzioni-01](funzioni-01.md) |
| Tra Os/Fs/Fx/fx\_fo.c e Os/Fs/Fx/fx\_mig.c | dedotto | 4 | `800d8b90`–`800d91ac` | [funzioni-01](funzioni-01.md) |
| Os/Fs/Fx/fx\_mig.c | file certo | 1 | `800d92d0`–`800d92d0` | [funzioni-01](funzioni-01.md) |
| Tra Os/Fs/Fx/fx\_mig.c e Os/Gdi/FileFormat/Zbm.c | dedotto | 1 | `800d9538`–`800d9538` | [funzioni-01](funzioni-01.md) |
| Tra Os/Effect/PipData.c e Os/Dcf/Utils.c | dedotto | 9 | `8015b158`–`8015bcfc` | [funzioni-01](funzioni-01.md) |
| Os/Dcf/Utils.c | file certo | 28 | `8015bd40`–`8015d68c` | [funzioni-01](funzioni-01.md) |
| Tra Os/Dcf/Utils.c e Os/Dcf/Mount.c | dedotto | 3 | `8015d934`–`8015dd94` | [funzioni-01](funzioni-01.md) |
| Os/Dcf/Mount.c | file certo | 1 | `8015deb8`–`8015deb8` | [funzioni-01](funzioni-01.md) |
| Tra Os/Dcf/Mount.c e Os/Dcf/DcfList.c | dedotto | 16 | `8015e4f4`–`8015eea4` | [funzioni-01](funzioni-01.md) |
| Os/Dcf/DcfList.c | file certo | 1 | `8015ef70`–`8015ef70` | [funzioni-01](funzioni-01.md) |
| Os/Dcf/Create.c | file certo | 3 | `8015f004`–`8015f1e8` | [funzioni-01](funzioni-01.md) |
| Tra Os/Dcf/Create.c e Os/Dcf/Add.c | dedotto | 1 | `8015f304`–`8015f304` | [funzioni-01](funzioni-01.md) |
| Os/Dcf/Add.c | file certo | 2 | `8015f478`–`8015f6e0` | [funzioni-01](funzioni-01.md) |
| Tra Os/Dcf/Add.c e Zcam/Services/Button/Adc.c | dedotto | 4 | `8015f8dc`–`8015f9dc` | [funzioni-01](funzioni-01.md) |
