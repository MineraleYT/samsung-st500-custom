# USB, PTP and printing: functions, part 4 of 4

[Home](../README.md) · [USB, PTP and printing](README.md) · [previous](funzioni-03.md)

## Zcam/Zagents/Agents/Ptp/Standard/PtpStandardUtil.c

4 functions, `80807db4` to `80808128`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80807db4` | `PtpGetImageCaptureDate` | 344 |  | `memset`, `PoolCallocEx`, `strcat`, `ApsGetImageExif`, `PoolFreeEx` | — |
| `80807f0c` | `PtpGetObjectModificationDate` | 280 | Texts: `%04d%02d%02dT%02d%02d%02d` | `PoolCallocEx`, `memset`, `AppMediaGetCurrentIdFunc`, `AppMediaGetHandle`, `_fx_directory_information_get` +2 | `PtpGetObjectInfoHandler` |
| `80808024` | `PtpCheckFileMatch` | 260 |  | `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `AppDcfGetCurrPath`, `AppDcfSeek`, `DcfMakePath` +1 | `AppPtpSetDcfIndexByHandle` |
| `80808128` | `PtpCheckValidEKSendFileObject` | 296 |  | `PtpDbGetObjectFromPath`, `strlen`, `PoolAllocEx`, `strcpy`, `PoolFreeEx` | `PtpSendObjectInfoHandler` |

## Between Zcam/Zagents/Agents/Ptp/Standard/PtpStandardUtil.c and Hce/3A/ADScene/ADScene\_Tripod.c

1 function, `808082f0` to `808082f0`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `808082f0` | `strtok` | 104 | Data: `_libc_storage_key_strtok.0`, `__sbss_start` | `_libc_private_storage` | `OIS_Download`, `DpofPrintListStr`, `MonitorC2CCalibrate`, `MonitorTimeCheck`, `ParseMemoryProtectionParams` +5 |

## Zcam/Zagents/Api/ApiDpof.c

18 functions, `808b7318` to `808b7768`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `808b7318` | `I43_DPOFGetHeaderParam` | 152 | Data: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppDpofHeaderParam`, `OsSysHaltEx` | — |
| `808b73b0` | `I43_DPOFAddJob` | 56 |  | `AppDpofAddJob` | `DPOF_Handler_SizeAll`, `DPOF_Handler_SizeSelect`, `DPOF_Handler_SetIndex`, `DPOF_Handler_IndexSelect`, `DPOF_Handler_StandardAll` +1 |
| `808b73e8` | `I43_DPOFRemoveJob` | 40 | Short; only call is to `AppDpofRemoveJob` | `AppDpofRemoveJob` | `DPOF_DeleteJobAll` |
| `808b7410` | `I43_DPOFGetFirstJobInFile` | 52 |  | `AppDpofGetFirstJobInFile` | `DPOF_GetInfo`, `DPOF_GetFullInfo`, `DPOF_DeleteJobAll`, `DPOF_Start`, `DPOF_Handler_SizeSelect` +2 |
| `808b7444` | `I43_DPOFGetNextJob` | 52 |  | `AppDpofGetNextJob` | `DPOF_FindJobSrc`, `DPOF_GetFullInfo`, `DPOF_DeleteJobAll`, `DPOF_Start`, `DPOF_Handler_IndexSelect` |
| `808b7478` | `I43_DPOFGetPrevJob` | 52 |  | `AppDpofGetPrevJob` | — |
| `808b74ac` | `I43_DPOFSetJobParamInt` | 40 | Short; only call is to `AppDpofSetJobParamInt` | `AppDpofSetJobParamInt` | `DPOF_Handler_SizeAll`, `DPOF_Handler_SizeSelect`, `DPOF_Handler_StandardAll`, `DPOF_Handler_StandardSelect` |
| `808b74d4` | `I43_DPOFGetJobParamInt` | 44 | Short; only call is to `AppDpofGetJobParamInt` | `AppDpofGetJobParamInt` | `DPOF_FindJobSrc`, `DPOF_GetFullInfo`, `DPOF_DeleteJobAll`, `DPOF_DeleteSrc`, `DPOF_Handler_IndexSelect` |
| `808b7500` | `I43_DPOFSetJobParamStr` | 40 | Short; only call is to `AppDpofSetJobParamStr` | `AppDpofSetJobParamStr` | — |
| `808b7528` | `I43_DPOFGetJobParamStr` | 140 | Data: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppDpofGetJobParamStr`, `OsSysHaltEx` | — |
| `808b75b4` | `I43_DPOFAddSrcToJob` | 56 |  | `AppDpofAddSrcToJob` | `DPOF_Handler_SetIndex`, `DPOF_Handler_IndexSelect` |
| `808b75ec` | `I43_DPOFRemoveSrc` | 40 | Short; only call is to `AppDpofRemoveSrc` | `AppDpofRemoveSrc` | `DPOF_DeleteJobOne`, `DPOF_DeleteSrc` |
| `808b7614` | `I43_DPOFIsContImage` | 104 |  | `AppDpofIsContainsImage` | `DPOF_FindJobSrc`, `DPOF_DeleteSrc` |
| `808b767c` | `I43_DPOFGetImageData` | 80 |  | `AppDpofGetImageData` | `DPOF_GetInfo` |
| `808b76cc` | `I43_DPOFGetImageDataEx` | 76 |  | `AppDpofGetImageData` | — |
| `808b7718` | `I43_DPOFRemoveImage` | 40 | Short; only call is to `AppDpofRemoveImage` | `AppDpofRemoveImage` | `delete_single`, `Delete_AllImage` |
| `808b7740` | `I43_DPOFSetSrcParam` | 40 | Short; only call is to `AppDpofSetSrcParam` | `AppDpofSetSrcParam` | — |
| `808b7768` | `I43_DPOFGetSrcParam` | 132 | Data: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppDpofGetSrcParam`, `OsSysHaltEx` | — |

## Between Zcam/Zagents/Api/ApiDpof.c and Zcam/Zagents/Api/ApiDps.c

11 functions, `808b77ec` to `808b7a8c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `808b77ec` | `I43_DPOFGetFirstSrc` | 52 |  | `AppDpofGetFirstSrc` | `DPOF_GetInfo`, `DPOF_FindJobSrc`, `DPOF_GetFullInfo`, `DPOF_DeleteJobAll`, `DPOF_Start` +3 |
| `808b7820` | `I43_DPOFGetNextSrc` | 52 |  | `AppDpofGetNextSrc` | `DPOF_FindJobSrc`, `DPOF_DeleteSrc` |
| `808b7854` | `I43_DPOFGetPrevSrc` | 52 |  | `AppDpofGetPrevSrc` | — |
| `808b7888` | `I43_DPOFChangeFileName` | 40 | Short; only call is to `AppDpofChangeFileName` | `AppDpofChangeFileName` | — |
| `808b78b0` | `I43_DPOFAddJobByName` | 52 |  | `AppDpofAddJobByName` | — |
| `808b78e4` | `I43_DPOFGetImageDataByName` | 72 |  | `AppDpofGetImageDataByName` | — |
| `808b792c` | `I43_DPOFRemoveImageByName` | 40 | Short; only call is to `AppDpofRemoveImageByName` | `AppDpofRemoveImageByName` | — |
| `808b7954` | `I43_DpsAction` | 180 |  | `AppDpsPrintIfEnabled`, `AppDpsAbortIfEnabled`, `AppDpsContinueIfEnabled` | `Pict_CancelPrint`, `Pict_StartPrint`, `continue_print` |
| `808b7a08` | `I43_DpsConfig` | 48 | Short; only call is to `AppDpsConfigIfEnabled` | `AppDpsConfigIfEnabled` | `SettingPrinter` |
| `808b7a38` | `I43_DpsAddImage` | 84 |  | `AppDpsAddImageIfEnabled` | `Pict_StartPrint` |
| `808b7a8c` | `I43_DpsAddImageByName` | 72 |  | `AppDpsAddImageByNameIfEnabled` | — |

## Zcam/Zagents/Api/ApiDps.c

3 functions, `808b7ad4` to `808b7c0c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `808b7ad4` | `I43_DpsGetPrinterCapability` | 156 | Data: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppDpsGetPrinterCapabilityIfEnabled`, `OsSysHaltEx` | `Pictbirdge_GetLayout`, `Pictbridge_GetType`, `Pictbridge_GetCapability` |
| `808b7b70` | `I43_DpsGetExtendedPrinterCapability` | 156 | Data: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppDpsGetPrinterCapabilityIfEnabled`, `OsSysHaltEx` | — |
| `808b7c0c` | `I43_DpsGetDeviceStatus` | 124 | Data: `pbyApiMemPtrs`, `uiApiMemSizes`, `pbyErrorMsg` | `AppDpsGetDeviceStatusIfEnabled`, `OsSysHaltEx` | `Pictbridge_GetDeviceStatus` |
