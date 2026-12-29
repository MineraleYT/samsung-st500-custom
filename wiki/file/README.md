# Files and storage

[Home](../README.md)

File system, SD card, internal NAND memory, sector translation, DCIM folders and user area.

**375 functions**, 159 KB of code.

## Most called functions

`Printf_B` (1010), `_fx_file_close` (68), `_fx_media_flush` (67), `_fx_file_open` (65), `DcfGetRootHandle` (52), `DcfMakePath` (45), `FcuIsLocked` (44), `_fx_file_read` (37), `DcfGetInfo` (36), `_fx_file_write` (32), `_fx_file_delete` (31), `DcfGetNext` (31)

## Largest functions

`TlMountUnits` (3,668 bytes), `FcuOperation` (3,344 bytes), `FcuNandOperationEx` (3,312 bytes), `_fx_sd_driver_ex` (3,240 bytes), `FcuSdOperation` (3,068 bytes), `_fx_ms_driver_ex` (2,672 bytes), `_fx_partition_format` (2,592 bytes), `_fx_directory_entry_write` (2,568 bytes), `_fx_file_write_burst` (2,248 bytes), `_fx_directory_entry_read_ex` (1,936 bytes), `_fx_file_write` (1,912 bytes), `_fx_directory_unicode_entry_read` (1,904 bytes)

## Contents

| Group | Origin | Functions | Addresses | Page |
|---|---|--:|---|---|
| Between Os/Dma/FastCopy.c and Os/Fs/Fcu/FcuMediaInfo.c | deduced | 31 | `80018824`–`8001af4c` | [funzioni-01](funzioni-01.md) |
| Os/Fs/Fcu/FcuMediaInfo.c | certain | 3 | `8001afb4`–`8001b69c` | [funzioni-01](funzioni-01.md) |
| Between Os/Fs/Fcu/FcuMediaInfo.c and Os/Fs/Fcu/Nand\_/Fcu\_nand.c | deduced | 2 | `8001b748`–`8001b768` | [funzioni-01](funzioni-01.md) |
| Os/Fs/Fcu/Nand\_/Fcu\_nand.c | certain | 3 | `8001b7c4`–`8001c55c` | [funzioni-01](funzioni-01.md) |
| Between Os/Fs/Fcu/Nand\_/Fcu\_nand.c and Os/Misc/Debug.c | deduced | 40 | `8001c5c4`–`800292c4` | [funzioni-01](funzioni-01.md) |
| Internal NAND memory blocks | deduced | 4 | `8005cac0`–`8005cca4` | [funzioni-01](funzioni-01.md) |
| Hce/System/Columbus/UserArea/UserAreaInterface.c | certain | 4 | `8005cdb8`–`8005d900` | [funzioni-01](funzioni-01.md) |
| Between Ip/Vopu/VOPUExcelFixPt.c and Os/Fs/Fx/fx\_fwb.c | deduced | 21 | `800be458`–`800c0b10` | [funzioni-01](funzioni-01.md) |
| Os/Fs/Fx/fx\_fwb.c | certain | 3 | `800c0b48`–`800c1500` | [funzioni-01](funzioni-01.md) |
| Between Os/Fs/Fx/fx\_fwb.c and Os/Fs/Fx/fx\_fc.c | deduced | 1 | `800c1890`–`800c1890` | [funzioni-01](funzioni-01.md) |
| Os/Fs/Fx/fx\_fc.c | certain | 1 | `800c1a2c`–`800c1a2c` | [funzioni-01](funzioni-01.md) |
| Between Os/Fs/Fx/fx\_fc.c and Os/Fs/Media/Sd/Fx\_sd.c | deduced | 1 | `800c1a98`–`800c1a98` | [funzioni-01](funzioni-01.md) |
| Os/Fs/Media/Sd/Fx\_sd.c | certain | 10 | `800c1ea0`–`800c34dc` | [funzioni-01](funzioni-01.md) |
| Between Os/Fs/Media/Sd/Fx\_sd.c and Os/Fs/Media/Nor/Tl\_nor.c | deduced | 34 | `800c4184`–`800c7430` | [funzioni-01](funzioni-01.md) |
| Os/Fs/Media/Nor/Tl\_nor.c | certain | 1 | `800c7450`–`800c7450` | [funzioni-01](funzioni-01.md) |
| Between Os/Fs/Media/Nor/Tl\_nor.c and Os/Fs/Media/MassStorage/Fx\_mass\_storage.c | deduced | 26 | `800c74b8`–`800cadc4` | [funzioni-01](funzioni-01.md) |
| Os/Fs/Media/MassStorage/Fx\_mass\_storage.c | certain | 1 | `800cafd8`–`800cafd8` | [funzioni-01](funzioni-01.md) |
| Between Os/Fs/Media/MassStorage/Fx\_mass\_storage.c and Os/Fs/Fx/fx\_mfmt.c | deduced | 2 | `800cb6e8`–`800cb794` | [funzioni-01](funzioni-01.md) |
| Os/Fs/Fx/fx\_mfmt.c | certain | 3 | `800cb7d8`–`800cc39c` | [funzioni-01](funzioni-01.md) |
| Between Os/Fs/Fx/fx\_mfmt.c and Os/Fs/Media/Nor/Fx\_nor.c | deduced | 13 | `800ccdbc`–`800ce5e0` | [funzioni-01](funzioni-01.md) |
| Os/Fs/Media/Nor/Fx\_nor.c | certain | 1 | `800ce640`–`800ce640` | [funzioni-01](funzioni-01.md) |
| Between Os/Fs/Media/Nor/Fx\_nor.c and Os/Fs/Media/Common/Tl.c | deduced | 20 | `800cead0`–`800cf31c` | [funzioni-01](funzioni-01.md) |
| Os/Fs/Media/Common/Tl.c | certain | 54 | `800cf470`–`800d5a14` | [funzioni-01](funzioni-01.md) |
| Between Os/Fs/Media/Common/Tl.c and Os/Fs/Media/Ms/Fx\_ms.c | deduced | 5 | `800d5bd4`–`800d6180` | [funzioni-01](funzioni-01.md) |
| Os/Fs/Media/Ms/Fx\_ms.c | certain | 1 | `800d62a4`–`800d62a4` | [funzioni-01](funzioni-01.md) |
| Between Os/Fs/Media/Ms/Fx\_ms.c and Os/Fs/Media/LbaNand/Fx\_lba\_nand.c | deduced | 12 | `800d6d14`–`800d8010` | [funzioni-01](funzioni-01.md) |
| Os/Fs/Media/LbaNand/Fx\_lba\_nand.c | certain | 1 | `800d8108`–`800d8108` | [funzioni-01](funzioni-01.md) |
| Between Os/Fs/Media/LbaNand/Fx\_lba\_nand.c and Os/Fs/Fx/fx\_fo.c | deduced | 2 | `800d8574`–`800d8580` | [funzioni-01](funzioni-01.md) |
| Os/Fs/Fx/fx\_fo.c | certain | 1 | `800d8588`–`800d8588` | [funzioni-01](funzioni-01.md) |
| Between Os/Fs/Fx/fx\_fo.c and Os/Fs/Fx/fx\_mig.c | deduced | 4 | `800d8b90`–`800d91ac` | [funzioni-01](funzioni-01.md) |
| Os/Fs/Fx/fx\_mig.c | certain | 1 | `800d92d0`–`800d92d0` | [funzioni-01](funzioni-01.md) |
| Between Os/Fs/Fx/fx\_mig.c and Os/Gdi/FileFormat/Zbm.c | deduced | 1 | `800d9538`–`800d9538` | [funzioni-01](funzioni-01.md) |
| Between Os/Effect/PipData.c and Os/Dcf/Utils.c | deduced | 9 | `8015b158`–`8015bcfc` | [funzioni-01](funzioni-01.md) |
| Os/Dcf/Utils.c | certain | 28 | `8015bd40`–`8015d68c` | [funzioni-01](funzioni-01.md) |
| Between Os/Dcf/Utils.c and Os/Dcf/Mount.c | deduced | 3 | `8015d934`–`8015dd94` | [funzioni-01](funzioni-01.md) |
| Os/Dcf/Mount.c | certain | 1 | `8015deb8`–`8015deb8` | [funzioni-01](funzioni-01.md) |
| Between Os/Dcf/Mount.c and Os/Dcf/DcfList.c | deduced | 16 | `8015e4f4`–`8015eea4` | [funzioni-01](funzioni-01.md) |
| Os/Dcf/DcfList.c | certain | 1 | `8015ef70`–`8015ef70` | [funzioni-01](funzioni-01.md) |
| Os/Dcf/Create.c | certain | 3 | `8015f004`–`8015f1e8` | [funzioni-01](funzioni-01.md) |
| Between Os/Dcf/Create.c and Os/Dcf/Add.c | deduced | 1 | `8015f304`–`8015f304` | [funzioni-01](funzioni-01.md) |
| Os/Dcf/Add.c | certain | 2 | `8015f478`–`8015f6e0` | [funzioni-01](funzioni-01.md) |
| Between Os/Dcf/Add.c and Zcam/Services/Button/Adc.c | deduced | 4 | `8015f8dc`–`8015f9dc` | [funzioni-01](funzioni-01.md) |
