# USB, PTP and printing: functions, part 3 of 4

[Home](../README.md) · [USB, PTP and printing](README.md) · [previous](funzioni-02.md) · [next](funzioni-04.md)

## Between Zcam/Zagents/Commands/AppDpof.c and Zcam/Zagents/Agents/Ptp/Standard/PtpStandardEvent.c

30 functions, `807f87c0` to `807fa8f8`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807f87c0` | `AppDpofGetImgFmt` | 204 | Texts: `jpg`, `tif` | `strncpy`, `strcasecmp`, `AppDpofSetLastError` | `AppDpofAddJob`, `AppDpofAddSrcToJob`, `AppDpofAddJobByName` |
| `807f888c` | `AppDpofAddJob` | 828 | Texts: `JPG`. Data: `hDpof` | `DpofDbReserveId`, `DpofGetPool`, `DpofJCreateJob`, `AppDpofGetFilePath`, `strcmp` +15 | `OnDpofAddJobRead`, `I43_DPOFAddJob` |
| `807f8bc8` | `AppDpofRemoveJob` | 244 | Data: `hDpof` | `DpofRemoveJob`, `AppDpofSetLastError`, `DpofJGetJobType`, `DpofJGetJobId`, `DpofDbFreeId` +5 | `OnDpofRemoveJob`, `I43_DPOFRemoveJob` |
| `807f8cbc` | `AppDpofGetFirstJobInFile` | 64 | Data: `hDpof` | `DpofGetFirstJobDb`, `AppDpofSetLastError` | `AppDpofRemoveImage`, `AppDpofGetImageData`, `AppDpofRemoveImageByName`, `AppDpofGetImageDataByName`, `OnDpofGetFirstJobInFile` +1 |
| `807f8cfc` | `AppDpofGetNextJob` | 52 |  | `DpofJGetNextJob`, `AppDpofSetLastError` | `AppDpofRemoveImage`, `AppDpofGetNextSearchJob`, `AppDpofGetImageData`, `AppDpofRemoveImageByName`, `AppDpofGetImageDataByName` +2 |
| `807f8d30` | `AppDpofGetPrevJob` | 52 |  | `DpofJGetPrevJob`, `AppDpofSetLastError` | `OnDpofGetPrevJobRead`, `I43_DPOFGetPrevJob` |
| `807f8d64` | `AppDpofSetJobParamInt` | 172 |  | `AppDpofSetLastError`, `DpofJGetJobType`, `DpofJob2FileType`, `DpofSetChangedFile`, `DpofGetPool` +1 | `OnDpofSetJobParamInt`, `I43_DPOFSetJobParamInt` |
| `807f8e10` | `AppDpofGetJobParamInt` | 48 |  | `DpofJGetParam`, `AppDpofSetLastError` | `OnDpofGetJobParamIntRead`, `I43_DPOFGetJobParamInt` |
| `807f8e40` | `AppDpofSetJobParamStr` | 348 | Data: `hDpof` | `AppDpofSetLastError`, `DpofJGetJobType`, `DpofJob2FileType`, `DpofSetChangedFile`, `DpofJGetParam` +4 | `OnDpofSetJobParamStr`, `I43_DPOFSetJobParamStr` |
| `807f8f9c` | `AppDpofGetJobParamStr` | 252 | Data: `hDpof` | `DpofJGetParam`, `DpofGetVuq`, `DpofVuqGetParam`, `strcpy`, `AppDpofSetLastError` | `OnDpofGetJobParamStr`, `I43_DPOFGetJobParamStr` |
| `807f9098` | `AppDpofGetFirstSrc` | 52 |  | `DpofJGetFirstSrc`, `AppDpofSetLastError` | `AppDpofRemoveImage`, `AppDpofGetImageData`, `AppDpofRemoveImageByName`, `AppDpofGetImageDataByName`, `OnDpofGetFirstSrcRead` +1 |
| `807f90cc` | `AppDpofGetNextSrc` | 52 |  | `DpofSGetNextSrc`, `AppDpofSetLastError` | `AppDpofRemoveImage`, `AppDpofGetImageData`, `AppDpofRemoveImageByName`, `AppDpofGetImageDataByName`, `OnDpofGetNextSrcRead` +1 |
| `807f9100` | `AppDpofGetPrevSrc` | 52 |  | `DpofSGetPrevSrc`, `AppDpofSetLastError` | `OnDpofGetPrevSrcRead`, `I43_DPOFGetPrevSrc` |
| `807f9134` | `AppDpofAddSrcToJob` | 460 | Texts: `JPG`. Data: `hDpof` | `AppDpofGetFilePath`, `strcmp`, `AppDpofGetImgFmt`, `DpofGetPool`, `DpofGetLookups` +9 | `OnDpofAddSrcToJobRead`, `I43_DPOFAddSrcToJob` |
| `807f9300` | `AppDpofRemoveSrc` | 184 |  | `DpofJRemoveSrc`, `AppDpofSetLastError`, `DpofGetPool`, `DpofSDestroySrc`, `DpofJGetJobType` +3 | `AppDpofRemoveImage`, `AppDpofRemoveImageByName`, `OnDpofRemoveSrc`, `I43_DPOFRemoveSrc` |
| `807f93b8` | `AppDpofRemoveImage` | 400 | Data: `hDpof` | `AppDpofGetFilePath`, `AppDpofGetFirstSrc`, `AppDpofGetNextSrc`, `DpofGetLookups`, `DpofSContainsImage` +8 | `OnDpofRemoveImage`, `I43_DPOFRemoveImage` |
| `807f9548` | `AppDpofIsContainsImage` | 96 | Data: `hDpof` | `AppDpofGetFilePath`, `DpofGetLookups`, `DpofSContainsImage`, `AppDpofSetLastError` | `OnDpofIsContImageRead`, `I43_DPOFIsContImage` |
| `807f95a8` | `AppDpofGetNextSearchJob` | 80 |  | `AppDpofGetNextJob` | `AppDpofGetImageData` |
| `807f95f8` | `AppDpofGetImageData` | 676 | Data: `uiLastDbNumber.2`, `hPrevSearchResJob.0`, `hPrevSearchResSrc.1` +1 | `AppDpofGetFilePath`, `DpofGetLookups`, `DpofSContainsImage`, `AppDpofGetNextSrc`, `AppDpofGetNextJob` +4 | `OnDpofGetImageData`, `I43_DPOFGetImageData`, `I43_DPOFGetImageDataEx` |
| `807f989c` | `AppDpofSetSrcParam` | 204 | Data: `hDpof` | `DpofSetChangedFile`, `DpofGetPool`, `DpofGetLookups`, `DpofSSetParam`, `AppDpofSetLastError` | `OnDpofSetSrcParam`, `I43_DPOFSetSrcParam` |
| `807f9968` | `AppDpofGetSrcParam` | 124 | Data: `hDpof` | `DpofGetPool`, `DpofGetLookups`, `DpofSGetParam`, `AppDpofSetLastError` | `OnDpofGetSrcParam`, `I43_DPOFGetSrcParam` |
| `807f99e4` | `AppDpofGetSrcIdx` | 8 | Always returns 0 | — | — |
| `807f99ec` | `AppDpofInitFileNames` | 280 | Texts: `\MISC\AUTPRINT.MRK`, `C\AUTPRINT.MRK`, `TPRINT.MRK` +9 | `AgentsGetCaps`, `AppDpofSetLastError` | `AppInitAgents` |
| `807f9b04` | `AppDpofChangeFileName` | 308 | Texts: `\MISC\AUTPLAY0.MRK`, `\MISC\AUTPRINT.MRK`, `\MISC\AUTXFER.MRK`. Data: `byDpofFileNameChanged` | `AppDpofSetLastError`, `AgentsGetCaps`, `strlen`, `strcpy` | `I43_DPOFChangeFileName` |
| `807f9c38` | `AppDpofGetFilePathByName` | 704 | Texts: `../DCIM/`. Data: `_ctype` | `strchr`, `strlen`, `strstr`, `memcpy`, `AppDpofSetLastError` +2 | `AppDpofAddJobByName`, `AppDpofRemoveImageByName`, `AppDpofGetImageDataByName` |
| `807f9ef8` | `AppDpofAddJobByName` | 784 | Data: `hDpof` | `DpofDbReserveId`, `DpofGetPool`, `DpofJCreateJob`, `AppDpofGetFilePathByName`, `ApsGetImageExif` +14 | `I43_DPOFAddJobByName` |
| `807fa208` | `AppDpofRemoveImageByName` | 452 | Data: `hDpof` | `AppDpofSetLastError`, `AppDpofGetFilePathByName`, `AppDpofGetFirstSrc`, `AppDpofGetNextSrc`, `DpofGetLookups` +8 | `I43_DPOFRemoveImageByName` |
| `807fa3cc` | `AppDpofGetImageDataByName` | 484 | Data: `hDpof` | `AppDpofSetLastError`, `AppDpofGetFilePathByName`, `AppDpofGetFirstJobInFile`, `AppDpofGetFirstSrc`, `DpofGetLookups` +3 | `I43_DPOFGetImageDataByName` |
| `807fa5b0` | `UsbAgent` | 840 | Texts: `Usb Agent: Disconnect Event`, `Usb Agent: Device Suspend Event`, `Usb Agent: Device Closed Event`. Data: `bFirst.0`, `bBulkEpThreadAlive`, `pfsMsMedia` | `AppGetUsbPhy`, `UsbRegisterReadSetupTransfers`, `UsbDeviceWaitEvent`, `UsbDeviceGetStatus`, `HostPostMessage` +10 | via pointer: `WdmMassStorageInit` |
| `807fa8f8` | `WdmMassStorageInit` | 76 | Texts: `UsbAgent` | `OsThreadCreateEx` | `AgentOnSetUsbMode` |

## Zcam/Zagents/Agents/Ptp/Standard/PtpStandardEvent.c

5 functions, `807fa944` to `807faf7c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807fa944` | `PtpSendEvent` | 280 | Texts: `txPtpEventManagerQueue overflowed`. Data: `bEventManagerStopped`, `bEventManagerOperating`, `bEventSenderOperating` +2 | `PoolAllocEx`, `PoolFreeEx`, `_tx_queue_send`, `OsSysHaltEx` | `DpsPtpSendObject`, `AppPtpSendEvent` |
| `807faa5c` | `PtpEventManager` | 676 | Texts: `PtpEventManager start`, `Event Manager finished`, `PtpEventManager  sending event %X %X` +2. Data: `bEventManagerOperating`, `txPtpEventManagerQueue`, `bStopEventSending` +2 | `Printf_PTP`, `_tx_queue_receive`, `_tx_queue_info_get`, `_tx_queue_send`, `OsSysHaltEx` +5 | via pointer: `PtpEventManagerInit` |
| `807fad00` | `PtpEventSender` | 288 | Texts: `PtpEventSender  received event %X %X`, `Event Sender finished`, `Event Sender PtpSendNonDataContainer Failed`. Data: `bStopEventSending`, `txPtpEventSenderQueue`, `bEventSenderOperating` | `OsThreadSleepMS`, `_tx_queue_receive`, `Printf_PTP`, `PoolFreeEx`, `PtpSendNonDataContainer` | via pointer: `PtpEventManagerInit` |
| `807fae20` | `PtpEventManagerInit` | 348 | Texts: `PtpEventManagerQueue`, `PtpEventSenderQueue`, `PtpEventManager` +1. Data: `bSendingPtpEvent`, `bEventSenderOperating`, `bEventManagerOperating` +6 | `PoolCallocEx`, `_tx_queue_create`, `OsThreadCreateEx` | `PtpUsbAgent`, `PtpMultiConfig` |
| `807faf7c` | `PtpEventManagerFinalize` | 360 | Data: `bEventManagerStopped`, `bStopEventSending`, `bSendingPtpEvent` +6 | `OsThreadSleepMS`, `PoolFreeEx`, `_tx_queue_receive`, `_tx_queue_delete`, `AppGetUsbPhy` +1 | `PtpUsbAgent`, `PtpMultiDisconnect` |

## Between Zcam/Zagents/Agents/Ptp/Standard/PtpStandardEvent.c and Zcam/Zagents/Agents/Common/Dispatch.c

13 functions, `807fb0e4` to `807fb6b0`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807fb0e4` | `AppGetUsbMode` | 8 | Short; only call is to `AgentGetUsbMode` | `AgentGetUsbMode` | `I43_GetUsbMode` |
| `807fb0ec` | `AppSetUsbMode` | 48 | Short; only call is to `ApsPipeSend` | `ApsPipeSend` | `MonitorChmod`, `I43_SetUsbMode`, `OnSetUsbMode` |
| `807fb11c` | `AppUsbConnect` | 52 |  | `ApsPipeSend` | `MonitorUsbConnect`, `I43_UsbConnect`, `OnUsbConnect` |
| `807fb150` | `AppGetUsbPhy` | 52 |  | `AgentsGetCaps` | `VideoWriterMain`, `StillWriterEnd`, `PtpSendNonDataContainer`, `PtpUsbDeviceReadUncached`, `PtpStreamSendData` +34 |
| `807fb184` | `AppGetUsbPhyType` | 52 |  | `AgentsGetCaps`, `UsbDeviceGetPhyType` | `PtpGetInterface`, `MassStorageGetInterface`, `CustomGetInterface`, `UsbAgentGetInterface` |
| `807fb1b8` | `AppSetUsbPhy` | 64 |  | `AgentsGetCaps` | `AgentOnSetUsbMode`, `MultiAgentInit` |
| `807fb1f8` | `AppUsbMultiResetConfiguration` | 8 | Short; only call is to `MultiResetConfiguration` | `MultiResetConfiguration` | `I43_UsbMultiResetConfiguration` |
| `807fb200` | `AppUsbMultiAddConfiguration` | 36 | Short; only call is to `MultiAddConfiguration` | `MultiAddConfiguration` | `MonitorAddMultiConfig`, `I43_UsbMultiAddConfiguration` |
| `807fb224` | `UartClientCommand` | 252 |  | `UartGetUserId`, `UartReadFifo`, `UartWriteFifo` | `UartAgent` |
| `807fb320` | `UartClientWrite` | 392 |  | `UartGetUserId`, `UartWriteFifo`, `UartReadFifo` | `HostClientWrite` |
| `807fb4a8` | `UartClientRead` | 376 |  | `UartGetUserId`, `UartReadFifo`, `UartWriteFifo` | `HostClientRead` |
| `807fb620` | `HostClientRead` | 144 |  | `UartGetActivePort`, `UartClientRead`, `UsbClientRead` | `CommandDispatch`, `OnSetParamArray`, `OnUartLibWrite`, `OnSetFreeParams`, `OnSetCustomExposure` +13 |
| `807fb6b0` | `HostClientWrite` | 152 |  | `UartGetActivePort`, `UartClientWrite`, `UsbClientWrite` | `CommandDispatch`, `OnUartLibRead`, `OnGetFreeParams`, `OnGetSubWindowsAf`, `OnGetDcfInfo` +6 |

## Zcam/Zagents/Agents/Common/Dispatch.c

1 function, `807fb748` to `807fb748`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807fb748` | `CommandDispatch` | 328 | Runs a [remote control](../controllo-remoto-usb.md) command. Texts: `Unknown API command ID=0x%x`. Data: `sAppCmd` | `Printf_B`, `PoolAllocEx`, `PoolFreeEx`, `HostClientRead`, `HostClientWrite` | `UartAgent`, `UsbVendorCommandThread`, `UsbCmdDispatcher` |

## Between Zcam/Zagents/Agents/Common/Dispatch.c and Zcam/Zagents/Agents/Ptp/Standard/PtpStandardHandlers.c

5 functions, `807fb890` to `807fb9bc`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807fb890` | `PtpGetHandler` | 60 | Data: `sPtpHandlers` | — | `PtpOperationHasDataPhase`, `PtpResponder`, `PtpInstallHandler`, `PtpDuplicateHandler`, `PtpSetHandler` |
| `807fb8cc` | `PtpGetNumHandlerFunctions` | 60 | Data: `sPtpHandlers` | — | `PtpGetDeviceInfoHandler` |
| `807fb908` | `PtpGetHandlerFunctions` | 64 | Data: `sPtpHandlers` | — | `PtpGetDeviceInfoHandler` |
| `807fb948` | `PtpMakeHandle` | 116 | Data: `sPtpHandlers` | — | `PtpMakeHandler`, `PtpInstallHandler`, `PtpDuplicateHandler` |
| `807fb9bc` | `PtpMakeHandler` | 48 | Short; only call is to `PtpMakeHandle` | `PtpMakeHandle` | `PtpSetHandler` |

## Zcam/Zagents/Agents/Ptp/Standard/PtpStandardHandlers.c

21 functions, `807fb9ec` to `807fe014`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807fb9ec` | `PtpHandlersDetroy` | 88 | Data: `sPtpHandlers` | `PoolFreeEx` | `PtpUsbAgent` |
| `807fba44` | `PtpHandlersInit` | 548 | Texts: `Initializing PTP Handler table`. Data: `sPtpHandlers` | `PoolAllocEx`, `Printf_PTP`, `memset` | `PtpInit`, `PtpMultiInit`, `PtpInstallHandler`, `PtpDuplicateHandler`, `PtpSetHandler` |
| `807fbc68` | `PtpInstallHandler` | 148 |  | `PtpHandlersInit`, `PtpGetHandler`, `PtpMakeHandle` | `AppPtpInstallHandler` |
| `807fbcfc` | `PtpDuplicateHandler` | 100 |  | `PtpHandlersInit`, `PtpGetHandler`, `PtpMakeHandle` | `AppPtpDuplicateHandler` |
| `807fbd60` | `PtpSetHandler` | 112 |  | `PtpHandlersInit`, `PtpGetHandler`, `PtpMakeHandler` | `AppPtpSetHandler` |
| `807fbdd0` | `PtpGetDeviceInfoHandler` | 412 |  | `memset`, `PtpGetNumHandlerFunctions`, `PoolAllocEx`, `PtpGetHandlerFunctions`, `HcePtpDeviceInfoManipulation` +2 | via pointer: `PtpHandlersInit` |
| `807fbf6c` | `PtpOpenSessionHandler` | 192 | Data: `sPtpSessionData` | `HcePtpIsDbInitialized`, `PtpDbInit` | via pointer: `PtpHandlersInit` |
| `807fc02c` | `PtpCloseSessionHandler` | 44 | Data: `sPtpSessionData` | — | via pointer: `PtpHandlersInit` |
| `807fc058` | `PtpGetStorageIDsHandler` | 204 |  | `HcePtpIsMediaLogicallyAvailable`, `PoolAllocEx`, `PtpPackSIDs`, `PoolFreeEx` | via pointer: `PtpHandlersInit` |
| `807fc124` | `PtpGetNumObjectsHandler` | 312 |  | `HcePtpIsMediaLogicallyAvailable`, `PtpDbGetObject`, `PtpDbGetNumObjects` | via pointer: `PtpHandlersInit` |
| `807fc25c` | `PtpGetObjectHandlesHandler` | 480 |  | `HcePtpIsMediaLogicallyAvailable`, `PtpDbGetObject`, `PtpDbGetNumObjects`, `PoolAllocEx`, `PtpDbGetObjectHandles` +2 | via pointer: `PtpHandlersInit` |
| `807fc43c` | `PtpGetObjectInfoHandler` | 1360 | Texts: `GetObjInfo : %s , type 0x%x`, `Get Imgattr res %d name % s`, `can't open file %s to check for thumbnail!` +2. Data: `szAccessFileName`, `gbAccessByName` | `memset`, `PtpDbGetObject`, `PtpGetShortFileName`, `strlen`, `PoolAllocEx` +16 | via pointer: `PtpHandlersInit` |
| `807fc98c` | `PtpGetObjectHandler` | 1196 | Texts: `Sending file <%s> [%dB]`, `error! aborting file read`, `Incomplete Transfer!` +2 | `PtpDbGetObject`, `PtpDbGetObjectSize`, `PtpDbIsVirtual`, `PtpSendDataContainer`, `memset` +12 | via pointer: `PtpHandlersInit` |
| `807fce38` | `PtpSendObjectInfoHandler` | 952 | Handles commands 0x100C and 0x9005. Texts: `Send ObjectInfo : Filename - %s`, `ile %s to check for thumbnail!`, `File Create Error %d` +2. Data: `psLastSOI` | `HcePtpIsMediaLogicallyAvailable`, `HcePtpValidateSendObjectInfoDataSet`, `PoolAllocEx`, `PtpUnpackOI`, `Printf_PTP` +17 | via pointer: `PtpHandlersInit` |
| `807fd1f0` | `PtpSendObjectHandler` | 1348 | Handles commands 0x100D and 0x9006. Texts: `* PtpSendObjectHandler => read USB error !`, `File Write Error %d`, `Incomplete Transfer!` +2. Data: `psLastSOI` | `PtpFilenameToType`, `PtpDbIsVirtual`, `memset`, `PtpDbAddObjectByName`, `AppMediaGetCurrentHandle` +26 | via pointer: `PtpHandlersInit` |
| `807fd734` | `PtpDeleteObjectHandler` | 176 |  | `HcePtpIsMediaWriteProtected`, `PtpDbDeleteObject` | via pointer: `PtpHandlersInit` |
| `807fd7e4` | `PtpPrintArray` | 100 | Texts: `%02X` | `Printf_PTP` | `PtpSendNonDataContainer`, `PtpSendDataContainer`, `PtpEPBulkListener`, `PtpEPControlListener` |
| `807fd848` | `PtpGetStorageInfoHandler` | 996 | Texts: `Compact Flash -- 16bit`, `act Flash -- 16bit`, `Flash -- 16bit` +23 | `HcePtpIsMediaLogicallyAvailable`, `AppMediaGetCurrentIdFunc`, `AppMediaGetCurrentHandle`, `AppMediaGetFlashType`, `strlen` +7 | via pointer: `PtpHandlersInit` |
| `807fdc2c` | `PtpGetThumbHandler` | 860 | Texts: `PtpGetThumbHandler avi load %s failed`, `PtpGetThumbHandler file open %s failed`, `PtpGetThumbHandler ApsExifSeek %s failed` +2 | `PtpDbGetObject`, `PoolCallocEx`, `AppMediaGetCurrentHandle`, `_fx_file_open`, `_fx_file_close` +8 | via pointer: `PtpHandlersInit` |
| `807fdf88` | `PtpSetObjectProtectionHandler` | 140 |  | `HcePtpIsMediaLogicallyAvailable`, `PtpDbSetProtected` | via pointer: `PtpHandlersInit` |
| `807fe014` | `PtpFormatStoreHandler` | 440 | Texts: `PtpFormatStoreHandler : %x %x %x`, `Format ok !!!`, `Device is busy !!!` +1 | `Printf_PTP`, `HcePtpIsMediaLogicallyAvailable`, `HceIsDeviceBusy`, `PtpSetCurrOpStatus`, `AppMediaGetCurrentIdFunc` +7 | via pointer: `PtpHandlersInit` |

## Between Zcam/Zagents/Agents/Ptp/Standard/PtpStandardHandlers.c and Zcam/Zagents/Agents/Ptp/Standard/PtpStandardDb.c

10 functions, `807fe1cc` to `807fe37c`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807fe1cc` | `PtpDbLock` | 136 | Data: `txPtpDbMutex`, `psPtpDb` | `_tx_mutex_get`, `_tx_mutex_put` | `PtpDbGetObject`, `PtpDbGetNextFreeSlot`, `PtpDbGetObjectFromDcfIndex`, `PtpDbDestroy`, `PtpDbGetNumObjects` +11 |
| `807fe254` | `PtpDbUnlock` | 12 | Short; only call is to `_tx_mutex_put`. Data: `txPtpDbMutex` | `_tx_mutex_put` | `PtpDbGetObject`, `PtpDbGetNextFreeSlot`, `PtpDbGetObjectFromDcfIndex`, `PtpDbDestroy`, `PtpDbGetNumObjects` +11 |
| `807fe260` | `PtpDbGetDbSize` | 72 | Data: `uiPtpDbSize` | `HceGetDcfMaxObjectsNumber` | `PtpDbGetObject`, `PtpDbGetNextFreeSlot`, `PtpDbGetObjectFromDcfIndex`, `PtpDbDestroy`, `PtpDbGetNumObjects` +10 |
| `807fe2a8` | `PtpDbSetDbSize` | 132 | Texts: `PTP DB: Cannot change DB size anymore!!!`. Data: `psPtpDb`, `uiPtpDbSize`, `_libc_data` | `fwrite`, `HceGetDcfMaxObjectsNumber` | `AppSetParamLong` |
| `807fe32c` | `PtpDbSetAbort` | 12 | Sets `bPtpDbAbort` | — | `PtpDbDestroy`, `PtpDbInit` |
| `807fe338` | `PtpDbIsAbort` | 12 | Returns `bPtpDbAbort` | — | `PtpDbInitDcf` |
| `807fe344` | `PtpDbSetInitStatus` | 12 | Sets `bOnPtpDbInit` | — | `PtpDbReinit` |
| `807fe350` | `PtpDbSetDcfMountSync` | 12 | Sets `uiMediaDcfSyncNeed` | — | `PtpSendObjectHandler`, `PtpFormatStoreHandler`, `PtpDbPhysicallyDeleteObject` |
| `807fe35c` | `PtpDbResetDcfMountSync` | 32 | Data: `uiMediaDcfSyncNeed` | — | `AppMediaDismount`, `PtpDbInitDcf` |
| `807fe37c` | `PtpDbGetObject` | 188 | Data: `psPtpDb` | `PtpDbLock`, `PtpDbGetDbSize`, `PtpDbUnlock` | `PtpResponder`, `DpsPtpReceiveObject`, `DpsInitiateStartJob`, `PtpGetNumObjectsHandler`, `PtpGetObjectHandlesHandler` +18 |

## Zcam/Zagents/Agents/Ptp/Standard/PtpStandardDb.c

39 functions, `807fe438` to `80800bb4`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `807fe438` | `PtpDbSetProtected` | 380 |  | `PtpDbGetObject`, `memset`, `AppDcfGetCurrentHandle`, `AppMediaGetCurrentHandle`, `_fx_directory_information_get` +5 | `PtpSetObjectProtectionHandler`, `AppPtpSetProtectionStatus`, `AppPtpSetObjectProtection` |
| `807fe5b4` | `PtpDbGetNextFreeSlot` | 184 | Data: `bOnPtpDbInit`, `uiUsedDbSlot` | `PtpDbLock`, `PtpDbUnlock`, `PtpDbGetDbSize` | `PtpDbAddObjectByName`, `PtpDbAddObject`, `PtpDbInitDps`, `PtpDbCreateAncillaryDirIfNeed`, `PtpDbInitDcf` |
| `807fe66c` | `PtpDbObjectMatch` | 172 |  | — | `PtpDbGetObjectFromDcfIndex`, `PtpDbGetNumObjects`, `PtpDbGetObjectHandles`, `__PtpDbGetObjectHandlesByArg`, `PtpDbDeleteObject` |
| `807fe718` | `PtpDbGetObjectFromDcfIndex` | 212 | Data: `psPtpDb` | `PtpDbLock`, `PtpDbGetDbSize`, `PtpDbObjectMatch`, `PtpDbUnlock` | `DpsInitiateStartJob` |
| `807fe7ec` | `PtpDbFull` | 12 | Short; only call is to `HostPostMessage` | `HostPostMessage` | `PtpDbAddObject`, `PtpDbInitDps`, `PtpDbCreateAncillaryDirIfNeed`, `PtpDbInitDcf` |
| `807fe7f8` | `PtpDbIfAncillaryDataEnabled` | 12 | Returns `bPtpDbSupportAncillaryData` | — | `PtpDbCreateAncillaryDirIfNeed`, `PtpDbInitDcf` |
| `807fe804` | `PtpDbPreInit` | 84 | Texts: `PtpDBMutex`. Data: `bPtpDbMutexCreated.0`, `txPtpDbMutex` | `_tx_mutex_create` | `PtpInit` |
| `807fe858` | `PtpDbSetProfile` | 16 | Data: `uiProfile` | — | `AppSetParamLong`, `MonitorTestPtpDb`, `MonitorPtpDbSetProfile` |
| `807fe868` | `PtpDbSetObjectAttributes` | 176 | Texts: `<%s> is an association` | `memset`, `AppMediaGetCurrentHandle`, `_fx_directory_information_get`, `PtpFilenameToType`, `Printf_PTP` | `PtpDbAddObjectByName`, `PtpDbAddObject` |
| `807fe918` | `PtpDbIsVirtual` | 8 |  | — | `PtpGetObjectHandler`, `PtpSendObjectHandler`, `PtpDbDestroy`, `PtpDbPhysicallyDeleteObject` |
| `807fe920` | `PtpDbIsDps` | 8 |  | — | `PtpResponder`, `PtpSendObjectInfoHandler`, `PtpSendObjectHandler`, `PtpDbDestroy` |
| `807fe928` | `PtpDbDestroy` | 384 | Data: `psPtpDb`, `uiNumObjects` | `PtpDbSetAbort`, `PtpDbLock`, `HcePtpDBDestroy`, `PtpDbGetDbSize`, `PtpDbIsVirtual` +5 | `PtpUsbAgent`, `PtpResponder`, `PtpMultiDisconnect`, `PtpFormatStoreHandler`, `PtpEPControlListener` +1 |
| `807feaa8` | `PtpDbGetNumObjects` | 216 | Data: `psPtpDb` | `PtpDbLock`, `PtpDbGetDbSize`, `PtpDbObjectMatch`, `PtpDbUnlock` | `PtpGetNumObjectsHandler`, `PtpGetObjectHandlesHandler` |
| `807feb80` | `PtpDbGetObjectHandles` | 252 | Data: `psPtpDb` | `PtpDbLock`, `PtpDbGetDbSize`, `PtpDbObjectMatch`, `PtpDbUnlock` | `PtpGetObjectHandlesHandler` |
| `807fec7c` | `PtpDbGetObjectModCreateDate` | 280 | Texts: `%04d%02d%02dT%02d%02d%02d` | `PtpDbGetObject`, `memset`, `AppMediaGetCurrentIdFunc`, `AppMediaGetHandle`, `_fx_directory_information_get` +1 | `PtpGetObjectInfoHandler`, `AppPtpGetObjectModCreateDate` |
| `807fed94` | `PtpDbGetParentHandle` | 60 |  | `PtpDbGetObject` | `AppPtpGetParentHandle` |
| `807fedd0` | `PtpDbGetProtectionStatus` | 64 |  | `PtpDbGetObject` | `AppPtpGetProtectionStatus` |
| `807fee10` | `__PtpDbGetObjectHandlesByArg` | 360 | Data: `psPtpDb` | `PtpDbGetDbSize`, `PtpDbObjectMatch`, `PtpDbGetObject` | `PtpDbGetObjectHandlesByArg` |
| `807fef78` | `PtpDbGetObjectHandlesByArg` | 148 |  | `PtpDbLock`, `PtpDbUnlock`, `__PtpDbGetObjectHandlesByArg` | `AppPtpGetObjectHandlesByArg` |
| `807ff00c` | `PtpDbGetObjectFromPath` | 180 | Data: `psPtpDb` | `PtpDbLock`, `strcmp`, `PtpDbGetDbSize`, `PtpDbUnlock` | `DpsInitiatorTransaction`, `DpsRespondGetFileID`, `DpsValidateNotifyDeviceStatus`, `DpsRespondNotifyDeviceStatus`, `DpsRespondNotifyJobStatus` +4 |
| `807ff0c0` | `PtpDbGetObjectSize` | 124 |  | `memset`, `AppMediaGetCurrentHandle`, `_fx_directory_information_get` | `PtpResponder`, `DpsInitiatorTransaction`, `DpsRespondGetFileID`, `DpsValidateNotifyDeviceStatus`, `DpsRespondNotifyDeviceStatus` +5 |
| `807ff13c` | `PtpDbGetNextFreeHandle` | 112 | Data: `uiNumObjects`, `uiNextObject` | `PtpDbLock`, `PtpDbGetDbSize`, `PtpDbUnlock` | `PtpSendObjectInfoHandler`, `PtpDbClaimNextFreeHandle` |
| `807ff1ac` | `PtpDbClaimNextFreeHandle` | 68 | Data: `uiNextObject`, `uiNumObjects` | `PtpDbGetNextFreeHandle` | `PtpDbAddObjectByName`, `PtpDbAddObject`, `PtpDbInitDps`, `PtpDbCreateAncillaryDirIfNeed`, `PtpDbInitDcf` |
| `807ff1f0` | `PtpDbAddObjectByName` | 516 | Data: `uiNumObjects`, `psPtpDb` | `memset`, `PtpDbGetObject`, `PtpDbGetDbSize`, `strlen`, `strcat` +7 | `PtpSendObjectInfoHandler`, `PtpSendObjectHandler` |
| `807ff3f4` | `PtpDbAddObject` | 604 | Data: `uiNumObjects`, `psPtpDb` | `memset`, `PtpDbGetDbSize`, `strcpy`, `PtpDbClaimNextFreeHandle`, `PtpDbSetObjectAttributes` +10 | `DpsSendData`, `PtpDbInitDpof`, `PtpDbInitDcf`, `AppPtpAddFileByPath` |
| `807ff650` | `PtpDbInitDpof` | 188 | Texts: `\MISC\AUTPRINT.MRK`, `\MISC` | `memset`, `AppMediaGetCurrentHandle`, `_fx_directory_information_get`, `PtpDbAddObject` | `PtpDbReinit` |
| `807ff70c` | `PtpDbInitDps` | 164 | Texts: `\DDISCVRY.DPS`, `SCVRY.DPS`, `Y.DPS`. Data: `psPtpDb` | `PtpDbGetNextFreeSlot`, `PtpDbClaimNextFreeHandle`, `PtpDbFull` | `PtpDbReinit` |
| `807ff7b0` | `PtpDbIsAncillary` | 8 |  | — | `PtpGetObjectInfoHandler`, `PtpDbPhysicallyDeleteObject`, `PtpDbUpdateObjectFileName` |
| `807ff7b8` | `PtpDbPhysicallyDeleteObject` | 788 | Texts: `Object delete error: <%s> %d`, `PTP physically delete object %s`, `Dcf remove error` +1. Data: `uiNumObjects` | `PtpDbIsVirtual`, `HcePtpDbRemoveObj`, `memset`, `PtpDbIsAncillary`, `AppMediaGetCurrentHandle` +17 | `PtpDbDeleteObject` |
| `807ffacc` | `PtpDbDeleteObject` | 1104 | Texts: `object is an orphan`, `checking if object [%d] matches...`, `o check for thumbnail!` +3. Data: `uiNumObjects`, `psPtpDb` | `memset`, `PtpDbLock`, `PoolAllocEx`, `PtpDbGetDbSize`, `PtpDbPhysicallyDeleteObject` +4 | `PtpDeleteObjectHandler`, `PtpDbRemoveObject`, `PtpDbRemoveObjectFromPath` |
| `807fff1c` | `PtpDbRemoveObject` | 32 | Short; only call is to `PtpDbDeleteObject` | `PtpDbDeleteObject` | `AppPtpDeleteFileByHandle` |
| `807fff3c` | `PtpDbRemoveObjectFromPath` | 224 | Data: `psPtpDb` | `PtpDbLock`, `strcmp`, `PtpDbGetDbSize`, `PtpDbUnlock`, `PtpDbDeleteObject` | `DpsSendData`, `DpsInitiatorTransaction`, `PtpSendObjectHandler` |
| `8080001c` | `PtpDbDump` | 216 | Texts: `[%04x:%04x] %s¦0x%08X  %dB (%d)`. Data: `psPtpDb` | `PtpDbLock`, `PtpDbGetDbSize`, `PtpDbUnlock`, `Printf_B` | `MonitorDumpPtpDb` |
| `808000f4` | `PtpDbUpdateObjectFileName` | 720 | Texts: `PTP object %d renamed :`, `<Original> %s`, `<New> %s` +1 | `PtpDbGetObject`, `AppMediaGetCurrentHandle`, `memset`, `PtpUnpackString`, `strlen` +10 | `AppPtpUpdateFileName` |
| `808003c4` | `PtpDbSupportAncillaryData` | 104 | Data: `psPtpDb`, `bPtpDbSupportAncillaryData`, `uwPtpDbAncillaryGroup` | — | `AppPtpSupportAncillaryData` |
| `8080042c` | `PtpDbCreateAncillaryDirIfNeed` | 572 | Texts: `\ANCI%04d`, `Adding ancillary data %04x: <%s>`. Data: `uwPtpDbAncillaryGroup`, `psPtpDb` | `memset`, `AppMediaGetCurrentIdFunc`, `AppDcfGetHandle`, `DcfGetRootHandle`, `PtpDbIfAncillaryDataEnabled` +9 | `PtpDbInitDcf` |
| `80800668` | `PtpDbInitDcf` | 1060 | Texts: `No DCF root folder!`, `Adding item %04x: <%s>`. Data: `uiMediaDcfSyncNeed`, `psPtpDb` | `memset`, `HcePtpIsMediaWriteProtected`, `AppMediaGetCurrentIdFunc`, `AppMediaIsMounted`, `PtpDbResetDcfMountSync` +19 | `PtpDbReinit` |
| `80800a8c` | `PtpDbReinit` | 296 | Texts: `PTP DB INIT (%d mSec).`. Data: `psPtpDb`, `uiProfile`, `gulChipFreq` | `PtpDbSetInitStatus`, `_tx_counter_get`, `Printf_B`, `PtpDbInitDcf`, `PtpDbInitDpof` +2 | `PtpDbInit` |
| `80800bb4` | `PtpDbInit` | 224 | Data: `psPtpDb`, `uiNextObject`, `uiNumObjects` +1 | `PtpDbSetAbort`, `PtpDbLock`, `PtpDbGetDbSize`, `memset`, `PtpDbUnlock` +4 | `MonitorTestPtpDb`, `PtpOpenSessionHandler`, `PtpFormatStoreHandler`, `AppPtpDbInit` |

## Between Zcam/Zagents/Agents/Ptp/Standard/PtpStandardDb.c and Zcam/Zagents/Agents/Ptp/Standard/PtpStandardControl.c

4 functions, `80800c94` to `80800cd8`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80800c94` | `PtpSetStatus` | 28 | Short; only call is to `Printf_PTP`. Texts: `Status: 0x%02x`. Data: `uwLastStatus` | `Printf_PTP` | `PtpReportError`, `PtpResponder`, `PtpEPControlListener` |
| `80800cb0` | `PtpSetCurrOpStatus` | 28 | Short; only call is to `Printf_PTP`. Texts: `CurrOpStatus: 0x%02x`. Data: `uwCurrentOpStatus` | `Printf_PTP` | `PtpFormatStoreHandler` |
| `80800ccc` | `PtpGetCurrOpStatus` | 12 | Returns `uwCurrentOpStatus` | — | `PtpResponder` |
| `80800cd8` | `PtpStall` | 372 | Texts: `stalling.`, `Stalls NOT cleared`, `Stalls cleared`. Data: `uiPtpState` | `Printf_PTP`, `AppGetUsbPhy`, `UsbDeviceGetTransferStatus`, `_tx_thread_interrupt_control`, `UsbDeviceStall` +3 | `PtpReportError`, `PtpResponder`, `PtpEPControlListener` |

## Zcam/Zagents/Agents/Ptp/Standard/PtpStandardControl.c

1 function, `80800e4c` to `80800e4c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80800e4c` | `PtpEPControlListener` | 1380 | Texts: `Control Request:`, `Got  UNKNOWN Class request%X`, `PtpEPControlListener ended` +8. Data: `bEndPtpCntlEpThread`, `bControlThreadAlive`, `uwCurrentOpStatus` +2 | `PoolAllocEx`, `PoolCallocEx`, `AppGetUsbPhy`, `UsbDeviceReadSetup`, `PtpPrintArray` +12 | via pointer: `PtpUsbAgent`, `PtpMultiConfig` |

## Between Zcam/Zagents/Agents/Ptp/Standard/PtpStandardControl.c and Zcam/Zagents/Commands/AppPtp.c

1 function, `808013b0` to `808013b0`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `808013b0` | `PtpEndControlThread` | 184 | Data: `bControlThreadAlive`, `bEndPtpCntlEpThread` | `AppGetUsbPhy`, `UsbDeviceCancelReadSetup`, `OsThreadSleepMS` | `PtpMultiDisconnect` |

## Zcam/Zagents/Commands/AppPtp.c

1 function, `80801468` to `80801468`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80801468` | `AppPtpSendResponse` | 180 |  | `PoolAllocEx`, `ApsPipePost` | `I43_PtpSendResponse` |

## Between Zcam/Zagents/Commands/AppPtp.c and Zcam/Zagents/Agents/Usb/Usb.c

43 functions, `8080151c` to `808023f8`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `8080151c` | `AppPtpSendData` | 40 | Short; only call is to `ApsPipePost` | `ApsPipePost` | `I43_PtpSendData` |
| `80801544` | `AppPtpGetData` | 40 | Short; only call is to `ApsPipePost` | `ApsPipePost` | `I43_PtpGetData` |
| `8080156c` | `AppPtpSendPartialData` | 40 | Short; only call is to `ApsPipePost` | `ApsPipePost` | `I43_PtpSendPartialData` |
| `80801594` | `AppPtpGetPartialData` | 40 | Short; only call is to `ApsPipePost` | `ApsPipePost` | `I43_PtpGetPartialData` |
| `808015bc` | `AppPtpSendEvent` | 28 | Short; only call is to `PtpSendEvent` | `PtpSendEvent` | `I43_PtpSendEvent` |
| `808015d8` | `AppPtpStall` | 44 | Short; only call is to `ApsPipePost` | `ApsPipePost` | `I43_PtpStall` |
| `80801604` | `AppPtpExecStdHandler` | 40 | Short; only call is to `ApsPipePost` | `ApsPipePost` | `I43_PtpExecStandardHandler` |
| `8080162c` | `AppPtpSetHandler` | 36 | Short; only call is to `PtpSetHandler` | `PtpSetHandler` | `I43_PtpSetHandler` |
| `80801650` | `AppPtpHandleToPath` | 68 |  | `PtpDbGetObject`, `strcpy` | `I43_PtpHandleToPath` |
| `80801694` | `AppPtpPathToHandle` | 64 |  | `PtpDbGetObjectFromPath` | `I43_PtpPathToHandle` |
| `808016d4` | `AppPtpRegisterExtension` | 32 | Short; only call is to `PtpAddExtension` | `PtpAddExtension` | `I43_PtpRegisterExtension` |
| `808016f4` | `AppPtpAddFileByPath` | 72 |  | `PtpDbAddObject` | `I43_PtpAddFileByPath` |
| `8080173c` | `AppPtpDeleteFileByHandle` | 8 | Short; only call is to `PtpDbRemoveObject` | `PtpDbRemoveObject` | `I43_PtpDeleteFileByHandle` |
| `80801744` | `AppPtpHandleToType` | 60 |  | `PtpDbGetObject` | `I43_PtpHandleToType` |
| `80801780` | `AppPtpHandleToSize` | 68 |  | `PtpDbGetObject`, `PtpDbGetObjectSize` | `I43_PtpHandleToSize` |
| `808017c4` | `AppPtpGetProtectionStatus` | 28 | Short; only call is to `PtpDbGetProtectionStatus` | `PtpDbGetProtectionStatus` | `I43_PtpGetProtectionStatus` |
| `808017e0` | `AppPtpSetProtectionStatus` | 32 | Short; only call is to `PtpDbSetProtected` | `PtpDbSetProtected` | `I43_PtpSetProtectionStatus` |
| `80801800` | `AppPtpGetObjectModCreateDate` | 28 | Short; only call is to `PtpDbGetObjectModCreateDate` | `PtpDbGetObjectModCreateDate` | `I43_PtpGetObjectModCreateDate` |
| `8080181c` | `AppPtpGetParentHandle` | 28 | Short; only call is to `PtpDbGetParentHandle` | `PtpDbGetParentHandle` | `I43_PtpGetParentHandle` |
| `80801838` | `AppPtpGetObjectHandlesByArg` | 8 | Short; only call is to `PtpDbGetObjectHandlesByArg` | `PtpDbGetObjectHandlesByArg` | `I43_PtpDbGetObjectHandlesByArg` |
| `80801840` | `AppPtpHandleIsValid` | 32 | Short; only call is to `PtpDbGetObject` | `PtpDbGetObject` | `I43_PtpHandleIsValid` |
| `80801860` | `AppPtpSetObjectProtection` | 8 | Short; only call is to `PtpDbSetProtected` | `PtpDbSetProtected` | `I43_PtpSetObjectProtection` |
| `80801868` | `AppPtpGetObjectVirtualBuffer` | 128 |  | `PtpDbGetObject` | `I43_PtpGetObjectVirtualBuffer` |
| `808018e8` | `AppPtpSetObjectVirtualBuffer` | 112 |  | `PtpDbGetObject` | `I43_PtpSetObjectVirtualBuffer` |
| `80801958` | `AppPtpSetDcfIndexByHandle` | 120 |  | `PtpDbGetObject`, `PtpCheckFileMatch` | `I43_PtpSetDcfIndexByHandle` |
| `808019d0` | `AppPtpGetDcfIndexByHandle` | 176 | Texts: `Fail to get DCF index by path` | `PtpDbGetObject`, `AppDcfGetHandleByPath`, `Printf_B` | `I43_PtpGetDcfIndexByHandle` |
| `80801a80` | `AppPtpInstallHandler` | 40 | Short; only call is to `PtpInstallHandler` | `PtpInstallHandler` | `I43_PtpInstallHandler` |
| `80801aa8` | `AppPtpDuplicateHandler` | 32 | Short; only call is to `PtpDuplicateHandler` | `PtpDuplicateHandler` | `I43_PtpDuplicateHandler` |
| `80801ac8` | `AppPtpDbInit` | 8 | Short; only call is to `PtpDbInit` | `PtpDbInit` | `I43_PtpDbInit` |
| `80801ad0` | `AppPtpUpdateFileName` | 28 | Short; only call is to `PtpDbUpdateObjectFileName` | `PtpDbUpdateObjectFileName` | `I43_PtpUpdateFileName` |
| `80801aec` | `AppPtpDbDestroy` | 8 | Short; only call is to `PtpDbDestroy` | `PtpDbDestroy` | `I43_PtpDbDestroy` |
| `80801af4` | `AppPtpSupportAncillaryData` | 36 | Short; only call is to `PtpDbSupportAncillaryData` | `PtpDbSupportAncillaryData` | `I43_PtpConfigAncillaryData` |
| `80801b18` | `MultiConfigAction` | 308 | Data: `sConfigs` | — | `MultiAllUniqueConfigAction`, `MultiUsbAgent` |
| `80801c4c` | `MultiAllUniqueConfigAction` | 124 | Data: `uiNumUniqueConfig`, `pbyUniqueConfig` | `MultiConfigAction` | `MultiUsbAgent`, `MultiAgentInit` |
| `80801cc8` | `MultiUsbAgent` | 436 | Texts: `Usb Multi - Device Suspended`, `Usb Multi - Device Closed` | `AppGetUsbPhy`, `UsbRegisterReadSetupTransfers`, `UsbDeviceWaitEvent`, `UsbDeviceGetStatus`, `HostPostMessage` +4 | via pointer: `MultiAgentInit` |
| `80801e7c` | `MultiAgentInit` | 196 | Texts: `MultiUsbAgent`. Data: `uiNumConfigs`, `sConfigs` | `UsbDeviceGetPhy`, `AppSetUsbPhy`, `MultiAllUniqueConfigAction`, `OsThreadCreateEx` | `AgentOnSetUsbMode` |
| `80801f40` | `MultiAddConfiguration` | 564 | Texts: `Reach limit of multi config.`, `The USB mode is not supported.`. Data: `uiNumConfigs`, `uiNumUniqueConfig`, `pbyUniqueConfig` +1 | `Printf_B` | `AppUsbMultiAddConfiguration` |
| `80802174` | `MultiResetConfiguration` | 76 | Data: `sConfigs`, `pbyUniqueConfig`, `uiNumConfigs` +1 | `memset` | `AppUsbMultiResetConfiguration` |
| `808021c0` | `MultiAddConfigDesc` | 216 | Data: `uiNumConfigs`, `sConfigs` | `UsbCreateConfigDesc`, `AgentConfigDescAddInterface`, `UsbAddDesc` | `AgentCreateUsbDescriptor` |
| `80802298` | `MultiIsConfigAdded` | 88 | Data: `uiNumConfigs`, `sConfigs` | — | `AgentOnSetUsbMode` |
| `808022f0` | `MultiGetNumConfig` | 12 | Returns `uiNumConfigs` | — | `AgentOnSetUsbMode` |
| `808022fc` | `MultiDebug` | 252 | Texts: `Configs:`, `[%d]: %u, %Xh, %u`, `Unique Configs:` +1. Data: `uiNumConfigs`, `sConfigs`, `uiNumUniqueConfig` +1 | `Printf_B` | — |
| `808023f8` | `UsbCamCmdGetMessage` | 80 | Data: `txUsbCamCmdQueue` | `_tx_queue_receive` | `UsbCmdDispatcher` |

## Zcam/Zagents/Agents/Usb/Usb.c

4 functions, `80802448` to `8080257c`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80802448` | `UsbCamCmdPostMessage` | 92 | Texts: `USB CamCmd queue overflowed`. Data: `txUsbCamCmdQueue` | `_tx_queue_send`, `OsSysHaltEx` | `UsbVendorCommandThread` |
| `808024a4` | `UsbVendorCommandThread` | 172 | Receives [remote control](../controllo-remoto-usb.md) commands. Data: `bUsbCntlThreadActive`, `bEndUsbCntlEpThread` | `UsbClientCommand`, `UsbCamCmdPostMessage`, `CommandDispatch` | via pointer: `UsbMultiConfig` |
| `80802550` | `UsbCmdDispatcher` | 44 |  | `UsbCamCmdGetMessage`, `CommandDispatch` | via pointer: `UsbCameraCommandDispatcherInit` |
| `8080257c` | `UsbCameraCommandDispatcherInit` | 180 | Texts: `UsbCamCmd`, `CmdDispatcher`. Data: `bFirst.1`, `txUsbCamCmdQueue` | `PoolAllocEx`, `_tx_queue_create`, `OsThreadCreateEx` | `UsbAgent`, `UsbAgent`, `UsbMultiInit` |

## Between Zcam/Zagents/Agents/Usb/Usb.c and Zcam/Zagents/Agents/Common/OnCmd.c

29 functions, `80802630` to `808032f4`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80802630` | `UsbAgent` | 652 | Texts: `Usb Agent: Disconnect Event`, `Usb Agent: Device Closed Event`. Data: `bFirst.0` | `AppGetUsbPhy`, `UsbRegisterReadSetupTransfers`, `UsbDeviceWaitEvent`, `UsbDeviceGetStatus`, `HostPostMessage` +7 | via pointer: `UsbAgentInit` |
| `808028bc` | `UsbAgentInit` | 76 | Texts: `UsbAgent` | `OsThreadCreateEx` | `AgentOnSetUsbMode` |
| `80802908` | `UsbAgentGetInterface` | 360 |  | `AppGetUsbPhyType`, `UsbCreateInterfaceDesc`, `UsbCreateEndpointDesc`, `UsbAddDesc` | `AgentConfigDescAddInterface` |
| `80802a70` | `UsbMultiInit` | 8 | Short; only call is to `UsbCameraCommandDispatcherInit` | `UsbCameraCommandDispatcherInit` | via pointer: `MultiAddConfiguration` |
| `80802a78` | `UsbMultiConfig` | 292 | Texts: `vendor thread multi` | `AppGetUsbPhy`, `UsbDeviceEpOpen`, `DebugEnableUsbPrint`, `UsbDeviceEpClose`, `OsThreadCreateEx` | via pointer: `MultiAddConfiguration` |
| `80802b9c` | `UsbMultiDisconnect` | 184 | Data: `bUsbCntlThreadActive`, `bEndUsbCntlEpThread` | `AppGetUsbPhy`, `UsbDeviceCancelReadSetup`, `OsThreadSleepMS` | via pointer: `MultiAddConfiguration` |
| `80802c54` | `UsbIfEndControlThread` | 12 | Returns `bEndUsbCntlEpThread` | — | `UsbClientCommand` |
| `80802c60` | `UsbClientCommand` | 272 | Reads a USB request: command and parameter in `wValue`. Data: `sSetup` | `AppGetUsbPhy`, `UsbDeviceReadSetup`, `UsbIfEndControlThread`, `UsbDeviceWrite`, `MassStorageHandleClassCommand` | `UsbVendorCommandThread` |
| `80802d70` | `UsbClientWrite` | 248 | Data: `sSetup` | `AppGetUsbPhy`, `UsbDeviceWrite`, `UsbDeviceRead` | `HostClientWrite` |
| `80802e68` | `UsbClientRead` | 364 | Data: `sSetup` | `AppGetUsbPhy`, `UsbDeviceRead`, `UsbDeviceWrite` | `HostClientRead` |
| `80802fd4` | `OnTransactionCompleted` | 8 | Always returns 0 | — | in a table: `sAppCmd` |
| `80802fdc` | `OnTransactionAborted` | 68 | Texts: `OnXmtFile aborted!`. Data: `bUsbTxAbort` | `AppGetUsbPhy`, `UsbDeviceCancelTransfer`, `Printf_B` | in a table: `sAppCmd` |
| `80803020` | `OnSensorShutterConfig` | 44 | Short; only call is to `SensorShutterConfig` | `SensorShutterConfig` | in a table: `sAppCmd` |
| `8080304c` | `OnSendHceMsg` | 40 | Short; only call is to `HostPostMessage` | `HostPostMessage` | in a table: `sAppCmd` |
| `80803074` | `OnSetLong` | 20 |  | — | in a table: `sAppCmd` |
| `80803088` | `OnHostPostMessage` | 80 | Texts: `==> Posting HCE message 0x%x 0x%x` | `Printf_B`, `AppHostPostMessage` | in a table: `sAppCmd` |
| `808030d8` | `OnGetLongRead` | 24 | Data: `uiGetLongValue` | — | in a table: `sAppCmd` |
| `808030f0` | `OnGetLongWrite` | 20 | Data: `uiGetLongValue` | — | in a table: `sAppCmd` |
| `80803104` | `OnMonitorCmd` | 32 | Passes text to the debug monitor. Short; only call is to `MonitorParse` | `MonitorParse` | in a table: `sAppCmd` |
| `80803124` | `OnSetTimer` | 56 | Texts: `OnSetTimer` | `AppCreateHCETimer`, `Printf_B` | in a table: `sAppCmd` |
| `8080315c` | `OnPlaybackClipCmd` | 80 | Texts: `OnPlaybackClipCmd %d - %d` | `AppPlaybackClipCmd`, `Printf_B` | in a table: `sAppCmd` |
| `808031ac` | `OnSendHceMessage` | 40 | Short; only call is to `HostPostMessage` | `HostPostMessage` | — |
| `808031d4` | `OnSetParamArray` | 120 |  | `HostClientRead`, `AppSetParamArray` | in a table: `sAppCmd` |
| `8080324c` | `OnGetParamArray` | 16 | Short; only call is to `AppGetParamArray` | `AppGetParamArray` | in a table: `sAppCmd` |
| `8080325c` | `OnRestoreUsp` | 32 | Short; only call is to `AppCsRestore` | `AppCsRestore` | in a table: `sAppCmd` |
| `8080327c` | `OnUpdateUsp` | 44 | Short; only call is to `AppCsUpdateUsp` | `AppCsUpdateUsp` | in a table: `sAppCmd` |
| `808032a8` | `OnUpdateFsp` | 44 | Short; only call is to `AppCsUpdateFsp` | `AppCsUpdateFsp` | in a table: `sAppCmd` |
| `808032d4` | `OnRevertFsp` | 32 | Short; only call is to `AppCsRestore` | `AppCsRestore` | in a table: `sAppCmd` |
| `808032f4` | `OnUartLibConfig` | 84 |  | `AppUartLibClose`, `AppUartLibOpen` | in a table: `sAppCmd` |

## Zcam/Zagents/Agents/Common/OnCmd.c

185 functions, `80803348` to `80807b78`. Source file certain.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80803348` | `OnUartLibRead` | 168 |  | `PoolAllocEx`, `AppUartLibRead`, `HostClientWrite`, `PoolFreeEx` | in a table: `sAppCmd` |
| `808033f0` | `OnUartLibWrite` | 152 |  | `PoolAllocEx`, `HostClientRead`, `AppUartLibWrite`, `PoolFreeEx` | in a table: `sAppCmd` |
| `80803488` | `OnGetFreeParams` | 180 |  | `PoolAllocEx`, `AppCsGetParam`, `HostClientWrite`, `PoolFreeEx` | in a table: `sAppCmd` |
| `8080353c` | `OnSetFreeParams` | 180 |  | `PoolAllocEx`, `HostClientRead`, `AppCsSetParam`, `PoolFreeEx` | in a table: `sAppCmd` |
| `808035f0` | `OnSetParam` | 40 | Short; only call is to `AppSetParam` | `AppSetParam` | in a table: `sAppCmd` |
| `80803618` | `OnGetParam` | 48 | Short; only call is to `AppGetParam` | `AppGetParam` | in a table: `sAppCmd` |
| `80803648` | `OnSetParamLong` | 84 |  | `AppSetParamLong` | in a table: `sAppCmd` |
| `8080369c` | `OnGetParamLong` | 48 | Short; only call is to `AppGetParamLong` | `AppGetParamLong` | in a table: `sAppCmd` |
| `808036cc` | `OnConfigSys` | 192 |  | `AppLayerShow`, `AppSelectDisplay` | in a table: `sAppCmd` |
| `8080378c` | `OnSetMode` | 60 | Texts: `OnSetMode - %X` | `AppSetMode`, `Printf_B` | in a table: `sAppCmd` |
| `808037c8` | `OnSetAeMode` | 72 |  | `AppSetAeMode`, `AppSetAgcMode` | in a table: `sAppCmd` |
| `80803810` | `OnSetMeanBlackNoise` | 36 | Short; only call is to `AppSetMeanBlackNoise` | `AppSetMeanBlackNoise` | in a table: `sAppCmd` |
| `80803834` | `OnEnableIsspuBlock` | 40 | Short; only call is to `AppEnableIsspuBlock` | `AppEnableIsspuBlock` | in a table: `sAppCmd` |
| `8080385c` | `OnInitSensor` | 56 | Texts: `OnInitSensor` | `Printf_B`, `AppSensorInit` | in a table: `sAppCmd` |
| `80803894` | `OnEdgeEnhancement` | 72 |  | `AppSetEdgeEnhancement`, `AppSetEdgeEnhancementLpf` | in a table: `sAppCmd` |
| `808038dc` | `OnLoadAwbCtLut` | 32 | Short; only call is to `AppSetAwbCtLut` | `AppSetAwbCtLut` | in a table: `sAppCmd` |
| `808038fc` | `OnSetWbValues` | 48 | Short; only call is to `AppWbSetValues` | `AppWbSetValues` | in a table: `sAppCmd` |
| `8080392c` | `OnSetWbMode` | 32 | Short; only call is to `AppWbSetMode` | `AppWbSetMode` | in a table: `sAppCmd` |
| `8080394c` | `OnGetWhiteBalance` | 40 | Short; only call is to `AppGetWhiteBalance` | `AppGetWhiteBalance` | in a table: `sAppCmd` |
| `80803974` | `OnConfigAf` | 84 |  | `AppAfWinSetDimensions`, `AppAfSetThresholds` | in a table: `sAppCmd` |
| `808039c8` | `OnConfigSubWindowsAf` | 80 |  | `AppConfigSubWindowsAF` | in a table: `sAppCmd` |
| `80803a18` | `OnGetSubWindowsAf` | 176 |  | `PoolAllocEx`, `AppAfStatGetEdges`, `HostClientWrite`, `PoolFreeEx` | in a table: `sAppCmd` |
| `80803ac8` | `OnGetAfValue` | 84 |  | `AppAfWinGetValues` | in a table: `sAppCmd` |
| `80803b1c` | `OnSetActiveTable` | 176 |  | `AppLoadLcLutThruImgProc`, `AppLoadGammaLutThruImgProc`, `AppSetEeLutIndex`, `AppLoadLscLut` | in a table: `sAppCmd` |
| `80803bcc` | `OnGetLumaHistogram` | 36 | Short; only call is to `AppGetLumaHistogram` | `AppGetLumaHistogram` | in a table: `sAppCmd` |
| `80803bf0` | `OnGetWeightedLuma` | 44 | Short; only call is to `AppGetWeightedLuma` | `AppGetWeightedLuma` | in a table: `sAppCmd` |
| `80803c1c` | `OnGetExposureValueStep` | 44 | Short; only call is to `AppGetExposureValueStep` | `AppGetExposureValueStep` | in a table: `sAppCmd` |
| `80803c48` | `OnSetExposureDeviation` | 32 | Short; only call is to `AppSetExposureDeviation` | `AppSetExposureDeviation` | in a table: `sAppCmd` |
| `80803c68` | `OnSetCustomExposure` | 196 |  | `PoolAllocEx`, `HostClientRead`, `AppSetCustomExposure`, `PoolFreeEx` | in a table: `sAppCmd` |
| `80803d2c` | `OnPlaybackZoom` | 48 | Short; only call is to `AppPlaybackZoom` | `AppPlaybackZoom` | in a table: `sAppCmd` |
| `80803d5c` | `OnDrawShape` | 56 |  | `AppGrDrawShape` | in a table: `sAppCmd` |
| `80803d94` | `OnSetGda` | 56 |  | `AppGrSetGda` | in a table: `sAppCmd` |
| `80803dcc` | `OnDrawText` | 172 |  | `PoolAllocEx`, `HostClientRead`, `AppGrDrawText`, `PoolFreeEx` | in a table: `sAppCmd` |
| `80803e78` | `OnDrawFile` | 132 | Texts: `OnDrawFile - %d, %s, %d, %d, %d, %d` | `Printf_B`, `AppGrDrawFile` | in a table: `sAppCmd` |
| `80803efc` | `OnDrawTextId` | 56 |  | `AppGrDrawTextId` | in a table: `sAppCmd` |
| `80803f34` | `OnThumbnailShiftUp` | 32 | Short; only call is to `AppIndexShift` | `AppIndexShift` | in a table: `sAppCmd` |
| `80803f54` | `OnThumbnailShiftDown` | 36 | Short; only call is to `AppIndexShift` | `AppIndexShift` | in a table: `sAppCmd` |
| `80803f78` | `OnConfigThumbnail` | 44 | Texts: `OnConfigThumbnail` | `AppIndexConfig`, `Printf_B` | in a table: `sAppCmd` |
| `80803fa4` | `OnGetFirstThumbnail` | 44 | Short; only call is to `AppIndexGetFirst` | `AppIndexGetFirst` | in a table: `sAppCmd` |
| `80803fd0` | `OnCaptureAudioMessage` | 32 | Short; only call is to `AppAudioRecordMessage` | `AppAudioRecordMessage` | in a table: `sAppCmd` |
| `80803ff0` | `OnStopRecording` | 52 |  | `AppAudioStop` | in a table: `sAppCmd` |
| `80804024` | `OnAudioConfig` | 48 | Short; only call is to `AppAudioConfig` | `AppAudioConfig` | in a table: `sAppCmd` |
| `80804054` | `OnPlayAudioMessage` | 32 | Short; only call is to `AppAudioPlayMessage` | `AppAudioPlayMessage` | in a table: `sAppCmd` |
| `80804074` | `OnRecordPlayAudio` | 48 | Texts: `OnRecordPlayAudio` | `AppRecordPlayAudio`, `Printf_B` | in a table: `sAppCmd` |
| `808040a4` | `OnSetPreviewExposure` | 60 |  | `AppSetExposure` | in a table: `sAppCmd` |
| `808040e0` | `OnSetCaptureExposure` | 60 |  | `AppSetExposure` | in a table: `sAppCmd` |
| `8080411c` | `OnConfigAeParams` | 104 | Texts: `OnConfigAeParams - %d %d %d` | `AppConfigAeParams`, `Printf_B` | in a table: `sAppCmd` |
| `80804184` | `OnGetPreviewExposure` | 64 |  | `AppGetExposure` | in a table: `sAppCmd` |
| `808041c4` | `OnGetCaptureExposure` | 64 |  | `AppGetExposure` | in a table: `sAppCmd` |
| `80804204` | `OnSetPreviewExpLimit` | 116 | Texts: `OnSetPreviewExpLimit - %d %d` | `AppSetExpLimits`, `Printf_B` | in a table: `sAppCmd` |
| `80804278` | `OnSetCaptureExpLimit` | 140 | Texts: `OnSetCaptureExpLimit - %d %d %d %d` | `AppSetExpLimits`, `Printf_B` | in a table: `sAppCmd` |
| `80804304` | `OnSetAwbCtc` | 44 | Texts: `OnSetAwbCtc - OK` | `AppSetAwbCtc`, `Printf_B` | in a table: `sAppCmd` |
| `80804330` | `OnSetAwbWeightLuts` | 88 |  | `HostClientRead`, `AppSetAwbWeightLuts` | in a table: `sAppCmd` |
| `80804388` | `OnConfigStrobePin` | 76 | Texts: `OnConfigStrobePin - %d %d %d` | `Printf_B`, `AppSensorSetStrobePins` | in a table: `sAppCmd` |
| `808043d4` | `OnConfigFlashTrigger` | 40 | Short; only call is to `AppSensorStrobeConfig` | `AppSensorStrobeConfig` | in a table: `sAppCmd` |
| `808043fc` | `OnSetFlashTrigger` | 32 | Short; only call is to `AppSetStrobeMode` | `AppSetStrobeMode` | in a table: `sAppCmd` |
| `8080441c` | `OnConfigRER` | 120 | Texts: `OnConfigRER - %d %d %d %d %d` | `AppSensorRerConfig`, `Printf_B` | in a table: `sAppCmd` |
| `80804494` | `OnEnableRER` | 40 | Short; only call is to `AppSetRERMode` | `AppSetRERMode` | in a table: `sAppCmd` |
| `808044bc` | `OnSetOsdDisplayAttr` | 56 |  | `AppOsdSetAttribute` | in a table: `sAppCmd` |
| `808044f4` | `OnSetOsdCLut` | 56 |  | `AppOsdSetClut` | in a table: `sAppCmd` |
| `8080452c` | `OnOsdDrawShape` | 56 |  | `AppOsdDrawShape` | in a table: `sAppCmd` |
| `80804564` | `OnOsdDrawFile` | 140 | Texts: `OnOsdDrawFile - %d %d %s %d %d %d %d` | `Printf_B`, `AppOsdDrawFile` | in a table: `sAppCmd` |
| `808045f0` | `OnOsdTextOut` | 176 |  | `PoolAllocEx`, `HostClientRead`, `AppOsdTextOut`, `PoolFreeEx` | in a table: `sAppCmd` |
| `808046a0` | `OnOsdTextOutId` | 48 | Short; only call is to `AppOsdTextOutId` | `AppOsdTextOutId` | in a table: `sAppCmd` |
| `808046d0` | `OnOsdDrawText` | 208 |  | `PoolAllocEx`, `HostClientRead`, `AppOsdDrawText`, `PoolFreeEx` | in a table: `sAppCmd` |
| `808047a0` | `OnOsdDrawTextId` | 84 |  | `AppOsdDrawTextId` | in a table: `sAppCmd` |
| `808047f4` | `OnPipLayerCreate` | 116 | Texts: `OnPipLayerCreate layer %d %d %d %d %d` | `AppPipLayerCreate`, `Printf_B` | in a table: `sAppCmd` |
| `80804868` | `OnPipLayerDestroy` | 60 | Texts: `OnPipLayerDestroy layer %d` | `AppPipLayerDestroy`, `Printf_B` | in a table: `sAppCmd` |
| `808048a4` | `OnPipLayerShow` | 80 | Texts: `OnPipLayerShow layer %d %d` | `AppPipLayerShow`, `Printf_B` | in a table: `sAppCmd` |
| `808048f4` | `OnPipSetAttrib` | 132 | Texts: `OnPipSetAttrib %d %d %d %d %d %d` | `AppPipSetAttrib`, `Printf_B` | in a table: `sAppCmd` |
| `80804978` | `OnPipModeActivate` | 80 | Texts: `OnPipModeActivate %d %d` | `AppPipModeActivate`, `Printf_B` | in a table: `sAppCmd` |
| `808049c8` | `OnSetDcfFreeChars` | 60 | Texts: `OnSetDcfFreeChars - %s` | `AppDcfSetFreeChars`, `Printf_B` | in a table: `sAppCmd` |
| `80804a04` | `OnSetNextDcfKey` | 68 | Texts: `OnSetNextDcfKey - %d/%d` | `AppDcfSetNextKey`, `Printf_B` | in a table: `sAppCmd` |
| `80804a48` | `OnGetDcfInfo` | 208 | Texts: `OnGetDcfInfo - %d %d %d %d %d` | `PoolAllocEx`, `AppDcfGetObjectInfo`, `Printf_B`, `HostClientWrite`, `PoolFreeEx` | in a table: `sAppCmd` |
| `80804b18` | `OnSetFileType` | 36 | Short; only call is to `AppSetCurrFileType` | `AppSetCurrFileType` | in a table: `sAppCmd` |
| `80804b3c` | `OnLoadStringFile` | 60 | Texts: `AppLoadStringFile - %s` | `AppLoadStringFile`, `Printf_B` | in a table: `sAppCmd` |
| `80804b78` | `OnSetFileName` | 60 | Texts: `OnSetFileName - %s` | `AppSetCurrentFileName`, `Printf_B` | in a table: `sAppCmd` |
| `80804bb4` | `OnSetCurrentImage` | 36 | Short; only call is to `AppSetCurrentObject` | `AppSetCurrentObject` | in a table: `sAppCmd` |
| `80804bd8` | `OnGetCurrentImage` | 44 | Short; only call is to `AppGetCurrentObject` | `AppGetCurrentObject` | in a table: `sAppCmd` |
| `80804c04` | `OnRegisterMedia` | 44 | Short; only call is to `AppMediaRegister` | `AppMediaRegister` | in a table: `sAppCmd` |
| `80804c30` | `OnGetStorageMediaStatus` | 236 | Texts: `OnGetStorageMediaStatus`, `OnGetStorageMediaGeometry` | `AppMediaGetStatus`, `Printf_B`, `AppMediaGetGeometry` | in a table: `sAppCmd` |
| `80804d1c` | `OnFormatStorageMedia` | 112 | Texts: `OnFormatStorageMedia - %d` | `AppMediaFormat`, `Printf_B` | in a table: `sAppCmd` |
| `80804d8c` | `OnSetPath` | 32 | Short; only call is to `AppSetCurrentPath` | `AppSetCurrentPath` | in a table: `sAppCmd` |
| `80804dac` | `OnGetFileAttributes` | 148 | Texts: `OnGetFileAttributes - OK` | `AppMediaGetFilePath`, `AppMediaGetCurrentIdFunc`, `AppFileGetAttributes`, `Printf_B` | in a table: `sAppCmd` |
| `80804e40` | `OnFileOperation` | 96 | Texts: `OnFileOperation FAIL - 0x%x` | `AppFileOperation`, `Printf_B` | in a table: `sAppCmd` |
| `80804ea0` | `OnGetFirstFileAttributes` | 124 | Texts: `OnGetFirstFileAttributes - OK` | `AppMediaGetCurrentIdFunc`, `AppFileGetAttributes`, `Printf_B` | in a table: `sAppCmd` |
| `80804f1c` | `OnGetNextFileAttributes` | 124 | Texts: `OnGetFirstFileAttributes - OK` | `AppMediaGetCurrentIdFunc`, `AppFileGetAttributes`, `Printf_B` | in a table: `sAppCmd` |
| `80804f98` | `OnMountStorageMedia` | 144 | Texts: `OnMountStorageMedia - %d` | `AppMediaMount`, `Printf_B`, `AppMediaSetCurrentId` | in a table: `sAppCmd` |
| `80805028` | `OnQueryStatus` | 60 |  | `AppGetStatus` | in a table: `sAppCmd` |
| `80805064` | `OnSetCompressionRatio` | 32 | Short; only call is to `AppSetCompressionRatio` | `AppSetCompressionRatio` | in a table: `sAppCmd` |
| `80805084` | `OnSetSequenceLength` | 36 | Short; only call is to `AppSetCaptureSequence` | `AppSetCaptureSequence` | in a table: `sAppCmd` |
| `808050a8` | `OnGetSequenceLength` | 44 | Short; only call is to `AppGetCaptureSequenceLength` | `AppGetCaptureSequenceLength` | in a table: `sAppCmd` |
| `808050d4` | `OnSetImageExif` | 196 |  | `PoolAllocEx`, `HostClientRead`, `AppSetDbExif`, `PoolFreeEx` | in a table: `sAppCmd` |
| `80805198` | `OnGetImageAttributes` | 32 | Short; only call is to `AppGetImageAttributes` | `AppGetImageAttributes` | in a table: `sAppCmd` |
| `808051b8` | `OnSetCustomQTs` | 88 |  | `HostClientRead`, `AppSetCustomQTs` | in a table: `sAppCmd` |
| `80805210` | `OnGetImageDateTime` | 32 | Short; only call is to `AppExifGetDateTime` | `AppExifGetDateTime` | in a table: `sAppCmd` |
| `80805230` | `OnConfigCapture` | 40 | Short; only call is to `AppConfigCapture` | `AppConfigCapture` | in a table: `sAppCmd` |
| `80805258` | `OnConfigMovie` | 36 | Short; only call is to `AppConfigMovie` | `AppConfigMovie` | in a table: `sAppCmd` |
| `8080527c` | `OnConfigDramCapture` | 32 | Short; only call is to `AppConfigDramCapture` | `AppConfigDramCapture` | in a table: `sAppCmd` |
| `8080529c` | `OnConfirmStore` | 32 | Short; only call is to `AppConfirmStore` | `AppConfirmStore` | in a table: `sAppCmd` |
| `808052bc` | `OnGetCaptureStatus` | 40 | Short; only call is to `AppGetCaptureStatus` | `AppGetCaptureStatus` | in a table: `sAppCmd` |
| `808052e4` | `OnGetCoachVersion` | 36 | Short; only call is to `AppGetCoachVersion` | `AppGetCoachVersion` | in a table: `sAppCmd` |
| `80805308` | `OnGpioSelect` | 44 | Short; only call is to `AppGpioSelect` | `AppGpioSelect` | in a table: `sAppCmd` |
| `80805334` | `OnGpioConfig` | 44 | Short; only call is to `AppGpioConfig` | `AppGpioConfig` | in a table: `sAppCmd` |
| `80805360` | `OnGpioGet` | 40 | Short; only call is to `AppGpioGet` | `AppGpioGet` | in a table: `sAppCmd` |
| `80805388` | `OnGpioSet` | 44 | Short; only call is to `AppGpioSet` | `AppGpioSet` | in a table: `sAppCmd` |
| `808053b4` | `OnI2cSend` | 40 | Short; only call is to `AppSendI2c` | `AppSendI2c` | in a table: `sAppCmd` |
| `808053dc` | `OnI2cGet` | 36 | Short; only call is to `AppGetI2c` | `AppGetI2c` | in a table: `sAppCmd` |
| `80805400` | `OnI2cConfig` | 48 | Short; only call is to `AppConfigI2CAccess` | `AppConfigI2CAccess` | in a table: `sAppCmd` |
| `80805430` | `OnI2cWriteBurst` | 40 | Short; only call is to `AppWriteI2cBurst` | `AppWriteI2cBurst` | in a table: `sAppCmd` |
| `80805458` | `OnI2cReadBurst` | 12 | Short; only call is to `AppReadI2cBurst` | `AppReadI2cBurst` | in a table: `sAppCmd` |
| `80805464` | `OnButtonConfig` | 60 |  | `AppButtonConfig` | in a table: `sAppCmd` |
| `808054a0` | `OnConfigMemAccess` | 100 | Texts: `OnConfigMemAccess - 0x%X 0x%X 0x%X` | `Printf_B`, `AppConfigMemAccess` | in a table: `sAppCmd` |
| `80805504` | `OnGetCaptureImageSize` | 8 | Short; only call is to `AppPcVideoGetCapImgSize` | `AppPcVideoGetCapImgSize` | in a table: `sAppCmd` |
| `8080550c` | `OnSetUsbMode` | 32 | Short; only call is to `AppSetUsbMode` | `AppSetUsbMode` | in a table: `sAppCmd` |
| `8080552c` | `OnUsbConnect` | 32 | Short; only call is to `AppUsbConnect` | `AppUsbConnect` | in a table: `sAppCmd` |
| `8080554c` | `OnShowHlRect` | 48 | Short; only call is to `AppOsdShowHlRect` | `AppOsdShowHlRect` | in a table: `sAppCmd` |
| `8080557c` | `OnConfigHlRect` | 76 |  | `AppOsdConfigHlRect` | in a table: `sAppCmd` |
| `808055c8` | `OnSetHlRect` | 68 |  | `AppOsdSetHlRect` | in a table: `sAppCmd` |
| `8080560c` | `OnSetSensorWindow` | 56 |  | `AppSetSensorWindow` | in a table: `sAppCmd` |
| `80805644` | `OnSetImageSize` | 40 | Short; only call is to `AppSetImageSize` | `AppSetImageSize` | in a table: `sAppCmd` |
| `8080566c` | `OnConfigNin1Mode` | 40 | Short; only call is to `AppConfigNin1Mode` | `AppConfigNin1Mode` | in a table: `sAppCmd` |
| `80805694` | `OnSetFormatConvert` | 628 | Calls through a pointer | `AppSetFormatConvert`, `AppImageProcessingCreate`, `AppSetImageProcessing`, `AppSetImageProcessingStillAllModes` | in a table: `sAppCmd` |
| `80805908` | `OnSetChromaCorrection` | 124 |  | `AppImageProcessingCreate`, `AppSetImageProcessingEnableActiveServer`, `AppSetImageProcessingActiveServer` | in a table: `sAppCmd` |
| `80805984` | `OnSetChromaEnhancement` | 132 |  | `AppImageProcessingCreate`, `AppSetImageProcessingEnableActiveServer`, `AppSetImageProcessingActiveServer` | in a table: `sAppCmd` |
| `80805a08` | `AppSetMemMedia` | 1280 | Texts: `FsMediaOpen failed ( 0x%x )`, `FsMediaWrite failed ( 0x%x )`, `FsMediaRead failed ( 0x%x )`. Data: `sConfigMem`, `sAppMediaParams`, `pbyInternalBuffer.2` +3 | `PoolCallocEx`, `PoolAllocEx`, `_fx_media_open`, `memcpy`, `HostClientRead` +5 | `OnSetMem` |
| `80805f08` | `OnSetMem` | 544 | Texts: `OnSetMem - type 0x%X`, `SetMem (Usb) time: %d uSec, bw: %d MB/s`, `Monitor command: %s`. Data: `sConfigMem`, `gulChipFreq` | `Printf_B`, `AppSetMemMedia`, `AppSetStatusInfo`, `CPU_FlushDCacheRegion`, `_tx_counter_get` +5 | in a table: `sAppCmd` |
| `80806128` | `AppGetMemMedia` | 1128 | Texts: `FsMediaOpen failed ( 0x%x )`, `FsMediaRead failed ( 0x%x )`. Data: `sConfigMem`, `sAppMediaParams`, `pbyInternalBuffer.0` +2 | `PoolAllocEx`, `PoolCallocEx`, `_fx_media_open`, `_fx_media_read`, `memcpy` +4 | `OnGetMem` |
| `80806590` | `OnGetMem` | 452 | Texts: `GetMem (Usb) time: %d uSec, bw: %d MB/s`. Data: `sConfigMem`, `gulChipFreq` | `AppGetMemMedia`, `AppSetStatusInfo`, `CPU_FlushDCacheRegion`, `_tx_counter_get`, `HostClientWrite` +4 | in a table: `sAppCmd` |
| `80806754` | `OnXmtThumbnail` | 688 | Texts: `OnXmtThumbnail - %s` | `AppMediaGetCurrentHandle`, `AppGetUsbPhy`, `UsbDeviceGetEpPacketSize`, `AppMediaGetFilePath`, `PoolAllocEx` +9 | in a table: `sAppCmd` |
| `80806a04` | `OnXmtFile` | 604 | Texts: `byBuffer, OnXmtFile - %s`. Data: `bUsbTxAbort` | `memset`, `AppMediaGetCurrentHandle`, `AppGetUsbPhy`, `UsbDeviceGetEpPacketSize`, `AppMediaGetFilePath` +10 | in a table: `sAppCmd` |
| `80806c60` | `OnRcvFile` | 540 | Texts: `byBuffer, OnRcvFile - %s, Status %d` | `AppMediaGetCurrentHandle`, `AppMediaGetFilePath`, `_fx_file_delete`, `_fx_file_create`, `AppSetStatusInfo` +9 | in a table: `sAppCmd` |
| `80806e7c` | `OnGetImage` | 560 | Data: `sGetImage` | `_tx_event_flags_get`, `AppGetUsbPhy`, `UsbDeviceGetStatus`, `HostClientWrite`, `_tx_event_flags_set` +3 | in a table: `sAppCmd` |
| `808070ac` | `OnGetImageExif` | 184 | Data: `ulGetImageExifCount` | `PoolAllocEx`, `AppGetImageExif`, `HostClientWrite`, `PoolFreeEx` | in a table: `sAppCmd` |
| `80807164` | `OnGetImageExifReadCount` | 20 | Data: `ulGetImageExifCount` | — | in a table: `sAppCmd` |
| `80807178` | `OnLoadFontFile` | 32 | Short; only call is to `AppLoadFont` | `AppLoadFont` | in a table: `sAppCmd` |
| `80807198` | `OnConfigCounter` | 124 | Texts: `AppConfigCounter - %d, %d, %d, %d` | `Printf_B`, `AppPwmConfigCounter` | in a table: `sAppCmd` |
| `80807214` | `OnSetCounter` | 40 | Short; only call is to `AppPwmSetCounter` | `AppPwmSetCounter` | in a table: `sAppCmd` |
| `8080723c` | `OnGetVideo` | 36 | Short; only call is to `Printf_B`. Texts: `On Get Video` | `Printf_B` | in a table: `sAppCmd` |
| `80807260` | `OnSetPcVideoStreamCfg` | 32 | Short; only call is to `AppPcVideoSetStreamConfig` | `AppPcVideoSetStreamConfig` | in a table: `sAppCmd` |
| `80807280` | `OnEditImage` | 100 | Texts: `OnEditImage - %d %d %d %d %d` | `Printf_B`, `AppEditImage` | in a table: `sAppCmd` |
| `808072e4` | `OnSetStatisticsPattern` | 40 | Short; only call is to `AppSetStatisticsPattern` | `AppSetStatisticsPattern` | in a table: `sAppCmd` |
| `8080730c` | `OnSetClock` | 120 | Texts: `OnSetClock - %d %d %d %d %d %d` | `Printf_B`, `AppSetClock` | in a table: `sAppCmd` |
| `80807384` | `OnGetClock` | 72 |  | `AppGetClock` | in a table: `sAppCmd` |
| `808073cc` | `OnDisplayWindow` | 64 |  | `AppDisplayWindow` | in a table: `sAppCmd` |
| `8080740c` | `OnSetBle` | 36 | Short; only call is to `AppSetBle` | `AppSetBle` | in a table: `sAppCmd` |
| `80807430` | `OnConfigBlackLevel` | 288 |  | `AppSetBle` | in a table: `sAppCmd` |
| `80807550` | `OnDpofAddJobRead` | 52 | Data: `uiDpofOnCmdSharedVariable` | `AppDpofAddJob` | in a table: `sAppCmd` |
| `80807584` | `OnDpofAddJobWrite` | 20 | Data: `uiDpofOnCmdSharedVariable` | — | in a table: `sAppCmd` |
| `80807598` | `OnDpofInit` | 60 |  | `AppDpofInit` | in a table: `sAppCmd` |
| `808075d4` | `OnDpofReadWriteFile` | 36 | Short; only call is to `AppDpofReadWriteFile` | `AppDpofReadWriteFile` | in a table: `sAppCmd` |
| `808075f8` | `OnDpofRelease` | 32 | Short; only call is to `AppDpofRelease` | `AppDpofRelease` | in a table: `sAppCmd` |
| `80807618` | `OnDpofRemoveJob` | 36 | Short; only call is to `AppDpofRemoveJob` | `AppDpofRemoveJob` | in a table: `sAppCmd` |
| `8080763c` | `OnDpofGetFirstJobInFile` | 48 | Short; only call is to `AppDpofGetFirstJobInFile` | `AppDpofGetFirstJobInFile` | in a table: `sAppCmd` |
| `8080766c` | `OnDpofGetNextJobRead` | 44 | Short; only call is to `AppDpofGetNextJob`. Data: `uiDpofOnCmdSharedVariable` | `AppDpofGetNextJob` | in a table: `sAppCmd` |
| `80807698` | `OnDpofGetNextJobWrite` | 20 | Data: `uiDpofOnCmdSharedVariable` | — | in a table: `sAppCmd` |
| `808076ac` | `OnDPOFSetHeaderParam` | 48 | Short; only call is to `AppDpofHeaderParam` | `AppDpofHeaderParam` | in a table: `sAppCmd` |
| `808076dc` | `OnDPOFGetHeaderParam` | 64 |  | `AppDpofHeaderParam`, `strlen` | in a table: `sAppCmd` |
| `8080771c` | `OnDpofGetPrevJobRead` | 44 | Short; only call is to `AppDpofGetPrevJob`. Data: `uiDpofOnCmdSharedVariable` | `AppDpofGetPrevJob` | in a table: `sAppCmd` |
| `80807748` | `OnDpofGetPrevJobWrite` | 20 | Data: `uiDpofOnCmdSharedVariable` | — | in a table: `sAppCmd` |
| `8080775c` | `OnDpofSetJobParamInt` | 64 |  | `AppDpofSetJobParamInt` | in a table: `sAppCmd` |
| `8080779c` | `OnDpofGetJobParamIntRead` | 56 | Data: `uiDpofOnCmdSharedVariable` | `AppDpofGetJobParamInt` | in a table: `sAppCmd` |
| `808077d4` | `OnDpofGetJobParamIntWrite` | 20 | Data: `uiDpofOnCmdSharedVariable` | — | in a table: `sAppCmd` |
| `808077e8` | `OnDpofSetJobParamStr` | 56 |  | `AppDpofSetJobParamStr` | in a table: `sAppCmd` |
| `80807820` | `OnDpofAddSrcToJobRead` | 64 | Data: `uiDpofOnCmdSharedVariable` | `AppDpofAddSrcToJob` | in a table: `sAppCmd` |
| `80807860` | `OnDpofAddSrcToJobWrite` | 20 | Data: `uiDpofOnCmdSharedVariable` | — | in a table: `sAppCmd` |
| `80807874` | `OnDpofRemoveSrc` | 40 | Short; only call is to `AppDpofRemoveSrc` | `AppDpofRemoveSrc` | in a table: `sAppCmd` |
| `8080789c` | `OnDpofRemoveImage` | 48 | Short; only call is to `AppDpofRemoveImage` | `AppDpofRemoveImage` | in a table: `sAppCmd` |
| `808078cc` | `OnDpofGetImageData` | 68 |  | `AppDpofGetImageData` | in a table: `sAppCmd` |
| `80807910` | `OnDpofSetSrcParam` | 56 |  | `AppDpofSetSrcParam` | in a table: `sAppCmd` |
| `80807948` | `OnDpofGetFirstSrcRead` | 44 | Short; only call is to `AppDpofGetFirstSrc`. Data: `uiDpofOnCmdSharedVariable` | `AppDpofGetFirstSrc` | in a table: `sAppCmd` |
| `80807974` | `OnDpofGetFirstSrcWrite` | 20 | Data: `uiDpofOnCmdSharedVariable` | — | in a table: `sAppCmd` |
| `80807988` | `OnDpofGetNextSrcRead` | 44 | Short; only call is to `AppDpofGetNextSrc`. Data: `uiDpofOnCmdSharedVariable` | `AppDpofGetNextSrc` | in a table: `sAppCmd` |
| `808079b4` | `OnDpofGetNextSrcWrite` | 20 | Data: `uiDpofOnCmdSharedVariable` | — | in a table: `sAppCmd` |
| `808079c8` | `OnDpofGetPrevSrcRead` | 44 | Short; only call is to `AppDpofGetPrevSrc`. Data: `uiDpofOnCmdSharedVariable` | `AppDpofGetPrevSrc` | in a table: `sAppCmd` |
| `808079f4` | `OnDpofGetPrevSrcWrite` | 20 | Data: `uiDpofOnCmdSharedVariable` | — | in a table: `sAppCmd` |
| `80807a08` | `OnDpofGetJobParamStr` | 60 |  | `AppDpofGetJobParamStr`, `strlen` | in a table: `sAppCmd` |
| `80807a44` | `OnDpofGetSrcParam` | 60 |  | `AppDpofGetSrcParam`, `strlen` | in a table: `sAppCmd` |
| `80807a80` | `OnDpofIsContImageRead` | 76 | Data: `uiDpofOnCmdSharedVariable` | `AppDpofIsContainsImage` | in a table: `sAppCmd` |
| `80807acc` | `OnDpofIsContImageWrite` | 20 | Data: `uiDpofOnCmdSharedVariable` | — | in a table: `sAppCmd` |
| `80807ae0` | `OnGetDramImgParams` | 48 | Short; only call is to `AppGetDramImgParams` | `AppGetDramImgParams` | in a table: `sAppCmd` |
| `80807b10` | `OnPowerOff` | 32 | Short; only call is to `ApsPowerOff` | `ApsPowerOff` | in a table: `sAppCmd` |
| `80807b30` | `OnTuneDisplay` | 40 | Short; only call is to `AppTuneDisplay` | `AppTuneDisplay` | in a table: `sAppCmd` |
| `80807b58` | `OnUpgradeFlashFromCard` | 32 | **Starts writing the firmware from the card**. Short; only call is to `AppUpgradeFlashFromCard` | `AppUpgradeFlashFromCard` | in a table: `sAppCmd` |
| `80807b78` | `OnSetCcd` | 172 |  | `PoolAllocEx`, `HostClientRead`, `AppSetCcd`, `PoolFreeEx` | in a table: `sAppCmd` |

## Between Zcam/Zagents/Agents/Common/OnCmd.c and Zcam/Zagents/Agents/Ptp/Standard/PtpStandardUtil.c

8 functions, `80807c24` to `80807d84`. Grouping deduced.

| Address | Function | Bytes | Seen in the code | Calls | Called by |
|---|---|--:|---|---|---|
| `80807c24` | `OnBeep` | 40 | Short; only call is to `AppBeep` | `AppBeep` | in a table: `sAppCmd` |
| `80807c4c` | `OnGetAudioOverUsbCaps` | 8 | Short; only call is to `AppGetAudioOverUsbCaps` | `AppGetAudioOverUsbCaps` | in a table: `sAppCmd` |
| `80807c54` | `OnSetEmulationParams` | 72 |  | `HostClientRead`, `AppSetEmulationParams` | in a table: `sAppCmd` |
| `80807c9c` | `OnSetImageProcessing` | 72 |  | `HostClientRead`, `AppSetImageProcessing` | in a table: `sAppCmd` |
| `80807ce4` | `OnSetImageProcessingEnable` | 44 | Short; only call is to `AppSetImageProcessingEnable` | `AppSetImageProcessingEnable` | in a table: `sAppCmd` |
| `80807d10` | `OnStatisticsEnable` | 44 | Short; only call is to `AppStatisticsEnable` | `AppStatisticsEnable` | in a table: `sAppCmd` |
| `80807d3c` | `OnSetStatistics` | 72 |  | `HostClientRead`, `AppSetStatistics` | in a table: `sAppCmd` |
| `80807d84` | `OnSetStatisticsGeometry` | 48 | Short; only call is to `AppSetStatisticsGeometry` | `AppSetStatisticsGeometry` | in a table: `sAppCmd` |
